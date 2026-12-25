#!/usr/bin/env python3
"""The last step of the deploy build (build.sh): turns dist/, a copy of the
source files, into what the live site sends.

    python3 tools/build/site.py dist

1. One language per page. The source files carry both (theme.js swaps them in
   place on the tests' server and in the artifact). Google judges a page's
   language from its text, hidden text included, so the live site sends one:
   /english/ is the English page, dist/_ru/english/ the Russian one, which
   functions/_middleware.js serves at /english/?lang=ru.
2. Engravings out of the HTML. They were 80% of the home page's weight and
   held up everything after them. Each large decorative drawing below the
   first screen becomes a file of its own, named by its content (so the footer
   clock is fetched once for the whole site), and engravings.js puts it back
   as the reader gets near. Drawings in the hero stay in the page.
3. CSS and JS named by their content (assets/app/style.<hash>.css), so they
   can be cached for good and an old file can never sit under a new name.

4. The time of the build goes into _headers as Last-Modified, which is how
   _middleware.js knows that a returning browser already has the page.

Standard library only. Anything unexpected raises: a failed build leaves the
live site as it is."""

import hashlib
import posixpath
import re
import sys
from email.utils import formatdate
from pathlib import Path

SITE = "https://vitnyrcoach.com"
SHARED = ["style.css", "theme.js", "main.js", "english/test/test.css", "english/test/test.js"]
APP = "assets/app"            # where the hashed files go; _headers caches assets/* for a year
ENGRAVING_MIN = 4000          # characters; anything smaller is cheaper left in the page
LOADER = Path(__file__).with_name("engravings.js")

VOID = set("area base br col embed hr img input link meta source track wbr".split())
TOKEN = re.compile(
    r"(?P<comment><!--.*?-->)|(?P<doctype><![^>]*>)|</(?P<close>[\w-]+)\s*>"
    r"|<(?P<open>[a-zA-Z][\w-]*)(?P<attrs>(?:[^\"'>]|\"[^\"]*\"|'[^']*')*)>", re.S)
ATTR = re.compile(r"([^\s=/\"'>]+)(?:\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s\"'>]+))?")
A_PAGE = re.compile(r"(/(?:[^/?#.][^?#.]*)?)(#.*)?")   # not a file, not //host


class Node:
    """An element. `attrs` keeps the source text of each value, entities and all."""

    def __init__(self, tag, attrs="", parent=None):
        self.tag, self.parent, self.kids = tag, parent, []
        self.slash = attrs.rstrip().endswith("/")
        self.attrs = {m[1]: (m[2][1:-1] if m[2] and m[2][0] in "\"'" else m[2])
                      for m in ATTR.finditer(attrs)}

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def walk(self):
        yield self
        for k in list(self.kids):
            if isinstance(k, Node):
                yield from k.walk()

    def html(self):
        inner = "".join(k if isinstance(k, str) else k.html() for k in self.kids)
        if self.tag == "#root":
            return inner
        attrs = "".join(f" {k}" if v is None else f" {k}='{v}'" if '"' in v else f' {k}="{v}"'
                        for k, v in self.attrs.items())
        if self.tag in VOID:
            return f"<{self.tag}{attrs}>"
        if self.slash and not self.kids:
            return f"<{self.tag}{attrs}/>"
        return f"<{self.tag}{attrs}>{inner}</{self.tag}>"


def parse(text, name):
    root = at = Node("#root")
    pos = 0
    while True:
        m = TOKEN.search(text, pos)
        if not m:
            at.kids.append(text[pos:])
            break
        at.kids.append(text[pos:m.start()])
        pos = m.end()
        if m["comment"]:
            continue                       # notes to the authors, not to readers
        if m["doctype"]:
            at.kids.append(m[0])
        elif m["close"]:
            if at.tag != m["close"]:
                raise ValueError(f"{name}: </{m['close']}> closes <{at.tag}> at {m.start()}")
            at = at.parent
        else:
            node = Node(m["open"], m["attrs"], at)
            at.kids.append(node)
            if node.tag in ("script", "style"):
                end = text.index(f"</{node.tag}>", pos)
                node.kids.append(text[pos:end])
                pos = end + len(node.tag) + 3
            elif node.tag not in VOID and not node.slash:
                at = node
    if at is not root:
        raise ValueError(f"{name}: <{at.tag}> is never closed")
    return root


def one_language(root, lang, address):
    other = "en" if lang == "ru" else "ru"
    nodes = list(root.walk())
    html = next(n for n in nodes if n.tag == "html")
    html.attrs["data-only"] = lang          # theme.js: the other language is another address
    for n in nodes:
        if n.attrs.get("data-l") == other:
            n.parent.kids.remove(n)
    if lang == "en":
        return
    html.attrs.update({"lang": "ru", "data-lang": "ru"})

    meta = {n.attrs.get("name") or n.attrs.get("property"): n for n in nodes if n.tag == "meta"}
    title = next(n for n in nodes if n.tag == "title")
    ru_title = title.attrs.get("data-head-ru")
    ru_desc = meta["description"].attrs.get("data-head-ru") if "description" in meta else None
    url = SITE + address + "?lang=ru"
    for n in nodes:
        a = n.attrs
        if "data-en" in a and "data-ru" in a:
            n.kids = [a["data-ru"].replace("<", "&lt;")]
        if "data-href-en" in a and "data-href-ru" in a:
            a["href"] = a["data-href-ru"]
        elif n.tag == "a" and (m := A_PAGE.fullmatch(a.get("href") or "")):
            a["href"] = m[1] + "?lang=ru" + (m[2] or "")
    # The share title is the Russian <title>, as og:description is the Russian
    # meta description: the shorter English og:title has no Russian twin.
    if ru_title:
        title.kids = [ru_title]
    card = meta["og:image"].attrs["content"].replace(".png", "-ru.png") if "og:image" in meta else None
    for key, value in {"og:title": ru_title, "twitter:title": ru_title,
                       "description": ru_desc, "og:description": ru_desc, "twitter:description": ru_desc,
                       "og:locale": "ru_RU", "og:locale:alternate": "en_US", "og:url": url,
                       "og:image": card, "twitter:image": card}.items():
        if value and key in meta:
            meta[key].attrs["content"] = value
    next(n for n in nodes if n.tag == "head").kids.append(f'<link rel="canonical" href="{url}">')


def hashed(name, suffix, data):
    return f"{name}{hashlib.sha256(data).hexdigest()[:12]}{suffix}"


def engravings_out(root, dist):
    """Move the large decorative drawings to files; true if there were any."""
    found = False
    for n in list(root.walk()):
        if n.tag != "svg" or n.attrs.get("aria-hidden") != "true":
            continue
        up, first_screen = n.parent, False
        while up:
            first_screen |= "hero" in up.classes()
            up = up.parent
        inner = "".join(k if isinstance(k, str) else k.html() for k in n.kids)
        if first_screen or len(inner) < ENGRAVING_MIN:
            continue
        data = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n.attrs["viewBox"]}">{inner}</svg>').encode()
        name = f"{APP}/{hashed('engraving.', '.svg', data)}"
        (dist / name).write_bytes(data)
        n.attrs["data-engraving"] = "/" + name
        n.kids, found = [], True
    return found


def name_shared_files(dist):
    """style.css -> /assets/app/style.<hash>.css, for each of SHARED. The plain
    copy stays too: a browser may still hold a page that asks for it."""
    names = {}
    for f in SHARED:
        src = dist / f
        text = src.read_text(encoding="utf-8")
        if src.suffix == ".css":           # its url()s were relative to the old place
            here = posixpath.dirname("/" + f)
            text = re.sub(r"url\((['\"]?)(?!data:|/|https?:|#)([^)'\"]+)\1\)",
                          lambda m: f"url({posixpath.normpath(posixpath.join(here, m[2]))})", text)
        data = text.encode()
        names["/" + f] = f"/{APP}/{hashed(src.stem + '.', src.suffix, data)}"
        (dist / names["/" + f][1:]).write_bytes(data)
    return names


def point_at(root, names, address):
    for n in root.walk():
        key = {"link": "href", "script": "src"}.get(n.tag)
        ref = key and n.attrs.get(key)
        if ref and not re.match(r"https?:|//", ref):
            path = posixpath.normpath(posixpath.join(posixpath.dirname(address), ref.split("?")[0]))
            if path in names:
                n.attrs[key] = names[path]
            elif path.endswith((".css", ".js")) and not path.startswith("/assets/vendor/"):
                raise ValueError(f"{address}: {ref} is not in SHARED, so it would never be cached right")


def build(dist):
    pages = sorted(p for p in dist.rglob("*.html"))
    (dist / APP).mkdir(parents=True)
    names = name_shared_files(dist)
    loader = re.sub(r"/\*[\s\S]*?\*/|^\s*//.*\n", "", LOADER.read_text(encoding="utf-8"), flags=re.M).strip()
    for page in pages:
        rel = page.relative_to(dist).as_posix()
        address = "/" + rel[:-len("index.html")] if rel.endswith("index.html") else "/" + rel
        source = page.read_text(encoding="utf-8")
        for lang, out in (("en", page), ("ru", dist / "_ru" / rel)):
            root = parse(source, rel)
            one_language(root, lang, address)
            point_at(root, names, address)
            if engravings_out(root, dist):
                body = next(n for n in root.walk() if n.tag == "body")
                body.kids.append(f"<script>{loader}</script>\n")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(root.html(), encoding="utf-8")
    with (dist / "_headers").open("a", encoding="utf-8") as f:
        f.write(f"  Last-Modified: {formatdate(usegmt=True)}\n")      # joins the last rule, /*
    print(f"site.py: {len(pages)} pages in two languages, "
          f"{len(list((dist / APP).glob('*.svg')))} engravings, {len(names)} shared files")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

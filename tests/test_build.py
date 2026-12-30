"""The deploy build (build.sh, tools/build/site.py): what it does to the pages
on their way to the live site. How they are served is test_one_language.py's."""

import base64
import gzip
import hashlib
import importlib.util
import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE

_spec = importlib.util.spec_from_file_location("build_site", REPO_ROOT / "tools/build/site.py")
site = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(site)

MAIN = ["index.html", "english/index.html", "chess/index.html", "climbing/index.html"]


@pytest.fixture(scope="session")
def dist(deploy):
    return deploy / "dist"


def pages(dist):
    return sorted(dist.rglob("*.html"))


def test_every_page_is_built_in_both_languages(dist):
    en = {p.relative_to(dist).as_posix() for p in pages(dist) if "_ru" not in p.parts}
    ru = {p.relative_to(dist / "_ru").as_posix() for p in (dist / "_ru").rglob("*.html")}
    assert en == ru and len(en) >= 45
    for f in en:
        for lang, other, page in (("en", "ru", dist / f), ("ru", "en", dist / "_ru" / f)):
            html = page.read_text(encoding="utf-8")
            assert f'data-only="{lang}"' in html, page
            assert f'data-l="{other}"' not in html, page
            assert "<!--" not in html, page


@pytest.mark.parametrize("page", ["index.html", "english/index.html", "climbing/index.html"])
def test_a_translated_review_keeps_its_original(dist, page):
    """The one place where the Russian page carries English: what the reviewer
    wrote, for the switch above it. The English page has nothing to keep."""
    ru = (dist / "_ru" / page).read_text(encoding="utf-8")
    kept = re.findall(r'<p data-original="en" lang="en">(.*?)</p>', ru, re.S)
    # the row's seven, and on the climbing page the one under its opening
    assert len(kept) == ru.count('class="voice__tr"') == (8 if page == "climbing/index.html" else 7)
    assert not [k for k in kept if re.search("[а-яё]", k)]
    assert 'class="voice__tr"' not in (dist / page).read_text(encoding="utf-8")


@pytest.mark.parametrize("page", MAIN)
def test_the_main_pages_stay_light(dist, page):
    """The engravings had taken the home page to 90 KB of compressed HTML,
    which everything after it waited for. It is about 15 KB without them."""
    for f in (dist / page, dist / "_ru" / page):
        kb = len(gzip.compress(f.read_bytes(), 6)) / 1024
        assert kb < 25, f"{f}: {kb:.0f} KB"


def test_every_engraving_has_its_file_and_none_is_on_the_first_screen(dist):
    seen = 0
    for page in pages(dist):
        html = page.read_text(encoding="utf-8")
        files = re.findall(r'data-engraving="/([^"]+)"', html)
        for f in files:
            assert (dist / f).stat().st_size > 1000, (page, f)
        seen += len(files)
        assert ("vitnyr:engraved" in html) == bool(files), page   # the loader goes where it is needed
        hero = re.search(r'<section class="hero[ "].*?</section>', html, re.S)
        assert not hero or "data-engraving" not in hero[0], page
    assert seen > 100


def test_css_and_js_are_named_by_their_content(dist):
    shared = [f for f in (dist / "assets/app").iterdir() if f.suffix in (".css", ".js")]
    assert sorted(f.name.split(".")[0] for f in shared) == ["main", "style", "test", "test", "theme"]
    for f in shared:
        assert f.name.split(".")[1] == hashlib.sha256(f.read_bytes()).hexdigest()[:12]
        for url in re.findall(r"url\(([^)]+)\)", f.read_text(encoding="utf-8")) if f.suffix == ".css" else []:
            assert url.startswith("data:") or (dist / url.strip("\"'").lstrip("/")).is_file(), (f.name, url)
    for page in pages(dist):
        html = page.read_text(encoding="utf-8")
        refs = re.findall(r'<(?:link|script)[^>]*(?:href|src)="([^"]+\.(?:css|js)[^"]*)"', html)
        assert refs, page
        for r in refs:
            assert r.startswith(("/assets/app/", "/assets/vendor/")) and (dist / r[1:]).is_file(), (page, r)


def test_each_page_names_its_own_address(dist):
    """The canonical is in the page as sent, so a search engine needn't run a
    script to find it. The 404 is no address of its own."""
    seen = set()
    for page in pages(dist):
        html = page.read_text(encoding="utf-8")
        found = re.findall(r'<link rel="canonical" href="([^"]+)">', html)
        rel = page.relative_to(dist).as_posix()
        if rel.endswith("404.html"):
            assert found == [], rel
            continue
        ru = rel.startswith("_ru/")
        address = rel.replace("_ru/", "", 1) if ru else rel
        want = "https://vitnyrcoach.com/" + address[:-len("index.html")] + ("?lang=ru" if ru else "")
        assert found == [want], rel
        lang = "ru" if ru else "en"
        assert f'hreflang="{lang}" href="{want}"' in html, rel
        seen.add(want)
    assert len(seen) == len(pages(dist)) - 2


# words that are the same in both languages: the name on the mark
SAME = {"Vitnyr"}


def test_a_russian_page_says_everything_in_russian(dist):
    """Photo descriptions and labels were English on the Russian pages: only a
    screen reader's user could tell. theme.js names the theme button itself."""
    for page in pages(dist):
        html = page.read_text(encoding="utf-8")
        assert "data-alt-ru" not in html and "data-label-ru" not in html, page
        said = [w for tag in re.findall(r"<[a-z][^>]*>", html) if "themeswitch" not in tag
                for w in re.findall(r'\s(?:alt|aria-label)="([^"]+)"', tag) if w not in SAME]
        assert said, page
        russian = "_ru" in page.parts
        wrong = [w for w in said if bool(re.search("[а-яё]", w, re.I)) != russian]
        assert not wrong, (page, wrong)


def test_russian_lines_break_well(dist):
    """A one-letter word never ends a line and a dash never starts one."""
    for page in (dist / "_ru").rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        body = re.sub(r"<(script|style|svg)\b.*?</\1>", "", html[html.index("<body"):], flags=re.S)
        # theme.js writes data-ru into the page again on load
        for text in re.findall(r">([^<]+)", body) + re.findall(r'data-ru="([^"]+)"', body):
            bad = re.search(r"(?<![\w-])[а-яё][ \t\n]+\S|\S[ \t\n]+[—–](\s|$)", text, re.I)
            assert not bad, (page, text)
    for f in MAIN:       # the English page is left as written
        built, written = [(d / f).read_text(encoding="utf-8").count("\u00a0") for d in (dist, REPO_ROOT)]
        assert built == written, f


@pytest.mark.parametrize("html,want", [
    ("<p>Я и в дом, а потом — нет</p>", "<p>Я~и~в~дом, а~потом~— нет</p>"),
    ("<p>знаете, а\n   говорите</p>", "<p>знаете, а~говорите</p>"),
    ("<p>живу в <b>Ереване</b> — и рад</p>", "<p>живу в~<b>Ереване</b>~— и~рад</p>"),
    ("<p>\n  — Привет\n</p>", "<p>\n  — Привет\n</p>"),            # nothing before the dash: no indent
    ("<p>какой-то, из-за, C1–C2</p>", "<p>какой-то, из-за, C1–C2</p>"),
    ("<pre>в дом</pre>", "<pre>в дом</pre>"),
    ('<i data-ru="в дом">x</i>', '<i data-ru="в~дом">x</i>'),
])
def test_the_line_break_rule(html, want):
    root = site.parse(html, "test")
    site.no_stranded_words(root)
    assert root.html().replace("\u00a0", "~") == want


def test_the_policy_names_every_script_in_the_pages(dist):
    """Content-Security-Policy: a script written into a page runs only if its
    hash is in the header, so a changed one must change the header with it."""
    rule = (dist / "_headers").read_text(encoding="utf-8").split("\n/*\n")[1]
    policy = re.search(r"Content-Security-Policy: (.+)", rule)[1]
    assert "Last-Modified: " in rule and len(policy) < 1900      # Cloudflare's limit is 2000 a line
    assert "'unsafe-inline'" not in policy.split("script-src")[1].split(";")[0]
    named = set(re.findall(r"'sha256-([^']+)'", policy))
    used = set()
    for page in pages(dist):
        html = page.read_text(encoding="utf-8")
        assert not re.search(r"<[^>]+\son[a-z]+=\"", html), page      # onclick= and the like never run under it
        for attrs, body in re.findall(r"<script\b([^>]*)>(.*?)</script>", html, re.S):
            if " src=" not in attrs and "ld+json" not in attrs:
                used.add(base64.b64encode(hashlib.sha256(body.encode()).digest()).decode())
    assert used == named


@pytest.mark.parametrize("path", ["", "english/", "chess/", "climbing/", "notes/", "notes/analysis/", "english/test/"])
def test_the_engravings_come_back_and_the_clock_runs(deploy_server, browser, path):
    ctx = browser.new_context(viewport=WIDE, locale="en-US")
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.goto(f"{deploy_server}/{path}", wait_until="load")
    page.wait_for_function("!document.querySelector('svg[data-engraving]')", timeout=8000)
    assert page.evaluate("[...document.querySelectorAll('svg.vig__svg')].every(s => s.children.length)")
    # the footer clock's hands were looked for before its drawing was there
    page.wait_for_function("""() => {
        const [h, m] = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Yerevan', hour: '2-digit',
            minute: '2-digit', hourCycle: 'h23' }).format(new Date()).split(':').map(Number);
        const g = document.querySelector('.foot .vig__hand[data-side="you"][data-hand="h"]');
        const deg = parseFloat(g.getAttribute('transform').slice(7));
        return Math.abs(deg - (h % 12 + m / 60) * 30) < 1.5;
    }""", timeout=4000)
    assert not errors
    ctx.close()


def test_nothing_moves_when_an_engraving_lands(deploy_server, browser):
    ctx = browser.new_context(viewport=NARROW, locale="en-US", reduced_motion="reduce")
    page = ctx.new_page()
    held = []
    page.route("**/engraving.*.svg", lambda r: held.append(r))
    page.goto(f"{deploy_server}/", wait_until="load")
    boxes = """() => [...document.querySelectorAll('#app .vig, #app .sec')].map(e => {
        const r = e.getBoundingClientRect(); return [Math.round(r.top + scrollY), Math.round(r.height)]; })"""
    page.wait_for_timeout(1500)
    assert held
    before = page.evaluate(boxes)
    for r in held:
        r.continue_()
    page.unroute("**/engraving.*.svg")
    page.wait_for_function("!document.querySelector('#app svg[data-engraving]')", timeout=8000)
    assert page.evaluate(boxes) == before
    ctx.close()

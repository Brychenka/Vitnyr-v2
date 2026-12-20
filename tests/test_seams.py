"""Cheap guards for values that two files must keep equal by hand."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


# --- The four pages share no template, so the shared frame (footer,
# masthead) is kept in step by hand. These catch one
# page quietly falling behind. Each comparison strips only what may
# legitimately differ per page, and says why. ---

PAGES = ["index.html", "english/index.html", "chess/index.html", "climbing/index.html"]


def _block(path, pattern):
    m = re.search(pattern, (ROOT / path).read_text(), re.S)
    assert m, f"{path}: block not found"
    return m.group(0)


def _common(html):
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)          # notes differ, markup must not
    # link targets differ by page (/english/ vs #top, root-relative vs in-page)
    html = re.sub(r'\s(href|data-href-en|data-href-ru)="[^"]*"', "", html)
    # home opens the gallery in place; the other pages link to /#collage
    html = re.sub(r"\sdata-collage-link", "", html)
    return html


def test_footer_is_the_same_on_all_four_pages():
    def norm(path):
        f = _common(_block(path, r"<footer\b.*?</footer>"))
        return re.sub(r"\s+", " ", f).strip()
    base = norm(PAGES[0])
    for path in PAGES[1:] + ["english/test/index.html"]:
        assert norm(path) == base, f"{path}: footer has drifted from index.html's"


def test_masthead_is_the_same_on_all_four_pages():
    def norm(path):
        h = _common(_block(path, r'<header class="masthead">.*?</header>'))
        # the current page is marked; the lockup is named for where it goes
        h = re.sub(r'\saria-current="page"', "", h)
        h = re.sub(r'\saria-label="[^"]*"', "", h)
        return re.sub(r"\s+", " ", h).strip()
    base = norm(PAGES[0])
    # the level test carries the same bar (it shows before and after the questions)
    for path in PAGES[1:] + ["english/test/index.html"]:
        assert norm(path) == base, f"{path}: masthead has drifted from index.html's"


# --- functions/_middleware.js rewrites the <head> of ?lang=ru for crawlers,
# which never run theme.js. It reads the Russian title from <title
# data-head-ru> and writes it into og:title and twitter:title; a page missing
# either side shares an English title from a Russian link. The suite can't
# run the edge function itself, so this checks both ends of the seam. ---

def test_every_page_gives_the_ru_middleware_a_share_title():
    mw = (ROOT / "functions/_middleware.js").read_text()
    for sel in ('meta[property="og:title"]', 'meta[name="twitter:title"]'):
        assert re.search(r"\.on\('" + re.escape(sel) + r"',\s*set\('content',\s*title\)\)", mw), \
            f"middleware no longer writes the Russian title into {sel}"
    pages = PAGES + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "notes").rglob("index.html"))
    for path in pages:
        head = _block(path, r"<head>.*?</head>")
        ru = re.search(r'<title data-head-ru="([^"]+)">', head)
        assert ru and re.search("[а-яё]", ru.group(1), re.I), f"{path}: no Russian <title data-head-ru>"
        for tag in (r'<meta property="og:title" content="[^"]+">', r'<meta name="twitter:title" content="[^"]+">'):
            assert len(re.findall(tag, head)) == 1, f"{path}: expected one {tag}"

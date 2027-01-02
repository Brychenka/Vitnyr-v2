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


def test_the_footer_has_no_year_to_go_stale():
    """It said "© 2026" on every page into 2027 (2027-01-02)."""
    for f in [*ROOT.glob("*.html"), *ROOT.glob("*/index.html"), *ROOT.glob("*/*/index.html")]:
        assert not re.search(r"©\s*20\d\d", f.read_text()), f.relative_to(ROOT)


def test_masthead_is_the_same_on_all_four_pages():
    def norm(path):
        h = _common(_block(path, r'<header class="masthead">.*?</header>'))
        # the current page is marked; the lockup is named for where it goes
        h = re.sub(r'\saria-current="page"', "", h)
        h = re.sub(r'\s(?:aria-label|data-label-ru)="[^"]*"', "", h)
        return re.sub(r"\s+", " ", h).strip()
    base = norm(PAGES[0])
    # the level test carries the same bar (it shows before and after the questions)
    for path in PAGES[1:] + ["english/test/index.html"]:
        assert norm(path) == base, f"{path}: masthead has drifted from index.html's"


# --- tools/build/site.py writes the Russian page's <head> from the English
# one, and Telegram and other link previews read only that: every page needs a
# Russian title to write in and exactly one tag of each kind to write it to. ---

def test_every_page_gives_the_ru_build_a_share_title(deploy):
    pages = PAGES + sorted(str(p.relative_to(ROOT)) for p in (ROOT / "notes").rglob("index.html"))
    for path in pages:
        head = _block(path, r"<head>.*?</head>")
        ru = re.search(r'<title data-head-ru="([^"]+)">', head)
        assert ru and re.search("[а-яё]", ru.group(1), re.I), f"{path}: no Russian <title data-head-ru>"
        for tag in (r'<meta property="og:title" content="[^"]+">', r'<meta name="twitter:title" content="[^"]+">'):
            assert len(re.findall(tag, head)) == 1, f"{path}: expected one {tag}"
        built = (deploy / "dist/_ru" / path).read_text(encoding="utf-8")
        for tag in ('<meta property="og:title" content="', '<meta name="twitter:title" content="'):
            assert f'{tag}{ru.group(1)}"' in built, f"{path}: the Russian page shares another title"

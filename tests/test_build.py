"""The deploy build (build.sh, tools/build/site.py): what it does to the pages
on their way to the live site. How they are served is test_one_language.py's."""

import gzip
import hashlib
import re

import pytest

from conftest import NARROW, WIDE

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

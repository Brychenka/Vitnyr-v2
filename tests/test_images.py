"""The photos as WebP (G5, 2026-12-08): tools/images/webp.py encodes a WebP
beside each JPEG where it is clearly smaller, and wraps each photo's <img> in
a <picture> whose WebP <source> carries the same widths and sizes. The JPEG
stays as the fallback; <picture> is display: contents, so layout is the
img's alone."""

import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow
from test_collage_lightbox import _open_collage, _open_photo

PAGES = ["index.html", "english/index.html", "chess/index.html", "climbing/index.html"]
NOTES = sorted(p.relative_to(REPO_ROOT).as_posix() for p in (REPO_ROOT / "notes").glob("**/index.html"))
PHOTO_DIRS = ["assets/collage", "assets/portrait"]


def _file(url):
    return REPO_ROOT / url.lstrip("/")


def _entries(srcset):
    return [e.split() for e in srcset.split(",")]


def test_every_webp_has_its_jpeg():
    for d in PHOTO_DIRS:
        for webp in (REPO_ROOT / d).glob("*.webp"):
            assert webp.with_suffix(".jpg").exists(), webp.name


@pytest.mark.parametrize("page", PAGES + NOTES)
def test_photos_with_a_webp_are_wrapped_in_a_picture(page):
    html = (REPO_ROOT / page).read_text(encoding="utf-8")
    pictures = re.findall(r'<picture><source type="image/webp" ([^>]*)>(<img\b[^>]*>)</picture>', html)
    wrapped = {img for _, img in pictures}
    for img in re.findall(r"<img\b[^>]*>", html):
        m = re.search(r'\s(?:data-)?srcset="([^"]*)"', img)
        if not m:
            continue
        has_webp = any(_file(e[0]).with_suffix(".webp").exists()
                       for e in _entries(m.group(1)) if e[0].endswith((".jpg", ".png")))
        assert (img in wrapped) == has_webp, img[:120]
    for source, img in pictures:
        attr = "data-srcset" if "data-srcset=" in img else "srcset"
        src_set = re.search(rf'{attr}="([^"]*)"', source).group(1)
        img_set = re.search(rf'\s{attr}="([^"]*)"', img).group(1)
        # same widths in the same order; every file exists
        assert [e[1] for e in _entries(src_set)] == [e[1] for e in _entries(img_set)]
        for e in _entries(src_set):
            assert _file(e[0]).exists(), e[0]
        assert re.search(r'sizes="([^"]*)"', source).group(1) == re.search(r'\ssizes="([^"]*)"', img).group(1)


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_the_hero_photo_loads_as_webp(open_site, path):
    page, _ = open_site(path=path, viewport=NARROW)
    src = page.evaluate("document.querySelector('.page-hero__photo img').currentSrc")
    assert src.endswith(".webp"), src


@pytest.mark.parametrize("path", ["", "english/", "chess/"])
def test_the_picture_adds_no_box(open_site, path):
    """<picture> is display: contents and its <source> display: none, so the
    img lays out exactly as before. Chrome gives a bare <source> a box, which
    took a cell in the home strip's grid until it was hidden (2026-12-08)."""
    page, _ = open_site(path=path, viewport=NARROW)
    assert page.evaluate("""[...document.querySelectorAll('picture')].every(p =>
        getComputedStyle(p).display === 'contents'
        && getComputedStyle(p.querySelector('source')).display === 'none')""")
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("viewport", [NARROW, WIDE])
def test_the_home_strip_is_one_row_in_order(open_site, viewport):
    page, _ = open_site(viewport=viewport)
    boxes = page.evaluate("""[...document.querySelectorAll('.proof__strip img')]
        .map(i => i.getBoundingClientRect()).filter(r => r.width > 0)
        .map(r => [Math.round(r.x), Math.round(r.y)])""")
    assert len({y for _, y in boxes}) == 1, boxes
    assert [x for x, _ in boxes] == sorted(x for x, _ in boxes), boxes


@pytest.mark.parametrize("viewport", [NARROW, WIDE, {"width": 1920, "height": 1080}])
def test_the_home_strip_is_three_photos_edge_to_edge(open_site, viewport):
    page, _ = open_site(viewport=viewport)
    boxes = page.evaluate("""[...document.querySelectorAll('.proof__strip img')]
        .map(i => i.getBoundingClientRect()).map(r => [r.left, r.right])""")
    assert len(boxes) == 3
    assert abs(boxes[0][0]) < 1 and abs(boxes[-1][1] - viewport["width"]) < 1, boxes
    assert not horizontal_overflow(page)


def test_the_home_strip_is_never_taller_than_the_screen(open_site):
    page, _ = open_site(viewport={"width": 1920, "height": 700})
    strip = page.evaluate("document.querySelector('.proof__strip').getBoundingClientRect().height")
    head = page.evaluate("document.querySelector('.masthead').getBoundingClientRect().height")
    assert strip <= 700 - head + 1, (strip, head)


def test_the_photo_view_and_lightbox_use_webp(open_site):
    page, _ = open_site()
    _open_collage(page)
    assert page.evaluate("document.querySelectorAll('#collage source[data-srcset]').length") == 0
    page.wait_for_function(
        "document.querySelector('#collage .collage__fig img').currentSrc !== ''", timeout=5000)
    assert page.evaluate("document.querySelector('#collage .collage__fig img').currentSrc").endswith(".webp")
    _open_photo(page, 0)
    big = page.evaluate("document.querySelector('.lightbox__img').srcset")
    assert ".webp" in big and ".jpg" not in big, big


def test_a_retina_laptop_gets_a_portrait_that_is_sharp_enough(browser, site_url):
    """At 1440 the box is 340px, 680 on a 2x screen: Chrome took the 600 until
    there was a 720 (2026-12-22). At 1280 it is 320px, and the 600 is within 7%."""
    for width, file in ((1280, "igor-600.webp"), (1440, "igor-720.webp")):
        ctx = browser.new_context(viewport={"width": width, "height": 900}, device_scale_factor=2)
        page = ctx.new_page()
        page.goto(site_url + "/", wait_until="networkidle")
        src = page.evaluate("[...document.querySelectorAll('.hero__portrait img')].find(i => i.offsetParent).currentSrc")
        ctx.close()
        assert src.endswith(file), (width, src)

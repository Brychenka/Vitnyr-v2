"""The photo drawn as an engraving that closes the method section on each
discipline page (2026-12-24): tools/engraving/photo.py draws it in each
theme's own ink, and only the theme on screen may download."""

import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow

PLATES = {"english/": "article", "chess/": "park-board", "climbing/": "climb"}

SHOWN = """() => [...document.querySelectorAll('.engraved img')]
    .filter(i => i.offsetParent)
    .map(i => ({ src: i.currentSrc.split('/').pop(), h: i.getBoundingClientRect().height,
                 left: i.getBoundingClientRect().left, w: i.getBoundingClientRect().width,
                 loaded: i.complete && i.naturalWidth > 0 }))"""


@pytest.mark.parametrize("path", PLATES)
def test_every_plate_exists_is_lazy_and_has_words(path):
    html = (REPO_ROOT / path / "index.html").read_text(encoding="utf-8")
    block = re.search(r'<figure class="engraved.*?</figure>', html, re.S).group(0)
    files = re.findall(r'(?:src|srcset)="/(assets/engraved/[^"]+)"', block)
    assert len(files) == 4
    for f in files:
        assert (REPO_ROOT / f).exists(), f
    imgs = re.findall(r"<img\b[^>]*>", block)
    assert len(imgs) == 2
    for img in imgs:
        assert 'loading="lazy"' in img
        assert re.search(r'alt="[^"]{20,}"', img)


@pytest.mark.parametrize("theme,ink", [("light", "cream"), ("dark", "charcoal")])
@pytest.mark.parametrize("viewport,size", [(NARROW, "phone"), (WIDE, "wide")])
@pytest.mark.parametrize("path", PLATES)
def test_one_plate_downloads_and_fits_the_screen(open_site, path, viewport, size, theme, ink):
    page, _ = open_site(path=path, viewport=viewport, theme=theme)
    page.evaluate("document.querySelector('.engraved').scrollIntoView()")
    name = f"{PLATES[path]}-{size}-{ink}-"
    page.wait_for_function(
        "() => [...document.querySelectorAll('.engraved img')].some(i => i.offsetParent && i.complete && i.naturalWidth)")
    shown = page.evaluate(SHOWN)
    assert len(shown) == 1 and shown[0]["src"].startswith(name), shown
    fetched = page.evaluate(
        "performance.getEntriesByType('resource').map(r => r.name).filter(n => n.includes('/assets/engraved/'))")
    assert all(name in f for f in fetched), fetched
    # edge to edge, and no taller than the screen under the masthead
    inner = page.evaluate("({ w: document.documentElement.clientWidth, h: innerHeight })")
    assert abs(shown[0]["left"]) <= 1 and abs(shown[0]["w"] - inner["w"]) <= 1
    assert shown[0]["h"] < inner["h"]
    assert not horizontal_overflow(page)

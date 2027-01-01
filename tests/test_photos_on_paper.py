"""On cream, a photo's white is the page's cream (2026-12-24): every inline
black-and-white photo is multiplied into its frame's --bg. Charcoal doesn't
blend, and the lightbox shows the photo itself."""
import base64

import pytest

CREAM = [0xEF, 0xEB, 0xE3]

BRIGHTEST = """async (b64) => {
  const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
  const c = new OffscreenCanvas(img.width, img.height), x = c.getContext('2d');
  x.drawImage(img, 0, 0);
  const d = x.getImageData(0, 0, img.width, img.height).data, m = [0, 0, 0];
  for (let k = 0; k < d.length; k += 4) for (let j = 0; j < 3; j++) m[j] = Math.max(m[j], d[k + j]);
  return m;
}"""

PAGES = [
    ("", ".proof__strip"),
    ("english/", ".page-hero__photo .collage__slot"),
    ("chess/", ".page-hero__photo .collage__slot"),
    ("climbing/", ".page-hero__photo .collage__slot"),
]


def _brightest(page, locator):
    shot = base64.b64encode(locator.screenshot()).decode()
    return page.evaluate(BRIGHTEST, shot)


def _loaded(page, sel):
    page.locator(sel).first.scroll_into_view_if_needed()
    page.wait_for_function(
        """sel => [...document.querySelectorAll(sel + ' img')]
             .filter(i => i.offsetParent).every(i => i.complete && i.naturalWidth)""",
        arg=sel,
    )


@pytest.mark.parametrize("path,sel", PAGES)
def test_a_photo_is_never_whiter_than_the_cream_page(open_site, path, sel):
    page, _ = open_site(path=path, theme="light", reduced_motion=True)
    _loaded(page, sel)
    assert _brightest(page, page.locator(sel).first) == CREAM


@pytest.mark.parametrize("path,sel", PAGES)
def test_charcoal_does_not_blend(open_site, path, sel):
    """A multiply into charcoal would turn the photo black."""
    page, _ = open_site(path=path, theme="dark", reduced_motion=True)
    _loaded(page, sel)
    # the climbing photo is printed dimmer there on purpose (below)
    floor = 220 if path == "climbing/" else 240
    assert min(_brightest(page, page.locator(sel).first)) > floor


def test_the_climbing_photo_is_dimmer_on_charcoal_only(open_site):
    """Igor, 2026-12-27: its white wall outshone the headline."""
    look = "getComputedStyle(document.querySelector('.page-hero__photo img')).filter"
    seen = {(p, t): open_site(path=p, theme=t)[0].evaluate(look)
            for p in ("chess/", "climbing/") for t in ("light", "dark")}
    assert seen["climbing/", "light"] == seen["chess/", "light"]
    assert seen["climbing/", "dark"] == "grayscale(1) contrast(1.08) brightness(0.9)"


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_the_bench_photo_keeps_its_lighter_print_when_opened(open_site, theme):
    """Igor, 2026-12-27: the first photo is printed lighter than the others.
    Enlarged with the common filter it would darken as it grows, and the next
    photo must not inherit its print."""
    page, _ = open_site(theme=theme, reduced_motion=True, hash="#collage")
    look = "s => getComputedStyle(document.querySelector(s)).filter"
    tile = page.evaluate(look, ".collage__slot img")
    assert "brightness(1.45)" in tile
    page.locator(".collage__trigger").first.click()
    page.wait_for_selector(".lightbox:not([hidden])")
    page.mouse.move(2, 2)   # under the pointer the photo is in colour
    page.wait_for_timeout(800)
    assert page.evaluate(look, ".lightbox__img") == tile
    page.keyboard.press("ArrowRight")
    page.wait_for_timeout(800)
    assert "1.45" not in page.evaluate(look, ".lightbox__img")


def test_every_blended_photo_has_its_own_paper(open_site):
    """The photo blends into its frame, which must be opaque and isolated:
    blended into the page instead, it shows raw white while a reveal or a View
    Transition runs, then snaps to cream."""
    page, _ = open_site(theme="light")
    bad = page.evaluate(
        """() => [...document.querySelectorAll('img')]
          .filter(i => getComputedStyle(i).mixBlendMode !== 'normal')
          .filter(i => {
            const f = i.closest('.collage__slot, .proof__strip');
            if (!f) return true;
            const s = getComputedStyle(f);
            return s.isolation !== 'isolate' || s.backgroundColor !== getComputedStyle(document.body).backgroundColor;
          }).map(i => i.currentSrc || i.dataset.src)"""
    )
    assert bad == []


def test_the_lightbox_photo_is_not_blended(open_site):
    page, _ = open_site(theme="light", reduced_motion=True, hash="#collage")
    page.locator(".collage__trigger").first.click()
    page.wait_for_selector(".lightbox:not([hidden])")
    assert page.evaluate(
        "getComputedStyle(document.querySelector('.lightbox__img')).mixBlendMode"
    ) == "normal"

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
    assert min(_brightest(page, page.locator(sel).first)) > 240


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

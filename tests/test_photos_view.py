"""The photo view as chapters (2026-12-06, feature/photos-view).

The opening carries the still-life plate and a count; each group is a
chapter (a head pinned on the left from 1024px, one 3:2 lead, then rows);
below 600px the photos after the lead are a two-across contact sheet of
squares; every caption starts with a plate number 01-15, the lightbox's
order; the view ends on the home page's three doors. The lightbox's count
sits with the caption under the photo, a touch swipe moves or closes it, and
the site's masthead stays on screen above it all. See BUILD-NOTES "The photo view as
chapters"."""

import pytest

from conftest import NARROW, WIDE
from test_collage import COLLAGE_IMAGES


def _open_view(open_site, **kw):
    page, ctx = open_site(hash="#collage", reduced_motion=True, **kw)
    page.wait_for_function(
        "document.documentElement.classList.contains('collage-open')", timeout=3000
    )
    page.wait_for_timeout(300)
    return page


def _scroll_to(page, selector, offset=300):
    page.evaluate(
        """([sel, off]) => { const v = document.getElementById('collage');
             const el = document.querySelector(sel);
             v.scrollTop += el.getBoundingClientRect().top - off; }""",
        [selector, offset],
    )
    page.wait_for_timeout(250)


def _open_photo(page, nth):
    page.locator("#collage .collage__trigger").nth(nth).click()
    page.wait_for_function(
        "() => { const b = document.querySelector('.lightbox'); return b && !b.hidden"
        " && !document.querySelector('.lightbox__img').style.viewTransitionName; }",
        timeout=3000,
    )
    page.wait_for_timeout(100)


# --- the opening and the ending -------------------------------------------

def test_opening_has_the_still_life_and_a_count(open_site):
    page = _open_view(open_site)
    plate = page.locator("#collage .view__open .vig--still-life")
    assert plate.get_attribute("aria-hidden") == "true"
    assert plate.locator("svg").count() == 1
    assert plate.bounding_box()["height"] > 100
    assert page.locator("#collage .view__count").inner_text() == f"{COLLAGE_IMAGES} photographs"


@pytest.mark.parametrize("lang,names", [
    ("en", ["English", "Chess", "Climbing"]),
    ("ru", ["Английский", "Шахматы", "Скалолазание"]),
])
def test_view_ends_on_the_three_doors(open_site, lang, names):
    page = _open_view(open_site, lang=lang)
    links = page.locator("#collage .view__end .view__doors a")
    assert links.count() == 3
    assert [links.nth(i).get_attribute("href") for i in range(3)] == ["/english/", "/chess/", "/climbing/"]
    assert [links.nth(i).locator(".view__door-name").inner_text() for i in range(3)] == names
    # the end is the view's last block, after the climbing chapter
    assert page.evaluate(
        "() => document.querySelector('#collage-main').lastElementChild.classList.contains('view__end')"
    )


# --- plate numbers and the lightbox count ----------------------------------

def test_lightbox_count_matches_the_plate_number(open_site):
    page = _open_view(open_site)
    for nth in (0, 4, 14):
        no = page.locator("#collage .collage__fig").nth(nth).locator(".fig__no").inner_text()
        _open_photo(page, nth)
        assert page.locator(".lightbox__count").inner_text() == f"{no} / {COLLAGE_IMAGES}"
        page.keyboard.press("Escape")


def test_plate_number_is_not_read_as_part_of_the_tile_name(open_site):
    page = _open_view(open_site)
    assert page.locator("#collage .fig__no").first.get_attribute("aria-hidden") == "true"


# --- chapters from 1024px ----------------------------------------------------

@pytest.mark.parametrize("width", [1024, 1280, 1600])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_chapter_head_and_photos_sit_side_by_side(open_site, width, lang):
    page = _open_view(open_site, lang=lang, viewport={"width": width, "height": 900})
    for key in ("en", "chess", "climb"):
        head, photos = page.evaluate(
            """(key) => { const g = document.getElementById('collage-' + key).closest('.view__group');
                 const r = el => { const b = el.getBoundingClientRect(); return [b.left, b.right]; };
                 return [r(g.querySelector('.view__head')), r(g.querySelector('.view__photos'))]; }""",
            key,
        )
        assert head[1] <= photos[0] - 30, (key, head, photos)


def test_chapter_head_stays_pinned_while_its_photos_scroll(open_site):
    page = _open_view(open_site, viewport=WIDE)
    _scroll_to(page, "#collage-chess", 40)   # past the pin line: the head has stuck
    top = lambda: page.evaluate(
        "document.getElementById('collage-chess').closest('.view__head').getBoundingClientRect().top")
    photo = lambda: page.evaluate(
        "document.getElementById('collage-chess').closest('.view__group')"
        ".querySelector('.collage__fig--lead').getBoundingClientRect().top")
    t0, p0 = top(), photo()
    page.evaluate("document.getElementById('collage').scrollTop += 400")
    page.wait_for_timeout(200)
    assert abs(top() - t0) < 1
    assert photo() < p0 - 300


def test_heads_stack_above_their_photos_below_1024px(open_site):
    page = _open_view(open_site, viewport={"width": 1023, "height": 900})
    head_bottom, photos_top = page.evaluate(
        """() => { const g = document.querySelector('#collage .view__group');
             return [g.querySelector('.view__head').getBoundingClientRect().bottom,
                     g.querySelector('.view__photos').getBoundingClientRect().top]; }"""
    )
    assert head_bottom <= photos_top + 1


# --- the phone contact sheet ---------------------------------------------------

def test_phone_contact_sheet_squares_two_across(open_site):
    page = _open_view(open_site, viewport=NARROW, has_touch=True)
    tiles = page.evaluate(
        """() => [...document.querySelectorAll('#collage .collage__fig')].map(f => {
             const s = f.querySelector('.collage__slot').getBoundingClientRect();
             return { lead: f.classList.contains('collage__fig--lead'),
                      solo: f.classList.contains('collage__fig--solo'),
                      w: s.width, h: s.height, l: s.left, r: s.right }; })"""
    )
    assert len(tiles) == COLLAGE_IMAGES
    vw = NARROW["width"]
    for t in tiles:
        if t["lead"]:
            # out to the screen edges
            assert t["l"] <= 0.5 and t["r"] >= vw - 0.5, t
        elif t["solo"]:
            assert t["w"] > vw * 0.8, t
        else:
            assert abs(t["w"] - t["h"]) <= 1, t
            assert t["w"] < vw / 2, t


def test_phone_view_is_much_shorter_than_one_column(open_site):
    page = _open_view(open_site, viewport=NARROW, has_touch=True)
    assert page.evaluate("document.getElementById('collage').scrollHeight") <= 5000


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_no_horizontal_overflow_in_the_view_at_375(open_site, lang):
    page = _open_view(open_site, viewport=NARROW, has_touch=True, lang=lang)
    assert page.evaluate(
        "() => { const v = document.getElementById('collage'); return v.scrollWidth - v.clientWidth; }"
    ) <= 1


def test_squares_open_whole_in_the_lightbox(open_site):
    page = _open_view(open_site, viewport=NARROW, has_touch=True)
    _open_photo(page, 11)   # the 9:16 harness frame, a square on the sheet
    ratio, natural = page.evaluate(
        """() => { const i = document.querySelector('.lightbox__img'); const r = i.getBoundingClientRect();
             return [r.width / r.height, i.naturalWidth / i.naturalHeight]; }"""
    )
    assert abs(ratio - natural) < 0.02


# --- the lightbox's caption row and swipe --------------------------------------

@pytest.mark.parametrize("viewport", [NARROW, WIDE])
def test_lightbox_caption_and_count_sit_right_under_the_photo(open_site, viewport):
    page = _open_view(open_site, viewport=viewport, has_touch=viewport is NARROW)
    for nth in (1, 11):   # a 4:5 and the 9:16, the tallest
        _open_photo(page, nth)
        img, meta, count = page.evaluate(
            """() => ['.lightbox__img', '.lightbox__meta', '.lightbox__count'].map(s => {
                 const r = document.querySelector(s).getBoundingClientRect();
                 return { top: r.top, bottom: r.bottom }; })"""
        )
        assert 0 <= meta["top"] - img["bottom"] <= 40, (img, meta)
        assert count["top"] >= img["bottom"], (img, count)
        assert meta["bottom"] <= viewport["height"]
        page.keyboard.press("Escape")


def _swipe(page, dx, dy, kind="touch"):
    page.evaluate(
        """([dx, dy, kind]) => { const b = document.querySelector('.lightbox');
             const o = { bubbles: true, pointerType: kind, pointerId: 7, isPrimary: true };
             b.dispatchEvent(new PointerEvent('pointerdown', { ...o, clientX: 180, clientY: 400 }));
             b.dispatchEvent(new PointerEvent('pointerup', { ...o, clientX: 180 + dx, clientY: 400 + dy })); }""",
        [dx, dy, kind],
    )
    page.wait_for_timeout(100)


def test_touch_swipe_moves_and_closes_the_lightbox(open_site):
    page = _open_view(open_site, viewport=NARROW, has_touch=True)
    _open_photo(page, 0)
    count = page.locator(".lightbox__count")
    _swipe(page, -90, 10)
    assert count.inner_text() == f"02 / {COLLAGE_IMAGES}"
    _swipe(page, 90, -8)
    assert count.inner_text() == f"01 / {COLLAGE_IMAGES}"
    _swipe(page, 20, 15)   # too short: nothing
    assert count.inner_text() == f"01 / {COLLAGE_IMAGES}"
    _swipe(page, 5, 140)   # down: close
    assert page.evaluate("document.querySelector('.lightbox').hidden")


def test_a_mouse_drag_is_not_a_swipe(open_site):
    page = _open_view(open_site)
    _open_photo(page, 0)
    _swipe(page, -200, 0, kind="mouse")
    assert page.locator(".lightbox__count").inner_text() == f"01 / {COLLAGE_IMAGES}"


# --- the photo grows out of its tile ---------------------------------------------

def test_photo_growth_releases_its_transition_names(open_site):
    page, _ = open_site(hash="#collage")
    page.wait_for_function("document.documentElement.classList.contains('collage-open')", timeout=3000)
    page.wait_for_timeout(800)
    page.locator("#collage .collage__trigger").nth(4).click()
    page.wait_for_function(
        "() => !document.querySelector('.lightbox').hidden"
        " && document.activeElement === document.querySelector('.lightbox')", timeout=3000)
    page.wait_for_timeout(900)
    assert page.evaluate(
        "() => [...document.querySelectorAll('#collage img')].every(i => !i.style.viewTransitionName)"
    )


# --- the bar: the site's own masthead, not a copy ---------------------------------
# Until 2026-12-15 the view had a bar of its own: no wordmark, no Notes, no
# "message me", and three icons that scrolled to the photo groups while the
# same icons on every other page open the discipline pages.

GROUPS = [("en", "collage-en"), ("chess", "collage-chess"), ("climb", "collage-climb")]
BOXES = """() => [...document.querySelectorAll('.masthead .lockup, .masthead .tool, .masthead .tools__label, .masthead .tools__hint')]
    .filter(e => e.offsetParent).map(e => { const r = e.getBoundingClientRect();
        return [e.className, Math.round(r.x), Math.round(r.y), Math.round(r.width)]; })"""


@pytest.mark.parametrize("width", [375, 820, 1000, 1280, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_bar_does_not_move_when_the_photos_open(open_site, width, lang):
    page, _ = open_site(viewport={"width": width, "height": 800}, lang=lang, reduced_motion=True, has_touch=width < 900)
    home = page.evaluate(BOXES)
    page.evaluate("location.hash = 'collage'")
    page.wait_for_selector("html.collage-open")
    assert page.evaluate(BOXES) == home
    assert page.locator("header, .view__bar").count() == 1
    hit = page.evaluate("""() => { const r = document.querySelector('.masthead .lockup').getBoundingClientRect();
        return !!document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2).closest('.lockup'); }""")
    assert hit, "the view covers the bar"


def test_photos_is_the_current_page_while_it_is_open(open_site):
    page, _ = open_site(reduced_motion=True)
    link = page.locator(".masthead .tools__photos")
    shown = lambda: link.locator(".tool__now").evaluate("e => getComputedStyle(e).display") == "block"
    assert link.get_attribute("aria-current") is None and not shown()
    link.click()
    assert link.get_attribute("aria-current") == "page" and shown()
    page.keyboard.press("Escape")
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    assert link.get_attribute("aria-current") is None and not shown()


@pytest.mark.parametrize("i,path", [(0, "/english/"), (1, "/chess/"), (2, "/climbing/")])
def test_the_icons_open_the_discipline_pages_from_the_photos(open_site, i, path):
    page, _ = open_site(hash="#collage")
    page.locator(".masthead .tool--icon[href]").nth(i).click()
    page.wait_for_url("**" + path)


def test_message_me_leaves_the_photos_for_the_contact_section(open_site):
    page, _ = open_site(hash="#collage")
    page.locator(".masthead .tools__hint").click()
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    page.wait_for_timeout(900)
    top, bar = page.evaluate("""() => [document.querySelector('#contact').getBoundingClientRect().top,
        document.querySelector('.masthead').getBoundingClientRect().bottom]""")
    assert abs(top - bar) < 12, (top, bar)
    assert page.url.endswith("#contact")
    assert page.evaluate("document.activeElement.id") == "contact"
    page.go_back()
    page.wait_for_selector("html.collage-open")


def test_the_mark_goes_to_the_top_of_home(open_site):
    page, _ = open_site()
    page.evaluate("window.__lenis.scrollTo(1500, {immediate: true})")
    page.locator("[data-collage-link]").first.click()
    page.wait_for_selector("html.collage-open")
    page.wait_for_timeout(700)
    page.locator(".masthead .lockup").click()
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    page.wait_for_timeout(300)
    assert page.evaluate("window.__lenis.scroll") < 5
    assert "is-scrolled" not in page.locator("html").get_attribute("class")


def test_the_name_goes_home_when_the_photos_were_opened_from_another_page(open_site):
    """Not "back": from the English page, browser history says English."""
    page, _ = open_site(path="english/")
    page.locator(".masthead .tools__photos").click()
    page.wait_for_selector("html.collage-open")
    page.wait_for_timeout(700)
    page.locator("[data-view-home]").click()
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    assert page.evaluate("location.pathname") == "/"
    assert page.locator(".hero--home").is_visible()


def test_the_bar_gets_its_ground_and_hairline_from_the_photos_scroll(open_site):
    page = _open_view(open_site, viewport=WIDE)
    cls = lambda: page.locator("html").get_attribute("class")
    prog = lambda: float(page.evaluate("document.querySelector('.progress').style.getPropertyValue('--progress')"))
    assert "is-scrolled" not in cls() and prog() == 0
    page.evaluate("document.getElementById('collage').scrollTop = 1500")
    page.wait_for_timeout(200)
    assert "is-scrolled" in cls() and 0 < prog() < 1
    page.evaluate("document.getElementById('collage').scrollTop = 1e6")
    page.wait_for_timeout(200)
    assert prog() == 1 and "past-origin" in cls()


def test_the_phone_bar_steps_aside_in_the_photos_too(open_site):
    page = _open_view(open_site, viewport=NARROW, has_touch=True)
    hidden = lambda: "mast-hidden" in page.locator("html").get_attribute("class")
    assert not hidden()
    page.evaluate("document.activeElement.blur()")
    for y in (200, 500, 900):
        page.evaluate(f"document.getElementById('collage').scrollTop = {y}"); page.wait_for_timeout(60)
    assert hidden()
    page.evaluate("document.getElementById('collage').scrollTop = 700"); page.wait_for_timeout(60)
    assert not hidden()


def test_browser_back_with_a_photo_enlarged_leaves_both(open_site):
    """The bar was left inert: Back closed the view but not the photo in it."""
    page, _ = open_site()
    page.locator("[data-collage-link]").first.click()
    page.wait_for_selector("html.collage-open")
    page.wait_for_timeout(700)
    page.locator(".collage__trigger").first.click()
    page.wait_for_selector("html.lightbox-open")
    page.wait_for_timeout(700)
    page.go_back()
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    assert not page.evaluate("document.documentElement.classList.contains('lightbox-open')")
    assert page.evaluate("document.querySelector('.masthead').inert") is False


def test_an_enlarged_photo_covers_the_bar(open_site):
    page, _ = open_site(hash="#collage", reduced_motion=True)
    page.locator(".collage__trigger").first.click()
    page.wait_for_selector("html.lightbox-open")
    assert page.evaluate("""() => { const r = document.querySelector('.masthead .lockup').getBoundingClientRect();
        return !!document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2).closest('.lightbox'); }""")


# --- the contents line --------------------------------------------------------------

@pytest.mark.parametrize("lang,text", [("en", "English 3 Chess 6 Climbing 6"), ("ru", "Английский 3 Шахматы 6 Скалолазание 6")])
def test_the_contents_line_counts_each_group(open_site, lang, text):
    page = _open_view(open_site, lang=lang)
    assert " ".join(page.locator("#collage .toc").inner_text().split()) == text
    counts = page.evaluate("[...document.querySelectorAll('#collage .toc__n')].map(e => +e.textContent)")
    real = page.evaluate("[...document.querySelectorAll('#collage .view__group')].map(g => g.querySelectorAll('figure').length)")
    assert counts == real and sum(counts) == COLLAGE_IMAGES


@pytest.mark.parametrize("key,heading", GROUPS)
@pytest.mark.parametrize("viewport,touch", [(WIDE, False), (NARROW, True)])
def test_the_contents_line_jumps_to_a_group(open_site, key, heading, viewport, touch):
    page, _ = open_site(hash="#collage", viewport=viewport, has_touch=touch)
    page.wait_for_function("document.activeElement && document.activeElement.id === 'collage-title'")
    page.locator(f'#collage [data-collage-jump="{key}"]').click()
    page.wait_for_function("id => document.activeElement && document.activeElement.id === id", arg=heading)
    page.wait_for_timeout(1300)
    assert page.url.endswith("#collage")
    label, bar = page.evaluate("""id => [document.getElementById(id).closest('.view__group').querySelector('.label').getBoundingClientRect().top,
        document.querySelector('.masthead').getBoundingClientRect().bottom]""", heading)
    assert 0 <= label - bar < 70, (label, bar)


def test_the_group_glyphs_match_the_mastheads(open_site):
    page, _ = open_site(hash="#collage")
    w = page.evaluate("""() => [...document.querySelector('#collage-chess').closest('.view__group').querySelectorAll('.label--glyph rect')]
        .map(r => r.getAttribute('width'))""")
    assert w == ["7.5"] * 4

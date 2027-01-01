"""The reviews row (home, English and climbing) can be taken by hand: a sideways trackpad
swipe, a drag, the two arrows. It rests after that, then drifts on."""

import pytest

BAND = ".voices__band"


def _open(open_site, path="", **kw):
    page, _ = open_site(path=path, **kw)
    page.wait_for_selector(".voices__list.is-clone", state="attached")
    page.evaluate("document.querySelector('.voices__band').scrollIntoView({block: 'center', behavior: 'instant'})")
    page.wait_for_timeout(900)
    return page


def _x(page):
    return page.evaluate("new DOMMatrix(getComputedStyle(document.querySelector('.voices__track')).transform).m41")


def _loop(page):
    return page.evaluate("""() => document.querySelector('.voices__list.is-clone').offsetLeft
        - document.querySelector('.voices__list').offsetLeft""")


def _moved(a, b, loop):
    """The way from a to b, the short way round the loop."""
    return (b - a + loop / 2) % loop - loop / 2


def _hold(page):
    """The pointer over the row, and the drift eased out."""
    box = page.locator(BAND).bounding_box()
    page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
    page.wait_for_timeout(2500)
    return box


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
def test_a_sideways_swipe_moves_the_row_and_not_the_page(open_site, path):
    page = _open(open_site, path)
    _hold(page)
    loop, x, y = _loop(page), _x(page), page.evaluate("scrollY")
    for _ in range(10):
        page.mouse.wheel(40, 6)          # a little slant, as hands have
    page.wait_for_timeout(300)
    assert abs(_moved(x, _x(page), loop) + 400) < 12
    assert abs(page.evaluate("scrollY") - y) < 2


def test_up_and_down_over_the_row_still_scrolls_the_page(open_site):
    page = _open(open_site)
    _hold(page)
    y = page.evaluate("scrollY")
    page.mouse.wheel(3, 300)
    page.wait_for_timeout(1500)
    assert page.evaluate("scrollY") > y + 200


def test_the_row_can_be_dragged_and_has_no_end(open_site):
    page = _open(open_site)
    box = _hold(page)
    loop, x = _loop(page), _x(page)
    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    page.mouse.down()
    page.mouse.move(cx + 300, cy, steps=10)
    page.wait_for_timeout(200)           # the hand stops, so no throw
    page.mouse.up()
    page.wait_for_timeout(200)
    assert abs(_moved(x, _x(page), loop) - 300) < 12
    # further than a whole loop to the right: still inside the two copies
    for _ in range(30):
        page.mouse.wheel(-loop / 20, 0)
    page.wait_for_timeout(200)
    assert -loop <= _x(page) <= 0


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
@pytest.mark.parametrize("width", [375, 1280])
def test_the_arrows_bring_a_review_to_the_page_edge(open_site, path, width):
    page = _open(open_site, path, viewport={"width": width, "height": 800})
    off = """() => { const edge = document.querySelector('.voices__foot').getBoundingClientRect().left;
        return Math.min(...[...document.querySelectorAll('.voice__q')].filter(q => q.offsetWidth)
            .map(q => Math.abs(q.getBoundingClientRect().left - edge))); }"""
    nxt, prev = page.locator('.voices__step[data-step="1"]'), page.locator('.voices__step[data-step="-1"]')
    nxt.click()
    page.wait_for_timeout(1800)
    assert page.evaluate(off) < 3
    loop, card = _loop(page), page.evaluate("document.querySelector('.voice').offsetWidth")
    x = _x(page)
    prev.click(); prev.click(); prev.click()           # quick presses add up, over the loop's seam
    page.wait_for_timeout(1800)
    assert abs(_moved(x, _x(page), loop) - (3 * card + loop / 2) % loop + loop / 2) < 4
    assert page.evaluate(off) < 3


def test_the_row_rests_after_a_move_then_drifts_on(open_site):
    page = _open(open_site)
    _hold(page)
    page.mouse.wheel(60, 0)
    page.mouse.move(5, 5)
    page.wait_for_timeout(1500)
    loop, x = _loop(page), _x(page)
    page.wait_for_timeout(1500)
    assert abs(_moved(x, _x(page), loop)) < 1
    page.wait_for_timeout(5000)
    assert _moved(x, _x(page), loop) < -10


def test_reduced_motion_keeps_the_grid_and_no_arrows(open_site):
    page, _ = open_site(reduced_motion=True)
    assert page.locator(".voices__band.is-marquee").count() == 0
    assert not page.locator(".voices__steps").is_visible()


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_arrows_fit_a_phone_and_a_finger(open_site, path, lang):
    page = _open(open_site, path, viewport={"width": 320, "height": 700}, has_touch=True, lang=lang)
    for box in page.locator(".voices__actions > *").evaluate_all(
            "els => els.map(e => { const r = e.getBoundingClientRect(); return [r.left, r.right]; })"):
        assert box[0] >= 0 and box[1] <= 320
    for b in page.locator(".voices__step").all():
        r = b.bounding_box()
        assert round(r["width"], 2) >= 44 and round(r["height"], 2) >= 44
        assert b.inner_text().strip()


# --- 2026-12-30: a translated review shows its original at the press of a switch ---

FLIP = ".voices__list:not(.is-clone) .voice__flip"


def _shown(page, which=":not(.is-clone)", nth=0):
    """The words a reader sees in a card that has a button (innerText leaves out what is hidden)."""
    return page.locator(f".voices__list{which} .has-original").nth(nth).locator(".voice__q").evaluate("e => e.innerText.trim()")


def _cyrillic(text):
    return sum("а" <= c <= "я" for c in text.lower()) > len(text) / 2


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
@pytest.mark.parametrize("reduced", [False, True], ids=["row", "grid"])
def test_the_switch_shows_the_original_and_back(open_site, path, reduced):
    page, _ = open_site(path=path, lang="ru", reduced_motion=reduced)
    flips = page.locator(FLIP)
    assert flips.count() == 7 - page.locator("#said .voice__flip").count()   # the one under the opening isn't in the row
    assert page.locator(".voice:not(.has-original) .voice__tr").count() == 0
    card = page.locator(".voices__list:not(.is-clone) .has-original").first
    height = page.locator(BAND).evaluate("e => e.offsetHeight")
    for original in (True, False):
        flips.first.evaluate("b => b.click()")
        assert _cyrillic(_shown(page)) != original
        assert not original or card.locator(".voice__q p:visible").get_attribute("lang") == "en"
        words = flips.first.locator("span")
        assert [w.replace("\u00a0", " ") for w in words.all_inner_texts()] == ["Перевод с английского", "Оригинал"]
        page.wait_for_function("document.querySelector('.voices__list .has-original .voice__tr').getAnimations({subtree: true}).length === 0")
        lines = words.evaluate_all("els => els.map(e => getComputedStyle(e).borderBottomColor !== 'rgba(0, 0, 0, 0)')")
        assert lines == [not original, original]
        assert flips.first.get_attribute("aria-label").startswith("Оригинал." if original else "Перевод с английского.")
        if not reduced:
            assert _shown(page, ".is-clone") == _shown(page)      # the row's copy turns with it
        assert page.locator(BAND).evaluate("e => e.offsetHeight") == height
        assert _cyrillic(_shown(page, nth=1))                     # only the one pressed


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
def test_english_shows_no_switch(open_site, path):
    page, _ = open_site(path=path, lang="en")
    assert page.locator(".voice__flip:visible").count() == 0


@pytest.mark.parametrize("touch", [False, True], ids=["mouse", "finger"])
def test_the_switch_works_in_the_copy_and_holds_the_row(open_site, touch):
    size = {"width": 375, "height": 780} if touch else {"width": 1280, "height": 800}
    page = _open(open_site, "climbing/", lang="ru", viewport=size, has_touch=touch)
    box = page.locator(BAND).bounding_box()
    page.mouse.move(box["x"] + 100, box["y"] + 100)
    page.mouse.wheel(_x(page) + _loop(page) - 40, 0)              # to the seam: the copy's first card, 40px in
    page.wait_for_timeout(300)
    spot = """() => { for (const b of document.querySelectorAll('.is-clone .voice__flip')) {
        const r = b.getBoundingClientRect(), x = r.left + 30, y = r.top + r.height / 2;
        if (x > 0 && r.right < innerWidth && document.elementFromPoint(x, y)?.closest('.voice__flip') === b) return [x, y]; }
        return null; }"""
    at = page.evaluate(spot)
    assert at, "no switch of the copy on screen"
    (page.touchscreen.tap if touch else page.mouse.click)(*at)
    assert page.locator(".is-clone .is-original").count() == 1
    assert page.locator(".voices__list:not(.is-clone) .is-original").count() == 1
    assert page.evaluate("document.activeElement.closest('.is-clone')") is None
    page.mouse.move(5, 5)
    page.wait_for_timeout(1000)
    x = _x(page)
    page.wait_for_timeout(7500)                                   # longer than the usual rest
    assert abs(_moved(x, _x(page), _loop(page))) < 1


def test_a_drag_that_starts_on_the_switch_only_drags(open_site):
    page = _open(open_site, "climbing/", lang="ru")
    _hold(page)
    box = next(b for b in (f.bounding_box() for f in page.locator(".voices__band .voice__flip").all())
               if 0 < b["x"] and b["x"] + b["width"] < 1000)
    loop, x = _loop(page), _x(page)
    page.mouse.move(box["x"] + 40, box["y"] + box["height"] / 2)
    page.mouse.down()
    page.mouse.move(box["x"] + 190, box["y"] + box["height"] / 2, steps=8)
    page.wait_for_timeout(200)
    page.mouse.up()
    page.wait_for_timeout(200)
    assert _moved(x, _x(page), loop) > 100
    assert page.locator(".is-original").count() == 0


def test_the_keyboard_reaches_every_switch_on_screen(open_site):
    page = _open(open_site, "climbing/", lang="ru")
    page.locator(FLIP).first.evaluate("b => { b.closest('.voices__band').setAttribute('tabindex', '-1'); b.closest('.voices__band').focus(); }")
    for i in range(6):
        page.keyboard.press("Tab")
        page.wait_for_timeout(200)
        at = page.evaluate("""() => { const b = document.activeElement, r = b.getBoundingClientRect();
            return [[...document.querySelectorAll('.voices__list:not(.is-clone) .voice__flip')].indexOf(b), r.left, r.right,
                    document.querySelector('.voices__band').scrollLeft]; }""")
        assert at[0] == i and at[1] >= 0 and at[2] <= 1280 and at[3] == 0, at
    page.keyboard.press("Enter")
    assert not _cyrillic(_shown(page, nth=5))


@pytest.mark.parametrize("path", ["", "english/", "climbing/"])
@pytest.mark.parametrize("width", [320, 375, 700, 1000, 1280])
def test_the_switch_clears_the_quote_mark_and_the_words(open_site, path, width):
    page, _ = open_site(path=path, lang="ru", viewport={"width": width, "height": 800})
    page.evaluate("document.fonts.ready")
    gaps = page.locator(".voices__list:not(.is-clone) .has-original").evaluate_all("""els => els.map(c => {
        const mark = document.createRange(); mark.selectNodeContents(c.querySelector('.voice__glyph'));
        const s = [...c.querySelectorAll('.voice__flip span')].map(e => e.getBoundingClientRect());
        return [Math.min(...s.map(r => r.left)) - mark.getBoundingClientRect().right,
                c.querySelector('.voice__q').getBoundingClientRect().top - Math.max(...s.map(r => r.bottom))]; })""")
    assert len(gaps) == 7 - page.locator("#said .voice__flip").count()
    assert all(side >= 8 and below >= 8 for side, below in gaps), gaps

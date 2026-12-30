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
        assert r["width"] >= 44 and r["height"] >= 44
        assert b.inner_text().strip()

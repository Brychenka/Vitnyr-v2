"""The three mistakes on /chess/ and /climbing/ (2026-12-21): Chess A, "three
decisions", and Climbing A, "one wall, mistake or fix". Markup from
tools/engraving/mistakes_pages.py."""
import re

import pytest

from conftest import NARROW, WIDE, horizontal_overflow

CHESS_IDS = ["specimen-chess-calculation", "specimen-chess-memory", "specimen-chess-tilt"]
CLIMB_IDS = ["specimen-climbing-grip", "specimen-climbing-legs", "specimen-climbing-beta"]


def _shown_fig(row):
    return row.locator(".dec__fig").evaluate_all(
        "els => els.filter(e => getComputedStyle(e).display !== 'none').map(e => e.dataset.for)")


# ---------- chess ----------

@pytest.mark.parametrize("lang", ["en", "ru"])
def test_each_chess_answer_shows_its_board_result_and_why(open_site, lang):
    """Both answers in all three rows: the board, the result with its rule in
    the right ink, the why. The reader can switch; there is no score."""
    page, _ = open_site(viewport=WIDE, path="chess/", lang=lang)
    for sid in CHESS_IDS:
        row = page.locator(f"#{sid}")
        if not row.evaluate("el => el.open"):
            row.locator("summary").click()
        assert _shown_fig(row) == ["0"]
        assert not row.locator(".dec__why").is_visible()
        assert row.locator(".dec__res:visible").count() == 0
        for go, kind, ink in (("1", "wrong", "--ink-specimen"), ("2", "right", "--ink-target"), ("1", "wrong", "--ink-specimen")):
            button = row.locator(f'[data-go="{go}"]')
            button.click()
            assert row.get_attribute("data-state") == go
            assert button.get_attribute("aria-pressed") == "true"
            assert row.locator(f'[data-go]:not([data-go="{go}"])').get_attribute("aria-pressed") == "false"
            assert _shown_fig(row) == [go]
            res = row.locator(".dec__res:visible")
            assert res.count() == 1 and f"dec__res--{kind}" in res.get_attribute("class")
            assert res.locator(f".line-spec.{kind}:visible").inner_text().strip()
            want = page.evaluate(f"getComputedStyle(document.documentElement).getPropertyValue('{ink}').trim()")
            got = res.evaluate("el => getComputedStyle(el).borderLeftColor")
            probe = page.evaluate("c => { const d = document.createElement('i'); d.style.color = c; document.body.append(d);"
                                  " const v = getComputedStyle(d).color; d.remove(); return v; }", want)
            assert got == probe, (sid, kind, got, probe)
            assert row.locator(".dec__why").is_visible()
            assert row.locator(".dec__why .spec__why:visible").inner_text().strip()
            assert row.locator(".res__src a:visible").count() >= 1


def test_the_first_chess_row_is_open_and_only_one_stays_open(open_site):
    page, _ = open_site(viewport=WIDE, path="chess/")
    opened = lambda: page.evaluate(  # noqa: E731
        "[...document.querySelectorAll('.dec')].map(d => d.open)")
    assert opened() == [True, False, False]
    page.locator(f"#{CHESS_IDS[1]} summary").click()
    assert opened() == [False, True, False]
    page.locator(f"#{CHESS_IDS[2]} summary").press("Enter")
    assert opened() == [False, False, True]


def test_chess_rows_read_without_js(open_site):
    """No JS: the buttons hide, both results and the why show, the board stays
    at rest; the rows still open, one at a time, by the browser alone."""
    page, _ = open_site(viewport=WIDE, path="chess/", java_script_enabled=False)
    for sid in CHESS_IDS:
        row = page.locator(f"details#{sid}.spec")
        assert row.count() == 1
        if not row.evaluate("el => el.open"):
            row.locator("summary").click()
        assert row.locator(".dec__answers").is_hidden()
        assert _shown_fig(row) == ["0"]
        assert row.locator(".dec__res:visible").count() == 2
        assert row.locator(".line-spec.wrong:visible").count() == 1
        assert row.locator(".line-spec.right:visible").count() == 1
        assert row.locator(".dec__why .spec__why:visible").inner_text().strip()


def test_each_chess_board_is_described_in_words(open_site):
    """The drawings are aria-hidden, so the position is in text."""
    page, _ = open_site(path="chess/")
    for sid in CHESS_IDS:
        row = page.locator(f"#{sid}")
        assert row.locator(".dec__board").get_attribute("aria-hidden") == "true"
        note = row.locator(".dec__note:not([data-l='ru'])").text_content()
        assert len(note) > 40


@pytest.mark.parametrize("width", [375, 1280])
def test_chess_decision_layout(open_site, width):
    """Phone: question, board, buttons stacked full width. From 700px the
    board sits left of the question and the answers."""
    page, _ = open_site(viewport={"width": width, "height": 900}, path="chess/", has_touch=width < 700)
    row = page.locator(f"#{CHESS_IDS[0]}")
    q, board = row.locator(".dec__q:visible").bounding_box(), row.locator(".dec__board").bounding_box()
    b1, b2 = (row.locator(f'[data-go="{i}"]').bounding_box() for i in ("1", "2"))
    assert b1["height"] >= 44 and b2["height"] >= 44
    if width < 700:
        assert q["y"] + q["height"] <= board["y"] + 1
        assert board["y"] + board["height"] <= b1["y"] + 1
        assert b1["y"] + b1["height"] <= b2["y"] + 1
        assert board["width"] <= 320
    else:
        assert board["x"] + board["width"] < q["x"]
        assert abs(b1["y"] - b2["y"]) < 1
    assert not horizontal_overflow(page)


def test_square_names_are_the_only_digits_in_the_chess_copy(open_site):
    """The section's no-digits rule, with v1's exception: a square name (a
    letter a to h, then 1 to 8) may appear in a decision's copy. Source labels
    carry years and are skipped."""
    for lang in ("en", "ru"):
        page, _ = open_site(path="chess/", lang=lang)
        text = page.evaluate("""() => [...document.querySelectorAll(
            '#specimen .dec__q, #specimen .dec__now, #specimen .dec__note, #specimen .dec__answers, #specimen .res__t')]
            .map(e => e.textContent).join('  ')""")
        assert len(text) > 300
        bare = re.sub(r"[a-h][1-8]", "", text)   # a square, in a name or a move (Rd1, Фg8)
        assert not re.search(r"\d", bare), bare


# ---------- climbing ----------

def test_one_switch_shows_every_rows_mistake_or_fix(open_site):
    """Below 1100px, where only one side fits."""
    page, _ = open_site(viewport={"width": 1000, "height": 900}, path="climbing/")
    wall = page.locator(".rungs")
    assert wall.get_attribute("data-side") == "w"
    for side, shown, hidden in (("r", "rung__r", "rung__w"), ("w", "rung__w", "rung__r")):
        if side == "r":
            page.locator('.flip [data-side="r"]').click()
        else:
            page.locator('.flip [data-side="w"]').click()
        assert wall.get_attribute("data-side") == side
        assert page.locator(f'.flip [data-side="{side}"]').get_attribute("aria-pressed") == "true"
        assert page.locator(f".{shown}:visible").count() == 3
        assert page.locator(f".{hidden}:visible").count() == 0
        # the other side's sentence stays in the DOM, out of sight
        say_shown = ".rung__say--w" if side == "w" else ".rung__say--r"
        say_hidden = ".rung__say--r" if side == "w" else ".rung__say--w"
        assert page.locator(f"{say_shown}").first.bounding_box()["width"] > 100
        assert page.locator(f"{say_hidden}").first.bounding_box()["width"] <= 1
        assert page.locator(f"{say_hidden} .line-spec:not([data-l='ru'])").first.text_content().strip()


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [1100, 1440])
def test_the_wall_has_two_faces_on_a_wide_screen(open_site, width, lang):
    """From 1100px the mistake stands left of the wall and the fix right of
    it, both drawn and both in words, and the switch is gone."""
    page, _ = open_site(viewport={"width": width, "height": 900}, path="climbing/", lang=lang)
    assert page.locator(".flip").is_hidden()
    assert page.locator(".rungs__head:visible").count() == 2
    assert page.locator(".rung__r:visible").count() == 0
    for sid in CLIMB_IDS:
        row = page.locator(f"#{sid}")
        box = lambda sel: row.locator(sel).first.bounding_box()  # noqa: E731
        wall = box(".rung__row .rung__wall")
        order = [box(".line-spec.wrong:visible"), box(".rung__w"), wall, box(".rung__m"), box(".line-spec.right:visible")]
        assert abs(wall["x"] + wall["width"] / 2 - width / 2) < 1, "the wall stands in the middle"
        for a, b in zip(order, order[1:]):
            assert a["x"] + a["width"] <= b["x"] + 7, (sid, a, b)   # 7: the holds reach under the wall's edge
        assert abs(order[0]["y"] - order[-1]["y"]) < 1, "the two sentences start on one line"
        assert order[-1]["width"] > 200
    assert not horizontal_overflow(page)


def test_climbing_reads_without_js(open_site):
    page, _ = open_site(viewport=WIDE, path="climbing/", java_script_enabled=False)
    assert page.locator(".flip").is_hidden()
    assert page.locator(".rung__w:visible").count() == 3
    assert page.locator(".rung__r:visible").count() == 0
    for sid in CLIMB_IDS:
        row = page.locator(f"details#{sid}.spec")
        assert row.locator(".line-spec.wrong:visible").count() == 1
        assert row.locator(".line-spec.right:visible").count() == 1


def test_a_climbing_row_opens_full_width_on_a_phone(open_site):
    page, _ = open_site(viewport=NARROW, path="climbing/", has_touch=True)
    row = page.locator(f"#{CLIMB_IDS[1]}")
    row.locator("summary").click()
    copy, fig = row.locator(".rung__copy").bounding_box(), row.locator(".rung__fig").bounding_box()
    summary = row.locator("summary").bounding_box()
    assert copy["y"] >= summary["y"] + summary["height"] - 1, "the why opens under the row"
    assert abs(copy["x"] - fig["x"]) < 2 and copy["width"] > 300, "...and runs the full width"
    assert not horizontal_overflow(page)


def test_a_climbing_row_opens_beside_the_wall_on_desktop(open_site):
    page, _ = open_site(viewport=WIDE, path="climbing/")
    row = page.locator(f"#{CLIMB_IDS[1]}")
    row.locator("summary").click()
    copy = row.locator(".rung__copy .spec__why:visible").bounding_box()
    name = row.locator(".rung__name").bounding_box()
    walls = row.locator(".rung__wall").all()
    assert abs(copy["x"] - name["x"]) < 2, "the why starts on the text column"
    a, b = walls[0].bounding_box(), walls[1].bounding_box()
    assert abs(a["x"] + a["width"] - (b["x"] + b["width"])) < 1, "the wall carries on past the open row"


@pytest.mark.parametrize("path,ids", [("chess/", CHESS_IDS), ("climbing/", CLIMB_IDS)])
def test_a_link_to_one_mistake_opens_its_row(open_site, path, ids):
    page, _ = open_site(path=path, hash="#" + ids[2])
    page.wait_for_timeout(600)
    assert page.evaluate(f"document.getElementById('{ids[2]}').open")
    assert page.evaluate("document.activeElement.id") == ids[2]


@pytest.mark.parametrize("path", ["chess/", "climbing/"])
def test_every_name_fits_its_column_at_phone_width_in_russian(open_site, path):
    """The Russian names (the longest word was once "Импровизируете") sit in
    the narrow column beside the wall: its longest word must not run past it."""
    page, _ = open_site(viewport=NARROW, path=path, lang="ru", has_touch=True)
    over = page.evaluate("""() => [...document.querySelectorAll('.rung__name, .dec__name')].map(e => {
        const r = document.createRange(); r.selectNodeContents(e);
        return Math.max(...[...r.getClientRects()].map(b => b.right)) - e.getBoundingClientRect().right; })""")
    assert len(over) == 3 and max(over) <= 0.5, over

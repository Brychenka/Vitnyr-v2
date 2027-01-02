"""The chess shelf and its first note, /notes/calculation/ (2026-12-15). The
diagrams are claims about chess, so they're proved here: tools/notes/mate.py
plays the printed lines and searches for anything quicker."""

import re
import sys

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

for d in ("notes", "engraving"):
    sys.path.insert(0, str(REPO_ROOT / "tools" / d))
import analysis  # noqa: E402
import calculation  # noqa: E402
import mate  # noqa: E402
import vignettes  # noqa: E402

NOTE = "notes/calculation/"
WIDE = {"width": 1280, "height": 900}


def names(ms):
    return sorted(mate.name(a) + mate.name(b) for a, b in ms)


def play(line):
    """The board after a line, every move checked to be legal."""
    board, white = mate.parse(vignettes.TRAP)
    for m in line.split():
        mv = (mate.sq(m[:2]), mate.sq(m[2:]))
        assert mv in mate.moves(board, white), m
        board, white = mate.play(board, mv), not white
    return board


def test_the_solver_knows_chess():
    """Perft 1-3 from the opening position, and a back-rank mate."""
    board, _ = mate.parse("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w")

    def perft(b, white, n):
        return 1 if n == 0 else sum(perft(mate.play(b, m), not white, n - 1) for m in mate.moves(b, white))
    assert [perft(board, True, n) for n in (1, 2, 3)] == [20, 400, 8902]
    board, _ = mate.parse("6k1/5ppp/8/8/8/8/8/R5K1 w")
    assert names(mate.mates_in(board, 1)) == ["a1a8"]


def test_the_trap_is_a_legal_position_with_no_quicker_mate():
    board, white = mate.parse(vignettes.TRAP)
    assert white and mate.legal(board, True)
    assert mate.mates_in(board, 2) == []
    assert names(mate.mates_in(board, 3)) == ["e2e6"]
    # after the one good reply, only the quiet queen move keeps mate in three
    assert names(mate.mates_in(play("e2e6 g8h8"), 2)) == ["e6h6"]


def test_both_printed_lines_end_in_mate():
    five, three = play(vignettes.TRAP_FIVE), play(vignettes.TRAP_THREE)
    assert mate.is_mate(five, False) and mate.is_mate(three, False)
    assert five[mate.sq("f7")] == "N" and three[mate.sq("h7")] == "Q"
    # once the knight has gone to f7 the smothered line is White's fastest:
    # nothing quicker for a careful reader to point at
    after = play("e2e6 g8h8 g5f7 h8g8")
    assert mate.mates_in(after, 2) == [] and "f7h6" in names(mate.mates_in(after, 3))


def test_fig_2_counts_the_replies_it_says():
    board, _ = mate.parse(vignettes.TRAP)
    for (move, count), check in ((vignettes.TREE_CHECK, True), (vignettes.TREE_QUIET, False)):
        mv = (mate.sq(move[:2]), mate.sq(move[2:]))
        assert mv in mate.moves(board, True) and mv[1] not in board      # legal, not a capture
        after = mate.play(board, mv)
        assert mate.in_check(after, False) is check
        assert len(mate.moves(after, False)) == count
    # the dropped reply, Kf8, loses at once
    assert mate.mates_in(play("e2e6 g8f8"), 1)


def test_whatever_black_plays_after_the_quiet_queen_move_is_mate():
    board = play("e2e6 g8h8 e6h6")
    assert all(mate.mates_in(mate.play(board, m), 1) for m in mate.moves(board, False))


def test_fig_3_counts_the_blitz_moves_it_says():
    n = round(vignettes.HARD_S / vignettes.BLITZ_S)
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    assert f"about {n} blitz moves" in html and f"примерно {n} ходов" in html


def _san(line):
    """The line in the notation the note prints, from the moves themselves."""
    board, white = mate.parse(vignettes.TRAP)
    out = []
    for m in line.split():
        mv = (mate.sq(m[:2]), mate.sq(m[2:]))
        k = board[mv[0]].upper()
        takes = "x" if mv[1] in board else ""
        board = mate.play(board, mv)
        white = not white
        mark = "#" if mate.is_mate(board, white) else "+" if mate.in_check(board, white) else ""
        out.append(("" if k == "P" else k) + takes + m[2:] + mark)
    return [f"{i // 2 + 1}. " + " ".join(out[i:i + 2]) for i in range(0, len(out), 2)]


def test_the_printed_moves_are_the_drawn_ones():
    assert calculation.FIVE == _san(vignettes.TRAP_FIVE)
    assert calculation.THREE == _san(vignettes.TRAP_THREE)


def test_the_answer_stays_folded_until_asked(open_site):
    page, _ = open_site(path=NOTE, viewport=WIDE, reduced_motion=True)
    assert page.locator(".puzzle__q:visible").inner_text().split() == "White to play. Find the mate.".split()
    assert not page.locator(".puzzle__pair").is_visible()
    page.locator(".puzzle__answer > summary").focus()
    page.keyboard.press("Enter")
    assert page.locator(".puzzle__pair").is_visible()
    assert page.locator(".puzzle__pair .vig__way--specimen").count() == 1
    assert page.locator(".puzzle__pair .vig__way--target").count() == 1
    assert page.locator(".puzzle__answer > summary").inner_text().strip() == "Hide the answer"
    # the link opens this very position
    href = page.locator(".puzzle__check a").get_attribute("href")
    assert vignettes.TRAP.split()[0] in href and href.startswith("https://lichess.org/analysis/standard/")
    # nothing in the question's own board gives it away
    assert page.locator(".puzzle__ask .vig__way").count() == 0


def test_the_answer_draws_itself_with_motion_on(open_site):
    """The figures are .reveal inside a closed <details>: opening it must
    show them."""
    page, _ = open_site(path=NOTE, viewport=WIDE)
    page.locator(".puzzle__answer > summary").scroll_into_view_if_needed()
    page.locator(".puzzle__answer > summary").click()
    for i in range(2):
        fig = page.locator(".puzzle__pair .essay__vig").nth(i)
        fig.scroll_into_view_if_needed()
        page.wait_for_function("i => document.querySelectorAll('.puzzle__pair .essay__vig')[i].classList.contains('is-in')", arg=i)


def test_a_board_opens_full_screen_and_esc_closes_it(open_site):
    page, _ = open_site(path=NOTE, viewport=WIDE, reduced_motion=True)
    btn = page.locator(".puzzle__ask .figzoom__open")
    btn.click()
    assert page.locator("dialog.figzoom[open] .vig__svg").is_visible()
    page.keyboard.press("Escape")
    page.wait_for_function("!document.querySelector('dialog.figzoom').open")
    assert btn.evaluate("b => b === document.activeElement")


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_note_fits_a_phone(open_site, lang):
    page, _ = open_site(path=NOTE, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    page.locator(".puzzle__answer").evaluate("d => { d.open = true; }")
    assert not horizontal_overflow(page)
    squares = page.locator(".puzzle__ask .vig__svg").bounding_box()["width"] * 58 / 520
    assert squares >= 34, "the pieces are too small to read"


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("path", ["notes/", "notes/chess/", "notes/climbing/"])
def test_three_shelves_on_one_row(open_site, path, lang):
    page, _ = open_site(path=path, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    boxes = [b.bounding_box() for b in page.locator(".shelf").all()]
    assert len(boxes) == 3 and len({round(b["y"]) for b in boxes}) == 1
    assert all(a["x"] + a["width"] + 8 <= b["x"] for a, b in zip(boxes, boxes[1:]))


def test_the_chess_shelf_has_its_own_scorebook(open_site):
    page, _ = open_site(path="notes/chess/", viewport=WIDE, reduced_motion=True)
    fig = page.locator("#hero .vig--scorebook")
    assert fig.get_attribute("aria-hidden") == "true" and fig.is_visible()
    assert fig.locator(".vig__weakline").count() == 1
    assert fig.locator(".vig__handink--s").count() == 1
    assert page.locator(".shelf[aria-current=page]").get_attribute("href") == "/notes/chess/"
    page, _ = open_site(path="notes/climbing/", viewport=WIDE, reduced_motion=True)
    assert page.locator(".vig--scorebook").count() == 0


def test_the_studies_are_cited(open_site):
    page, _ = open_site(path=NOTE, reduced_motion=True)
    links = page.locator(".essay__src a")
    assert [a.get_attribute("href") for a in links.all()] == [
        "https://doi.org/10.1016/j.cognition.2008.05.005", "https://doi.org/10.1016/j.cognition.2012.03.005"]
    assert all(a.get_attribute("target") == "_blank" and "noopener" in a.get_attribute("rel") for a in links.all())


def test_the_note_has_its_own_share_card():
    """The question and the board, in both languages, at the size crawlers want."""
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    assert "/assets/share/og-note-calculation.png" in html
    for suf in ("", "-ru"):
        png = (REPO_ROOT / f"assets/share/og-note-calculation{suf}.png").read_bytes()
        assert (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")) == (1200, 630)


def test_the_byline_says_only_what_the_chess_page_says(open_site):
    page, _ = open_site(path=NOTE, reduced_motion=True)
    by = page.locator(".note-byline").inner_text()
    assert "2100 peak rating on Lichess" in by and "30+ students to 1800+" in by
    assert not re.search("fide", page.content(), re.I)


@pytest.mark.parametrize("note,shelf,role,role_ru", [
    ("calculation", "chess", "chess coach in Yerevan", "тренер по шахматам в Ереване"),
    ("talon-grip", "climbing", "climbing coach in Yerevan", "тренер по скалолазанию в Ереване"),
    ("agree", "english", "English tutor in Yerevan", "преподаватель английского в Ереване"),
])
def test_the_author_line_leads_to_the_lessons(open_site, note, shelf, role, role_ru):
    """English notes have linked Igor's role to the English page since
    2026-12-19; chess and climbing notes had it as plain text until 2027-01-02."""
    for lang, word in (("en", role), ("ru", role_ru)):
        page, _ = open_site(path=f"notes/{note}/", lang=lang, reduced_motion=True)
        link = page.locator(".note-byline a")
        assert link.inner_text() == word and link.get_attribute("href").startswith(f"/{shelf}/")


# ---- /notes/analysis/ (2026-12-23): Légal's mate, from Black's side
ANALYSIS = "notes/analysis/"


def _free_line(line):
    """The board after a line from the note's position, Black to start, every
    move legal; and the line in the notation the note prints."""
    board, white = mate.parse(vignettes.FREE)
    assert not white and mate.legal(board, False)
    out = []
    for i, m in enumerate(line.split()):
        mv = (mate.sq(m[:2]), mate.sq(m[2:]))
        assert mv in mate.moves(board, white), m
        k, takes = board[mv[0]].upper(), mv[1] in board
        board, white = mate.play(board, mv), not white
        mark = "#" if mate.is_mate(board, white) else "+" if mate.in_check(board, white) else ""
        out.append(((m[0] if takes else "") if k == "P" else k) + ("x" if takes else "") + m[2:] + mark)
    rows = [f"5… {out[0]}"] + [f"{6 + i // 2}. " + " ".join(out[1 + i:3 + i]) for i in range(0, len(out) - 1, 2)]
    return board, rows


def test_the_free_queen_costs_the_game():
    board, rows = _free_line(vignettes.FREE_TAKE)
    assert mate.is_mate(board, False) and rows == analysis.TAKE
    taken, _ = _free_line("g4d1")
    assert names(mate.mates_in(taken, 2)) == ["c4f7"]      # and every reply to it is mated


def test_the_right_move_is_a_pawn_down_as_the_note_says():
    board, rows = _free_line(vignettes.FREE_RIGHT)
    assert rows == analysis.RIGHT
    worth = {"P": 1, "N": 3, "B": 3, "R": 5, "Q": 9, "K": 0}
    assert sum(worth[p.upper()] * (1 if p.isupper() else -1) for p in board.values()) == 1


@pytest.mark.parametrize("better", ["g8f6", "b8c6"])
def test_a_move_earlier_the_trick_only_loses_a_piece(better):
    """4…Nf6 or 4…Nc6: after 5.Nxe5 the knight that came out guards g4 or
    takes on e5, so White's queen can't win the bishop back."""
    board, _ = mate.parse("rn1qkbnr/ppp2ppp/3p4/4p3/2B1P1b1/2N2N2/PPPP1PPP/R1BQK2R b")
    for m in (better, "f3e5", "d6e5" if better == "g8f6" else "c6e5"):
        board = mate.play(board, (mate.sq(m[:2]), mate.sq(m[2:])))
    after = mate.play(board, (mate.sq("d1"), mate.sq("g4")))
    assert any(b == mate.sq("g4") for _, b in mate.moves(after, False))
    worth = {"P": 1, "N": 3, "B": 3, "R": 5, "Q": 9, "K": 0}
    assert sum(worth[p.upper()] * (1 if p.isupper() else -1) for p in board.values()) == -2   # a knight for a pawn


def test_the_drawn_numbers_are_the_said_ones():
    html = (REPO_ROOT / ANALYSIS / "index.html").read_text()
    for *_, v in vignettes.POINTS:
        assert f" {v:.1f}" in html and f" {v:.1f}".replace(".", ",") in html
    for *_, v in vignettes.LINKS:
        assert f" {v:.2f}" in html and f" {v:.2f}".replace(".", ",") in html
    assert sum(m for *_, m in vignettes.WEEK) == 180
    assert vignettes.POINTS[2][2] / vignettes.POINTS[0][2] > 4.8     # "more than five times" is 4.41 / 0.86


def test_the_analysis_answer_stays_folded(open_site):
    page, _ = open_site(path=ANALYSIS, viewport=WIDE, reduced_motion=True)
    assert not page.locator(".puzzle__pair").is_visible()
    assert page.locator(".puzzle__ask .vig__way").count() == 0
    page.locator(".puzzle__answer > summary").click()
    assert page.locator(".puzzle__pair").is_visible()
    href = page.locator(".puzzle__check a").get_attribute("href")
    assert vignettes.FREE.split()[0] in href and href.endswith("color=black")


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_analysis_note_fits_a_phone(open_site, lang):
    page, _ = open_site(path=ANALYSIS, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    page.locator(".puzzle__answer").evaluate("d => { d.open = true; }")
    assert not horizontal_overflow(page)
    # no note runs out of its drawing
    assert page.evaluate("""() => [...document.querySelectorAll('.essay__vig svg text')].filter(t => t.getClientRects().length).filter(t => {
        const a = t.getBoundingClientRect(), s = t.closest('svg').getBoundingClientRect();
        return a.left < s.left - 1 || a.right > s.right + 1 || a.top < s.top - 1 || a.bottom > s.bottom + 1;
    }).map(t => t.textContent)""") == []


def test_every_chess_row_shows_its_own_board(open_site):
    page, _ = open_site(path="notes/chess/", viewport=WIDE, reduced_motion=True)
    assert page.locator(".ledger__link").count() == page.locator(".ledger__board .vig__svg").count() == 2


@pytest.mark.parametrize("lang,view", [("en", WIDE), ("ru", NARROW)])
def test_the_scenes_are_pictures_in_their_places(open_site, lang, view):
    page, errors = open_site(path=ANALYSIS, viewport=view, lang=lang, reduced_motion=True, has_touch=view is NARROW)
    assert page.locator(".essay__scene").count() == 4
    assert page.locator(".essay__scene .figzoom__open, .essay__scene figcaption, .essay__scene svg text").count() == 0
    box = page.evaluate("""() => {
        const r = s => { const b = document.querySelector(s).getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom]; };
        return { scene: r('.sec--essay-lead > .essay__scene'), text: r('.sec--essay-lead > .essay'),
                 trap: r('#one-loss .essay__scene'), answer: r('.puzzle__answer') }; }""")
    if view is WIDE:
        assert box["scene"][2] <= box["text"][0]      # beside the opening
    else:
        assert box["scene"][3] <= box["text"][1]      # above it
    assert box["trap"][1] > box["answer"][3]          # the trap doesn't give the puzzle away
    assert not horizontal_overflow(page)

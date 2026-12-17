"""The third climbing note, /notes/talon-grip/ (2026-12-17). Training advice
from a named source, so the tests hold its numbers and its order."""

import re
import sys

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

for d in ("notes", "engraving"):
    sys.path.insert(0, str(REPO_ROOT / "tools" / d))
import talon_grip  # noqa: E402
import vignettes  # noqa: E402

NOTE = "notes/talon-grip/"


def test_hooper_s_numbers_are_the_same_in_prose_and_table():
    """hoopersbeta.com, read 2026-12-17: step 1 is 5 s, 2 min, 4-5 sets, all
    out; step 2 is 10 s, 3 min, 3-4 sets, 7-8 of 10; both 2-3 times a week."""
    part = next(s[5] for s in talon_grip.SECTIONS if s[0] == "try")
    for words in ("5 seconds on, 2 minutes off, 4 to 5 sets", "10 seconds on, 3 minutes off, 3 to 4 sets", "7 or 8 out of 10",
                  "5 секунд работаешь, 2 минуты отдыхаешь, 4–5 подходов", "10 секунд работаешь, 3 минуты отдыхаешь, 3–4 подхода", "7–8 из 10"):
        assert words in part
    assert re.findall(r"<td><b>(.*?)</b>", part) == ["5", "10", "2", "3", "4–5", "3–4", "10", "7–8"]


def test_step_1_comes_first_and_a_sore_finger_goes_elsewhere():
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    assert html.index("Step 1. The dig") < html.index("Step 2. The claw")
    need = next(s[5] for s in talon_grip.SECTIONS if s[0] == "need")
    assert need.count('href="/notes/rest-alone/"') == 2      # one per language


def test_the_tips_bend_the_way_the_words_say():
    """Fig. 1: from the middle bone to the last one the finger turns back
    (up) on the left and curls (down) on the right."""
    def turn(j):
        (ax, ay), (bx, by), (cx, cy) = j[1:]
        return (bx - ax) * (cy - by) - (by - ay) * (cx - bx)
    assert turn(vignettes.FOLDED) < 0 < turn(vignettes.CURLED)
    assert turn(vignettes.HOOKED) > 0


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_note_fits_a_phone(open_site, lang):
    page, _ = open_site(path=NOTE, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [375, 1280])
def test_notes_and_headings_sit_where_they_should(open_site, lang, width):
    """No hand note cut off or under the full-screen button, and every part's
    heading on one left edge (an id of "who" had centred one)."""
    page, _ = open_site(path=NOTE, viewport={"width": width, "height": 900}, lang=lang, reduced_motion=True)
    page.evaluate("document.fonts.ready")
    bad = page.evaluate("""() => [...document.querySelectorAll('.essay__vig')].flatMap(f => {
      const s = f.querySelector('.vig__svg').getBoundingClientRect(), b = f.querySelector('.figzoom__open svg').getBoundingClientRect();
      return [...f.querySelectorAll('.vig__hand')].filter(t => t.getBoundingClientRect().width).filter(t => {
        const r = t.getBoundingClientRect();
        return r.left < s.left || r.right > s.right || r.bottom > s.bottom + 1 ||
               (r.right > b.left && r.left < b.right && r.bottom > b.top && r.top < b.bottom);
      }).map(t => t.textContent);
    })""")
    assert bad == []
    ids = [s[0] for s in talon_grip.SECTIONS]
    styles = page.evaluate("ids => ids.map(i => getComputedStyle(document.querySelector(`#${i} h2`)).textAlign)", ids)
    assert len(set(styles)) == 1 and styles[0] in ("start", "left")


def test_sources_figures_and_card():
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    assert len(re.findall(r'<li>.*?target="_blank" rel="noopener"', html[html.index("essay__src"):])) >= 5
    for word in (r"Fig\.", r"Рис\."):
        assert re.findall(rf"<span data-l=\"\w\w\">{word} (\d)\.", html) == ["1", "2"]
    for suf in ("", "-ru"):
        png = (REPO_ROOT / f"assets/share/og-note-talon-grip-2{suf}.png").read_bytes()
        assert (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")) == (1200, 630)

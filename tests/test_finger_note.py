"""The second climbing note, /notes/finger-injury/ (2026-12-16). It gives
injury advice, so the tests hold the safety line and the figure that states
numbers."""

import re
import sys

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

for d in ("notes", "engraving"):
    sys.path.insert(0, str(REPO_ROOT / "tools" / d))
import finger_injury  # noqa: E402
import vignettes  # noqa: E402

NOTE = "notes/finger-injury/"
WIDE = {"width": 1280, "height": 900}


def test_fig_2_is_to_scale():
    """Both bars at one scale: their ends are where the study's days are."""
    svg = vignettes.two_starts()
    xs = lambda cls: [[float(x) for x in re.findall(r"[ML](-?[\d.]+) ", d)]
                      for d in re.findall(rf'<path class="{cls}" d="(M[^"]*Z)"', svg)]
    waits, works = xs("vig__weakline"), xs("vig__tgtline")
    assert len(waits) == len(works) == 2
    zero = min(waits[0])
    day = (max(works[1]) - zero) / 83
    for (start, back), wait, work in zip((vignettes.EARLY, vignettes.LATE), waits, works):
        assert min(wait) == zero and max(wait) == min(work)
        assert abs((max(wait) - zero) / day - start) < .2
        assert abs((max(work) - zero) / day - back) < .2


def test_the_numbers_drawn_are_the_numbers_written():
    assert (vignettes.EARLY, vignettes.LATE) == ((2, 62.5), (9, 83))
    timing = next(s[5] for s in finger_injury.SECTIONS if s[0] == "timing")
    for words in ("two days after the injury", "after nine", "62 days", "83.", "через 62 дня", "через 83"):
        assert words in timing


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_safety_line_comes_before_the_plan_and_leads_to_stop(open_site, lang):
    page, _ = open_site(path=NOTE, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    gate = page.locator(f'#plan .essay__gate[data-l="{lang}"]')
    assert gate.is_visible()
    assert ("not a doctor" if lang == "en" else "а не врач") in gate.inner_text()
    assert gate.bounding_box()["y"] < page.locator("#plan .essay__list--steps").bounding_box()["y"]
    gate.locator("a").click()
    page.wait_for_function("() => { const t = document.querySelector('#stop').getBoundingClientRect().top; return t > -5 && t < innerHeight / 2; }")
    # the part it calls 04 is the fourth
    assert page.locator("#stop .label .num").inner_text() == "04"


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_note_fits_a_phone(open_site, lang):
    page, _ = open_site(path=NOTE, viewport=NARROW, lang=lang, has_touch=True, reduced_motion=True)
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [375, 1280])
def test_no_hand_note_is_cut_or_under_the_button(open_site, lang, width):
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


def test_the_sources_are_linked(open_site):
    page, _ = open_site(path=NOTE, reduced_motion=True)
    links = page.locator(".essay__src a").all()
    assert len(links) == 7
    assert all(a.get_attribute("href").startswith("https://") and a.get_attribute("target") == "_blank"
               and "noopener" in a.get_attribute("rel") for a in links)


def test_the_pulleys_link_lands_on_the_drawn_pulleys(open_site):
    page, _ = open_site(path=NOTE, reduced_motion=True)
    assert page.locator('#pain a[href="/notes/overgrip/#cost"]').count() == 2   # one per language
    page, _ = open_site(path="notes/overgrip/", reduced_motion=True)
    assert page.locator("#cost .essay__vig").count() >= 1


def test_the_note_has_its_own_share_card():
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    assert "/assets/share/og-note-finger-injury.png" in html
    for suf in ("", "-ru"):
        png = (REPO_ROOT / f"assets/share/og-note-finger-injury{suf}.png").read_bytes()
        assert (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")) == (1200, 630)

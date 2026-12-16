"""The second climbing note, /notes/rest-alone/ (2026-12-16). It gives
injury advice, so the tests hold the safety line and the figure that states
numbers."""

import re
import sys

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

for d in ("notes", "engraving"):
    sys.path.insert(0, str(REPO_ROOT / "tools" / d))
import rest_alone  # noqa: E402
import vignettes  # noqa: E402

NOTE = "notes/rest-alone/"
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
    timing = next(s[5] for s in rest_alone.SECTIONS if s[0] == "timing")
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
    assert "/assets/share/og-note-rest-alone.png" in html
    for suf in ("", "-ru"):
        png = (REPO_ROOT / f"assets/share/og-note-rest-alone{suf}.png").read_bytes()
        assert (int.from_bytes(png[16:20], "big"), int.from_bytes(png[20:24], "big")) == (1200, 630)


def test_the_figures_are_numbered_in_order():
    html = (REPO_ROOT / NOTE / "index.html").read_text()
    for word in (r"Fig\.", r"Рис\."):
        assert re.findall(rf"<span data-l=\"\w\w\">{word} (\d)\.", html) == ["1", "2", "3", "4"]


def test_the_elbow_drawing_keeps_its_dots_on_the_sore_side():
    """Fig. 4: in each half the pain is dotted round the knob on the left of
    the arm, thick there and thinner up the forearm."""
    svg = vignettes.elbow_sides()
    knobs = [tuple(map(float, k)) for k in re.findall(r'<circle class="vig__weakline" cx="([\d.]+)" cy="([\d.]+)"', svg)]
    assert len(knobs) == 2
    dots = [tuple(map(float, d)) for path in re.findall(r'<path class="vig__stipple"[^>]* d="([^"]+)"', svg)
            for d in re.findall(r"M([\d.]+) ([\d.]+)h0", path)]
    for kx, ky in knobs:
        near = [d for d in dots if abs(d[0] - kx) < 80]
        assert len(near) > 100
        assert max(y for _, y in near) < ky + 16
        low, high = (sum(ky - b < y <= ky - a for _, y in near) for a, b in ((-16, 40), (80, 136)))
        assert low > 3 * high > 0


def test_the_old_address_leads_here():
    """It was /notes/finger-injury/ for its first hours. The edge function
    redirects it; nothing on the site links to it any more."""
    mw = (REPO_ROOT / "functions/_middleware.js").read_text()
    assert "'/notes/finger-injury': '/notes/rest-alone/'" in mw
    assert not (REPO_ROOT / "notes/finger-injury").exists()
    pages = [*REPO_ROOT.glob("*.html"), REPO_ROOT / "sitemap.xml",
             *(p for d in ("english", "chess", "climbing", "notes") for p in (REPO_ROOT / d).rglob("*.html"))]
    assert not [str(p) for p in pages if "finger-injury" in p.read_text()]

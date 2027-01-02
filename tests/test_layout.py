"""No horizontal overflow in either pair, either language, at ~375 and ~1280.
The masthead stays fixed; the skip link stays parked until focused."""

import itertools

import pytest

from conftest import NARROW, WIDE, horizontal_overflow, bring_who_row

VIEWPORTS = [("narrow", NARROW), ("wide", WIDE)]
LANGS = ["en", "ru"]
SCHEMES = ["dark", "light"]


@pytest.mark.parametrize(
    "vp_name,lang,scheme",
    [
        (v[0], l, s)
        for v, l, s in itertools.product(VIEWPORTS, LANGS, SCHEMES)
    ],
)
def test_no_horizontal_overflow(open_site, vp_name, lang, scheme):
    vp = dict(VIEWPORTS)[vp_name]
    page, _ = open_site(lang=lang, color_scheme=scheme, viewport=vp)
    page.wait_for_timeout(400)
    assert not horizontal_overflow(page), f"{vp_name}/{lang}/{scheme} overflows"

    # and again after opening the collage view, which is its own scroll container
    page.locator("[data-collage-open]").click()
    page.wait_for_timeout(400)
    assert not horizontal_overflow(page), f"{vp_name}/{lang}/{scheme} collage overflows"


def test_masthead_is_fixed_and_spans_width(open_site):
    page, _ = open_site()
    box = page.locator(".masthead")
    assert box.evaluate("el => getComputedStyle(el).position") == "fixed"
    rect = box.bounding_box()
    assert rect["x"] <= 1 and rect["width"] >= page.viewport_size["width"] - 2


def test_skip_link_hidden_until_focus(open_site):
    page, _ = open_site()
    skip = page.locator(".skip")
    off = skip.bounding_box()
    assert off["x"] < 0  # parked at left:-9999px

    skip.focus()
    on = skip.bounding_box()
    assert on["x"] >= 0 and on["y"] >= 0  # pulled into the viewport


def test_masthead_ground_turns_opaque_after_scroll(open_site):
    page, _ = open_site()
    assert "is-scrolled" not in (page.locator("html").get_attribute("class") or "")
    page.evaluate("window.scrollTo(0, 600)")
    page.wait_for_timeout(300)
    assert "is-scrolled" in page.locator("html").get_attribute("class")


# --- C10's pair-beside-its-explanation tests read the chess rows, which are
# decisions on a board since 2026-12-21 (tests/test_mistakes.py). ---


def test_specimen_sentence_pair_reads_at_showpiece_size(open_site):
    page, _ = open_site(viewport=WIDE, path="english/")
    # both halves of the pair at the showpiece size
    for sel in ("#specimen .line-spec.wrong", "#specimen .line-spec.right"):
        size = page.locator(sel).first.evaluate(
            "el => parseFloat(getComputedStyle(el).fontSize)"
        )
        assert size >= 17, f"{sel} still {size}px — the cramped three-column size was 14px"


def test_wrong_and_right_lines_have_a_visible_gap(open_site):
    """C11: .wrong's border sat flush against .right's — two adjacent boxes
    with no margin between them, so a 2px amber rule ran straight into a 2px
    green one and read as one stroke changing colour halfway down, right
    where the wrong/right distinction is the entire point of the device.
    Both lines are on screen at rest. (Read on the English ledger at phone
    width, where the pair stacks; chess shows one line at a time since
    2026-12-21.)"""
    lines = "#specimen .spec__lines"
    page, _ = open_site(viewport=NARROW, path="english/")
    wrong = page.locator(f"{lines} >> .wrong").first
    right = page.locator(f"{lines} >> .right").first
    wrong_box = wrong.bounding_box()
    right_box = right.bounding_box()
    gap = right_box["y"] - (wrong_box["y"] + wrong_box["height"])
    assert gap > 4, f"only {gap}px between the two rules"


# --- The English ledger (2026-12-20): each mistake level with its correction,
# the reason folded under the row in a <details>. ---

@pytest.mark.parametrize("lang", ["en", "ru"])
def test_english_ledger_sets_each_correction_beside_its_mistake(open_site, lang):
    page, _ = open_site(viewport=WIDE, path="english/", lang=lang)
    lede_x = page.locator("#specimen .sec__lede").bounding_box()["x"]
    for row in page.locator(".specs--ledger .spec").all():
        wrong, right = row.locator(".wrong").bounding_box(), row.locator(".right").bounding_box()
        assert abs(wrong["y"] - right["y"]) < 1
        assert abs(right["x"] - lede_x) < 2, "the corrections start on the lede's edge"


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_english_ledger_stacks_the_pair_on_a_phone(open_site, lang):
    page, _ = open_site(viewport=NARROW, path="english/", lang=lang, has_touch=True)
    for row in page.locator(".specs--ledger .spec").all():
        wrong, right = row.locator(".wrong").bounding_box(), row.locator(".right").bounding_box()
        assert right["y"] - (wrong["y"] + wrong["height"]) > 4
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("js", [True, False])
def test_english_ledger_opens_a_row_and_leaves_the_others(open_site, js):
    """The first reason is open on arrival. Opening another keeps it open, so
    nothing above the reader's pointer moves. Works without JS."""
    page, _ = open_site(viewport=WIDE, path="english/", java_script_enabled=js)
    whys = page.locator(".specs--ledger .spec__why:visible")
    assert whys.count() == 1
    page.locator("#specimen-register summary").click()
    assert whys.count() == 2
    page.locator("#specimen-register summary").press("Enter")
    assert whys.count() == 1


@pytest.mark.parametrize("reduced", [True, False])
def test_a_link_to_one_english_mistake_opens_its_row(open_site, reduced):
    page, _ = open_site(path="english/", hash="#specimen-register", reduced_motion=reduced)
    page.wait_for_timeout(600)
    assert page.locator("#specimen-register .spec__more").is_visible()
    assert page.evaluate("document.activeElement.id") == "specimen-register"


# --- C12: .sec's own top rule spans its full 1320px box; the row dividers
# inside a section (.mechanisms/.specs/.rows/.channels/.proof) used
# to sit --gut narrower on each side, purely as a side effect of .sec's own
# padding — two rule widths with no stated relationship. Bled back out so
# every hairline on the page is exactly one width. ---

@pytest.mark.parametrize("container,path", [
    ('#specimen .specimens-group[data-discipline-group="english"] .specs', "english/"),
    # ("#who .rows" left 2026-12-22: §03 is a chain with no row dividers on every page)
    ("#contact .channels", "index.html"), ("#work .proof", "index.html"),
    ("#method .mechanisms", "chess/"), ("#contact .channels", "climbing/"),
])
def test_row_dividers_are_flush_with_their_sections_own_rule(open_site, container, path):
    page, _ = open_site(viewport=WIDE, path=path)
    sec_box = page.locator(container.split(" ")[0]).bounding_box()
    inner_box = page.locator(container).bounding_box()
    assert abs(inner_box["x"] - sec_box["x"]) < 1, (container, inner_box, sec_box)
    assert abs(inner_box["width"] - sec_box["width"]) < 1, (container, inner_box, sec_box)


def test_row_dividers_content_keeps_its_original_inset(open_site):
    """The bleed is on the row/border box only — text inside still lines up
    with the section's content edge, not with its raw edge. (Measured from the
    label's box, which spans the content column; its text has been centred
    since 2026-12-24, and the h2's box since 2026-09-18.) Since 2026-12-05 the row itself bleeds too,
    so its rule runs edge to edge; the text edge is its box plus its padding.
    Home's five are rows only below 1024px (above it they sit around the
    loop), so this is measured on a phone, where the list and its rules are
    still flush with the section."""
    page, _ = open_site(viewport=NARROW)
    sec_box = page.locator("#method").bounding_box()
    list_box = page.locator("#method .mechanisms").bounding_box()
    assert abs(list_box["x"] - sec_box["x"]) < 1 and abs(list_box["width"] - sec_box["width"]) < 1
    heading_x = page.locator("#method .label").bounding_box()["x"]
    first_row_x = page.locator("#method .mechanisms > li").first.evaluate(
        "el => el.getBoundingClientRect().left + parseFloat(getComputedStyle(el).paddingLeft)"
    )
    assert abs(heading_x - first_row_x) < 1


# --- 2026-11-23: a discipline page's method is a row of five cards (the fold
# is gone): side by side from 1100px, a sideways scroller below it that the
# keyboard can reach only while it scrolls. ---

@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_discipline_method_cards_sit_in_one_row_on_a_wide_screen(open_site, path):
    page, _ = open_site(viewport=WIDE, path=path)
    cards = page.locator("#method .mechanisms--cards > li")
    assert cards.count() == 5
    assert page.locator("#method .mech__toggle").count() == 0
    tops = {round(cards.nth(i).bounding_box()["y"]) for i in range(5)}
    assert len(tops) == 1, tops
    assert page.locator("#method .mechanisms--cards").get_attribute("tabindex") is None


def test_discipline_method_cards_scroll_sideways_on_a_phone(open_site):
    page, _ = open_site(viewport={"width": 375, "height": 812}, path="chess/")
    row = page.locator("#method .mechanisms--cards")
    sw, cw = row.evaluate("el => [el.scrollWidth, el.clientWidth]")
    assert sw > cw
    assert row.get_attribute("tabindex") == "0"
    assert page.evaluate("document.documentElement.scrollWidth") <= 375


# --- P13: at a short mobile viewport the header's own two-line height plus
# .hero's centring used to push the actual headline down by more than the
# header itself — reclaim that by anchoring hero content near the top. ---

def test_mobile_hero_copy_starts_well_above_a_third_of_the_viewport(open_site):
    page, _ = open_site(viewport={"width": 390, "height": 844})
    line = page.locator(".hero__title .line:visible").first
    top = line.bounding_box()["y"]
    assert top < 260, f"first line of copy starts at y={top} of an 844px viewport"


def test_desktop_hero_still_centres(open_site):
    """The P13 fix is scoped to the mobile breakpoint — desktop keeps its
    vertically centred hero."""
    page, _ = open_site(viewport=WIDE)
    justify = page.locator(".hero").evaluate("el => getComputedStyle(el).justifyContent")
    assert justify == "center"


# --- J4 (Jury Pass II, 2026-09-12): 42px read as a modest blog header next
# to the same clamp's 110px desktop statement — raised the floor to 52px.
# Only the floor moves; the 8.6vw middle of the curve and the 124px cap are
# untouched, so this must hold at the narrow end and stop mattering well
# before the width where 8.6vw overtakes 52px on its own (~605px). ---

def test_hero_title_floor_is_raised_on_phone(open_site):
    """52px wherever "fix themselves." fits at that size; on a narrower phone
    the title follows its column instead (2027-01-02)."""
    page, _ = open_site(viewport={"width": 430, "height": 780})
    size = page.locator(".hero__title").evaluate("el => getComputedStyle(el).fontSize")
    assert size == "52px"
    page.set_viewport_size({"width": 375, "height": 780})
    size = page.locator(".hero__title").evaluate("el => parseFloat(getComputedStyle(el).fontSize)")
    assert 48 < size < 52


def test_hero_title_clamp_curve_is_unchanged_above_its_floor(open_site):
    """Only the floor moved. Comfortably past where 8.6vw clears 52px on its
    own, the rendered size must match the untouched vw formula, not some
    new constant introduced alongside the floor bump. Checked at 800, below
    the 900px two-column hero (2026-11-20), which sizes the title off its
    own column instead (see the portrait tests below)."""
    page, _ = open_site(viewport={"width": 800, "height": 780})
    size = page.locator(".hero__title").evaluate(
        "el => parseFloat(getComputedStyle(el).fontSize)"
    )
    assert size == pytest.approx(800 * 0.086, abs=1)


# --- FT2 (2026-11-20): the portrait moved up from the contact section into
# the home hero. At >=900px it takes its own column beside the title, so the
# title is sized to (content width - portrait - gap) / 8.6. Every title line
# sits in a single-line reveal mask (.line, overflow:hidden), so a line that
# wraps or runs past its column is silently clipped: the widest line of each
# language has to fit, at the narrow end, the --maxw cap and past it. ---

@pytest.mark.parametrize("width", [900, 1280, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_hero_title_lines_fit_beside_the_portrait(open_site, width, lang):
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 900})
    page.wait_for_timeout(300)
    rows = page.evaluate(
        """(lang) => [...document.querySelectorAll(`.hero__title [data-l="${lang}"] .line__inner`)]
            .map(el => {
                // line-height is 1 on the title, so a wrapped line is ~2x its
                // own font size tall. The italic third line is an <em> block
                // with its own (smaller) size, so measure whichever is inside.
                const box = el.querySelector('em') || el;
                return box.getBoundingClientRect().height / parseFloat(getComputedStyle(box).fontSize);
            })""",
        lang,
    )
    for i, r in enumerate(rows):
        assert r < 1.5, f"{lang} line {i + 1} wraps at {width}px ({r:.2f} line heights tall)"


@pytest.mark.parametrize("width", [681, 768, 820, 899])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_on_a_tablet_the_portrait_stands_beside_the_pitch(open_site, width, lang):
    """It used to sit alone on the left under the scroll cue (2026-12-15)."""
    page, _ = open_site(viewport={"width": width, "height": 1100}, lang=lang, has_touch=True, reduced_motion=True)
    f = page.locator(".hero__portrait").bounding_box()
    s = page.locator(".hero--home .stand:visible").bounding_box()
    assert f["x"] >= s["x"] + s["width"] - 1
    assert abs(f["y"] - s["y"]) < 16
    assert f["width"] / f["height"] == pytest.approx(0.8, abs=0.01)


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("vp", [(900, 900), (1024, 768), (1280, 800), (1440, 900), (1920, 1080)])
def test_a_discipline_photo_stands_beside_its_title(open_site, path, lang, vp):
    """As the portrait does on home: its top on the eyebrow's line, clear of
    the title, no title line wrapped, and the offer still in the first screen."""
    page, _ = open_site(viewport={"width": vp[0], "height": vp[1]}, path=path, lang=lang, reduced_motion=True)
    r = page.evaluate("""() => { const q = s => document.querySelector(s).getBoundingClientRect();
        const ink = [...document.querySelectorAll('.hero__title .line__inner')].filter(e => e.offsetParent).map(e => {
            const r = document.createRange(); r.selectNodeContents(e); const box = e.querySelector('em') || e;
            return [r.getBoundingClientRect().right, box.getBoundingClientRect().height / parseFloat(getComputedStyle(box).fontSize)]; });
        return {photo: q('.page-hero__photo .collage__slot').toJSON(), brow: q('.eyebrow').top, ink, cta: q('.page-cta').bottom}; }""")
    assert abs(r["photo"]["top"] - r["brow"]) < 16
    assert max(right for right, _ in r["ink"]) < r["photo"]["left"] - 24
    assert all(h < 1.5 for _, h in r["ink"]), r["ink"]
    assert r["cta"] <= vp[1]


@pytest.mark.parametrize("vp", [(744, 1026), (768, 1024), (820, 1180)])
def test_a_tablets_first_screen_shows_igor_not_a_plant(open_site, vp):
    """The English photo is upright: across a tablet it was 864px tall, and the
    first screen ended at his hair. Face: 31-51% of the photo's height."""
    page, _ = open_site(viewport={"width": vp[0], "height": vp[1]}, path="english/", reduced_motion=True)
    slot, img = [page.locator(f".page-hero__photo {s}").bounding_box() for s in (".collage__slot", "img")]
    assert abs(slot["width"] / slot["height"] - 1.5) < .01
    assert abs(img["height"] - slot["height"]) < 1      # cropped by object-fit, not cut off below
    drawn = slot["width"] * 1.25
    chin = slot["y"] - (drawn - slot["height"]) * .48 + drawn * .51
    assert slot["y"] < chin < vp[1]


@pytest.mark.parametrize("width", [320, 375, 414, 460, 600])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_home_title_breaks_where_it_is_written_to(open_site, width, lang):
    """At the 52px phone floor it took four lines, «это» alone on the third."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 812}, has_touch=True)
    lines = page.evaluate("""lang => { const t = document.querySelector('.hero__title');
        const fs = parseFloat(getComputedStyle(t).fontSize);
        return [...t.querySelectorAll(`[data-l="${lang}"] .line__inner`)].slice(0, 2)
            .map(l => l.getBoundingClientRect().height / fs); }""", lang)
    assert len(lines) == 2 and all(0 < h < 1.5 for h in lines), lines


@pytest.mark.parametrize("width", [320, 360, 375, 390, 430, 540, 680, 820, 900, 1024, 1280, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_three_links_of_the_home_title_stand_on_one_row(open_site, width, lang):
    """On two rows they were 26px apart, too close for a finger once they
    showed as links (2027-01-02). No line of the title may leave its mask."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 800}, has_touch=True, reduced_motion=True)
    r = page.evaluate("""() => { const on = e => e.getClientRects().length;
        const ink = e => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect().width; };
        const doors = [...document.querySelectorAll('.hero__door')].filter(on);
        const reach = doors.map(e => { const b = e.getBoundingClientRect(), x = b.left + b.width / 2, y = b.top + b.height / 2;
            const hit = y => { const t = document.elementFromPoint(x, y); return !!t && e.contains(t); };
            let up = 0, down = 0; while (up < 60 && hit(y - up - 1)) up++; while (down < 60 && hit(y + down + 1)) down++;
            return up + down + 1; });
        return {tops: new Set(doors.map(e => Math.round(e.getBoundingClientRect().top))).size, reach,
            spill: [...document.querySelectorAll('.hero__title .line__inner')].filter(on)
                .map(e => Math.round(ink(e) - e.parentElement.clientWidth))}; }""")
    assert r["tops"] == 1
    assert max(r["spill"]) <= 0, r["spill"]
    assert width > 680 or min(r["reach"]) >= 43, r["reach"]


@pytest.mark.parametrize("width", [820, 1024, 1440])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_pitchs_second_sentence_stays_whole(open_site, width, lang):
    """It broke as "потом / вы сами." at 1024px (2027-01-02)."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 900}, reduced_motion=True)
    tail = page.locator(".hero--home .stand__tail:visible")
    row = tail.evaluate("e => parseFloat(getComputedStyle(e).lineHeight)")
    assert tail.bounding_box()["height"] < 1.5 * row


@pytest.mark.parametrize("width", [390, 1024, 1210, 1280, 1440, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_pitch_is_a_step_between_the_title_and_the_facts(open_site, width, lang):
    """The home title was 90px and all under it 17px grey (2027-01-02). The two
    sentences are in the title's ink, and from 1210px larger than the facts, on
    one row that ends no further right than the three links above, give or take."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 900}, reduced_motion=True)
    r = page.evaluate("""() => {
        const on = s => [...document.querySelectorAll(s)].filter(e => e.getBoundingClientRect().width);
        const [s] = on('.hero--home .stand'), [t] = on('.stand__tail'), [f] = on('.stand__facts');
        const css = e => getComputedStyle(e), range = document.createRange();
        range.setStart(s, 0); range.setEndAfter(t);
        const b = range.getBoundingClientRect();
        return {ink: css(s).color, title: css(on('.hero__door')[0]).color, grey: css(f).color,
            size: parseFloat(css(s).fontSize), small: parseFloat(css(f).fontSize),
            rows: Math.round(b.height / parseFloat(css(s).lineHeight)),
            past: b.right - on('.hero__door').pop().getBoundingClientRect().right}; }""")
    assert r["ink"] == r["title"] != r["grey"]
    assert r["small"] == 17
    if width < 1210:
        assert r["size"] == 17
    else:
        assert 18.5 < r["size"] <= 20 and r["rows"] == 1 and r["past"] < 20


@pytest.mark.parametrize("width", [820, 1024, 1440])
def test_the_russian_links_clear_the_line_above(open_site, width):
    """The tail of "р" in "исправятся" came within 8px of them (2027-01-02)."""
    page, _ = open_site(lang="ru", viewport={"width": width, "height": 900}, reduced_motion=True)
    gap = page.evaluate("""() => { const [, b, c] = [...document.querySelectorAll('.hero__title [data-l="ru"] .line__inner')]
        .map(e => e.getBoundingClientRect()); return c.top - b.bottom; }""")
    assert gap > 17, gap


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_line_over_the_home_title_keeps_one_row_from_360px(open_site, lang):
    page, _ = open_site(lang=lang, viewport={"width": 360, "height": 640}, has_touch=True, reduced_motion=True)
    assert page.locator(".hero .eyebrow").bounding_box()["height"] < 24


@pytest.mark.parametrize("path", ["", "english/", "chess/", "climbing/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_ledes_do_not_end_on_one_stranded_word(open_site, path, lang):
    """text-wrap: pretty on running text (2026-12-15)."""
    for width in (375, 768, 1280):
        page, _ = open_site(lang=lang, path=path, viewport={"width": width, "height": 900}, reduced_motion=True)
        bad = page.evaluate("""() => [...document.querySelectorAll('.stand, .sec__lede p, .contact__text p, .terms dd')]
            .filter(el => el.offsetParent).filter(el => {
                let last = 0; const tops = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
                while (w.nextNode()) for (const m of w.currentNode.textContent.matchAll(/\\S+/g)) {
                    const r = document.createRange();
                    r.setStart(w.currentNode, m.index); r.setEnd(w.currentNode, m.index + m[0].length);
                    const b = [...r.getClientRects()].pop(); if (b) { tops.push(b.top + b.height / 2); last = b.width; } }
                const n = tops.length;
                return n > 6 && tops[n - 1] - tops[n - 2] > 6 && last < el.clientWidth / 3; }).map(el => el.textContent.trim().slice(-40))""")
        assert not bad, (width, bad)


@pytest.mark.parametrize("width", [900, 1280, 1920])
def test_hero_portrait_sits_beside_the_title_not_under_it(open_site, width):
    page, _ = open_site(viewport={"width": width, "height": 900})
    page.wait_for_timeout(1500)
    t = page.locator(".hero__title").bounding_box()
    f = page.locator(".hero__portrait").bounding_box()
    e = page.locator(".hero .eyebrow").bounding_box()
    assert f["x"] >= t["x"] + t["width"], "the portrait overlaps the title's column"
    assert abs(f["y"] - e["y"]) < 2, "the portrait's top should sit on the eyebrow's line"
    # 4:5; from 1210px its height follows the title and the pitch (2027-01-02)
    assert f["width"] / f["height"] == pytest.approx(0.8, abs=0.01 if width < 1210 else 0.05)


@pytest.mark.parametrize("vp", [(1024, 768), (1212, 730), (1280, 800), (1440, 900), (1920, 1080)])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_pitch_stands_beside_the_portrait_on_a_laptop(open_site, vp, lang):
    """2026-12-22: the bigger portrait spans the title and the pitch;
    "Where to start" is under the pitch. Since the pitch is two lines
    (2027-01-02) the portrait ends level with the second, from 1210px up."""
    page, _ = open_site(viewport={"width": vp[0], "height": vp[1]}, lang=lang, reduced_motion=True)
    f = page.locator(".hero__portrait").bounding_box()
    t = page.locator(".hero__title").bounding_box()
    s = page.locator(".hero--home .stand:visible").bounding_box()
    c = page.locator(".hero--home .scrollcue").bounding_box()
    assert s["x"] + s["width"] < f["x"]
    assert abs(s["y"] - (t["y"] + t["height"]) - 28) < 2, "the pitch follows straight after the title"
    if vp[0] >= 1210:
        assert abs(f["y"] + f["height"] - (s["y"] + s["height"])) < 1.5
        img = page.locator(".hero__portrait img:visible").bounding_box()
        assert abs(img["height"] - f["height"]) < 1 and 0.76 < img["width"] / img["height"] < 0.86
    assert c["x"] == pytest.approx(s["x"], abs=1) and c["y"] > s["y"] + s["height"]
    assert c["y"] + c["height"] < vp[1], "the first screen shows where to go"


@pytest.mark.parametrize("vp", [(360, 640), (390, 664), (430, 745)])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_whole_face_is_on_a_phones_first_screen(open_site, vp, lang):
    """Igor, 2026-12-22, reversing dce5005 (2026-11-23), which put it after the
    pitch: the first screen then cut it at the hair. Straight under the title,
    the full column wide. The heights are what a phone's browser leaves with its
    bars out; the chin is 58% down the crop, and the dock must not cover it."""
    page, _ = open_site(viewport={"width": vp[0], "height": vp[1]}, lang=lang, has_touch=True, reduced_motion=True)
    f = page.locator(".hero__portrait").bounding_box()
    t = page.locator(".hero__title").bounding_box()
    s = page.locator(".hero--home .stand:visible").bounding_box()
    assert 0 < f["y"] - (t["y"] + t["height"]) < 40
    assert s["y"] >= f["y"] + f["height"]
    assert f["width"] == pytest.approx(s["width"], abs=1)
    assert f["width"] / f["height"] == pytest.approx(1.25, abs=0.01)
    bar = page.locator(".dock").evaluate("e => e.offsetHeight")
    assert bar > 0
    assert f["y"] + 0.6 * f["height"] <= vp[1] - bar


# --- 2026-12-24: the contact headline is a speech bubble on the four
# pages; a note's ending keeps it as text. ---

_BUBBLE = """() => {
  const a = document.querySelector('.contact__cta'), box = a.getBoundingClientRect();
  const words = document.createRange();
  words.selectNodeContents([...a.querySelectorAll('[data-l]')].find(e => e.offsetWidth));
  const photo = document.querySelector('.contact__portrait');
  return {
    ground: getComputedStyle(a, '::before').backgroundColor,
    left: box.left, right: box.right, bottom: box.bottom,
    tail: parseFloat(getComputedStyle(a).getPropertyValue('--tail')),
    words: Math.max(...[...words.getClientRects()].map(r => r.right)),
    photo: photo && photo.getBoundingClientRect().left,
    over: document.documentElement.scrollWidth - innerWidth,
  };
}"""


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("path", ["", "english/", "chess/", "climbing/"])
def test_the_contact_headline_is_a_speech_bubble(open_site, path, theme):
    page, _ = open_site(path=path, theme=theme, viewport=WIDE)
    b = page.evaluate(_BUBBLE)
    assert b["ground"] == {"light": "rgb(209, 212, 200)", "dark": "rgb(52, 76, 52)"}[theme]
    if b["photo"] is not None:
        assert b["right"] + b["tail"] < b["photo"], "the tail touches the portrait"


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 360, 375, 768, 900])
def test_the_bubble_holds_its_words(open_site, width, lang):
    """«скалолазанию» beside the photo at 320px is the tight one: at the
    size the English takes it ran 23px out of the bubble."""
    page, _ = open_site(path="climbing/", lang=lang, viewport={"width": width, "height": 800})
    b = page.evaluate(_BUBBLE)
    assert b["words"] <= b["right"] - 8, b
    assert b["over"] <= 0


def test_a_notes_contact_headline_stays_plain(open_site):
    page, _ = open_site(path="notes/feel/", viewport=WIDE)
    assert page.evaluate(_BUBBLE)["ground"] == "rgba(0, 0, 0, 0)"


@pytest.mark.parametrize("lang,most", [("en", 2), ("ru", 3)])
@pytest.mark.parametrize("width", [900, 1024, 1280, 1440, 1680])
def test_homes_bubble_stays_short_on_a_laptop(open_site, width, lang, most):
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 800})
    lines = page.evaluate("""(lang) => {
      const r = document.createRange();
      r.selectNodeContents(document.querySelector(`.contact__cta [data-l="${lang}"]`));
      return new Set([...r.getClientRects()].map(b => Math.round(b.top))).size;
    }""", lang)
    assert lines == most


# --- C9: the handle used to sit in its own grid column pinned to the far
# right at 13px mono, up to 950px from the platform name it belongs to. ---

def test_contact_handle_sits_close_behind_its_platform_name(open_site):
    """Under its name from 1100px (four columns, 2026-12-22), beside it below."""
    for viewport, side, size in ((WIDE, "y", "height"), (NARROW, "x", "width")):
        page, _ = open_site(viewport=viewport)
        first = page.locator("#contact .channels li").first
        k_box = first.locator(".ch__k").bounding_box()
        v_box = first.locator(".ch__v").bounding_box()
        gap = v_box[side] - (k_box[side] + k_box[size])
        assert 0 <= gap < 40, f"{gap}px between the platform name and its handle"


# --- J3 (Jury Pass II, 2026-09-12): C9 above gave the channels row the same
# travelling arrow .contact__cta and .proof__link use, so three social links
# stacked directly under the page's one conversion goal read as four peers
# sharing a device. test_contact_row_carries_the_proof_style_arrow_at_its_
# right_edge (the old C9 test encoding that arrow) is removed below, not
# widened — the behavior it proved is the thing this stage reverses. The
# channels list drops to a visibly quieter tier instead, so the CTA stays
# the one loudest thing on the page. ---

def test_channels_read_quieter_than_the_cta(open_site):
    page, _ = open_site(viewport=WIDE)
    channels = page.locator("#contact .channels").first
    channel_key_color = channels.locator(".ch__k").first.evaluate("el => getComputedStyle(el).color")
    channel_val_color = channels.locator(".ch__v").first.evaluate("el => getComputedStyle(el).color")
    cta_color = page.locator(".contact__cta").evaluate("el => getComputedStyle(el).color")
    # the platform name (ch__k) now reads at the same --fg2 weight as its own
    # handle (ch__v) — one quiet tier, not the CTA's full-strength ink
    assert channel_key_color == channel_val_color
    assert channel_key_color != cta_color


def test_channels_top_rule_is_heavier_than_its_own_row_dividers(open_site):
    # stacked (a phone) the rows rule each other; as one row (from 1100px,
    # 2026-12-06) the list closes itself with a single 1px rule
    page, _ = open_site(viewport=NARROW)
    channels = page.locator("#contact .channels")
    assert channels.evaluate("el => getComputedStyle(el).borderTopWidth") == "2px"
    assert page.locator("#contact .channels li").first.evaluate(
        "el => getComputedStyle(el).borderBottomWidth") == "1px"
    page, _ = open_site(viewport=WIDE)
    channels = page.locator("#contact .channels")
    assert channels.evaluate("el => getComputedStyle(el).borderTopWidth") == "2px"
    assert channels.evaluate("el => getComputedStyle(el).borderBottomWidth") == "1px"


# --- P9: "See the work" used to rest at --fg2 with its underline drawn in
# only on hover — the most recessive large element guarding the one visible
# door into the collage view. ---

# --- P8 (Stage 6, 2026-09-06): "Message me." used to be plain text — the
# page's one actual conversion goal (the free intro call) had no control
# anywhere on it. Now a real, localized Telegram deep link. ---

def test_contact_heading_is_a_real_telegram_link(open_site):
    page, _ = open_site(viewport=WIDE)
    cta = page.locator(".contact__big .contact__cta")
    assert cta.get_attribute("href").startswith("https://t.me/vitnyr?text=")
    assert cta.get_attribute("target") == "_blank"
    assert cta.get_attribute("rel") == "noopener"


def test_contact_cta_prefill_text_is_localized(open_site):
    page, _ = open_site(viewport=WIDE)
    cta = page.locator(".contact__big .contact__cta")
    en_href = cta.get_attribute("href")
    # 2026-09-12: base offer text updated to Igor's own CTA wording; 2026-09-24
    # "screening" dropped (2026-09-24) — the offer is a free trial lesson.
    assert "book%20a%20free%20trial%20lesson" in en_href

    page.locator(".masthead .langswitch").click()
    ru_href = cta.get_attribute("href")
    assert ru_href != en_href
    assert ru_href.startswith("https://t.me/vitnyr?text=")
    # decodes to Cyrillic, not a re-encoded copy of the English string
    decoded = page.evaluate("href => decodeURIComponent(href.split('?text=')[1])", ru_href)
    assert "на пробное занятие" in decoded  # Igor, 2026-12-30


def test_see_the_work_reads_at_full_foreground_and_underlined_at_rest(open_site):
    page, _ = open_site(theme="dark", viewport=WIDE)
    link = page.locator(".proof .proof__link")
    text_color = link.locator(".proof__text").evaluate("el => getComputedStyle(el).color")
    body_fg = page.evaluate("getComputedStyle(document.body).color")
    assert text_color == body_fg == "rgb(242, 239, 232)"  # --fg on charcoal, not --fg2
    after_transform = link.evaluate("el => getComputedStyle(el, '::after').transform")
    assert after_transform in ("matrix(1, 0, 0, 1, 0, 0)", "none")


# --- Spark Order S5 / move 19: section 04's four "which of these is you?"
# rows are selectable — an invisible overlay <button> per row toggles a
# first-person clause onto the section 05 Telegram CTA. Any number since
# 2026-12-15 (one at a time before), toggleable, marked with a hairline rule, gone entirely without JS. ---

_CTA = ".contact__cta"


def _decoded_text(page, href):
    return page.evaluate("h => decodeURIComponent((h.split('?text=')[1]) || '')", href)


def test_selecting_a_row_rewrites_the_cta_prefill(open_site):
    page, _ = open_site(path="climbing/")
    default_href = page.locator(_CTA).get_attribute("href")
    row = page.locator(".rows > li:not(.rows__kid)").nth(1)
    bring_who_row(page, 1)
    row.locator(".row__pick").click()

    assert row.locator(".row__pick").get_attribute("aria-pressed") == "true"
    assert "is-picked" in (row.get_attribute("class") or "")
    href = page.locator(_CTA).get_attribute("href")
    assert href != default_href
    text = _decoded_text(page, href)
    clause = row.get_attribute("data-prefill-en")
    assert clause and clause in text
    # 2026-09-12: base offer text updated, see test_contact_cta_prefill_text_is_localized
    assert text.startswith("Hi! I'd like to book a free trial climbing session. — ")


def test_deselecting_restores_the_default_prefill(open_site):
    page, _ = open_site(path="english/")
    default_href = page.locator(_CTA).get_attribute("href")
    pick = page.locator(".rows > li:not(.rows__kid)").first.locator(".row__pick")
    pick.click()
    assert page.locator(_CTA).get_attribute("href") != default_href
    pick.click()   # toggle the selected row off
    assert pick.get_attribute("aria-pressed") == "false"
    assert page.locator(_CTA).get_attribute("href") == default_href
    assert page.locator(".rows > li.is-picked").count() == 0


def test_ticked_rows_add_up_in_page_order(open_site):
    """Every ticked row goes into the message, in the page's order whatever
    the order of the ticks; unticking one takes only its own clause out."""
    page, _ = open_site(path="climbing/")
    rows = page.locator(".rows > li:not(.rows__kid)")
    text = lambda: _decoded_text(page, page.locator(_CTA).get_attribute("href"))
    c = [rows.nth(i).get_attribute("data-prefill-en") for i in range(3)]
    bring_who_row(page, 2)
    rows.nth(2).locator(".row__pick").click()
    bring_who_row(page, 0)
    rows.nth(0).locator(".row__pick").click()
    assert page.locator(".rows > li.is-picked").count() == 2
    assert text().endswith(f" — {c[0]} {c[2]}")
    assert c[1] not in text()
    assert page.locator(".rows__status a").inner_text().strip() == "Added to your message: 2"
    bring_who_row(page, 2)
    rows.nth(2).locator(".row__pick").click()
    assert rows.nth(2).locator(".row__pick").get_attribute("aria-pressed") == "false"
    assert text().endswith(f" — {c[0]}")
    assert page.locator(".rows__status a").inner_text().strip() == "Added to your message"
    assert "Removed from your message" in page.locator(".rows__status .vh").text_content()


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_the_email_link_carries_the_ticks_too(open_site, path):
    """2026-12-26: "or by email" opened an empty letter whatever was ticked. Now
    the letter holds the Telegram message, and goes back to its subject alone
    when nothing is ticked."""
    page, _ = open_site(path=path)
    link = page.locator(".contact__mail a")
    plain = link.get_attribute("href")
    letter = lambda: page.evaluate("h => decodeURIComponent(h.split('&body=')[1] || '')", link.get_attribute("href"))
    message = lambda: _decoded_text(page, page.locator(_CTA).get_attribute("href"))
    rows = page.locator(".rows > li:not(.rows__kid)")
    for i in (0, 1):
        bring_who_row(page, i)
        rows.nth(i).locator(".row__pick").click()
        assert rows.nth(i).get_attribute("data-prefill-en") in letter()
        assert letter() == message() and link.get_attribute("href").startswith(plain + "&body=")
    page.locator(".masthead .langswitch").click()
    assert rows.nth(1).get_attribute("data-prefill-ru") in letter() and letter() == message()
    assert link.get_attribute("href").startswith(link.get_attribute("data-href-ru") + "&body=")
    page.locator(".masthead .langswitch").click()
    for i in (1, 0):
        bring_who_row(page, i)
        rows.nth(i).locator(".row__pick").click()
    assert link.get_attribute("href") == plain


# The plain rows' hint and boxes (2026-12-15) went with the last plain list:
# all three discipline pages show §03 as a chain since 2026-12-22, and its
# hint and button are tested in tests/test_chain.py.


def test_home_does_not_repeat_the_offer(open_site):
    """Igor, 2026-12-15: an offer in the hero and one at the end of the photo
    view were too many "message me"s. Home keeps the masthead's, the contact
    section's and the phone's contact bar."""
    page, _ = open_site(reduced_motion=True)
    assert page.locator(".page-cta").count() == 0
    assert page.locator('#hero a[href*="t.me"], #collage .view__end a[href*="t.me"]').count() == 0


def test_rows_are_keyboard_operable(open_site):
    """Tab to a row button, press Enter — it toggles, natively, because it is
    a real <button> (the origin mark's hit-regions are the house precedent)."""
    page, _ = open_site(path="english/")
    pick = page.locator(".rows > li:not(.rows__kid)").first.locator(".row__pick")
    pick.focus()
    assert page.evaluate(
        "document.activeElement === document.querySelector('.rows > li:not(.rows__kid) .row__pick')"
    )
    page.keyboard.press("Enter")
    assert pick.get_attribute("aria-pressed") == "true"
    page.keyboard.press("Enter")
    assert pick.get_attribute("aria-pressed") == "false"


def test_who_rows_are_plain_and_cta_static_without_js(open_site):
    page, _ = open_site(java_script_enabled=False, path="english/")
    assert page.locator(".row__pick").count() == 0
    assert not page.locator(".rows__hint").is_visible()
    cta = page.locator(_CTA)
    assert cta.get_attribute("href") == cta.get_attribute("data-href-en")


# --- J2 (Jury Pass II): the rows above were selectable with no way to tell —
# the only visible state was "picked". A resting mark now lives in the same
# -14px gutter, at --rule's hairline weight, brightening to --ink-target on
# pick; a one-line instruction sits under the section's h2. ---


def _before_style(page, locator):
    return page.evaluate(
        "el => { const cs = getComputedStyle(el, '::before'); "
        "return { opacity: cs.opacity, background: cs.backgroundColor }; }",
        locator.element_handle(),
    )


def test_who_rows_show_a_mark_only_when_picked(open_site):
    """2026-11-24 (Igor, "one edge"): the resting hairline at each row's left
    was a third edge beside the full-width rules; it is gone, and the ink
    rule shows only on the picked row."""
    page, _ = open_site(path="climbing/")
    row = page.locator(".rows > li:not(.rows__kid)").first
    assert _before_style(page, row)["opacity"] == "0"
    row.locator(".row__pick").click()
    page.wait_for_timeout(700)   # the opacity transition is --t (.6s)
    assert _before_style(page, row)["opacity"] == "1"


def test_who_rows_resting_mark_is_absent_without_js(open_site):
    """The overlay <button> that makes a row clickable is JS-only (see the
    test above); the resting mark that promises "this does something" must
    degrade with it, or a no-JS reader gets a mark for an interaction that
    isn't there."""
    page, _ = open_site(java_script_enabled=False, path="english/")
    row = page.locator(".rows > li:not(.rows__kid)").first
    assert _before_style(page, row)["opacity"] == "0"


def test_who_section_lede_says_who_it_is_for_in_plain_weight(open_site):
    """Reversal recorded: the J2 "rows are clickable" line stays gone (Igor,
    2026-09-23), but aecf188 (2026-11-23) put a different line under the
    heading: who the page is for, moved from "How sessions run". Since
    2026-11-24 it is plain weight, not bold."""
    for path in ("english/", "chess/", "climbing/"):
        for lang in ("en", "ru"):
            page, _ = open_site(lang=lang, path=path)
            assert page.locator("#who .sec__lede p:visible").count() == 1, (path, lang)
            assert page.locator("#who .sec__lede strong").count() == 0, (path, lang)



# --- SITE-PLAN C2 (2026-11-20): "See me at work" carries real frames from the
# gallery, inside its one link: three, one per discipline, English first
# (five small ones until 2026-12-24). The crop is taller on a phone. ---

def test_proof_band_shows_photos_inside_its_one_link(open_site):
    for viewport, crop in ((WIDE, 4 / 5), (NARROW, 2 / 3)):
        page, _ = open_site(viewport=viewport, has_touch=viewport is NARROW)
        strip = page.locator(".proof .proof__link .proof__strip")
        assert strip.count() == 1
        imgs = strip.locator("img")
        assert imgs.count() == 3
        page.locator(".proof").scroll_into_view_if_needed()
        for i, shelf in enumerate(("en-", "chess-", "climb-")):
            src = imgs.nth(i).get_attribute("src")
            assert src.startswith("assets/collage/" + shelf), src
            ratio = imgs.nth(i).evaluate("el => el.getBoundingClientRect().width / el.getBoundingClientRect().height")
            assert abs(ratio - crop) < 0.02
        # decoration inside a named link: the link's name is still the words
        assert strip.get_attribute("aria-hidden") == "true"
        assert page.locator(".proof .proof__link").get_attribute("href") == "#collage"
        assert page.evaluate("document.documentElement.scrollWidth") <= viewport["width"]


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 344, 360, 375, 390, 412, 430, 1280])
def test_the_photo_link_is_one_line_with_its_arrow(open_site, lang, width):
    page, _ = open_site(viewport={"width": width, "height": 800}, lang=lang, reduced_motion=True)
    text = page.locator(".proof .proof__text").bounding_box()
    arrow = page.locator(".proof .proof__arrow").bounding_box()
    lines = page.locator(".proof .proof__text").evaluate(
        "el => { const r = document.createRange(); r.selectNodeContents(el); return r.getClientRects().length; }")
    assert lines == 1
    assert text["y"] <= arrow["y"] <= text["y"] + text["height"]
    assert arrow["x"] >= text["x"] + text["width"]


# --- 2026-12-05: home's §02 sets the five around the chain closed into a loop
# from 1024px (vignettes.py loop), one name beside each face-on link; below
# that the loop is hidden and the five are rows, each name with its line. ---

@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [1024, 1280, 1600])
def test_home_method_loop_names_sit_clear_of_each_other(open_site, lang, width):
    page, _ = open_site(viewport={"width": width, "height": 900}, lang=lang, reduced_motion=True)
    assert page.locator("#method .vig--loop").is_visible()
    assert not page.locator("#method .vig--chain").is_visible()
    boxes = page.locator("#method .mech__loop .mechanism").evaluate_all(
        "els => els.map(e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; })")
    assert len(boxes) == 5
    more = page.locator("#method .mech__more:visible").bounding_box()
    loop = page.locator("#method .mech__loop").bounding_box()
    def apart(a, b): return a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]
    for i in range(5):
        for j in range(i + 1, 5):
            assert apart(boxes[i], boxes[j]), (i, j, boxes)
        assert boxes[i][3] <= more["y"], ("a name runs into the line below", i, boxes[i], more)
        assert boxes[i][3] <= loop["y"] + loop["height"] + 1, ("a name hangs out of the loop's box", i)
        assert boxes[i][0] >= 0 and boxes[i][2] <= width, ("a name leaves the screen", i)
    assert page.evaluate("document.documentElement.scrollWidth - innerWidth") <= 0


@pytest.mark.parametrize("width", [375, 1023])
def test_home_method_is_rows_below_the_loop(open_site, width):
    page, _ = open_site(viewport={"width": width, "height": 900}, reduced_motion=True)
    assert not page.locator("#method .vig--loop").is_visible()
    assert page.locator("#method .vig--chain").is_visible()
    rows = page.locator("#method .mechanism")
    assert rows.count() == 5
    for k in range(5):
        assert rows.nth(k).locator(".mech__title").is_visible()
        assert rows.nth(k).locator(".mech__line:visible").count() == 1


# --- 2026-12-06: four places that sat apart from the rest of the site. ---

CHANNEL_PAGES = ["index.html", "english/", "chess/", "climbing/", "notes/agree/"]


@pytest.mark.parametrize("path", CHANNEL_PAGES)
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_channels_share_one_row_from_1100px(open_site, path, lang):
    """The contact channels: one ruled row of three from 1100px on every page
    (the notes' ending had it first), the names at the pull-line size."""
    for width in (1100, 1280):
        page, _ = open_site(viewport={"width": width, "height": 900}, path=path, lang=lang)
        items = page.locator("#contact .channels > li")
        count = items.count()
        tops = {round(items.nth(k).bounding_box()["y"]) for k in range(count)}
        assert count == 3 and len(tops) == 1, (width, count, tops)
        for k in range(count):
            box = items.nth(k).locator("a").bounding_box()
            assert box["x"] + box["width"] <= width, "a channel runs off the screen"
            handle = items.nth(k).locator(".ch__v").bounding_box()
            assert handle["width"] <= box["width"], "a handle is wider than its column"
        size = page.locator("#contact .ch__k").first.evaluate("el => parseFloat(getComputedStyle(el).fontSize)")
        assert 21 <= size <= 29, size
        assert page.evaluate("document.documentElement.scrollWidth - innerWidth") <= 0


@pytest.mark.parametrize("width", [375, 1099])
def test_channels_stack_below_1100px(open_site, width):
    page, _ = open_site(viewport={"width": width, "height": 900}, path="chess/")
    items = page.locator("#contact .channels > li")
    assert items.count() == 3
    ys = [items.nth(k).bounding_box()["y"] for k in range(3)]
    assert ys == sorted(set(ys))


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_specimen_note_link_sits_under_the_correction(open_site, lang):
    """In the English ledger, on a wide screen, an open row puts the reason
    under the mistake and "Read the full note" beside it, under the correction."""
    page, _ = open_site(viewport=WIDE, path="english/", lang=lang)
    for spec in page.locator(".spec").all():
        spec.evaluate("el => { el.open = true; }")
        why = spec.locator(".spec__why:visible").bounding_box()
        more = spec.locator(".spec__more").bounding_box()
        right = spec.locator(".right").bounding_box()
        assert abs(more["x"] - right["x"]) < 2 and more["x"] > why["x"] + why["width"]
        assert abs(more["y"] - why["y"]) < 12


@pytest.mark.parametrize("path,section", [
    ("english/", "who"), ("chess/", "who"), ("climbing/", "who"),
    ("chess/", "specimen"), ("climbing/", "specimen"), ("notes/", "notes"),
])
@pytest.mark.parametrize("width", [390, 1280])
def test_a_section_ends_on_one_gap_after_its_last_row(open_site, path, section, width):
    """A list's last row gives back its padding with its rule, so the space
    from the last line of text to the next section is the section's own
    padding, as everywhere else (it was 183-199px at 1280).

    main.js adds .rows__status, and the section's padding hangs off
    `.sec:has(> .rows__status)`. Chrome restyles a :has() ancestor with the
    next frame, so a read straight after load sometimes got the old 117px
    (2026-12-24). Two frames, then measure."""
    page, _ = open_site(viewport={"width": width, "height": 900}, path=path, reduced_motion=True)
    page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
    gap = page.evaluate("""(id) => {
        const s = document.getElementById(id); let max = 0;
        const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
        while (w.nextNode()) { const n = w.currentNode; if (!n.textContent.trim()) continue;
            const el = n.parentElement; if (!el.offsetParent || el.closest('.vh')) continue;
            const r = document.createRange(); r.selectNodeContents(n);
            for (const b of r.getClientRects()) if (b.height) max = Math.max(max, b.bottom); }
        return s.getBoundingClientRect().bottom - max; }""", section)
    assert gap <= 140, gap


def test_picking_the_last_who_row_never_shifts_the_page(open_site):
    page, _ = open_site(viewport=WIDE, path="climbing/", reduced_motion=True)
    nxt = page.locator("#contact")
    before = nxt.evaluate("el => el.getBoundingClientRect().top + scrollY")
    bring_who_row(page, page.locator("#who .rows > li:not(.rows__kid)").count() - 1)
    page.locator("#who .rows > li:not(.rows__kid)").last.locator(".row__pick").click()
    page.wait_for_timeout(300)
    assert page.locator("#who .rows__status a").is_visible()
    assert nxt.evaluate("el => el.getBoundingClientRect().top + scrollY") == before


@pytest.mark.parametrize("width", [900, 1024, 1280, 1440, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_climbing_door_stands_under_the_marks_stem(open_site, lang, width):
    """"Скалолазание" is wider than the door, and sat 15px right of the stem at
    1440px, with the lines under it (2027-01-02)."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 900}, reduced_motion=True)
    off = page.evaluate("""() => { const c = s => { const r = document.querySelector(s).getBoundingClientRect(); return r.left + r.width / 2; };
        return ['.door__name', '.door__facts', '.door__go'].map(s => c('.door--climbing ' + s) - c('.origin__mark')); }""")
    assert max(map(abs, off)) <= 1, off


@pytest.mark.parametrize("width", [375, 1280])
def test_homes_photos_and_notes_share_a_section_with_one_rule_above(open_site, width):
    """They closed §01 until 2027-01-02, each with a rule of its own."""
    page, _ = open_site(viewport={"width": width, "height": 800}, reduced_motion=True)
    work, link = (page.locator(s).bounding_box() for s in ("#work", "#work .proof"))
    assert abs(work["y"] - link["y"]) <= 1
    assert page.locator("#work .proof").evaluate("e => getComputedStyle(e).borderTopWidth") == "0px"
    assert page.locator("#work > .nstrip").count() == 1


@pytest.mark.parametrize("width", [375, 1280])
def test_the_name_story_closes_home_above_your_move(open_site, width):
    """Igor, 2027-01-02: it stood under the doors, repeating the mark and
    holding the reviews back. Its last words are the V and the Y, which
    "Your move" is drawn with."""
    page, _ = open_site(viewport={"width": width, "height": 900}, reduced_motion=True)
    assert page.evaluate("document.querySelector('.channels').nextElementSibling.classList.contains('namestory')")
    assert page.evaluate("document.querySelector('#contact').lastElementChild.classList.contains('namestory')")
    assert page.evaluate("document.querySelector('#main').lastElementChild.id") == "contact"
    assert page.locator("#origin .vig--runestone").count() == 0
    stone = page.locator(".namestory .vig--runestone").bounding_box()
    text = page.locator(".namestory__text:visible").bounding_box()
    if width < 900:
        assert stone["y"] + stone["height"] <= text["y"]
    else:
        assert stone["x"] + stone["width"] <= text["x"]


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 1280])
def test_the_hero_offer_is_a_message_button(open_site, path, theme, lang, width):
    """Igor, 2026-12-22: a message bubble, no arrow, where the offer was a line
    of text; solid green since 2027-01-01, and 3:1 or better from the page. Its
    words clear 4.5:1 at rest and under the pointer, and its tail, drawn below
    the box, never touches the link after it."""
    page, _ = open_site(path=path, theme=theme, lang=lang, viewport={"width": width, "height": 812},
                        has_touch=width < 600, reduced_motion=True)
    b = page.locator("#hero .page-cta--msg")
    assert b.count() == 1 and b.locator("svg").count() == 0
    look = """e => { const lum = c => { const [r, g, b] = c.match(/[\\d.]+/g).slice(0, 3).map(v => { v /= 255;
            return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
        const ground = getComputedStyle(e, '::before').backgroundColor, a = lum(getComputedStyle(e).color), g = lum(ground);
        const p = lum(getComputedStyle(document.body).backgroundColor);
        return {ground, stands: (Math.max(p, g) + .05) / (Math.min(p, g) + .05),
                ratio: (Math.max(a, g) + .05) / (Math.min(a, g) + .05)}; }"""
    rest = b.evaluate(look)
    assert rest["stands"] >= 3 and rest["ratio"] >= 4.5, rest
    b.focus()
    on = b.evaluate(look)
    assert on["ground"] != rest["ground"] and on["ratio"] >= 4.5, on
    box, after = b.bounding_box(), page.locator("#hero .page-hero__actions a:visible").nth(1).bounding_box()
    assert box["x"] >= 0 and box["x"] + box["width"] <= width
    assert box["height"] >= 44
    beside = after["x"] >= box["x"] + box["width"]
    assert beside or after["y"] >= box["y"] + box["height"] + 14 + 8, (box, after)


@pytest.mark.parametrize("path", ["index.html", "english/", "chess/", "climbing/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 900, 1280])
def test_a_label_stands_where_its_title_stands(open_site, path, lang, width):
    """2026-12-24: a centred title has a centred label, and the reviews' title
    starts at the left edge under its own; so do the method and who titles on
    a phone (2026-12-25). Measured on the ink (a Range's
    rects), since both boxes span the column wherever the words sit."""
    page, _ = open_site(path=path, lang=lang, viewport={"width": width, "height": 812},
                        has_touch=width < 600, reduced_motion=True)
    ink = page.evaluate("""() => {
        const ink = els => { let l = Infinity, r = -Infinity;
            for (const e of els) { const g = document.createRange(); g.selectNodeContents(e);
                for (const b of [...g.getClientRects(), ...[...e.querySelectorAll('svg')].map(s => s.getBoundingClientRect())])
                    if (b.width) { l = Math.min(l, b.left); r = Math.max(r, b.right); } }
            return [l, r]; };
        const out = {};
        for (const id of ['origin', 'voices', 'method', 'who']) {
            const s = document.getElementById(id); if (!s) continue;
            out[id] = [ink(s.querySelectorAll(':scope > .label > *')),
                       ink([...s.querySelectorAll('h2')].filter(h => h.offsetHeight).slice(0, 1))];
        }
        return out; }""")
    assert "method" in ink
    for sec, (label, title) in ink.items():
        assert label[0] >= 0 and label[1] <= width, (sec, label)
        if sec == "voices" or (width < 600 and sec in ("method", "who")):
            assert abs(label[0] - title[0]) < 4, (sec, label, title)
        else:
            assert abs(sum(label) - sum(title)) / 2 < 8, (sec, label, title)


# --- 2026-12-25: the phone review's fixes -------------------------------------

@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_face_shows_on_a_short_phone(open_site, lang):
    """iPhone SE, 553px between Safari's bars: the message bar used to cut the
    portrait at the eyes, 97px of it showing."""
    page, _ = open_site(viewport={"width": 375, "height": 553}, has_touch=True, lang=lang, reduced_motion=True)
    top = page.evaluate("[...document.querySelectorAll('.hero__portrait img')].find(i => i.offsetHeight).getBoundingClientRect().top")
    assert 553 - 56 - top >= 160


@pytest.mark.parametrize("path", ["", "english/"])
def test_a_long_intro_is_not_centred_on_a_phone(open_site, path):
    page, _ = open_site(path=path, viewport={"width": 390, "height": 664}, has_touch=True, reduced_motion=True)
    centred = page.evaluate("""() => [...document.querySelectorAll('.sec__head p, .sec__head h2, .sec > .label')]
        .filter(e => e.offsetHeight && getComputedStyle(e).textAlign === 'center'
            && e.offsetHeight / parseFloat(getComputedStyle(e).lineHeight) > 3.5).map(e => e.textContent.slice(0, 40))""")
    assert centred == []


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_the_hero_photo_fits_a_phone_held_sideways(open_site, path):
    page, _ = open_site(path=path, viewport={"width": 844, "height": 340}, has_touch=True, reduced_motion=True)
    assert page.locator(".page-hero__photo .collage__slot").bounding_box()["height"] <= 340

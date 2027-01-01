"""The motion system, with animation allowed: the hero plays and lands, and the
reveal rhythm fires once per element as it enters view."""

import re

import pytest

pytestmark = pytest.mark.slow


def _line_offsets(page):
    return page.evaluate(
        """() => [...document.querySelectorAll('.line__inner')]
            .filter(el => el.offsetParent !== null)
            .map(el => {
                const m = getComputedStyle(el).transform;
                if (!m || m === 'none') return 0;
                const p = m.match(/matrix\\(([^)]+)\\)/);
                return p ? parseFloat(p[1].split(',')[5]) : 0;
            })"""
    )


def test_hero_plays_and_settles_to_zero(open_site):
    page, _ = open_site()
    page.wait_for_function(
        "document.documentElement.classList.contains('hero-done')", timeout=6000
    )
    offsets = _line_offsets(page)
    assert offsets and all(abs(y) < 0.5 for y in offsets), offsets


def test_hero_replays_and_settles_after_language_switch(open_site):
    page, _ = open_site()
    page.wait_for_function(
        "document.documentElement.classList.contains('hero-done')", timeout=6000
    )
    page.locator(".masthead .langswitch").click()
    # class is cleared while the fresh tween runs, then re-set on complete
    page.wait_for_function(
        "document.documentElement.classList.contains('hero-done')", timeout=6000
    )
    offsets = _line_offsets(page)
    assert offsets and all(abs(y) < 0.5 for y in offsets), offsets
    # the Russian lines are the visible ones now
    assert page.locator('.hero__title span[data-l="ru"]').is_visible()


@pytest.mark.parametrize("path", ["index.html", "english/", "notes/feel/"])
def test_the_headline_and_mark_do_not_wait_for_the_scripts(site_url, browser, path):
    """On a slow phone the headline stayed blank for over a second after the
    rest of the page had painted: it waited for the fonts, GSAP and main.js
    (2026-12-25). It and the masthead mark now rise in CSS, so they land with
    those still on their way."""
    ctx = browser.new_context(viewport={"width": 375, "height": 780}, locale="en-US")
    page = ctx.new_page()
    page.route(re.compile(r"/(gsap|CustomEase|lenis|main)[^/]*\.js|\.woff2"), lambda r: None)   # never answered
    page.goto(f"{site_url}/{path}", wait_until="commit")
    page.locator(".line__inner:visible").first.wait_for()
    page.wait_for_function("""() => {
        const lines = [...document.querySelectorAll('.line__inner')].filter(e => e.offsetParent);
        const y = e => new DOMMatrix(getComputedStyle(e).transform).m42;
        return lines.length && lines.every(e => Math.abs(y(e)) < .5)
            && parseFloat(getComputedStyle(document.querySelector('#lockClipStem rect')).height) > 43;
    }""", timeout=4000)
    assert page.evaluate("typeof gsap") == "undefined"
    ctx.close()


@pytest.mark.parametrize("height", [800, 900, 1080])
def test_hero_foot_is_visible_at_rest_without_scrolling(open_site, height):
    """.hero is min-height:100svh, so .hero__foot (.stand + .scrollcue) sits
    near the very bottom of the viewport at load. .scrollcue's only job is
    to invite the scroll, so it above all must not require scrolling to
    appear. It once did, when the hero's reveals shared the page observer's
    -20% band. Since 2026-12-04 the hero holds no .reveal at all: its text
    paints with the first frame instead of waiting ~0.8s on a phone for
    main.js, so this checks at load, with no wait for an entrance."""
    page, _ = open_site(viewport={"width": 1280, "height": height})
    for selector in (".scrollcue", ".stand:visible"):
        el = page.locator(selector)
        opacity = el.evaluate("el => parseFloat(getComputedStyle(el).opacity)")
        assert opacity > 0.99, f"{selector} at {height}px: opacity {opacity}"
        assert "reveal" not in (el.get_attribute("class") or "").split()
        assert el.evaluate("el => el.getBoundingClientRect().bottom <= innerHeight"), \
            f"{selector} at {height}px: below the first screen"


def test_reveals_start_hidden_then_show_on_scroll(open_site):
    page, _ = open_site()
    # a reveal well below the fold is still hidden right after load
    contact_label = page.locator("#contact .label.reveal")
    assert contact_label.evaluate("el => parseFloat(getComputedStyle(el).opacity)") < 0.1

    contact_label.scroll_into_view_if_needed()
    page.wait_for_timeout(1400)
    assert contact_label.evaluate("el => parseFloat(getComputedStyle(el).opacity)") > 0.95
    assert "is-in" in contact_label.get_attribute("class")


def test_every_reveal_eventually_resolves_visible(open_site):
    page, _ = open_site()
    page.evaluate(
        """async () => {
            for (let y = 0; y <= document.body.scrollHeight; y += 400) {
                window.scrollTo(0, y);
                await new Promise(r => setTimeout(r, 120));
            }
            window.scrollTo(0, 0);
        }"""
    )
    page.wait_for_timeout(1600)
    stuck = page.evaluate(
        """() => [...document.querySelectorAll('.reveal')]
            .filter(el => el.offsetParent !== null
                && parseFloat(getComputedStyle(el).opacity) < 0.9).length"""
    )
    assert stuck == 0


def test_door_keyboard_focus_previews_its_stroke(open_site):
    """Discipline pages, Stage 1 (2026-10-31): the readout became three doors
    and the mark's strokes became links, so nothing is committed on the home
    page any more. What survives of D2 is the preview: tabbing to a door
    lights its stroke, dims the other two, and leaves aria-pressed alone."""
    page, _ = open_site()
    door = page.locator('#origin .door[data-discipline="chess"]')
    door.focus()
    page.wait_for_timeout(200)
    assert page.locator("#origin .glyph__part--right").evaluate("el => el.classList.contains('is-active')")
    assert page.locator("#origin .glyph__part--left").evaluate("el => el.classList.contains('is-dim')")
    assert door.evaluate("el => el.classList.contains('is-active')")
    assert door.get_attribute("aria-pressed") is None


def test_door_enter_goes_to_its_page(open_site):
    """The doors are links: Enter on one is navigation to that discipline's
    page, keeping the language the reader chose."""
    page, _ = open_site(lang="ru")
    page.locator('#origin .door[data-discipline="climbing"]').focus()
    with page.expect_navigation():
        page.keyboard.press("Enter")
    assert page.url.endswith("/climbing/")
    assert page.evaluate("document.documentElement.dataset.lang") == "ru"


def test_origin_mark_hover_previews_between_disciplines(open_site):
    """Unchanged behaviour, renamed and reworded for Stage D2 (2026-09-15):
    hover was already ink-only (it never touched aria-pressed), so it reads
    correctly today as a PREVIEW rather than a "switch" — this test's
    assertions didn't need to change, only what to call what they're
    guarding."""
    page, _ = open_site()
    english = page.locator('#origin .origin__hit[data-discipline="english"]')
    english.scroll_into_view_if_needed()
    page.wait_for_timeout(300)
    english.hover()
    page.wait_for_timeout(700)
    assert page.locator('#origin .glyph__part--left').evaluate("el => el.classList.contains('is-active')")

    page.locator('#origin .origin__hit[data-discipline="climbing"]').hover()
    page.wait_for_timeout(700)
    stem = page.locator('#origin .glyph__part--stem')
    assert stem.evaluate("el => el.classList.contains('is-active')")
    assert not stem.evaluate("el => el.classList.contains('is-dim')")
    left = page.locator('#origin .glyph__part--left')
    assert left.evaluate("el => el.classList.contains('is-dim')")


def test_origin_mark_rests_with_all_three_strokes_lit(open_site):
    """C6's English-lit rest state belonged to the single-page readout, where
    English was the committed default. On the home page the mark is now a
    set of three doors, none of them preselected, so it rests with all three
    strokes at full ink (initOrigin's `navigates` case). Checked immediately
    at load, before the idle hint can run."""
    page, _ = open_site()
    page.wait_for_timeout(100)
    for part in ("left", "right", "stem"):
        assert not page.locator(f"#origin .glyph__part--{part}").evaluate(
            "el => el.classList.contains('is-dim')"), part


# --- J7 (Jury Pass II, 2026-09-12): the mark's two unlit strokes rested at
# a ~32%-toward-bg blend, faint enough next to the same mark at full ink in
# the header 400px above that the jury read it as a bug. Raised to ~50% —
# Igor's middle option, keeping C6's lit-English rest state rather than
# reverting to neutral. Checked directly at load, in both themes, since
# that's the state the finding is about. ---

@pytest.mark.parametrize(
    "theme,amber_dim,green_dim",
    [(None, "rgb(208, 180, 132)", "rgb(150, 168, 147)"),
     ("dark", "rgb(98, 74, 31)", "rgb(48, 73, 54)")],
)
def test_origin_mark_dim_strokes_use_the_raised_floor(open_site, theme, amber_dim, green_dim):
    """The raised floor now shows while a door is previewed, the only time
    the home page's mark dims anything: previewing chess dims English's
    amber stroke and climbing's green one."""
    page, _ = open_site(theme=theme, reduced_motion=True)
    page.locator('#origin .door[data-discipline="chess"]').focus()
    page.wait_for_timeout(700)   # the fill eases over --t
    left_fill = page.locator("#origin .glyph__part--left").evaluate("el => getComputedStyle(el).fill")
    stem_fill = page.locator("#origin .glyph__part--stem").evaluate("el => getComputedStyle(el).fill")
    assert left_fill == amber_dim
    assert stem_fill == green_dim


def test_glyph_dim_state_is_a_solid_fill_not_partial_opacity(open_site):
    """C5: dimming used to be opacity: .32, which blends with whatever
    renders behind the shape — including the *other* glyph part it overlaps
    at the mark's shared vertex, muddying exactly the seam the keyline below
    keeps clean. Explicit solid fill tokens per theme instead: full opacity,
    a real colour that can't bleed into a neighbour."""
    page, _ = open_site(theme="dark")
    page.locator("#origin").scroll_into_view_if_needed()
    page.locator('#origin .origin__hit[data-discipline="climbing"]').hover()
    page.wait_for_timeout(700)
    left = page.locator("#origin .glyph__part--left")
    assert left.evaluate("el => getComputedStyle(el).opacity") == "1"
    # J7 (Jury Pass II, 2026-09-12): --amber-dim raised from #4A3B21 to
    # #624A1F (a ~32%-toward-bg blend to a ~50% one) — the literal below is
    # the token's value, not the property this test guards (solid fill vs
    # partial opacity), so it's updated in place rather than counted as a
    # loosened assertion.
    assert left.evaluate("el => getComputedStyle(el).fill") == "rgb(98, 74, 31)"  # --amber-dim


def test_stem_no_longer_gets_an_extra_scale_on_activation(open_site):
    """C5: the stem used to scale(1.1) on activation — an intensity of
    feedback the two arms structurally can't match (they're clipped halves
    of one shared path; scaling would tear the clip from the mark
    underneath). Dropped rather than added to the arms, so colour is the one
    channel all three hit regions carry identically."""
    page, _ = open_site()
    page.locator("#origin").scroll_into_view_if_needed()
    page.locator('#origin .origin__hit[data-discipline="climbing"]').hover()
    page.wait_for_timeout(700)
    transform = page.locator("#origin .glyph__part--stem").evaluate(
        "el => getComputedStyle(el).transform"
    )
    assert transform in ("none", "matrix(1, 0, 0, 1, 0, 0)")


def test_the_big_mark_is_the_mastheads_mark(open_site):
    """Igor, 2027-01-02: the two differed where the green ends. The big one had
    the stem over the V and a --bg outline on every stroke; the original is the
    stem first, the V over it, at full width. Home keeps one thing of its own,
    a pale gap between the two, as a separate shape."""
    page, _ = open_site(reduced_motion=True)
    marks = page.evaluate("""() => {
        const strokes = (sel, v) => [...document.querySelectorAll(sel)].map(e => {
            const shape = e.tagName === 'use' ? document.querySelector(e.getAttribute('href')) : e;
            const c = getComputedStyle(e);
            return [shape.getAttribute('d'), c.fill, c.stroke];
        });
        return [strokes('.masthead .lockmark__part'), strokes('#origin .glyph__part')];
    }""")
    assert len(marks[0]) == 3 and marks[0] == marks[1], marks
    assert marks[1][0][0].startswith("M 44.5 50"), "the stem is painted first"
    order = page.evaluate("""() => [...document.querySelectorAll('#origin .glyph > use, #origin .glyph > path')]
        .map(e => e.getAttribute('class').split('--').pop())""")
    assert order == ["stem", "glyph__gap", "left", "right"], order
    gap = page.locator("#origin .glyph__gap").evaluate(
        "el => { const c = getComputedStyle(el), b = getComputedStyle(document.body).backgroundColor; return [c.fill, c.stroke === b, c.strokeWidth]; }")
    assert gap == ["none", True, "2.5px"], gap
    # the V's halves overlap, or a hair of the page shows between them
    for clip in ("lockClip", "glyphClip"):
        box = {side: page.locator(f"#{clip}{side} rect").evaluate("el => { const b = el.getBBox(); return [b.x, b.width]; }")
               for side in ("Left", "Right")}
        assert box["Left"] == [0, 53] and box["Right"][0] == 50, box


def _progress_scale_x(page):
    return page.evaluate(
        """() => {
            const el = document.querySelector('.progress__fill--specimen');
            const t = getComputedStyle(el).transform;
            if (!t || t === 'none') return 1;   // no matrix => identity => full width
            return parseFloat(t.slice(t.indexOf('(') + 1).split(',')[0]);
        }"""
    )


def _resolve_var(page, name):
    return page.evaluate(
        """name => {
            const d = document.createElement('span');
            d.style.color = `var(${name})`;
            document.body.appendChild(d);
            const c = getComputedStyle(d).color;
            d.remove();
            return c;
        }""",
        name,
    )


def test_progress_rule_tracks_scroll(open_site):
    """Spark Order S3 / move 20: a 1px rule on the masthead's bottom edge
    scales with scroll depth. Sampled at the top, middle and end of the
    document — strictly increasing, ~0 at the top and ~full width at the end."""
    page, _ = open_site()
    page.wait_for_timeout(300)

    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(250)
    top = _progress_scale_x(page)

    page.evaluate(
        "window.scrollTo(0, (document.documentElement.scrollHeight - innerHeight) * 0.5)"
    )
    page.wait_for_timeout(450)
    mid = _progress_scale_x(page)

    page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight)")
    page.wait_for_timeout(650)
    end = _progress_scale_x(page)

    assert top < 0.05, f"top scaleX {top}"
    assert top < mid < end, (top, mid, end)
    assert end > 0.95, f"end scaleX {end}"


@pytest.mark.parametrize("scheme", ["dark", "light"])
def test_progress_rule_switches_ink_at_origin(open_site, scheme):
    """S3 / move 20: above the ink switch the rule carries specimen ink; from
    there down, target ink. The switch is an opacity crossfade between two
    fills that each keep their own token — never an amber->green interpolation
    (a third colour by the back door). Verified in both pairs.

    Trifecta Order D / Stage D1 (2026-09-15): the switch used to anchor to
    #origin (then 4-of-6 down the page). #origin moved to position 1, so
    main.js re-anchored the switch to #disciplines, which inherited #origin's
    old page depth. 2026-09-18: #disciplines (§04 "Three domains") was
    folded into §03, so main.js re-anchored again, to #who — this test now
    scrolls to #who rather than #origin or #disciplines — the .past-origin
    class name itself is unchanged (see main.js).
    """
    page, _ = open_site(theme=scheme)
    page.wait_for_timeout(300)

    specimen = page.locator(".progress__fill--specimen")
    target = page.locator(".progress__fill--target")
    assert specimen.evaluate("el => getComputedStyle(el).backgroundColor") == _resolve_var(
        page, "--ink-specimen"
    )
    assert target.evaluate("el => getComputedStyle(el).backgroundColor") == _resolve_var(
        page, "--ink-target"
    )

    # at the top of the page the target ink has not crossfaded in yet
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(750)
    assert float(target.evaluate("el => getComputedStyle(el).opacity")) < 0.05
    assert "past-origin" not in (page.locator("html").get_attribute("class") or "")

    # scrolled to the switch (#who; #origin on the home page since the
    # discipline pages, where #who no longer exists): .past-origin is set
    switch_y = page.evaluate(
        "(document.getElementById('who') || document.getElementById('origin')).getBoundingClientRect().top"
        " + (window.__lenis ? window.__lenis.scroll : window.scrollY)"
    )
    page.evaluate(f"window.scrollTo(0, {switch_y} + 8)")
    page.wait_for_timeout(900)
    assert "past-origin" in (page.locator("html").get_attribute("class") or "")
    assert float(target.evaluate("el => getComputedStyle(el).opacity")) > 0.95


# --- Spark Order S4 / move 02: the custom dot borrows the page's two
# accents — specimen amber over a control inside #specimen, target green
# over the contact CTA. Colour lives in the stylesheet off --ink-*; main.js
# only toggles .is-specimen / .is-target on .cursor. ---

@pytest.mark.parametrize("theme", ["light", "dark"])
def test_the_hero_button_is_the_one_solid_green(open_site, theme):
    """Igor, 2027-01-01: the button is --green itself, so one thing on the page
    is loud; the contact headline keeps its pale bubble. The dot takes the
    button's words' ink: either accent would fade on the green."""
    page, _ = open_site(path="chess/", theme=theme)
    ground = "s => getComputedStyle(document.querySelector(s), '::before').backgroundColor"
    assert page.evaluate(ground, ".page-cta--msg") == _resolve_var(page, "--offer")
    assert page.evaluate(ground, ".contact__cta") == _resolve_var(page, "--sage")
    page.locator(".page-cta--msg").hover()
    page.wait_for_timeout(900)
    dot = page.locator(".cursor__dot").evaluate("el => getComputedStyle(el).backgroundColor")
    assert dot == _resolve_var(page, "--offer-ink")


@pytest.mark.parametrize("path", ["chess/", "notes/calculation/"])
def test_black_pieces_have_a_heavier_outline_on_charcoal(open_site, path):
    """Igor, 2026-12-27: there a black piece is nothing but its outline."""
    look = """[...new Set([...document.querySelectorAll('.piece--b.piece--flat :is(.piece__line, .piece__cut)')]
        .map(e => getComputedStyle(e).strokeWidth))]"""
    assert open_site(path=path, theme="dark")[0].evaluate(look) == ["2.1px"]
    assert open_site(path=path, theme="light")[0].evaluate(look) == ["1.1px"]


def test_cursor_takes_target_ink_over_the_contact_cta(open_site):
    # theme="dark": --cursor-active-ink is target green on charcoal but specimen
    # amber on cream (C15), so this assertion is charcoal's.
    page, _ = open_site(theme="dark")
    cursor = page.locator(".cursor")
    dot = page.locator(".cursor__dot")

    page.locator(".contact__cta").hover()
    page.wait_for_timeout(200)
    assert "is-target" in (cursor.get_attribute("class") or "")
    # .cursor__dot transitions its background over --t, so let it settle
    page.wait_for_timeout(700)
    # the headline is a sage bubble since 2026-12-24, where green would vanish
    assert dot.evaluate("el => getComputedStyle(el).backgroundColor") == _resolve_var(
        page, "--message-dot"
    )

    # leaving the target clears the accent again
    page.mouse.move(5, 5)
    page.wait_for_timeout(200)
    cls = cursor.get_attribute("class") or ""
    assert "is-target" not in cls and "is-specimen" not in cls
    assert "on-message" not in cls


def test_cursor_keeps_the_accent_over_a_notes_plain_headline(open_site):
    """A note's contact headline is text on the page, not a bubble: the
    bubble's cream dot would vanish on cream paper."""
    page, _ = open_site(path="notes/feel/", theme="light")
    page.locator(".contact__cta").hover()
    page.wait_for_timeout(900)
    assert page.locator(".cursor__dot").evaluate(
        "el => getComputedStyle(el).backgroundColor") == _resolve_var(page, "--cursor-active-ink")


def test_cursor_takes_specimen_ink_over_a_control_inside_specimen(open_site):
    """The delegated handler keys the dot's ink off `closest('#specimen')`.
    Each ledger row's <summary> is the control there."""
    page, _ = open_site(path="english/")
    prompt = page.locator("#specimen summary").nth(1)
    # the prompt itself, not just the section: on /english/ it sits below the
    # fold, and hover() would otherwise scroll it in under a still pointer
    prompt.scroll_into_view_if_needed()
    page.wait_for_timeout(1500)   # let the reveal and Lenis settle so the link stops moving
    prompt.hover()
    page.wait_for_timeout(200)

    cursor = page.locator(".cursor")
    assert "is-specimen" in (cursor.get_attribute("class") or "")
    page.wait_for_timeout(700)   # let .cursor__dot's background transition finish
    assert page.locator(".cursor__dot").evaluate(
        "el => getComputedStyle(el).backgroundColor"
    ) == _resolve_var(page, "--ink-specimen")


@pytest.mark.parametrize(
    "scheme,active_token",
    [("dark", "--ink-target"), ("light", "--ink-specimen")],
)
def test_cursor_active_ink_follows_the_theme(open_site, scheme, active_token):
    """C15 (2026-09-07): the dot's active fill is --cursor-active-ink — target
    green on charcoal, specimen amber on cream (Igor's call: green read muddy on
    the warm ground). The generic active state and .is-target both read from it,
    so the contact CTA follows the theme too; .is-specimen stays amber in both."""
    page, _ = open_site(theme=scheme)
    dot = page.locator(".cursor__dot")

    # generic control: the hero scrollcue link. Wait for its reveal to land
    # first: Playwright reads "stable" while the cue still sits out its
    # stagger delay 24px low, hovers there, and the cue then rises out from
    # under the pointer (mouseout) — a race in the test, not in the page.
    page.wait_for_function(
        "getComputedStyle(document.querySelector('.scrollcue')).transform === 'none'"
        " || new DOMMatrix(getComputedStyle(document.querySelector('.scrollcue')).transform).f === 0"
    )
    page.locator(".scrollcue").hover()
    page.wait_for_timeout(200)
    assert "cursor-active" in (page.locator("html").get_attribute("class") or "")
    page.wait_for_timeout(700)
    generic = dot.evaluate("el => getComputedStyle(el).backgroundColor")
    assert generic == _resolve_var(page, "--cursor-active-ink")
    assert generic == _resolve_var(page, active_token)

    # over the contact bubble: the same accent on cream, the words' cream on
    # charcoal (2026-12-24)
    page.locator(".contact__cta").hover()
    page.wait_for_timeout(200)
    assert "is-target" in (page.locator(".cursor").get_attribute("class") or "")
    page.wait_for_timeout(700)
    assert dot.evaluate("el => getComputedStyle(el).backgroundColor") == _resolve_var(
        page, "--message-dot"
    )

    if scheme == "light":
        assert generic != _resolve_var(page, "--ink-target"), (
            "on cream the active dot must be amber, not green"
        )


def test_cursor_absent_on_touch_devices(open_site):
    """initCursor() returns early without a fine pointer, so the dot is never
    shown and the native pointer is never hidden."""
    page, _ = open_site(has_touch=True)
    assert page.evaluate("matchMedia('(pointer: coarse)').matches")
    page.mouse.move(200, 300)
    page.mouse.move(400, 400)
    page.wait_for_timeout(200)
    assert not page.evaluate(
        "document.documentElement.classList.contains('has-cursor')"
    )
    assert page.locator(".cursor").evaluate("el => getComputedStyle(el).display") == "none"


def _translate_xy(page, selector):
    """(tx, ty) from the element's computed transform matrix; (0, 0) for none."""
    return page.locator(selector).evaluate(
        """el => {
            const t = getComputedStyle(el).transform;
            if (!t || t === 'none') return [0, 0];
            const m = t.match(/matrix\\(([^)]+)\\)/);
            if (!m) return [0, 0];
            const p = m[1].split(',').map(Number);
            return [p[4], p[5]];
        }"""
    )


def test_magnetic_pull_moves_a_control_but_not_a_text_link(open_site):
    """C16 (2026-09-07): initMagnetic is back, scoped to .tool.
    A hovered control eases toward the pointer and returns to rest on leave;
    a text link that also carries data-magnetic gets the dot's colour cue but
    never moves."""
    page, _ = open_site()
    page.mouse.move(400, 300)

    sw = page.locator(".tools__group--util .langswitch")
    box = sw.bounding_box()
    sw.hover()                      # enter → the field captures the box at centre
    page.wait_for_timeout(150)
    # a point near the right edge, vertically centred: a clear +x pull, ~0 y
    page.mouse.move(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
    page.wait_for_timeout(500)      # quickTo runs over D.state (0.6s)
    tx, ty = _translate_xy(page, ".tools__group--util .langswitch")
    assert tx > 1.5, f"the switch should be pulled toward the pointer (tx={tx})"
    assert abs(ty) < 3, f"a mid-height hover pulls almost pure-x (ty={ty})"

    # leaving retargets the same tween back to rest
    page.mouse.move(400, 300)
    page.wait_for_timeout(700)
    tx, ty = _translate_xy(page, ".tools__group--util .langswitch")
    assert abs(tx) < 0.5 and abs(ty) < 0.5, "the switch must settle back to rest"

    # a text link with data-magnetic (the hero scrollcue) never moves
    cue = page.locator(".scrollcue")
    cbox = cue.bounding_box()
    cue.hover()
    page.wait_for_timeout(150)
    page.mouse.move(cbox["x"] + cbox["width"] - 2, cbox["y"] + cbox["height"] / 2)
    page.wait_for_timeout(500)
    assert "cursor-active" in (page.locator("html").get_attribute("class") or "")  # colour cue on
    tx, ty = _translate_xy(page, ".scrollcue")
    assert tx == 0 and ty == 0, f"a text link must not be pulled (tx={tx}, ty={ty})"


def test_magnetic_pull_reaches_the_origin_mark(open_site):
    """C17 (2026-09-07): the §04 origin mark (interactive V glyph) joins the
    pull. It is also a .reveal target, so initMagnetic drops `transform` from
    its transition on the first enter and GSAP owns the channel: the mark eases
    toward the pointer and back to rest, and the lighting still works."""
    page, _ = open_site()
    mark = page.locator("#origin .origin__mark")
    mark.scroll_into_view_if_needed()
    # D2.5: the mark's reveal is sequenced after the hero lands rather than
    # fired on its own visibility — wait for that handoff first.
    page.wait_for_function(
        "document.documentElement.classList.contains('hero-done')", timeout=6000
    )
    page.wait_for_timeout(1200)          # let the reveal rise + glyph draw settle
    # revealed and settled: transform is back to none before any hover
    tx, ty = _translate_xy(page, "#origin .origin__mark")
    assert abs(tx) < 0.5 and abs(ty) < 0.5

    box = mark.bounding_box()
    mark.hover()
    page.wait_for_timeout(150)
    page.mouse.move(box["x"] + box["width"] - 3, box["y"] + box["height"] / 2)
    page.wait_for_timeout(500)
    tx, ty = _translate_xy(page, "#origin .origin__mark")
    assert tx > 1.5, f"the origin mark should be pulled toward the pointer (tx={tx})"
    # the transform channel was handed over — no `transform` left in the transition
    assert page.locator("#origin .origin__mark").evaluate(
        "el => el.style.transitionProperty"
    ) == "opacity"
    # lighting still responds: hovering the chess stroke lights its door
    page.locator("#origin .origin__hit--right").hover()
    page.wait_for_timeout(200)
    assert page.locator('#origin .door[data-discipline="chess"]').evaluate(
        "el => el.classList.contains('is-active')"
    )

    page.mouse.move(400, 300)
    page.wait_for_timeout(700)
    tx, ty = _translate_xy(page, "#origin .origin__mark")
    assert abs(tx) < 0.5 and abs(ty) < 0.5, "the mark must settle back to rest"


def test_magnetic_pull_absent_under_reduced_motion(open_site):
    """initMagnetic sits past the reduced-motion return, and the sheet pins the
    controls flat as well — a reduce reader gets no nudge."""
    page, _ = open_site(reduced_motion=True)
    sw = page.locator(".tools__group--util .langswitch")
    box = sw.bounding_box()
    sw.hover()
    page.wait_for_timeout(150)
    page.mouse.move(box["x"] + box["width"] - 2, box["y"] + box["height"] / 2)
    page.wait_for_timeout(400)
    tx, ty = _translate_xy(page, ".tools__group--util .langswitch")
    assert tx == 0 and ty == 0


def _uncover_footer(page):
    """The footer is a curtain (2026-09-26): pinned beneath <main> at the
    viewport's bottom edge, so it is geometrically "in view" the whole time and
    scroll_into_view_if_needed() is a no-op that leaves it covered. A reader
    reaches it by scrolling to the end — so do that."""
    page.evaluate(
        "window.__lenis ? window.__lenis.scrollTo(1e7, {immediate: true})"
        " : window.scrollTo(0, 1e7)"
    )
    page.wait_for_timeout(300)


def test_back_to_top_returns_from_the_footer_to_hero(open_site):
    """P15: the footer used to be a dead end after 7,500px of scroll — no
    way back up. Goes through the same in-page Lenis link wiring every
    other #-href on the page already uses, not a new mechanism."""
    page, _ = open_site()
    page.locator("#top").scroll_into_view_if_needed()  # no-op, just settles the page first
    _uncover_footer(page)
    assert page.evaluate("window.scrollY") > 4000
    page.locator(".foot__top").click()
    page.wait_for_function("window.scrollY < 50", timeout=3000)


def test_footer_is_a_curtain_covered_by_main_until_the_end(open_site):
    """2026-09-26: <main> lifts off a footer pinned beneath it. Mid-page the
    footer's box is under the viewport but main is what a click hits; at the
    end the footer is uncovered and its line is what a click hits."""
    page, _ = open_site()
    page.evaluate("window.__lenis.scrollTo(3000, {immediate: true})")
    page.wait_for_timeout(300)
    probe = """() => {
        const y = innerHeight - 40;
        const el = document.elementFromPoint(innerWidth / 2, y);
        return el && el.closest('.foot') ? 'foot' : 'main';
    }"""
    assert page.evaluate(probe) == "main"
    _uncover_footer(page)
    assert page.evaluate(probe) == "foot"
    line = page.locator(".foot__move").bounding_box()
    hit = page.evaluate(
        "([x, y]) => !!document.elementFromPoint(x, y).closest('.foot__move')",
        [line["x"] + 40, line["y"] + line["height"] / 2],
    )
    assert hit, "the uncovered 'Your move' line should take the click"


def test_tabbing_into_the_covered_footer_uncovers_it(open_site):
    """The browser won't scroll to a focused link that is already inside the
    viewport — and the pinned footer always is, just under <main>. initFoot()
    scrolls to the end on focusin so a keyboard reader never focuses a link
    they can't see."""
    page, _ = open_site()
    page.evaluate("window.__lenis.scrollTo(3000, {immediate: true})")
    page.wait_for_timeout(300)
    page.focus(".foot__move")
    page.wait_for_timeout(300)
    assert page.evaluate(
        "Math.abs(scrollY - (document.documentElement.scrollHeight - innerHeight)) < 3"
    )


def _rotation_deg(page, selector):
    """Signed degrees from the element's computed transform matrix; 0 for none.
    A completed 360deg turn reads as 0 here — identical to rest, which is the
    point (360 lands the mark back on its own geometry)."""
    return page.locator(selector).evaluate(
        """el => {
            const t = getComputedStyle(el).transform;
            if (!t || t === 'none') return 0;
            const m = t.match(/matrix\\(([^)]+)\\)/);
            if (!m) return 0;
            const p = m[1].split(',').map(Number);
            return Math.atan2(p[1], p[0]) * 180 / Math.PI;
        }"""
    )


def test_footer_line_marks_turn_once_on_hover(open_site):
    """2026-09-26: the Vitnyr mark is set into the footer line — the EN Y is
    the whole mark and the v its chevron (RU keeps the mark at the end). Each
    glyph turns once when the pointer is on THAT glyph (2026-09-27, Igor: the
    whole-line trigger started them too early), F1-style: transition on the
    hover state only, 1.2s, back on its own geometry after, snap on leave."""
    page, _ = open_site()
    _uncover_footer(page)
    assert page.locator('.foot__line[data-l="en"] .fspin .fglyph').count() == 2
    page.mouse.move(400, 60)
    page.wait_for_timeout(150)

    # on the words, not a glyph: nothing turns
    words = page.locator('.foot__line[data-l="en"]').bounding_box()
    y_box = page.locator(".fspin:has(.fglyph--y)").bounding_box()
    page.mouse.move(y_box["x"] + y_box["width"] + words["height"] * 0.6,
                    words["y"] + words["height"] * 0.5)
    page.wait_for_timeout(250)
    for sel in (".fglyph--y", ".fglyph--v"):
        assert abs(_rotation_deg(page, sel)) < 0.5, f"{sel} turned off a word hover"

    # on the Y: the Y turns, the v doesn't
    page.locator(".fspin:has(.fglyph--y)").hover()
    page.wait_for_timeout(250)
    assert page.locator(".fglyph--y").evaluate("el => getComputedStyle(el).transitionDuration") == "1.2s"
    assert abs(_rotation_deg(page, ".fglyph--y")) > 5, "should be mid-turn"
    assert abs(_rotation_deg(page, ".fglyph--v")) < 0.5

    # moving around inside the Y's box mid-turn doesn't restart it
    for fx, fy in [(0.9, 0.1), (0.1, 0.9), (0.5, 0.5)]:
        page.mouse.move(y_box["x"] + y_box["width"] * fx, y_box["y"] + y_box["height"] * fy)
        page.wait_for_timeout(60)
    page.wait_for_timeout(1300)
    assert abs(_rotation_deg(page, ".fglyph--y")) < 0.5

    # on the v: the v turns
    page.locator(".fspin:has(.fglyph--v)").hover()
    page.wait_for_timeout(250)
    assert abs(_rotation_deg(page, ".fglyph--v")) > 5, "should be mid-turn"

    page.mouse.move(400, 60)
    page.wait_for_timeout(60)
    assert page.locator(".fglyph--v").evaluate("el => getComputedStyle(el).transitionDuration") == "0s"


def test_footer_line_marks_do_not_turn_under_reduced_motion(open_site):
    page, _ = open_site(reduced_motion=True)
    _uncover_footer(page)
    page.locator(".fspin:has(.fglyph--y)").hover()
    page.wait_for_timeout(300)
    assert abs(_rotation_deg(page, ".fglyph--y")) < 0.5


def test_footer_line_link_reads_as_words_not_glyphs(open_site):
    """The styled line is aria-hidden (an SVG Y would leave "our mo e."); the
    link's name comes from its .vh span, in both languages."""
    page, _ = open_site()
    _uncover_footer(page)
    snap = page.locator(".foot__move").aria_snapshot()
    assert "Your move." in snap and "our mo" not in snap.replace("Your move", "")
    page.evaluate("document.querySelector('.langswitch').click()")
    page.wait_for_timeout(300)
    assert "Ваш ход." in page.locator(".foot__move").aria_snapshot()


def _clip_heights(page):
    # getBBox() reflects the live (CSS-animated) rect geometry; getComputedStyle
    # reports "auto" for a rect whose CSS height is 0 or auto, which parses to
    # nothing.
    return page.evaluate(
        """() => ['glyphClipLeft', 'glyphClipRight', 'glyphClipStem'].map(id =>
            document.querySelector('#' + id + ' rect').getBBox().height)"""
    )


def test_origin_mark_draws_its_three_strokes_once(open_site):
    """S7 move 03: on first reveal the mark assembles from its three strokes in
    order — the two V arms, then the stem — by growing each clip rect from zero,
    then holds. It is a real draw (a partial state is seen), the arms fill before
    the stem, and it is one-shot: still full ~1s later, no loop or reset."""
    page, _ = open_site()
    page.locator("#origin .origin__mark").scroll_into_view_if_needed()
    data = page.evaluate(
        """async () => {
            const ids = ['glyphClipLeft', 'glyphClipRight', 'glyphClipStem'];
            const full = { glyphClipLeft: 100, glyphClipRight: 100, glyphClipStem: 44 };
            const h = id => document.querySelector('#' + id + ' rect').getBBox().height;
            const t0 = performance.now();
            const firstFull = {};
            let sawPartial = false;
            await new Promise(res => {
                const tick = () => {
                    ids.forEach(id => {
                        const cur = h(id);
                        if (cur > 1 && cur < full[id] * 0.6) sawPartial = true;
                        if (!(id in firstFull) && cur >= full[id] * 0.98) {
                            firstFull[id] = performance.now() - t0;
                        }
                    });
                    if (Object.keys(firstFull).length === ids.length
                        || performance.now() - t0 > 4000) return res();
                    requestAnimationFrame(tick);
                };
                requestAnimationFrame(tick);
            });
            await new Promise(r => setTimeout(r, 900));
            return { firstFull, sawPartial, held: ids.map(h) };
        }"""
    )
    ff = data["firstFull"]
    assert set(ff) == {"glyphClipLeft", "glyphClipRight", "glyphClipStem"}, data
    assert data["sawPartial"], data
    # assembled in order: each V arm reaches full before the stem does
    assert ff["glyphClipLeft"] < ff["glyphClipStem"], ff
    assert ff["glyphClipRight"] < ff["glyphClipStem"] + 30, ff
    # one-shot: still drawn ~1s after it finished, nothing reset it
    held = data["held"]
    assert held[0] > 98 and held[1] > 98 and held[2] > 42, held


def test_origin_mark_holds_still_for_the_hover_states(open_site):
    """S7 move 03 step 3: the draw must finish before, and never fight, the
    is-active/is-dim states. Focusing a hit-region after the draw lights that
    stroke without disturbing the (now full) clip geometry."""
    page, _ = open_site()
    # the mark itself: #origin also holds the notes strip and the name story,
    # so scrolling to the section centres a point well below the mark
    page.locator("#origin .doors__mark").scroll_into_view_if_needed()
    # D2.5: the draw only starts once the hero has landed (event, or the
    # sequence's own fallback timeout) — wait for that handoff first.
    page.wait_for_function(
        "document.documentElement.classList.contains('hero-done')", timeout=6000
    )
    page.wait_for_timeout(1800)   # draw done
    before = _clip_heights(page)
    page.locator('#origin .origin__hit[data-discipline="chess"]').focus()
    page.wait_for_timeout(200)
    after = _clip_heights(page)
    assert before[0] > 98 and before[1] > 98 and before[2] > 42, before
    assert after == pytest.approx(before, abs=0.5), (before, after)
    assert page.locator('#origin .glyph__part--right').evaluate(
        "el => el.classList.contains('is-active')") is True


# ---------- D5's deep links, after the split (2026-10-31) ----------
# #english/#chess/#climbing used to select a discipline in place on the one
# page. They are now old links: the home page's <head> redirects them (and
# every specimen permalink) to the page that holds them, before first paint.

@pytest.mark.parametrize("hash_,dest", [
    ("#english", "/english/"), ("#chess", "/chess/"), ("#climbing", "/climbing/"),
    ("#specimen-copula", "/english/#specimen-copula"),
    ("#specimen-chess-tilt", "/chess/#specimen-chess-tilt"),
    ("#specimen-climbing-beta", "/climbing/#specimen-climbing-beta"),
])
def test_old_hash_links_redirect_to_their_page(open_site, site_url, hash_, dest):
    page, _ = open_site(hash=hash_)
    page.wait_for_url(site_url + dest)


def test_old_hash_redirect_keeps_the_language_and_replaces_history(open_site, site_url):
    page, _ = open_site(query="?lang=ru", hash="#specimen-chess-tilt")
    page.wait_for_url(site_url + "/chess/?lang=ru#specimen-chess-tilt")
    assert page.evaluate("document.documentElement.dataset.lang") == "ru"
    # location.replace: the dead URL is not left in history, so Back leaves
    # (to the blank tab here) instead of landing on it and bouncing forward
    page.go_back()
    assert "index.html" not in page.url and "/chess/" not in page.url


@pytest.mark.parametrize("hash_", ["#who", "#specimen"])
def test_retired_section_hashes_land_on_the_doors(open_site, hash_):
    page, _ = open_site(hash=hash_)
    page.wait_for_timeout(300)
    assert page.evaluate("location.hash") == "#origin"
    assert page.url.split("#")[0].endswith("/index.html")


# ---------- every jump clears the fixed masthead ----------

def _masthead_height(page):
    return page.locator(".masthead").bounding_box()["height"]


@pytest.mark.parametrize("path,link,target_id", [
    ("index.html", ".masthead .tools__hint", "contact"),
    ("english/", ".masthead .tools__hint", "contact"),
    ("chess/", "a.scrollcue", "specimen"),
])
def test_in_page_jumps_land_clear_of_the_fixed_masthead(open_site, path, link, target_id):
    """DP7: scroll-margin-top computed to 0 on every section against the
    fixed masthead, so a jump landed with the destination's own heading
    hidden underneath it — 134px of it, in the review's own measurement.
    Covers the Lenis-driven path (main.js's headerHeight() offset) through
    the masthead's "message me" (desktop-only, hence the WIDE viewport) and
    a discipline page's scroll cue."""
    page, _ = open_site(path=path)
    page.locator(link).click()
    page.wait_for_timeout(1500)   # let the 1.2s Lenis tween settle
    top = page.locator(f"#{target_id}").bounding_box()["y"]
    head_h = _masthead_height(page)
    assert top >= head_h - 2, f"#{target_id} lands at y={top}, under a {head_h}px masthead"


def test_hero_scrollcue_lands_origin_clear_of_the_fixed_masthead(open_site):
    """DP7, the hero's own instance: the scroll cue is the page's first jump
    and shares the same generic in-page-link handler as the quick-nav."""
    page, _ = open_site()
    page.locator("a.scrollcue").click()
    page.wait_for_timeout(1500)
    top = page.locator("#origin").bounding_box()["y"]
    head_h = _masthead_height(page)
    assert top >= head_h - 2, f"#origin lands at y={top}, under a {head_h}px masthead"


@pytest.mark.parametrize("specimen_id,path", [
    ("specimen-register", "english/"),
    ("specimen-chess-calculation", "chess/"),
    ("specimen-climbing-grip", "climbing/"),
])
def test_specimen_permalink_cold_load_lands_on_it_and_focuses_it(open_site, specimen_id, path):
    """DP8, carried to the discipline pages: a cold load of a specimen
    permalink (a shared link, or the home page's old-link redirect) lands the
    specimen clear of the masthead and moves focus into it."""
    page, _ = open_site(path=path, hash="#" + specimen_id)
    target = page.locator(f"#{specimen_id}")
    assert target.is_visible()
    page.wait_for_timeout(1500)
    box = target.bounding_box()
    assert box["y"] <= 400, f"{specimen_id} lands at y={box['y']}, not near the top of the viewport"
    head_h = _masthead_height(page)
    assert box["y"] >= head_h - 2, f"{specimen_id} lands at y={box['y']}, under a {head_h}px masthead"
    assert page.evaluate(f"document.activeElement.id === '{specimen_id}'"), (
        "scroll alone is not navigation — the specimen itself must receive focus"
    )


# --- 2026-12-26: what belongs to a revealed line arrives with it. The switch,
# the numbers, the review controls and "Opens Telegram" were never .reveal, so
# they stood alone on an empty screen until their line came. ---

@pytest.mark.parametrize("path, line, control", [
    ("chess/", ".rows__hint", ".chain__for"),
    ("english/", ".rows__hint", ".chain__for"),
    ("climbing/", ".chain__stage", ".chain__dots"),
    ("english/", ".voices__band", ".voices__foot"),
    ("index.html", ".contact__big", ".contact__via"),
    ("notes/percent/", ".contact__big", ".contact__via"),
])
def test_a_control_waits_for_the_line_it_belongs_to(open_site, path, line, control):
    page, _ = open_site(path=path)
    opacity = lambda: page.locator(control).evaluate("el => parseFloat(getComputedStyle(el).opacity)")
    assert "is-in" not in page.locator(line).get_attribute("class").split()
    assert opacity() == 0, f"{control} stands without {line}"
    page.evaluate("sel => document.querySelector(sel).scrollIntoView({block: 'center'})", line)
    page.wait_for_timeout(1800)
    assert "is-in" in page.locator(line).get_attribute("class").split()
    assert opacity() > 0.95


def test_a_waiting_control_shows_under_keyboard_focus(open_site):
    page, _ = open_site(path="chess/")
    page.locator(".chain__for button").first.evaluate("el => el.focus({preventScroll: true})")
    page.wait_for_timeout(1200)
    assert page.locator(".chain__for").evaluate("el => parseFloat(getComputedStyle(el).opacity)") > 0.95

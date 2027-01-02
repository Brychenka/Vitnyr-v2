"""Masthead discipline icons — open book / chess / screw-lock carabiner
(design handoff: `reference/design_handoff_collage_nav_icons/`).

History: the glyphs shipped as shortcuts into the home page's `#collage`
view (`data-collage-jump`, captioned "Photos"), while the discipline pages
used the same three glyphs to link to /english/, /chess/, /climbing/. SITE-PLAN
C4 (2026-11-20) gave them one meaning everywhere: on all four pages they are
links to the discipline pages, captioned "Coaching", the current page marked;
"Photos" is a plain text link to the gallery (masthead from 900px, footer at
every width). The gallery keeps its own in-view switcher, which still carries
`data-collage-jump`. SITE-PLAN C5 (same day) set the phone masthead in two rows
instead of three, without shrinking any 44px target (J4).

Covers structure, accessible names, glyph fidelity, ink tokens, the links,
the gallery's switcher, and the responsive guards the sizing passes earned:
the wordmark's brand floor, icons never running off a phone screen, 44px
targets, and a name in sight for every icon: the caption over the row, or on a
phone the word under each (2027-01-01).
"""

import pytest

from conftest import NARROW, WIDE, horizontal_overflow

ICON_NAMES = {"en": ["English", "Chess", "Climbing"],
              "ru": ["Английский", "Шахматы", "Скалолазание"]}
ICON_NAMES = {"en": ["English", "Chess", "Climbing"], "ru": ["Английский", "Шахматы", "Скалолазание"]}
ICON_HREFS = ["/english/", "/chess/", "/climbing/"]
PAGES = [("index.html", None), ("english/", 0), ("chess/", 1), ("climbing/", 2)]

# data-collage-jump key -> the group heading id it must land focus on

# --lockup's floor. 13vw only exceeds this above ~1354px, so both NARROW and
# WIDE (1280) sit on the floor.
LOCKUP_FLOOR = 176


def _icons(page):
    return page.locator(".tools .tools__group--nav .tool--icon")


def test_three_icon_links_after_a_divider(open_site):
    page, _ = open_site()
    tools = page.locator(".tools")
    # a second rule sets "message me" apart at the end of the row (desktop
    # only, display:none below 900px)
    assert tools.locator(".tools__rule").count() == 2
    assert _icons(page).count() == 3

    # P17: two clusters with the divider at the seam — the util toggles that
    # mutate the current page, then the rule, then the nav cluster.
    top = page.evaluate(
        """() => [...document.querySelector('.tools').children].map(el =>
            el.classList.contains('tools__group--util') ? 'util'
            : el.classList.contains('tools__rule') ? 'rule'
            : el.classList.contains('tools__group--nav') ? 'nav'
            : el.classList.contains('tools__hint') ? 'hint'
            : el.className)"""
    )
    assert top == ["util", "rule", "nav", "rule", "hint"]
    order = page.evaluate(
        """() => [...document.querySelector('.tools__group--nav').children].map(el =>
            el.classList.contains('tool--icon') ? 'icon'
            : el.classList.contains('tools__label') ? 'label'
            : el.classList.contains('tools__photos') ? 'photos'
            : el.classList.contains('tools__notes') ? 'notes'
            : el.className)"""
    )
    # the caption opens the cluster, right before the icons it names; the
    # gallery link and the notes link close it
    assert order == ["label", "icon", "icon", "icon", "photos", "notes"]


@pytest.mark.parametrize("path,current", PAGES)
def test_icons_link_to_the_discipline_pages_on_every_page(open_site, path, current):
    """C4: one meaning per icon. Same three links on all four pages; the page
    you're on is aria-current and underlined, home has none current. None
    of them is a collage jump any more."""
    page, _ = open_site(path=path)
    icons = _icons(page)
    assert icons.count() == 3
    assert [icons.nth(i).get_attribute("href") for i in range(3)] == ICON_HREFS
    # no title tooltips: the heading over the icons names the one
    # under the pointer (2026-11-23)
    assert [icons.nth(i).get_attribute("title") for i in range(3)] == [None] * 3
    assert page.locator(".masthead [data-collage-jump]").count() == 0
    marked = [icons.nth(i).get_attribute("aria-current") for i in range(3)]
    assert marked == [("page" if i == current else None) for i in range(3)]


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_icon_links_are_named_in_both_languages(open_site, lang):
    """Icon-only links: the name comes from a visually hidden span that
    theme.js swaps with the language, never from the SVG (aria-hidden)."""
    page, _ = open_site(lang=lang)
    icons = _icons(page)
    names = [icons.nth(i).evaluate("el => el.textContent.trim()") for i in range(3)]
    assert names == ICON_NAMES[lang]
    for i in range(3):
        assert icons.nth(i).locator("svg").get_attribute("aria-hidden") == "true"


def test_icon_glyphs_are_pasted_verbatim_from_the_handoff(open_site):
    """Guards against "redrawing/optimising" the glyphs — the handoff README
    is explicit that the path data is final. Checks the discriminating
    geometry of each glyph, not just its presence."""
    for path, _cur in PAGES:
        page, _ = open_site(path=path)
        icons = _icons(page)

        chess_rects = icons.nth(1).locator("svg rect")
        assert chess_rects.count() == 4
        fills = [chess_rects.nth(i).get_attribute("fill") for i in range(4)]
        assert fills == ["currentColor", "none", "none", "currentColor"]

        climb_paths = icons.nth(2).locator("svg path")
        assert climb_paths.count() == 4
        assert climb_paths.nth(0).get_attribute("d").startswith("M16.9 8.4C17.7 5.7")
        assert climb_paths.nth(3).get_attribute("stroke-linejoin") == "miter"

        book_paths = icons.nth(0).locator("svg path")
        assert book_paths.count() == 2
        assert book_paths.nth(0).get_attribute("d") == "M4.5 5.5c2-1 4.5-1 6.8 0v13.2c-2.3-1-4.8-1-6.8 0z"
        assert book_paths.nth(1).get_attribute("d") == "M19.5 5.5c-2-1-4.5-1-6.8 0v13.2c2.3-1 4.8-1 6.8 0z"

        for i in range(3):
            assert icons.nth(i).locator("svg").get_attribute("viewBox") == "0 0 24 24"


@pytest.mark.parametrize("scheme,expected_fg2", [("dark", "rgb(184, 187, 185)"), ("light", "rgb(73, 78, 79)")])
def test_icons_use_the_theme_ink_token_no_new_colour(open_site, scheme, expected_fg2):
    """No colour value in the handoff except currentColor/none — the glyph's
    rendered colour must trace to --fg2, the same token every other .tool
    uses at rest, in both pairs."""
    page, _ = open_site(theme=scheme)
    icons = _icons(page)
    for i in range(3):
        assert icons.nth(i).evaluate("el => getComputedStyle(el).color") == expected_fg2
        colours = icons.nth(i).locator("svg").evaluate(
            """svg => [...svg.querySelectorAll('*')].flatMap(el => [
                el.getAttribute('fill'), el.getAttribute('stroke')
            ]).filter(v => v && v !== 'none' && v !== 'currentColor')"""
        )
        assert colours == []


def test_icon_svgs_render_at_the_specified_24px(open_site):
    # 17 -> 19 -> 22 (P18) -> 24 with stroke-width 1.5 (P20, "carry the nav
    # cluster with scale, not weight"). See .tool--icon svg in style.css.
    page, _ = open_site()
    for i in range(3):
        box = _icons(page).nth(i).locator("svg").bounding_box()
        assert box["width"] == pytest.approx(24, abs=0.5)
        assert box["height"] == pytest.approx(24, abs=0.5)


# --- the gallery: reached by name, not by the icons ---

def test_masthead_photos_link_opens_the_gallery_on_home(open_site):
    page, _ = open_site()
    link = page.locator(".masthead .tools__photos")
    assert link.get_attribute("href") == "#collage"
    assert link.is_visible()          # WIDE is 1280, over its 900px floor
    link.click()
    page.wait_for_selector("html.collage-open")
    assert "#collage" in page.url
    # Back returns focus to the link that opened it
    page.locator("[data-view-home]").click()
    page.wait_for_function("!document.documentElement.classList.contains('collage-open')")
    page.wait_for_function(
        "document.activeElement && document.activeElement.classList.contains('tools__photos')")


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_discipline_pages_link_to_the_gallery_by_name(open_site, path):
    page, _ = open_site(path=path)
    for sel in (".masthead .tools__photos", ".foot__photos"):
        assert page.locator(sel).get_attribute("href") == "/#collage"


def test_photos_gives_way_before_notes(open_site):
    """Both text links fit from 940px. Below that Photos steps aside and Notes
    stays (2026-12-15): the footer, and on home the "See me at work" band,
    lead to the photos, while Notes has no other link near the top of a page.
    Until then both were gone from 603 to 899px, an iPad in portrait."""
    for width in (681, 768, 820, 899, 900, 939):
        page, _ = open_site(viewport={"width": width, "height": 800}, path="chess/")
        assert not page.locator(".masthead .tools__photos").is_visible(), width
        assert page.locator(".masthead .tools__notes").is_visible(), width
    page, _ = open_site(viewport={"width": 940, "height": 800}, path="chess/")
    assert page.locator(".masthead .tools__photos").is_visible()
    assert page.locator(".masthead .tools__notes").is_visible()
    page, _ = open_site(viewport=NARROW, has_touch=True, path="chess/")
    assert not page.locator(".masthead .tools__photos").is_visible()
    assert page.locator(".foot__photos").count() == 1


@pytest.mark.parametrize("width", [681, 768, 820, 900, 940, 1019, 1020, 1180])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_tablet_row_is_one_line_on_touch(open_site, width, lang):
    """A touch row is about 60px wider than a mouse one. At 940-979px it broke
    onto a second line, so there Photos joins at 1020px."""
    page, _ = open_site(viewport={"width": width, "height": 1000}, path="chess/", lang=lang, has_touch=True)
    mids, gap, right = page.evaluate("""() => {
        const kids = [...document.querySelectorAll('.masthead .tools .tool, .masthead .tools__hint')].filter(e => e.offsetParent);
        const r = kids.map(e => e.getBoundingClientRect());
        return [r.map(b => b.top + b.height / 2),
                Math.min(...r.map(b => b.left)) - document.querySelector('.lockup').getBoundingClientRect().right,
                Math.max(...r.map(b => b.right))];
    }""")
    assert max(mids) - min(mids) < 2, f"{width}px: the row broke: {mids}"
    assert gap >= 40, f"{width}px: only {gap:.0f}px beside the mark"
    assert right <= width
    assert page.locator(".masthead .tools__notes").is_visible()


def test_see_me_at_work_is_still_the_door_that_morphs(open_site):
    """The band stays the one [data-collage-open] the router treats as the
    door (it morphs into the view's label); the "Photos" links carry
    data-collage-link instead, so they can't take its place."""
    page, _ = open_site()
    assert page.locator("[data-collage-open]").count() == 1
    assert "proof__link" in page.locator("[data-collage-open]").get_attribute("class")
    assert page.locator("[data-collage-link]").count() == 2


def test_nothing_opens_the_view_on_load(open_site):
    page, _ = open_site()
    assert "collage-open" not in page.locator("html").get_attribute("class")
    assert "#collage" not in page.url


# --- the wordmark's floor and the phone masthead ---

def test_lockup_holds_its_brand_minimum_with_icons_present(open_site):
    """Regression: flexbox once shrank .lockup below --lockup's 176px floor to
    make room for the icon row. See the flex:none comment on .lockup."""
    for viewport in (NARROW, WIDE):
        page, _ = open_site(viewport=viewport)
        width = page.locator(".lockup").bounding_box()["width"]
        assert width == pytest.approx(LOCKUP_FLOOR, abs=1), viewport


@pytest.mark.parametrize("width", [681, 900, 1280])
def test_masthead_is_one_row_from_681px(open_site, width):
    page, _ = open_site(viewport={"width": width, "height": 800})
    lockup = page.locator(".lockup").bounding_box()
    theme = page.locator(".masthead .themeswitch").bounding_box()
    icon = _icons(page).first.bounding_box()
    assert icon["y"] == pytest.approx(theme["y"], abs=3)
    assert theme["y"] < lockup["y"] + lockup["height"], f"{width}px: tools dropped under the mark"


@pytest.mark.parametrize("width", [900, 940])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_desktop_row_is_one_line_with_air_before_the_mark(open_site, width, lang):
    """900 is where "message me" joins the row, 940 Photos: each
    is its step's tightest width. Every item sits on one centre line and the
    mark keeps at least 48px of air."""
    page, _ = open_site(viewport={"width": width, "height": 800}, path="chess/", lang=lang)
    mids, gap = page.evaluate("""() => {
        const tools = document.querySelector('.masthead .tools');
        const kids = [...tools.children].filter(e => getComputedStyle(e).display !== 'none');
        const mid = e => { const r = e.getBoundingClientRect(); return r.top + r.height / 2; };
        return [kids.map(mid),
                tools.getBoundingClientRect().left - document.querySelector('.lockup').getBoundingClientRect().right];
    }""")
    assert max(mids) - min(mids) < 2, f"{width}px: the row broke or drifted: {mids}"
    assert gap >= 48, f"{width}px: only {gap:.0f}px between the mark and the row"


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_message_me_closes_the_row_on_the_margin(open_site, lang):
    """The section numerals left the masthead on 2026-11-21 (the pages are
    reached by the icons; the numerals' one useful jump, to #contact, was
    already "message me"). The note now closes the row on its own, after a
    rule, its last letter on the margin in either language. Below 900px it
    steps aside with its rule."""
    page, _ = open_site(lang=lang)
    hint = page.locator(".masthead .tools__hint")
    assert hint.get_attribute("href") == "#contact"
    assert hint.inner_text().strip() == {"en": "message me", "ru": "напишите мне"}[lang]
    text_right, margin = page.evaluate("""() => [
        document.querySelector('.masthead .tools__hint-text').getBoundingClientRect().right,
        document.querySelector('.masthead .tools').getBoundingClientRect().right]""")
    assert text_right == pytest.approx(margin, abs=2)
    narrow, _ = open_site(viewport={"width": 899, "height": 800}, lang=lang)
    assert not narrow.locator(".masthead .tools__hint").is_visible()
    assert not narrow.locator(".masthead .tools__rule--hint").is_visible()


@pytest.mark.parametrize("width", [320, 375, 414, 602, 680])
@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("scrolled", [False, True])
def test_phone_masthead_is_two_rows(open_site, width, lang, scrolled):
    """C5: row 1 is the mark with theme + language beside it, row 2 the
    three icons, then Notes on the right margin. Since 2027-01-01 each icon has
    its name under it there (Igor: a phone has no pointer to ask the heading
    with), all on Notes' line, and the heading steps aside. Same layout before
    and after scrolling."""
    page, _ = open_site(viewport={"width": width, "height": 780}, has_touch=True, lang=lang)
    if scrolled:
        page.evaluate("window.scrollTo(0, 50)")
    page.wait_for_timeout(250)
    assert not horizontal_overflow(page)

    lockup = page.locator(".lockup").bounding_box()
    theme = page.locator(".masthead .themeswitch").bounding_box()
    lang_btn = page.locator(".masthead .langswitch").bounding_box()
    notes = page.locator(".masthead .tools__notes").bounding_box()
    icons = [_icons(page).nth(i).bounding_box() for i in range(3)]

    lock_mid = lockup["y"] + lockup["height"] / 2
    for box in (theme, lang_btn):          # row 1, beside the mark
        assert abs(box["y"] + box["height"] / 2 - lock_mid) < 6
        assert box["x"] >= lockup["x"] + lockup["width"]
    row2 = icons[0]["y"]
    assert row2 > lockup["y"] + lockup["height"] - 1   # row 2, under it
    for box in icons + [notes]:
        assert abs(box["y"] + box["height"] / 2 - (row2 + icons[0]["height"] / 2)) < 6
    assert notes["x"] > icons[2]["x"] + icons[2]["width"], "Notes closes the row"
    assert not page.locator(".tools__label").is_visible()
    # the names: in sight, whole, on one line with Notes and clear of each other
    words = page.evaluate("""() => [...document.querySelectorAll('.tools__group--nav .tool')].filter(e => e.offsetParent).map(e => {
        const g = document.createRange(); g.selectNodeContents(e.querySelector('span'));
        const r = g.getBoundingClientRect(), b = e.getBoundingClientRect(), svg = e.querySelector('svg');
        return {text: g.toString(), left: r.left, right: r.right, bottom: r.bottom,
                under: !svg || svg.getBoundingClientRect().bottom <= r.top + 1, fits: r.right <= b.right + .5 && r.left >= b.left - .5}; })""")
    assert [w["text"] for w in words[:3]] == ICON_NAMES[lang] and len(words) == 4
    assert all(w["under"] and w["fits"] for w in words), words
    assert max(w["bottom"] for w in words) - min(w["bottom"] for w in words) < 1, words
    assert all(b["left"] - a["right"] >= 9 for a, b in zip(words, words[1:])), words
    for box in icons + [notes]:
        assert box["height"] >= 44 and box["width"] >= 44
    height = page.locator(".masthead").bounding_box()["height"]
    assert height <= 122, f"{width}/{lang}: masthead {height}px tall"


@pytest.mark.parametrize("width", [320, 375, 390])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_phone_masthead_stands_on_the_pages_margins(open_site, width, lang):
    """2026-12-25: the mark's ink and the first name under the icons start on
    the left margin, the language switch and Notes end on the right one."""
    page, _ = open_site(viewport={"width": width, "height": 664}, has_touch=True, lang=lang)
    page.wait_for_timeout(250)
    at = page.evaluate("""() => {
        const box = s => document.querySelector('.masthead ' + s).getBoundingClientRect();
        const first = document.createRange(); first.selectNodeContents(document.querySelector('.masthead .tools__group--nav .tool--icon .vh'));
        const word = document.createRange(); word.selectNodeContents(document.querySelector('.masthead .tools__notes span'));
        const sw = document.querySelector('.masthead .langswitch');
        return {left: [box('.lockmark__part--left').left, first.getBoundingClientRect().left],
                right: [word.getBoundingClientRect().right, sw.getBoundingClientRect().right - parseFloat(getComputedStyle(sw).paddingRight)],
                height: document.querySelector('.masthead').offsetHeight};
    }""")
    for x in at["left"]:
        assert x == pytest.approx(20, abs=1), at
    for x in at["right"]:      # "RU" is tracked and ends in a pixel of it
        assert x == pytest.approx(width - 20, abs=1.5), at
    assert at["height"] <= 122


def test_the_masthead_hides_on_a_phone_held_sideways(open_site):
    page, _ = open_site(path="english/", viewport={"width": 844, "height": 340}, has_touch=True)
    assert page.locator(".masthead").bounding_box()["height"] <= 72
    page.mouse.move(400, 200)
    for _ in range(6):
        page.mouse.wheel(0, 120)
        page.wait_for_timeout(60)
    page.wait_for_function("document.querySelector('.masthead').getBoundingClientRect().bottom <= 1")
    page.mouse.wheel(0, -160)
    page.wait_for_function("document.querySelector('.masthead').getBoundingClientRect().top >= -1")


def test_phone_masthead_no_taller_than_two_rows_without_js(open_site):
    page, _ = open_site(viewport={"width": 375, "height": 700}, has_touch=True, java_script_enabled=False)
    assert page.locator(".masthead .tool--icon .vh").first.bounding_box()["width"] > 30   # the names need no script
    assert page.locator(".masthead").bounding_box()["height"] <= 122


@pytest.mark.parametrize("width", [320, 375, 680])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_line_under_a_phones_name_is_as_long_as_the_name(open_site, width, lang):
    """The link is as wide as the Russian word in both languages, so the line
    once ran on past "English"."""
    for path, at in (("english/", 0), ("chess/", 1), ("climbing/", 2), ("notes/", 3)):
        page, _ = open_site(path=path, viewport={"width": width, "height": 700}, has_touch=True, lang=lang)
        word, line = page.evaluate("""i => { const t = [...document.querySelectorAll('.tools__group--nav .tool')].filter(e => e.offsetParent)[i];
            const g = document.createRange(); g.selectNodeContents(t.querySelector('span'));
            return [g, t.querySelector('.tool__now')].map(x => { const r = x.getBoundingClientRect(); return [r.left, r.right]; }); }""", at)
        assert line == pytest.approx(word, abs=1), (path, word, line)


def test_the_mark_stays_clickable_under_the_tools_box(open_site):
    """On a phone .tools spans both rows on a subgrid and so overlaps the
    mark's cell; it must let the pointer through to the mark."""
    page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=True)
    box = page.locator(".lockup").bounding_box()
    hit = page.evaluate(
        "([x, y]) => document.elementFromPoint(x, y).closest('.lockup') !== null",
        [box["x"] + box["width"] / 2, box["y"] + box["height"] / 2])
    assert hit


@pytest.mark.parametrize("width", [320, 360, 375, 390, 414, 480, 602, 680])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_nav_icons_stay_inside_the_viewport_on_a_phone(open_site, width, lang):
    """2026-09-10: an over-full row once ran the icons off the right edge
    silently (scrollWidth stayed clean). Measured against the viewport, on a
    coarse pointer, where touch padding makes the row widest."""
    page, _ = open_site(viewport={"width": width, "height": 780}, has_touch=True, lang=lang)
    page.wait_for_timeout(200)
    vw = page.evaluate("() => window.innerWidth")
    for sel in (".masthead .themeswitch", ".masthead .langswitch", ".masthead .tools__notes"):
        box = page.locator(sel).bounding_box()
        assert box["x"] >= -0.5 and box["x"] + box["width"] <= vw + 0.5, f"{sel} clipped at {width}/{lang}"
    for i in range(3):
        box = _icons(page).nth(i).bounding_box()
        assert box["x"] >= -0.5, f"icon {i} runs off the LEFT at {width}px/{lang}"
        assert box["x"] + box["width"] <= vw + 0.5, f"icon {i} clipped at {width}px/{lang}"
        assert box["width"] >= 43.5, f"icon {i} target shrank at {width}px/{lang}"


def test_masthead_does_not_overlap_hero_content(open_site):
    """--head still clears the two-row phone masthead."""
    for touch in (False, True):
        page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=touch)
        mb = page.locator(".masthead").bounding_box()
        eyebrow_top = page.locator(".hero .eyebrow").bounding_box()["y"]
        assert eyebrow_top >= mb["y"] + mb["height"] - 1


def test_icon_touch_target_is_44px_on_coarse_pointers(open_site):
    page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=True)
    assert page.evaluate("matchMedia('(pointer: coarse)').matches")
    for i in range(3):
        box = _icons(page).nth(i).bounding_box()
        assert box["width"] >= 44 and box["height"] >= 44


# --- C2: the text controls beside those icons used to sit as low as 19x23 on
# a coarse pointer — under WCAG 2.2's 24px minimum. ---

def test_text_tool_touch_targets_clear_24px_on_coarse_pointers(open_site):
    page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=True)
    assert page.evaluate("matchMedia('(pointer: coarse)').matches")
    for selector in (".masthead .themeswitch", ".masthead .langswitch", ".foot__photos", ".foot__top"):
        box = page.locator(selector).bounding_box()
        assert box["width"] >= 24 and box["height"] >= 24, f"{selector}: {box}"


# --- P10: the icons carry one shared visible caption (a touch reader never
# sees aria-label or title); on a phone, a name each instead. ---

def test_icons_have_one_shared_visible_caption(open_site):
    page, _ = open_site()
    label = page.locator(".tools .tools__label")
    assert label.count() == 1
    assert label.locator(".tools__name.is-rest").text_content().strip() == "Coaching"
    assert label.evaluate("el => getComputedStyle(el).display") != "none"
    assert page.evaluate(
        """() => {
            const label = document.querySelector('.tools__label');
            const firstIcon = document.querySelector('.tools .tools__group--nav .tool--icon');
            return label.closest('.tools__group--nav')
                && (label.compareDocumentPosition(firstIcon) & Node.DOCUMENT_POSITION_FOLLOWING);
        }"""
    )


def test_icon_caption_is_localised(open_site):
    page, _ = open_site(lang="ru")
    assert page.locator(".tools .tools__name.is-rest").text_content().strip() == "Направления"
    assert page.locator(".masthead .tools__photos").text_content().strip() == "Фото"


# --- 2026-11-23: the caption is a heading over the icons, not a fourth link.
# It sits above the three on a hairline bracket that spans exactly
# them; pointing at (or tabbing to) an icon closes the bracket onto it and the
# heading says its name. ---

def _heading(page):
    return page.evaluate("""() => {
        const l = document.querySelector('.masthead .tools__label');
        const icons = [...document.querySelectorAll('.masthead .tools__group--nav .tool--icon')]
            .map(e => e.getBoundingClientRect());
        const r = l.getBoundingClientRect();
        const after = getComputedStyle(l, '::after');
        const shown = [...l.querySelectorAll('.tools__name')]
            .filter(n => getComputedStyle(n).opacity === '1').map(n => n.textContent.trim());
        return {top: r.top, bottom: r.bottom, left: r.left, right: r.right,
                iconsTop: Math.min(...icons.map(i => i.top)),
                glyphTop: Math.min(...[...document.querySelectorAll('.masthead .tools__group--nav .tool--icon svg')]
                    .map(g => g.getBoundingClientRect().top)),
                iconsLeft: icons[0].left, iconsRight: icons[2].right,
                ml: parseFloat(after.marginLeft), mr: parseFloat(after.marginRight),
                shown, width: r.width};
    }""")


@pytest.mark.parametrize("width", [681, 768, 900, 1280])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_caption_is_a_heading_over_exactly_the_three_icons(open_site, width, lang):
    """From 681px; below it the names stand under the icons."""
    page, _ = open_site(viewport={"width": width, "height": 800}, lang=lang, has_touch=width <= 768)
    h = _heading(page)
    # on touch it tucks into the icons' 10px padding, still above the glyphs
    assert h["bottom"] <= h["glyphTop"] + 1, "the heading sits above the icons"
    assert h["top"] >= 0, "the heading stays inside the masthead"
    assert h["left"] == pytest.approx(h["iconsLeft"], abs=1)
    assert h["right"] == pytest.approx(h["iconsRight"], abs=1)
    assert h["shown"] == [{"en": "Coaching", "ru": "Направления"}[lang]]


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_pointing_at_an_icon_names_it_and_closes_the_bracket(open_site, lang):
    page, _ = open_site(lang=lang, reduced_motion=True)
    rest = _heading(page)
    for i in range(3):
        _icons(page).nth(i).hover()
        page.wait_for_timeout(100)
        h = _heading(page)
        assert h["shown"] == [ICON_NAMES[lang][i]]
        assert h["ml"] + h["mr"] > rest["ml"] + rest["mr"] + 60, "the bracket narrows onto the icon"
        # the bracket's span sits over this icon
        icon = page.evaluate(f"document.querySelectorAll('.masthead .tools__group--nav .tool--icon')[{i}].getBoundingClientRect().toJSON()")
        mid = icon["x"] + icon["width"] / 2
        assert h["left"] + h["ml"] < mid < h["right"] - h["mr"]
    page.mouse.move(5, 600)
    page.wait_for_timeout(100)
    assert _heading(page)["shown"] == [{"en": "Coaching", "ru": "Направления"}[lang]]


def test_keyboard_focus_names_the_icon_too(open_site):
    page, _ = open_site(reduced_motion=True)
    _icons(page).nth(1).focus()
    page.keyboard.press("Shift+Tab"); page.keyboard.press("Tab")   # :focus-visible
    page.wait_for_timeout(100)
    assert _heading(page)["shown"] == ["Chess"]


def test_icon_names_in_the_heading_are_hidden_from_screen_readers(open_site):
    """Each icon already carries its name for assistive tech (.vh); the
    heading's swapped names are decoration and stay out of the tree."""
    page, _ = open_site()
    names = page.locator(".masthead .tools__name:not(.is-rest)")
    assert names.count() == 3
    assert all(names.nth(i).get_attribute("aria-hidden") == "true" for i in range(3))


@pytest.mark.parametrize("width", [320, 375, 393, 430, 602, 680])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_notes_is_in_the_phone_row(open_site, width, lang):
    """2026-11-30: Notes is in the desktop row and on phones too,
    closing row 2: on screen, a 44px target on touch, and the same width in
    both languages so the row doesn't move on a switch."""
    page, _ = open_site(viewport={"width": width, "height": 780}, has_touch=True, lang=lang)
    page.wait_for_timeout(200)
    notes = page.locator(".masthead .tools__notes")
    assert notes.is_visible()
    box = notes.bounding_box()
    vw = page.evaluate("innerWidth")
    assert box["x"] >= 0 and box["x"] + box["width"] <= vw + 0.5
    assert box["height"] >= 44 and box["width"] >= 44
    assert notes.get_attribute("href") == "/notes/"


def test_notes_link_keeps_its_width_across_languages(open_site):
    widths = []
    for lang in ("en", "ru"):
        page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=True, lang=lang)
        widths.append(page.locator(".masthead .tools__notes").bounding_box()["width"])
    assert widths[0] == pytest.approx(widths[1], abs=0.5)


@pytest.mark.parametrize("path", ["notes/", "notes/upper-higher/"])
def test_phone_notes_link_is_current_on_the_notes(open_site, path):
    page, _ = open_site(viewport={"width": 375, "height": 780}, has_touch=True, path=path)
    notes = page.locator(".masthead .tools__notes")
    assert notes.get_attribute("aria-current") == "page"
    # since the motion batch (2026-12-05) the "you are here" line is a real
    # element, .tool__now, so the page transition can carry it between links
    now = notes.locator(".tool__now")
    assert now.evaluate("el => getComputedStyle(el).display") == "block"
    assert now.bounding_box()["width"] > 0

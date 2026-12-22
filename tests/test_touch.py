"""
Phone and touch checks from the mobile review of 2026-11-30.

Each guards one thing measured wrong on main before that branch:
  * the contact section's mono hints sat at 3.26:1 on cream (opacity .75);
  * a tap left :hover on the theme switch, so its green underline stayed,
    looking like the masthead's "you are here" mark;
  * "RU" was a 28x38 target on a coarse pointer;
  * the credential figures wrapped onto a different second column per row.
"""

import pytest

from conftest import contrast_ratio

PHONE = {"width": 375, "height": 780}


def _flat_contrast(page, selector):
    """Text colour times its own opacity (and its ancestors'), composited
    over the page ground, against that ground."""
    fg, bg = page.evaluate(
        """(sel) => {
            const el = document.querySelector(sel);
            const rgba = (s) => s.match(/[\\d.]+/g).map(Number);
            let a = 1;
            for (let e = el; e; e = e.parentElement) a *= parseFloat(getComputedStyle(e).opacity);
            const c = rgba(getComputedStyle(el).color);
            const g = rgba(getComputedStyle(document.body).backgroundColor);
            const alpha = (c[3] ?? 1) * a;
            return [c.slice(0, 3).map((v, i) => v * alpha + g[i] * (1 - alpha)), g.slice(0, 3)];
        }""",
        selector,
    )
    return contrast_ratio(tuple(fg), tuple(bg))


@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("path", ["index.html", "english/", "chess/", "climbing/"])
def test_contact_hints_clear_4_5_to_1(open_site, theme, path):
    page, _ = open_site(theme=theme, reduced_motion=True, path=path)
    for sel in (".ch__hint", ".contact__via"):
        ratio = _flat_contrast(page, sel)
        assert ratio >= 4.5, f"{sel} {ratio:.2f}:1 on {path} ({theme})"


def test_tapping_the_theme_switch_leaves_no_hover_underline(open_site):
    page, _ = open_site(viewport=PHONE, has_touch=True)
    assert page.evaluate("matchMedia('(hover: none)').matches")
    btn = page.locator(".masthead .themeswitch")
    btn.tap()
    page.wait_for_timeout(600)
    line = page.evaluate(
        "getComputedStyle(document.querySelector('.masthead .themeswitch'), '::after').transform"
    )
    # scaleX(0) computes to a matrix whose first value is 0
    assert line.startswith("matrix(0,"), f"underline drawn after a tap: {line}"


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 393])
def test_language_switch_is_a_44px_target_on_touch(open_site, width, lang):
    page, _ = open_site(viewport={"width": width, "height": 780}, has_touch=True, lang=lang)
    page.wait_for_timeout(200)
    sw = page.locator(".masthead .langswitch").bounding_box()
    assert sw["width"] >= 44 and sw["height"] >= 44, f"{width}/{lang}: {sw}"
    # the bigger target must not reach into the theme switch beside it
    th = page.locator(".masthead .themeswitch").bounding_box()
    assert sw["x"] >= th["x"] + th["width"], f"{width}/{lang}: overlaps the theme switch"
    hit = page.evaluate(
        """() => {
            const r = document.querySelector('.masthead .langswitch').getBoundingClientRect();
            const e = document.elementFromPoint(r.left + 2, r.top + 2);
            return !!(e && e.closest('.langswitch'));
        }"""
    )
    assert hit, f"{width}/{lang}: the padded corner doesn't hit the switch"


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_credential_figures_keep_two_left_edges_on_a_phone(open_site, path, lang):
    page, _ = open_site(viewport=PHONE, reduced_motion=True, lang=lang, path=path)
    lefts = page.evaluate(
        "[...document.querySelectorAll('.creds > li')].map(li => Math.round(li.getBoundingClientRect().left))"
    )
    assert len(set(lefts)) <= 2, f"{path}/{lang}: figures start at {sorted(set(lefts))}"
    # each label sits right under its own number, however tall its neighbour
    gaps = page.evaluate(
        """[...document.querySelectorAll('.creds > li')].map(li => {
            const k = li.querySelector('.creds__k').getBoundingClientRect();
            const v = li.querySelector('.creds__v').getBoundingClientRect();
            return Math.round(v.top - k.bottom);
        })"""
    )
    assert max(gaps) <= 8, f"{path}/{lang}: a label drifted from its number {gaps}"


# --- 2026-12-15: the small links get a 44px finger area from an invisible
# ::before, so nothing on the page grows. Measured by hitting the page, since
# a bounding box can't see a pseudo-element. ---

@pytest.mark.parametrize("path,selectors", [
    ("", [".hero .scrollcue", ".foot__base .foot__top"]),
    ("english/", [".eyebrow__home", ".hero .page-cta", ".hero .more-link", "#specimen .more-link", ".voices__more", ".ear__check"]),
    ("notes/", [".toc a"]),
    ("notes/agree/", [".eyebrow__home", ".note-pager__all"]),
])
def test_small_links_answer_a_44px_finger(open_site, path, selectors):
    page, _ = open_site(viewport={"width": 375, "height": 812}, has_touch=True, path=path, reduced_motion=True)
    for sel in selectors:
        reach = lambda: page.evaluate("""sel => { const el = document.querySelector(sel);
            if (el.closest('.foot')) scrollTo(0, document.documentElement.scrollHeight);   // pinned under <main>
            else el.scrollIntoView({block: 'center', behavior: 'instant'});
            const r = el.getClientRects()[0], x = r.left + Math.min(r.width / 2, 40), mid = r.top + el.getBoundingClientRect().height / 2;
            const hit = y => { const t = document.elementFromPoint(x, y); return !!t && el.contains(t); };
            let up = 0, down = 0; while (up < 60 && hit(mid - up - 1)) up++; while (down < 60 && hit(mid + down + 1)) down++;
            return up + down + 1; }""", sel)
        # At the footer the phone's message bar fades out over the link for a
        # moment, so measure again until it has gone. A link that is really
        # too small stays too small.
        got = reach()
        for _ in range(30):
            if got >= 43:
                break
            page.wait_for_timeout(100)
            got = reach()
        assert got >= 43, f"{path}{sel}: {got}px"

"""The notes index in chapters (2026-12-06, feature/notes-chapters,
reference/notes-index-plan-2026-12-06.md): Grammar, Words, Sound, newest
first inside each; a contents line in the opening; from 1024px each
chapter's head pinned beside its rows; the exercise-book engraving in the
opening from 900px. All of it is written by tools/notes/build.py."""

import importlib
import sys

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

sys.path.insert(0, str(REPO_ROOT / "tools" / "notes"))
build = importlib.import_module("build")

WIDE = {"width": 1280, "height": 800}
NOTES = build.shelf_notes(build.load(), "english")   # the English shelf, /notes/ itself
GROUPS = build.chapters(NOTES)
IDS = [c["id"] for c in build.CHAPTERS]


def _rows(page, cid):
    return page.evaluate(
        f"[...document.querySelectorAll('#{cid} .ledger__link')].map(a => a.getAttribute('href'))")


def test_chapters_come_in_order_and_newest_first_inside_each(open_site):
    page, _ = open_site(path="notes/")
    assert page.evaluate("[...document.querySelectorAll('#notes .ledger-ch')].map(s => s.id)") == IDS
    seen = []
    for c, ns in GROUPS:
        hrefs = _rows(page, c["id"])
        assert hrefs == [f"/notes/{n['slug']}/" for n in ns], c["id"]
        seen += hrefs
    assert sorted(seen) == sorted(f"/notes/{n['slug']}/" for n in NOTES)
    # The newest note opens its own chapter. It was the page's first row while
    # the newest notes were Grammar; a word note (perspective, 2026-12-26)
    # opens Words, and the chapters keep their order.
    assert f"/notes/{NOTES[0]['slug']}/" in [f"/notes/{ns[0]['slug']}/" for _, ns in GROUPS]


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_contents_line_counts_match_the_rows(open_site, lang):
    page, _ = open_site(path="notes/", lang=lang)
    # no total in the line (2026-12-14): the shelf's tab above already counts them
    assert page.locator("#hero .toc__total").count() == 0
    for c, ns in GROUPS:
        link = page.locator(f'#hero .toc a[href="#{c["id"]}"]')
        assert link.locator(".toc__n").inner_text().strip() == str(len(ns))
        assert link.locator("[data-en]").inner_text().strip() == c[lang]
        head = page.locator(f"#{c['id']} h3")
        assert head.locator(".ledger-ch__count").inner_text().strip() == \
            build.count_words(len(ns))[0 if lang == "en" else 1]
        assert len(_rows(page, c["id"])) == len(ns)


def test_a_contents_link_lands_on_its_chapter_under_the_masthead(open_site):
    page, _ = open_site(path="notes/", viewport=WIDE, reduced_motion=True)
    page.locator('#hero .toc a[href="#words"]').click()
    page.wait_for_timeout(1600)
    top, mast = page.evaluate("""[document.getElementById('words').getBoundingClientRect().top,
        document.querySelector('.masthead').getBoundingClientRect().bottom]""")
    assert mast - 2 <= top <= mast + 40, (top, mast)


def test_the_contents_links_are_big_enough_to_tap(open_site):
    page, _ = open_site(path="notes/", viewport=NARROW, has_touch=True, reduced_motion=True)
    for box in page.evaluate("[...document.querySelectorAll('#hero .toc a')].map(a => a.getBoundingClientRect().height)"):
        assert box >= 24, box


def test_a_row_shows_only_its_keyword(open_site):
    # the kind tag and the counts are gone (2026-12-14): the chapter says the
    # kind, and "8 phrases · a test" was on nearly every row
    page, _ = open_site(path="notes/")
    for c, ns in GROUPS:
        for n in ns:
            row = page.locator(f'#{c["id"]} .ledger__link[href="/notes/{n["slug"]}/"]')
            assert row.locator(".ledger__kind").count() == 0, n["slug"]
            meta = row.locator(".ledger__count").inner_text().strip()
            assert meta == build.keyword(n["count_en"]) and not any(ch.isdigit() for ch in meta), (n["slug"], meta)


def test_a_kind_no_chapter_claims_stops_the_build():
    with pytest.raises(SystemExit, match="no chapter for kind"):
        build.chapters(NOTES + [{**NOTES[0], "kind_en": "Idiom"}])


@pytest.mark.parametrize("width", [1024, 1280, 1600])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_a_chapter_head_sits_beside_its_rows(open_site, width, lang):
    page, _ = open_site(path="notes/", lang=lang, viewport={"width": width, "height": 900}, reduced_motion=True)
    for cid in IDS:
        head, rows = page.evaluate(f"""(() => {{ const s = document.getElementById('{cid}');
            const r = e => {{ const b = e.getBoundingClientRect(); return [b.left, b.right]; }};
            return [r(s.querySelector('.ledger-ch__head')), r(s.querySelector('.ledger'))]; }})()""")
        assert head[1] <= rows[0] - 30, (cid, head, rows)


def test_a_chapter_head_stays_pinned_while_its_rows_scroll(open_site):
    page, _ = open_site(path="notes/", viewport=WIDE, reduced_motion=True)
    page.evaluate("window.scrollTo(0, document.getElementById('words').getBoundingClientRect().top + scrollY + 200)")
    page.wait_for_timeout(400)
    head = lambda: page.evaluate("document.querySelector('#words .ledger-ch__head').getBoundingClientRect().top")
    row = lambda: page.evaluate("document.querySelector('#words .ledger__item').getBoundingClientRect().top")
    mast = page.evaluate("document.querySelector('.masthead').getBoundingClientRect().bottom")
    h0, r0 = head(), row()
    assert mast <= h0 <= mast + 30, (h0, mast)
    page.evaluate("window.scrollBy(0, 300)")
    page.wait_for_timeout(400)
    assert abs(head() - h0) < 1
    assert row() < r0 - 250


def test_nothing_is_pinned_without_javascript(open_site):
    page, _ = open_site(path="notes/", viewport=WIDE, java_script_enabled=False)
    assert page.evaluate("getComputedStyle(document.querySelector('.ledger-ch__head')).position") == "static"


@pytest.mark.parametrize("viewport", [{"width": 768, "height": 1024}, NARROW])
def test_heads_stack_above_their_rows_below_1024px(open_site, viewport):
    page, _ = open_site(path="notes/", viewport=viewport, has_touch=viewport["width"] < 600, reduced_motion=True)
    for cid in IDS:
        head, rows = page.evaluate(f"""(() => {{ const s = document.getElementById('{cid}');
            return [s.querySelector('.ledger-ch__head').getBoundingClientRect().bottom,
                    s.querySelector('.ledger').getBoundingClientRect().top]; }})()""")
        assert head <= rows + 1, (cid, head, rows)


@pytest.mark.parametrize("width", [320, 375])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_no_sideways_scroll_on_a_phone(open_site, width, lang):
    page, _ = open_site(path="notes/", lang=lang, viewport={"width": width, "height": 740},
                        has_touch=True, reduced_motion=True)
    assert not horizontal_overflow(page)


def test_the_opening_engraving_marks_a_mistake_and_its_fix(open_site):
    page, _ = open_site(path="notes/", viewport=WIDE, reduced_motion=True)
    fig = page.locator("#hero .vig--notebook")
    assert fig.get_attribute("aria-hidden") == "true" and fig.is_visible()
    assert fig.locator(".vig__weakline").count() == 1      # the struck word, specimen ink
    fix = fig.locator(".vig__hand--target")                # the word written over it, target ink
    assert fix.count() == 1 and fix.text_content() == "receipt"
    # beside the title, not under it: the opening is no taller for it
    fig_box, title_box = fig.bounding_box(), page.locator("#hero .hero__title").bounding_box()
    assert fig_box["x"] >= title_box["x"] + title_box["width"]


def test_the_notebooks_strike_covers_the_wrong_word_only(open_site):
    """The strike is a path placed by Marck Script's measured widths, so it
    has to be checked against the letters: over all of "recipe", clear of
    "the" and of "please", with the correction centred above it."""
    page, _ = open_site(path="notes/", viewport=WIDE, reduced_motion=True)
    m = page.evaluate("""async () => {
        await document.fonts.load('20px "Marck Script"');
        const fig = document.querySelector('#hero .vig--notebook');
        const strike = fig.querySelector('.vig__weakline'), text = strike.parentNode.querySelector('text');
        const s = strike.getBBox(), at = text.textContent.indexOf('recipe');
        const mid = el => { const r = el.getBoundingClientRect(); return r.x + r.width / 2; };
        return {x0: s.x, x1: s.x + s.width, the: text.getEndPositionOfChar(at - 2).x,
                r0: text.getStartPositionOfChar(at).x, r1: text.getEndPositionOfChar(at + 5).x,
                please: text.getStartPositionOfChar(text.textContent.indexOf('please')).x,
                off: Math.abs(mid(strike) - mid(fig.querySelector('.vig__hand--target'))),
                width: strike.getBoundingClientRect().width}; }""")
    assert m["the"] < m["x0"] <= m["r0"] + 1, m
    assert m["r1"] - 1 <= m["x1"] < m["please"], m
    assert m["off"] < m["width"] * .15, m


def test_the_opening_engraving_is_left_out_on_a_phone(open_site):
    page, _ = open_site(path="notes/", viewport=NARROW, has_touch=True, reduced_motion=True)
    assert not page.locator("#hero .vig--notebook").is_visible()


def test_the_climbing_shelf_has_its_own_notebook(open_site):
    """The route notebook: the same slot and the same grammar, one struck move
    in the specimen ink and one better line in the target ink, a climber on
    the left page, and none of the English notebook's handwriting fix."""
    page, _ = open_site(path="notes/climbing/", viewport=WIDE, reduced_motion=True)
    fig = page.locator("#hero .vig--route")
    assert fig.get_attribute("aria-hidden") == "true" and fig.is_visible()
    assert fig.locator(".vig__weakline").count() == 1
    assert fig.locator(".plate__rope").count() == 1
    assert fig.locator(".vig__climb").count() == 1
    assert fig.locator(".vig__handink--s").count() == 0
    fig_box, title_box = fig.bounding_box(), page.locator("#hero .hero__title").bounding_box()
    assert fig_box["x"] >= title_box["x"] + title_box["width"]
    # only the climbing shelf carries it
    page, _ = open_site(path="notes/", viewport=WIDE, reduced_motion=True)
    assert page.locator(".vig--route").count() == 0


def test_the_climbing_notebook_is_left_out_on_a_phone(open_site):
    page, _ = open_site(path="notes/climbing/", viewport=NARROW, has_touch=True, reduced_motion=True)
    assert not page.locator("#hero .vig--route").is_visible()


def test_one_rule_between_chapters(open_site):
    """The chapter owns the rule at its top; its last row gives its own back."""
    page, _ = open_site(path="notes/", reduced_motion=True)
    for cid in IDS:
        last = page.evaluate(f"getComputedStyle(document.querySelector('#{cid} .ledger__item:last-child')).borderBottomWidth")
        assert last == "0px", cid
        assert page.evaluate(f"getComputedStyle(document.getElementById('{cid}')).borderTopWidth") == "1px"

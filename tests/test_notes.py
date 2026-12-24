"""The notes (2026-11-20): Igor's LinkedIn posts set as pages,
SITE-PLAN.md H4's library of mistakes. An index at /notes/ and one folder per
note. Most of these exist so a half-added note fails loudly: every note folder
must be in the ledger, the sitemap, the build and the share cards, with its
own head in both languages."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

SITE = "https://vitnyrcoach.com"
# Since 2026-12-13 the library has a shelf per discipline: /notes/ is
# English, /notes/climbing/ climbing (tools/notes/build.py's SHELVES). The
# English notes are the mistake notes most of these tests are about; a
# shelf's own folder is a page, not a note.
import importlib
import sys as _sys
_sys.path.insert(0, str(REPO_ROOT / "tools" / "notes"))
_build = importlib.import_module("build")
_ALL = _build.load()
SHELF_OF = {n["slug"]: n["shelf"] for n in _ALL}
SHELF_PATHS = [sh["path"] for sh in _build.SHELVES if sh["path"] != "/notes/"
               and _build.shelf_notes(_ALL, sh["id"])]
NOTES = sorted(SHELF_OF)
EN_NOTES = sorted(s for s in NOTES if SHELF_OF[s] == "english")
PATHS = ["/notes/"] + SHELF_PATHS + [f"/notes/{slug}/" for slug in NOTES]
# a shelf shares its discipline page's card, and so does a long-form note that
# has no card of its own yet (overgrip, SITE-PLAN NQ14)
_BY = {n["slug"]: n for n in _ALL}
OWN_CARD = {n["slug"] for n in _ALL if "card_en" in n}
CARD = {"/notes/": "og-notes", **{p: f"og-{p.strip('/').split('/')[-1]}" for p in SHELF_PATHS},
        **{f"/notes/{s}/": (_build.card_name(_BY[s]) if s in OWN_CARD else f"og-{SHELF_OF[s]}")
           for s in NOTES}}
# what a page's Telegram prefill names, by shelf
TG_WORDS = {"english": ("English", "английскому"), "climbing": ("climbing", "скалолазанию"),
            "chess": ("chess", "шахматам")}


def _shelf_of_path(path):
    slug = path.strip("/").split("/")[-1]
    return SHELF_OF.get(slug, slug if slug in TG_WORDS else "english")


def test_there_are_notes():
    assert NOTES, "no note folders under notes/"


@pytest.mark.parametrize("path", PATHS)
def test_notes_page_has_its_own_head_in_both_languages(open_site, site_url, path):
    page, _ = open_site(path=path.lstrip("/"))
    en_title = page.title()
    assert en_title.endswith("— Igor Shatsev")
    assert page.locator('link[rel="canonical"]').get_attribute("href") == SITE + path
    alternates = {a.get_attribute("hreflang"): a.get_attribute("href")
                  for a in page.locator('link[rel="alternate"][hreflang]').all()}
    assert alternates == {"en": SITE + path, "ru": SITE + path + "?lang=ru", "x-default": SITE + path}
    assert page.locator('meta[property="og:url"]').get_attribute("content") == SITE + path
    card = CARD[path]
    for sel in ('meta[property="og:image"]', 'meta[name="twitter:image"]'):
        assert page.locator(sel).get_attribute("content") == f"{SITE}/assets/share/{card}.png"
    # the edge middleware swaps .png for -ru.png on ?lang=ru, so both must exist
    for name in (f"{card}.png", f"{card}-ru.png"):
        res = page.request.get(f"{site_url}/assets/share/{name}")
        assert res.ok and res.headers["content-type"] == "image/png", name

    page, _ = open_site(path=path.lstrip("/"), query="?lang=ru")
    assert page.title() != en_title
    assert re.search("[а-я]", page.title())
    assert page.locator('link[rel="canonical"]').get_attribute("href") == SITE + path + "?lang=ru"


def test_titles_differ_across_every_page(open_site):
    titles = set()
    paths = ["index.html", "english/", "chess/", "climbing/"] + [p.lstrip("/") for p in PATHS]
    for path in paths:
        page, _ = open_site(path=path)
        titles.add(page.title())
    assert len(titles) == len(paths)


def test_every_note_is_in_the_ledger_once(open_site):
    """Every note once, and the JSON-LD list in the page's order. Since
    2026-12-06 the order is by chapter, newest first inside each
    (tests/test_notes_chapters.py)."""
    page, _ = open_site(path="notes/")
    hrefs = [a.get_attribute("href") for a in page.locator(".ledger__link").all()]
    assert sorted(hrefs) == sorted(f"/notes/{s}/" for s in EN_NOTES) and len(set(hrefs)) == len(hrefs)
    graph = json.loads(page.locator('script[type="application/ld+json"]').text_content())["@graph"]
    items = next(n for n in graph if n["@type"] == "ItemList")["itemListElement"]
    assert [i["url"] for i in items] == [SITE + h for h in hrefs]


def test_every_notes_page_is_in_the_sitemap_and_the_build(site_url, open_site):
    page, _ = open_site()
    body = page.request.get(f"{site_url}/sitemap.xml").text()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = {u.find("s:loc", ns).text for u in ET.fromstring(body).findall("s:url", ns)}
    for path in PATHS:
        assert SITE + path in locs and SITE + path + "?lang=ru" in locs, path
    build = (REPO_ROOT / "build.sh").read_text()
    assert re.search(r"for d in [^;]*\bnotes\b", build), "build.sh doesn't deploy notes/"


@pytest.mark.parametrize("slug", NOTES)
def test_note_json_ld_is_an_article_by_igor(open_site, slug):
    page, _ = open_site(path=f"notes/{slug}/")
    graph = json.loads(page.locator('script[type="application/ld+json"]').text_content())["@graph"]
    types = {n["@type"]: n for n in graph}
    assert set(types) == {"Article", "BreadcrumbList", "Person"}
    assert types["Article"]["author"] == {"@id": f"{SITE}/#igor"}
    assert types["Article"]["url"] == f"{SITE}/notes/{slug}/"
    assert types["Person"]["name"] == "Igor Shatsev"
    shelf = [] if SHELF_OF[slug] == "english" else [f"{SITE}/notes/{SHELF_OF[slug]}/"]
    assert [i["item"] for i in types["BreadcrumbList"]["itemListElement"]] == \
        [f"{SITE}/", f"{SITE}/notes/"] + shelf + [f"{SITE}/notes/{slug}/"]


@pytest.mark.parametrize("path", PATHS)
def test_masthead_and_footer_match_the_english_page(open_site, path):
    """The four-page rule, extended: the notes pages carry copies of the
    English page's masthead and footer, so they must not drift."""
    def parts(p):
        return p.evaluate("""() => ({
            /* the markup, not the runtime: main.js adds .is-drawing while
               the mark draws itself, on its own clock per page */
            lockup: (() => { const l = document.querySelector('.lockup').cloneNode(true);
                             l.classList.remove('is-drawing'); return l.outerHTML; })(),
            disciplines: [...document.querySelectorAll('.tools__group--disciplines a')]
                .map(a => a.getAttribute('href')),
            util: document.querySelector('.tools__group--util').outerHTML,
            foot: document.querySelector('.foot__in').innerText,
        })""")
    english, _ = open_site(path="english/")
    page, _ = open_site(path=path.lstrip("/"))
    a, b = parts(english), parts(page)
    assert a == b
    # no discipline is current on a notes page; the Notes link is (K8)
    current = page.locator('.tools__group--disciplines [aria-current="page"]')
    assert current.count() == 1
    assert current.get_attribute("href") == "/notes/"


@pytest.mark.parametrize("path", PATHS)
def test_every_section_link_has_a_target(open_site, path):
    page, _ = open_site(path=path.lstrip("/"))
    missing = page.evaluate("""() => [...document.querySelectorAll('.masthead a[href^="#"]')]
        .map(a => a.getAttribute('href').slice(1)).filter(id => !document.getElementById(id))""")
    assert missing == []


@pytest.mark.parametrize("path", PATHS)
def test_every_telegram_link_names_its_discipline(open_site, path):
    en_word, ru_word = TG_WORDS[_shelf_of_path(path)]
    page, _ = open_site(path=path.lstrip("/"))
    links = page.locator('a[href^="https://t.me/vitnyr?text="]').all()
    assert links
    for a in links:
        for attr in ("href", "data-href-en"):
            v = a.get_attribute(attr)
            if v:
                assert en_word in unquote(v), v
        ru = a.get_attribute("data-href-ru")
        if ru:
            assert ru_word in unquote(ru), ru


@pytest.mark.parametrize("slug", EN_NOTES)
def test_note_shows_the_mistake_and_the_fix(open_site, slug):
    """On a note the mistake is the subject, so the specimen reveal (which
    hides the wrong line on /english/) must leave both lines showing."""
    page, _ = open_site(path=f"notes/{slug}/")
    page.wait_for_timeout(300)
    if page.locator(".note-spec").count() == 0:
        # A note may leave out the pair when its table's first row says the
        # same (actual, 2026-11-28); its figure then carries both inks.
        fig = page.locator(".note-fig")
        assert fig.locator("del.mark--specimen").count() >= 1
        assert fig.locator("ins.mark--target").count() >= 1
        assert fig.is_visible()
        return
    for cls in ("wrong", "right"):
        line = page.locator(f".note-spec .line-spec.{cls}")
        assert line.count() == 1 and line.is_visible(), cls
    assert page.locator(".note-spec .spec__prompt").count() == 0
    assert page.locator(".note-spec del").count() == 1
    assert page.locator(".note-spec ins").count() == 1


@pytest.mark.parametrize("path", PATHS)
def test_notes_page_is_clean_at_phone_width_in_russian_dark(open_site, console_guard, path):
    page, _ = open_site(path=path.lstrip("/"), lang="ru", theme="dark", viewport=NARROW,
                        has_touch=True, reduced_motion=True)
    console_guard.watch(page)
    page.reload()
    page.wait_for_timeout(500)
    assert not horizontal_overflow(page)
    assert page.evaluate("document.documentElement.scrollWidth") == page.evaluate("innerWidth")
    hidden = page.evaluate(
        "[...document.querySelectorAll('.reveal')].filter(e => e.offsetParent"
        " && parseFloat(getComputedStyle(e).opacity) < 0.9).length")
    assert hidden == 0
    console_guard.assert_clean()


@pytest.mark.parametrize("path", PATHS)
def test_notes_page_reads_without_javascript(open_site, path):
    page, _ = open_site(path=path.lstrip("/"), java_script_enabled=False)
    h1 = page.locator("h1.hero__title [data-l='en']")
    assert h1.is_visible()
    # what JS normally un-hides: every .reveal, and the hero's masked lines
    hidden = page.evaluate(
        "[...document.querySelectorAll('main .reveal, main .line__inner')].filter(e => e.offsetParent"
        " && (parseFloat(getComputedStyle(e).opacity) < 0.9"
        "     || getComputedStyle(e).transform !== 'none')).length")
    assert hidden == 0


def test_note_links_in_the_pagers_resolve(open_site):
    for slug in NOTES:
        page, _ = open_site(path=f"notes/{slug}/")
        for href in [a.get_attribute("href") for a in page.locator(".note-pager a").all()]:
            # back to the note's own shelf, or on to a note
            assert href in ["/notes/"] + SHELF_PATHS or href.strip("/").split("/")[-1] in NOTES, (slug, href)


def test_english_page_links_to_the_notes(open_site):
    page, _ = open_site(path="english/")
    assert page.locator('#specimen a[href="/notes/"]').count() == 1


def test_the_notes_are_up_to_date_with_their_generator(tmp_path):
    """notes/ is generated by tools/notes/build.py from the
    note modules and english/index.html's frame. Re-run it on a copy of the
    inputs; the committed pages must come out identical, so nobody can edit
    the English page's frame (or a note) and forget to rebuild."""
    import shutil
    import subprocess
    import sys
    for rel in ("index.html", "english/index.html", "chess/index.html", "climbing/index.html", "sitemap.xml",
                "assets/share/share-card.html"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO_ROOT / rel, tmp_path / rel)
    # the index's opening engraving comes from the engraving generator (2026-12-06)
    for tool in ("notes", "engraving"):
        shutil.copytree(REPO_ROOT / "tools" / tool, tmp_path / "tools" / tool,
                        ignore=shutil.ignore_patterns("__pycache__"))
    subprocess.run([sys.executable, "build.py"], cwd=tmp_path / "tools" / "notes", check=True,
                   capture_output=True)
    built = sorted(p.relative_to(tmp_path) for p in (tmp_path / "notes").rglob("index.html"))
    committed = sorted(p.relative_to(REPO_ROOT) for p in (REPO_ROOT / "notes").rglob("index.html"))
    assert built == committed, "a note page exists without its module, or the other way round"
    for rel in built + [Path("sitemap.xml"), Path("assets/share/share-card.html"),
                        Path("index.html"), Path("english/index.html"), Path("chess/index.html"), Path("climbing/index.html")]:
        assert (tmp_path / rel).read_text() == (REPO_ROOT / rel).read_text(), \
            f"{rel} is stale: run python3 tools/notes/build.py"


# ---------------------------------------------------------------------------
# The notes redesign (2026-11-27, feature/notes-redesign): the library is the
# page, the reader's own mistake leads each row, IPA is set in one face, the
# Russian title keeps its weight and a note doesn't jump while it loads.

@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("phone", [False, True])
@pytest.mark.parametrize("still", [False, True])
def test_the_first_note_is_on_the_first_screen(open_site, lang, phone, still):
    """No booking ask or second heading above the list: the first row's
    mistake line is fully visible without scrolling, above the phone's
    fixed message bar. With motion on too: until 2026-12-22 the row waited,
    invisible, for a scroll, and this ran with motion off only."""
    kw = dict(viewport=NARROW, has_touch=True) if phone else dict(viewport={"width": 1280, "height": 800})
    page, _ = open_site(path="notes/", lang=lang, reduced_motion=still, **kw)
    page.wait_for_timeout(300 if still else 1500)
    assert page.evaluate("getComputedStyle(document.querySelector('.ledger__item')).opacity") == "1"
    bottom = page.evaluate("document.querySelector('.ledger__spec').getBoundingClientRect().bottom")
    limit = page.evaluate("""(() => { const d = document.querySelector('.dock');
        return d && getComputedStyle(d).display !== 'none' ? d.getBoundingClientRect().top : innerHeight })()""")
    assert bottom <= limit, (bottom, limit)


@pytest.mark.parametrize("path", ["notes/", "notes/chess/", "notes/climbing/"])
@pytest.mark.parametrize("w,h", [(375, 780), (393, 852), (1280, 800), (1440, 900), (1920, 1080)])
def test_no_shelf_leaves_a_blank_on_the_first_screen(open_site, path, w, h):
    """Motion on, nothing scrolled: whatever part of the list is on screen shows."""
    page, _ = open_site(path=path, viewport={"width": w, "height": h}, has_touch=w < 900)
    page.wait_for_timeout(1800)
    blank = page.evaluate("""() => [...document.querySelectorAll('.sec--ledger .reveal')]
        .filter(e => e.getClientRects().length && e.getBoundingClientRect().top < innerHeight - 1
                     && getComputedStyle(e).opacity !== '1')
        .map(e => e.textContent.trim().slice(0, 40))""")
    assert not blank, blank


def test_the_index_asks_for_nothing_above_the_notes(open_site):
    page, _ = open_site(path="notes/")
    assert page.locator('#hero a[href*="t.me"], #hero .page-cta, #hero .scrollcue').count() == 0
    assert page.locator("#notes .sec__head").count() == 0


def test_ledger_rows_lead_with_the_mistake_and_say_which_line_is_which(open_site):
    page, _ = open_site(path="notes/")
    for row in page.locator(".ledger__link").all():
        order = row.evaluate("e => [...e.querySelector('.ledger__main').children].map(c => c.className)")
        assert order == ["ledger__spec", "ledger__title"], order
        text = row.locator(".ledger__spec").inner_text()
        assert "Incorrect:" in row.locator(".ledger__spec").text_content() and \
               "Correct:" in row.locator(".ledger__spec").text_content(), text
        assert row.locator("time, .ledger__date").count() == 0


@pytest.mark.parametrize("path", ["notes/", "notes/au/"])
def test_every_transcription_renders_in_one_face(open_site, path):
    """None of the site's font files carry IPA, so a transcription left to
    per-glyph fallback mixed faces inside one word (and set the au tile's ɔː
    in Times). Each .ipa must render in a single face."""
    page, ctx = open_site(path=path)
    cdp = ctx.new_cdp_session(page)
    cdp.send("DOM.enable")
    cdp.send("CSS.enable")
    root = cdp.send("DOM.getDocument", {"depth": -1})["root"]["nodeId"]
    ids = cdp.send("DOM.querySelectorAll", {"nodeId": root, "selector": ".ipa"})["nodeIds"]
    assert ids, "no .ipa on " + path
    rendered = 0
    for node in ids:
        fonts = {f["familyName"] for f in cdp.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"]}
        assert len(fonts) <= 1, fonts     # none: the hidden language's twin
        rendered += len(fonts)
    assert rendered, "no transcription rendered on " + path


@pytest.mark.parametrize("slug", NOTES)
def test_the_russian_title_keeps_its_second_line_at_full_size(open_site, slug):
    """html[lang=ru] .hero__title em is .5em for the home page's long line;
    the notes' endings are a word or two and must match the English size."""
    sizes = {}
    for lang in ("en", "ru"):
        page, _ = open_site(path=f"notes/{slug}/", lang=lang, viewport=NARROW, has_touch=True)
        sizes[lang] = page.evaluate(
            f"parseFloat(getComputedStyle(document.querySelector('.hero__title [data-l=\"{lang}\"] em')).fontSize)")
    assert sizes["ru"] == sizes["en"], sizes


def test_note_pages_preload_inter_and_the_index_does_not():
    """A note's standfirst quotes words in mono; a late Inter swap rewrapped
    it and moved everything below (CLS up to 0.14). The index never jumped
    and its hero waits for every font, so a preload there only slowed it."""
    rx = r'<link rel="preload" href="/assets/fonts/(inter-[a-z]+-v\d+)\.woff2" as="font" type="font/woff2" crossorigin>'
    assert not re.findall(rx, (REPO_ROOT / "notes" / "index.html").read_text())
    css = (REPO_ROOT / "style.css").read_text()
    for slug in NOTES:
        found = re.findall(rx, (REPO_ROOT / "notes" / slug / "index.html").read_text())
        assert sorted(found) == ["inter-cyrillic-v20", "inter-latin-v20"], (slug, found)
        for name in found:   # the preload must be the very file the CSS asks for
            assert f"url(assets/fonts/{name}.woff2)" in css, name


# ---------------------------------------------------------------------------
# Inside a note (2026-11-27, feature/notes-inside): the ending is a reading
# page's close, not a landing page's; the hero reads top down; labels are
# wayfinding; transcriptions hold together.

@pytest.mark.parametrize("path", PATHS)
def test_a_notes_page_ends_on_a_short_contact(open_site, path):
    """The English page's contact, cut down: unnumbered (it is not chapter
    04 of the note), no engraving, the CTA smaller than the page's title,
    its shelf's channels kept in their order."""
    page, _ = open_site(path=path.strip("/") + "/", viewport={"width": 1280, "height": 800}, reduced_motion=True)
    c = page.locator("#contact")
    assert "sec--contact-note" in c.get_attribute("class")
    assert c.locator(".vig, .label .num").count() == 0
    big, title = page.evaluate("""[parseFloat(getComputedStyle(document.querySelector('.contact__big')).fontSize),
                                   parseFloat(getComputedStyle(document.querySelector('.hero__title')).fontSize)]""")
    assert big < title, (big, title)
    assert c.evaluate("e => e.offsetHeight") < 800
    assert c.locator(".contact__portrait img").count() == 2          # one per language, as on the four pages
    names = [n.strip() for n in c.locator(".channels .ch__k").all_inner_texts()]
    own = [n for n in names if n in ("Lichess", "Instagram")]
    assert len(own) <= 1 and names == ["Telegram", "LinkedIn", *own, "Email"], names
    assert "t.me/vitnyr" in c.locator(".contact__cta").get_attribute("href")


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("path", PATHS)
def test_every_notes_ending_says_what_happens_next(open_site, path, lang):
    """CLAUDE.md: every contact section says what happens next (message,
    30-minute trial, a plan). The notes' own ledes stopped at the trial."""
    page, _ = open_site(path=path.strip("/") + "/", lang=lang)
    text = page.locator("#contact .sec__lede").inner_text()
    assert "30" in text and ("plan" in text if lang == "en" else "план" in text), text


def test_the_index_says_linkedin_once():
    """The "I also write about English on LinkedIn" line sat right above the
    channels row, which says the same ("Posts about English")."""
    html = (REPO_ROOT / "notes" / "index.html").read_text()
    main = html[html.index("<main"):html.index("</main>")]
    assert "ledger__more" not in main
    assert main.count('href="https://www.linkedin.com/in/vitnyrcoach/"') == 1


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("slug", EN_NOTES)
def test_a_notes_figure_starts_on_the_first_phone_screen(open_site, slug, lang):
    """Phone order: standfirst, figure, then who wrote it. The figure used
    to start under the message bar, after two lines of by-line."""
    page, _ = open_site(path=f"notes/{slug}/", lang=lang, viewport=NARROW, has_touch=True, reduced_motion=True)
    page.wait_for_timeout(300)
    order = page.evaluate("[...document.querySelector('#hero .hero__foot').children].map(e => e.className.split(' ')[0])")
    assert order == ["page-hero__text", "note-fig", "note-meta"], order
    top = page.evaluate("document.querySelector('#hero .note-fig').getBoundingClientRect().top")
    limit = page.evaluate("""(() => { const d = document.querySelector('.dock');
        return d && getComputedStyle(d).display !== 'none' ? d.getBoundingClientRect().top : innerHeight })()""")
    assert top + 40 <= limit, (top, limit)


@pytest.mark.parametrize("slug", EN_NOTES)
def test_a_notes_text_starts_level_with_its_figure(open_site, slug):
    """From 900px the standfirst sits at the top of its column, level with
    the figure; bottom alignment left a hole under the title whenever the
    figure was the taller side ("Could you")."""
    page, _ = open_site(path=f"notes/{slug}/", viewport={"width": 1280, "height": 800}, reduced_motion=True)
    page.wait_for_timeout(300)
    stand, fig = page.evaluate("""[document.querySelector('#hero .stand[data-l=en]').getBoundingClientRect().top,
                                   document.querySelector('#hero .note-fig').getBoundingClientRect().top]""")
    assert abs(stand - fig) <= 12, (stand, fig)


@pytest.mark.parametrize("slug", EN_NOTES)
def test_section_labels_are_wayfinding_and_never_repeat_their_heading(open_site, slug):
    page, _ = open_site(path=f"notes/{slug}/")
    labels, heads = [], []
    # Igor took the why out of the passive note (2026-12-22).
    want = {"words": "the fix", "why": "why it happens", "practice": "practice"}
    if slug == "passive":
        del want["why"]
    nums = [n.strip() for n in page.locator(":is(#words, #why, #practice) > .label .num").all_inner_texts()]
    assert nums == [f"{i + 1:02d}" for i in range(len(want))], nums
    for sid in want:
        sec = page.locator(f"#{sid}")
        labels.append(sec.locator(".label").inner_text().split("\n")[-1].strip().lower())
        heads.append(sec.locator('.sec__head h2[data-l="en"]').inner_text().strip().lower().rstrip("."))
    assert labels == list(want.values()), labels
    assert all(l != h for l, h in zip(labels, heads)), list(zip(labels, heads))


@pytest.mark.parametrize("width", [320, 375])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_a_transcription_never_breaks_across_lines(open_site, width, lang):
    """On a phone /ɔː/ broke into "/" at a line end and "ɔː/" on the next.
    Each visible .ipa is one line box, and the au table still fits 320px."""
    page, _ = open_site(path="notes/au/", lang=lang, viewport={"width": width, "height": 700},
                        has_touch=True, reduced_motion=True)
    # one rect per inline fragment (the green ɔː is its own span), so the
    # test is that every fragment sits on the same line
    broken = page.evaluate("""[...document.querySelectorAll('.ipa')].filter(e => e.offsetParent)
        .filter(e => { const t = [...e.getClientRects()].map(r => Math.round(r.top));
                       return Math.max(...t) - Math.min(...t) > 2; }).map(e => e.textContent)""")
    assert not broken, broken
    assert not horizontal_overflow(page)


def test_the_fix_in_the_au_table_is_not_the_columns_grey(open_site):
    """The green ɔː in the sound column sat on --fg2 grey and read as one
    colour in both themes; the column is set in the text ink."""
    for scheme in ("light", "dark"):
        page, _ = open_site(path="notes/au/", color_scheme=scheme)
        cell, mark = page.evaluate("""[getComputedStyle(document.querySelector('.register__ipa')).color,
            getComputedStyle(document.querySelector('.register__ipa .mark--target')).color]""")
        assert cell == page.evaluate("getComputedStyle(document.body).color"), (scheme, cell)
        assert mark != cell, scheme


def test_the_au_tiles_carry_no_scrabble_scores():
    html = (REPO_ROOT / "notes" / "au" / "index.html").read_text()
    assert "tile__v" not in html and "tile__v" not in (REPO_ROOT / "style.css").read_text()


def test_the_generator_fails_loudly_when_the_contact_changes_shape(tmp_path):
    """note_contact() cuts pieces out of the English page's contact. If one
    is gone (here: the engraving), the build must stop, not quietly ship
    the full section on every note."""
    import shutil
    import subprocess
    import sys
    for rel in ("index.html", "english/index.html", "chess/index.html", "climbing/index.html", "sitemap.xml",
                "assets/share/share-card.html"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO_ROOT / rel, tmp_path / rel)
    # the index's opening engraving comes from the engraving generator (2026-12-06)
    for tool in ("notes", "engraving"):
        shutil.copytree(REPO_ROOT / "tools" / tool, tmp_path / "tools" / tool,
                        ignore=shutil.ignore_patterns("__pycache__"))
    en = tmp_path / "english" / "index.html"
    en.write_text(en.read_text().replace("vig--empty-chair", "vig--elsewhere"))
    run = subprocess.run([sys.executable, "build.py"], cwd=tmp_path / "tools" / "notes", capture_output=True, text=True)
    assert run.returncode != 0 and "note_contact" in (run.stdout + run.stderr), run


def test_a_notes_test_scores_and_names_its_note_in_the_message(open_site):
    """The actual note's practice is the English page's test (initEarTest).
    After the check, the Telegram message carries the score and the note's
    name, so Igor can tell which note a message came from."""
    page, _ = open_site(path="notes/actual/")
    picks = page.locator("#practice .ear__pick")
    assert picks.count() == 8
    assert page.locator("#practice.sec--ear").count() == 1   # hidden without JS
    right = page.locator('#practice .ear__item[data-right="true"] .ear__pick')
    for i in range(right.count()):
        right.nth(i).click()
    page.locator("#practice .ear__check").click()
    assert page.locator("#practice .ear__score").inner_text().startswith("You judged 8 of 8")
    msg = unquote(page.locator("#practice .ear__send").get_attribute("href"))
    assert "“actual”" in msg and "8/8" in msg


# ---------------------------------------------------------------------------
# The notes strip (2026-11-30, feature/notes-strip): the newest notes as cards
# on the home, chess and climbing pages, written by tools/notes/build.py. The
# English page has the wall of mistakes in its place (below).

def _order():
    import re
    src = (REPO_ROOT / "tools" / "notes" / "build.py").read_text()
    names = re.search(r"ORDER = \[(.*?)\]", src).group(1)
    return [n.strip().strip('"').replace("_", "-") for n in names.split(",")]


def test_the_strip_shows_the_newest_note_of_each_shelf(open_site):
    """So English is always on the home page (2026-12-16)."""
    page, _ = open_site(reduced_motion=True)
    order = _order()
    hrefs = page.locator(".nstrip__card").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    want = [s for i, s in enumerate(order) if SHELF_OF[s] not in {SHELF_OF[t] for t in order[:i]}]
    assert {SHELF_OF[s] for s in want} == {"english", "chess", "climbing"}
    assert hrefs == [f"/notes/{s}/" for s in want][:3]
    assert page.locator(".nstrip__head").get_attribute("href") == "/notes/"
    assert page.locator(".nstrip__count").inner_text().strip() == f"{len(order)} notes"


def test_the_strip_count_is_good_russian(open_site):
    page, _ = open_site(lang="ru", reduced_motion=True)
    text = page.locator(".nstrip__count").inner_text().strip()
    n = len(_order())
    word = ("заметка" if n % 10 == 1 and n % 100 != 11 else
            "заметки" if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else "заметок")
    assert text == f"{n} {word}"


def test_ru_count_plurals():
    import sys
    sys.path.insert(0, str(REPO_ROOT / "tools" / "notes"))
    from build import ru_count
    forms = ("заметка", "заметки", "заметок")
    for n, word in [(1, "заметка"), (2, "заметки"), (5, "заметок"), (11, "заметок"), (12, "заметок"),
                    (14, "заметок"), (20, "заметок"), (21, "заметка"), (22, "заметки"), (25, "заметок"),
                    (101, "заметка"), (111, "заметок")]:
        assert ru_count(n, *forms) == f"{n} {word}"


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 393])
def test_the_strip_scrolls_sideways_on_a_phone(open_site, lang, width):
    page, _ = open_site(viewport={"width": width, "height": 780}, has_touch=True, lang=lang,
                        reduced_motion=True)
    row = page.locator(".nstrip__row")
    assert row.evaluate("r => r.scrollWidth > r.clientWidth"), "the row scrolls sideways"
    assert not page.evaluate("document.documentElement.scrollWidth > innerWidth"), "the page doesn't"
    first = page.locator(".nstrip__card").first.bounding_box()
    second = page.locator(".nstrip__card").nth(1).bounding_box()
    assert second["x"] < width, "the next card peeks in"
    # the heading's arrow stays on the heading's row, not a line of its own
    text = page.locator(".nstrip__text").bounding_box()
    arrow = page.locator(".nstrip__head .proof__arrow").bounding_box()
    assert arrow["x"] >= text["x"] + text["width"] - 0.5
    assert text["y"] <= arrow["y"] <= text["y"] + text["height"]
    assert first["x"] >= 0


def test_the_strip_is_three_across_on_desktop(open_site):
    page, _ = open_site(reduced_motion=True)
    row = page.locator(".nstrip__row")
    assert not row.evaluate("r => r.scrollWidth > r.clientWidth + 1")
    tops = page.locator(".nstrip__card").evaluate_all("els => els.map(e => Math.round(e.getBoundingClientRect().top))")
    assert len(set(tops)) == 1


def test_the_strip_marks_wrong_and_right_for_screen_readers(open_site):
    page, _ = open_site(reduced_motion=True)
    # a mistake note's card (a long-form note's card has no pair)
    card = page.locator(".nstrip__card:has(.vh)").first
    assert card.locator(".vh").first.inner_text().strip().startswith("Incorrect")
    assert card.locator("del.mark--specimen").count() == 1
    assert card.locator("ins.mark--target").count() == 1


# ---------------------------------------------------------------------------
# The wall of mistakes (2026-12-24, feature/wall-of-mistakes): on the English
# page, in the strip's place. Written by tools/notes/build.py (WALL).

WALL_ROWS = [3, 2, 3, 3, 3]   # the last brick, "all 30 notes", ends the fifth line

# the visible bricks, line by line: each one's ink as [left, right]
_WALL_LINES = """() => {
  const lines = new Map();
  for (const li of document.querySelectorAll('.wall > li')) {
    if (!li.getClientRects().length) continue;
    const ink = [...li.querySelectorAll('.wall__brick > :not(.vh)')].map(e => e.getBoundingClientRect());
    const top = Math.round(li.getBoundingClientRect().top);
    if (!lines.has(top)) lines.set(top, []);
    lines.get(top).push([Math.min(...ink.map(b => b.left)), Math.max(...ink.map(b => b.right))]);
  }
  return [...lines.values()];
}"""


def _wall_module():
    import sys
    sys.path.insert(0, str(REPO_ROOT / "tools" / "notes"))
    import build
    return build


def test_the_wall_links_each_mistake_to_its_note(open_site):
    """The bricks are the hand-set list, none of them a note the page's own
    specimens link to, and the last one opens the library and counts it."""
    page, _ = open_site(path="english/", reduced_motion=True)
    hrefs = page.locator(".wall__brick").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    assert hrefs == [f"/notes/{s}/" for s in _wall_module().WALL] + ["/notes/"]
    linked = page.locator("#specimen a.more-link").evaluate_all("els => els.map(e => e.getAttribute('href'))")
    assert linked and not set(linked) & set(hrefs)
    count = len([s for s in _order() if SHELF_OF[s] == "english"])
    assert page.locator(".wall__all").inner_text().strip() == f"all {count} notes"
    ru, _ = open_site(path="english/", lang="ru", reduced_motion=True)
    assert ru.locator(".wall__all").inner_text().strip() == f"все заметки: {count}"
    assert page.locator(".nstrip__card").count() == 0


def test_the_wall_says_what_the_notes_say():
    """A brick's mistake is the one its note leads with, word for word."""
    import re
    build = _wall_module()
    plain = lambda html: " ".join(re.sub(r"<[^>]+>", "", html).split())
    notes = {n["slug"]: n for n in build.load()}
    for slug in build.WALL:
        brick, lead = notes[slug]["wall"], notes[slug]["ledger_spec"].split(build.LEDGER_TO)[0]
        without_fix = plain(re.sub(r"<ins\b.*?</ins>", "", brick)).replace(" ?", "?")
        assert without_fix == plain(lead), slug


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [720, 768, 1024, 1280, 1440, 1920])
def test_the_wall_fills_every_line(open_site, lang, width):
    """The same five lines at every width, both edges straight, and a gap
    between two mistakes wide enough to tell them apart. If this fails after a
    phrase changed, the order in WALL has to be fitted again."""
    page, _ = open_site(path="english/", viewport={"width": width, "height": 900}, lang=lang,
                        reduced_motion=True)
    lines = page.evaluate(_WALL_LINES)
    assert [len(line) for line in lines] == WALL_ROWS
    box = page.locator(".nstrip--wall").bounding_box()
    size = float(page.locator(".wall").evaluate("e => parseFloat(getComputedStyle(e).fontSize)"))
    for line in lines:
        assert abs(line[0][0] - box["x"]) <= 1.5
        assert abs(line[-1][1] - (box["x"] + box["width"])) <= 1.5
        gaps = [b[0] - a[1] for a, b in zip(line, line[1:])]
        assert all(size <= gap <= 2.5 * size for gap in gaps), gaps


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 430])
def test_the_wall_is_one_paragraph_on_a_phone(open_site, lang, width):
    page, _ = open_site(path="english/", viewport={"width": width, "height": 780}, has_touch=True,
                        lang=lang, reduced_motion=True)
    assert page.locator(".wall > li:visible").count() == 9   # eight mistakes and the way to the rest
    assert page.locator(".wall__all").is_visible()
    assert page.locator(".wall > li").first.evaluate("e => getComputedStyle(e, '::after').content").find("/") > 0
    assert not page.evaluate("document.documentElement.scrollWidth > innerWidth")


@pytest.mark.parametrize("touch", [True, False])
def test_the_wall_tells_a_finger_that_it_opens(open_site, touch):
    """A pointer finds the links by hovering; on touch nothing said so (2026-12-25)."""
    page, _ = open_site(path="english/", viewport={"width": 390, "height": 664}, has_touch=touch)
    assert page.locator(".wall__hint").is_visible() is touch


def test_a_notes_ending_looks_like_a_link_on_a_phone(open_site):
    page, _ = open_site(path="notes/agree/", viewport={"width": 390, "height": 664}, has_touch=True)
    assert page.evaluate("getComputedStyle(document.querySelector('.contact__cta')).textDecorationLine") == "underline"


def test_the_wall_reads_as_wrong_then_right(open_site):
    """The struck line alone would be read as "my chef manager"."""
    page, _ = open_site(path="english/", reduced_motion=True)
    assert page.get_by_role("link", name="Incorrect: my chef. Correct: my manager", exact=True).count() == 1
    page, _ = open_site(path="english/", lang="ru", reduced_motion=True)
    assert page.get_by_role("link", name="Неверно: my chef. Верно: my manager", exact=True).count() == 1
    assert page.locator(".wall del.mark--specimen").count() == len(_wall_module().WALL)

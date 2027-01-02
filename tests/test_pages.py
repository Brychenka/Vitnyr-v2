"""The three discipline pages (2026-10-31): each one
is a real page with its own head, its own share card and its own place in the
sitemap, reached from the home page's doors and the masthead, and written so
that every sentence makes sense to a reader who only wants that discipline."""

import re
import xml.etree.ElementTree as ET
from urllib.parse import unquote

import pytest

from conftest import NARROW, REPO_ROOT, horizontal_overflow

SITE = "https://vitnyrcoach.com"
PAGES = ["english", "chess", "climbing"]
OTHERS = {
    "english": ("chess", "climb", "шахмат", "скалолаз"),
    "chess": ("english", "climb", "английск", "скалолаз"),
    "climbing": ("english", "chess", "английск", "шахмат"),
}


@pytest.mark.parametrize("slug", PAGES)
def test_page_has_its_own_head_in_both_languages(open_site, slug):
    page, _ = open_site(path=f"{slug}/")
    en_title = page.title()
    assert "Igor Shatsev" in en_title
    canonical = page.locator('link[rel="canonical"]').get_attribute("href")
    assert canonical == f"{SITE}/{slug}/"
    alternates = {
        a.get_attribute("hreflang"): a.get_attribute("href")
        for a in page.locator('link[rel="alternate"][hreflang]').all()
    }
    assert alternates == {"en": f"{SITE}/{slug}/", "ru": f"{SITE}/{slug}/?lang=ru",
                          "x-default": f"{SITE}/{slug}/"}
    assert page.locator('meta[property="og:url"]').get_attribute("content") == f"{SITE}/{slug}/"

    page, _ = open_site(path=f"{slug}/", query="?lang=ru")
    assert page.title() != en_title
    assert re.search("[а-я]", page.title())
    assert page.locator('link[rel="canonical"]').get_attribute("href") == f"{SITE}/{slug}/?lang=ru"


def test_titles_differ_across_all_four_pages(open_site):
    titles = set()
    for path in ["index.html"] + [f"{s}/" for s in PAGES]:
        page, _ = open_site(path=path)
        titles.add(page.title())
    assert len(titles) == 4


@pytest.mark.parametrize("slug", PAGES)
def test_page_share_card_is_its_own_and_actually_served(open_site, site_url, slug):
    page, _ = open_site(path=f"{slug}/")
    for sel in ('meta[property="og:image"]', 'meta[name="twitter:image"]'):
        assert page.locator(sel).get_attribute("content") == f"{SITE}/assets/share/og-{slug}.png"
    for name in (f"og-{slug}.png", f"og-{slug}-ru.png"):
        res = page.request.get(f"{site_url}/assets/share/{name}")
        assert res.ok and res.headers["content-type"] == "image/png", name


@pytest.mark.parametrize("slug", PAGES)
def test_page_json_ld_is_a_service_under_the_home_person(open_site, slug):
    page, _ = open_site(path=f"{slug}/")
    import json
    graph = json.loads(page.locator('script[type="application/ld+json"]').text_content())["@graph"]
    types = {n["@type"]: n for n in graph}
    assert set(types) == {"WebPage", "BreadcrumbList", "Service", "Person"}
    assert types["Service"]["@id"] == f"{SITE}/{slug}/#service"
    assert types["Service"]["provider"] == {"@id": f"{SITE}/#igor"}
    assert types["Person"]["name"] == "Igor Shatsev"
    assert [i["item"] for i in types["BreadcrumbList"]["itemListElement"]] == [f"{SITE}/", f"{SITE}/{slug}/"]
    # the home page's Person offers the same Service node
    home, _ = open_site()
    assert f'"@id": "{SITE}/{slug}/#service"' in home.content()


def test_sitemap_lists_every_page_in_two_languages(site_url, open_site):
    """Four pages, then the notes (feature/notes, 2026-11-20: the index and
    each note, newest first), each in both languages."""
    page, _ = open_site()
    body = page.request.get(f"{site_url}/sitemap.xml").text()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    root = ET.fromstring(body)
    locs = [u.find("s:loc", ns).text for u in root.findall("s:url", ns)]
    # the notes in the ledger's own order (tools/notes/build.py writes both)
    ledger = re.findall(r'class="ledger__link" href="([^"]+)"', (REPO_ROOT / "notes" / "index.html").read_text())
    assert ledger, "notes/index.html has no ledger"
    # then each other shelf, its own page and its notes (2026-12-13)
    shelves = []
    for d in ("chess", "climbing"):
        shelves += [f"/notes/{d}/"] + re.findall(
            r'class="(?:feature|ledger__link)[^"]*" href="([^"]+)"', (REPO_ROOT / "notes" / d / "index.html").read_text())
    expected = []
    for p in ["/", "/english/", "/chess/", "/climbing/", "/english/test/", "/notes/"] + ledger + shelves:
        expected += [SITE + p, SITE + p + "?lang=ru"]
    assert locs == expected
    for u in root.findall("s:url", ns):
        langs = [l.get("hreflang") for l in u.findall("x:link", ns)]
        assert langs == ["en", "ru", "x-default"]


def test_home_doors_and_mark_lead_to_the_three_pages(open_site):
    page, _ = open_site()
    for slug in PAGES:
        assert page.locator(f'#origin .door[href="/{slug}/"]').count() == 1
        assert page.locator(f'#origin .origin__hit[href="/{slug}/"]').count() == 1
        assert page.locator(f'.hero__title [data-l="en"] a.hero__door[href="/{slug}/"]').count() == 1


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_the_home_titles_links_look_like_links_at_rest(open_site, theme):
    """They showed only on hover, which a phone never has (2027-01-02). Each
    name is in full ink, with its own stroke of the mark beside it."""
    page, _ = open_site(theme=theme)
    doors = page.evaluate("""() => { const ink = v => { const p = document.createElement('i'); p.style.color = `var(${v})`;
            document.body.append(p); const c = getComputedStyle(p).color; p.remove(); return c; };
        const names = {[ink('--amber')]: 'amber', [ink('--green')]: 'green'}, fg = ink('--fg');
        return [...document.querySelectorAll('.hero__door')].map(a => { const s = a.querySelector('.hero__stroke');
            return [a.dataset.discipline, getComputedStyle(a).color === fg, names[getComputedStyle(s).stroke],
                    s.getAttribute('aria-hidden'), a.textContent.trim().length > 4]; }); }""")
    one = [["english", True, "amber", "true", True], ["chess", True, "amber", "true", True], ["climbing", True, "green", "true", True]]
    assert doors == one * 2, doors


def test_pointing_at_a_title_link_dims_the_other_two(open_site):
    """As the mark in the navigation does, by pointer and by keyboard."""
    page, _ = open_site(reduced_motion=True)
    dim = """() => { const on = [...document.querySelectorAll('.hero__door')].filter(a => a.getClientRects().length);
        const full = getComputedStyle(document.querySelector('.hero__title')).color;
        return on.map(a => getComputedStyle(a).color !== full); }"""
    doors = page.locator(".hero__door:visible")
    assert page.evaluate(dim) == [False, False, False]
    doors.nth(1).hover()
    page.wait_for_timeout(150)
    assert page.evaluate(dim) == [True, False, True]
    page.mouse.move(5, 400)
    page.locator(".masthead .tools__notes").focus()
    for _ in range(12):
        page.keyboard.press("Tab")
        if page.evaluate("document.activeElement.matches('.hero__door')"):
            break
    page.wait_for_timeout(150)
    assert page.evaluate(dim) == [False, True, True]
    # and its focus ring is whole: the title's mask cut the top off
    assert page.evaluate("getComputedStyle(document.activeElement.closest('.line')).overflow") == "visible"


def test_the_home_title_still_reads_as_a_sentence(open_site):
    """The commas are for a screen reader and a search result only."""
    for lang, words in (("en", "English, chess, climbing."), ("ru", "Английский, шахматы, скалолазание.")):
        page, _ = open_site(lang=lang)
        assert page.locator(f'.hero__title [data-l="{lang}"] em').text_content().replace("\u00a0", " ").strip() == words


@pytest.mark.parametrize("slug", PAGES)
def test_masthead_links_the_pages_and_marks_the_current_one(open_site, slug):
    page, _ = open_site(path=f"{slug}/")
    # a.tool--icon: SITE-PLAN C4 put the "Photos" text link in this group too
    links = page.locator(".tools__group--disciplines a.tool--icon")
    assert links.count() == 3
    hrefs = [a.get_attribute("href") for a in links.all()]
    assert hrefs == ["/english/", "/chess/", "/climbing/"]
    current = page.locator('.tools__group--disciplines a[aria-current="page"]')
    assert current.count() == 1 and current.get_attribute("href") == f"/{slug}/"
    assert page.locator(".masthead .lockup").get_attribute("href") == "/"
    assert page.locator("a.eyebrow__home").get_attribute("href") == "/"


@pytest.mark.parametrize("slug", PAGES)
def test_page_body_never_names_the_other_disciplines(open_site, slug):
    """The rule: every sentence on a discipline page makes sense to someone who
    only wants that discipline; the masthead's icons are the way to the other
    two. The contact channels' own descriptions (what each profile is about)
    are one exception; the other is what says a review is translated from
    English, which names a language, not a discipline. Checked on rendered text, both languages."""
    for lang in ("en", "ru"):
        page, _ = open_site(path=f"{slug}/", lang=lang)
        text = page.evaluate(
            """() => {
                const main = document.querySelector('main').cloneNode(true);
                main.querySelectorAll('.channels, .vh, .voice__tr, .voices__from, [hidden]').forEach(e => e.remove());
                document.body.appendChild(main);
                main.style.position = 'absolute';
                const t = main.innerText;
                main.remove();
                return t.toLowerCase();
            }"""
        )
        # "climb the ratings" is chess talk (the §01 heading), not a pointer to climbing
        text = text.replace("climb the ratings", "")
        for word in OTHERS[slug]:
            assert word not in text, (slug, lang, word)


@pytest.mark.parametrize("slug", PAGES)
def test_page_ends_on_contact_with_no_detour(open_site, slug):
    """No block between the last section and contact sends the reader to
    another discipline (the bridge was removed 2026-11-23)."""
    page, _ = open_site(path=f"{slug}/")
    assert page.locator(".bridge").count() == 0
    prev = page.evaluate("document.getElementById('contact').previousElementSibling.tagName")
    assert prev == "SECTION"
    others = [f"/{s}/" for s in PAGES if s != slug]
    hrefs = page.evaluate("[...document.querySelectorAll('main a')].map(a => a.getAttribute('href'))")
    assert not [h for h in hrefs if h in others]


@pytest.mark.parametrize("slug,word", [("english", "English"), ("chess", "chess"), ("climbing", "climbing")])
def test_every_telegram_link_names_the_discipline(open_site, slug, word):
    page, _ = open_site(path=f"{slug}/")
    hrefs = {a.get_attribute("href") for a in page.locator('a[href^="https://t.me/vitnyr?text="]').all()}
    assert hrefs, "no Telegram links"
    for h in hrefs:
        assert word in unquote(h), h


@pytest.mark.parametrize("slug", PAGES)
def test_page_is_clean_at_phone_width_in_russian_dark(open_site, console_guard, slug):
    page, _ = open_site(path=f"{slug}/", lang="ru", theme="dark", viewport=NARROW,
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


@pytest.mark.parametrize("slug", PAGES)
def test_page_has_no_testimonials_it_cannot_back(open_site, slug):
    """Real material only: the nine LinkedIn testimonials are all from English
    students, so only /english/ carries them; climbing has its own seven
    (2026-12-30). Chess keeps a PLACEHOLDER comment until a real quote exists,
    never an invented one."""
    page, _ = open_site(path=f"{slug}/")
    voices = page.locator(".sec--voices").count()
    if slug in ("english", "climbing"):
        assert voices == 1
    else:
        assert voices == 0
        assert "PLACEHOLDER" in page.content()


# --- 2026-11-21: the footer's three readings (B3) are gone. What is left is
# "Your move." and the colophon, with the engraved clock standing on the
# colophon's rule at the right edge, on every page, at both widths. ---

@pytest.mark.parametrize("viewport", [NARROW, None], ids=["375", "1280"])
@pytest.mark.parametrize("path", ["index.html"] + [f"{s}/" for s in PAGES])
def test_footer_clock_stands_on_the_colophon_rule(open_site, path, viewport):
    page, _ = open_site(path=path, viewport=viewport, has_touch=viewport is NARROW)
    assert page.locator(".foot__notes, .foot__link").count() == 0
    geo = page.evaluate(
        """() => { const r = s => document.querySelector(s).getBoundingClientRect();
                   const c = r('.foot .vig--chess-clock'), b = r('.foot__base');
                   return { gap: b.top - c.bottom, right: b.right - c.right,
                            rule: getComputedStyle(document.querySelector('.foot__base')).borderTopStyle }; }""")
    assert abs(geo["gap"]) < 1 and abs(geo["right"]) < 1, geo
    assert geo["rule"] == "solid"
    assert not horizontal_overflow(page)


# --- SITE-PLAN E1 (2026-11-20): every contact section says what happens after
# the message (message, a free 30-minute trial, then a plan), in both
# languages. Since 2026-11-24 it is said once, in the contact text; the
# separate three-step strip repeated it and was cut. Prices (2026-12-21): a
# discipline page's contact text names one, "from $20"; home names none. Since
# 2027-01-01 a discipline page's text stands in three labelled parts, the trial
# first: in one paragraph the trial and the price were in the middle. ---

@pytest.mark.parametrize("path", ["index.html"] + [f"{s}/" for s in PAGES])
def test_contact_says_what_happens_next(open_site, path):
    home = path == "index.html"
    for lang, trial, plan in (("en", "30-minute trial" if home else "30 minutes, free", "agree on a plan"),
                              ("ru", "30 минут", "составим план")):
        page, _ = open_site(path=path, lang=lang)
        text = page.locator("#contact").inner_text()
        assert trial in text and plan in text, (path, lang)
        assert page.locator("#contact .steps").count() == 0
        prices = re.findall(r"[$€₽֏]|AMD|USD|руб|драм", text, re.I)
        if home:
            assert not prices, "no prices on home"
        else:
            assert prices == ["$"], (path, lang, prices)
            parts = page.locator("#contact .terms dd:visible").all_inner_texts()
            assert len(parts) == page.locator("#contact .terms dt:visible").count() == 3, (path, lang)
            assert trial in parts[0] and plan in parts[0], (path, lang)
            assert re.match(r"From \$20" if lang == "en" else r"От 20\s\$", parts[1]), (path, lang)


# --- SITE-PLAN G3/G4 (2026-11-20): GSAP, Lenis and the fonts are served from
# the site; loading a page asks no third party for anything. ---

@pytest.mark.parametrize("path", ["index.html"] + [f"{s}/" for s in PAGES])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_pages_load_nothing_from_third_parties(open_site, site_url, path, lang):
    page, ctx = open_site(path=path, lang=lang)
    seen = []
    page.on("request", lambda r: seen.append(r.url))
    page.reload(wait_until="networkidle")
    outside = sorted({u.split("/")[2] for u in seen if not u.startswith(site_url)})
    assert outside == [], outside
    assert "lora-ready" in page.locator("html").get_attribute("class")   # the wordmark's font arrived
    fonts = {u.rsplit("/", 1)[1] for u in seen if "/assets/fonts/" in u}
    assert any(f.startswith("lora-latin") for f in fonts)
    if lang == "ru":
        assert any(f.startswith("lora-cyrillic") for f in fonts)


@pytest.mark.parametrize("path", ["", "english/"])
def test_translated_reviews_say_so(open_site, path):
    """On the Russian page every review reads in Russian, and exactly the seven
    written in English carry the "translated" mark (on the English page one of
    the seven is under the opening, not in the row). On the English page there
    is neither a Russian quote nor a mark."""
    page, _ = open_site(path=path, lang="ru")
    cards = page.locator(".voices__list:not(.is-clone) .voice").evaluate_all("""els => els
        .filter(e => getComputedStyle(e).display !== 'none')
        .map(e => ({
            quote: e.querySelector('.voice__q').innerText,
            mark: [...e.querySelectorAll('.voice__tr span:first-child')].map(m => m.innerText).join('') }))""")
    moved = path == "english/"
    assert len(cards) == 9 - moved
    for c in cards:
        assert re.search("[а-я]{3}", c["quote"]) and not re.search("[a-z]{3}", c["quote"]), c
    assert [c["mark"] for c in cards if c["mark"]] == ["Перевод с английского"] * (7 - moved)

    page, _ = open_site(path=path, lang="en")
    text = page.locator(".voices__band").inner_text()
    assert not re.search("[а-яА-Я]", text)


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_climbers_reviews(open_site, lang):
    """2026-12-30: seven, one of them under the opening and not in the row
    (tests/test_climbing_said.py), each signed in the page's language, the Russian ones
    marked as translations, grades marked where a quote has a before and an
    after. No link to LinkedIn: they aren't there."""
    page, _ = open_site(path="climbing/", lang=lang)
    cards = page.locator(".voices__list:not(.is-clone) .voice")
    names = cards.locator(".voice__name").all_inner_texts()
    assert names == {"en": ["Nastya", "Artem D.", "Zhenya D.", "Igor F.", "Irina P.", "Nastya I."],
                     "ru": ["Настя", "Артём Д.", "Женя Д.", "Игорь Ф.", "Ирина П.", "Настя И."]}[lang]
    for quote in cards.locator(".voice__q").all_inner_texts():
        assert bool(re.search("[а-я]{3}", quote)) == (lang == "ru"), quote
    assert cards.locator(".voice__tr:visible").count() == (6 if lang == "ru" else 0)
    assert page.locator(".voices__from:visible").count() == (lang == "ru")
    marks = cards.locator(".voice__was:visible, .voice__now:visible").all_inner_texts()
    assert [m[:3].strip() for m in marks] == ["6a", "6c", "6a", "6b+"]
    assert page.locator("#voices a").count() == 0


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("size", [(375, 780), (1280, 800)], ids=["375", "1280"])
def test_a_whole_climbing_review_fits_the_screen(open_site, lang, size):
    """They are whole, not excerpts: at the other pages' type size the row was
    1042px tall in Russian on a laptop, so no review could be read at once."""
    page, _ = open_site(path="climbing/", lang=lang, viewport={"width": size[0], "height": size[1]},
                        has_touch=size[0] < 600)
    page.wait_for_selector(".voices__list.is-clone", state="attached")
    page.evaluate("document.fonts.ready")
    assert page.locator(".voices__band").evaluate("e => e.offsetHeight") < size[1] - 90


@pytest.mark.parametrize("path", ["", "english/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_two_reviews_mark_where_the_student_started_and_got_to(open_site, path, lang):
    """Amber under the "before", green under the "after", only in the two
    quotes that say both. Words inside the quote only, so the marks add nothing
    to what the reviewer wrote. The strip's copy carries them too. On the
    English page the second of the two stands under the opening instead."""
    page, _ = open_site(path=path, lang=lang)
    page.wait_for_selector(".voices__list.is-clone", state="attached")
    ink = page.evaluate("""() => ['--ink-specimen', '--ink-target'].map(v => {
        const s = document.createElement('i'); s.style.color = `var(${v})`; document.body.append(s);
        const c = getComputedStyle(s).color; s.remove(); return c; })""")
    row = [".voices__list:not(.is-clone) .voice", ".voices__list.is-clone .voice"]
    for where in row + ([".said__quote"] if path else []):
        got = page.locator(where).evaluate_all("""els => els
            .map(e => [...e.querySelectorAll('.voice__q .voice__was, .voice__q .voice__now')]
                .filter(m => m.closest('p').offsetParent && getComputedStyle(m).visibility !== 'hidden')
                .map(m => [m.textContent, getComputedStyle(m).textDecorationColor]))
            .filter(m => m.length)""")
        words = {"en": [["basic A1–A2 level", "confident B2+ level"],
                        ["kinda fumbling through conversations", "chat with ease"]],
                 "ru": [["базового A1–A2", "уверенного B2+"],
                        ["давались мне со скрипом", "болтаю легко"]]}[lang]
        if path:
            words = words[:1] if where in row else words[1:]
        assert [[t for t, _ in m] for m in got] == words
        assert [[c for _, c in m] for m in got] == [ink] * len(words)

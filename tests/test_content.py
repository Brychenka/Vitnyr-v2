"""Content and positioning rules from CLAUDE.md that no other test enforces:
real material only, the three confirmed facts worded exactly, the name in both
languages, and the placeholders still visibly flagged (not silently shipped)."""

import re

import pytest

from conftest import bring_who_row


def visible_text(page):
    return page.evaluate("() => document.body.innerText")


def test_name_is_igor_shatsev_in_english(open_site):
    page, _ = open_site()
    assert "Igor Shatsev" in visible_text(page)


def test_name_is_igor_shatsev_in_cyrillic_in_russian(open_site):
    # Igor, 2026-12-21: the Russian site gives the person's name in Cyrillic,
    # not the Latin spelling, and not replaced by the umbrella brand
    page, _ = open_site(lang="ru")
    text = visible_text(page)
    assert "Игорь Шацев" in text
    assert "Igor Shatsev" not in text


PAGES = ("english/", "chess/", "climbing/")


def test_chess_rating_is_a_peak_stated_without_fide(open_site):
    # 2100 is his peak (his live rating moves around 1950-2100), never
    # "FIDE". \b so this doesn't trip on "confidence". Beside the number the
    # reader sees where it's from, so nobody takes it for a FIDE rating.
    # The figure is on the home page's chess door and in /chess/'s hero.
    for path, figure, wording in (
        ("index.html", ".door--chess .door__facts", {"en": "lichess peak 2100", "ru": "пик 2100 на lichess"}),
        ("chess/", ".creds__link", {"en": "2100 lichess peak", "ru": "2100 пик на lichess"}),
    ):
        for lang, peak in wording.items():
            page, _ = open_site(lang=lang, path=path)
            text = visible_text(page).replace("\xa0", " ")
            fact = " ".join(page.locator(figure).inner_text().split()).lower()
            assert peak in fact, (path, lang, fact)
            assert not re.search(r"\bFIDE\b", text, re.I), "'FIDE' must not appear"


def test_chess_rating_links_to_lichess(open_site):
    page, _ = open_site(path="chess/")
    link = page.locator(".creds a.creds__link")
    assert link.count() == 1
    assert link.get_attribute("href") == "https://lichess.org/@/yngvibrychenka"
    assert link.get_attribute("target") == "_blank" and "noopener" in link.get_attribute("rel")
    assert link.locator(".creds__k").inner_text() == "2100"
    assert "https://lichess.org/@/yngvibrychenka" in page.content()   # the Person's sameAs


@pytest.mark.parametrize("lang,count,own", [
    ("en", "200+ clients across all three", "100+ clients"),
    ("ru", "больше двухсот учеников по всем трём направлениям", "100+ учеников")])
def test_home_counts_all_three_and_english_its_own(open_site, lang, count, own):
    """Igor, 2027-01-02: 200+ is English, chess and climbing together, so the
    line says so, and the English door keeps its own 100+."""
    page, _ = open_site(lang=lang)
    assert count in page.locator(".hero--home .stand:visible").inner_text().replace("\u00a0", " ")
    assert own in page.locator(".door--english").inner_text().replace("\u00a0", " ")


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_homes_climbing_door_says_what_the_climbing_page_says(open_site, lang):
    """2027-01-02: each door gives Igor's own level and his students'. The
    figure is the climbing page's, word for word, so a change there has to come
    here; and it never parts from its noun at the end of a row."""
    page, _ = open_site(path="climbing/", lang=lang)
    figure = " ".join(page.locator(f".creds__long {s}").text_content().strip() for s in (".creds__k", ".creds__v"))
    page, _ = open_site(lang=lang)
    door = page.locator(".door--climbing .door__facts").inner_text()
    assert door.replace("\u00a0", " ").endswith(" · " + figure.replace("\u00a0", " "))
    assert "50+\u00a0" in door


@pytest.mark.parametrize("path,figure", [("english/", "100+"), ("climbing/", "50+")])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_student_figure_leads_to_the_reviews(open_site, path, figure, lang):
    """2027-01-01: the first review stands about 8 phone screens down on English
    and 6 on climbing, and nothing at the top said they were there. The link says
    the section's own words, so a new title there has to reach it."""
    page, _ = open_site(path=path, lang=lang, reduced_motion=True, viewport={"width": 390, "height": 844}, has_touch=True)
    link = page.locator(".creds a[href='#voices']")
    assert link.locator(".creds__k").inner_text() == figure
    assert link.locator(".creds__more").inner_text().strip().lower() in page.locator("#voices-title").inner_text().lower()
    link.click()
    page.wait_for_function("Math.abs(document.querySelector('#voices').getBoundingClientRect().top) < innerHeight / 2")
    assert page.evaluate("document.activeElement.id") == "voices"


def test_climbing_grades_are_kept_distinct(open_site):
    # rendered text, not source: J2 (Jury Pass II) established that a
    # climbing grade's 7c/7C case must survive an uppercase ancestor rule.
    # The figures moved with the readout's retirement (discipline pages,
    # 2026-10-31) to the home page's climbing door and /climbing/'s hero.
    page, _ = open_site()
    facts = page.locator(".door--climbing .door__facts").inner_text()
    assert facts.replace("\u00a0", " ") == "7c redpoint and Kilter · 50+ climbers back from injury or up a grade"
    page, _ = open_site(path="climbing/")
    keys = page.locator(".creds .creds__k").all_inner_texts()
    assert keys == ["7c", "50+", "from $20"]


def test_credential_figures_keep_their_case_beside_uppercase_labels(open_site):
    """The regression J2 fixed for .domain__stat, then pinned on the readout:
    a figure must not inherit an uppercase transform. Each discipline page's
    credential strip sets its label (.creds__v) in caps, so its figure
    (.creds__k) is the one that must keep its case. Rendered text, not
    source, so a CSS regression is what fails here. The price is a figure
    too since 2026-12-21 (Igor: "from $20" in the facts row)."""
    page, _ = open_site(path="english/")
    keys = page.locator(".creds .creds__k").all_inner_texts()
    assert keys[1:] == ["10 years", "100+", "from $20"]


# --- Discipline pages (2026-10-31): §03 Specimens used to hold all three
# disciplines' groups and swap them on a commit from the mark. Each page now
# carries only its own group, shown with no commit at all. ---

@pytest.mark.parametrize("path,name", [("english/", "english"), ("chess/", "chess"), ("climbing/", "climbing")])
def test_each_page_shows_only_its_own_specimens(open_site, path, name):
    page, _ = open_site(path=path)
    groups = page.locator("#specimen .specimens-group")
    assert groups.count() == 1
    assert groups.get_attribute("data-discipline-group") == name
    assert groups.is_visible()
    assert groups.locator(".spec").count() == 3
    assert groups.locator(".spec__why").count() == 6  # en + ru per specimen


LINKEDIN = [("LinkedIn", "https://www.linkedin.com/in/vitnyrcoach/")]
OWN_CHANNEL = {
    "index.html": LINKEDIN, "english/": LINKEDIN, "notes/agree/": LINKEDIN,
    "chess/": [("Lichess", "https://lichess.org/@/yngvibrychenka")],
    "notes/calculation/": [("Lichess", "https://lichess.org/@/yngvibrychenka")],
    "climbing/": [("Instagram", "https://www.instagram.com/brychenka/")],
    "notes/overgrip/": [("Instagram", "https://www.instagram.com/brychenka/")],
}


@pytest.mark.parametrize("path", OWN_CHANNEL)
def test_contact_handles_are_real(open_site, path):
    """The real handles landed 2026-09 (commit dd1ff9c): no more `.ch__todo`
    chips, and every href is a real link rather than "#". Since 2026-12-22
    each page lists only its own channel: Lichess on chess, Instagram on
    climbing, LinkedIn on home and English (off the other two since
    2026-12-30: the profile is about English); a note follows its shelf."""
    page, _ = open_site(path=path)
    assert page.locator(".channels .ch__todo").count() == 0
    hrefs = page.locator(".channels a").evaluate_all(
        "els => els.map(a => a.getAttribute('href'))"
    )
    assert hrefs == [
        "https://t.me/vitnyr",
        *[href for _, href in OWN_CHANNEL[path]],
        "mailto:igor@vitnyrcoach.com",
    ]


SUBJECTS = {   # home is for all three, so it names none
    "index.html": ("Free trial lesson", "Бесплатное пробное занятие"),
    "english/": ("Free trial English lesson", "Бесплатное пробное занятие по английскому"),
    "chess/": ("Free trial chess lesson", "Бесплатное пробное занятие по шахматам"),
    "climbing/": ("Free trial climbing session", "Бесплатное пробное занятие по скалолазанию"),
    "notes/agree/": ("Free trial English lesson", "Бесплатное пробное занятие по английскому"),
    "notes/calculation/": ("Free trial chess lesson", "Бесплатное пробное занятие по шахматам"),
    "notes/talon-grip/": ("Free trial climbing session", "Бесплатное пробное занятие по скалолазанию"),
}


@pytest.mark.parametrize("lang,word", [("en", "or by email"), ("ru", "или по почте")])
@pytest.mark.parametrize("path", SUBJECTS)
def test_email_is_offered_beside_telegram(open_site, path, lang, word):
    """The line under the CTA offers email too, to the address the channels row
    shows. Its subject is in the reader's language and, since 2027-01-02, says
    which of the three the letter is about, as the Telegram message does."""
    subject = SUBJECTS[path][lang == "ru"]
    from urllib.parse import unquote
    page, _ = open_site(path=path, lang=lang)
    link = page.locator(".contact__via a")
    assert link.inner_text() == word
    address, _, query = link.get_attribute("href").partition("?")
    assert unquote(query) == f"subject={subject}"
    shown = page.locator(".channels a[href^='mailto:']")
    assert shown.get_attribute("href") == address
    assert shown.locator(".ch__v").inner_text() == address[len("mailto:"):]


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
@pytest.mark.parametrize("width", [320, 375, 1280])
def test_russian_pages_offer_email_under_the_button(open_site, path, width):
    """2027-01-02: the button and the phone bar open only Telegram, which mostly
    fails from Russia, and email was first offered at the end of the page. The
    link is the contact section's own: the same words, subject and ticked lines.
    A finger hits it, and the links after it keep their own 44px."""
    page, _ = open_site(path=path, lang="ru", viewport={"width": width, "height": 812}, has_touch=width < 600, reduced_motion=True)
    hero, contact = page.locator("#hero .page-hero__mail a"), page.locator(".contact__mail a")
    assert hero.inner_text() == contact.inner_text() == "или по почте"
    assert hero.get_attribute("href") == contact.get_attribute("href")
    reach = page.evaluate("""() => [...document.querySelectorAll('#hero .page-hero__actions a:not(.page-cta)')].map(el => {
        el.scrollIntoView({block: 'center', behavior: 'instant'});
        const r = el.getBoundingClientRect(), x = r.left + Math.min(r.width / 2, 40), mid = r.top + r.height / 2;
        const hit = y => { const t = document.elementFromPoint(x, y); return !!t && el.contains(t); };
        let up = 0, down = 0; while (up < 60 && hit(mid - up - 1)) up++; while (down < 60 && hit(mid + down + 1)) down++;
        return up + down + 1; })""")
    assert reach[0] >= 43 and (width > 600 or min(reach) >= 43), reach
    bring_who_row(page, 0)
    page.locator(".rows > li:not(.rows__kid) .row__pick").first.click()
    assert "&body=" in hero.get_attribute("href") and hero.get_attribute("href") == contact.get_attribute("href")
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    assert contact.inner_text() == "or by email" and not hero.is_visible()   # English keeps the button alone


@pytest.mark.parametrize("path", OWN_CHANNEL)
def test_contact_channel_order_is_telegram_own_email(open_site, path):
    page, _ = open_site(path=path)
    order = page.locator(".channels .ch__k").all_inner_texts()
    assert [o.strip() for o in order] == ["Telegram", *[n for n, _ in OWN_CHANNEL[path]], "Email"]


@pytest.mark.parametrize("lang,line", [("en", "I usually reply within a day"), ("ru", "Обычно отвечаю в течение дня")])
def test_telegram_says_when_the_reply_comes(open_site, lang, line):
    page, _ = open_site(path="english/", lang=lang)
    assert page.locator(".channels .ch__hint").first.inner_text() == line


def test_og_url_and_image_use_the_real_domain(open_site):
    """P1 (Stage 6): og:url / og:image landed as a real share card + a
    documented placeholder domain; 2026-09-23 swapped for Igor's registered
    domain, vitnyrcoach.com (not hosted yet)."""
    page, _ = open_site()
    assert page.locator('meta[property="og:url"]').get_attribute("content") == "https://vitnyrcoach.com/"
    assert (
        page.locator('meta[property="og:image"]').get_attribute("content")
        == "https://vitnyrcoach.com/assets/share/og-share-2.png"
    )
    assert page.locator('meta[property="og:title"]').count() == 1


def test_canonical_and_hreflang_share_the_same_domain(open_site):
    page, _ = open_site(lang="en")
    assert page.locator('link[rel="canonical"]').count() == 1
    assert page.locator('link[rel="canonical"]').get_attribute("href") == "https://vitnyrcoach.com/"
    alternates = {
        el.get_attribute("hreflang"): el.get_attribute("href")
        for el in page.locator('link[rel="alternate"][hreflang]').all()
    }
    assert alternates == {
        "en": "https://vitnyrcoach.com/",
        "ru": "https://vitnyrcoach.com/?lang=ru",
        "x-default": "https://vitnyrcoach.com/",
    }


def test_russian_url_is_its_own_canonical_with_russian_head(open_site):
    """2026-09-23: a static canonical of "/" told Google ?lang=ru was a
    duplicate, contradicting its own hreflang. The Russian load now carries
    a self-referencing canonical, html[lang=ru], and the Russian title and
    description; switching back restores the English set."""
    page, _ = open_site(query="?lang=ru")
    assert page.locator('link[rel="canonical"]').count() == 1
    assert page.locator('link[rel="canonical"]').get_attribute("href") == "https://vitnyrcoach.com/?lang=ru"
    assert page.locator("html").get_attribute("lang") == "ru"
    assert page.title() == "Игорь Шацев — преподаватель английского, тренер по шахматам и скалолазанию в Ереване | Vitnyr"
    desc = page.locator('meta[name="description"]').get_attribute("content")
    assert "преподаватель" in desc and "Игорь Шацев" in desc
    assert page.locator('meta[name="description"]').evaluate("el => el.textContent") == ""
    page.locator(".masthead .langswitch").click()
    page.wait_for_function("document.documentElement.lang === 'en'")
    assert page.title() == "Igor Shatsev — English, Chess & Climbing Coach in Yerevan | Vitnyr"
    assert page.locator('link[rel="canonical"]').get_attribute("href") == "https://vitnyrcoach.com/"
    assert "преподаватель" not in page.locator('meta[name="description"]').get_attribute("content")


def test_share_card_asset_is_actually_served(open_site, site_url):
    """The og:image / twitter:image meta values are necessarily absolute
    placeholder-domain URLs (no real domain exists yet), but the asset
    itself has to exist at that same path once the domain is swapped in —
    checked here against the real path, relative to site root."""
    page, _ = open_site()
    resp = page.request.get(f"{site_url}/assets/share/og-share-2.png")
    assert resp.ok
    assert resp.headers.get("content-type", "").startswith("image/")
    ru = page.request.get(f"{site_url}/assets/share/og-share-2-ru.png")
    assert ru.ok


def test_person_json_ld_carries_only_confirmed_facts(open_site):
    page, _ = open_site()
    graph = page.evaluate(
        """() => JSON.parse(document.querySelector('script[type="application/ld+json"]').textContent)"""
    )["@graph"]
    assert [n["@type"] for n in graph] == ["WebSite", "Person"]
    data = graph[1]
    assert data["name"] == "Igor Shatsev"
    assert data["sameAs"] == [
        "https://t.me/vitnyr",
        "https://www.linkedin.com/in/vitnyrcoach/",
        "https://www.instagram.com/brychenka/",
        "https://lichess.org/@/yngvibrychenka",
        "https://www.google.com/search?kgmid=/g/11p374td56",
    ]
    assert "FIDE" not in str(graph)
    assert [o["itemOffered"]["name"] for o in data["makesOffer"][1:]] == [
        "English coaching", "Chess coaching", "Climbing coaching",
    ]


def test_repetitor_is_visible_on_the_english_page_only(open_site):
    """2026-09-23: "репетитор" is what Russian searchers type, but Igor
    wanted it off the page. Since 2026-12-24 (Igor) the English page says it
    once, in the line above the hero; home keeps it in the RU description
    and the JSON-LD."""
    for lang in ("en", "ru"):
        page, _ = open_site(lang=lang)
        assert "репетитор" not in page.locator("body").inner_text().lower()
    page, _ = open_site(query="?lang=ru")
    assert "репетитор" in page.locator('meta[name="description"]').get_attribute("content")
    page, _ = open_site(path="english/", lang="ru")
    assert "репетитор английского" in page.locator(".hero .eyebrow").inner_text().lower()
    assert page.locator("body").inner_text().lower().count("репетитор") == 1


def test_real_chess_photos_carry_alt_text(open_site):
    page, _ = open_site()
    for img in page.locator('img[data-src*="collage/chess-"]').all():
        assert img.get_attribute("alt").strip()


@pytest.mark.parametrize("path,count", [("index.html", 3), ("english/", 4), ("chess/", 4), ("climbing/", 4)])
def test_section_numbering_is_sequential(open_site, path, count):
    page, _ = open_site(path=path)
    nums = page.locator(".sec .label .num").all_inner_texts()
    assert [n.strip() for n in nums] == [f"{i:02d}" for i in range(1, count + 1)]


def test_home_runs_hero_doors_voices_work_method_contact(open_site):
    """SITE-PLAN D2 (2026-11-20), replacing Discipline pages Stage 1's
    hero -> method -> doors: home is a doorway. The mark with its three
    doors comes straight after the hero (§01), then the reviews, then the
    photos and the notes (between the doors and the reviews until
    2027-01-02: they kept the reviews four screens down), then the method, shortened to its five names (§02), then contact (§03). Cheap
    regression guard against a later change moving them around."""
    page, _ = open_site()
    ids = page.locator(".sec[id]").evaluate_all("els => els.map(e => e.id)")
    assert ids == ["origin", "voices", "work", "method", "contact"]
    assert page.locator("#origin .label .num").inner_text().strip() == "01"
    assert page.locator("#method .label .num").inner_text().strip() == "02"


def test_home_method_is_the_five_names_and_the_way_to_each_page(open_site):
    """D2: no accordions on home; the five names, not clickable, then one
    line linking to each discipline page's own #method, in both languages."""
    for lang in ("en", "ru"):
        page, _ = open_site(lang=lang)
        assert page.locator("#method .mech__toggle").count() == 0
        assert page.locator("#method .mechanisms li").count() == 5
        hrefs = page.locator("#method .mech__more:visible a").evaluate_all(
            "els => els.map(e => e.getAttribute('href'))")
        assert hrefs == ["/english/#method", "/chess/#method", "/climbing/#method"]


# --- Spark Order S9A / move 09: each specimen is addressable, and the claim it
# sits under ("Your errors are a finite list") never gets a fabricated number
# put beside it. S0 decided that line is the whole claim; no figure is invented. ---

# English order: copula first, so the first specimen under the plate is the
# sentence the plate draws ("I am agree"). SITE-PLAN B2, 2026-11-20.
SPECIMEN_IDS = [
    "specimen-copula", "specimen-reflexive", "specimen-register",
    "specimen-chess-calculation", "specimen-chess-memory", "specimen-chess-tilt",
    "specimen-climbing-grip", "specimen-climbing-legs", "specimen-climbing-beta",
]


def test_no_invented_count_beside_the_finite_list_claim(open_site):
    """"Real material only": the specimens section is the one place on each
    discipline page built to tempt a fabricated statistic ("the average learner has N errors"). Its
    prose — the heading, the lede, every specimen label and every "why" —
    carries no digit, in either language. Adding one fails here."""
    for path in PAGES:
        for lang in ("en", "ru"):
            page, _ = open_site(lang=lang, path=path)
            shown = page.locator("#specimen .spec").count()
            prose = page.evaluate(
                """() => {
                    const sec = document.getElementById('specimen');
                    const sel = '.sec__head h2, .sec__lede [data-l],'
                              + ' .spec__why';
                    return [...sec.querySelectorAll(sel)]
                        .map(el => el.textContent).join('  ');
                }"""
            )
            # a hypothetical distance in a specimen's description ("only 2 moves
            # into the attack") is not a statistic — only bare counts are barred
            prose = re.sub(r"\b\d+ (moves?|ход\w*)", "", prose)
            # counting the examples on the page is no statistic either
            # (climbing, Igor 2026-12-21: «Приведу 3 примера»), but only the
            # true count passes: any other number beside "examples" still fails
            prose = re.sub(rf"\b{shown} (examples?|пример\w*)", "", prose)
            low = prose.lower()
            assert len(low) > 200, "reading the wrong block — specimen prose is missing"
            assert not re.search(r"\d", prose), f"a digit crept into the specimen prose: {prose!r}"


def test_each_specimen_is_addressable_by_its_own_permalink(open_site):
    """Every .spec carries a stable, language-neutral id, so a link can point
    at one specific error, not the whole section. The ids survived the split
    unchanged, which is what the home page's old-link redirect relies on."""
    ids = []
    for path in PAGES:
        page, _ = open_site(path=path)
        found = page.evaluate("[...document.querySelectorAll('.specs .spec')].map(a => a.id)")
        assert len(found) == 3, path
        ids += found
    assert ids == SPECIMEN_IDS


SPECIMEN_WHY_IDS = ("specimen-reflexive", "specimen-copula", "specimen-register")


def test_specimen_why_paragraphs_are_not_empty_in_either_language(open_site):
    """The RU rewrites are a first pass (Standing Order 9) but must still be
    real, non-empty prose, not a blank left behind by the edit."""
    for lang in ("en", "ru"):
        page, _ = open_site(lang=lang, path="english/")
        for specimen_id in SPECIMEN_WHY_IDS:
            page.evaluate("id => { document.getElementById(id).open = true; }", specimen_id)
            text = page.locator(f"#{specimen_id} .spec__why:visible").inner_text().strip()
            assert text, f"{specimen_id}/{lang}: .spec__why is empty"


# test_specimen_permalink_updates_the_url_and_moves_focus clicked a label
# link that no page has since 2026-12-21; the cold load of a permalink is
# tests/test_motion.py's.


def test_no_straight_apostrophes_in_visible_english_copy(open_site):
    """J1 (Jury Pass II): prose apostrophes are typographic ('), not straight
    ('). innerText mirrors what a reader sees — display:none RU text and any
    JS/attribute-only strings (hrefs, data-prefill-*) never enter it, so this
    can't be tripped by the things J1 was told not to touch."""
    for path in ("index.html",) + PAGES:
        page, _ = open_site(lang="en", path=path)
        assert "'" not in visible_text(page), path

    # The #collage view is a separate visible state, not reachable from the
    # main-page innerText above — check it too.
    page, _ = open_site(lang="en", hash="#collage")
    assert "'" not in visible_text(page)


def test_head_names_all_three_disciplines_english_first(open_site):
    """2026-09-23: Igor wants to be findable for chess and climbing coaching
    too, not just English. Title and description in both languages name all
    three, English first (Weighted positioning)."""
    for lang, words in (("en", ["english", "chess", "climbing"]),
                        ("ru", ["английск", "шахмат", "скалолаз"])):
        page, _ = open_site(query=f"?lang={lang}")
        for text in (page.title().lower(),
                     page.locator('meta[name="description"]').get_attribute("content").lower()):
            positions = [text.find(w) for w in words]
            assert all(p >= 0 for p in positions), (lang, text)
            assert positions == sorted(positions), (lang, text)


# --- SITE-PLAN F4 (2026-11-20): under each English mistake, faintly, the
# Russian sentence it grows from. English page, English only; always on
# screen with the mistake. Typography only, no digits (the #specimen rule above). ---

def test_each_english_mistake_carries_its_russian_source(open_site):
    page, _ = open_site(path="english/")
    srcs = page.locator("#specimen .line-spec__src")
    assert srcs.count() == 3
    for i in range(3):
        el = srcs.nth(i)
        assert el.get_attribute("lang") == "ru" and el.get_attribute("data-l") == "en"
        assert re.search("[а-я]", el.text_content()) and not re.search(r"\d", el.text_content())
        assert el.get_attribute("hidden") is None
    assert page.locator("#specimen-copula .line-spec__src").is_visible()
    assert "согласен" in page.locator("#specimen-copula .line-spec__src").inner_text()
    colour = page.locator("#specimen-copula .line-spec__src").evaluate("el => getComputedStyle(el).color")
    fg2 = page.evaluate("getComputedStyle(document.querySelector('.stand')).color")
    assert colour == fg2, "--fg2, no new ink"


def test_russian_sources_are_not_shown_on_the_russian_page(open_site):
    page, _ = open_site(path="english/", lang="ru")
    assert not page.locator("#specimen-copula .line-spec__src").is_visible()


def test_russian_sources_show_without_js(open_site):
    page, _ = open_site(path="english/", java_script_enabled=False)
    assert page.locator("#specimen-copula .line-spec__src").is_visible()


@pytest.mark.parametrize("path", ["", "climbing/"])
def test_the_two_climbing_grades_stay_two_grades_in_the_head(open_site, path):
    """7c is an indoor redpoint and 7C a Kilter boulder: the descriptions
    search and link previews show must say which is which, never "7c climber"
    or "7c / 7C climber" (2026-12-15)."""
    page, _ = open_site(path=path)
    for text in page.evaluate("""() => [...document.querySelectorAll(
            'meta[name="description"], meta[property="og:description"], meta[name="twitter:description"]')]
            .flatMap(m => [m.content, m.getAttribute('data-head-ru') || ''])"""):
        assert "7c climber" not in text and "7c / 7C" not in text and "7c, 7C)" not in text, text
        if "7c" in text:
            assert "7c redpoint" in text or "7c редпоинт" in text, text


@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_404_leads_somewhere(open_site, lang):
    """Made of the site's own parts (2026-12-15): the mark, the three doors
    and the offer, in the reader's language, every path root-absolute because
    it is served at whatever address was wrong."""
    page, errors = open_site(path="404.html", lang=lang)
    assert page.locator('meta[name="robots"]').get_attribute("content") == "noindex"
    assert page.locator("h1:visible").count() == 1
    assert ("isn’t here" if lang == "en" else "страницы нет") in page.locator("h1").inner_text()
    assert page.locator(".view__doors a").evaluate_all("els => els.map(e => e.getAttribute('href'))") == [
        "/english/", "/chess/", "/climbing/"]
    assert page.locator(".page-cta").get_attribute("href").startswith("https://t.me/vitnyr?text=")
    assert page.evaluate("getComputedStyle(document.querySelector('h1')).fontFamily").startswith("Lora")
    urls = page.evaluate("""() => [...document.querySelectorAll('[href], [src]')]
        .map(e => e.getAttribute('href') || e.getAttribute('src'))""")
    assert all(u.startswith("/") or u.startswith("https://") for u in urls), urls
    page.locator(".langswitch").click()
    assert page.locator("html").get_attribute("data-lang") == ("ru" if lang == "en" else "en")


def test_the_404_loads_the_same_css_as_home(open_site):
    """Its cache key is bumped with the others'."""
    get = "document.querySelector('link[rel=stylesheet]').getAttribute('href').split('?')[1]"
    home, _ = open_site()
    lost, _ = open_site(path="404.html")
    assert home.evaluate(get) == lost.evaluate(get)


@pytest.mark.parametrize("lang,interview", [("en", "interview"), ("ru", "собеседовани")])
def test_english_page_offers_interview_and_exam_prep_in_its_own_words(open_site, lang, interview):
    # Igor, 2026-12-22: only two reviews said it. The §03 intro and the contact
    # text say it without a click; two links of the chain say how it's done.
    page, _ = open_site(path="english/", lang=lang)
    for section in ("#who", "#contact"):
        lede = page.locator(f"{section} .sec__lede").inner_text()
        assert interview in lede and "IELTS" in lede and "TOEFL" in lede, section
    said = page.locator("#who .rows > li").evaluate_all(f"els => els.map(e => e.getAttribute('data-prefill-{lang}'))")
    assert any(interview in s for s in said) and any("IELTS" in s for s in said)


@pytest.mark.parametrize("lang,school", [("en", "school students"), ("ru", "школьник")])
def test_english_page_says_it_takes_school_students(open_site, lang, school):
    # Igor, 2026-12-24: school English too, but not the school exams. Said
    # without a click in the §03 intro, and in the search description; every
    # link has a child's twin.
    page, _ = open_site(path="english/", lang=lang)
    lede = page.locator(f"#who .sec__lede p[data-l={lang}]").inner_text()
    assert school in lede
    description = page.locator('meta[name="description"]').get_attribute("content")
    assert school in description
    assert "ЕГЭ" not in page.content() and "ОГЭ" not in page.content()
    assert page.locator("#who .rows > li:not(.rows__kid):not(:has(.row__kid))").count() == 0

"""/english/it/ (2027-01-01): English for people in IT. It says nothing new
about Igor's work: its mistakes, its promises and its reviews all stand
somewhere else on the site already, and have to keep matching it."""

import html
import re
from urllib.parse import unquote

import pytest

from conftest import REPO_ROOT, horizontal_overflow

PATH = "english/it/"


def source(path):
    return (REPO_ROOT / path).read_text(encoding="utf-8")


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).replace("’", "'").strip()


def test_each_mistake_leads_to_the_note_it_came_from():
    page = source(PATH + "index.html")
    specs = re.findall(r'<details class="spec.*?</details>', page, re.S)
    assert len(specs) == 3
    for spec in specs:
        slug = re.search(r'href="(/notes/[^"]+/)"', spec)[1]
        note = plain(source(slug.strip("/") + "/index.html"))
        fix = plain(re.search(r'<ins class="mark--target">(.*?)</ins>', spec)[1])
        slip = plain(re.search(r'<del class="mark--specimen">(.*?)</del>', spec)[1])
        for word in (fix.replace("job with ", ""), slip.split()[0]):
            assert word in note, (slug, word)


def test_what_we_practise_is_what_the_level_test_says():
    test = re.search(r"const GOALLINE = \{.*?\n\};", source("english/test/test.js"), re.S)[0].replace("\\'", "'")
    said = plain(re.search(r'<dl class="terms reveal">.*?</dl>', source(PATH + "index.html"), re.S)[0])
    for line in ("Mock interviews in English. We go through every answer.", "Пробные собеседования на английском. Разбираем каждый ответ.",
                 "Slack messages, PRs and emails that people get the first time.", "Сообщения в Slack, описания PR и письма, понятные с первого раза."):
        assert line in test and line in said, line
    for part in ("getting a word in, asking what someone meant and disagreeing", "вклиниться в разговор, переспросить и возразить"):
        assert part in test and part in said, part


def test_the_reviews_are_the_english_pages_word_for_word():
    english = source("english/index.html")
    quotes = re.findall(r'<p data-l="(?:en|ru)"[^>]*>.*?</p>',
                        "".join(re.findall(r'<blockquote class="voice__q".*?</blockquote>', source(PATH + "index.html"), re.S)))
    assert len(quotes) == 6
    for q in quotes:
        assert q in english, plain(q)


def test_the_english_page_leads_to_it(open_site):
    page, _ = open_site(path="english/", reduced_motion=True)
    page.locator('#who .sec__lede a[href^="/english/it/"]:visible').click()
    page.wait_for_url("**/english/it/*")
    assert page.locator("h1").inner_text().split() == "You know the answer. In Russian.".split()


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("width", [320, 375, 768, 1280, 1920])
def test_it_fits_and_stays_quiet(open_site, console_guard, lang, theme, width):
    page, _ = open_site(path=PATH, lang=lang, theme=theme, viewport={"width": width, "height": 800}, has_touch=width < 900)
    console_guard.watch(page)
    assert not horizontal_overflow(page)
    # the three reviews stand still, and nothing about children came along
    assert page.locator(".voices__band.is-marquee").count() == 0
    assert page.locator("#voices .voice:visible").count() == 3
    assert page.locator("[data-for='child']").count() == 0
    console_guard.assert_clean()


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [375, 1280])
def test_its_button_comes_no_later_than_the_english_pages(open_site, lang, width):
    ends = []
    for path in ("english/", PATH):
        page, _ = open_site(path=path, lang=lang, reduced_motion=True, viewport={"width": width, "height": 800}, has_touch=width < 900)
        page.evaluate("document.fonts.ready")
        b = page.locator("#hero .page-cta--msg").bounding_box()
        ends.append(b["y"] + b["height"])
    assert ends[1] <= ends[0] + 1, ends


@pytest.mark.parametrize("lang,says", [("en", "English for IT"), ("ru", "английский для IT")])
def test_every_offer_names_the_subject(open_site, lang, says):
    page, _ = open_site(path=PATH, lang=lang)
    for sel in (".page-cta--msg", ".contact__cta", ".dock__msg", ".foot__move"):
        assert says in unquote(page.locator(sel).get_attribute("href")), sel


def test_a_translated_review_shows_its_original(open_site):
    page, _ = open_site(path=PATH, lang="ru", reduced_motion=True)
    card = page.locator("#voices .voice").first
    card.locator(".voice__flip").click()
    assert card.locator('[data-original="en"]').is_visible()

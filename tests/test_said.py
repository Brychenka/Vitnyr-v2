"""The review under the English page's opening, and the Google figure under its
button
(2026-12-30). The figure stands in two places and ages, so both have to say
the same, in both languages, and lead to the listing itself."""

import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow

ENGLISH = (REPO_ROOT / "english/index.html").read_text()
HOME = (REPO_ROOT / "index.html").read_text()
LISTING = "https://www.google.com/maps?cid=15686760680669779872"


def test_the_google_figure_is_the_same_everywhere():
    strip = re.search(r'data-en="(5\.0|[1-4]\.\d)" data-ru="([\d,]+)".*?data-en="(\d+) reviews on Google" data-ru="(\d+) ', ENGLISH).groups()
    foot = re.search(r'data-en="([\d.]+) on Google · (\d+) reviews" data-ru="([\d,]+) в Google · (\d+) ', HOME).groups()
    assert strip[1] == strip[0].replace(".", ",") and strip[2] == strip[3]
    assert (foot[0], foot[2], foot[1], foot[3]) == strip


@pytest.mark.parametrize("path", ["chess/index.html", "climbing/index.html"])
def test_the_google_figure_stays_off_chess_and_climbing(path):
    """Nobody has checked that those reviews are about chess or climbing."""
    assert LISTING not in (REPO_ROOT / path).read_text()


@pytest.mark.parametrize("path,where", [("english/", ".page-hero__sum a"), ("", ".voices__links a:last-child")])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_google_link_opens_the_listing_in_the_readers_language(open_site, path, where, lang):
    page, _ = open_site(path=path, lang=lang)
    assert page.locator(where).get_attribute("href") == f"{LISTING}&hl={lang}"


def _words(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def _reviews(html):
    """{who: [the quote in English, in Russian]} for every review in this markup."""
    return {_words(who): [_words(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", quote, re.S)]
            for quote, who in re.findall(r'<blockquote class="voice__q".*?>\n(.*?)</blockquote>.*?class="voice__name"[^>]*>(.*?)</span>', html, re.S)}


def test_the_early_review_stands_once_on_the_page():
    """2027-01-01, Igor: a page that repeats a review reads as padded. The one
    under the opening isn't in the row, and nothing was lost or reworded: with
    it the page has the nine reviews home has, word for word."""
    early, row = ENGLISH[ENGLISH.index('id="said"'):ENGLISH.index('id="specimen"')], ENGLISH[ENGLISH.index('id="voices"'):]
    early, row, home = _reviews(early), _reviews(row), _reviews(HOME)
    assert list(early) == ["Shokhrukh Yokubov"]
    assert len(row) == 8 and not set(early) & set(row)
    assert early | row == home


@pytest.mark.parametrize("width", [320, 375, 768, 900, 1100, 1280, 1920])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_google_figure_is_one_line_under_the_button(open_site, lang, width):
    """Under the button at every width, clear of its tail, with the level test
    beside the button where both fit and after the figure where they don't.
    In Russian "или по почте" comes first (2027-01-02): beside the figure, which
    keeps its height on the page, or above it on a phone."""
    page, _ = open_site(path="english/", lang=lang, viewport={"width": width, "height": 800}, has_touch=width < 800, reduced_motion=True)
    # in one go, with the fonts in: measured one by one on a busy machine, the
    # page settled between two of them
    page.evaluate("document.fonts.ready.then(() => true)")
    button, figure, test, mail = page.evaluate("""s => s.map(q => { const b = document.querySelector(q).getBoundingClientRect();
        return {x: b.x, y: b.y, width: b.width, height: b.height}; })""",
        [".page-cta--msg", ".page-hero__sum a", ".page-hero__actions > .more-link", ".page-hero__mail a"])
    first = mail if lang == "ru" else figure
    assert first["x"] == pytest.approx(button["x"], abs=1) and figure["x"] + figure["width"] <= width
    if lang == "ru" and width < 480:
        assert figure["x"] == pytest.approx(button["x"], abs=1)
        assert 20 <= mail["y"] - (button["y"] + button["height"]) <= 34 and 20 <= figure["y"] - (mail["y"] + mail["height"]) <= 34
    else:
        assert 20 <= figure["y"] - (button["y"] + button["height"]) <= 34
        assert lang == "en" or figure["x"] >= mail["x"] + mail["width"] + 20
    assert figure["height"] < 44      # one line: two would be 60 and up
    beside = test["x"] >= button["x"] + button["width"] and test["y"] + test["height"] <= button["y"] + button["height"]
    assert beside or test["y"] >= figure["y"] + figure["height"] + 14
    assert beside or lang == "ru" or width < 1100


def test_the_early_review_turns_to_its_original_on_its_own(open_site):
    page, _ = open_site(path="english/", lang="ru")
    card = page.locator(".said__quote")
    flip = card.locator(".voice__flip")
    russian, english = card.locator('.voice__q p[data-l="ru"]'), card.locator('.voice__q p[data-original="en"]')
    flip.scroll_into_view_if_needed()
    assert russian.is_visible() and not english.is_visible()
    flip.click()
    assert english.is_visible() and not russian.is_visible()
    assert flip.get_attribute("aria-label").startswith("Оригинал.")
    assert page.locator(".voices__band .is-original").count() == 0
    flip.click()
    assert russian.is_visible() and not english.is_visible()


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 768, 1001, 1280])
def test_the_reviews_foot_holds_two_links_on_whole_lines(open_site, width, lang):
    """Side by side with the controls on a phone, each link fell into four lines."""
    page, _ = open_site(lang=lang, viewport={"width": width, "height": 800})
    page.locator(".voices__foot").scroll_into_view_if_needed()
    boxes = page.locator(".voices__foot").locator("a, button").evaluate_all(
        "els => els.filter(e => e.offsetWidth).map(e => { const r = e.getBoundingClientRect(); return [r.left, r.right, r.height]; })")
    assert len(boxes) == 5
    assert all(l >= 0 and r <= width + 1 and h <= 46 for l, r, h in boxes), boxes
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("viewport", [NARROW, WIDE])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_early_review_follows_the_opening(open_site, viewport, lang):
    page, _ = open_site(path="english/", lang=lang, viewport=viewport)
    top = page.evaluate("document.querySelector('#said').getBoundingClientRect().top + scrollY")
    assert top == pytest.approx(page.evaluate("document.querySelector('#hero').getBoundingClientRect().bottom + scrollY"), abs=1)
    assert top < 2.1 * viewport["height"]
    assert not horizontal_overflow(page)


@pytest.mark.parametrize("lang,who", [("en", "kids & adults"), ("ru", "детям и взрослым")])
def test_chess_says_who_it_is_for_on_the_lines_it_had(open_site, lang, who):
    page, _ = open_site(path="chess/", lang=lang, viewport=NARROW)
    brow = page.locator(".hero .eyebrow")
    assert who in brow.inner_text().lower()
    assert brow.bounding_box()["height"] < 60      # two lines, as before

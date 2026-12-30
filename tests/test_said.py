"""The review under the English page's opening, and the Google figure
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


@pytest.mark.parametrize("path,where", [("english/", ".said__sum a"), ("", ".voices__links a:last-child")])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_google_link_opens_the_listing_in_the_readers_language(open_site, path, where, lang):
    page, _ = open_site(path=path, lang=lang)
    assert page.locator(where).get_attribute("href") == f"{LISTING}&hl={lang}"


def _words(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


@pytest.mark.parametrize("which", [r'data-l="en" data-original="en" lang="en"', 'data-l="ru"'])
def test_the_early_review_is_cut_from_the_one_in_the_row(which):
    """Real words only: what stands under the opening opens the full review."""
    strip, row = ENGLISH[ENGLISH.index('id="said"'):ENGLISH.index('id="specimen"')], ENGLISH[ENGLISH.index('id="voices"'):]
    early = _words(re.search(rf"<p {which}>(.*?)</p>", strip, re.S)[1])
    assert early.endswith("…")
    full = [_words(m) for m in re.findall(rf"<p {which}>(.*?)</p>", row, re.S)]
    assert any(f.startswith(early[:-1]) for f in full), early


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

"""The climber's review under the climbing page's opening (2026-12-30): the same
words as in the row further down, whole, in both languages."""

import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow

CLIMBING = (REPO_ROOT / "climbing/index.html").read_text(encoding="utf-8")


def _words(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html).replace("&nbsp;", " ")).strip()


@pytest.mark.parametrize("which", [r'data-l="en" data-original="en" lang="en"', 'data-l="ru"'])
def test_the_early_review_is_one_of_the_row_s_whole(which):
    """Igor shows the climbers' reviews whole, so this one isn't cut either."""
    early = CLIMBING[CLIMBING.index('id="said"'):CLIMBING.index('id="specimen"')]
    row = CLIMBING[CLIMBING.index('id="voices"'):]
    text = re.search(rf"<blockquote.*?<p {which}>(.*?)</p>", early, re.S)[1]
    cards = re.findall(r'<li class="voice">.*?</li>', row, re.S)
    card = [c for c in cards if _words(text) in _words(c)]
    assert len(card) == 1
    name = re.search(r'<span class="voice__name"[^>]*>', early)[0]
    assert name in card[0]


def test_the_early_review_turns_to_its_original_on_its_own(open_site):
    page, _ = open_site(path="climbing/", lang="ru")
    card = page.locator(".said__quote")
    flip = card.locator(".voice__flip")
    russian, english = card.locator('.voice__q p[data-l="ru"]'), card.locator('.voice__q p[data-original="en"]')
    flip.scroll_into_view_if_needed()
    assert russian.is_visible() and not english.is_visible()
    flip.click()
    assert english.is_visible() and not russian.is_visible()
    assert page.locator(".voices__band .is-original").count() == 0
    flip.click()
    assert russian.is_visible() and not english.is_visible()


@pytest.mark.parametrize("viewport", [{"width": 320, "height": 640}, NARROW, WIDE])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_the_early_review_follows_the_opening(open_site, viewport, lang):
    page, _ = open_site(path="climbing/", lang=lang, viewport=viewport)
    top = page.evaluate("document.querySelector('#said').getBoundingClientRect().top + scrollY")
    assert top == pytest.approx(page.evaluate("document.querySelector('#hero').getBoundingClientRect().bottom + scrollY"), abs=1)
    assert not horizontal_overflow(page)

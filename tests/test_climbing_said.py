"""The climber's review under the climbing page's opening (2027-01-02): whole, in
both languages, and not in the row further down as well."""

import re

import pytest

from conftest import NARROW, REPO_ROOT, WIDE, horizontal_overflow

CLIMBING = (REPO_ROOT / "climbing/index.html").read_text(encoding="utf-8")


def test_the_early_review_stands_once_on_the_page():
    """Igor, 2027-01-01: a page that repeats a review reads as padded. Vlad's is
    under the opening in both languages, and the other six are in the row."""
    early = CLIMBING[CLIMBING.index('id="said"'):CLIMBING.index('id="specimen"')]
    row = CLIMBING[CLIMBING.index('id="voices"'):]
    names = [re.findall(r'class="voice__name" data-en="(.*?)"', part) for part in (early, row)]
    assert names[0] == ["Vlad T."]
    assert len(names[1]) == 6 and not set(names[0]) & set(names[1])
    for words in ("Eight months later", "Прошло восемь месяцев", "elbows", "локтей"):
        assert words in early and words not in row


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

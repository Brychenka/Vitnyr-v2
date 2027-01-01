"""The four steps under a discipline page's method cards, and the first card
that leads to them: the coach catches the mistake, the student fixes it."""
import pathlib
import re

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["english/", "chess/", "climbing/"]


@pytest.mark.parametrize("path", PAGES)
def test_four_steps_go_from_the_mistake_to_the_target(open_site, path):
    page, _ = open_site(viewport={"width": 1280, "height": 800}, path=path)
    steps = page.locator("#method .steps__row > li")
    assert steps.count() == 4
    ink = [steps.nth(i).evaluate("el => getComputedStyle(el).borderTopColor") for i in range(4)]
    assert ink[0] == ink[1] and ink[2] == ink[3] and ink[0] != ink[2], ink
    assert len({round(steps.nth(i).bounding_box()["y"]) for i in range(4)}) == 1


@pytest.mark.parametrize("path", PAGES)
def test_the_steps_stand_two_by_two_on_a_phone(open_site, path):
    page, _ = open_site(viewport={"width": 320, "height": 700}, path=path)
    steps = page.locator("#method .steps__row > li")
    tops = [round(steps.nth(i).bounding_box()["y"]) for i in range(4)]
    assert tops[0] == tops[1] < tops[2] == tops[3], tops
    assert page.evaluate("document.documentElement.scrollWidth") <= 320


def test_the_first_cards_line_is_the_same_on_every_page():
    """Home shows the line that opens the card on every discipline page."""
    def lines(path):
        html = (ROOT / path / "index.html").read_text()
        return re.findall(r'<p class="mech__(?:core|line)" data-l="(?:en|ru)">(.*?)</p>', html)[:2]
    home = lines("")
    assert len(home) == 2 and home[0].startswith("I catch the mistake")
    for path in PAGES:
        assert lines(path) == home, path

"""The clip over the English page's photo (2027-01-01): the reader starts it,
nothing is fetched before that, and the photo is there again afterwards.
Playwright's Chromium has no H.264, so what plays is checked by what the page
asked for, not by watching it."""

import re

import pytest

from conftest import REPO_ROOT, horizontal_overflow

PLAY = "window.__plays = 0; HTMLMediaElement.prototype.play = function () { window.__plays++; return Promise.resolve(); }; 0"


def _open(open_site, **kw):
    page, _ = open_site(path="english/", reduced_motion=True, **kw)
    page.evaluate(PLAY)
    return page


def test_nothing_is_fetched_before_it_is_asked_for(open_site):
    page = _open(open_site)
    page.wait_for_load_state("networkidle")
    assert page.locator("video").count() == 0
    assert not page.evaluate("performance.getEntriesByType('resource').filter(r => r.name.includes('/assets/video/')).length")


@pytest.mark.parametrize("lang,label", [("en", "Play the video: Meet me · 40 sec"), ("ru", "Включить видео: Познакомимся · 40 сек")])
def test_a_press_plays_it_in_the_photos_place_with_the_languages_captions(open_site, lang, label):
    page = _open(open_site, lang=lang)
    photo = page.locator(".page-hero__photo .collage__slot").bounding_box()
    page.locator(".meet").click()
    video = page.locator(".meet__video")
    assert video.get_attribute("aria-label") == label
    assert page.evaluate("window.__plays") == 1
    assert video.evaluate("v => v.controls && v.playsInline && !v.muted && !v.loop")
    assert video.evaluate("v => [...v.querySelectorAll('track')].filter(t => t.default).map(t => t.srclang)") == [lang]
    box = video.bounding_box()
    assert all(abs(box[k] - photo[k]) <= 1 for k in box), (box, photo)
    assert not page.locator(".meet").is_visible()
    # the end: the photo and its button are back, and the keyboard is on it
    video.evaluate("v => v.dispatchEvent(new Event('ended'))")
    assert page.locator("video").count() == 0 and page.locator(".meet").is_visible()
    assert page.evaluate("document.activeElement.className") == "meet"


def test_the_language_switch_puts_the_photo_back(open_site):
    page = _open(open_site)
    page.locator(".meet").click()
    page.locator(".masthead .langswitch").click()
    assert page.locator("video").count() == 0 and page.locator(".meet").is_visible()


def test_without_a_script_it_is_a_link_to_the_file(browser, site_url):
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    page.goto(site_url + "/english/")
    href = page.locator(".meet").get_attribute("href")
    context.close()
    for name in (href, href.replace(".mp4", ".en.vtt"), href.replace(".mp4", ".ru.vtt")):
        assert (REPO_ROOT / name.lstrip("/")).is_file(), name
    # Cloudflare Pages refuses a file over 25 MB; a phone on mobile data, far less
    assert (REPO_ROOT / href.lstrip("/")).stat().st_size < 12_000_000


@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("theme", ["light", "dark"])
@pytest.mark.parametrize("width", [320, 390, 768, 1280])
def test_the_plate_fits_in_the_photos_corner(open_site, lang, theme, width):
    page = _open(open_site, lang=lang, theme=theme, viewport={"width": width, "height": 800}, has_touch=width < 900)
    photo, plate = page.locator(".page-hero__photo .collage__slot").bounding_box(), page.locator(".meet__plate").bounding_box()
    assert plate["height"] >= 44 and plate["width"] <= photo["width"]
    assert abs(plate["x"] - photo["x"]) <= 1 and abs(plate["y"] + plate["height"] - photo["y"] - photo["height"]) <= 1
    # one line, whatever the language
    assert plate["height"] <= 49
    assert not horizontal_overflow(page)


def test_a_stand_in_says_it_is_one():
    page = (REPO_ROOT / "english" / "index.html").read_text(encoding="utf-8")
    src = re.search(r'class="meet" href="([^"]+)"', page)[1]
    assert ("placeholder" in src) == ("PLACEHOLDER: the clip" in page)

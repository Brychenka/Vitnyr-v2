"""
The line after a tap on a Telegram link (2027-01-01, initSent in main.js): when
Igor replies, and two ways round for a reader whose Telegram didn't open.
"""

import pytest

from conftest import horizontal_overflow, there_and_back

REPLY = {"en": "I usually reply within a day", "ru": "Обычно отвечаю в течение дня"}
RETURN = "document.dispatchEvent(new Event('visibilitychange'))"


@pytest.mark.parametrize("path", ["index.html", "english/", "chess/", "climbing/", "notes/hear/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_coming_back_from_telegram(open_site, console_guard, path, lang):
    page, _ = open_site(path=path, lang=lang, reduced_motion=True)
    console_guard.watch(page)
    box, link = page.locator(".sent"), page.locator("#contact .contact__cta")
    page.evaluate(RETURN)
    assert box.inner_text() == ""                  # nobody tapped, so nothing is said
    there_and_back(page, link)
    # the promise the contact section makes, word for word
    assert REPLY[lang] in box.inner_text() and REPLY[lang] in page.locator("#contact").inner_text()
    app, mail = [a.get_attribute("href") for a in box.locator("a").all()]
    assert app == "tg://resolve?domain=vitnyr&text=" + link.get_attribute("href").split("?text=")[1]
    assert mail == page.locator(".contact__mail a").get_attribute("href")
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    assert REPLY["ru" if lang == "en" else "en"] in box.inner_text()
    box.locator("button").click()
    page.evaluate(RETURN)
    assert box.inner_text() == "" and link.evaluate("e => e === document.activeElement")
    console_guard.assert_clean()


def test_back_to_a_page_that_loads_afresh(open_site):
    """A browser inside an app may open the link in the same tab. Back then
    loads the page again, and the tap has to outlive that, once."""
    page, context = open_site(path="english/", reduced_motion=True)
    context.route("https://t.me/**", lambda route: route.fulfill(status=200, content_type="text/html", body="<p>t.me</p>"))
    link = page.locator("#contact .contact__cta")
    link.evaluate("a => a.removeAttribute('target')")
    link.click()
    page.wait_for_url("https://t.me/**")
    page.go_back()
    page.locator(".sent.is-on").wait_for()
    assert page.locator(".sent a").first.get_attribute("href").startswith("tg://resolve?domain=vitnyr&text=Hi")
    page.locator(".sent button").click()           # nothing to give the focus back to, and no error
    page.reload()
    page.wait_for_timeout(300)
    assert page.locator(".sent").inner_text() == ""


@pytest.mark.parametrize("width", [320, 360, 390])
@pytest.mark.parametrize("lang", ["en", "ru"])
def test_on_a_phone_it_is_two_lines_a_finger_can_use(open_site, width, lang):
    page, _ = open_site(path="english/", lang=lang, reduced_motion=True, viewport={"width": width, "height": 640}, has_touch=True)
    there_and_back(page, page.locator("#contact .contact__cta"))
    lines, inside, reach = page.evaluate("""() => {
        const box = document.querySelector('.sent'), p = box.querySelector('p'), b = box.getBoundingClientRect();
        const finger = e => { const r = e.getClientRects()[0], x = r.left + r.width / 2, mid = r.top + r.height / 2;
            const hit = y => { const t = document.elementFromPoint(x, y); return !!t && e.contains(t); };
            let up = 0, down = 0; while (up < 60 && hit(mid - up - 1)) up++; while (down < 60 && hit(mid + down + 1)) down++;
            return up + down + 1; };
        return [Math.round(p.getBoundingClientRect().height / parseFloat(getComputedStyle(p).lineHeight)),
                b.left >= 0 && b.right <= innerWidth && b.bottom <= innerHeight + .5,
                Math.min(...[...box.querySelectorAll('a, button')].map(finger))]; }""")
    assert inside and not horizontal_overflow(page)
    assert reach >= 43, reach
    assert lines == 2 or (lang, width) == ("ru", 320), lines


def test_on_a_laptop_it_takes_the_level_cards_corner(open_site):
    page, _ = open_site(path="english/", reduced_motion=True)
    card = page.locator(".test-card")
    card.wait_for()
    there_and_back(page, page.locator("#hero .page-cta"))
    assert page.locator(".sent.is-on").is_visible() and not card.is_visible()
    page.locator(".sent button").click()
    assert card.is_visible()

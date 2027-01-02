"""§03 as a chain on all three discipline pages (English 2026-12-21, chess and climbing 2026-12-22): the who-rows stood in one place under a
drawn ring of links, one at the front at a time. The rows, their ticks and the
Telegram message are initWhoRows()'s, tested in test_layout.py through the chain."""

from urllib.parse import unquote

import pytest

from conftest import NARROW, WIDE, horizontal_overflow

FRONT = ".chain .rows > li.is-front"


def _open(open_site, path="english/", **kw):
    page, guard = open_site(path=path, **kw)
    page.locator(".chain").scroll_into_view_if_needed()
    return page, guard


def _message(page):
    return page.evaluate("decodeURIComponent(document.querySelector('.contact__cta').href.split('?text=')[1])")


def _amber(page):
    """How many pixels of the ring are the specimen ink."""
    return page.evaluate("""() => { const c = document.querySelector('.chain__ring canvas');
        const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let k = 0;
        for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 120 && d[i] - d[i + 2] > 70) k++;
        return k; }""")


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
@pytest.mark.parametrize("lang", ["en", "ru"])
@pytest.mark.parametrize("width", [320, 375, 900, 1280])
def test_one_row_shows_and_everything_fits(open_site, path, lang, width):
    page, _ = _open(open_site, path, lang=lang, viewport={"width": width, "height": 900}, reduced_motion=True)
    n = page.locator(".chain__dots button").count()
    tops = set()
    for i in range(n):
        page.locator(".chain__dots button").nth(i).click()
        page.wait_for_function("""i => { const on = [...document.querySelectorAll('.chain .rows > li:not(.rows__kid)')]
            .map((li, k) => getComputedStyle(li).visibility === 'visible' ? k : -1).filter(k => k >= 0);
            return on.length === 1 && on[0] === i; }""", arg=i, timeout=2000)   # the old one has faded out
        front = page.locator(FRONT)
        assert front.locator("h3:visible").count() == 1 and front.locator("p:visible").count() == 1
        box = front.locator(".row__pick").bounding_box()
        text = front.locator("p:visible").bounding_box()
        assert box["height"] >= 44 and text["y"] + text["height"] <= box["y"]
        tops.add(round(box["y"] + page.evaluate("scrollY")))
    assert len(tops) == 1, "the tick button stays put while the text changes"
    out = page.evaluate("""() => [...document.querySelectorAll('.chain button')].filter(b => {
        const r = b.getBoundingClientRect(); return r.width && (r.left < 0 || r.right > innerWidth); }).length""")
    assert out == 0


def test_a_tick_breaks_its_link_and_joins_the_message(open_site):
    page, _ = _open(open_site, viewport=WIDE, reduced_motion=True)
    assert _amber(page) == 0
    for i in (5, 2):
        page.locator(".chain__dots button").nth(i).click()
        page.locator(FRONT + " .row__pick").click()
    page.wait_for_timeout(200)
    assert _amber(page) > 200
    said = [page.locator(".chain .rows > li:not(.rows__kid)").nth(i).get_attribute("data-prefill-en") for i in (2, 5)]
    assert _message(page).endswith(" — " + " ".join(said))
    assert page.locator(".chain__dots .is-picked").count() == 2
    page.locator(FRONT + " .row__pick").click()
    assert _message(page).endswith(" — " + said[1])


def test_the_arrows_go_round_both_ways(open_site):
    page, _ = _open(open_site, viewport=WIDE, reduced_motion=True)
    n = page.locator(".chain__dots button").count()
    at = lambda: page.evaluate("[...document.querySelectorAll('.chain__dots button')].findIndex(b => b.getAttribute('aria-current'))")
    page.locator(".chain__nav").first.click()
    assert at() == n - 1
    page.locator(".chain__nav").last.click()
    page.locator(".chain__nav").last.focus()
    page.keyboard.press("Enter")
    assert at() == 1


def test_a_short_drag_turns_by_one_and_a_click_on_the_front_link_ticks_it(open_site):
    page, _ = _open(open_site, viewport=WIDE)
    page.locator(".chain__ring").evaluate("e => e.scrollIntoView({block: 'center', behavior: 'instant'})")
    page.wait_for_timeout(1000)
    b = page.locator(".chain__ring").bounding_box()
    x, y = b["x"] + b["width"] / 2, b["y"] + b["height"] * .75
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x - 60, y, steps=5)
    page.mouse.up()
    page.wait_for_timeout(1100)
    assert "is-front" in page.locator(".chain .rows > li:not(.rows__kid)").nth(1).get_attribute("class")
    page.mouse.click(x, y)
    assert page.locator(FRONT + " .row__pick").get_attribute("aria-pressed") == "true"


def test_a_tick_never_shifts_the_page(open_site):
    page, _ = _open(open_site, viewport=NARROW, has_touch=True, reduced_motion=True)
    top = lambda: page.locator("#voices").evaluate("e => e.getBoundingClientRect().top + scrollY")
    before = top()
    page.locator(FRONT + " .row__pick").click()
    page.wait_for_timeout(200)
    assert page.locator("#who .rows__status a").is_visible() and top() == before


def test_the_chain_follows_the_language_switch(open_site):
    page, _ = _open(open_site, viewport=WIDE, reduced_motion=True)
    page.locator(FRONT + " .row__pick").click()
    page.locator(".masthead .langswitch").click()
    page.wait_for_timeout(200)
    front = page.locator(FRONT)
    assert "Это про меня" in front.locator(".row__pick").inner_text()
    assert page.locator(".chain__dots button .vh").first.text_content() == front.locator("> h3").get_attribute("data-ru")
    assert front.get_attribute("data-prefill-ru") in _message(page)


@pytest.mark.parametrize("path", ["english/", "climbing/"])
def test_without_js_the_rows_are_a_plain_list(open_site, path):
    page, _ = open_site(java_script_enabled=False, path=path)
    assert page.locator(".chain").count() == 0
    rows = page.locator("#who .rows > li")
    assert all(rows.nth(i).locator("> h3").is_visible() for i in range(rows.count()))


# --- chess and English: a parent is no weak link. The row "You're looking for a
# coach (a tutor) for your child" becomes a For me / For my child switch above the ring. ---

@pytest.mark.parametrize("path", ["chess/", "english/"])
def test_child_switch_turns_every_link_to_the_child(open_site, path):
    page, _ = _open(open_site, path, viewport=WIDE, reduced_motion=True)
    assert page.locator(".chain .rows__kid").is_hidden()
    assert page.locator(".chain__dots button").count() == 10
    page.locator(".chain__dots button").nth(4).click()
    page.locator(FRONT + " .row__pick").click()
    adult = page.locator(FRONT).get_attribute("data-prefill-en")
    assert _message(page).endswith(" — " + adult)
    page.locator(".chain__for button", has_text="For my child").click()
    assert page.locator(".chain__for button", has_text="For my child").get_attribute("aria-pressed") == "true"
    assert page.locator(".chain__for button", has_text="For me").get_attribute("aria-pressed") == "false"
    front = page.locator(FRONT)
    child = front.get_attribute("data-kid-prefill-en")
    assert front.locator("h3:visible").inner_text() == front.locator(".row__kid h3").inner_text()
    assert "That’s my child" in front.locator(".row__pick").inner_text()
    lead = page.locator(".rows__kid").get_attribute("data-prefill-en")
    assert _message(page).endswith(f" — {lead} {child}"), "the child's clause leads, the tick moves with it"
    page.locator(".chain__for button", has_text="For me").click()
    assert _message(page).endswith(" — " + adult)
    assert front.locator("h3:visible").inner_text() != front.locator(".row__kid h3").inner_text()


def test_a_parent_gets_their_own_smaller_first_step(open_site):
    """2026-12-26: "For my child" still asked a parent for a voice message about
    their work. Now it offers to look at the child's test or homework."""
    page, _ = _open(open_site, "english/", viewport=WIDE, reduced_motion=True)
    step = page.locator(".contact__alt p:visible")
    text = lambda: unquote(step.locator("a").get_attribute("href"))
    assert step.count() == 1 and "about your work" in step.inner_text()
    page.locator(".chain__for button", has_text="For my child").click()
    assert step.count() == 1 and "homework" in step.inner_text() and "voice" not in step.inner_text()
    assert "photo of my child's English work" in text()
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.wait_for_timeout(200)
    assert step.count() == 1 and "домашней работы" in step.inner_text()
    assert "фото работы ребёнка" in text()
    page.locator(".chain__for button").first.click()
    assert step.count() == 1 and "голосовое" in step.inner_text() and "голосовое" in text()


# path: what only the reader's own version says, what only the parent's says (en, ru)
TERMS = {
    "english/": (("which of your mistakes", "on calls"), ("your child’s mistakes", "How old your child is"),
                 ("у ребёнка повторяются", "В каком классе ребёнок")),
    "chess/": (("you lost", "where your games go wrong"), ("your child lost", "How old your child is"),
               ("ребёнок проиграл", "Сколько ребёнку лет")),
}


@pytest.mark.parametrize("path", TERMS)
def test_the_contact_section_speaks_to_a_parent(open_site, path):
    """2027-01-02: after "For my child" the trial and "What to write" still asked
    the parent about their own work, calls and lost games. Each part has a twin
    for the child; one shows at a time, in either language, and back again."""
    page, _ = _open(open_site, path, viewport=NARROW, has_touch=True, reduced_motion=True)
    own, child, child_ru = TERMS[path]
    said = lambda: " ".join(page.locator(".contact__alt p:visible, .terms dd:visible").all_inner_texts()).replace("\u00a0", " ")
    whole = lambda: page.locator(".contact__alt p:visible").count() == 1 and page.locator(".terms dd:visible").count() == 3
    assert whole() and all(w in said() for w in own) and not any(w in said() for w in child)
    page.locator(".chain__for button", has_text="For my child").click()
    assert whole() and all(w in said() for w in child) and not any(w in said() for w in own)
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.wait_for_timeout(200)
    assert whole() and all(w in said() for w in child_ru)
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.locator(".chain__for button").first.click()
    assert whole() and all(w in said() for w in own)


def test_a_parent_sends_the_childs_game(open_site):
    page, _ = _open(open_site, "chess/", viewport=WIDE, reduced_motion=True)
    sent = lambda: unquote(page.locator(".contact__alt a:visible").get_attribute("href"))
    assert "a chess game I lost" in sent()
    page.locator(".chain__for button", has_text="For my child").click()
    assert "a chess game my child lost" in sent()
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.wait_for_timeout(200)
    assert "которую проиграл мой ребёнок" in sent()


@pytest.mark.parametrize("path", ["chess/", "english/"])
def test_child_rows_follow_the_language(open_site, path):
    page, _ = _open(open_site, path, viewport=NARROW, has_touch=True, reduced_motion=True)
    page.locator(".chain__for button", has_text="For my child").click()
    page.locator(FRONT + " .row__pick").click()
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.wait_for_timeout(200)
    front = page.locator(FRONT)
    assert front.locator("h3:visible").inner_text() == front.locator(".row__kid h3").get_attribute("data-ru")
    msg = _message(page)
    assert page.locator(".rows__kid").get_attribute("data-prefill-ru") in msg
    assert front.get_attribute("data-kid-prefill-ru") in msg


@pytest.mark.parametrize("path", ["chess/", "english/"])
def test_without_js_the_parent_row_stays(open_site, path):
    page, _ = open_site(java_script_enabled=False, path=path)
    assert page.locator(".chain").count() == 0
    assert page.locator("#who .rows__kid h3").is_visible()
    assert page.locator("#who .row__kid").first.is_hidden()


@pytest.mark.parametrize("path", ["english/", "chess/", "climbing/"])
def test_the_phone_bar_counts_what_is_ticked(open_site, path):
    """2027-01-01: the bar follows the reader down the page with the message
    button, and nothing on it said the ticks were in that message."""
    page, _ = _open(open_site, path, viewport=NARROW, has_touch=True, reduced_motion=True)
    page.locator(".dock.is-on").wait_for()
    said = lambda: page.locator(".dock [data-picked]").evaluate_all("els => els.map(e => e.dataset.picked)")
    height = page.locator(".dock").bounding_box()["height"]
    assert said() == []
    for i in (0, 3):
        page.locator(".chain__dots button").nth(i).click()
        page.locator(FRONT + " .row__pick").click()
    assert said() == ["In your message: 2"]
    page.evaluate("document.querySelector('.masthead .langswitch').click()")
    page.wait_for_timeout(200)
    assert said() == ["В сообщении: 2"]
    assert page.locator(".dock").bounding_box()["height"] == height and not horizontal_overflow(page)
    for i in (0, 3):
        page.locator(".chain__dots button").nth(i).click()
        page.locator(FRONT + " .row__pick").click()
    assert said() == []

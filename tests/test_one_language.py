"""The live site sends one language per page (functions/_middleware.js,
2026-12-19): these run the deploy layout under Cloudflare's own local runner,
because the static server the other tests use never runs the edge function.

Skipped unless wrangler is there: `npm i -g wrangler@4`, or point WRANGLER at
its binary."""

import os
import re
import shutil
import socket
import subprocess
import urllib.request

import pytest

from conftest import NARROW, REPO_ROOT, _wait_for_port

WRANGLER = os.environ.get("WRANGLER") or shutil.which("wrangler")
pytestmark = pytest.mark.skipif(not WRANGLER, reason="wrangler not installed (set WRANGLER)")

PAGES = ["/", "/english/", "/chess/", "/climbing/", "/notes/", "/notes/feel/", "/notes/overgrip/", "/notes/climbing/",
         "/english/test/"]


@pytest.fixture(scope="module")
def edge(tmp_path_factory):
    site = tmp_path_factory.mktemp("edge")
    dist = site / "dist"
    dist.mkdir()
    for f in ("index.html", "style.css", "theme.js", "main.js", "404.html", "_headers"):
        shutil.copy(REPO_ROOT / f, dist / f)
    for d in ("assets", "english", "chess", "climbing", "notes"):
        shutil.copytree(REPO_ROOT / d, dist / d)
    shutil.copytree(REPO_ROOT / "functions", site / "functions")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    proc = subprocess.Popen(
        [WRANGLER, "pages", "dev", "dist", "--port", str(port), "--ip", "127.0.0.1", "--compatibility-date", "2026-01-01"],
        cwd=site, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        env={**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": "1"})
    try:
        _wait_for_port("127.0.0.1", port, 60)
        yield f"http://127.0.0.1:{port}"
    finally:
        proc.terminate()
        proc.wait(timeout=15)


@pytest.fixture
def reader(browser):
    """A reader with a browser language and, optionally, a stored choice."""
    made = []

    def _open(url, locale="en-US", viewport=None, **kw):
        ctx = browser.new_context(locale=locale, viewport=viewport or {"width": 1280, "height": 900}, **kw)
        made.append(ctx)
        page = ctx.new_page()
        page.errors = []
        page.on("pageerror", lambda e: page.errors.append(str(e)))
        page.goto(url, wait_until="load")
        return page

    yield _open
    for c in made:
        c.close()


def fetch(url):
    with urllib.request.urlopen(url) as r:
        # comments aside: the page's notes to its authors name the attributes
        return re.sub(r"<!--.*?-->", "", r.read().decode(), flags=re.S)


@pytest.mark.parametrize("path", PAGES)
def test_each_address_carries_one_language(edge, path):
    en, ru = fetch(edge + path), fetch(edge + path + "?lang=ru")
    assert 'data-only="en"' in en and 'data-only="ru"' in ru
    assert 'data-l="ru"' not in en and 'data-l="en"' in en
    assert 'data-l="en"' not in ru and 'data-l="ru"' in ru
    for m in re.finditer(r'<(\w+)\b[^>]*\bdata-en="[^"]*" data-ru="([^"]*)"[^>]*>([^<]*)</\1>', ru):
        assert m[3].replace("&amp;", "&") == m[2].replace("&amp;", "&")
    links = re.findall(r'<a\b[^>]*\bhref="(/[^"]*)"', ru)
    assert links and all("?lang=ru" in h for h in links), links
    assert not [h for h in re.findall(r'<a\b[^>]*\bhref="(/[^"]*)"', en) if "lang=" in h]


def test_the_switch_opens_the_other_language_and_back_again(edge, reader):
    page = reader(edge + "/english/")
    page.locator(".langswitch").click()
    page.wait_for_url("**/english/?lang=ru")
    assert page.locator(".langswitch").inner_text().strip() == "EN"
    assert page.locator(".hero__title").inner_text().startswith("Вы знаете")
    page.locator(".langswitch").click()
    page.wait_for_url("**/english/?lang=en")
    assert page.locator(".hero__title").inner_text().startswith("You know")
    assert not page.errors


def test_the_switch_keeps_the_readers_place(edge, reader):
    page = reader(edge + "/english/", viewport=NARROW)
    page.evaluate("document.querySelector('#method').scrollIntoView()")
    page.wait_for_timeout(400)
    page.locator(".langswitch").evaluate("el => el.click()")
    page.wait_for_url("**/?lang=ru")
    page.wait_for_timeout(1200)
    box = page.locator("#method").evaluate("el => { const r = el.getBoundingClientRect(); return [r.top, r.bottom]; }")
    assert box[0] < 400 and box[1] > 0, box
    # and what sits above the place isn't left waiting to fade in
    assert page.evaluate("""() => [...document.querySelectorAll('main .reveal')].filter(el =>
        el.offsetParent && el.getBoundingClientRect().bottom <= 0 && !el.classList.contains('is-in')).length""") == 0


def test_a_russian_browser_gets_russian_and_stays_in_it(edge, reader):
    page = reader(edge + "/#origin", locale="ru-RU")
    page.wait_for_url("**/?lang=ru#origin")
    assert page.evaluate("getComputedStyle(document.documentElement).visibility") == "visible"
    page.locator('.masthead a[href^="/chess/"]').click()
    page.wait_for_url("**/chess/?lang=ru")
    assert page.locator("html").get_attribute("data-lang") == "ru"


def test_a_russian_browser_can_choose_english(edge, reader):
    page = reader(edge + "/?lang=ru", locale="ru-RU")
    page.locator(".langswitch").click()
    page.wait_for_url("**/?lang=en")
    page.locator('.masthead a[href^="/english/"]').click()
    page.wait_for_url("**/english/")
    page.wait_for_timeout(300)
    assert page.url.endswith("/english/")      # the stored choice holds: not sent back to Russian
    assert page.locator("html").get_attribute("data-lang") == "en"


def test_photos_stay_open_across_the_switch(edge, reader):
    page = reader(edge + "/#collage")
    page.locator(".masthead .langswitch").click()
    page.wait_for_url("**/?lang=ru#collage")
    page.wait_for_function("document.querySelector('#collage-title').getBoundingClientRect().height > 0")
    assert page.locator("#collage").is_visible()


def test_icon_labels_work_on_a_russian_page(edge, reader):
    """Its links carry ?lang=ru, so style.css matches them by their start."""
    page = reader(edge + "/?lang=ru", reduced_motion="reduce")
    page.locator('.masthead a[href^="/chess/"]').hover()
    page.wait_for_timeout(500)
    assert page.locator('.tools__name[data-for="/chess/"]').evaluate("el => getComputedStyle(el).opacity") == "1"


def test_without_scripts_each_address_still_reads_in_its_language(edge, reader):
    page = reader(edge + "/english/?lang=ru", java_script_enabled=False)
    text = page.locator("main").inner_text()
    assert "Вы знаете английский" in text and "You know English" not in text


def test_the_level_test_keeps_its_answers_across_the_switch(edge, reader):
    page = reader(edge + "/english/test/", reduced_motion="reduce")
    page.locator("#start").click()
    page.wait_for_timeout(450)
    page.locator("[data-role=dev]").click()
    page.locator(".langswitch").click()
    page.wait_for_url("**/english/test/?lang=ru")
    assert page.locator("[data-role=dev]").get_attribute("aria-pressed") == "true"
    assert page.locator("h2").first.inner_text() == "Чем вы занимаетесь?"
    page.evaluate("localStorage.removeItem('vitnyr-test-v2')")
    page.reload()
    assert page.locator("h1").inner_text().startswith("Каждое плато")
    assert page.locator(".tools__hint").get_attribute("href") == "/english/?lang=ru#contact"
    assert not page.errors

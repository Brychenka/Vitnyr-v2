"""The live site sends one language per page (functions/_middleware.js,
2026-12-19): these run the deploy build under Cloudflare's own local runner,
because the static server the other tests use never runs the edge function.

They need wrangler (README.md: `npm install --prefix tests --no-save
wrangler@4.177.0`). Without it they are skipped here and fail on GitHub, so
the one piece of server code can't go untested unnoticed."""

import os
import re
import socket
import subprocess
import urllib.error
import urllib.request

import pytest

from conftest import NARROW, _wait_for_port, tool

WRANGLER = tool("wrangler")
pytestmark = pytest.mark.skipif(not WRANGLER and not os.environ.get("CI"),
                                reason="wrangler not installed (tests/README.md)")

PAGES = ["/", "/english/", "/chess/", "/climbing/", "/notes/", "/notes/feel/", "/notes/overgrip/", "/notes/climbing/",
         "/english/test/"]


@pytest.fixture(scope="module")
def edge(deploy):
    assert WRANGLER, "wrangler is missing: see tests/README.md"
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    proc = subprocess.Popen(
        [WRANGLER, "pages", "dev", "dist", "--port", str(port), "--ip", "127.0.0.1", "--compatibility-date", "2026-01-01",
         "--inspector-port", "0"],     # its fixed default stops two runs side by side
        cwd=deploy, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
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


def ask(url, **headers):
    """Status, headers and body, redirects not followed."""
    class Stay(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a):
            return None
    try:
        r = urllib.request.build_opener(Stay).open(urllib.request.Request(url, headers=headers))
    except urllib.error.HTTPError as e:
        r = e
    return r.status, r.headers, r.read()


@pytest.mark.parametrize("path", ["/", "/?lang=ru", "/chess/", "/chess/?lang=ru"])
def test_a_returning_browser_does_not_download_the_page_again(edge, path):
    """The function once rewrote every page as it went out, so each visit cost
    the whole page again (2026-12-25). Cloudflare takes the ETag off HTML on
    the real site, which this runner doesn't show: Last-Modified has to do."""
    status, headers, body = ask(edge + path)
    assert status == 200 and body and headers["Last-Modified"], dict(headers)
    again = ask(edge + path, **{"If-Modified-Since": headers["Last-Modified"]})
    assert (again[0], again[2]) == (304, b"")
    assert again[1]["Cache-Control"] == headers["Cache-Control"]
    # any other build, newer or older, sends the page
    for other in ("Mon, 01 Jan 2024 00:00:00 GMT", "Fri, 01 Jan 2100 00:00:00 GMT"):
        assert ask(edge + path, **{"If-Modified-Since": other})[0] == 200
    assert ask(edge + path, **{"If-None-Match": headers["ETag"]})[0] == 304


@pytest.mark.parametrize("asked,to", [
    ("/english?lang=ru", "/english/?lang=ru"),
    ("/english/index.html?lang=ru", "/english/?lang=ru"),
    ("/_ru/english/", "/english/?lang=ru"),        # the build's own folder is not an address
    ("/_ru/", "/?lang=ru"),
    ("/notes/finger-injury/?lang=ru", "/notes/rest-alone/?lang=ru"),
])
def test_redirects_keep_the_language_and_hide_the_folder(edge, asked, to):
    status, headers, _ = ask(edge + asked)
    assert status in (301, 308) and headers["Location"].replace(edge, "") == to


def test_a_wrong_address_answers_in_its_language(edge):
    for path, words in (("/nope", "This page isn’t here"), ("/nope?lang=ru", "Этой страницы нет")):
        status, headers, body = ask(edge + path)
        assert status == 404 and words in body.decode(), path
        assert headers["Cache-Control"] == "no-store"


def test_what_is_named_by_its_content_is_kept_for_a_year(edge):
    """One rule per file: two matching rules in _headers are joined, and the
    vendor scripts were kept for minutes instead of a year."""
    page = ask(edge + "/")[2].decode()
    files = re.findall(r'(?:src|href)="(/assets/[^"]+\.(?:js|css))"', page)
    assert len(files) == 6, files
    for f in files:
        assert ask(edge + f)[1]["Cache-Control"] == "public, max-age=31536000, immutable", f


@pytest.mark.parametrize("path", PAGES + ["/nope"])
def test_the_security_headers_let_the_page_work(edge, reader, path):
    """The policy stops anything the page doesn't own; nothing of ours may
    be among it, on any page, in either language, down to the footer."""
    for query in ("", "?lang=ru"):
        headers = ask(edge + path + query)[1]
        assert headers["Strict-Transport-Security"] == "max-age=31536000"
        assert headers["X-Frame-Options"] == "DENY"
        assert headers["X-Content-Type-Options"] == "nosniff"
        assert "camera=()" in headers["Permissions-Policy"]
        assert headers["Content-Security-Policy"].count("default-src") == 1
        page = reader("about:blank")
        page.add_init_script("""window.stopped = [];
            document.addEventListener('securitypolicyviolation',
                e => stopped.push(e.violatedDirective + ' ' + e.blockedURI));""")
        page.goto(edge + path + query, wait_until="load")
        for part in (.25, .5, .75, 1):
            page.evaluate("p => scrollTo(0, document.documentElement.scrollHeight * p)", part)
            page.wait_for_timeout(150)
        assert page.evaluate("stopped") == [] and page.errors == [], path + query
        # one, after theme.js has run: it writes its own where it finds none
        assert page.locator('link[rel="canonical"]').count() == (path != "/nope"), path + query


def test_a_script_the_site_does_not_own_is_stopped(edge, reader):
    page = reader(edge + "/")
    assert page.evaluate("""() => new Promise(done => {
        document.addEventListener('securitypolicyviolation', e => done(e.violatedDirective), { once: true });
        const s = document.createElement('script');
        s.textContent = 'window.foreign = 1';
        document.body.append(s);
        setTimeout(() => done('ran: ' + window.foreign), 1500);
    })""").startswith("script-src")


def test_the_next_page_is_fetched_before_the_click(edge, reader):
    """On a pointer's rest. The browser fetches outside the page, so it is
    asked directly; the click then opens the copy it has."""
    page = reader(edge + "/?lang=ru")
    seen = []
    cdp = page.context.new_cdp_session(page)
    cdp.on("Preload.prefetchStatusUpdated", lambda e: seen.append((e["prefetchUrl"], e["status"])))
    cdp.send("Preload.enable")
    page.locator('.masthead a[href^="/chess/"]').first.hover()
    want = (edge + "/chess/?lang=ru", "Ready")
    for _ in range(50):
        if want in seen:
            break
        page.wait_for_timeout(100)
    assert want in seen, seen
    page.locator('.masthead a[href^="/chess/"]').first.click()
    page.wait_for_url("**/chess/?lang=ru")
    assert page.evaluate("performance.getEntriesByType('navigation')[0].deliveryType") == "navigational-prefetch"

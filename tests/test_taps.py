"""The count of taps on the message links (functions/tap.js, count() in
main.js, 2027-01-02): what each link is counted as, that a day's totals are all
that is kept, that nothing about the reader goes out, and that a link opens the
same when the counter fails.

The ones that need the function itself run under Cloudflare's local runner with
a database of its own, and are skipped without it as test_one_language.py's are."""

import json
import os
import re
import sqlite3
import urllib.error
import urllib.request
from html import unescape
from urllib.parse import unquote

import pytest

from conftest import NARROW, bring_who_row, cloudflare, tool
from test_chain import FRONT
from test_level_test import sit, tap

needs_wrangler = pytest.mark.skipif(not tool("wrangler") and not os.environ.get("CI"),
                                    reason="wrangler not installed (tests/README.md)")

# What a link's English message says, and what it must be counted as. First match wins.
OFFERS = [("voice message", "voice"), ("my child's English work", "child"), ("chess game", "game"),
          ("clip of my climbing", "clip"), ("free trial", None)]
# Keeps what the page hands to the browser for sending, and lets it go on.
LISTEN = """(() => { const send = Navigator.prototype.sendBeacon; window.__sent = [];
    Navigator.prototype.sendBeacon = function (url, body) { window.__sent.push([url, body]); return send.call(this, url, body); }; })()"""


@pytest.fixture
def visit(browser, deploy_server):
    """A reader on a built page. t.me answers with a page of its own; /tap as told."""
    made = []

    def _open(path, init=LISTEN, answer=lambda r: r.fulfill(status=204), **kw):
        ctx = browser.new_context(reduced_motion="reduce", **kw)
        made.append(ctx)
        ctx.add_init_script(init)
        ctx.route("https://t.me/**", lambda r: r.fulfill(status=200, content_type="text/html", body="<p>t.me</p>"))
        if answer:
            ctx.route("**/tap", answer)
        page = ctx.new_page()
        page.errors = []
        page.on("pageerror", lambda e: page.errors.append(str(e)))
        page.goto(f"{deploy_server}/{path}", wait_until="load")
        return page

    yield _open
    for c in made:
        c.close()


def sent(page):
    return [(url, json.loads(body)) for url, body in page.evaluate("window.__sent")]


def opens_telegram(page, link):
    href = link.get_attribute("href")
    with page.context.expect_page() as tab:
        link.click()
    tab.value.wait_for_url("https://t.me/vitnyr**")
    assert unquote(tab.value.url) == unquote(href)
    tab.value.close()


def test_every_telegram_link_says_what_it_offers(deploy):
    """A new link that asks for something else than the trial needs its own
    data-tap, or it would be counted as a trial."""
    seen = set()
    for page in (deploy / "dist").rglob("*.html"):
        for link in re.findall(r'<a\b[^>]*href="https://t\.me/[^>]*>', page.read_text(encoding="utf-8")):
            kind = (re.search(r'data-tap="(\w+)"', link) or [None, None])[1]
            words = unquote(unescape((re.search(r'data-href-en="[^"]*"', link) or re.search(r'href="[^"]*"', link))[0]))
            if "ear__send" in link:
                assert kind == "score", link
            elif "?text=" in words:
                assert kind == next(k for offer, k in OFFERS if offer in words), link
            else:
                assert kind is None, link
            seen.add(kind)
    assert seen == {None, "score", "voice", "child", "game", "clip"}
    known = set(re.findall(r"^  (\w+): '", (deploy / "functions/tap.js").read_text(encoding="utf-8"), re.M))
    assert known == seen - {None} | {"trial", "plain", "email", "result", "finished"}


def test_nothing_about_the_reader_goes_out(visit):
    """Two problems ticked, so the Telegram message names them. The count doesn't."""
    page = visit("chess/")
    for i in (0, 1):
        bring_who_row(page, i)
        page.locator(FRONT + " .row__pick").click()
    link = page.locator("#contact .contact__cta")
    assert " — " in unquote(link.get_attribute("href"))
    opens_telegram(page, link)
    page.locator("#contact .contact__mail a").evaluate("a => { a.addEventListener('click', e => e.preventDefault()); a.click(); }")
    page.locator(".channels a[href='https://t.me/vitnyr']").evaluate("a => { a.addEventListener('click', e => e.preventDefault()); a.click(); }")
    assert sent(page) == [("/tap", {"page": "/chess/", "lang": "en", "what": w}) for w in ("trial", "email", "plain")]
    assert page.context.cookies() == [] and not page.errors


def test_a_finished_level_test_is_a_bare_count(visit):
    page = visit("english/test/")
    sit(page, until="hab")
    assert sent(page) == []                         # not a word while it goes on
    sit(page)
    finished = ("/tap", {"page": "/english/test/", "lang": "en", "what": "finished"})
    assert sent(page) == [finished]
    for link in (page.locator("#contact .tcta"), page.locator(".foot__move"), page.locator(".res__alt a")):
        link.evaluate("a => { a.addEventListener('click', e => e.preventDefault()); a.click(); }")
    assert [s["what"] for _, s in sent(page)[1:]] == ["result", "result", "voice"]
    assert all(set(s) == {"page", "lang", "what"} for _, s in sent(page))
    page.reload()                                   # the result is still there, and isn't a second sitting
    page.locator("#contact .tcta").wait_for()
    assert sent(page) == []
    tap(page, "#again")
    page.locator(".foot__move").evaluate("a => a.click()")
    assert [s["what"] for _, s in sent(page)] == ["trial"]
    assert not page.errors


@pytest.mark.parametrize("init, answer", [
    ("Navigator.prototype.sendBeacon = undefined", None),
    ("Navigator.prototype.sendBeacon = () => { throw new Error('no') }", None),
    ("Navigator.prototype.sendBeacon = () => false", None),
    (LISTEN, lambda r: r.abort()),
    (LISTEN, lambda r: r.fulfill(status=500)),
    (LISTEN, lambda r: None),                       # never answers
], ids=["missing", "throws", "refuses", "blocked", "broken", "silent"])
def test_a_failed_counter_never_stops_a_link(visit, init, answer):
    page = visit("english/", init=init, answer=answer, viewport=NARROW, has_touch=True)
    opens_telegram(page, page.locator("#hero .page-cta"))
    opens_telegram(page, page.locator("#contact .contact__cta"))
    assert not page.errors


def test_the_links_work_without_scripts(visit):
    page = visit("english/", java_script_enabled=False)
    opens_telegram(page, page.locator("#hero .page-cta"))


def test_the_plain_files_count_nothing(open_site):
    """The tests' server and the artifact have nobody to count: no request, no error."""
    page, ctx = open_site(path="english/", reduced_motion=True)
    page.evaluate(LISTEN)
    ctx.route("https://t.me/**", lambda r: r.fulfill(status=200, body="t.me"))
    opens_telegram(page, page.locator("#hero .page-cta"))
    assert page.evaluate("window.__sent") == []


# --- the function itself ------------------------------------------------------

@pytest.fixture(scope="module")
def counter(deploy, tmp_path_factory):
    """The address of a running site with a database, and a way to read its tables."""
    state = tmp_path_factory.mktemp("totals")

    def totals(table="taps"):
        files = [f for f in state.rglob("d1/**/*.sqlite") if f.name != "metadata.sqlite"]
        assert len(files) == 1, files
        with sqlite3.connect(files[0]) as db:
            rows = db.execute(f"SELECT * FROM {table}")
            assert [c[0] for c in rows.description] == ["day", "page", "language", "what", "total"]
            return {tuple(r[1:4]): r[4] for r in rows if re.fullmatch(r"20\d\d-\d\d-\d\d", r[0])}

    with cloudflare(deploy, "--d1", "TAPS", "--persist-to", str(state)) as url:
        yield url, totals


def post(url, body, host=None):
    request = urllib.request.Request(url + "/tap", data=body.encode(), headers={"Host": host} if host else {})
    try:
        return urllib.request.urlopen(request).status
    except urllib.error.HTTPError as e:
        return e.code


def said(**changes):
    return json.dumps({"page": "/chess/", "lang": "en", "what": "game", **changes})


@needs_wrangler
def test_taps_add_up_by_page_language_and_link(counter, browser):
    url, totals = counter
    ctx = browser.new_context(reduced_motion="reduce")
    ctx.route("https://t.me/**", lambda r: r.fulfill(status=200, content_type="text/html", body="<p>t.me</p>"))
    for address in ("/english/", "/english/?lang=ru"):
        page = ctx.new_page()
        page.goto(url + address, wait_until="load")
        for link in ("#hero .page-cta", "#contact .contact__cta", "#contact .contact__alt a:visible"):
            with page.expect_response("**/tap") as heard:
                opens_telegram(page, page.locator(link).first)
            assert heard.value.status == 204
    counted = {k: n for k, n in totals().items() if k[0] == "/english/"}
    assert counted == {("/english/", lang, what): n for lang in ("en", "ru")
                       for what, n in (("Free trial", 2), ("Voice message", 1))}
    assert ctx.cookies() == []
    ctx.close()


@needs_wrangler
def test_a_preview_counts_apart(counter):
    url, totals = counter
    assert post(url, said(page="/climbing/", what="clip")) == 204
    assert post(url, said(page="/climbing/", what="clip"), host="some-branch.vitnyr-v2.pages.dev") == 204
    assert totals()["/climbing/", "en", "Climbing clip"] == 1
    assert totals("taps_preview") == {("/climbing/", "en", "Climbing clip"): 1}


@needs_wrangler
@pytest.mark.parametrize("body", [
    said(what="anything else"), said(what="constructor"), said(lang="de"), said(page="/no-such-page/"), said(page="/main.js"),
    said(page="//example.com/"), said(page="/?lang=ru"), "{}", "null", "not json", ""])
def test_a_strangers_words_are_not_kept(counter, body):
    url, totals = counter
    post(url, said())                               # so that there is a table to look in
    before = totals()
    assert post(url, body) == 400
    assert totals() == before


@needs_wrangler
def test_without_a_database_nothing_breaks(deploy):
    """As the live site would be if the database were ever taken off the project."""
    with cloudflare(deploy) as url:
        assert post(url, said()) == 202
        assert post(url, "{}") == 400

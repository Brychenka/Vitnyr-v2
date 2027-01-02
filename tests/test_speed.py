"""What keeps the site light and smooth, as limits (2027-01-02). Only things that
come out the same on any machine: what a page downloads, whether its layout
jumps, whether it rests. Seconds are measured by hand (BUILD-NOTES.md, "The page rests")."""

import gzip

import pytest

PHONE = {"width": 412, "height": 823}

# counts the frames the page asks for
COUNT = """(() => { const raf = requestAnimationFrame.bind(window); window.__frames = 0;
  window.requestAnimationFrame = f => raf(t => { __frames++; f(t); }); })()"""

# KB on the wire, with what the browser fetches ahead of the reader; about a
# tenth above 2027-01-02 (home 461, english 355, chess 417, climbing 430, notes 263).
# Over it: make the new thing lighter, or raise the number on purpose.
LIMITS = [("", 505), ("english/", 390), ("chess/", 460), ("climbing/", 475), ("notes/", 290)]


@pytest.mark.parametrize("path, limit", LIMITS)
def test_a_page_stays_light_and_still(deploy_server, browser, path, limit):
    context = browser.new_context(viewport=PHONE, device_scale_factor=2.625, has_touch=True, is_mobile=True)
    context.add_init_script("""window.__shift = 0; new PerformanceObserver(l => l.getEntries().forEach(e => {
      if (!e.hadRecentInput) __shift += e.value; })).observe({type: 'layout-shift', buffered: true})""")
    page = context.new_page()
    sizes = {}

    def weigh(response):
        if not response.ok:
            return
        body = response.body()
        packed = response.url.endswith((".woff2", ".webp", ".jpg", ".png"))
        sizes[response.url] = len(body if packed else gzip.compress(body, 6)) / 1024

    page.on("requestfinished", lambda r: weigh(r.response()))
    page.goto(f"{deploy_server}/{path}", wait_until="load")
    page.wait_for_function("!document.querySelector('svg[data-engraving]')")   # the last thing fetched
    page.wait_for_timeout(300)
    shift = page.evaluate("__shift")
    context.close()
    heaviest = sorted(((round(kb), url.rsplit("/", 1)[-1]) for url, kb in sizes.items()), reverse=True)[:6]
    total = round(sum(sizes.values()))
    assert total < limit, (total, heaviest)
    assert shift < 0.02


def _rests(page):
    """GSAP's ticker goes to sleep within two seconds of the last movement."""
    for _ in range(20):
        before = page.evaluate("__frames")
        page.wait_for_timeout(400)
        if page.evaluate("__frames") == before:
            return
    raise AssertionError("the page is still asking for frames")


@pytest.mark.parametrize("path", ["", "english/", "chess/", "climbing/", "notes/"])
def test_a_page_left_alone_rests(browser, site_url, path):
    """It used to wake sixty times a second for as long as it was open."""
    context = browser.new_context(viewport=PHONE, has_touch=True)
    context.add_init_script(COUNT)
    page = context.new_page()
    page.goto(f"{site_url}/{path}", wait_until="load")
    _rests(page)
    context.close()


def test_the_wheel_still_eases_after_a_rest(browser, site_url):
    """A timer that slept must not count the sleep: the scroll would jump to its end."""
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    context.add_init_script(COUNT)
    page = context.new_page()
    page.goto(f"{site_url}/", wait_until="load")
    page.mouse.move(640, 450)
    for start in (0, 600):
        _rests(page)
        page.evaluate("""() => { window.__path = []; (function step() {
          __path.push(Math.round(scrollY)); if (__path.length < 120) requestAnimationFrame(step); })(); }""")
        page.mouse.wheel(0, 600)
        page.wait_for_function("y => Math.abs(scrollY - y) < 2", arg=start + 600)
        between = {y for y in page.evaluate("__path") if start + 5 < y < start + 595}
        assert len(between) > 10, f"the scroll jumped: {sorted(between)}"
    context.close()


def test_the_reviews_drift_in_view_and_rest_out_of_it(browser, site_url):
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    context.add_init_script(COUNT)
    page = context.new_page()
    page.goto(f"{site_url}/", wait_until="load")
    at = "document.querySelector('.voices__track').style.transform"
    go = "y => __lenis.scrollTo(y, {immediate: true, offset: -200})"
    for _ in range(2):                      # and again on coming back
        page.evaluate(go, page.evaluate("document.querySelector('.voices__band').getBoundingClientRect().top + scrollY"))
        page.wait_for_function(f"{at} !== ''")
        was = page.evaluate(at)
        page.wait_for_function(f"was => {at} !== was", arg=was)
        page.evaluate(go, 0)
        _rests(page)
    context.close()

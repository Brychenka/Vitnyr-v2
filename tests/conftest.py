"""
Shared fixtures for the Vitnyr site-v2 QA suite.

The site is static (no build, no framework). These fixtures:
  * serve the repo root over HTTP on an ephemeral port, once per session
    (CLAUDE.md: check under a real server, not file://),
  * hand each test a `base_url`,
  * provide `open_site(...)` to load a page under a chosen theme, language,
    reduced-motion setting and viewport, with localStorage seeded *before*
    first paint so theme.js stamps the right pair with no flash,
  * expose `console_guard` to assert a page produced no console errors.
"""

import os
import re
import shutil
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

# Widths and the media pairs CLAUDE.md's manual checklist calls out.
NARROW = {"width": 375, "height": 780}
WIDE = {"width": 1280, "height": 900}

THEME_KEY = "vitnyr-theme"
LANG_KEY = "vitnyr-lang"


def _wait_for_port(host: str, port: int, timeout: float = 15.0) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=1):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"server on {host}:{port} never came up")


def pytest_collection_modifyitems(items):
    """SHARD=2/6 runs every sixth test from the second on, so the suite can be
    split into parts that run side by side (README.md, .github/workflows)."""
    if os.environ.get("SHARD"):
        part, of = map(int, os.environ["SHARD"].split("/"))
        items[:] = items[part - 1::of]


# Cloudflare's local runner and the minifier, from
#   npm install --prefix tests --no-save wrangler@4.177.0
_BIN = Path(__file__).resolve().parent / "node_modules" / ".bin"


def tool(name):
    """A command-line tool: $WRANGLER / $ESBUILD, else tests/node_modules, else PATH."""
    local = _BIN / name
    return os.environ.get(name.upper()) or (str(local) if local.exists() else shutil.which(name))


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """On Linux (GitHub) headless Chromium rounds each letter to whole pixels,
    so text came out up to a pixel or more narrower or wider than on a Mac and
    the tests that measure it failed. Other systems ignore the flag."""
    args = [*browser_type_launch_args.get("args", []), "--font-render-hinting=none"]
    return {**browser_type_launch_args, "args": args}


@pytest.fixture(scope="session")
def deploy(tmp_path_factory):
    """The deploy build (build.sh) of this working tree, in a folder of its own:
    what Cloudflare publishes, dist/ and functions/."""
    site = tmp_path_factory.mktemp("deploy") / "site"
    shutil.copytree(REPO_ROOT, site, ignore=lambda d, names: {
        n for n in names if n in ("tests", "reference", "dist", "node_modules") or n.startswith(".")})
    # without a minifier the build ships unminified, which is all these tests need
    subprocess.run(["sh", "build.sh"], cwd=site, check=True,
                   env={**os.environ, "ESBUILD": tool("esbuild") or "false"})
    return site


@pytest.fixture(scope="session")
def http_server():
    """`python -m http.server` rooted at the repo, on a free port."""
    yield from _serve(REPO_ROOT)


@pytest.fixture(scope="session")
def deploy_server(deploy):
    """The built pages on a plain static server: English, no edge function."""
    yield from _serve(deploy / "dist")


@contextmanager
def cloudflare(deploy, *options):
    """The deploy build under Cloudflare's own local runner, functions/ and all."""
    wrangler = tool("wrangler")
    assert wrangler, "wrangler is missing: see tests/README.md"
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    proc = subprocess.Popen(
        [wrangler, "pages", "dev", "dist", "--port", str(port), "--ip", "127.0.0.1", "--compatibility-date", "2026-01-01",
         "--inspector-port", "0", *options],     # its fixed default stops two runs side by side
        cwd=deploy, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        env={**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": "1"})
    try:
        _wait_for_port("127.0.0.1", port, 60)
        yield f"http://127.0.0.1:{port}"
    finally:
        proc.terminate()
        proc.wait(timeout=15)


def _serve(folder):
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()

    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
        cwd=str(folder),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        _wait_for_port("127.0.0.1", port)
        yield f"http://127.0.0.1:{port}"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


@pytest.fixture(scope="session")
def site_url(http_server):
    # not named `base_url`: pytest-base-url ships a session-scoped consumer of
    # that name and it collides with a per-test fixture.
    return http_server


@pytest.fixture
def open_site(site_url, browser):
    """
    Factory: open index.html in a fresh context.

      open_site(theme=None|'light'|'dark',   # explicit stored choice; beats the OS
                color_scheme='light'|'dark',  # OS preference; picks the pair when
                                              # nothing is stored
                lang=None|'en'|'ru',          # stored language choice
                query='',                     # e.g. '?lang=ru'
                hash='',                      # e.g. '#collage'
                reduced_motion=False,
                viewport=WIDE,
                has_touch=False,          # True => (pointer: coarse) matches
                path='index.html')        # or 'english/', 'chess/', 'climbing/'

    Returns (page, context). localStorage is seeded via an init script so the
    values are present on the very first execution of theme.js.
    """
    contexts = []

    def _open(
        theme=None,
        # The OS preference picks the pair when nothing is stored (2026-09-29,
        # theme.js `effectiveTheme`). Defaults to light so existing tests keep
        # running on cream; theme= overrides it.
        color_scheme="light",
        lang=None,
        query="",
        hash="",
        reduced_motion=False,
        viewport=None,
        java_script_enabled=True,
        has_touch=False,
        path="index.html",
    ):
        context = browser.new_context(
            viewport=viewport or WIDE,
            color_scheme=color_scheme,
            reduced_motion="reduce" if reduced_motion else "no-preference",
            java_script_enabled=java_script_enabled,
            has_touch=has_touch,
        )
        contexts.append(context)

        seed = []
        if theme is not None:
            seed.append(f"localStorage.setItem({THEME_KEY!r}, {theme!r});")
        if lang is not None:
            seed.append(f"localStorage.setItem({LANG_KEY!r}, {lang!r});")
        if seed:
            context.add_init_script("try{" + "".join(seed) + "}catch(e){}")

        page = context.new_page()
        page.goto(f"{site_url}/{path}{query}{hash}", wait_until="load")
        return page, context

    yield _open

    for c in contexts:
        c.close()


@pytest.fixture
def console_guard():
    """
    Attach to a page, then call .assert_clean() to fail on any console error
    or uncaught page exception.

        def test_x(open_site, console_guard):
            page, _ = open_site()
            console_guard.watch(page)
            ...
            console_guard.assert_clean()
    """

    class Guard:
        def __init__(self):
            self.errors = []

        def watch(self, page):
            page.on(
                "console",
                lambda m: self.errors.append(f"console.{m.type}: {m.text}")
                if m.type == "error"
                else None,
            )
            page.on("pageerror", lambda exc: self.errors.append(f"pageerror: {exc}"))

        def assert_clean(self):
            assert not self.errors, "page reported errors:\n" + "\n".join(self.errors)

    return Guard()


def there_and_back(page, link):
    """Tap a Telegram link, close the tab it opens, and come back. A headless
    page is never hidden, so its return is announced by hand."""
    page.context.route("https://t.me/**", lambda route: route.abort())
    with page.context.expect_page() as tab:
        link.click()
    tab.value.close()
    page.evaluate("document.dispatchEvent(new Event('visibilitychange'))")


def horizontal_overflow(page) -> bool:
    """True if the document is wider than the viewport (ignoring the parked
    skip link, which lives at left:-9999px by design)."""
    return page.evaluate(
        """() => {
            const de = document.documentElement;
            // width of content excluding elements deliberately parked off-canvas
            return de.scrollWidth > de.clientWidth + 1;
        }"""
    )


def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def _relative_luminance(rgb: tuple[float, float, float]) -> float:
    r, g, b = (_srgb_to_linear(c / 255) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(rgb_a: tuple[float, float, float], rgb_b: tuple[float, float, float]) -> float:
    """WCAG contrast ratio between two *already-flattened* (alpha-free) sRGB
    triples — the standard (L1+0.05)/(L2+0.05) with the lighter one first."""
    la, lb = _relative_luminance(rgb_a), _relative_luminance(rgb_b)
    lighter, darker = (la, lb) if la >= lb else (lb, la)
    return (lighter + 0.05) / (darker + 0.05)


def rule_contrast(page) -> float:
    """P12: --rule is a translucent overlay, not a flat colour, so its
    effective contrast against --bg depends on what it's composited over.
    Flattens both from actual computed styles (not hand-typed hex, which
    drifts from the stylesheet) and returns the WCAG ratio. --bg/--rule are
    authored in different formats (hex, rgba()) across the stylesheet, so
    each is normalised through a probe element's computed style rather than
    regexed by hand — the browser resolves either format to "rgb(a)(...)"."""
    bg, rule = page.evaluate(
        """() => {
            const cs = getComputedStyle(document.documentElement);
            const probe = document.createElement('div');
            probe.style.display = 'none';
            document.body.appendChild(probe);
            const toRgba = (token) => {
                probe.style.color = 'initial';
                probe.style.color = token;
                const computed = getComputedStyle(probe).color;  // "rgb(r,g,b)" or "rgba(r,g,b,a)"
                const m = computed.match(/[\\d.]+/g).map(Number);
                return { r: m[0], g: m[1], b: m[2], a: m.length > 3 ? m[3] : 1 };
            };
            const result = [toRgba(cs.getPropertyValue('--bg')), toRgba(cs.getPropertyValue('--rule'))];
            probe.remove();
            return result;
        }"""
    )
    flattened = (
        bg["r"] + rule["a"] * (rule["r"] - bg["r"]),
        bg["g"] + rule["a"] * (rule["g"] - bg["g"]),
        bg["b"] + rule["a"] * (rule["b"] - bg["b"]),
    )
    return contrast_ratio(flattened, (bg["r"], bg["g"], bg["b"]))


def bring_who_row(page, i):
    """§03 is a chain on every discipline page (2026-12-22): only the row at
    the front can be ticked, so turn the chain to row i first (its numbered
    button), and wait until that row is the one on show."""
    page.locator(".chain__dots button").nth(i).click()
    page.wait_for_function(
        "i => document.querySelectorAll('#who .rows > li:not(.rows__kid)')[i].classList.contains('is-front')",
        arg=i, timeout=3000)

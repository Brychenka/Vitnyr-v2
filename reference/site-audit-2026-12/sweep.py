"""Screenshot sweep for the 2026-12 site audit (Brief A).

Captures every route at eight widths, both themes and both languages:
  * top: the first screen, normal motion, after the entrance has played
  * full: the whole page, reduced motion (so every reveal is shown)
Below 768px the context has a touch screen (pointer: coarse).
Then builds one contact sheet per route (an HTML grid, screenshotted).

Run against a server already on :8010:
  tests/.venv/bin/python reference/site-audit-2026-12/sweep.py [route-filter]
Shots go to reference/site-audit-2026-12/shots/ (not committed).
"""
import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:8010/"
OUT = Path(__file__).resolve().parent / "shots"
ROUTES = {
    "home": "",
    "english": "english/",
    "chess": "chess/",
    "climbing": "climbing/",
    "collage": "#collage",
    "notes": "notes/",
    "note-overgrip": "notes/overgrip/",
    "note-agree": "notes/agree/",
    "note-au": "notes/au/",
    "note-dev-deaf": "notes/dev-deaf/",
    "note-climbing-shelf": "notes/climbing/",
    "note-will-be": "notes/will-be/",
    "404": "404.html",
}
WIDTHS = [320, 375, 414, 768, 1024, 1280, 1440, 1920]
HEIGHT = {320: 640, 375: 780, 414: 860, 768: 1024, 1024: 768, 1280: 800, 1440: 900, 1920: 1080}
THEMES = ["light", "dark"]
LANGS = ["en", "ru"]


async def shoot(browser, sem, name, path, w, theme, lang, mode):
    fn = OUT / f"{name}-{lang}-{w}-{theme}-{mode}.png"
    if fn.exists():
        return
    async with sem:
        ctx = await browser.new_context(
            viewport={"width": w, "height": HEIGHT[w]},
            device_scale_factor=1,
            color_scheme=theme,
            reduced_motion="reduce" if mode == "full" else "no-preference",
            has_touch=w < 768,
        )
        await ctx.add_init_script(
            f"try{{localStorage.setItem('vitnyr-theme','{theme}');localStorage.setItem('vitnyr-lang','{lang}');}}catch(e){{}}"
        )
        page = await ctx.new_page()
        try:
            await page.goto(BASE + path, wait_until="load", timeout=30000)
            await page.evaluate("document.fonts && document.fonts.ready")
            if mode == "top":
                await page.wait_for_timeout(2600)
                await page.screenshot(path=str(fn))
            else:
                # walk the page so lazy images and observers fire, then back up
                await page.evaluate(
                    """async () => { const h = document.documentElement.scrollHeight;
                    for (let y = 0; y < h; y += innerHeight * .8) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
                    scrollTo(0, 0); }"""
                )
                await page.wait_for_timeout(700)
                await page.screenshot(path=str(fn), full_page=True)
        except Exception as e:  # keep going; note the failure
            print("FAIL", fn.name, e)
        finally:
            await ctx.close()


async def sheets(browser):
    page = await browser.new_page(viewport={"width": 2400, "height": 1200})
    for name in ROUTES:
        for mode in ("top", "full"):
            cells = []
            for lang in LANGS:
                for theme in THEMES:
                    row = "".join(
                        f'<figure><img src="{name}-{lang}-{w}-{theme}-{mode}.png"><figcaption>{w}</figcaption></figure>'
                        for w in WIDTHS
                    )
                    cells.append(f"<h2>{lang} · {theme}</h2><div class=r>{row}</div>")
            html = (
                "<style>body{margin:12px;font:14px system-ui;background:#888}"
                ".r{display:flex;gap:10px;align-items:flex-start}figure{margin:0;flex:1}"
                "img{width:100%;display:block;outline:1px solid #000}figcaption{color:#fff}"
                "h2{margin:14px 0 4px;color:#fff;font-size:15px}</style>"
                f"<h1 style='color:#fff;margin:0'>{name} · {mode}</h1>" + "".join(cells)
            )
            src = OUT / f"_sheet-{name}-{mode}.html"
            src.write_text(html)
            await page.goto(src.as_uri())
            await page.wait_for_timeout(300)
            await page.screenshot(path=str(OUT / f"SHEET-{name}-{mode}.png"), full_page=True)
    await page.close()


async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        sem = asyncio.Semaphore(8)
        jobs = [
            shoot(browser, sem, n, path, w, t, l, m)
            for n, path in ROUTES.items() if flt in n
            for w in WIDTHS for t in THEMES for l in LANGS for m in ("top", "full")
        ]
        await asyncio.gather(*jobs)
        await sheets(browser)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())

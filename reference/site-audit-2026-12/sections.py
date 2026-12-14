"""Section-by-section shots at real pixel size, for close inspection.

  tests/.venv/bin/python reference/site-audit-2026-12/sections.py <path> <width> <theme> <lang> [touch]
e.g. sections.py english/ 375 dark ru
Writes shots/sec-<page>-<lang>-<w>-<theme>-<n>-<id>.png (reduced motion, so
every reveal is in its final state). The footer is shot after scrolling to it.
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

path, w, theme, lang = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
OUT = Path(__file__).resolve().parent / "shots"
name = (path.strip("/").replace("/", "-") or "home").replace(".html", "")
with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": w, "height": 900}, color_scheme=theme,
                        reduced_motion="reduce", has_touch=w < 768, device_scale_factor=1)
    ctx.add_init_script(f"try{{localStorage.setItem('vitnyr-theme','{theme}');localStorage.setItem('vitnyr-lang','{lang}');}}catch(e){{}}")
    pg = ctx.new_page()
    pg.goto("http://127.0.0.1:8010/" + path, wait_until="load")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    els = pg.query_selector_all("header.masthead, main#main > section, main#main > *:not(section):not(script), footer.foot")
    for i, el in enumerate(els):
        try:
            el.scroll_into_view_if_needed()
            pg.wait_for_timeout(250)
            ident = el.get_attribute("id") or el.get_attribute("class").split()[0]
            el.screenshot(path=str(OUT / f"sec-{name}-{lang}-{w}-{theme}-{i:02d}-{ident}.png"))
        except Exception as e:
            print("skip", i, e)
    b.close()

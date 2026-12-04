"""Export the LinkedIn banner: tests/.venv/bin/python reference/linkedin/export.py

Serves the repo on a free local port, opens reference/linkedin/banner.html and
writes banner.png (the chosen banner, logo a) and banner-a..e.png (the five logo options) (3168x792, 2x of
LinkedIn's 1584x396) next to this file. Same approach as
tools/notes/export_cards.py.
"""
import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as srv:
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1584, "height": 396}, device_scale_factor=2)
            jobs = [("en", "a", "banner")] + [("en", k, f"banner-{k}") for k in "abcde"]
            for lang, logo, name in jobs:
                pg.goto(f"http://127.0.0.1:{port}/reference/linkedin/banner.html?lang={lang}&logo={logo}",
                        wait_until="networkidle")
                pg.wait_for_selector("html[data-ready]", state="attached")
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(400)
                out = HERE / f"{name}.png"
                pg.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": 1584, "height": 396})
                print("wrote", out.relative_to(ROOT))
            b.close()
        srv.shutdown()


if __name__ == "__main__":
    main()

"""Render sheet.html to sheet.png: tests/.venv/bin/python reference/logo-engraved/export.py"""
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
            pg = b.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
            pg.goto(f"http://127.0.0.1:{port}/reference/logo-engraved/sheet.html", wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(HERE / "sheet.png"), full_page=True)
            print("wrote reference/logo-engraved/sheet.png")
            b.close()
        srv.shutdown()


if __name__ == "__main__":
    main()

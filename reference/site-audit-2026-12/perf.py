"""Throttled-phone speed check (the local speed bench method).

Serve the deploy build (build.sh's dist/) gzipped, then:
  tests/.venv/bin/python reference/site-audit-2026-12/perf.py http://127.0.0.1:8030/
412x823 phone, 150ms RTT, 1.6Mbps down, 4x CPU, cache off. Three runs per
page; prints the median first paint, LCP (and its element), CLS and bytes.
"""
import statistics
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8030/"
PAGES = ["", "english/", "chess/", "climbing/", "notes/", "notes/overgrip/"]
OBS = """
window.__m = {lcp: 0, lcpEl: '', cls: 0};
new PerformanceObserver(l => { for (const e of l.getEntries()) { __m.lcp = e.startTime;
  const el = e.element; __m.lcpEl = el ? (el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : '')) : ''; } })
  .observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) __m.cls += e.value; })
  .observe({type: 'layout-shift', buffered: true});
"""

with sync_playwright() as p:
    b = p.chromium.launch()
    for path in PAGES:
        runs = []
        for _ in range(3):
            ctx = b.new_context(viewport={"width": 412, "height": 823}, device_scale_factor=2.625,
                                has_touch=True, is_mobile=True)
            ctx.add_init_script(OBS)
            pg = ctx.new_page()
            cdp = ctx.new_cdp_session(pg)
            cdp.send("Network.enable")
            cdp.send("Network.setCacheDisabled", {"cacheDisabled": True})
            cdp.send("Network.emulateNetworkConditions", {"offline": False, "latency": 150,
                     "downloadThroughput": 1.6 * 1024 * 1024 / 8, "uploadThroughput": 750 * 1024 / 8})
            cdp.send("Emulation.setCPUThrottlingRate", {"rate": 4})
            pg.goto(BASE + path, wait_until="load", timeout=60000)
            pg.wait_for_timeout(3500)
            m = pg.evaluate("""() => ({...__m, fcp: (performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime||0,
                bytes: performance.getEntriesByType('resource').reduce((a, r) => a + (r.transferSize || 0), 0)
                       + (performance.getEntriesByType('navigation')[0].transferSize || 0)})""")
            runs.append(m)
            ctx.close()
        med = lambda k: statistics.median(r[k] for r in runs)
        print(f"{path or 'home':18} FCP {med('fcp')/1000:.2f}s  LCP {med('lcp')/1000:.2f}s ({runs[1]['lcpEl']})  "
              f"CLS {med('cls'):.3f}  {med('bytes')/1024:.0f}KB")
    b.close()

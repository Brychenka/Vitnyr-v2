"""Automated checks across the audit matrix (Brief A, lenses 2, 3, 10, 12).

  tests/.venv/bin/python reference/site-audit-2026-12/checks.py > checks.json
For every route x width x theme x lang it records: console errors, page
errors, failed requests, elements poking past the viewport (measured against
innerWidth, touch emulation below 768), touch targets under 44px (phones),
text contrast under AA, headings out of order, images without alt, images
whose file is far larger or smaller than their slot (at DPR 2), Cyrillic
showing in English mode outside the deliberate glosses, and one-word last
lines (widows) in headings and ledes.
"""
import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sweep import ROUTES, WIDTHS, HEIGHT  # noqa: E402

BASE = "http://127.0.0.1:8010/"

JS = r"""
async () => {
  const out = {};
  const W = innerWidth;
  const vis = el => { const s = getComputedStyle(el); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return false;
    const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const clipped = el => { for (let p = el.parentElement; p; p = p.parentElement) { const s = getComputedStyle(p);
      if (/(hidden|clip|auto|scroll)/.test(s.overflowX) && p !== document.documentElement && p !== document.body) {
        const r = p.getBoundingClientRect(); if (r.right <= W + 1) return true; } } return false; };
  const path = el => { let s = el.tagName.toLowerCase(); if (el.id) s += '#' + el.id; else if (el.classList.length) s += '.' + [...el.classList].slice(0,2).join('.');
    const p = el.parentElement; return (p ? (p.id ? p.tagName.toLowerCase()+'#'+p.id : (p.classList[0]? p.tagName.toLowerCase()+'.'+p.classList[0] : p.tagName.toLowerCase())) + ' > ' : '') + s; };
  // overflow: elements whose box passes the viewport edge and are not clipped by a container
  out.docOverflow = document.documentElement.scrollWidth - W;
  const over = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('.skip, .vh, [hidden], #collage:not(:target)')) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if ((r.right > W + 1 || r.left < -1) && vis(el) && !clipped(el)) {
      const s = getComputedStyle(el); if (s.position === 'fixed' && r.left < -100) continue;
      over.push(path(el) + ` [${Math.round(r.left)}..${Math.round(r.right)}]`);
    }
  }
  out.overflow = [...new Set(over)].slice(0, 15);
  // tap targets
  const small = [];
  if (matchMedia('(pointer: coarse)').matches) {
    for (const el of document.querySelectorAll('a[href], button, [role=button], summary, input, select')) {
      if (!vis(el) || el.closest('[hidden], .view:not(.is-open)')) continue;
      const r = el.getBoundingClientRect();
      // inline text links inside a paragraph are exempt (WCAG 2.5.8 inline exception)
      const inline = getComputedStyle(el).display === 'inline' && el.closest('p, li, figcaption, blockquote, td');
      if (inline) continue;
      if (r.width < 44 - .5 || r.height < 44 - .5) small.push(path(el) + ` ${Math.round(r.width)}x${Math.round(r.height)} "${(el.innerText||el.getAttribute('aria-label')||'').trim().slice(0,30)}"`);
    }
  }
  out.smallTargets = [...new Set(small)].slice(0, 25);
  // contrast
  const parse = c => { const m = c.match(/[\d.]+/g); return m ? m.map(Number) : [0,0,0,0]; };
  const lum = ([r,g,b]) => { const f = v => { v/=255; return v <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4; }; return .2126*f(r)+.7152*f(g)+.0722*f(b); };
  const bgOf = el => { for (let p = el; p; p = p.parentElement) { const c = parse(getComputedStyle(p).backgroundColor); if (c.length < 4 ? true : c[3] > .5) { if (c.length < 4 || c[3] > .5) return c.slice(0,3); } } return parse(getComputedStyle(document.body).backgroundColor).slice(0,3); };
  const lowc = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!vis(el) || el.closest('[hidden], svg, .skip, .vh')) continue;
    const own = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (!own) continue;
    const s = getComputedStyle(el);
    let fg = parse(s.color); const a = fg[3] ?? 1; const bg = bgOf(el);
    let op = 1; for (let p = el; p; p = p.parentElement) op *= +getComputedStyle(p).opacity;
    const al = (fg.length > 3 ? fg[3] : 1) * op;
    fg = fg.slice(0,3).map((v,i) => v*al + bg[i]*(1-al));
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const px = parseFloat(s.fontSize), bold = +s.fontWeight >= 700;
    const need = (px >= 24 || (bold && px >= 18.66)) ? 3 : 4.5;
    if (ratio < need) lowc.push(path(el) + ` ${ratio.toFixed(2)} @${px}px "${el.textContent.trim().slice(0,30)}"`);
  }
  out.lowContrast = [...new Set(lowc)].slice(0, 25);
  // headings
  const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => vis(h) && !h.closest('[hidden]'));
  out.h1 = hs.filter(h => h.tagName === 'H1').length;
  const skips = []; let prev = 0;
  for (const h of hs) { const n = +h.tagName[1]; if (prev && n > prev + 1) skips.push(`${h.tagName} after H${prev}: "${h.textContent.trim().slice(0,40)}"`); prev = n; }
  out.headingSkips = skips;
  out.noAlt = [...document.querySelectorAll('img')].filter(i => !i.hasAttribute('alt')).map(i => i.src.split('/').pop());
  // images vs slot at DPR 2
  const imgs = [];
  for (const i of document.querySelectorAll('img')) {
    if (!vis(i) || !i.complete || !i.naturalWidth) continue;
    const r = i.getBoundingClientRect(); const want = r.width * 2;
    const ratio = i.naturalWidth / want;
    if (ratio < .75) imgs.push(`${i.currentSrc.split('/').pop()} natural ${i.naturalWidth}px for ${Math.round(r.width)}px slot (soft at 2x)`);
  }
  out.softImages = imgs;
  // cyrillic visible in EN mode
  const lang = document.documentElement.lang;
  const cyr = [];
  if (lang === 'en') {
    const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n; while ((n = tw.nextNode())) { const t = n.textContent.trim(); if (!/[А-Яа-яЁё]/.test(t)) continue;
      const el = n.parentElement; if (!el || !vis(el) || el.closest('[hidden], [lang=ru], .specimen__gloss, .gloss, .vh')) continue;
      cyr.push(path(el) + ` "${t.slice(0,40)}"`); }
  }
  out.cyrillicInEn = [...new Set(cyr)].slice(0, 20);
  // widows in display text
  const widows = [];
  for (const el of document.querySelectorAll('h1, h2, h3, .sec__lede p, .stand, .hero p, blockquote p, .lede')) {
    if (!vis(el) || el.closest('[hidden]')) continue;
    const range = document.createRange(); const words = [];
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT); let t;
    while ((t = tw.nextNode())) { const re = /\S+/g; let m; while ((m = re.exec(t.textContent))) { range.setStart(t, m.index); range.setEnd(t, m.index + m[0].length);
        const rs = range.getClientRects(); if (rs.length) words.push({w: m[0], top: Math.round(rs[rs.length-1].top)}); } }
    if (words.length < 4) continue;
    const lines = [...new Set(words.map(w => w.top))].sort((a,b)=>a-b);
    if (lines.length < 2) continue;
    const last = words.filter(w => Math.abs(w.top - lines[lines.length-1]) < 3);
    if (last.length === 1 && last[0].w.replace(/[^\wА-я]/g,'').length < 9) widows.push(path(el) + ` "…${last[0].w}"`);
  }
  out.widows = [...new Set(widows)].slice(0, 20);
  return out;
}
"""


async def run(browser, sem, name, path, w, theme, lang, results):
    async with sem:
        ctx = await browser.new_context(viewport={"width": w, "height": HEIGHT[w]}, color_scheme=theme,
                                        reduced_motion="reduce", has_touch=w < 768)
        await ctx.add_init_script(f"try{{localStorage.setItem('vitnyr-theme','{theme}');localStorage.setItem('vitnyr-lang','{lang}');}}catch(e){{}}")
        page = await ctx.new_page()
        errs, fails = [], []
        page.on("console", lambda m: errs.append(f"{m.type}: {m.text[:160]}") if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
        page.on("requestfailed", lambda r: fails.append(r.url))
        page.on("response", lambda r: fails.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        try:
            await page.goto(BASE + path, wait_until="load", timeout=30000)
            await page.evaluate("document.fonts.ready")
            await page.evaluate("""async () => { const h = document.documentElement.scrollHeight;
                for (let y = 0; y < h; y += innerHeight) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0,0); }""")
            await page.wait_for_timeout(500)
            res = await page.evaluate(JS)
        except Exception as e:
            res = {"error": str(e)[:200]}
        res["console"] = errs
        res["failedRequests"] = [f for f in fails if "favicon" not in f or True]
        results[f"{name}|{w}|{theme}|{lang}"] = res
        await ctx.close()


async def main():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        sem = asyncio.Semaphore(8)
        await asyncio.gather(*[run(browser, sem, n, path, w, t, l, results)
                               for n, path in ROUTES.items() for w in WIDTHS
                               for t in ("light", "dark") for l in ("en", "ru")])
        await browser.close()
    print(json.dumps(results, ensure_ascii=False, indent=1, sort_keys=True))


asyncio.run(main())

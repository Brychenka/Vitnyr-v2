"""A photograph as a line engraving: the picture that closes the method
section on each discipline page.

    tests/.venv/bin/python tools/engraving/photo.py            # every plate
    tests/.venv/bin/python tools/engraving/photo.py climbing   # one

Each plate starts from a real photo, the photo view's own @2x JPEG or a
retouched copy in reference/engraving/ (which is not published), and comes out
as four transparent WebPs in assets/engraved/:

    <name>-wide-cream-v1.webp      a laptop, dark ink
    <name>-wide-charcoal-v1.webp   a laptop, light ink
    <name>-phone-cream-v1.webp     a phone, dark ink
    <name>-phone-charcoal-v1.webp  a phone, light ink

The photo is read in horizontal rows. Each row is one line that swells where
the photo is dark (cream) or light (charcoal) and lifts off the page where
there is nothing to draw, so the paper always shows through. Two inks and not
one inverted file: swapping the colours of the cream plate would turn the
photo into a negative.

/assets/* is cached for a year, so a redrawn plate needs a new name: raise its
version in PLATES, delete the old files and change the names in the page.

Needs Playwright (tests/.venv has it; its canvas does the drawing) and
`cwebp` (`brew install webp`).
"""
import base64
import pathlib
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "engraved"

# --fg of each theme in style.css
INKS = {"cream": "#1D2224", "charcoal": "#F2EFE8"}

# Pixel width and the distance between two lines, in the file's own pixels.
SIZES = {"wide": (2400, 10), "phone": (1200, 10)}

# version, photo, then the part of it each size keeps: x, y, width, height as
# fractions. "article" is Igor's own retouch (2026-12-24): the hand rests under
# the chin, no finger at the nose. The retouch garbled the text on the laptop,
# so it serves the engraving only; the photo view keeps the original.
PLATES = {
    "article": (2, "reference/engraving/article-hand.webp",
                {"wide": (0, .2296, 1, .4423), "phone": (0, .22, .76, .7308)}),
    "park-board": (1, "assets/collage/chess-02-clock@2x.jpg",
                   {"wide": (0, .33, 1, .575), "phone": (.27, .28, .576, .72)}),
    "climb": (1, "assets/collage/climb-01-board@2x.jpg",
              {"wide": (0, .26, 1, .46), "phone": (.15, .27, .60, .60)}),
}

DRAW = """async ([src, crop, W, P, ink, light]) => {
  const im = new Image(); im.src = src; await im.decode();
  const [cx, cy, cw, ch] = crop;
  const sw = cw * im.width, sh = ch * im.height;
  const H = Math.round(W * sh / sw / P) * P, w = W / 2, h = H / 2;
  const a = document.createElement('canvas'); a.width = w; a.height = h;
  const x = a.getContext('2d', { willReadFrequently: true });
  x.imageSmoothingQuality = 'high';
  x.filter = 'grayscale(1) blur(1.2px)';
  x.drawImage(im, cx * im.width, cy * im.height, sw, sh, 0, 0, w, h);
  const d = x.getImageData(0, 0, w, h).data;
  const at = (px, py) => d[(Math.min(h - 1, Math.max(0, py | 0)) * w + Math.min(w - 1, Math.max(0, px | 0))) * 4] / 255;
  // stretch the photo's 3rd to 97th percentile over the whole range
  const hist = new Uint32Array(256);
  for (let i = 0; i < d.length; i += 16) hist[d[i]]++;
  let lo = 0, hi = 255, c = 0; const n = d.length / 16;
  for (let i = 0; i < 256; i++) { c += hist[i]; if (c < n * .03) lo = i; if (c < n * .97) hi = i; }
  lo /= 255; hi /= 255;

  const o = document.createElement('canvas'); o.width = W; o.height = H;
  const g = o.getContext('2d'); g.fillStyle = ink;
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let y = P / 2; y < H; y += P) {
    const phase = rnd() * 9, sway = P * .10, lift = .055 + rnd() * .05;
    let top = [], bot = [];
    const flush = () => {
      if (top.length > 5) {
        g.beginPath(); g.moveTo(...top[0]);
        for (const q of top) g.lineTo(...q);
        for (let i = bot.length - 1; i >= 0; i--) g.lineTo(...bot[i]);
        g.fill();
      }
      top = []; bot = [];
    };
    for (let px = 0; px <= W; px += 3) {
      const yy = y + Math.sin(px / 210 + phase) * sway;
      const v = Math.min(1, Math.max(0, (at(px / 2, yy / 2) - lo) / (hi - lo)));
      const k = light ? Math.pow(v, 1.25) * .80 : Math.pow(1 - v, 1.12) * .93;
      if (k < lift) { flush(); continue; }
      const t = k * P / 2;
      top.push([px, yy - t]); bot.push([px, yy + t]);
    }
    flush();
  }
  return [o.toDataURL('image/png'), H];
}"""


def main(names):
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        browser = p.chromium.launch()
        page = browser.new_page()
        for name in names:
            version, photo, crops = PLATES[name]
            kind = "webp" if photo.endswith(".webp") else "jpeg"
            data = base64.b64encode((ROOT / photo).read_bytes()).decode()
            src = f"data:image/{kind};base64,{data}"
            for size, (width, pitch) in SIZES.items():
                for theme, ink in INKS.items():
                    url, height = page.evaluate(
                        DRAW, [src, crops[size], width, pitch, ink, theme == "charcoal"])
                    png = pathlib.Path(tmp) / "plate.png"
                    png.write_bytes(base64.b64decode(url.split(",", 1)[1]))
                    out = OUT / f"{name}-{size}-{theme}-v{version}.webp"
                    subprocess.run(["cwebp", "-quiet", "-q", "60", "-alpha_q", "60", "-m", "6",
                                    "-metadata", "none", str(png), "-o", str(out)], check=True)
                    print(f"  {out.name}: {width}x{height}, {out.stat().st_size // 1024} KB")
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1:] or list(PLATES))

"""The photos as WebP, with the JPEG kept as the fallback.

    python3 tools/images/webp.py

1. Encodes every JPEG in assets/collage/ and assets/portrait/ to a WebP
   beside it (cwebp, quality 75, colour kept: the lightbox shows the photo
   in colour). A WebP is kept only if it is at most 85% of its JPEG; grainy
   frames (climb-04-crimp, chess-05-pieces) come out larger as WebP, so they
   stay JPEG only.
2. Gives every <img> on the four pages whose srcset names one of those
   JPEGs a <picture> with a WebP <source> (same widths, same sizes), and
   rewraps an existing one if the sources changed. A width with no WebP
   keeps its JPEG in the source's srcset. `data-srcset` (the photo view's
   deferred images) becomes `data-srcset` on the source too; main.js
   promotes both.

Run it after adding or replacing a photo, then `python3 tools/notes/build.py`
(the notes copy the English page's contact portrait). Needs `cwebp`
(`brew install webp`). Safe to re-run: a WebP newer than its JPEG is reused (the few dropped
ones are re-encoded and dropped again, which takes a second).
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DIRS = ["assets/collage", "assets/portrait"]
PAGES = ["index.html", "english/index.html", "english/interviews/index.html", "chess/index.html", "climbing/index.html"]
QUALITY = "75"
KEEP_AT_MOST = 0.85


def encode():
    for d in DIRS:
        for jpg in sorted((ROOT / d).glob("*.jpg")):
            webp = jpg.with_suffix(".webp")
            if webp.exists() and webp.stat().st_mtime >= jpg.stat().st_mtime:
                continue
            subprocess.run(["cwebp", "-quiet", "-q", QUALITY, "-m", "6", "-sharp_yuv",
                            "-metadata", "none", str(jpg), "-o", str(webp)], check=True)
            if webp.stat().st_size > KEEP_AT_MOST * jpg.stat().st_size:
                webp.unlink()
                print(f"  {jpg.name}: WebP not small enough, JPEG only")


def webp_for(url):
    """The WebP URL for a JPEG URL if the file exists, else None."""
    m = re.fullmatch(r"(/?)(assets/(?:collage|portrait)/[^\s\"]+)\.jpg", url)
    if not m:
        return None
    rel = m.group(2) + ".webp"
    return m.group(1) + rel if (ROOT / rel).exists() else None


def source_srcset(srcset):
    """The img's srcset with each JPEG swapped for its WebP where there is one;
    None if no entry has a WebP."""
    out, any_webp = [], False
    for entry in srcset.split(","):
        parts = entry.split()
        w = webp_for(parts[0])
        if w:
            any_webp = True
            parts[0] = w
        out.append(" ".join(parts))
    return ", ".join(out) if any_webp else None


PICTURE = re.compile(r'<picture><source type="image/webp" [^>]*>(<img\b[^>]*>)</picture>')
IMG = re.compile(r"<img\b[^>]*>")


def wrap(img):
    attr = "data-srcset" if " data-srcset=" in img else "srcset"
    m = re.search(rf'\s{attr}="([^"]*)"', img)
    if not m:
        return img
    srcset = source_srcset(m.group(1))
    if not srcset:
        return img
    sizes = re.search(r'\ssizes="([^"]*)"', img)
    sizes = f' sizes="{sizes.group(1)}"' if sizes else ""
    return f'<picture><source type="image/webp" {attr}="{srcset}"{sizes}>{img}</picture>'


def markup():
    for page in PAGES:
        path = ROOT / page
        s = path.read_text(encoding="utf-8")
        # unwrap first, so a changed photo or sizes value rewraps cleanly
        t = PICTURE.sub(lambda m: m.group(1), s)
        t = IMG.sub(lambda m: wrap(m.group(0)), t)
        if t != s:
            path.write_text(t, encoding="utf-8")
            print(f"  {page}: {t.count('<picture>')} pictures")


if __name__ == "__main__":
    encode()
    markup()
    sys.exit(0)

"""Ten engraved treatments of the Vitnyr mark, as a comparison sheet.

    python3 reference/logo-engraved/build.py     # writes sheet.html and svg/*.svg
    tests/.venv/bin/python reference/logo-engraved/export.py   # sheet.png

The mark's geometry is not redrawn: the amber V is the union of two capsules
(22,22)-(50,50)-(78,22) and the green stem one capsule (50,50)-(50,78), all of
radius 5.5, which is exactly what share-card.html's paths describe. Here it is
at 10x (a 1000-unit box) so the engraved strokes get integer coordinates.
Solid fills use the original paths, scaled; only the line work is generated.
Stroke weights and the bowed, slightly uneven lines follow tools/engraving/.
"""
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = 55.0                                   # capsule radius (5.5 at 1x)
A0, J, B1, C1 = (220, 220), (500, 500), (780, 220), (500, 780)
ARMS = {"a": (A0, J), "b": (J, B1)}        # the amber V
STEM = (J, C1)                             # the green stem
LIGHT = (-0.55, -0.62, 0.56)               # top-left, toward the viewer

AMBER_D = ("M 18.1109 25.8891 L 46.1109 53.8891 A 5.5 5.5 0 0 0 53.8891 53.8891 L 81.8891 25.8891 "
           "A 5.5 5.5 0 0 0 74.1109 18.1109 L 50 42.2218 L 25.8891 18.1109 A 5.5 5.5 0 0 0 18.1109 25.8891 Z")
GREEN_D = "M 44.5 50 A 5.5 5.5 0 0 1 55.5 50 L 55.5 78 A 5.5 5.5 0 0 1 44.5 78 Z"


def i(v):
    return str(int(round(v)))


def seg_dist(p, s):
    (x0, y0), (x1, y1) = s
    dx, dy = x1 - x0, y1 - y0
    t = max(0, min(1, ((p[0] - x0) * dx + (p[1] - y0) * dy) / (dx * dx + dy * dy)))
    qx, qy = x0 + t * dx, y0 + t * dy
    return math.hypot(p[0] - qx, p[1] - qy), (qx, qy)


def in_amber(p, r=R):
    return min(seg_dist(p, s)[0] for s in ARMS.values()) <= r


def in_green(p, r=R):
    return seg_dist(p, STEM)[0] <= r and not in_amber(p, r)


def in_mark(p, r=R):
    return in_amber(p, r) or seg_dist(p, STEM)[0] <= r


def arm_of(p):
    """Which arm (a, b) of the V a point of the amber region belongs to."""
    return min(ARMS, key=lambda k: seg_dist(p, ARMS[k])[0])


def norm3(p, segs):
    """Surface normal of the mark read as a round bar, at p (nearest segment)."""
    d, q = min((seg_dist(p, s) for s in segs), key=lambda t: t[0])
    vx, vy = (p[0] - q[0]) / R, (p[1] - q[1]) / R
    r2 = min(1, vx * vx + vy * vy)
    return vx, vy, math.sqrt(1 - r2)


def lambert(p, segs):
    nx, ny, nz = norm3(p, segs)
    L = math.sqrt(sum(c * c for c in LIGHT))
    return max(0, (nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]) / L)


def hatch(region, angle, spacing, rng, box=(100, 900), step=3.0, bow=2.0, jit=0.12,
          minlen=8, breaks=0.0):
    """Parallel engraved strokes clipped to region; each a gently bowed quadratic."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    nx, ny = -dy, dx
    c = (box[0] + box[1]) / 2
    Rr = (box[1] - box[0]) * 0.75
    out = []
    o = -Rr
    while o < Rr:
        o += spacing * rng.uniform(1 - jit, 1 + jit)
        run, t = [], -Rr
        while t <= Rr + step:
            x, y = c + nx * o + dx * t, c + ny * o + dy * t
            ok = t <= Rr and region((x, y))
            if ok:
                run.append((x, y))
            if not ok and run:
                pieces, j = [], 0
                if breaks and len(run) * step > 120:
                    while j < len(run):
                        n = rng.randint(25, 70)
                        pieces.append(run[j:j + n])
                        j += n + (rng.randint(2, 4) if rng.random() < breaks else 0)
                else:
                    pieces = [run]
                for seg in pieces:
                    if len(seg) * step < minlen:
                        continue
                    (x0, y0), (x1, y1) = seg[0], seg[-1]
                    b = bow(seg) if callable(bow) else rng.uniform(-bow, bow)
                    mx, my = (x0 + x1) / 2 + nx * b, (y0 + y1) / 2 + ny * b
                    out.append(f"M{i(x0)} {i(y0)}Q{i(mx)} {i(my)} {i(x1)} {i(y1)}")
                run = []
            t += step
    return "".join(out)


def swell(region, segs, spacing, rng, box=(100, 900), step=5.0, w0=1.0, w1=7.5):
    """Horizontal lines whose weight swells where the bar turns from the light:
    a filled ribbon per run, so the tone models the mark as a round bar."""
    out = []
    y = box[0]
    while y < box[1]:
        y += spacing * rng.uniform(0.95, 1.05)
        run, x = [], box[0]
        while x <= box[1] + step:
            ok = x <= box[1] and region((x, y))
            if ok:
                run.append(x)
            if not ok and run:
                if len(run) > 1:
                    top, bot = [], []
                    for xx in run:
                        sh = (1 - lambert((xx, y), segs)) ** 1.25
                        hw = (w0 + w1 * sh) / 2
                        top.append(f"{i(xx)} {y - hw:.1f}")
                        bot.append(f"{i(xx)} {y + hw:.1f}")
                    out.append("M" + "L".join(top + bot[::-1]) + "Z")
                run = []
            x += step
    return "".join(out)


# ---- the ten treatments ---------------------------------------------------
# Each returns (viewBox, svg body). Colours are CSS vars so the sheet can show
# both themes: --amber, --green, --fg (ink), --bg (paper).

def solid():
    return (f'<g transform="scale(10)"><path d="{GREEN_D}" fill="var(--green)"/>'
            f'<path d="{AMBER_D}" fill="var(--amber)"/></g>')


def outline(w=0.32, col=None):
    a = col or "var(--amber)"
    g = col or "var(--green)"
    return (f'<g transform="scale(10)" fill="none" stroke-width="{w}" stroke-linejoin="round">'
            f'<path d="{GREEN_D}" stroke="{g}"/><path d="{AMBER_D}" stroke="{a}"/></g>')


def layered(green, amber, w=0.32):
    """Green work, its hairline, then the V on a paper fill so the stem's
    rounded top never shows through the joint, then the V's work and hairline."""
    return (green + f'<g transform="scale(10)" fill="none" stroke-width="{w}" stroke-linejoin="round">'
            f'<path d="{GREEN_D}" stroke="var(--green)"/><path d="{AMBER_D}" fill="var(--bg)" stroke="none"/></g>'
            + amber + f'<g transform="scale(10)" fill="none" stroke-width="{w}" stroke-linejoin="round">'
            f'<path d="{AMBER_D}" stroke="var(--amber)"/></g>')


def lines(d, col, w):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def v01_line():
    rng = random.Random(1)
    a = hatch(in_amber, 0, 15, rng, bow=1.6)
    g = hatch(in_green, 0, 15, rng, bow=1.6)
    return "0 0 1000 1000", lines(g, "var(--green)", 5.5) + lines(a, "var(--amber)", 5.5)


def v02_cross_contour():
    rng = random.Random(2)
    body = ""
    for k, (p0, p1) in ARMS.items():
        ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0])) + 90
        reg = lambda p, k=k: in_amber(p) and arm_of(p) == k
        body += lines(hatch(reg, ang, 15, rng, bow=lambda s: 14, jit=0.06), "var(--amber)", 5)
    g = hatch(in_green, 0, 15, rng, bow=lambda s: 14, jit=0.06)
    return "0 0 1000 1000", layered(lines(g, "var(--green)", 5), body, 0.3)


def v03_contour():
    def stack(pts, col):
        s = ""
        widths = [110, 97, 82, 69, 54, 41, 26, 13]
        for n, w in enumerate(widths):
            s += (f'<polyline points="{pts}" fill="none" stroke="{col if n % 2 == 0 else "var(--bg)"}" '
                  f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
        return s
    return "0 0 1000 1000", stack("500,500 500,780", "var(--green)") + stack("220,220 500,500 780,220", "var(--amber)")


def v04_cross_hatch():
    rng = random.Random(4)
    g, a = [lines(hatch(reg, 30, 17, rng, bow=1.2) + hatch(reg, -30, 17, rng, bow=1.2), col, 4.2)
            for reg, col in ((in_green, "var(--green)"), (in_amber, "var(--amber)"))]
    return "0 0 1000 1000", layered(g, a, 0.34)


def v05_tonal():
    rng = random.Random(5)
    segs_a = list(ARMS.values())
    a = swell(in_amber, segs_a, 15, rng)
    g = swell(in_green, [STEM], 15, rng)
    return "0 0 1000 1000", f'<path d="{g}" fill="var(--green)"/><path d="{a}" fill="var(--amber)"/>'


def v06_chiselled():
    """Cut into stone: each bar a V-groove, the face toward the light ruled
    open, the face away ruled tight, a hairline on the valley."""
    rng = random.Random(6)
    L2 = (-1 / math.sqrt(2), -1 / math.sqrt(2))
    gb, ab = "", ""
    parts = [("var(--amber)", k, s) for k, s in ARMS.items()] + [("var(--green)", "c", STEM)]
    for col, k, (p0, p1) in parts:
        ax, ay = p1[0] - p0[0], p1[1] - p0[1]
        ang = math.degrees(math.atan2(ay, ax))
        if k == "c":
            base = in_green
        else:
            base = lambda p, k=k: in_amber(p) and arm_of(p) == k
        def side(p, p0=p0, ax=ax, ay=ay):
            return (ax * (p[1] - p0[1]) - ay * (p[0] - p0[0])) > 0
        # normal of the + side
        L = math.hypot(ax, ay)
        n_plus = (-ay / L, ax / L)
        # a groove: the face whose outward normal points away from the light catches it
        plus_lit = (n_plus[0] * L2[0] + n_plus[1] * L2[1]) < 0
        lit = lambda p, b=base, s=side, pl=plus_lit: b(p) and s(p) == pl
        dark = lambda p, b=base, s=side, pl=plus_lit: b(p) and s(p) != pl
        w = lines(hatch(lit, ang, 22, rng, bow=0.8, jit=0.05), col, 4.5)
        w += lines(hatch(dark, ang, 8, rng, bow=0.8, jit=0.05), col, 6.5)
        if k == "c": gb += w
        else: ab += w
    gb += '<line x1="500" y1="556" x2="500" y2="780" stroke="var(--green)" stroke-width="7"/>'
    ab += '<polyline points="220,220 500,500 780,220" fill="none" stroke="var(--amber)" stroke-width="7" stroke-linejoin="round"/>'
    return "0 0 1000 1000", layered(gb, ab, 0.4)


def v07_inline():
    inl = ('<g fill="none" stroke="var(--bg)" stroke-width="13" stroke-linecap="round" stroke-linejoin="round">'
           '<polyline points="232,232 500,500 768,232"/><line x1="500" y1="590" x2="500" y2="768"/></g>')
    return "0 0 1000 1000", solid() + inl


def v08_shaded():
    """Victorian shaded letter: the flat mark, its cast shadow engraved."""
    rng = random.Random(8)
    off = (26, 30)
    reg = lambda p: in_mark((p[0] - off[0], p[1] - off[1])) and not in_mark(p, R + 4)
    sh = hatch(reg, -45, 10, rng, box=(100, 960), bow=0.6, jit=0.05)
    return "0 0 1000 1000", lines(sh, "var(--fg)", 3.8) + solid()


def v09_plate():
    """The site's vignette language: a roundel of ruled lines, breaking in a
    paper halo round the flat mark."""
    rng = random.Random(9)
    cx = cy = 500
    rad = 560
    reg = lambda p: math.hypot(p[0] - cx, p[1] - cy) < rad and not in_mark(p, R + 34)
    ruled = hatch(reg, 0, 16, rng, box=(-80, 1080), bow=1.4, jit=0.08, breaks=0.25)
    return "-120 -120 1240 1240", lines(ruled, "var(--fg)", 4.2) + solid()


def v10_woodcut():
    """Reversed: a square block cut away, the mark left as paper with a
    hairline in its inks."""
    rng = random.Random(10)
    reg = lambda p: -60 < p[0] < 1060 and -60 < p[1] < 1060 and not in_mark(p, R + 16)
    cut = hatch(reg, 0, 12, rng, box=(-100, 1100), bow=1.2, jit=0.1, breaks=0.12)
    return "-110 -110 1220 1220", lines(cut, "var(--fg)", 6.2) + layered("", "", 0.55)


OPTIONS = [
    ("01", "Line", v01_line, "The site's own engraving: level, slightly uneven strokes in the two inks. Closest kin to the empty table."),
    ("02", "Cross-contour", v02_cross_contour, "Strokes wrap each bar like rings on a rod, so the flat mark reads as round, solid metal."),
    ("03", "Contour", v03_contour, "Banknote line: the outline echoed inward. Exact and machine-cut, survives small sizes best of the line work."),
    ("04", "Cross-hatch", v04_cross_hatch, "Two passes at thirty degrees inside a hairline. The darkest tone, the most 'old print'."),
    ("05", "Tonal", v05_tonal, "Each line swells where the bar turns from the light: a real engraver's modelling, top-left light."),
    ("06", "Chiselled", v06_chiselled, "Cut into stone: every bar a V-groove, one face ruled open, the other tight, a hairline in the valley."),
    ("07", "Inline", v07_inline, "The flat mark with one engraved line run down each bar. The quietest; works at any size."),
    ("08", "Shaded", v08_shaded, "Victorian shaded letter: the mark flat, its cast shadow engraved. Note: bends the no-shadow rule."),
    ("09", "Plate", v09_plate, "The vignette language: a roundel of ruled lines breaking in a paper halo round the flat mark."),
    ("10", "Woodcut", v10_woodcut, "Reversed: a block cut away, the mark left as paper with a hairline in its inks. A stamp, an ex libris."),
]

CREAM = {"--bg": "#EFEBE3", "--fg": "#1D2224", "--amber": "#B07C24", "--green": "#3D6543"}


def svg(vb, body, standalone=False):
    if standalone:
        for k, v in CREAM.items():
            body = body.replace(f"var({k})", v)
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def main():
    cards = []
    for num, name, fn, note in OPTIONS:
        vb, body = fn()
        (HERE / "svg" / f"{num}-{name.lower()}.svg").write_text(svg(vb, body, True) + "\n")
        s = svg(vb, body)
        cards.append(f"""
  <figure class="card">
    <div class="big">{s}</div>
    <div class="small">
      <span class="s64">{s}</span><span class="s32">{s}</span>
      <span class="dark"><span class="s64">{s}</span></span>
    </div>
    <figcaption><b>{num}</b> {name}<span>{note}</span></figcaption>
  </figure>""")
    html = (HERE / "sheet.tpl.html").read_text().replace("<!--CARDS-->", "".join(cards))
    (HERE / "sheet.html").write_text(html)
    print("wrote sheet.html and", len(OPTIONS), "svgs")


if __name__ == "__main__":
    main()

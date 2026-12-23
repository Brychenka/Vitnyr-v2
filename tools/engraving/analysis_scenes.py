"""The four engraved scenes of /notes/analysis/ (2026-12-23), written in by
tools/notes/analysis.py. Igor picked them from eight: three bend the plates'
rules on purpose (an impossible staircase, a king made of books, a queen for
cheese), one keeps them. No words inside, so one drawing serves both languages.

    python3 analysis_scenes.py stairs > stairs.svg"""
import math, sys
import vignettes as V
from vignettes import Plate, poly_d, line_d, rect, ellipse, f, fine, seat, board
from ink import smooth, inside

# ------------------------------------------------------------ shared: solids that cover what is behind them
def solid(p, outline, hatches=(), lines="", tone="", soft=False, bold=True):
    """One object, painted in order: paper, hatching, then its edge."""
    d = smooth(outline + outline[:1]) + "Z" if soft else poly_d(outline)
    h = "".join(p.hatch(outline, a, sp, minlen=ml, keep=k) for a, sp, ml, k in hatches)
    hc, lc = {"": ("eng eng--2", "eng eng--3"), "target": ("vig__tgthatch", "vig__tgtline"), "specimen": ("vig__spchatch", "vig__weakline")}[tone]
    p.mid.append(f'<g><path class="plate__paper" stroke="none" d="{d}"/>' + (f'<path class="{hc}" d="{h}"/>' if h else "")
                 + f'<path class="{lc if bold else "eng eng--1"}" d="{d}{lines}"/></g>')

def strokes(p, d, cls="eng eng--3"): p.mid.append(f'<path class="{cls}" d="{d}"/>')
def some(p, k): return lambda x, y: p.rng.random() < k

def box(p, x, y, w, h, dx, dy, front=(), top=(), side=((90, 2.0, 3, None),), lines=""):
    """A box in the plates' oblique view: (x, y) is its near bottom left."""
    solid(p, [(x + w, y), (x + w + dx, y - dy), (x + w + dx, y - dy - h), (x + w, y - h)], side)
    solid(p, [(x, y - h), (x + w, y - h), (x + w + dx, y - h - dy), (x + dx, y - h - dy)], top)
    solid(p, rect(x, y - h, x + w, y), front, lines)

def cast(p, x0, x1, gy, L=70, h=9):
    p.o["shadow"].append(p.hatch([(x1, gy + 1), (x0, gy + 1), (x0 - L, gy - h * .4), (x0 - L * 1.05, gy - h), (x0 + 6, gy - h)], 0, 2.3))

def curve(pts, n=5):
    """A smooth profile through pts (Catmull-Rom), so a big piece has no corners it shouldn't."""
    out = []
    for i in range(len(pts) - 1):
        a, b, c, d = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2*b[m] + (c[m] - a[m])*t + (2*a[m] - 5*b[m] + 4*c[m] - d[m])*t*t + (3*b[m] - a[m] - 3*c[m] + d[m])*t**3) for m in (0, 1)))
    return out + [pts[-1]]
def sphere(hc, r, n=8, a0=-90): return [(hc + r * math.sin(math.radians(a0 + (90 - a0) * j / n)), r * math.cos(math.radians(a0 + (90 - a0) * j / n))) for j in range(n + 1)]
FOOT = [(0, 34), (6, 34), (7, 31.5)] + curve([(7, 31.5), (10, 32), (13, 30)], 3)
def collar(h, r): return [(h, r - 5), (h + .8, r)] + [(h + 3.4, r), (h + 4.2, r - 5)]
PROF = {
    "P": FOOT + curve([(13, 27), (20, 21), (30, 15), (42, 11), (54, 9)]) + collar(55, 17) + [(60.5, 8.5)] + sphere(75, 15.5, 12, -57),
    "B": FOOT + curve([(13, 27), (20, 21), (32, 15), (50, 11), (74, 9)]) + collar(75, 18) + [(81, 9)] + curve([(81, 10), (88, 14.5), (96, 16.5), (105, 14), (113, 7), (117, 3)]) + sphere(120, 3.8, 6, -40),
    "Q": FOOT + curve([(13, 27), (20, 22), (32, 17), (54, 13), (82, 11)]) + collar(83, 19) + [(89, 11)] + curve([(89, 11), (95, 13), (104, 19), (111, 23)]) + [(112, 18), (114, 8)] + sphere(118, 4.4)[4:],
}
RINGS = {"P": (6, 13, 55.8, 58.4), "B": (6, 13, 75.8, 78.4, 81), "Q": (6, 13, 83.8, 86.4, 89)}
def turned(p, kind, cx, gy, s, rot=0):
    """A Staunton piece as the chess plate cuts it: meridians crowding to the
    right, rings at the collars. rot tips it about the middle of its foot."""
    prof = PROF[kind]
    def r(h):
        for (h0, r0), (h1, r1) in zip(prof, prof[1:]):
            if h0 <= h <= h1: return r0 if h1 == h0 else r0 + (r1 - r0) * (h - h0) / (h1 - h0)
        return 0
    right = [(cx + rr * s, gy - h * s) for h, rr in prof]
    out = [(2 * cx - x, y) for x, y in right] + right[::-1]
    hmax = max(h for h, _ in prof); n = max(18, int(hmax * s / 5.5))
    mer, th = [], ([-58, 14, 34, 50, 64, 77] if s < .7 else [-58, 14, 28, 40, 50, 59, 67, 74, 80, 85] if s < 1.2 else [-62, -40, 4, 18, 30, 40, 49, 57, 64, 70, 76, 81, 86])
    for t in th:
        pts = [(cx + r(hmax * j / n) * s * math.sin(math.radians(t)) + p.rng.uniform(-.2, .2), gy - hmax * j / n * s) for j in range(n + 1) if r(hmax * j / n) > .6]
        mer.append("M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts))
    ring = "".join("M" + "L".join(f"{f(cx + rr*s*math.cos(math.radians(a)))} {f(gy - h*s + rr*s*.15*math.sin(math.radians(a)))}" for a in range(0, 181, 20)) for h, rr in [(q, r(q)) for q in RINGS[kind]])
    line = poly_d(out)
    g = [f'<path class="plate__paper" stroke="none" d="{line}"/>']
    if kind == "Q":
        t = gy - 110 * s
        line += "M" + "L".join(f"{f(cx + x*s)} {f(t - (6*s if k % 2 else 0))}" for k, x in enumerate(range(-20, 21, 5)))
    if kind == "B":
        line += line_d((cx + 3*s, gy - 110*s), (cx + 11*s, gy - 98*s)) + line_d((cx + 5.5*s, gy - 111*s), (cx + 13*s, gy - 100*s))
    tf = f' transform="rotate({rot} {f(cx)} {f(gy)})"' if rot else ""
    p.mid.append(f'<g{tf}>' + "".join(g) + f'<path class="eng eng--2" d="{"".join(mer)}"/><path class="eng eng--1" d="{ring}"/><path class="eng eng--3" d="{line}"/></g>')

def book(p, x, y, w, h, dx, dy, style=0, tone=""):
    """A closed book on its side, spine to the front."""
    keep = [lambda a, b: a > x + w * .72 or b > y - 4, lambda a, b: a > x + w * .5, lambda a, b: True, lambda a, b: b > y - h * .4][style % 4]
    ang, sp = [(0, 2.3), (90, 2.6), (0, 2.0), (0, 2.6)][style % 4]
    e = max(5, w * .07); L = "".join(line_d((q, y - h), (q, y)) for q in (x + e, x + e + 4, x + w - e, x + w - e - 4))
    if style % 4 != 2 and w > 60 and not tone: L += poly_d(rect(x + w * .3, y - h * .72, x + w * .5, y - h * .3))
    box(p, x, y, w, h, dx, dy, ((ang, sp, 3, keep),), ((0, 3.4, 6, some(p, .3)),), ((8, 1.7, 2, None),), L)
    if tone: solid(p, rect(x, y - h, x + w, y), ((90, 2.4, 3, None),), L, tone)


# ---------------------------------------------------------------- 1. the opening: "your rating is where it was"
@fine
def stairs():
    """The impossible staircase: every step goes up, and you're where you started."""
    p = Plate(480, 348, 103)
    p.ruled(8, 342, p.vignette(248, 172, 262, 186, .72))
    U = 40; A, B = (U, U * .5), (-U, U * .5)
    n1, n2, n3, n4 = 2, 6, 6, 2; N = n1 + n2 + n3 + n4; h = 2 * A[1] * (n2 - n4) / N; D = 44
    x, y = 104, 138; cells = []
    for (vx, vy), n in (((-B[0], -B[1]), n1), (A, n2), (B, n3), ((-A[0], -A[1]), n4)):
        for _ in range(n): cells.append((x, y)); x += vx; y += vy - h
    back, front = n1, n1 + n2 + n3
    order = [back] + list(range(back + 1, front)) + list(range(back - 1, -1, -1)) + list(range(N - 1, front - 1, -1))
    for i in order:
        x, y = cells[i]; a, b, c, d = (x, y), (x + A[0], y + A[1]), (x + A[0] + B[0], y + A[1] + B[1]), (x + B[0], y + B[1])
        dn = lambda q: (q[0], q[1] + D)
        solid(p, [d, c, dn(c), dn(d)], ((90, 3.4, 6, None),))
        solid(p, [b, c, dn(c), dn(b)], ((90, 1.9, 4, None), ))
        solid(p, [a, b, c, d])
        if i % 2: strokes(p, p.hatch([a, b, c, d], 0, 1.9, minlen=2), "vig__spchatch")
    for i in sorted((0, 4, 7, 10, 13), key=lambda k: cells[k][1]):
        x, y = cells[i]; turned(p, "P", x + (A[0] + B[0]) / 2, y + A[1] + 6, .5)
    return p.svg()


# ---------------------------------------------------------------- 2. "the number of chess books a player owned"
@fine
def book_king():
    """The king is a pile of books."""
    p = Plate(480, 420, 109); GY = 390
    p.ruled(8, GY - 4, p.vignette(240, 215, 262, 225, .72)); p.ground(GY, 40, 440)
    cast(p, 150, 330, GY, 90); y = GY; cx = 236
    W = [(176, 22), (164, 17), (142, 19), (116, 16), (92, 20), (82, 17), (74, 21), (68, 18), (64, 20), (106, 13), (98, 12), (66, 15), (82, 17), (102, 19), (116, 20), (84, 11)]
    for k, (w, h) in enumerate(W):
        x = cx - w / 2 + p.rng.uniform(-3.5, 3.5); book(p, x, y, w, h, 14 + w * .06, 8, (k * 3 + k // 3) % 4, "target" if k == 5 else ""); y -= h
    y -= 3; box(p, cx - 2, y, 13, 46, 7, 4, ((90, 2.2, 3, lambda a, b: a > cx + 5),)); box(p, cx - 16, y - 18, 41, 12, 7, 4, ((0, 2.2, 3, lambda a, b: a > cx + 6),))
    return p.svg()


# ---------------------------------------------------------------- 3. "free queen!" / five minutes with one loss
@fine
def mousetrap():
    """The free queen is the cheese."""
    p = Plate(480, 320, 127); GY = 286
    p.ruled(8, GY - 2, p.vignette(240, 165, 262, 172, .72)); p.ground(GY + 4, 14, 470)
    X0, Y0, W, DX, DY, T = 26, GY - 13, 288, 54, 66, 13
    P = lambda u, v, z=0: (X0 + u * W + v * DX, Y0 - v * DY - z)
    cast(p, X0, X0 + W, GY, 24)
    a, b = P(1, 0), P(1, 1)
    solid(p, [P(0, 0), P(1, 0), (a[0], a[1] + T), (X0, Y0 + T)], ((0, 2.1, 4, None),)); solid(p, [a, b, (b[0], b[1] + T), (a[0], a[1] + T)], ((90, 1.9, 3, None),))
    solid(p, [P(0, 0), P(1, 0), P(1, 1), P(0, 1)], ((0, 5.2, 14, some(p, .7)),))
    strokes(p, smooth(ellipse(*P(.24, .52), 24, 4.6)) + smooth(ellipse(*P(.24, .52), 12, 2)), "eng eng--2")   # a knot in the wood
    bar = [P(.47, .1, 6), P(.06, .1, 5), P(.06, .9, 5), P(.47, .9, 6)]
    d = "M" + "L".join(f"{f(x)} {f(y)}" for x, y in bar)
    p.mid.append(f'<path d="{d}" style="fill:none;stroke:var(--bg);stroke-width:8"/><path d="{d}" style="fill:none;stroke:var(--ink-specimen);stroke-width:4;stroke-linejoin:round"/>')
    for k in range(19):                                     # the spring, back to front
        x, y = P(.47, .9 - .8 * k / 18, 7)
        c = ellipse(x, y, 5.5, 10, n=14); p.mid.append(f'<path class="plate__paper" stroke="none" d="{poly_d(c)}"/><path class="eng eng--3" d="{smooth(c)}"/>')
    pl = [P(.64, .2, 3), P(.9, .2, 3), P(.9, .82, 3), P(.64, .82, 3)]
    solid(p, pl, ((0, 2.4, 4, some(p, .5)),)); rod = [P(.0, .5, 4), P(.06, .5, 11), P(.4, .5, 13), P(.67, .5, 8)]
    d = smooth(rod); p.mid.append(f'<path d="{d}" style="fill:none;stroke:var(--bg);stroke-width:6"/><path class="eng eng--3" d="{d}" style="stroke-width:2.4"/>')
    x, y = P(.77, .5, 3); turned(p, "Q", x, y + 6, 1.32)
    cast(p, 398, 452, GY + 4, 30); turned(p, "B", 424, GY - 6, 1.2, rot=-13)
    return p.svg()


# ---------------------------------------------------------------- 4. the week, and "you won't run out"
@fine
def lamplight():
    """One lamp, one board, one game: the hour after the games."""
    p = Plate(640, 320, 131); GY = 300
    lx, ly = 330, 96; cone = [(lx - 24, ly), (lx + 24, ly), (478, 206), (478, 214), (190, 214), (190, 206)]
    v = p.vignette(320, 165, 350, 190, 1.15)
    for k, y in enumerate(range(8, GY - 4, 3)):              # the dark is ruled, the light is left blank
        x = p.rng.uniform(0, 20)
        while x < 640:
            L = p.rng.uniform(24, 90); m = x + L / 2
            if p.rng.random() < v(m, y) and not any(inside(cone, q, y) for q in (x, m, x + L)):
                p.o["eng1" if k % 2 else "sky"].append(f"M{int(x)} {y}H{int(x + L)}")
            x += L + p.rng.uniform(3, 9)
    p.ground(GY, 20, 620)
    solid(p, [(196, 204), (462, 204), (474, 180), (208, 180)], ((0, 4, 8, some(p, .25)),)); solid(p, rect(196, 204, 462, 211), ((0, 2.0, 4, None),))
    for x in (208, 442): solid(p, rect(x, 211, x + 8, GY), ((90, 2.2, 5, lambda a, b, x=x: a > x + 4),))
    solid(p, rect(214, 187, 250, 193), ((0, 1.8, 3, None),)); strokes(p, smooth([(230, 188), (222, 138), (236, 92), (276, 68), (322, 74)]) , "eng eng--3")
    solid(p, [(318, 70), (342, 70), (358, 98), (302, 98)], ((80, 2.0, 3, lambda a, b: a > 328),))
    board(p, 262, 201, 116, 9, 17, [("K", 0, 6, True), ("R", 0, 5, True), ("P", 1, 5, True), ("P", 1, 7, True), ("N", 2, 2, True), ("P", 3, 4, True), ("B", 3, 1, True),
          ("P", 4, 3, False), ("Q", 5, 2, False), ("P", 6, 6, False), ("P", 6, 0, False), ("K", 7, 6, False), ("R", 7, 3, False)], 26)
    o = p.o; base = "".join(f'<path class="{c}"{e} d="{"".join(o.pop(k))}"/>' for c, k, e in (("plate__paper", "paper", ' stroke="none"'), ("eng eng--2", "hatch", ""), ("eng eng--3", "line", "")))
    for k in ("paper", "hatch", "line"): o[k] = []
    n = next(i for i, m in enumerate(p.mid) if "piece" in m); p.mid.insert(n, f"<g>{base}</g>")
    solid(p, [(396, 202), (442, 202), (450, 185), (406, 185)], (), "".join(line_d((405 + k * 2, 198 - k * 4), (428 + k * 2, 198 - k * 4)) for k in range(3)))
    seat(p, 492, 550, 548, 4)
    p.person((462, 128), [(510, 228), (506, 198), (492, 164), (472, 142)], [((480, 152), (462, 186), (430, 186)), ((484, 156), (466, 192), (436, 192))], [((510, 228), (462, 234), (466, 296))], r=9)
    p.o["thin"].append(line_d((466, 296), (451, 298))); p.o["halo"].append(line_d((466, 296), (451, 298)))
    p.extra.append(f'<path class="vig__tgtline" style="stroke-width:2.8" d="{line_d((440, 172), (426, 197))}"/>')
    return p.svg()


MAKERS = {"stairs": stairs, "book-king": book_king, "mousetrap": mousetrap, "lamplight": lamplight}
if __name__ == "__main__": sys.stdout.write(MAKERS[sys.argv[1]]())

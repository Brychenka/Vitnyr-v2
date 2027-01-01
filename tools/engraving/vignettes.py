"""The small vignettes for the rest of the page — the plates' vocabulary
(ruled ground, bowed hatch strokes, one <path> per weight class, the stroke
figure on a --bg halo) at spot size, with no labels. See .vig in style.css.

    python3 vignettes.py still-life > still-life.svg

still-life (hero), runestone (the end of home), chain (§02), loop (§02's five on home), mirror (§04),
empty-chair (§05), chess-clock (footer; its hands are turned by main.js),
chess-table and training-board (the chess and climbing pages' §04, in the
empty chair's place), notebook (the notes index's opening, written in by
tools/notes/build.py), route-notebook (the climbing shelf's opening, the
same), grip-trace, traverse and crimp-open (spot figures in
/notes/overgrip/, written in by tools/notes/overgrip.py, with forearm and
pulleys: hand-written notes in both languages, see label()), scorebook (the
chess shelf's opening), and trap, trap-five, trap-three, tree and think-time
(the figures of /notes/calculation/; trap-corner is its plate on the shelf), gap,
two-starts and floor-pull (the figures of /notes/rest-alone/; gap-card is
the first one on the share card), and two-tips and incut (the figures of
/notes/talon-grip/; talon-card is its claw alone), and gauge,
hammock and claw (the climbing shelf's teasers: tools/notes/covers/overgrip.svg,
rest-alone.svg and talon-grip.svg)."""
import functools, math, random, re, sys, os
from ink import jitter, smooth, inside, densify

FINE = False                 # the finger note's figures: see fine()
def f(v): return f"{v:.1f}".rstrip("0").rstrip(".") if FINE else str(int(round(v)))
def fine(draw):
    """Draw to a tenth of a unit. Whole units turn a small circle into an
    octagon, which the full-screen view shows; and the ruled ground is cut
    raggedly round a note, not in a straight edge. The older figures keep
    whole units, so their paths don't change."""
    @functools.wraps(draw)
    def wrapped(*a):
        global FINE
        FINE = True
        try: return draw(*a)
        finally: FINE = False
    return wrapped
def least(): return 8 if FINE else 0          # shorter scraps of ruling are dropped
def rag(y, side): return (y * 37 + side * 11) % 17 if FINE else 0
def poly_d(p): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in p) + "Z"
def line_d(a, b): return f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}"
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=48, rot=0):
    r = math.radians(rot)
    pts = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x*math.cos(r) - y*math.sin(r), cy + x*math.sin(r) + y*math.cos(r)))
    return pts


class Plate:
    KEYS = ("sky", "alt", "eng1", "shadow", "paper", "hatch", "line", "dot",
            "rope", "coil", "weak", "weakline", "halo", "torso", "thick", "leg", "thin", "faint")

    def __init__(self, W, H, seed):
        self.W, self.H = W, H
        self.rng = random.Random(seed)
        self.o = {k: [] for k in self.KEYS}
        self.heads, self.extra, self.mid = [], [], []
        self.par = "xMidYMid meet"

    def ink(self, pts, amp=.4, step=8, scale=30):
        return smooth(jitter(pts, self.rng, amp, step, scale))

    def hatch(self, poly, angle, spacing, minlen=3, keep=None, bow=.9):
        rng = self.rng
        a = math.radians(angle); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
        R = math.hypot(max(xs)-min(xs), max(ys)-min(ys)) / 2 + 2
        d, o, st = [], -R, 1.4
        while o < R:
            o += spacing * rng.uniform(.88, 1.12)
            run, t = [], -R
            while t <= R + st:
                x, y = cx + nx*o + dx*t, cy + ny*o + dy*t
                ok = t <= R and inside(poly, x, y)
                if ok: run.append((x, y))
                if not ok and run:
                    j = 0
                    while j < len(run):
                        n = rng.randint(14, 60)
                        seg = run[j:j+n]; j += n + (rng.randint(1, 3) if rng.random() < .08 else 0)
                        if len(seg) * st < minlen: continue
                        (x0, y0), (x1, y1) = seg[0], seg[-1]
                        if keep and not keep((x0+x1)/2, (y0+y1)/2): continue
                        b = rng.uniform(-bow, bow)
                        d.append(f"M{f(x0)} {f(y0)}Q{f((x0+x1)/2+nx*b)} {f((y0+y1)/2+ny*b)} {f(x1)} {f(y1)}")
                    run = []
                t += st
        return "".join(d)

    def solid(self, poly, angle, spacing, line="line", hatch="hatch", **kw):
        self.o["paper"].append(poly_d(poly))
        self.o[hatch].append(self.hatch(poly, angle, spacing, **kw))
        self.o[line].append(poly_d(poly))

    def ruled(self, y0, y1, keep, step=5):
        """The engraver's ruled ground. keep(x, y) -> probability a length is cut."""
        rng = self.rng
        for k, y in enumerate(range(y0, y1, step)):
            x = rng.uniform(0, 30)
            while x < self.W:
                L = rng.uniform(60, 220)
                if rng.random() < keep(x + L/2, y):
                    self.o["alt" if k % 2 else "sky"].append(f"M{int(x)} {y}H{int(min(self.W, x + L))}")
                x += L + rng.uniform(5, 24)

    def vignette(self, cx, cy, rx, ry, base=.8):
        """Ruling that fades out toward an oval edge: the old book vignette."""
        def keep(x, y):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            return max(0, base * (1 - d ** 1.4))
        return keep

    def ground(self, gy, x0, x1):
        self.o["eng1"].append("".join(
            f"M{f(a)} {f(y)}Q{f((a+b)/2)} {f(y-3)} {f(b)} {f(y+1)}"
            for y, a, b in [(gy, x0, x1), (gy + 7, x0 + 30, x1 - 20), (gy + 13, x0 + 10, x1 - 60)]))

    def person(self, head, spine, arms, legs, r=7.5):
        def P(p): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in p)
        segs = [(spine, "torso")]
        for s, e, h in arms: segs += [([s, e], "thick"), ([e, h], "thin")]
        for hp, k, ft in legs: segs += [([hp, k], "leg"), ([k, ft], "thin")]
        for p, w in segs:
            d = smooth(p) if len(p) > 2 else P(p)
            self.o[w].append(d); self.o["halo"].append(d)
        self.heads.append((head, r))

    def svg(self):
        o = self.o
        def G(c, k): return f'<path class="{c}" d="{"".join(o[k])}"/>' if o[k] else ""
        heads = "".join(f'<circle class="plate__halo" stroke="none" cx="{f(x)}" cy="{f(y)}" r="{r+3}"/>' for (x, y), r in self.heads)
        headink = "".join(f'<circle class="person__head" cx="{f(x)}" cy="{f(y)}" r="{r}"/>' for (x, y), r in self.heads)
        return f'''<svg class="vig__svg" viewBox="0 0 {self.W} {self.H}" preserveAspectRatio="{self.par}" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
<g class="plate__ink">
{G("eng eng--sky", "sky")}
{G("eng eng--sky eng--alt", "alt")}
{G("eng eng--1", "eng1")}
{G("eng eng--1", "shadow")}
<path class="plate__paper" stroke="none" d="{"".join(o["paper"])}"/>
{G("eng eng--faint", "faint")}
{G("eng eng--2", "hatch")}
{G("eng eng--3", "line")}
{G("vig__weak", "weak")}
{G("vig__weakline", "weakline")}
<path class="plate__dot" stroke="none" d="{"".join(o["dot"])}"/>{"".join(self.mid)}
</g>
<g class="plate__figure">
{G("plate__halo", "halo")}{heads}
<g class="person">{G("person--torso", "torso")}{G("person--thick", "thick")}{G("person--leg", "leg")}{G("person--thin", "thin")}{headink}</g>
{G("plate__rope", "rope")}
{G("plate__rope vig__coil", "coil")}
{"".join(self.extra)}
</g>
</svg>'''


def shoe_outline(tx, gy, s, dy=0):
    """A downturned climbing shoe, toe left, standing on gy."""
    S = lambda pts: [(tx + u*s, gy - dy - v*s) for u, v in pts]
    sole = [(103, 22), (101, 12), (97, 5), (90, 1), (82, 0), (70, 3), (58, 6), (46, 7), (34, 5), (22, 2), (12, 0),
            (5, 1), (1, 4), (0, 8), (1, 14)]
    upper = [(4, 19), (9, 23), (16, 26), (26, 29), (38, 34), (48, 40), (56, 46), (60, 49), (64, 47), (74, 44),
             (84, 45), (90, 48), (96, 50), (100, 44), (103, 34)]
    rand_top = [(2, 12), (10, 10), (22, 9), (34, 11), (46, 13), (58, 12), (70, 9), (82, 7), (92, 9), (99, 14), (103, 22)]
    return dict(body=S(sole + upper), rand=S(rand_top + sole[1:-1]),
                toe=S([(1, 14), (4, 19), (9, 23), (16, 26), (24, 28), (27, 19), (22, 9), (10, 10), (2, 12)]),
                heel=S([(84, 7), (92, 9), (99, 14), (103, 22), (103, 34), (100, 44), (95, 41), (93, 28), (89, 15)]),
                strap=S([(34, 32), (46, 39), (59, 15), (47, 11)]),
                lip=S([(61, 46), (72, 42), (86, 43)]), tab=S([(91, 48), (94, 56), (99, 50)]))


# ---------------------------------------------------------------- 1. hero still life
def still_life():
    p = Plate(600, 360, 7)
    GY = 318
    p.ruled(10, GY - 4, p.vignette(310, 200, 320, 190, .75))
    p.ground(GY, 30, 590)
    # cast shadow to the left of everything
    p.o["shadow"].append(p.hatch([(60, GY), (590, GY), (560, GY - 10), (20, GY - 12)], 0, 2.4))
    # books, lying, English first and largest
    y = GY
    for w, h, dx in [(250, 30, 40), (226, 24, 52), (238, 27, 44)]:
        b = rect(dx, y - h, dx + w, y)
        p.solid(b, 0, 2.3, keep=lambda x, yy, b=b: x > b[0][0] + 26 or yy > b[2][1] - 6)
        # spine bands and the page block's lines on the fore-edge
        x0 = dx + 10
        p.o["line"].append(line_d((x0, y - h), (x0, y)) + line_d((x0 + 8, y - h), (x0 + 8, y)))
        p.o["eng1"].append("".join(line_d((dx + w - 4, yy), (dx + w - 30, yy)) for yy in range(int(y - h + 5), int(y - 3), 3)))
        y -= h
    top = y
    # the knight on the books
    s = 1.25; cx = 150
    knight = [(24, 0), (28, 14), (29, 28), (27, 42), (22, 54), (15, 64), (9, 71), (7, 80), (5, 90), (0, 81), (-6, 77),
              (-14, 72), (-22, 66), (-30, 58), (-37, 51), (-42, 45), (-45, 39), (-45, 34), (-42, 30), (-35, 29), (-28, 29),
              (-21, 31), (-15, 32), (-13, 27), (-16, 19), (-20, 10), (-23, 0)]
    base = [(0, 34), (5, 34), (6, 31), (10, 30), (12, 27), (16, 26), (18, 22), (22, 22), (22, 0)]
    right = [(cx + r*s, top - h*s) for h, r in base]
    outline = [(2*cx - x, yy) for x, yy in right] + right[::-1]
    p.o["paper"].append(poly_d(outline))
    p.o["hatch"].append(p.hatch(outline, 90, 2.6, keep=lambda x, yy: x > cx + 6))
    p.o["line"].append(poly_d(outline))
    head = [(cx + x*s*1.05, top - (22 + yy)*s*1.02) for x, yy in knight]
    hd = smooth(head + head[:1]) + "Z"
    p.o["paper"].append(hd)
    p.o["hatch"].append(p.hatch(head, 68, 2.8, keep=lambda x, yy: x > cx - 8*s or yy > top - 52*s))
    p.o["hatch"].append(p.hatch(head, 150, 3.2, keep=lambda x, yy: x > cx + 6*s))
    p.o["line"].append("".join(p.ink([(cx + (20 - 3*k)*s, top - (24 + 8*k)*s), (cx + (14 - 3*k)*s, top - (30 + 8*k)*s)], .3, 3, 10) for k in range(6)))
    p.o["line"].append(hd)
    ex, ey = cx - 16*s, top - 84*s
    p.o["dot"].append(f"M{f(ex-2.6)} {f(ey)}a2.6 1.9 0 1 0 5.2 0a2.6 1.9 0 1 0 -5.2 0")
    # coil of rope on the ground, in the target ink
    cx2, cy2 = 370, GY - 16
    coil = []
    for k in range(7):
        rx, ry = 74 - k*5.6, 21 - k*1.5
        pts = ellipse(cx2 + k*1.5, cy2 - k*3.2, rx, ry, -10 + k*20, 350 + k*20, 60)
        coil.append(smooth(jitter(pts, p.rng, .5, 6, 20)))
    p.o["paper"].append(poly_d(ellipse(cx2, cy2 - 8, 76, 29)))
    p.o["coil"].append("".join(coil))
    # a pair of climbing shoes beside the coil: downturned, toe to the rope,
    # the straps in the specimen ink, the one bit of amber in the hero
    def shoe(tx, s, dy=0): return shoe_outline(tx, GY, s, dy)
    def outside_runs(pts, poly):
        runs, run = [], []
        for x, y in densify(pts, 2):
            if poly and inside(poly, x, y):
                if len(run) > 1: runs.append(run)
                run = []
            else: run.append((x, y))
        if len(run) > 1: runs.append(run)
        return "".join("M" + "L".join(f"{f(x)} {f(y)}" for x, y in r) for r in runs)
    def draw(sh, hidden=None):
        vis = lambda k: (lambda x, yy: not (hidden and inside(hidden, x, yy)) and k(x, yy))
        rubber = lambda x, yy: inside(sh["rand"], x, yy) or inside(sh["toe"], x, yy) or inside(sh["heel"], x, yy)
        p.o["paper"].append(poly_d(sh["body"]))
        p.o["hatch"].append(p.hatch(sh["body"], 70, 3.2, keep=vis(lambda x, yy: not rubber(x, yy) and not inside(sh["strap"], x, yy))))
        p.o["hatch"].append(p.hatch(sh["rand"], 0, 1.3, keep=vis(lambda x, yy: True)))
        p.o["hatch"].append(p.hatch(sh["toe"], 25, 1.9, keep=vis(lambda x, yy: not inside(sh["rand"], x, yy))))
        p.o["hatch"].append(p.hatch(sh["heel"], 100, 1.9, keep=vis(lambda x, yy: not inside(sh["rand"], x, yy))))
        p.o["weak"].append(p.hatch(sh["strap"], 60, 2.0, keep=vis(lambda x, yy: not inside(sh["rand"], x, yy))))
        for k in ("body", "rand", "toe", "heel"):
            p.o["line"].append(outside_runs(sh[k] + sh[k][:1], hidden))
        p.o["line"].append(outside_runs(sh["lip"], hidden) + outside_runs(sh["tab"], hidden))
        p.o["weakline"].append(outside_runs(sh["strap"] + sh["strap"][:1], hidden))
    near = shoe(460, 1.3)
    draw(shoe(447, 1.22, 13), near["body"])
    draw(near)
    return p.svg()


# ---------------------------------------------------------------- 2. runestone
def runestone():
    p = Plate(360, 400, 11)
    GY = 360
    p.ruled(8, GY - 4, p.vignette(180, 220, 200, 210, .7))
    p.ground(GY, 10, 350)
    stone = [(96, GY), (84, 300), (82, 220), (92, 140), (112, 80), (146, 44), (190, 34), (230, 46), (258, 84), (272, 150), (276, 240), (268, 310), (262, GY)]
    st = jitter(stone, p.rng, 1.4, 6, 30)
    p.o["paper"].append(poly_d(st))
    # granite: long strokes following the stone's lean, heavy on the shadow (right) side
    p.o["hatch"].append(p.hatch(st, 96, 2.4, keep=lambda x, y: x > 212 + (y - 200) * .1))
    p.o["faint"].append(p.hatch(st, 98, 5.5, keep=lambda x, y: p.rng.random() < .35))
    p.o["line"].append(smooth(st + st[:1]))
    p.o["shadow"].append(p.hatch([(262, GY), (340, GY + 2), (330, GY - 8), (268, GY - 12)], 0, 2.4))
    # the carved band: two close lines following the stone's edge, runes ticked between them
    cx0, cy0 = 180, 210
    def inset(pts, k): return [(cx0 + (x - cx0) * k, cy0 + (y - cy0) * k) for x, y in pts]
    rim = [q for q in st if q[1] < GY - 26]
    outer, inner = inset(rim, .86), inset(rim, .79)
    p.o["line"].append(smooth(outer) + smooth(inner))
    ticks = []
    for k in range(2, len(outer) - 2, 3):
        (x0, y0), (x1, y1) = outer[k], inner[k]
        ticks.append(line_d((x0, y0), (x1, y1)))
        if k % 2: ticks.append(line_d((x0, y0), ((x0 + x1) / 2 + 3, (y0 + y1) / 2 - 3)))
    p.o["line"].append("".join(ticks))
    # the mark cut into the face: three grooves, the Y of Vitnyr; each groove is
    # two cut edges with the shadowed wall hatched along one side only
    def groove(a, b, w=11):
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
        ends = lambda k: [(a[0] + nx*w*k, a[1] + ny*w*k), (b[0] + nx*w*k, b[1] + ny*w*k)]
        L, M, R = ends(.5), ends(.05), ends(-.5)
        body = [L[0], L[1], R[1], R[0]]
        p.o["paper"].append(poly_d(body))
        p.o["hatch"].append(p.hatch([L[0], L[1], M[1], M[0]], math.degrees(ang) + 90, 1.5))
        p.o["line"].append(p.ink(L + [R[1]] + R[::-1] + [L[0]], .15, 4, 10))
    groove((180, 200), (138, 140)); groove((180, 200), (222, 140)); groove((180, 212), (180, 296))
    return p.svg()


# ---------------------------------------------------------------- 3. the chain
def chain():
    p = Plate(900, 170, 5)
    p.ruled(6, 166, p.vignette(450, 86, 480, 110, .5))
    p.par = "xMidYMid slice"   # phones crop to the middle, where the weak link hangs
    def catenary(x): return 50 + 50 * (1 - ((x - 450) / 420) ** 2)
    n, x0, x1, weak = 13, 30, 870, 6
    for k in range(n):
        xa = x0 + (x1 - x0) * k / n; xb = x0 + (x1 - x0) * (k + 1) / n
        cx, cy = (xa + xb) / 2, (catenary(xa) + catenary(xb)) / 2
        ang = math.degrees(math.atan2(catenary(xb) - catenary(xa), xb - xa))
        is_weak = k == weak
        L = (xb - xa) * .92
        if k % 2 == 0:  # face-on: an oval ring with a hole, shaded under
            outer = ellipse(cx, cy, L / 2 + 14, 22, 0, 360, 48, ang)
            inner = ellipse(cx, cy, L / 2 - 6, 9, 0, 360, 36, ang)
            if is_weak:  # worn thin, a crack open on top: the weakest link
                outer = ellipse(cx, cy + 3, L / 2 + 16, 19, 0, 360, 48, ang + 7)
                p.o["paper"].append(poly_d(outer))
                p.o["weak"].append(p.hatch(outer, ang + 90, 2.0, keep=lambda x, y, cy=cy: y > cy - 2 and not inside(inner, x, y)))
                p.o["weakline"].append(smooth(jitter(outer, p.rng, .8, 5, 10)) + smooth(inner))
                gx, gy = cx + 8, cy - 18
                p.o["paper"].append(poly_d(rect(gx - 3, gy - 2, gx + 4, gy + 8)))
                p.o["weakline"].append(line_d((gx - 3, gy - 1), (gx - 1, gy + 7)) + line_d((gx + 4, gy - 1), (gx + 2, gy + 7)))
                continue
            p.o["paper"].append(poly_d(outer))
            p.o["hatch"].append(p.hatch(outer, ang + 90, 2.6, keep=lambda x, y, cy=cy: y > cy + 1 and not inside(inner, x, y)))
            p.o["line"].append(smooth(outer) + smooth(inner))
            p.o["paper"].append(poly_d(inner))
        else:  # edge-on: a bar with a rounded end, mostly in shadow
            bar = ellipse(cx, cy, L / 2 + 20, 7, 0, 360, 36, ang)
            p.o["paper"].append(poly_d(bar))
            p.o["hatch"].append(p.hatch(bar, ang + 90, 2.2, keep=lambda x, y, cy=cy: y > cy - 1.5))
            p.o["line"].append(smooth(bar))
    # pegs it hangs from
    for x in (x0 - 10, x1 + 10):
        peg = rect(x - 7, 26, x + 7, 72)
        p.solid(peg, 90, 2.0)
    return p.svg()


def loop():
    """§02 on home from 900px: the chain closed into a loop. Ten links, the
    five face-on ones at the points of a pentagon (clockwise from the top:
    the five names, which style.css sets beside them), joined by five seen
    edge-on. Same hand and light as chain(): shaded underneath, no accent."""
    p = Plate(600, 600, 11)
    cx, cy, R = 300, 300, 205
    p.ruled(40, 566, p.vignette(cx, cy, 250, 270, .42))
    for k in range(10):
        th = math.radians(-90 + 36 * k)
        x, y = cx + R * math.cos(th), cy + R * math.sin(th)
        ang = math.degrees(th) + 90
        if k % 2 == 0:  # face-on: one of the five
            outer = ellipse(x, y, 84, 30, 0, 360, 64, ang)
            inner = ellipse(x, y, 52, 11, 0, 360, 48, ang)
            p.o["paper"].append(poly_d(outer))
            p.o["hatch"].append(p.hatch(outer, ang + 90, 2.6, keep=lambda a, b, y=y, inner=inner: b > y + 1 and not inside(inner, a, b)))
            p.o["line"].append(smooth(outer) + smooth(inner))
            p.o["paper"].append(poly_d(inner))
        else:  # edge-on: the joining link, mostly in shadow
            bar = ellipse(x, y, 92, 12, 0, 360, 48, ang)
            p.o["paper"].append(poly_d(bar))
            p.o["hatch"].append(p.hatch(bar, ang + 90, 2.2, keep=lambda a, b, y=y: b > y - 2))
            p.o["line"].append(smooth(bar))
    return p.svg()


# ---------------------------------------------------------------- 4. the mirror
def mirror():
    p = Plate(440, 380, 23)
    GY = 352
    p.ruled(8, GY - 4, p.vignette(220, 200, 250, 210, .72))
    p.ground(GY, 10, 430)
    # cheval glass: oval in a frame between two posts
    mx, my, rx, ry = 286, 170, 64, 118
    frame = ellipse(mx, my, rx + 9, ry + 9, 0, 360, 60)
    glass = ellipse(mx, my, rx, ry, 0, 360, 60)
    p.o["paper"].append(poly_d(frame))
    p.o["hatch"].append(p.hatch(frame, 90, 2.0, keep=lambda x, y: not inside(glass, x, y) and x > mx - 10))
    p.o["line"].append(smooth(frame) + smooth(glass))
    p.o["paper"].append(poly_d(glass))
    p.o["faint"].append(p.hatch(glass, 60, 6.5, minlen=10, keep=lambda x, y: (x - mx) > -20 and p.rng.random() < .55))
    for sx in (mx - rx - 18, mx + rx + 12):
        p.solid(rect(sx, 60, sx + 7, GY), 90, 2.0, keep=lambda x, y, sx=sx: x > sx + 3)
        p.solid(rect(sx - 22, GY - 6, sx + 30, GY), 0, 2.0)
    for sx in (mx - rx - 18, mx + rx + 12):
        p.o["dot"].append(f"M{sx - 1} {my}a4.5 4.5 0 1 0 9 0a4.5 4.5 0 1 0 -9 0")
    # the reflection, faint, inside the glass
    def P(pts): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts)
    rhx, rhy = mx + 6, my - 52
    p.o["faint"].append(P([(rhx + 2, rhy + 9), (rhx + 4, rhy + 62)]) + P([(rhx + 2, rhy + 14), (rhx - 12, rhy + 40), (rhx - 8, rhy + 64)])
                        + P([(rhx + 3, rhy + 14), (rhx + 18, rhy + 40), (rhx + 16, rhy + 62)]) + P([(rhx + 4, rhy + 62), (rhx - 6, rhy + 104)])
                        + P([(rhx + 4, rhy + 62), (rhx + 14, rhy + 104)]))
    p.o["faint"].append(f"M{rhx - 7} {rhy}a7 7 0 1 0 14 0a7 7 0 1 0 -14 0")
    # the person, standing, facing the glass
    hx, hy = 130, 150
    p.person((hx, hy), [(hx + 2, hy + 11), (hx + 3, hy + 50), (hx + 2, hy + 92)],
             [((hx + 3, hy + 16), (hx - 12, hy + 52), (hx - 8, hy + 88)), ((hx + 3, hy + 16), (hx + 22, hy + 48), (hx + 30, hy + 76))],
             [((hx + 2, hy + 92), (hx - 8, hy + 148), (hx - 12, GY - 4)), ((hx + 2, hy + 92), (hx + 14, hy + 148), (hx + 20, GY - 4))], r=8.5)
    return p.svg()


# ---------------------------------------------------------------- 5. the empty chair
def empty_chair():
    p = Plate(640, 320, 41)
    GY = 300
    p.ruled(8, GY - 6, p.vignette(320, 170, 360, 200, .75))
    p.ground(GY, 20, 620)
    sy = 232
    def chair(seat_x0, seat_x1, back_x, lean, back_h=96):
        p.solid(rect(seat_x0, sy - 5, seat_x1, sy + 2), 0, 2.2)
        p.solid([(back_x - 4, sy), (back_x - 4 + lean, sy - back_h), (back_x + 3 + lean, sy - back_h), (back_x + 3, sy)], 92, 2.2)
        p.o["line"].append(line_d((seat_x0 + 3, sy + 2), (seat_x0 + 1, GY)) + line_d((seat_x1 - 3, sy + 2), (seat_x1 - 1, GY)))
    # the empty chair, pulled out from the table, a little turned toward the reader
    chair(88, 150, 90, -10)
    p.o["shadow"].append(p.hatch([(80, GY), (160, GY), (150, GY - 6), (70, GY - 8)], 0, 2.4))
    # the table
    top = [(196, 204), (452, 204), (464, 192), (208, 192)]
    p.solid(top, 0, 3.0, minlen=4, keep=lambda x, y: not (250 < x < 290 or 380 < x < 410) and p.rng.random() < .5)
    p.solid(rect(196, 204, 452, 212), 0, 2.2)
    for lx in (208, 436):
        p.solid(rect(lx, 212, lx + 8, GY), 90, 2.4, keep=lambda x, y, lx=lx: x > lx + 4)
    # two cups: one by the empty place, one by the coach
    for cx in (258, 392):
        p.solid(rect(cx - 7, 178, cx + 7, 196), 90, 2.2, keep=lambda x, y, cx=cx: x > cx)
        p.o["line"].append(f"M{cx + 7} 182C{cx + 15} 182 {cx + 15} 192 {cx + 7} 192")
        p.o["eng1"].append(p.ink([(cx - 2, 174), (cx + 2, 166), (cx - 2, 156)], .6, 3, 8))
    # the coach, seated, hands on the table, turned to the empty chair
    chair(486, 544, 542, 4)
    hx, hy = 506, 134
    p.person((hx, hy), [(522, 228), (518, 196), (510, 166), (506, 146)],
             [((508, 152), (484, 182), (448, 190)), ((510, 154), (494, 190), (440, 196))],
             [((522, 228), (468, 230), (472, 296))], r=8.5)
    p.o["thin"].append(line_d((472, 296), (458, 298)))
    p.o["halo"].append(line_d((472, 296), (458, 298)))
    return p.svg()


# ---------------------------------------------------------------- 6. chess clock
def chess_clock():
    p = Plate(460, 300, 3)
    GY = 268
    p.ruled(8, GY - 4, p.vignette(230, 160, 260, 170, .55))
    p.ground(GY, 20, 440)
    # the case: a wedge seen from the front, slanted top face
    front = [(70, GY), (390, GY), (390, 110), (70, 110)]
    topf = [(70, 110), (390, 110), (372, 84), (88, 84)]
    p.solid(front, 0, 2.6, keep=lambda x, y: y > GY - 22 or x > 360)
    p.solid(topf, 0, 3.4, minlen=6, keep=lambda x, y: p.rng.random() < .55)
    p.o["shadow"].append(p.hatch([(30, GY), (390, GY), (380, GY - 8), (20, GY - 10)], 0, 2.4))
    # two plungers: Igor's down (he moved), yours up
    p.solid(rect(126, 74, 172, 84), 0, 2.0)
    p.solid(rect(142, 64, 156, 74), 90, 2.0)
    p.solid(rect(288, 56, 334, 66), 0, 2.0)
    p.solid(rect(304, 30, 318, 56), 90, 2.0, keep=lambda x, y: x > 311)
    p.solid(rect(300, 66, 322, 84), 90, 2.0, keep=lambda x, y: x > 312)
    # dials
    dials = []
    for cx, side in ((150, "igor"), (310, "you")):
        cy, r = 180, 52
        bezel = ellipse(cx, cy, r + 8, r + 8)
        face = ellipse(cx, cy, r, r)
        p.o["paper"].append(poly_d(bezel))
        p.o["hatch"].append(p.hatch(bezel, 90, 1.8, keep=lambda x, y, cx=cx, cy=cy: not inside(face, x, y) and x > cx - 6))
        p.o["line"].append(smooth(bezel) + smooth(face))
        p.o["paper"].append(poly_d(face))
        ticks = []
        for k in range(12):
            a = math.radians(k * 30)
            r0 = r - (10 if k % 3 == 0 else 6)
            ticks.append(line_d((cx + r0*math.sin(a), cy - r0*math.cos(a)), (cx + (r - 2)*math.sin(a), cy - (r - 2)*math.cos(a))))
        p.o["line"].append("".join(ticks))
        # the flag at five to twelve
        p.o["line"].append(f"M{cx + 6} {cy - r + 14}L{cx + 14} {cy - r + 24}L{cx + 6} {cy - r + 26}Z")
        dials.append((cx, cy, r, side))
    # hands: groups the page turns; the raised (right) side is yours and runs
    stopped = {"h": 10.13 * 30, "m": 8 * 6}     # Igor's side, stopped when he pressed
    for cx, cy, r, side in dials:
        rot = (lambda k: f' transform="rotate({stopped[k]:.0f} {cx} {cy})"') if side == "igor" else (lambda k: "")
        p.extra.append(
            f'<g class="vig__hand" data-hand="h" data-side="{side}" data-c="{cx} {cy}"{rot("h")}><path class="vig__handink" d="M{cx} {cy + 6}L{cx} {cy - r * .5:.0f}"/></g>'
            f'<g class="vig__hand" data-hand="m" data-side="{side}" data-c="{cx} {cy}"{rot("m")}><path class="vig__handink vig__handink--m" d="M{cx} {cy + 8}L{cx} {cy - r * .82:.0f}"/></g>'
            + (f'<g class="vig__hand" data-hand="s" data-side="{side}" data-c="{cx} {cy}"><path class="vig__handink vig__handink--s" d="M{cx} {cy + 10}L{cx} {cy - r * .86:.0f}"/></g>' if side == "you" else "")
            + f'<circle class="person__head" cx="{cx}" cy="{cy}" r="3.2"/>')
    return p.svg()


# ------------------------------------------- 7-8. the discipline pages' tables
# The chess and climbing pages' contact sections carry their own version of
# the empty chair, in the same 640x320 frame and the same idea: the coach is
# already there, and the empty place is the reader's.

def seat(p, x0, x1, back_x, lean, sy=232, gy=300, back_h=96):
    """empty_chair()'s chair, with its cast shadow."""
    p.solid(rect(x0, sy - 5, x1, sy + 2), 0, 2.2)
    p.solid([(back_x - 4, sy), (back_x - 4 + lean, sy - back_h), (back_x + 3 + lean, sy - back_h), (back_x + 3, sy)], 92, 2.2)
    p.o["line"].append(line_d((x0 + 3, sy + 2), (x0 + 1, gy)) + line_d((x1 - 3, sy + 2), (x1 - 1, gy)))
    p.o["shadow"].append(p.hatch([(x0 - 8, gy), (x1 + 10, gy), (x1, gy - 6), (x0 - 18, gy - 8)], 0, 2.4))


# Staunton profiles as right halves, unit height, base at 0 (the knight is
# whole: it is not symmetric). Mirrored and scaled by piece().
PIECE_HALF = {
    "P": (.58, [(.36, 0), (.34, -.09), (.2, -.14), (.13, -.5), (.25, -.56), (.12, -.61), (.19, -.68), (.2, -.8), (.13, -.92), (0, -.97)]),
    "R": (.7, [(.36, 0), (.34, -.1), (.22, -.15), (.19, -.7), (.3, -.74), (.3, -1), (.18, -1), (.18, -.9), (.06, -.9), (.06, -1), (0, -1)]),
    "B": (.82, [(.36, 0), (.34, -.08), (.2, -.13), (.12, -.52), (.24, -.57), (.12, -.61), (.18, -.7), (.18, -.8), (.1, -.9), (.05, -.92), (.07, -.97), (0, -1)]),
    "Q": (.92, [(.38, 0), (.36, -.08), (.22, -.13), (.13, -.55), (.26, -.6), (.14, -.64), (.27, -.88), (.17, -.82), (.12, -.92), (.06, -.84), (0, -.95)]),
    "K": (1.0, [(.38, 0), (.36, -.08), (.22, -.13), (.13, -.58), (.26, -.63), (.14, -.67), (.21, -.8), (.05, -.82), (.05, -.87), (.11, -.87), (.11, -.92), (.05, -.92), (.05, -1), (0, -1)]),
}
KNIGHT = [(.36, 0), (.34, -.09), (.2, -.14), (.24, -.45), (.28, -.68), (.22, -.86), (.08, -.96), (-.04, -.98), (-.1, -.9),
          (-.3, -.74), (-.37, -.63), (-.3, -.56), (-.13, -.6), (-.19, -.4), (-.2, -.14), (-.34, -.09), (-.36, 0)]


def piece(p, kind, x, y, H, white):
    """One piece into the mid layer, so nearer pieces cover farther ones.
    Its colours come from .piece--w / .piece--b in style.css, which keep the
    reader's side white in both themes (plain ink would swap them)."""
    if kind == "N":
        h = .8 * H
        face = 1 if white else -1                      # each side's knights look at the other
        pts = [(x + u * h * face, y + v * h) for u, v in KNIGHT]
    else:
        k, half = PIECE_HALF[kind]
        h = k * H
        right = [(x + u * h, y + v * h) for u, v in half]
        pts = right + [(2 * x - a, b) for a, b in right[::-1][1:-1]]
    d = poly_d(pts)
    shade = p.hatch(pts, 90, 1.9, minlen=2, keep=lambda a, b: a > x + .06 * h) if white else ""
    p.mid.append(f'<g class="piece piece--{"w" if white else "b"}"><path class="piece__body" d="{d}"/>'
                 + (f'<path class="piece__shade" d="{shade}"/>' if shade else "")
                 + f'<path class="piece__line" d="{d}"/></g>')


def board(p, x0, y0, W, DX, DY, pieces, H):
    """A board lying on a table, seen from the side and a little above:
    u runs between the players (0 = the reader's side), v into the picture.
    pieces: (kind, rank 0-7 from the reader, file 0-7 from the front, white)."""
    P = lambda u, v: (x0 + u * W + v * DX, y0 - v * DY)
    top = [P(0, 0), P(1, 0), P(1, 1), P(0, 1)]
    p.o["paper"].append(poly_d(top))
    p.o["hatch"].append("".join(
        p.hatch([P(i / 8, j / 8), P((i + 1) / 8, j / 8), P((i + 1) / 8, (j + 1) / 8), P(i / 8, (j + 1) / 8)], 0, 1.15, minlen=1)
        for i in range(8) for j in range(8) if (i + j) % 2))
    p.o["line"].append(poly_d(top))
    (fx0, fy0), (fx1, fy1), (bx1, by1) = P(0, 0), P(1, 0), P(1, 1)
    p.solid([(fx0, fy0), (fx1, fy1), (fx1, fy1 + 4), (fx0, fy0 + 4)], 0, 1.4)
    p.solid([(fx1, fy1), (bx1, by1), (bx1, by1 + 4), (fx1, fy1 + 4)], 90, 1.6)
    for kind, rank, fl, white in sorted(pieces, key=lambda t: -t[2]):
        x, y = P((rank + .5) / 8, (fl + .5) / 8)
        piece(p, kind, x, y + 1, H, white)


def chess_table():
    """Chess: a café table and a game a few moves in. The coach leans over it,
    chin on his fist; the chair opposite, on the white side, is the reader's."""
    p = Plate(640, 320, 57)
    GY = 300
    p.ruled(8, GY - 6, p.vignette(320, 170, 360, 200, .75))
    p.ground(GY, 20, 620)
    seat(p, 150, 212, 152, -10)
    fy, depth, skew, x0, x1 = 204, 26, 10, 262, 440
    p.solid([(x0, fy), (x1, fy), (x1 + skew, fy - depth), (x0 + skew, fy - depth)], 0, 3.0, minlen=4, keep=lambda x, y: p.rng.random() < .45)
    p.solid(rect(x0, fy, x1, fy + 6), 0, 2.0)
    cx = (x0 + x1) / 2
    p.solid(rect(cx - 5, fy + 6, cx + 5, GY - 6), 90, 2.2, keep=lambda x, y: x > cx)
    p.solid([(cx - 46, GY), (cx + 46, GY), (cx + 34, GY - 7), (cx - 34, GY - 7)], 0, 2.0)
    p.o["shadow"].append(p.hatch([(cx - 70, GY + 2), (cx + 80, GY + 2), (cx + 60, GY - 4), (cx - 80, GY - 6)], 0, 2.6))
    board(p, 292, 200, 112, 7, 18, [
        ("K", 0, 6, True), ("R", 0, 5, True), ("P", 1, 5, True), ("P", 1, 7, True), ("N", 2, 2, True),
        ("P", 3, 4, True), ("B", 3, 1, True), ("Q", 1, 3, True),
        ("P", 4, 3, False), ("N", 5, 5, False), ("Q", 5, 2, False), ("P", 6, 6, False), ("P", 6, 0, False),
        ("K", 7, 6, False), ("R", 7, 3, False)], 24)
    seat(p, 476, 534, 532, 4)
    p.person((452, 142), [(494, 228), (488, 200), (474, 172), (461, 155)],
             [((464, 164), (432, 192), (446, 152)), ((468, 166), (442, 194), (410, 196))],
             [((494, 228), (450, 234), (454, 296))], r=8.5)
    p.o["thin"].append(line_d((454, 296), (440, 298)))
    p.o["halo"].append(line_d((454, 296), (440, 298)))
    return p.svg()


def hold(p, cx, cy, r, ang):
    """A climbing hold: a lumpy oval, one end fuller, densely hatched."""
    rng = p.rng
    pts = []
    for k in range(9):
        t = math.radians(ang + k * 40)
        rr = r * rng.uniform(.7, 1.15) * (1.25 if k < 2 else 1)
        pts.append((cx + rr * math.cos(t), cy + rr * .78 * math.sin(t)))
    sm = jitter(pts + pts[:1], rng, .3, 3, 6)
    p.o["paper"].append(poly_d(sm))
    p.o["hatch"].append(p.hatch(sm, rng.choice((30, 60, 120)), 1.5, minlen=2))
    p.o["line"].append(poly_d(sm))


def training_board():
    """Climbing: a training board side-on, like the tables (kicker, then the
    face leaning out forty degrees, running out of the top of the picture, so
    no frame: a post and beam read as a gallows). The two start holds are
    ringed in the target ink. The coach sits on the mat looking up at it;
    beside him a second pair of shoes is set out for the reader."""
    p = Plate(640, 320, 95)
    GY, MT = 300, 276                          # ground, mat top
    p.ruled(8, GY - 6, p.vignette(300, 150, 360, 200, .75))
    p.ground(GY, 20, 620)
    a = math.radians(40)
    kx, ky = 180, MT - 30
    nx, ny = math.cos(a), math.sin(a)          # the face's normal, down and out
    at = lambda y: kx + (ky - y) * math.tan(a)
    FY = 54                                    # where the slab starts to fade
    p.solid(rect(kx - 8, ky, kx, MT), 90, 1.8)
    p.solid([(kx - 8, ky), (kx, ky), (at(FY), FY), (at(FY) - 10, FY)], 50, 1.8)
    tail = [(at(FY) - 10, FY), (at(FY), FY), (at(0), 0), (at(0) - 10, 0)]
    p.o["paper"].append(poly_d(tail))
    p.o["hatch"].append(p.hatch(tail, 50, 1.8, minlen=2, keep=lambda x, y: p.rng.random() < y / FY))
    p.o["eng1"].append(line_d((at(FY), FY), (at(0), 0)) + line_d((at(FY) - 10, FY), (at(0) - 10, 0)))
    tx, ty = at(18), 18
    for k, t in enumerate([.06, .16, .27, .38, .5, .61, .72, .83, .93]):
        bx, by = kx + (tx - kx) * t, ky + (ty - ky) * t
        r = 5 + p.rng.uniform(0, 2.5)
        cx, cy = bx + nx * (r * .6), by + ny * (r * .6)
        hold(p, cx, cy, r, 40)
        if k < 2:
            p.o["rope"].append(smooth(ellipse(cx + nx * 2, cy + ny * 2, r + 5, r + 4, 0, 360, 20, rot=40)))
    p.solid([(130, MT + 10), (560, MT + 10), (574, MT), (144, MT)], 0, 3.4, minlen=5, keep=lambda x, y: p.rng.random() < .35)
    p.solid(rect(130, MT + 10, 560, GY), 0, 2.0, keep=lambda x, y: y > GY - 8 or x > 530)
    p.o["line"].append(line_d((290, MT + 10), (290, GY)) + line_d((430, MT + 10), (430, GY)) +
                       line_d((290, MT + 10), (304, MT)) + line_d((430, MT + 10), (444, MT)))
    # the reader's shoes, the still life's pair at half size, in plain ink
    def draw(sh, hidden=None):
        vis = lambda k: (lambda x, y: not (hidden and inside(hidden, x, y)) and k(x, y))
        p.o["paper"].append(poly_d(sh["body"]))
        p.o["hatch"].append(p.hatch(sh["body"], 70, 3.0, minlen=2, keep=vis(lambda x, y: not inside(sh["rand"], x, y) and not inside(sh["strap"], x, y))))
        p.o["hatch"].append(p.hatch(sh["rand"], 0, 1.3, minlen=2, keep=vis(lambda x, y: True)))
        p.o["hatch"].append(p.hatch(sh["strap"], 60, 1.8, minlen=2, keep=vis(lambda x, y: not inside(sh["rand"], x, y))))
        for k in ("body", "rand", "strap"):
            runs, run = [], []
            for x, y in densify(sh[k] + sh[k][:1], 2):
                if hidden and inside(hidden, x, y):
                    if len(run) > 1: runs.append(run)
                    run = []
                else: run.append((x, y))
            if len(run) > 1: runs.append(run)
            p.o["line"].append("".join("M" + "L".join(f"{f(x)} {f(y)}" for x, y in r) for r in runs))
    s = .58
    near = shoe_outline(292, MT + 4, s)
    draw(shoe_outline(292 - 10 * s, MT + 4, s * .95, 10 * s), near["body"])
    draw(near)
    hip = (500, MT)
    p.person((486, 194), [hip, (498, 246), (494, 220), (489, 204)],
             [((492, 212), (476, 238), (456, 250)), ((495, 214), (480, 241), (459, 252))],
             [(hip, (462, 238), (448, MT + 2)), (hip, (472, 242), (462, MT + 4))], r=8.5)
    return p.svg()


# ---------------------------------------------------------------- notebook (the notes index)
# Marck Script's advances in em, measured in Chromium, to place the strike,
# the correction and the underline against the words
HAND = {"Present Perfect": 6.027, "Monday": 3.081, "receipt": 2.575, "I agree": 3.101, "now": 1.392, "May": 1.727}
RECIPE = (1.624, 3.869)                       # "recipe" inside "the recipe, please"


def notebook():
    """An open exercise book on the table with a pencil: what an English
    teacher's really has in it. The left page, in lighter ink, draws the
    Present Perfect as a teacher does (a cross in May, an arc up to now, the
    sentence it explains), as the chess book has its board and the climbing
    book its route. The right page is Monday's error log: "the recipe,
    please", one word struck in the specimen ink and the right one written
    over it in the target ink (/notes/recipe/), and "I agree", an old mistake
    now right, ticked (/notes/agree/). A till receipt is the bookmark, and
    half a coffee ring is left where the cup stood over the page's edge.
    The words are real text in Marck Script, English on both languages'
    pages; it is drawn at about three quarters of its units, so nothing in
    it is set under 16."""
    p = Plate(600, 250, 11)
    GY, SX = 226, 300
    p.ruled(6, GY - 4, p.vignette(300, 140, 330, 120, .55))
    p.ground(GY, 40, 580)
    def near(x):
        t = abs(x - SX) / 230
        return GY - 12 + 6 * t - 16 * math.sin(math.pi * min(t, 1) * .5) ** .6 * (1 - t)
    def far(x):
        t = abs(x - SX) / 190
        return 72 + 8 * t - 10 * (1 - t) ** 2
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    def pt(side, s, t):
        """s: left to right across one page, 0..1; t: near edge (0) to far (1)."""
        u = s if side > 0 else 1 - s
        xn, xf = SX + side * 230 * u, SX + side * 190 * u
        return lerp((xn, near(xn)), (xf, far(xf)), t)
    def pl(pts): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    def wide(t): return 230 - 40 * t       # a line's length in units
    def hand(side, s, t, inner, size, run=.1):
        o, a, b = pt(side, s, t), pt(side, s + run, t), pt(side, s, t - .02)
        L, M = math.dist(o, a), math.dist(o, b)
        m = [(a[0]-o[0])/L, (a[1]-o[1])/L, (b[0]-o[0])/M*.86, (b[1]-o[1])/M*.86, *o]
        return f'<g transform="matrix({" ".join(f"{v:.3f}" for v in m)})" style="font-size:{size}px">{inner}</g>'
    def word(t, c=""): return f'<text class="vig__hand vig__hand--page{c}">{t}</text>'

    p.o["shadow"].append(p.hatch([(SX-250, GY+2), (SX+200, GY+12), (SX+160, GY+18), (SX-270, GY+6)], 0, 2.4))
    p.solid([(SX-236, GY-2), (SX, GY+8), (SX+236, GY-2), (SX+232, GY-12), (SX, GY-2), (SX-232, GY-12)], 0, 1.6)
    p.o["line"].append(line_d((SX, near(SX)), (SX, far(SX))))

    # the bookmark: a till receipt tucked in behind the right page
    def rc(a, b):                          # a across 0..1, b up from the page 0..1
        x = 392 + 31 * a + 5 * b + 2.2 * math.sin(b * 3) - a * b * 2
        return (x, far(392 + 31 * a) * (1 - b) + 21 * b + 1.5 * a * b)
    teeth = [rc(k / 10, 1 + (.055 if k % 2 else 0)) for k in range(11)]
    edge = [rc(0, k / 10) for k in range(11)] + teeth + [rc(1, 1 - k / 10) for k in range(11)]
    p.o["paper"].append(poly_d(edge))
    slip = [f'<path class="vig__slip" d="{pl(edge)}"/>', f'<path class="vig__type" d="{pl([rc(.3, .84), rc(.7, .84)])}']
    for b, l in ((.66, .5), (.52, .38), (.38, .46)):
        slip.append(pl([rc(.16, b), rc(.16 + l, b)]) + pl([rc(.74, b), rc(.86, b)]))
    slip.append('"/>')
    slip.append(f'<path class="vig__type vig__type--total" d="{pl([rc(.16, .17), rc(.4, .17)])}{pl([rc(.62, .17), rc(.86, .17)])}"/>')
    p.extra.append("".join(slip))

    for side in (-1, 1):
        n = 40
        ne = [(SX + side*230*k/n, near(SX + side*230*k/n)) for k in range(n+1)]
        fe = [(SX + side*190*k/n, far(SX + side*190*k/n)) for k in range(n+1)]
        outline = ne + fe[::-1]
        p.o["paper"].append(poly_d(outline))
        p.o["hatch"].append(p.hatch(outline, 90 + side*10, 3.2, keep=lambda x, y: abs(x - SX) < 16 + p.rng.uniform(0, 8)))
        lo, hi = (.05, .9) if side < 0 else (.1, .95)
        p.o["faint"].append("".join(pl([pt(side, lo + (hi-lo)*k/20, j/9) for k in range(21)]) for j in range(1, 9)))
        p.o["line"].append(smooth(ne) + smooth(fe) + line_d(ne[-1], fe[-1]))
        if side < 0: left = outline

    # left page: the tense, drawn the way a teacher draws it
    g = []
    Q = lambda s, t: pt(-1, s, t)
    t = 7/9 + .012
    g.append(hand(-1, .09, t, word("Present Perfect"), 18, .5))
    e = .09 + HAND["Present Perfect"] * 18 / wide(t)
    g.append(f'<path class="vig__pen" d="{smooth([Q(.085 + (e - .08)*k/10, t - .042 + .004*math.sin(k)) for k in range(11)])}"/>')
    T, A, N = .43, .24, .66
    h, h1, h2 = Q(.86, T), Q(.825, T + .035), Q(.825, T - .035)
    g.append(f'<path class="vig__pen vig__pen--axis" d="{smooth([Q(.09 + .77*k/24, T) for k in range(25)])}{pl([h1, h, h2])}{pl([Q(N, T-.055), Q(N, T+.055)])}{pl([Q(A-.017, T-.032), Q(A+.017, T+.032)])}{pl([Q(A-.017, T+.032), Q(A+.017, T-.032)])}"/>')
    arc = [Q(A + (N - A)*k/24, T + .06 + .15*math.sin(math.pi*k/24)**.85) for k in range(25)]
    a1, a2 = Q(N - .042, T + .088), Q(N + .004, T + .125)
    g.append(f'<path class="vig__pen" d="{smooth(arc)}{pl([a1, arc[-1], a2])}"/>')
    g.append(hand(-1, A - HAND["May"]*16/2/wide(T), T - .125, word("May"), 16))
    g.append(hand(-1, N - HAND["now"]*16/2/wide(T), T - .125, word("now"), 16))
    g.append(hand(-1, .07, 1/9 + .035, word("I’ve been here since May"), 16.5, .72))
    p.extra.append('<g class="vig__lesson">' + "".join(g) + "</g>")

    # right page: the error log
    g = []
    t = 8/9 + .012
    g.append(hand(1, .93 - HAND["Monday"]*16/wide(t), t, word("Monday"), 16))
    S, t, s0 = 20, 5/9 + .012, .15
    g.append(hand(1, s0, t, word("the recipe, please") +
        f'<path class="vig__weakline" d="M{RECIPE[0]*S-2:.1f} -4Q{(RECIPE[0]+RECIPE[1])/2*S:.1f} -6.4 {RECIPE[1]*S-.5:.1f} -5.2"/>', S))
    c = s0 + ((RECIPE[0] + RECIPE[1])/2*S - HAND["receipt"]*19/2) / wide(t)
    g.append(hand(1, c, t + .118, word("receipt", " vig__hand--target"), 19))
    t = 3/9 + .012; k = HAND["I agree"]*S + 9
    g.append(hand(1, s0, t, word("I agree") + f'<path class="vig__pen vig__pen--tick" d="M{k:.1f} -6L{k+4.5:.1f} -1L{k+15:.1f} -15"/>', S))
    p.extra.append("".join(g))

    # half a coffee ring: the cup stood over the page's near edge
    for rr, a0, a1, c in ((1, 150, 395, ""), (.9, 188, 300, " vig__ring--faint"), (1.05, 262, 385, " vig__ring--faint")):
        run = []
        for x, y in ellipse(212, 214, 37*rr, 15*rr, a0, a1, 70, -3) + [(None, None)]:
            if x is not None and inside(left, x, y): run.append((x, y)); continue
            if len(run) > 4: p.extra.append(f'<path class="vig__ring{c}" d="{smooth(run)}"/>')
            run = []

    # the pencil, as it was
    a, b = (352, 210), (545, 172)
    ang = math.atan2(b[1]-a[1], b[0]-a[0]); nx, ny = -math.sin(ang), math.cos(ang)
    def at(t, off): return (a[0]+(b[0]-a[0])*t+nx*off, a[1]+(b[1]-a[1])*t+ny*off)
    r = 5
    body = [at(.1, -r), at(.84, -r), at(.84, r), at(.1, r)]
    cone = [at(.84, -r), at(1, 0), at(.84, r)]
    p.o["shadow"].append(p.hatch([at(.05, r+1), at(1, 2), at(1, 6), at(.05, r+6)], math.degrees(ang), 1.8))
    for poly, sp in ((body, 2.2), ([at(.04, -r), at(.1, -r), at(.1, r), at(.04, r)], 1.1), ([at(0, -r+.6), at(.04, -r), at(.04, r), at(0, r-.6)], 3.0)):
        p.o["paper"].append(poly_d(poly))
        p.o["hatch"].append(p.hatch(poly, math.degrees(ang), sp, keep=(lambda x, y: (x-a[0])*nx+(y-a[1])*ny > -1.2) if poly is body else None))
        p.o["line"].append(poly_d(poly))
    p.o["paper"].append(poly_d(cone)); p.o["hatch"].append(p.hatch(cone, math.degrees(ang)+70, 2.6)); p.o["line"].append(poly_d(cone))
    p.o["dot"].append(poly_d([at(.955, -1.4), at(1, 0), at(.955, 1.4)]))
    p.o["eng1"].append(line_d(at(.1, 1), at(.84, 1)))
    return p.svg()


# ---------------------------------------------------------------- route notebook (the climbing shelf)
def route_notebook():
    """The climbing shelf's twin of the notebook: the same open book, the
    climbing coach's. The left page, in lighter ink, draws a route from the
    side: the wall going up into a roof, a climber hanging under it to human
    proportions (arms straight from one hold, hips swung in, knees bent up
    toward the wall, both feet on). The right page is the topo: holds and a
    dotted line, one move struck in the specimen ink and the better line in
    the target ink, one gesture each as on the English plate. A chalk brush
    lies across the page where the pencil lies on the other."""
    p = Plate(600, 250, 21)
    GY, SX = 226, 300
    p.ruled(6, GY - 4, p.vignette(300, 140, 330, 120, .55))
    p.ground(GY, 40, 580)
    def near(x):
        t = abs(x - SX) / 220
        return GY - 12 + 6 * t - 16 * math.sin(math.pi * min(t, 1) * .5) ** .6 * (1 - t)
    def far(x):
        t = abs(x - SX) / 180
        return 72 + 8 * t - 10 * (1 - t) ** 2
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    def page(side):
        n = 40
        return ([(SX + side * 220 * k / n, near(SX + side * 220 * k / n)) for k in range(n + 1)],
                [(SX + side * 180 * k / n, far(SX + side * 180 * k / n)) for k in range(n + 1)])
    def on(np_, fp, u, t):
        """u across the page from the spine (0..1), t from near (0) to far (1)."""
        k = u * (len(np_) - 1); i = min(int(k), len(np_) - 2); fr = k - i
        return lerp(lerp(np_[i], np_[i + 1], fr), lerp(fp[i], fp[i + 1], fr), t)
    def pl(pts): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts)
    def writing(P, j, u0, u1):
        u = u0
        while u < u1:
            w = p.rng.uniform(.08, .18); q_n = int(w * 70) + 2; pts = []
            for q in range(q_n):
                x, y = P(u + w * q / (q_n - 1), j / 9 + .012)
                pts.append((x, y - 2.2 - 2.2 * math.sin(q * 1.9 + p.rng.uniform(-.4, .4))))
            p.extra.append(f'<path class="eng eng--2" d="{smooth(pts)}"/>')
            u += w + p.rng.uniform(.03, .05)

    block = [(SX - 226, GY - 2), (SX, GY + 8), (SX + 226, GY - 2), (SX + 222, GY - 12), (SX, GY - 2), (SX - 222, GY - 12)]
    p.o["shadow"].append(p.hatch([(SX - 240, GY + 2), (SX + 190, GY + 12), (SX + 150, GY + 18), (SX - 260, GY + 6)], 0, 2.4))
    p.solid(block, 0, 1.6)
    p.o["line"].append(line_d((SX, near(SX)), (SX, far(SX))))
    for side in (-1, 1):
        np_, fp = page(side)
        outline = np_ + fp[::-1]
        p.o["paper"].append(poly_d(outline))
        p.o["hatch"].append(p.hatch(outline, 90 + side * 10, 3.2, keep=lambda x, y: abs(x - SX) < 16 + p.rng.uniform(0, 8)))
        p.o["line"].append(smooth(np_) + smooth(fp) + line_d(np_[-1], fp[-1]))
        P = lambda u, t, np_=np_, fp=fp: on(np_, fp, u, t)
        if side < 0:
            # the left page: ruled, the route from the side, one line of notes
            p.o["faint"].append("".join(pl([P(u / 20, j / 9) for u in range(2, 20)]) for j in range(1, 9)))
            G, LIP, END = (.76, .2), (.76, .52), (.3, .88)
            p.extra.append(f'<path class="eng eng--2" d="{smooth([P(.86, .2), P(.5, .2), P(.14, .2)])}{pl([P(*G), P(*LIP), P(*END)])}"/>')
            W = lambda s: (LIP[0] + (END[0] - LIP[0]) * s, LIP[1] + (END[1] - LIP[1]) * s)
            ticks = ""
            for k in range(1, 16):                       # the wall's back, hatched
                u, t = W(k / 16); ticks += line_d(P(u, t), P(u + .045, t + .025))
            for k in range(8):
                t = .23 + k * .04; ticks += line_d(P(.76, t), P(.805, t + .025))
            for k in range(13):                          # the ground, cut
                u = .18 + k * .05; ticks += line_d(P(u, .2), P(u + .025, .165))
            p.extra.append(f'<path class="eng eng--1" d="{ticks}"/>')
            def lump(c, up):                             # a hold: a small bump on the wall
                e = ellipse(c[0], c[1] + (1.2 if up else -1.2), 3.2, 2.2, 0 if up else 180, 180 if up else 360, 10)
                return poly_d(e)
            # the climber, about 7.5 heads tall. Faces the wall, so the knees
            # point at it and the head sits behind the raised arms.
            K = 1.3
            HEAD_R, ARM, TORSO, THIGH = 3.3 * K, 20 * K, 15.5 * K, 12.5 * K
            hand = P(*W(.2))
            r = math.radians
            sh = (hand[0] + ARM * math.sin(r(8)), hand[1] + ARM * math.cos(r(8)))
            hip = (sh[0] - TORSO * math.sin(r(32)), sh[1] + TORSO * math.cos(r(32)))
            def on_wall(dist, below):                    # the foothold at that reach
                best = None
                for k in range(200):
                    q = P(.76, .21 + .31 * k / 199)
                    if (q[1] > hip[1]) != below: continue
                    e = abs(math.hypot(q[0] - hip[0], q[1] - hip[1]) - dist)
                    if best is None or e < best[0]: best = (e, q)
                return best[1]
            def knee_of(a, b):                           # two equal bones; the knee rides up
                dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy)
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                h = math.sqrt(max(THIGH ** 2 - (d / 2) ** 2, 0))
                return min((m[0] - dy / d * h, m[1] + dx / d * h), (m[0] + dy / d * h, m[1] - dx / d * h), key=lambda k: k[1])
            f1, f2 = on_wall(21.5 * K, False), on_wall(23 * K, True)
            ank1, ank2 = (f1[0] + 2.2, f1[1]), (f2[0] + 2.2, f2[1])
            k1, k2 = knee_of(hip, ank1), knee_of(hip, ank2)
            up = ((sh[0] - hip[0]) / TORSO, (sh[1] - hip[1]) / TORSO)
            away = (-up[1], up[0]) if -up[1] > 0 else (up[1], -up[0])
            head = (sh[0] + (up[0] * 4.6 + away[0] * 1.4) * K, sh[1] + (up[1] * 4.6 + away[1] * 1.4) * K)
            arms = pl([sh, (hand[0] - .6, hand[1] + 1)]) + pl([(sh[0] + 1.2, sh[1] + .4), (hand[0] + .8, hand[1] + 1)])
            body = pl([sh, hip])
            legs = pl([hip, k1, ank1, (f1[0] + .3, f1[1] - .6)]) + pl([hip, k2, ank2, (f2[0] + .3, f2[1] - .6)])
            holds = lump(hand, True) + lump(P(*W(.66)), True) + lump(f1, False) + lump(f2, False)
            p.extra.append(
                f'<g class="vig__climb"><path class="plate__dot" d="{holds}"/>'
                f'<path class="plate__halo vig__climb-halo" d="{arms}{body}{legs}"/>'
                f'<circle class="plate__paper" cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="{HEAD_R + 1.2:.1f}"/>'
                f'<circle class="plate__dot" cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="{HEAD_R:.1f}"/>'
                f'<path class="vig__climb-torso" d="{body}"/><path class="vig__climb-limb" d="{arms}{legs}"/></g>')
            writing(P, 1, .14, .84)
        else:
            # the right page: the topo. Holds, the line dotted, start and top bars
            route = [(.2, .12), (.34, .3), (.28, .48), (.44, .62), (.62, .7), (.7, .88)]
            pts = [P(u, t) for u, t in route]
            alt = P(.56, .44)                            # the hold the better line uses
            for (x, y) in pts + [alt]:
                rr = p.rng.uniform(3.5, 5); e = ellipse(x, y, rr, rr * .6, 0, 360, 10)
                p.o["paper"].append(poly_d(e))
                p.o["hatch"].append(p.hatch(e, 45, 1.1, minlen=1))
                p.o["line"].append(poly_d(e))
            def dotted(a, b):
                n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 6)
                return "".join(line_d(lerp(a, b, (k + .15) / n), lerp(a, b, (k + .55) / n)) for k in range(1, n - 1))
            d = "".join(dotted(pts[i], pts[i + 1]) for i in range(5))
            p.extra.append(f'<path class="eng eng--3" d="{d}"/>')
            # the move that goes wrong, struck once in the specimen ink
            p.o["weakline"].append(p.ink([pts[2], lerp(pts[2], pts[3], .5), pts[3]], .3, 5, 10) + p.ink([pts[3], pts[4]], .3, 5, 10))
            # the better line, once in the target ink
            p.o["rope"].append(smooth([pts[1], lerp(pts[1], alt, .5), alt]) + smooth([alt, lerp(alt, pts[4], .5), pts[4]]))
            p.extra.append(f'<path class="eng eng--3" d="{line_d((pts[0][0] - 8, pts[0][1] + 7), (pts[0][0] + 8, pts[0][1] + 7))}'
                           f'{line_d((pts[5][0] - 6, pts[5][1] - 8), (pts[5][0] + 6, pts[5][1] - 8))}"/>')
    # the chalk brush, lying across the right page
    a, b, w = (372, 200), (474, 181), 3.6
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
    def at(t, o): return (a[0] + (b[0] - a[0]) * t + nx * o, a[1] + (b[1] - a[1]) * t + ny * o)
    handle = [at(0, -w * .7), at(.68, -w), at(.68, w), at(0, w * .7)]
    head = [at(.68, -w - 3), at(1, -w - 3), at(1, w + 2), at(.68, w + 2)]
    bristle = [at(.7, w + 2), at(.98, w + 2), at(.98, w + 8), at(.7, w + 8)]
    p.o["shadow"].append(p.hatch([at(0, w + 1), at(1, w + 9), at(1, w + 13), at(0, w + 5)], math.degrees(ang), 1.8))
    p.solid(handle, math.degrees(ang), 2.4, keep=lambda x, y: (x - a[0]) * nx + (y - a[1]) * ny > 0)
    p.solid(head, math.degrees(ang) + 90, 2.0)
    p.o["paper"].append(poly_d(bristle))
    p.o["hatch"].append(p.hatch(bristle, math.degrees(ang) + 90, 1.1))
    return p.svg()


# ---------------------------------------------------------------- the overgrip note's spot engravings
# Labelled in the plates' hand (Marck Script, like the forearm and pulley
# plates' notes), both languages in the drawing: label() writes an EN and a
# RU <text>, and the page's [data-l] rule shows one. One gesture in each ink:
# amber the habit, green the fix; the labels take the text-safe shades.
def label(p, x, y, en, ru, tone="", anchor="start", lead=None):
    """A hand-written note at (x, y), lines split on '|', with an optional
    leader (a list of points) drawn as a hairline under it."""
    from html import escape
    cls = "vig__hand" + (f" vig__hand--{tone}" if tone else "")
    def T(lang, txt):
        spans = "".join(f'<tspan x="{f(x)}" dy="{0 if k == 0 else 22}">{escape(t)}</tspan>'
                        for k, t in enumerate(txt.split("|")))
        return f'<text class="{cls}" data-l="{lang}" x="{f(x)}" y="{f(y)}" text-anchor="{anchor}">{spans}</text>'
    if lead:
        p.extra.append(f'<path class="vig__lead" d="M' + "L".join(f"{f(a)} {f(b)}" for a, b in lead) + '"/>')
    p.extra.append(T("en", en) + T("ru", ru))
    # clear the ruled ground behind the note (the longer language's width,
    # at Marck Script's ~9.2 units a letter at 20), so no rule runs between words
    rows = max(len(en.split("|")), len(ru.split("|")))
    w = max(len(t) for t in en.split("|") + ru.split("|")) * 9.2 + 8
    x0 = {"start": x - 6, "middle": x - w / 2, "end": x - w}[anchor]
    bx0, bx1, by0, by1 = x0, x0 + w, y - 17, y + 6 + 22 * (rows - 1)
    for k in ("sky", "alt"):
        out = []
        for d in p.o[k]:
            m = re.fullmatch(r"M(\d+) (\d+)H(\d+)", d)
            if not m: out.append(d); continue
            a, yy, b = map(int, m.groups())
            if not (by0 <= yy <= by1) or b <= bx0 or a >= bx1: out.append(d); continue
            if a + least() < bx0 - 4 - rag(yy, 0): out.append(f"M{a} {yy}H{int(bx0 - 4 - rag(yy, 0))}")
            if b - least() > bx1 + 4 + rag(yy, 1): out.append(f"M{int(bx1 + 4 + rag(yy, 1))} {yy}H{b}")
        p.o[k] = out


def grip_trace():
    """The pump: grip force over a minute on the wall, as an engraved trace.
    The amber line goes up and never lets go; the green squeezes just past
    the dashed slip line (what the hold needs) and opens between moves, each
    opening hatched lightly: the window when blood gets back in. The plot
    stops short of the right edge, and the notes stand at the line ends."""
    p = Plate(600, 190, 5)
    p.ruled(6, 184, p.vignette(300, 95, 330, 110, .45))
    X0, X1, BASE, SLIP, HIGH = 46, 395, 170, 96, 38
    p.o["line"].append(line_d((X0, BASE), (X1 + 10, BASE)) + line_d((X0, BASE), (X0, 10)))
    p.o["eng1"].append("".join(line_d((x, BASE), (x, BASE + (7 if k % 5 == 0 else 4)))
                               for k, x in enumerate(range(X0, X1 + 10, 10))))
    p.o["eng1"].append("".join(line_d((x, SLIP), (x + 6, SLIP)) for x in range(X0 + 4, X1 + 4, 11)))
    amber, x = [(X0, BASE), (X0 + 12, HIGH + 6)], X0 + 12
    while x < X1:
        x += 9; amber.append((min(x, X1), HIGH + p.rng.uniform(-3, 4)))
    p.o["weakline"].append(smooth(amber))
    green, x, rests = [(X0, BASE)], X0, []
    for k in range(6):
        on = 40 + p.rng.uniform(-4, 5)
        top = SLIP - 14 + p.rng.uniform(-3, 3)
        green += [(x + 7, top + 4), (x + on * .5, top), (x + on - 7, top + 3)]
        x += on
        g0 = x
        green += [(x + 5, BASE - 8), (x + 12, BASE - 8)]
        x += 18
        rests.append((g0 + 2, x - 2))
    p.o["rope"].append(smooth(green[:-1] + [(min(x, X1), BASE - 8)]))
    for a, b in rests:
        if b > X1: break
        p.o["faint"].append(p.hatch(rect(a, BASE - 46, b, BASE - 2), 60, 2.6, minlen=2))
    a, b = rests[-1] if rests[-1][1] <= X1 else rests[-2]
    L = X1 + 18
    label(p, L, HIGH + 8, "overgrip", "пережим", "specimen")
    label(p, L, SLIP - 22, "a lighter grip", "лёгкий хват", "target")
    label(p, L, SLIP + 6, "what the hold needs", "что нужно зацепке",
          lead=[(L - 4, SLIP), (X1 + 6, SLIP)])
    label(p, L, BASE - 24, "blood gets back in", "кровь возвращается",
          lead=[(L - 4, BASE - 29), ((a + b) / 2 + 4, BASE - 24)])
    return p.svg()


def traverse():
    """Fear: the Dutch study's setup as a diptych. One wall, one traverse,
    the same eight holds. Left it runs just above the mats and the line is
    calm through four of them (the other four drawn faint, unused); right
    the same holds high on a tall wall, empty wall below, and the line
    wanders and prods: every hold touched, reaches into nothing."""
    p = Plate(600, 300, 13)
    p.ruled(6, 294, p.vignette(300, 150, 330, 155, .4))
    holds_rel = [(0, 6), (34, -4), (62, 8), (96, -2), (122, 10), (150, 0), (178, 9), (206, -3)]
    USED = (0, 2, 4, 7)
    W, top, mat = 224, 14, 272
    def panel(x0, band_y, key, wander):
        wall = rect(x0, top, x0 + W, mat)
        p.o["paper"].append(poly_d(wall))
        p.o["faint"].append(p.hatch(wall, 90, 9.0, minlen=10, keep=lambda x, y: p.rng.random() < .13))
        p.o["line"].append(poly_d(wall))
        p.solid([(x0 - 8, mat + 12), (x0 + W + 8, mat + 12), (x0 + W + 14, mat), (x0 - 2, mat)], 0, 2.6, minlen=4)
        hs = []
        for k, (dx, dy) in enumerate(holds_rel):
            cx, cy = x0 + 10 + dx, band_y + dy
            r = 4 + (k % 3)
            e = ellipse(cx, cy, r, r * .75, 0, 360, 12)
            if wander or k in USED:
                p.o["paper"].append(poly_d(e)); p.o["hatch"].append(p.hatch(e, 40, 1.2, minlen=1)); p.o["line"].append(poly_d(e))
            else:
                p.o["faint"].append(poly_d(e))
            hs.append((cx, cy))
        if not wander:
            u = [hs[k] for k in USED]
            pts = [u[0]]
            for a, b in zip(u, u[1:]):
                pts += [((a[0] + b[0]) / 2, min(a[1], b[1]) - 12), b]
            p.o[key].append(smooth(pts))
        else:
            pts = [hs[0]]
            for k in range(1, 8):
                a, b = hs[k - 1], hs[k]
                pts += [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 10), b]
                if k in (2, 4, 6):            # a prod: out to nothing and back
                    pts += [(b[0] + p.rng.uniform(-6, 6), b[1] - 18), (b[0] + 1, b[1] - 2)]
            p.o[key].append(p.ink(pts, .5, 4, 10))
        return hs
    def climber(hl, hr):
        """The same small climber on each wall, for scale (2026-12-14, Igor:
        the low traverse read as a strip by the floor; a person one body
        off the mats shows it's a big wall). Hands on two holds, feet on two
        small footholds about a body length below."""
        cx, top = (hl[0] + hr[0]) / 2, min(hl[1], hr[1])
        sy = top + 16; hy = sy + 26
        sl, sr = (cx - 5, sy + 1), (cx + 5, sy + 1)
        arms = [(sl, ((sl[0] + hl[0]) / 2 - 4, (sl[1] + hl[1]) / 2), hl),
                (sr, ((sr[0] + hr[0]) / 2 + 4, (sr[1] + hr[1]) / 2), hr)]
        feet = [(cx - 9, hy + 24), (cx + 10, hy + 23)]
        legs = [((cx - 3, hy), (cx - 11, hy + 12), feet[0]), ((cx + 3, hy), (cx + 12, hy + 11), feet[1])]
        for fx, fy in feet:
            e = ellipse(fx, fy + 3, 3.5, 2.6, 0, 360, 10)
            p.o["paper"].append(poly_d(e)); p.o["line"].append(poly_d(e))
        p.person((cx, top + 9), [(cx, sy - 1), (cx + 1, sy + 13), (cx, hy)], arms, legs, r=4.5)
    lo = panel(46, mat - 80, "rope", False)
    hi = panel(330, 44, "weakline", True)
    climber(lo[2], lo[4])
    climber(hi[3], hi[5])
    label(p, 46 + W / 2, 112, "near the mats:|four holds", "у матов:|четыре зацепки", "target", "middle")
    label(p, 330 + W / 2, 168, "high up: every hold,|and reaches into nothing", "высоко: каждая зацепка|и движения в пустоту", "specimen", "middle")
    return p.svg()


def _capsule(a, b, r, n=10):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = [(a[0] + r * math.cos(ang + math.pi / 2 + math.pi * k / n), a[1] + r * math.sin(ang + math.pi / 2 + math.pi * k / n)) for k in range(n + 1)]
    pts += [(b[0] + r * math.cos(ang - math.pi / 2 + math.pi * k / n), b[1] + r * math.sin(ang - math.pi / 2 + math.pi * k / n)) for k in range(n + 1)]
    return pts


def _bone(p, a, b, r, spacing):
    """One part of the hand as an outlined capsule, hatched on its lower
    side, painted over whatever was drawn before it (so the parts nearer
    the eye cover the ones behind)."""
    c = _capsule(a, b, r)
    nx, ny = -(b[1] - a[1]), (b[0] - a[0]); L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
    if ny < 0: nx, ny = -nx, -ny
    h = p.hatch(c, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90, spacing, minlen=2,
                keep=lambda x, y: (x - a[0]) * nx + (y - a[1]) * ny > -r * .1)
    p.extra.append(f'<path class="plate__paper" d="{poly_d(c)}"/><path class="eng eng--2" d="{h}"/><path class="eng eng--3" d="{poly_d(c)}"/>')


def crimp_open():
    """The cost: a crimp and an open hand on the same small edge, side by
    side and facing the same way, each finger side-on on an edge that juts
    from a wall face, the forearm hanging below. Left the full crimp: the
    middle joint folded up into a tent, the last joint bent back flat on the
    edge, the thumb locked over the nail, the base of the finger (where A2
    sits) ringed in amber. Right the open hand draped over the edge, the same
    place ringed in green. The hands are the 2026-12-13 drawing (the angles
    Igor approved), scaled by S about the edge; the notes stand above."""
    S, Y0 = 1.3, 112
    p = Plate(600, 290, 17)
    p.ruled(6, 284, p.vignette(300, 160, 330, 140, .45))
    def panel(wx, crimp):
        # local frame: the 250-high drawing the hands were made in, wall face at x 268, edge at y 130
        M = lambda q: (wx + S * (q[0] - 268), Y0 + S * (q[1] - 130))
        face = [M((263, 130 - Y0 / S)), M((281, 130 - Y0 / S)), M((281, 130 + 250 / S)), M((263, 130 + 250 / S))]
        p.solid(face, 90, 2.2)
        cr = [(263, 130), (243, 130), (240, 133), (242, 138), (255, 146), (263, 152)]
        p.solid([M(q) for q in cr], 30, 1.4, minlen=2)
        if crimp:
            wrist, mcp, pip, dip, tip = (206, 192), (214, 144), (226, 109), (243, 119), (258, 124)
        else:
            # open hand (2026-12-14, after the motion-capture numbers: PIP
            # bent ~40 degrees, not a hump): a long, nearly straight finger
            # reaching up and out from a hand that hangs back off the wall,
            # the last joint curled just enough to lay the pad on the edge
            wrist, mcp, pip, dip, tip = (193, 196), (205, 152), (222, 127), (240, 122), (255, 127)
        _bone(p, M((194, 300)), M(wrist), 15 * S, 3.4)
        _bone(p, M(wrist), M(mcp), 11 * S, 3.0)
        _bone(p, M(mcp), M(pip), 6.2 * S, 2.2)
        _bone(p, M(pip), M(dip), 5.6 * S, 2.2)
        _bone(p, M(dip), M(tip), 5.0 * S, 2.2)
        a2 = M(((mcp[0] + pip[0]) / 2, (mcp[1] + pip[1]) / 2))
        if crimp:                              # the thumb, nearest the eye, drawn last
            _bone(p, M((212, 178)), M((228, 148)), 7 * S, 2.6)
            _bone(p, M((228, 148)), M((247, 119)), 6 * S, 2.6)
        ring = smooth(ellipse(*a2, 15, 15, 0, 360, 24))
        p.extra.append(f'<path class="{"vig__weakline" if crimp else "plate__rope"}" d="{ring}"/>')
        return a2
    r1 = panel(250, True)
    r2 = panel(520, False)
    label(p, r1[0] - 34, 24, "crimp:|A2 takes the load", "закрытый хват:|A2 под нагрузкой", "specimen", "middle",
          lead=[(r1[0] - 12, 56), (r1[0], r1[1] - 17)])
    label(p, r2[0] - 34, 24, "open hand:|less on A2", "открытый хват:|A2 легче", "target", "middle",
          lead=[(r2[0] - 12, 56), (r2[0], r2[1] - 17)])
    return p.svg()


def _clear(p, bx0, bx1, by0, by1):
    """Cut the ruled ground out of a box, so no rule runs between a note's words."""
    for k in ("sky", "alt"):
        out = []
        for d in p.o[k]:
            m = re.fullmatch(r"M(\d+) (\d+)H(\d+)", d)
            if not m: out.append(d); continue
            a, yy, b = map(int, m.groups())
            if not (by0 <= yy <= by1) or b <= bx0 or a >= bx1: out.append(d); continue
            if a + least() < bx0 - 4 - rag(yy, 0): out.append(f"M{a} {yy}H{int(bx0 - 4 - rag(yy, 0))}")
            if b - least() > bx1 + 4 + rag(yy, 1): out.append(f"M{int(bx1 + 4 + rag(yy, 1))} {yy}H{b}")
        p.o[k] = out


def note(p, x, y, rows, anchor="start", leads=()):
    """A two-level note for the forearm plate: rows of (size, tone, en, ru),
    each line a name (large) or what it does (small), in the plates' hand,
    with any `FDS`/`FDP` set in the page's mono so it can't read as JDS.
    leads: hairlines (lists of points) from the note to what it names."""
    from html import escape
    for lead in leads:
        p.extra.append('<path class="vig__lead" d="M' + "L".join(f"{f(a)} {f(b)}" for a, b in lead) + '"/>')
    def spans(txt):
        return re.sub(r"\b(FD[SP]|A\d|C\d–C\d)\b", r'<tspan class="vig__abbr">\1</tspan>', escape(txt))
    gap = {"name": 33, "says": 28}
    for lang in ("en", "ru"):
        out, yy = [], y
        for k, (size, tone, en, ru) in enumerate(rows):
            if k: yy += gap[size]
            cls = f"vig__hand vig__hand--{size}" + (f" vig__hand--{tone}" if tone else "")
            out.append(f'<text class="{cls}" data-l="{lang}" x="{f(x)}" y="{f(yy)}" text-anchor="{anchor}">{spans(en if lang == "en" else ru)}</text>')
        p.extra.append("".join(out))
    per = {"name": 13.2, "says": 10.6}
    w = max(len(r[2 if i == 0 else 3]) * per[r[0]] for r in rows for i in (0, 1)) + 10
    x0 = {"start": x - 8, "middle": x - w / 2, "end": x - w}[anchor]
    _clear(p, x0, x0 + w, y - 26, y + 9 + sum(gap[r[0]] for r in rows[1:]))


def forearm():
    """Fig. 1 of /notes/overgrip/, the two finger flexors: Igor's forearm
    plate (a PNG with its notes drawn in) redrawn as an inline engraving, so
    the notes are real text: sharp at any size, in the page's language and
    theme, and readable in the full-screen view. Same composition: the elbow
    on the left, the hand on the right, palm side to us. FDS on top, hatched
    in ink; FDP under it in green, from belly to fingertip; both bundles
    through the carpal tunnel; at each finger FDS forks and stops at the
    middle joint while FDP runs on to the tip. The inner elbow, where FDS
    starts and where the note's elbow trouble begins, is the one amber mark.
    The notes run in the order the force travels, elbow to fingertip, each
    beside what it names: plain name large, what it does small, the Latin
    initials in mono."""
    p = Plate(930, 460, 29)
    p.ruled(6, 454, p.vignette(465, 230, 520, 250, .4))
    rng = p.rng
    E = (78, 336)                                   # the inner elbow
    # the arm: forearm into the palm, the thumb up and out
    top = [(-4, 122), (150, 134), (330, 158), (520, 184), (560, 186)]
    thumb = [(560, 186), (612, 150), (652, 108), (672, 100), (684, 112), (676, 130), (632, 178), (690, 184)]
    bot = [(690, 268), (640, 280), (580, 278), (520, 264), (330, 294), (150, 328), E, (40, 330), (-4, 322)]
    arm = top + thumb + bot
    p.o["paper"].append(poly_d(arm))
    p.o["line"].append(p.ink(top + thumb, .5, 10, 40) + p.ink(bot, .5, 10, 40))
    p.o["faint"].append(p.ink([(586, 184), (640, 140), (664, 116)], .4, 8, 30))   # the thumb's crease

    # four fingers, palm side to us, stacked as in Igor's plate
    FY, FR = (195, 215, 235, 255), 9.2
    TIP = (862, 884, 872, 838)
    joints = []
    for fy, tx in zip(FY, TIP):
        L = tx - 700
        cap = _capsule((700, fy), (tx, fy), FR)
        p.o["paper"].append(poly_d(cap))
        # open at the palm end, so the fingers grow out of the hand
        edge = [(690, fy - FR), (tx, fy - FR)] + [(tx + FR * math.sin(math.pi * k / 10), fy - FR * math.cos(math.pi * k / 10)) for k in range(1, 10)] + [(tx, fy + FR), (690, fy + FR)]
        p.o["line"].append("M" + "L".join(f"{f(x)} {f(y)}" for x, y in edge))
        pip, dip = 700 + L * .46, 700 + L * .76
        p.o["eng1"].append(line_d((pip, fy - FR + 2), (pip, fy + FR - 2)) + line_d((dip, fy - FR + 3), (dip, fy + FR - 3)))
        joints.append((fy, pip, dip, tx))

    # FDP: the deep flexor, under FDS, green from belly to tip
    fdp = [(128, 328), (220, 300), (330, 268), (430, 248), (430, 238), (330, 244), (220, 268), (150, 306)]
    p.extra.append(f'<path class="plate__paper" d="{poly_d(fdp)}"/>'
                   f'<path class="vig__tgthatch" d="{p.hatch(fdp, -12, 3.2, minlen=4)}"/>'
                   f'<path class="vig__tgtline" d="{p.ink(fdp + [fdp[0]], .3, 8, 30)}"/>')
    # FDS: the shallow flexor, on top, from the inner elbow
    fds = [E, (120, 270), (190, 214), (270, 190), (360, 194), (430, 212), (430, 226), (330, 246), (220, 278), (130, 318)]
    p.extra.append(f'<path class="plate__paper" d="{poly_d(fds)}"/>'
                   f'<path class="eng eng--2" d="{p.hatch(fds, -14, 3.0, minlen=4)}"/>'
                   f'<path class="eng eng--3" d="{p.ink(fds + [fds[0]], .3, 8, 30)}"/>')
    # the origin at the inner elbow: one amber mark
    o = ellipse(E[0] + 2, E[1] - 4, 15, 11, 0, 360, 10, -20)
    p.extra.append(f'<path class="plate__paper" d="{poly_d(o)}"/>'
                   f'<path class="vig__weak" d="{p.hatch(o, 50, 2.4, minlen=2)}"/>'
                   f'<path class="vig__weakline" d="{poly_d(o)}"/>')

    # the tendons: out of the bellies, through the tunnel, along the fingers
    TX0, TX1 = 532, 560                              # the carpal tunnel
    ink_d, grn_d, dots_k, dots_g = [], [], [], []
    for k, (fy, pip, dip, tx) in enumerate(joints):
        s = (k - 1.5) * 4
        # FDS: ink, to the middle joint, forking round FDP
        ty = 203 + k * 12                         # each finger's pair, side by side in the tunnel
        a = [(430, 216 + s * .5), (490, 210 + k * 7), (TX0, ty), (TX1, ty), (640, fy + 3), (700, fy + 3), (pip - 22, fy + 3)]
        ink_d.append(smooth(a))
        ink_d.append(f"M{f(pip - 22)} {f(fy + 3)}Q{f(pip - 10)} {f(fy - 5)} {f(pip + 8)} {f(fy - 5)}")
        ink_d.append(f"M{f(pip - 22)} {f(fy + 3)}Q{f(pip - 10)} {f(fy + 5)} {f(pip + 8)} {f(fy + 5)}")
        dots_k += [(pip + 8, fy - 5), (pip + 8, fy + 5)]
        # FDP: green, all the way to the last bone
        g = [(430, 243 + s * .5), (490, 232 + k * 5), (TX0, ty + 5), (TX1, ty + 5), (640, fy + 1), (700, fy), (tx - 10, fy)]
        grn_d.append(smooth(g))
        dots_g.append((tx - 10, fy))
    p.extra.append(f'<path class="vig__tendon" d="{"".join(ink_d)}"/>')
    p.extra.append(f'<path class="vig__tgtline vig__tgtline--tendon" d="{"".join(grn_d)}"/>')
    p.extra.append("".join(f'<circle class="vig__tendot" cx="{f(x)}" cy="{f(y)}" r="2.4"/>' for x, y in dots_k))
    p.extra.append("".join(f'<circle class="vig__tgtdot" cx="{f(x)}" cy="{f(y)}" r="2.8"/>' for x, y in dots_g))
    # the tunnel: a sleeve the tendons pass through (hatched over them)
    tun = rect(TX0, 196, TX1, 252)
    p.extra.append(f'<path class="vig__sleeve" d="{poly_d(tun)}"/>'
                   f'<path class="eng eng--1" d="{p.hatch(tun, 90, 4.2, minlen=4)}"/>'
                   f'<path class="eng eng--3" d="{poly_d(tun)}"/>')

    # the notes, in the order the force travels
    note(p, 30, 418, [("name", "specimen", "inner elbow", "локоть"),
                      ("says", "specimen", "FDS starts here", "здесь начинается FDS")],
         leads=[[(E[0], E[1] + 14), (E[0] - 14, 392)]])
    note(p, 118, 52, [("name", "", "shallow flexor · FDS", "поверхностный сгибатель · FDS"),
                      ("says", "", "on top: bends the middle joints", "сверху: сгибает средние фаланги")],
         leads=[[(250, 94), (262, 204)]])
    note(p, 300, 352, [("name", "target", "deep flexor · FDP", "глубокий сгибатель · FDP"),
                       ("says", "target", "underneath: bends the fingertips", "под FDS: сгибает кончики пальцев")],
         leads=[[(318, 324), (312, 266)]])
    note(p, 548, 116, [("name", "", "carpal tunnel", "запястный канал"),
                       ("says", "", "both tendons pass through", "тут проходят оба сухожилия")],
         anchor="end", leads=[[(536, 152), (542, 196)]])
    fy, pip, dip, tx = joints[-1]
    note(p, 912, 322, [("says", "", "FDS stops at the middle joint", "FDS — до средней фаланги"),
                       ("says", "target", "FDP runs on to the fingertip", "FDP — до самого кончика")],
         anchor="end", leads=[[(pip + 8, fy + 14), (pip + 4, 300)]])
    return p.svg()


def pulleys():
    """Fig. 5 of /notes/overgrip/, the pulleys of one finger: Igor's pulley
    plate (a PNG with its notes drawn in) redrawn as an inline engraving, as
    the forearm was. A finger from the side, fingertip right, palm side down:
    the bones above, the two tendons along the palm side, held to the bone by
    the rings A1-A5 (A2 and A4, the ones that take the most load, in amber)
    with the thin crossed bands C1-C3 between them. FDS (ink) splits under
    the end of A2 and lets FDP (green) through, then ends on the middle bone;
    FDP runs on to the last bone. The tendon notes sit at the left end, where
    the tendons run clear of the bone; the ring names sit under their rings."""
    p = Plate(1000, 450, 31)
    p.ruled(6, 444, p.vignette(500, 215, 560, 240, .4))
    def bone(x0, x1, t0, t1, bot, tip=False):
        m0, m1 = (t0 + bot) / 2, (t1 + bot) / 2
        top = [(x0 + 10, t0 - 3), ((x0 + x1) / 2, (t0 + t1) / 2 + 3), (x1 - 10, t1 - 2)]
        if tip:
            right = [(x1 - 6, t1 - 1), (x1, m1 - 6), (x1 + 2, m1), (x1, m1 + 8), (x1 - 8, bot)]
        else:
            right = [(x1 - 4, t1), (x1 + 2, m1 - 4), (x1 + 3, m1 + 4), (x1 - 4, bot + 1)]
        poly = [(x0 + 4, t0), *top, *right, ((x0 + x1) / 2, bot - 4), (x0 + 6, bot + 1), (x0 - 2, m0 + 6), (x0 - 3, m0 - 6)]
        p.solid(poly, 78, 4.4, hatch="faint", minlen=3, keep=lambda x, y: y > (t0 + bot) / 2 + 4)
    bone(90, 205, 126, 132, 212)                    # the metacarpal's head
    bone(220, 515, 130, 146, 212)                   # the first phalanx
    bone(530, 728, 148, 158, 210)                   # the middle one
    bone(742, 858, 160, 170, 206, tip=True)         # the last
    for x0, x1, y0, y1 in ((205, 220, 150, 205), (515, 530, 160, 205), (728, 742, 165, 202)):   # joint lines
        p.o["eng1"].append(line_d(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)))

    # the tendons: FDP next to the bone, FDS outside it; FDS splits at the end
    # of A2, FDP passes through and runs on to the last bone
    SPLIT = 478
    fdp = [(-4, 221), (200, 221), (SPLIT - 30, 222), (SPLIT + 30, 229), (560, 232), (700, 226), (760, 214), (792, 207)]
    p.extra.append(f'<path class="vig__tgtline vig__tgtline--tendon" d="{smooth(fdp)}"/>')
    fds = [(-4, 234), (200, 234), (SPLIT, 234)]
    slip_a = [(SPLIT, 234), (SPLIT + 26, 226), (530, 217), (560, 212), (586, 211)]
    slip_b = [(SPLIT, 234), (SPLIT + 24, 238), (530, 236), (560, 222), (586, 214)]
    p.extra.append(f'<path class="vig__tendon vig__tendon--thick" d="{smooth(fds)}"/>'
                   f'<path class="vig__tendon" d="{smooth(slip_a)}{smooth(slip_b)}"/>')
    p.extra.append(f'<circle class="vig__tendot" cx="586" cy="212" r="3"/><circle class="vig__tgtdot" cx="792" cy="207" r="3.2"/>')

    # the rings and the crossed bands, over the tendons
    def ring(x0, x1, hot):
        r = rect(x0, 206, x1, 244)
        if hot:
            p.extra.append(f'<path class="vig__sleeve" d="{poly_d(r)}"/><path class="vig__weak" d="{p.hatch(r, 90, 3.0, minlen=4)}"/><path class="vig__weakline" d="{poly_d(r)}"/>')
        else:
            p.extra.append(f'<path class="vig__sleeve" d="{poly_d(r)}"/><path class="eng eng--1" d="{p.hatch(r, 90, 3.6, minlen=4)}"/><path class="eng eng--3" d="{poly_d(r)}"/>')
    RINGS = [("A1", 190, 232, False), ("A2", 262, 470, True), ("A3", 512, 540, False), ("A4", 596, 690, True), ("A5", 724, 748, False)]
    for _, x0, x1, hot in RINGS:
        ring(x0, x1, hot)
    cross = "".join(line_d((a + 3, 210), (b - 3, 240)) + line_d((a + 3, 240), (b - 3, 210)) for a, b in ((472, 510), (542, 594), (692, 722)))
    p.extra.append(f'<path class="eng eng--2" d="{cross}"/>')

    # the notes
    for name, x0, x1, hot in RINGS:
        cx = (x0 + x1) / 2
        note(p, cx, 296, [("name", "specimen" if hot else "", name, name)], anchor="middle",
             leads=[[(cx, 250), (cx, 270)]])
    note(p, 20, 70, [("name", "target", "FDP tendon", "сухожилие FDP"),
                     ("says", "target", "passes through FDS, on to the fingertip", "проходит сквозь FDS до кончика")],
         leads=[[(52, 106), (52, 216)]])
    note(p, 20, 330, [("name", "", "FDS tendon", "сухожилие FDS"),
                      ("says", "", "splits, and ends on the middle bone", "раздваивается, крепится к средней фаланге")],
         leads=[[(52, 302), (52, 240)]])
    note(p, 260, 410, [("says", "specimen", "A2 and A4 take the most load", "A2 и A4 нагружены сильнее всех")])
    note(p, 690, 400, [("says", "", "thin cross bands:", "тонкие крестообразные"),
                       ("says", "", "cruciate pulleys C1–C3", "связки C1–C3")],
         leads=[[(707, 244), (707, 376)]])
    return p.svg()


# ---------------------------------------------------------------- the chess notes
# A board seen from above, as a chess book prints it: flat Staunton figures
# drawn here in a 44-unit square (no chess font), the dark squares hatched.
# Each piece is a body and the few lines cut into it.
FLAT = {
    "P": ("M22 8.4A5.6 5.6 0 0 1 25.4 18.5C29 20.3 30.8 23.6 30.1 27.6C33 29.6 34.6 33 34.6 38H9.4C9.4 33 11 29.6 13.9 27.6C13.2 23.6 15 20.3 18.6 18.5A5.6 5.6 0 0 1 22 8.4Z", ""),
    "R": ("M11 9H16V12.6H19.6V9H24.4V12.6H28V9H33V17L29.4 20V30L33 33.4V38H11V33.4L14.6 30V20L11 17Z", "M11.4 17H32.6M14.6 20.4H29.4M14.6 29.8H29.4M11.4 33.4H32.6"),
    "N": ("M14.4 38C14.4 30.4 17.4 27.2 20.8 23.6C22 22.2 22.4 20.8 22.2 19.2C19.8 21.2 17.6 21.6 15.6 22.4L12.4 25.4C10.6 26.6 8.2 24.8 8.6 22.4C9 20 12 17.6 13 14.6C13.6 12.8 14.6 11.6 16 10.8L15.8 6L19.8 9L22.6 5.8L24 9.4C31.8 11.2 35.4 18.6 35.4 28V38Z", "M16.6 14.6L18 14.2M11.4 22.6L12 22M26 12.4C30.4 15.4 32.2 21 32.2 28V35"),
    "B": ("M22 4.6A2.6 2.6 0 0 1 23.8 9.2C28.8 13 31.2 17 31.2 21.4C31.2 24.4 29.8 26.6 27.8 28L28.8 32H30C33 32.6 34.6 34.6 35 38H9C9.4 34.6 11 32.6 14 32H15.2L16.2 28C14.2 26.6 12.8 24.4 12.8 21.4C12.8 17 15.2 13 20.2 9.2A2.6 2.6 0 0 1 22 4.6Z", "M22 15V23M18 19H26M16.4 28H27.6M15.2 32H28.8"),
    "Q": ("M6.6 11.4A2.1 2.1 0 1 1 9.4 13.2L15.4 21.4L14.6 10.4A2.1 2.1 0 1 1 17 10.2L22 20L27 10.2A2.1 2.1 0 1 1 29.4 10.4L28.6 21.4L34.6 13.2A2.1 2.1 0 1 1 37.4 11.4L31.6 29.4C32.8 31 33.4 34 33.4 38H10.6C10.6 34 11.2 31 12.4 29.4Z", "M12.4 29.4C18 27.8 26 27.8 31.6 29.4M11.4 33.6C18 32 26 32 32.6 33.6"),
    "K": ("M20.6 4H23.4V6.8H26.2V9.6H23.4V13.2C24.6 14.2 25.2 15.6 25 17.2C28.4 13.6 34 13.4 36.2 16.8C38.2 20.2 36.4 24.6 31.8 28.6C33 30.6 33.4 34 33.4 38H10.6C10.6 34 11 30.6 12.2 28.6C7.6 24.6 5.8 20.2 7.8 16.8C10 13.4 15.6 13.6 19 17.2C18.8 15.6 19.4 14.2 20.6 13.2V9.6H17.8V6.8H20.6Z", "M22 27C21.6 22.6 20.6 19.6 19 17.2M22 27C22.4 22.6 23.4 19.6 25 17.2M12.2 28.6C18 26.8 26 26.8 31.8 28.6M11.2 33.2C18 31.6 26 31.6 32.8 33.2"),
}


def flat_piece(kind, x, y, s, white):
    body, cut = FLAT[kind]
    return (f'<g class="piece piece--flat piece--{"w" if white else "b"}" transform="translate({x:.1f} {y:.1f}) scale({s / 44:.3f})">'
            f'<path class="piece__body" d="{body}"/><path class="piece__line" d="{body}"/>'
            + (f'<path class="piece__cut" d="{cut}"/>' if cut else "") + '</g>')


def flat_board(p, x0, y0, s, board, ranks=(0, 8), coords=True, flip=False):
    """The board's squares, frame and pieces, White at the bottom (Black with
    flip). board is tools/notes/mate.py's dict of (file, rank) -> piece; ranks
    crops it. Returns at(square name), the square's centre."""
    lo, hi = ranks
    X = lambda fl: x0 + (7 - fl if flip else fl) * s
    Y = lambda rk: y0 + (rk - lo if flip else hi - 1 - rk) * s
    W, H = 8 * s, (hi - lo) * s
    p.o["paper"].append(poly_d(rect(x0, y0, x0 + W, y0 + H)))
    for rk in range(lo, hi):
        for fl in range(8):
            if (fl + rk) % 2 == 0:
                p.o["hatch"].append(p.hatch(rect(X(fl), Y(rk), X(fl) + s, Y(rk) + s), 45, s / 11, minlen=2, bow=.5))
    p.o["line"].append(poly_d(rect(x0, y0, x0 + W, y0 + H)) + poly_d(rect(x0 - 4, y0 - 4, x0 + W + 4, y0 + H + 4)))
    if coords:
        for fl in range(8):
            p.extra.append(f'<text class="vig__coord" x="{f(X(fl) + s / 2)}" y="{f(y0 + H + 22)}" text-anchor="middle">{"abcdefgh"[fl]}</text>')
        for rk in range(lo, hi):
            p.extra.append(f'<text class="vig__coord" x="{f(x0 - 12)}" y="{f(Y(rk) + s / 2 + 5)}" text-anchor="end">{rk + 1}</text>')
    for (fl, rk), k in sorted(board.items()):
        if lo <= rk < hi:
            p.mid.append(flat_piece(k.upper(), X(fl) + s * .04, Y(rk) + s * .03, s * .92, k.isupper()))
    return lambda n: (X(ord(n[0]) - 97) + s / 2, Y(int(n[1]) - 1) + s / 2)


def _path_arrow(p, pts, tone, s, trim=.36, home=0):
    """A piece's way across the board, under the pieces: a stroke through
    the squares it stopped on (a dot on each), with an open head short of the
    last one. home bows the last leg, for a piece that goes back the way it
    came."""
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    L = math.hypot(bx - ax, by - ay)
    end = (bx - (bx - ax) / L * s * trim, by - (by - ay) / L * s * trim)
    run = pts[:-1] + [end]
    a = math.atan2(by - ay, bx - ax)
    if home:
        nx, ny = -math.sin(a) * home, math.cos(a) * home
        end = (end[0] + nx * .45, end[1] + ny * .45)
        c = ((ax + bx) / 2 + nx, (ay + by) / 2 + ny)
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts[:-1]) + f"Q{c[0]:.1f} {c[1]:.1f} {end[0]:.1f} {end[1]:.1f}"
        a = math.atan2(end[1] - c[1], end[0] - c[0])
    else:
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in run)
    head = "".join(f"M{end[0]:.1f} {end[1]:.1f}L{end[0] - 12 * math.cos(a + t):.1f} {end[1] - 12 * math.sin(a + t):.1f}" for t in (-.5, .5))
    dots = "".join(f'<circle class="vig__way-dot vig__way-dot--{tone}" cx="{x:.1f}" cy="{y:.1f}" r="4.4"/>' for x, y in pts[:-1] if (x, y) != pts[-1])
    p.mid.insert(0, f'<path class="vig__way-halo" d="{d}{head}"/><path class="vig__way vig__way--{tone}" d="{d}{head}"/>{dots}')


# Fig. 1 of /notes/calculation/: our own position with the study's idea in
# it, a familiar smothered mate in five and a quicker mate in three.
# tests/test_chess_notes.py proves both with tools/notes/mate.py.
TRAP = "3r2k1/pp4pp/n7/1q1p2N1/8/1P1P4/PB2QPPP/6K1 w"
TRAP_FIVE = "e2e6 g8h8 g5f7 h8g8 f7h6 g8h8 e6g8 d8g8 h6f7"
TRAP_THREE = "e2e6 g8h8 e6h6 d8d7 h6h7"


def _position(line=""):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "notes"))
    import mate
    b, _ = mate.parse(TRAP)
    for m in line.split():
        b = mate.play(b, (mate.sq(m[:2]), mate.sq(m[2:])))
    return b


def _trap(line="", way=(), tone="", seed=7):
    p = Plate(520, 520, seed)
    at = flat_board(p, 42, 12, 58, _position(line))
    if way:
        _path_arrow(p, [at(n) for n in way], tone, 58)
    return p.svg()


def trap():
    """White to play: the question, with nothing given away."""
    return _trap()


def trap_five():
    """The familiar mate, at the end: the knight's way round, in amber."""
    p = Plate(520, 520, 8)
    at = flat_board(p, 42, 12, 58, _position(TRAP_FIVE))
    # out to f7 and h6, then back: the way home bows under the way out
    _path_arrow(p, [at(n) for n in ("g5", "f7", "h6", "f7")], "specimen", 58, .5, home=-34)
    return p.svg()


def trap_three():
    """The quicker mate, at the end: the queen's way, in green."""
    return _trap(TRAP_THREE, ("e2", "e6", "h6", "h7"), "target", 9)


def trap_corner():
    """The shelf's plate: the top half of the same board."""
    p = Plate(800, 408, 10)
    flat_board(p, 8, 8, 98, _position(), ranks=(4, 8), coords=False)
    return p.svg()


# the move from TRAP, and how many legal replies it leaves Black
TREE_CHECK, TREE_QUIET = ("e2e6", 2), ("g5f3", 31)


def tree():
    """Fig. 2: why forcing moves come first, counted on Fig. 1's position
    (TREE_CHECK, TREE_QUIET; test_chess_notes.py proves both). The check
    leaves two replies: one loses at once and is dropped (amber), one is
    followed until nothing is forced (green). The quiet move leaves
    thirty-one, drawn as thirty-one."""
    p = Plate(600, 330, 12)
    p.ruled(6, 324, p.vignette(300, 165, 330, 190, .34))
    def node(x, y, r=4.2, cls="plate__dot"):
        p.extra.append(f'<circle class="{cls}" cx="{f(x)}" cy="{f(y)}" r="{r}"/>')
    def branch(a, b, bow=0):
        m = ((a[0] + b[0]) / 2 + bow, (a[1] + b[1]) / 2)
        return f"M{a[0]:.1f} {a[1]:.1f}Q{m[0]:.1f} {m[1]:.1f} {b[0]:.1f} {b[1]:.1f}"
    root = (142, 66)
    k1, k3 = (62, 138), (222, 138)
    for k in (k1, k3):
        p.o["line"].append(branch(root, k, (k[0] - root[0]) * .12))
    # the left line: dropped early
    p.o["line"].append(branch(k1, (62, 186), 2))
    p.o["weakline"].append(p.ink([(51, 186), (62, 197), (73, 208)], .3, 4, 10) + p.ink([(73, 186), (62, 197), (51, 208)], .3, 4, 10))
    # the right one: followed until it goes quiet
    for a, b in ((root, k3), (k3, (214, 186)), ((214, 186), (226, 232)), ((226, 232), (218, 272))):
        p.o["rope"].append(branch(a, b, (b[0] - a[0]) * .12))
    p.o["rope"].append(line_d((200, 278), (236, 278)))
    for n in (root, k1): node(*n)
    for n in (k3, (214, 186), (226, 232)): node(*n, cls="vig__tgtdot")
    label(p, root[0], 38, "the check", "шах", anchor="middle")
    label(p, 62, 236, "already|worse", "уже|хуже", "specimen", "middle")
    label(p, 218, 304, "quiet: stop", "тихо: стоп", "target", "middle")
    # the quiet move: every reply, each with a stub of what follows
    q = (440, 66)
    for i in range(TREE_QUIET[1]):
        t = (i + .5) / TREE_QUIET[1]
        a = math.radians(168 - 156 * t)
        r = 172 + p.rng.uniform(-5, 5)
        e = (q[0] + r * math.cos(a) * .84, q[1] + r * math.sin(a) * 1.0)
        p.o["eng1"].append(branch(q, e, (e[0] - q[0]) * .05))
        for da in (-.05, .05):
            g = (e[0] + 26 * math.cos(a + da * 4) * .84, e[1] + 26 * math.sin(a + da * 4))
            p.o["faint"].append(branch(e, g))
        node(*e, r=2.2)
    node(*q)
    label(p, q[0], 38, "the quiet move", "тихий ход", anchor="middle")
    label(p, q[0], 304, "thirty-one replies", "тридцать один ответ", anchor="middle")
    return p.svg()


BLITZ_S, HARD_S = 180 / 40, 20 * 60      # 3+0 over 40 moves; one hard position


def think_time():
    """Fig. 3: a blitz move and twenty minutes on one hard position, drawn to
    the same scale, so the first is a sliver. A rule of twenty minutes."""
    p = Plate(600, 192, 14)
    X0, X1 = 20, 580
    W = X1 - X0
    p.ruled(6, 186, p.vignette(300, 96, 330, 116, .34))
    w = W * BLITZ_S / HARD_S
    y0, y1 = 44, 62
    p.extra.append(f'<rect class="vig__sliver" x="{X0}" y="{y0}" width="{w:.2f}" height="{y1 - y0}"/>')
    label(p, X0 + 16, y1 - 4, "one move in 3+0: 4.5 seconds", "один ход в 3+0: 4,5 секунды", "specimen")
    b0, b1 = 92, 124
    bar = rect(X0, b0, X1, b1)
    p.o["paper"].append(poly_d(bar))
    p.extra.append(f'<path class="vig__tgthatch" d="{p.hatch(bar, 90, 3.4, bow=.3)}"/><path class="vig__tgtline" d="{poly_d(bar)}"/>')
    p.o["line"].append("".join(line_d((X0 + W * k / 20, b1), (X0 + W * k / 20, b1 + (10 if k % 5 == 0 else 5))) for k in range(21)))
    _clear(p, 0, 600, b1 + 1, b1 + 34)            # no rule through the minutes
    for k in (5, 10, 20):
        p.extra.append(f'<text class="vig__coord" x="{f(X0 + W * k / 20)}" y="{b1 + 26}" text-anchor="{"end" if k == 20 else "middle"}">{k}</text>')
    label(p, X0, b1 + 54, "one hard position: 20 minutes", "одна сложная позиция: 20 минут", "target")
    return p.svg()


# ---------------------------------------------------------------- the analysis note's figures
# /notes/analysis/: Légal's mate, met from Black's side after 5.Nxe5.
# tests/test_chess_notes.py proves both answers with tools/notes/mate.py.
FREE = "rn1qkbnr/ppp2p1p/3p2p1/4N3/2B1P1b1/2N5/PPPP1PPP/R1BQK2R b"
FREE_TAKE = "g4d1 c4f7 e8e7 c3d5"
FREE_RIGHT = "d6e5 d1g4"


def _after(fen, line=""):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "notes"))
    import mate
    b, _ = mate.parse(fen)
    for m in line.split():
        b = mate.play(b, (mate.sq(m[:2]), mate.sq(m[2:])))
    return b


def _free(line="", way=(), tone="", seed=21):
    p = Plate(520, 520, seed)
    at = flat_board(p, 42, 12, 58, _after(FREE, line), flip=True)
    if way:
        _path_arrow(p, [at(n) for n in way], tone, 58)
    return p.svg()


def free():
    """Black to move, seen from Black's side: the question, nothing given away."""
    return _free()


def free_take():
    """The queen taken, and the mate it walks into: the bishop's way in amber."""
    return _free(FREE_TAKE, ("g4", "d1"), "specimen", 22)


def free_right():
    """The knight taken instead: the pawn's way, in green."""
    return _free(FREE_RIGHT, ("d6", "e5"), "target", 23)


# rating points for one extra hour (Southwick et al. 2026)
POINTS = [("games", "партии", .9), ("puzzles", "пазлы", .7),
          ("reviewing your games", "разбор своих партий", 4.4), ("video lessons", "видеоуроки", 5.2)]


def _num(p, x, y, v, tone="", anchor="start", d=1):
    s = f"{v:.{d}f}"
    label(p, x, y, s, s.replace(".", ","), tone, anchor)


def hours_points():
    """Fig. 1: where ten hours go, and what one more hour of each thing came
    with. Nine clocks and the games' bar carry the habit's ink; the bar for
    reviewing carries the fix's. The bars share one scale."""
    p = Plate(600, 352, 41)
    p.ruled(6, 346, p.vignette(300, 176, 330, 200, .3))
    R, Y = 21, 78
    for k in range(10):
        cx = 41 + k * 57.5
        face = ellipse(cx, Y, R, R, n=36)
        p.o["paper"].append(poly_d(face))
        if k < 9:
            p.extra.append(f'<path class="vig__spchatch" d="{p.hatch(ellipse(cx, Y, R - 3, R - 3, n=36), 45, 3.1, bow=.3)}"/>')
        p.o["line"].append(poly_d(face))
        p.o["line"].append("".join(line_d((cx + (R - 4) * math.sin(math.radians(a)), Y - (R - 4) * math.cos(math.radians(a))),
                                          (cx + R * math.sin(math.radians(a)), Y - R * math.cos(math.radians(a)))) for a in range(0, 360, 30)))
        # the button on top, as on a stopwatch
        p.o["line"].append(line_d((cx, Y - R), (cx, Y - R - 5)) + line_d((cx - 4, Y - R - 5), (cx + 4, Y - R - 5)))
        p.extra.append(f'<path class="vig__digit" style="stroke-width:1.6" d="M{f(cx)} {f(Y)}V{f(Y - R + 6)}"/><circle class="plate__dot" cx="{f(cx)}" cy="{f(Y)}" r="2"/>')
    label(p, 20, 32, "ten hours on the site", "десять часов на сайте")
    label(p, 20, 130, "nine of them: games", "девять из них: партии", "specimen")
    label(p, 580, 130, "all the rest", "всё остальное", anchor="end")
    X0, S = 206, 61
    label(p, 20, 186, "rating points per extra hour", "пункты рейтинга за дополнительный час")
    for k, (en, ru, v) in enumerate(POINTS):
        y = 206 + k * 35
        tone = {0: "specimen", 2: "target"}.get(k, "")
        bar = rect(X0, y, X0 + S * v, y + 21)
        p.o["paper"].append(poly_d(bar))
        d = p.hatch(bar, 90 if tone == "target" else 45, 3.2, bow=.3)
        if tone == "target":
            p.extra.append(f'<path class="vig__tgthatch" d="{d}"/><path class="vig__tgtline" d="{poly_d(bar)}"/>')
        elif tone == "specimen":
            p.extra.append(f'<path class="vig__spchatch" d="{d}"/><path class="vig__weakline" d="{poly_d(bar)}"/>')
        else:
            p.o["hatch"].append(d); p.o["line"].append(poly_d(bar))
        label(p, X0 - 12, y + 16, en, ru, tone, "end")
        _num(p, X0 + S * v + 10, y + 17, v, tone)
    p.o["line"].append(line_d((X0, 198), (X0, 206 + 3 * 35 + 29)))
    return p.svg()


# how closely each thing goes with peak rating (Burgoyne et al. 2019, Table 2)
LINKS = [("Q", True, "hard study|alone", "занятия|в одиночку", .58), ("R", False, "tournament|games", "турнирные|партии", .43),
         ("B", False, "lessons with|a coach", "уроки|с тренером", .38), ("P", False, "group|lessons", "групповые|занятия", .30)]


def links():
    """Fig. 2: a rank of the board per activity, ten squares from no link to
    a perfect one, and a piece standing where the study puts it."""
    s, X0, Y0, GAP = 38, 160, 22, 60
    p = Plate(600, 318, 43)
    p.ruled(6, 312, p.vignette(300, 150, 330, 180, .3))
    for k, (kind, lead, en, ru, v) in enumerate(LINKS):
        y = Y0 + k * GAP
        p.o["paper"].append(poly_d(rect(X0, y, X0 + 10 * s, y + s)))
        for q in range(10):
            if (q + k) % 2 == 0:
                p.o["hatch"].append(p.hatch(rect(X0 + q * s, y, X0 + (q + 1) * s, y + s), 45, s / 11, minlen=2, bow=.5))
        p.o["line"].append(poly_d(rect(X0, y, X0 + 10 * s, y + s)))
        x = X0 + 10 * s * v
        if lead:
            p.mid.append(f'<path class="vig__way-halo" d="M{X0} {y + s / 2}H{x:.1f}"/><path class="vig__way vig__way--target" d="M{X0} {y + s / 2}H{x:.1f}"/>'
                         f'<circle class="vig__way-dot vig__way-dot--target" cx="{X0}" cy="{y + s / 2}" r="4.4"/>')
        p.mid.append(flat_piece(kind, x - 23, y - 7, 46, False))
        tone = "target" if lead else ""
        label(p, X0 - 14, y + 15, en, ru, tone, "end")
        _num(p, X0 + 10 * s + 10, y + 26, v, tone, d=2)
    yb = Y0 + 3 * GAP + s
    for t, en, ru, a in ((0, "0", "0", "middle"), (.5, "0.5", "0,5", "middle"), (1, "1", "1", "middle")):
        x = X0 + 10 * s * t
        p.o["line"].append(line_d((x, yb), (x, yb + 7)))
        p.extra.append("".join(f'<text class="vig__coord" data-l="{l}" x="{f(x)}" y="{yb + 24}" text-anchor="{a}">{t_}</text>' for l, t_ in (("en", en), ("ru", ru))))
    label(p, X0, yb + 50, "no link", "связи нет", anchor="middle")
    label(p, X0 + 10 * s, yb + 50, "a perfect link", "полная связь", anchor="middle")
    return p.svg()


SHEET = [("e4", "e5"), ("Nf3", "d6"), ("Bc4", "Bg4"), ("Nc3", "g6"), ("Nxe5", "Bxd1"), ("Bxf7+", "Ke7"), ("Nd5#", "")]


def sheet():
    """Fig. 4: what five minutes with a lost game leave on paper. The score,
    the move that lost ringed in amber with the thought behind it, and the
    line for next time in green."""
    ru_ = str.maketrans({"K": "Кр", "Q": "Ф", "R": "Л", "B": "С", "N": "К"})
    p = Plate(600, 356, 47)
    p.ruled(6, 350, p.vignette(300, 178, 330, 200, .5))
    x0, x1, y0, y1 = 26, 574, 18, 334
    p.o["shadow"].append(p.hatch([(x0 + 10, y1), (x1 + 2, y1), (x1 + 2, y0 + 12), (x1 + 10, y0 + 16), (x1 + 10, y1 + 9), (x0 + 16, y1 + 9)], 20, 2.4))
    page = rect(x0, y0, x1, y1)
    p.o["paper"].append(poly_d(page)); p.o["line"].append(p.ink(page + [page[0]], .35, 10, 60))
    T, RH, C = 40, 33, (62, 88, 176, 266)            # first row, row height, columns
    for k in range(8):
        p.o["faint"].append(line_d((x0 + 14, T + RH * k), (C[3], T + RH * k)))
    for x in C[1:]:
        p.o["faint"].append(line_d((x, T), (x, T + RH * 7)))
    for k, (w, b) in enumerate(SHEET):
        y = T + RH * k + 23
        p.extra.append(f'<text class="vig__coord" x="{C[0] + 12}" y="{y}" text-anchor="end">{k + 1}</text>')
        for x, m in ((C[1] + 14, w), (C[2] + 14, b)):
            if m:
                p.extra.append("".join(f'<text class="vig__hand vig__hand--page" style="font-size:23px" data-l="{l}" x="{x}" y="{y}">{t}</text>' for l, t in (("en", m), ("ru", m.translate(ru_)))))
    y4, y5 = T + RH * 3.5, T + RH * 4.5
    # where it started: a short underline
    p.o["weakline"].append(p.ink([(C[2] + 8, y4 + 14.5), (C[2] + 26, y4 + 13), (C[2] + 48, y4 + 14.5)], .4, 5, 14))
    # the move that lost, ringed by hand (the end runs past the start)
    ring = ellipse(C[2] + 40, y5 + 1, 42, 16.5, -160, 215, 40, -2)
    ring = [(x + 5 * t / 40, y - 3.5 * t / 40) for t, (x, y) in enumerate(ring)]
    p.o["weakline"].append(p.ink(ring, .5, 7, 22))
    label(p, 312, y4 + 6, "it started here", "началось тут", lead=[(C[2] + 52, y4 + 3), (304, y4)])
    label(p, 312, y5 + 7, "“free queen!”", "«ферзь даром!»", "specimen", lead=[(C[2] + 88, y5), (304, y5)])
    label(p, 312, y5 + 62, "next time: if something|is free, first look at what|resources my opponent has",
          "в следующий раз:|если отдают даром,|сначала посмотреть, какие|у соперника ресурсы", "target")
    return p.svg()


WEEK = [("two games, 15+10", "две партии 15+10", 60), ("going over both", "разбор обеих", 60),
        ("puzzles", "пазлы", 30), ("a lesson", "урок", 30)]          # minutes


def week():
    """Fig. 5: three hours a week, to scale."""
    p = Plate(600, 184, 53)
    X0, X1 = 20, 580
    K = (X1 - X0) / sum(m for *_, m in WEEK)
    p.ruled(6, 178, p.vignette(300, 92, 330, 100, .34))
    y0, y1, x = 82, 118, X0    # the full-screen button sits in the corner above
    for k, (en, ru, m) in enumerate(WEEK):
        bar = rect(x, y0, x + m * K, y1)
        p.o["paper"].append(poly_d(bar))
        if k == 1:
            green = f'<path class="vig__tgthatch" d="{p.hatch(bar, 90, 3.2, bow=.3)}"/><path class="vig__tgtline" d="{poly_d(bar)}"/>'
        else:
            p.o["hatch"].append(p.hatch(bar, (45, 0, -45, 0)[k], (4.4, 0, 6, 9)[k], bow=.3)); p.o["line"].append(poly_d(bar))
        label(p, x + m * K / 2, 69, en, ru, "target" if k == 1 else "", "middle")
        x += m * K
    p.extra.append(green)
    p.o["line"].append("".join(line_d((X0 + 15 * K * k, y1), (X0 + 15 * K * k, y1 + (10 if k % 4 == 0 else 5))) for k in range(13)))
    _clear(p, 0, 600, y1 + 1, y1 + 50)
    for h, a in ((1, "middle"), (2, "middle"), (3, "end")):
        en, ru = (("1 hour", "1 час"), ("2 hours", "2 часа"), ("3 hours", "3 часа"))[h - 1]
        label(p, X0 + 60 * K * h, y1 + 34, en, ru, anchor=a)
    return p.svg()


def free_corner():
    """The shelf's plate: the half of the board where it happens, from Black's side."""
    p = Plate(800, 408, 24)
    flat_board(p, 8, 8, 98, _after(FREE), ranks=(0, 4), coords=False, flip=True)
    return p.svg()


def scorebook():
    """The chess shelf's twin of the notebook: the same open book, the chess
    coach's. The left page holds a position, in lighter ink; the right page
    is the game's score in two columns, one move struck once in the specimen
    ink and the better one written over it in the target ink. A captured pawn
    stands on the page where the pencil lies on the English one."""
    p = Plate(600, 250, 31)
    GY, SX = 226, 300
    p.ruled(6, GY - 4, p.vignette(300, 140, 330, 120, .55))
    p.ground(GY, 40, 580)
    def near(x):
        t = abs(x - SX) / 220
        return GY - 12 + 6 * t - 16 * math.sin(math.pi * min(t, 1) * .5) ** .6 * (1 - t)
    def far(x):
        t = abs(x - SX) / 180
        return 72 + 8 * t - 10 * (1 - t) ** 2
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    def page(side):
        n = 40
        return ([(SX + side * 220 * k / n, near(SX + side * 220 * k / n)) for k in range(n + 1)],
                [(SX + side * 180 * k / n, far(SX + side * 180 * k / n)) for k in range(n + 1)])
    def on(np_, fp, u, t):
        k = u * (len(np_) - 1); i = min(int(k), len(np_) - 2); fr = k - i
        return lerp(lerp(np_[i], np_[i + 1], fr), lerp(fp[i], fp[i + 1], fr), t)
    def pl(pts): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    block = [(SX - 226, GY - 2), (SX, GY + 8), (SX + 226, GY - 2), (SX + 222, GY - 12), (SX, GY - 2), (SX - 222, GY - 12)]
    p.o["shadow"].append(p.hatch([(SX - 240, GY + 2), (SX + 190, GY + 12), (SX + 150, GY + 18), (SX - 260, GY + 6)], 0, 2.4))
    p.solid(block, 0, 1.6)
    p.o["line"].append(line_d((SX, near(SX)), (SX, far(SX))))
    for side in (-1, 1):
        np_, fp = page(side)
        outline = np_ + fp[::-1]
        p.o["paper"].append(poly_d(outline))
        p.o["hatch"].append(p.hatch(outline, 90 + side * 10, 3.2, keep=lambda x, y: abs(x - SX) < 16 + p.rng.uniform(0, 8)))
        p.o["line"].append(smooth(np_) + smooth(fp) + line_d(np_[-1], fp[-1]))
        P = lambda u, t, np_=np_, fp=fp: on(np_, fp, u, t)
        if side < 0:
            # the diagram, printed on the page: u runs right to left here
            U0, U1, T0, T1 = .86, .2, .1, .92
            C = lambda fl, rk: P(U0 + (U1 - U0) * fl / 8, T0 + (T1 - T0) * rk / 8)
            for fl in range(8):
                for rk in range(8):
                    if (fl + rk) % 2 == 0:
                        p.o["hatch"].append(p.hatch([C(fl, rk), C(fl + 1, rk), C(fl + 1, rk + 1), C(fl, rk + 1)], 0, 1.9, minlen=1))
            edge = [C(k / 4, 0) for k in range(33)] + [C(8, 8)] + [C(8 - k / 4, 8) for k in range(33)] + [C(0, 0)]
            p.extra.append(f'<path class="eng eng--3" d="{pl(edge)}"/>')
            for (fl, rk), k in sorted(_position().items(), key=lambda t: -t[0][1]):
                x, y = C(fl + .5, rk + .5)
                p.extra.append(flat_piece(k.upper(), x - 9, y - 11.5, 18, k.isupper()))
        else:
            for t in [j / 9 for j in range(1, 9)]:
                p.o["faint"].append(pl([P(u / 20, t) for u in range(2, 20)]))
            for u in (.2, .55):
                p.o["faint"].append(pl([P(u, .06), P(u, .95)]))
            def word(u, w, t, amp=2.2, n=70):
                q_n = int(w * n) + 2
                pts = []
                for q in range(q_n):
                    x, y = P(u + w * q / (q_n - 1), t)
                    pts.append((x, y - amp - amp * math.sin(q * 1.9 + p.rng.uniform(-.4, .4))))
                return smooth(pts)
            struck = (4, .25)
            for j in (8, 7, 6, 5, 4):
                t = j / 9 + .012
                p.extra.append(f'<path class="eng eng--2" d="{word(.12, .035, t)}"/>')
                for u in (.25, .6):
                    if j == 4 and u > .5: continue
                    w = p.rng.uniform(.14, .2)
                    p.extra.append(f'<path class="eng eng--2" d="{word(u, w, t)}"/>')
                    if (j, u) == struck:
                        a, b = P(u - .015, t), P(u + w + .02, t)
                        p.o["weakline"].append(p.ink([(a[0], a[1] - 3), (b[0], b[1] - 3)], .4, 6, 20))
                        p.extra.append(f'<path class="vig__handink--s" d="{word(u + w + .05, .17, t + .004, 3)}"/>')
    # the captured pawn, standing on the open half of the page
    px, py, S = 470, 198, 62
    sh = [(px + 8, py + 1), (px + 54, py - 5), (px + 52, py - 10), (px + 6, py - 5)]
    p.extra.append(f'<path class="eng eng--1" d="{p.hatch(sh, -7, 1.8)}"/>' + flat_piece("P", px - S / 2, py - S * 38 / 44, S, False))
    return p.svg()


# ---------------------------------------------------------------- the rest-alone note's figures
def _gap(p, X, TOP, BOT):
    """Two small plots on one time line. Above, the finger's strength: down
    at the injury, lower still on the sofa, back to the dashed "before" line
    only much later, and dashed, since nothing promises it. Below, the pain: up, then gone. The upright in amber is
    the day the pain is gone; the hatching over the strength line is what's
    missing that day. X: start, injury, return, recovered, end."""
    x0, xi, xr, xf, x1 = X
    lvl, low = TOP
    peak, base = BOT
    back = low + 12
    down = [(xi + 8, low - 4), (xi + (xr - xi) * .45, low + 4), (xr, back)]
    # an S back up: slow at first, level with "before" only at xf
    up = [(xr + (xf - xr) * t, back - (back - lvl) * (t * t * (3 - 2 * t))) for t in (0, .12, .25, .4, .55, .7, .85, 1)]
    up[-1] = (xf, lvl)
    region = [(xi + 2, lvl)] + list(densify(down + up[1:], 4)) + [(xf, lvl)]
    for x in range(int(xi), int(xf), 4):       # no ruling under the hatching
        bot = max((q[1] for q in region if abs(q[0] - x) < 5), default=lvl)
        _clear(p, x, x + 4, lvl - 4, bot + 3)
    p.o["faint"].append(p.hatch(region, 62, 4.2, minlen=4))
    p.o["line"].append("".join(line_d((x, lvl), (x + 6, lvl)) for x in range(int(xi) + 4, int(x1), 12)))
    p.o["rope"].append(line_d((x0, lvl), (xi, lvl)) + line_d((xi, lvl), down[0]) + smooth(down))
    p.extra.append(f'<path class="plate__rope" stroke-dasharray="7 6" d="{smooth(up)}"/>')
    rise = (xi + 6, peak)
    pain = [rise] + [(rise[0] + (xr - rise[0]) * t, base - (base - peak) * (1 - t) ** 2.1) for t in (.06, .14, .25, .4, .55, .7, .85, 1)]
    p.o["line"].append(line_d((x0, base), (x1, base)) + line_d((x1, base), (x1 - 7, base - 4)) + line_d((x1, base), (x1 - 7, base + 4)))
    p.o["line"].append(line_d((xi, base), (xi, base + 7)))
    p.o["weakline"].append(line_d((xi, base), rise) + smooth(pain))   # gone means no line
    p.extra.append(f'<path class="vig__weakline" d="{line_d((xr, lvl), (xr, base + 7))}"/>'
                   f'<circle class="vig__way-dot--specimen" cx="{f(xr)}" cy="{f(back)}" r="5"/>')


@fine
def gap():
    """Finger note, Fig. 1. A sketch, so no numbers on it."""
    p = Plate(600, 300, 23)
    p.ruled(6, 294, p.vignette(300, 150, 340, 160, .4))
    _gap(p, (30, 92, 318, 540, 580), (50, 104), (176, 250))
    label(p, 500, 36, "as strong as before", "как до травмы", anchor="end")   # clear of the full-screen button
    note(p, 150, 152, [("name", "target", "strength", "сила")])
    note(p, 184, 196, [("name", "specimen", "pain", "боль")])
    label(p, 334, 188, "the pain is gone.|you come back here", "боль ушла.|ты снова на стене", "specimen")
    label(p, 92, 278, "injury", "травма", anchor="middle")
    label(p, 580, 278, "weeks", "недели", anchor="end")
    return p.svg()


@fine
def gap_card():
    """Fig. 1 for the share card: squarer, and its two names set large."""
    p = Plate(440, 400, 23)
    p.ruled(6, 394, p.vignette(220, 200, 260, 220, .4))
    _gap(p, (14, 62, 238, 400, 428), (56, 136), (236, 346))
    note(p, 90, 190, [("name", "target", "strength", "сила")])
    note(p, 132, 262, [("name", "specimen", "pain", "боль")])
    return p.svg()


EARLY, LATE = (2, 62.5), (9, 83)         # Bayer 2017: rehab from day, back at day (medians)


@fine
def two_starts():
    """Finger note, Fig. 2: the Danish trial to scale, one stroke a day."""
    p = Plate(600, 266, 29)
    X0, DAY = 24, 5.4
    X = lambda d: X0 + DAY * d
    p.ruled(6, 260, p.vignette(300, 132, 340, 142, .34))
    rng = p.rng
    for (a, b), y in ((EARLY, 46), (LATE, 138)):
        _clear(p, 0, X(b) + 6, y - 4, y + 31)
        def days(d0, d1, lean):
            """One stroke a day, a little uneven, as a burin leaves it."""
            out, d = "", d0
            while d < d1 - .6:                 # 62.5 days: 62 strokes
                x = X(d + .5) + rng.uniform(-.35, .35)
                out += f"M{x + lean:.1f} {y + 1.5 + rng.uniform(0, 1):.1f}Q{x + rng.uniform(-.5, .5):.1f} {y + 13} {x - lean:.1f} {y + 24.5 - rng.uniform(0, 1):.1f}"
                d += 1
            return out
        wait, work = rect(X(0), y, X(a), y + 26), rect(X(a), y, X(b), y + 26)
        p.o["paper"].append(poly_d(wait) + poly_d(work))
        p.extra.append(f'<path class="vig__tgthatch" d="{days(a, b, 0)}"/><path class="vig__tgtline" d="{poly_d(work)}"/>'
                       f'<path class="vig__weak" d="{days(0, a, 1.6)}"/><path class="vig__weakline" d="{poly_d(wait)}"/>')
    label(p, X0, 34, "rehab from day 2", "реабилитация со 2-го дня", "target")
    note(p, X(EARLY[1]) + 12, 68, [("name", "", "62 days", "62 дня")])
    label(p, X0, 126, "rehab from day 9", "реабилитация с 9-го дня", "target")
    note(p, X(LATE[1]) + 12, 160, [("name", "", "83 days", "83 дня")])
    # the three weeks between the two returns
    a, b, y = X(EARLY[1]), X(LATE[1]), 124
    _clear(p, a - 6, b + 6, y - 14, y + 10)
    note(p, b, y - 18, [("name", "specimen", "3 weeks later", "на 3 недели позже")], "end")
    p.extra.append(f'<path class="vig__weakline" d="M{a:.1f} {y - 6}V{y + 6}M{a:.1f} {y}H{b:.1f}M{b:.1f} {y - 6}V{y + 6}"/>')
    ay = 190
    p.o["line"].append(line_d((X0, ay), (X(90), ay)) + "".join(line_d((X(d), ay), (X(d), ay + (10 if d % 30 == 0 else 5))) for d in range(0, 91, 10)))
    _clear(p, 0, 600, ay - 4, 256)
    for d in (0, 30, 60, 90):
        p.extra.append(f'<text class="vig__coord" x="{f(X(d))}" y="{ay + 28}" text-anchor="middle">{d}</text>')
    label(p, X(45), ay + 53, "days since the injury", "дни после травмы", anchor="middle")
    return p.svg()


def _far(p, head, spine, arms, legs, r):
    """A stroke figure in the distance: thinner, fainter, cut clear of what
    is behind it. The whole figure is faded, not each limb, so no joint
    shows where two strokes cross."""
    P = lambda q: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q)
    torso, thick, leg = smooth(spine), "".join(P(q) for q in arms), "".join(P(q) for q in legs)
    c = f'cx="{f(head[0])}" cy="{f(head[1])}"'
    p.mid.append(f'<path class="plate__halo plate__halo--draw" d="{torso}{thick}{leg}"/><circle class="plate__halo" stroke="none" {c} r="{r + 2}" style="fill:var(--bg)"/>'
                 f'<g class="person vig__far"><path class="person--torso" d="{torso}"/><path class="person--thick" d="{thick}"/>'
                 f'<path class="person--leg" d="{leg}"/><circle class="person__head" {c} r="{r}"/></g>')


def _finger(p, a, b, r, spacing):
    """_bone for the close-up: shaded only on its underside, so it rounds."""
    c = _capsule(a, b, r, 22)
    nx, ny = -(b[1] - a[1]), b[0] - a[0]; L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
    if ny < 0: nx, ny = -nx, -ny
    under = []
    for x, y in c:
        d = (x - a[0]) * nx + (y - a[1]) * ny
        k = max(0, -.15 * r - d)
        under.append((x + nx * k, y + ny * k))
    h = p.hatch(under, math.degrees(math.atan2(ny, nx)), spacing, minlen=1.5, bow=.4)
    return (f'<path class="plate__paper" d="{poly_d(c)}"/><path class="eng eng--2" d="{h}"/>'
            f'<path class="eng eng--3" d="{poly_d(c)}"/>')


@fine
def floor_pull():
    """Finger note, Fig. 3: the boring part. In front, side-on, someone
    stands with both feet on the floor and leans back off an edge; the grip
    is shown close up in a lens; behind, small and faint, the friends on a
    Kilter board (a steep wall seen from the front, its holds in a grid, the
    problem's holds ringed)."""
    p = Plate(600, 330, 37)
    GY, FAR = 302, 272
    p.ruled(8, GY - 4, p.vignette(300, 165, 350, 190, .5))
    p.ground(GY, 24, 590)
    # the board, leaning out towards us: wider at the top
    TL, TR, BL, BR, T, B = 366, 554, 383, 537, 58, 246
    face = [(TL, T), (TR, T), (BR, B), (BL, B)]
    kick = [(BL, B), (BR, B), (BR, FAR - 8), (BL, FAR - 8)]
    mat = [(BL - 26, FAR + 6), (BR + 22, FAR + 6), (BR + 11, FAR - 8), (BL - 15, FAR - 8)]
    for q in (face, kick, mat):
        p.o["paper"].append(poly_d(q)); p.o["faint"].append(poly_d(q) * 2)
    p.o["faint"].append(p.hatch(kick, 90, 5, bow=.3) + p.hatch(mat, 0, 3.4, minlen=6))
    def at(u, v):                              # u across, v up, both 0..1
        l, r = BL + (TL - BL) * v, BR + (TR - BR) * v
        return l + (r - l) * u, B + (T - B) * v
    N, M = 11, 13
    grid = {(i, j): at((i + .5) / N, (j + .5) / M) for i in range(N) for j in range(M) if (i + j) % 2 == 0}
    LH, RH, LF, RF, TOP = (grid[k] for k in ((4, 10), (7, 9), (3, 5), (7, 5), (6, 12)))
    for x, y in (LH, RH, LF, RF, TOP):
        p.mid.append(f'<circle class="eng eng--2" cx="{f(x)}" cy="{f(y)}" r="6.5"/>')
    c = (LH[0] + RH[0]) / 2 - 1
    sh, hp = LH[1] + 31, LH[1] + 62
    head, spine = (c + 2, sh - 13), [(c, sh - 1), (c - 1.5, sh + 15), (c - 1, hp)]
    arms = [[(c, sh), (c - 14, sh - 9), LH], [(c, sh), (c + 17, sh + 2), RH]]
    legs = [[(c - 1, hp), (c - 20, hp - 5), LF], [(c - 1, hp), (c + 18, hp - 4), RF]]
    def off(x, y):                             # how far a hold is from the climber
        d = math.hypot(x - head[0], y - head[1]) - 6
        for q in [spine] + arms + legs:
            for (ax, ay), (bx, by) in zip(q, q[1:]):
                t = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
                d = min(d, math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay)))
        return d
    for x, y in grid.values():
        k = p.rng.uniform(2, 2.9)
        e = ellipse(x, y, k, k * p.rng.uniform(.62, .85), 0, 360, 14, rot=p.rng.uniform(0, 180))
        if off(x, y) > 7:                      # whole holds only: none half hidden by a limb
            p.o["hatch"].append(poly_d(e))
    _far(p, head, spine, arms, legs, 6)
    # a friend to the right, clear of the notes, pointing at the next hold
    fx, fy = 580, FAR + 10
    _far(p, (fx - 2, fy - 97), [(fx, fy - 85), (fx + 1, fy - 68), (fx, fy - 50)],
         [[(fx, fy - 83), (fx - 13, fy - 91), (fx - 25, fy - 105)], [(fx, fy - 83), (fx + 10, fy - 67), (fx + 2, fy - 54)]],
         [[(fx, fy - 50), (fx - 4, fy - 25), (fx - 4, fy), (fx - 10, fy + .5)], [(fx, fy - 50), (fx + 6, fy - 25), (fx + 8, fy), (fx + 2, fy + .5)]], 6)
    # the near wall, side-on, the hangboard on it and its edge
    p.solid(rect(34, 14, 50, GY), 90, 2.0)
    p.solid(rect(50, 62, 64, 124), 60, 2.0, minlen=2)
    p.solid(rect(64, 90, 88, 99), 30, 1.8, minlen=2)
    p.extra.append('<path class="vig__tgtline vig__tgtline--tendon" d="M65 90H88"/>')
    # the reader: feet flat, hips a little back, arms long, nothing strained
    neck, hip = (151, 141), (160, 213)
    p.person((147, 118), [neck, (155, 160), (159, 184), (160, 200), hip],
             [((152, 147), (119, 108), (84, 87)), ((152, 147), (124, 129), (80, 87))],
             [(hip, (149, 256), (152, 300)), (hip, (166, 256), (179, 300))], r=11)
    for x in (152, 179):
        d = f"M{x} 300H{x - 16}"
        p.o["thin"].append(d); p.o["halo"].append(d)
    p.o["halo"].append("M150 302H166")          # no scrap of floor between the feet
    label(p, 96, 34, "comfortable|edge, 20–35 mm", "удобная планка,|20–35 мм",
          lead=[(92, 50), (68, 88)])
    # the grip, close up: overgrip's open hand, mirrored to this wall
    cx, cy, R, S = 284, 98, 52, 1.04
    M = lambda q: (cx - S * (q[0] - 234), cy + S * (q[1] - 141))
    lens = f'<circle class="plate__paper" cx="{cx}" cy="{cy}" r="{R}"/>'
    for q, a in (([(263, 60), (300, 60), (300, 230), (263, 230)], 90), ([(263, 130), (241, 130), (239, 133), (241, 138), (255, 147), (263, 152)], 30)):
        q = [M(v) for v in q]
        lens += f'<path class="plate__paper" d="{poly_d(q)}"/><path class="eng eng--2" d="{p.hatch(q, a, 2.4, minlen=2, bow=.5)}"/><path class="eng eng--3" d="{poly_d(q)}"/>'
    wrist, mcp, pip, dip, tip = [M(v) for v in ((193, 196), (205, 152), (222, 127), (240, 121.5), (254, 124.6))]
    for a, b, r, sp in ((M((188, 300)), wrist, 15, 3.0), (wrist, mcp, 11, 2.6), (mcp, pip, 6.4, 2.2), (pip, dip, 5.8, 2.1), (dip, tip, 5.2, 2.0)):
        lens += _finger(p, a, b, r * S, sp)
    _clear(p, cx - R, cx + R, cy - R, cy + R)
    p.extra.append(f'<clipPath id="lens"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><g clip-path="url(#lens)">{lens}</g>'
                   f'<circle class="plate__rope" cx="{cx}" cy="{cy}" r="{R}"/>'
                   f'<circle class="vig__lead" cx="82" cy="88" r="10"/><path class="vig__lead" d="M92 88.2L{cx - R} {cy - 6}"/>')
    label(p, cx, cy + R + 22, "open hand", "открытый хват", "target", "middle")
    label(p, 204, 200, "pull gently:|30 seconds on,|30 off", "легонько:|30 с тянешь,|30 отдых")
    label(p, 206, 276, "feet on the floor", "ноги на полу", "target",
          lead=[(202, 276), (186, 294)])
    return p.svg()


def _resample(pts, n=60):
    """A Catmull-Rom curve through pts, cut into n even steps."""
    P, out = [pts[0]] + list(pts) + [pts[-1]], []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for k in range(24):
            t = k / 24
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                   + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    s = [0]
    for a, b in zip(out, out[1:]): s.append(s[-1] + math.dist(a, b))
    res, j = [], 0
    for k in range(n + 1):
        L = s[-1] * k / n
        while j < len(s) - 2 and s[j + 1] < L: j += 1
        u = (L - s[j]) / max(1e-6, s[j + 1] - s[j])
        res.append(tuple(out[j][i] + (out[j + 1][i] - out[j][i]) * u for i in (0, 1)))
    return res


def _fibres(p, pts, prof, n):
    """A muscle drawn as its own fibres: lines that run its length, fanning
    out from the tendon and closing again, crowded on the shaded side.
    prof: (how far along, half width) pairs."""
    c = _resample(pts, 70); m = len(c) - 1; N = []
    for i in range(m + 1):
        a, b = c[max(0, i - 1)], c[min(m, i + 1)]; L = math.dist(a, b) or 1
        N.append((-(b[1] - a[1]) / L, (b[0] - a[0]) / L))
    def half(t):
        for (a, x), (b, y) in zip(prof, prof[1:]):
            if t <= b:
                u = (t - a) / (b - a)
                return x + (y - x) * u * u * (3 - 2 * u)
        return prof[-1][1]
    at = lambda i, s: (c[i][0] + N[i][0] * s * half(i / m), c[i][1] + N[i][1] * s * half(i / m))
    d = ""
    for k in range(1, n):
        s = 1 - 2 * (1 - k / n) ** 1.35
        a, end = int(m * p.rng.uniform(0, .05)), m - int(m * p.rng.uniform(0, .1))
        while a < end - 4:                       # the burin lifts now and then
            b = min(end, a + p.rng.randint(22, 52))
            q = [at(i, s) for i in range(a, b, 3)] + [at(b - 1, s)]
            if len(q) > 2: d += smooth(q)
            a = b + p.rng.randint(1, 2)
    p.extra.append(f'<path class="plate__paper" stroke="none" d="{poly_d([at(i, 1) for i in range(m + 1)] + [at(i, -1) for i in range(m, -1, -1)])}"/><path class="eng eng--2" d="{d}"/>')


def _stipple(p, o, aim, reach, spread, n, within):
    """Pain, dotted as an engraver would: thick at the sore spot, thinning
    along the muscle. Dots are round-capped strokes of no length, in four
    weights; none falls outside the arm."""
    dx, dy = aim[0] - o[0], aim[1] - o[1]; L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
    done, by = [], {}
    for _ in range(n * 8):
        t, s = abs(p.rng.gauss(0, .36)), p.rng.gauss(0, .42)
        w = 9 + spread * t
        x, y = o[0] + dx * (t * reach - 6) - dy * s * w, o[1] + dy * (t * reach - 6) + dx * s * w
        if t > 1 or not inside(within, x, y) or any((x - a) ** 2 + (y - b) ** 2 < (2.8 + 3.5 * t) ** 2 for a, b in done): continue
        done.append((x, y)); by.setdefault(min(3, int(t * 5)), []).append(f"M{x:.1f} {y:.1f}h0")
        if len(done) == n: break
    for k, d in sorted(by.items()):
        p.extra.append(f'<path class="vig__stipple" stroke-width="{3.4 - .6 * k:.1f}" d="{"".join(d)}"/>')


@fine
def elbow_sides():
    """Finger note, Fig. 4: where an elbow hurts. The same right arm hanging
    from a bar, from the palm side and from the back. The muscles that close
    the hand start at the inner elbow, those that open it at the outer one;
    both knobs are on the left here, because turning the arm over swaps the
    thumb's side with the little finger's."""
    p = Plate(600, 452, 23)
    p.ruled(8, 446, p.vignette(300, 226, 345, 240, .45))
    BY = 72                                       # the bar's top
    def draw(cls, d):
        bare = ' stroke="none"' if cls == "plate__paper" else ""
        p.extra.append(f'<path class="{cls}"{bare} d="{d}"/>')
    def finger(x, y0, y1, nail):
        c = _capsule((x, y0), (x, y1), 7.8, 16)
        lit = p.hatch(c, 0, 2.5, minlen=2, bow=.6, keep=lambda a, b: a > x + 1.5)
        draw("plate__paper", poly_d(c)); draw("eng eng--2", lit); draw("eng eng--3", poly_d(c))
        if nail: draw("eng eng--2", f"M{x - 3.6:.1f} {y1 - 3:.1f}v4.5q3.6 5 7.2 0v-4.5q-3.6 -2.6 -7.2 0")
        else: draw("eng eng--1", f"M{x - 5:.1f} {y0 + 22:.1f}q5 2.6 10 0M{x - 4:.1f} {y0 + 25:.1f}q4 2 8 0")
    def panel(X, palm):
        Y = BY + 72                               # the wrist
        L = _resample([(X - 24.5, Y), (X - 25, Y + 22), (X - 38, Y + 78), (X - 45, Y + 126), (X - 41, Y + 170), (X - 43, Y + 196), (X - 39, Y + 220), (X - 39, Y + 258), (X - 44, 462)], 60)
        R = _resample([(X + 24.5, Y), (X + 26, Y + 22), (X + 41, Y + 74), (X + 45, Y + 118), (X + 37, Y + 166), (X + 36, Y + 200), (X + 38, Y + 236), (X + 43, Y + 280), (X + 45, 462)], 60)
        arm = L + R[::-1]
        bar = rect(X - 82, BY, X + 82, BY + 17)
        knuckles = [(X - 24.7, 4), (X - 8.3, -1), (X + 8.1, -2), (X + 24.5, 2)]
        palmq = _resample([(X - 34, BY + 20), (X - 33, BY + 46), (X - 26.5, BY + 60), (X - 24.5, Y), (X + 24.5, Y), (X + 27, BY + 58), (X + 33, BY + 44), (X + 34, BY + 20)], 40)
        def grip():
            draw("plate__paper", poly_d(bar))
            draw("eng eng--2", p.hatch(bar, 0, 2.5, minlen=8, bow=.2, keep=lambda x, y: y > BY + 5))
            draw("eng eng--3", line_d(bar[0], bar[1]) + line_d(bar[3], bar[2]))
        def back_of_hand():
            side = [q for q in palmq if q[1] <= Y - 4]
            a, b = [q for q in side if q[0] < X], [q for q in side if q[0] > X]
            draw("plate__paper", poly_d(palmq)); draw("eng eng--3", smooth(a[:-1:2] + [L[0], L[1]]) + smooth([R[1], R[0]] + b[1::2] + [b[-1]]))
        # the arm first, so the hand closes over the wrist
        draw("plate__paper", poly_d(arm))
        d = ""
        for (x0, y0), (x1, y1) in list(zip(L, R))[1:]:          # strokes that go round the arm
            w = x1 - x0
            d += f"M{x0 + w * p.rng.uniform(.64, .74):.1f} {y0 + 4.5:.1f}Q{x0 + w * .88:.1f} {y0 + 4:.1f} {x1 - 1:.1f} {y1:.1f}M{x0 + 1:.1f} {y0:.1f}l{w * p.rng.uniform(.05, .1):.1f} 2"
        draw("eng eng--2", d); draw("eng eng--3", smooth(L[::3]) + smooth(R[::3]))
        O = (X - 29, Y + 197)
        _fibres(p, [O, (X - 24, Y + 162), (X - 12, Y + 114), (X - 5, Y + 60), (X - 1, Y + 18), (X, Y - 4)],
                [(0, 5), (.15, 10), (.42, 22), (.7, 14), (.9, 8), (1, 6)], 17)
        if palm:                                  # fingertips toward us, the thumb's pad, the palm's creases
            back_of_hand(); grip()
            for x, up in knuckles: finger(x, BY - 2 + up, BY + 22 + up * .4, True)
            draw("eng eng--1", f"M{X + 26} {BY + 38}q-16 8 -18 30M{X - 27} {BY + 42}q14 5 32 -1M{X - 14} {Y - 4}q14 4 28 0")
            draw("eng eng--2", p.hatch([(X - 30, BY + 36), (X - 12, BY + 42), (X - 14, BY + 66), (X - 22, BY + 66)], 78, 3, minlen=3))
            draw("eng eng--1", f"M{X - 18} {Y + 205}Q{X + 5} {Y + 216} {X + 29} {Y + 202}M{X - 10} {Y + 213}Q{X + 7} {Y + 221} {X + 23} {Y + 212}")
            th = _capsule((X + 31, BY + 46), (X + 45, BY + 15), 7.6, 16); tx = X + 38
        else:                                     # knuckles toward us, the point of the elbow
            grip(); back_of_hand()
            for x, up in knuckles: finger(x, BY - 1 + up, BY + 40 + up * .4, False)
            draw("eng eng--1", "".join(f"M{x:.1f} {BY + 53}L{X + (x - X) * .6:.1f} {Y - 3}" for x, _ in knuckles))
            ol = _resample([(X + 1, Y + 228), (X - 6, Y + 210), (X - 2, Y + 193), (X + 8, Y + 188), (X + 18, Y + 194), (X + 21, Y + 212), (X + 14, Y + 229)], 40)
            draw("plate__paper", poly_d(ol)); draw("eng eng--2", p.hatch([(max(x, X + 9 + 2 * math.sin(y)), y) for x, y in ol], 8, 2.6, minlen=2, bow=.5)); draw("eng eng--3", smooth(ol[::2]))
            th = _capsule((X - 31, BY + 46), (X - 45, BY + 18), 7.6, 16); tx = X - 38
        draw("plate__paper", poly_d(th)); draw("eng eng--2", p.hatch(th, 10, 2.5, minlen=2, keep=lambda x, y: x > tx)); draw("eng eng--3", poly_d(th))
        p.extra.append(f'<circle class="plate__paper" stroke="none" cx="{f(O[0])}" cy="{f(O[1])}" r="13"/>')
        _stipple(p, O, (X - 14, Y + 120), 116, 17, 230, arm)
        p.extra.append(f'<circle class="vig__weakline" cx="{f(O[0])}" cy="{f(O[1])}" r="14"/>')
        _clear(p, X - 46, X + 46, BY - 12, 452)   # nothing ruled behind the arm
        return O
    for X, palm, rows in ((216, True, [("name", "specimen", "inner", "локоть"), ("name", "specimen", "elbow", "изнутри"),
                                       ("says", "", "these muscles", "эти мышцы"), ("says", "", "close the", "сжимают"), ("says", "", "hand", "пальцы")]),
                          (506, False, [("name", "specimen", "outer", "локоть"), ("name", "specimen", "elbow", "снаружи"),
                                        ("says", "", "these muscles", "эти мышцы"), ("says", "", "open the", "разжимают"), ("says", "", "hand", "пальцы")])):
        ox, oy = panel(X, palm)
        x = X - 202
        for lang, w in (("en", 64), ("ru", 106)):       # from the end of the word, in each language
            p.extra.append(f'<path class="vig__lead" data-l="{lang}" d="M{x + w} {oy - 35}H{x + 126}L{ox - 15} {oy - 6}"/>')
        note(p, x, oy - 60, rows)
    return p.svg()


# ---------------------------------------------------------------- the talon-grip note's figures
def _phalanx(a, b, r0, r1, waist=.1, n=14):
    """One part of a finger: round at both ends, a little slimmer between
    the joints, r0 wide at a and r1 at b."""
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    at = lambda c, r, t: (c[0] + r * math.cos(t), c[1] + r * math.sin(t))
    def side(t, sg):
        r = (r0 + (r1 - r0) * t) * (1 - waist * math.sin(math.pi * t))
        return (a[0] + (b[0] - a[0]) * t - sg * r * math.sin(ang), a[1] + (b[1] - a[1]) * t + sg * r * math.cos(ang))
    back = [at(a, r0, ang + math.pi / 2 + math.pi * k / n) for k in range(n + 1)]
    tip = [at(b, r1, ang - math.pi / 2 + math.pi * k / n) for k in range(n + 1)]
    return back + [side(k / 12, -1) for k in range(1, 12)] + tip + [side(1 - k / 12, 1) for k in range(1, 12)]


def _digit(p, parts):
    """One finger side-on as a single outline: every part's line first, then
    every part's paper over them all, so no line crosses a joint. parts:
    (from, to, radius at from, radius at to), hand to tip. Shaded on the palm
    side with short strokes across the finger, longer towards the joints."""
    shapes = [_phalanx(*q) for q in parts]
    out = "".join(f'<path class="vig__digit" d="{poly_d(c)}"/>' for c in shapes)
    out += "".join(f'<path class="plate__paper" stroke="none" d="{poly_d(c)}"/>' for c in shapes)
    d = ""
    for k, (a, b, r0, r1) in enumerate(parts):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -uy, ux                                 # the palm side, hand to tip
        t = r0 * (.75 if k else .3)
        while t < L - r1 * (.55 if k < len(parts) - 1 else -.35):
            u = min(1, t / L); r = (r0 + (r1 - r0) * u) * (1 - .1 * math.sin(math.pi * u))
            if t > L: r *= math.sqrt(max(0, 1 - ((t - L) / r1) ** 2))
            h1, h0 = r - .6, r * (.5 - .22 * abs(2 * u - 1) + p.rng.uniform(-.1, .1))
            q = lambda h, e=0: (a[0] + ux * (t + e) + nx * h, a[1] + uy * (t + e) + ny * h)
            (x0, y0), (xm, ym), (x1, y1) = q(h0), q((h0 + h1) / 2, 1.3), q(h1)
            d += f"M{f(x0)} {f(y0)}Q{f(xm)} {f(ym)} {f(x1)} {f(y1)}"
            t += p.rng.uniform(2.7, 3.5)
    return out + f'<path class="eng eng--2" d="{d}"/>'


def _nail(a, b, r):
    """The nail on the back of the last joint, a->b: one short curved line."""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    nx, ny = uy, -ux                                     # the back of the finger
    at = lambda t, h: (a[0] + ux * t + nx * h, a[1] + uy * t + ny * h)
    q = [at(L * .45, r * .96), at(L * .5, r * .6), at(L * .85, r * .5), at(L + r * .62, r * .62)]
    return f'<path class="eng eng--2" d="{smooth(q)}"/>'


# the knuckle, the two joints and the tip of one finger on an edge whose lip
# is y = 0 and whose wall is x = 0: the tip bent back, the tip curled, and
# the same claw let down behind an incut edge's lip
FOLDED = ((-168, 66), (-124, -62), (-62, -20), (-20, -16))
CURLED = ((-174, 78), (-134, -40), (-68, -61), (-33, -15.5))
HOOKED = ((-174, 82), (-132, -34), (-65, -50), (-27, -6))


def _on_edge(p, wx, ey, S, joints, top, bot, lip=0):
    """A finger on an edge jutting from a wall face. lip: how far an incut
    edge's top falls from its lip to the wall."""
    M = lambda q: (wx + S * q[0], ey + S * q[1])
    p.solid([(wx, top), (wx + 22, top), (wx + 22, bot), (wx, bot)], 90, 2.4)
    edge = [M(q) for q in ((0, lip), (-50, 0), (-55, 4), (-54, 17), (-40, 32), (0, 44))]
    p.solid(edge, 28, 2.0, minlen=2)
    mcp, pip, dip, tip = map(M, joints)
    wrist = M((joints[0][0] - 4, joints[0][1] + 190))
    p.extra.append(_digit(p, [(wrist, mcp, 30 * S, 25 * S), (mcp, pip, 22 * S, 19.5 * S), (pip, dip, 19 * S, 17 * S), (dip, tip, 16.5 * S, 15.5 * S)])
                   + _nail(dip, tip, 16 * S))
    return M


@fine
def two_tips():
    """Talon note, Fig. 1: what the reader has just tried. One finger on one
    edge twice: the tip bent back and flat, held partly by what is stretched
    under the last joint (amber), and the tip curled in (green)."""
    p = Plate(600, 320, 41)
    p.ruled(6, 314, p.vignette(300, 170, 340, 160, .4))
    A = _on_edge(p, 262, 172, 1, FOLDED, 70, 320)
    B = _on_edge(p, 560, 172, 1, CURLED, 70, 320)
    for M, q, cls in ((A, FOLDED[2], "vig__weakline"), (B, CURLED[2], "vig__tgtline vig__tgtline--tendon")):
        x, y = M(q)
        p.extra.append(f'<circle class="{cls}" cx="{f(x)}" cy="{f(y)}" r="25"/>')
    label(p, 128, 36, "the tip bends back:|ligaments and skin help", "кончик выгнут назад:|связки и кожа помогают", "specimen", "middle", lead=[(176, 68), (194, 127)])
    label(p, 410, 36, "the tip is curled:|the muscle holds it", "кончик согнут:|держит мышца", "target", "middle", lead=[(456, 68), (479, 87)])
    return p.svg()


@fine
def incut():
    """Talon note, Fig. 2: the same claw on a flat edge and on an incut one."""
    p = Plate(600, 320, 43)
    p.ruled(6, 314, p.vignette(300, 170, 340, 160, .4))
    _on_edge(p, 262, 172, 1, CURLED, 70, 320)
    M = _on_edge(p, 560, 172, 1, HOOKED, 70, 320, lip=20)
    p.extra.append(f'<path class="vig__tgtline vig__tgtline--tendon" d="{line_d(M((-50, 0)), M((-1, 19.6)))}"/>')
    label(p, 128, 36, "flat edge:|all on the very tip", "плоская планка:|всё на самом кончике", "", "middle")
    label(p, 410, 36, "incut edge:|the tip hooks behind the lip", "планка с бортиком:|кончик цепляется за край", "target", "middle", lead=[(462, 68), (508, 168)])
    return p.svg()


@fine
def talon_card():
    """The claw alone, large: the share card and the shelf's thumb."""
    p = Plate(440, 400, 41)
    p.ruled(6, 394, p.vignette(220, 200, 260, 220, .4))
    M = _on_edge(p, 372, 196, 1.55, CURLED, 20, 400)
    x, y = M(CURLED[2])
    p.extra.append(f'<circle class="vig__tgtline vig__tgtline--tendon" cx="{f(x)}" cy="{f(y)}" r="38"/>')
    return p.svg()


# ---------------------------------------------------------------- the climbing shelf's teasers

# A teaser stands outside .vig, so it carries its own weights. It is shown at
# 218px on a computer and 116px on a phone: 290 units wide puts its lines at
# the notebook's size on screen, and nothing is hatched closer than 2.8.
TEASER_INK = {"rule": (.7, .36), "crease": (.9, .55), "hatch": (1, .72), "inner": (1.2, .8), "outline": (1.9, .92),
              "needle": (3, 1), "target": (2.1, 1), "specimen": (2.1, 1)}


class Teaser(Plate):
    """A Plate that paints in the order it is told and names its own inks."""
    def __init__(self, seed, cy=84):
        super().__init__(290, 181, seed)
        self.out = []
        self.ruled(8, 176, self.vignette(145, cy, 160, 96, .55), 7)
        self.draw("rule", "".join(self.o["sky"] + self.o["alt"]))

    def draw(self, ink, d, w=None):
        width, o = TEASER_INK[ink]
        tone = f' style="stroke:var(--ink-{ink})"' if ink in ("target", "specimen") else ""
        self.out.append(f'<path{tone} stroke-width="{w or width}"' + (f' stroke-opacity="{o}"' if o < 1 else "") + f' d="{d}"/>')

    def cover(self, q): self.out.append(f'<path style="fill:var(--bg)" stroke="none" d="{poly_d(q)}"/>')

    def shape(self, q, *hatch, ink="outline", **kw):
        self.cover(q)
        if hatch: self.draw("hatch", self.hatch(q, *hatch, **kw))
        self.draw(ink, poly_d(q))

    def digit(self, parts):
        """_digit in a teaser's weights: one outline round every part, the
        palm side shaded. parts as there, hand to tip."""
        shapes = [_phalanx(*q) for q in parts]
        for c in shapes: self.draw("outline", poly_d(c), 3.8)      # half of it shows
        for c in shapes: self.cover(c)
        d = ""
        for k, (a, b, r0, r1) in enumerate(parts):
            L = math.dist(a, b); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
            t = r0 * (.75 if k else .3)
            while t < L - r1 * (.55 if k < len(parts) - 1 else -.3):
                u = min(1, t / L); w = (r0 + (r1 - r0) * u) * (1 - .1 * math.sin(math.pi * u))
                if t > L: w *= math.sqrt(max(0, 1 - ((t - L) / r1) ** 2))
                h0, h1 = w * (.42 + self.rng.uniform(-.1, .1)), w - .8
                q = lambda h, e=0: (a[0] + ux * (t + e) - uy * h, a[1] + uy * (t + e) + ux * h)
                (x0, y0), (xm, ym), (x1, y1) = q(h0), q((h0 + h1) / 2, 1.3), q(h1)
                d += f"M{f(x0)} {f(y0)}Q{f(xm)} {f(ym)} {f(x1)} {f(y1)}"
                t += self.rng.uniform(3.2, 3.9)
        self.draw("hatch", d)

    def svg(self):
        return ('<svg viewBox="0 0 290 181" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
                'aria-hidden="true" focusable="false">' + "".join(self.out) + "</svg>\n")


@fine
def hammock():
    """Rest note's teaser: a finger lies in a hammock slung from its own
    hangboard, and the sore ring at its base is still there."""
    p = Teaser(8, 92)
    # the board, lit from the left, its three pockets in shade
    x0, x1, y0, y1 = 44, 238, 14, 44
    p.draw("outline", "M145 0V8")
    p.shape([(x1, y0), (x1 + 11, y0 - 6), (x1 + 11, y1 - 7), (x1, y1)], 90, 2.8)
    p.shape([(x0, y0), (x0 + 11, y0 - 6), (x1 + 11, y0 - 6), (x1, y0)])
    p.shape(rect(x0, y0, x1, y1))
    for x in (60, 124, 188): p.shape(rect(x, 23, x + 34, 34), 0, 2.8, ink="inner", bow=.2, keep=lambda a, b: b < 30)
    # the cloth's far edge and the cords
    L, R = (50, 92), (240, 92)
    for (x, y), top in ((L, 58), (R, 226)):
        p.draw("inner", line_d((top, y1), (x, y)) + line_d((top + (9 if top < 145 else -9), y1), (x, y)))
    front = _resample([L, (84, 113), (145, 127), (206, 113), R], 40)
    under = _resample([L, (76, 132), (145, 163), (214, 132), R], 40)
    back = _resample([L, (90, 104), (145, 112), (200, 104), R], 40)
    p.cover(back + under[::-1]); p.draw("inner", smooth(back[::2]))
    # the finger seen from its back: a whole nail, creases over both joints
    p.digit([((88, 97), (134, 105), 17.5, 17.5), ((134, 105), (176, 98), 17, 15.5), ((176, 98), (211, 80), 15.5, 13)])
    ang = -27
    nail = [(x, y) for x, y in ellipse(209, 78, 10.5, 7.2, rot=ang, n=24)]
    p.cover(nail); p.draw("inner", smooth(nail))
    p.draw("inner", "M130 91Q136 98 134 109M136 91Q142 98 140 108M173 85Q179 91 178 101M179 83Q185 89 184 98")
    for k in (0, 6, 12):
        p.draw("specimen", f"M{f(103 + k)} {f(84.6 + k * .1)}Q{f(109 + k)} {f(100 + k * .1)} {f(101 + k)} {f(118 + k * .1)}")
    # tucked in: the blanket over its base
    fold = _resample([(92, 77), (100, 90), (97, 106), (88, 118)], 20)
    tuck = _resample([L, (62, 82), (76, 76), (92, 77)], 20) + fold + [(70, 112), L]
    p.cover(tuck)
    p.draw("hatch", smooth([(60, 90), (74, 85), (90, 88)]) + smooth([(58, 97), (74, 95), (92, 98)]) + smooth([(68, 105), (78, 104), (90, 107)]))
    p.draw("outline", smooth(_resample([L, (62, 82), (76, 76), (92, 77)], 20)[::2]) + smooth(fold[::2]))
    p.draw("inner", smooth([(86, 77), (93.5, 90), (91, 104), (82, 115)]))
    # the cloth in front, its folds running to both ends
    cloth = front + under[::-1]
    p.cover(cloth)
    folds = ""
    for t in (.2, .4, .6, .8):
        q = [(a[0], a[1] + (b[1] - a[1]) * t) for a, b in zip(front, under)]
        folds += smooth(q[3 + int(8 * t):-3 - int(5 * (1 - t)):3])
    p.draw("hatch", folds)
    p.draw("hatch", p.hatch([q for q in cloth if q[0] > 150], 68, 3.8, keep=lambda x, y: x > 168))
    p.draw("outline", smooth(front[::2]) + smooth(under[::2]))
    return p.svg()


@fine
def claw():
    """Talon note's teaser: a curled finger whose tip is a claw, dug into a
    wooden edge. The claw is lines, as everything green is."""
    p = Teaser(4, 80)
    # the edge: its top, its front with the grain, its end in shade
    x0, x1, y0, y1 = 34, 244, 138, 168
    p.shape([(x0, y0), (x0 + 18, y0 - 16), (x1 + 18, y0 - 16), (x1, y0)])
    p.shape([(x1, y0), (x1 + 18, y0 - 16), (x1 + 18, y1 - 16), (x1, y1)], 90, 2.8)
    p.shape(rect(x0, y0, x1, y1), 0, 5.2, minlen=20, bow=.8)
    # two more fingers behind, let go, so it reads as a hand
    for dx, dy, tip in ((34, -7, (212, 76)), (18, -4, (204, 84))):
        p.digit([((80, 46), (146 + dx, 32 + dy), 20, 17), ((146 + dx, 32 + dy), (182 + dx, 50 + dy), 15.5, 14.5), ((182 + dx, 50 + dy), (tip[0] + 6, tip[1]), 14, 12)])
    # the claw, under the fingertip it grows from
    outer = _resample([(196, 86), (197, 106), (187, 122), (160, 133)], 24)
    inner = _resample([(160, 133), (169, 120), (171, 108), (166, 92)], 24)
    p.cover(outer + inner)
    p.draw("target", "".join(line_d(outer[k], inner[24 - k]) for k in range(8, 22, 2)), 1.5)
    p.draw("target", poly_d(outer + inner), 2.4)
    p.draw("inner", "M157 134L148 130L141 133M160 135L156 141L159 149")
    # the thumb, then the finger that does the work, in from the left
    p.digit([((30, 86), (84, 90), 15, 13.5), ((84, 90), (118, 100), 13, 11)])
    p.digit([((-30, 82), (76, 56), 31, 27), ((76, 56), (142, 36), 21, 19), ((142, 36), (179, 60), 18, 16.5), ((179, 60), (181, 88), 16, 14.5)])
    p.draw("inner", "M137 18Q143 22 143 28M143 17Q149 21 149 27M189 49Q184 53 179 52M192 55Q187 59 181 58")
    return p.svg()


@fine
def gauge():
    """Overgrip note's teaser: a hand hangs on a strength gauge and the needle
    is far past the green, in the amber. The palm is to us, as in
    elbow_sides; the zones are strokes, not blocks of colour."""
    p = Teaser(5)
    out, draw, paper, shape = p.out, p.draw, p.cover, p.shape

    # the case, its right side in shade, and the two rods the bar hangs from
    x0, x1, y0, y1 = 86, 204, 9, 82
    shape([(x1, y0), (x1 + 13, y0 - 6), (x1 + 13, y1 - 8), (x1, y1)], 90, 2.8)
    shape([(x0, y0), (x0 + 13, y0 - 6), (x1 + 13, y0 - 6), (x1, y0)])
    for x in (103, 182): shape(rect(x, y1, x + 5, 101), ink="inner")
    shape(rect(x0, y0, x1, y1))

    # the dial
    cx, cy, r = 145, 71, 52
    at = lambda q, a: (cx + q * math.sin(math.radians(a)), cy - q * math.cos(math.radians(a)))
    draw("inner", smooth(ellipse(cx, cy, r, r, 180, 360, 24)) + "".join(
        line_d(at(r, a), at(r - (10 if a % 45 == 0 else 6), a)) for a in range(-90, 91, 15)))
    for ink, a0, a1, n in (("target", -16, 16, 7), ("specimen", 52, 88, 8)):
        draw(ink, "".join(line_d(at(26, a0 + (a1 - a0) * k / (n - 1)), at(40, a0 + (a1 - a0) * k / (n - 1))) for k in range(n)))
    draw("needle", line_d(at(-8, 77), at(43, 77)))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="4.4" fill="currentColor" stroke="none"/>')

    # the hand: palm and wrist, then the bar, then the fingers closed over it
    by = 99
    left = _resample([(112, by + 17), (112, by + 38), (118, by + 54), (123, by + 66), (123, by + 82)], 20)
    right = _resample([(178, by + 17), (178, by + 40), (172, by + 54), (167, by + 66), (167, by + 82)], 20)
    paper(left + right[::-1])
    shade, y = "", by + 47
    for q, e in zip(right, right[1:]):              # short strokes that go round the wrist
        while q[1] <= y < e[1]:
            n = p.rng.uniform(9, 14)
            shade += f"M{f(q[0] - n)} {f(y + 1.6)}Q{f(q[0] - n * .4)} {f(y + 1.6)} {f(q[0] - 1)} {f(y)}"
            y += p.rng.uniform(3.2, 3.9)
    draw("hatch", shade)
    draw("crease", f"M164 {by + 34}Q151 {by + 42} 150 {by + 60}M120 {by + 40}Q134 {by + 45} 148 {by + 39}M129 {by + 70}Q139 {by + 74} 150 {by + 71}")
    draw("outline", smooth(left[::2]) + smooth(right[::2]))
    bar = rect(90, by, 200, by + 15)
    shape(bar, 0, 3.2, minlen=8, bow=.2, keep=lambda x, y: y > by + 5)
    for x, top, tip in ((121, 0, 19), (137, -5, 24), (153, -6, 25), (169, -3, 21)):
        c = _capsule((x, by + top), (x, by + tip), 7.7, 16)
        paper(c)
        draw("hatch", p.hatch([(max(a, x + 3.8), min(b, by + tip - 7)) for a, b in c], 0, 3.4, minlen=2, bow=.4))
        draw("outline", poly_d(c))
        ny = by + tip - 3
        nail = ellipse(x, ny + 2, 3.8, 4.7, n=16)
        paper(nail); draw("inner", smooth(nail))
        draw("crease", f"M{f(x - 4.3)} {f(by + top + 9)}q4.3 -2.2 8.6 0")
    thumb = _capsule((175, by + 43), (187, by + 17), 7.6, 16)
    paper(thumb)
    mid = lambda y: 181 - (y - by - 30) * .46 + 1.5       # the thumb's own middle line
    draw("hatch", p.hatch([(max(x, mid(y)), y) for x, y in thumb], 8, 3.4, minlen=2, bow=.4))
    draw("outline", poly_d(thumb))
    return p.svg()


MAKERS = {"still-life": still_life, "runestone": runestone, "chain": chain, "loop": loop,
          "mirror": mirror, "empty-chair": empty_chair, "chess-clock": chess_clock,
          "chess-table": chess_table, "training-board": training_board, "notebook": notebook,
          "route-notebook": route_notebook, "grip-trace": grip_trace, "traverse": traverse,
          "crimp-open": crimp_open, "forearm": forearm, "pulleys": pulleys,
          "trap": trap, "trap-five": trap_five, "trap-three": trap_three, "trap-corner": trap_corner,
          "tree": tree, "think-time": think_time, "scorebook": scorebook,
          "gap": gap, "gap-card": gap_card, "two-starts": two_starts, "floor-pull": floor_pull, "elbow-sides": elbow_sides,
          "two-tips": two_tips, "incut": incut, "talon-card": talon_card,
          "gauge": gauge, "hammock": hammock, "claw": claw}

if __name__ == "__main__":
    sys.stdout.write(MAKERS[sys.argv[1]]())

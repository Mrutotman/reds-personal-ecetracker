"""Small inline-SVG kit for problem diagrams. One figure is about 1–3 KB, uses the numbers of its own problem, and is drawn at real
size (13 px text), so it reads well on a phone. Pixels, y down. Labels: V_o or R_{12} gives a subscript.

Wire-up: DRAW = {template name: function(v) → Q or None}; v holds the template's local variables (v.a, v.K …). Never draw the answer.
"""
import math, re
from types import SimpleNamespace
from common import sig

INK, BLUE, RED, GREEN, ORANGE, GREY = "#222", "#1d4f91", "#b8322a", "#2e7d32", "#c96f00", "#8a9097"
LB, LR, LY, LG = "#dbe7f7", "#f7dcd8", "#fdf0cf", "#e8ebee"
r1 = lambda x: f"{x:.1f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(x) < .05 else f"{x:.1f}".rstrip("0").rstrip(".")
def n(x, k=4):
    """Plain-text number for a label."""
    if isinstance(x, complex): return n(x.real) if abs(x.imag) < 1e-9 else f"{n(x.real)} {'+' if x.imag > 0 else '−'} j{n(abs(x.imag))}"
    return sig(float(x), k).replace("-", "−") if x else "0"
def sg(x): return ("+ " if x >= 0 else "− ") + n(abs(x))


class Q:
    def __init__(self, alt=""): self.e, self.b, self.alt = [], [1e9, 1e9, -1e9, -1e9], alt
    def _b(self, *p):
        for x, y in p: self.b = [min(self.b[0], x), min(self.b[1], y), max(self.b[2], x), max(self.b[3], y)]
    def ln(self, *p, c=INK, w=1.6, d=None, fill="none", close=False):
        self._b(*p); s = "M" + "L".join(f"{r1(x)} {r1(y)}" for x, y in p) + ("Z" if close else "")
        self.e.append(f'<path d="{s}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"); return self
    def head(self, p, q, c=INK, s=8):
        a = math.atan2(q[1] - p[1], q[0] - p[0]); P = [q] + [(q[0] - s * math.cos(a + k), q[1] - s * math.sin(a + k)) for k in (.38, -.38)]
        self.e.append(f'<path d="M{"L".join(f"{r1(x)} {r1(y)}" for x, y in P)}Z" fill="{c}"/>'); return self
    def ar(self, *p, c=INK, w=1.6, d=None, both=False):
        a = math.atan2(p[-1][1] - p[-2][1], p[-1][0] - p[-2][0]); e = (p[-1][0] - 5 * math.cos(a), p[-1][1] - 5 * math.sin(a)); st = p[0]
        if both: a = math.atan2(p[0][1] - p[1][1], p[0][0] - p[1][0]); st = (p[0][0] - 5 * math.cos(a), p[0][1] - 5 * math.sin(a)); self.head(p[1], p[0], c)
        self.ln(st, *p[1:-1], e, c=c, w=w, d=d); self._b(p[-1]); return self.head(p[-2], p[-1], c)
    def rc(self, x, y, w, h, fill="none", c=INK, sw=1.5, r=0): self._b((x, y), (x + w, y + h)); self.e.append(f'<rect x="{r1(x)}" y="{r1(y)}" width="{r1(w)}" height="{r1(h)}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'); return self
    def ci(self, x, y, r, fill="none", c=INK, w=1.6, d=None, ry=None):
        ry = ry or r; self._b((x - r, y - ry), (x + r, y + ry)); self.e.append(f'<ellipse cx="{r1(x)}" cy="{r1(y)}" rx="{r1(r)}" ry="{r1(ry)}" fill="{fill}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + "/>"); return self
    def dot(self, x, y, c=INK, r=3.2): return self.ci(x, y, r, c, c, 0)
    def tx(self, x, y, s, a="m", c=INK, z=13, b=False, bg=False):
        s = str(s); L = len(re.sub(r"_\{([^}]+)\}|_(\w)", lambda m: (m[1] or m[2]), s)) * z * .56; x0 = x - {"m": L / 2, "s": 0, "e": L}[a]; self._b((x0, y - z * .85), (x0 + L, y + z * .35))
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        s = re.sub(r"_\{([^}]+)\}|_(\w)", lambda m: f'<tspan dy="3.5" font-size="{z*.74:.1f}">{m[1] or m[2]}</tspan><tspan dy="-3.5">​</tspan>', s)
        if bg: self.e.append(f'<rect x="{r1(x0-2)}" y="{r1(y-z*.85)}" width="{r1(L+4)}" height="{r1(z*1.2)}" fill="#fff"/>')
        self.e.append(f'<text x="{r1(x)}" y="{r1(y)}" text-anchor="{dict(m="middle", s="start", e="end")[a]}" font-size="{z}" fill="{c}"' + (' font-weight="700"' if b else "") + f">{s}</text>"); return self
    def dim(self, p, q, t, off=12, c=GREY):
        """Dimension line with a centred label. off: label distance (down/right positive)."""
        self.ar(p, q, c=c, w=1.1, both=True); mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        return self.tx(mx, my + (off + 4 if off > 0 else off + 2), t) if abs(p[1] - q[1]) < abs(p[0] - q[0]) else self.tx(mx + off, my + 4, t, "s" if off > 0 else "e")
    def cv(self, f, a, b, X, Y, c=BLUE, w=2.2, k=80, d=None): return self.ln(*[(X(a + (b - a) * i / k), Y(f(a + (b - a) * i / k))) for i in range(k + 1)], c=c, w=w, d=d)
    def svg(self):
        p = 6; x, y, X, Y = self.b; w, h = X - x + 2 * p, Y - y + 2 * p
        return (f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="{r1(x-p)} {r1(y-p)} {r1(w)} {r1(h)}" width="{w+30:.0f}" style="max-width:100%" role="img" aria-label="{self.alt or "Diagram of the problem"}" '
                f'font-family="Inter,system-ui,sans-serif">{"".join(self.e)}</svg></div>')
    # ---------- circuit parts (straight, between two points)
    def _t(self, p, q):
        L = math.dist(p, q); u = ((q[0] - p[0]) / L, (q[1] - p[1]) / L); return L, lambda s, t: (p[0] + u[0] * s - u[1] * t, p[1] + u[1] * s + u[0] * t)
    def lab(self, p, q, t, side, off=15):
        if not t: return self
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        return self.tx(mx, my - off, t) if side == "t" else self.tx(mx, my + off + 10, t) if side == "b" else self.tx(mx + off, my + 4, t, "s") if side == "r" else self.tx(mx - off, my + 4, t, "e")
    def res(self, p, q, t="", side="t"):
        L, f = self._t(p, q); m = L / 2 - 18; self.ln(p, f(m, 0), *[f(m + 3 + 6 * i, 6 if i % 2 else -6) for i in range(6)], f(m + 36, 0), q); return self.lab(p, q, t, side)
    def ind(self, p, q, t="", side="t"):
        L, f = self._t(p, q); m = L / 2 - 20; P = [p]
        for i in range(4): P += [f(m + 10 * i + 5 - 5 * math.cos(a * math.pi / 8), -8 * math.sin(a * math.pi / 8)) for a in range(9)]
        self.ln(*P, q); return self.lab(p, q, t, side)
    def cap(self, p, q, t="", side="r"):
        L, f = self._t(p, q); m = L / 2; self.ln(p, f(m - 3.5, 0)); self.ln(f(m + 3.5, 0), q); [self.ln(f(m + k, -11), f(m + k, 11), w=2.2) for k in (-3.5, 3.5)]; return self.lab(p, q, t, side, 18)
    def src(self, p, q, t="", side="l"):
        L, f = self._t(p, q); m = L / 2; c = f(m, 0); self.ln(p, f(m - 15, 0)); self.ln(f(m + 15, 0), q); self.ci(*c, 15, "#fff"); self.tx(c[0], c[1] - 3, "+", z=12); self.tx(c[0], c[1] + 11, "−", z=12); return self.lab(p, q, t, side, 22)
    def term(self, x, y): return self.ci(x, y, 3.2, "#fff")
    # ---------- block diagrams
    def bk(self, x, y, t, red=False):
        """Block whose left edge is x, centred on y. 'num|den' draws a fraction. Returns the right edge."""
        P = str(t).split("|"); W = max(34, max(len(re.sub(r"[_{}]", "", s)) for s in P) * 7.3 + 16); H = 40 if len(P) > 1 else 30; self.rc(x, y - H / 2, W, H, LR if red else LB, RED if red else BLUE, r=4)
        if len(P) > 1: self.tx(x + W / 2, y - 5, P[0]); self.ln((x + 6, y), (x + W - 6, y), w=1.1); self.tx(x + W / 2, y + 14, P[1])
        else: self.tx(x + W / 2, y + 4.5, P[0])
        return x + W
    def sj(self, x, y, w="+", s=None, nn=None):
        self.ci(x, y, 10, LY, ORANGE); self.ln((x - 7, y - 7), (x + 7, y + 7), c=ORANGE, w=1); self.ln((x - 7, y + 7), (x + 7, y - 7), c=ORANGE, w=1)
        if w: self.tx(x - 16, y - 6, w, z=12)
        if s: self.tx(x + 9, y + 21, s, z=13, c=RED if s == "−" else INK)
        if nn: self.tx(x + 9, y - 13, nn, z=12)
        return self


def loop(fwd, H=None, dist=None, R="R", C="C", inner=None, tags=True):
    """Negative-feedback loop. fwd: blocks left to right; H: feedback block (None = unity); dist: index of the block a disturbance D enters before;
    inner: (i, text) local feedback around block i."""
    q = Q("Block diagram of the feedback loop"); y = 0; q.tx(-14, 4, R, "e"); q.ar((-10, 0), (24, 0)); q.sj(34, 0, s="−"); x = 44
    for i, t in enumerate(fwd):
        if inner and inner[0] == i:
            q.ar((x, 0), (x + 24, 0)); jx = x + 34; q.sj(jx, 0, s="−"); x = jx + 10; q.ar((x, 0), (x + 20, 0)); X = q.bk(x + 20, 0, t); q.ln((X, 0), (X + 16, 0)); q.dot(X + 16, 0); w = q.bk((x + 20 + X) / 2 - 17, 46, inner[1], True)
            q.ar((X + 16, 0), (X + 16, 46), (w, 46)); q.ar(((x + 20 + X) / 2 - 17, 46), (jx, 46), (jx, 10)); x = X + 16; continue
        if dist == i: q.ar((x, 0), (x + 22, 0)); q.sj(x + 32, 0, nn="+"); q.ar((x + 32, -44), (x + 32, -10)); q.tx(x + 32, -50, "D"); x += 42
        q.ar((x, 0), (x + 22, 0)); x = q.bk(x + 22, 0, t)
    b = 84 if inner else 52; q.ar((x, 0), (x + 50, 0)); q.dot(x + 22, 0); q.tx(x + 56, 4, C, "s"); m = (34 + x + 22) / 2
    if H is None: q.ar((x + 22, 0), (x + 22, b - 8), (34, b - 8), (34, 10))
    else: W = max(34, max(len(s) for s in str(H).split("|")) * 7.3 + 16); q.ar((x + 22, 0), (x + 22, b), (m + W / 2, b)); q.bk(m - W / 2, b, H, True); q.ar((m - W / 2, b), (34, b), (34, 10))
    return q


def axes(q, x0, x1, y0, y1, ox, oy, xl="", yl=""):
    q.ar((x0, oy), (x1, oy), c="#555", w=1.1); q.ar((ox, y1), (ox, y0), c="#555", w=1.1)
    if xl: q.tx(x1 + 5, oy + 4, xl, "s")
    if yl: q.tx(ox + 7, y0 + 6, yl, "s")


def stems(x, start=0, name="x[n]", w=None, col=BLUE, q=None, ox=0, oy=0, vals=True):
    q = q or Q("Stem plot"); st = 40 if any(len(n(t, 3)) > 3 for t in x) else 28; m = max(1, max(max(x), 0) - min(min(x), 0)); s = 62 / m; X = lambda k: ox + st * k; axes(q, X(min(start, 0)) - 16, X(max(start + len(x) - 1, 0)) + 24, oy - max(max(x), 0) * s - 32, oy + 4, X(0), oy, "n", "")
    q.tx(X(max(start + len(x) - 1, 0)) + 30, oy - max(max(x), 0) * s - 20, name, "s", BLUE)
    for i, v in enumerate(x):
        k = start + i; q.ln((X(k), oy), (X(k), oy - v * s), c=col, w=2.2); q.dot(X(k), oy - v * s, col, 3.6)
        if vals: q.tx(X(k) + (9 if k == 0 and v > 0 else 0), oy - v * s + (-8 if v >= 0 else 17), n(v, 3), z=12)
        q.tx(X(k) - (9 if k == 0 and v < 0 else 0), oy + (15 if v >= 0 else -6), n(k), z=11, c="#666")
    return q


def pz(poles=(), zeros=(), pt=None, circle=False, lab=None, W=230):
    """Pole-zero map. poles/zeros: complex numbers. pt: (value, label) test point."""
    q = Q("Pole-zero map"); A = [complex(z) for z in [*poles, *zeros] + ([pt[0]] if pt else [])]; lo = min([z.real for z in A] + [0]); hi = max([z.real for z in A] + [0]); im = max([abs(z.imag) for z in A] + [0]); s = min(W / max(hi - lo, 1e-9), 70 / im if im else 1e9); X = lambda z: z.real * s; Y = lambda z: -z.imag * s
    t = max(26, im * s + 22); axes(q, lo * s - 28, max(hi, 0) * s + 30, -t, t, 0, 0, "σ", "jω"); seen = {}
    for z in map(complex, poles):
        k = seen.get(z, 0); seen[z] = k + 1; x, y = X(z), Y(z); [q.ln((x - 5.5, y - 5.5 * e), (x + 5.5, y + 5.5 * e), c=BLUE, w=2.4) for e in (1, -1)]
        if k: q.tx(x + 9, y + 18, "double", "s", z=11)
        if not k: q.tx(x - (8 if z == 0 or z.imag else 0), y + (-9 if z.imag > 0 else 20), n(z), "e" if z.imag or z == 0 else "m", z=12)
    for z in map(complex, zeros): q.ci(X(z), Y(z), 5.2, "#fff", RED, 2.2); q.tx(X(z), Y(z) + 20, n(z), z=12, c=RED)
    if pt: z = complex(pt[0]); q.dot(X(z), Y(z), ORANGE, 4); q.tx(X(z) - 8, Y(z) - 8, pt[1], "e", ORANGE)
    return q


def ns(d): return SimpleNamespace(**{k: v for k, v in d.items() if k.isidentifier()})

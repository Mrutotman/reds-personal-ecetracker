"""Small circuit/diagram kit on matplotlib: absolute coordinates, one look for every figure.

c = Ckt(); c.res((0, 0), (0, 3), "R_1", "l"); ...; c.save(slug, name)
Labels: "V_CC" becomes V with a subscript CC. side = l, r, t or b (which side of the part the label sits on).
c.at(x, y) shifts the origin, for figures made of several panels.
"""
import math, re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import patches as P

ROOT = Path(__file__).resolve().parents[2]
BLUE, RED, GREEN, ORANGE, GREY, INK = "#1d4f91", "#b8322a", "#2e7d32", "#c96f00", "#8a9097", "#222"
LBLUE, LRED, LYEL, LGREY = "#dbe7f7", "#f7dcd8", "#fdf0cf", "#e8ebee"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "mathtext.fontset": "custom", "mathtext.rm": "Inter", "mathtext.it": "Inter:italic",
                     "mathtext.bf": "Inter:bold", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "path",
                     "svg.hashsalt": "ecet", "axes.edgecolor": "#444", "axes.labelcolor": "#222", "xtick.color": "#444", "ytick.color": "#444"})


def T(s, b=False):
    s = s.replace("\\_", "_\u200b")   # \_ = a real underscore
    f = "bf" if b else "rm"
    return re.sub(r"([A-Za-zα-ωΩΦΨ]+)_(\{[^}]+\}|[A-Za-z0-9]+)", lambda m: r"$\math%s{%s_{%s}}$" % (f, m[1], m[2].strip("{}").replace(" ", r"\ ").replace("-", "{-}")), s)


def save(fig, slug, name):
    out = ROOT / "content" / slug / "fig"; out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.svg", bbox_inches="tight", pad_inches=0.14, facecolor="white", metadata={"Date": None})
    plt.close(fig)


class Ckt:
    def __init__(self, U=.36, fs=11.5, lw=1.6):
        self.U, self.fs, self.lw, self.o = U, fs, lw, (0, 0)
        self.fig, self.ax = plt.subplots(figsize=(4, 4)); self.ax.axis("off"); self.ax.set_aspect("equal")

    def at(self, x, y): self.o = (x, y); return self
    def _p(self, p): return p[0] + self.o[0], p[1] + self.o[1]

    def line(self, pts, c=INK, lw=None, ls="-", z=2):
        q = [self._p(p) for p in pts]; self.ax.plot(*zip(*q), color=c, lw=lw or self.lw, ls=ls, zorder=z, solid_capstyle="round", solid_joinstyle="round")
    w = line

    def poly(self, pts, fc=INK, ec=INK, lw=None, z=3):
        self.ax.add_patch(P.Polygon([self._p(p) for p in pts], closed=True, fc=fc, ec=ec, lw=lw or self.lw, zorder=z, joinstyle="round"))

    def circ(self, p, r, fc="white", ec=INK, lw=None, z=3): self.ax.add_patch(P.Circle(self._p(p), r, fc=fc, ec=ec, lw=lw or self.lw, zorder=z))
    def box(self, x, y, w, h, t=None, fc=LBLUE, ec=BLUE, fs=None, c=INK, r=.1, bold=False):
        X, Y = self._p((x, y)); self.ax.add_patch(P.FancyBboxPatch((X, Y), w, h, boxstyle=f"round,pad=0,rounding_size={r}" if r else "square,pad=0", fc=fc, ec=ec, lw=1.4, zorder=3))
        if t: self.txt((x + w / 2, y + h / 2), t, fs=fs, c=c, bold=bold)

    def txt(self, p, s, c=INK, fs=None, ha="center", va="center", bold=False, bg=None, rot=0):
        X, Y = self._p(p); self.ax.text(X, Y, T(s, bold), color=c, fontsize=fs or self.fs, ha=ha, va=va, zorder=6, fontweight="bold" if bold else "normal", linespacing=1.35, rotation=rot,
                                        bbox=dict(fc=bg, ec="none", pad=1.5) if bg else None)

    def title(self, x, y, t, note=None, fs=None):
        self.txt((x, y), t, bold=True, va="top", fs=fs or self.fs)
        if note: self.txt((x, y - .75 * .36 / self.U), note, c="#555", fs=(fs or self.fs) - 1, va="top")

    def dot(self, *ps):
        for p in ps: self.circ(p, .09, fc=INK, z=5)

    def term(self, p, t=None, side="l", c=INK):
        self.circ(p, .12, z=5); self.lab(p, t, side, .3, c)

    def lab(self, p, t, side, off, c=INK, fs=None):
        if not t: return
        dx, dy, ha, va = {"l": (-off, 0, "right", "center"), "r": (off, 0, "left", "center"), "t": (0, off, "center", "bottom"), "b": (0, -off, "center", "top")}[side]
        self.txt((p[0] + dx, p[1] + dy), t, c=c, ha=ha, va=va, fs=fs)

    def arrow(self, p, q, c=BLUE, lw=1.8, t=None, side="t", off=.25, both=False, head=10):
        self.ax.update_datalim([self._p(p), self._p(q)])
        self.ax.annotate("", self._p(q), self._p(p), annotation_clip=False, arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=c, lw=lw, mutation_scale=head, shrinkA=0, shrinkB=0), zorder=5)
        if t: self.lab(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), t, side, off, c)

    # ── two-terminal parts from p to q ──
    def _seg(self, p, q, body, t, side, off, c=INK):
        L = math.dist(p, q); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L; m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        f = lambda a, n=0: (m[0] + a * ux - n * uy, m[1] + a * uy + n * ux)
        self.w([p, f(-body / 2)]); self.w([f(body / 2), q]); self.lab(m, t, side, off, c); return f

    def res(self, p, q, t=None, side="r", c=INK):
        f = self._seg(p, q, 1.2, t, side, .42, c); self.w([f(-.6)] + [f(-.6 + .1 + i * .2, .23 * (1 if i % 2 == 0 else -1)) for i in range(6)] + [f(.6)])

    def cap(self, p, q, t=None, side="t"):
        f = self._seg(p, q, .24, t, side, .52)
        for a in (-.12, .12): self.w([f(a, -.38), f(a, .38)], lw=self.lw * 1.35)

    def ind(self, p, q, t=None, side="r", n=4):
        f = self._seg(p, q, 1.4, t, side, .45); r = 1.4 / n / 2; pts = []
        for i in range(n):
            for th in np.linspace(math.pi, 0, 14): pts.append(f(-.7 + r * (2 * i + 1) + r * math.cos(th), 1.25 * r * math.sin(th)))
        self.w(pts)

    def diode(self, p, q, t=None, side="r", kind="", off=.45):
        """Anode at p, cathode at q."""
        f = self._seg(p, q, .5, t, side, off); self.poly([f(-.25, .27), f(-.25, -.27), f(.25, 0)], fc=INK); lw = self.lw * 1.25
        b = {"zener": [f(.4, .4), f(.25, .28), f(.25, -.28), f(.1, -.4)], "schottky": [f(.12, .2), f(.12, .3), f(.25, .3), f(.25, -.3), f(.38, -.3), f(.38, -.2)],
             "tunnel": [f(.1, .3), f(.25, .3), f(.25, -.3), f(.1, -.3)]}.get(kind, [f(.25, .3), f(.25, -.3)])
        self.w(b, lw=lw)
        if kind == "varactor": self.w([f(.4, .3), f(.4, -.3)], lw=lw)
        if kind in ("led", "laser", "photo"):
            s = 1 if side in "lb" else 1
            for k in (-.12, .22):
                a, b = f(k, .42), f(k + .3, .82)
                if kind == "photo": a, b = b, a
                self.arrow(a, b, c=ORANGE, lw=1.3, head=7)

    def batt(self, p, q, t=None, side="l", signs=True):
        """Negative terminal at p, positive at q."""
        f = self._seg(p, q, .24, t, side, .6); self.w([f(-.12, .22), f(-.12, -.22)], lw=self.lw * 1.7); self.w([f(.12, .42), f(.12, -.42)])
        if signs: g = f(.38, -.36 if side in "l" else .36); self.txt(g, "+", fs=self.fs)

    def src(self, p, q, t=None, side="l", kind="ac"):
        """Circle source, + at q (current arrow points p to q)."""
        f = self._seg(p, q, 1.1, t, side, .72); m = f(0)
        if kind == "dep": self.poly([f(-.62), f(0, .48), f(.62), f(0, -.48)], fc="white"); self.w([f(-.62), f(-.55)]); self.txt(f(.25), "+", fs=self.fs - 1); self.txt(f(-.25), "−", fs=self.fs - 1); return
        self.circ(m, .55)
        if kind == "ac": x = np.linspace(-.32, .32, 30); self.w([(m[0] + a, m[1] + .18 * math.sin(a / .32 * math.pi)) for a in x], z=4)
        elif kind == "i": self.arrow(f(-.34), f(.36), c=INK, lw=1.5, head=9)
        else: self.txt(f(.25), "+", fs=self.fs); self.txt(f(-.25), "−", fs=self.fs)

    def switch(self, p, q, t=None, side="t"):
        f = self._seg(p, q, 1, t, side, .62); self.w([f(-.5), f(.4, .42)]); self.circ(f(-.5), .09, z=5); self.circ(f(.5), .09, z=5)

    def gnd(self, p):
        self.w([p, (p[0], p[1] - .25)])
        for i, k in enumerate((.36, .23, .1)): self.w([(p[0] - k, p[1] - .25 - .13 * i), (p[0] + k, p[1] - .25 - .13 * i)])

    def rail(self, x0, x1, y, t, xt=None): self.w([(x0, y), (x1, y)]); self.lab(((x0 + x1) / 2 if xt is None else xt, y), t, "t", .16)

    # ── transistors: centre at p; collector/drain up, emitter/source down, both at x + .55; control lead ends at x - .8 ──
    def bjt(self, p, kind="npn"):
        x, y = p; self.circ((x + .12, y), .72, fc="white", ec=GREY, lw=1.1, z=2.5); self.w([(x - .8, y), (x - .2, y)], z=4); self.w([(x - .2, y - .42), (x - .2, y + .42)], lw=self.lw * 1.9, z=4)
        self.w([(x - .2, y + .18), (x + .55, y + .55), (x + .55, y + 1)], z=4); self.w([(x - .2, y - .18), (x + .55, y - .55), (x + .55, y - 1)], z=4)
        a, b = (x - .2, y - .18), (x + .5, y - .525)
        self.arrow(a, b, c=INK, lw=.1, head=14) if kind == "npn" else self.arrow(b, (x - .1, y - .23), c=INK, lw=.1, head=14)

    def fet(self, p, kind="j", ch="n"):
        x, y = p; w = self.w; w([(x - .8, y), (x - .2, y)], z=4) if kind == "j" else (w([(x - .8, y), (x - .28, y)], z=4), w([(x - .28, y - .45), (x - .28, y + .45)], z=4))
        for a, b in {"j": [(-.5, .5)], "d": [(-.55, .55)], "e": [(-.55, -.25), (-.14, .14), (.25, .55)]}[kind]: w([(x - .1, y + a), (x - .1, y + b)], lw=self.lw * 2, z=4)
        w([(x - .1, y + .38), (x + .55, y + .38), (x + .55, y + 1)], z=4); w([(x - .1, y - .38), (x + .55, y - .38), (x + .55, y - 1)], z=4)
        if kind == "j":
            w([(x - .2, y), (x - .1, y)], z=4); self.poly([(x - .14, y), (x - .42, y + .15), (x - .42, y - .15)] if ch == "n" else [(x - .46, y), (x - .18, y + .15), (x - .18, y - .15)], lw=.5, z=5)
        else:
            w([(x - .1, y), (x + .55, y), (x + .55, y - .38)], z=4); self.poly([(x - .06, y), (x + .22, y + .14), (x + .22, y - .14)] if ch == "n" else [(x + .3, y), (x + .02, y + .14), (x + .02, y - .14)], lw=.5, z=5)

    # ── small plots inside a panel ──
    def plot(self, x, y, c=BLUE, lw=2, ls="-", z=3): self.line(list(zip(x, y)), c=c, lw=lw, ls=ls, z=z)
    def axes(self, x0, x1, y0, y1, ox=0, oy=0, xl=None, yl=None):
        self.arrow((x0, oy), (x1, oy), c="#444", lw=1.1, head=8); self.arrow((ox, y0), (ox, y1), c="#444", lw=1.1, head=8)
        if xl: self.txt((x1, oy - .3), xl, c="#444", fs=self.fs - 1, ha="right", va="top")
        if yl: self.txt((ox + .2, y1), yl, c="#444", fs=self.fs - 1, ha="left", va="top")

    def save(self, slug, name):
        a = self.ax; a.autoscale_view(); x0, x1 = a.get_xlim(); y0, y1 = a.get_ylim(); a.margins(0); a.set_xlim(x0, x1); a.set_ylim(y0, y1)
        self.fig.set_size_inches((x1 - x0) * self.U, (y1 - y0) * self.U); a.set_position([0, 0, 1, 1]); save(self.fig, slug, name)

"""Figures for ECEN 301 Electromagnetics. Run: python3 tools/courses/em_figs.py [names…]  → content/em/fig/*.svg"""
import sys
from ckt import *
S = "em"; FIG = {}
def fig(f): FIG[f.__name__] = f; return f
def iso(x, y, z): return (y - .55 * x, z - .42 * x)
def ax3(c, L=3, names="xyz"):
    for v, n, d in (((1, 0, 0), names[0], (-.25, -.2)), ((0, 1, 0), names[1], (.28, 0)), ((0, 0, 1), names[2], (0, .28))):
        q = iso(*(L * k for k in v)); c.arrow((0, 0), q, c="#444", lw=1.2, head=9); c.txt((q[0] + d[0], q[1] + d[1]), n, c="#444")
def arc(K, o, r, a, b, **k): t = np.radians(np.linspace(a, b, 40)); K.line([(o[0] + r * math.cos(x), o[1] + r * math.sin(x)) for x in t], **k)
def gx(w=5.2, h=3, xl=None, yl=None):
    f, a = plt.subplots(figsize=(w, h)); a.set_xlabel(xl or ""); a.set_ylabel(yl or ""); return f, a

@fig
def proj():
    c = Ckt(); c.arrow((0, 0), (5.2, 0), c=RED, lw=2.4); c.txt((5.5, 0), "B", c=RED, bold=True); c.arrow((0, 0), (3.2, 2.4), lw=2.4); c.txt((3.3, 2.75), "A", c=BLUE, bold=True)
    c.line([(3.2, 2.4), (3.2, 0)], ls="--", c=GREY); c.txt((3.4, 1.2), "part of A perpendicular to B", ha="left", c="#555"); c.line([(3, 0), (3, .2), (3.2, .2)], lw=1.1); arc(c, (0, 0), .9, 0, 37, c=INK, lw=1.2); c.txt((1.25, .42), "θ")
    c.arrow((0, -.5), (3.2, -.5), c=GREEN, both=True, lw=1.5); c.txt((1.6, -.95), "projection of A on B = |A| cos θ", c=GREEN); c.save(S, "proj")
@fig
def cross():
    c = Ckt(); c.poly([(0, 0), (3, -.6), (4.6, .7), (1.6, 1.3)], fc=LBLUE, ec=BLUE, lw=1); c.arrow((0, 0), (3, -.6), lw=2.4); c.arrow((0, 0), (1.6, 1.3), c=RED, lw=2.4); c.arrow((0, 0), (0, 3), c=GREEN, lw=2.4)
    c.txt((3.2, -.85), "A", c=BLUE, bold=True); c.txt((1.6, 1.65), "B", c=RED, bold=True); c.txt((.25, 3.1), "A × B", c=GREEN, bold=True, ha="left"); c.txt((2.45, .4), "area", c=BLUE); arc(c, (0, 0), .85, -11, 39, lw=1.2, z=5); c.txt((1.1, .22), "θ"); c.save(S, "cross")
@fig
def coords():
    c = Ckt(U=.4)
    for i, t in enumerate(("Cartesian (x, y, z)", "Cylindrical (ρ, φ, z)", "Spherical (r, θ, φ)")):
        c.at(i * 6, 0); ax3(c); c.txt((.3, -2.3), t, bold=True); X, Y, Z = 1.5, 1.7, 1.9; p, q = iso(X, Y, Z), iso(X, Y, 0); c.line([p, q], ls="--", c=GREY); c.dot(p); c.txt((p[0] + .3, p[1] + .15), "P", bold=True)
        if i == 0:
            c.line([q, iso(X, 0, 0)], ls="--", c=GREY); c.line([q, iso(0, Y, 0)], ls="--", c=GREY); a, b = iso(X, Y / 2, 0), iso(X / 2, Y, 0); c.txt((a[0], a[1] - .28), "y", c=BLUE); c.txt((b[0] + .25, b[1] - .1), "x", c=BLUE); c.txt((q[0] + .25, (p[1] + q[1]) / 2), "z", c=BLUE)
        else:
            t = np.linspace(0, math.atan2(Y, X), 30); c.line([iso(1.1 * math.cos(k), 1.1 * math.sin(k), 0) for k in t], c=RED, lw=1.5); m = iso(1.55 * math.cos(.45), 1.55 * math.sin(.45), 0); c.txt((m[0], m[1] - .1), "φ", c=RED)
            c.line([(0, 0), q], c=BLUE if i == 1 else GREY, ls="-" if i == 1 else "--", lw=1.8)
            if i == 1: c.txt((q[0] * .6 + .2, q[1] * .6 + .22), "ρ", c=BLUE); c.txt((q[0] + .25, (p[1] + q[1]) / 2), "z", c=BLUE)
            else: c.line([(0, 0), p], c=BLUE, lw=2); c.txt((p[0] * .6 + .22, p[1] * .6 - .15), "r", c=BLUE); arc(c, (0, 0), .85, math.degrees(math.atan2(p[1], p[0])), 90, c=GREEN, lw=1.5); c.txt((.42, 1.12), "θ", c=GREEN)
    c.save(S, "coords")
@fig
def grad():
    f, a = gx(4.2, 3.2, "x", "y"); X, Y = np.meshgrid(np.linspace(-3, 3, 80), np.linspace(-2.2, 2.2, 80)); V = 9 - X ** 2 - 1.8 * Y ** 2; cs = a.contour(X, Y, V, levels=[1, 3, 5, 7], colors=GREY, linewidths=1.3); a.clabel(cs, fmt=lambda v: f"V = {v:g}", fontsize=8.5)
    for x, y in ((-2, -.9), (2, .9), (-1.6, 1.15), (1.6, -1.15)): a.annotate("", (x + 2 * x * -.22, y + 3.6 * y * -.22), (x, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2)); a.plot(x, y, "o", color=BLUE, ms=4)
    a.text(0, 0, "peak", ha="center", va="center", color="#444"); a.set_xticks([]); a.set_yticks([]); save(f, S, "grad")
@fig
def divcurl():
    c = Ckt(U=.42)
    for i, (t, n, col) in enumerate((("Source", "divergence > 0, curl = 0", RED), ("Sink", "divergence < 0, curl = 0", BLUE), ("Circulation", "divergence = 0, curl ≠ 0", GREEN))):
        c.at(i * 5.4, 0); c.txt((0, -2.3), t, bold=True); c.txt((0, -2.85), n, c="#555", fs=10)
        if i < 2:
            for k in range(8): u = (math.cos(k * math.pi / 4), math.sin(k * math.pi / 4)); a, b = (.45 * u[0], .45 * u[1]), (1.75 * u[0], 1.75 * u[1]); c.arrow(*((a, b) if i == 0 else (b, a)), c=col)
            c.circ((0, 0), .16, fc=col, ec=col)
        else:
            for r in (.7, 1.2, 1.7):
                for s in (0, 180): arc(c, (0, 0), r, s + 8, s + 160, c=col, lw=1.8); e = math.radians(s + 160); p = (r * math.cos(e), r * math.sin(e)); c.arrow(p, (p[0] - .22 * math.sin(e), p[1] + .22 * math.cos(e)), c=col)
    c.save(S, "divcurl")
@fig
def divthm():
    c = Ckt(); c.box(0, 0, 6, 3, fc="white", ec=BLUE, r=0); [c.line([(x, 0), (x, 3)], c=GREY, lw=1.1, z=4) for x in (2, 4)]; c.line([(0, 1.5), (6, 1.5)], c=GREY, lw=1.1, z=4)
    for x in (2, 4):
        for y in (.75, 2.25): c.arrow((x, y), (x + .7, y), c=RED); c.arrow((x, y), (x - .7, y), c=RED)
    for p, q in (((0, .75), (-.9, .75)), ((0, 2.25), (-.9, 2.25)), ((6, .75), (6.9, .75)), ((6, 2.25), (6.9, 2.25)), ((1, 3), (1, 3.9)), ((3, 3), (3, 3.9)), ((5, 3), (5, 3.9)), ((1, 0), (1, -.9)), ((3, 0), (3, -.9)), ((5, 0), (5, -.9))): c.arrow(p, q)
    c.txt((3, -1.4), "red: cancels at shared walls     blue: leaves through the outer surface", c="#555", fs=10.5); c.save(S, "divthm")
@fig
def stokes():
    c = Ckt()
    for i in range(3):
        for j in range(2):
            x, y = 2 * i, 2 * j; d = .3
            for p, q in (((x + d, y + d), (x + 2 - d, y + d)), ((x + 2 - d, y + d), (x + 2 - d, y + 2 - d)), ((x + 2 - d, y + 2 - d), (x + d, y + 2 - d)), ((x + d, y + 2 - d), (x + d, y + d))): c.arrow(p, q, c="#c98f8a", lw=1.4, head=8)
    c.line([(0, 0), (6, 0), (6, 4), (0, 4), (0, 0)], c=BLUE, lw=2.6)
    for p, q in (((2.5, 0), (3.4, 0)), ((6, 1.6), (6, 2.5)), ((3.5, 4), (2.6, 4)), ((0, 2.4), (0, 1.5))): c.arrow(p, q, lw=2.6, head=15)
    c.txt((6.35, 2.9), "path C", c=BLUE, ha="left"); c.circ((7.2, 1), .28); c.circ((7.2, 1), .07, fc=INK); c.txt((7.2, .4), "normal out\nof the page", fs=10, va="top"); c.save(S, "stokes")

def dipole(a, same=False, xl=3, yl=2.1, eq=False):
    Y, X = np.mgrid[-yl:yl:200j, -xl:xl:240j]; q = ((-1, 1), (1, 1 if same else -1)); Ex = Ey = V = 0
    for x0, s in q: r2 = (X - x0) ** 2 + Y ** 2 + 1e-4; Ex = Ex + s * (X - x0) / r2 ** 1.5; Ey = Ey + s * Y / r2 ** 1.5; V = V + s / np.sqrt(r2)
    st = []
    for x0, s in q:
        if s > 0: st += [(x0 + .16 * math.cos(t), .16 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 17)[:-1] + .01]
    a.streamplot(X, Y, Ex, Ey, color=BLUE, linewidth=1.1, density=30, start_points=st, integration_direction="forward", arrowsize=.9, broken_streamlines=False)
    if eq: a.contour(X, Y, V, levels=[-2, -1, -.55, -.25, 0, .25, .55, 1, 2], colors=RED, linewidths=1.1, linestyles="--")
    for x0, s in q: a.add_patch(P.Circle((x0, 0), .17, fc=RED if s > 0 else BLUE, ec="white", zorder=5)); a.text(x0, -.012, "+" if s > 0 else "−", color="white", ha="center", va="center", zorder=6, fontsize=12)
    a.set(xlim=(-xl, xl), ylim=(-yl, yl), aspect="equal"); a.axis("off")
@fig
def fieldlines():
    f, A = plt.subplots(1, 2, figsize=(7.4, 2.8)); dipole(A[0]); dipole(A[1], True); A[0].set_title("Opposite charges", fontsize=11); A[1].set_title("Equal charges", fontsize=11); save(f, S, "fieldlines")
@fig
def equi():
    f, a = plt.subplots(figsize=(4.8, 3.3)); dipole(a, eq=True); save(f, S, "equi")
@fig
def gauss():
    c = Ckt(U=.4); c.circ((0, 0), 1.5, fc=LBLUE, ec=BLUE); c.circ((0, 0), .16, fc=RED, ec=RED, z=6); c.txt((.35, -.3), "Q", c=RED)
    for k in range(8): u = (math.cos(k * math.pi / 4 + .39), math.sin(k * math.pi / 4 + .39)); c.arrow((1.5 * u[0], 1.5 * u[1]), (2.15 * u[0], 2.15 * u[1]))
    c.txt((0, -2.75), "Point charge: sphere", bold=True); c.txt((0, -3.3), "area 4πr²", c="#555")
    c.at(6.2, 0); c.poly([(-1, -1.4), (1, -1.4), (1, 1.4), (-1, 1.4)], fc=LBLUE, ec=BLUE); 
    for y in (1.4, -1.4): c.ax.add_patch(P.Ellipse(c._p((0, y)), 2, .55, fc="#eef4fc", ec=BLUE, lw=1.6, zorder=4))
    c.line([(0, -2.1), (0, 2.1)], c=RED, lw=3, z=5); c.txt((.25, 2.2), "ρ_L", c=RED, ha="left")
    for y in (-.7, .3): c.arrow((1, y), (1.75, y)); c.arrow((-1, y), (-1.75, y))
    c.txt((0, -2.75), "Line: cylinder", bold=True); c.txt((0, -3.3), "side area 2πρL", c="#555")
    c.at(12.4, 0); c.poly([(-2.2, -.5), (1.4, -.5), (2.2, .5), (-1.4, .5)], fc=LRED, ec=RED); c.poly([(-.7, -1.2), (.7, -1.2), (.7, 1.2), (-.7, 1.2)], fc="#dbe7f7bb", ec=BLUE, z=4); c.arrow((0, 1.2), (0, 2)); c.arrow((0, -1.2), (0, -2)); c.txt((2.1, -.4), "ρ_S", c=RED)
    c.txt((0, -2.75), "Sheet: pillbox", bold=True); c.txt((0, -3.3), "area 2A", c="#555"); c.save(S, "gauss")
@fig
def sphereD():
    f, a = gx(4.8, 2.7, "distance from the centre, r", "flux density, D"); x = np.linspace(0, 1, 50); y = np.linspace(1, 4, 100); a.plot(x, x, color=BLUE, lw=2.3); a.plot(y, 1 / y ** 2, color=BLUE, lw=2.3); a.plot([1, 1], [0, 1], "--", color=GREY, lw=1.2); a.set_xticks([1]); a.set_xticklabels(["a"]); a.set_yticks([]); a.set(xlim=(0, 4), ylim=(0, 1.2))
    a.text(.3, .62, "∝ r", color=BLUE, ha="center"); a.text(1.75, .5, "∝ 1/r²", color=BLUE); save(f, S, "sphereD")
@fig
def image():
    c = Ckt(); c.poly([(-3.2, -.12), (3.2, -.12), (3.2, .12), (-3.2, .12)], fc=LGREY, ec=GREY); c.gnd((3, -.12)); c.txt((-3.2, .4), "V = 0", ha="left"); c.circ((0, 2), .28, fc=RED, ec=RED); c.txt((0, 2), "+", c="white", bold=True); c.txt((.5, 2.05), "Q", ha="left", bold=True)
    c.circ((0, -2), .28, fc="white", ec=BLUE); c.txt((0, -2.02), "−", c=BLUE, bold=True); c.txt((.5, -1.95), "−Q (image)", ha="left", c=BLUE); c.line([(0, 1.7), (0, -1.7)], ls="--", c=GREY); c.txt((-.25, 1), "h", ha="right"); c.txt((-.25, -1), "h", ha="right"); c.save(S, "image")
@fig
def polar():
    c = Ckt(); c.box(0, 0, 6, 3.2, fc="#fbf7ea", ec="#bba75c", r=0); c.box(-.45, 0, .3, 3.2, fc=LRED, ec=RED, r=0); c.box(6.15, 0, .3, 3.2, fc=LBLUE, ec=BLUE, r=0)
    for j in range(3): c.txt((-.8, .55 + j * 1.05), "+", c=RED, bold=True); c.txt((6.8, .55 + j * 1.05), "−", c=BLUE, bold=True)
    for i in range(4):
        for j in range(3):
            x, y = .75 + 1.5 * i, .55 + 1.05 * j; c.ax.add_patch(P.Ellipse((x, y), 1.15, .56, fc="white", ec=GREY, lw=1.2, zorder=4)); c.txt((x - .32, y), "−", c=BLUE, bold=True); c.txt((x + .32, y), "+", c=RED, bold=True)
    c.arrow((1.2, 3.75), (4.8, 3.75), t="applied field E"); c.save(S, "polar")
@fig
def bound():
    c = Ckt(); c.poly([(-3.4, 0), (3.4, 0), (3.4, 2.6), (-3.4, 2.6)], fc="#eef4fc", ec="none", lw=.1, z=1); c.poly([(-3.4, -2.6), (3.4, -2.6), (3.4, 0), (-3.4, 0)], fc="#fdf0cf", ec="none", lw=.1, z=1); c.line([(-3.4, 0), (3.4, 0)], lw=2); c.line([(0, -2.5), (0, 2.5)], ls="--", c=GREY)
    t2 = math.atan(4 * math.tan(math.radians(25))); a, b = (-2.4 * math.sin(math.radians(25)), 2.4 * math.cos(math.radians(25))), (2.6 * math.sin(t2), -2.6 * math.cos(t2)); c.arrow(a, (0, 0), lw=2.3); c.arrow((0, 0), b, c=RED, lw=2.3)
    arc(c, (0, 0), 1.1, 90, 115, lw=1.3); c.txt((-.35, 1.45), "θ_1"); arc(c, (0, 0), .8, -90, -90 + math.degrees(t2), lw=1.3); c.txt((.72, -1.02), "θ_2"); c.txt((3.2, 2), "medium 1\nε_{r1} = 1", ha="right"); c.txt((-3.2, -2), "medium 2\nε_{r2} = 4", ha="left"); c.txt((-1.45, 1.7), "D_1", c=BLUE); c.txt((2.5, -1.75), "D_2", c=RED); c.save(S, "bound")
@fig
def caps():
    c = Ckt(U=.42); c.poly([(-1.8, .55), (1.4, .55), (2, 1), (-1.2, 1)], fc=LRED, ec=RED); c.poly([(-1.8, -.65), (1.4, -.65), (2, -.2), (-1.2, -.2)], fc=LBLUE, ec=BLUE); c.arrow((-2.1, .55), (-2.1, -.65), c=INK, lw=1.2, both=True, head=8); c.txt((-2.4, -.05), "d"); c.txt((.1, .78), "area S", fs=10); c.txt((0, -2.3), "Parallel plates", bold=True)
    for i, (t, fc) in enumerate((("Coaxial (end view)", LBLUE), ("Spherical (cut)", LBLUE))):
        c.at(6 + 5.6 * i, 0); c.circ((0, 0), 1.65, fc="white", ec=BLUE, lw=3 if i == 0 else 2.6); c.circ((0, 0), .55, fc=LRED, ec=RED); c.arrow((0, 0), (.55 * .8, .55 * .6), c=INK, lw=1.2, head=7); c.txt((-.12, .2), "a", fs=10.5); c.arrow((0, 0), (1.62 * .85, -1.62 * .52), c=INK, lw=1.2, head=8); c.txt((.75, -.85), "b"); c.txt((0, -2.3), t, bold=True); c.txt((-.95, .5), "ε_r")
    c.save(S, "caps")
@fig
def wire():
    c = Ckt()
    for i, (t, d) in enumerate((("current out of the page", 1), ("current into the page", -1))):
        c.at(i * 6, 0)
        for r in (.95, 1.5, 2.05):
            for s in (45, 225): arc(c, (0, 0), r, s, s + 180, lw=1.6, c=BLUE); e = math.radians(s); p = (r * math.cos(e), r * math.sin(e)); c.arrow(p, (p[0] - d * .12 * math.sin(e), p[1] + d * .12 * math.cos(e)), head=13)
        c.circ((0, 0), .42, fc=LYEL, ec=ORANGE, lw=2)
        if d > 0: c.circ((0, 0), .11, fc=INK)
        else: c.line([(-.24, -.24), (.24, .24)], z=5, lw=2); c.line([(-.24, .24), (.24, -.24)], z=5, lw=2)
        c.txt((0, -2.6), t); c.txt((2.3, 0), "H", c=BLUE, ha="left", bold=True)
    c.save(S, "wire")
@fig
def solidH():
    f, a = gx(4.8, 2.7, "distance from the centre, ρ", "H"); x = np.linspace(0, 1, 50); y = np.linspace(1, 4, 100); a.plot(x, x, color=BLUE, lw=2.3); a.plot(y, 1 / y, color=BLUE, lw=2.3); a.axvspan(0, 1, color=LYEL); a.set_xticks([1]); a.set_xticklabels(["a"]); a.set_yticks([1]); a.set_yticklabels([T("I / 2πa")]); a.set(xlim=(0, 4), ylim=(0, 1.2)); a.text(.5, 1.08, "inside", ha="center"); a.text(1.75, .68, "∝ 1/ρ", color=BLUE); a.text(.62, .35, "∝ ρ", color=BLUE); save(f, S, "solidH")
@fig
def coils():
    c = Ckt(U=.4); c.box(-2.6, -.8, 5.2, 1.6, fc="#eef4fc", ec=GREY, r=0)
    for k in range(9): x = -2.3 + .575 * k; c.circ((x, .98), .2, fc=LYEL, ec=ORANGE); c.circ((x, .98), .05, fc=INK); c.circ((x, -.98), .2, fc=LYEL, ec=ORANGE); c.line([(x - .09, -1.07), (x + .09, -.89)], lw=1.2, z=5); c.line([(x - .09, -.89), (x + .09, -1.07)], lw=1.2, z=5)
    for y in (-.4, 0, .4): c.arrow((-2.2, y), (2.2, y))
    c.txt((0, -2.5), "Solenoid: H = NI / d", bold=True); c.at(7, 0); c.circ((0, 0), 2, fc="#eef4fc", ec=GREY); c.circ((0, 0), 1, ec=GREY)
    for k in range(16): t = k * math.pi / 8 + .2; c.line([(.9 * math.cos(t), .9 * math.sin(t)), (2.1 * math.cos(t), 2.1 * math.sin(t))], c=ORANGE, lw=2.4, z=4)
    for s in (100, 220, 340): arc(c, (0, 0), 1.5, s, s + 90, lw=2, c=BLUE, z=5); e = math.radians(s + 90); p = (1.5 * math.cos(e), 1.5 * math.sin(e)); c.arrow(p, (p[0] - .15 * math.sin(e), p[1] + .15 * math.cos(e)))
    c.txt((0, -2.5), "Toroid: H = NI / 2πρ", bold=True); c.save(S, "coils")
@fig
def torque():
    c = Ckt(); 
    for y in (-1.6, -.5, .6, 1.7): c.arrow((-3.4, y), (3.6, y), c="#9db9dd", lw=1.2)
    c.txt((3.85, .05), "B", c=BLUE, bold=True); u = (math.cos(math.radians(115)), math.sin(math.radians(115))); a, b = (2 * u[0], 2 * u[1]), (-2 * u[0], -2 * u[1]); c.line([a, b], lw=5, c=ORANGE); 
    for p, s in ((a, 1), (b, 0)): c.circ(p, .32, fc=LYEL, ec=ORANGE, z=5); (c.circ(p, .08, fc=INK, z=6) if s else [c.line([(p[0] - .16, p[1] - .16 * k), (p[0] + .16, p[1] + .16 * k)], z=6) for k in (1, -1)])
    c.arrow((a[0], a[1] + .35), (a[0], a[1] + 1.3), c=RED, lw=2.3); c.arrow((b[0], b[1] - .35), (b[0], b[1] - 1.3), c=RED, lw=2.3); c.txt((a[0] - .3, a[1] + 1.1), "F", c=RED, bold=True, ha="right"); c.txt((b[0] + .3, b[1] - 1.1), "F", c=RED, bold=True, ha="left")
    n = (math.cos(math.radians(25)), math.sin(math.radians(25))); c.arrow((0, 0), (2 * n[0], 2 * n[1]), c=GREEN, lw=2.4); c.txt((2.05 * n[0] + .25, 2 * n[1] + .3), "m", c=GREEN, bold=True); c.line([(0, 0), (1.5, 0)], ls="--", c=GREY); arc(c, (0, 0), 1.1, 0, 25, lw=1.2); c.txt((1.4, .25), "θ"); c.save(S, "torque")
@fig
def hyst():
    f, a = gx(4.6, 3.3); h = np.linspace(-3, 3, 200); g = lambda x, s: np.tanh(1.1 * (x + s)) ; a.fill_between(h, g(h, -.9), g(h, .9), color=LBLUE); a.plot(h, g(h, .9), color=BLUE, lw=2.2); a.plot(h, g(h, -.9), color=BLUE, lw=2.2); a.axhline(0, color="#444", lw=1); a.axvline(0, color="#444", lw=1); a.plot([0, 0], [g(0, .9), g(0, -.9)], "o", color=RED); a.plot([.9, -.9], [0, 0], "o", color=GREEN)
    a.annotate(T("remanence B_r"), (0, g(0, .9)), (-2.95, 1.12), color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=1)); a.annotate(T("coercive force H_c"), (.9, 0), (1.25, -.42), color=GREEN, arrowprops=dict(arrowstyle="-", color=GREEN, lw=1)); a.text(2.95, .06, "H", ha="right"); a.text(.08, 1.28, "B"); a.text(1.9, 1.1, "saturation", color="#555", ha="center"); a.set(xlim=(-3, 3), ylim=(-1.2, 1.4)); a.axis("off"); save(f, S, "hyst")
@fig
def core():
    c = Ckt(U=.4); c.box(0, 0, 5, 4, fc=LGREY, ec=GREY, r=0); c.box(1, 1, 3, 2, fc="white", ec=GREY, r=0); c.poly([(3.95, 1.8), (5.05, 1.8), (5.05, 2.2), (3.95, 2.2)], fc="white", ec="white", z=4); c.line([(4, 1.8), (5, 1.8)], c=GREY, z=5); c.line([(4, 2.2), (5, 2.2)], c=GREY, z=5); c.txt((5.3, 2), "air gap", ha="left", c=RED)
    for k in range(5): y = 1.2 + .4 * k; c.line([(-.2, y - .1), (1.2, y + .1)], c=ORANGE, lw=2.6, z=5)
    c.line([(-.2, 1.1), (-1.3, 1.1)], c=ORANGE); c.line([(-.2, 2.9), (-1.3, 2.9)], c=ORANGE); c.line([(-.2, 2.9), (0, 2.85)], c=ORANGE); c.arrow((-1.3, 2.9), (-.6, 2.9), c=ORANGE); c.txt((-1, 3.25), "I"); c.txt((-.65, 2), "N", c=ORANGE)
    c.line([(.5, 3.2), (.5, 3.5), (4.5, 3.5), (4.5, 2.5)], ls="--", z=5); c.arrow((2.1, 3.5), (3, 3.5), c=INK); c.txt((2.5, 3.0), "Φ" , bg="white")
    c.at(9.5, 0); c.src((0, .6), (0, 3.4), "NI", "l", "dc"); c.w([(0, 3.4), (0, 3.8), (3.4, 3.8)]); c.res((3.4, 3.8), (3.4, 2), "S_{core}"); c.res((3.4, 2), (3.4, .2), "S_{gap}", c=RED); c.w([(3.4, .2), (0, .2), (0, .6)]); c.arrow((1.1, 3.8), (2, 3.8), t="Φ", c=INK); c.save(S, "core")
@fig
def dots():
    c = Ckt(U=.42)
    for i, (up, sg) in enumerate(((True, "v_2 = + M di_1/dt"), (False, "v_2 = − M di_1/dt"))):
        c.at(i * 6.6, 0); c.w([(-1.2, 3), (0, 3)]); c.w([(-1.2, 0), (0, 0)]); c.ind((0, 0), (0, 3)); c.ind((1.4, 3), (1.4, 0)); c.w([(1.4, 3), (2.6, 3)]); c.w([(1.4, 0), (2.6, 0)]); c.term((-1.2, 3)); c.term((-1.2, 0)); c.term((2.6, 3), "+", "r"); c.term((2.6, 0), "−", "r"); c.arrow((-1.05, 3), (-.35, 3)); c.txt((-.7, 3.4), "i_1", c=BLUE); c.txt((.7, 3.3), "M"); c.txt((2.75, 1.5), "v_2", ha="left")
        c.circ((-.38, 2.45), .12, fc=RED, ec=RED); c.circ((1.8, 2.45 if up else .55), .12, fc=RED, ec=RED); c.txt((.7, -.9), ["v_2 = + M ", "v_2 = − M "][i] + "(di_1 / dt)", bold=False)
    c.save(S, "dots")
@fig
def rail():
    c = Ckt()
    for i in range(6):
        for j in range(3):
            if i > 3 and j == 1: continue
            x, y = .7 + i * 1.05, .55 + j * .95; c.line([(x - .1, y - .1), (x + .1, y + .1)], c="#9db9dd", lw=1.3); c.line([(x - .1, y + .1), (x + .1, y - .1)], c="#9db9dd", lw=1.3)
    c.line([(6.8, 3), (0, 3), (0, 0), (6.8, 0)], lw=2.4); c.line([(4.4, -.25), (4.4, 3.25)], c=ORANGE, lw=5); c.arrow((4.5, 1.5), (5.6, 1.5), c=GREEN, lw=2.3); c.txt((5.8, 1.5), "v", c=GREEN, bold=True, bg="white"); c.txt((0, 3.45), "x x x : B into the page", c=BLUE, ha="left", fs=10); c.arrow((7.2, 0), (7.2, 3), c=INK, both=True, lw=1.2, t="l", side="r"); c.save(S, "rail")
@fig
def wave():
    c = Ckt(U=.42); z = np.linspace(0, 4 * math.pi, 160); k = .62; E = 1.5 * np.sin(z); c.arrow((0, 0), (9, 0), c="#444", lw=1.2); c.txt((9.25, 0), "z", ha="left"); c.arrow((0, 0), (0, 2.2), c=BLUE, lw=1.2); c.txt((0, 2.5), "E (x direction)", c=BLUE); c.arrow((0, 0), (-1.1, -1.2), c=RED, lw=1.2); c.txt((-1.2, -1.5), "H (y direction)", c=RED)
    H = 1.3 * np.sin(z); c.plot(k * z, E, c=BLUE); c.plot(k * z - .55 * H, -.6 * H, c=RED)
    for i in range(5, 160, 9): c.line([(k * z[i], 0), (k * z[i], E[i])], c=BLUE, lw=.8); c.line([(k * z[i], 0), (k * z[i] - .55 * H[i], -.6 * H[i])], c=RED, lw=.8)
    c.arrow((5.2, 2.1), (7.2, 2.1), c=GREEN, t="direction of travel"); c.save(S, "wave")
@fig
def skin():
    f, a = gx(4.8, 2.8, "depth into the conductor", "field"); x = np.linspace(0, 4, 300); a.plot(x, np.exp(-x), "--", color=RED, lw=1.6); a.plot(x, np.exp(-x) * np.cos(2.2 * x), color=BLUE, lw=2.2); a.axhline(0, color="#444", lw=.8); a.plot([1, 1, 0], [0, math.exp(-1), math.exp(-1)], ":", color=INK); a.set_xticks([1, 2, 3]); a.set_xticklabels(["δ", "2δ", "3δ"]); a.set_yticks([0, .368, 1]); a.set_yticklabels(["0", "36.8%", "100%"]); a.set(xlim=(0, 4), ylim=(-.45, 1.08)); a.text(1.55, .27, "envelope", color=RED); save(f, S, "skin")
@fig
def line():
    c = Ckt(U=.42); c.term((-1, 2.6)); c.w([(-1, 2.6), (0, 2.6)]); c.res((0, 2.6), (2, 2.6), "R Δz", "t"); c.ind((2, 2.6), (4.2, 2.6), "L Δz", "t"); c.w([(4.2, 2.6), (7.6, 2.6)]); c.res((4.9, 2.6), (4.9, 0), "G Δz", "l"); c.cap((6.4, 2.6), (6.4, 0), "C Δz", "r"); c.dot((4.9, 2.6), (6.4, 2.6), (4.9, 0), (6.4, 0)); c.w([(-1, 0), (7.6, 0)]); [c.term(p) for p in ((-1, 0), (7.6, 0), (7.6, 2.6))]; c.arrow((-1, -.6), (7.6, -.6), c=INK, both=True, lw=1.1, t="short length Δz", side="b"); c.save(S, "line")
@fig
def swave():
    f, a = gx(5.6, 2.9, "distance from the load", "voltage magnitude"); d = np.linspace(0, 1.25, 500); g = .5; a.plot(d, abs(1 + g * np.exp(-4j * math.pi * d)), color=BLUE, lw=2.3); a.axhline(1.5, ls="--", color=RED, lw=1); a.axhline(.5, ls="--", color=GREEN, lw=1); a.text(1.26, 1.5, T("V_{max}"), color=RED, va="center"); a.text(1.26, .5, T("V_{min}"), color=GREEN, va="center"); a.annotate("", (.5, 1.62), (1, 1.62), arrowprops=dict(arrowstyle="<->", color=INK)); a.text(.75, 1.68, "λ/2", ha="center"); a.set_xticks([0, .25, .5, .75, 1]); a.set_xticklabels(["load", "λ/4", "λ/2", "3λ/4", "λ"]); a.set_yticks([]); a.set(xlim=(0, 1.25), ylim=(0, 1.85)); save(f, S, "swave")

if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(FIG), "figures")

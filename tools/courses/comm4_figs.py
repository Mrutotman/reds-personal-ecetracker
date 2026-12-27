"""Lesson figures for ECEN 304 Transmission Media and Antennas. Run: python3 tools/courses/comm4_figs.py [names…]  → content/comm4/fig/*.svg"""
import sys
from ckt import *
S = "comm4"; FIG = {}
CU = "#e9b872"; pi = np.pi
def fig(f): FIG[f.__name__] = f; return f
def ar(c, a, b, col=INK, lw=1.4, both=False): c.arrow(a, b, c=col, lw=lw, both=both)
def par(c, x, y, s=1, h=1, feed=True):
    """Dish with its vertex at (x, y), open to the right for s=1."""
    t = np.linspace(-1, 1, 41); c.line(list(zip(x + s * .42 * h * t ** 2, y + h * t)), c=BLUE, lw=3); feed and (c.line([(x, y), (x + s * .6 * h, y)], lw=1.3), c.circ((x + s * .6 * h, y), .09, fc=RED, ec=RED))
def ground(c, a, b, y): c.line([(a, y), (b, y)], c="#7a6a4f", lw=2); [c.line([(x, y), (x - .16, y - .18)], c="#7a6a4f", lw=.9) for x in np.arange(a + .25, b, .4)]
def arc(c, p, r, a, b, col=INK, lw=1.2, z=5): t = np.radians(np.linspace(a, b, 40)); c.line(list(zip(p[0] + r * np.cos(t), p[1] + r * np.sin(t))), c=col, lw=lw, z=z)

@fig
def lines():
    c = Ckt(U=.36); X = (0, 4.2, 8.4, 12.7, 17.2); y = -1.9
    c.at(X[0], 0); [c.circ((s * .8, 0), .22, fc=CU, ec=ORANGE) for s in (1, -1)]; ar(c, (-.8, -.55), (.8, -.55), "#555", 1.1, True); c.txt((0, -.9), "D", fs=10); c.txt((0, y), "Open wire", bold=True)
    c.at(X[1], 0); c.box(-1.2, -.33, 2.4, .66, None, fc=LYEL, ec=GREY, r=.3); [c.circ((s * .8, 0), .2, fc=CU, ec=ORANGE) for s in (1, -1)]; c.txt((0, y), "Twin lead", bold=True)
    c.at(X[2], 0); [(c.circ((s * .47, 0), .45, fc=col, ec=GREY), c.circ((s * .47, 0), .2, fc=CU, ec=ORANGE)) for s, col in ((1, LBLUE), (-1, LRED))]; c.circ((0, 0), 1.12, fc="none", ec=GREY); c.txt((0, y), "Twisted pair", bold=True)
    c.at(X[3], 0); c.circ((0, 0), 1.2, fc=LGREY, ec=GREY); c.circ((0, 0), .95, fc=LYEL, ec=ORANGE, lw=3); c.circ((0, 0), .24, fc=CU, ec=ORANGE); c.txt((0, y), "Coaxial", bold=True)
    c.at(X[4], 0); c.box(-1.4, -.5, 2.8, .7, None, fc=LYEL, ec=GREY, r=0); c.box(-1.4, -.66, 2.8, .16, None, fc=CU, ec=ORANGE, r=0); c.box(-.4, .2, .8, .16, None, fc=CU, ec=ORANGE, r=0); c.txt((0, .7), "w", fs=10); c.txt((0, -.15), "h", fs=10); c.txt((0, y), "Microstrip", bold=True); c.save(S, "lines")
@fig
def lumped():
    c = Ckt(U=.42); c.term((0, 2)); c.term((0, 0)); c.line([(.1, 2), (.7, 2)]); c.res((.7, 2), (3, 2), "R", "t"); c.ind((3, 2), (5.6, 2), "L", "t"); c.line([(5.6, 2), (10.5, 2)]); c.line([(.1, 0), (10.5, 0)]); c.term((10.6, 2)); c.term((10.6, 0)); c.res((6.6, 2), (6.6, 0), "G", "r"); c.cap((8.8, 2), (8.8, 0), "C", "r"); c.dot((6.6, 2), (6.6, 0), (8.8, 2), (8.8, 0)); c.txt((5.3, -.7), "one short piece; the line is many of these in a row", fs=10, c="#555"); c.save(S, "lumped")
@fig
def standing():
    c = Ckt(U=.42); x = np.linspace(0, 9, 400); k = 2 * pi / 6
    for i, (t, g, col) in enumerate((("matched, Γ = 0, SWR = 1", 0, GREEN), ("SWR = 3, Γ = 0.5", .5, BLUE), ("shorted, Γ = −1, SWR = ∞", -1, RED))):
        y = -3 * i; c.line([(0, y), (9, y)], c=GREY, lw=1); c.plot(x, y + np.abs(1 + g * np.exp(-2j * k * (9 - x))), c=col); c.box(9, y - .1, .35, 1.2, None, fc=LBLUE if i < 2 else INK, ec=BLUE if i < 2 else INK, r=0); c.txt((9.7, y + 1.0), t.split(", ")[0], ha="left", c=col, bold=True); c.txt((9.7, y + .4), ", ".join(t.split(", ")[1:]), ha="left", fs=10.5); c.txt((-.3, y + 1), "|V|", ha="right", fs=10.5)
    ar(c, (1.5, -9 + 2.65 - .1), (4.5, -9 + 2.55), "#555", 1.1, True) if 0 else None
    for a in (3, 6): c.line([(a, -6), (a, -6.25)], c="#555", lw=1)
    ar(c, (3, -6.45), (6, -6.45), "#555", 1.2, True); c.txt((4.5, -6.85), "λ/2 between nulls", fs=10.5); c.txt((9.2, -6.85), "load", fs=10.5); c.save(S, "standing")
@fig
def smith():
    c = Ckt(U=.5); R = 4; c.circ((0, 0), R, fc="white", ec=INK, lw=2); c.line([(-R, 0), (R, 0)], c="#777", lw=1.2, z=4); C = "#aebccd"
    for r in (.2, .5, 1, 2, 5): c.circ((R * r / (r + 1), 0), R / (r + 1), fc="none", ec=BLUE if r == 1 else C, lw=1.8 if r == 1 else 1); c.txt((R * (r - 1) / (r + 1) + .06, .22), f"{r:g}", fs=9, ha="left", c=BLUE, bg="white")
    th = np.tan(np.linspace(0, pi / 2 * .995, 90))
    for X in (.2, .5, 1, 2, 5):
        for s in (1, -1): z = th + 1j * s * X; g = (z - 1) / (z + 1); c.plot(R * g.real, R * g.imag, c=C, lw=1); e = (1j * s * X - 1) / (1j * s * X + 1); c.txt((1.1 * R * e.real, 1.08 * R * e.imag), f"{'+' if s > 0 else '−'}j{X:g}", fs=9.5, c="#5a6b80")
    g = (.5 + .6j - 1) / (.5 + .6j + 1); m = abs(g) * R; a = np.degrees(np.angle(g)); arc(c, (0, 0), m, 0, 360, ORANGE, 1.6); arc(c, (0, 0), m, a - 78, a, ORANGE, 3.4); e = np.radians(a - 80); ar(c, (m * np.cos(e + .06), m * np.sin(e + .06)), (m * np.cos(e - .12), m * np.sin(e - .12)), ORANGE, 3); p = (R * g.real, R * g.imag)
    c.line([(0, 0), p], c=RED, lw=1.8, z=5); c.circ(p, .12, fc=RED, ec=RED, z=6); c.txt((p[0] - .2, p[1] + .32), "z = 0.5 + j0.6", c=RED, ha="right", bg="white", fs=10.5); c.txt((p[0] / 2 - .25, p[1] / 2 - .05), "|Γ|", c=RED, ha="right", fs=10.5, bg="white")
    for x, y, t, h in ((-4.75, .0, "short\nz = 0", "right"), (4.75, 0, "open\nz = ∞", "left")): c.txt((x, y), t, ha=h, fs=10.5, bold=True)
    c.txt((0, 5.0), "top half: inductive (+jx)", fs=10.5, c="#555"); c.txt((0, -5.0), "bottom half: capacitive (−jx)", fs=10.5, c="#555"); c.txt((2.9, 4.05), "clockwise:\ntoward the generator", ha="left", c=ORANGE, fs=10.5); c.save(S, "smith")
@fig
def stub():
    c = Ckt(U=.42); [c.line([(0, y), (8, y)], c=ORANGE, lw=2.6) for y in (0, 1.4)]; c.line([(8, 1.4), (8.9, 1.4), (8.9, 1.15)]); c.line([(8, 0), (8.9, 0), (8.9, .25)]); c.box(8.55, .25, .7, .9, None); c.txt((9.5, .7), "Z_L", ha="left"); c.line([(4, 0), (4, -2.6), (5, -2.6), (5, 1.4)], c=RED, lw=2.6); c.dot((4, 0), (5, 1.4)); c.txt((5.3, -2.5), "short circuit", ha="left", c=RED, fs=10.5)
    ar(c, (5, 2), (8, 2), "#555", 1.1, True); c.txt((6.5, 2.35), "d, from the load"); ar(c, (3.4, -.1), (3.4, -2.6), "#555", 1.1, True); c.txt((3.15, -1.3), "ℓ, length\nof the stub", ha="right", fs=10.5); ar(c, (-1.1, .7), (-.1, .7), GREEN); c.txt((-1.25, .7), "generator", ha="right", c=GREEN, fs=10.5); c.txt((2, .7), "matched here", fs=10.5, c="#555"); c.save(S, "stub")
@fig
def modes():
    c = Ckt(U=.4); W = 15; f = lambda x: 1.6 - (x - W / 2) ** 2 / 35.2; x = np.linspace(-.8, W + .8, 80); top = list(zip(x, f(x))); c.poly(top + [(W + .8, -1.2), (-.8, -1.2)], fc="#ece5d8", ec="none"); c.line(top, c="#7a6a4f", lw=2.4); g = lambda x: f(x) + 5.2; c.poly(list(zip(x, g(x))) + list(zip(x[::-1], g(x[::-1]) + .8)), fc=LBLUE, ec=BLUE, lw=1); c.txt((W / 2, g(W / 2) + .4), "ionosphere", fs=11, c=BLUE)
    for a in (1, 14, 5.2): c.line([(a, f(a)), (a, f(a) + 1.1)], lw=3)
    c.txt((.55, f(1) + 1.45), "T", bold=True); c.txt((14.45, f(14) + 1.45), "R", bold=True); p, q = (1, f(1) + 1.1), (14, f(14) + 1.1); t = (W / 2, g(W / 2)); ar(c, p, t, RED, 2); ar(c, t, q, RED, 2); c.txt((3.2, 4.65), "sky wave\n3 to 30 MHz", c=RED, ha="right"); ar(c, p, (5.2, f(5.2) + 1.1), GREEN, 2); c.txt((5.45, f(5.2) + 1.05), "space wave: line of sight, above 30 MHz", c=GREEN, ha="left", fs=10.5)
    x = np.linspace(1.3, 13.6, 60); c.plot(x, f(x) + .22, c=ORANGE, lw=2.2); ar(c, (13.4, f(13.4) + .24), (13.8, f(13.8) + .2), ORANGE, 2.2); c.txt((W / 2, .75), "ground wave: follows the earth, below about 3 MHz", c=ORANGE, fs=10.5); c.txt((W / 2, -.6), "earth", fs=11, c="#7a6a4f"); c.save(S, "modes")
@fig
def sphere():
    c = Ckt(U=.44); c.circ((0, 0), .13, fc=RED, ec=RED); c.txt((0, -.45), "P_t", c=RED); a = np.radians(17)
    for r, k, w in ((3, 1, LRED), (6, 2, LBLUE)):
        t = np.linspace(-a, a, 20); c.poly(list(zip(r * np.cos(t) - .22 * k, r * np.sin(t))) + list(zip(r * np.cos(t[::-1]) + .22 * k, r * np.sin(t[::-1]))), fc=w, ec=INK, lw=1.2); arc(c, (0, 0), r, -34, 34, GREY, 1)
        for j in range(1, k): c.line([(r * np.cos(0) - .22 * k, 0), (r + .22 * k, 0)], lw=1); c.line([(r * np.cos(-a), r * np.sin(-a)), (r, 0), (r * np.cos(a), r * np.sin(a))], lw=1)
    [c.line([(0, 0), (7.2 * np.cos(a * s), 7.2 * np.sin(a * s))], c=RED, lw=1.1, ls="--") for s in (1, -1)]; c.txt((2.2, 1.35), "area A", fs=10.5, ha="right"); c.txt((6.75, .55), "area 4A", ha="left", fs=10.5); c.txt((6.75, 0), "¼ of the power density", ha="left", fs=10.5, c="#555"); [(ar(c, (0, -2.4 - .7 * i), (r, -2.4 - .7 * i), "#555", 1.1, True), c.txt((r / 2, -2.12 - .7 * i), t, fs=10.5)) for i, (r, t) in enumerate(((3, "R"), (6, "2R")))]; c.save(S, "sphere")
@fig
def link():
    c = Ckt(U=.4); Y = 0
    for x, t, w in ((0, "Transmitter", 2.4), (3.6, "Feeder", 1.7), (15.9, "Feeder", 1.7), (19.5, "Receiver", 2.4)): r = t == "Feeder"; c.box(x - w / 2, -.5, w, 1, t, fc=LRED if r else LBLUE, ec=RED if r else BLUE)
    [ar(c, (a, 0), (b, 0)) for a, b in ((1.2, 2.75), (4.45, 5.55), (13.95, 15.05), (16.75, 18.3))]; par(c, 5.6, 0, 1, 1.1); par(c, 13.9, 0, -1, 1.1); c.line([(6.9, 0), (12.6, 0)], c=RED, lw=2, ls="--"); c.txt((9.75, .4), "free space, L_p", c=RED)
    X = [0, 1.7, 1.7 + 2.9, 5.6, 5.7, 13.8, 13.9, 14.9, 16.9, 19.5]; P_ = [30, 30, 28, 28, 66, -72, -72, -34, -36, -36]; L = [(0, 30), (2.75, 30), (4.45, 25), (5.6, 25), (5.9, 62), (13.6, -72), (13.9, -34), (15.05, -34), (16.75, -39), (19.5, -39)]; s = lambda p: -4.1 + p / 45
    c.line([(x, s(p)) for x, p in L], c=BLUE, lw=2.4); c.line([(-1.2, s(-90)), (20.7, s(-90))], c=GREY, lw=1); c.txt((-1.4, s(30)), "dBm", ha="right", fs=10.5)
    for x, p, t, col, h, dy in ((1.2, 30, "P_t", INK, "center", .35), (3.4, 25, "−L_f", RED, "center", -.45), (5.4, 50, "+A_t", GREEN, "right", 0), (10.1, 0, "−L_p", RED, "left", .1), (14.3, -55, "+A_r", GREEN, "left", 0), (16, -34, "−L_f", RED, "center", .4), (18.7, -39, "P_r", INK, "center", .35)): c.txt((x, s(p) + dy), t, c=col, ha=h)
    c.save(S, "link")
@fig
def look():
    c = Ckt(U=.42); ground(c, -2.4, 6.2, 0); par(c, 0, 0, 1, .01, False); a = np.radians(42); p = (6.2 * np.cos(a), 6.2 * np.sin(a)); ar(c, (0, .02), (p[0] - .35, p[1] - .32), RED, 2); c.box(p[0] - .25, p[1] - .25, .5, .5, None, fc=LYEL, ec=ORANGE); c.line([(p[0] - 1, p[1]), (p[0] + 1, p[1])], c=ORANGE, lw=3.4); c.txt((p[0], p[1] + .6), "satellite"); arc(c, (0, 0), 1.7, 0, 42); c.txt((2.0, .75), "elevation angle", ha="left"); c.circ((0, 0), .12, fc=INK); c.txt((0, -.6), "earth station"); c.txt((5.2, -.6), "horizontal", fs=10.5, c="#555"); c.save(S, "look")
@fig
def dipole():
    c = Ckt(U=.45); L = 3.6; c.line([(-L, 0), (-.15, 0)], c=ORANGE, lw=5); c.line([(.15, 0), (L, 0)], c=ORANGE, lw=5); c.line([(-.15, 0), (-.15, -1.8)]); c.line([(.15, 0), (.15, -1.8)]); c.txt((.4, -1.35), "73 Ω feed point", ha="left", fs=10.5); x = np.linspace(-L, L, 120); c.plot(x, 1.5 * np.cos(pi * x / 2 / L), c=RED); c.plot(x, 1.2 * np.sin(pi * x / 2 / L), c=BLUE, ls="--"); c.txt((0, 1.8), "current: greatest at the centre", c=RED, fs=10.5); c.txt((L + .2, 1.2), "voltage", c=BLUE, ha="left", fs=10.5)
    [ar(c, (a, -2.2), (b, -2.2), "#555", 1.1, True) for a, b in ((-L, 0), (0, L))]; [c.txt((s * L / 2, -2.55), "λ/4", fs=10.5) for s in (1, -1)]; c.save(S, "dipole")
@fig
def pattern():
    c = Ckt(U=.44); c.at(0, 0); th = np.linspace(-pi, pi, 1441); u = np.sin(th) * 3; r = np.abs(np.sinc(u)) ** .9 * np.where(np.abs(th) < pi / 2, 1, .33) * 6; s = np.array([.0]); col = LBLUE; m = np.abs(th) <= np.arcsin(1 / 3)
    [arc(c, (0, 0), k, 0, 360, "#d5dae0", .9) for k in (2, 4, 6)]; c.poly(list(zip(r * np.cos(th), r * np.sin(th))), fc=LRED, ec=RED, lw=1.2); c.poly(list(zip((r * np.cos(th))[m], (r * np.sin(th))[m])), fc=LBLUE, ec=BLUE, lw=2)
    h = th[(r > 6 * .707) & (np.abs(th) < .5)].max(); [c.line([(0, 0), (6.9 * np.cos(h * e), 6.9 * np.sin(h * e))], c="#555", lw=1.2, ls="--") for e in (1, -1)]; arc(c, (0, 0), 6.7, -np.degrees(h), np.degrees(h), INK, 1.4); c.txt((7.0, 0), "beamwidth, between\nthe half-power (−3 dB)\npoints", ha="left", fs=10.5); ar(c, (4.3, 3.2), (4.0, .95), BLUE, 1.3); c.txt((4.3, 3.5), "main lobe", c=BLUE, bg="white"); ar(c, (2.6, -3.3), (1.05, -1.1), RED, 1.3); c.txt((2.7, -3.6), "side lobes", c=RED, bg="white"); ar(c, (-3.4, 1.7), (-1.5, .25), RED, 1.3); c.txt((-3.4, 2.05), "back lobe", c=RED, bg="white"); c.save(S, "pattern")
@fig
def yagi():
    c = Ckt(U=.42); c.line([(-.5, 0), (8, 0)], c=GREY, lw=4)
    for x, h, t, col in ((0, 2.5, "reflector\n5% longer", RED), (2, 2.3, "driven element\nλ/2 dipole", BLUE), (4, 2.05, "", ORANGE), (5.8, 1.98, "directors, 5% shorter and less", ORANGE), (7.6, 1.9, "", ORANGE)): c.line([(x, -h), (x, h)], c=col, lw=5); t and c.txt((x - (.25 if x < 1 else 0), h + (.6 if x != 5.8 else .55)), t, c=col, fs=10.5, ha="center" if x else "right")
    ar(c, (8.6, 0), (11, 0), GREEN, 2.6); c.txt((9.8, .4), "beam", c=GREEN); c.line([(2, -.1), (2.35, -.6), (2.35, -3)], lw=1.3); c.line([(2, .1), (2.65, -.6), (2.65, -3)], lw=1.3); c.txt((2.9, -2.8), "to the transmission line", ha="left", fs=10.5); c.save(S, "yagi")
@fig
def dish():
    c = Ckt(U=.42); H = 2.6; F = 2.4; k = 1 / (4 * F); y = np.linspace(-H, H, 60); c.line(list(zip(k * y ** 2, y)), c=BLUE, lw=4); c.line([(0, 0), (8, 0)], c=GREY, lw=1, ls="--")
    for t in (-2.2, -1.2, 1.2, 2.2): c.line([(F, 0), (k * t * t, t)], c=RED, lw=1.4); ar(c, (k * t * t, t), (7.4, t), RED, 1.5)
    c.circ((F, 0), .14, fc=INK); c.txt((F + .15, -.42), "focus (feed)", ha="left", fs=10.5, bg="white"); ar(c, (-.7, -H), (-.7, H), "#555", 1.2, True); c.txt((-1.0, 0), "D", ha="right"); ar(c, (0, -3.1), (F, -3.1), "#555", 1.2, True); c.txt((F / 2, -3.5), "f"); c.txt((7.6, 1.7), "parallel\nrays", ha="left", c=RED, fs=10.5); c.save(S, "dish")
@fig
def guide():
    c = Ckt(U=.4); w, h, kx, ky = 3.4, 1.6, 2.4, 1.2; c.poly([(w, 0), (w + kx, ky), (w + kx, ky + h), (w, h)], fc=LGREY); c.poly([(0, h), (kx, ky + h), (w + kx, ky + h), (w, h)], fc="#f4f6f8"); c.box(0, 0, w, h, None, r=0, ec=INK); ar(c, (0, -.4), (w, -.4), "#555", 1.2, True); c.txt((w / 2, -.75), "a (width)"); ar(c, (-.35, 0), (-.35, h), "#555", 1.2, True); c.txt((-.55, h / 2), "b", ha="right")
    for i, (t, n, note) in enumerate((("f far above f_c", 2, "flat path, fast"), ("f just above f_c", 6, "steep path, slow"), ("f = f_c", 0, "only across: nothing goes forward"))):
        x0, L, y = 8.2, 8, 2.6 - 2.1 * i; c.line([(x0, y), (x0 + L, y)], lw=2.6); c.line([(x0, y + 1.1), (x0 + L, y + 1.1)], lw=2.6)
        if n: s = L / n; P_ = [(x0 + s * j, y + (1.1 if j % 2 else 0)) for j in range(n + 1)]; c.line(P_, c=RED, lw=1.8); ar(c, P_[-2], P_[-1], RED, 1.8)
        else: ar(c, (x0 + L / 2, y), (x0 + L / 2, y + 1.1), RED, 1.8, True)
        c.txt((x0 + L + .3, y + .8), t, ha="left", bold=True, fs=10.5); c.txt((x0 + L + .3, y + .3), note, ha="left", fs=10, c="#555")
    c.txt((12.2, 4.15), "seen from above", fs=10.5, c="#555"); c.save(S, "guide")
@fig
def te10():
    c = Ckt(U=.45); w, h = 6, 2.7; c.box(0, 0, w, h, None, r=0, ec=INK)
    for x in np.linspace(.4, 5.6, 11): s = np.sin(pi * x / w); L = h * .9; c.arrow((x, .12), (x, .12 + L * (1 if s > .05 else 0) * (.999)), c=RED, lw=.5 + 2.4 * s, head=5 + 7 * s)
    x = np.linspace(0, w, 80); y0 = h + .5; c.line([(0, y0), (w, y0)], c=GREY, lw=1); c.plot(x, y0 + 1.2 * np.sin(pi * x / w), c=BLUE); c.txt((w / 2, y0 + 1.5), "strength of E: one half-wave across a", c=BLUE, fs=10.5); ar(c, (0, -.4), (w, -.4), "#555", 1.2, True); c.txt((w / 2, -.75), "a"); ar(c, (-.35, 0), (-.35, h), "#555", 1.2, True); c.txt((-.55, h / 2), "b", ha="right"); c.txt((w + .3, h / 2), "E is zero\nat the side walls", ha="left", fs=10.5); c.save(S, "te10")
@fig
def system():
    c = Ckt(U=.4); L = [("Coder and\ndriver", 0), ("Light source\nLED or laser", 1), ("Light detector\nPIN or APD", 1), ("Amplifier and\ndecoder", 0)]; X = (0, 3.5, 9.5, 13)
    for x, (t, k) in zip(X, L): c.box(x - 1.3, -.65, 2.6, 1.3, t, fc=(LBLUE, LYEL)[k], ec=(BLUE, ORANGE)[k], fs=10.5)
    ar(c, (-2.3, 0), (-1.3, 0)); c.txt((-2.45, 0), "signal\nin", ha="right", fs=10.5); ar(c, (1.3, 0), (2.2, 0)); ar(c, (10.8, 0), (11.7, 0)); ar(c, (14.3, 0), (15.3, 0)); c.txt((15.45, 0), "signal\nout", ha="left", fs=10.5); c.line([(4.8, 0), (8.2, 0)], c=RED, lw=4); c.txt((6.5, .4), "optical fiber", c=RED); c.txt((6.5, -.45), "light pulses", fs=10, c="#555"); c.txt((1.75, -1.15), "electrical to optical", fs=10.5, c="#555"); c.txt((11.25, -1.15), "optical to electrical", fs=10.5, c="#555"); c.save(S, "system")
@fig
def ray():
    c = Ckt(U=.42); W = 11; c.box(0, -1.35, W, 2.7, None, fc=LGREY, ec=GREY, r=0); c.box(0, -.75, W, 1.5, None, r=0); c.poly([(0, 0), (-3.2, 1.45), (-3.2, -1.45)], fc=LYEL, ec=ORANGE, lw=1.1); c.txt((-3.4, -.9), "acceptance\ncone", ha="right", c=ORANGE, fs=10.5); c.line([(-3.4, 0), (0, 0)], c="#777", lw=1, ls="--", z=5)
    P_ = [(0, 0)] + [(1.9 + 2.6 * j, -.75 if j % 2 == 0 else .75) for j in range(4)] + [(W, .3)]; ar(c, (-2.6, 1.0), (0, 0), RED, 2); c.line(P_, c=RED, lw=2, z=5); c.txt((-1.75, .24), "θ_in", c=RED, fs=10.5); c.line([(4.5, -.45), (4.5, 1.9)], c="#555", lw=1, ls="--", z=5); a = np.degrees(np.arctan2(1.5, 2.6)); arc(c, (4.5, .75), .75, 180 + a, 270, INK); c.txt((4.75, -.32), "θ > θ_c", fs=10.5, ha="left"); c.txt((4.7, 1.75), "normal", ha="left", fs=10, c="#555")
    ar(c, (-2.3, 2.6), (0, .35), GREY, 1.4); c.line([(0, .35), (.75, .75)], c=GREY, lw=1.4, z=5); ar(c, (.75, .75), (1.6, 1.75), GREY, 1.4); c.txt((-2.4, 2.75), "too steep: lost in the cladding", fs=10.5, c="#666", ha="left") if 0 else c.txt((1.75, 2.0), "too steep: lost", ha="left", fs=10.5, c="#666"); c.txt((8.2, 1.05), "cladding, n_2", fs=10.5); c.txt((9.9, -.5), "core, n_1", fs=10.5); c.save(S, "ray")
@fig
def profile():
    c = Ckt(U=.4)
    for i, (t, a, k) in enumerate((("Single-mode\nstep index", .16, 0), ("Multimode\nstep index", .62, 0), ("Multimode\ngraded index", .62, 1))):
        y = -3 * i; c.txt((-.4, y), t, ha="right", bold=True); y_ = np.linspace(-1.1, 1.1, 241); n = np.where(np.abs(y_) < a, 1 - (k * (y_ / a) ** 2), 0); c.line(list(zip(.5 + 1.5 * n, y + y_)), c=BLUE, lw=2); c.line([(.4, y - 1.15), (2.5, y - 1.15)], c=GREY, lw=1); c.txt((1.3, y - 1.42), "index n", fs=9.5, c="#555")
        x0, L = 3.6, 9; c.box(x0, y - 1.1, L, 2.2, None, fc=LGREY, ec=GREY, r=0); c.box(x0, y - a, L, 2 * a, None, r=0); x = np.linspace(0, L, 300)
        if i == 0: ar(c, (x0, y), (x0 + L, y), RED, 2)
        elif not k:
            for m, col in ((4, RED), (7, ORANGE)): s = L / m; c.line([(x0 + s * j, y + (0 if j == 0 else a * (-1) ** j)) for j in range(m + 1)], c=col, lw=1.6, z=5)
            ar(c, (x0, y), (x0 + L, y), GREEN, 1.6)
        else: [c.plot(x0 + x, y + A * np.sin(2 * pi * x / 4.5), c=col, lw=1.7) for A, col in ((.5, RED), (.28, ORANGE))]; ar(c, (x0, y), (x0 + L, y), GREEN, 1.6)
        c.txt((x0 + L + .3, y), ("one path: no\nmodal dispersion", "many paths: rays\narrive at different times", "curved paths: rays\narrive nearly together")[i], ha="left", fs=10.5, c="#555")
    c.save(S, "profile")

if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")

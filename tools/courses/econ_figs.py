"""Lesson figures for ENSC 023. Run: python3 tools/courses/econ_figs.py → content/econ/fig/*.svg"""
from figkit import *
S = "econ"
def L(k_, *a, **k): k_.line(list(a), **k)
def cf(c, F, w=1.2, s=1, y=0, names=None, x0=0):
    """Cash-flow diagram: F = list of (period, amount, label)."""
    n = max(t for t, *_ in F); L(c, (x0, y), (x0 + n * w + .4, y), lw=1.6)
    for t in range(n + 1): L(c, (x0 + t * w, y - .08), (x0 + t * w, y + .08), lw=1.2)
    for t, a, l in F:
        k = GREEN if a > 0 else RED; c.arrow((x0 + t * w, y), (x0 + t * w, y + a * s), c=k, lw=2.1); l and c.txt((x0 + t * w, y + a * s + (.32 if a > 0 else -.32)), l, c=k, fs=10.5)
def ticks(c, n, w, y=0, up=False, x0=0): [c.txt((x0 + t * w, y + (.3 if up else -.35)), str(t), fs=9.5, c="#555") for t in range(n + 1)]
@fig
def costs():
    c = Ckt(U=.42); c.axes(-.2, 7.6, -.2, 5.4, yl="pesos"); c.txt((7.7, 0), "units", ha="left", fs=10.5); L(c, (0, 1.4), (7, 1.4), c=GREY, lw=1.8, ls="--"); L(c, (0, 0), (7, 2.5), c=ORANGE, lw=1.8); L(c, (0, 1.4), (7, 3.9), c=BLUE, lw=2.4); L(c, (0, 0), (7, 5.1), c=GREEN, lw=2.4); [c.txt((7.1, y), t, ha="left", c=k, fs=10.5) for y, t, k in ((1.4, "fixed cost", "#666"), (2.5, "variable cost", ORANGE), (3.9, "total cost", BLUE), (5.1, "revenue", GREEN))]; c.save(S, "costs")
@fig
def cfd(): c = Ckt(U=.42); cf(c, [(0, -2.4, "first cost"), *[(t, 1.2, "income" if t == 2 else "") for t in range(1, 5)], (5, 2.2, "income + salvage")], w=1.6); [c.txt((1.6 * t, -.35), str(t), fs=10, c="#555") for t in range(1, 6)]; c.txt((8.7, 0), "years", ha="left", fs=10.5); c.save(S, "cfd")
@fig
def growth():
    c = Ckt(U=.42); n = np.linspace(0, 20, 80); c.axes(-.2, 7.6, -.2, 5.2, yl="amount"); c.txt((7.7, 0), "years", ha="left", fs=10.5); f = lambda v: v * .68; c.plot(n * .35, f(1 + .1 * n), c=GREY, ls="--"); c.plot(n * .35, f(1.1 ** n), c=BLUE, lw=2.4); c.txt((7.1, f(6.73)), "compound: 6.73", ha="left", c=BLUE); c.txt((7.1, f(3)), "simple: 3", ha="left", c="#555"); [c.txt((k * .35, -.35), str(k), fs=10) for k in (0, 5, 10, 15, 20)]; c.txt((-.15, f(1)), "1", ha="right", fs=10); c.save(S, "growth")
@fig
def series():
    c = Ckt(U=.42); L(c, (0, 0), (9, 0), lw=1.6); [c.arrow((1.5 * t, 0), (1.5 * t, 1.3), c=GREEN, lw=2.1) for t in range(1, 6)]; [c.txt((1.5 * t, 1.6), "A", c=GREEN) for t in range(1, 6)]; [c.txt((1.5 * t - (.25 if t == 5 else 0), -.35), "n" if t == 5 else str(t), fs=10, c="#555") for t in range(1, 6)]; c.txt((4 * 1.5, -.35), "", fs=9); c.arrow((0, 0), (0, -1.8), c=RED, lw=2.4); c.txt((0, -2.15), "P", c=RED, bold=True); c.arrow((7.5, 0), (7.5, -1.8), c=BLUE, lw=2.4); c.txt((7.5, -2.15), "F", c=BLUE, bold=True); c.txt((.2, .3), "0", fs=10, c="#555"); c.txt((3.7, -1.5), "P: one period before the first A\nF: at the last A", fs=10.5, c="#555"); c.save(S, "series")
@fig
def depr():
    c = Ckt(U=.42); X = lambda t: t * 1.35; Y = lambda v: v * 4.4; c.axes(-.2, 7.6, -.2, 5.1, yl="book value"); c.txt((7.7, 0), "years", ha="left", fs=10.5); L_, SV = 5, .1; sl = [1 - .18 * t for t in range(6)]; b, sy = 1, [1]; [sy.append(sy[-1] - (5 - t) / 15 * .9) for t in range(5)]; dd = [max(.1, .6 ** t) for t in range(6)]
    for v, k, n, (x, y) in ((sl, GREY, "straight line", (2.6, .72)), (sy, ORANGE, "years' digits", (3.3, .43)), (dd, BLUE, "double declining", (.12, .2))): c.plot([X(t) for t in range(6)], [Y(a) for a in v], c=k); c.txt((X(x), Y(y)), n, c=k if k != GREY else "#555", ha="left", fs=10.5)
    L(c, (0, Y(.1)), (X(5), Y(.1)), c=RED, ls=":", lw=1.2); c.txt((X(5) + .1, Y(.1)), "salvage value", ha="left", c=RED, fs=10); [c.txt((X(t), -.35), str(t), fs=10) for t in range(6)]; c.save(S, "depr")
@fig
def be():
    c = Ckt(U=.42); c.axes(-.2, 7.6, -.2, 5.2, yl="pesos"); c.txt((7.7, 0), "units", ha="left", fs=10.5); x = 1.5 / (.72 - .34); L(c, (0, 1.5), (7, 1.5 + .34 * 7), c=BLUE, lw=2.2); L(c, (0, 0), (7, .72 * 7), c=GREEN, lw=2.2); c.poly([(0, 0), (x, .72 * x), (0, 1.5)], fc=F[1][0], ec="none", z=1); c.poly([(7, .72 * 7), (x, .72 * x), (7, 1.5 + .34 * 7)], fc=F[3][0], ec="none", z=1); c.dot((x, .72 * x)); L(c, (x, 0), (x, .72 * x), c=GREY, ls=":", lw=1.2); c.txt((x, -.35), "break-even", fs=10.5); c.txt((1.1, 1.25), "loss", c=RED, fs=10.5); c.txt((6.1, 4), "profit", c=GREEN, fs=10.5); c.txt((7.1, 3.88), "total cost", ha="left", c=BLUE, fs=10.5); c.txt((7.1, 5.04), "revenue", ha="left", c=GREEN, fs=10.5); c.save(S, "be")
@fig
def alts():
    c = Ckt(U=.42); w = .62
    for y, n, l, s in ((0, "A: 6 years", 6, 1.4), (-3, "B: 9 years", 9, 1.9)): c.txt((-.4, y), n, ha="right", bold=True); L(c, (0, y), (18 * w, y), lw=1.6); [c.arrow((t * w, y), (t * w, y - s), c=RED, lw=2.2) for t in range(0, 18, l)]; [L(c, (t * w, y), (t * w, y - .35), c=ORANGE, lw=1.8) for t in range(1, 19)]; [c.txt((t * w, y + .3), str(t), fs=10, c="#555") for t in range(0, 19, l)]
    c.txt((9 * w, 1.05), "common study period: 18 years", fs=10.5); c.save(S, "alts")
@fig
def spider():
    c = Ckt(U=.42); c.axes(-4, 4.4, -2, 3.8, yl="NPW"); c.txt((4.5, 0), "change in %", ha="left", fs=10.5); [c.txt((x, -.35), t, fs=10) for x, t in ((-3.6, "−30"), (3.6, "+30"))]; y0 = 1.3
    for m, k, t in ((.62, BLUE, "price (critical)"), (.25, GREEN, "sales"), (-.2, ORANGE, "first cost")): L(c, (-3.6, y0 - 3.6 * m), (3.6, y0 + 3.6 * m), c=k, lw=2.1); c.txt((3.75, y0 + 3.6 * m), t, ha="left", c=k, fs=10.5)
    c.dot((0, y0)); c.save(S, "spider")
@fig
def tree():
    c = Ckt(U=.42); bx(c, 0, 0, .9, .9, "", 0, 10, 0); c.txt((0, .8), "decision", fs=10); c.circ((4, 1.6), .45, fc=F[2][0], ec=ORANGE); c.txt((4, 2.35), "chance", fs=10); L(c, (.45, .2), (3.57, 1.5)); L(c, (.45, -.2), (9, -1.9)); c.txt((1.9, 1.15), "buy", fs=10.5); c.txt((3.4, -1.2), "do not buy", fs=10.5); L(c, (4.42, 1.75), (9, 2.9)); L(c, (4.42, 1.45), (9, .5)); c.txt((6.4, 2.65), "p = 0.6", fs=10.5, c=BLUE); c.txt((6.4, .72), "p = 0.4", fs=10.5, c=BLUE); [c.txt((9.15, y), t, ha="left") for y, t in ((2.9, "₱300,000"), (.5, "₱60,000"), (-1.9, "₱50,000"))]; c.txt((4.4, -2.9), "solve from right to left", fs=10.5, c="#555"); c.save(S, "tree")
if __name__ == "__main__": main()

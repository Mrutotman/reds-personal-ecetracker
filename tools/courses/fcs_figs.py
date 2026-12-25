"""Figures for ECEN 305 Feedback & Control Systems. Run: python3 tools/courses/fcs_figs.py [names…]  → content/fcs/fig/*.svg"""
import sys
from ckt import *
from sssp_figs import ax, clean
S = "fcs"; FIG = {}
def fig(f): FIG[f.__name__] = f; return f
def ar(c, *p, col=INK):
    if len(p) > 2: c.line(p[:-1], c=col, lw=1.4)
    c.arrow(p[-2], p[-1], c=col, lw=1.4)
def sj(c, p, west="+", south=None, north=None, r=.32):
    x, y = p; c.circ(p, r, fc=LYEL, ec=ORANGE); k = r * .7
    c.line([(x - k, y - k), (x + k, y + k)], c=ORANGE, lw=1, z=4); c.line([(x - k, y + k), (x + k, y - k)], c=ORANGE, lw=1, z=4)
    if west: c.txt((x - r - .22, y + .3), west, fs=11)
    if south: c.txt((x + .3, y - r - .25), south, fs=12, c=RED if south == "−" else INK)
    if north: c.txt((x + .3, y + r + .25), north, fs=11)
def bk(c, x, y, t, w=1.7, h=1.1, red=False, fs=11): c.box(x - w / 2, y - h / 2, w, h, t, fc=LRED if red else LBLUE, ec=RED if red else BLUE, fs=fs)
def step2(z, w, t):
    if z == 0: return 1 - np.cos(w * t)
    if z < 1: d = w * np.sqrt(1 - z * z); return 1 - np.exp(-z * w * t) * (np.cos(d * t) + z / np.sqrt(1 - z * z) * np.sin(d * t))
    if z == 1: return 1 - np.exp(-w * t) * (1 + w * t)
    a, b = w * (z + np.sqrt(z * z - 1)), w * (z - np.sqrt(z * z - 1)); return 1 + (b * np.exp(-a * t) - a * np.exp(-b * t)) / (a - b)
def grid(a): a.grid(True, color="#e3e7ec"); a.set_axisbelow(True); a.minorticks_off()
def cross(a, x, y, col=BLUE, s=9): a.plot(x, y, "x", color=col, ms=s, mew=2.3, zorder=5, clip_on=False)

@fig
def loop():
    c = Ckt(U=.4); c.txt((-1.55, 0), "Input", ha="right"); ar(c, (-1.4, 0), (-.32, 0)); sj(c, (0, 0), south="−"); ar(c, (.32, 0), (1.6, 0)); c.txt((.95, .32), "error", fs=10)
    for x, t in ((2.7, "Controller"), (6, "Plant")): bk(c, x, 0, t, 2.2, 1.3)
    ar(c, (3.8, 0), (4.9, 0)); ar(c, (7.1, 0), (9.2, 0)); c.txt((9.35, 0), "Output", ha="left"); c.dot((8.1, 0)); bk(c, 4.35, -2.1, "Sensor", 2.2, 1.2, True); ar(c, (8.1, 0), (8.1, -2.1), (5.45, -2.1)); ar(c, (3.25, -2.1), (0, -2.1), (0, -.32)); c.save(S, "loop")
@fig
def goals():
    f, a = ax(5.4, 2.8); t = np.linspace(0, 10, 500); y = .9 * step2(.35, 1.5, t); a.plot([0, 10], [1, 1], "--", color=GREY, lw=1.4); a.plot(t, y, color=BLUE, lw=2.3); a.axhline(.9, color=GREEN, lw=1, ls=":"); a.axvspan(0, 6.2, color=LYEL, alpha=.55, lw=0); a.text(4.3, .16, "transient", ha="center"); a.text(8.2, .16, "steady state", ha="center"); a.text(.1, 1.03, "input", color="#555", fontsize=10)
    a.annotate("", (9.4, 1), (9.4, .9), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.5, mutation_scale=8, shrinkA=0, shrinkB=0)); a.text(9.3, 1.05, "steady-state error", color=RED, ha="right"); a.set(xlim=(0, 10), ylim=(0, 1.3)); clean(a, [0], [0], "t", "c(t)"); save(f, S, "goals")
@fig
def twomesh():
    c = Ckt(); c.src((0, 0), (0, 3.4), "v", "l"); c.res((0, 3.4), (3.6, 3.4), "R_1", "t"); c.ind((3.6, 0), (3.6, 3.4), "L", "r"); c.res((3.6, 3.4), (7.4, 3.4), "R_2", "t"); c.cap((7.4, 3.4), (7.4, 0), "C", "r"); c.w([(0, 0), (7.4, 0)]); c.dot((3.6, 3.4), (3.6, 0))
    for x, t in ((1.75, "I_1"), (5.75, "I_2")): th = np.radians(np.linspace(150, -110, 40)); q = [(x + .72 * np.cos(k), 1.7 + .72 * np.sin(k)) for k in th]; c.line(q[:-1], c=RED, lw=1.5); c.arrow(q[-3], q[-1], c=RED, lw=1.5); c.txt((x, 1.7), t, c=RED)
    c.save(S, "twomesh")
@fig
def msd():
    c = Ckt(); c.poly([(-.4, -.2), (0, -.2), (0, 3.4), (-.4, 3.4)], fc=LGREY, ec=GREY); c.line([(0, -.2), (0, 3.4)], lw=2); c.line([(-.4, -.2), (8.6, -.2)], c=GREY, lw=2); c.box(4, .15, 2.4, 2.9, "M", fs=14)
    for x in (4.6, 5.8): c.circ((x, -.02), .17, fc=LGREY)
    n = 7; xs = [0, .7] + [.7 + (i + .5) * 2.4 / n for i in range(n)] + [3.1, 4]; c.line(list(zip(xs, [2.4, 2.4] + [2.4 + (.35 if i % 2 == 0 else -.35) for i in range(n)] + [2.4, 2.4]))); c.txt((1.9, 3.15), "K")
    c.line([(0, 1), (1.8, 1)]); c.line([(1.8, .65), (1.8, 1.35)], lw=2.4); c.line([(2.4, .55), (1.4, .55)]); c.line([(2.4, 1.45), (1.4, 1.45)]); c.line([(2.4, .55), (2.4, 1.45)]); c.line([(2.4, 1), (4, 1)]); c.txt((1.9, .12), "f_v")
    c.arrow((6.4, 1.6), (8.2, 1.6), c=RED, lw=2.2); c.txt((8.4, 1.6), "f(t)", c=RED, ha="left"); c.line([(5.2, 3.15), (5.2, 3.9)], c=BLUE, lw=1.2); c.arrow((5.2, 3.6), (6.7, 3.6), c=BLUE); c.txt((6.9, 3.6), "x(t)", c=BLUE, ha="left"); c.save(S, "msd")
@fig
def gears():
    c = Ckt()
    def gear(x, y, r, n, ph, fc, ec):
        q = []
        for i in range(n):
            a0 = 2 * np.pi * i / n + ph; d = 2 * np.pi / n
            for k, R in ((-.29, r - .16), (-.17, r + .16), (.17, r + .16), (.29, r - .16)): q.append((x + R * np.cos(a0 + k * d), y + R * np.sin(a0 + k * d)))
        c.poly(q, fc=fc, ec=ec); c.circ((x, y), .2, fc="white", ec=ec)
    gear(0, 0, 1.2, 12, 0, LBLUE, BLUE); gear(3.68, 0, 2.4, 24, np.pi / 24, LRED, RED); c.txt((0, .62), "N_1"); c.txt((3.6, 1.1), "N_2")
    def turn(x, r, a, b, col):
        q = [(x + r * np.cos(k), r * np.sin(k)) for k in np.radians(np.linspace(a, b, 40))]; c.line(q[:-1], c=col); c.arrow(q[-3], q[-1], c=col)
    turn(0, 1.75, 150, 60, BLUE); turn(3.6, 2.95, 70, 120, RED); c.txt((-1.75, 1.5), "T_1, θ_1", c=BLUE, ha="right"); c.txt((5, 3.05), "T_2, θ_2", c=RED, ha="left"); c.save(S, "gears")
@fig
def forms():
    c = Ckt(U=.38); X = 10.1
    def eq(y, t, w): c.txt((X - .6, y), "=", fs=17); ar(c, (X, y), (X + .9, y)); bk(c, X + .9 + w / 2, y, t, w, 1.3); ar(c, (X + .9 + w, y), (X + 1.8 + w, y))
    c.txt((0, 1.15), "Cascade", bold=True, ha="left"); ar(c, (0, 0), (1.6, 0)); bk(c, 2.5, 0, "G_1"); ar(c, (3.35, 0), (4.85, 0)); bk(c, 5.7, 0, "G_2"); ar(c, (6.55, 0), (8.2, 0)); eq(0, "G_1 G_2", 2.6)
    y = -3.6; c.txt((0, y + 1.75), "Parallel", bold=True, ha="left"); c.line([(0, y), (1, y)], lw=1.4); c.dot((1, y))
    for d, t in ((.85, "G_1"), (-.85, "G_2")): ar(c, (1, y), (1, y + d), (3.2, y + d)); bk(c, 4.05, y + d, t); ar(c, (4.9, y + d), (6.6, y + d), (6.6, y + .32 * np.sign(d)))
    sj(c, (6.6, y), west=None, south="+", north="+"); ar(c, (6.92, y), (8.2, y)); eq(y, "G_1 + G_2", 2.9)
    y = -7.3; c.txt((0, y + 1.25), "Feedback", bold=True, ha="left"); c.txt((-.12, y), "R", ha="right"); ar(c, (0, y), (1.28, y)); sj(c, (1.6, y), south="−"); ar(c, (1.92, y), (3.2, y)); c.txt((2.5, y + .3), "E", fs=10.5); bk(c, 4.05, y, "G"); ar(c, (4.9, y), (8.2, y)); c.txt((8.3, y), "C", ha="left"); c.dot((6.6, y)); bk(c, 4.05, y - 1.8, "H", red=True); ar(c, (6.6, y), (6.6, y - 1.8), (4.9, y - 1.8)); ar(c, (3.2, y - 1.8), (1.6, y - 1.8), (1.6, y - .32))
    eq(y, "", 2.9); m = X + 2.35; c.txt((m, y + .3), "G", fs=11); c.line([(m - 1, y), (m + 1, y)], lw=1.2, z=6); c.txt((m, y - .32), "1 + GH", fs=11); c.save(S, "forms")
@fig
def moves():
    c = Ckt(U=.38); X = 8.6; e = lambda y: c.txt((X - .75, y), "=", fs=17); y = 0
    c.txt((0, 1.45), "Summing junction moved right, past G", bold=True, ha="left"); c.txt((-.12, y), "R", ha="right"); ar(c, (0, y), (1.28, y)); sj(c, (1.6, y), south="±"); ar(c, (1.92, y), (3.2, y)); bk(c, 4.05, y, "G"); ar(c, (4.9, y), (6.8, y)); c.txt((6.9, y), "C", ha="left"); ar(c, (1.6, y - 1.9), (1.6, y - .32)); c.txt((1.6, y - 2.2), "X"); e(y)
    c.txt((X + .28, y), "R", ha="right"); ar(c, (X + .4, y), (X + 1.6, y)); bk(c, X + 2.45, y, "G"); ar(c, (X + 3.3, y), (X + 4.78, y)); sj(c, (X + 5.1, y), south="±"); ar(c, (X + 5.42, y), (X + 6.9, y)); c.txt((X + 7, y), "C", ha="left"); bk(c, X + 2.45, y - 1.9, "G", red=True); ar(c, (X + .4, y - 1.9), (X + 1.6, y - 1.9)); c.txt((X + .28, y - 1.9), "X", ha="right"); ar(c, (X + 3.3, y - 1.9), (X + 5.1, y - 1.9), (X + 5.1, y - .32))
    y = -5.2; c.txt((0, y + 1.45), "Pickoff point moved right, past G", bold=True, ha="left"); c.txt((-.12, y), "R", ha="right"); ar(c, (0, y), (3.2, y)); c.dot((1.5, y)); bk(c, 4.05, y, "G"); ar(c, (4.9, y), (6.8, y)); c.txt((6.9, y), "C", ha="left"); ar(c, (1.5, y), (1.5, y - 1.7), (6.8, y - 1.7)); c.txt((6.9, y - 1.7), "R", ha="left"); e(y)
    c.txt((X + .28, y), "R", ha="right"); ar(c, (X + .4, y), (X + 1.6, y)); bk(c, X + 2.45, y, "G"); ar(c, (X + 3.3, y), (X + 6.9, y)); c.txt((X + 7, y), "C", ha="left"); c.dot((X + 3.9, y)); bk(c, X + 5.3, y - 1.7, "1/G", red=True); ar(c, (X + 3.9, y), (X + 3.9, y - 1.7), (X + 4.45, y - 1.7)); ar(c, (X + 6.15, y - 1.7), (X + 6.9, y - 1.7)); c.txt((X + 7, y - 1.7), "R", ha="left"); c.save(S, "moves")
@fig
def nested():
    c = Ckt(U=.4); c.txt((-1.35, 0), "R", ha="right"); ar(c, (-1.25, 0), (-.32, 0)); sj(c, (0, 0), south="−"); ar(c, (.32, 0), (1.2, 0)); bk(c, 2.05, 0, "G_1"); ar(c, (2.9, 0), (3.88, 0)); sj(c, (4.2, 0), south="−"); ar(c, (4.52, 0), (5.45, 0)); bk(c, 6.3, 0, "G_2"); ar(c, (7.15, 0), (9.1, 0)); c.dot((8.2, 0)); bk(c, 9.95, 0, "G_3"); ar(c, (10.8, 0), (13, 0)); c.txt((13.1, 0), "C", ha="left"); c.dot((11.9, 0))
    bk(c, 6.3, -1.7, "H_1", red=True); ar(c, (8.2, 0), (8.2, -1.7), (7.15, -1.7)); ar(c, (5.45, -1.7), (4.2, -1.7), (4.2, -.32)); ar(c, (11.9, 0), (11.9, -3), (0, -3), (0, -.32)); c.save(S, "nested")

def sfg_nodes(c, y, n):
    for x, t in n: c.circ((x, y), .13, fc=BLUE, ec=BLUE, z=5); c.txt((x, y - .42), t, fs=10.5)
def branch(c, x0, x1, y, t, h=0, col=INK, dt=.32):
    """Branch from x0 to x1; h ≠ 0 bends it (peak height h)."""
    s = np.linspace(0, 1, 41); X = x0 + (x1 - x0) * s; Y = y + 4 * h * s * (1 - s); c.line(list(zip(X, Y)), c=col, lw=1.6); c.arrow((X[19], Y[19]), (X[22], Y[22]), c=col, lw=1.6, head=13); c.txt(((x0 + x1) / 2, y + h + (dt if h >= 0 else -dt)), t, c=col)
@fig
def sfg():
    c = Ckt(U=.4); c.txt((-1.35, 0), "R", ha="right"); ar(c, (-1.25, 0), (-.32, 0)); sj(c, (0, 0), south="−"); ar(c, (.32, 0), (1.6, 0)); c.txt((.95, .3), "E", fs=10.5); bk(c, 2.45, 0, "G_1"); ar(c, (3.3, 0), (4.8, 0)); c.txt((4, .3), "X", fs=10.5); bk(c, 5.65, 0, "G_2"); ar(c, (6.5, 0), (9, 0)); c.dot((7.7, 0)); c.txt((9.1, 0), "C", ha="left"); bk(c, 4, -1.7, "H", red=True); ar(c, (7.7, 0), (7.7, -1.7), (4.85, -1.7)); ar(c, (3.15, -1.7), (0, -1.7), (0, -.32))
    y = -4.1; branch(c, -1.2, 1.3, y, "1"); branch(c, 1.3, 4.1, y, "G_1"); branch(c, 4.1, 6.9, y, "G_2"); branch(c, 6.9, 9, y, "1"); branch(c, 6.9, 1.3, y, "−H", -1.5, RED); sfg_nodes(c, y, [(-1.2, "R"), (1.3, "E"), (4.1, "X"), (6.9, "C"), (9, "C")]); c.save(S, "sfg")
@fig
def nontouch():
    c = Ckt(U=.4); x = [0, 2.4, 4.8, 7.2, 9.6]
    for i in range(4): branch(c, x[i], x[i + 1], 0, f"G_{i+1}")
    branch(c, x[2], x[1], 0, "−H_1", -1.25, RED); branch(c, x[4], x[3], 0, "−H_2", -1.25, RED)
    for i, t in enumerate(("R", "", "", "", "C")): c.circ((x[i], 0), .13, fc=BLUE, ec=BLUE, z=5); c.txt((x[i] + (-.4 if i == 0 else .4), 0), t)
    c.save(S, "nontouch")
@fig
def splane():
    f, a = ax(6.4, 3.9); a.axis("off"); a.axvspan(0, 4.3, color=LRED, alpha=.5, lw=0); a.annotate("", (4.4, 0), (-5, 0), arrowprops=dict(arrowstyle="-|>", color="#444")); a.annotate("", (0, 3.6), (0, -2.1), arrowprops=dict(arrowstyle="-|>", color="#444")); a.text(4.45, 0, "σ", va="center"); a.text(.12, 3.5, "jω"); t = np.linspace(0, 1, 160); W = .95
    for x, y, fn, dx, dy in ((-3.4, 0, np.exp(-4 * t), -.5, .3), (-1.4, 0, np.exp(-1.6 * t), -.45, .3), (2.2, 0, .16 * np.exp(1.9 * t), -.4, .3), (-2.6, 2, np.exp(-3.4 * t) * np.cos(16 * t), .25, .15), (0, 2, .8 * np.cos(16 * t), .25, .15), (2.2, 2, .22 * np.exp(1.5 * t) * np.cos(16 * t), .25, .15)):
        cross(a, x, y); (cross(a, x, -y * .75, "#8fa6c9", 7) if y else 0); y0 = y + dy + (.35 if y else 0); a.plot([x + dx, x + dx + W * 1.15], [y0, y0], color=GREY, lw=.8); a.plot(x + dx + W * t * 1.1, y0 + fn * .75, color=RED if x > 0 else (ORANGE if x == 0 else BLUE), lw=1.7)
    a.text(-4.9, 3.35, "stable: decays", color=BLUE, fontweight="bold"); a.text(4.2, 3.35, "unstable: grows", color=RED, ha="right", fontweight="bold"); a.set(xlim=(-5.1, 4.7), ylim=(-2.2, 3.8)); save(f, S, "splane")
@fig
def first():
    f, a = ax(5.2, 2.8); t = np.linspace(0, 5.5, 300); a.plot([0, 5.5], [1, 1], "--", color=GREY, lw=1.2); a.plot([0, 1], [0, 1], color=ORANGE, lw=1.4); a.plot(t, 1 - np.exp(-t), color=BLUE, lw=2.4)
    for x, l in ((1, "63%"), (2, "86%"), (3, "95%"), (4, "98%")): y = 1 - np.exp(-x); a.plot([x, x], [0, y], ":", color=GREY, lw=1.1); a.plot(x, y, "o", color=RED, ms=5); a.text(x + .08, y - .12, l, color=RED)
    a.annotate("initial slope = a", (.55, .55), (1.12, .24), color=ORANGE, bbox=dict(fc="white", ec="none", pad=2), arrowprops=dict(arrowstyle="-", color=ORANGE, lw=.9)); a.set(xlim=(0, 5.6), ylim=(0, 1.12)); clean(a, [0, (1, "1/a"), (2, "2/a"), (3, "3/a"), (4, "4/a = T_s"), ], [0, 1], "t", "c(t)"); save(f, S, "first")
@fig
def second():
    f, a = ax(5.6, 3); t = np.linspace(0, 14, 700); a.plot([0, 14], [1, 1], "--", color=GREY, lw=1.1)
    for z, col, l in ((0, GREY, "ζ = 0"), (.2, RED, "0.2"), (.5, ORANGE, "0.5"), (1, BLUE, "1"), (2, GREEN, "2")): a.plot(t, step2(z, 1, t), color=col, lw=1.9, label=l)
    a.legend(frameon=False, ncol=5, loc="lower center", bbox_to_anchor=(.5, 1), fontsize=10, handlelength=1.3, columnspacing=1.2); a.set(xlim=(0, 14), ylim=(0, 2.1)); clean(a, [0, 5, 10], [0, 1, 2], "ω_n t", "c(t)"); save(f, S, "second")
@fig
def specs():
    f, a = ax(5.6, 3.1); z = .3; t = np.linspace(0, 14, 700); y = step2(z, 1, t); tp = np.pi / np.sqrt(1 - z * z); pk = step2(z, 1, np.array([tp]))[0]; ts = 4 / z; a.axhspan(.98, 1.02, color=LYEL, lw=0); a.axhline(1, color=GREY, lw=.9, ls="--"); a.plot(t, y, color=BLUE, lw=2.3); a.plot([tp, tp], [0, pk], ":", color=RED, lw=1.3); a.plot([0, tp], [pk, pk], ":", color=RED, lw=1.3); a.plot(tp, pk, "o", color=RED, ms=5); a.plot([ts, ts], [0, 1.02], ":", color=GREEN, lw=1.4)
    a.annotate("", (4.9, pk), (4.9, 1), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.4, mutation_scale=9, shrinkA=0, shrinkB=0)); a.plot([tp, 5.1], [pk, pk], ":", color=RED, lw=1); a.text(5.15, 1.24, "overshoot", color=RED); a.text(9.2, 1.1, "±2% band"); a.set(xlim=(0, 14.3), ylim=(0, 1.5)); clean(a, [0, (tp, "T_p"), (ts, "T_s")], [0, (1, "c(∞)"), (pk, "c_max")], None, None); save(f, S, "specs")
@fig
def lines():
    f, A = ax(8.2, 2.7, 3); P0 = ((-1, 1.7), (-2, 1.7)), ((-1.8, 1), (-1.8, 2)), ((-1, .75), (-2, 1.5))
    for i, (a, t) in enumerate(zip(A, ("same settling time", "same peak time", "same overshoot"))):
        a.axhline(0, color="#444", lw=.8); a.axvline(0, color="#444", lw=.8); a.set(xlim=(-3, .7), ylim=(-2.6, 2.6)); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=11); [s.set_visible(False) for s in a.spines.values()]; a.text(.6, .12, "σ", ha="center"); a.text(.1, 2.35, "jω")
        for col, k in ((BLUE, 1), (RED, 2)):
            if i == 0: a.plot([-k] * 2, [-2.4, 2.4], "--", color=col, lw=1.3); Q = [(-k, .8), (-k, 1.8)]
            if i == 1: [a.plot([-2.9, .2], [s * k] * 2, "--", color=col, lw=1.3) for s in (1, -1)]; Q = [(-.8, k), (-2, k)]
            if i == 2: m = 2 / k; r = min(2.9, 2.4 / m); [a.plot([0, -r], [0, s * r * m], "--", color=col, lw=1.3) for s in (1, -1)]; Q = [(-.55, .55 * m), (-1.1, 1.1 * m)]
            for x, y in Q: cross(a, x, y, col, 8); cross(a, x, -y, col, 8)
        a.text(-2.95, 2.3 if i != 1 else 2.35, "", fontsize=9)
    f.text(.5, -.02, "Blue: one value.   Red: another value.", ha="center", fontsize=10.5); f.tight_layout(w_pad=1.5); save(f, S, "lines")
@fig
def inputs():
    f, A = ax(8.2, 2.5, 3); t = np.linspace(0, 5, 300); e = 1 - np.exp(-1.5 * t)
    for a, r, y, n, x in zip(A, (np.ones_like(t), t, t * t / 2), (.8 * e, t - .8 * e, t * t / 2 - 1.6 * (1 - np.exp(-1.2 * t) * (1 + 1.2 * t)) ), ("step", "ramp", "parabola"), (4.5, 4, 4)):
        a.plot(t, r, "--", color=GREY, lw=1.6, label="input"); a.plot(t, y, color=BLUE, lw=2.2, label="output"); a.set(xlim=(0, 5), ylim=(0, r.max() * 1.18)); clean(a, [0], [], "t", t=n); lo, hi = np.interp(x, t, y), np.interp(x, t, r); a.plot([x, x], [lo, hi], color=RED, lw=2.2); a.text(x - .15 if n != "step" else x - .15, (lo + hi) / 2 + (0 if n == "step" else r.max() * .13), "error", color=RED, ha="right", va="center")
    A[0].legend(frameon=False, loc="lower right", fontsize=10); f.tight_layout(w_pad=1.5); save(f, S, "inputs")
@fig
def locus():
    f, a = ax(5.6, 4.4); Ks = np.concatenate([np.linspace(0, 4.06, 200), np.linspace(4.07, 400, 1500)]); R = np.array([np.sort_complex(np.roots([1, 7, 10, k])) for k in Ks]); sa = -7 / 3
    a.axvspan(0, 2.2, color=LRED, alpha=.5, lw=0); a.axhline(0, color="#444", lw=.8); a.axvline(0, color="#444", lw=.8)
    for s in (1, -1): a.plot([sa, sa + 4.2], [0, s * 4.2 * np.sqrt(3)], "--", color=GREY, lw=1.2)
    a.plot(R.real.ravel(), R.imag.ravel(), ".", color=BLUE, ms=2.6)
    for p in (0, -2, -5): cross(a, p, 0, INK, 10)
    b = (-14 + np.sqrt(76)) / 6; a.plot(b, 0, "o", color=ORANGE, ms=6, zorder=6); a.annotate("breakaway −0.88", (b, 0), (-3.7, -1.6), color=ORANGE, arrowprops=dict(arrowstyle="-", color=ORANGE, lw=.9), ha="center"); a.plot([0, 0], [np.sqrt(10), -np.sqrt(10)], "o", color=RED, ms=6, zorder=6); a.text(.2, 3.05, "j3.16, K = 70", color=RED, fontsize=10, va="top"); a.text(-2.3, 2.9, "asymptote\nat 60°", color="#666", ha="center", fontsize=10); a.plot([-1.55, -.95], [2.45, 2.42], color=GREY, lw=.8); a.text(2.1, -.7, "unstable", color=RED, ha="right"); a.set(xlim=(-7.2, 2.2), ylim=(-5, 5)); clean(a, [-5, -2, 0], [], "σ", "jω", zero=False); save(f, S, "locus")
def G1(w): return 100 / (1j * w * (1j * w + 10))
@fig
def bode():
    f, (a, b) = ax(5.8, 4.4, m=2, sharex=True); w = np.logspace(-1, 3, 400); H = G1(w); L_ = 20 * np.log10(10 / w) - 20 * np.log10(np.maximum(1, w / 10)); a.semilogx(w, L_, "--", color=ORANGE, lw=1.6, label="straight lines"); a.semilogx(w, 20 * np.log10(abs(H)), color=BLUE, lw=2.1, label="true curve"); a.legend(frameon=False, fontsize=10); a.text(.55, -6, "−20 dB/dec", ha="center", color="#555"); a.text(40, -68, "−40 dB/dec", ha="center", color="#555"); a.axvline(10, color=GREY, ls=":", lw=1)
    b.semilogx(w, -90 - np.clip(45 * np.log10(w), 0, 90), "--", color=ORANGE, lw=1.6); b.semilogx(w, np.degrees(np.unwrap(np.angle(H))), color=BLUE, lw=2.1); b.axvline(10, color=GREY, ls=":", lw=1)
    X = [(.1, "0.1"), (1, "1"), (10, "10"), (100, "100"), (1000, "1000")]; grid(a); grid(b); clean(a, X, [-80, -40, 0, 40], None, "gain (dB)", zero=False); clean(b, X, [-180, -135, -90], "ω (rad/s)", "phase (°)", zero=False); f.tight_layout(h_pad=.8); save(f, S, "bode")
@fig
def nyq():
    f, A = ax(8.4, 3, 3); w = np.concatenate([np.linspace(0, 6, 900), np.linspace(6, 60, 500)]); H = 1 / ((1j * w + 1) * (1j * w + 2) * (1j * w + 3)); th = np.linspace(0, 2 * np.pi, 100)
    for a, K, t, col in zip(A, (24, 60, 100), ("K = 24: stable", "K = 60: limit", "K = 100: unstable"), (GREEN, ORANGE, RED)):
        Z = K * H; a.plot(Z.real, Z.imag, color=BLUE, lw=2); a.plot(Z.real, -Z.imag, "--", color=BLUE, lw=1.3); i = int(np.argmax((w > .3) & (Z.imag > -1.1) & (Z.real < 0))); a.annotate("", (Z.real[i + 4], Z.imag[i + 4]), (Z.real[i], Z.imag[i]), arrowprops=dict(arrowstyle="-|>", color=BLUE, mutation_scale=13)); a.plot(-1, 0, "o", color=RED, ms=6, zorder=6); a.text(*{24: (-1.05, .16), 60: (-1.3, .16), 100: (-.95, -.62)}[K], "−1", color=RED, ha="right" if K < 90 else "center", fontweight="bold"); a.axhline(0, color="#444", lw=.7); a.axvline(0, color="#444", lw=.7); a.set(xlim=(-2.7, 1.3), ylim=(-1.9, 1.9)); a.set_aspect("equal"); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]; a.set_title(t, fontsize=11, color=col)
    f.tight_layout(w_pad=1); save(f, S, "nyq")
@fig
def margins():
    f, (a, b) = ax(5.8, 4.4, m=2, sharex=True); w = np.logspace(-1, 2, 600); H = 40 / ((1j * w + 1) * (1j * w + 2) * (1j * w + 5)); m = 20 * np.log10(abs(H)); p = np.degrees(np.unwrap(np.angle(H))); wg = np.interp(0, -m, w); wp = np.sqrt(17); mg = np.interp(wp, w, m); pg = np.interp(wg, w, p)
    a.semilogx(w, m, color=BLUE, lw=2.2); a.axhline(0, color="#444", lw=1); b.semilogx(w, p, color=BLUE, lw=2.2); b.axhline(-180, color="#444", lw=1)
    for q in (a, b): q.axvline(wg, color=GREEN, ls=":", lw=1.3); q.axvline(wp, color=RED, ls=":", lw=1.3); grid(q)
    a.plot([wp, wp], [mg, 0], color=RED, lw=3.4, solid_capstyle="butt"); b.plot([wg, wg], [-180, pg], color=GREEN, lw=3.4, solid_capstyle="butt"); a.text(wp * 1.15, 3, "gain margin 10 dB", color=RED, va="bottom"); b.text(wg / 1.15, -205, f"phase margin {180+pg:.0f}°", color=GREEN, ha="right", va="top")
    X = [(.1, "0.1"), (1, "1"), (10, "10"), (100, "100")]; a.set_ylim(-60, 25); b.set_ylim(-275, 8); clean(a, X, [-40, -20, 0, 20], None, "gain (dB)", zero=False); clean(b, X, [-270, -180, -90, 0], "ω (rad/s)", "phase (°)", zero=False); f.tight_layout(h_pad=.8); save(f, S, "margins")
@fig
def phase():
    c = Ckt(U=.38); c.txt((-1.45, 0), "u", ha="right"); ar(c, (-1.35, 0), (-.32, 0)); sj(c, (0, 0), south="−"); X = (2.4, 5.6, 8.8); ar(c, (.32, 0), (1.75, 0)); c.txt((1, .34), "ẋ₃", fs=10.5)
    for i, x in enumerate(X): bk(c, x, 0, "1/s", 1.3, 1.1); ar(c, (x + .65, 0), (x + 2.55, 0)) if i < 2 else c.line([(x + .65, 0), (x + 1.6, 0)], lw=1.4); c.dot((x + 1.6, 0)); c.txt((x + 1.25, .34), ("x₃", "x₂", "x₁")[i], fs=10.5)
    y = -1.7; c.txt((-1.3, y - .05), "") 
    for i, x in enumerate(X): P_ = x + 1.6; yy = -1.6 - 1.45 * i; bk(c, x, yy, ("a_2", "a_1", "a_0")[i], 1.1, .95, True); ar(c, (P_, 0), (P_, yy), (x + .55, yy)); c.line([(x - .55, yy), (0, yy)], lw=1.4)
    c.dot((0, -1.6), (0, -3.05)); ar(c, (0, -4.5), (0, -.32))
    for i, x in enumerate(X): P_ = x + 1.6; yy = 2 + 0 * i; bk(c, P_, 1.55, ("b_2", "b_1", "b_0")[i], 1.1, .9); ar(c, (P_, 0), (P_, 1.1)); (ar(c, (P_, 2), (P_, 2.9), (12.4, 2.9)) if i == 0 else None); (ar(c, (P_, 2), (P_, 2.9)) if i else None)
    c.dot((7.2, 2.9), (10.4, 2.9)); c.circ((12.72, 2.9), .32, fc=LYEL, ec=ORANGE); c.txt((12.72, 2.9), "+", fs=13); ar(c, (13.04, 2.9), (14.1, 2.9)); c.txt((14.25, 2.9), "y", ha="left"); c.save(S, "phase")
@fig
def pid():
    c = Ckt(U=.38); c.txt((-1.45, 0), "R", ha="right"); ar(c, (-1.35, 0), (-.32, 0)); sj(c, (0, 0), south="−"); c.line([(.32, 0), (1.9, 0)], lw=1.4); c.txt((.95, .32), "E", fs=10.5); c.dot((1.9, 0))
    for y, t, n, e in ((1.7, "K_P", "present", 1), (0, "K_I / s", "past", 0), (-1.7, "K_D s", "future", -1)):
        ar(c, *([(1.9, 0), (1.9, y), (3, y)] if y else [(1.9, 0), (3, 0)])); bk(c, 4.1, y, t, 2.2, 1.1); c.txt((5.45, y + .27), n, fs=9.5, c="#666", ha="left"); ar(c, *([(5.2, y), (7.4, y), (7.4, .32 * e)] if y else [(5.2, 0), (7.08, 0)]))
    sj(c, (7.4, 0), south="+", north="+"); ar(c, (7.72, 0), (9, 0)); c.txt((8.4, .32), "U", fs=10.5); bk(c, 10.1, 0, "Plant", 2.2, 1.3); ar(c, (11.2, 0), (13.2, 0)); c.txt((13.35, 0), "C", ha="left"); c.dot((12.2, 0)); ar(c, (12.2, 0), (12.2, -3), (0, -3), (0, -.32)); c.save(S, "pid")
def cl(n, d, t):
    """Step response of n/d by residues (simple poles)."""
    p = np.roots(np.polymul(d, [1, 0])); dd = np.polyder(np.polymul(d, [1, 0])); return sum(np.polyval(n, q) / np.polyval(dd, q) * np.exp(q * t) for q in p).real
@fig
def pidresp():
    f, a = ax(5.6, 3); t = np.linspace(0, 12, 700); D = np.polymul([1, 1], [1, 3]); a.axhline(1, color=GREY, ls="--", lw=1.1)
    for P_, I_, D_, col, l in ((6, 0, 0, ORANGE, "P"), (6, 5, 0, RED, "PI"), (9, 7, 3, BLUE, "PID")): n = [D_, P_, I_] if I_ else [P_]; d = np.polyadd(np.polymul(D, [1, 0]), n) if I_ else np.polyadd(D, n); a.plot(t, cl(n, d, t), color=col, lw=2.1, label=l)
    a.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(.5, 1), fontsize=10); a.set(xlim=(0, 12), ylim=(0, 1.45)); clean(a, [0, 4, 8, 12], [0, 1], "t (s)", "c(t)"); save(f, S, "pidresp")

if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(sys.argv[1:] or FIG), "figures")

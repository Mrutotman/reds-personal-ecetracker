"""Lesson figures for ECEN 453. Run: python3 tools/courses/robo_figs.py → content/robo/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "robo"
def link(c, p, q, w=.32, k=0):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); n_ = (-math.sin(a) * w, math.cos(a) * w); c.poly([(p[0] + n_[0], p[1] + n_[1]), (q[0] + n_[0], q[1] + n_[1]), (q[0] - n_[0], q[1] - n_[1]), (p[0] - n_[0], p[1] - n_[1])], fc=F[k][0], ec=F[k][1])
def J(c, *P, r=.38):
    for p in P: c.circ(p, r, fc="white", ec=INK, z=5); c.circ(p, .1, fc=INK, z=6)
def axes2(c, o, a, t, k, s=2):
    for d, n_ in ((0, "x"), (90, "y")): q = (o[0] + s * math.cos(math.radians(a + d)), o[1] + s * math.sin(math.radians(a + d))); ar(c, o, q, k, 2); c.txt((q[0] + .35 * math.cos(math.radians(a + d)), q[1] + .35 * math.sin(math.radians(a + d))), n_, c=k, fs=11, bold=True)
    c.txt((o[0] - .3, o[1] - .45), t, c=k, fs=10.5, ha="center")
@fig
def anatomy():
    c = Ckt(U=.45); B(c, -1.2, -.6, 2.4, .8, 4); P_ = [(0, .6), (.4, 3.6), (3.6, 4.6), (5.2, 3.4)]; link(c, P_[0], P_[1], .42); link(c, P_[1], P_[2], .34); link(c, P_[2], P_[3], .24); J(c, *P_[:3]); J(c, P_[3], r=.28)
    L(c, P_[3], (5.6, 2.7), lw=3); L(c, (5.2, 2.7), (6, 2.7), lw=3); L(c, (5.2, 2.7), (5.2, 2.1), lw=3); L(c, (6, 2.7), (6, 2.1), lw=3)
    for p, q, t, h in (((-1.4, -.2), (-2.4, -.2), "base", "right"), ((-.4, 2.2), (-1.5, 2.2), "link", "right"), ((3.6, 5.1), (3.6, 5.8), "joint with\nmotor and encoder", "center"), ((5.55, 3.5), (6.6, 3.8), "wrist, flange", "left"), ((6.15, 2.4), (6.9, 2.4), "gripper\n(end effector)", "left")): L(c, p, q, c="#777", lw=1.2); c.txt((q[0] + (-.1 if h == "right" else .1 if h == "left" else 0), q[1] + (.45 if h == "center" else 0)), t, ha=h, fs=10.5)
    c.save(S, "anatomy")
@fig
def types():
    c = Ckt(U=.42); t = np.linspace(0, 2 * math.pi, 60)
    c.at(0, 0); c.poly([(1.6 * math.cos(a), 1.6 * math.sin(a)) for a in t], fc=F[0][0], ec=BLUE); B(c, -.35, -1.9, .7, .8, 4); link(c, (0, -1.1), (.2, .1), .15, 5); link(c, (.2, .1), (1.1, .5), .12, 5); c.txt((0, -2.5), "6-axis arm", bold=True, fs=10.5)
    c.at(5, 0); u = np.linspace(-2.2, 2.2, 40); c.poly([(1.7 * math.cos(a), 1.7 * math.sin(a)) for a in u] + [(.6 * math.cos(a), .6 * math.sin(a)) for a in u[::-1]], fc=F[2][0], ec=ORANGE); link(c, (0, 0), (.8, .5), .14, 5); link(c, (.8, .5), (1.3, -.3), .11, 5); J(c, (0, 0), r=.2); c.txt((0, -2.5), "SCARA (from above)", bold=True, fs=10.5)
    c.at(10, 0); B(c, -1.6, -1.3, 3.2, 2.5, 3); L(c, (-1.8, 1.2), (1.8, 1.2), lw=3); L(c, (-1.8, -1.6), (-1.8, 1.2), lw=3); L(c, (1.8, -1.6), (1.8, 1.2), lw=3); B(c, .2, .9, .7, .6, 5); L(c, (.55, .9), (.55, -.2), lw=2.5); c.txt((0, -2.5), "gantry", bold=True, fs=10.5)
    c.at(15, 0); c.poly([(-1.3, -.7), (1.3, -.7), (1, -1.4), (-1, -1.4)], fc=F[1][0], ec=RED); B(c, -1.2, 1.2, 2.4, .4, 4); [L(c, (a, 1.2), (b, .3), (e, -.7), lw=2.2) for a, b, e in ((-1, -1.6, -.25), (1, 1.6, .25), (0, .2, 0))]; L(c, (-.4, -.7), (.4, -.7), lw=3); c.txt((0, -2.5), "delta", bold=True, fs=10.5); c.save(S, "types")
@fig
def frames():
    c = Ckt(U=.45); axes2(c, (0, 0), 0, "robot", BLUE, 2.4); axes2(c, (5, 1.6), 90, "camera", ORANGE, 2.2); p = (3.4, 4); c.circ(p, .18, fc=RED, ec=RED, z=6); c.txt((p[0] - .1, p[1] + .5), "part", c=RED, bold=True); L(c, (0, 0), p, c=BLUE, ls="--", lw=1.3); L(c, (5, 1.6), p, c=ORANGE, ls="--", lw=1.3); ar(c, (0, 0), (4.85, 1.55), GREY, 1.4); c.txt((3.1, .55), "shift t", fs=10.5, c="#666"); c.save(S, "frames")
def arm(c, a, b, k=0, ls="-"):
    p = (3 * math.cos(math.radians(a)), 3 * math.sin(math.radians(a))); q = (p[0] + 2.4 * math.cos(math.radians(a + b)), p[1] + 2.4 * math.sin(math.radians(a + b))); link(c, (0, 0), p, .2, k); link(c, p, q, .16, k); J(c, (0, 0), p, r=.28); return p, q
def arc_(c, o, r, a, b, t, k=RED): u = np.radians(np.linspace(a, b, 30)); c.plot(o[0] + r * np.cos(u), o[1] + r * np.sin(u), c=k, lw=1.7); m = math.radians((a + b) / 2); c.txt((o[0] + (r + .45) * math.cos(m), o[1] + (r + .45) * math.sin(m)), t, c=k, fs=11.5, bold=True)
@fig
def arm2():
    c = Ckt(U=.5); L(c, (-.6, 0), (5.6, 0), c=GREY, lw=1.2); p, q = arm(c, 30, 45); L(c, p, (p[0] + 1.9 * math.cos(math.radians(30)), p[1] + 1.9 * math.sin(math.radians(30))), c=GREY, ls="--", lw=1.2); arc_(c, (0, 0), 1.4, 0, 30, "θ1"); arc_(c, p, 1.3, 30, 75, "θ2"); c.circ(q, .14, fc=RED, ec=RED, z=6); c.txt((q[0] + .25, q[1]), "(x, y)", ha="left", c=RED, bold=True); c.txt((1.1, 1.25), "L1", fs=11.5, bold=True); c.txt((2.55, 2.75), "L2", fs=11.5, bold=True, ha="right"); c.save(S, "arm2")
@fig
def elbow():
    c = Ckt(U=.5); L(c, (-.6, 0), (5.2, 0), c=GREY, lw=1.2); x = 65; q = (3 * math.cos(math.radians(5)) + 2.4 * math.cos(math.radians(5 + x)), 3 * math.sin(math.radians(5)) + 2.4 * math.sin(math.radians(5 + x))); m = math.degrees(math.atan2(q[1], q[0])); arm(c, 2 * m - 5, -x, 2); arm(c, 5, x, 0); c.circ(q, .16, fc=RED, ec=RED, z=7); c.txt((q[0] + .3, q[1] + .1), "same point", ha="left", c=RED, fs=10.5); c.txt((4, .75), "elbow down", ha="left", fs=10.5, c=BLUE); c.txt((.5, 2.6), "elbow up", ha="right", fs=10.5, c=ORANGE); c.save(S, "elbow")
@fig
def tn():
    c = Ckt(U=.45); c.axes(-.2, 6.6, -.2, 4.6, yl="speed"); c.txt((6.7, 0), "torque", ha="left", fs=10.5); L(c, (0, 4), (6, 0), c=BLUE, lw=2.4); x = np.linspace(0, 6, 60); c.plot(x, 4 * (x / 6) * (1 - x / 6) * 2.6, c=ORANGE, lw=2); c.txt((3, 2.95), "power", c=ORANGE, fs=10.5); c.dot((1.2, 3.2)); c.txt((1.4, 3.5), "normal load", ha="left", fs=10.5); c.txt((6, -.45), "stall", fs=10.5, c=RED); c.txt((-.25, 4), "no load", ha="right", fs=10.5); c.save(S, "tn")
@fig
def pinhole():
    c = Ckt(U=.45); L(c, (0, -.9), (0, .9), lw=3); c.txt((0, 1.3), "lens", fs=10.5); L(c, (-2.2, -1.7), (-2.2, 1.7), c=BLUE, lw=3); c.txt((-2.2, 2.1), "sensor", fs=10.5, c=BLUE); L(c, (-2.6, 0), (7.2, 0), c=GREY, ls="--", lw=1.1); ar(c, (6, 0), (6, 2.7), RED, 2.4); c.txt((6.3, 1.4), "X", ha="left", c=RED, bold=True); L(c, (6, 2.7), (-2.2, -.99), c="#666", lw=1.3); ar(c, (-2.2, 0), (-2.2, -.99), RED, 2.2); c.txt((-2.5, -.55), "u", ha="right", c=RED, bold=True)
    ar(c, (0, -1.4), (6, -1.4), "#555", 1.4, True); c.txt((3, -1.8), "Z", bold=True); ar(c, (-2.2, -2.1), (0, -2.1), "#555", 1.4, True); c.txt((-1.1, -2.5), "f", bold=True); c.save(S, "pinhole")
@fig
def trap():
    c = Ckt(U=.42)
    for x, P_, t in ((0, [(0, 0), (1.4, 3), (4.6, 3), (6, 0)], "long move: trapezoid"), (8.4, [(0, 0), (1, 2.15), (2, 0)], "short move: triangle")):
        c.at(x, 0); c.axes(-.2, 6.6 if x == 0 else 4, -.2, 4, yl="speed"); c.poly(P_, fc=F[0][0], ec=BLUE); c.txt(((3 if x == 0 else 1.8), -1), t, fs=10.5, bold=True); L(c, (0, 3), (6.2 if x == 0 else 3.6, 3), c=RED, ls="--", lw=1.2); c.txt((6.3 if x == 0 else 3.7, 3), "limit v", ha="left", c=RED, fs=10.5); c.txt((3 if x == 0 else 2.9, 1.3 if x == 0 else 1), "area = d", fs=10.5)
    c.save(S, "trap")
@fig
def astar():
    c = Ckt(U=.45); G = ["......", "..#...", "S.#..G", "..#...", "......"]; P_ = [(0, 2), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (4, 2), (5, 2)]
    for y, r_ in enumerate(G):
        for x, t in enumerate(r_): c.box(x, -y, .96, .96, None, fc="#555" if t == "#" else "white", ec=GREY, r=0)
    c.line([(x + .48, -y + .48) for x, y in P_], c=BLUE, lw=3, z=6); [c.txt((x + .48, -2 + .48), t, bold=True, fs=13, c=k, bg="white") for x, t, k in ((0, "S", GREEN), (5, "G", RED))]; c.save(S, "astar")
@fig
def cascade():
    c = Ckt(U=.4); X = [0, 3.8, 7.6, 11.4]; T_ = [("Position\nloop", 0), ("Speed\nloop", 2), ("Current\nloop", 1), ("Motor,\ngear, arm", 3)]
    for x, (t, k) in zip(X, T_): bx(c, x, 0, 2.5, 1.5, t, k, 10.5)
    ar(c, (-2.6, 0), (-1.25, 0)); c.txt((-2.7, 0), "target", ha="right", fs=10.5); [ar(c, (X[i] + 1.25, 0), (X[i + 1] - 1.25, 0)) for i in range(3)]; [c.txt((X[i] + 1.9, .4), t, fs=10) for i, t in enumerate(("speed", "torque", "PWM"))]; L(c, (12.65, 0), (13.6, 0)); c.txt((13.7, 0), "angle", ha="left", fs=10.5)
    for i, (x, y) in enumerate(((7.6, -1.6), (3.8, -2.4), (0, -3.2))): X0 = 11 + i * .5; L(c, (X0, -.75), (X0, y), (x, y)); ar(c, (x, y), (x, -.75)); c.txt((x + 1.7, y + .32), ("current", "speed", "position")[i], fs=10)
    c.save(S, "cascade")
@fig
def cell():
    c = Ckt(U=.42); L(c, (0, 0), (0, 6), (9, 6), (9, 0), lw=2.6, c="#777"); L(c, (0, 0), (2.6, 0), lw=2.6, c="#777"); L(c, (6.4, 0), (9, 0), lw=2.6, c="#777"); L(c, (2.6, 0), (6.4, 0), c=RED, ls="--", lw=2.4); c.txt((4.5, -.45), "light curtain", c=RED, fs=10.5); c.circ((4.5, 3.4), .7, fc=F[2][0], ec=ORANGE); c.txt((4.5, 3.4), "robot", fs=10.5); t = np.linspace(0, 2 * math.pi, 80); c.plot(4.5 + 2.3 * np.cos(t), 3.4 + 2.3 * np.sin(t), c=ORANGE, lw=1.2, ls="--"); bx(c, 4.5, 1, 2.2, .8, "table", 0, 10.5); bx(c, 7.9, 3.4, 1.4, 1.5, "ma-\nchine", 4, 10.5); L(c, (0, 2.6), (-1.1, 3.6), c=GREEN, lw=3); c.txt((-1.2, 2.7), "door with\nswitch", ha="right", c=GREEN, fs=10.5); c.txt((9.25, 5.6), "fence", ha="left", fs=10.5); bx(c, 10.6, .8, 1.5, .9, "reset", 0, 10.5); c.circ((10.6, 2.2), .4, fc=RED, ec=RED); c.txt((11.2, 2.2), "emergency stop", ha="left", fs=10.5); c.save(S, "cell")
if __name__ == "__main__": main()

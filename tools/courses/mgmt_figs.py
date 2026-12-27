"""Lesson figures for ENSC 024. Run: python3 tools/courses/mgmt_figs.py → content/mgmt/fig/*.svg"""
from figkit import *
S = "mgmt"
def L(k_, *a, **k): k_.line(list(a), **k)
def loop(c, T, rx=4.4, ry=2.5, w=3.2, h=1.15):
    """Four boxes in a loop, clockwise from the top."""
    P = [(0, ry), (rx, 0), (0, -ry), (-rx, 0)]; [bx(c, *p, w, h, t, k, 11) for p, (t, k) in zip(P, T)]; a, b = w / 2 + .1, h / 2 + .1
    for p, q in (((a, ry), (rx, b)), ((rx, -b), (a, -ry)), ((-a, -ry), (-rx, -b)), ((-rx, b), (-a, ry))): ar(c, p, q, INK, 1.7)
@fig
def timeline():
    c = Ckt(U=.42); T = [("1900s", "Scientific\nmanagement", 0), ("1910s", "Administrative,\nbureaucracy", 2), ("1930s", "Human\nrelations", 3), ("1940s", "Management\nscience", 1), ("1960s", "Systems,\ncontingency", 4), ("1980s", "Quality,\nTheory Z", 0)]
    for i, (y, t, k) in enumerate(T): r, q = divmod(i, 3); x, Y = q * 4.3, -r * 2.8; bx(c, x, Y, 3.5, 1.3, t, k, 10.5); c.txt((x, Y + .95), y, fs=10.5, bold=True, c=F[k][1]); q < 2 and ar(c, (x + 1.75, Y), (x + 2.55, Y))
    L(c, (8.6, -.7), (8.6, -1.3), (0, -1.3)); ar(c, (0, -1.3), (0, -1.6)); c.save(S, "timeline")
@fig
def system():
    c = Ckt(U=.42); c.box(-2.3, -1.8, 14.4, 4, "", fc="white", ec=GREY); c.txt((5, 1.8), "environment: customers, law, competitors", fs=10.5, c="#555"); flowrow(c, [("Input", 0, "people, money"), ("Process", 2, "work"), ("Output", 3, "goods, services")], w=3.2, g=1.7, h=1.15, fs=11); L(c, (9.8, -.6), (9.8, -2.15), (1.1, -2.15), c=RED, lw=1.5) if 0 else None; c.save(S, "system")
@fig
def functions(): c = Ckt(U=.42); loop(c, [("Planning", 0), ("Organizing", 2), ("Leading", 3), ("Controlling", 1)]); c.txt((0, 0), "goals", fs=11, bold=True, c="#555"); c.save(S, "functions")
@fig
def skills():
    c = Ckt(U=.42); W = 8.5
    for i, (t, a, b, k_) in enumerate((("Top", .15, .4, .45), ("Middle", .3, .4, .3), ("First line", .5, .4, .1))):
        y = -i * 1.4; x = 0; c.txt((-.3, y + .45), t, ha="right", fs=11)
        for v, k in ((a, 0), (b, 3), (k_, 2)): c.box(x, y, v * W, .95, "", fc=F[k][0], ec=F[k][1], r=0); x += v * W
    [c.txt((x, 1.4), t, fs=10.5, c=F[k][1], bold=True) for x, t, k in ((.6, "technical", 0), (3.6, "human", 3), (6.9, "conceptual", 2))]; c.save(S, "skills")
@fig
def bcg():
    c = Ckt(U=.45)
    for x, y, t, n_, k in ((0, 0, "Cash cow", "give cash", 3), (3.6, 0, "Dog", "sell or stop", 4), (0, 2.6, "Star", "invest", 2), (3.6, 2.6, "Question mark", "choose", 0)): c.box(x, y, 3.6, 2.6, "", fc=F[k][0], ec=F[k][1], r=0); c.txt((x + 1.8, y + 1.6), t, bold=True, fs=11.5); c.txt((x + 1.8, y + .85), n_, fs=10.5, c="#555")
    c.txt((1.8, -.4), "high share", fs=10.5); c.txt((5.4, -.4), "low share", fs=10.5); c.txt((-.2, 3.9), "high\ngrowth", ha="right", fs=10.5); c.txt((-.2, 1.3), "low\ngrowth", ha="right", fs=10.5); c.save(S, "bcg")
@fig
def cpm():
    c = Ckt(U=.45); P = {1: (0, 0), 2: (3, 0), 3: (6, 1.7), 4: (6, -1.7), 5: (9, 0), 6: (12, 0)}
    for a, b, t, k in ((1, 2, "A 3", 1), (2, 3, "B 4", 0), (2, 4, "C 6", 1), (3, 5, "D 2", 0), (4, 5, "E 5", 1), (5, 6, "F 2", 1)):
        (x, y), (u, v) = P[a], P[b]; d = math.hypot(u - x, v - y); e = .5 / d; ar(c, (x + (u - x) * e, y + (v - y) * e), (u - (u - x) * e, v - (v - y) * e), RED if k else GREY, 2.4 if k else 1.6); m = .42 if y + v >= 0 else -.45; c.txt(((x + u) / 2 + (0 if y == v else -.25 if (v - y) * m > 0 else .25), (y + v) / 2 + m), t, fs=11, c=RED if k else INK)
    [(c.circ(p, .46, fc="white"), c.txt(p, str(n_), fs=11)) for n_, p in P.items()]; c.txt((6, -3), "A–C–E–F = 16 days, A–B–D–F = 11 days", fs=10.5, c="#555"); c.save(S, "cpm")
def org(c, x, y, top, kids, k, w=1.75, g=.25):
    n = len(kids); W = n * w + (n - 1) * g; bx(c, x, y, 2.6, .9, top, k, 10.5); L(c, (x, y - .45), (x, y - .95)); L(c, (x - (W - w) / 2, y - .95), (x + (W - w) / 2, y - .95))
    for i, t in enumerate(kids): X = x - (W - w) / 2 + i * (w + g); L(c, (X, y - .95), (X, y - 1.4)); bx(c, X, y - 1.85, w, .9, t, 0, 9.5)
@fig
def structures():
    c = Ckt(U=.45); org(c, 0, 0, "President", ["Design", "Making", "Sales"], 2); c.txt((0, 1), "Functional", bold=True); x0 = 5.3; c.txt((8.6, 1), "Matrix", bold=True)
    for i, t in enumerate(["Design", "Making", "Sales"]): bx(c, 7.2 + i * 2, 0, 1.75, .85, t, 0, 9.5); L(c, (7.2 + i * 2, -.45), (7.2 + i * 2, -3.2), c=BLUE, lw=1.3)
    for j in range(2): y = -1.6 - j * 1.3; bx(c, 4.9, y, 1.9, .85, f"Project {j + 1}", 2, 9.5); L(c, (5.85, y), (11.6, y), c=ORANGE, lw=1.3); [c.circ((7.2 + i * 2, y), .22, fc="white") for i in range(3)]
    c.txt((8.3, -3.65), "each circle has two bosses", fs=10, c="#555"); c.save(S, "structures")
@fig
def staffing():
    c = Ckt(U=.42); T = [("Job analysis", 0), ("Recruitment", 0), ("Selection", 2), ("Orientation", 2), ("Training", 3), ("Appraisal", 3), ("Promotion,\ntransfer", 4), ("Separation", 1)]
    for i, (t, k) in enumerate(T):
        r, q = divmod(i, 4); q = q if r == 0 else 3 - q; x, y = q * 3.6, -r * 2.2; bx(c, x, y, 2.9, 1.1, t, k, 10.5)
        if i < 7: ar(c, (x, y - .55), (x, y - 1.65)) if i == 3 else ar(c, (x + 1.45, y), (x + 2.15, y)) if r == 0 else ar(c, (x - 1.45, y), (x - 2.15, y))
    c.save(S, "staffing")
@fig
def grid():
    c = Ckt(U=.42); c.axes(0, 9.8, 0, 9.4); [c.txt((i, -.45), str(i), fs=9.5) for i in (1, 5, 9)]; [c.txt((-.35, i), str(i), fs=9.5) for i in (1, 5, 9)]; c.txt((5, -1.15), "concern for production", fs=10.5); c.txt((0, 9.9), "concern for people", fs=10.5, ha="left")
    for x, y, t, k in ((1.9, 8.2, "1,9\nCountry club", 3), (8, 8.2, "9,9\nTeam", 0), (5, 5, "5,5\nMiddle", 2), (1.9, 1.7, "1,1\nImpoverished", 4), (8, 1.7, "9,1\nAuthority", 1)): bx(c, x, y, 3.1, 1.6, t, k, 10.5)
    c.save(S, "grid")
@fig
def maslow():
    c = Ckt(U=.45); T = [("Self-\nactualization", 2), ("Esteem", 1), ("Social", 3), ("Safety", 0), ("Physiological", 4)]; n = 5; h = 1.1; f = lambda j: (1.6 + 7.4 * j / n) / 2
    for i, (t, k) in enumerate(T): a, b, y = f(i), f(i + 1), -i * h; c.poly([(-a, y), (a, y), (b, y - h), (-b, y - h)], fc=F[k][0], ec=F[k][1]); c.txt((0, y - h / 2), t, fs=10 if i == 0 else 11)
    [c.txt((5, -h * i - h / 2), t, ha="left", fs=10.5, c="#555") for i, t in enumerate(["use your full ability", "respect, title", "friends, team", "safe job, insurance", "food, water, sleep"])]; c.save(S, "maslow")
@fig
def comm():
    c = Ckt(U=.42); flowrow(c, [("Sender", 0, ""), ("Encode", 2, ""), ("Channel", 4, ""), ("Decode", 2, ""), ("Receiver", 3, "")], w=2.3, g=.75, h=1.1, fs=10.5); L(c, (12.2, -.55), (12.2, -1.7), (0, -1.7), c=BLUE, lw=1.6); ar(c, (0, -1.7), (0, -.6), BLUE, 1.6); c.txt((6.1, -1.35), "feedback", fs=10.5, c=BLUE); ar(c, (6.1, 1.7), (6.1, .6), RED, 2); c.txt((6.3, 1.4), "noise", fs=10.5, c=RED, ha="left"); c.save(S, "comm")
@fig
def control(): c = Ckt(U=.42); loop(c, [("Set a standard", 0), ("Measure", 2), ("Compare", 3), ("Correct", 1)]); c.save(S, "control")
@fig
def chart():
    c = Ckt(U=.42); c.axes(0, 10.4, -.2, 5.2, yl="sample mean"); Y = [2.6, 3.1, 2.3, 2.8, 2, 2.6, 3.2, 2.5, 4.7, 2.7, 2.4, 2.9]; X = [.6 + .78 * i for i in range(12)]
    for y, t, k, s in ((4.2, "upper limit", RED, "--"), (2.6, "mean", GREEN, "-"), (1, "lower limit", RED, "--")): L(c, (0, y), (9.9, y), c=k, ls=s, lw=1.4); c.txt((10, y), t, ha="left", fs=10.5, c=k)
    L(c, *zip(X, Y), c=BLUE, lw=1.8); [c.circ(p, .11, fc=RED if p[1] > 4.2 else BLUE, ec=RED if p[1] > 4.2 else BLUE) for p in zip(X, Y)]; c.txt((X[8] + .3, 4.85), "special cause", ha="left", fs=10.5, c=RED); c.save(S, "chart")
@fig
def evm():
    c = Ckt(U=.42); c.axes(-.2, 8.2, -.2, 5.4, yl="cost"); c.txt((8.3, 0), "time", ha="left", fs=10.5); t = np.linspace(0, 1, 60); s = lambda u, m, w: m * (3 * u ** 2 - 2 * u ** 3); c.plot(t * 7.8, s(t, 5, 0), c=GREY, ls="--"); u = np.linspace(0, .6, 40); now = 4.68
    c.plot(u * 7.8, s(u, 5, 0) * 1.18, c=RED); c.plot(u * 7.8, s(u, 5, 0) * .74, c=BLUE); L(c, (now, 0), (now, 4.6), c=INK, ls=":", lw=1.2); c.txt((now, -.4), "today", fs=10.5); y = s(.6, 5, 0); c.txt((now + .2, y * 1.24), "AC", ha="left", c=RED, bold=True) if 0 else c.txt((now - .35, y * 1.18 + .3), "AC", c=RED, bold=True); c.txt((now + .55, y - .12), "PV", c="#555", bold=True); c.txt((now + .45, y * .72), "EV", c=BLUE, bold=True); c.save(S, "evm")
@fig
def process():
    c = Ckt(U=.42); c.axes(0, 10.6, 0, 6, yl="variety"); c.txt((10.7, 0), "volume", ha="left", fs=10.5)
    for i, (t, k) in enumerate((("Project", 1), ("Job shop", 2), ("Batch", 3), ("Mass", 0), ("Continuous", 4))): bx(c, 1.6 + i * 1.95, 4.95 - i * 1.05, 2.3, .9, t, k, 10.5)
    c.save(S, "process")
@fig
def eoq():
    c = Ckt(U=.42); c.axes(-.2, 8.4, -.2, 5.6, yl="   cost in a year"); c.txt((8.5, 0), "order size Q", ha="left", fs=10.5); q = np.linspace(.75, 7.8, 100); a, b = 3.6, .4; c.plot(q, a / q, c=ORANGE); c.plot(q, b * q, c=GREEN); y = a / q + b * q; e = y < 5.6; c.plot(q[e], y[e], c=BLUE, lw=2.4); Q = 3; c.dot((Q, a / Q + b * Q)); L(c, (Q, 0), (Q, a / Q + b * Q), c=GREY, ls=":", lw=1.3); c.txt((Q, -.4), "EOQ", fs=10.5, bold=True); [c.txt((7.9, v), t, ha="left", c=k, fs=10.5) for v, t, k in ((a / 7.8, "ordering", ORANGE), (b * 7.8 - .1, "holding", GREEN), (a / 7.8 + b * 7.8 + .15, "total", BLUE))]; c.save(S, "eoq")
@fig
def plc():
    c = Ckt(U=.42); c.axes(-.2, 10.4, -1.2, 4.6); c.txt((10.5, 0), "time", ha="left", fs=10.5); t = np.linspace(0, 10, 200); s = 4 / (1 + np.exp(-(t - 3) * 1.6)) * (1 - 1 / (1 + np.exp(-(t - 9.2) * 1.3))) ; c.plot(t, s, c=BLUE, lw=2.4); p = s * .45 - .7 * np.exp(-((t - 1.2) / 1.1) ** 2); c.plot(t, p, c=GREEN, lw=2.2); [L(c, (x, -1), (x, 4.3), c=GREY, ls=":", lw=1.1) for x in (2, 4.6, 8)]; [c.txt((x, 4.75), n_, fs=10.5) for x, n_ in ((.9, "Intro"), (3.3, "Growth"), (6.3, "Maturity"), (9.1, "Decline"))]; c.txt((6.2, 3.5), "sales", c=BLUE, fs=10.5); c.txt((6.2, 1.35), "profit", c=GREEN, fs=10.5); c.save(S, "plc")
@fig
def balance():
    c = Ckt(U=.45); c.box(0, 0, 4, 4.4, "", fc=F[0][0], ec=BLUE, r=0); c.txt((2, 3.6), "Assets", bold=True); c.txt((2, 2), "cash, inventory,\nmachines,\nbuildings", fs=10.5); c.box(4.3, 1.9, 4, 2.5, "", fc=F[1][0], ec=RED, r=0); c.txt((6.3, 3.6), "Liabilities", bold=True); c.txt((6.3, 2.65), "loans, bills", fs=10.5); c.box(4.3, 0, 4, 1.9, "", fc=F[3][0], ec=GREEN, r=0); c.txt((6.3, 1.35), "Equity", bold=True); c.txt((6.3, .6), "stock, kept profit", fs=10.5); c.save(S, "balance")
if __name__ == "__main__": main()

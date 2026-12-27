"""Lesson figures for ECEN 461. Run: python3 tools/courses/acom_figs.py → content/acom/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "acom"
def dish(c, x, y, d=1, r=.9):
    t = np.linspace(-1, 1, 20); c.line([(x - d * .35 * r * (1 - a * a), y + a * r) for a in t], lw=2.6); L(c, (x - d * .35 * r, y), (x + d * .35 * r, y), lw=1.4)
def tower(c, x, h, w=.35): L(c, (x - w, 0), (x, h), (x + w, 0), lw=1.6); [L(c, (x - w * (1 - k), h * k), (x + w * (1 - k), h * k), lw=1) for k in (.2, .4, .6, .8)]
@fig
def flow(): c = Ckt(U=.42); chain(c, [("Wishes", 4, "users, budget"), ("Requirements", 0, "rate, delay, uptime"), ("Medium", 2, "fiber, radio, satellite"), ("Budgets", 1, "power, noise, time"), ("Design", 0, "parts, drawings"), ("Permits", 4, "NTC, building"), ("Build", 2, "install, align"), ("Test", 3, "against the list")], dy=2.8); c.save(S, "flow")
@fig
def budget():
    c = Ckt(U=.42); c.axes(-.3, 15.2, -.4, 6.2, yl="dBm"); P_ = [(0, 4), (1.6, 4), (2.2, 3.8), (3.4, 3.8), (3.7, 5.6), (4.6, 5.6), (10.4, .5), (11.2, .5), (11.5, 2.3), (12.6, 2.3), (13.2, 2.1), (14.8, 2.1)]; c.line(P_, c=BLUE, lw=2.6)
    for x, y, t in ((.9, 4.45, "transmitter"), (2.9, 3.3, "cable"), (4.4, 6.0, "antenna gain"), (8.6, 3.5, "path loss"), (10.7, 2.7, "antenna\ngain"), (13.9, 2.5, "received")): c.txt((x, y), t, fs=10.5)
    L(c, (9.6, .95), (14.8, .95), c=RED, ls="--"); c.txt((14.9, .95), "sensitivity", ha="left", c=RED, fs=10.5); ar(c, (13.9, .95), (13.9, 2.1), GREEN, 1.6, True); c.txt((14.1, 1.5), "margin", ha="left", c=GREEN, fs=10.5, bold=True); c.save(S, "budget")
@fig
def fresnel():
    c = Ckt(U=.42); x = np.linspace(0, 14, 80); g = lambda u: .9 * (1 - ((u - 7) / 7) ** 2); c.poly([(a, g(a)) for a in x] + [(14, -.6), (0, -.6)], fc="#e8e0d0", ec="#a08050")
    e = 1.15 * np.sqrt(np.clip(1 - ((x - 7) / 7) ** 2, 0, 1)); c.poly([(a, 4 + b) for a, b in zip(x, e)] + [(a, 4 - b) for a, b in zip(x[::-1], e[::-1])], fc=F[0][0], ec=BLUE)
    for a in (0, 14): L(c, (a, 0), (a, 4), lw=2.4)
    L(c, (0, 4), (14, 4), lw=1.6); B(c, 8.8, .8, .9, 1.35, 1); c.txt((9.9, 1.6), "obstacle", ha="left", fs=10.5); ar(c, (7, 4), (7, 5.15), RED, 1.6, True); c.txt((7.2, 4.6), "r", ha="left", c=RED, bold=True); c.txt((3.2, 5.4), "first Fresnel zone", c=BLUE, fs=10.5); ar(c, (4.2, 0), (4.2, g(4.2)), "#a08050", 1.5, True); c.txt((4.4, .3), "earth bulge", ha="left", fs=10.5); ar(c, (0, -1.05), (9.25, -1.05), "#555", 1.4, True); ar(c, (9.25, -1.05), (14, -1.05), "#555", 1.4, True); c.txt((4.6, -1.5), "d1"); c.txt((11.6, -1.5), "d2"); c.save(S, "fresnel")
@fig
def qam():
    c = Ckt(U=.42)
    for i, (n, t) in enumerate(((2, "QPSK"), (4, "16-QAM"), (8, "64-QAM"))):
        x = i * 6; L(c, (x - 2.3, 0), (x + 2.3, 0), c=GREY, lw=1.1); L(c, (x, -2.3), (x, 2.3), c=GREY, lw=1.1); s = 3.6 / (n - 1)
        for a in range(n):
            for b in range(n): c.circ((x - 1.8 + a * s, -1.8 + b * s), .16 if n < 8 else .12, fc=F[i][1], ec=F[i][1], z=6)
        c.txt((x, -2.9), t, bold=True)
    c.save(S, "qam")
@fig
def cluster():
    c = Ckt(U=.42); q = math.sqrt(3); col = [F[i % 6] for i in (0, 1, 2, 3, 4, 5)] + [("#dff1f4", "#1f7a8c")]
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = 1.5 * i, q * (j + i / 2)
            if abs(y) > 3.7 or abs(x) > 4.6: continue
            k = (i * 1 + j * 5) % 7; h = [(x + .98 * math.cos(math.radians(60 * a)), y + .98 * math.sin(math.radians(60 * a))) for a in range(6)]; c.poly(h, fc=col[k][0], ec=col[k][1]); c.txt((x, y), "ABCDEFG"[k], bold=k == 0, c=col[k][1])
    a, b = None, None; pts = [(1.5 * i, q * (j + i / 2)) for i in range(-3, 4) for j in range(-3, 4) if (i + 5 * j) % 7 == 0 and abs(q * (j + i / 2)) <= 3.7 and abs(1.5 * i) <= 4.6]; o = (0, 0); p = [u for u in pts if u != o and u[0] > 0][0]; ar(c, o, p, INK, 2, True); c.txt(((o[0] + p[0]) / 2 + .15, (o[1] + p[1]) / 2 + .4), "D", bold=True, fs=13, bg="white"); c.save(S, "cluster")
@fig
def geo():
    c = Ckt(U=.42); t = np.linspace(0, 2 * math.pi, 80); c.poly([(2 * math.cos(a), 2 * math.sin(a)) for a in t], fc=F[0][0], ec=BLUE); P_ = (2 * math.cos(1), 2 * math.sin(1)); T_ = (10.5, 0); L(c, (0, 0), T_, c="#555", lw=1.5); L(c, (0, 0), P_, c="#555", lw=1.5); L(c, P_, T_, c=RED, lw=2); u = (-math.sin(1), math.cos(1)); L(c, (P_[0] - 2.6 * u[0], P_[1] - 2.6 * u[1]), (P_[0] + 1.6 * u[0], P_[1] + 1.6 * u[1]), c=GREEN, ls="--"); B(c, 10.2, -.35, .7, .7, 2); L(c, (10.55, .35), (10.55, 1.2), lw=4); L(c, (10.55, -.35), (10.55, -1.2), lw=4); c.dot(P_)
    c.txt((P_[0] + .35, P_[1] + .4), "station", ha="left", fs=10.5); c.txt((1.05, .4), "γ", bold=True, fs=13); c.txt((6.2, 1.35), "d", c=RED, bold=True, fs=13); c.txt((5.6, -.45), "r = 42 164 km", fs=10.5); c.txt((10.55, -1.7), "satellite", fs=10.5); c.txt((.15, 1.15), "R", bold=True); c.txt((2.7, .95), "E", c=GREEN, bold=True, fs=12, bg="white"); c.txt((3.15, -.0), "", fs=8); c.txt((-.1, -2.5), "earth", fs=10.5); c.save(S, "geo")
@fig
def satlink():
    c = Ckt(U=.42); B(c, 5, 4.6, 1.6, .9, 2); [B(c, x, 4.75, 1.5, .6, 0) for x in (3.4, 6.7)]; c.txt((5.8, 5.9), "satellite: receives, shifts the frequency, amplifies", fs=10.5); L(c, (-1, 0), (12.6, 0), c="#a08050", lw=2)
    for x, d, t in ((1, 1, "hub"), (10.6, -1, "VSAT")): dish(c, x, 1, d, .8); L(c, (x - d * .28, 1), (x - d * .28, 0), lw=2); c.txt((x, -.5), t, bold=True)
    ar(c, (1.6, 1.4), (4.9, 4.4), BLUE, 2.2); ar(c, (6.7, 4.4), (10, 1.4), ORANGE, 2.2); c.txt((2.6, 3.2), "uplink\n14 GHz", ha="right", c=BLUE, fs=10.5); c.txt((8.9, 3.2), "downlink\n12 GHz", ha="left", c=ORANGE, fs=10.5); c.save(S, "satlink")
@fig
def fbudget():
    c = Ckt(U=.42); c.axes(-.3, 14, -.4, 5.4, yl="dBm"); c.line([(0, 5), (.8, 5), (.8, 4.6), (4, 3.95), (4, 3.8), (7.5, 3.1), (7.5, 2.95), (11.5, 2.15), (11.5, 1.75), (13, 1.75)], c=BLUE, lw=2.6)
    for x, y, t in ((1.5, 4.85, "connector"), (4.2, 4.2, "splice"), (7.7, 3.4, "splice"), (11.7, 2.35, "connector")): c.txt((x, y), t, ha="left", fs=10.5)
    c.txt((5.2, 2.6), "fiber: 0.2 dB for each km", fs=10.5, c="#666"); L(c, (0, .6), (13.6, .6), c=RED, ls="--"); c.txt((.2, .25), "sensitivity", ha="left", c=RED, fs=10.5); ar(c, (12.4, .6), (12.4, 1.75), GREEN, 1.6, True); c.txt((12.6, 1.15), "margin", ha="left", c=GREEN, bold=True, fs=10.5); c.save(S, "fbudget")
@fig
def topo():
    c = Ckt(U=.42); P_ = [(1.7 * math.cos(math.radians(90 + 72 * i)), 1.7 * math.sin(math.radians(90 + 72 * i))) for i in range(5)]
    for x, t, E in ((0, "star", None), (5.6, "ring", [(i, (i + 1) % 5) for i in range(5)]), (11.2, "full mesh", [(i, j) for i in range(5) for j in range(i)])):
        c.at(x, 0)
        if E is None: [L(c, (0, 0), p, c=BLUE, lw=2) for p in P_]; c.circ((0, 0), .32, fc=F[2][0], ec=ORANGE, z=6)
        else: [L(c, P_[i], P_[j], c=BLUE, lw=2 if x < 8 else 1.4) for i, j in E]
        [c.circ(p, .26, fc="white", ec=INK, z=6) for p in P_]; c.txt((0, -2.4), t, bold=True)
    c.save(S, "topo")
@fig
def otdr():
    c = Ckt(U=.42); c.axes(-.3, 13.6, -.4, 5.2, yl="dB"); c.line([(0, 5), (.15, 4.6), (3.6, 3.95), (3.65, 3.7), (7, 3.05), (7.05, 4.1), (7.2, 2.7), (10.6, 2.05), (10.65, 3.6), (10.85, .5)], c=BLUE, lw=2.2); r = np.random.RandomState(3); x = np.linspace(10.85, 13.4, 40); c.plot(x, .4 + .25 * r.rand(40), c=BLUE, lw=1.3)
    for x, y, t in ((4.2, 4.75, "splice\nor bend"), (7.1, 4.6, "connector"), (10.7, 4.1, "end or break"), (12.4, 1.05, "noise")): c.txt((x, y), t, fs=10.5)
    c.txt((13.7, 0), "distance", ha="left", fs=10.5); c.save(S, "otdr")
@fig
def gantt():
    c = Ckt(U=.42); T_ = [("Survey", 0, 2, 1), ("Permits", 2, 5, 0), ("Design", 2, 3, 1), ("Order parts", 5, 4, 1), ("Build", 9, 2, 1), ("Test", 11, 1, 1)]
    for w in range(0, 13, 2): L(c, (w, .5), (w, -5.2), c="#ccc", lw=1); c.txt((w, .85), str(w), fs=10)
    for i, (t, a, d, k) in enumerate(T_): B(c, a, -.65 - i * .9, d, .6, 1 if k else 0); c.txt((-.3, -.35 - i * .9), t, ha="right", fs=10.5)
    c.txt((12.3, .85), "weeks", ha="left", fs=10.5); B(c, 1.2, -6.2, .7, .45, 1); c.txt((2.1, -6), "critical path", ha="left", fs=10.5); B(c, 6, -6.2, .7, .45, 0); c.txt((6.9, -6), "has slack", ha="left", fs=10.5); c.save(S, "gantt")
if __name__ == "__main__": main()

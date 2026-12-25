"""Problem diagrams for Feedback & Control Systems (see qfig.py)."""
from qfig import *
from sssp_draw import rcl
DRAW = {}
def d(f): DRAW[f.__name__] = f; return f
F = lambda x: "s" if x == 0 else f"(s + {n(x)})"
def tfb(num, *p): return f"{num}|" + "".join(F(x) for x in p)
fac1 = lambda x: f"s + {n(x)}"
@d
def clp(v): return loop([f"{v.K}|{fac1(v.a)}"])
@d
def rlc(v): q = Q("Series RLC circuit"); q.src((0, 80), (0, 0), "v"); q.ln((0, 0), (10, 0)); q.res((10, 0), (90, 0), f"{v.R} Ω"); q.ind((90, 0), (180, 0), f"{n(v.Lh)} H"); q.cap((180, 0), (180, 80), f"{n(v.Cc)} F"); q.ln((180, 80), (0, 80)); q.tx(164 if v.k == 0 else 50, 45 if v.k == 0 else 28, "v_C" if v.k == 0 else "v_R", "e" if v.k == 0 else "m", BLUE); return q
@d
def rlcss(v): q = Q("Series RLC circuit"); q.src((0, 80), (0, 0), "v"); q.ln((0, 0), (10, 0)); q.res((10, 0), (90, 0), f"{v.R} Ω"); q.ind((90, 0), (180, 0), f"{n(v.Lh)} H"); q.cap((180, 0), (180, 80), f"{n(v.Cc)} F"); q.ln((180, 80), (0, 80)); q.ar((80, 62), (116, 62), c=RED); q.tx(74, 66, "i", "e", RED); q.tx(162, 45, "v_C", "e", BLUE); return q
def wall(q, x, h=84): q.ln((x, -4), (x, h), w=2.4); [q.ln((x, y), (x - 8, y + 8), w=1) for y in range(0, h - 4, 12)]
def spring(q, a, b, y, t, side="t"): L = b - a; m = a + L / 2 - 21; q.ln((a, y), (m, y), *[(m + 3 + 6 * i, y + (7 if i % 2 else -7)) for i in range(7)], (m + 42, y), (b, y)); q.tx((a + b) / 2, y - 13 if side == "t" else y + 24, t, z=12)
def damper(q, a, b, y, t): m = (a + b) / 2; q.ln((a, y), (m - 2, y)); q.ln((m - 2, y - 6), (m - 2, y + 6), w=2.4); q.ln((m - 9, y - 9), (m + 9, y - 9), (m + 9, y + 9), (m - 9, y + 9)); q.ln((m + 9, y), (b, y)); q.tx(m, y + 25, t, z=12)
@d
def msd(v): q = Q("Mass, spring and damper"); wall(q, 0); spring(q, 0, 100, 18, f"{v.K} N/m"); damper(q, 0, 100, 54, f"{v.D} N·s/m"); q.rc(100, 0, 66, 74, LB, BLUE, r=3); q.tx(133, 42, f"{v.M} kg"); q.ar((166, 36), (212, 36), c=RED, w=2.2); q.tx(218, 40, f"{v.F} N" if v.k else "f(t)", "s", RED); q.ln((0, 84), (212, 84), c=GREY); return q
@d
def twom(v): q = Q("Two masses with springs and dampers"); wall(q, 0); spring(q, 0, 84, 18, f"K_1 = {v.K1}"); damper(q, 0, 84, 54, f"f_1 = {v.f1}"); q.rc(84, 0, 60, 74, LB, BLUE, r=3); q.tx(114, 42, f"M_1 = {v.M1}", z=12); spring(q, 144, 228, 18, f"K_2 = {v.K2}"); damper(q, 144, 228, 54, f"f_2 = {v.f2}"); q.rc(228, 0, 44, 74, LB, BLUE, r=3); q.tx(250, 42, "M_2"); q.ar((114, -10), (150, -10), c=RED, w=1.6); q.tx(108, -6, "x_1", "e", RED); q.ln((0, 84), (285, 84), c=GREY); return q
def gears(n1, n2, l1, l2):
    q = Q("Gear pair"); r = 22; R = min(max(22 * n2 / n1, 48), 70)
    for x, k, f, c in ((0, r, LB, BLUE), (r + R, R, LR, RED)): q.ci(x, 0, k, f, c, 2); q.ci(x, 0, k + 4, "none", c, 3.4, "4 4.4"); q.ci(x, 0, 4, "#fff", c)
    q.tx(12, -36, f"{n1} teeth", "e"); q.tx(r + R, -R - 14, f"{n2} teeth"); q.tx(-32, 5, l1, "e", BLUE); q.tx(r + 2 * R + 12, 5, l2, "s", RED); return q
@d
def gref(v): return gears(v.n1, v.n2, f"J_1 = {n(v.J1)}", f"J_2 = {n(v.J2)}")
@d
def gspd(v): return gears(v.n1, v.n2, f"{v.w} rad/s, {n(v.T)} N·m", "ω = ?" if v.k else "T = ?")
@d
def rcp(v): return rcl("v_i", f"{n(v.R)} kΩ", f"{n(v.Cc)} μF")
@d
def jds(v): return shaft(f"J = {v.J}", f"D = {n(v.D)}", f"K = {n(v.K)}")
def shaft(J, D, K):
    q = Q("Rotating inertia with a spring and damper"); q.ln((0, -34), (0, 34), w=2.4); [q.ln((0, y), (-8, y + 8), w=1) for y in range(-32, 30, 12)]; spring(q, 0, 90, 0, K); q.rc(90, -34, 40, 68, LB, BLUE, r=6); q.tx(110, 52, J); q.ln((130, 0), (176, 0), w=3); q.rc(176, -14, 34, 28, LY, ORANGE, r=3); q.tx(193, 32, D); q.ln((210, 0), (228, 0), w=3); q.ln((228, -20), (228, 20), w=2.4); [q.ln((228, y), (236, y + 8), w=1) for y in range(-18, 14, 12)]; q.ln(*[(110 + 46 * math.sin(a / 10), -20 - 34 * math.cos(a / 10)) for a in range(-7, 8)], c=RED); q.head((130, -50), (142, -44), RED, 9); q.tx(154, -48, "T, θ", "s", RED); return q
@d
def motz(v): return shaft(f"J = {v.J}", "D = ?" if v.k else "D", "K" if v.k else "K = ?")
def motor(Ra, note): q = Q("Armature circuit of a dc motor"); q.term(0, 0); q.res((3, 0), (110, 0), Ra); q.ln((110, 0), (150, 0), (150, 22)); q.ci(150, 42, 20, LB, BLUE); q.tx(150, 47, "M", b=True); q.ln((150, 62), (150, 84), (3, 84)); q.term(0, 84); q.tx(-8, 46, "e_a", "e"); q.ar((30, 14), (62, 14), c=RED); q.tx(68, 18, "i_a", "s", RED); q.ln((170, 42), (204, 42), w=4); q.rc(204, 20, 24, 44, LY, ORANGE, r=3); q.tx(236, 46, note, "s", z=12); return q
@d
def mbk(v): return motor(f"{n(v.ra)} Ω", f"J = {n(v.J)}, D = {n(v.D)}")
@d
def mot(v): return motor("R_a", f"J = {v.J}, D = {v.D}")
@d
def opa(v):
    q = Q("Op-amp circuit"); X = 120; Y = 0; inv = v.k != 2; q.ln((X, -34), (X, 34), (X + 62, 0), close=True, fill="#fff"); q.tx(X + 11, -11, "−", b=True); q.tx(X + 11, 22, "+", b=True); q.ln((X + 62, 0), (X + 104, 0)); q.term(X + 107, 0); q.tx(X + 114, 4, "V_o", "s"); q.dot(X + 80, 0)
    fb = -70; q.ln((X - 22, -16), (X, -16)); q.dot(X - 22, -16); q.ln((X - 22, -16), (X - 22, fb)); q.ln((X + 80, 0), (X + 80, fb)); R1 = f"{v.R1} kΩ"
    if v.k == 0: q.res((X - 22, fb), (X + 32, fb), f"{v.R2} kΩ"); q.cap((X + 32, fb), (X + 80, fb), f"{v.Cc} μF", "t")
    elif v.k == 1: q.cap((X - 22, fb), (X + 80, fb), f"{v.Cc} μF", "t")
    else: q.res((X - 22, fb), (X + 80, fb), f"{v.R2} kΩ")
    def gnd(x, y): [q.ln((x - w, y + k), (x + w, y + k), w=1.8) for w, k in ((9, 0), (5.5, 4), (2, 8))]
    q.res((3, -16), (X - 22, -16), R1)
    if inv: q.term(0, -16); q.tx(-7, -12, "V_i", "e"); q.ln((X, 16), (X - 16, 16), (X - 16, 32)); gnd(X - 16, 32)
    else: q.ln((3, -16), (0, -16), (0, 4)); gnd(0, 4); q.ln((X, 16), (62, 16)); q.term(59, 16); q.tx(52, 20, "V_i", "e")
    return q
h_ = lambda h: None if h == 1 else n(h)
@d
def fb1(v): return loop([f"{v.K}|{fac1(v.a)}"], h_(v.h))
@d
def fb2(v): return loop([tfb(v.K, 0, v.a)]) if v.t else None
@d
def inner(v): return loop([f"{v.K}", f"1|{fac1(v.a)}", "1|s"], inner=(1, n(v.h)))
@d
def kz(v): return loop([tfb("K", 0, v.a)])
DRAW["kos"] = kz
@d
def dist(v): return loop([f"G_1 = {v.g1}", f"{v.k}|{fac1(v.a)}"], dist=1)
@d
def distq(v): return loop([f"G_1 = {v.g1}", tfb(v.g2, 0, v.a) if v.integ else f"{v.g2}|{fac1(v.a)}"], dist=1)
@d
def actE(v): return loop([f"G = {v.g}"], n(v.h) if v.h != 1 else "1", R=f"{v.R} V")
@d
def ideal(v): return loop([f"G = {n(v.G)}"], n(v.h))
@d
def par(v):
    q = Q("Parallel blocks"); q.tx(-14, 4, "R", "e"); q.ln((-10, 0), (20, 0)); q.dot(20, 0); X = max(q.bk(46, -30, f"{v.A}|{fac1(v.a)}"), q.bk(46, 30, f"{n(v.B)}|{fac1(v.b)}")); q.ar((20, 0), (20, -30), (46, -30)); q.ar((20, 0), (20, 30), (46, 30)); q.sj(X + 40, 0, w=None, s="+", nn="+"); q.ar((X, -30), (X + 40, -30), (X + 40, -10)); q.ar((X, 30), (X + 40, 30), (X + 40, 10)); q.ar((X + 50, 0), (X + 84, 0)); q.tx(X + 90, 4, "C", "s"); return q
@d
def multi(v):
    q = Q("Overlapping feedback loops"); q.tx(-14, 4, "R", "e"); q.ar((-10, 0), (14, 0)); q.sj(24, 0, s="−"); q.ar((34, 0), (50, 0)); x = q.bk(50, 0, str(v.g[0])); q.ar((x, 0), (x + 24, 0)); J = x + 34; q.sj(J, 0, nn="−"); q.ar((J + 10, 0), (J + 28, 0)); x = q.bk(J + 28, 0, str(v.g[1])); P = x + 16; q.dot(P, 0); q.ar((x, 0), (P + 16, 0)); x = q.bk(P + 16, 0, str(v.g[2])); E = x + 18; q.dot(E, 0); q.ar((x, 0), (E + 30, 0)); q.tx(E + 36, 4, "C", "s")
    m = (24 + P) / 2; q.ar((P, 0), (P, 50), (m + 24, 50)); q.bk(m - 24, 50, f"H_1 {n(v.h1)}", True); q.ar((m - 24, 50), (24, 50), (24, 10)); m = (J + E) / 2; q.ar((E, 0), (E, -54), (m + 26, -54)); q.bk(m - 26, -54, f"H_2 {n(v.h2)}", True); q.ar((m - 26, -54), (J, -54), (J, -10)); return q
def nodes(q, P): [(q.dot(x, 0, BLUE, 4.5), t and q.tx(x + dx, dy, t)) for x, t, dx, dy in P]
def arc(q, a, b, h, t, c=RED, up=False):
    P = [(a + (b - a) * i / 24, 4 * h * (i / 24) * (1 - i / 24)) for i in range(25)]; q.ln(*P, c=c, w=1.7); q.head(P[11], P[14], c, 10); q.tx((a + b) / 2, h - 9 if up else h + (17 if h > 0 else -8), t, c=c)
def seg_(q, a, b, t): q.ln((a, 0), (b, 0), c=INK, w=1.7); q.head((a, 0), ((a + b) / 2 + 5, 0), INK, 10); q.tx((a + b) / 2, -9, t)
@d
def fourg(v): q = Q("Signal-flow graph"); X = [0, 66, 132, 198, 264]; [seg_(q, X[i], X[i + 1], str(v.g[i])) for i in range(4)]; arc(q, 132, 66, 34, f"−{n(v.h1)}"); arc(q, 264, 198, 34, f"−{n(v.h2)}"); nodes(q, [(0, "R", -14, 5), (66, "", 0, 0), (132, "", 0, 0), (198, "", 0, 0), (264, "C", 14, 5)]); return q
@d
def sgraph(v):
    q = Q("Signal-flow graph"); X = [0, 60, 130, 200, 262]; [seg_(q, X[i], X[i + 1], t) for i, t in enumerate(("1", "1/s", "1/s", str(v.K)))]; arc(q, 130, 60, 32, f"−{v.a}", up=True); arc(q, 200, 60, 66, f"−{v.b}"); v.d0 and arc(q, 130, 262, -44, str(v.d0), BLUE); nodes(q, [(0, "R", -14, 5), (60, "", 0, 0), (130, "x_2", 13, 17), (200, "x_1", 13, 17), (262, "C", 14, 5)]); return q
@d
def nont(v): q = Q("Signal-flow graph with two loops that do not touch"); X = [0, 60, 130, 200, 270, 330]; [seg_(q, X[i], X[i + 1], "") for i in range(5)]; arc(q, 130, 60, 36, f"−{v.a}"); arc(q, 270, 200, 36, f"−{v.b}"); nodes(q, [(0, "R", -14, 5), *[(x, "", 0, 0) for x in X[1:5]], (330, "C", 14, 5)]); q.tx(165, -14, f"path gain {v.P_}"); return q
@d
def onep(v): q = Q("Signal-flow graph with two touching loops"); X = [0, 60, 145, 230, 290]; [seg_(q, X[i], X[i + 1], "") for i in range(4)]; arc(q, 145, 60, 36, f"−{n(v.a)}"); arc(q, 230, 145, 36, f"−{n(v.b)}"); nodes(q, [(0, "R", -14, 5), *[(x, "", 0, 0) for x in X[1:4]], (290, "C", 14, 5)]); q.tx(145, -14, f"path gain {v.P_}"); return q
@d
def twop(v): q = Q("Signal-flow graph with two forward paths"); X = [0, 80, 170, 250]; [seg_(q, X[i], X[i + 1], "") for i in range(3)]; arc(q, 170, 80, 36, f"−{v.a}"); arc(q, 0, 250, -54, f"path 2: {v.P2}", BLUE); nodes(q, [(0, "R", -14, 5), (80, "", 0, 0), (170, "", 0, 0), (250, "C", 14, 5)]); q.tx(125, -12, f"path 1: {v.P1}", z=12); return q
@d
def poleq(v): return pz([complex(-v.s, v.w), complex(-v.s, -v.w)])
@d
def pkv(v):
    q = Q("Step response with overshoot"); z = v.z; dd = math.sqrt(1 - z * z); f = lambda t: 1 - math.exp(-z * t) * (math.cos(dd * t) + z / dd * math.sin(dd * t)); s = 50; q.ar((-6, 0), (222, 0), c="#555", w=1.1); q.ar((0, 6), (0, -s * 1.75), c="#555", w=1.1); q.ln((0, -s), (210, -s), c=GREY, w=1.1, d="5 4"); q.cv(f, 0, 15, lambda t: 14 * t, lambda y: -s * y, k=140); tp = math.pi / dd; q.dot(14 * tp, -s * f(tp), RED); q.tx(-7, -s + 5, n(v.A), "e"); q.tx(14 * tp + 8, -s * f(tp) - 6, "peak = ?" if v.k else f"peak {n(v.pk)}", "s", RED); q.tx(228, 4, "t", "s"); return q
@d
def ident(v): q = Q("First-order step response"); s = 64; q.ar((-6, 0), (220, 0), c="#555", w=1.1); q.ar((0, 6), (0, -84), c="#555", w=1.1); q.ln((0, -s), (205, -s), c=GREY, w=1.1, d="5 4"); q.cv(lambda t: 1 - math.exp(-t), 0, 5, lambda t: 40 * t, lambda y: -s * y); q.ln((0, -s * .632), (40, -s * .632), (40, 0), c=RED, w=1.2, d="4 3"); q.dot(40, -s * .632, RED); q.tx(-7, -s + 5, n(v.f), "e"); q.tx(-7, -s * .632 + 5, "63.2%", "e", RED, 12); q.tx(40, 17, f"{n(v.t)} s", c=RED); q.tx(226, 4, "t", "s"); return q
@d
def kr(v): return loop([tfb("K", 0, v.a, v.b)])
@d
def kpe(v): return loop([f"{v.K}(s + {v.z})|" + F(v.a) + F(v.b)])
@d
def kve(v): return loop([f"{v.K}(s + {v.z})|s" + F(v.a) + F(v.b)])
@d
def kae(v): return loop([f"{v.K}(s + {v.z})|s²" + F(v.a)])
@d
def desK(v): return loop([f"K(s + {v.z})|" + ("s" if v.w else "") + F(v.a) + F(v.b)])
@d
def nonu(v): return loop([f"{v.g}|{fac1(v.a)}"], n(v.h))
@d
def asy(v): return pz(v.p, v.z)
@d
def brk(v): return pz(v.p)
@d
def cros(v): return pz([0, -v.a, -v.b])
@d
def kpt(v): return pz([0, -v.a], pt=(v.s, f"−{n(v.a/2)} + j{v.w}"))
@d
def kax(v): return pz([0, -v.a, -v.b], [-v.z] if v.hz else [], pt=(-v.x, f"s = −{n(v.x)}"))
@d
def dep(v): return pz([v.P0, v.P0.conjugate(), -v.q], [-v.z])
@d
def pdc(v): return pz([0, -v.a], pt=(v.P0, f"−{v.s} + j{v.w}"))
@d
def gm3(v): return loop([f"{v.K}|" + F(v.a) + F(v.b) + F(v.d)])
@d
def pm1(v): return loop([f"{n(v.Ks)}|s" + F(v.a)])
@d
def zn(v): return loop(["PID", "1|s" + F(v.a) + F(v.b)])
@d
def pidk(v): return loop([f"{v.K}(s + {v.a})(s + {v.b})|s", "Plant"])

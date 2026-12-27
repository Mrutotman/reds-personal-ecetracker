"""Problem diagrams for Engineering Management (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
@d("cpm")
def _(v):
    q = Q("Project network"); P = {1: (0, 50), 2: (62, 50), 3: (124, 12), 4: (124, 88), 5: (186, 50), 6: (248, 50)}
    for a, b, t in ((1, 2, f"A {v.A}"), (2, 3, f"B {v.B}"), (2, 4, f"C {v.C}"), (3, 5, f"D {v.D}"), (4, 5, f"E {v.E}"), (5, 6, f"F {v.F_}")):
        (x, y), (u, w) = P[a], P[b]; L = math.hypot(u - x, w - y); e = 11 / L; q.ar((x + (u - x) * e, y + (w - y) * e), (u - (u - x) * e, w - (w - y) * e), w=1.6); mx, my = (x + u) / 2, (y + w) / 2; q.tx(mx + (0 if y == w else -14 if (w - y) * (u - x) * (1 if my > 50 else -1) > 0 else 14), my + (-7 if my <= 50 else 18), t, z=12, c=BLUE)
    [q.ci(*p, 10, "white", "#333") for p in P.values()]; [q.tx(p[0], p[1] + 4, str(i), z=11) for i, p in P.items()]; return q
@d("linb")
def _(v):
    if v.k == 2: return None
    q = Q("Assembly line")
    if v.k == 0: q.rc(0, 0, 230, 26, LB, BLUE); q.tx(115, 18, f"all tasks: {v.s} s", z=13); q.rc(0, 40, 230 * v.T / v.s, 26, LY, ORANGE); q.tx(115 * v.T / v.s, 58, f"{v.T} s", z=12); q.tx(230 * v.T / v.s + 8, 58, "one station", "s", z=12); return q
    w = 40
    for i in range(v.n_): q.rc(i * (w + 12), 10, w, 30, LB, BLUE); q.tx(i * (w + 12) + w / 2, 30, f"S{i + 1}", z=12); i < v.n_ - 1 and q.ar((i * (w + 12) + w, 25), (i * (w + 12) + w + 12, 25))
    q.tx((v.n_ * 52 - 12) / 2, 60, f"cycle time {v.T} s", z=12); return q
@d("btl")
def _(v):
    q = Q("Four stations")
    for i, t in enumerate(v.t): q.rc(i * 58, 10, 44, 30, LB, BLUE); q.tx(i * 58 + 22, 30, f"{t} s", z=12); i < 3 and q.ar((i * 58 + 44, 25), (i * 58 + 58, 25))
    return q
@d("eoq")
def _(v): q = Q("Inventory level with time"); q.ar((0, 90), (220, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); q.ln((0, 20), (60, 90), (60, 20), (120, 90), (120, 20), (180, 90), c=BLUE, w=2); q.tx(-6, 24, "Q", "e", z=13); q.tx(220, 106, "time", "e", z=12, c="#555"); q.ln((0, 55), (200, 55), c=GREEN, d="4 3"); q.tx(204, 59, "Q/2", "s", GREEN, 12); return q
@d("rop")
def _(v): q = Q("Reorder point"); q.ar((0, 90), (220, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); q.ln((0, 6), (130, 74), (130, 6), (200, 42), c=BLUE, w=2); q.ln((0, 74), (200, 74), c=RED, d="4 3"); q.tx(206, 78, f"safety {v.s}", "s", RED, 12); q.dot(76, 45.8); q.tx(84, 42, "order", "s", z=12); q.ln((76, 46), (76, 96), c=GREY, d="3 3"); q.ln((130, 74), (130, 96), c=GREY, d="3 3"); q.tx(103, 108, f"{v.L_} days", z=12); return q
@d("chan")
def _(v):
    if not v.k or v.n_ > 9: return None
    q = Q("People and channels"); P = [(60 + 48 * math.sin(2 * math.pi * i / v.n_), 54 - 48 * math.cos(2 * math.pi * i / v.n_)) for i in range(v.n_)]; [q.ln(P[i], P[j], c=GREY, w=1) for i in range(v.n_) for j in range(i)]; [q.ci(*p, 6, LB, BLUE) for p in P]; return q
@d("pch", "xbar")
def _(v): q = Q("Control chart"); [(q.ln((0, y), (180, y), c=k, d=s), q.tx(186, y + 4, t, "s", k, 12)) for y, t, k, s in ((10, "upper limit", RED, "4 3"), (45, "mean", GREEN, None), (80, "lower limit", RED, "4 3"))]; P = [(10 + 17 * i, y) for i, y in enumerate((40, 52, 34, 48, 60, 44, 30, 50, 41, 55))]; q.ln(*P, c=BLUE, w=1.6); [q.dot(*p, BLUE) for p in P]; return q
@d("cpk")
def _(v): q = Q("Process and specification"); f = lambda x: 74 - 62 * math.exp(-((x - 100 - s) / 24) ** 2 / 2); s = 0 if v.k else (v.mu - v.M) / v.w * 80; q.cv(f, 0, 200, lambda x: x, lambda y: y, BLUE, 2); q.ln((-6, 74), (206, 74)); [(q.ln((x, 74), (x, 4), c=RED, d="4 3"), q.tx(x, 90, f"{t:g}", z=12, c=RED)) for x, t in ((20, v.L_), (180, v.U))]; q.tx(100 + s, 90, f"{v.M if v.k else v.mu:g}", z=12) ; return q
@d("prt")
def _(v): q = Q("Three time estimates"); X = lambda x: (x - v.a) / (v.b - v.a) * 180; q.ln((-8, 46), (190, 46), w=1.6); q.ln((0, 46), (X(v.m), 6), (180, 46), c=BLUE, w=2); q.tx(0, 64, f"a = {v.a}", z=12); q.tx(180, 64, f"b = {v.b}", z=12); q.tx(X(v.m), -2, f"m = {v.m}", z=12); return q
@d("grai")
def _(v): q = Q("Manager and subordinates"); q.rc(v.n_ * 14 - 38, 0, 62, 24, LY, ORANGE); q.tx(v.n_ * 14 - 7, 17, "Manager", z=12); [(q.ln((v.n_ * 14 - 7, 24), (28 * i + 7, 56), c="#555"), q.ci(28 * i + 7, 64, 8, LB, BLUE)) for i in range(v.n_)]; return q
@d("evm")
def _(v): q = Q("Values today, in thousand pesos"); m = max(v.PV, v.EV, v.AC); [(q.tx(-6, 14 + 26 * i, t, "e", z=12), q.rc(0, 26 * i, 150 * x / m, 19, f, k), q.tx(150 * x / m + 6, 14 + 26 * i, str(x), "s", z=12)) for i, (t, x, f, k) in enumerate((("PV", v.PV, LG, GREY), ("EV", v.EV, LB, BLUE), ("AC", v.AC, LR, RED)))]; return q

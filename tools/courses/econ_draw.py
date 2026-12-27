"""Problem diagrams for Engineering Economics (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
cm = lambda x: f"₱{int(round(x)):,}"
def cf(q, first, up, lab, n, start=1, extra=None, sgn=1, last=None):
    """Cash-flow diagram: first = label of year 0 (down) or None; series of equal arrows from period `start` to n."""
    W = 230; m = n if n <= 8 else 8; w = W / m; T = [round(1 + (n - 1) * i / (m - 1)) for i in range(m)] if n > 8 else list(range(1, n + 1)); q.ln((0, 50), (W + 12, 50), w=1.6); q.tx(0, 45 if start == 0 or sgn > 0 and first else 64, "0", z=11, c="#555") if not first else q.tx(-6, 46, "0", "e", z=11, c="#555")
    if n > 8:
        S = [0, 1, 2, 3]; E = [n - 2, n - 1, n]; P = {**{t: t * 32 for t in S}, **{t: W - (n - t) * 32 for t in E}}; q.tx(W / 2 + 3, 40 if sgn > 0 else 68, "…", z=16)
    else: P = {t: t * w for t in range(n + 1)}
    for t, x in P.items():
        if t: q.tx(x - (8 if last and t == n else 0), 64 if sgn > 0 else 45, str(t), z=11, c="#555")
        if t >= start: q.ar((x, 50), (x, 50 - sgn * 32), c=GREEN if sgn > 0 else RED, w=2)
    q.tx(W / 2 + 10, 10 if sgn > 0 else 98, lab, z=12, c=GREEN if sgn > 0 else RED)
    if first: q.ar((0, 50), (0, 104), c=RED, w=2.4); q.tx(8, 104, first, "s", RED, 12)
    if last: q.ar((P[n], 50), (P[n], -6), c=BLUE, w=2.2); q.tx(P[n] + 6, 0, last, "s", BLUE, 12)
    return q
@d("ann")
def _(v): return cf(Q("Uniform series"), None if v.k else "P = ?", 1, f"{cm(v.A)} a year", v.n_) if not v.k else cf(Q("Uniform series"), None, 1, f"{cm(v.A)} a year", v.n_, sgn=-1, last="F = ?")
@d("due")
def _(v): return cf(Q("Payments"), None, 1, f"{cm(v.A)} at the start of each year", v.n_ - 1, start=0, sgn=-1) if v.k else cf(Q("Deferred annuity"), "P = ?", 1, f"{cm(v.A)} a year", v.m + v.n_, start=v.m + 1) if v.m + v.n_ <= 8 else None
@d("npw")
def _(v): return cf(Q("Cash flow of the machine"), cm(v.P), 1, f"{cm(v.A)} a year", v.n_, last=f"+{cm(v.S)}" if v.S else None)
@d("irq", "pbk")
def _(v): return cf(Q("Cash flow of the investment"), cm(v.P), 1, f"{cm(v.A)} a year", v.n_)
@d("cmp_")
def _(v): q = Q("One payment"); q.ln((0, 40), (200, 40), w=1.6); q.ar((0, 40), (0, 86), c=RED, w=2.4); q.ar((200, 40), (200, -6), c=GREEN, w=2.4); q.tx(8, 84, cm(v.P) if v.k else "P = ?", "s", RED); q.tx(192, 4, "F = ?" if v.k else cm(v.P), "e", GREEN); q.tx(100, 56, f"{v.n_} years, {v.i}%", z=12, c="#555"); return q
@d("grd")
def _(v):
    if not v.k: return None
    q = Q("Gradient of the costs"); m = min(v.n_, 6); q.ln((0, 20), (36 * m + 12, 20), w=1.6); [(q.ar((36 * t, 20), (36 * t, 50 + 9 * t), c=RED, w=2), q.tx(36 * t, 14, str(t), z=11, c="#555")) for t in range(1, m + 1)]; q.tx(30, 66, cm(v.A), "e", RED, 12); q.tx(36 * m + 8, 66 + 9 * m - 40, f"+{cm(v.G)} each year", "s", RED, 12); return q
@d("two")
def _(v): q = Q("Cost of two processes"); q.ar((0, 110), (200, 110), c="#555", w=1.1); q.ar((0, 110), (0, 0), c="#555", w=1.1); a, b = 110 - v.a / v.b * 50, 60; X = 110; q.ln((0, a), (180, a - (a - b) * 1.64 - 30), c=BLUE, w=2.2); s = (a - (a - (a - b) * 1.64 - 30)) / 180; q.ln((0, b), (180, b - 14), c=RED, w=2.2); q.tx(186, a - (a - b) * 1.64 - 26, "A", "s", BLUE, b=True); q.tx(186, b - 10, "B", "s", RED, b=True); q.tx(200, 126, "units", "e", z=12, c="#555"); return q
@d("beq")
def _(v): q = Q("Break-even chart"); q.ar((0, 110), (190, 110), c="#555", w=1.1); q.ar((0, 110), (0, 0), c="#555", w=1.1); q.ln((0, 80), (170, 80 - 170 * .3), c=BLUE, w=2.2); q.ln((0, 110), (170, 110 - 170 * .6), c=GREEN, w=2.2); q.dot(100, 50); q.ln((100, 50), (100, 110), c=GREY, d="3 3"); q.tx(176, 33, "total cost", "s", BLUE, 12); q.tx(176, 12, "revenue", "s", GREEN, 12); q.tx(-5, 84, cm(v.F_), "e", z=12); q.tx(190, 126, "units", "e", z=12, c="#555"); return q
@d("tre")
def _(v): q = Q("Decision tree"); q.rc(0, 44, 18, 18, LB, BLUE); q.ln((18, 50), (80, 26)); q.ci(90, 24, 10, LY, ORANGE); q.ln((100, 20), (180, 4)); q.ln((100, 28), (180, 44)); q.ln((18, 58), (180, 86)); q.tx(40, 26, "buy", "e", z=12); q.tx(70, 88, "do not buy", z=12); q.tx(140, 4, n(v.p), z=12, c=BLUE); q.tx(140, 52, n(round(1 - v.p, 2)), z=12, c=BLUE); q.tx(186, 8, f"₱{v.a},000", "s"); q.tx(186, 48, f"₱{v.b},000", "s"); q.tx(186, 90, f"₱{v.s},000", "s"); q.tx(58, 12, f"−₱{v.c_},000", "e", RED, 12) if 0 else q.tx(84, 6, f"cost ₱{v.c_},000", "e", RED, 12); return q
@d("sl", "syd", "ddb")
def _(v): q = Q("First cost and salvage value"); q.ar((0, 90), (210, 90), c="#555", w=1.1); q.ar((0, 90), (0, -8), c="#555", w=1.1); q.dot(0, 8, BLUE); q.tx(8, 6, cm(v.F_), "s", BLUE, 12); y = 90 - 82 * v.S / v.F_; q.dot(180, y, RED); q.tx(188, y + 4, cm(v.S), "s", RED, 12); q.ln((0, 8), (180, y), c=GREY, d="4 3"); q.tx(180, 106, f"{v.L} years", z=12); q.tx(-6, -4, "book value", "e", z=11, c="#555") if 0 else None; return q
@d("bta")
def _(v): q = Q("Three estimates"); X = lambda x: (x - v.O) / (v.P - v.O) * 180; q.ln((-8, 40), (190, 40), w=1.6); q.ln((0, 40), (X(v.M), 0), (180, 40), c=BLUE, w=2); [(q.ln((X(x), 36), (X(x), 44)), q.tx(X(x), 58 if t != "M" else -7, f"{t} = {x}", a, z=12)) for x, t, a in ((v.O, "O", "m"), (v.M, "M", "m"), (v.P, "P", "m"))]; return q
@d("zq")
def _(v): q = Q("Normal curve"); f = lambda x: 70 - 62 * math.exp(-((x - 100) / 38) ** 2 / 2); x0 = 100 - 38 * v.m / v.s; q.ln((x0, 70), *[(-10 + (x0 + 10) * i / 20, f(-10 + (x0 + 10) * i / 20)) for i in range(20, -1, -1)], (-10, 70), close=True, fill=LR, c=RED, w=1); q.cv(f, -10, 210, lambda x: x, lambda y: y, BLUE, 2); q.ln((-14, 70), (214, 70)); q.tx(x0, 86, "0", z=12); q.tx(100, 86, f"₱{v.m},000", z=12); q.tx(x0 - 26, 50, "loss", "e", RED, 12); return q

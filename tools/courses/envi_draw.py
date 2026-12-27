"""Problem diagrams for Environmental Science (see qfig.py)."""
from qfig import *
DRAW = {}
def bx(q, x, y, w, h, t, f=LB, c=BLUE): q.rc(x - w / 2, y - h / 2, w, h, f, c); q.tx(x, y + 4.5, t, z=13)
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
@d("mix")
def _(v): q = Q("River with a discharge"); q.ln((0, 30), (230, 30), c=BLUE, w=1.6); q.ln((0, 62), (92, 62), c=BLUE, w=1.6); q.ln((116, 62), (230, 62), c=BLUE, w=1.6); q.ar((10, 46), (60, 46), c=BLUE, w=2); q.ar((170, 46), (220, 46), c=BLUE, w=2); q.tx(0, 18, f"{v.Q} m³/s, {v.C} mg/L", "s", BLUE, 12); q.ln((92, 62), (92, 96), c=RED); q.ln((116, 62), (116, 96), c=RED); q.ar((104, 98), (104, 60), c=RED, w=2); q.tx(124, 92, f"{v.q} m³/s, {v.w} mg/L", "s", RED, 12); q.tx(200, 18, "C = ?", "m", z=13); return q
@d("eff")
def _(v): q = Q("Two treatment steps"); bx(q, 90, 30, 70, 40, "Primary"); bx(q, 200, 30, 80, 40, "Secondary", LY, ORANGE); q.ar((10, 30), (55, 30)); q.ar((125, 30), (160, 30)); q.ar((240, 30), (285, 30)); q.tx(90, 66, f"−{v.a}%", z=12, c=RED); q.tx(200, 66, f"−{v.b}% of the rest", z=12, c=RED); return q
@d("darcy")
def _(v): q = Q("Flow in an aquifer"); q.rc(0, 40, 210, 44, LB, BLUE); q.ln((20, 40), (20, 2), c="#555"); q.ln((190, 40), (190, 18), c="#555"); q.ln((14, 6), (196, 24), c=BLUE, d="5 4"); q.ar((60, 62), (150, 62), c=BLUE, w=2); q.tx(105, 56, "Q", z=13, c=BLUE); q.tx(204, 16, f"Δh = {v.h} m", "s", z=12); q.tx(105, 102, f"L = {v.L} m", z=12); return q
@d("simp")
def _(v):
    q = Q("Share of each species"); m = max(v.P); K = [GREEN, BLUE, ORANGE, RED]
    for i, x in enumerate(v.P): q.rc(20 + 46 * i, 80 - 66 * x / m, 28, 66 * x / m, K[i], K[i]); q.tx(34 + 46 * i, 74 - 66 * x / m, str(x), z=12); q.tx(34 + 46 * i, 96, "ABCD"[i], z=12)
    q.ln((10, 80), (30 + 46 * len(v.P), 80)); return q
@d("bod")
def _(v):
    if v.k: return None
    q = Q("BOD curve"); f = lambda x: 90 - 74 * (1 - math.exp(-v.k_ * x)); q.ar((0, 90), (200, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); q.cv(f, 0, 12, lambda x: x * 15, lambda y: y, BLUE, 2); q.ln((0, 16), (180, 16), c=RED, d="4 3"); q.tx(186, 20, f"L₀ = {v.L} mg/L", "s", RED, 12); q.dot(15 * v.t, f(v.t)); q.ln((15 * v.t, f(v.t)), (15 * v.t, 90), c=GREY, d="3 3"); q.tx(15 * v.t, 106, f"{v.t} d", z=12); return q
@d("logi")
def _(v): q = Q("Logistic growth"); q.ar((0, 90), (200, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); f = lambda x: 90 - 74 / (1 + 15 * math.exp(-x)); q.cv(f, 0, 7, lambda x: x * 26, lambda y: y, BLUE, 2); q.ln((0, 16), (184, 16), c=RED, d="4 3"); q.tx(190, 20, f"K = {v.K:,}", "s", RED, 12); x = math.log(15 / (1 / v.f - 1)); q.dot(26 * x, f(x)); q.tx(26 * x + 8, f(x) + 12, f"N = {v.n_}", "s", z=12); return q
@d("ten")
def _(v):
    q = Q("Energy pyramid"); K = [(LG, GREEN), (LB, BLUE), (LY, ORANGE), (LR, RED)]; N_ = ["producers", "primary", "secondary", "tertiary"]
    for i in range(v.n_): w = 200 - 48 * i; q.rc(100 - w / 2, 84 - 26 * i, w, 24, *K[i]); q.tx(100, 100 - 26 * i, N_[i] if i < 2 else str(i + 1) if w < 80 else N_[i], z=12)
    q.tx(208, 100, f"{v.E:,} kJ" if v.k else "? kJ", "s", z=12); q.tx(208, 100 - 26 * (v.n_ - 1), "? kJ" if v.k else f"{v.v:,.0f} kJ", "s", z=12); return q
@d("pue")
def _(v): 
    if not v.k: return None
    q = Q("Power of a data center"); bx(q, 60, 34, 100, 44, "Data center"); q.ar((-50, 34), (10, 34), w=2.2); q.tx(-24, 26, f"{v.I_ * v.p:g} kW", z=12); q.ar((110, 34), (160, 34), c=GREEN, w=2.2); q.tx(166, 38, f"servers {v.I_} kW", "s", GREEN, 12); q.ar((60, 56), (60, 90), c=RED); q.tx(68, 86, "cooling, losses", "s", RED, 12); return q
@d("noi")
def _(v):
    if v.k != 2: return None
    q = Q("Noise with distance"); bx(q, 16, 30, 32, 28, "G", LY, ORANGE); q.ln((16, 60), (220, 60), c="#555", w=1.1); q.dot(80, 60, RED); q.dot(210, 60, BLUE); q.tx(80, 48, f"{v.a} dB", z=12, c=RED); q.tx(210, 48, "? dB", z=12, c=BLUE); q.tx(80, 78, f"{v.r1} m", z=12); q.tx(210, 78, f"{v.r2} m", z=12); return q

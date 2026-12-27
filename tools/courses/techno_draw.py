"""Problem diagrams for Technopreneurship (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
@d("fun")
def _(v):
    q = Q("Funnel"); T = [("visitors", f"{v.V:,}" if v.k else "?"), ("sign up", f"{v.a}%"), ("try it", f"{v.b}%"), ("pay", f"{v.d_}%")]; K = [(LB, BLUE), (LG, GREY), (LY, ORANGE), (LR, RED)]
    for i, (t, x) in enumerate(T): w = 200 - 44 * i; q.rc(100 - w / 2, 27 * i, w, 23, *K[i]); q.tx(100, 27 * i + 16, t, z=12); q.tx(208, 27 * i + 16, x, "s", z=12)
    return q
@d("nps")
def _(v):
    q = Q("Answers of the survey"); x = 0
    for n_, k, f, t in ((v.D, RED, LR, "0–6"), (v.W, GREY, LG, "7–8"), (v.P, GREEN, "#dff0e0", "9–10")): w = 220 * n_ / v.T; q.rc(x, 0, w, 30, f, k); q.tx(x + w / 2, 20, str(n_), z=12); q.tx(x + w / 2, 46, t, z=11, c="#555"); x += w
    return q
@d("tds")
def _(v): q = Q("TAM, SAM and SOM"); [(q.ci(70, 100 - r_, r_, f, k)) for r_, f, k in ((56, LB, BLUE), (38, "#dff0e0", GREEN), (18, LY, ORANGE))]; [q.tx(136, y, t, "s", k, 12) for y, t, k in ((14, f"TAM ₱{v.T:,} million", BLUE), (46, f"SAM {v.a}%", GREEN), (86, f"SOM {v.b}% of the SAM", ORANGE))]; return q
@d("hhi")
def _(v):
    q = Q("Market shares"); x = 0; K = [(LB, BLUE), (LY, ORANGE), (LR, RED), ("#dff0e0", GREEN), (LG, GREY)]
    for i, s in enumerate(v.S): w = 2.3 * s; q.rc(x, 0, w, 32, *K[i]); q.tx(x + w / 2, 21, f"{s}%", z=12); x += w
    return q
@d("run")
def _(v): q = Q("Cash in the bank"); q.ar((0, 90), (210, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); q.ln((0, 14), (160, 90), c=RED, w=2.2); q.tx(8, 12, f"₱{v.C * 1000:,}", "s", z=12); q.tx(160, 106, "?", z=13, c=RED); q.tx(210, 106, "months", "e", z=12, c="#555"); return q
@d("vst")
def _(v): q = Q("Vesting"); q.ar((0, 90), (215, 90), c="#555", w=1.1); q.ar((0, 90), (0, 0), c="#555", w=1.1); X = lambda m: m * 4; Y = lambda m: 90 - m * 1.6; q.ln((0, 90), (X(12), 90), (X(12), Y(12)), (X(48), Y(48)), c=BLUE, w=2.2); q.tx(X(12), 106, "12", z=12); q.tx(X(48), 106, "48 months", z=12); q.tx(X(48) + 8, Y(48) + 4, f"{v.G:,}", "s", BLUE, 12); q.ln((X(v.m), 90), (X(v.m), Y(v.m) if v.m >= 12 else 70), c=RED, d="4 3"); q.tx(X(v.m) if abs(v.m - 12) > 4 else X(v.m) - 14, 84 if v.m < 12 else Y(v.m) - 6, str(v.m), "e" if v.m >= 12 else "m", RED, 12); return q
@d("valn")
def _(v): q = Q("Post-money valuation"); w = 220; a = w * v.P / (v.P + v.I_); q.rc(0, 0, a, 34, LB, BLUE); q.rc(a, 0, w - a, 34, LY, ORANGE); q.tx(a / 2, 22, "pre-money " + ("?" if v.k == 1 else f"₱{v.P} M"), z=12); q.tx((a + w) / 2, 52, f"investment ₱{v.I_} M", z=12, c=ORANGE); return q
@d("bev", "bes")
def _(v): q = Q("Break-even chart"); q.ar((0, 100), (190, 100), c="#555", w=1.1); q.ar((0, 100), (0, 0), c="#555", w=1.1); q.ln((0, 72), (170, 32), c=BLUE, w=2.2); q.ln((0, 100), (170, 6), c=GREEN, w=2.2); q.dot(88, 51); q.ln((88, 51), (88, 100), c=GREY, d="3 3"); q.tx(176, 36, "total cost", "s", BLUE, 12); q.tx(176, 10, "revenue", "s", GREEN, 12); q.tx(190, 116, "sales", "e", z=12, c="#555"); return q
@d("inc")
def _(v):
    q = Q("In thousand pesos"); m = v.S
    for i, (t, x, f, k) in enumerate((("sales", v.S, LB, BLUE), ("cost of goods", v.C, LR, RED), ("operating cost", v.O, LY, ORANGE))): q.tx(-6, 14 + 26 * i, t, "e", z=12); q.rc(0, 26 * i, 150 * x / m, 19, f, k); q.tx(150 * x / m + 6, 14 + 26 * i, f"{x:,}", "s", z=12)
    return q

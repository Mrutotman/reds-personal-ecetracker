"""Problem diagrams for Renewable Energy Systems (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def box(q, x, y, w, h, t, f=LB, c=BLUE, z=12): q.rc(x, y, w, h, f, c, r=4); L = t.split("\n"); [q.tx(x + w / 2, y + h / 2 + 4.5 + 15 * (i - (len(L) - 1) / 2), s, z=z) for i, s in enumerate(L)]
@d("chn")
def _(v): q = Q("Chain of efficiencies"); [(box(q, 96 * i, 0, 74, 40, t), q.ar((96 * i - 22, 20), (96 * i, 20))) for i, t in enumerate((f"plant\n{v.a}%", f"grid\n{v.b}%", f"appliance\n{v.d_}%"))]; q.ar((266, 20), (288, 20)); q.tx(292, 24, "?", "s", RED); return q
@d("modq")
def _(v):
    if not v.k: return None
    q = Q("I-V curve of a module"); q.ar((0, 90), (0, -10), c="#555", w=1.1); q.ar((0, 90), (195, 90), c="#555", w=1.1); f = lambda x: 90 - 78 * (1 - math.exp((x - 160) / 9)); q.cv(f, 0, 160, lambda x: x, lambda y: y); q.dot(136, f(136), RED); q.tx(144, f(136) - 4, f"{n(v.vm)} V, {n(v.im)} A", "s", RED, 12); q.tx(-5, 17, f"{n(v.isc)} A", "e", z=12); q.tx(160, 106, f"{n(v.voc)} V", z=12); return q
@d("arr")
def _(v):
    q = Q("PV array"); s, p = min(v.s, 5), v.p
    for j in range(p): [(q.rc(i * 32, j * 30, 26, 22, "#cfdcf2", BLUE, 1.2), q.ln((i * 32 + 13, j * 30), (i * 32 + 13, j * 30 + 22), c="#fff", w=1)) for i in range(s)]; [q.ln((i * 32 + 26, j * 30 + 11), (i * 32 + 32, j * 30 + 11)) for i in range(s - 1)]; q.ln((-12, j * 30 + 11), (0, j * 30 + 11)); q.ln((s * 32 - 6, j * 30 + 11), (s * 32 + 8, j * 30 + 11))
    y = (p - 1) * 30 + 11; q.ln((-12, 11), (-12, y)); q.ln((s * 32 + 8, 11), (s * 32 + 8, y)); q.tx(s * 16, y + 32, f"{v.s} in series{' (5 shown)' if v.s > 5 else ''}, {p} in parallel", z=12, c="#555"); return q
@d("sunh")
def _(v): 
    if v.k: return None
    q = Q("Sun at noon"); a = math.radians(90 - abs(v.ph - v.d_)); s = 1 if v.ph > v.d_ else -1; q.ln((-90, 0), (90, 0), w=2.2); x, y = s * 84 * math.cos(a), -84 * math.sin(a); q.ln((0, 0), (x, y), c=ORANGE, w=1.6, d="4 3"); q.ci(x, y, 9, LY, ORANGE); q.ln((0, 0), (0, -84), c=GREY, d="3 3"); q.tx(94, 4, "south", "s", z=12, c="#555"); q.tx(-94, 4, "north", "e", z=12, c="#555"); q.tx(s * 26, -10, "α = ?", "s" if s > 0 else "e", RED); return q
@d("bats", "pvs")
def _(v): q = Q("Off-grid system"); b = hasattr(v, "V"); L = [("panels" + ("" if b else "\n? kWp"), LY, ORANGE), ("controller", LB, BLUE), ((f"battery\n{v.V} V, ? Ah" if b else "battery"), "#dff0e0", GREEN), ("inverter", LB, BLUE), (f"house\n{n(v.E)} kWh/day", LG, GREY)]; x = 0; W = [62, 66, 82, 58, 92]; [(box(q, sum(W[:i]) + 14 * i, 0, W[i], 40, t, f, c, 11.5), i and q.ar((sum(W[:i]) + 14 * i - 14, 20), (sum(W[:i]) + 14 * i, 20))) for i, (t, f, c) in enumerate(L)]; return q
@d("vdr")
def _(v): q = Q("DC cable"); box(q, 0, 0, 62, 48, f"string\n{v.V} V", LY, ORANGE); q.ln((62, 12), (190, 12)); q.ln((62, 36), (190, 36)); box(q, 190, 0, 62, 48, "inverter"); q.dim((62, 60), (190, 60), f"{v.L_} m, {v.A} mm²"); q.tx(126, 28, f"{v.i} A", z=12, c=RED); return q
@d("rowq")
def _(v):
    q = Q("Two rows of panels"); t = math.radians(v.t); w, h = 90 * math.cos(t), 90 * math.sin(t); q.ln((-10, 0), (270, 0), w=1.6)
    for x in (0, 170): q.ln((x + w, 0), (x, 0), c=GREY, w=1); q.ln((x + w, 0), (x, -h), c=BLUE, w=4) if 0 else q.ln((x, 0), (x + w, -h), c=BLUE, w=4)
    q.ln((w, -h), (170, 0), c=ORANGE, d="4 3"); q.ln((w, 0), (w, -h), c=GREY, d="3 3"); q.tx(w / 2 - 14, -h / 2 - 10, f"{n(v.L_)} m, {v.t}°", z=12); q.dim((w, 14), (170, 14), "d = ?"); q.tx(164, -8, f"{v.a}°", "e", ORANGE, 12); return q
@d("pw", "pt")
def _(v): q = Q("Wind turbine"); q.ln((60, 0), (60, 110), w=4, c=GREY); [q.ln((60, 0), (60 + 46 * math.sin(a), -46 * math.cos(a)), c=BLUE, w=4) for a in (0, 2.094, 4.189)]; q.ci(60, 0, 46, "none", GREY, 1.1, "4 3"); q.dot(60, 0, INK, 5); [q.ar((-50, y), (-4, y), c="#5b8fd0") for y in (-26, 0, 26)]; q.tx(-54, 4, f"{v.v} m/s", "e"); q.dim((118, -46), (118, 46), f"{v.D} m", 8); q.ln((40, 110), (80, 110), w=2.2); return q
@d("shr")
def _(v): q = Q("Wind and height"); q.ln((0, 110), (190, 110), w=2); q.cv(lambda y: 60 + 90 * ((110 - y) / 100) ** .3, 6, 106, lambda y: 0, lambda y: 0) if 0 else q.ln(*[(20 + 120 * (h / 100) ** v.al, 110 - h) for h in range(1, 104, 3)], c=BLUE, w=2.2); [q.ar((20, 110 - h), (20 + 120 * (h / 100) ** v.al, 110 - h), c="#5b8fd0", w=1.4) for h in (18, 95)]; q.tx(12, 96, "10 m", "e", z=12); q.tx(12, 19, f"{v.b} m", "e", z=12); q.tx(26 + 120 * .18 ** v.al, 96, f"{v.v} m/s" if v.k else "", "s", z=12); q.tx(146, 19, "?", "s", RED); return q
@d("hyd", "hyn")
def _(v): q = Q("Hydro plant"); q.rc(-60, 0, 60, 40, "#cfe2f7", "none", 0); q.ln((-60, 0), (0, 0), c=BLUE); q.ln((-60, 40), (0, 40), (0, -8), w=2.4); q.ln((-6, 30), (20, 30), (90, 100), c=BLUE, w=6); box(q, 88, 84, 60, 32, "turbine", LR, RED); q.ln((148, 114), (190, 114), c=BLUE, w=2); q.dim((172, 0), (172, 112), f"{v.H} m" + (" gross" if hasattr(v, "l") else ""), 8); q.ln((0, 0), (166, 0), c=GREY, w=1, d="3 3"); q.tx(64, 58, ((f"{n(v.Q)} m³/s" if v.k else "Q = ?") if hasattr(v, "k") else f"{v.Q} L/s"), "s", BLUE); return q
@d("riv")
def _(v): q = Q("Cross section of a stream"); q.ln((-20, -8), (0, 0), (0, 50), (150, 50), (150, 0), (170, -8), w=2); q.rc(1, 6, 148, 43, "#cfe2f7", "none", 0); q.dim((0, 64), (150, 64), f"{v.w} m"); q.dim((176, 6), (176, 50), f"{n(v.d_)} m", 8); q.tx(75, 32, f"surface: {n(v.v)} m/s", z=12); return q
@d("pks")
def _(v): 
    if not v.k: return None
    q = Q("Load of the factory"); q.ar((0, 90), (220, 90), c="#555", w=1.1); q.ar((0, 90), (0, -8), c="#555", w=1.1); y = 90 - 80 * v.l; q.rc(90, 10, 50, y - 10, LY, ORANGE, 1); q.ln((0, 60), (60, 52), (90, 45), (90, 10), (140, 10), (140, 50), (210, 62), c=BLUE, w=2.2); q.ln((0, y), (215, y), c=RED, d="4 3"); q.tx(146, 14, f"{v.p} kW, {v.t} h", "s", BLUE, 12); q.tx(218, y + 4, f"{n(v.L_)} kW", "s", RED, 12); return q
@d("vris")
def _(v): q = Q("Solar plant on a feeder"); box(q, 0, 0, 56, 34, "grid", LG, GREY); q.res((56, 17), (130, 17), f"{n(v.R)} Ω"); q.ind((130, 17), (200, 17), f"{n(v.X)} Ω"); q.ar((236, 17), (200, 17)); box(q, 236, 0, 66, 34, "solar", LY, ORANGE); q.tx(268, 52, f"{n(v.P_)} MW" + (f", {n(v.Q)} Mvar" if v.Q else ""), z=12); q.tx(28, 52, f"{v.V} kV", z=12); return q
@d("bst", "modi")
def _(v): q = Q("Two-stage solar inverter"); b = hasattr(v, "a"); L = [("panels" + (f"\n{v.a} V" if b else ""), LY, ORANGE, 58), ("boost" + ("\nD = ?" if b else ""), LB, BLUE, 58), (f"dc link\n{v.d_} V", LG, GREY, 58), ("inverter" + ("" if b else "\nm = ?"), LR, RED, 62)]; [(box(q, 78 * i, 0, w, 40, t, f, c, 11.5), i and q.ar((78 * i - 20, 20), (78 * i, 20))) for i, (t, f, c, w) in enumerate(L)]; q.ar((296, 20), (318, 20)); q.tx(322, 24, "grid" if b else f"{v.V} V", "s", z=12); return q
@d("npv")
def _(v): q = Q("Cash flow"); q.ln((0, 40), (230, 40), w=1.6); q.ar((0, 40), (0, 100), c=RED, w=2.2); q.tx(8, 98, f"₱{v.I_},000", "s", RED, 12); [q.ar((30 + 26 * i, 40), (30 + 26 * i, 12), c=GREEN, w=1.8) for i in range(4)]; q.tx(134, 34, "…"); [q.ar((160 + 26 * i, 40), (160 + 26 * i, 12), c=GREEN, w=1.8) for i in range(3)]; q.tx(120, 4, f"₱{v.A},000 a year, {v.n_} years", z=12, c=GREEN); return q

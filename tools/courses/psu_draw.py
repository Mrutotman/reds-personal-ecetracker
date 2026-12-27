"""Problem diagrams for Advanced Power Supply System (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def box(q, x, y, w, h, t, f=LB, c=BLUE, z=12): q.rc(x, y, w, h, f, c, r=4); L = t.split("\n"); [q.tx(x + w / 2, y + h / 2 + 4.5 + 15 * (i - (len(L) - 1) / 2), s, z=z) for i, s in enumerate(L)]
def dio(q, a, b):
    L, f = q._t(a, b); m = L / 2; q.ln(a, f(m - 8, 0)); q.ln(f(m - 8, -8), f(m - 8, 8), f(m + 7, 0), close=True, fill=INK); q.ln(f(m + 7, -9), f(m + 7, 9), w=2); q.ln(f(m + 7, 0), b)
def sw(q, a, b): L, f = q._t(a, b); m = L / 2; q.ln(a, f(m - 12, 0)); q.ln(f(m - 12, 0), f(m + 9, -12), w=2); q.ln(f(m + 12, 0), b); q.dot(*f(m - 12, 0), INK, 2.6); q.dot(*f(m + 12, 0), INK, 2.6)
def conv(q, kind, vi, vo, L=None, C=None):
    q.src((0, 80), (0, 0), vi); X = 210
    if kind == "buck": sw(q, (0, 0), (60, 0)); dio(q, (64, 80), (64, 0)); q.ln((60, 0), (64, 0)); q.ind((64, 0), (150, 0), L or "L"); q.dot(64, 0)
    elif kind == "boost": q.ind((0, 0), (80, 0), L or "L"); sw(q, (80, 0), (80, 80)); q.dot(80, 0); dio(q, (80, 0), (150, 0))
    else: sw(q, (0, 0), (74, 0)); q.ind((74, 0), (74, 80)); q.tx(88, 44, L or "L", "s"); q.dot(74, 0); dio(q, (150, 0), (74, 0))
    q.cap((150, 0), (150, 80), C or "", "l"); q.dot(150, 0); q.ln((150, 0), (X, 0)); q.res((X, 0), (X, 80), vo, "r"); q.ln((0, 80), (X, 80)); return q
@d("dq")
def _(v): return conv(Q(v.t + " converter"), v.t if v.t[0] != "i" else "bb", f"{n(v.a)} V", f"{'−' if v.t[0] == 'i' else ''}{v.b} V")
@d("lbuck")
def _(v): return conv(Q("Buck converter"), "buck", f"{v.a} V", f"{v.b} V" if v.k else f"{v.b} V, {v.i} A", f"{n(v.L)} μH" if v.k else "L = ?")
@d("lboost")
def _(v): return conv(Q("Boost converter"), "boost", f"{n(v.a)} V", f"{v.b} V" if v.k else f"{v.b} V, {n(v.i)} A", f"{n(v.L)} μH" if v.k else "I_L = ?")
@d("cboost")
def _(v): return conv(Q("Boost converter"), "boost", "V_{in}", f"{n(v.i)} A", None, "C = ?")
@d("rhp")
def _(v): return conv(Q("Boost converter"), "boost", "V_{in}", f"{v.R} Ω", f"{v.L} μH")
@d("cndl")
def _(v): q = conv(Q("Buck converter"), "buck", "V_{in}", f"{v.i} A"); q.tx(30, -18, f"{v.R} mΩ" if v.k else "", z=12, c=RED); v.k or q.tx(76, 45, f"{n(v.vf)} V", "s", RED, 12); return q
def fly(q, vi, vo, r, lp=None):
    q.src((0, 110), (0, 0), vi); q.ln((0, 0), (76, 0)); q.ind((76, 0), (76, 60)); q.ind((112, 60), (112, 0)); [q.ln((x, 6), (x, 54), c=GREY, w=1.8) for x in (91, 97)]; q.dot(68, 14, INK, 2.4); q.dot(120, 46, INK, 2.4); sw(q, (76, 60), (76, 110)); q.ln((0, 110), (76, 110)); q.tx(94, -10, r, z=12); q.ln((112, 0), (122, 0)); dio(q, (122, 0), (166, 0)); q.cap((166, 0), (166, 60)); q.ln((166, 0), (208, 0)); q.res((208, 0), (208, 60), vo, "r"); q.ln((112, 60), (208, 60)); q.dot(166, 0); lp and q.tx(62, 34, lp, "e", z=12, c=RED); return q
@d("flyd")
def _(v): return fly(Q("Flyback converter"), f"{v.V} V", f"{v.o} V" if v.k else "V_o = ?", f"n = {n(v.n)}")
@d("flyv", "dioq")
def _(v): return fly(Q("Flyback converter"), f"{n(v.V)} V", f"{v.o} V", f"n = {n(v.n)}")
@d("l317")
def _(v): q = Q("Adjustable regulator"); q.ln((-30, 14), (0, 14)); box(q, 0, -4, 76, 38, "LM317"); q.ln((76, 14), (170, 14)); q.res((130, 14), (130, 66), f"{v.R1} Ω", "r"); q.res((130, 66), (130, 118), f"{v.R2} Ω" if v.k else "R_2 = ?", "r"); q.ln((38, 34), (38, 66), (130, 66)); q.dot(130, 14); q.dot(130, 66); q.ln((118, 118), (142, 118), w=2.2); q.tx(176, 18, "V_o = ?" if v.k else f"{n(v.V)} V", "s"); return q
@d("pdq", "ldef", "drp")
def _(v): 
    q = Q("Linear regulator"); a = getattr(v, "a", None); b = v.b if hasattr(v, "b") else v.V; L = hasattr(v, "Ro"); q.tx(-36, 18, f"{n(a)} V" if a else "V_{in}", "e"); q.ar((-32, 14), (0, 14)); box(q, 0, -4, 84, 38, "LDO" if L or hasattr(v, "q") else "regulator"); q.ar((84, 14), (116, 14)); i = v.i; q.tx(121, 18, (f"{n(b)} V, " if not (L and v.k) else "") + (f"{i} mA" if i >= 50 else f"{n(i)} A"), "s"); q.ln((42, 34), (42, 48)); q.ln((30, 48), (54, 48), w=2.2); return q
@d("tjq", "hsq")
def _(v):
    q = Q("Thermal circuit"); q.ci(0, 40, 14, "#fff"); q.ar((0, 48), (0, 32), w=1.4); q.ln((0, 26), (0, 0), (20, 0)); q.ln((0, 54), (0, 80), (260, 80), (260, 0)); q.tx(-20, 44, f"{n(v.P_)} W", "e")
    for i, (t, x) in enumerate(((f"{n(v.a)}", 20), (f"{n(v.b)}", 100), (f"{n(v.s)}" if hasattr(v, "s") else "?", 180))): q.res((x, 0), (x + 80, 0), t); q.dot(x, 0); q.tx(x + 40, 22, ["θ_{JC}", "θ_{CS}", "θ_{SA}"][i], z=12, c="#555")
    q.dot(260, 0); q.tx(266, 44, f"air {v.ta} °C", "s", z=12); return q
@d("serz")
def _(v): q = Q("Series regulator with Zener diode"); q.tx(-6, 5, f"{v.V} V", "e"); q.ln((0, 0), (78, 0)); q.ln((78, 14), (102, 14), w=3); q.ln((78, 0), (84, 14)); q.ar((96, 14), (104, 0)); q.ln((104, 0), (170, 0)); q.tx(176, 5, "V_o" if v.k else f"{n(v.i)} A", "s"); q.res((30, 0), (30, 50), "R", "l"); q.ln((30, 50), (90, 50), (90, 14)); dio(q, (90, 100), (90, 50)); q.dot(30, 0); q.dot(90, 50); q.tx(104, 80, f"{n(v.Z)} V", "s"); q.ln((78, 100), (102, 100), w=2.2); return q
@d("divq")
def _(v): q = Q("Feedback divider"); q.tx(0, -8, f"{n(v.Vo)} V" if v.k else "V_o = ?"); q.res((0, 0), (0, 52), "R_1 = ?" if v.k else f"{n(v.R1)} kΩ", "l"); q.res((0, 52), (0, 104), f"{n(v.R2)} kΩ", "l"); q.ln((-12, 104), (12, 104), w=2.2); q.dot(0, 52); q.ar((0, 52), (60, 52)); q.tx(66, 56, f"feedback pin, {n(v.Vr)} V", "s", z=12); return q
@d("f0q")
def _(v): q = Q("Output filter"); q.ln((-20, 0), (0, 0)); q.ind((0, 0), (90, 0), f"{n(v.L)} μH"); q.cap((90, 0), (90, 60), f"{v.C_} μF"); q.dot(90, 0); q.ln((90, 0), (150, 0)); q.ln((-20, 60), (150, 60)); return q
@d("ripc", "ripC")
def _(v): q = Q("Rectifier with capacitor filter"); X = lambda t: t; f = lambda t: -40 * abs(math.sin(math.pi * t / 60)); q.ar((0, 0), (200, 0), c="#555", w=1.1); q.cv(f, 0, 180, X, lambda y: y, GREY, 1.1, 90, "3 3"); [q.ln((30 + 60 * i, -40), (80 + 60 * i, -33), (90 + 60 * i, -40), c=BLUE, w=2) for i in range(2)]; q.tx(160, -44, f"load {n(v.i)} A", "s", z=12); return q
@d("bpk", "alq", "gapq")
def _(v): 
    q = Q("Core with winding"); q.rc(0, 0, 100, 76, LG, GREY); q.rc(22, 18, 56, 40, "#fff", GREY); q.rc(76, 33, 26, 7, "#fff", "#fff", 0); [q.ln((-5, 22 + 6 * i), (27, 25 + 6 * i), c=ORANGE, w=2) for i in range(6)]; t = [f"N = {v.n}" if not (hasattr(v, "k") and not v.k) else "N = ?"]; t += [f"{v.A} mm²"] if not hasattr(v, "k") else [f"{v.A} nH per turn²"]; q.tx(112, 34, t[0], "s"); q.tx(112, 54, t[1], "s", z=12, c="#555"); return q
@d("dpfc")
def _(v): q = Q("Rectified line voltage"); q.ar((0, 0), (190, 0), c="#555", w=1.1); f = lambda t: -50 * abs(math.sin(math.radians(t))); q.cv(f, 0, 360, lambda t: t * .5, lambda y: y, BLUE, 2, 90); q.ln((0, -70), (180, -70), c=RED, d="4 3"); q.tx(186, -66, f"{v.o} V output", "s", RED, 12); q.dot(v.a * .5, f(v.a), INK, 3.5); q.tx(v.a * .5, 16, f"{v.a}°", z=12); return q
@d("leak")
def _(v): q = Q("Y capacitor"); q.ln((0, 0), (150, 0)); q.tx(-6, 5, f"{v.V} V", "e"); q.cap((75, 0), (75, 60), f"{n(v.C_)} nF" if v.k else "C = ?"); q.dot(75, 0); q.ln((60, 60), (90, 60), w=2.2); q.ln((66, 66), (84, 66), w=2); q.tx(98, 66, "earth", "s", z=12); return q
@d("bnk")
def _(v):
    q = Q("Battery pack"); s, p = min(v.s, 5), v.p
    for j in range(p): [q.rc(i * 34, j * 26, 28, 18, LB, BLUE, 1.2, 3) for i in range(s)]; [q.ln((i * 34 + 28, j * 26 + 9), (i * 34 + 34, j * 26 + 9)) for i in range(s - 1)]; q.ln((-14, j * 26 + 9), (0, j * 26 + 9)); q.ln((s * 34 - 6, j * 26 + 9), (s * 34 + 8, j * 26 + 9))
    y = (p - 1) * 26 + 9; q.ln((-14, 9), (-14, y)); q.ln((s * 34 + 8, 9), (s * 34 + 8, y)); q.tx(s * 17, y + 28, f"{v.s} in series{' (5 shown)' if v.s > 5 else ''}, {p} in parallel", z=12, c="#555"); return q
@d("irq")
def _(v): q = Q("Battery with internal resistance"); q.src((0, 80), (0, 0), f"{n(v.E)} V"); q.res((0, 0), (90, 0), f"{v.m} mΩ"); q.ln((90, 0), (120, 0)); box(q, 100, 24, 44, 32, "load", LY, ORANGE); q.ln((120, 0), (120, 24)); q.ln((120, 56), (120, 80), (0, 80)); q.tx(152, 44, f"{v.i} A", "s"); return q
@d("pmq")
def _(v):
    if not v.k: return None
    q = Q("Phase of the loop"); q.ar((0, 80), (200, 80), c="#555", w=1.1); q.tx(-5, 84, "−180°", "e", z=12); q.tx(-5, 4, "−90°", "e", z=12); y = 80 * (-90 - v.p) / 90; q.ln((0, 0), (60, y * .4), (110, y), (170, 74), c=BLUE, w=2.2); q.dot(110, y, RED); q.ln((110, y), (110, 80), c=GREY, d="3 3"); q.tx(118, y - 4, f"{v.p}° at f_c".replace("-", "−"), "s", RED, 12); return q

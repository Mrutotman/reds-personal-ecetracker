"""Problem diagrams for Electronics 3 (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def box(q, x, y, w, h, t, f=LB, c=BLUE, z=12): q.rc(x, y, w, h, f, c, r=4); L = t.split("\n"); [q.tx(x + w / 2, y + h / 2 + 4.5 + 15 * (i - (len(L) - 1) / 2), s, z=z) for i, s in enumerate(L)]
def scr(q, x, y, tri=False):
    if tri: q.ln((x - 18, y - 7), (x, y - 7), (x - 9, y + 7), close=True, fill=INK); q.ln((x, y + 7), (x + 18, y + 7), (x + 9, y - 7), close=True, fill=INK); [q.ln((x - 19, y + k), (x + 19, y + k), w=2) for k in (-7, 7)]
    else: q.ln((x - 10, y - 8), (x + 10, y - 8), (x, y + 7), close=True, fill=INK); q.ln((x - 11, y + 7), (x + 11, y + 7), w=2)
    q.ln((x, y - 28), (x, y - 7)); q.ln((x, y + 7), (x, y + 28)); q.ln((x + 3, y + 7), (x + 18, y + 20), (x + 34, y + 20))
def wave(q, a, both=False, full=False):
    X = lambda t: t * .5; W = 360
    q.ar((-6, 0), (X(2 * W) + 14, 0), c="#555", w=1.1)
    for k in range(4):
        s = -1 if k % 2 and not full else 1; f = lambda t: -34 * s * math.sin(math.radians(t - 180 * k)); q.cv(f, 180 * k, 180 * k + 180, X, lambda y: y, GREY, 1.1, 24, "3 3")
        if k % 2 and not (both or full): continue
        P = [(X(180 * k + a + (180 - a) * i / 20), f(180 * k + a + (180 - a) * i / 20)) for i in range(21)]; q.ln((P[0][0], 0), *P, (P[-1][0], 0), fill=LB, c=BLUE, close=True)
    q.dim((0, 44), (X(a), 44), "", 1); q.tx(X(a) + 6, 49, f"{a}°", "s", RED, 12); q.tx(X(a) + 34, 49, "α =" if 0 else "", "s"); return q
@d("hwdc")
def _(v): return wave(Q("Controlled rectifier output"), v.a, full=v.k == 2)
@d("trv", "trp")
def _(v): return wave(Q("TRIAC output"), v.a, both=True)
@d("gatr")
def _(v): q = Q("Gate circuit"); q.tx(-6, 24, f"{v.V} V", "e"); q.res((0, 20), (76, 20), "R_G = ?"); q.ln((76, 20), (110, 20)); q.ln((110, 20), (110, 0)); scr2 = 0; q.ln((134, -30), (134, -16)); q.ln((124, -16), (144, -16), (134, -2), close=True, fill=INK); q.ln((123, -2), (145, -2), w=2); q.ln((134, -2), (134, 34)); q.ln((122, 34), (146, 34), w=2.2); q.ln((110, 20), (110, 10), (131, -2)); q.tx(154, 0, f"{v.k * v.ig} mA into the gate" if v.k > 1 else f"{v.ig} mA into the gate", "s", z=12); return q
@d("hold")
def _(v): q = Q("SCR with a dc load"); q.src((0, 100), (0, 0), f"{v.V} V"); q.res((0, 0), (110, 0), f"{v.R} Ω"); q.ln((110, 0), (110, 22)); scr(q, 110, 50); q.ln((110, 78), (110, 100), (0, 100)); q.tx(150, 74, "pulse", "s", RED, 12); return q
def ujt(q, x, y): q.ln((x, y - 16), (x, y + 16), w=3); q.ln((x, y - 9), (x + 18, y - 9), (x + 18, y - 30)); q.ln((x, y + 9), (x + 18, y + 9), (x + 18, y + 30)); q.ar((x - 28, y - 13), (x, y - 1))
@d("ujto", "ujtr")
def _(v):
    q = Q("UJT oscillator"); R = f"{n(v.R)} kΩ" if hasattr(v, "R") else "R = ?"; q.ln((0, 0), (118, 0)); q.tx(60, -7, "+V_{BB}"); q.res((0, 0), (0, 62), R, "l"); q.cap((0, 62), (0, 124), f"{n(v.C_)} μF", "l"); q.dot(0, 62); q.ln((0, 62), (72, 62)); q.ln((72, 62), (72, 55)); ujt(q, 100, 68); q.ln((118, 38), (118, 0)); q.ln((118, 98), (118, 124), (0, 124)); q.tx(128, 72, f"η = {n(v.e)}", "s"); return q
@d("putq")
def _(v):
    q = Q("PUT oscillator"); q.ln((0, 0), (170, 0)); q.res((170, 0), (170, 58), f"{n(v.b)} kΩ", "r"); q.res((170, 58), (170, 124), f"{n(v.a)} kΩ", "r"); q.dot(170, 58); q.ln((0, 124), (170, 124)); q.res((0, 0), (0, 62), "R" if v.k else f"{v.R} kΩ", "l"); q.cap((0, 62), (0, 124), "C" if v.k else f"{n(v.C_)} μF", "l"); q.dot(0, 62); q.ln((0, 62), (90, 62), (90, 70)); q.ln((80, 70), (100, 70), (90, 85), close=True, fill=INK); q.ln((79, 85), (101, 85), w=2); q.ln((90, 85), (90, 124)); q.ln((100, 72), (112, 58), (170, 58)); q.tx(128, 52, "gate", z=11, c="#555"); q.tx(85, -7, f"+{v.V} V" if v.k else "+V"); return q
@d("ledn")
def _(v):
    q = Q("LEDs in series"); q.src((0, 80), (0, 0), f"{v.V} V"); q.res((0, 0), (80, 0), "R = ?"); m = min(v.n, 3); x = 80
    for i in range(m): q.ln((x, 0), (x + 14, 0)); q.ln((x + 14, -9), (x + 14, 9), (x + 28, 0), close=True, fill=LR, c=RED); q.ln((x + 28, -9), (x + 28, 9), c=RED, w=2); x += 32
    if v.n > 3: q.tx(x + 12, 5, "…"); x += 24
    X = max(x + 20, 210); q.ln((x - 4, 0), (X, 0), (X, 80), (0, 80)); q.tx((80 + X) / 2, 32, f"{v.n} × {n(v.f)} V, {v.i} mA", z=12); return q
@d("solr")
def _(v): q = Q("I-V curve of a solar module"); q.ar((0, 90), (0, -8), c="#555"); q.ar((0, 90), (190, 90), c="#555"); f = lambda x: 90 - 78 * (1 - math.exp((x - 160) / 9)); q.cv(f, 0, 160, lambda x: x, lambda y: y); q.dot(138, f(138), RED); q.tx(146, f(138) - 4, f"{n(v.vm)} V, {n(v.im)} A", "s", RED, 12); q.tx(-5, 17, f"{n(v.isc)} A", "e", z=12); q.tx(160, 106, f"{n(v.voc)} V", z=12); return q
@d("luxq")
def _(v): q = Q("Lamp above a table"); q.ci(70, 0, 9, LY, ORANGE); [q.ln((70, 10), (70 + k, 74), c=ORANGE, w=1, d="3 3") for k in (-40, 0, 40)]; q.ln((10, 80), (130, 80), w=2.4); q.dim((150, 2), (150, 80), f"{n(v.d)} m", 8); return q
@d("ctrq")
def _(v): q = Q("Optocoupler"); q.rc(0, 0, 110, 74, LG, GREY, r=4); q.ln((-26, 14), (26, 14), (26, 28)); q.ln((17, 28), (35, 28), (26, 44), close=True, fill=LR, c=RED); q.ln((17, 44), (35, 44), c=RED, w=2); q.ln((26, 44), (26, 60), (-26, 60)); [q.ar((42, 30 + 10 * i), (62, 30 + 10 * i), c=ORANGE, w=1.2) for i in range(2)]; q.ln((72, 20), (72, 54), w=3); q.ln((72, 30), (92, 14), (136, 14)); q.ar((72, 44), (92, 60)); q.ln((92, 60), (136, 60)); q.tx(-32, 18, "I_F", "e"); q.tx(142, 18, "I_C", "s"); return q
@d("brg")
def _(v):
    q = Q("Bridge with strain gauges"); T, B, L, R = (70, 0), (70, 110), (10, 55), (130, 55); act = {1: [(L, B)], 2: [(L, B), (T, R)], 4: [(T, L), (L, B), (T, R), (R, B)]}[v.k]
    for a, b in ((T, L), (L, B), (T, R), (R, B)):
        q.res(a, b)
        if (a, b) in act: q.ci((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 17, "none", RED, 1.4, "3 3")
    [q.dot(*p) for p in (T, B, L, R)]; q.tx(70, -9, f"{n(v.V)} V"); q.tx(70, 58, "V_o = ?"); q.ln(B, (70, 122)); q.ln((58, 122), (82, 122), w=2.2); q.tx(150, 59, "red: strain gauge", "s", RED, 12); return q
@d("tc")
def _(v): q = Q("Thermocouple"); q.ln((0, 30), (150, 10), c=RED, w=2.2); q.ln((0, 30), (150, 50), c=BLUE, w=2.2); q.dot(0, 30, INK, 5); q.tx(-10, 34, f"{v.h} °C" if v.k else "? °C", "e"); q.ln((150, 10), (182, 10)); q.ln((150, 50), (182, 50)); box(q, 182, 0, 62, 60, "? mV" if v.k else f"{n(v.v)} mV"); q.tx(150, 72, f"cold end {v.cc} °C", z=12, c="#555"); return q
@d("echo")
def _(v):
    q = Q("Ultrasonic sensor"); 
    if v.k: box(q, 0, 0, 44, 40, "sensor", z=11); q.ar((50, 12), (170, 12), c=BLUE); q.ar((170, 28), (50, 28), c=ORANGE); q.rc(174, -8, 20, 56, LG, GREY); q.dim((48, 58), (172, 58), "d = ?"); return q
    q.ln((0, 0), (0, 120), (110, 120), (110, 0), w=2); q.rc(1, 70, 108, 49, LB, "none", 0); q.ln((1, 70), (109, 70), c=BLUE); box(q, 36, -14, 38, 16, "", LY, ORANGE); q.ar((55, 6), (55, 68), c=ORANGE, both=True); q.dim((126, 0), (126, 120), "3 m", 8); q.dim((-14, 70), (-14, 120), "?", -8); return q
@d("ing")
def _(v): q = Q("Instrumentation amplifier"); q.ln((0, 0), (0, 80), (72, 40), close=True, fill=LB, c=BLUE); q.tx(12, 24, "+"); q.tx(12, 66, "−"); q.ln((-34, 20), (0, 20)); q.ln((-34, 60), (0, 60)); q.ln((72, 40), (104, 40)); q.tx(30, 45, f"G = {v.g}" if v.k else "G = ?", z=11.5); q.res((-34, 34), (-34, 46)) if 0 else q.tx(36, 96, "R_G = ?" if v.k else f"R_G = {v.Rg} Ω", c=RED); return q
@d("loopx", "loopi")
def _(v): q = Q("4–20 mA scale"); u = v.u; q.ln((0, 0), (220, 0), w=2); [(q.ln((55 * i, -5), (55 * i, 5)), q.tx(55 * i, -11, str(4 + 4 * i), z=11.5)) for i in range(5)]; q.tx(-10, -11, "mA", "e", z=11.5, c="#555"); q.tx(0, 21, n(v.a), z=12); q.tx(220, 21, f"{n(v.b)} {u}", z=12); I = v.I if hasattr(v, "I") else None; (q.ar((55 * (I - 4) / 4, 44), (55 * (I - 4) / 4, 8), c=RED), q.tx(55 * (I - 4) / 4, 57, f"{n(I)} mA", c=RED, z=12)) if I else None; return q if I else None
@d("looprmax")
def _(v): q = Q("Current loop"); box(q, 0, 0, 90, 34, f"transmitter\n≥ {n(v.m)} V", z=11); q.ln((90, 10), (190, 10), (190, 20)); q.src((190, 90), (190, 10), f"{v.V} V", "r"); q.ln((0, 24), (-20, 24), (-20, 90), (30, 90)); q.res((30, 90), (150, 90), "R = ?", "t"); q.ln((150, 90), (190, 90)); q.tx(140, 3, "20 mA", z=12, c=RED); return q
@d("tmr")
def _(v):
    q = Q("Input of the timer"); s = 12; q.ln((0, 24), (30, 24), (30, 0), (30 + v.a * s, 0), (30 + v.a * s, 24), (60 + v.a * s + v.T * s, 24), c=BLUE, w=2); q.tx(-6, 17, "input", "e", z=12); q.dim((30, 38), (30 + v.a * s, 38), f"{v.a} s"); q.tx(-6, 74, f"{v.L} ({v.T} s)", "e", z=12); q.tx(40, 74, "output = ?", "s", RED, 12); return q
@d("ladq")
def _(v):
    q = Q("Seal-in rung"); q.ln((0, -14), (0, 74), c=BLUE, w=2.4); q.ln((240, -14), (240, 74), c=BLUE, w=2.4)
    def con(x, y, t): q.ln((x - 5, y - 9), (x - 5, y + 9), w=2); q.ln((x + 5, y - 9), (x + 5, y + 9), w=2); q.tx(x, y - 14, t, z=11.5)
    q.ln((0, 10), (45, 10)); con(50, 10, "Start"); q.ln((55, 10), (125, 10)); con(130, 10, "StopOK"); q.ln((135, 10), (186, 10)); q.ci(196, 10, 10); q.tx(196, -5, "M", z=11.5); q.ln((206, 10), (240, 10)); q.ln((22, 10), (22, 56), (45, 56)); con(50, 56, "M"); q.ln((55, 56), (82, 56), (82, 10)); return q
@d("sens")
def _(v): q = Q("Air handler"); q.ar((-50, 20), (0, 20), c=RED, w=2.2); box(q, 0, 0, 90, 40, "cooling coil"); q.ar((90, 20), (140, 20), c=BLUE, w=2.2); q.tx(45, 58, f"{v.q} L/s of air, {v.d_} °C cooler", z=12); return q
@d("chw")
def _(v): q = Q("Chiller"); box(q, 0, 0, 90, 60, "chiller"); q.ar((-60, 16), (0, 16), c=RED, w=2.2); q.tx(-64, 20, f"{v.a} °C", "e", z=12); q.ar((0, 44), (-60, 44), c=BLUE, w=2.2); q.tx(-64, 48, f"{v.b} °C", "e", z=12); q.tx(-30, 76, f"{v.q} L/s", z=12); v.k == 2 and (q.ar((140, 30), (90, 30)), q.tx(144, 34, f"{v.P_} kW", "s", z=12)); return q
@d("scene")
def _(v): q = Q("Field of view"); box(q, -34, 38, 34, 24, "cam", z=11); q.ln((0, 50), (170, 0), c=GREY, w=1.2); q.ln((0, 50), (170, 100), c=GREY, w=1.2); q.ln((170, 0), (170, 100), c=RED, w=2.4); q.tx(178, 54, "W" + (" = ?" if v.k else ""), "s", RED); q.dim((0, 112), (170, 112), f"{v.D} m"); q.tx(-17, 30, f"f = {n(v.f)} mm", z=11.5, c="#555"); return q
@d("vdp")
def _(v): q = Q("Long cable"); box(q, 0, 0, 60, 50, "supply" if v.k else f"{v.V} V"); q.ln((60, 12), (200, 12)); q.ln((60, 38), (200, 38)); box(q, 200, 0, 66, 50, f"{n(v.I_)} A", LY, ORANGE); q.dim((60, 62), (200, 62), f"{v.L} m, {n(v.A)} mm²"); return q
@d("splq")
def _(v): q = Q("Loudspeaker and listener"); q.ln((0, 14), (12, 14), (28, 0), (28, 44), (12, 30), (0, 30), close=True, fill=LB, c=BLUE); [q.ln(*[(28 + r * math.cos(a / 10), 22 + r * math.sin(a / 10)) for a in range(-6, 7)], c=GREY, w=1.2) for r in (14, 24, 34)]; q.ci(200, 12, 8, LY, ORANGE); q.ln((200, 20), (200, 44), c=ORANGE); q.dim((28, 60), (200, 60), f"{v.d_} m"); q.tx(0, -8, f"{v.P_} W", "s", z=12); return q
@d("detc")
def _(v): q = Q("Plan of the hall"); s = 4; w, h = v.L * s, v.W * s; q.rc(0, 0, w, h, "#fbfcfe", INK, 2); q.dim((0, h + 14), (w, h + 14), f"{v.L} m"); q.dim((w + 14, 0), (w + 14, h), f"{v.W} m", 8); q.ci(18, min(18, h / 2), 5, LR, RED); q.tx(28, min(18, h / 2) + 4, "9.1 m apart", "s", z=11, c="#555"); return q
@d("eolq")
def _(v): q = Q("Conventional zone"); box(q, 0, 0, 64, 60, f"panel\n{v.V} V"); q.ln((64, 12), (230, 12)); q.ln((64, 48), (230, 48)); [q.rc(96 + 44 * i, 20, 26, 20, LY, ORANGE, 1.2, 10) for i in range(3)]; [(q.ln((109 + 44 * i, 12), (109 + 44 * i, 20)), q.ln((109 + 44 * i, 40), (109 + 44 * i, 48))) for i in range(3)]; q.res((230, 12), (230, 48), f"{n(v.R)} kΩ", "r"); return q

"""Problem diagrams for Broadcast Production Engineering (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def box(q, x, y, w, h, t, f=LB, c=BLUE, z=12): q.rc(x, y, w, h, f, c, r=4); L = t.split("\n"); [q.tx(x + w / 2, y + h / 2 + 4.5 + 15 * (i - (len(L) - 1) / 2), s, z=z) for i, s in enumerate(L)]
def mic(q, x, y): q.rc(x - 5, y - 12, 10, 18, LG, INK, 1.3, 5); q.ln((x, y + 6), (x, y + 20))
def head(q, x, y): q.ci(x, y, 9, LY, ORANGE); q.ln((x, y + 9), (x, y + 30), c=ORANGE)
@d("arq")
def _(v): q = Q("Screen"); h = 80; w = h * v.a / v.b; q.rc(0, 0, w, h, LB, BLUE); q.ar((2, h - 2), (w - 2, 2), c=RED, both=True); q.tx(w / 2 + 6, h / 2 + 20, f"{v.d_} in", "s", RED); q.tx(w + 8, h / 2 + 4, f"{v.a}:{v.b}", "s"); return q
@d("bars")
def _(v):
    q = Q("Picture on a wide screen"); w, h = 160, 90; q.rc(0, 0, w, h, "#333", INK)
    if v.k: q.rc(20, 0, 120, h, LB, BLUE); q.tx(80, 49, "4:3")
    else: b = h * (1 - (16 / 9) / v.a) / 2; q.rc(0, b, w, h - 2 * b, LB, BLUE); q.tx(80, 49, f"{n(v.a)}:1")
    q.dim((0, h + 12), (w, h + 12), f"{v.W} px"); q.dim((w + 12, 0), (w + 12, h), f"{v.H} px", 8); return q
@d("dst")
def _(v): q = Q("Voice and distance"); head(q, 0, 12); q.dim((12, 12), (90, 12), f"{n(v.a)} m", -8); q.dim((12, 34), (180, 34), f"{v.b} m"); q.tx(94, 16, f"{v.L_} dB", "s", BLUE); q.tx(186, 38, "? dB", "s", RED); return q
@d("sumq")
def _(v): q = Q("Singers and microphone"); m = min(v.n_, 5); [head(q, 0, 26 * i) if 0 else q.ci(0, 22 * i, 8, LY, ORANGE) for i in range(m)]; [q.ln((12, 22 * i), (92, 11 * (m - 1)), c=GREY, w=1) for i in range(m)]; mic(q, 102, 11 * (m - 1)); q.tx(114, 11 * (m - 1) + 4, f"{v.n_} singers, {v.L_} dB each", "s", z=12); return q
@d("rts")
def _(v): 
    q = Q("Studio room"); w, h, e = 120, 60, 26; q.rc(0, e, w, h, "#fff", INK); q.ln((0, e), (e, 0), (w + e, 0), (w, e)); q.ln((w + e, 0), (w + e, h), (w, h + e)); q.tx(w / 2, h + e + 16, f"{v.a} m", z=12); q.tx(w + e + 6, h / 2 + 4, f"{n(v.h)} m", "s", z=12); q.tx(w + 18, h + e + 2, f"{v.b} m", "s", z=12); return q
@d("mode")
def _(v): q = Q("Standing wave between walls"); [q.rc(x, 0, 8, 80, LG, GREY) for x in (-8, 180)]; q.cv(lambda x: 40 - 28 * math.cos(v.n_ * math.pi * x / 180), 0, 180, lambda x: x, lambda y: y); q.cv(lambda x: 40 + 28 * math.cos(v.n_ * math.pi * x / 180), 0, 180, lambda x: x, lambda y: y, GREY, 1.2, 60, "3 3"); q.dim((0, 94), (180, 94), f"{n(v.L_)} m"); return q
@d("cmpq")
def _(v): q = Q("Compressor curve"); q.ar((0, 110), (150, 110), c="#555", w=1.1); q.ar((0, 110), (0, -6), c="#555", w=1.1); q.ln((0, 110), (70, 40), (140, 40 - 70 / v.R), c=BLUE, w=2.2); q.ln((70, 40), (112, -2), c=GREY, d="3 3"); q.dot(70, 40, RED); q.tx(64, 32, f"{v.T} dB".replace("-", "−"), "e", RED, 12); q.tx(146, 44 - 70 / v.R, f"{v.R}:1", "s", BLUE); q.tx(150, 126, "input", "e", z=12, c="#555"); q.tx(6, 0, "output", "s", z=12, c="#555"); return q
@d("aov")
def _(v): q = Q("Angle of view"); a = math.atan(v.w / 2 / v.F_); x = 150; y = min(60, x * math.tan(a)); q.ln((0, 60), (x, 60 - y), c=BLUE); q.ln((0, 60), (x, 60 + y), c=BLUE); q.ln((0, 60), (-44, 60 + 44 * y / x), c=BLUE, w=1); q.ln((0, 60), (-44, 60 - 44 * y / x), c=BLUE, w=1); q.ci(0, 60, 5, LG, INK, 1.4, None, 22); q.ln((-44, 60 - max(4, 44 * y / x)), (-44, 60 + max(4, 44 * y / x)), c=RED, w=4); q.tx(-50, 64, f"{n(v.w)} mm", "e", RED, 12); q.dim((-44, 94), (0, 94), f"{v.F_} mm"); q.tx(x + 8, 64, "θ = ?", "s"); return q
@d("luxq")
def _(v): q = Q("Studio lamp"); box(q, 0, 0, 34, 24, "", LY, ORANGE); [q.ln((36, 12), (150, y), c=ORANGE, w=1, d="3 3") for y in (0, 14, 30)]; head(q, 166, 10); q.dim((34, 52), (166, 52), f"{n(v.d_)} m" + ("" if v.k else f" → {n(v.d_ * v.e2)} m")); q.tx(0, -8, f"{v.I_:,} cd" if v.k else "lamp", "s", z=12); return q
@d("nin")
def _(v): q = Q("Wall between street and studio"); q.tx(-10, 44, f"{v.a} dB", "e"); q.ar((-6, 40), (26, 40), c=RED, w=2.4); q.rc(30, 0, 22, 80, LG, GREY); q.tx(41, 96, f"TL = {v.t} dB" if v.k else "TL = ?", z=12); q.ar((56, 40), (86, 40), c=RED, w=1.2); q.tx(92, 44, "? dB" if v.k else f"{v.g} dB", "s"); q.tx(-30, 14, "street", z=12, c="#555"); q.tx(100, 14, "studio", z=12, c="#555"); return q
@d("gopq")
def _(v):
    q = Q("Frames of a GOP"); x = 0; r = max(1, round(v.nB / (v.nP + 1))); s = "I" + "".join("B" * (v.nB // (v.nP + 1) + (1 if i < v.nB % (v.nP + 1) else 0)) + ("P" if i < v.nP else "") for i in range(v.nP + 1)); H = dict(I=64, P=64 * v.p / v.i, B=64 * v.b / v.i); K = dict(I=(LR, RED), P=(LB, BLUE), B=("#dff0e0", GREEN))
    for t in s: q.rc(x, 64 - H[t], 14, H[t], *K[t], 1.1); q.tx(x + 7, 78, t, z=10.5); x += 17
    q.tx(x + 8, 20, f"I {v.i}, P {v.p}, B {v.b} kbit", "s", z=12, c="#555"); return q
@d("avs")
def _(v):
    q = Q("Availability of the system")
    if v.k: [(box(q, 74 * i, 0, 54, 30, n(a)), q.ln((74 * i - 20, 15), (74 * i, 15))) for i, a in enumerate((v.a, v.b, v.d_))]; q.ar((202, 15), (224, 15)); return q
    [box(q, 30, 44 * i, 64, 30, n(a)) for i, a in enumerate((v.a, v.b))]; [q.ln((0, 37), (12, 37), (12, 15 + 44 * i), (30, 15 + 44 * i)) for i in range(2)]; [q.ln((94, 15 + 44 * i), (112, 15 + 44 * i), (112, 37)) for i in range(2)]; q.ar((112, 37), (134, 37)); return q
@d("dis")
def _(v): q = Q("Dissolve"); q.ln((0, 0), (30, 0), (130, 60), (160, 60), c=BLUE, w=2.2); q.ln((0, 60), (30, 60), (130, 0), (160, 0), c=RED, w=2.2); q.tx(-6, 5, f"A {v.a}%", "e", BLUE); q.tx(166, 5, f"B {v.b}%", "s", RED); x = 30 + 100 * v.k; q.ln((x, -6), (x, 66), c=GREY, d="3 3"); q.tx(x, 80, f"k = {n(v.k)}", z=12); return q
@d("raid")
def _(v): q = Q("Disk array"); m = min(v.n_, 8); [q.rc(26 * i, 0, 20, 44, LY if i >= m - v.p else LB, ORANGE if i >= m - v.p else BLUE, 1.2, 3) for i in range(m)]; q.tx(26 * m + 6, 20, f"{v.n_} disks, {v.C_} TB each" + (f" ({m} shown)" if m < v.n_ else ""), "s", z=12); q.tx(26 * m + 6, 38, f"yellow: parity ({v.p} disk{'s' if v.p > 1 else ''})", "s", z=12, c="#8a5a00"); return q
@d("grid")
def _(v): q = Q("Lamps on a pipe"); q.ln((0, 0), (200, 0), w=4, c=GREY); [(q.ln((20 + 40 * i, 0), (20 + 40 * i, 12)), q.ln((10 + 40 * i, 30), (30 + 40 * i, 30), (25 + 40 * i, 12), (15 + 40 * i, 12), close=True, fill=LY, c=ORANGE)) for i in range(5)]; q.tx(208, 24, f"{v.a} kg + {n(v.b)} kg each", "s", z=12); return q
@d("dlyc")
def _(v): q = Q("Delays in the chain"); L = [f"coder\n{n(v.a)} s", f"satellite\n{n(v.h * .25)} s", f"decoder\n{n(v.b)} s"] + ([f"profanity\n{v.d_} s"] if v.d_ else []); [(box(q, 84 * i, 0, 66, 44, t, z=11.5), q.ar((84 * i - 18, 22), (84 * i, 22))) for i, t in enumerate(L)]; return q
@d("lpw")
def _(v): 
    if v.k: return None
    q = Q("Lighting plan"); q.rc(0, 0, v.a * 10, v.b * 9, LY, ORANGE); q.tx(v.a * 5, v.b * 4.5 + 4, f"{v.p} W/m²", z=12); q.dim((0, v.b * 9 + 12), (v.a * 10, v.b * 9 + 12), f"{v.a} m"); q.dim((v.a * 10 + 12, 0), (v.a * 10 + 12, v.b * 9), f"{v.b} m", 8); return q

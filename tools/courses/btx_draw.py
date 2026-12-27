"""Problem diagrams for Broadcast Transmission and Distribution (see qfig.py)."""
from qfig import *
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def box(q, x, y, w, h, t, f=LB, c=BLUE, z=12): q.rc(x, y, w, h, f, c, r=4); L = t.split("\n"); [q.tx(x + w / 2, y + h / 2 + 4.5 + 15 * (i - (len(L) - 1) / 2), s, z=z) for i, s in enumerate(L)]
def mast(q, x, y, h): q.ln((x - 9, y), (x, y - h), (x + 9, y), c="#555"); [q.ln((x - 9 * (1 - t), y - h * t), (x + 9 * (1 - t), y - h * t), c="#555", w=1) for t in (.25, .5, .75)]
@d("ami2")
def _(v):
    q = Q("AM signal on an oscilloscope"); a, b = 44, 44 * v.b / v.a; e = lambda x: (a + b) / 2 + (a - b) / 2 * math.sin(2 * math.pi * x / 90); q.cv(lambda x: e(x) * math.sin(2 * math.pi * x / 7.5), 0, 180, lambda x: x, lambda y: y, BLUE, 1.1, 480); [q.cv(lambda x: s * e(x), 0, 180, lambda x: x, lambda y: y, RED, 1.4, 60, "4 3") for s in (1, -1)]
    q.ln((22, -a), (196, -a), c=GREY, w=1, d="2 3"); q.tx(200, -a + 4, f"{n(v.a)} V", "s", z=12); q.ln((67, -b), (196, -b), c=GREY, w=1, d="2 3"); q.tx(200, -b + 4, f"{n(v.b)} V", "s", z=12); return q
@d("erpq", "tpo", "lll")
def _(v):
    q = Q("Transmitter, line and antenna"); L = hasattr(v, "a"); E = hasattr(v, "E"); box(q, 0, 0, 78, 38, "transmitter\n" + ("? kW" if E else f"{n(v.P_)} kW"), LR, RED); q.ln((78, 19), (190, 19), w=3); q.tx(134, 10, f"{v.l} m" if L else f"−{n(v.l)} dB", z=12); q.tx(134, 38, f"{n(v.a)} dB/100 m" if L else "", z=12, c="#555"); mast(q, 204, 48, 74); q.ln((190, 19), (204, 19)); [q.ci(204, -24 + 9 * i, 4, "#fff", BLUE) for i in range(3)]; q.tx(218, -8, "? kW" if L else f"{n(v.g)} dBd", "s", BLUE); L or q.tx(218, 12, f"ERP = {v.E} kW" if E else "ERP = ?", "s", RED); return q
@d("ame")
def _(v): q = Q("Antenna resistance"); q.src((0, 80), (0, 0), f"{v.P_} kW" if not v.k else "RF"); q.ln((0, 0), (90, 0)); q.res((90, 0), (90, 40), f"R_{{rad}} = {v.R} Ω", "r"); q.res((90, 40), (90, 80), f"R_{{loss}} = {v.l} Ω", "r"); q.ln((90, 80), (0, 80)); return q
@d("guy")
def _(v): q = Q("Guyed mast"); a = math.radians(v.a); h = 100; w = h / math.tan(a); q.ln((0, 0), (0, h), w=4, c=GREY); q.ln((0, 6), (w * .94, h), c=BLUE, w=2); q.ln((-20, h), (w + 20, h), w=2); q.tx(w * .94 - 16, h - 7, f"{v.a}°", "e", RED); v.k and (q.ar((0, 6), (-46, 6), c=RED), q.tx(-50, 10, f"{v.F_} kN", "e", RED)); v.k or (q.dim((-14, 6), (-14, h), f"{v.h} m", -8), q.dim((0, h + 12), (w * .94, h + 12), "?")); return q
@d("wnd")
def _(v): q = Q("Wind on an antenna"); q.ln((60, 0), (60, 110), w=3, c=GREY); q.rc(50, 0, 20, 40, LB, BLUE); [q.ar((-10, y), (40, y), c="#5b8fd0") for y in (6, 20, 34)]; q.tx(-14, 24, f"{v.v} m/s" if v.k else f"{n(v.F_ / 1e3)} kN", "e"); q.ln((40, 110), (80, 110), w=2.2); q.tx(78, 24, f"{n(v.A)} m²" if v.k else "", "s", z=12); v.k or q.dim((92, 20), (92, 110), f"{v.h} m", 8); return q
@d("hrz")
def _(v): q = Q("Radio horizon"); R = 420; a = lambda t: (R * math.sin(t), R - R * math.cos(t)); q.ln(*[a(-.36 + .72 * i / 40) for i in range(41)], c="#555", w=2); A, B = a(-.27), a(.24); q.ln(A, (A[0], A[1] - 46), c=BLUE, w=3); q.ln(B, (B[0], B[1] - 18), c=GREEN, w=3); q.ln((A[0], A[1] - 46), (B[0], B[1] - 18), c=RED); q.tx(A[0] - 7, A[1] - 24, f"{v.a} m", "e", BLUE); q.tx(B[0] + 7, B[1] - 6, f"{n(v.b)} m", "s", GREEN); q.tx(0, -20, "d = ?", c=RED); return q
@d("ref2")
def _(v): q = Q("Direct and reflected wave"); q.ln((-10, 80), (240, 80), w=2); q.ln((0, 80), (0, 6), c=BLUE, w=3); q.ln((230, 80), (230, 56), c=GREEN, w=3); q.ar((0, 6), (228, 55), c=RED); q.ln((0, 6), (172, 80), c=ORANGE, d="4 3"); q.ar((172, 80), (228, 58), c=ORANGE, d="4 3"); q.tx(-6, 46, f"{v.h} m", "e"); q.tx(237, 70, f"{v.hr} m", "s"); q.dim((0, 94), (230, 94), f"{v.d_} km"); return q
@d("frs")
def _(v): q = Q("Fresnel zone"); x1 = 220 * v.p; q.ln((0, 40), (220, 40), c=RED); [q.cv(lambda x: 40 + s * 30 * math.sqrt(max(0, x * (220 - x))) / 110, 0, 220, lambda x: x, lambda y: y, BLUE, 1.4, 60, "4 3") for s in (1, -1)]; [q.ln((x, 40), (x, 92), c=GREY, w=3) for x in (0, 220)]; q.ln((x1, 34), (x1, 46), c=INK); q.dim((0, 80), (x1, 80), f"{n(v.a)} km"); q.dim((x1, 80), (220, 80), f"{n(v.b)} km"); q.tx(110, 4, f"{v.f} GHz", z=12, c="#555"); return q
@d("rsl")
def _(v): 
    if not v.k: return None
    q = Q("Microwave link"); [q.ln((x, 20), (x, 74), c=GREY, w=3) for x in (0, 220)]; [q.ln((x, 4), (x + s * 9, 20), (x, 36), close=True, fill=LB, c=BLUE) for x, s in ((4, -1), (216, 1))]; q.ln((8, 20), (212, 20), c=RED, d="5 4"); q.tx(110, 12, f"loss {n(v.L_)} dB", z=12, c=RED); q.tx(110, 38, f"{v.d_} km, {v.f} GHz", z=12); q.tx(-10, 8, f"{v.a} dBi", "e", z=12); q.tx(230, 8, f"{v.b} dBi", "s", z=12); q.tx(-10, 62, f"{v.P_} dBm", "e", z=12); q.tx(230, 62, "P_r = ?", "s", z=12); return q
@d("hom")
def _(v): q = Q("From the tap to the TV set"); box(q, 0, 0, 74, 38, f"tap\n{v.L_} dBmV", LG, GREY); q.ln((74, 19), (150, 19)); q.tx(112, 12, f"{v.l} m", z=12); box(q, 150, 0, 76, 38, f"{v.n_}-way\n−{n(v.s)} dB", LY, ORANGE); q.ar((226, 19), (256, 19)); box(q, 256, 0, 56, 38, "TV\n?", "#dff0e0", GREEN); return q
@d("cnc")
def _(v):
    q = Q("Cascade of amplifiers"); m = min(v.n_, 4); q.tx(-28, 4, f"{v.L_} dBmV" if v.k else "", "e", z=12); q.ln((-22, 0), (0, 0)); x = 0
    for i in range(m):
        if i == m - 1 and v.n_ > m: q.tx(x + 6, 4, "…"); x += 18
        q.ln((x, -16), (x, 16), (x + 26, 0), close=True, fill=LB, c=BLUE); q.ln((x + 26, 0), (x + 44, 0)); x += 44
    q.tx(x / 2 - 10, 38, f"{v.n_} amplifiers" + (f", NF = {v.NF} dB each" if v.k else f", CTB = {v.ct} dB each"), z=12, c="#555"); return q
@d("ipt")
def _(v): q = Q("IPTV"); box(q, 0, 20, 62, 36, "source"); box(q, 122, 20, 62, 36, "network", LG, GREY); q.ar((62, 38), (122, 38), c=RED, w=2.4); q.tx(92, 30, "?", c=RED); [(q.rc(232, 26 * i, 26, 18, "#dff0e0", GREEN, 1.2), q.ln((184, 38), (232, 26 * i + 9), c=BLUE, w=1.2)) for i in range(4)]; q.tx(266, 44, f"{v.V:,} viewers", "s", z=12); q.tx(92, 78, f"{v.C_} channels, {v.b} Mbps", z=12, c="#555"); return q
@d("sfd", "pdn")
def _(v):
    s = hasattr(v, "L_")
    if not s and not v.k: return None
    q = Q("Exposure near an antenna"); mast(q, 0, 100, 100); [q.ci(0, 4 + 10 * i, 5, "#fff", BLUE) for i in range(3)]; q.ar((10, 14), (150, 14), c=ORANGE); q.ci(164, 12, 8, LY, ORANGE); q.ln((164, 20), (164, 46), c=ORANGE); q.dim((8, 60), (164, 60), "R = ?" if s else f"{v.R} m"); q.tx(-14, 16, f"{v.P_} kW ERP", "e", z=12); q.tx(180, 20, f"{v.L_[1]} W/m²" if s else "S = ?", "s", RED, 12); return q
@d("rod")
def _(v): 
    q = Q("Ground rods"); m = 1 if v.k else min(v.n_, 6); q.ln((-20, 0), (40 * m + 10, 0), w=2); [q.ln((20 + 40 * i, -8), (20 + 40 * i, 70), c=ORANGE, w=4) for i in range(m)]; m > 1 and q.ln((20, -8), (20 + 40 * (m - 1), -8)); 
    if v.k: q.dim((36, 0), (36, 70), f"{n(v.L_)} m", 8); q.tx(100, 60, f"soil: {v.p} Ω·m", "s", z=12, c="#555")
    else: q.tx(40 * m + 16, 40, f"{v.n_} rods, {n(v.R)} Ω each", "s", z=12)
    return q
@d("cpe")
def _(v): q = Q("Filter capacitor"); q.ln((0, 0), (110, 0)); q.cap((30, 0), (30, 70), f"{v.C_} μF", "l"); q.res((110, 0), (110, 70), "" if v.k else f"{n(v.R)} MΩ", "r"); q.ln((0, 70), (110, 70)); q.dot(30, 0); q.dot(30, 70); q.tx(66, 40, f"{v.V} kV" if v.k else "bleeder", "s" if v.k else "m", RED if v.k else "#555", 12); return q

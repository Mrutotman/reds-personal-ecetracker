"""Problem diagrams for Data Communications (see qfig.py)."""
from qfig import *
DRAW = {}
def d(f): DRAW[f.__name__] = f; return f
def pc(q, x, y, t=None, r=0): q.rc(x - 14, y - 11, 28, 19, LB, BLUE, r=3); q.ln((x - 8, y + 13), (x + 8, y + 13), c=BLUE, w=2.4); t and q.tx(x, y + 30, t, z=12)
def cells(q, x, y, parts, h=28):
    """Row of boxes: (text, width, fill, label under)."""
    for t, w, f, l in parts: q.rc(x, y, w, h, f, "#555", 1.2); t and q.tx(x + w / 2, y + h / 2 + 4.5, t, z=12); l and q.tx(x + w / 2, y + h + 15, l, z=11, c="#555"); x += w
    return x
ring = lambda n, r: [(r * math.sin(2 * math.pi * i / n), -r * math.cos(2 * math.pi * i / n)) for i in range(n)]
def bitrow(q, x, y, s, w=24, top=None, fill="#fff"):
    for i, b in enumerate(s): q.rc(x + i * w, y, w, 26, fill[i] if isinstance(fill, list) else fill, "#555", 1.1); b.strip() and q.tx(x + i * w + w / 2, y + 17.5, b); top and q.tx(x + i * w + w / 2, y - 6, str(top[i]), z=11, c="#666")

def meshf(n, extra=False):
    if n > 10: return None
    q = Q("Fully meshed stations"); P = ring(n, 66)
    for i in range(n):
        for j in range(i): q.ln(P[i], P[j], c=GREY, w=1)
    [q.ci(x, y, 8, LB, BLUE) for x, y in P]
    if extra: q.ci(130, 0, 8, LR, RED, d="3 2"); q.tx(130, 26, "new station", z=12, c=RED)
    return q
@d
def mesh(v): return meshf(v.n)
@d
def addn(v): return meshf(v.n, True)
def link(a, b, over, under, w=190):
    q = Q("Link between two stations"); pc(q, 0, 0, a); pc(q, w, 0, b); q.ln((14, 0), (w - 14, 0), c=ORANGE, w=2.6); q.tx(w / 2, -10, over); q.tx(w / 2, 20, under, z=12, c="#555"); return q
@d
def tpro(v): return link("A", "B", f"{v.d} km", f"v = {v.v0}×10⁸ m/s")
@d
def ttot(v): return link("A", "B", f"{v.d} km, {v.R} Mbps", f"packet: {v.s} bytes", 210)
@d
def ttim(v): return link("source", "destination", v.RR, f"{v.s} {v.un}")
@d
def topid(v):
    q = Q("Network layout"); k = v.a
    if k == "Star": P = ring(6, 60); [q.ln((0, 0), p, c="#555") for p in P]; [q.ci(*p, 8, LB, BLUE) for p in P]; q.rc(-13, -10, 26, 20, LY, ORANGE, r=3)
    elif k == "Ring": P = ring(6, 56); q.ln(*P, c="#555", close=True); [q.ci(*p, 8, LB, BLUE) for p in P]
    elif k == "Mesh": return meshf(6)
    elif k == "Bus": q.ln((0, 0), (230, 0), c=ORANGE, w=4); [q.rc(x, -6, 6, 12, INK, INK, 0) for x in (-4, 228)]; [(q.ln((x, 0), (x, 28 * s), c="#555"), q.ci(x, 36 * s, 8, LB, BLUE)) for x, s in ((30, -1), (75, 1), (115, -1), (155, 1), (200, -1))]
    else:
        q.ln((0, 0), (240, 0), c=ORANGE, w=4)
        for x in (40, 120, 200): q.ln((x, 0), (x, 30), c="#555"); [(q.ln((x, 36), (x + dx, 72), c="#555"), q.ci(x + dx, 78, 7, LB, BLUE)) for dx in (-24, 0, 24)]; q.rc(x - 11, 28, 22, 16, LY, ORANGE, r=3)
    return q
@d
def rdc(v): q = Q("Local loop"); pc(q, 0, 0, "telephone"); q.rc(196, -16, 60, 34, LY, ORANGE, r=4); q.tx(226, 5, "office", z=12); [q.ln((14, y), (196, y), c=ORANGE, w=1.8) for y in (-6, 6)]; q.tx(105, -14, f"{v.g} gauge, {n(v.m)} miles"); return q
@d
def lvl(v):
    q = Q("Levels along a circuit"); q.tx(-6, 4, f"{n(v.p)} dBm", "e"); q.ar((0, 0), (20, 0)); x = q.bk(20, 0, f"−{n(v.a)} dB", True); q.ar((x, 0), (x + 20, 0)); q.ln((x + 20, -20), (x + 20, 20), (x + 58, 0), close=True, fill=LB, c=BLUE); q.tx(x + 36, -26, f"+{v.g} dB"); x += 58; q.ar((x, 0), (x + 20, 0)); x = q.bk(x + 20, 0, f"−{v.b} dB", True); q.ar((x, 0), (x + 22, 0)); q.tx(x + 27, 4, "?", "s", b=True); return q
@d
def echod(v): q = Q("Echo path"); pc(q, 0, 0, "talker"); q.rc(196, -18, 40, 36, LY, ORANGE, r=4); q.tx(216, 4, "hybrid", z=11); q.ar((20, -7), (194, -7), c=BLUE, w=1.8); q.ar((194, 9), (20, 9), c=RED, w=1.8, d="6 4"); q.tx(107, -14, f"{v.d} km"); q.tx(107, 26, "echo", c=RED); return q
@d
def hdx(v):
    q = Q("Half-duplex time line"); x = cells(q, 0, 0, [("block", 96, LB, "t_{block}"), ("", 18, "#fff", "t_p"), ("turn", 40, LG, "t_{ta}"), ("ACK", 40, LR, "t_{ACK}"), ("", 18, "#fff", "t_p"), ("turn", 40, LG, "t_{ta}")]); q.dim((0, -10), (x, -10), "", 1); q.tx(x / 2, -16, "time for one block"); return q
@d
def snl(v):
    q = Q("Signal and noise levels"); s, m = v.s, v.nd; t = lambda y: -(y + 90) * 1.35; q.ar((0, 4), (0, t(4)), c="#555", w=1.2); [(q.ln((-4, t(y)), (4, t(y)), w=1), q.tx(-9, t(y) + 4, n(y), "e", z=11)) for y in (0, -30, -60, -90)]; q.tx(0, t(4) - 6, "dBm", z=11); q.ln((0, t(s)), (110, t(s)), c=BLUE, w=2.4); q.tx(116, t(s) + 4, f"signal {n(s)} dBm", "s", BLUE); q.ln((0, t(m)), (110, t(m)), c=RED, w=2.4); q.tx(116, t(m) + 4, f"noise {v.n0} dBrnc", "s", RED); q.ar((60, t(m) - 2), (60, t(s) + 2), c="#444", both=True, w=1.2); q.tx(67, (t(s) + t(m)) / 2 + 4, "S/N = ?", "s"); return q
@d
def hamp(v): q = Q("Received Hamming word"); bitrow(q, 0, 0, v.t, 34, range(1, 8), [LY if i in (1, 2, 4) else "#fff" for i in range(1, 8)]); q.tx(119, 44, "shaded: check bits", z=11, c="#666"); return q
@d
def hame(v): q = Q("Positions of a Hamming word"); s = [" "] * 7; [s.__setitem__(i, b) for i, b in zip((2, 4, 5, 6), v.d)]; s[0], s[1], s[3] = "?", "?", "?"; bitrow(q, 0, 0, s, 34, range(1, 8), [LY if i in (1, 2, 4) else "#fff" for i in range(1, 8)]); return q
@d
def lrcq(v):
    q = Q("Characters written one below the other")
    for k, (c, x) in enumerate(zip(v.w, v.v)): bitrow(q, 0, 27 * k, format(x, "07b"), 26); q.tx(-10, 27 * k + 18, c, "e", b=True)
    bitrow(q, 0, 86, "???????", 26, fill=LY); q.tx(-10, 104, "LRC", "e", b=True); return q
@d
def aeff(v): return frame(v.d, v.p, v.s)
@d
def acps(v): return frame(v.d, v.p, v.s)
def frame(b, p, s): q = Q("Asynchronous character frame"); cells(q, 0, 0, [("start", 42, LR, "1"), ("data", 26 * min(b, 6), LB, str(b))] + ([("parity", 48, LY, "1")] if p else []) + [("stop", 42 if s == 1 else 60, LG, n(s))]); return q
def mux(q, ins, out, name="MUX", inn=""):
    q.ln((60, -54), (100, -34), (100, 34), (60, 54), close=True, fill=LB, c=BLUE); q.tx(80, 4, name, z=12, b=True)
    for y in (-40, -20, 40): q.ar((0, y), (60, y))
    q.tx(26, 14, "⋮", z=16); q.tx(-6, 4, ins, "e", z=12); q.ar((100, 0), (190, 0), c=ORANGE, w=2.6); q.tx(146, -10, out); return q
@d
def tdmr(v): return mux(Q("Time-division multiplexer"), f"{v.n} × {n(v.R)} kbps", "? kbps")
@d
def tfrm(v): return mux(Q("PCM multiplexer"), f"{v.n} channels", "? Mbps")
@d
def smux(v): return mux(Q("Statistical multiplexer"), f"? × {v.R} bps", f"{n(v.L_)} kbps", "STAT")
@d
def nmar(v):
    q = Q("RS-232 levels"); s = 48 / v.V; q.ar((0, 62), (0, -62), c="#555", w=1.2); q.rc(6, -3 * s, 120, 6 * s, LG, GREY, 0); q.tx(66, 4, "not defined", z=11, c="#666")
    for y, t in ((v.V, f"+{v.V} V driver"), (-v.V, f"−{v.V} V driver")): q.ln((0, -y * s), (126, -y * s), c=BLUE, w=2.2); q.tx(132, -y * s + 4, t, "s", BLUE)
    [q.tx(-8, -y * s + 4, n(y), "e", z=11) for y in (3, -3)]; return q
@d
def rslv(v): q = Q("RS-232 receiver"); q.tx(-6, 4, f"{n(v.V)} V", "e", RED); q.ar((0, 0), (50, 0)); q.ln((50, -24), (50, 24), (96, 0), close=True, fill=LB, c=BLUE); q.ar((96, 0), (136, 0)); q.tx(142, 4, "?", "s", b=True); return q
@d
def xorc(v):
    q = Q("XOR gate"); q.ar((0, -10), (62, -10)); q.ar((0, 10), (62, 10)); q.ln(*[(52 + 9 * math.sin(math.pi * i / 12), -22 + 44 * i / 12) for i in range(13)]); q.ln(*[(58 + 9 * math.sin(math.pi * i / 12), -22 + 44 * i / 12) for i in range(13)], (80, 21), (96, 12), (106, 0), (96, -12), (80, -21), close=True, fill=LB, c=BLUE); q.ar((106, 0), (142, 0)); q.tx(-6, -6, f"{'plaintext' if v.e else 'ciphertext'}  {v.a}", "e", z=12); q.tx(-6, 15, f"key  {v.k}", "e", z=12); q.tx(148, 4, "?", "s", b=True); return q
def dh(v, mine): q = Q("Diffie-Hellman exchange"); q.rc(0, 0, 92, 58, LB, BLUE, r=5); q.rc(204, 0, 92, 58, LR, RED, r=5); q.tx(46, 22, mine); q.tx(46, 44, f"secret a = {v.a}", z=12); q.tx(250, 22, "other side"); q.tx(250, 44, "secret b", z=12); q.ar((92, 18), (204, 18), c=BLUE); q.tx(148, 11, "A" + (" = ?" if mine == "Ana" else "")); q.ar((204, 42), (92, 42), c=RED); q.tx(148, 58, "B" + ("" if mine == "Ana" else f" = {v.B}")); q.tx(148, 84, f"public: p = {v.p}, g = {v.g}", z=12, c="#555"); return q
@d
def dhA(v): return dh(v, "Ana")
@d
def dhK(v): return dh(v, "you")
@d
def trn(v):
    q = Q("Letters written in rows"); [bitrow(q, 0, 26 * i, w, 28, range(1, 5) if i == 0 else None) for i, w in enumerate(v.rows)]; return q
@d
def ence(v): q = Q("Encapsulated data"); D = 110; cells(q, 0, 0, [("Eth", 40, LG, "14"), ("IP", 38, LY, "20"), ("TCP" if v.t else "UDP", 42, LR, "20" if v.t else "8"), ("data", D, LB, f"{v.d} bytes"), ("FCS", 36, LG, "4")]); return q
@d
def netq(v): return pre(v.p, "32 bits")
@d
def hosts(v): return pre(v.p, "32 bits")
def pre(p, t): q = Q("Network and host parts of an address"); w = 256; a = max(min(w * p / 32, w - 50), 60); q.rc(0, 0, a, 28, LB, BLUE); q.rc(a, 0, w - a, 28, LY, ORANGE); q.tx(a / 2, 19, f"network: {p} bits", z=12); q.tx((a + w) / 2, 19, "host", z=12); q.dim((0, 40), (w, 40), t); return q
@d
def subn(v): q = Q("Borrowed bits"); a, b, w = 110, 62, 256; q.rc(0, 0, a, 28, LB, BLUE); q.rc(a, 0, b, 28, LR, RED); q.rc(a + b, 0, w - a - b, 28, LY, ORANGE); q.tx(a / 2, 19, "network", z=12); q.tx(a + b / 2, 19, "subnet", z=12); q.tx((a + b + w) / 2, 19, "host", z=12); q.dim((0, 40), (a, 40), f"{v.p} bits"); q.dim((0, 68), (a + b, 68), f"{v.q} bits"); return q
def tl(a, b, frm, tp, W=1):
    """Frame/ACK time diagram between two stations."""
    q = Q("Frames and acknowledgments in time"); X = 170; q.ln((0, 0), (0, 118), c="#555"); q.ln((X, 0), (X, 118), c="#555"); q.tx(0, -8, a); q.tx(X, -8, b)
    for i in range(W): y = 6 + 26 * i; q.ln((0, y), (X, y + 34), (X, y + 56), (0, y + 22), close=True, fill=LB, c=BLUE, w=1.2)
    q.tx(X / 2, 136, frm, z=12); q.ar((X, 64), (0, 98), c=RED); q.tx(X / 2 + 8, 100, "ACK", c=RED, z=12); q.dim((X + 14, 6), (X + 14, 40), tp); q.dim((-14, 6), (-14, 28), "t_f", -10); return q
@d
def sawu(v): return tl("A", "B", f"{v.n} bits, {n(v.R)} kbps", f"t_p = {v.tp} ms")
@d
def winn(v): return tl("A", "B", "frames", f"t_p = {v.tp} ms", 2)
def ctl(bits, lab=True):
    q = Q("SDLC control field"); bitrow(q, 0, 0, bits, 30, [f"b_{i}" for i in range(8)]); return q
@d
def ctlI(v): q = ctl("????????"); q.dim((0, 38), (90, 38), "n_r"); q.dim((92, 38), (118, 38), "P"); q.dim((120, 38), (210, 38), "n_s"); return q
@d
def ctlR(v): return ctl(v.w)
@d
def nrzi(v): q = Q("Data bits and an empty time line"); bitrow(q, 0, 0, v.d, 28); [q.ln((28 * i, 30), (28 * i, 78), c=GREY, w=.8, d="2 3") for i in range(9)]; q.tx(-8, 18, "data", "e"); q.tx(-8, 46, "1", "e", z=11); q.tx(-8, 76, "0", "e", z=11); q.ln((-4, 42), (0, 42), c=BLUE, w=2.4); q.ar((226, 86), (252, 86), c="#555", w=1.1); q.tx(258, 90, "t", "s", z=12); return q
@d
def lminq(v): q = Q("Stations at the ends of a cable"); q.ln((0, 0), (210, 0), c=ORANGE, w=4); [q.rc(x, -6, 6, 12, INK, INK, 0) for x in (-4, 208)]; [(q.ln((x, 0), (x, 26), c="#555"), pc(q, x, 38, t)) for x, t in ((10, "A"), (200, "B"))]; q.dim((0, -16), (210, -16), "", 1); q.tx(105, -22, f"{v.d} m"); q.tx(105, 24, f"{v.R} Mbps"); return q
@d
def cdom(v): q = Q("Central device with computers"); P = ring(8, 62); [q.ln((0, 0), p, c="#555") for p in P]; [q.ci(*p, 8, LB, BLUE) for p in P]; q.rc(-26, -13, 52, 26, LY, ORANGE, r=4); q.tx(0, 4.5, "switch" if v.k else "hub", z=12); q.tx(86, 4, f"{v.b} computers", "s", z=12); return q
@d
def tokn(v): q = Q("Token ring"); q.ci(0, 0, 54, "none", "#555", 2); [q.ci(x, y, 9, LB, BLUE) for x, y in ring(8, 54)]; q.rc(28, -52, 40, 18, LR, RED, r=4); q.tx(48, -39, "token", z=11); q.tx(78, 4, f"{v.n} stations", "s"); return q
def ethf(d_, n_=None): q = Q("Ethernet frame"); cells(q, 0, 0, [("pre", 36, LG, "8"), ("header", 54, LY, "14"), ("data" if n_ is None else n_, 120, LB, d_), ("FCS", 40, LG, "4")]); return q
@d
def ftim(v): q = ethf("", ""); q.e = q.e; q.dim((36, 52), (250, 52), f"{v.F} bytes"); return q
@d
def padq(v): return ethf(f"{v.D} data + ? padding", "data + pad")
@d
def ethe(v): return ethf(f"{v.D} bytes")
@d
def msw(v):
    q = Q("Store-and-forward path"); m = v.k + 1; X = [i * min(62, 250 / v.k) for i in range(m)]; [q.ln((X[i], 0), (X[i + 1], 0), c=ORANGE, w=2.4) for i in range(v.k)]
    for i, x in enumerate(X): (pc(q, x, 0, "A" if i == 0 else "B") if i in (0, v.k) else q.ci(x, 0, 11, LY, ORANGE))
    q.tx(X[-1] / 2, -22, f"{v.k} links of {v.R} Mbps"); return q
@d
def cells_(v): return None
DRAW.pop("cells_")
def cl(v):
    q = Q("Message cut into ATM cells"); q.rc(0, 0, 200, 24, LB, BLUE); q.tx(100, 17, f"{v.s}-byte message", z=12)
    for i in range(3): x = i * 72; q.ln((x + 8, 24), (x + 20, 44), c=GREY, w=1, d="3 3"); q.rc(x, 44, 14, 24, LR, RED, 1.2); q.rc(x + 14, 44, 46, 24, LB, BLUE, 1.2); q.tx(x + 7, 60, "5", z=11); q.tx(x + 37, 60, "48", z=11)
    q.tx(222, 62, "…", "s"); return q
DRAW["cells"] = cl
@d
def dmt(v):
    q = Q("DMT tones"); q.ar((0, 0), (240, 0), c="#555", w=1.1); q.tx(245, 4, "f", "s"); [q.ln(*[(20 + i * 17 + 17 * k / 10, -34 * math.sin(math.pi * k / 10)) for k in range(11)], c=BLUE, w=1.6, fill=LB) for i in range(12)]; q.tx(122, -44, f"{v.n} tones, {v.b} bits each"); return q
@d
def fdma(v):
    q = Q("Band divided into channels"); q.rc(0, 0, 24, 40, LG, GREY); q.rc(226, 0, 24, 40, LG, GREY); [q.rc(24 + i * 22, 0, 22, 40, LB, BLUE, 1) for i in range(4)]; q.tx(125, 25, "· · ·"); [q.rc(138 + i * 22, 0, 22, 40, LB, BLUE, 1) for i in range(4)]; q.dim((0, 54), (250, 54), f"{n(v.B)} MHz"); q.tx(35 + 22, -8, f"{n(v.w)} kHz each", "s", z=12); v.g and q.tx(12, -8, "guard", z=11, c="#666"); return q
@d
def tdma(v):
    q = Q("Carriers divided into time slots"); m = min(v.m, 8); W = 200 / m
    for c in range(3): [q.rc(i * W, c * 26, W, 22, LB if (i + c) % 2 else "#fff", BLUE, 1) for i in range(m)]
    q.tx(100, 94, "⋮", z=15); q.tx(100, -8, f"{v.m} time slots"); q.dim((212, 0), (212, 22), f"{v.w} kHz"); return q
@d
def tdef(v): q = Q("Time slot"); cells(q, 0, 0, [("", 34, LG, ""), ("data", 78, LB, f"{v.b}"), ("sync", 44, LG, ""), ("data", 78, LB, ""), ("", 34, LG, "")]) if 0 else cells(q, 0, 0, [("overhead", 80, LG, n(v.o)), ("data", 150, LB, f"{v.b} bits")]); q.tx(115, -8, f"one of {v.m} slots", z=12); return q
@d
def orth(v):
    q = Q("Signals of two users and their sum"); w = 34
    for k, (y, t, c, s) in enumerate(((W4_(v.a), "code 1", BLUE, 9), (W4_(v.b), "code 2", RED, 9), (v.y, "received", GREEN, 9))):
        Y = k * 52; q.ln((0, Y), (4 * w, Y), c=GREY, w=.9); P = []
        for i, z in enumerate(y): P += [(i * w, Y - z * s), ((i + 1) * w, Y - z * s)]
        q.ln(*P, c=c, w=2.2); q.tx(-8, Y + 4, t, "e", c, 12)
    return q
W4_ = lambda i: [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)][i]
@d
def csec(v):
    q = Q("Cell with three sectors"); H = [(58 * math.cos(math.pi / 3 * i), 58 * math.sin(math.pi / 3 * i)) for i in range(6)]; q.ln(*H, close=True, fill=LB, c=BLUE); [q.ln((0, 0), (50 * math.cos(math.radians(a)), 50 * math.sin(math.radians(a))), c=BLUE, w=1.4, d="5 4") for a in (30, 150, 270)]; q.ci(0, 0, 5, RED, RED); [q.tx(34 * math.cos(math.radians(a)), 34 * math.sin(math.radians(a)) + 5, t) for a, t in ((90, "1"), (210, "2"), (330, "3"))]; return q
@d
def wdm(v): q = Q("Wavelength channels"); q.ar((0, 0), (230, 0), c="#555", w=1.1); q.tx(235, 4, "λ" if v.k else "f", "s"); [q.ar((30 + 42 * i, 0), (30 + 42 * i, -46), c=c, w=2.4) for i, c in enumerate((BLUE, GREEN, ORANGE, RED, BLUE))]; q.dim((72, 14), (114, 14), "?"); q.tx(114, -58, f"near {v.l} nm"); return q
@d
def wcap(v): q = mux(Q("WDM link"), f"{v.n} × {n(v.R)} Gbps", "one fiber", "WDM"); return q

"""Problem diagrams for Transmission Media and Antennas (see qfig.py)."""
import cmath
from qfig import *
from em_draw import line, iface, twow as _two
DRAW = {}
def d(*names):
    def g(f): [DRAW.__setitem__(k, f) for k in names]; return f
    return g
def ant(q, x, y, s=1, h=34): q.ln((x, y), (x, y - h), w=2.2); [q.ln((x, y - h + 12), (x + e * 11, y - h - 2), w=2) for e in (1, -1)]; [q.ln(*[(x + e * (16 + 7 * k) + e * 5 * math.cos(a / 5) - e * 5, y - h + 2 + 11 * math.sin(a / 5) * (1 + .4 * k)) for a in range(-5, 6)], c=BLUE, w=1.3) for k in range(2) for e in ((s,) if s else (1, -1))]
def dishp(q, x, y, s=1, h=30, c=BLUE): q.ln(*[(x + s * (k / 10) ** 2 * h * .45, y + k * h / 10) for k in range(-10, 11)], c=c, w=2.6); q.ln((x, y), (x + s * h * .55, y), w=1.4); q.dot(x + s * h * .55, y, RED, 3)
def earth(q, a, b, y): q.ln((a, y), (b, y), c="#7a6a4f", w=2); [q.ln((x, y), (x - 6, y + 6), c="#7a6a4f", w=.9) for x in range(int(a) + 8, int(b), 14)]

# ---- M1
@d("z0lc")
def _(v): q = Q("Short piece of line"); q.ind((0, 0), (90, 0), f"{n(v.Lu)} μH/m"); q.ln((90, 0), (150, 0)); q.cap((110, 0), (110, 60), f"{n(v.Cp)} pF/m", "r"); q.ln((0, 60), (150, 60)); [q.term(x, y) for x in (0, 150) for y in (0, 60)]; return q
@d("z0c")
def _(v):
    q = Q("Coaxial cable cross-section"); R = 58; r = max(R * v.d / v.D, 9); q.ci(0, 0, R, LY, BLUE, 4); q.ci(0, 0, r, "#e9b872", ORANGE); q.dim((-R, R + 16), (R, R + 16), f"D = {n(v.D)} mm"); q.ln((r * .7, -r * .7), (76, -44), c=GREY, w=1); q.tx(80, -40, f"d = {n(v.d)} mm", "s"); q.ln((R * .75, 6), (76, 6), c=GREY, w=1); q.tx(80, 10, f"ε_r = {n(v.e)}", "s"); return q
@d("z0t")
def _(v): q = Q("Open-wire line"); [q.ci(x, 0, 10, "#e9b872", ORANGE) for x in (0, 170)]; q.dim((0, 24), (170, 24), f"D = {v.D} mm"); q.ln((4, -8), (18, -24), c=GREY, w=1); q.tx(22, -24, f"radius {n(v.rr)} mm", "s"); return q
@d("mstr")
def _(v): q = Q("Microstrip cross-section"); q.rc(0, 0, 190, 34, LY, GREY, 1); q.rc(0, 34, 190, 6, "#e9b872", ORANGE, 1); q.rc(62, -7, 66, 7, "#e9b872", ORANGE, 1); q.dim((62, -18), (128, -18), "", 1); q.tx(95, -25, f"w = {n(v.w)} mm"); q.dim((202, 0), (202, 34), f"h = {n(v.h)} mm"); q.tx(95, 22, f"ε_r = {n(v.e)}"); q.tx(-7, 2, f"t = {n(v.t)} mm", "e", z=12); return q
@d("attn")
def _(v): q = Q("Transmitter, cable and antenna"); q.rc(0, -16, 76, 32, LB, BLUE, r=4); q.tx(38, 5, f"{v.P} W"); q.ln((76, 0), (226, 0), c=ORANGE, w=4); q.tx(151, -11, f"{v.l} m"); q.tx(151, 21, f"{n(v.a)} dB per 100 m", z=12); ant(q, 232, 0, 0); q.ln((226, 0), (232, 0)); return q
@d("tdl")
def _(v): return line(f"V_f = {n(v.vf)}", None, f"{v.l} m")
# ---- M2
@d("gma")
def _(v): return line(f"Z_0 = {v.Z0} Ω", f"{v.ZL} Ω")
@d("gcx")
def _(v): return line(f"Z_0 = {v.Z0} Ω", f"{n(v.ZL)} Ω")
@d("lam8")
def _(v): return line(f"Z_0 = {v.Z0} Ω", f"{v.ZL} Ω", {45: "λ/8", 60: "λ/6", 30: "λ/12", 135: "3λ/8", 120: "λ/3"}[v.t], "Z_{in} →")
@d("qwi")
def _(v): return line(f"Z_0 = {v.Z0} Ω", f"{v.ZL} Ω", "λ/4" if v.q else "λ/2", "Z_{in} →")
@d("stx")
def _(v): q = line(f"Z_0 = {v.Z0} Ω", "short" if v.s else None, f"{n(v.l)}λ", "X = ? →"); v.s or q.tx(200, 29, "open", "s"); return q
@d("qsec")
def _(v):
    q = Q("Quarter-wave section"); [q.ln((0, y), (105, y), c=ORANGE, w=2.4) for y in (0, 50)]; [q.ln((105, y), (205, y), c=RED, w=5) for y in (0, 50)]; q.tx(50, 30, f"{v.a} Ω line"); q.tx(155, 30, "Z_Q = ?" if v.k else "Z_Q", c=RED); q.dim((105, 66), (205, 66), "λ/4"); q.ln((205, 0), (227, 0), (227, 10)); q.rc(217, 10, 20, 30, LB, BLUE, r=3); q.ln((227, 40), (227, 50), (205, 50)); q.tx(243, 30, f"{n(v.b)} Ω", "s"); return q
@d("tdr")
def _(v): q = Q("TDR and a damaged cable"); q.rc(0, -20, 54, 40, LB, BLUE, r=4); q.tx(27, 5, "TDR"); q.ln((54, 0), (210, 0), c=ORANGE, w=4); q.tx(218, 7, "✕", c=RED, z=20); q.ar((66, -14), (196, -14), c=BLUE); q.ar((196, 14), (66, 14), c=RED, d="6 4"); q.tx(131, 30, f"echo after {n(v.t)} μs", z=12, c=RED); q.dim((54, 44), (212, 44), "d = ?"); return q
@d("swv")
def _(v):
    q = Q("Voltage along a line"); g = (v.a - v.b) / (v.a + v.b); f = lambda x: math.sqrt(1 + g * g + 2 * g * math.cos(x)) / (1 + g); H = 62; q.ar((-4, 0), (232, 0), c="#555", w=1.1); q.ar((0, 6), (0, -84), c="#555", w=1.1); q.cv(f, 0, 12.6, lambda x: x * 17, lambda y: -H * y); q.ln((0, -H * v.b / v.a), (214, -H * v.b / v.a), c=GREY, w=1, d="4 3"); q.ln((0, -H), (214, -H), c=GREY, w=1, d="4 3"); q.tx(-7, -H + 4, f"{v.a} V", "e"); q.tx(-7, -H * v.b / v.a + 4, f"{v.b} V", "e"); q.tx(110, 18, "distance along the line", z=12, c="#666"); return q
@d("prf", "spw")
def _(v): q = line("", "load"); f = f"{v.f} W" if hasattr(v, "f") else f"{v.P} W"; q.ar((20, 16), (120, 16), c=BLUE, w=2); q.tx(126, 20, f, "s", BLUE); q.ar((120, 36), (20, 36), c=RED, w=2, d="6 4"); q.tx(126, 40, f"{v.q} W" if hasattr(v, "q") else f"SWR {n(v.s)}", "s", RED); return q
# ---- M3: Smith chart
def smith(q, R=88):
    q.ci(0, 0, R, "#fff", "#555", 1.4); q.ln((-R, 0), (R, 0), c="#888", w=1)
    for r in (.5, 1, 2): q.ci(R * r / (r + 1), 0, R / (r + 1), "none", "#b9c4d2" if r != 1 else BLUE, 1 if r != 1 else 1.4)
    for x in (.5, 1, 2):
        for s in (1, -1):
            P = [(1j * s * x + t - 1) / (1j * s * x + t + 1) for t in [math.tan(i / 24 * math.pi / 2 * .985) for i in range(25)]]; q.ln(*[(R * z.real, -R * z.imag) for z in P], c="#b9c4d2", w=1)
    return R
def pt(q, g, t, c=RED, R=88): x, y = R * g.real, -R * g.imag; q.dot(x, y, c, 4.2); q.tx(x + (8 if x > -20 else -8), y - 7, t, "s" if x > -20 else "e", c, b=True, bg=True)
G = lambda z: (z - 1) / (z + 1)
@d("gsm", "admt")
def _(v): q = Q("Smith chart with the load"); smith(q); pt(q, G(v.z), "z"); return q
@d("movz", "vmx")
def _(v): q = Q("Smith chart with the load and its SWR circle"); R = smith(q); g = G(v.z); m = abs(g) * R; q.ci(0, 0, m, "none", ORANGE, 1.5, "5 4"); pt(q, g, "z"); a = cmath.phase(g); P = [(m * 1 * math.cos(a - t / 12), -m * math.sin(a - t / 12)) for t in range(3, 12)]; q.ar(*P, c=ORANGE, w=2.2); q.tx(0, R + 18, "arrow: toward the generator", z=11, c="#666"); return q
@d("ztog")
def _(v): q = Q("Smith chart with a reflection coefficient"); R = smith(q); g = v.g; q.ar((0, 0), (R * g.real, -R * g.imag), c=RED, w=2); pt(q, g, "Γ"); return q
@d("rmx")
def _(v): q = Q("Smith chart with the SWR circle"); R = smith(q); m = (v.s - 1) / (v.s + 1) * R; q.ci(0, 0, m, "none", ORANGE, 1.8, "5 4"); q.dot(m if v.k else -m, 0, RED, 4.2); q.tx(0, R + 18, f"SWR = {n(v.s)}", c=ORANGE); return q
@d("chr_")
def _(v): q = Q("Smith chart"); smith(q); return q
@d("stubl")
def _(v): q = Q("Shorted stub on a line"); [q.ln((0, y), (190, y), c=ORANGE, w=3) for y in (0, 40)]; [q.ln((x, 40 if x == 110 else 0), (x, 100), c=RED, w=3) for x in (110, 140)]; q.ln((110, 100), (140, 100), c=RED, w=3); q.tx(150, 104, "shorted", "s", RED); q.dim((92, 44), (92, 100), "ℓ = ?", -10); q.ln((190, 0), (210, 0), (210, 8)); q.rc(200, 8, 20, 24, LB, BLUE, r=3); q.ln((210, 32), (210, 40), (190, 40)); q.tx(226, 25, "load", "s"); q.tx(60, 25, f"y = 1 {'+' if v.b > 0 else '−'} j{n(abs(v.b))}"); return q
# ---- M4
def iono(q, W, h, lab): q.rc(-10, -h - 12, W + 20, 14, LB, BLUE, .8); q.tx(W + 16, -h, lab, "s", BLUE, 12); earth(q, -10, W + 10, 0)
@d("mufq")
def _(v):
    q = Q("Sky wave"); h = 74; w = min(h * math.tan(rad(v.t)), 125); iono(q, 2 * w, h, f"f_c = {n(v.f)} MHz"); q.ar((0, 0), (w, -h), c=RED, w=2); q.ar((w, -h), (2 * w, 0), c=RED, w=2); q.ln((w, -h), (w, 0), c=GREY, w=1.1, d="4 3"); a = math.atan(w / h); q.ln(*[(w - 22 * math.sin(a * i / 8), -h + 22 * math.cos(a * i / 8)) for i in range(9)], w=1.1); q.tx(w + 6, -h + 34, f"{v.t}°", "s"); return q
rad = math.radians
@d("skipq")
def _(v): q = Q("Skip distance"); iono(q, 200, 74, f"f_c = {v.fc} MHz"); q.ar((0, 0), (100, -74), c=RED, w=2); q.ar((100, -74), (200, 0), c=RED, w=2); q.tx(46, -52, f"{n(v.f)} MHz", "e", RED); q.dim((0, 18), (200, 18), "skip distance = ?"); q.ln((100, 0), (100, -72), c=GREY, w=1.1, d="4 3"); q.tx(100, -14, f"{v.h} km", z=12, bg=True); return q
@d("virh")
def _(v): q = Q("Ionosonde"); iono(q, 120, 74, "layer"); q.ar((56, 0), (56, -72), c=RED, w=2); q.ar((66, -72), (66, 0), c=BLUE, w=2, d="6 4"); q.tx(74, -30, f"echo after {n(v.t)} ms", "s", BLUE); q.dim((40, 0), (40, -72), "h_v = ?", -10); return q
@d("horz", "twrh")
def _(v):
    q = Q("Two antennas over the curved earth"); f = lambda x: 26 * ((x - 120) / 120) ** 2; q.ln(*[(x, f(x)) for x in range(-14, 255, 6)], c="#7a6a4f", w=2.4); A, B = (f"{v.a} m", f"{v.b} m") if hasattr(v, "a") and getattr(v, "k", True) else (f"{v.A} ft", f"{v.B} ft") if hasattr(v, "A") else ("h_t = ?", f"{v.h} m")
    q.ln((0, f(0)), (0, -34), w=3); q.ln((240, f(240)), (240, -10), w=3); q.ln((0, -34), (240, -10), c=RED, w=1.5, d="6 4"); q.tx(-8, 0, A, "e"); q.tx(249, 12, B, "s"); q.tx(125, -34, "d = ?" if not hasattr(v, "h") else f"{v.d} km", c=RED); return q
@d("fres")
def _(v):
    q = Q("First Fresnel zone"); W = 230; q.ln(*[(W / 2 + W / 2 * math.cos(t / 12 * math.pi / 2), 26 * math.sin(t / 12 * math.pi / 2)) for t in range(48)], c=BLUE, w=1.4, fill=LB, close=True); q.ln((0, 0), (W, 0), c=RED, w=1.4, d="6 4"); [(q.ln((x, 0), (x, 46), w=3)) for x in (0, W)]; earth(q, -10, W + 10, 46); x = W * v.d1 / v.d; r = 26 * math.sqrt(max(0, 1 - ((x - W / 2) / (W / 2)) ** 2)); q.ar((x, 0), (x, -r), c="#444", both=True, w=1.2); q.tx(x + 6, -r - 5, "H_1 = ?", "s"); q.tx(-6, -6, f"{v.f} GHz", "e"); q.dim((0, 66), (W, 66), f"{v.d} km"); return q
@d("dopp")
def _(v): q = Q("Moving car and base station"); q.rc(0, -14, 44, 14, LB, BLUE, r=4); q.rc(9, -24, 25, 11, LB, BLUE, r=4); [q.ci(x, 0, 5, "#444", "#444") for x in (11, 33)]; q.ar((50, -8), (96, -8), c=GREEN, w=2.2); q.tx(73, -16, f"{v.v0} km/h", c=GREEN); earth(q, -10, 235, 6); ant(q, 215, 6, 0, 62); q.tx(150, -46, f"{v.f} MHz"); return q
@d("pdif", "plan")
def _(v):
    q = Q("Direct wave and ground-reflected wave"); W = 220; earth(q, -10, W + 10, 0); q.ln((0, 0), (0, -62), w=3); q.ln((W, 0), (W, -26), w=3); q.ar((0, -62), (W, -26), c=BLUE, w=1.8); x = W * 62 / 88; q.ln((0, -62), (x, 0), c=RED, w=1.8, d="6 4"); q.ar((x, 0), (W, -26), c=RED, w=1.8, d="6 4"); q.tx(-8, -28, f"{n(v.a)} m", "e"); q.tx(W + 8, -10, f"{n(v.b)} m", "s"); q.dim((0, 20), (W, 20), f"{v.d if hasattr(v, 'd') else v.R} km"); q.tx(W / 2, -54, "direct", c=BLUE, z=12); q.tx(50, -10, "reflected", c=RED, z=12); return q
# ---- M5
def hop(a, b, dist, mid="", dish=False, w=200):
    q = Q("Transmitter and receiver"); (dishp(q, 0, 0, 1), dishp(q, w, 0, -1)) if dish else (ant(q, 0, 14), ant(q, w, 14, -1)); q.ar((30, -6), (w - 30, -6), c=RED, w=1.8, d="7 4"); mid and q.tx(w / 2, -15, mid, c=RED); q.tx(0, 46 if dish else 30, a, z=12); q.tx(w, 46 if dish else 30, b, z=12); dist and q.dim((0, 60 if dish else 44), (w, 60 if dish else 44), dist); return q
@d("pden")
def _(v): q = Q("Antenna and a point"); ant(q, 0, 14); q.dot(200, -6, RED, 4); q.tx(200, -16, "𝒫 = ?" if 0 else "? μW/m²", c=RED); q.ln((36, -6), (194, -6), c=GREY, w=1.1, d="5 4"); q.tx(0, 30, f"{v.P} W, gain {n(v.G)}", z=12); q.dim((0, 44), (200, 44), f"{n(v.R)} km"); return q
@d("efld")
def _(v):
    if not v.k: return None
    q = Q("Antenna and a point"); ant(q, 0, 14); q.dot(200, -6, RED, 4); q.tx(200, -16, "E = ?", c=RED); q.ln((36, -6), (194, -6), c=GREY, w=1.1, d="5 4"); q.tx(0, 30, f"{v.P} W, gain {n(v.G)}", z=12); q.dim((0, 44), (200, 44), f"{n(v.R)} km"); return q
@d("invs")
def _(v): q = Q("Two distances from an antenna"); ant(q, 0, 14); s = 200 / v.b; x = max(v.a * s, 44); q.dot(x, 14, BLUE, 4); q.dot(200, 14, RED, 4); q.ln((0, 14), (200, 14), c=GREY, w=1.1); q.dim((0, 32), (x, 32), f"{v.a} km"); q.dim((0, 62), (200, 62), f"{v.b} km"); q.tx(200, 2, "?", b=True, c=RED); q.tx(x, 2, f"{v.p} μW/m²" if v.k else "0 dB", c=BLUE, z=12); return q
@d("frii")
def _(v): return hop(f"{v.P} W, gain {n(v.a)}", f"gain {n(v.b)}", f"{v.R} km", f"{v.f} MHz")
@d("fspl")
def _(v): return hop("", "", f"{n(v.D)} km", f"{v.f} {'GHz' if v.k else 'MHz'}", v.k)
@d("rain")
def _(v): q = hop("", "", f"rain over {v.D} km", "", True); [q.ln((x, -34 + 7 * (i % 2)), (x - 5, -20 + 7 * (i % 2)), c=BLUE, w=1.5) for i, x in enumerate(range(60, 150, 12))]; [q.ci(x, -44, 13, LG, GREY, 1) for x in (84, 102, 120)]; return q
# ---- M6
@d("rxp")
def _(v): return hop(f"{v.P} dBm, {v.G} dB", f"{v.H} dB", f"{v.D} km", f"{v.f} GHz", True)
@d("fmar")
def _(v): return hop("", "", f"{v.D} km", f"{n(v.f)} GHz", True)
@d("kep", "orbv")
def _(v): q = Q("Satellite in orbit"); q.ci(0, 0, 26, LB, BLUE); q.tx(0, 4.5, "earth", z=12); q.ci(0, 0, 70, "none", GREY, 1.4, "5 4"); x, y = 70 * math.cos(.7), -70 * math.sin(.7); q.rc(x - 6, y - 5, 12, 10, LY, ORANGE); q.ln((x - 16, y), (x + 16, y), c=ORANGE, w=3); q.ar((x - 8, y - 12), (x - 34, y - 32), c=GREEN, w=2); q.dim((0, 26), (0, 69), "h" if hasattr(v, "h") or not v.k else "", 8); q.tx(84, 4, f"{str(v.h)} km high" if hasattr(v, "h") else f"period {n(v.P[0])} h", "s"); return q
@d("sdel")
def _(v): q = Q("Satellite above an earth station"); earth(q, -30, 120, 0); dishp(q, 20, -20, 1, 18); q.rc(86, -112, 16, 12, LY, ORANGE); q.ln((74, -106), (114, -106), c=ORANGE, w=3); q.ar((34, -28), (86, -96), c=RED, w=1.8); v.k and q.ar((94, -96), (44, -26), c=BLUE, w=1.8, d="6 4"); q.tx(100, -56, f"{str(v.d)} km", "s"); return q
@d("lookq")
def _(v):
    q = Q("Elevation and azimuth of a satellite")
    if v.k: earth(q, -40, 130, 0); q.dot(0, 0, INK, 4); q.ar((0, 0), (92, -78), c=RED, w=1.8); q.rc(94, -92, 14, 11, LY, ORANGE); q.ln((82, -86), (120, -86), c=ORANGE, w=3); q.ln(*[(32 * math.cos(a / 10), -32 * math.sin(a / 10)) for a in range(8)], w=1.2); q.tx(40, -12, "El = ?", "s"); q.tx(-6, -10, v.n, "e")
    else:
        q.ci(0, 0, 56, "none", GREY, 1.1); [q.tx(66 * math.sin(math.radians(a)), -66 * math.cos(math.radians(a)) + 4.5, t, b=True) for a, t in ((0, "N"), (90, "E"), (180, "S"), (270, "W"))]; q.ar((0, 0), (0, -52), w=1.3); q.dot(0, 0); q.tx(90, 4, f"station {n(v.lon)}° E", "s", z=12); q.tx(90, 24, f"satellite {n(v.s)}° E", "s", z=12)
    return q
def gainch(items):
    q = Q("Gains and losses in a chain"); x = 0
    for t, k in items:
        if k == 2: q.tx(x - 4, 4, t, "e")
        else: q.ar((x, 0), (x + 18, 0)); x = q.bk(x + 18, 0, t, k == 1)
    q.ar((x, 0), (x + 22, 0)); q.tx(x + 27, 4, "?", "s", b=True); return q
@d("seir")
def _(v): return gainch([(f"{v.P} W", 2), (f"−{v.bo} dB", 1), (f"−{n(v.bf)} dB", 1), (f"+{v.G} dB", 0)])
@d("cnov")
def _(v): q = Q("Uplink and downlink"); q.rc(92, -86, 16, 12, LY, ORANGE); q.ln((80, -80), (120, -80), c=ORANGE, w=3); earth(q, -20, 220, 0); dishp(q, 14, -18, 1, 16); dishp(q, 186, -18, -1, 16); q.ar((28, -26), (90, -72), c=RED, w=1.8); q.ar((110, -72), (172, -26), c=BLUE, w=1.8); q.tx(46, -58, f"{v.a} dBHz", "e", RED); q.tx(154, -58, f"{v.b} dBHz", "s", BLUE); return q
@d("cno")
def _(v): return hop(f"EIRP {v.E} dBW", f"G/T {n(v.g)} dB/K", "", f"−{n(v.L_)} dB, −{n(v.u)} dB", True)
# ---- M7
def lobe(q, w=.3, L=130, back=22):
    P = []
    for i in range(-40, 41): a = i / 40 * w * 2.2; r = L * max(0, math.cos(a / (w * 2.2) * math.pi / 2)) ** 1.6; P.append((r * math.cos(a), -r * math.sin(a)))
    q.ln((0, 0), *P, close=True, fill=LB, c=BLUE); [q.ln((0, 0), *[(k * back * math.cos(t) * 1.6 * abs(math.sin(j)), back * 1.2 * math.sin(j) * e) for j in ()] , c=BLUE) for k in () for t in () for e in ()]; q.ci(-back / 2, 0, back / 2, LR, RED, 1.3, ry=back / 3)
@d("dbmw", "bwhp")
def _(v): q = Q("Radiation pattern"); lobe(q); [q.ln((0, 0), (118, 118 * e * .3), c=GREY, w=1.1, d="5 4") for e in (1, -1)]; q.ln(*[(112 * math.cos(a / 40), -112 * math.sin(a / 40)) for a in range(-12, 13)], c="#444", w=1.1); q.tx(140, 4, f"beamwidth {v.a}° × {v.b}°" if hasattr(v, "a") else f"greatest: {v.m}", "s"); q.dot(0, 0); hasattr(v, "m") and q.tx(124, -40, "edge: ?", "s", RED); return q
@d("fbr")
def _(v): q = Q("Front and back of a pattern"); lobe(q, .3, 110, 34); q.dot(0, 0); q.tx(118, 4, "front " + (n(v.a) if v.k else n(v.p)), "s", BLUE); q.tx(-40, 4, "back " + (n(v.b) if v.k else "?"), "e", RED); return q
@d("etaq", "rrad")
def _(v):
    q = Q("Antenna as resistors"); q.src((0, 80), (0, 0), ""); q.ln((0, 0), (60, 0)); q.ar((60, 0), (84, 0), c=RED); q.tx(74, -8, "I", c=RED); q.ln((84, 0), (140, 0)); q.res((140, 0), (140, 40 if hasattr(v, "e") else 80), f"R_{{rad}} = {n(v.R)} Ω", "r")
    if hasattr(v, "e"): q.res((140, 40), (140, 80), f"R_e = {n(v.e)} Ω", "r")
    q.ln((140, 80), (0, 80)); return q
@d("polm")
def _(v): q = Q("Wave and antenna polarization"); a = rad(v.a); q.ar((0, 60), (0, -62), c=BLUE, w=2); q.tx(-8, -52, "E of the wave", "e", BLUE, 12); q.ln((-56 * math.sin(a), 56 * math.cos(a)), (56 * math.sin(a), -56 * math.cos(a)), c=ORANGE, w=5); q.ln(*[(30 * math.sin(a * i / 8), -30 * math.cos(a * i / 8)) for i in range(9)], w=1.2); q.tx(40 * math.sin(a / 2) + 4, -42 * math.cos(a / 2), f"{v.a}°", "s", bg=True); q.tx(-56 * math.sin(a) - 8, 56 * math.cos(a) + 4, "antenna", "e", "#8a4d00", 12); return q
@d("farf")
def _(v): q = Q("Far-field distance"); dishp(q, 0, 0, 1, 34); q.dim((-14, -34), (-14, 34), f"{n(v.D)} m", -10); [q.ln(*[(60 + 26 * k + 9 * math.cos(a / 6) - 9, (26 + 7 * k) * math.sin(a / 6)) for a in range(-6, 7)], c=BLUE, w=1.3) for k in range(4)]; q.dim((0, 52), (200, 52), "R = ?"); q.dot(200, 0, RED, 4); q.tx(100, -44, f"{n(v.f)} GHz"); return q
# ---- M8
@d("dlen")
def _(v):
    q = Q("Dipole or vertical antenna")
    if v.k == 1: earth(q, -50, 60, 0); q.ln((0, -4), (0, -84), c=ORANGE, w=5); q.dim((18, -84), (18, 0), "ℓ = ?"); q.tx(-10, -40, f"{n(v.f)} MHz", "e")
    else: q.ln((-90, 0), (-5, 0), c=ORANGE, w=5); q.ln((5, 0), (90, 0), c=ORANGE, w=5); q.ln((-5, 0), (-5, 36)); q.ln((5, 0), (5, 36)); q.dim((-90, -16), (90, -16), "", 1); q.tx(0, -23, "ℓ = ?"); q.tx(16, 30, f"{n(v.f)} MHz", "s")
    return q
@d("yagq")
def _(v):
    q = Q("Yagi antenna"); q.ln((0, 0), (190, 0), c=GREY, w=3)
    for x, h, t, c in ((10, 50, "reflector", RED if v.k else ORANGE), (60, 46, "driven", BLUE), (105, 40, "director", ORANGE if v.k else RED), (145, 38, "", ORANGE), (185, 36, "", ORANGE)): q.ln((x, -h), (x, h), c=c, w=4); t and q.tx(x, h + 18, t, z=12)
    q.ar((200, 0), (240, 0), c=GREEN, w=2); q.tx(245, 4, "beam", "s", GREEN, 12); return q
@d("dish", "dbw", "dsz", "focl")
def _(v):
    q = Q("Parabolic antenna"); H = 46; q.ln(*[((k / 10) ** 2 * 24, k * H / 10) for k in range(-10, 11)], c=BLUE, w=3); F = 24 + 22; q.dot(F, 0, RED, 4); [(q.ln((F, 0), ((k / 10) ** 2 * 24, k * H / 10), c=GREY, w=1), q.ar(((k / 10) ** 2 * 24, k * H / 10), (150, k * H / 10), c=GREY, w=1)) for k in (-8, -4, 4, 8)]; q.tx(F + 6, 4, "focus", "s", RED, 12, bg=True); q.dim((-14, -H), (-14, H), "D = ?" if hasattr(v, "G") else f"{n(v.D)} m", -10)
    if hasattr(v, "h"): q.dim((0, H + 14), (24, H + 14), f"depth {n(v.h)} m")
    elif hasattr(v, "f"): q.tx(156, 4, f"{n(v.f)} GHz", "s")
    return q
@d("helg")
def _(v): q = Q("Helical antenna"); q.ln((0, -40), (0, 40), w=3); q.ln(*[(6 + 26 * t / 24, 24 * math.sin(t / 24 * 2 * math.pi)) for t in range(0, 24 * 6 + 1)], c=ORANGE, w=2.4); q.ar((176, 0), (214, 0), c=GREEN, w=2); q.dim((65, 38), (91, 38), f"S = {n(v.sl)}λ"); q.dim((186, -24), (186, 24), "", 8); q.tx(194, -18, f"D = {n(v.dl)}λ", "s"); q.tx(84, -36, f"{v.n} turns"); return q
@d("arrg", "ster")
def _(v):
    q = Q("Antenna array"); [(q.ln((x, 0), (x, -26), c=ORANGE, w=4), q.ln((x, 0), (x, 14), w=1.4), q.rc(x - 11, 14, 22, 18, LB, BLUE, r=3), q.tx(x, 27.5, "φ", z=12)) for x in (0, 44, 88, 132)]
    if hasattr(v, "t"): q.dim((0, 46), (44, 46), f"{n(v.d)}λ"); a = rad(v.t); q.ln((66, -34), (66, -100), c=GREY, w=1.1, d="5 4"); q.ar((66, -34), (66 + 66 * math.sin(a), -34 - 66 * math.cos(a)), c=RED, w=2.2); q.tx(66 + 74 * math.sin(a) + 4, -34 - 66 * math.cos(a), f"beam, {v.t}°", "s", RED)
    else: q.tx(150, -8, f"… {v.n} elements of {n(v.g)} dBi", "s")
    return q
@d("logp")
def _(v):
    q = Q("Log-periodic antenna"); x = 0; h = 48; q.ln((-6, -3), (190, -3), c=GREY, w=2); q.ln((-6, 3), (190, 3), c=GREY, w=2); g = 44
    for i in range(6): q.ln((x, -h), (x, h), c=RED if i == v.n - 1 else ORANGE, w=4); i < 4 and q.tx(x, h + 17, str(i + 1), z=12); x += g; g *= v.t; h *= v.t
    q.dim((-16, -48), (-16, 48), f"{n(v.L1)} m", -10); return q
@d("fold")
def _(v): q = Q("Folded dipole"); [q.ln((-90, -12 * i), (90, -12 * i), c=ORANGE, w=4) for i in range(1, v.n)]; q.ln((-90, 0), (-6, 0), c=ORANGE, w=4); q.ln((6, 0), (90, 0), c=ORANGE, w=4); [q.ln((x, 0), (x, -12 * (v.n - 1)), c=ORANGE, w=4) for x in (-90, 90)]; q.ln((-6, 0), (-6, 30)); q.ln((6, 0), (6, 30)); q.tx(14, 28, "Z = ?", "s"); return q
# ---- M9
def wg(a, b=None, note=None, len_=None):
    q = Q("Rectangular waveguide"); w, h, k = 96, 44, 40; L = 74; q.ln((w, 0), (w + L, -k), (w + L, -k - h), (w, -h), close=True, fill=LG, c="#555"); q.ln((0, -h), (L, -k - h), (w + L, -k - h), (w, -h), close=True, fill="#f3f5f7", c="#555"); q.rc(0, -h, w, h, LB, "#555", 1.8); q.dim((0, 14), (w, 14), a); b and q.dim((-12, -h), (-12, 0), b, -10); len_ and q.tx(w + L / 2 + 22, -10, len_, "s"); note and q.tx(w / 2, -h / 2 + 5, note, z=12); return q
@d("fcq")
def _(v): return wg(f"a = {n(v.a)} mm", f"b = {n(v.b)} mm") if v.k else wg("a = ?", None, f"f_c = {n(v.f)} GHz")
@d("fcmn")
def _(v): return wg(f"a = {n(v.a)} mm", f"b = {n(v.b)} mm")
@d("lamg", "modp")
def _(v): return wg(f"a = {n(v.a)} mm", None, f"{n(v.f)} GHz")
@d("blwc")
def _(v): return wg(f"a = {n(v.a)} mm", None, f"{n(v.f)} GHz", f"{v.l} mm long")
@d("cavq")
def _(v): return wg(f"a = {n(v.a)} mm", None, "closed box", f"d = {n(v.d)} mm")
@d("cirg")
def _(v): q = Q("Circular waveguide"); q.ci(0, 0, 44, LB, "#555", 4); q.dim((-42, 0), (42, 0), f"{v.D} mm", 10); return q
@d("dcpl")
def _(v): q = Q("Directional coupler"); q.rc(0, 0, 180, 26, LB, BLUE); q.rc(40, 26, 100, 22, LY, ORANGE); [q.ci(x, 26, 3, "#fff", "#555", 1.2) for x in (76, 104)]; q.ar((-34, 13), (0, 13), c=RED, w=2); q.tx(-40, 17, f"{v.P} W", "e", RED); q.ar((180, 13), (212, 13), w=2); q.tx(217, 17, "output", "s", z=12); q.ar((140, 37), (170, 37), c=GREEN, w=2); q.tx(175, 48, f"coupled, {v.C_} dB", "s", GREEN, 12); q.ar((40, 37), (12, 37), c=GREY, w=1.6); q.tx(8, 48, "isolated", "e", "#666", 12); return q
# ---- M10
@d("crit")
def _(v):
    q = Q("Critical angle"); q.rc(-110, 0, 220, 78, LB, GREY, .8); q.rc(-110, -52, 220, 52, LG, GREY, .8); q.ln((-110, 0), (110, 0), c=BLUE, w=2); q.tx(-103, 68, f"core {n(v.a)}", "s"); q.tx(-103, -34, f"cladding {n(v.b)}", "s"); q.ln((0, -44), (0, 72), c=GREY, w=1.1, d="5 4"); a = rad(66); q.ar((-98 * math.sin(a), 98 * math.cos(a)), (0, 0), c=RED, w=2.2); q.ar((0, 0), (98, 0), c=RED, w=2.2, d="6 4"); q.ln(*[(-30 * math.sin(a * i / 10), 30 * math.cos(a * i / 10)) for i in range(11)], c="#444", w=1); q.tx(-10, 48, "θ_c = ?", "e", z=12); q.tx(8, -32, "along the boundary", "s", RED, 11); return q
@d("snel")
def _(v): return iface(f"{v.a}, {n(v.n1)}", f"{v.b}, {n(v.n2)}", f"{v.t}°", "θ_2 = ?", v.t)
def fib(q, y=0, W=210): q.rc(0, y - 26, W, 52, LG, GREY, 1); q.rc(0, y - 13, W, 26, LB, BLUE, 1)
@d("naq")
def _(v): q = Q("Fiber with its acceptance cone"); fib(q); q.tx(150, -15, f"n_2 = {n(v.b)}", z=11); q.tx(206, 4, f"n_1 = {n(v.a)}", "e", z=11, bg=False); q.ln((-46, -26), (0, 0), (30, 13), (62, -13), (94, 13), (124, -13), c=RED, w=1.8); q.head((0, 0), (17, 7.4), RED, 9); q.ln((-46, 26), (0, 0), c=RED, w=1.1, d="4 3"); q.ln((-54, 0), (0, 0), c=GREY, w=1, d="4 3"); q.tx(-60, -8, "θ_{in}", "e", RED); return q
@d("vnum")
def _(v): q = Q("Fiber cross-section"); r = 14 if v.d < 20 else 34; q.ci(0, 0, 52, LG, GREY); q.ci(0, 0, r, LB, BLUE); q.ln((r * .7, -r * .7), (66, -40), c=GREY, w=1); q.tx(70, -36, f"core {n(v.d)} μm", "s"); q.tx(70, 6, f"NA = {n(v.na)}", "s"); q.tx(70, 28, f"λ = {n(v.l)} μm", "s"); return q
def flink(a, b, mid, under=""): q = Q("Fiber link"); q.rc(0, -15, 60, 30, LB, BLUE, r=4); q.tx(30, 4.5, "source", z=12); q.rc(230, -15, 64, 30, LR, RED, r=4); q.tx(262, 4.5, "detector", z=12); q.ln((60, 0), (230, 0), c=ORANGE, w=3); q.tx(145, -10, mid); under and q.tx(145, 20, under, z=12, c="#555"); q.tx(30, 32, a, z=12); q.tx(262, 32, b, z=12); return q
@d("flos")
def _(v): return flink(f"{n(v.P)} mW", "?", f"{v.l} km", f"{n(v.A)} dB/km")
@d("fbud")
def _(v): q = flink(f"{n(v.P)} dBm", "?", f"{v.L_} km, {n(v.A)} dB/km", f"{v.nc} connectors, {v.ns_} splices"); [q.dot(x, 0, INK, 4) for x in (76, 214)]; return q
@d("lmax")
def _(v): return flink(f"{n(v.P)} dBm", f"{n(v.S)} dBm", "L = ?", f"{n(v.A)} dB/km")
@d("dspq", "chrd")
def _(v):
    q = Q("Pulse before and after the fiber"); g = lambda x0, s, h: q.ln(*[(x0 + t * s / 6, -h * math.exp(-(t / 6) ** 2 * 2)) for t in range(-12, 13)], c=BLUE, w=2.2); q.ln((-34, 0), (34, 0), c="#555", w=1); g(0, 9, 44); q.rc(52, -24, 116, 26, LB, BLUE, r=12); q.tx(110, -7, f"{v.L_} km", z=12); q.ln((186, 0), (270, 0), c="#555", w=1); g(228, 22, 26); q.tx(0, 17, "in", z=12); q.tx(228, 17, "out", z=12); return q

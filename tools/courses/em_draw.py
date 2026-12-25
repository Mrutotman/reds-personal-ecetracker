"""Problem diagrams for Electromagnetics (see qfig.py)."""
from qfig import *
DRAW = {}
def d(f): DRAW[f.__name__] = f; return f
def ch(q, x, y, t=None, side="b", neg=False): q.ci(x, y, 9, LB if neg else LR, BLUE if neg else RED); q.tx(x, y + 4.5, "−" if neg else "+", b=True); t and q.tx(x + (15 if side == "r" else -15 if side == "l" else 0), y + (25 if side == "b" else -15 if side == "t" else 4), t, {"r": "s", "l": "e"}.get(side, "m"))
def xy(q, X, Y): q.ar((0, 0), (X, 0), c="#555", w=1.1); q.ar((0, 0), (0, -Y), c="#555", w=1.1); q.tx(X + 5, 4, "x", "s"); q.tx(6, -Y + 5, "y", "s")
def wire(q, x, y, out=True, r=9): q.ci(x, y, r, LY, ORANGE); q.dot(x, y, INK, 2.6) if out else (q.ln((x - 4.5, y - 4.5), (x + 4.5, y + 4.5)), q.ln((x - 4.5, y + 4.5), (x + 4.5, y - 4.5)))
def conc(radii, fills, labels, unit, pt=None, note=None):
    """Concentric circles with radius arrows. radii in problem units; pt: (radius, label)."""
    q = Q("Cross-section with radii"); m = max([*radii, *([pt[0]] if pt else [])]); s = 88 / m; o = sorted(zip(radii, fills), reverse=True)
    for R, f in o: q.ci(0, 0, R * s, f, BLUE)
    if pt: q.ci(0, 0, pt[0] * s, "none", RED, 1.4, "5 4")
    A = [-20, 22, 62, 100]; I = [*zip(radii, labels, ["#444"] * 9)] + ([(pt[0], pt[1], RED)] if pt else [])
    ys = [-66 + 40 * i for i in range(len(I))]
    for (R, l, c), a, y in zip([t for t in I if t[1]], [-48, -12, 24, 58], ys): a = math.radians(a); e = (R * s * math.cos(a), R * s * math.sin(a)); q.ar((0, 0), e, c=c, w=1.3); q.ln(e, (m * s + 16, y), c=GREY, w=.9, d="2 3"); q.tx(m * s + 20, y + 4, f"{l} = {n(R)} {unit}", "s", c if c == RED else INK)
    if note: q.tx(0, m * s + 20, note)
    return q
def right(v, a, b, X, Y, neg=False):
    q = Q("Two charges and the field point"); s = 120 / max(X, Y, 6); X_, Y_ = X * s, Y * s; q.ln((0, 0), (X_, 0), c=GREY, w=1.2); q.ln((X_, 0), (X_, -Y_), c=GREY, w=1.2, d="5 4"); q.ln((0, 0), (X_, -Y_), c=GREY, w=1.2, d="5 4"); ch(q, 0, 0, f"Q_1 = {n(a)} nC"); ch(q, X_, 0, f"Q_2 = {n(b)} nC", neg=b < 0) if X_ > 105 else ch(q, X_, 0, f"Q_2 = {n(b)} nC", "r", b < 0)
    q.dot(X_, -Y_, INK, 4); q.tx(X_ + 9, -Y_ + 2, "P", "s", b=True); q.tx(X_ + 9, -Y_ / 2 + 6, f"{n(Y)} m", "s"); q.tx(X_ / 2, -7, f"{n(X)} m", bg=True) if X_ > 60 else None; return q

@d
def cube(v):
    q = Q("Cube at the origin"); a, k = 80, 34; q.ln((0, 0), (a, 0), (a, -a), (0, -a), fill=LB, close=True, c=BLUE); q.ln((0, -a), (k, -a - k), (a + k, -a - k), (a, -a), c=BLUE); q.ln((a + k, -a - k), (a + k, -k), (a, 0), c=BLUE); [q.ln(p, (k, -k), c=BLUE, w=1, d="4 4") for p in ((0, 0), (k, -a - k), (a + k, -k))]; q.dim((0, 14), (a, 14), f"{v.L} m"); q.dim((a + k + 14, -a - k), (a + k + 14, -k), f"{v.L} m"); q.tx(a + 24, -6, f"{v.L} m", "s"); return q
@d
def sphflux(v): return conc([v.R], [LB], ["r"], "m", note="D points outward")
@d
def cylflux(v):
    q = Q("Closed cylinder"); s = 100 / max(2 * v.R, v.h); R, h = max(v.R * s, 24), max(v.h * s, 30); q.ln((-R, 0), (-R, -h), c=BLUE); q.ln((R, 0), (R, -h), c=BLUE); q.ci(0, 0, R, LB, BLUE, ry=R * .28); q.ci(0, -h, R, LB, BLUE, ry=R * .28); q.ar((0, -h), (0, -h - R * .28 - 26), c="#555", w=1.1); q.tx(6, -h - R * .28 - 20, "z", "s"); q.ar((0, -h), (R, -h), c=RED, w=1.4); q.tx(R + 12, -h + 2, f"ρ = {v.R} m", "s", RED); q.dim((-R - 14, 0), (-R - 14, -h), f"{v.h} m", -10); return q
@d
def stokesr(v):
    q = Q("Rectangular path"); s = 110 / max(v.X, v.Y); X, Y = max(v.X * s, 34), max(v.Y * s, 34); q.rc(0, -Y, X, Y, LB, BLUE); xy(q, X + 34, Y + 28); q.ln((0, 0), (X, 0), (X, -Y), (0, -Y), c=RED, w=2.2, close=True); q.head((0, 0), (X / 2 + 5, 0), RED, 11); q.head((X, 0), (X, -Y / 2 - 5), RED, 11); q.head((X, -Y), (X / 2 - 5, -Y), RED, 11); q.head((0, -Y), (0, -Y / 2 + 5), RED, 11); q.tx(X, 18, f"{v.X} m"); q.tx(-7, -Y + 4, f"{v.Y} m", "e"); return q
@d
def greenc(v): q = Q("Circular path"); q.ar((-85, 0), (90, 0), c="#555", w=1.1); q.ar((0, 80), (0, -84), c="#555", w=1.1); q.tx(95, 4, "x", "s"); q.tx(7, -76, "y", "s"); q.ci(0, 0, 60, "none", RED, 2.2); q.head((62, 0), (60, -7), RED, 11); q.head((-62, 0), (-60, 7), RED, 11); q.ar((0, 0), (42.4, -42.4), w=1.3); q.tx(48, -48, f"radius {v.R}", "s"); return q
@d
def lineI(v): q = Q("Path along a parabola"); q.ar((-10, 0), (145, 0), c="#555", w=1.1); q.ar((0, 10), (0, -118), c="#555", w=1.1); q.tx(150, 4, "x", "s"); q.tx(6, -112, "y", "s"); q.cv(lambda x: x * x, 0, 1, lambda x: 110 * x, lambda y: -90 * y, RED); q.head((55, -22), (66, -32.4), RED, 11); q.dot(110, -90, RED); q.dot(0, 0, RED); q.tx(118, -88, f"({v.X}, {v.k*v.X**2})", "s"); q.tx(50, -58, f"y = {v.k if v.k > 1 else ''}x²"); return q
@d
def planeflux(v): q = Q("Flat surface"); s = 90 / max(v.X, v.Y2); X, a, b = v.X * s, v.Y1 * s, v.Y2 * s; xy(q, X + 40, b + 28); q.rc(0, -b, X, b - a, LB, BLUE); q.tx(X, 17, n(v.X)); q.tx(-7, -b + 5, n(v.Y2), "e"); q.tx(-7, -a + 5, n(v.Y1), "e"); q.tx(X + 14, -(a + b) / 2 + 4, f"surface at z = {v.z} m", "s"); q.dot(X / 2, -(a + b) / 2, RED, 3); q.ci(X / 2, -(a + b) / 2, 7, "none", RED); return q
@d
def coul(v): q = Q("Two point charges"); ch(q, 0, 0, f"{v.a} μC", "t"); ch(q, 170, 0, f"{v.b} μC", "t"); q.ln((9, 0), (161, 0), c=GREY, w=1, d="4 4"); q.dim((0, 20), (170, 20), f"{n(v.d)} m"); q.ar((-12, 0), (-46, 0), c=RED, w=2); q.ar((182, 0), (216, 0), c=RED, w=2); q.tx(-52, 4, "F", "e", RED); q.tx(222, 4, "F", "s", RED); return q
@d
def etwo(v): return right(v, v.a, v.b, v.d, v.h)
@d
def vsum(v): return right(v, v.a, v.b, v.x, v.y)
@d
def eline(v):
    q = Q("Line charge"); q.ln((0, -60), (0, 60), c=RED, w=4); [q.tx(-12, y, "+", c=RED, b=True) for y in (-42, -12, 18, 48)]; q.tx(0, -70, f"{v.q} nC/m"); q.dot(120, 0); q.tx(120, -12, "P", b=True); q.dim((4, 12), (120, 12), f"{n(v.d)} m"); q.ar((126, 0), (164, 0), c=BLUE, w=2); q.tx(170, 4, "E", "s", BLUE); return q
@d
def esheet(v):
    q = Q("Charged sheets"); q.ln((0, -55), (0, 55), c=RED, w=4); [q.tx(-12, y, "+", c=RED, b=True) for y in (-36, -6, 24, 50)]; q.tx(0, -66, f"{'+' if v.two else ''}{v.q} nC/m²")
    if v.two: q.ln((130, -55), (130, 55), c=BLUE, w=4); [q.tx(143, y, "−", c=BLUE, b=True) for y in (-36, -6, 24, 50)]; q.tx(130, -66, f"−{v.q} nC/m²"); [q.ar((10, y), (120, y), c="#555", w=1.2) for y in (-30, 30)]; q.tx(65, 5, "E = ?")
    else: q.dot(120, 0); q.tx(130, 5, "E = ?", "s"); q.dim((4, 14), (120, 14), "2 m")
    return q
@d
def ball(v): return conc([v.a], [LR], ["a"], "cm", (v.x, "r"), f"{v.p} μC/m³ inside")
@d
def shell(v): return conc([v.a, v.b], ["#fff", LR], ["inner", "outer"], "cm")
@d
def shells(v): q = conc([v.a], [LG], ["sphere"], "cm", (v.x, "r")); ch(q, 0, 0); q.tx(0, 108, f"{n(v.q/10)} μC at the centre"); return q
@d
def ring(v):
    q = Q("Charged ring"); s = 130 / max(v.z, v.a); z = max(v.z * s, 60); a = min(max(v.a * s * .8, 34), 58); q.ci(0, 0, a * .38, "none", RED, 3.2, ry=a); q.ar((0, 0), (z + 50, 0), c="#555", w=1.1); q.tx(z + 55, 4, "z", "s"); q.ln((0, 0), (0, -a), c="#444", w=1.2); q.tx(0, -a - 9, f"radius {v.a} cm"); q.dot(z, 0, INK, 4); q.tx(z, -11, "P", b=True); q.dim((0, 16), (z, 16), f"{v.z} cm"); q.tx(-a * .38 - 8, 4, f"{v.q} nC", "e", RED); return q
@d
def vab(v): q = Q("Points A and B near a charge"); s = 190 / v.b; ch(q, 0, 0, f"{v.q} nC", "t"); q.ln((9, 0), (190, 0), c=GREY, w=1.2); [(q.dot(x * s, 0, BLUE, 4), q.tx(x * s, -11, t, c=BLUE, b=True)) for x, t in ((v.a, "A"), (v.b, "B"))]; q.dim((0, 18), (max(v.a * s, 26), 18), f"{v.a} cm"); q.dim((0, 50), (190, 50), f"{v.b} cm"); return q
@d
def dip(v):
    q = Q("Dipole and field point"); t = math.radians(v.t); P = (100 * math.sin(t), -100 * math.cos(t)); q.ar((0, 26), (0, -112), c="#555", w=1.1); q.tx(-7, -104, "z", "e"); q.ar((0, 16), (0, -20), c=RED, w=3.4); q.tx(-10, 4, "p", "e", RED, b=True); q.ln((0, 0), P, c="#444", w=1.3); q.dot(*P, BLUE, 4); q.tx(P[0] + 9, P[1] + 4, "P", "s", BLUE, b=True); q.ln(*[(34 * math.sin(t * i / 12), -34 * math.cos(t * i / 12)) for i in range(13)], c="#444", w=1.1); q.tx(P[0] + 26, P[1] + 4, f"r = {n(v.R)} m, θ = {v.t}°", "s"); return q
def plates(top, mid, S, dd, fill=LY):
    q = Q("Parallel plates"); q.rc(0, 0, 170, 34, fill, GREY, 1); q.rc(-4, -7, 178, 7, BLUE, BLUE, 0); q.rc(-4, 34, 178, 7, BLUE, BLUE, 0); q.tx(85, 21.5, mid); q.ln((85, -7), (85, -24)); q.ln((85, 41), (85, 58)); q.tx(94, -14, top, "s"); q.dim((186, 0), (186, 34), dd, 12); q.tx(94, 57, S, "s"); return q
@d
def pp(v): return plates("", f"ε_r = {n(v.er)}", f"area {v.S} cm²", f"{n(v.d)} mm")
@d
def findk(v): return plates("", "ε_r = ?", f"{n(v.S)} m², {v.V0} V", f"{n(v.d)} mm")
@d
def dispc(v): return plates("i_d", f"ε_r = {n(v.er)}", f"area {v.S} cm²", f"{n(v.d)} mm")
def coaxs(a, b, unit="mm", er=None, note=None):
    q = conc([a, b], ["#e9b872", LY if er else "#fff"], ["a", "b"], unit, note=note or (f"ε_r = {n(er)}" if er else None)); return q
@d
def coax(v): return coaxs(v.a, v.b, er=v.er)
@d
def Lcoax(v): return coaxs(v.a, v.b)
@d
def sphc(v): return conc([v.a, v.b], [LG, LY], ["a", "b"], "cm", note=f"ε_r = {n(v.er)} between the spheres")
@d
def hin(v): return conc([v.a], ["#f3d3a2"], ["a"], "mm", (v.x, "ρ"), f"I = {v.I} A")
@d
def hcoax(v): q = conc([v.b * .35, v.b, v.d], ["#e9b872", "#fff", "#f3d3a2"], ["", "b", "c"], "mm", (v.x, "ρ")); q.e = [e for e in q.e]; return q
@d
def ser(v):
    q = Q("Two layers in series"); s = 26 / max(v.p, v.q); h1, h2 = max(v.p * s, 20) + 6, max(v.q * s, 20) + 6; q.rc(0, 0, 170, h1, LY, GREY, 1); q.rc(0, h1, 170, h2, LR, GREY, 1); q.rc(-4, -7, 178, 7, BLUE, BLUE, 0); q.rc(-4, h1 + h2, 178, 7, BLUE, BLUE, 0); q.tx(85, h1 / 2 + 5, f"ε_{{r1}} = {v.a}"); q.tx(85, h1 + h2 / 2 + 5, f"ε_{{r2}} = {v.b}"); q.tx(182, h1 / 2 + 5, f"{n(v.p)} mm", "s"); q.tx(182, h1 + h2 / 2 + 5, f"{n(v.q)} mm", "s"); q.ln((85, -7), (85, -22)); q.ln((85, h1 + h2 + 7), (85, h1 + h2 + 22)); q.tx(94, h1 + h2 + 23, f"area {n(v.S)} m²", "s"); return q
@d
def parl(v):
    q = Q("Two dielectrics side by side"); w = 200; a = min(max(w * v.S1 / (v.S1 + v.S2), 84), 116); q.rc(0, 0, a, 36, LY, GREY, 1); q.rc(a, 0, w - a, 36, LR, GREY, 1); q.rc(-4, -7, w + 8, 7, BLUE, BLUE, 0); q.rc(-4, 36, w + 8, 7, BLUE, BLUE, 0); q.tx(a / 2, 22, f"ε_r = {v.a}"); q.tx((a + w) / 2, 22, f"ε_r = {v.b}"); q.tx(a / 2, 60, f"{v.S1} cm²"); q.tx((a + w) / 2, 60, f"{v.S2} cm²"); q.dim((w + 16, 0), (w + 16, 36), f"{n(v.d)} mm"); return q
@d
def twow(v): q = Q("Two parallel wires"); [q.ci(x, 0, 11, "#e9b872", ORANGE) for x in (0, 170)]; q.dim((0, 24), (170, 24), f"D = {v.D} cm"); q.ln((4, -9), (18, -24), c=GREY, w=1); q.tx(22, -24, f"radius {n(v.a)} mm", "s"); return q
def iface(t1, t2, l1, l2, a=None, wave=False):
    """Boundary with the normal drawn vertical, medium 1 on top. a: incidence angle."""
    q = Q("Boundary between two media"); q.rc(-110, -80, 220, 80, "#fff", GREY, .8); q.rc(-110, 0, 220, 70, LB, GREY, .8); q.ln((-110, 0), (110, 0), c=BLUE, w=2); q.tx(-103, -64, t1, "s"); q.tx(-103, 60, t2, "s"); q.ln((0, -74), (0, 64), c=GREY, w=1.1, d="5 4"); q.tx(6, -66, "normal", "s", "#666", 11)
    if a is not None:
        t = math.radians(a); S, C = math.sin(t), math.cos(t); L = min(70 / max(C, .01), 96); q.ar((-L * S, -L * C), (0, 0), c=RED, w=2.2); q.ln(*[(-26 * math.sin(t * i / 10), -26 * math.cos(t * i / 10)) for i in range(11)], c="#444", w=1); q.tx(-34 * math.sin(t / 2) - 2, -36 * math.cos(t / 2), l1, z=12, bg=True); q.ar((0, 0), (36, 52), c=RED, w=2.2, d="6 4"); q.tx(44, 48, l2, "s", RED)
    return q
@d
def refr(v): return iface(f"ε_{{r1}} = {n(v.e1)}", f"ε_{{r2}} = {n(v.e2)}", f"{v.t}°", "θ_2 = ?", v.t)
@d
def bnd(v):
    q = Q("Dielectric boundary"); q.rc(-105, -62, 210, 62, "#fff", GREY, .8); q.rc(-105, 0, 210, 54, LB, GREY, .8); q.ln((-105, 0), (105, 0), c=BLUE, w=2); q.tx(-97, -42, f"region 1: ε_{{r1}} = {v.e1}", "s"); q.tx(-97, 36, f"region 2: ε_{{r2}} = {v.e2}", "s"); q.ar((70, 0), (70, -50), c="#555", w=1.3); q.tx(77, -40, "z", "s"); q.tx(112, 4, "z = 0", "s", "#666", 12); return q
@d
def brew(v): return iface("air", f"ε_r = {n(v.e2)}", "θ_B = ?" if v.w else f"{v.t}°", "" if v.w else "θ_t = ?", 60 if v.w else v.t)
@d
def gam(v):
    q = Q("Wave meeting a boundary"); q.rc(0, -45, 120, 90, "#fff", GREY, .8); q.rc(120, -45, 120, 90, LB, GREY, .8); q.ln((120, -45), (120, 45), c=BLUE, w=2); q.tx(60, -28, f"ε_{{r1}} = {n(v.e1)}"); q.tx(180, -28, f"ε_{{r2}} = {n(v.e2)}"); q.ar((14, 0), (106, 0), c=RED, w=2.2); q.tx(20, -6, "in", "s", RED, 11); q.ar((106, 26), (40, 26), c=ORANGE, w=1.8); q.tx(36, 30, "back", "e", ORANGE, 11); q.ar((132, 0), (222, 0), c=GREEN, w=2); q.tx(140, 16, "through", "s", GREEN, 11); return q
@d
def hwire(v): q = Q("Long straight wire"); wire(q, 0, 0); q.tx(0, -18, f"{v.I} A, out of the page"); q.dot(120, 0); q.tx(120, -11, "P", b=True); q.dim((0, 18), (120, 18), f"{v.d} cm"); return q
@d
def hloop(v):
    q = Q("Circular current loop"); q.ci(0, 0, 24, "none", ORANGE, 3, ry=58); q.head((-24, 8), (-24, -6), ORANGE, 12); q.ln((0, 0), (0, -58), c="#444", w=1.2); q.tx(5, -28, f"{v.a} cm", "s"); q.tx(-32, 4, f"{v.I} A", "e"); q.ar((0, 0), (170, 0), c="#555", w=1.1); q.tx(175, 4, "axis", "s", "#666", 12)
    P = 0 if v.z == 0 else 120; q.dot(P, 0, BLUE, 4); q.tx(P + (6 if not P else 0), 20 if not P else -11, "H = ?", "s" if not P else "m", BLUE); P and q.dim((0, 18), (P, 18), f"{v.z} cm"); return q
@d
def hsq(v): q = Q("Square current loop"); q.rc(0, 0, 110, 110, "none", ORANGE, 3); q.head((40, 110), (62, 110), ORANGE, 12); q.head((110, 70), (110, 48), ORANGE, 12); q.head((70, 0), (48, 0), ORANGE, 12); q.head((0, 40), (0, 62), ORANGE, 12); q.dot(55, 55, BLUE, 4); q.tx(55, 46, "H = ?", c=BLUE); q.dim((0, 126), (110, 126), f"{n(v.s)} m"); q.tx(120, 60, f"{v.I} A", "s"); return q
def coil(q, x0, x1, y, r=20, k=12, core=False):
    if core: q.rc(x0 - 8, y - r + 5, x1 - x0 + 16, 2 * r - 10, LG, GREY, 1)
    st = (x1 - x0) / k; [q.ln((x0 + st * i, y + r), (x0 + st * (i + .55), y - r), c=ORANGE, w=2.4) for i in range(k)]; [q.ln((x0 + st * (i + .55), y - r), (x0 + st * (i + 1), y + r), c=ORANGE, w=1, d="2 3") for i in range(k)]
@d
def sol(v): q = Q("Solenoid"); coil(q, 0, 180, 0); q.ar((-30, 0), (214, 0), c=BLUE, w=1.8); q.tx(219, 4, "B", "s", BLUE); q.dim((0, 32), (180, 32), f"{v.L} cm"); q.tx(90, -30, f"{v.n} turns, {n(v.I)} A"); return q
@d
def Lsol(v): q = Q("Solenoid"); coil(q, 0, 180, 0, core=v.mr > 1); q.dim((0, 32), (180, 32), f"{v.L} cm"); q.dim((200, -20), (200, 20), f"{v.d} cm"); q.tx(90, -30, f"{v.n} turns, μ_r = {v.mr}"); return q
@d
def tor(v):
    q = Q("Toroid"); q.ci(0, 0, 66, LG, GREY); q.ci(0, 0, 40, "#fff", GREY)
    for i in range(24): a = 2 * math.pi * i / 24; q.ln((36 * math.cos(a), 36 * math.sin(a)), (70 * math.cos(a + .1), 70 * math.sin(a + .1)), c=ORANGE, w=2.2)
    q.ci(0, 0, 53, "none", RED, 1.3, "5 4"); q.ar((0, 0), (37.5, -37.5), c=RED, w=1.4); q.ln((37.5, -37.5), (84, -52), c=GREY, w=.9, d="2 3"); q.tx(88, -48, f"mean radius {v.R} cm", "s", RED); q.tx(88, 4, f"{v.n} turns", "s"); q.tx(88, 24, f"{n(v.I)} A", "s"); return q
@d
def flx(v): q = Q("Wire and rectangle"); q.ar((0, 60), (0, -66), c=ORANGE, w=3); q.tx(-10, 0, f"{v.I} A", "e"); q.rc(50, -45, 95, 90, LB, BLUE); q.tx(97, 5, "Φ = ?", c=BLUE); q.dim((0, 62), (50, 62), f"{v.a} cm"); q.dim((0, 92), (145, 92), f"{v.b} cm"); q.dim((158, -45), (158, 45), f"{n(v.L)} m"); return q
@d
def twoI(v): q = Q("Two parallel wires"); wire(q, 0, 0); wire(q, 160, 0, v.same); q.tx(0, -17, f"{v.a} A"); q.tx(160, -17, f"{v.b} A"); q.dot(80, 0, BLUE, 4); q.tx(80, -11, "H = ?", c=BLUE); q.dim((0, 20), (160, 20), f"{v.d} cm"); q.tx(80, 56, "• out of the page" + ("" if v.same else ",  × into the page"), z=11, c="#666"); return q
@d
def fpar(v): q = Q("Two parallel wires"); q.ln((0, 0), (200, 0), c=ORANGE, w=4); q.ln((0, 52), (200, 52), c=ORANGE, w=4); q.tx(100, -10, f"{v.a} A"); q.tx(100, 72, f"{v.b} A"); q.dim((214, 0), (214, 52), f"{v.d} cm"); return q
@d
def finw(v): q = Q("Finite wire"); s = 130 / max(v.L, v.d); L, D = max(v.L * s, 40), max(v.d * s, 40); q.ln((0, 0), (0, -L), c=ORANGE, w=4); q.head((0, 0), (0, -L / 2 - 6), ORANGE, 14); q.ln((0, 0), (D, 0), c=GREY, w=1.2, d="5 4"); q.dot(D, 0, BLUE, 4); q.tx(D + 9, 4, "H = ?", "s", BLUE); q.dim((-16, 0), (-16, -L), f"{v.L} cm", -10); q.dim((0, 14), (D, 14), f"{v.d} cm"); q.tx(10, -L + 10, f"{v.I} A", "s"); return q
@d
def fwire(v):
    q = Q("Wire in a magnetic field"); t = math.radians(v.t); [q.ar((-90, y), (100, y), c=BLUE, w=1.2) for y in (-44, -16, 12, 40)]; q.tx(106, -40, f"B = {n(v.B)} T", "s", BLUE); a, b = 62 * math.cos(t), 62 * math.sin(t); q.ln((-a, b), (a, -b), c=ORANGE, w=4.5); q.ln(*[(30 * math.cos(t * i / 10), -30 * math.sin(t * i / 10)) for i in range(11)], w=1.2); q.ln((0, 0), (44, 0), w=1, d="3 3"); q.tx(38, -10 if v.t > 35 else 16, f"{v.t}°", "s", bg=True); q.tx(-a - 2, b + 18, f"wire: {v.I} A, {n(v.L)} m", "m", "#8a4d00", bg=True); return q
@d
def rad(v):
    q = Q("Charge in a magnetic field"); [q.ln((x - 3, y - 3 * e), (x + 3, y + 3 * e), c=BLUE, w=1) for x in range(-70, 111, 30) for y in range(-70, 71, 28) for e in (1, -1)]; e = 1 if v.p else -1; q.ci(0, 0, 50, "none", RED, 1.6, "6 4"); q.ci(0, 50, 9, LR if v.p else LB, RED if v.p else BLUE); q.tx(0, 54.5, "+" if v.p else "−", b=True); q.ar((11 * e, 50), (52 * e, 50), c=GREEN, w=2.2); q.tx(58 * e, 54, "v", "s" if e > 0 else "e", GREEN, bg=True); q.ar((0, 0), (43, -25), w=1.3); q.tx(4, -20, "r = ?", "e", bg=True); q.tx(20, 92, f"B = {n(v.B)} T, into the page", c=BLUE); return q
def core(v, note, g=None, turns=None):
    q = Q("Coil on a core"); q.rc(0, 0, 170, 110, LG, "#555"); q.rc(28, 28, 114, 54, "#fff", "#555")
    if g: q.rc(140, 47, 32, 14, "#fff", "#fff", 0); q.ln((142, 47), (170, 47)); q.ln((142, 61), (170, 61)); q.tx(180, 59, f"gap {n(g)} mm", "s", RED)
    for i in range(6): q.ln((-5, 34 + i * 8), (33, 30 + i * 8), c=ORANGE, w=2.6)
    q.ln((-5, 34), (-34, 34), c=ORANGE, w=2); q.ln((-5, 74), (-34, 74), c=ORANGE, w=2); q.ar((-34, 34), (-14, 34), c=ORANGE); q.tx(-40, 38, "I", "e"); q.tx(38, 59, f"{v.n} turns", "s", bg=False); q.ci(85, 55, 0.1); q.tx(85, 130, note); return q
@d
def cflux(v): return core(v, f"l = {v.l} cm, A = {v.A} cm², μ_r = {v.m}")
@d
def gap(v): return core(v, f"iron: {v.l} cm, μ_r = {v.m}", v.g)
@d
def Lser(v):
    q = Q("Two coupled coils in series"); q.term(0, 0); q.ind((3, 0), (90, 0), f"{v.a} mH", "b"); q.ind((90, 0), (180, 0), f"{v.b} mH", "b"); q.term(183, 0); q.dot(20, -10); q.dot(110 if v.aid else 160, -10); q.ln(*[(46 + 88 * i / 20, -16 - 20 * math.sin(math.pi * i / 20)) for i in range(21)], c=RED, w=1.3); q.head((52, -26), (46, -16), RED, 8); q.head((128, -26), (134, -16), RED, 8); q.tx(90, -43, f"M = {v.M} mH", c=RED); return q
def xfmr(q, x, y0, y1):
    for s in (-1, 1): X = x + 15 * s; q.ln((X, y0), (X, y0 + 14)); [q.ln(*[(X - s * 8 * math.sin(math.pi * i / 8), y0 + 14 + k * 12 + 12 * i / 8) for i in range(9)]) for k in range(4)]; q.ln((X, y0 + 62), (X, y1))
@d
def Zref(v): q = Q("Linear transformer"); q.term(0, 0); q.term(0, 80); q.rc(34, -13, 74, 26, LB, BLUE, r=3); q.tx(71, 4.5, n(complex(v.R1, v.X1))+" Ω", z=11.5); q.ln((3, 0), (34, 0)); q.ln((108, 0), (145, 0)); xfmr(q, 160, 0, 80); q.ln((3, 80), (145, 80)); q.tx(160, -10, f"M = {n(v.M)} H", c=RED); q.ln((175, 0), (230, 0), (230, 24)); q.rc(214, 24, 32, 34, LB, BLUE, r=3); q.ln((230, 58), (230, 80), (175, 80)); q.tx(252, 45, f"Z_{{22}} = {n(complex(v.R2, v.X2))} Ω", "s", z=12); q.tx(-8, 45, "Z_{in} →", "m"); return q
@d
def match(v):
    q = Q("Ideal transformer with a load"); q.term(0, 0); q.term(0, 80); q.ln((3, 0), (85, 0)); q.ln((3, 80), (85, 80)); xfmr(q, 100, 0, 80); [q.ln((x, 8), (x, 72), w=1.8) for x in (98, 102)]; q.ln((115, 0), (180, 0)); q.res((180, 0), (180, 80), f"{v.Z} Ω", "r"); q.ln((180, 80), (115, 80)); q.tx(100, -10, "N_1 : N_2"); q.tx(8, 45, "Z_{in} →", "s"); return q
@d
def bar(v):
    q = Q("Bar sliding on rails"); q.ln((190, 0), (0, 0), (0, 80), (190, 80), w=2.4); [q.ln((x - 3, y - 3 * e), (x + 3, y + 3 * e), c=BLUE, w=1) for x in range(22, 180, 28) for y in (20, 42, 64) for e in (1, -1)]; q.ln((120, -6), (120, 86), c=ORANGE, w=5); q.ar((124, 40), (174, 40), c=RED, w=2.4); q.tx(179, 45, f"{v.s} m/s", "s", RED, bg=True); q.dim((-14, 0), (-14, 80), f"{v.l} cm", -10); q.tx(85, 106, f"B = {v.B} mT, into the page", c=BLUE); return q
def line(z0, zr, dd=None, src=None, zin=False, end="Z_R = "):
    q = Q("Transmission line"); [q.ln((0, y), (190, y), c=ORANGE, w=3) for y in (0, 50)]; [q.term(-3, y) for y in (0, 50)]; q.tx(95, 30, z0)
    if zr == "short": q.ln((190, 0), (190, 50), w=2.4); q.tx(200, 29, "shorted", "s")
    elif zr: q.ln((190, 0), (212, 0), (212, 10)); q.rc(202, 10, 20, 30, LB, BLUE, r=3); q.ln((212, 40), (212, 50), (190, 50)); q.tx(228, 30, zr, "s", z=12.5)
    if dd: q.dim((0, 66), (190, 66), dd)
    if src: q.tx(-12, 30, src, "e")
    return q
@d
def vr(v): q = line(f"{n(v.a)} Np/km, {n(v.b)} rad/km", None, f"{v.n} km", f"{v.V0}∠0° V"); q.tx(200, 30, "V = ?", "s"); return q
@d
def zin(v): return line(f"Z_0 = {v.Z0} Ω", f"{v.ZR} Ω", {45: "λ/8", 60: "λ/6", 30: "λ/12", 135: "3λ/8"}[v.t], "Z_{in} →")
@d
def gmc(v): return line(f"Z_0 = {n(v.Z0)} Ω", f"{n(v.ZR)} Ω")
@d
def qw(v):
    q = Q("Quarter-wave section"); [q.ln((0, y), (110, y), c=ORANGE, w=2.4) for y in (0, 50)]; [q.ln((110, y), (210, y), c=RED, w=5) for y in (0, 50)]; q.tx(52, 30, f"{v.a} Ω line"); q.tx(160, 30, "Z_{0q} = ?", c=RED); q.dim((110, 66), (210, 66), "λ/4"); q.ln((210, 0), (232, 0), (232, 10)); q.rc(222, 10, 20, 30, LB, BLUE, r=3); q.ln((232, 40), (232, 50), (210, 50)); q.tx(248, 30, f"{v.b} Ω", "s"); return q

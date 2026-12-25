"""Problem diagrams for Signals, Spectra & Signal Processing (see qfig.py)."""
from qfig import *
DRAW = {}
def d(f): DRAW[f.__name__] = f; return f
def expo(A, a, two=False, name="x(t)"):
    q = Q("Exponential signal"); X = lambda t: t * 46; Y = lambda y: -y * 62; axes(q, -70 if two else -26, 165, -84, 8, 0, 0, "t", ""); q.cv(lambda t: math.exp(-t), 0, 3.4, X, Y)
    q.cv(lambda t: math.exp(t), -1.45, 0, X, Y) if two else q.ln((-24, 0), (0, 0), c=BLUE, w=2.2); (not two) and q.ln((0, 0), (0, -62), c=BLUE, w=2.2); q.tx(-7, -62, n(A), "e"); q.tx(62, -40, f"{A if A != 1 else ''}e^(−{a if a != 1 else ''}{'|t|' if two else 't'})", "s", BLUE); return q
@d
def en(v): return expo(v.A, v.a)
@d
def ftm(v): return expo(v.A, v.a)
@d
def two(v): return expo(v.A, v.a, True)
geo = lambda A, a, k=6: [round(A * a ** i, 4) for i in range(k)]
@d
def end(v): return stems(geo(v.A, v.a))
@d
def rexp(v): return stems(geo(v.A, v.a))
@d
def dt1(v): return stems(geo(1, v.a), name="h[n]")
@d
def dstep(v): return stems(geo(1, v.a), name="h[n]")
@d
def evod(v): return stems(v.x)
@d
def stp(v): return stems(v.h, name="h[n]")
def chain(a, b=None, **k):
    q = Q("Signal path"); q.tx(-6, 4, "x[n]", "e"); q.ar((0, 0), (26, 0)); x = q.bk(26, 0, a); 
    if b: q.ar((x, 0), (x + 28, 0)); x = q.bk(x + 28, 0, b)
    q.ar((x, 0), (x + 30, 0)); q.tx(x + 36, 4, "y[n] = ?" if k.get("ask") else "y[n]", "s"); return q
br = lambda s: "{" + ", ".join(n(x) for x in s) + "}"
@d
def casc(v): return chain("h_1 = " + br(v.a).replace("{", "[").replace("}", "]"), "h_2 = " + br(v.b).replace("{", "[").replace("}", "]"))
@d
def cv(v): q = stems(v.a, name="x[n]"); return stems(v.b, name="h[n]", q=q, ox=175, oy=0, col=RED)
def pulse(q, x0, a, b, A, s, h, name, col=BLUE, end=True):
    X = lambda t: x0 + t * s; q.ar((x0 - 16, 0), (X(b) + 28, 0), c="#555", w=1.1); q.ln((x0 - 14, 0), (X(a), 0), (X(a), -h), (X(b), -h), (X(b), 0), (X(b) + 14, 0), c=col, w=2.2); q.tx(X(b), 16, n(b)); q.tx(X(a), 16, n(a)); q.tx(X(a) - 7, -h + 5, n(A), "e"); q.tx((X(a) + X(b)) / 2, -h - 8, name, c=col)
@d
def where_(v): q = Q("Pulse"); pulse(q, 0, 0, v.w, 1, 90 / v.w, 44, "x(t)"); return q
@d
def rect2(v): q = Q("Two pulses"); s = 100 / v.q; pulse(q, 0, 0, v.p, v.A, s if v.p * s > 26 else 26 / v.p, 40, "x(t)"); pulse(q, 150, 0, v.q, v.B, s, 40, "h(t)", RED); return q
@d
def tri(v): q = Q("Two pulses"); pulse(q, 0, 0, v.T, v.A, 80 / v.T, 40, "x(t)"); pulse(q, 160, 0, v.T, v.B, 80 / v.T, 40, "h(t)", RED); return q
@d
def ptr(v):
    q = Q("Pulse train"); T = 88; w = max(T / v.q, 9); q.ar((-14, 0), (232, 0), c="#555", w=1.1); P = [(-12, 0)]
    for i in range(3): P += [(i * T, 0), (i * T, -46), (i * T + w, -46), (i * T + w, 0)]
    q.ln(*P, (222, 0), c=BLUE, w=2.2); q.tx(-7, -42, f"{v.A} V", "e"); q.dim((0, 14), (T, 14), "T_0"); q.tx(w / 2 + 6, -56, f"width T_0/{v.q}", "s", z=12); q.tx(238, 4, "t", "s"); return q
@d
def sqw(v): q = Q("Square wave"); q.ar((-14, 0), (232, 0), c="#555", w=1.1); q.ln((0, 0), (0, -36), (50, -36), (50, 36), (100, 36), (100, -36), (150, -36), (150, 36), (200, 36), (200, 0), c=BLUE, w=2.2); q.tx(-7, -32, f"+{v.A} V", "e"); q.tx(-7, 40, f"−{v.A} V", "e"); q.dim((0, 52), (100, 52), "T_0"); q.tx(238, 4, "t", "s"); return q
def rcl(vin, R, C, vo="v_o"):
    q = Q("RC low-pass filter"); q.term(0, 0); q.res((3, 0), (110, 0), R); q.cap((110, 0), (110, 74), C, "l"); q.ln((110, 0), (160, 0)); q.term(163, 0); q.ln((3, 74), (160, 74)); q.term(0, 74); q.term(163, 74); q.dot(110, 0); q.dot(110, 74); q.tx(-4, 41, vin, "e"); q.tx(171, 41, vo, "s"); return q
@d
def fcrc(v): return rcl("v_i", f"{n(v.R)} kΩ", f"{n(v.C)} nF")
@d
def rc(v): return rcl(f"{v.A} cos({n(v.w)}t) V", f"R", "C", f"v_o   (RC = {n(v.RC)} ms)")
@d
def rcst(v): return rcl(f"{n(v.V0)} V step", "R", "C", f"v_o   (RC = {n(v.tau)} ms)")
@d
def rcn(v): return rcl("white noise", "R", "C", f"v_o   (RC = {n(v.RC)} ms)")
@d
def bn(v): return rcl("noise", f"{n(v.R)} kΩ", f"{n(v.C)} nF") if hasattr(v, "R") else None
@d
def ali(v):
    q = Q("Spectrum with the sampling rate"); m = max(v.f, v.fs) * 1.08; X = lambda f: 230 * f / m; q.ar((-8, 0), (250, 0), c="#555", w=1.1); q.tx(255, 4, "f (kHz)", "s", z=12); q.rc(0, -58, X(v.fs / 2), 58, LG, GREY, 0); q.ar((X(v.f), 0), (X(v.f), -50), c=RED, w=2.6); q.tx(X(v.f), -56, f"tone {n(v.f)}", c=RED); q.ln((X(v.fs), 0), (X(v.fs), -34), c=BLUE, w=1.6, d="4 3"); q.tx(X(v.fs), 17, "f_s", c=BLUE); q.ln((X(v.fs / 2), 0), (X(v.fs / 2), -58), c=BLUE, w=1.6, d="4 3"); q.tx(X(v.fs / 2), 17, "f_s/2", c=BLUE); return q
@d
def aaf(v):
    q = Q("Anti-aliasing filter specification"); q.ar((0, 8), (0, -86), c="#555", w=1.1); q.ar((-8, 0), (225, 0), c="#555", w=1.1); q.tx(230, 4, "f (kHz)", "s", z=12); q.tx(7, -80, "gain", "s", z=12); q.cv(lambda x: 1 / math.sqrt(1 + (x / 70) ** 8), 0, 205, lambda x: x, lambda y: -64 * y); q.ln((70, 0), (70, -45), c=GREY, d="4 3", w=1.2); q.ln((165, 0), (165, -40), c=GREY, d="4 3", w=1.2); q.tx(70, 17, n(v.fm)); q.tx(165, 17, n(v.f)); q.tx(78, -48, "−3 dB", "s", z=12); q.tx(165, -46, f"−{v.A} dB", c=RED); return q
@d
def tdoa(v):
    q = Q("Two microphones and a plane wave"); [(q.ci(x, 0, 7, LB, BLUE), q.tx(x, 22, t)) for x, t in ((0, "mic 1"), (150, "mic 2"))]; q.dim((0, 34), (150, 34), f"{v.d} cm"); q.ln((75, 6), (75, -96), c=GREY, w=1.1, d="5 4"); q.tx(70, -88, "broadside", "e", "#666", 11); q.ar((123, -83), (75, 0), c=RED, w=2); q.ln((75, -44), (87, -42), (97, -38), w=1); q.tx(90, -50, "θ = ?", "m", RED, 12, bg=True); q.tx(130, -84, "sound", "s", RED); return q
@d
def echo(v): q = Q("Echo from a target"); q.rc(0, -16, 44, 40, LB, BLUE, r=4); q.tx(22, 9, "sonar" if v.s > 400 else "sensor", z=11); q.rc(230, -26, 12, 60, LR, RED); q.tx(236, 52, "target"); q.ar((50, -6), (224, -6), c=BLUE, w=1.8); q.ar((224, 14), (50, 14), c=RED, w=1.8, d="6 4"); q.tx(137, -14, f"{v.s} m/s"); q.tx(137, 32, "d = ?"); return q
def add(q, x, y): q.ci(x, y, 7, LY, ORANGE, 1.4); q.tx(x, y + 4.5, "+", z=13)
def zinv(q, x, y): q.ar((x, y - 52), (x, y - 32)); q.rc(x - 17, y - 32, 34, 22, LY, ORANGE, r=3); q.tx(x, y - 16.5, "z⁻¹", z=12); q.ln((x, y - 10), (x, y))
def de(b, a):
    """Direct Form I block diagram: b = feedforward gains, a = feedback gains on y[n−1], y[n−2] … as they stand on the right-hand side."""
    q = Q("Block diagram of the difference equation"); q.tx(-6, 4, "x[n]", "e"); L, ff = 20, len(b) > 1; S1 = 100 if ff else 0; S2 = S1 + 48 if ff else 60; w = max(max(34, len(n(t)) * 7.3 + 16) for t in a); R = S2 + w + 44
    if ff:
        q.ar((0, 0), (46, 0)); q.ar((q.bk(46, 0, n(b[0])), 0), (S1 - 7, 0)); q.dot(L, 0)
        for i in range(1, len(b)): y = 52 * i; zinv(q, L, y); q.ar((L, y), (46, y)); q.ar((q.bk(46, y, n(b[i])), y), (S1, y), (S1, 7))
        add(q, S1, 0); q.ar((S1 + 7, 0), (S2 - 7, 0))
    else: q.ar((0, 0), (S2 - 7, 0))
    add(q, S2, 0); q.ar((S2 + 7, 0), (R + 32, 0)); q.tx(R + 38, 4, "y[n]", "s"); q.dot(R, 0)
    for i in range(1, len(a) + 1):
        y = 52 * i; last = i == len(a); zinv(q, R, y); wi = max(34, len(n(a[i - 1])) * 7.3 + 16); q.ar((R, y), (S2 + 24 + wi, y)); q.bk(S2 + 24, y, n(a[i - 1]), True)
        if last: q.ar((S2 + 24, y), (S2, y), (S2, y - 45 if i > 1 else 7))
        else: q.ar((S2 + 24, y), (S2 + 7, y)); add(q, S2, y); q.ar((S2, y - 7), (S2, 7)); q.dot(R, y)
    return q
@d
def hz(v): return de([v.b0, v.b1], [v.a1, v.a2])
@d
def poles(v): return de([1], [v.s, -v.m])
@d
def rec(v): return de([v.b0, v.b1], [v.a])
@d
def clos(v): return de([1], [v.a])
@d
def df2(v):
    q = Q("Direct Form II structure"); q.tx(-6, 4, "x[n]", "e"); q.ar((0, 0), (24, 0)); q.sj(34, 0); M = 130; q.ar((44, 0), (M + 34, 0)); q.dot(M, 0); q.tx(M - 34, -7, "w[n]", z=12); g = q.bk(M + 34, 0, n(v.b0)); S = M + 100; q.ar((g, 0), (S - 10, 0)); q.sj(S, 0); q.ar((S + 10, 0), (S + 42, 0)); q.tx(S + 48, 4, "y[n]", "s")
    for i, (a, b) in enumerate(((v.a1, v.b1), (v.a2, None)), 1): y = 52 * i; q.ar((M, y - 52), (M, y - 32)); q.rc(M - 17, y - 32, 34, 22, LY, ORANGE, r=3); q.tx(M, y - 16.5, "z⁻¹", z=12); q.ln((M, y - 10), (M, y)); w = max(34, len(n(-a)) * 7.3 + 16); q.ar((M, y), (52 + w, y)); q.bk(52, y, n(-a), True); (q.ar((52, y), (41, y)), add(q, 34, y), q.ar((34, y - 7), (34, 10))) if i == 1 else q.ar((52, y), (34, y), (34, 59)); b is not None and (q.dot(M, y), q.ar((M, y), (M + 34, y)), q.ar((q.bk(M + 34, y, n(b)), y), (S, y), (S, 10)))
    return q
@d
def ech(v):
    q = Q("Echo filter"); q.tx(-6, 4, "x[n]", "e"); q.ar((0, 0), (180, 0)); q.dot(24, 0); q.ar((24, 0), (24, 46), (48, 46)); X = q.bk(48, 46, "delay D"); q.ar((X, 46), (X + 18, 46)); g = q.bk(X + 18, 46, n(v.a)); q.sj(190, 0); q.ar((g, 46), (190, 46), (190, 10)); q.ar((200, 0), (228, 0)); q.tx(234, 4, "y[n]", "s"); return q
@d
def uni(v):
    q = Q("Uniform density"); s = 150 / v.w; q.ar((-24, 0), (185, 0), c="#555", w=1.1); q.tx(190, 4, "x", "s"); v.k == 2 and q.rc((v.t - v.a) * s, -46, 150 - (v.t - v.a) * s, 46, LR, RED, 0); q.ln((-20, 0), (0, 0), (0, -46), (150, -46), (150, 0), (172, 0), c=BLUE, w=2.2); q.tx(0, 17, n(v.a)); q.tx(150, 17, n(v.b)); q.tx(75, -54, "f_X(x)", c=BLUE); v.k == 2 and q.tx((v.t - v.a) * s, 17, n(v.t), c=RED); return q
@d
def gsn(v):
    q = Q("Gaussian density"); X = lambda z: 34 * z; f = lambda z: math.exp(-z * z / 2); Y = lambda y: -66 * y
    for e in ((1, -1) if v.two else (1,)): q.ln((X(e * v.k), 0), *[(X(e * (v.k + (3.4 - v.k) * i / 12)), Y(f(v.k + (3.4 - v.k) * i / 12))) for i in range(13)], (X(e * 3.4), 0), c=RED, w=1, fill=LR, close=True)
    q.ar((-125, 0), (130, 0), c="#555", w=1.1); q.cv(f, -3.4, 3.4, X, Y); q.ln((0, 0), (0, -66), c=GREY, w=1, d="4 3"); q.tx(0, 17, n(v.m)); q.tx(X(v.k), 17, n(v.m + v.k * v.s), c=RED); v.two and q.tx(X(-v.k), 17, n(v.m - v.k * v.s), c=RED); q.tx(135, 4, "mV", "s", z=12); return q
@d
def summ(v): q = Q("Two noise sources added"); q.tx(-6, -26, f"noise 1: {v.a} mV rms", "e", z=12); q.tx(-6, 34, f"noise 2: {v.b} mV rms", "e", z=12); q.ar((0, -30), (50, -30), (50, -10)); q.ar((0, 30), (50, 30), (50, 10)); q.sj(50, 0, w=None, s="+", nn="+"); q.ar((60, 0), (100, 0)); q.tx(106, 4, "sum", "s"); return q
@d
def amp(v):
    q = Q("AM envelope"); m = v.m; q.ar((-8, 0), (230, 0), c="#555", w=1.1); s = 30 / (1 + m) * 1.5; q.cv(lambda t: (1 + m * math.sin(t / 32)) * math.sin(t * .9), 0, 210, lambda t: t, lambda y: -s * y, k=420, w=1.1, c=GREY); [q.cv(lambda t: e * (1 + m * math.sin(t / 32)), 0, 210, lambda t: t, lambda y: -s * y, c=BLUE, w=2) for e in (1, -1)]; q.tx(110, 62, f"modulation index {n(m)}, carrier {v.P} kW"); return q

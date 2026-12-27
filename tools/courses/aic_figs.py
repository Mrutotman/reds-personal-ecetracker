"""Lesson figures for ECEN 351. Run: python3 tools/courses/aic_figs.py → content/aic/fig/*.svg"""
from figkit import *
S = "aic"
def L(k_, *a, **k): k_.line(list(a), **k)
def B(c, x, y, w, h, k, t="", fs=10.5): c.box(x, y, w, h, t, fc=F[k][0], ec=F[k][1], r=0, fs=fs)
def chain(c, T, per=4, w=2.9, g=.75, h=1.15, dy=2.4, fs=10.5):
    for i, (t, k, n_) in enumerate(T):
        r, q = divmod(i, per); q = q if r % 2 == 0 else per - 1 - q; x, y = q * (w + g), -r * dy; bx(c, x, y, w, h, t, k, fs); n_ and c.txt((x, y - h / 2 - .33), n_, fs=10, c="#555")
        if i < len(T) - 1: ar(c, (x, y - h / 2 - (.6 if n_ else 0)), (x, y - dy + h / 2)) if (i + 1) % per == 0 else ar(c, (x + w / 2, y), (x + w / 2 + g, y)) if r % 2 == 0 else ar(c, (x - w / 2, y), (x - w / 2 - g, y))
@fig
def steps(): c = Ckt(U=.42); chain(c, [("Deposit\na layer", 0, ""), ("Resist + light\nthrough mask", 2, ""), ("Etch or\nimplant", 1, ""), ("Clean,\nmake flat", 3, "")]); L(c, (10.95, -.6), (10.95, -1.35), (0, -1.35), c="#555", lw=1.4); ar(c, (0, -1.35), (0, -.6), "#555"); c.txt((5.5, -1.75), "repeat for each mask, 20 to 40 times", fs=10.5, c="#555"); c.save(S, "steps")
@fig
def cross():
    c = Ckt(U=.42); B(c, 0, 0, 14, 2.6, 4); c.txt((1, .4), "p-substrate", ha="left", fs=10.5); B(c, 7.4, .7, 6.2, 1.9, 2); c.txt((10.5, 1.05), "n-well", fs=10.5)
    for x, k, t in ((.5, 1, "p+"), (2.2, 0, "n+"), (5, 0, "n+"), (7.9, 1, "p+"), (10.4, 1, "p+"), (12.3, 0, "n+")): B(c, x, 1.95, 1.15, .65, k, t, 10)
    for x in (3.35, 9.05): w = 1.65 if x < 5 else 1.35; B(c, x, 2.6, w, .16, 5); B(c, x, 2.76, w, .5, 3, "poly", 9.5)
    for x, t in ((1.07, ""), (2.77, "GND"), (5.57, "out"), (8.47, "out"), (10.97, "VDD"), (12.87, "")): L(c, (x, 2.6), (x, 4), lw=3, c=GREY)
    for a, b, t in ((.8, 3.05, "GND"), (5.3, 8.75, "out"), (10.7, 13.15, "VDD")): c.box(a, 4, b - a, .55, t, fc="#cfd6e4", ec=GREY, r=0, fs=10.5)
    for x in (4.17, 9.72): L(c, (x, 3.26), (x, 5.2), c=GREEN, lw=1.8)
    L(c, (4.17, 5.2), (9.72, 5.2), c=GREEN, lw=1.8); c.txt((7, 5.5), "in", c=GREEN, fs=11); c.txt((4.1, -.45), "NMOS", bold=True, fs=11); c.txt((10, -.45), "PMOS", bold=True, fs=11); c.txt((.6, 5.5), "metal 1 in grey", ha="left", fs=10, c="#555"); c.save(S, "cross")
@fig
def layout():
    c = Ckt(U=.45); B(c, 0, 0, 7, 3.4, 3); c.txt((1, 3.75), "diffusion", c=GREEN, fs=10.5); B(c, 3, -.8, 1, 5, 1); c.txt((3.5, 4.55), "poly", c=RED, fs=10.5)
    for x in (.7, 1.9, 4.6, 5.8): [B(c, x, y, .5, .5, 5) for y in (.4, 1.45, 2.5)]
    ar(c, (3, -1.2), (4, -1.2), INK, 1.4, True); c.txt((3.5, -1.6), "L", bold=True); ar(c, (7.4, 0), (7.4, 3.4), INK, 1.4, True); c.txt((7.7, 1.7), "W", ha="left", bold=True); c.txt((1.5, -.4), "source", fs=10.5); c.txt((5.5, -.4), "drain", fs=10.5); c.save(S, "layout")
@fig
def curves():
    c = Ckt(U=.42); c.axes(-.2, 9.4, -.2, 5.6, yl="drain current"); c.txt((9.5, 0), "VDS", ha="left", fs=10.5); X = lambda v: v * 5; v = np.linspace(0, 1.75, 150)
    for vo, t in ((.15, "0.60 V"), (.25, "0.70 V"), (.35, "0.80 V")): i = np.where(v < vo, vo * v - v ** 2 / 2, vo ** 2 / 2) * (1 + .1 * v) * 66; c.plot(X(v), i, c=BLUE); c.txt((X(1.75) + .15, i[-1]), t, ha="left", fs=10.5, c=BLUE)
    o = np.linspace(0, .385, 50); c.plot(X(o), 66 * o ** 2 / 2 * (1 + .1 * o), c=RED, ls="--"); c.txt((2.1, 4.9), "VDS = Vov", c=RED, fs=10.5, ha="left"); c.txt((1, -.4), "triode", fs=10.5); c.txt((5.5, -.4), "saturation", fs=10.5); c.txt((9.45, 5.55), "VGS", fs=10.5, c=BLUE); c.save(S, "curves")
@fig
def mirror():
    c = Ckt(U=.45)
    mos(c, 0, 0, flip=True, t="M1"); mos(c, 3, 0, t="M2"); L(c, (1.1, 0), (1.9, 0)); L(c, (0, .9), (0, 2.4)); L(c, (0, 1.4), (1.5, 1.4), (1.5, 0)); c.dot((0, 1.4), (1.5, 0)); c.src((0, 2.4), (0, 4.1), None, kind="i") if 0 else (ar(c, (0, 3.6), (0, 2.3), BLUE, 2), c.txt((.25, 3.1), "I ref", ha="left", c=BLUE, fs=10.5)); ar(c, (3, 2.6), (3, 1), BLUE, 2); c.txt((3.25, 2), "I out", ha="left", c=BLUE, fs=10.5); c.gnd((0, -.9)); c.gnd((3, -.9)); c.txt((1.5, -2.2), "Simple", bold=True)
    c.at(7.5, 0); mos(c, 0, 0, flip=True, t="M1"); mos(c, 3, 0, t="M2"); mos(c, 0, 2.6, flip=True, t="M3"); mos(c, 3, 2.6, t="M4")
    for y in (0, 2.6): L(c, (1.1, y), (1.9, y)); L(c, (0, y + 1.3), (1.5, y + 1.3), (1.5, y)); c.dot((0, y + 1.3), (1.5, y))
    L(c, (0, .9), (0, 1.7)); L(c, (3, .9), (3, 1.7)); L(c, (0, 3.5), (0, 3.9)); ar(c, (0, 5), (0, 3.9), BLUE, 2); ar(c, (3, 5), (3, 3.55), BLUE, 2); c.txt((3.25, 4.4), "I out", ha="left", c=BLUE, fs=10.5); c.gnd((0, -.9)); c.gnd((3, -.9)); c.txt((1.5, -2.2), "Cascode", bold=True); c.save(S, "mirror")
def pair(c, x=0, y=0, top=True):
    mos(c, x, y, t="M1"); mos(c, x + 4, y, flip=True, t="M2"); L(c, (x, y - .9), (x + 4, y - .9)); mos(c, x + 2, y - 1.8 - .0, t="M5"); c.gnd((x + 2, y - 2.7)); c.dot((x + 2, y - .9)); mos(c, x, y + 2.6, p=True, flip=True, t="M3"); mos(c, x + 4, y + 2.6, p=True, t="M4"); L(c, (x + 1.1, y + 2.6), (x + 2.9, y + 2.6)); L(c, (x, y + .9), (x, y + 1.7)); L(c, (x + 4, y + .9), (x + 4, y + 1.7)); L(c, (x, y + 1.3), (x + 1.5, y + 1.3), (x + 1.5, y + 2.6)); c.dot((x, y + 1.3), (x + 1.5, y + 2.6), (x + 4, y + 1.3)); L(c, (x - .6, y + 3.5), (x + 4.6, y + 3.5)); c.txt((x + 2, y + 3.85), "VDD", fs=10.5)
    c.txt((x - 1.25, y), "in +" , ha="right", fs=10.5); c.txt((x + 5.25, y), "in −", ha="left", fs=10.5); c.txt((x + .75, y - 1.8), "bias", ha="right", fs=10.5)
@fig
def ota(): c = Ckt(U=.45); pair(c); L(c, (4, 1.3), (6.6, 1.3)); c.cap((6.6, 1.3), (6.6, -.9)); c.txt((7.2, .2), "CL", ha="left", fs=10.5); c.gnd((6.6, -.9)); c.txt((6.8, 1.5), "out", ha="left", fs=11, c=BLUE, bold=True); c.save(S, "ota")
@fig
def opamp():
    c = Ckt(U=.42); pair(c); mos(c, 9.6, 2.6, p=True, t="M6"); L(c, (4, 1.3), (7.6, 1.3)); L(c, (7.6, 1.3), (7.6, 2.6), (8.5, 2.6)); c.dot((7.6, 1.3)); L(c, (4.6, 3.5), (9.9, 3.5)); mos(c, 9.6, -1.8, t="M7"); L(c, (9.6, 1.7), (9.6, -.9)); c.gnd((9.6, -2.7)); c.txt((8.35, -1.8), "bias", ha="right", fs=10.5); L(c, (7.6, 1.3), (7.6, .4)); c.res((7.6, .4), (7.6, -.9)) if 0 else None
    L(c, (7.6, .4), (7.75, .4)); c.box(7.35, -.25, .5, .65, "", fc="white", ec=INK, r=0); c.txt((7.2, .08), "RZ", ha="right", fs=10); L(c, (7.6, -.25), (7.6, -.55), (8, -.55)); c.cap((8, -.55), (9.6, -.55)); c.txt((8.8, -.02), "CC", fs=10); c.dot((9.6, -.55)); L(c, (9.6, .6), (11.4, .6)); c.dot((9.6, .6)); c.txt((11.55, .6), "out", ha="left", c=BLUE, bold=True); c.txt((2, 4.6), "stage 1", fs=10.5, c="#555"); c.txt((9.6, 4.6), "stage 2", fs=10.5, c="#555"); c.save(S, "opamp")
@fig
def miller():
    c = Ckt(U=.42); c.poly([(0, 1.1), (0, -1.1), (2, 0)], fc=F[0][0], ec=BLUE); c.txt((.65, 0), "−A", fs=11); L(c, (-2.4, 0), (0, 0)); L(c, (2, 0), (3.6, 0)); L(c, (-1, 0), (-1, 2)); c.cap((-1, 2), (3, 2)); L(c, (3, 2), (3, 0)); c.dot((-1, 0), (3, 0)); c.txt((1, 2.7), "Cgd", fs=11); ar(c, (4.6, 0), (6, 0), "#555", 2); c.at(9, 0); c.poly([(0, 1.1), (0, -1.1), (2, 0)], fc=F[0][0], ec=BLUE); c.txt((.65, 0), "−A", fs=11); L(c, (-2.4, 0), (0, 0)); L(c, (2, 0), (3.2, 0)); c.cap((-1.2, 0), (-1.2, -1.9)); c.gnd((-1.2, -1.9)); c.dot((-1.2, 0)); c.txt((-.5, -1.5), "Cgd (1 + A)", ha="left", fs=11, c=RED, bold=True); c.save(S, "miller")
def bodeax(c, pm=False):
    f = np.linspace(0, 6, 300); X = lambda u: u * 1.45; p1, p2 = 2, (5.0 if pm else 9); g = 3 - .5 * np.log10(1 + 10 ** (2 * (f - p1))) - .5 * np.log10(1 + 10 ** (2 * (f - p2))); ph = -np.degrees(np.arctan(10 ** (f - p1)) + np.arctan(10 ** (f - p2))); return f, X, g, ph
@fig
def bode():
    c = Ckt(U=.42); f, X, g, ph = bodeax(c); c.axes(-.2, 9.2, -.6, 3.8, yl="gain, dB"); c.plot(X(f), g * 1.05, c=BLUE, lw=2.4); y = lambda p: -1.6 + p / 90 * 2.2; c.plot(X(f), y(ph), c=RED, lw=2.4); L(c, (0, y(0)), (8.9, y(0)), c=GREY, ls=":", lw=1); L(c, (0, y(-90)), (8.9, y(-90)), c=GREY, ls=":", lw=1); [L(c, (X(v), 3.4), (X(v), y(-100)), c=GREY, ls="--", lw=1.2) for v in (2, 5)]; c.dot((X(2), 3 * 1.05 - .16), (X(5), 0), (X(2), y(-45))); c.txt((X(2) + .2, 3.35), "−3 dB", ha="left", fs=10.5); c.txt((X(5) + .15, .4), "0 dB: unity gain", ha="left", fs=10.5); c.txt((X(2) + .2, y(-45) + .25), "−45°", ha="left", fs=10.5); c.txt((-.2, y(0)), "0°", ha="right", fs=10); c.txt((-.2, y(-90)), "−90°", ha="right", fs=10); c.txt((9.3, 0), "frequency", ha="left", fs=10.5); c.txt((3.3, 1.3), "−20 dB for\neach decade", ha="center", fs=10.5, c=BLUE); c.txt((X(2), y(-100) - .35), "f p", fs=10.5) if 0 else None; c.save(S, "bode")
@fig
def margin():
    c = Ckt(U=.42); f, X, g, ph = bodeax(c, True); c.axes(-.2, 9.2, -.9, 3.8, yl="gain, dB"); c.plot(X(f), g * 1.05, c=BLUE, lw=2.4); y = lambda p: -1.6 + p / 90 * 1.6; c.plot(X(f), y(ph), c=RED, lw=2.4); i = int(np.argmin(np.abs(g))); u, p = X(f[i]), ph[i]; L(c, (u, 3.2), (u, y(-190)), c=GREY, ls="--", lw=1.2); L(c, (0, y(-180)), (8.9, y(-180)), c=INK, ls=":", lw=1.4); c.txt((-.2, y(-180)), "−180°", ha="right", fs=10); c.txt((-.2, y(0)), "0°", ha="right", fs=10); ar(c, (u, y(-180)), (u, y(p)), GREEN, 2.4, True); c.txt((u - .25, (y(-180) + y(p)) / 2 - .1), "phase margin", ha="right", c=GREEN, bold=True, fs=11); c.dot((u, 0)); c.txt((u + .15, .4), "gain = 1", ha="left", fs=10.5); c.txt((9.3, 0), "frequency", ha="left", fs=10.5); c.save(S, "margin")
@fig
def bg():
    c = Ckt(U=.42); c.axes(-.2, 8.2, -.2, 5.4, yl="volts"); c.txt((8.3, 0), "temperature", ha="left", fs=10.5); [L(c, (0, a), (7.6, b), c=k, lw=2.3) for a, b, k in ((3, 1.9, RED), (1.2, 2.3, GREEN))]; t = np.linspace(0, 7.6, 60); c.plot(t, 4.35 - .012 * (t - 3.8) ** 2, c=BLUE, lw=2.6); [c.txt((7.75, y), n_, ha="left", fs=10.5, c=k) for y, n_, k in ((1.75, "VBE falls", RED), (2.4, "K · ΔVBE rises", GREEN), (4.2, "sum ≈ 1.2 V", BLUE))]; c.save(S, "bg")
@fig
def bgckt():
    c = Ckt(U=.42)
    for x in (0, 4): c.res((x, 4.6), (x, 2.6)); c.txt((x + .5, 3.6), "R2", ha="left", fs=10.5)
    L(c, (0, 4.6), (8.4, 4.6)); c.dot((4, 4.6)); L(c, (0, 2.6), (0, .7)); c.res((4, 2.4), (4, .9)); L(c, (4, 2.6), (4, 2.4)); L(c, (4, .9), (4, .7)); c.txt((4.5, 1.65), "R1", ha="left", fs=10.5)
    for x, t in ((0, "Q1  ×1"), (4, "Q2  ×8")): c.diode((x, .7), (x, -.9)); c.gnd((x, -.9)); c.txt((x + .5, -.1), t, ha="left", fs=10.5)
    c.poly([(7, 3.4), (7, 1.4), (8.8, 2.4)], fc="white"); c.txt((7.25, 2.9), "+", fs=11); c.txt((7.25, 1.9), "−", fs=11); L(c, (0, 2.9), (3.6, 2.9)); L(c, (4.4, 2.9), (7, 2.9)); th = np.linspace(math.pi, 0, 20); L(c, *[(4 + .4 * math.cos(a), 2.9 + .3 * math.sin(a)) for a in th]); L(c, (4, 1.9 + .65), (6, 2.55), (6, 1.9), (7, 1.9)); c.dot((0, 2.9), (4, 2.55)); L(c, (8.8, 2.4), (9.2, 2.4), (9.2, 4.6), (8.4, 4.6)); c.txt((9.4, 4.6), "Vref", ha="left", c=BLUE, bold=True); c.txt((-.25, 2.9), "A", ha="right", c=RED, bold=True); c.txt((3.75, 2.35), "B", ha="right", c=RED, bold=True); c.save(S, "bgckt")
@fig
def ldo():
    c = Ckt(U=.42); mos(c, 3, 3.2, p=True); L(c, (3, 4.1), (3, 4.7)); c.txt((3, 5), "Vin", fs=11); L(c, (3, 2.3), (3, 1.9)); L(c, (3, 1.9), (7, 1.9)); c.txt((7.2, 1.9), "Vout", ha="left", c=BLUE, bold=True); c.res((3, 1.9), (3, .1)); c.res((3, .1), (3, -1.7)); c.gnd((3, -1.7)); c.txt((3.5, 1), "R1", ha="left", fs=10.5); c.txt((3.5, -.8), "R2", ha="left", fs=10.5); c.poly([(-1.6, 4.2), (-1.6, 2.2), (.2, 3.2)], fc="white"); L(c, (.2, 3.2), (1.9, 3.2)); c.txt((-1.35, 3.7), "−", fs=11); c.txt((-1.35, 2.7), "+", fs=11); L(c, (-1.6, 3.7), (-2.6, 3.7)); c.txt((-2.75, 3.7), "Vref", ha="right", fs=11); L(c, (-1.6, 2.7), (-2.2, 2.7), (-2.2, .1), (3, .1)); c.dot((3, .1), (3, 1.9), (5.8, 1.9)); c.cap((5.8, 1.9), (5.8, .1)); c.gnd((5.8, .1)); c.txt((6.4, 1), "C", ha="left", fs=10.5); c.save(S, "ldo")
@fig
def centroid():
    c = Ckt(U=.42)
    for j, (P, t) in enumerate((("AABB", "bad: centers differ"), ("ABBA", "good: same center"))):
        y = -j * 2.7
        for i, x in enumerate(P): k = 0 if x == "A" else 2; B(c, i * 1.6, y, 1.4, 1.2, k, x, 12)
        for q, k, dy in (("A", BLUE, -.3), ("B", ORANGE, -.3)): xs = [i * 1.6 + .7 for i, x in enumerate(P) if x == q]; m = sum(xs) / len(xs); c.arrow((m + (0 if j == 0 else (-.15 if q == "A" else .15)), y - .75), (m + (0 if j == 0 else (-.15 if q == "A" else .15)), y - .05), c=k, lw=2.2)
        c.txt((6.8, y + .6), t, ha="left", fs=11, c=GREEN if j else RED)
    ar(c, (0, 1.75), (6.2, 1.75), "#555"); c.txt((3.1, 2.1), "VT grows this way", fs=10.5, c="#555"); c.save(S, "centroid")
@fig
def flow(): c = Ckt(U=.42); chain(c, [("Schematic", 0, "Xschem"), ("Simulation", 0, "ngspice"), ("Layout", 2, "Magic, KLayout"), ("DRC", 1, "rules"), ("LVS", 1, "same circuit?"), ("PEX", 2, "wire R and C"), ("Simulate\nagain", 0, "ngspice"), ("GDSII", 3, "to the foundry")], dy=2.8); c.save(S, "flow")
if __name__ == "__main__": main()

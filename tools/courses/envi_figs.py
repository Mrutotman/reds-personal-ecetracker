"""Lesson figures for ENSC 025. Run: python3 tools/courses/envi_figs.py → content/envi/fig/*.svg"""
from figkit import *
S = "envi"
def L(k_, *a, **k): k_.line(list(a), **k)
BR = "#8a5a2b"
def layers(c, T, w0, w1, h=1.0, fs=11):
    n = len(T); f = lambda j: (w0 + (w1 - w0) * j / n) / 2
    for i, (t, k) in enumerate(T): a, b, y = f(i), f(i + 1), -i * h; c.poly([(-a, y), (a, y), (b, y - h), (-b, y - h)], fc=F[k][0], ec=F[k][1]); c.txt((0, y - h / 2 - .02), t, fs=fs)
@fig
def levels():
    c = Ckt(U=.42); N_ = [("Biosphere", 0), ("Biome", 3), ("Ecosystem", 2), ("Community", 1), ("Population", 0), ("Organism", 3)]
    for i, (t, k) in enumerate(N_): w, h = 12 - i * 1.75, 7.2 - i * 1.2; c.box(-w / 2, 0, w, h, "", fc=F[k][0], ec=F[k][1], r=.3); c.txt((0, h - .55), t, fs=11, bold=i == 5)
    c.save(S, "levels")
@fig
def pyramid():
    c = Ckt(U=.45); layers(c, [("20 kJ", 1), ("200 kJ", 2), ("2,000 kJ", 0), ("20,000 kJ", 3)], 1.4, 8, 1.15); [c.txt((4.3, -.58 - 1.15 * i), t, ha="left", fs=10.5) for i, t in enumerate(["snake (level 4)", "frogs", "grasshoppers", "plants (level 1)"])]; c.arrow((-4.9, -4.5), (-4.9, 0), c=ORANGE, lw=2); c.txt((-5.1, -2.2), "10% goes up", ha="right", fs=10.5, c=ORANGE); c.save(S, "pyramid")
@fig
def ncycle():
    c = Ckt(U=.42); bx(c, 5, 5, 4.2, 1.1, "N₂ in the air (78%)", 0); bx(c, 0, 2.4, 3.2, 1.1, "Ammonia", 2); bx(c, 0, -1, 3.2, 1.1, "Nitrate", 1); bx(c, 10, 1, 3.6, 1.3, "Plants, then\nanimals", 3); ar(c, (3.4, 4.45), (.6, 3)); c.txt((1.5, 4.25), "fixation", ha="right", fs=10.5, c=BLUE); ar(c, (0, 1.85), (0, -.45)); c.txt((-.2, .7), "nitrification", ha="right", fs=10.5, c=BLUE); ar(c, (1.65, -.9), (8.15, .7)); c.txt((5.6, -.55), "assimilation", fs=10.5, c=BLUE); ar(c, (8.15, 1.4), (1.65, 2.3)); c.txt((7.4, 2.15), "ammonification (decay)", fs=10.5, c=BLUE); ar(c, (1.3, -.4), (4.7, 4.4), col=RED); c.txt((4.55, 3.3), "denitrification", ha="left", fs=10.5, c=RED); c.save(S, "ncycle")
@fig
def popgrow():
    c = Ckt(U=.42); c.axes(-.2, 8.2, -.2, 5.6, yl="N"); c.txt((8.3, 0), "time", ha="left", fs=10.5); t = np.linspace(0, 7.8, 120); K, n0, r = 4, .25, .85; c.plot(t, K / (1 + (K / n0 - 1) * np.exp(-r * t)), c=BLUE, lw=2.4); e = t[n0 * np.exp(r * t) < 5.2]; c.plot(e, n0 * np.exp(r * e), c=ORANGE, lw=2.4); L(c, (0, K), (8, K), c=RED, ls="--", lw=1.3); c.txt((8.1, K), "K", c=RED, ha="left"); th = math.log(K / n0 - 1) / r; c.dot((th, K / 2)); c.txt((th + .3, K / 2 - .1), "K/2: fastest", ha="left", fs=10.5); c.txt((3.1, 5), "exponential (J)", ha="right", c=ORANGE, fs=10.5); c.txt((6.6, 3.35), "logistic (S)", ha="left", c=BLUE, fs=10.5); c.save(S, "popgrow")
@fig
def atm():
    c = Ckt(U=.42); Y = [0, 1.2, 3.4, 5.4, 7.4]; X = lambda T: 5.4 + (T + 20) / 40
    for (a, b), (t, k) in zip(zip(Y, Y[1:]), [("Troposphere", 0), ("Stratosphere", 3), ("Mesosphere", 4), ("Thermosphere", 2)]): c.box(0, a, 8.6, b - a, "", fc=F[k][0], ec=F[k][1], r=0); c.txt((.25, (a + b) / 2), t, ha="left", fs=11)
    [c.txt((-.2, y), h, ha="right", fs=10) for y, h in zip(Y, ["0 km", "12", "50", "85", ""])]; L(c, *[(X(T), y) for T, y in ((15, 0), (-57, 1.2), (-57, 1.6), (-3, 3.4), (-90, 5.4), (20, 7.3))], c=RED, lw=2.2, z=6); c.txt((7.3, 6.8), "temperature", c=RED, fs=10.5); c.txt((7.1, 2.2), "ozone layer", c=GREEN, fs=10.5, bold=True); c.txt((7.3, .6), "weather", fs=10.5, c=BLUE); c.save(S, "atm")
@fig
def watercycle():
    c = Ckt(U=.42); c.poly([(0, 0), (4.6, 0), (4.6, 1), (0, 1)], fc=F[0][0], ec=BLUE); c.poly([(4.6, 0), (4.6, 1.1), (8, 2), (10.4, 4.1), (12, 3.4), (12, 0)], fc="#efe3d3", ec=BR); c.txt((2.2, .5), "sea", c=BLUE); c.poly([(4.7, .15), (4.7, .75), (12, 1.2), (12, .15)], fc="#cfe2f7", ec="none", z=2); c.txt((9, .6), "groundwater", fs=10.5, c=BLUE)
    for x, y in ((2.2, 5.6), (9.8, 6.2)): [c.circ((x + a, y + b), r_, fc="white", ec=GREY, lw=1.2, z=3) for a, b, r_ in ((-.8, 0, .5), (.8, 0, .5), (0, .25, .7))]; c.poly([(x - .9, y - .42), (x + .9, y - .42), (x + .9, y + .3), (x - .9, y + .3)], fc="white", ec="none", z=4)
    ar(c, (2.2, 1.2), (2.2, 4.8), ORANGE, 2); c.txt((2.4, 3), "evaporation", ha="left", c=ORANGE, fs=10.5); ar(c, (3.8, 5.8), (8, 6.2), GREY); c.txt((5.9, 6.45), "wind", fs=10, c="#555"); [L(c, (9 + .5 * i, 5.5), (8.8 + .5 * i, 4.7), c=BLUE, lw=1.8) for i in range(4)]; c.txt((8.4, 5.1), "rain", ha="right", c=BLUE, fs=10.5); ar(c, (8.2, 2.45), (5, 1.45), BLUE, 2); c.txt((6.2, 2.45), "runoff", c=BLUE, fs=10.5); ar(c, (10.4, 3.4), (10.4, 1.5), BLUE, 2); c.txt((10.2, 2.2), "infiltration", ha="right", c=BLUE, fs=10.5) if 0 else c.txt((10.55, 2.3), "soaks in", ha="left", c=BLUE, fs=10.5); ar(c, (11.7, 3.9), (11.7, 5.5), GREEN, 2); c.txt((11.9, 4.7), "transpiration", ha="left", c=GREEN, fs=10.5); c.save(S, "watercycle")
@fig
def soil():
    c = Ckt(U=.42)
    for i, (t, n_, f, h) in enumerate((("O", "leaves and humus", "#5b4a3a", .7), ("A", "topsoil: dark, rich", "#8a6a4a", 1.2), ("E", "washed out (some soils)", "#cdb89a", .9), ("B", "subsoil: clay, minerals", "#c98f5a", 1.4), ("C", "broken rock", "#d9c7a8", 1.2), ("R", "solid rock", "#b9bcc4", .9))): y = -sum((.7, 1.2, .9, 1.4, 1.2, .9)[:i + 1]); c.box(0, y, 3, h, "", fc=f, ec=INK, r=0); c.txt((1.5, y + h / 2), t, bold=True, c="white" if i < 2 else INK); c.txt((3.3, y + h / 2), n_, ha="left", fs=11)
    [L(c, (.4 + .5 * i, 0), (.3 + .5 * i, .5), c=GREEN, lw=1.8) for i in range(6)]; c.save(S, "soil")
@fig
def sag():
    c = Ckt(U=.42); c.axes(-.2, 9.4, -.2, 5.2, yl="DO"); c.txt((9.5, 0), "distance", ha="left", fs=10.5); t = np.linspace(0, 12, 200); D = .3 * 9 / (.5 - .3) * (np.exp(-.3 * t) - np.exp(-.5 * t)) + .6 * np.exp(-.5 * t); y = 4.4 - D * 1.02; x = 1 + t * .66; L(c, (0, 4.4), (9, 4.4), c=GREY, ls="--", lw=1.2); c.txt((9.1, 4.4), "saturation", ha="left", fs=10.5, c="#555"); L(c, (0, 4.3), (1, 4.3), c=BLUE, lw=2.4); c.plot(x, y, c=BLUE, lw=2.4); L(c, (1, 4.3), (1, y[0]), c=BLUE, lw=2.4); i = int(np.argmin(y)); c.dot((x[i], y[i])); c.txt((x[i], y[i] - .45), "lowest DO", fs=10.5); c.arrow((1, 5.4), (1, 4.6), c=RED, lw=2); c.txt((1.2, 5.3), "waste enters", ha="left", c=RED, fs=10.5); c.txt((7, 2.55), "river recovers", fs=10.5, c=BLUE); c.save(S, "sag")
@fig
def greenhouse():
    c = Ckt(U=.42); c.box(0, 0, 11, .8, "Earth", fc=F[3][0], ec=GREEN, r=0, fs=11); c.box(0, 3.4, 11, .9, "greenhouse gases: CO₂, CH₄, N₂O, H₂O", fc=F[2][0], ec=ORANGE, r=0, fs=11); ar(c, (.8, 6.4), (2.6, .85), ORANGE, 2.4); c.txt((1.5, 5.9), "sunlight", ha="left", c=ORANGE, fs=10.5); ar(c, (4.6, .85), (4.6, 3.35), RED, 2.4); c.txt((4.8, 2), "infrared", ha="left", c=RED, fs=10.5); ar(c, (7.6, 3.35), (8.4, .85), RED, 2.4); c.txt((8.4, 2.2), "sent back", ha="left", c=RED, fs=10.5); ar(c, (6.8, 4.35), (6.8, 6.4), RED, 1.4); c.txt((7, 5.6), "some heat to space", ha="left", c=RED, fs=10.5); c.save(S, "greenhouse")
@fig
def eia():
    c = Ckt(U=.42); T = [("Screening", 0, "covered or not?"), ("Scoping", 0, "which effects?"), ("Baseline and\nprediction", 2, "measure, model"), ("Mitigation\nplan", 2, "avoid, reduce"), ("Review", 1, "EMB, public"), ("Decision", 1, "ECC or denial"), ("Build", 3, "with conditions"), ("Monitoring", 3, "MMT, reports")]
    for i, (t, k, n_) in enumerate(T):
        r, q = divmod(i, 4); q = q if r == 0 else 3 - q; x, y = q * 3.7, -r * 3; bx(c, x, y, 2.9, 1.2, t, k, 10.5); c.txt((x, y - .95), n_, fs=10, c="#555")
        if i < 7: (ar(c, (x + 1.45, y), (x + 2.25, y)) if r == 0 and q < 3 else ar(c, (x + 1.6, y), (x + 1.6, y - 3)) if 0 else ar(c, (x, y - 1.3), (x, y - 2.4)) if i == 3 else ar(c, (x - 1.45, y), (x - 2.25, y)))
    c.save(S, "eia")
@fig
def pillars():
    c = Ckt(U=.42); import math as m
    for (x, y), k, t, p in (((0, 1.7), 3, "Environment", (0, 3.75)), ((-1.6, -.9), 0, "Society", (-3.1, -1.8)), ((1.6, -.9), 2, "Economy", (3.1, -1.8))): c.circ((x, y), 3, fc="none", ec=F[k][1], lw=2); c.txt(p, t, bold=True, c=F[k][1])
    [c.txt(p, t, fs=10) for p, t in (((-1.9, 1.05), "bearable"), ((1.9, 1.05), "viable"), ((0, -2.4), "equitable"))]; c.txt((0, -.15), "sustainable", bold=True, fs=10); c.save(S, "pillars")
@fig
def hierarchy(): c = Ckt(U=.45); layers(c, [("Prevention", 3), ("Reuse", 3), ("Recycling, composting", 0), ("Energy recovery", 2), ("Disposal", 1)], 9, 2.8, 1.0); c.arrow((-5.2, -4.8), (-5.2, 0), c="#555"); c.txt((-5.4, -2.4), "better", ha="right", fs=10.5); c.save(S, "hierarchy")
@fig
def lca():
    c = Ckt(U=.42); T = [("Raw\nmaterial", 4), ("Making", 0), ("Transport", 2), ("Use", 3), ("End of life", 1)]; P = [(5 * math.sin(2 * pi_ * i / 5), 3 * math.cos(2 * pi_ * i / 5)) for i in range(5)]
    for i, ((t, k), (x, y)) in enumerate(zip(T, P)): bx(c, x, y, 2.9, 1.2, t, k, 11)
    for a, b, k in (((1.5, 2.8), (4.2, 1.6), INK), ((4.6, .25), (3.7, -1.75), INK), ((1.4, -2.43), (-1.4, -2.43), INK), ((-3.7, -1.75), (-4.6, .25), INK), ((-4.2, 1.6), (-1.5, 2.8), GREEN)): ar(c, a, b, k, 1.8)
    c.txt((-3.5, 2.55), "recycle", c=GREEN, fs=10.5, ha="right"); c.txt((0, .2), "energy and water in,\nemissions and waste out,\nat every step", fs=10.5, c="#555"); c.save(S, "lca")
pi_ = math.pi
if __name__ == "__main__": main()

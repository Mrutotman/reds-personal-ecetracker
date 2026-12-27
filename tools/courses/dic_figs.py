"""Lesson figures for ECEN 451. Run: python3 tools/courses/dic_figs.py → content/dic/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "dic"
def gate(c, x, y, kind, s=1, inv=False):
    """AND / OR body, input side at x, output at x + 1.6s. Returns the output point."""
    t = np.linspace(-math.pi / 2, math.pi / 2, 30)
    if kind == "and": P = [(x, y - .7 * s), (x + .8 * s, y - .7 * s), *[(x + .8 * s + .7 * s * math.cos(a), y + .7 * s * math.sin(a)) for a in t], (x, y + .7 * s)]; o = x + 1.5 * s
    else: u = np.linspace(0, 1, 20); P = [*[(x + 1.6 * s * v, y - .7 * s * (1 - v ** 2.2)) for v in u], *[(x + 1.6 * s * v, y + .7 * s * (1 - v ** 2.2)) for v in u[::-1]], *[(x + .3 * s * math.sin(math.pi * v), y + .7 * s * (1 - 2 * v)) for v in u]]; o = x + 1.6 * s
    c.poly(P, fc="white"); inv and c.circ((o + .12, y), .12, fc="white"); return o + (.24 if inv else 0), y
@fig
def inverter():
    c = Ckt(U=.42); mos(c, 0, 1.4, p=True); mos(c, 0, -1); L(c, (0, .5), (0, -.1)); L(c, (-1.1, 1.4), (-1.1, -1)); L(c, (-2, .2), (-1.1, .2)); L(c, (0, .2), (1.2, .2)); c.dot((0, .2), (-1.1, .2)); L(c, (-.5, 2.3), (.5, 2.3)); c.txt((0, 2.65), "VDD", fs=10.5); c.gnd((0, -1.9)); c.txt((-2.15, .2), "in", ha="right", c=BLUE, bold=True); c.txt((1.35, .2), "out", ha="left", c=BLUE, bold=True); c.txt((.35, 1.4), "PMOS", ha="left", fs=10); c.txt((.35, -1), "NMOS", ha="left", fs=10)
    c.at(6, -1.8); c.axes(-.2, 5.2, -.2, 5, yl="out"); c.txt((5.3, 0), "in", ha="left", fs=10.5); x = np.linspace(0, 4.5, 200); y = 4.2 / (1 + np.exp((x - 2.1) * 4.6)); c.plot(x, y, c=BLUE, lw=2.4); L(c, (0, 0), (4.4, 4.4), c=GREY, ls="--", lw=1.2); c.dot((2.1, 2.1)); c.txt((2.4, 2.05), "VM", ha="left", fs=11, bold=True)
    for a, t in ((1.45, "VIL"), (2.75, "VIH")): L(c, (a, 0), (a, 4.2 / (1 + math.exp((a - 2.1) * 4.6))), c=RED, ls=":", lw=1.3); c.txt((a, -.4), t, fs=10.5, c=RED)
    c.save(S, "inverter")
@fig
def nand():
    c = Ckt(U=.42)
    for k, x0 in ((0, 0), (1, 9)):
        c.at(x0, 0)
        if k == 0:
            for x, t in ((0, "A"), (2.6, "B")): mos(c, x, 2.4, p=True); L(c, (x, 3.3), (x, 3.6)); c.txt((x - 1.2, 2.4), t, ha="right", fs=10.5)
            L(c, (-.4, 3.6), (3, 3.6)); L(c, (0, 1.5), (0, 1.1), (3.8, 1.1)); L(c, (2.6, 1.5), (2.6, 1.1)); c.dot((2.6, 1.1), (1.3, 1.1)); L(c, (1.3, 1.1), (1.3, .7)); mos(c, 1.3, -.2); mos(c, 1.3, -2); c.gnd((1.3, -2.9)); c.txt((.1, -.2), "A", ha="right", fs=10.5); c.txt((.1, -2), "B", ha="right", fs=10.5); c.txt((3.95, 1.1), "out", ha="left", c=BLUE, bold=True); c.txt((1.3, 3.95), "VDD", fs=10.5); c.txt((1.3, -4), "NAND2", bold=True)
        else:
            mos(c, 1.3, 2.7, p=True); mos(c, 1.3, .9, p=True); c.txt((.1, 2.7), "A", ha="right", fs=10.5); c.txt((.1, .9), "B", ha="right", fs=10.5); L(c, (.7, 3.6), (1.9, 3.6)); c.txt((1.3, 3.95), "VDD", fs=10.5); L(c, (1.3, 0), (1.3, -.4)); L(c, (0, -.4), (3.8, -.4)); c.dot((1.3, -.4), (2.6, -.4))
            for x, t in ((0, "A"), (2.6, "B")): L(c, (x, -.4), (x, -.8)); mos(c, x, -1.7); c.gnd((x, -2.6)); c.txt((x - 1.2, -1.7), t, ha="right", fs=10.5)
            c.txt((3.95, -.4), "out", ha="left", c=BLUE, bold=True); c.txt((1.3, -4), "NOR2", bold=True)
    c.save(S, "nand")
@fig
def timing():
    c = Ckt(U=.42); L(c, (0, 3), (5, 3), (5.3, 4.2), (9.5, 4.2), (9.8, 3), (11, 3), c=INK, lw=2.1); c.txt((-.3, 3.6), "clk", ha="right"); e = 5.15
    for a, b, k in ((0, 3, 4), (3.2, 7.1, 3), (7.3, 11, 4)): c.poly([(a, 1.6), (a + .2, 2.2), (b - .2, 2.2), (b, 1.6), (b - .2, 1), (a + .2, 1)], fc=F[k][0], ec=F[k][1])
    c.txt((5.1, 1.6), "data stable", fs=10.5); c.txt((1.5, 1.6), "may change", fs=10); c.txt((9.1, 1.6), "may change", fs=10); c.txt((-.3, 1.6), "D", ha="right"); [L(c, (x, 4.5 if x == e else 2.4), (x, -.2), c=RED if x == e else GREY, ls="--", lw=1.2) for x in (3.7, e, 6.4)]
    ar(c, (3.7, .2), (e, .2), BLUE, 1.8, True); c.txt((4.4, -.3), "setup", c=BLUE, fs=10.5); ar(c, (e, .2), (6.4, .2), ORANGE, 1.8, True); c.txt((5.85, -.3), "hold", c=ORANGE, fs=10.5); c.save(S, "timing")
@fig
def fsm():
    c = Ckt(U=.42); X = [0, 3.6, 7.2, 10.8]
    for x, t, n_ in zip(X, ("S0", "S1", "S2", "S3"), ("start", "1", "10", "101")): c.circ((x, 0), .85, fc=F[0][0], ec=BLUE); c.txt((x, .18), t, bold=True, fs=11); c.txt((x, -.32), n_, fs=10, c="#555")
    for i, t in enumerate("101"): ar(c, (X[i] + .9, 0), (X[i + 1] - .9, 0)); c.txt(((X[i] + X[i + 1]) / 2, .35), t, fs=11)
    def arc(a, b, h, t, k): u = np.linspace(0, 1, 40); P = [(a + (b - a) * v, math.copysign(.8, h) + (h - math.copysign(.8, h)) * 4 * v * (1 - v)) for v in u]; c.line(P[:-2], c=k, lw=1.7); ar(c, P[-4], P[-1], k); c.txt(((a + b) / 2, h + math.copysign(.35, h)), t, fs=10.5, c=k)
    arc(X[3] - .2, X[1] + .3, 2.6, "1: found, and the last 1 starts again", GREEN); arc(X[3] + .1, X[2] + .2, -1.9, "0", INK); arc(X[2] - .3, X[0] + .1, -2.5, "0", INK); c.save(S, "fsm")
@fig
def elmore():
    c = Ckt(U=.42); c.src((0, 0), (0, 2.2), None); c.gnd((0, 0)); x = 0
    for i in range(3): c.res((x, 2.2), (x + 3, 2.2)); c.txt((x + 1.5, 2.9), f"R{i + 1}", fs=11); x += 3; c.dot((x, 2.2)); c.cap((x, 2.2), (x, 0)); c.gnd((x, 0)); c.txt((x + .55, .6), f"C{i + 1}", ha="left", fs=11)
    L(c, (9, 2.2), (10.2, 2.2)); c.txt((10.35, 2.2), "end", ha="left", c=BLUE, bold=True); c.txt((5, -1.3), "delay = R1 (C1 + C2 + C3) + R2 (C2 + C3) + R3 C3", fs=10.5); c.save(S, "elmore")
@fig
def array():
    c = Ckt(U=.42); bx(c, 0, 2, 1.9, 4.2, "Row\ndecoder", 0)
    for i in range(4):
        y = 3.6 - i * 1.05; L(c, (.95, y), (8, y), c=RED if i == 1 else GREY, lw=2.2 if i == 1 else 1.4); [B(c, 2 + j * 1.5, y - .6, .9, .55, 2 if (i, j) == (1, 2) else 5) for j in range(4)]
    for j in range(4): L(c, (3.05 + j * 1.5, 3.9), (3.05 + j * 1.5, -.55), c=BLUE if j == 2 else GREY, lw=2.2 if j == 2 else 1.4)
    bx(c, 4.9, -1, 6.4, .9, "Column multiplexer, sense amplifiers", 3); ar(c, (4.9, -1.45), (4.9, -2.3)); c.txt((5.1, -2.05), "data", ha="left", fs=10.5); ar(c, (-2.4, 2), (-1, 2)); c.txt((-2.5, 2), "row\naddress", ha="right", fs=10.5); ar(c, (.4, -1), (1.65, -1)); c.txt((.3, -1), "column\naddress", ha="right", fs=10.5); c.txt((8.15, 2.55), "wordline", ha="left", c=RED, fs=10.5); c.txt((6.05, 4.25), "bitline", c=BLUE, fs=10.5); c.save(S, "array")
@fig
def sram():
    c = Ckt(U=.45)
    for x, d, t in ((0, 1, "Q"), (3.6, -1, "Q'")): mos(c, x, 1.6, p=True, flip=d > 0); mos(c, x, -.9, flip=d > 0); L(c, (x, .7), (x, 0)); g = x + 1.1 * d; L(c, (g, 1.6), (g, -.9)); c.gnd((x, -1.8)); c.txt((x - .3 * d, 1.6), "pull-up", ha="right" if d > 0 else "left", fs=9.5); c.txt((x - .3 * d, -.9), "driver", ha="right" if d > 0 else "left", fs=9.5)
    L(c, (0, .5), (2.5, .5)); L(c, (1.1, .15), (3.6, .15)); c.dot((0, .5), (2.5, .5), (3.6, .15), (1.1, .15)); L(c, (-.6, 2.5), (4.2, 2.5)); c.txt((1.8, 2.85), "VDD", fs=10.5)
    for x, y, d, t in ((-3.2, .5, -1, "BL"), (6.8, .15, 1, "BL'")):
        x1 = 0 if d < 0 else 3.6; m = x - d * 1.5; L(c, (x1, y), (m + (-d) * .5, y)); L(c, (m - d * .5, y), (m - d * .5, y + .3)); L(c, (m + d * .5, y + .3), (m + d * .5, y), (x, y)); L(c, (m - .5, y + .3), (m + .5, y + .3), lw=2.8); L(c, (m - .38, y + .48), (m + .38, y + .48), lw=2); L(c, (m, y + .48), (m, 3.6), c=RED, lw=1.8); c.dot((x, y)); L(c, (x, 3.2), (x, -2.2), c=BLUE, lw=2.2); c.txt((x, -2.6), t, c=BLUE, bold=True); c.txt((m, y - .4), "access", fs=9.5)
    L(c, (-3.8, 3.6), (7.4, 3.6), c=RED, lw=2.2); c.txt((7.5, 3.6), "wordline", ha="left", c=RED, fs=10.5); c.txt((.15, .8), "Q", ha="left", fs=11, bold=True); c.txt((3.45, -.2), "Q'", ha="right", fs=11, bold=True); c.save(S, "sram")
@fig
def hdl(): c = Ckt(U=.42); chain(c, [("Specification", 4, ""), ("RTL", 0, "Verilog, VHDL"), ("Testbench", 2, "Icarus, GTKWave"), ("Synthesis", 1, "Yosys"), ("FPGA", 3, "try it fast"), ("or ASIC flow", 3, "OpenLane")], per=3, w=3.3, dy=2.8); c.save(S, "hdl")
@fig
def rtl2gds(): c = Ckt(U=.42); chain(c, [("RTL", 0, ""), ("Synthesis", 0, "gates"), ("Floorplan", 2, "size, pins"), ("Placement", 2, "cells in rows"), ("Clock tree", 2, "low skew"), ("Routing", 2, "wires"), ("Sign-off", 1, "STA, DRC, LVS"), ("GDSII", 3, "to the foundry")], dy=2.8); c.save(S, "rtl2gds")
@fig
def fault():
    c = Ckt(U=.45); o = gate(c, 0, 1, "and"); p = gate(c, 3.6, .3, "or"); L(c, (-1.4, 1.35), (0, 1.35)); L(c, (-1.4, .65), (0, .65)); L(c, o, (2.6, 1), (2.6, .65), (3.75, .65)); L(c, (-1.4, -.7), (2.6, -.7), (2.6, -.05), (3.75, -.05)); L(c, p, (6.6, .3)); [c.txt((-1.55, y), t, ha="right", fs=11) for y, t in ((1.35, "A = 0"), (.65, "B = 0"), (-.7, "C = 1"))]; c.txt((.6, -.72), "×", c=RED, fs=17, bold=True); c.txt((.6, -1.25), "stuck at 0", c=RED, fs=10.5); c.txt((6.75, .55), "good chip: 1", ha="left", c=GREEN, fs=11); c.txt((6.75, .05), "bad chip: 0", ha="left", c=RED, fs=11); c.save(S, "fault")
@fig
def scan():
    c = Ckt(U=.42)
    for i in range(3):
        x = i * 4.4; c.poly([(x, -.75), (x, .75), (x + .8, .4), (x + .8, -.4)], fc=F[2][0], ec=ORANGE); bx(c, x + 2.1, 0, 1.3, 1.5, "FF", 0); L(c, (x + .8, 0), (x + 1.45, 0)); L(c, (x + 2.75, 0), (x + 3.4, 0)); c.txt((x + .28, .4), "0", fs=9.5); c.txt((x + .28, -.4), "1", fs=9.5); ar(c, (x + 3.4, 0), (x + 3.4, 1.7), "#555", 1.4); ar(c, (x - .4, 1.7), (x - .4, .4), "#555", 1.4) if 0 else L(c, (x - .5, 1.7), (x - .5, .4), (x, .4), c="#555", lw=1.4)
        if i < 2: L(c, (x + 3.4, 0), (x + 3.4, -.4), (x + 4.4, -.4), c=RED, lw=2.2); c.dot((x + 3.4, 0))
    c.box(-.9, 1.7, 13.6, .9, "logic of the chip", fc=F[4][0], ec=GREY, r=0, fs=11); ar(c, (-1.7, -.4), (0, -.4), RED, 2.2); c.txt((-1.8, -.4), "scan in", ha="right", c=RED, fs=10.5); ar(c, (12.2, 0), (13.6, 0), RED, 2.2); c.txt((13.7, 0), "scan out", ha="left", c=RED, fs=10.5); c.save(S, "scan")
if __name__ == "__main__": main()

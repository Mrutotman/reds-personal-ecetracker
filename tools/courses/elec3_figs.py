"""Lesson figures for ECEN 310. Run: python3 tools/courses/elec3_figs.py → content/elec3/fig/*.svg"""
from figkit import *
S = "elec3"; pi = math.pi
def L(k_, *a, **k): k_.line(list(a), **k)
@fig
def scr_():
    c = Ckt(U=.42); scr(c, 0, 0); c.lab((0, 1), "anode A", "t", .15); c.lab((0, -1), "cathode K", "b", .15); c.lab((1.2, -.8), "gate G", "r", .12, fs=10.5)
    for i, (t, k) in enumerate((("P", 1), ("N", 0), ("P", 1), ("N", 0))): bx(c, 5, 1.2 - .8 * i, 1.6, .8, t, k, 11, 0)
    L(c, (5, 1.6), (5, 2.2)); c.lab((5, 2.2), "A", "t", .12); L(c, (5, -1.6), (5, -2.2)); c.lab((5, -2.2), "K", "b", .12); L(c, (5.8, -.4), (6.6, -.4)); c.lab((6.6, -.4), "G", "r", .12)
    c.bjt((10.3, 1.1), "pnp"); c.bjt((12.2, -.7)); L(c, (10.85, 2.1), (10.85, 2.6)); c.lab((10.85, 2.6), "A", "t", .12); L(c, (10.85, .1), (10.85, -.7), (11.4, -.7)); L(c, (12.75, .3), (12.75, .6), (9.2, .6), (9.2, 1.1), (9.5, 1.1)); L(c, (12.75, -1.7), (12.75, -2.2)); c.lab((12.75, -2.2), "K", "b", .12); L(c, (10.85, -.7), (9.6, -.7)); c.dot((10.85, -.7)); c.lab((9.6, -.7), "G", "l", .12); c.save(S, "scr")
@fig
def vi():
    c = Ckt(U=.42); c.axes(-5, 6, -2.6, 4.6, xl="V", yl="I"); L(c, (0, 0), (4.4, .35), (4.7, .8), c=BLUE, lw=2.2); L(c, (4.7, .8), (1.1, 1.0), c=BLUE, lw=1.6, ls="--"); L(c, (1.1, 1.0), (1.15, 1.4), (1.5, 4.3), c=BLUE, lw=2.2); L(c, (0, 0), (-4, -.3), (-4.3, -.6), (-4.4, -2.5), c=BLUE, lw=2.2); c.txt((1.8, 3.4), "on", ha="left", c=GREEN); c.txt((2.6, .55), "off (blocking)", fs=10, c="#555"); L(c, (4.7, .8), (4.7, 0), c=GREY, ls=":", lw=1); c.txt((4.7, -.35), "V_BO", fs=10.5); L(c, (0, 1), (1.1, 1), c=GREY, ls=":", lw=1); c.txt((-.15, 1), "I_H", ha="right", fs=10.5); c.txt((-3.9, -1.7), "reverse\nbreakdown", ha="left", fs=10, c="#555"); c.save(S, "vi")
@fig
def phase():
    c = Ckt(U=.4); W = 2.4; x = np.linspace(0, 4 * pi, 400); X = x * W / pi; y = 1.5 * np.sin(x); a = pi / 3
    c.axes(-.3, 10.4, -1.9, 2, xl="t", yl="v"); c.plot(X, y, c=GREY, lw=1.2, ls="--")
    for k in (0, 1):
        m = (x >= 2 * pi * k + a) & (x <= 2 * pi * k + pi); x0 = (2 * pi * k + a) * W / pi; c.poly([(x0, 0), *zip(X[m], y[m]), ((2 * k + 1) * W, 0)], fc=LBLUE, ec=BLUE); c.dim_ = 0; c.arrow((2 * k * W, -.45), (x0, -.45), c=RED, lw=1.1, both=True, head=7); c.txt(((2 * k * W + x0) / 2, -.8), "α", c=RED)
    c.txt((W * .72, .5), "on", c=BLUE, fs=10); c.txt((1.5 * W, -1.75), "off", c="#555", fs=10); c.save(S, "phase")
@fig
def dimmer():
    c = Ckt(U=.42); c.src((0, 0), (0, 4), "ac", kind="ac"); L(c, (0, 4), (1.2, 4)); c.circ((1.8, 4), .5, fc=LYEL, ec=ORANGE); L(c, (1.2, 4), (1.3, 4)); L(c, (1.45, 3.65), (2.15, 4.35), c=ORANGE, z=5); L(c, (1.45, 4.35), (2.15, 3.65), c=ORANGE, z=5); c.txt((1.8, 4.8), "lamp"); L(c, (2.3, 4), (8, 4)); c.res((3.8, 4), (3.8, 1.9), "R", "l"); c.arrow((3.3, 2.55), (4.4, 3.4), c=INK, lw=1.2, head=8); c.cap((3.8, 1.9), (3.8, 0), "C", "l"); c.dot((3.8, 4), (3.8, 1.9)); L(c, (3.8, 1.9), (4.6, 1.9)); c.box(4.6, 1.45, 1.2, .9, "DIAC", fc="white", ec=INK, fs=10, r=0); scr(c, 8, 2.6, triac=True); c.txt((9.1, 2.8), "TRIAC", ha="left", fs=10.5); L(c, (8, 4), (8, 3.6)); L(c, (8, 1.6), (8, 0), (0, 0)); L(c, (5.8, 1.9), (6.4, 1.9), (6.4, 1.2), (9.2, 1.2), (9.2, 1.8)); c.dot((3.8, 0)); c.save(S, "dimmer")
def ujts(c, x, y):
    L(c, (x, y - .55), (x, y + .55), lw=3); L(c, (x, y + .35), (x + .6, y + .35), (x + .6, y + 1)); L(c, (x, y - .35), (x + .6, y - .35), (x + .6, y - 1)); c.arrow((x - .9, y + .45), (x, y + .05), c=INK, lw=1.5, head=11)
@fig
def ujt():
    c = Ckt(U=.42); ujts(c, 0, 0); c.lab((.6, 1), "B2", "t", .12); c.lab((.6, -1), "B1", "b", .12); c.lab((-.9, .45), "E", "l", .12)
    c.res((5, 2.2), (5, .1), "R_B2", "r"); c.res((5, .1), (5, -2), "R_B1", "r"); c.dot((5, .1)); c.diode((3, .1), (5, .1), "", "t"); c.lab((3, .1), "E", "l", .15); c.lab((5, 2.2), "B2", "t", .12); c.lab((5, -2), "B1", "b", .12); c.txt((3.95, .7), "V_D", fs=10.5); c.txt((4.3, -.5), "ηV_BB", fs=10, c=RED, ha="right")
    c.at(9.4, -1.8); c.axes(-.2, 5.2, -.2, 4.4, xl="I_E", yl="V_E"); t = np.linspace(0, 1, 40); L(c, (0, 0), (.25, 3.4), c=BLUE, lw=2.2); c.plot(.25 + 2.6 * t, 3.4 - 2.6 * (1 - (1 - t) ** 2.4), c=BLUE); L(c, (2.85, .8), (4.6, 1.5), c=BLUE, lw=2.2); c.dot((.25, 3.4), (2.85, .8)); c.txt((.45, 3.65), "peak point", ha="left", fs=10); c.txt((2.95, .45), "valley point", fs=10); c.txt((1.6, 2.4), "negative\nresistance", ha="left", fs=10, c=RED); c.save(S, "ujt")
@fig
def relax():
    c = Ckt(U=.42); L(c, (0, 5), (3.6, 5)); c.txt((1.8, 5.35), "+V_BB"); c.res((0, 5), (0, 2.7), "R", "l"); c.cap((0, 2.7), (0, 0), "C", "l"); c.dot((0, 2.7)); L(c, (0, 2.7), (2.1, 2.7)); ujts(c, 3, 2.25); c.res((3.6, 5), (3.6, 3.25), "R_2", "r"); c.res((3.6, 1.25), (3.6, 0), "R_1", "r") if 0 else c.res((3.6, 1.25), (3.6, -.4), "R_1", "r"); L(c, (0, 0), (0, -.4), (3.6, -.4)); L(c, (3.6, 1.25), (5, 1.25)); c.dot((3.6, 1.25)); c.lab((5, 1.25), "pulse", "r", .12, RED)
    c.at(8.4, 0); T = 2; tt = np.linspace(0, 1, 30)
    for i in range(3): c.plot(i * T + tt * T, 3 + 2 * (1 - np.exp(-1.6 * tt)) / (1 - math.exp(-1.6)), c=BLUE); L(c, (i * T + T, 5), (i * T + T, 3), c=BLUE, lw=2); L(c, (i * T, 0), (i * T + T - .02, 0), (i * T + T, 1.5), (i * T + T + .15, 0), c=RED, lw=1.8)
    c.txt((-.2, 4), "v_E", ha="right", c=BLUE); c.txt((-.2, .6), "v_B1", ha="right", c=RED); c.txt((6.2, 5), "V_P", ha="left", fs=10.5); c.txt((6.2, 3), "V_V", ha="left", fs=10.5); c.arrow((T, 2.4), (2 * T, 2.4), c="#555", lw=1.1, both=True, head=7); c.txt((1.5 * T, 2.05), "T", fs=10.5); c.save(S, "relax")
@fig
def opto():
    c = Ckt(U=.42); L(c, (1.6, -.6), (6, -.6), (6, 2.8), (1.6, 2.8), (1.6, -.6), c=GREY, ls="--"); c.res((-1.6, 2.2), (1.6, 2.2), "R_F", "t"); c.term((-1.6, 2.2), "logic", "l"); L(c, (1.6, 2.2), (2.3, 2.2), (2.3, 1.8)); c.diode((2.3, 2.2), (2.3, .2), "", "l", kind="led"); L(c, (2.3, .2), (2.3, 0), (1, 0)); c.gnd((1, 0)); c.bjt((4.9, 1.1)); [c.arrow((3.1, 1.45 - .45 * i), (3.95, 1.45 - .45 * i), c=ORANGE, lw=1.4, head=8) for i in range(2)]; L(c, (5.45, 2.1), (5.45, 2.2), (7.2, 2.2)); c.res((7.2, 4.4), (7.2, 2.2), "R_C", "r"); c.txt((7.2, 4.7), "+V_CC"); c.dot((7.2, 2.2)); L(c, (7.2, 2.2), (8.4, 2.2)); c.lab((8.4, 2.2), "V_out", "r", .12); L(c, (5.45, .1), (5.45, 0), (7.2, 0)); c.gnd((7.2, 0)); c.txt((3.8, 3.15), "light only", fs=10, c=ORANGE); c.save(S, "opto")
@fig
def solar():
    c = Ckt(U=.42); v = np.linspace(0, .62, 200); i = 9 - 9 * np.exp((v - .62) / .035); X, Y = v * 12, i * .4; c.axes(-.3, 8.6, -.3, 4.6, xl="V", yl="I"); c.plot(X, Y, c=BLUE); p = v * i; k = int(np.argmax(p)); c.plot(X, p / p[k] * 3.1, c=ORANGE, ls="--", lw=1.6); c.poly([(0, 0), (X[k], 0), (X[k], Y[k]), (0, Y[k])], fc="#eef4fb", ec=GREY, lw=.8, z=1); c.dot((X[k], Y[k])); c.txt((X[k] + .25, Y[k] + .2), "maximum power", ha="left", fs=10.5, c=RED); c.txt((-.2, 3.6), "I_sc", ha="right", fs=10.5); c.txt((7.44, -.35), "V_oc", fs=10.5); c.txt((2.6, .95), "P = V I", fs=10.5, c=ORANGE); c.save(S, "solar")
@fig
def bridge():
    c = Ckt(U=.42); T_, B, Lf, Rg = (2.5, 5), (2.5, 0), (0, 2.5), (5, 2.5)
    for a, b, k in ((T_, Lf, 0), (Lf, B, 1), (T_, Rg, 1), (Rg, B, 0)): c.res(a, b)
    for x, y, t in ((.6, 4.2, "R_1"), (.6, .8, "R_2"), (4.4, 4.2, "R_3"), (4.4, .8, "R_4")): c.txt((x, y), t)
    c.dot(T_, B, Lf, Rg); L(c, T_, (2.5, 5.6)); c.txt((2.5, 5.9), "V_ex"); c.gnd((2.5, 0)); L(c, Lf, (0, 2.5), (-.7, 2.5), (-.7, -1.6), (7.4, -1.6), (7.4, 2), (8, 2)); L(c, Rg, (6, 2.5), (6, 3), (8, 3)); opamp(c, 8, 2.5, 1.1); L(c, (9.43, 2.5), (10.6, 2.5)); c.lab((10.6, 2.5), "V_o", "r", .15); c.txt((8.6, 4.4), "instrumentation\namplifier", fs=10, c="#555"); c.save(S, "bridge")
@fig
def lvdt():
    c = Ckt(U=.42); c.ind((0, 1.2), (0, 3.4), "", n=5) if 0 else None; c.src((-2.4, 1.1), (-2.4, 3.3), "ac"); c.ind((0, 3.3), (0, 1.1), "", "r"); L(c, (-2.4, 3.3), (0, 3.3)); L(c, (-2.4, 1.1), (0, 1.1)); c.txt((-.5, 2.2), "primary", ha="right", fs=10) if 0 else c.txt((-1.2, 3.65), "primary", fs=10.5); bx(c, 1.7, 2.2, .7, 2.6, "core", 4, 9.5); c.arrow((1.7, 3.7), (1.7, 4.5), c=RED, lw=1.5, both=True); c.txt((1.95, 4.15), "motion", ha="left", c=RED, fs=10.5); c.ind((3.4, 2.35), (3.4, 4.45), ""); c.ind((3.4, .0), (3.4, 2.1), ""); L(c, (3.4, 4.45), (5.6, 4.45)); L(c, (3.4, 0), (4.4, 0), (4.4, 0)); c.txt((3.95, 3.4), "S1", ha="left"); c.txt((3.95, 1.05), "S2", ha="left"); L(c, (3.4, 2.35), (3.4, 2.1)); L(c, (4.4, 0), (5.6, 0)); c.term((5.6, 4.45)); c.term((5.6, 0)); c.txt((5.9, 2.2), "V_1 − V_2", ha="left"); c.save(S, "lvdt")
@fig
def daq(): c = Ckt(U=.42); flowrow(c, [("Sensors", 4, "mV, Ω, mA"), ("Signal\nconditioning", 0, "amplify, filter"), ("Multiplexer", 2, "one at a time"), ("Sample\nand hold", 0, ""), ("ADC", 1, "number"), ("Computer", 3, "store, control")], w=2.7, g=.65); c.save(S, "daq")
@fig
def inamp():
    c = Ckt(U=.42)
    for s in (1, -1):
        y = 2.2 * s; c.poly([(0, y + 1), (0, y - 1), (1.5, y)], fc="white"); c.txt((.25, y + .5 * s), "+", fs=10); c.txt((.25, y - .5 * s), "−", fs=10); L(c, (-1.4, y + .5 * s), (0, y + .5 * s)); c.lab((-1.4, y + .5 * s), "V_1" if s > 0 else "V_2", "l", .12); L(c, (0, y - .5 * s), (-.6, y - .5 * s), (-.6, .8 * s), (2.6, .8 * s)); c.dot((2.6, .8 * s)); c.res((2.6, .8 * s), (2.6, y), "R", "r"); L(c, (1.5, y), (2.6, y)); c.dot((2.6, y)); c.res((2.6, y), (5.2, y), "R_a", "t")
    c.res((2.6, .8), (2.6, -.8), "R_G", "r", c=RED); c.poly([(6, 1), (6, -1), (7.5, 0)], fc="white"); c.txt((6.25, .5), "−", fs=10); c.txt((6.25, -.5), "+", fs=10); L(c, (5.2, 2.2), (5.2, .5), (6, .5)); L(c, (5.2, -2.2), (5.2, -.5), (6, -.5)); c.dot((5.2, 2.2), (5.2, -2.2)); c.res((5.2, 2.2), (8.4, 2.2), "R_a", "t"); L(c, (8.4, 2.2), (8.4, 0)); L(c, (7.5, 0), (9.2, 0)); c.dot((8.4, 0)); c.lab((9.2, 0), "V_o", "r", .12); c.res((5.2, -2.2), (8.4, -2.2), "R_a", "b"); c.gnd((8.4, -2.2)); c.save(S, "inamp")
@fig
def loop():
    c = Ckt(U=.42); bx(c, 0, 2.2, 3, 1.3, "Transmitter", 0); c.txt((0, 3.2), "in the field", fs=10, c="#555"); L(c, (1.5, 2.6), (9, 2.6), (9, 2.4)); c.batt((9, .2), (9, 2.6), "24 V", "r"); L(c, (9, .2), (9, -.6), (7, -.6)); c.res((7, -.6), (3.8, -.6), "250 Ω", "t"); L(c, (3.8, -.6), (2.2, -.6), (2.2, 1.8), (1.5, 1.8)); c.arrow((3.6, 2.6), (5, 2.6), c=RED, lw=1.8); c.txt((4.3, 3), "4 to 20 mA", c=RED); L(c, (3.9, -.6), (3.9, -1.3), c=GREY); L(c, (6.9, -.6), (6.9, -1.3), c=GREY); c.txt((5.4, -1.7), "1 to 5 V to the ADC", fs=10.5, c="#333"); c.save(S, "loop")
@fig
def plc():
    c = Ckt(U=.42); c.box(-5.2, -1.9, 10.4, 4.2, None, fc="#fbfcfe", ec=INK); bx(c, -3.6, 0, 2.2, 2.8, "Input\nmodule", 3); bx(c, 0, 0, 2.6, 2.8, "CPU\nand memory", 0); bx(c, 3.6, 0, 2.2, 2.8, "Output\nmodule", 1); ar(c, (-2.5, 0), (-1.3, 0)); ar(c, (1.3, 0), (2.5, 0)); c.txt((0, 1.85), "PLC (24 V power supply)", bold=True)
    for i, t in enumerate(("push buttons", "limit switches", "sensors")): y = 1 - i; ar(c, (-6.4, y), (-4.7, y)); c.txt((-6.55, y), t, ha="right", fs=10.5)
    for i, t in enumerate(("contactors", "lamps", "valves")): y = 1 - i; ar(c, (4.7, y), (6.4, y)); c.txt((6.55, y), t, ha="left", fs=10.5)
    ar(c, (0, -1.4), (0, -2.9), both=True); c.txt((0, -3.2), "HMI, SCADA, other PLCs", fs=10.5); c.save(S, "plc")
@fig
def scan():
    c = Ckt(U=.42); P = [((0, 2.2), "1  Read inputs", 3), ((4.6, 0), "2  Run program", 0), ((0, -2.2), "3  Write outputs", 1), ((-4.6, 0), "4  Checks,\ncommunication", 4)]; [bx(c, x, y, 3.6, 1.2, t, k) for (x, y), t, k in P]
    ar(c, (1.8, 1.9), (4, .6)); ar(c, (4, -.6), (1.8, -1.9)); ar(c, (-1.8, -1.9), (-4, -.6)); ar(c, (-4, .6), (-1.8, 1.9)); c.txt((0, 0), "one scan:\n1 to 20 ms", c="#555", fs=10.5); c.save(S, "scan")
def con(c, x, y, t, nc=False): [L(c, (x + k, y - .35), (x + k, y + .35), lw=2) for k in (-.18, .18)]; nc and L(c, (x - .32, y - .38), (x + .32, y + .38)); c.txt((x, y + .7), t, fs=10.5)
@fig
def ladder():
    c = Ckt(U=.42); L(c, (0, -2.3), (0, 1.2), lw=2.6, c=BLUE); L(c, (9, -2.3), (9, 1.2), lw=2.6, c=BLUE); L(c, (0, 0), (1.62, 0)); con(c, 1.8, 0, "Start"); L(c, (1.98, 0), (4.62, 0)); con(c, 4.8, 0, "Stop OK"); L(c, (4.98, 0), (7.05, 0)); c.circ((7.4, 0), .35); c.txt((7.4, .7), "M", fs=10.5); L(c, (7.75, 0), (9, 0)); L(c, (.8, 0), (.8, -1.6), (1.62, -1.6)); con(c, 1.8, -1.6, "M"); L(c, (1.98, -1.6), (2.9, -1.6), (2.9, 0)); c.dot((.8, 0), (2.9, 0)); c.txt((3.1, -1.6), "seal-in contact", ha="left", c=RED, fs=10.5); c.save(S, "ladder")
@fig
def ton():
    c = Ckt(U=.42)
    for i, (t, P, k) in enumerate((("input", [(0, 1), (1, 5), (0, 6)], INK), ("TON", [(0, 3), (1, 3), (0, 6)], BLUE), ("TOF", [(0, 1), (1, 7), (0, 4)], RED), ("TP", [(0, 1), (1, 2), (0, 9)], GREEN))): dig(c, -1.9 * i, P, col=k); c.txt((-.3, -1.9 * i + .4), t, ha="right", c=k)
    for a, b, y in ((1, 3, -2.25), (6, 8, -4.15), (1, 3, -6.05)): c.arrow((a, y), (b, y), c="#777", lw=1, both=True, head=6); c.txt(((a + b) / 2, y - .28), "T", fs=9.5)
    c.save(S, "ton")
@fig
def bms():
    c = Ckt(U=.42); bx(c, 0, 4, 6.4, 1.1, "Server, operator screens, reports", 0); c.box(-7, 2.35, 14, .5, None, fc=LBLUE, ec=BLUE, r=0); c.txt((0, 2.6), "Ethernet: BACnet/IP", fs=10); ar(c, (0, 3.45), (0, 2.88), both=True)
    for i, (t, L_) in enumerate((("DDC\nair handling", "sensors, dampers,\nvalves, fan drives"), ("DDC\nchiller plant", "pumps, flow\nmeters"), ("DDC\nlighting", "KNX, DALI,\noccupancy sensors"), ("Gateway\nfire, security", "panels of other\nsystems"))): x = -5.4 + 3.6 * i; bx(c, x, .9, 3, 1.3, t, 2, 10.5); ar(c, (x, 2.33), (x, 1.57), both=True); ar(c, (x, .25), (x, -.6), both=True); bx(c, x, -1.3, 3.3, 1.35, L_, 3, 10)
    [c.txt((-7.6, y), t, ha="right", fs=10.5, c="#555") for y, t in ((4, "management"), (.9, "automation"), (-1.3, "field"))]; c.save(S, "bms")
@fig
def hvac():
    c = Ckt(U=.42); bx(c, 0, 2.4, 3.6, 1.2, "Condenser", 1); bx(c, 5, 0, 2.6, 1.3, "Compressor", 4); bx(c, 0, -2.4, 3.6, 1.2, "Evaporator", 0); bx(c, -5, 0, 2.6, 1.3, "Expansion\nvalve", 2)
    for P, k in (([(5, .65), (5, 2.4), (1.8, 2.4)], RED), ([(-1.8, 2.4), (-5, 2.4), (-5, .65)], RED), ([(-5, -.65), (-5, -2.4), (-1.8, -2.4)], BLUE), ([(1.8, -2.4), (5, -2.4), (5, -.65)], BLUE)): c.line(P[:2], c=k, lw=2.2); c.arrow(P[1], P[2], c=k, lw=2.2)
    ar(c, (0, 3), (0, 4), ORANGE, 2); c.txt((.25, 3.6), "heat to outside", ha="left", fs=10.5); ar(c, (0, -4), (0, -3), ORANGE, 2); c.txt((.25, -3.6), "heat from the room", ha="left", fs=10.5); c.txt((0, .3), "red: high pressure\nblue: low pressure", fs=10, c="#555"); ar(c, (7.6, 0), (6.3, 0)); c.txt((7.7, 0), "electric\npower", ha="left", fs=10.5); c.save(S, "hvac")
@fig
def scada():
    c = Ckt(U=.42); bx(c, 0, 0, 3, 1.4, "Master station\n(MTU)", 0); bx(c, -4.8, 1, 2.8, 1.1, "HMI screens", 3); bx(c, -4.8, -1, 2.8, 1.1, "Historian", 4); ar(c, (-3.4, 1), (-1.5, .35), both=True); ar(c, (-3.4, -1), (-1.5, -.35), both=True); c.circ((3.9, 0), 1.05, fc="#fbfcfe", ec=GREY); c.txt((3.9, 0), "radio, fiber,\ncellular", fs=9.5); ar(c, (1.5, 0), (2.85, 0), both=True)
    for y, t, f in ((2, "RTU 1", "pump station"), (0, "RTU 2", "substation"), (-2, "PLC", "treatment plant")): bx(c, 8, y, 2.2, 1.1, t, 2); ar(c, (4.85, y * .22), (6.9, y), both=True); ar(c, (9.1, y), (10, y), both=True); c.txt((10.15, y), f, ha="left", fs=10.5)
    c.save(S, "scada")
@fig
def fire():
    c = Ckt(U=.42); bx(c, 0, 0, 3, 3.2, "Fire alarm\ncontrol panel", 1); [(bx(c, -5.8, y, 4.2, .9, t, 2, 10.5), ar(c, (-3.7, y), (-1.5, y * .8))) for y, t in ((1.7, "smoke detectors"), (.57, "heat detectors"), (-.57, "manual call points"), (-1.7, "sprinkler flow switch"))]; [(bx(c, 5.4, y, 3.4, .9, t, 3, 10.5), ar(c, (1.5, y * .8), (3.7, y))) for y, t in ((1.7, "horns and strobes"), (.57, "lifts, smoke fans"), (-.57, "door release"), (-1.7, "fire station link"))]; ar(c, (0, -2.7), (0, -1.6)); c.txt((0, -3), "mains and battery (24 h + alarm)", fs=10.5); c.save(S, "fire")
if __name__ == "__main__": main()

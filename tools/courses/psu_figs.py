"""Lesson figures for ECEN 352. Run: python3 tools/courses/psu_figs.py → content/psu/fig/*.svg"""
from figkit import *
S = "psu"; pi = math.pi
def L(k_, *a, **k): k_.line(list(a), **k)
def out(c, x, y=3, cap=True):
    """Output capacitor and load from (x, y) to ground at y = 0. Returns the right end."""
    L(c, (x, y), (x + 1.8, y)); c.cap((x, y), (x, 0), "C", "l"); c.res((x + 1.8, y), (x + 1.8, 0), "load", "r"); c.dot((x, y), (x, 0)); c.txt((x + 1.8, y + .4), "V_o"); return x + 1.8
@fig
def blocks():
    c = Ckt(U=.42); flowrow(c, [("60 Hz\ntransformer", 4, "large"), ("Rectifier,\ncapacitor", 2, ""), ("Linear\nregulator", 1, "drops the rest")], w=2.8, g=.8, y=2); c.txt((-2.2, 2), "linear", ha="right", bold=True); flowrow(c, [("Rectifier,\ncapacitor", 2, ""), ("Fast\nswitch", 0, "50 kHz to MHz"), ("Small\ntransformer", 4, "isolation"), ("Rectifier,\nfilter", 2, "")], w=2.8, g=.8, y=-1.2); c.txt((-2.2, -1.2), "switching", ha="right", bold=True); L(c, (10.8, -1.8), (10.8, -3), (3.6, -3)); ar(c, (3.6, -3), (3.6, -2.4)); c.txt((7.2, -2.7), "feedback, pulse width", fs=10); c.save(S, "blocks")
@fig
def linear():
    c = Ckt(U=.42); c.term((0, 3), "V_in", "l"); L(c, (0, 3), (1.8, 3)); bx(c, 3, 3, 2.4, 1.1, "Pass\ntransistor", 1, 10.5); L(c, (4.2, 3), (9.4, 3)); c.term((9.4, 3), "V_out", "r"); c.res((8, 3), (8, 1), "R_1", "r"); c.res((8, 1), (8, -1), "R_2", "r"); c.gnd((8, -1)); c.dot((8, 3), (8, 1)); c.poly([(5.6, 1.6), (5.6, -.4), (3.8, .6)], fc="white"); c.txt((4.95, .6), "error\namp", fs=9); L(c, (8, 1), (5.6, 1)); L(c, (3.8, .6), (3, .6)); ar(c, (3, .6), (3, 2.45)); L(c, (5.6, .2), (6.3, .2), (6.3, -.6)); c.txt((6.3, -.95), "reference", fs=10.5); c.save(S, "linear")
@fig
def lm317():
    c = Ckt(U=.42); c.term((0, 3), "V_in", "l"); L(c, (0, 3), (2, 3)); bx(c, 3.4, 3, 2.8, 1.4, "LM317", 0); c.txt((2.2, 3.95), "IN", fs=9.5); c.txt((4.6, 3.95), "OUT", fs=9.5); c.txt((2.85, 1.95), "ADJ", fs=9.5); L(c, (4.8, 3), (8.4, 3)); c.term((8.4, 3), "V_o", "r"); c.res((6.6, 3), (6.6, .9), "R_1", "r"); c.res((6.6, .9), (6.6, -1.2), "R_2", "r"); c.gnd((6.6, -1.2)); L(c, (3.4, 2.3), (3.4, .9), (6.6, .9)); c.dot((6.6, 3), (6.6, .9)); c.txt((5.9, 1.95), "1.25 V", c=RED, ha="right", fs=10.5); c.save(S, "lm317")
@fig
def thermal():
    c = Ckt(U=.42); c.src((0, 0), (0, 3), "heat P_D", kind="i"); L(c, (0, 3), (1, 3)); c.res((1, 3), (3.8, 3), "θ_JC", "t"); c.res((3.8, 3), (6.6, 3), "θ_CS", "t"); c.res((6.6, 3), (9.4, 3), "θ_SA", "t"); c.dot((1, 3), (3.8, 3), (6.6, 3), (9.4, 3)); L(c, (9.4, 3), (9.4, 0), (0, 0)); [c.txt((x, 2.45), t, fs=10.5, c=RED) for x, t in ((1, "T_J"), (3.8, "case"), (6.6, "sink"))]; c.txt((9.6, 2.5), "air T_A", fs=10.5, c=RED, ha="left"); c.save(S, "thermal")
@fig
def buck():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3), "V_in"); L(c, (0, 3), (.6, 3)); c.switch((.6, 3), (3, 3), "Q"); L(c, (3, 3), (3.4, 3)); c.diode((3.4, 0), (3.4, 3), "D", "l"); c.dot((3.4, 3), (3.4, 0)); c.ind((3.4, 3), (6.4, 3), "L", "t"); x = out(c, 6.4); L(c, (0, 0), (x, 0)); c.at(.8, -4.4); c.axes(-.2, 6.6, -.2, 3.2, xl="t", yl="i_L"); P = [(0, 1.2)]
    for i in range(2): P += [(3 * i + 1.2, 2.4), (3 * i + 3, 1.2)]
    c.line(P, c=BLUE, lw=2.2); L(c, (0, 1.8), (6, 1.8), c=RED, ls="--", lw=1.2); c.txt((6.1, 1.8), "I_o", ha="left", c=RED); c.txt((.6, .4), "on", fs=10); c.txt((2.1, .4), "off", fs=10); L(c, (1.2, 0), (1.2, 2.4), c=GREY, ls=":", lw=1); L(c, (3, 0), (3, 1.2), c=GREY, ls=":", lw=1); c.save(S, "buck")
@fig
def boost():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3), "V_in"); c.ind((0, 3), (3.2, 3), "L", "t"); c.switch((3.2, 3), (3.2, 0), "Q", "l"); c.dot((3.2, 3), (3.2, 0)); c.diode((3.2, 3), (6, 3), "D", "t"); x = out(c, 6); L(c, (0, 0), (x, 0)); c.save(S, "boost")
@fig
def bboost():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3), "V_in"); c.switch((0, 3), (3.2, 3), "Q", "t"); c.ind((3.2, 0), (3.2, 3), "L", "r"); c.dot((3.2, 3), (3.2, 0)); c.diode((6, 3), (3.2, 3), "D", "t"); x = out(c, 6); c.txt((x + .2, 3.4), "(negative)", ha="left", fs=10, c=RED); L(c, (0, 0), (x, 0)); c.save(S, "bboost")
def tr(c, x, y0=.9, y1=3.1, flip=False):
    c.ind((x, y0), (x, y1), ""); c.ind((x + 1.2, y1), (x + 1.2, y0), ""); [L(c, (x + .5 + k, y0 + .1), (x + .5 + k, y1 - .1), lw=1.8, c=GREY) for k in (0, .18)]; c.circ((x + .28, y1 - .1), .07, fc=INK); c.circ((x + .92, (y0 + .1) if flip else (y1 - .1)), .07, fc=INK)
@fig
def flyback():
    c = Ckt(U=.42); c.batt((0, -1), (0, 3.6), "V_in"); L(c, (0, 3.6), (3, 3.6), (3, 3.1)); tr(c, 3, flip=True); c.switch((3, .9), (3, -1), "Q", "l"); L(c, (0, -1), (3, -1)); c.txt((3, 4), "N_p", fs=10.5); c.txt((4.4, 4), "N_s", fs=10.5); L(c, (4.2, 3.1), (4.2, 3.6), (4.8, 3.6)); c.diode((4.8, 3.6), (7, 3.6), "D", "t"); L(c, (4.2, .9), (4.2, 0), (8.8, 0)); L(c, (7, 3.6), (8.8, 3.6)); c.cap((7, 3.6), (7, 0), "C", "l"); c.res((8.8, 3.6), (8.8, 0), "load", "r"); c.dot((7, 3.6), (7, 0)); c.save(S, "flyback")
@fig
def forward():
    c = Ckt(U=.42); c.batt((0, -1), (0, 3.6), "V_in"); L(c, (0, 3.6), (3, 3.6), (3, 3.1)); tr(c, 3); c.switch((3, .9), (3, -1), "Q", "l"); L(c, (0, -1), (3, -1)); L(c, (4.2, 3.1), (4.2, 3.6), (4.6, 3.6)); c.diode((4.6, 3.6), (6.6, 3.6), "D_1", "t"); c.diode((6.6, 0), (6.6, 3.6), "D_2", "l"); c.dot((6.6, 3.6), (6.6, 0)); c.ind((6.6, 3.6), (9.4, 3.6), "L", "t"); L(c, (4.2, .9), (4.2, 0), (11.2, 0)); L(c, (9.4, 3.6), (11.2, 3.6)); c.cap((9.4, 3.6), (9.4, 0), "C", "l"); c.res((11.2, 3.6), (11.2, 0), "load", "r"); c.dot((9.4, 3.6), (9.4, 0)); c.save(S, "forward")
@fig
def gap():
    c = Ckt(U=.42); c.poly([(0, 0), (5, 0), (5, 1.55), (4, 1.55), (4, 1), (1, 1), (1, 3), (4, 3), (4, 2.45), (5, 2.45), (5, 4), (0, 4)], fc=LGREY, ec=GREY); [L(c, (-.2, .9 + .37 * i), (1.2, 1.1 + .37 * i), c=ORANGE, lw=2.4, z=5) for i in range(6)]; c.txt((-.5, 2), "N", ha="right", c=ORANGE); c.arrow((5.4, 1.55), (5.4, 2.45), c=RED, lw=1.3, both=True, head=8); c.txt((5.65, 2), "gap l_g", ha="left", c=RED)
    c.at(10, .6); c.axes(-.2, 5.4, -.2, 3.6, xl="H (current)", yl="B"); x = np.linspace(0, 5, 100); c.plot(x, 2.8 * np.tanh(x / .8), c=GREY); c.plot(x, 2.8 * np.tanh(x / 2.6), c=BLUE); c.txt((.9, 3), "no gap", ha="left", c="#555", fs=10.5); c.txt((2.6, 1.6), "with gap", ha="left", c=BLUE, fs=10.5); c.save(S, "gap")
@fig
def loopc():
    c = Ckt(U=.42); flowrow(c, [("Error amplifier,\ncompensator", 0, ""), ("PWM\ncomparator", 2, ""), ("Switches", 1, ""), ("L C filter", 4, "")], w=3.1, g=1.2); ar(c, (-3, 0), (-1.55, 0)); c.txt((-3.1, 0), "V_ref", ha="right"); ar(c, (14.45, 0), (16, 0)); c.txt((16.1, 0), "V_o", ha="left"); L(c, (15.2, 0), (15.2, -2), (10, -2)); c.dot((15.2, 0)); bx(c, 8.4, -2, 3.2, .9, "divider R_1, R_2", 5, 10.5); L(c, (6.8, -2), (0, -2)); ar(c, (0, -2), (0, -.6)); ar(c, (4.3, 1.6), (4.3, .6)); c.txt((4.3, 1.9), "ramp", fs=10.5); c.txt((6.45, .45), "D", fs=10.5); c.save(S, "loopc")
@fig
def bode():
    c = Ckt(U=.42); f = np.linspace(0, 6, 200); g = 2.6 - .75 * f; c.axes(-.2, 6.6, -2.2, 3.2, yl="gain (dB)"); c.plot(f, g, c=BLUE); x0 = 2.6 / .75; L(c, (x0, 0), (x0, -5.9), c=GREY, ls=":", lw=1.1); c.dot((x0, 0)); c.txt((x0 + .15, .35), "crossover f_c", ha="left", fs=10.5)
    c.at(0, -4); L(c, (0, -2.4), (6.4, -2.4), c="#444", lw=1); p = -1 - 1.8 / (1 + np.exp(-(f - 4.9) * 1.8)); c.plot(f, p, c=RED); c.txt((6.4, -2.75), "log f", fs=10.5, c="#444"); c.txt((-.2, -2.4), "−180°", ha="right", fs=10.5); c.txt((-.2, -1), "−90°", ha="right", fs=10.5); y = -1 - 1.8 / (1 + math.exp(-(x0 - 4.9) * 1.8)); c.arrow((x0, y), (x0, -2.4), c=GREEN, lw=1.5, both=True, head=8); c.txt((x0 - .15, -1.9), "phase margin", ha="right", c=GREEN, fs=10.5); x1 = 4.9 + math.log(1.4 / .4) / 1.8; L(c, (x1, -2.4), (x1, 4 + 2.6 - .75 * x1), c=GREY, ls=":", lw=1.1); c.arrow((x1, 4), (x1, 4 + 2.6 - .75 * x1), c=ORANGE, lw=1.5, both=True, head=8); c.txt((x1 + .15, 3.4), "gain margin", ha="left", c=ORANGE, fs=10.5); c.save(S, "bode")
@fig
def pfcwave():
    c = Ckt(U=.42); x = np.linspace(0, 4 * pi, 600)
    for ox, t, i in ((0, "without PFC", np.sign(np.sin(x)) * np.where(np.abs(np.sin(x)) > .88, 14 * (np.abs(np.sin(x)) - .88), 0)), (8.6, "with PFC", .75 * np.sin(x))): c.at(ox, 0); c.axes(-.2, 7.4, -1.9, 2, xl="t"); c.plot(x * .56, 1.5 * np.sin(x), c=GREY, ls="--", lw=1.4); c.plot(x * .56, i, c=BLUE); c.txt((3.5, 2.3), t, bold=True); c.txt((3.6, -2.2), "grey: line voltage, blue: current", fs=10, c="#555")
    c.save(S, "pfcwave")
@fig
def pfc():
    c = Ckt(U=.42); c.src((0, 0), (0, 3), "ac"); L(c, (0, 3), (1.4, 3)); L(c, (0, 0), (1.4, 0)); bx(c, 2.2, 1.5, 1.6, 3.6, "bridge\nrectifier", 2, 10); L(c, (3, 3), (3.4, 3)); c.ind((3.4, 3), (6, 3), "L", "t"); c.switch((6, 3), (6, 0), "Q", "l"); c.dot((6, 3), (6, 0)); c.diode((6, 3), (8.4, 3), "D", "t"); L(c, (8.4, 3), (10.4, 3)); c.cap((8.4, 3), (8.4, 0), "C", "l"); c.res((10.4, 3), (10.4, 0), "390 V dc", "r"); c.dot((8.4, 3), (8.4, 0)); L(c, (3, 0), (10.4, 0)); c.save(S, "pfc")
@fig
def emi():
    c = Ckt(U=.42); L(c, (0, 3), (2.6, 3)); L(c, (0, 0), (2.6, 0)); c.term((0, 3), "L", "l"); c.term((0, 0), "N", "l"); c.term((0, -2), "earth", "l"); c.cap((1.6, 3), (1.6, 0), "X", "l"); c.dot((1.6, 3), (1.6, 0)); c.ind((2.6, 3), (5.4, 3), "common-mode choke", "t"); c.ind((5.4, 0), (2.6, 0), ""); [L(c, (3.1, 1.4 + k), (4.9, 1.4 + k), c=GREY, lw=1.8) for k in (0, .2)]; L(c, (5.4, 3), (9.6, 3)); L(c, (5.4, 0), (9.6, 0)); c.cap((6.6, 3), (6.6, -2), "", "l") if 0 else None; c.cap((8.4, 3), (8.4, 0), "X", "r"); c.dot((8.4, 3), (8.4, 0)); L(c, (0, -2), (9.6, -2)); c.cap((6.8, 0), (6.8, -2), "Y", "r"); c.dot((6.8, 0), (6.8, -2)); L(c, (5.8, 3), (5.8, .15)); L(c, (5.8, -.15), (5.8, -.4)); c.cap((5.8, -.15), (5.8, -2), "Y", "l"); c.dot((5.8, 3), (5.8, -2)); c.txt((9.75, 1.5), "to the\nconverter", ha="left", fs=10.5); c.save(S, "emi")
@fig
def cccv():
    c = Ckt(U=.42); c.axes(-.2, 8.4, -.2, 4.2, xl="time"); t = np.linspace(0, 1, 60); c.plot(4 * t, 1.6 + 1.6 * t ** .55, c=BLUE); L(c, (4, 3.2), (7.6, 3.2), c=BLUE, lw=2); L(c, (0, 2.6), (4, 2.6), c=RED, lw=2); c.plot(4 + 3.6 * t, 2.6 * np.exp(-3 * t), c=RED); L(c, (4, 0), (4, 3.7), c=GREY, ls=":", lw=1); c.txt((2, 3.85), "constant current", fs=10.5, c="#555"); c.txt((6, 3.85), "constant voltage", fs=10.5, c="#555"); c.txt((7.7, 3.2), "4.2 V", ha="left", c=BLUE); c.txt((6, 1.2), "current", ha="left", c=RED, fs=10.5); c.txt((.5, 1.6), "voltage", ha="left", c=BLUE, fs=10.5); c.save(S, "cccv")
@fig
def ups():
    c = Ckt(U=.42)
    def row(y, t, B, note):
        c.txt((-1.2, y), t, ha="right", bold=True); flowrow(c, B, w=2.7, g=.8, y=y); x = 3.5 * (len(B) - 1) + 1.35; ar(c, (x, y), (x + 1, y)); c.txt((x + 1.1, y), "load", ha="left"); ar(c, (-1.0, y), (0 - 1.35 + .0, y)) if 0 else None; c.txt((x + 2.4, y), note, ha="left", fs=10.5, c="#555")
    for y, t, B, n in ((3.6, "offline", [("line", 4, ""), ("transfer\nswitch", 2, "")], "battery and inverter start on a failure"), (.6, "line-interactive", [("line", 4, ""), ("switch and\nautotransformer", 2, "")], "inverter always connected"), (-2.4, "online", [("line", 4, ""), ("rectifier", 0, ""), ("inverter", 0, "")], "load always runs from the inverter")):
        c.txt((-1.7, y), t, ha="right", bold=True); flowrow(c, B, w=3, g=.7, y=y); x = 3.7 * (len(B) - 1) + 1.5; ar(c, (x, y), (x + .8, y)); c.txt((x + .95, y), "load", ha="left"); c.txt((x + 2.4, y), n, ha="left", fs=10.5, c="#555"); X = 3.7 if len(B) == 2 else 5.55; k = y - .6 if len(B) == 2 else y; bx(c, X, y - 1.5, 3.4 if len(B) == 2 else 2, .75, "battery + inverter" if len(B) == 2 else "battery", 3, 10); ar(c, (X, y - 1.12), (X, k), GREEN, both=len(B) == 2 and y < 1)
    c.save(S, "ups")
if __name__ == "__main__": main()

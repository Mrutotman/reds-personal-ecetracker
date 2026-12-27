"""Lesson figures for ECEN 353. Run: python3 tools/courses/instr_figs.py → content/instr/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "instr"
@fig
def _chain(): c = Ckt(U=.42); chain(c, [("Process", 4, ""), ("Sensor", 0, "Pt100"), ("Transmitter", 0, "4 to 20 mA"), ("ADC", 2, "PLC card"), ("Display", 3, "HMI")], per=5, w=2.5, g=.7); c.save(S, "chain")
FIG["chain"] = FIG.pop("_chain")
@fig
def target():
    c = Ckt(U=.42); P_ = [("repeatable,\nnot accurate", [(1.1, 1), (1.3, .85), (1.05, .8), (1.25, 1.1)]), ("accurate only\non average", [(-1, .7), (.9, -.8), (.7, 1), (-.8, -.9)]), ("both good", [(.1, .1), (-.12, .05), (.05, -.13), (-.05, .15)])]
    for i, (t, D) in enumerate(P_):
        x = i * 5; [c.circ((x, 0), r, fc=f, ec=GREY) for r, f in ((2, "white"), (1.3, LGREY), (.6, "white"))]; [c.circ((x + a, b), .13, fc=RED, ec=RED, z=5) for a, b in D]; c.txt((x, -2.8), t, fs=10.5)
    c.save(S, "target")
@fig
def daq(): c = Ckt(U=.42); chain(c, [("Sensor", 0, "mV"), ("Amplifier", 0, "gain"), ("Low-pass", 2, "before the ADC"), ("Isolation", 2, "no ground loop"), ("ADC", 1, "n bits"), ("Scaling", 3, "real units")], per=6, w=2.2, g=.6, fs=10); c.save(S, "daq")
@fig
def loop():
    c = Ckt(U=.45); bx(c, 0, 1.5, 2.6, 1.5, "Transmitter\n2 wires", 0, 10.5); bx(c, 8, 3, 2.4, 1.2, "24 V supply", 3, 10.5); L(c, (0, 2.25), (0, 3), (6.8, 3)); ar(c, (2.6, 3), (3.9, 3), RED, 2.2); c.txt((3.4, 3.4), "4 to 20 mA", c=RED, fs=10.5)
    L(c, (9.2, 3), (10, 3), (10, 0), (7.2, 0)); c.res((4.6, 0), (7.2, 0)); L(c, (4.6, 0), (0, 0), (0, .75)); c.txt((5.9, .6), "250 Ω", fs=10.5); ar(c, (4.2, 0), (2.4, 0), RED, 2.2); L(c, (4.8, 0), (4.8, -1)); L(c, (7, 0), (7, -1)); c.dot((4.8, 0), (7, 0)); bx(c, 5.9, -1.5, 3.2, 1, "PLC: 1 to 5 V", 2, 10.5); c.save(S, "loop")
@fig
def level():
    c = Ckt(U=.42)
    for i, t in enumerate(("pressure", "ultrasound or radar", "capacitive")):
        x = i * 5.6; B(c, x, 0, 3, 2.1, 0); L(c, (x, 3.4), (x, 0), (x + 3, 0), (x + 3, 3.4), lw=2.2); c.txt((x + 1.5, -1.5), t, fs=11, bold=True)
        if i == 0: L(c, (x + 3, .3), (x + 3.4, .3)); c.circ((x + 3.75, .3), .36, fc=F[2][0], ec=ORANGE); c.txt((x + 3.75, .3), "p", fs=10); ar(c, (x + 1, 0), (x + 1, 2.1), INK, 1.4, True); c.txt((x + 1.3, 1.1), "h", fs=11)
        if i == 1: bx(c, x + 1.5, 3.6, 1, .5, "", 2); ar(c, (x + 1.3, 3.3), (x + 1.3, 2.15), RED, 1.7); ar(c, (x + 1.7, 2.15), (x + 1.7, 3.3), RED, 1.7); c.txt((x + 2.1, 2.7), "t", fs=11, c=RED); c.txt((x + 1.5, 1), "h", fs=11)
        if i == 2: B(c, x + 1.4, .3, .2, 3.4, 4); L(c, (x + 1.5, 3.7), (x + 1.5, 4.1), (x + 2.5, 4.1)); c.txt((x + 2.6, 4.1), "C", ha="left", fs=11)
    c.save(S, "level")
@fig
def orifice():
    c = Ckt(U=.45); L(c, (0, 0), (9, 0), lw=2.4); L(c, (0, 2.4), (9, 2.4), lw=2.4); B(c, 4.3, 0, .25, .75, 5); B(c, 4.3, 1.65, .25, .75, 5); c.poly([(4.3, 0), (4.55, 0), (4.55, .75), (4.3, .75)], fc=GREY); c.poly([(4.3, 1.65), (4.55, 1.65), (4.55, 2.4), (4.3, 2.4)], fc=GREY)
    for y in (.45, 1.2, 1.95): ar(c, (.4, y), (2, y), BLUE, 1.7)
    c.plot(np.linspace(2.3, 7, 40), 1.2 + np.interp(np.linspace(2.3, 7, 40), [2.3, 4.4, 5.2, 7], [.8, .4, .32, .9]), c=BLUE, lw=1.3); c.plot(np.linspace(2.3, 7, 40), 1.2 - np.interp(np.linspace(2.3, 7, 40), [2.3, 4.4, 5.2, 7], [.8, .4, .32, .9]), c=BLUE, lw=1.3)
    L(c, (3.7, 2.4), (3.7, 3.7), (3.95, 3.7)); L(c, (5.1, 2.4), (5.1, 3.7), (4.85, 3.7)); c.circ((4.4, 3.7), .45, fc=F[2][0], ec=ORANGE); c.txt((4.4, 3.7), "Δp", fs=10.5); c.txt((3.4, 3.2), "high", ha="right", fs=10.5); c.txt((5.4, 3.2), "low", ha="left", fs=10.5); c.txt((4.4, -.5), "plate with a hole", fs=10.5); c.save(S, "orifice")
@fig
def cloop():
    c = Ckt(U=.42); c.circ((0, 0), .4); c.txt((0, 0), "Σ", fs=12); ar(c, (-1.9, 0), (-.4, 0)); c.txt((-2, 0), "SP", ha="right", bold=True, c=BLUE); c.txt((-.7, .35), "+", fs=11); c.txt((.35, -.65), "−", fs=12); ar(c, (.4, 0), (1.6, 0)); c.txt((1, .35), "e", fs=11)
    for x, t, k in ((2.8, "Controller", 0), (6.4, "Valve", 2), (10, "Tank,\nheater", 3)): bx(c, x, 0, 2.4, 1.3, t, k)
    ar(c, (4, 0), (5.2, 0)); c.txt((4.6, .35), "CO", fs=10.5); ar(c, (7.6, 0), (8.8, 0)); ar(c, (11.2, 0), (13, 0)); c.txt((13.1, 0), "PV", ha="left", bold=True, c=BLUE); c.dot((12, 0)); bx(c, 6.4, -2.4, 3.8, 1.1, "Sensor, transmitter", 4, 10.5); L(c, (12, 0), (12, -2.4)); ar(c, (12, -2.4), (8.3, -2.4)); L(c, (4.5, -2.4), (0, -2.4)); ar(c, (0, -2.4), (0, -.4)); ar(c, (10, 1.9), (10, .65), RED); c.txt((10.2, 1.6), "disturbance", ha="left", c=RED, fs=10.5); c.save(S, "cloop")
@fig
def valve():
    c = Ckt(U=.45); c.poly([(0, 0), (0, 1.4), (2.6, 0), (2.6, 1.4)], fc=F[0][0], ec=BLUE); L(c, (-1.6, 1.2), (0, 1.2)); L(c, (-1.6, .2), (0, .2)); L(c, (2.6, 1.2), (4.2, 1.2)); L(c, (2.6, .2), (4.2, .2)); ar(c, (-1.5, .7), (-.2, .7), BLUE, 2); L(c, (1.3, .7), (1.3, 3), lw=2.6)
    t = np.linspace(0, math.pi, 40); c.poly([(1.3 + 1.5 * math.cos(a), 3 + .9 * math.sin(a)) for a in t], fc=F[2][0], ec=ORANGE); c.txt((1.3, 3.35), "air", fs=10.5); bx(c, 5.2, 2.6, 2.2, 1, "Positioner", 3, 10.5); L(c, (4.6, 3.1), (4.6, 4.3), (1.3, 4.3), (1.3, 3.9)); L(c, (4.1, 2.4), (1.3, 2.4), ls="--", lw=1.3); c.txt((2.8, 2.1), "position", fs=10.5); ar(c, (8.2, 2.6), (6.3, 2.6), RED); c.txt((8.3, 2.6), "4 to 20 mA", ha="left", c=RED, fs=10.5); c.txt((3, 4.6), "air pressure", fs=10.5); c.save(S, "valve")
@fig
def step():
    c = Ckt(U=.42); c.axes(-.2, 11, -.2, 5.2); c.txt((11.1, 0), "time", ha="left", fs=10.5); t = np.linspace(0, 10.6, 300); y = np.where(t < 2.8, .8, .8 + 3.4 * (1 - np.exp(-(t - 2.8) / 2))); c.plot(t, y, c=BLUE, lw=2.4); c.txt((10.7, 4.2), "PV", ha="left", c=BLUE, bold=True); L(c, (0, 4.2), (10.4, 4.2), c=GREY, ls="--", lw=1.1)
    L(c, (0, -1.6), (1.4, -1.6), (1.4, -1), (10.6, -1), c=RED, lw=2.2); c.txt((10.7, -1), "CO", ha="left", c=RED, bold=True); L(c, (1.4, -1), (1.4, 1.2), c=GREY, ls=":", lw=1.3)
    for f, s in ((.283, "28%"), (.632, "63%")): x = 2.8 - 2 * math.log(1 - f); v = .8 + 3.4 * f; L(c, (0, v), (x, v), (x, 0), c=GREY, ls="--", lw=1.1); c.dot((x, v)); c.txt((-.15, v), s, ha="right", fs=10.5)
    ar(c, (1.4, .4), (2.8, .4), ORANGE, 1.7, True); c.txt((2.1, -.4), "L", c=ORANGE, bold=True); ar(c, (2.8, .4), (4.8, .4), GREEN, 1.7, True); c.txt((3.8, -.4), "T", c=GREEN, bold=True); c.save(S, "step")
@fig
def pid():
    c = Ckt(U=.42); t = np.linspace(0, 4, 200)
    for i, (n_, f, k) in enumerate((("P only: offset", lambda t: 1.75 * (1 - np.exp(-2.2 * t)), RED), ("PI, good", lambda t: 2.4 * (1 - np.exp(-1.7 * t) * (np.cos(1.7 * t) + .7 * np.sin(1.7 * t))), GREEN), ("gain too high", lambda t: 2.4 * (1 - np.exp(-.25 * t) * np.cos(5.5 * t)), RED), ("too much I", lambda t: 2.4 * (1 - np.exp(-.4 * t) * np.cos(2.2 * t)), ORANGE))):
        c.at(i % 2 * 6.6, -(i // 2) * 5.2); c.axes(-.2, 4.6, -.2, 4.3); L(c, (0, 2.4), (4.3, 2.4), c=GREY, ls="--", lw=1.2); c.plot(t, f(t), c=k, lw=2.2); c.txt((2.2, -.6), n_, fs=11, bold=True); c.txt((4.4, 2.4), "SP", ha="left", fs=10.5)
    c.save(S, "pid")
@fig
def scan():
    c = Ckt(U=.45); P_ = [(0, 2.2, "Read all inputs", 0), (4.6, 0, "Run the program,\nrung by rung", 2), (0, -2.2, "Write all outputs", 3), (-4.6, 0, "Communication,\nself-test", 4)]
    for x, y, t, k in P_: bx(c, x, y, 3.5, 1.3, t, k, 10.5)
    for a, b in (((1.8, 1.9), (3.9, .7)), ((3.9, -.7), (1.8, -1.9)), ((-1.8, -1.9), (-3.9, -.7)), ((-3.9, .7), (-1.8, 1.9))): ar(c, a, b, BLUE, 1.9)
    c.txt((0, 0), "1 to 20 ms", bold=True, fs=11); c.save(S, "scan")
@fig
def timers():
    c = Ckt(U=.45); R = [("IN", [(0, 1), (1, 6), (0, 6)], INK), ("TON", [(0, 4), (1, 3), (0, 6)], BLUE), ("TOF", [(0, 1), (1, 9), (0, 3)], GREEN), ("TP", [(0, 1), (1, 3), (0, 9)], ORANGE)]
    for i, (n_, P_, k) in enumerate(R): y = -i * 1.5; dig(c, y, P_, w=.8, col=k); c.txt((-.3, y + .4), n_, ha="right", bold=True, fs=11, c=k)
    for a, b, y in ((.8, 3.2, -2), (5.6, 8, -3.5), (.8, 3.2, -5)): ar(c, (a, y + .22), (b, y + .22), "#555", 1.2, True); c.txt(((a + b) / 2, y - .02), "PT", fs=10, c="#555")
    c.save(S, "timers")
@fig
def pyramid():
    c = Ckt(U=.45); T_ = ["Level 0: sensors, valves, motors", "Level 1: PLC, controllers", "Level 2: HMI, SCADA", "Level 3: MES", "ERP"]; K = [4, 0, 3, 2, 1]
    for i, t in enumerate(T_): a, b = i * 1.15, (i + 1) * 1.15; w = lambda y: 6.4 * (1 - y / 6.6); c.poly([(-w(a), a), (w(a), a), (w(b - .1), b - .1), (-w(b - .1), b - .1)], fc=F[K[i]][0], ec=F[K[i]][1]); c.txt((0, (a + b) / 2 - .05), t, fs=10.5)
    ar(c, (7.6, .2), (7.6, 5.4), "#555"); c.txt((7.9, 5.1), "more overview", ha="left", fs=10.5, c="#555"); c.txt((7.9, .5), "faster", ha="left", fs=10.5, c="#555"); c.save(S, "pyramid")
@fig
def rs485():
    c = Ckt(U=.42); L(c, (0, 0), (13, 0), c=BLUE, lw=2.2); L(c, (0, -.6), (13, -.6), c=RED, lw=2.2)
    for x, t, k in ((1.6, "PLC\n(master)", 3), (5, "Meter 1", 0), (8.4, "Drive 2", 0), (11.6, "Sensor 3", 0)): bx(c, x, 2, 2.4, 1.2, t, k, 10.5); L(c, (x - .3, 1.4), (x - .3, 0), c=BLUE); L(c, (x + .3, 1.4), (x + .3, -.6), c=RED); c.dot((x - .3, 0), (x + .3, -.6))
    for x, d in ((0, -1), (13, 1)): L(c, (x, 0), (x + d * .7, 0), (x + d * .7, .15)); L(c, (x, -.6), (x + d * .7, -.6), (x + d * .7, -.75)); B(c, x + d * .7 - .2, -.75, .4, .9, 5); c.txt((x + d * .7, -1.2), "120 Ω", fs=10.5)
    c.txt((6.5, .3), "A", fs=10.5, c=BLUE); c.txt((6.5, -1), "B", fs=10.5, c=RED); c.save(S, "rs485")
if __name__ == "__main__": main()

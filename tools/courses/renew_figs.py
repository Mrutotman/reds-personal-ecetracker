"""Lesson figures for ECEN 452. Run: python3 tools/courses/renew_figs.py → content/renew/fig/*.svg"""
from figkit import *
S = "renew"; pi = math.pi
def L(k_, *a, **k): k_.line(list(a), **k)
@fig
def flow(): c = Ckt(U=.42); flowrow(c, [("Primary energy", 4, "coal, sun, wind"), ("Power plant", 1, "heat is lost"), ("Grid", 0, "line losses"), ("Final energy", 2, "at the socket"), ("Useful energy", 3, "light, motion, cold")], w=3, g=.8); c.save(S, "flow")
@fig
def ivt():
    c = Ckt(U=.42); f = lambda v, i, voc: np.maximum(0, i * (1 - np.exp((v - voc) / .32)))
    for ox, t, C in ((0, "more light: more current", ((4, 6, BLUE, "1000 W/m²"), (2.8, 5.85, GREEN, "700 W/m²"), (1.6, 5.65, ORANGE, "400 W/m²"))), (10.4, "more heat: less voltage", ((4, 6, BLUE, "25 °C"), (4.08, 5.3, ORANGE, "50 °C"), (4.16, 4.6, RED, "75 °C")))):
        c.at(ox, 0); c.axes(-.2, 7.6, -.2, 5, xl="V", yl="I")
        for k, (i, voc, col, n) in enumerate(C): v = np.linspace(0, voc, 120); c.plot(v, f(v, i, voc), c=col); c.txt((.3, i - .35) if ox == 0 else (6.2, 3.6 - .55 * k), n, ha="left", fs=10.5, c=col); p = v * f(v, i, voc); m = int(np.argmax(p)); c.dot((v[m], f(v, i, voc)[m]))
        c.txt((3.4, 5.5), t, bold=True, fs=11)
    c.save(S, "ivt")
@fig
def types():
    c = Ckt(U=.42)
    for y, n, B in ((4, "grid-tied", [("panels", 2, ""), ("grid inverter", 0, "stops in a blackout"), ("house, meter,\ngrid", 4, "")]), (1, "off-grid", [("panels", 2, ""), ("charge\ncontroller", 0, ""), ("battery", 3, ""), ("inverter", 0, ""), ("house", 4, "")]), (-2, "hybrid", [("panels", 2, ""), ("hybrid\ninverter", 0, "with battery"), ("important loads,\ngrid", 4, "")])): c.txt((-1.8, y), n, ha="right", bold=True); flowrow(c, B, w=2.9, g=.7, y=y)
    c.save(S, "types")
@fig
def curve():
    c = Ckt(U=.42); X = lambda v: v * .34; c.axes(-.2, 9.8, -.2, 4.4, yl="power"); c.txt((9.9, .3), "wind speed\n(m/s)", ha="left", fs=10.5, c="#444"); v = np.linspace(3, 12, 60); c.plot(X(v), 3.4 * (v ** 3 - 27) / (1728 - 27), c=BLUE, lw=2.4); L(c, (X(12), 3.4), (X(25), 3.4), (X(25), 0), c=BLUE, lw=2.4); [L(c, (X(x), 0), (X(x), 3.4), c=GREY, ls=":", lw=1) for x in (12,)]; [c.txt((X(x), -.35), str(x), fs=10.5) for x in (3, 12, 25)]; c.txt((X(3), .45), "cut-in", fs=10.5, c=GREEN); c.txt((X(18.5), 3.75), "rated power (pitch control)", fs=10.5, c=RED); c.txt((X(25) + .15, 1.7), "cut-out", ha="left", fs=10.5, c=GREEN); c.txt((X(6.4), 1.7), "grows\nwith v³", fs=10.5, c="#555"); c.save(S, "curve")
@fig
def parts():
    c = Ckt(U=.42); c.poly([(-.35, -5.4), (.35, -5.4), (.2, .1), (-.2, .1)], fc=LGREY, ec=GREY); c.box(-1.2, 0, 4.4, 1.2, None, fc=LBLUE, ec=BLUE); c.box(-.6, .3, 1.2, .6, "gearbox", fc="white", ec=INK, fs=8.5, r=0); c.box(1.2, .3, 1.5, .6, "generator", fc="white", ec=INK, fs=8.5, r=0); L(c, (-1.7, .6), (-.6, .6), lw=2, z=6); L(c, (.6, .6), (1.2, .6), lw=2, z=6); c.poly([(-1.7, 1), (-1.7, .2), (-2.3, .6)], fc=LGREY, ec=INK); [c.poly([(-1.95, .6 + s * .3), (-2.1, .6 + s * 4.2), (-1.8, .6 + s * 4.2), (-1.7, .6 + s * .3)], fc="white", ec=INK) for s in (1, -1)]
    for p, q, t, h in (((-2.15, 3.6), (-3.4, 3.6), "blade", "right"), ((-2.3, .6), (-3.6, .6), "hub with pitch", "right"), ((3.2, .6), (4.2, .6), "nacelle", "left"), ((0, -.1), (4.2, -.9), "yaw drive", "left"), ((.3, -3), (4.2, -3), "tower", "left")): L(c, p, q, c=GREY, lw=1); c.txt((q[0] + (.15 if h == "left" else -.15), q[1]), t, ha=h, fs=10.5)
    L(c, (-1.5, -5.4), (1.5, -5.4), lw=2.4); c.save(S, "parts")
@fig
def hydro():
    c = Ckt(U=.42); c.poly([(-6, 0), (0, 0), (0, 3.6), (-6, 3.6)], fc="#cfe2f7", ec="none"); c.poly([(0, -.3), (2.2, -.3), (.8, 4.2), (0, 4.2)], fc=LGREY, ec=GREY); L(c, (-6, 0), (0, 0), (0, -.3), (2.2, -.3), (4.6, -2.6), (11.5, -2.6), c=INK, lw=2); L(c, (-.6, .7), (1.4, .7), (4.9, -1.8), c=BLUE, lw=6, z=5); c.txt((3.9, .1), "penstock", ha="left", fs=10.5, c=BLUE); bx(c, 6.2, -1.6, 2.6, 1.7, "turbine,\ngenerator", 1, 10.5); c.poly([(7.5, -2.55), (11.5, -2.55), (11.5, -2), (7.5, -2)], fc="#cfe2f7", ec="none"); c.txt((9.7, -2.27), "tailrace", fs=10); c.txt((-3, 2), "reservoir"); c.txt((.75, 4.55), "dam"); L(c, (0, 3.6), (10, 3.6), c=GREY, ls=":", lw=1); c.arrow((9.6, 3.6), (9.6, -2), c=RED, lw=1.5, both=True); c.txt((9.8, 1), "gross head H", ha="left", c=RED); c.save(S, "hydro")
@fig
def geo():
    c = Ckt(U=.42); bx(c, 0, 0, 2.8, 1.2, "Separator\n(flash)", 0, 10.5); bx(c, 4.6, 1.8, 2.8, 1.2, "Turbine,\ngenerator", 1, 10.5); bx(c, 9, 1.8, 2.8, 1.2, "Condenser", 4, 10.5); bx(c, 13, 1.8, 2.6, 1.2, "Cooling\ntower", 3, 10.5); L(c, (0, .6), (0, 1.8)); ar(c, (0, 1.8), (3.2, 1.8), RED, 1.8); c.txt((1.6, 2.15), "steam", fs=10.5, c=RED); ar(c, (6, 1.8), (7.6, 1.8)); ar(c, (10.4, 1.8), (11.7, 1.8), both=True); ar(c, (-2.6, -3.2), (-2.6, 0), RED, 2); ar(c, (-2.6, 0), (-1.4, 0), RED, 2); c.txt((-2.8, -1.9), "production\nwell", ha="right", fs=10.5); L(c, (1.4, 0), (9, 0), c=BLUE, lw=2); L(c, (9, 1.2), (9, 0), c=BLUE, lw=2); ar(c, (9, 0), (9, -3.2), BLUE, 2); c.txt((4.2, .3), "hot water (brine)", fs=10.5, c=BLUE); c.txt((9.2, -1.9), "reinjection\nwell", ha="left", fs=10.5); c.box(-4, -4.4, 15, 1, "hot rock with water, more than 180 °C", fc=F[1][0], ec=RED, r=0); L(c, (-4.5, -1.1), (-2.9, -1.1), c=GREY, lw=1.4) if 0 else None; c.save(S, "geo")
@fig
def pumped():
    c = Ckt(U=.42); c.poly([(-5, 3), (-1, 3), (-1.5, 2), (-4.5, 2)], fc="#cfe2f7", ec=BLUE); c.txt((-3, 2.5), "upper reservoir", fs=10); c.poly([(6, -2), (10.4, -2), (9.9, -3), (6.5, -3)], fc="#cfe2f7", ec=BLUE); c.txt((8.2, -2.5), "lower reservoir", fs=10); bx(c, 3.6, -1.8, 3, 1.5, "pump turbine,\nmotor generator", 1, 10); L(c, (-1.6, 2.2), (2.6, -1.05), c=BLUE, lw=5); L(c, (5.1, -2.2), (6.1, -2.3), c=BLUE, lw=5); c.arrow((-.4, 2.2), (2.8, -.3), c=RED, lw=1.6); c.txt((1.5, 1.4), "evening: generate", ha="left", c=RED, fs=10.5); c.arrow((1.2, -.9), (-2, 1.5), c=GREEN, lw=1.6); c.txt((-1.2, -.2), "noon or night: pump", ha="right", c=GREEN, fs=10.5); c.save(S, "pumped")
@fig
def chainre():
    c = Ckt(U=.42)
    for y, B in ((3, [("Solar panels", 2, ""), ("Boost with\nMPPT", 0, "")]), (0, [("Battery", 3, ""), ("Bidirectional\ndc-dc", 0, "")]), (-3, [("Wind (PMSG)", 4, ""), ("Rectifier", 0, "")])): flowrow(c, B, w=3, g=.9, y=y); ar(c, (5.4, y), (6.6, y), both=y == 0)
    c.box(6.6, -4, .9, 8, None, fc=F[2][0], ec=ORANGE, r=0); c.txt((7.05, 0), "dc link", rot=90, bold=True); ar(c, (7.5, 0), (8.6, 0), both=True); bx(c, 10.1, 0, 3, 1.6, "Inverter\n(PWM, PLL)", 1); ar(c, (11.6, 0), (12.6, 0), both=True); bx(c, 13.9, 0, 2.6, 1.2, "LCL filter", 0); ar(c, (15.2, 0), (16.2, 0), both=True); c.txt((16.35, 0), "grid", ha="left", bold=True); c.save(S, "chainre")
@fig
def duck():
    c = Ckt(U=.42); X = lambda h: h * .42; h = np.linspace(0, 24, 200); load = 2.6 + .35 * np.sin((h - 9) / 24 * 2 * pi) + 1.0 * np.exp(-((h - 19.3) / 2.2) ** 2) + .35 * np.exp(-((h - 10.5) / 3.5) ** 2); pv = 1.9 * np.exp(-((h - 12) / 2.9) ** 2); c.axes(-.2, 10.8, -.2, 4.8, yl="power"); c.txt((10.9, 0), "hour", ha="left", fs=10.5, c="#444"); c.plot(X(h), load, c=GREY, ls="--"); c.plot(X(h), load - pv, c=RED, lw=2.4); c.poly([*zip(X(h), load), *reversed(list(zip(X(h), load - pv)))], fc="#fdf0cf", ec="none", z=1); [c.txt((X(k), -.35), str(k), fs=10.5) for k in (0, 6, 12, 18, 24)]; c.txt((X(12), 2.2), "solar", c="#8a5a00", fs=11); c.txt((X(2.5), 3), "load", c="#555", fs=10.5); c.txt((X(12), .75), "net load", c=RED, fs=10.5); c.txt((X(15.2), 1.35), "steep\nramp", ha="left", c=RED, fs=10.5) if 0 else c.txt((X(17.5), 1.6), "steep ramp", ha="left", c=RED, fs=10.5); c.save(S, "duck")
@fig
def policy():
    c = Ckt(U=.42); bx(c, 5.4, 3, 6.4, 1.1, "RA 9513: Renewable Energy Act", 1)
    for i, (t, k, n) in enumerate((("Market share:\nRPS, certificates", 0, "utilities, suppliers"), ("Fixed price:\nfeed-in tariff,\nauctions", 2, "large plants"), ("Small users:\nnet metering,\ngreen option", 3, "homes, firms"), ("Incentives:\ntax holiday,\nduty-free import", 4, "developers"))): x = 3.6 * i; bx(c, x, 0, 3.2, 1.9, t, k, 10.5); ar(c, (5.4 + (x - 5.4) * .5, 2.45), (x, .95)); c.txt((x, -1.35), n, fs=10.5, c="#555")
    c.save(S, "policy")
if __name__ == "__main__": main()

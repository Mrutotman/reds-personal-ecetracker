"""Figures of the ancillary systems labs."""
from labfig import *
S = "ancil"
lab(1, "The plan school.dxf in LibreCAD. On the right: the layer list.")(picture(S, "lab1", "lc1"))
@lab(1, "Layers are like clear sheets on top of each other. You can hide each one.", "b")
def f(k):
    c = Ckt(U=.42)
    for i, (t, m) in enumerate((("WALLS", 4), ("FIRE", 1), ("DATA", 0), ("CCTV", 3))): y = i * 1.25; c.poly([(0, y), (6, y), (8, y + 1.7), (2, y + 1.7)], fc=F[m][0], ec=F[m][1], z=i + 2); c.txt((8.3, y + 1.4), t, ha="left", c=F[m][1], bold=True)
    c.save(S, k)
@lab(2, "Each detector covers a circle. The corner of the room is the farthest point.")
def f(k):
    c = Ckt(U=.42); c.poly([(0, 0), (12, 0), (12, 6), (0, 6)], fc="white", lw=3)
    for x in (3, 9): c.circ((x, 3), 4.24, fc="none", ec=RED, lw=1.2); c.circ((x, 3), .2, fc=RED, ec=RED)
    c.arrow((3, 3), (0, 6), c=BLUE); c.txt((1.9, 4.9), "R", c=BLUE, bold=True); c.arrow((3, 2.5), (9, 2.5), c="#555", both=True, lw=1.1); c.txt((6, 2.1), "spacing", fs=10.5); L(c, (6, 0), (6, 6), c="#aaa", ls=":"); c.save(S, k)
@lab(2, "One detector line of a fire alarm: panel, devices, and a resistor at the end.", "b")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 2.4, 2.4, "panel", 4); [L(c, (1.2, y), (11.5, y), lw=1.8, c=RED) for y in (.7, -.7)]
    for x, t in ((3.2, "smoke"), (5.8, "heat"), (8.4, "pull\nstation")): bx(c, x, 0, 1.7, 1.4, t, 1, 10.5)
    c.res((11.5, -.7), (11.5, .7), "end", "r"); c.save(S, k)
@lab(3, "The view of the camera from above. Farther away, the picture is wider, and a face gets fewer pixels.")
def f(k):
    c = Ckt(U=.42); h = .42; c.poly([(0, 0), (11, 11 * h), (11, -11 * h)], fc="#eef3fc", ec=BLUE); c.box(-.8, -.35, 1, .7, None, fc="#444", ec=INK)
    for d, t in ((5, "near: many pixels\nfor each meter"), (10, "far: few")): c.arrow((d, -d * h), (d, d * h), c=RED, both=True); c.txt((d + .25, .1), t, ha="left", c=RED, fs=10.5) if d == 5 else c.txt((d - .2, 2.3), t, ha="right", c=RED, fs=10.5)
    c.arrow((0, -4.9), (10, -4.9), c="#555", lw=1.1, both=True); c.txt((5, -5.3), "distance", fs=10.5); c.save(S, k)
@lab(3, "Right angle and right distance: the camera must see the face, not the hair and not the side.", "b")
def f(k):
    c = Ckt(U=.42); L(c, (0, 0), (12, 0), lw=2.4)
    for x, m, n in ((2.6, RED, "too near"), (10.4, GREEN, "good")): c.circ((x, 1.9), .3, fc=F[2][0], ec=INK); L(c, (x, 1.6), (x, .8), lw=2); L(c, (x - .3, 0), (x, .8), (x + .3, 0), lw=2); c.txt((x, -.45), n, c=m)
    bx(c, 1.4, 4.4, .9, .5, "", 4); ar(c, (1.7, 4.15), (2.5, 2.3), RED); bx(c, 4.8, 4.4, .9, .5, "", 4); ar(c, (5.2, 4.2), (10, 2.1), GREEN); c.save(S, k)
@lab(4, "The parts of a controlled door.")
def f(k):
    c = Ckt(U=.42); bx(c, 6, 0, 3, 1.6, "ESP32\ndoor.h", 0)
    for x, y, t, m, inn in ((0, 2, "card reader", 3, 1), (0, 0, "exit button", 3, 1), (0, -2, "door contact", 3, 1), (12, 1.6, "lock", 1, 0), (12, -.3, "alarm sounder", 1, 0), (6, 2.6, "fire alarm", 2, 2)):
        bx(c, x, y, 2.9, .9, t, m, 10.5)
        if inn == 2: ar(c, (6, 2.15), (6, .8))
        elif inn: ar(c, (1.45, y), (4.5, y * .25))
        else: ar(c, (7.5, y * .3), (10.55, y))
    c.txt((3, 1.75), "Wiegand", fs=10.5, c="#555"); c.save(S, k)
@lab(4, "One Wiegand number has 26 bits: a parity bit at each end, and two numbers between them.", "b")
def f(k):
    c = Ckt(U=.42); x = 0
    for w, t, m in ((.5, "P", 1), (4, "facility: 8 bits", 2), (8, "card: 16 bits", 3), (.5, "P", 1)): c.box(x, 0, w, .9, t, fc=F[m][0], ec=F[m][1], fs=10.5, r=0); x += w
    for a, b, t in ((0, 6.4, "even parity: first 13 bits"), (6.6, 13, "odd parity: last 13 bits")): c.arrow((a, -.4), (b, -.4), c="#555", lw=1.1, both=True); c.txt(((a + b) / 2, -.75), t, fs=10.5)
    c.save(S, k)
lab(5, "The recording hall.wav in Audacity. The clap comes at 0.5 s.")(picture(S, "lab5", "aud2"))
@lab(5, "How to measure: the time for a fall of 20 dB, times three, is RT60.", "b")
def f(k):
    fig, a = plot(4.8, 2.5, "time", "level in dB"); r = np.random.default_rng(4); t = np.linspace(0, 1, 500); y = np.where(t < .1, -70, np.maximum(-5 - 60 * (t - .1) / .75, -66)) + r.normal(0, 1.4, 500); a.plot(t, y, c=BLUE, lw=1); g = lambda v: .1 + (-5 - v) * .75 / 60
    for v in (-25, -45): a.plot([g(v), 1], [v, v], c=RED, ls="--", lw=1); a.plot([g(v)] * 2, [-75, v], c=RED, ls="--", lw=1); a.text(1, v + 1, f"−{-v} dB", ha="right", color=RED, fontsize=10.5)
    a.annotate("", (g(-45), -73), (g(-25), -73), arrowprops=dict(arrowstyle="<|-|>", color=GREEN)); a.text((g(-25) + g(-45)) / 2, -71, "T20", ha="center", color=GREEN, fontsize=11); a.set_ylim(-78, 0); a.set_xticks([]); fig.tight_layout(); figkit.save(fig, S, k)
@lab(6, "Cables follow the walls, so the way is |Δx| + |Δy|, not the straight line. Add the way up and down.")
def f(k):
    c = Ckt(U=.42); c.poly([(0, 0), (12, 0), (12, 5), (0, 5)], fc="white", lw=3); bx(c, 1.2, 4.2, 1.2, .9, "rack", 0); [bx(c, x, .3, .5, .4, "", 2) for x in (4, 7, 10.8)]; L(c, (1.8, 4.2), (10.8, 4.2), (10.8, .5), c=GREEN, lw=2.2, z=5); L(c, (1.8, 4.1), (10.6, .5), c=RED, ls="--", z=5); c.txt((6.3, 4.55), "Δx", c=GREEN); c.txt((11.35, 2.3), "Δy", c=GREEN); c.txt((5.4, 1.9), "not so", c=RED, fs=10.5); c.txt((4, .95), "socket", fs=10.5); c.save(S, k)
@lab(6, "The fixed cable goes from the patch panel to the socket. Short patch cables do the rest.", "b")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("switch", 4, None), ("patch\npanel", 0, None), ("socket", 2, None), ("PC", 4, None)], w=2, g=1.6); c.save(S, k)
@lab(7, "The lecture hall: sensors tell what happens, and your blocks switch three machines.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 3.2, 2.9, "lecture hall\n\npeople\ntemperature\nCO₂, light", 4, 10.5); bx(c, 5.6, 0, 2.8, 2, "your blocks", 0); ar(c, (1.6, 0), (4.2, 0)); c.txt((2.9, .35), "sensors", fs=10.5)
    for y, t, m in ((1.6, "air conditioner", 1), (0, "fresh air", 3), (-1.6, "light", 2)): bx(c, 10.8, y, 3, 1, t, m, 10.5); ar(c, (7, y * .4), (9.3, y))
    L(c, (10.8, -2.1), (10.8, -2.9), (0, -2.9), c="#888"); ar(c, (0, -2.9), (0, -1.45), "#888"); c.txt((5.5, -2.6), "changes the hall", fs=10.5, c="#555"); c.save(S, k)
lab(7, "The start flow hall.json in Node-RED. Your blocks come between the hall and the machines.", "a2")(picture(S, "lab7a2", "nr"))
@lab(8, "From the plan to the price: each step is added on top of the one before.")
def f(k):
    c = Ckt(U=.42); y = 0
    for i, (t, h, m) in enumerate((("material", 4, 0), ("waste", .5, 1), ("labor", 2.2, 3), ("overhead", 1, 2), ("profit", 1, 5), ("VAT", 1.1, 4))): c.box(i * 2.05, y, 1.7, h, None, fc=F[m][0], ec=F[m][1], r=0); c.txt((i * 2.05 + .85, y + h + .3), t, fs=10.5); y += h; i < 5 and L(c, (i * 2.05 + 1.7, y), (i * 2.05 + 2.05, y), c="#888", ls=":")
    L(c, (-.3, 0), (12.5, 0)); c.box(12.4, 0, 1.7, y, "price", fc=F[4][0], ec=INK, r=0, fs=10.5); c.save(S, k)
lab(9, "The empty plan clinic.dxf in LibreCAD: eleven rooms wait for your systems.")(picture(S, "lab9", "lc2"))
@lab(9, "The four systems and the machine that each one ends in.", "a2")
def f(k):
    c = Ckt(U=.42)
    for i, (t, h, m) in enumerate((("smoke, heat,\npull, horn", "fire panel", 1), ("cameras", "recorder", 3), ("sockets", "rack", 0), ("speakers", "amplifier", 2))): x = i * 3.3; bx(c, x, 2.2, 2.9, 1.3, t, m, 10.5); bx(c, x, 0, 2.9, .9, h, 4, 10.5); ar(c, (x, 1.55), (x, .45))
    c.save(S, k)
lab(1, "The same plan as a building: python3 building/walk.py school.dxf. No device is in it yet.", "b3")(picture(S, "lab1b3", "an1", (0, 41, 1110, 880)))
lab(2, "A fire in the canteen, 16 seconds old. The smoke runs along the ceiling to the detectors.", "b3")(picture(S, "lab2b3", "an2", (0, 41, 1110, 880)))
lab(3, "The same man with 118 pixels for each meter (12 m away) and with 304 pixels for each meter (4.7 m away).", "b3")(picture(S, "lab3b3", "an3"))
lab(9, "The clinic without devices. The furniture shows you what each room is for.", "b3")(picture(S, "lab9b3", "an4", (0, 41, 1110, 880)))
if __name__ == "__main__": go(S)

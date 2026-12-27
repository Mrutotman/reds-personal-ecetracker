"""Lesson figures for ECEN 462. Run: python3 tools/courses/ancil_figs.py → content/ancil/fig/*.svg"""
from figkit import *
from aic_figs import chain, L, B
FIG.clear(); S = "ancil"
def cam(c, x, y, a=0, k=1): c.poly([(x + r * math.cos(math.radians(a + b)), y + r * math.sin(math.radians(a + b))) for r, b in ((.28, 90), (.28, -90), (.62, -24), (.62, 24))], fc=F[k][0], ec=F[k][1])
@fig
def systems():
    c = Ckt(U=.42)
    for i in range(3): B(c, 0, i * 1.9, 9, 1.9, 0); c.txt((-.3, i * 1.9 + .95), f"{i+1}F", ha="right", bold=True, fs=10.5)
    T_ = [("FDAS", 1), ("CCTV", 2), ("Access", 3), ("PA", 4), ("Network", 0)]
    for i in range(3): [bx(c, 1 + j * 1.75, i * 1.9 + .95, 1.5, .8, t, k, 9.5) for j, (t, k) in enumerate(T_)]
    for j in range(5): L(c, (1 + j * 1.75, .55), (1 + j * 1.75, -.7), c=F[T_[j][1]][1], lw=1.6)
    B(c, 0, -1.7, 9, 1, 4, "control room: panels, recorder, amplifier, servers, UPS"); bx(c, 11, 2.8, 2.4, 1.1, "BMS", 3, 11); ar(c, (9, 2.8), (9.8, 2.8), INK, 1.8, True); c.txt((11, 1.7), "sees and links\nall systems", fs=10); c.save(S, "systems")
@fig
def fdas():
    c = Ckt(U=.42); bx(c, 6, 0, 2.8, 2.2, "Fire alarm\npanel\n+ battery", 1, 11)
    for i, t in enumerate(("smoke, heat", "call station", "water flow")): bx(c, 1.2, 1.6 - 1.6 * i, 2.6, 1, t, 0, 10.5); ar(c, (2.5, 1.6 - 1.6 * i), (4.55, .6 - .6 * i))
    for i, t in enumerate(("horns, strobes", "doors, lifts, fans", "fire brigade")): bx(c, 11, 1.6 - 1.6 * i, 3.1, 1, t, 2 if i == 0 else 3 if i == 1 else 4, 10.5); ar(c, (7.45, .6 - .6 * i), (9.4, 1.6 - 1.6 * i))
    c.txt((1.2, 2.6), "who detects", fs=10.5, bold=True); c.txt((11, 2.6), "who acts", fs=10.5, bold=True); c.save(S, "fdas")
@fig
def spacing():
    c = Ckt(U=.42); B(c, 0, 0, 12, 6.4, 4); P_ = [(2, 1.6), (6, 1.6), (10, 1.6), (2, 4.8), (6, 4.8), (10, 4.8)]; t = np.linspace(-.6, math.pi + .6, 60)
    c.plot(6 + 2.83 * np.cos(t), 1.6 + 2.83 * np.sin(t), c=RED, lw=1.2, ls="--")
    for p in P_: c.circ(p, .28, fc="white", ec=BLUE, z=6); c.txt(p, "S", c=BLUE, bold=True, fs=10.5)
    ar(c, (2.35, 4.8), (5.65, 4.8), INK, 1.5, True); c.txt((4, 5.15), "S ≤ 9.1 m", fs=10.5); ar(c, (0, 4.8), (1.65, 4.8), INK, 1.5, True); c.txt((.85, 5.15), "≤ S/2", fs=10.5); ar(c, (6, 1.6), (8, 3.6), RED, 1.5); c.txt((8.35, 3.45), "0.7 S", ha="left", c=RED, fs=10.5); c.save(S, "spacing")
@fig
def lens():
    c = Ckt(U=.42); k = .62; L(c, (0, -k), (0, k), c=BLUE, lw=5); L(c, (1.5, -.95), (1.5, .95), lw=3); s = k / 1.5; X = 10.5; h = s * (X - 1.5)
    L(c, (0, -k), (X, h), c="#666", lw=1.2); L(c, (0, k), (X, -h), c="#666", lw=1.2); ar(c, (X, -h), (X, h), RED, 2.2, True); c.txt((X + .3, 0), "W", ha="left", c=RED, bold=True, fs=13); c.txt((-.3, 0), "sensor\n(5.4 mm)", ha="right", fs=10.5, c=BLUE); ar(c, (0, -1.5), (1.5, -1.5), INK, 1.4, True); c.txt((.75, -1.95), "f", bold=True); ar(c, (1.5, -4.3), (X, -4.3), INK, 1.4, True); c.txt((6, -4.75), "distance d", bold=True, fs=10.5); c.txt((1.5, 1.35), "lens", fs=10.5); c.circ((8.4, .55), .35, fc=F[2][0], ec=ORANGE); B(c, 8, -1.5, .8, 1.65, 2); c.save(S, "lens")
@fig
def door():
    c = Ckt(U=.42); L(c, (-.6, 0), (3, 0), lw=5, c="#777"); L(c, (5.8, 0), (10, 0), lw=5, c="#777"); L(c, (3, 0), (5.6, -1.2), c=ORANGE, lw=3); c.txt((-.5, 1.7), "outside", ha="left", bold=True, fs=10.5); c.txt((-.5, -3.6), "inside", ha="left", bold=True, fs=10.5)
    bx(c, 2, .9, 1.6, .8, "reader", 0, 10.5); bx(c, 6.7, -.75, 1.3, .8, "lock", 1, 10.5); bx(c, 1.8, -1, 1.5, .8, "REX", 3, 10.5); bx(c, 5, -3.2, 2.8, 1, "controller", 2, 11); bx(c, 9, -3.3, 2.2, 1.25, "supply\n+ battery", 4, 10); bx(c, 9, -1.2, 1.9, .8, "fire relay", 1, 10)
    L(c, (2, .5), (2, .1), c=BLUE); L(c, (2, -.1), (3.2, -.1), (3.2, -2.9), (3.6, -2.9), c=BLUE, ls=":"); L(c, (1.8, -1.4), (1.8, -3.4), (3.6, -3.4), c=GREEN); L(c, (6.7, -1.15), (6.7, -2.3), (5.6, -2.3), (5.6, -2.7), c=RED); L(c, (7.35, -.75), (7.7, -.75), (7.7, -1.2), (8.05, -1.2), c=RED); L(c, (9, -1.6), (9, -2.7), c=RED); L(c, (6.4, -3.2), (7.9, -3.2), c="#555"); c.save(S, "door")
@fig
def pachain(): c = Ckt(U=.42); chain(c, [("Microphone,\nmusic", 4, "some mV"), ("Mixer", 0, "emergency first"), ("Processor", 2, "filter, delay"), ("Amplifier", 1, "100 V"), ("Line A", 0, "speakers 1, 3, 5"), ("Line B", 0, "speakers 2, 4, 6"), ("Room", 4, "echo, noise"), ("Ear", 3, "10 to 15 dB above noise")], dy=2.8); c.save(S, "pachain")
@fig
def ceiling():
    c = Ckt(U=.45); L(c, (0, 4), (12, 4), lw=4, c="#777"); L(c, (0, 0), (12, 0), lw=4, c="#777"); L(c, (0, 1.6), (12, 1.6), c=GREY, ls="--"); c.txt((12.2, 1.6), "ear height", ha="left", fs=10.5)
    for x in (2.6, 6, 9.4): c.poly([(x, 3.85), (x - 2.25, 1.6), (x + 2.25, 1.6)], fc=F[0][0], ec=BLUE); B(c, x - .4, 3.75, .8, .3, 2)
    ar(c, (3.75, .9), (8.25, .9), RED, 1.7, True); c.txt((6, .5), "D", c=RED, bold=True); ar(c, (2.6, 4.6), (6, 4.6), GREEN, 1.7, True); c.txt((4.3, 4.95), "spacing s", c=GREEN, bold=True, fs=10.5); c.txt((6, 2.85), "α", bold=True); c.save(S, "ceiling")
@fig
def scs():
    c = Ckt(U=.42)
    for i in range(3): L(c, (-.5, i * 2.2 - 1), (13, i * 2.2 - 1), c="#999", lw=3); c.txt((-.8, i * 2.2), f"{i+1}F", ha="right", bold=True, fs=10.5)
    for i in (1, 2): bx(c, 3.5, i * 2.2, 1.8, 1, "IDF", 2, 11); L(c, (4.4, i * 2.2), (10.2, i * 2.2), c=BLUE, lw=2); bx(c, 11, i * 2.2, 1.6, .9, "socket", 0, 10.5)
    c.txt((7.4, 4.8), "horizontal cable, up to 90 m", c=BLUE, fs=10.5); bx(c, 3.5, 0, 1.8, 1, "MDF", 1, 11); bx(c, .6, 0, 1.7, 1, "provider", 4, 10.5); L(c, (1.45, 0), (2.6, 0)); L(c, (3.1, .5), (3.1, 1.7), c=ORANGE, lw=3); L(c, (3.1, 2.7), (3.1, 3.9), c=ORANGE, lw=3); c.txt((2.8, 1.6), "backbone, fiber", ha="right", c=ORANGE, fs=10.5); c.save(S, "scs")
@fig
def bms():
    c = Ckt(U=.42); bx(c, 5.5, 4.4, 5, 1, "server, screens, reports", 3, 11); L(c, (0, 3.3), (11, 3.3), c=GREEN, lw=2.6); c.txt((11.2, 3.3), "BACnet/IP", ha="left", c=GREEN, fs=10.5); L(c, (5.5, 3.9), (5.5, 3.3), c=GREEN)
    for x, t, D in ((1.7, "controller\nair", ("T", "valve", "fan")), (5.5, "controller\nlight", ("lux", "PIR", "DALI")), (9.3, "controller\npower", ("meter", "pump", "UPS"))):
        L(c, (x, 3.3), (x, 2.75), c=GREEN); bx(c, x, 2.2, 2.6, 1.1, t, 0, 10.5)
        for j, d in enumerate(D): bx(c, x + (j - 1) * 1.2, .3, 1.1, .7, d, 2, 9.5); L(c, (x + (j - 1) * 1.2, .65), (x + (j - 1) * .6, 1.65), c=ORANGE)
    for y, t in ((4.4, "management"), (2.2, "automation"), (.3, "field")): c.txt((-1, y), t, ha="right", bold=True, fs=10.5)
    c.save(S, "bms")
@fig
def plan():
    c = Ckt(U=.42); W_ = dict(lw=4, c="#666"); L(c, (0, 0), (13, 0), (13, 7), (0, 7), (0, 0), **W_); L(c, (0, 3), (5, 3), **W_); L(c, (6, 3), (13, 3), **W_); L(c, (0, 4.4), (2, 4.4), **W_); L(c, (3, 4.4), (8.6, 4.4), **W_); L(c, (9.6, 4.4), (13, 4.4), **W_); L(c, (6.5, 4.4), (6.5, 7), **W_); L(c, (8, 0), (8, 3), **W_)
    for x, y, t in ((3.2, 6.5, "Room 101"), (9.8, 6.5, "Room 102"), (3.6, .5, "Office"), (10.6, .5, "Kitchen")): c.txt((x, y), t, fs=10.5, bold=True)
    for x, y, t, k in ((3.2, 5.6, "S", BLUE), (9.8, 5.6, "S", BLUE), (4, 1.7, "S", BLUE), (10.5, 1.8, "H", RED), (3.2, 3.7, "S", BLUE), (9.4, 3.7, "S", BLUE)): c.circ((x, y), .32, fc="white", ec=k, z=6); c.txt((x, y), t, c=k, bold=True, fs=10.5)
    cam(c, .45, 3.7, 0); cam(c, 12.55, 3.7, 180); [c.poly([(x, y), (x + .5, y), (x + .25, y + .42)], fc=GREEN, ec=GREEN) for x, y in ((.3, 5), (.3, 6), (12.2, 5), (12.2, 6), (.3, 1), (.3, 2), (7.2, 1), (7.2, 2))]; B(c, 6.6, .1, 1.1, .55, 2, "rack", 9.5)
    for i, (t, k) in enumerate((("S smoke", BLUE), ("H heat", RED), ("▲ socket", GREEN))): c.txt((1 + i * 2.6, -.7), t, ha="left", c=k, fs=10.5)
    cam(c, 9, -.7); c.txt((9.8, -.7), "camera", ha="left", fs=10.5); L(c, (0, -1.5), (4, -1.5), lw=4); c.txt((4.3, -1.5), "scale bar: 5 m", ha="left", fs=10.5); c.save(S, "plan")
@fig
def handover(): c = Ckt(U=.42); chain(c, [("Test each\ndevice", 0, "by the installer"), ("Test all\ntogether", 2, "fire → doors, lifts"), ("Punch list", 1, "small defects"), ("Repair", 4, "with dates"), ("Acceptance", 3, "owner signs"), ("Documents,\ntraining", 0, "as-built, passwords"), ("Guarantee", 2, "1 to 3 years"), ("Maintenance", 3, "every year")], dy=2.9); c.save(S, "handover")
if __name__ == "__main__": main()

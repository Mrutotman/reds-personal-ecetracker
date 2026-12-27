"""Lesson figures for ECEN 463. Run: python3 tools/courses/btx_figs.py → content/btx/fig/*.svg"""
from figkit import *
S = "btx"; pi = math.pi
def L(k_, *a, **k): k_.line(list(a), **k)
def tower(c, x, y, h, w=.7): L(c, (x - w / 2, y), (x, y + h), (x + w / 2, y), lw=1.6, c="#555"); [L(c, (x - w / 2 * (1 - t), y + h * t), (x + w / 2 * (1 - t), y + h * t), lw=1, c="#555") for t in (.2, .4, .6, .8)]
def rows(c, R, w=2.8, g=.8, dy=2.6):
    for j, (B) in enumerate(R): flowrow(c, B, w=w, g=g, y=-dy * j)
@fig
def fmtx(): c = Ckt(U=.42); flowrow(c, [("Audio,\nstereo coder", 3, "MPX"), ("Exciter\n(DDS)", 0, "FM at 88–108 MHz"), ("Driver", 2, "about 50 W"), ("Final power\namplifier", 1, "kW, class C"), ("Harmonic\nfilter", 4, ""), ("Coupler", 5, "forward, reflected")], w=2.5, g=.7); ar(c, (17.25, 0), (18.1, 0)); c.txt((18.2, 0), "antenna", ha="left"); c.save(S, "fmtx")
@fig
def mpx():
    c = Ckt(U=.42); X = lambda f: f * .17; c.axes(-.2, 11.2, -.2, 3.6, yl="deviation"); c.txt((11.3, 0), "kHz", ha="left", fs=10.5)
    c.box(X(.5), 0, X(14.5), 2.6, "L + R", fc=F[0][0], ec=BLUE, r=0); c.box(X(23), 0, X(15), 1.6, "L − R", fc=F[2][0], ec=ORANGE, r=0); c.box(X(38), 0, X(15), 1.6, None, fc=F[2][0], ec=ORANGE, r=0); L(c, (X(19), 0), (X(19), .9), c=RED, lw=3); c.txt((X(19), 1.25), "pilot", c=RED, fs=10.5); c.box(X(55.6), 0, X(2.8), .7, None, fc=F[3][0], ec=GREEN, r=0); c.txt((X(57), 1.05), "RDS", c=GREEN, fs=10.5); [c.txt((X(f), -.35), str(f), fs=10) for f in (15, 19, 23, 38, 53, 57)]; c.save(S, "mpx")
@fig
def ntsc():
    c = Ckt(U=.42); X = lambda f: f * 1.7; L(c, (-.3, 0), (X(6) + .4, 0), c="#444"); c.line([(X(0), 0), (X(.5), 2.2), (X(5.45), 2.2), (X(5.45), 0)], c=GREY, lw=1.4, ls="--"); [(c.arrow((X(f), 0), (X(f), h), c=k, lw=2.4), c.txt((X(f), h + .35), t, c=k, fs=10.5)) for f, h, k, t in ((1.25, 3, BLUE, "picture"), (4.83, 1.4, ORANGE, "color"), (5.75, 2.4, RED, "sound"))]; [c.txt((X(f), -.35), t, fs=10) for f, t in ((0, "0"), (1.25, "1.25"), (4.83, "4.83"), (6.05, "6 MHz"))]; c.txt((X(5.6), -.35), "5.75", fs=10) if 0 else None; c.arrow((X(1.25), -.95), (X(5.75), -.95), c="#555", lw=1.1, both=True); c.txt((X(3.5), -1.3), "4.5 MHz", fs=10.5); c.save(S, "ntsc")
@fig
def segments():
    c = Ckt(U=.42)
    for i in range(13): m = i == 6; c.box(i, 0, 1, 1.4, "0" if m else str(12 - i if i > 6 else 11 - i) if 0 else ("1seg" if m else "HD"), fc=F[1 if m else 0][0], ec=F[1 if m else 0][1], fs=10, r=0)
    c.arrow((0, -.45), (13, -.45), c="#555", lw=1.1, both=True); c.txt((6.5, -.85), "13 × 428.57 kHz = 5.57 MHz in a channel of 6 MHz", fs=10.5); c.txt((6.5, 2.4), "center: QPSK for phones", c=RED, fs=10.5); ar(c, (6.5, 2.15), (6.5, 1.45), RED); c.txt((2.6, 1.85), "64-QAM for home TV", c=BLUE, fs=10.5); c.save(S, "segments")
@fig
def tschain(): c = Ckt(U=.42); [(bx(c, 0, y, 2.9, .95, t, k, 10.5), ar(c, (1.45, y), (2.9, y * .4))) for y, t, k in ((1.5, "HD encoder", 0), (.2, "SD encoders", 0), (-1.1, "1seg, data,\nEWBS", 3))]; bx(c, 4.3, .2, 2.8, 2.6, "Multiplexer\n(188-byte\npackets)", 2); [(bx(c, x, .2, 2.8, 1.4, t, k, 10.5), ar(c, (x - 2.2, .2), (x - 1.4, .2))) for x, t, k in ((7.9, "STL", 4), (11.5, "OFDM exciter\n(FEC, IFFT)", 0), (15.1, "Amplifier,\nmask filter", 1))]; ar(c, (16.5, .2), (17.4, .2)); c.txt((17.5, .2), "antenna", ha="left"); c.txt((11.5, 1.6), "GPS for the SFN", fs=10, c="#555"); c.save(S, "tschain")
@fig
def bays():
    c = Ckt(U=.42); L(c, (0, -4.6), (0, 3.4), lw=4, c=GREY); [(c.circ((.45, 2.6 - 1.5 * i), .38, fc="white", ec=BLUE, lw=2.2), L(c, (0, 2.6 - 1.5 * i), (.1, 2.6 - 1.5 * i))) for i in range(4)]; c.arrow((-.7, 2.6), (-.7, 1.1), c="#555", lw=1.1, both=True); c.txt((-.85, 1.85), "about λ", ha="right", fs=10.5); t = np.linspace(-pi / 2, pi / 2, 400); a = np.abs(np.sin(4 * pi * np.sin(t)) / (4 * np.sin(pi * np.sin(t) + 1e-9))); r = 7.5 * np.minimum(a, 1) * np.cos(t); c.at(1.1, .35); c.plot(r * np.cos(t), r * np.sin(t), c=RED); c.txt((4.6, 1.3), "strong toward the horizon", fs=10.5, c=RED); c.txt((2.9, -2.6), "weak zones (nulls) near the tower", ha="left", fs=10.5, c="#555"); c.at(0, 0); L(c, (-1.5, -4.6), (9, -4.6), lw=2); c.save(S, "bays")
@fig
def horizon():
    c = Ckt(U=.42); R = 26; a = np.linspace(-.27, .27, 80); c.plot(R * np.sin(a), R * np.cos(a) - R, c="#555", lw=2.2); p = lambda t, h: ((R + h) * math.sin(t), (R + h) * math.cos(t) - R); A, B = p(-.2, 1.9), p(.17, .55); L(c, p(-.2, 0), A, lw=3, c=BLUE); L(c, p(.17, 0), B, lw=3, c=GREEN); L(c, A, B, c=RED, lw=1.8); c.txt((A[0] - .2, A[1]), "h_t", ha="right", c=BLUE); c.txt((B[0] + .25, B[1] + .2), "h_r", ha="left", c=GREEN); c.txt((-.5, 1.55), "radio horizon d", c=RED, fs=11); c.txt((0, -.7), "earth (radius × 4/3)", fs=10.5, c="#555"); c.save(S, "horizon")
@fig
def link():
    c = Ckt(U=.42); x = np.linspace(0, 14, 120); y = .9 * np.sin(x / 14 * pi); c.poly([(0, -2.2), *zip(x, y - 2.2 + .3), (14, -2.2)], fc="#e4ead8", ec="#8a9a6a"); L(c, (0, -2), (0, 1.4), lw=3, c=GREY); L(c, (14, -2), (14, 1.4), lw=3, c=GREY); L(c, (0, 1.4), (14, 1.4), c=RED, lw=1.8); w = 1.25 * np.sqrt(np.maximum(0, x * (14 - x))) / 7; c.plot(x, 1.4 + w, c=BLUE, lw=1.4, ls="--"); c.plot(x, 1.4 - w, c=BLUE, lw=1.4, ls="--"); [c.poly([(k, 1.75), (k + s * .3, 1.4), (k, 1.05)], fc=LGREY, ec=INK) for k, s in ((0, -1), (14, 1))]; c.txt((7, 3), "first Fresnel zone", c=BLUE, fs=10.5); c.arrow((7, 1.4), (7, .15), c=BLUE, lw=1.3, both=True, head=8); c.txt((7.2, .7), "F_1", ha="left", c=BLUE); c.txt((7, -1.6), "bulge of the earth", fs=10.5, c="#5d6b3f"); c.txt((10.5, 1.7), "line of sight", c=RED, fs=10.5); c.save(S, "link")
@fig
def sat():
    c = Ckt(U=.42); c.box(4.4, 4.2, 1.6, .8, "satellite", fc=LGREY, ec=INK, fs=10); [c.box(x, 4.35, 1.6, .5, None, fc=LBLUE, ec=BLUE, r=0) for x in (2.7, 6.1)]; bx(c, -.6, 0, 3, 1, "network studio,\nuplink", 1, 10.5); c.arrow((-.4, .55), (4.6, 4.1), c=RED, lw=2); c.txt((1.3, 2.8), "up: 6 or 14 GHz", ha="right", c=RED, fs=10.5)
    for i, t in enumerate(("relay station", "cable headend", "homes (DTH)")): x = 5 + 3.4 * i; bx(c, x, 0, 3, 1, t, 3, 10.5); c.arrow((5.4, 4.1), (x, .55), c=BLUE, lw=1.6)
    c.txt((9, 2.9), "down: 4 or 12 GHz", ha="left", c=BLUE, fs=10.5); c.save(S, "sat")
@fig
def catv():
    c = Ckt(U=.42); flowrow(c, [("Headend", 1, "satellite, local, internet"), ("Optical\nnode", 0, "light to RF"), ("Amplifier", 2, "gain and tilt"), ("Tap", 4, ""), ("Home:\nbox, TV", 3, "0 to +10 dBmV")], w=2.7, g=1.6); [c.txt((2.15 + 4.3 * i, .35), t, fs=10, c=k) for i, (t, k) in enumerate((("fiber", RED), ("coax", INK), ("coax", INK), ("drop", INK)))]; L(c, (12.9, -.6), (12.9, -1.5)); ar(c, (12.9, -1.5), (14.6, -1.5)); c.txt((14.75, -1.5), "more homes", ha="left", fs=10.5); c.save(S, "catv")
@fig
def mcast():
    c = Ckt(U=.42)
    for ox, t, m in ((0, "unicast: 4 copies", 0), (9.6, "multicast: 1 copy", 1)):
        c.at(ox, 0); bx(c, 0, 0, 1.8, 1, "server", 1, 10.5); bx(c, 3.8, 0, 1.8, 1, "router", 4, 10.5); [L(c, (.9, k), (2.9, k), c=RED, lw=1.6) for k in ((0,) if m else (-.36, -.12, .12, .36))]
        for i in range(4): y = 2.1 - 1.4 * i; bx(c, 7, y, 1.4, .8, "viewer", 3, 9.5); L(c, (4.7, (1.5 - i) * .2), (6.3, y), c=BLUE, lw=1.6)
        c.txt((3.4, 3.2), t, bold=True)
    c.save(S, "mcast")
@fig
def iboc():
    c = Ckt(U=.42); X = lambda f: f * .032; x = np.linspace(-130, 130, 160); c.plot(X(x), 3.2 * np.exp(-(x / 62) ** 4) + .02, c=BLUE); c.poly([(X(-130), 0), *zip(X(x), 3.2 * np.exp(-(x / 62) ** 4)), (X(130), 0)], fc=LBLUE, ec="none"); [c.box(X(a), 0, X(69), .9, "digital", fc=F[3][0], ec=GREEN, fs=10, r=0) for a in (129, -198)]; L(c, (X(-225), 0), (X(225), 0), c="#444"); c.txt((0, 1.3), "analog FM", c=BLUE); [c.txt((X(f), -.35), t, fs=10) for f, t in ((-200, "−200"), (-129, "−129"), (0, "0"), (129, "+129"), (200, "+200 kHz"))]; c.save(S, "iboc")
@fig
def stream(): c = Ckt(U=.42); flowrow(c, [("Studio\nmixer", 4, ""), ("Encoder\n(2 of them)", 0, "AAC, H.264"), ("Origin\nserver", 1, "segments"), ("CDN edge\nservers", 2, "near the users"), ("Player", 3, "chooses the quality")], w=2.8, g=.9); c.save(S, "stream")
@fig
def site():
    c = Ckt(U=.42); flowrow(c, [("Mains", 4, ""), ("Transfer\nswitch", 2, ""), ("Regulator,\narresters", 0, "")], w=2.6, g=.8); bx(c, 0, -2.4, 2.6, 1.2, "Generator", 1); ar(c, (1.3, -2.1), (2.6, -.62)); bx(c, 10.6, 0, 2.8, 1.2, "Transmitter", 1); ar(c, (8.1, 0), (9.2, 0)); bx(c, 6.8, -2.4, 2.6, 1.2, "UPS", 3); ar(c, (6.8, -.6), (6.8, -1.8)); bx(c, 10.6, -2.4, 2.8, 1.2, "Exciter,\nremote control", 0, 10.5); ar(c, (8.1, -2.4), (9.2, -2.4)); ar(c, (10.6, -1.8), (10.6, -.6)); bx(c, 10.6, 2.3, 2.8, 1, "STL receiver", 4, 10.5); L(c, (12, 2.3), (12.7, 2.3), (12.7, -2.4)); ar(c, (12.7, -2.4), (12, -2.4)); ar(c, (12, 0), (14, 0), RED, 2); tower(c, 14.6, -1, 4); c.txt((14.6, -1.4), "antenna", fs=10.5); c.save(S, "site")
if __name__ == "__main__": main()

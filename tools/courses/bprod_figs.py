"""Lesson figures for ECEN 363. Run: python3 tools/courses/bprod_figs.py → content/bprod/fig/*.svg"""
from figkit import *
S = "bprod"; pi = math.pi
def L(k_, *a, **k): k_.line(list(a), **k)
@fig
def chain():
    c = Ckt(U=.42); flowrow(c, [("Production\ncontrol room", 0, "live shows"), ("Master\ncontrol", 1, "playlist, ads"), ("STL", 4, "microwave, fiber"), ("Transmitter", 2, ""), ("Home\nreceiver", 3, "")], w=2.9, g=.9); [(bx(c, x, 2.4, 2.9, 1, t, k, 10.5), ar(c, (x, 1.9), (x, .6))) for x, t, k in ((0, "cameras, audio", 5), (3.8, "servers, archive", 5))]; c.save(S, "chain")
@fig
def patterns():
    c = Ckt(U=.42); t = np.linspace(0, 2 * pi, 200)
    for i, (n, f) in enumerate((("omnidirectional", lambda a: 1 + 0 * a), ("cardioid", lambda a: (1 + np.cos(a)) / 2), ("hypercardioid", lambda a: np.abs(.25 + .75 * np.cos(a))), ("bidirectional", lambda a: np.abs(np.cos(a))))):
        c.at(4.2 * i, 0); c.circ((0, 0), 1.6, ec=GREY, lw=.8, fc="white", z=1); L(c, (-1.6, 0), (1.6, 0), c=GREY, lw=.7); L(c, (0, -1.6), (0, 1.6), c=GREY, lw=.7); r = 1.6 * f(t); c.plot(r * np.sin(t), r * np.cos(t), c=BLUE); c.dot((0, 0)); c.txt((0, -2.1), n, fs=10.5)
    c.at(0, 0); c.txt((6.3, 2.2), "front (toward the speaker) is up", fs=10, c="#555"); c.save(S, "patterns")
@fig
def console(): c = Ckt(U=.42); flowrow(c, [("Gain", 1, "−60 dBu to line"), ("High-pass\nfilter", 0, "80 Hz"), ("Equalizer", 0, ""), ("Compressor", 2, ""), ("Fader", 3, ""), ("Mix bus", 4, "to master")], w=2.4, g=.7); ar(c, (-2.2, 0), (-1.2, 0)); c.txt((-2.3, 0), "mic", ha="right"); L(c, (9.3 + 1.55, 0), (9.3 + 1.55, -1.9)); c.txt((10.85, -2.2), "aux sends: monitors, effects", fs=10.5); c.dot((10.85, 0)); c.save(S, "console")
@fig
def camera():
    c = Ckt(U=.42); bx(c, 0, 0, 1.8, 1.6, "Lens,\niris", 4); bx(c, 2.9, 0, 1.8, 1.6, "Filters,\nprism", 0); ar(c, (-2.2, 0), (-.9, 0), ORANGE, 2); c.txt((-2.3, 0), "light", ha="right"); ar(c, (.9, 0), (2, 0), ORANGE, 2)
    for y, t, k, q in ((1.6, "red sensor", 1, RED), (0, "green sensor", 3, GREEN), (-1.6, "blue sensor", 0, BLUE)): bx(c, 6.4, y, 2.6, .95, t, k, 10.5); ar(c, (3.8, y * .3), (5.1, y), q, 1.7); ar(c, (7.7, y), (9.1, y * .5))
    bx(c, 10.6, 0, 3, 2.4, "White balance,\ngain, gamma,\nmatrix", 2, 10.5); ar(c, (12.1, 0), (13.2, 0)); c.txt((13.3, 0), "Y, C_B, C_R\nSDI or IP", ha="left", fs=10.5); c.save(S, "camera")
@fig
def subs():
    c = Ckt(U=.42)
    for i, (n, f) in enumerate((("4:4:4", lambda x, y: 1), ("4:2:2", lambda x, y: x % 2 == 0), ("4:2:0", lambda x, y: x % 2 == 0 and y % 2 == 0))):
        c.at(5.2 * i, 0)
        for x in range(4):
            for y in range(2): c.box(x, -y, 1, 1, None, fc="white", ec=GREY, r=0); c.circ((x + .5, .5 - y), .13, fc=INK, z=5); f(x, y) and c.circ((x + .5, .5 - y), .33, fc="#f7c9a9", ec=ORANGE, lw=1.4, z=4)
        c.txt((2, 1.5), n, bold=True); c.txt((2, -1.5), ["all pixels", "every 2nd column", "every 2nd column and line"][i], fs=10, c="#555")
    c.at(0, 0); c.txt((7.2, -2.2), "black dot: brightness; orange: color", fs=10.5, c="#555"); c.save(S, "subs")
@fig
def threep():
    c = Ckt(U=.42); c.circ((0, 0), .55, fc=F[2][0], ec=ORANGE); c.txt((0, 0), "talent", fs=9); bx(c, 0, -4, 1.8, 1, "camera", 4); L(c, (0, -3.5), (0, -.6), c=GREY, ls="--", lw=1.1)
    for p, t, k, q in (((-3.4, -3), "key\n(bright)", 1, RED), ((3.4, -3), "fill\n(soft)", 0, BLUE), ((1.6, 3.2), "back", 3, GREEN)): bx(c, *p, 1.9, 1, t, k, 10.5); d_ = math.hypot(*p); ar(c, (p[0] * .72, p[1] * .72), (p[0] / d_ * .7, p[1] / d_ * .7), q, 1.8)
    L(c, (-4.4, 4.4), (4.4, 4.4), c=GREY, lw=3); c.txt((0, 4.8), "background", fs=10.5, c="#555"); c.save(S, "threep")
@fig
def plan():
    c = Ckt(U=.42)
    for x, y, w, h, t, k in ((0, 0, 7, 5, "Studio\n(high ceiling, lighting grid)", 0), (0, 5, 3.5, 2.4, "Scene dock", 4), (3.5, 5, 3.5, 2.4, "Make-up,\ndressing", 4), (7, 3.6, 1.5, 1.4, "sound\nlock", 2), (7, 0, 5.5, 3.6, "Production control room\n(video, audio, light)", 1), (8.5, 3.6, 4, 3.8, "Central apparatus\nroom", 2), (12.5, 3.6, 3.6, 3.8, "Master\ncontrol", 1), (12.5, 0, 3.6, 3.6, "Edit suites", 3)): c.box(x, y, w, h, t, fc=F[k][0], ec=F[k][1], fs=10.5, r=0)
    c.save(S, "plan")
@fig
def switcher():
    c = Ckt(U=.42); [(c.txt((-1.2, 2.4 - 1.2 * i), t, ha="right", fs=10.5), ar(c, (-1.05, 2.4 - 1.2 * i), (0, 2.4 - 1.2 * i))) for i, t in enumerate(("cameras 1 to 4", "video server", "graphics + key", "remote feed"))]; bx(c, 1.4, .6, 2.8, 4.6, "Crosspoints\n(PGM, PST,\nkey, aux)", 4, 10.5); ar(c, (2.8, .6), (3.8, .6)); bx(c, 5.4, .6, 3.2, 1.6, "M/E: cut, mix,\nwipe, chroma key", 0, 10.5); ar(c, (7, .6), (8, .6)); bx(c, 9.5, .6, 3, 1.6, "Downstream\nkeyer: logo", 2, 10.5); ar(c, (11, .6), (12, .6), RED, 2); c.txt((12.15, .6), "program\nout", ha="left", c=RED, bold=True); L(c, (2.8, -1.2), (12, -1.2), c=GREEN, lw=1.6); c.txt((12.15, -1.2), "preview monitor, aux", ha="left", fs=10.5, c=GREEN); c.save(S, "switcher")
@fig
def gop():
    c = Ckt(U=.42); s = "IBBPBBPBBPBBI"; H = dict(I=2.6, P=1.7, B=.9); K = dict(I=1, P=0, B=3)
    for i, t in enumerate(s): c.box(1.15 * i, 0, .85, H[t], t, fc=F[K[t]][0], ec=F[K[t]][1], bold=True, r=0)
    c.arrow((0, -.45), (1.15 * 12, -.45), c="#555", lw=1.1, both=True); c.txt((6.9, -.85), "one GOP (12 frames)", fs=10.5); c.txt((6.9, 3), "height = size of the coded frame", fs=10.5, c="#555"); c.save(S, "gop")
@fig
def mcr():
    c = Ckt(U=.42); [(bx(c, 0, y, 3.4, .95, t, k, 10.5), ar(c, (1.7, y), (3.2, y * .45))) for y, t, k in ((2.4, "main server", 0), (1.2, "backup server", 0), (0, "live studio", 3), (-1.2, "satellite, network", 4))]; bx(c, 4.6, .3, 2.8, 3, "Router,\nmaster\nswitcher", 1); ar(c, (6, .3), (7, .3)); bx(c, 8.4, .3, 2.8, 1.5, "Logo, captions,\nrating", 2, 10.5); ar(c, (9.8, .3), (10.8, .3)); bx(c, 12.2, .3, 2.8, 1.5, "Loudness,\nencoder", 0, 10.5); ar(c, (13.6, .3), (14.6, .3)); c.txt((14.75, .3), "to the\ntransmitter", ha="left", fs=10.5); bx(c, 4.6, 3.3, 5, .9, "automation + playlist", 5, 10.5); ar(c, (4.6, 2.85), (4.6, 1.8)); bx(c, 12.2, -2.2, 4.4, .9, "off-air monitor, alarms", 3, 10.5); c.save(S, "mcr")
@fig
def permit(): c = Ckt(U=.42); flowrow(c, [("Franchise", 1, "Congress"), ("Construction\npermit", 0, "NTC"), ("Tower\nclearance", 4, "CAAP, LGU"), ("Inspection", 2, "NTC"), ("Station\nlicense", 3, "NTC, renewed")], w=2.8, g=.8); c.save(S, "permit")
if __name__ == "__main__": main()

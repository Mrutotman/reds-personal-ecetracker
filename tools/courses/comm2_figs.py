"""Communications 2 block diagrams and circuits (replaces the blurry PNGs; the plots stay as they were).
Run: python3 tools/courses/comm2_figs.py && (cd tools/courses && python3 patch_orig.py comm2)"""
import sys
import comm1_figs as c1
from comm1_figs import *

c1.OUT = OUT = Path(__file__).resolve().parent / "origfig" / "comm2"; FIGS = {}
def fig(f): FIGS[f.__name__] = f; return f
A = dict(c=INK, lw=1.4)
def opamp(c, x, y, h=2.6, top="−"):   # left edge at x; inputs at y ± h/4; output at x + 2.4
    c.poly([(x, y - h / 2), (x, y + h / 2), (x + 2.4, y)], fc=LBLUE, ec=BLUE); c.txt((x + .4, y + h / 4), top, fs=13); c.txt((x + .4, y - h / 4), "+" if top == "−" else "−", fs=13); return x + 2.4
def mx(c, x, y, t=None, up=True): mix(c, (x, y)); t and c.txt((x, y + (.8 if up else -.8)), t, va="bottom" if up else "top", fs=10.5)
def bx(c, x, y, w, h, t, g=False): c.box(x - w / 2, y - h / 2, w, h, t, fs=10.5, **(dict(fc=LGREY, ec="#667") if g else {}))

@fig
def m2_3():
    c = Ckt(U=.4); c.term((-1.2, -.65), "v_in"); c.w([(-1.08, -.65), (0, -.65)]); o = opamp(c, 0, 0); c.w([(0, .65), (-.5, .65), (-.5, 1.9), (3, 1.9), (3, 0)]); c.w([(o, 0), (3.4, 0)]); c.dot((3, 0)); c.txt((1.1, -1.8), "input buffer", c="#555", fs=10.5)
    c.switch((3.4, 0), (5.6, 0)); c.arrow((4.5, 1.7), (4.5, .35), c=ORANGE, lw=1.5); c.txt((4.5, 2), "sample pulse", c=ORANGE); c.txt((4.5, -.55), "FET switch Q_1", c="#555", fs=10.5); c.w([(5.6, 0), (7.6, 0)]); c.dot((6.4, 0)); c.cap((6.4, 0), (6.4, -2.2), "C_H", "r"); c.gnd((6.4, -2.2))
    o = opamp(c, 7.6, .65); c.w([(7.6, 1.3), (7.1, 1.3), (7.1, 2.55), (10.6, 2.55), (10.6, .65)]); c.w([(o, .65), (11.5, .65)]); c.dot((10.6, .65)); c.term((11.5, .65)); c.txt((11.8, .65), "PAM out\n(to ADC)", ha="left"); c.txt((8.8, -1.15), "output buffer", c="#555", fs=10.5); c.save("", "m2_3")
@fig
def m3_1():
    c = Ckt(U=.35); X = row(c, 0, 0, ["bandpass\n(anti-alias) filter", "sample\nand hold", "ADC: quantize\nand encode", "parallel\nto serial", "line\ncoder"], w=[3.7, 2.5, 3.5, 2.5, 2.2], first="analog\ninput", last="PCM\nout"); c.arrow((X[1], -1.6), (X[1], -.65), c=ORANGE, lw=1.5); c.txt((X[1], -1.95), "sample pulse f_s", c=ORANGE); c.txt((X[3], -1.1), "line speed = f_s × n", c=GREEN); c.save("", "m3_1")
@fig
def m3_3(): c = Ckt(U=.35); row(c, 0, 0, ["regenerative repeater\nand line receiver", "serial to\nparallel", "DAC", "hold\ncircuit", "LPF"], w=[4.8, 2.5, 2, 2.2, 2], first="PCM\nin", last="analog\nout"); c.save("", "m3_3")
@fig
def m4_4():
    c = Ckt(U=.4); o = opamp(c, 3, 3); c.txt((4, 4.75), "comparator", c="#555"); c.term((.8, 2.35), "analog\nin"); c.w([(.92, 2.35), (3, 2.35)]); c.w([(o, 3), (8.6, 3)]); c.dot((7.6, 3)); c.arrow((8.6, 3), (9.4, 3), **A); c.txt((9.55, 3), "DM out\n(1 bit per sample)", ha="left"); bx(c, 6, 0, 3.2, 1.4, "up/down\ncounter"); bx(c, 2, 0, 2.2, 1.4, "DAC")
    c.w([(7.6, 3), (7.6, 1.3), (8.3, 1.3), (8.3, 0)]); c.arrow((8.3, 0), (7.6, 0), **A); c.arrow((4.4, 0), (3.1, 0), **A); c.w([(.9, 0), (-1.3, 0), (-1.3, 3.65)]); c.arrow((-1.3, 3.65), (3, 3.65), **A); c.txt((-.4, 4), "staircase", c=BLUE, ha="left"); c.arrow((6, -1.7), (6, -.7), c=ORANGE, lw=1.5); c.txt((6, -2), "clock f_s", c=ORANGE); c.save("", "m4_4")
@fig
def m5_4():
    c = Ckt(U=.35); N = ["channel bank\nDS-1 (T1)\n1.544 Mbps\n24 channels", "M12\nDS-2\n6.312 Mbps\n96 channels", "M23\nDS-3\n44.736 Mbps\n672 channels", "M34\nDS-4\n274.176 Mbps\n4032 channels"]; X = row(c, 0, 0, N, w=3.6, gap=1.5, h=2.9); c.arrow((-1.2, 0), (0, 0), **A); c.txt((-1.35, 0), "24 voice\nchannels\n(DS-0,\n64 kbps)", ha="right")
    for i, t in enumerate(("× 4", "× 7", "× 6")): c.txt(((X[i] + X[i + 1]) / 2, .4), t, c=RED)
    c.save("", "m5_4")
@fig
def m6_3():
    c = Ckt(U=.38); c.txt((-.3, 0), "binary\ndata ±V", ha="right"); c.arrow((-.15, 0), (1, 0), **A); bx(c, 2.7, 0, 3.4, 1.4, "VCO\n(center f_c)"); c.arrow((4.4, 0), (9.25, 0), **A); c.txt((6.5, .35), "FSK on the channel"); mx(c, 9.8, 0, "phase\ncomparator"); c.arrow((10.35, 0), (11.8, 0), **A); bx(c, 12.8, 0, 2, 1.3, "LPF"); c.arrow((13.8, 0), (16, 0), **A); c.txt((16.15, 0), "data out", ha="left"); c.dot((14.8, 0)); c.w([(14.8, 0), (14.8, -2.5)]); c.arrow((14.8, -2.5), (13.8, -2.5), **A); bx(c, 12.8, -2.5, 2, 1.2, "VCO"); c.w([(11.8, -2.5), (9.8, -2.5)]); c.arrow((9.8, -2.5), (9.8, -.55), **A)
    c.line([(8.7, 2.3), (15.4, 2.3), (15.4, -3.5), (8.7, -3.5), (8.7, 2.3)], ls="--", c=GREY, lw=1.2); c.txt((11.7, -4), "PLL demodulator: the VCO control voltage\njumps between two levels, and that is the data", c="#555", va="top", fs=10.5); c.save("", "m6_3")
@fig
def m7_2():
    src = c1.m7_2; T0 = Ckt.txt; new = {"v_m\nin": "carrier\nin", "DSBSC\nout": "BPSK\nout", "carrier v_c, between the center taps": "binary data ±V, between the center taps"}; s0 = Ckt.save
    Ckt.txt = lambda self, p, s, *a, **k: T0(self, p, new.get(s, s), *a, **k); Ckt.save = lambda self, slug, n: s0(self, slug, "m7_2")
    try: src(True)
    finally: Ckt.txt, Ckt.save = T0, s0
@fig
def m7_3():
    c = Ckt(U=.37); c.txt((-.3, 0), "BPSK\nin", ha="right"); c.arrow((-.15, 0), (1, 0), **A); bx(c, 2, 0, 2, 1.3, "BPF"); c.arrow((3, 0), (7.25, 0), **A); mx(c, 7.8, 0, "product\ndetector"); c.arrow((8.35, 0), (9.6, 0), **A); bx(c, 10.6, 0, 2, 1.3, "LPF"); c.arrow((11.6, 0), (12.8, 0), **A); bx(c, 14.3, 0, 3, 1.3, "level\nconverter"); c.arrow((15.8, 0), (16.8, 0), **A); c.txt((16.95, 0), "data", ha="left")
    c.dot((4.4, 0)); c.arrow((4.4, 0), (4.4, -1.75), **A); bx(c, 4.4, -2.4, 3, 1.3, "carrier\nrecovery"); c.w([(5.9, -2.4), (7.8, -2.4)]); c.arrow((7.8, -2.4), (7.8, -.55), **A); c.dot((12.2, 0)); c.arrow((12.2, 0), (12.2, -1.75), **A); bx(c, 12.2, -2.4, 3, 1.3, "clock\nrecovery"); c.w([(13.7, -2.4), (14.3, -2.4)]); c.arrow((14.3, -2.4), (14.3, -.65), **A); c.save("", "m7_3")
@fig
def m7_4():
    c = Ckt(U=.38); c.txt((-.3, 0), "data f_b", ha="right"); c.arrow((-.15, 0), (1, 0), **A); bx(c, 2.2, 0, 2.4, 6, "bit\nsplitter")
    for s, n in ((1, "I"), (-1, "Q")): y = 2.3 * s; c.arrow((3.4, y), (7.25, y), **A); c.txt((5.2, y + .35), f"{n} data, f_b / 2"); mix(c, (7.8, y)); c.txt((7.8, y + .8 * s), "balanced modulator", va="bottom" if s > 0 else "top", fs=10.5); c.w([(8.35, y), (11.2, y)]); c.arrow((11.2, y), (11.2, .55 * s), **A)
    c.circ((7.8, .3), .55); x = np.linspace(-.32, .32, 30); c.w([(7.8 + q, .3 + .18 * math.sin(q / .32 * math.pi)) for q in x], z=4); c.txt((7.05, .3), "carrier\nsin ω_c t", ha="right", fs=10.5); c.arrow((7.8, .85), (7.8, 1.75), **A); c.w([(7.8, -.25), (7.8, -.55)]); bx(c, 7.8, -.85, 1.4, .7, "90°", True); c.arrow((7.8, -1.2), (7.8, -1.75), **A); mix(c, (11.2, 0), "Σ"); c.arrow((11.75, 0), (12.9, 0), **A); c.txt((13.05, 0), "QPSK", ha="left"); c.save("", "m7_4")
@fig
def m8_3(): c = Ckt(U=.37); X = row(c, 0, 0, ["squarer\n( )²", "BPF\ntuned to 2f_c", "PLL", "÷ 2"], w=[2.6, 3.4, 2, 2], gap=1.3, first="BPSK\n± cos ω_c t", last="recovered\ncarrier f_c"); c.txt(((X[0] + X[1]) / 2 - .2, .4), "2f_c", c=RED); c.save("", "m8_3")
@fig
def m10_4():
    c = Ckt(U=.38); c.txt((-.3, 0), "data", ha="right"); c.arrow((-.15, 0), (1, 0), **A); X = (1.55, 4.4, 10.4, 13.4); N = ("spread", "BPSK\nmodulator", "BPSK\ndemodulator", "despread"); S = ("PN code", "carrier", "carrier", "same PN code,\nin sync")
    for i, x in enumerate(X):
        mx(c, x, 0, N[i]); c.arrow((x, -1.7), (x, -.55), c=ORANGE, lw=1.5); c.txt((x, -1.9), S[i], c=ORANGE, va="top", fs=10.5)
        if i < 3: c.arrow((x + .55, 0), (X[i + 1] - .55, 0), **A)
    c.txt((7.4, .35), "channel + jammer", c=RED); c.arrow((13.95, 0), (15.2, 0), **A); bx(c, 16.3, 0, 2.2, 1.3, "data\nfilter"); c.arrow((17.4, 0), (18.5, 0), **A); c.txt((18.65, 0), "data", ha="left"); c.save("", "m10_4")
@fig
def m10_6():
    c = Ckt(U=.4); X = row(c, 0, 0, ["Q_1", "Q_2", "Q_3", "Q_4"], w=1.9, gap=1.3); c.arrow((X[3] + .95, 0), (X[3] + 3, 0), **A); c.txt((X[3] + 3.15, 0), "PN out\n(15 chips)", ha="left"); t3, t4 = X[2] + 1.6, X[3] + 1.8; c.dot((t3, 0), (t4, 0)); gx, gy = X[2] - .2, -2.7
    c.w([(t3, 0), (t3, gy + .3), (gx, gy + .3)]); c.w([(t4, 0), (t4, gy - .3), (gx, gy - .3)]); mix(c, (gx - .3, gy), "⊕", .62); c.txt((gx - .3, gy - 1), "XOR", fs=10.5, c="#555"); c.w([(gx - .92, gy), (-1.2, gy), (-1.2, 0)]); c.arrow((-1.2, 0), (0, 0), **A); c.txt(((X[0] + X[1]) / 2 - .3, gy + .35), "feedback", c="#555", fs=10.5); c.save("", "m10_6")

if __name__ == "__main__":
    for n, f in FIGS.items():
        if len(sys.argv) < 2 or n in sys.argv[1:]: f(); (OUT / f"{n}.png").unlink(missing_ok=True)
    print(len(FIGS), "drawn")

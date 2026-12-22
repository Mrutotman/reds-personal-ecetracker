"""Communications 1 study-guide figures (replaces the original PNGs).
Run: python3 tools/courses/comm1_figs.py && (cd tools/courses && python3 patch_orig.py comm1)   -> tools/courses/origfig/comm1/*.svg"""
import sys
import ckt
from ckt import *

FIGS = {}
OUT = Path(__file__).resolve().parent / "origfig" / "comm1"
def save(fig, slug, name):
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", pad_inches=0.14, facecolor="white", metadata={"Date": None}); plt.close(fig)
ckt.save = save
def fig(f): FIGS[f.__name__] = f; return f
def graph(w=5.4, h=2.9, n=1, m=1):
    f, a = plt.subplots(m, n, figsize=(w, h)); return f, a
def lbl(a, x, y, s, c=INK, fs=10, **k): a.text(x, y, T(s), color=c, fontsize=fs, **k)
def bare(a, xl=None, yl=None):
    a.set_xticks([]); a.set_yticks([])
    if xl: a.set_xlabel(T(xl))
    if yl: a.set_ylabel(T(yl))
def head(a, s): a.set_title(T(s, True), fontsize=10.5, fontweight="bold")

def row(c, x, y, names, w=2.7, gap=.8, h=1.3, red=(), first=None, last=None, back=False):
    """Boxes left to right (or right to left with back=True) joined by arrows. Returns their centre x values."""
    W = w if isinstance(w, (list, tuple)) else [w] * len(names); X = []; d = -1 if back else 1
    if first: c.txt((x - d * 1.15, y), first, ha="right" if d > 0 else "left"); c.arrow((x - d * 1.0, y), (x, y), c=INK, lw=1.4)
    for i, (n, wi) in enumerate(zip(names, W)):
        r = i in red; c.box(x if d > 0 else x - wi, y - h / 2, wi, h, n, fc=LRED if r else LBLUE, ec=RED if r else BLUE, fs=10.5); X.append(x + d * wi / 2); x += d * wi
        if i < len(names) - 1: c.arrow((x, y), (x + d * gap, y), c=INK, lw=1.4); x += d * gap
    if last: c.arrow((x, y), (x + d * .9, y), c=INK, lw=1.4); c.txt((x + d * 1.05, y), last, ha="left" if d > 0 else "right")
    return X
def mix(c, p, s="×", r=.55): c.circ(p, r, fc=LBLUE, ec=BLUE); c.txt(p, s, fs=14)

@fig
def m1_1():
    c = Ckt(); X = row(c, 0, 0, ["source", "transmitter", "channel\n(medium)", "receiver", "destination"], w=2.9); c.box(X[2] - 1.45, 1.6, 2.9, 1.1, "noise", fc=LRED, ec=RED, fs=10.5); c.arrow((X[2], 1.6), (X[2], .65), c=RED, lw=1.4); c.save("", "m1_1")
@fig
def m1_2():
    c = Ckt(U=.4); x = np.linspace(0, 14, 80); c.plot(x, 4.5 + .5 * np.sin(x / 14 * np.pi), c=GREY, ls="--", lw=1.4); c.txt((.2, 5.15), "ionosphere", c="#555", ha="left"); c.w([(-.4, 0), (14.4, 0)]); c.txt((7, -.4), "ground", c="#555", fs=10.5)
    for X, t in ((.8, "Tx"), (13.2, "Rx")): c.w([(X, 0), (X, 2)], lw=2.4); c.txt((X, -.4), t, bold=True)
    c.arrow((.8, 2), (7, 4.95), c=RED); c.arrow((7, 4.95), (13.2, 2), c=RED); c.txt((7, 3.25), "sky wave: 3 to 30 MHz", c=RED); c.arrow((.95, 1.8), (13.05, 1.8), c=BLUE); c.txt((7, 2.15), "space wave (line of sight): above 30 MHz", c=BLUE); c.arrow((.95, .45), (13.05, .45), c=GREEN); c.txt((7, .82), "ground wave: below 2 MHz", c=GREEN); c.save("", "m1_2")
@fig
def m1_3():
    f, A = graph(7.4, 1.9, 3); t = np.linspace(0, 2, 500); s = np.sin(2 * np.pi * t)
    for a, y, n in zip(A, (.45 * s, np.clip(1.5 * s, -.75, .75), .8 * s + .22 * np.sin(2 * np.pi * 7 * t)), ("Attenuation", "Distortion", "Interference")): a.plot(t, s, color=GREY, ls="--", lw=1.3, label="sent"); a.plot(t, y, color=BLUE, lw=2.2, label="received"); bare(a); head(a, n); a.spines["left"].set_visible(False); a.spines["bottom"].set_visible(False)
    A[1].legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, -.02), fontsize=10); save(f, "", "m1_3")
@fig
def m1_4():
    f, A = graph(7, 2.5, 2); t = np.linspace(0, 2.1, 400); a = A[0]; a.plot(t, np.sin(2 * np.pi * t), color=BLUE, lw=2.3); a.axhline(0, color=GREY, lw=.8); a.annotate("", (.25, 1.18), (1.25, 1.18), arrowprops=dict(arrowstyle="<|-|>", color=RED)); lbl(a, .75, 1.26, "T = 1/f", RED, ha="center"); a.set_ylim(-1.2, 1.6); bare(a, "time", "voltage"); head(a, "Oscilloscope")
    a = A[1]; a.plot([1, 1], [0, 1], color=BLUE, lw=4); a.set(xlim=(0, 3), ylim=(0, 1.35)); bare(a, "frequency", "voltage"); a.set_xticks([1]); a.set_xticklabels(["f"]); lbl(a, 1, 1.06, "one line at f", BLUE, ha="center"); head(a, "Spectrum analyzer"); save(f, "", "m1_4")
@fig
def m1_5():
    c = Ckt(U=.42)
    for i, (n, t) in enumerate((("Simplex (SX)", "one way only"), ("Half duplex (HDX)", "both ways, one at a time"), ("Full duplex (FDX)", "both ways at the same time"), ("Full/full duplex (F/FDX)", "A sends to B while hearing C"))):
        y = -i * 1.7; c.txt((-.9, y), n, ha="right", bold=True, fs=11); c.txt((9.2 if i == 3 else 5.4, y), t, ha="left", c="#555", fs=11)
        if i == 3: c.circ((8, y), .5, fc=LBLUE, ec=BLUE); c.txt((8, y), "B"); c.circ((4, y), .5, fc=LBLUE, ec=BLUE); c.txt((4, y), "A"); c.circ((0, y), .5, fc=LRED, ec=RED); c.txt((0, y), "C"); c.arrow((.5, y), (3.5, y), c=RED); c.arrow((4.5, y), (7.5, y)); continue
        for X, b in ((0, "A"), (4, "B")): c.circ((X, y), .5, fc=LBLUE, ec=BLUE); c.txt((X, y), b)
        if i == 0: c.arrow((.5, y), (3.5, y))
        else: c.arrow((.47, y + .17), (3.53, y + .17)); c.arrow((3.53, y - .17), (.47, y - .17), c=ORANGE if i == 1 else BLUE)
    c.save("", "m1_5")
@fig
def m2_1(): c = Ckt(U=.4); row(c, 0, 0, ["A_1", "A_2", "A_3"], w=2.2, gap=1, first="V_in", last="V_out"); c.save("", "m2_1")
@fig
def m3_1():
    f, a = graph(5.6, 2.1); t = np.linspace(0, 2.2, 900); s = np.sin(2 * np.pi * t); a.plot(t, s + np.random.default_rng(2).normal(0, .13, t.size), color="#a9b4c2", lw=.9, label="signal + noise"); a.plot(t, s, color=BLUE, lw=2.3, label="signal"); bare(a, "time"); a.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, 1.25), fontsize=10); save(f, "", "m3_1")
@fig
def m3_2():
    c = Ckt(U=.37); c.box(6.2, 4, 3, 1, "noise", bold=True)
    for x, n, col, ch in ((1.2, "uncorrelated\n(always present)", BLUE, ("external", "internal")), (9.4, "correlated\n(only with a signal)", RED, ("harmonic", "intermodulation"))):
        fc = LBLUE if col == BLUE else LRED; m = x + 2.4; c.w([(7.7, 4), (7.7, 3.55), (m, 3.55), (m, 3.1)]); c.box(x, 1.7, 4.8, 1.4, n, fc=fc, ec=col, fs=10.5)
        for k, t in enumerate(ch): X = m + (-1.9 if k == 0 else 1.9); c.w([(m, 1.7), (m, 1.25), (X, 1.25), (X, .9)]); c.box(X - 1.75, 0, 3.5, .9, t, fc="white", ec=col, fs=10.5)
    c.save("", "m3_2")
@fig
def m3_3():
    c = Ckt(U=.42); c.src((0, 0), (0, 3.2), "V_N"); c.res((0, 3.2), (4.6, 3.2), "R_I", "t"); c.res((4.6, 3.2), (4.6, 0), "R_L = R_I"); c.w([(4.6, 0), (0, 0)]); c.txt((4.1, 1.6), "V_R", ha="right"); c.txt((4.15, 2.5), "+"); c.txt((4.15, .7), "−"); c.txt((2.3, -.6), "matched load: V_R = V_N / 2", c="#555"); c.save("", "m3_3")
@fig
def m3_4(): c = Ckt(U=.4); row(c, 0, 0, ["R_1", "A_1", "R_2", "A_2", "R_3"], w=2, gap=.9); c.save("", "m3_4")

def am(t, m, fm=1, fc=14): e = 1 + m * np.sin(2 * np.pi * fm * t); return e, e * np.sin(2 * np.pi * fc * t)
@fig
def m5_1():
    f, a = graph(6.4, 2.9); t = np.linspace(0, 2, 3000); e, y = am(t, .5); a.plot(t, y, color=BLUE, lw=1.1); a.plot(t, e, color=RED, ls="--", lw=1.6); a.plot(t, -e, color=RED, ls="--", lw=1.6)
    for v, n in ((1.5, "V_max"), (1, "E_c"), (.5, "V_min")): a.axhline(v, color="#999", ls=":", lw=1); lbl(a, 2.03, v, n, va="center", fs=11)
    a.set(xlim=(0, 2), ylim=(-1.7, 1.75)); bare(a, "time"); lbl(a, .05, 1.6, "envelope", RED); a.spines["bottom"].set_position(("data", -1.7)); save(f, "", "m5_1")
@fig
def m5_2():
    f, a = graph(5.8, 2.8)
    for x, h, c in ((0, 1, BLUE), (-1, .4, RED), (1, .4, RED)): a.plot([x, x], [0, h], color=c, lw=4)
    lbl(a, .06, .97, "carrier, E_c", BLUE); lbl(a, -1, .44, "mE_c / 2", RED, ha="center"); lbl(a, 1, .44, "mE_c / 2", RED, ha="center"); lbl(a, -.5, .08, "LSB", "#555", ha="center"); lbl(a, .5, .08, "USB", "#555", ha="center"); a.annotate("", (-1, -.27), (1, -.27), arrowprops=dict(arrowstyle="<|-|>", color=INK), annotation_clip=False); a.text(0, -.36, T("B = 2f_m"), ha="center", va="center", fontsize=11)
    a.set(xlim=(-1.8, 1.8), ylim=(0, 1.15)); bare(a, None, "voltage"); a.set_xticks([-1, 0, 1]); a.set_xticklabels([T("f_c − f_m"), T("f_c"), T("f_c + f_m")]); save(f, "", "m5_2")
@fig
def m5_3():
    f, A = graph(7.4, 2, 3); t = np.linspace(0, 2, 2500)
    for a, m, n in zip(A, (.5, 1, 1.6), ("m < 1: undermodulated", "m = 1: 100%", "m > 1: overmodulated")): e, y = am(t, m); e = np.maximum(e, 0); y = e * np.sin(2 * np.pi * 14 * t); c = RED if m > 1 else BLUE; a.plot(t, y, color=c, lw=.9); a.plot(t, e, color=INK, ls="--", lw=1.3); a.plot(t, -e, color=INK, ls="--", lw=1.3); head(a, n); a.axis("off"); a.set_ylim(-2.7, 2.7)
    save(f, "", "m5_3")
@fig
def m7_1():
    f, A = graph(7.4, 3.7, 3, 2); f.subplots_adjust(hspace=.85, wspace=.15)
    for a, (n, note, lo, car, up) in zip(A.flat, (("DSBFC", "both sidebands, full carrier", 1, 1, 1), ("SSBFC", "one sideband, full carrier", 0, 1, 1), ("SSBSC", "one sideband, no carrier", 0, 0, 1), ("SSBRC", "one sideband, reduced carrier", 0, .15, 1), ("ISB", "two different sidebands", 2, .15, 1), ("VSB", "plus a trace of the other", 3, 1, 1))):
        U = [(.1, 0), (.1, .5), (1, .3), (1, 0)]
        if up: a.fill(*zip(*U), fc=LRED, ec=RED, lw=1.8)
        if lo in (1, 2): a.fill(*zip(*[(-x, y) for x, y in U]), fc=LRED if lo == 1 else LYEL, ec=RED if lo == 1 else ORANGE, lw=1.8)
        if lo == 3: a.fill([-.1, -.1, -.35], [0, .5, 0], fc=LRED, ec=RED, lw=1.8)
        if car: a.plot([0, 0], [0, car], color=BLUE, lw=4)
        a.set(xlim=(-1.2, 1.2), ylim=(0, 1.1)); bare(a); a.spines["left"].set_visible(False); a.set_xticks([0]); a.set_xticklabels([T("f_c")]); head(a, n); a.set_xlabel(note, fontsize=9.5, color="#555")
    save(f, "", "m7_1")
@fig
def m7_2(sq=False):
    c = Ckt(U=.42)
    for x, d in ((0, 1), (9.4, -1)):   # transformers
        a, b = x + d * .1, x + d * 1.3; c.ind((a, .3), (a, 3.7), n=5); c.ind((b, 3.7), (b, 2.0), n=3); c.ind((b, 2.0), (b, .3), n=3)
        for k in (.6, .78): c.line([(x + d * k, .5), (x + d * k, 3.5)])
        c.w([(a, 3.7), (a, 4), (a - d * 1.2, 4)]); c.w([(a, .3), (a, 0), (a - d * 1.2, 0)]); c.term((a - d * 1.2, 4)); c.term((a - d * 1.2, 0)); c.dot((b, 2))
    c.txt((-1.1, 2), "v_m\nin"); c.txt((10.5, 2), "DSBSC\nout"); L, R = 1.3, 8.1
    c.w([(L, 3.7), (L, 4)]); c.w([(L, .3), (L, 0)]); c.w([(R, 3.7), (R, 4)]); c.w([(R, .3), (R, 0)]); c.diode((L, 4), (R, 4), "D_1", "t"); c.diode((L, 0), (R, 0), "D_2", "b"); P0, P1, P2, P3 = (3, 4), (3, 0), (6.4, 4), (6.4, 0)
    f1 = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    c.diode(P2, f1(P2, P1, .5)); c.w([f1(P2, P1, .5), P1]); c.diode(P3, f1(P3, P0, .5)); c.w([f1(P3, P0, .5), P0]); c.txt((6.55, 3.05), "D_3"); c.txt((6.55, .95), "D_4"); c.dot(P0, P1, P2, P3)
    c.w([(L, 2), (2.1, 2), (2.1, .2)]); c.w([(2.1, -.2), (2.1, -2), (4.15, -2)]); c.w([(R, 2), (7.3, 2), (7.3, .2)]); c.w([(7.3, -.2), (7.3, -2), (5.25, -2)]); th = np.linspace(-np.pi / 2, np.pi / 2, 16)
    for x in (2.1, 7.3): c.w([(x + .2 * np.cos(q), .2 * np.sin(q)) for q in th])
    c.circ((4.7, -2), .55); x = np.linspace(-.32, .32, 30); c.w([(4.7 + q, -2 + (.18 * (1 if q < 0 else -1) if sq else .18 * math.sin(q / .32 * math.pi))) for q in x], z=4); c.txt((4.7, -2.95), "carrier v_c, between the center taps"); c.save("", "m7_2")
@fig
def m7_3():
    c = Ckt(); X = row(c, 0, 0, ["balanced\nmodulator 1", "sideband\nfilter", "balanced\nmodulator 2", "linear\npower amp"], w=3, first="audio", last="SSB")
    for i, t in ((0, "low-frequency\noscillator"), (2, "RF\noscillator")): c.box(X[i] - 1.6, -2.8, 3.2, 1.3, t, fc=LGREY, ec="#667", fs=10.5); c.arrow((X[i], -1.5), (X[i], -.65), c=INK, lw=1.4)
    c.save("", "m7_3")
@fig
def m7_4():
    c = Ckt(); c.txt((-.3, 0), "audio", ha="right"); c.w([(-.1, 0), (.8, 0)]); c.dot((.8, 0)); c.w([(.8, 1.6), (.8, -1.6)]); c.arrow((.8, 1.6), (4.6, 1.6), c=INK, lw=1.4); c.box(4.6, .95, 3.6, 1.3, "balanced\nmodulator A", fs=10.5); c.arrow((.8, -1.6), (1.8, -1.6), c=INK, lw=1.4); c.box(1.8, -2.2, 1.7, 1.2, "90°", fc=LGREY, ec="#667"); c.arrow((3.5, -1.6), (4.6, -1.6), c=INK, lw=1.4); c.box(4.6, -2.25, 3.6, 1.3, "balanced\nmodulator B", fs=10.5)
    c.arrow((6.4, 3.1), (6.4, 2.25), c=ORANGE, lw=1.4); c.txt((6.4, 3.4), "carrier", c=ORANGE); c.arrow((6.4, -3.1), (6.4, -2.25), c=ORANGE, lw=1.4); c.txt((6.4, -3.45), "carrier shifted 90°", c=ORANGE); mix(c, (9.8, 0), "Σ"); c.w([(8.2, 1.6), (9.8, 1.6)]); c.arrow((9.8, 1.6), (9.8, .55), c=INK, lw=1.4); c.w([(8.2, -1.6), (9.8, -1.6)]); c.arrow((9.8, -1.6), (9.8, -.55), c=INK, lw=1.4); c.arrow((10.35, 0), (11.4, 0), c=INK, lw=1.4); c.txt((11.55, 0), "SSB", ha="left"); c.save("", "m7_4")
@fig
def m7_5():
    c = Ckt(U=.35); X = row(c, 0, 0, ["modulating\nsource", "preamp", "driver", "AM\nmodulator", "linear\npower amp", "coupling\nnetwork"], w=2.8, gap=.75, red=(3,)); w = 2.8; x = X[3]; c.box(x - 1.4, -2.7, w, 1.2, "buffer", fc=LGREY, ec="#667", fs=10.5); c.box(X[2] - 1.4, -2.7, w, 1.2, "RF\noscillator", fc=LGREY, ec="#667", fs=10.5); c.arrow((X[2] + 1.4, -2.1), (x - 1.4, -2.1), c=INK, lw=1.4); c.arrow((x, -1.5), (x, -.65), c=INK, lw=1.4); c.save("", "m7_5")
@fig
def m7_6():
    c = Ckt(U=.38); X = row(c, 0, 2.3, ["modulating\nsource", "preamp", "driver", "modulating\namplifier"], w=3); Y = row(c, 0, 0, ["RF\noscillator", "buffer", "class C\ndriver", "modulator and\nfinal power amp", "coupling\nnetwork"], w=[3, 3, 3, 3.6, 3], red=(3,)); c.arrow((X[3], 1.65), (X[3], .65), c=INK, lw=1.4); c.save("", "m7_6")
@fig
def m8_1():
    c = Ckt(U=.42)
    for i, (n, a, b) in enumerate((("50%", .5, 1.5), ("100%", 0, 1.5), ("over 100%", 0, 1.5))):
        c.at(i * 5.2, 0); col, fc = (RED, LRED) if i == 2 else (BLUE, LBLUE); c.poly([(.9 if i == 2 else 0, -a), (3.2, -b), (3.2, b), (.9 if i == 2 else 0, a)], fc=fc, ec=col, lw=2)
        if i == 2: c.line([(0, 0), (.9, 0)], c=col, lw=2.4)
        c.txt((1.6, -2.1), n, bold=True)
    c.save("", "m8_1")
@fig
def m9_1():
    f, A = graph(6.6, 3.6, 1, 3); t = np.linspace(0, 2, 4000); v = np.sin(2 * np.pi * t)
    for a, y, c, n in zip(A, (v, np.sin(2 * np.pi * 14 * t + 6.5 * (1 - np.cos(2 * np.pi * t))), np.sin(2 * np.pi * 14 * t + 6.5 * v)), (INK, BLUE, RED), ("v_m", "FM", "PM")): a.plot(t, y, color=c, lw=1.4 if n != "v_m" else 2.2); a.axis("off"); a.set_xlim(0, 2); a.text(-.03, 0, T(n), ha="right", va="center", fontsize=11, color=c); [a.axvline(x, color=o, ls=":", lw=1.2) for x, o in ((.25, BLUE), (1.25, BLUE), (1, RED))]
    A[0].text(.25, 1.18, "positive peak", color=BLUE, fontsize=10, ha="center", va="bottom"); A[0].text(1, 1.18, "rising fastest", color=RED, fontsize=10, ha="center", va="bottom"); save(f, "", "m9_1")
@fig
def m9_2(): c = Ckt(U=.42); row(c, 0, 2, ["integrator", "phase\nmodulator"], w=3.4, gap=1, first="v_m", last="FM"); row(c, 0, 0, ["differentiator", "frequency\nmodulator"], w=3.4, gap=1, first="v_m", last="PM"); c.save("", "m9_2")
def J(n, x): th = np.linspace(0, np.pi, 2001); g = np.cos(n * th - np.outer(np.atleast_1d(x), np.sin(th))); return ((g[:, 1:] + g[:, :-1]) / 2).mean(axis=1)
@fig
def m9_3():
    f, a = graph(6, 3); x = np.linspace(0, 10, 500); a.plot(x, J(0, x), color=BLUE, lw=2.3); a.plot(x, J(1, x), color=RED, lw=2.3); a.axhline(0, color="#777", lw=.9); lbl(a, .75, .99, "J_0 (carrier)", BLUE, 11, va="center"); lbl(a, 2.35, .56, "J_1 (first sidebands)", RED, 11)
    for z in (2.40, 5.52, 8.65): a.plot(z, 0, "o", color=BLUE, ms=6); a.annotate(f"{z:.2f}", (z, 0), xytext=((-28 if z == 5.52 else 5), 5), textcoords="offset points", fontsize=10, color=BLUE)
    a.set(xlim=(0, 10), ylim=(-.5, 1.05), xticks=range(0, 11, 2), yticks=[-.4, 0, .5, 1]); a.set_xlabel("modulation index m"); a.set_ylabel("amplitude"); save(f, "", "m9_3")
@fig
def m9_4():
    f, a = graph(6, 2.8); A_ = (.77, .44, .11, .02)
    for n in range(-3, 4): h = A_[abs(n)]; a.plot([n, n], [0, h], color=BLUE if n == 0 else RED, lw=4); lbl(a, n, h + .03, f"J_{abs(n)} = {h}", BLUE if n == 0 else RED, 9.5, ha="center")
    a.set(xlim=(-3.6, 3.6), ylim=(0, .95)); bare(a, None, "amplitude"); a.set_xticks(range(-3, 4)); a.set_xticklabels([T(s) for s in ("−3f_m", "−2f_m", "−f_m", "f_c", "+f_m", "+2f_m", "+3f_m")]); save(f, "", "m9_4")
@fig
def m9_5():
    f, a = graph(4.8, 2.8); a.plot([0, 1], [0, 1], color=BLUE, lw=2.4); a.plot([0, 1], [.48, .48], color=RED, lw=2.4); lbl(a, .7, .79, "FM", BLUE, 12, ha="right"); lbl(a, .16, .52, "PM", RED, 12); a.set(xlim=(0, 1.03), ylim=(0, 1.05)); bare(a, "demodulated frequency", "noise"); save(f, "", "m9_5")
@fig
def m9_6():
    f, a = graph(5.6, 3); g = np.logspace(-1, 1.2, 200); d = 10 * np.log10(1 + (g / 2.12) ** 2); a.semilogx(g, d, color=BLUE, lw=2.4); a.semilogx(g, -d, color=RED, lw=2.4); a.axhline(0, color="#555", ls="--", lw=1.2); a.axvline(2.12, color="#777", ls=":", lw=1.2); a.minorticks_off(); lbl(a, 1.75, 6, "preemphasis\n(transmitter)", BLUE, ha="right"); lbl(a, 1.75, -10.5, "deemphasis\n(receiver)", RED, ha="right"); lbl(a, .11, 1, "flat overall", "#555")
    a.set(xlim=(.1, 16), ylim=(-18, 18), yticks=[-15, 0, 15]); a.set_xticks([.1, 2.12, 15]); a.set_xticklabels(["0.1", "2.12", "15"]); a.set_xlabel("audio frequency (kHz)"); a.set_ylabel("gain (dB)"); save(f, "", "m9_6")

# ── Module 10 ──
@fig
def m10_1():
    c = Ckt(); X = row(c, 0, 0, ["FM modulator +\nmaster oscillator", "× 3", "× 2", "× 3", "power\namp"], w=[4.2, 2, 2, 2, 2.6], gap=1.3, first="audio", last="antenna"); y = -2.9; m = X[2]
    c.arrow((m, -.65), (m, y + .65), c=INK, lw=1.4); c.box(m - 1.2, y - .65, 2.4, 1.3, "mixer", fs=10.5); c.box(m + 2.3, y - .65, 3, 1.3, "crystal\nreference", fc=LGREY, ec="#667", fs=10.5); c.arrow((m + 2.3, y), (m + 1.2, y), c=INK, lw=1.4)
    c.box(m - 5.2, y - .65, 3.1, 1.3, "discriminator", fs=10.5); c.arrow((m - 1.2, y), (m - 2.1, y), c=INK, lw=1.4); c.box(X[0] - 1, y - .65, 2, 1.3, "LPF", fs=10.5); c.arrow((m - 5.2, y), (X[0] + 1, y), c=INK, lw=1.4); c.arrow((X[0], y + .65), (X[0], -.65), c=RED, lw=1.6); c.txt((X[0] + .25, y / 2), "AFC correction", c=RED, ha="left", fs=10.5); c.save("", "m10_1")
@fig
def m10_2():
    c = Ckt(U=.35); X = row(c, 0, 0, ["crystal\noscillator", "combining\nnetwork", "× N_1", "mixer", "× N_2", "power\namp"], w=[2.8, 2.9, 2, 2.4, 2, 2.4], gap=1, last="antenna")
    for i, t, w in ((1, "balanced\nmodulator + 90°", 4), (3, "crystal\noscillator 2", 3.2)): c.box(X[i] - w / 2, -2.9, w, 1.3, t, fc=LGREY, ec="#667", fs=10.5); c.arrow((X[i], -1.6), (X[i], -.65), c=INK, lw=1.4)
    c.save("", "m10_2")
@fig
def m10_3():
    f, a = graph(5, 3.1); x = np.linspace(.4, 1.6, 700)
    for Q, c, n, p in ((10, BLUE, "high Q", (1.115, .53)), (2.5, RED, "low Q", (1.3, .74))): a.plot(x, 1 / np.sqrt(1 + (Q * (x - 1 / x)) ** 2), color=c, lw=2.3); lbl(a, *p, n, c, 11)
    a.axhline(.707, color="#777", ls="--", lw=1); a.axvline(1, color="#777", ls=":", lw=1); a.set(xlim=(.4, 1.6), ylim=(0, 1.08), xticks=[1], yticks=[0, .707, 1]); a.set_xticklabels([T("f_r")]); a.set_yticklabels(["0", "0.707", "1"]); a.set_xlabel("frequency"); a.set_ylabel("gain"); save(f, "", "m10_3")
def ant(c, x, y): c.w([(x, y), (x, y + 1.7)]); c.w([(x - .45, y + 1.7), (x, y + 1.1), (x + .45, y + 1.7)])
def rx(c, names, red=(), lo=None, w=2.6, gap=.7):
    X = row(c, 0, 0, names, w=w, gap=gap, red=red, last="speaker"); c.arrow((-1, 0), (0, 0), c=INK, lw=1.4); ant(c, -1, 0)
    if lo is not None: c.box(X[lo] - 1.45, -2.8, 2.9, 1.3, "local\noscillator", fc=LGREY, ec="#667", fs=10.5); c.arrow((X[lo], -1.5), (X[lo], -.65), c=INK, lw=1.4)
    return X
@fig
def m10_4(): c = Ckt(U=.38); rx(c, ["RF\namplifiers", "detector", "audio\namplifier"], w=3); c.save("", "m10_4")
@fig
def m10_5(): c = Ckt(U=.36); rx(c, ["RF\namplifier", "mixer", "IF\namplifier", "detector", "audio\namplifier"], lo=1); c.save("", "m10_5")
@fig
def m10_6():
    c = Ckt(U=.34); X = rx(c, ["RF\namplifier", "mixer", "IF\namplifier", "limiter", "detector", "audio\namplifier"], red=(3,), lo=1); a, b = X[1] - 1.65, X[1] + 1.65; c.line([(a, .95), (b, .95), (b, -3.05), (a, -3.05), (a, .95)], ls="--", c=GREEN, lw=1.3); c.txt((X[1], 1.3), "frequency converter", c=GREEN, fs=10.5); c.save("", "m10_6")
@fig
def m10_7():
    c = Ckt(U=.35); X = row(c, 0, 0, ["RF\namplifier", "mixer 1", "IF 1\n10.7 MHz", "mixer 2", "IF 2\n455 kHz", "limiter"], w=2.6, red=(5,)); c.arrow((-1, 0), (0, 0), c=INK, lw=1.4); ant(c, -1, 0); c.arrow((X[5], -.65), (X[5], -1.75), c=INK, lw=1.4); row(c, X[5] + 1.65, -2.4, ["discriminator", "deemphasis", "audio\namplifier"], w=[3.3, 3, 2.6], back=True, last="speaker"); c.save("", "m10_7")
@fig
def m10_8():
    c = Ckt(U=.42); mix(c, (4.4, 0)); c.arrow((1, 0), (3.85, 0), c=INK, lw=1.5, t="f_s  or  f_i", off=.12); c.arrow((4.95, 0), (7.6, 0), c=INK, lw=1.5, t="f_IF", off=.12); c.arrow((4.4, -2), (4.4, -.55), c=INK, lw=1.5); c.txt((4.4, -2.35), "f_o (local oscillator)"); c.txt((4.4, 1.35), "image: f_i = f_s ± 2f_IF", c=RED); c.txt((.85, 0), "antenna", ha="right"); c.txt((7.75, 0), "to IF amp", ha="left"); c.save("", "m10_8")
@fig
def m10_9():
    f, a = graph(5.8, 2.5)
    for x, n, c in ((0, "wanted\nf_s", BLUE), (1, "oscillator\nf_o", INK), (2, "image\nf_i", RED)): a.plot([x, x], [0, .75], color=c, lw=4); lbl(a, x, .8, n, c, 10.5, ha="center", va="bottom")
    for x in (0, 1): a.annotate("", (x + .03, .35), (x + .97, .35), arrowprops=dict(arrowstyle="<|-|>", color="#555")); lbl(a, x + .5, .4, "f_IF", "#333", 11, ha="center")
    a.set(xlim=(-.4, 2.4), ylim=(0, 1.15)); bare(a, "frequency"); a.spines["left"].set_visible(False); save(f, "", "m10_9")
@fig
def m10_10():
    c = Ckt(U=.42); c.src((0, 0), (0, 3.2), "IF in"); c.diode((0, 3.2), (3.4, 3.2), "D", "t"); c.cap((3.4, 3.2), (3.4, 0), "C", "l"); c.res((5.2, 3.2), (5.2, 0), "R"); c.w([(3.4, 3.2), (7, 3.2)]); c.w([(0, 0), (7, 0)]); c.dot((3.4, 3.2), (3.4, 0), (5.2, 3.2), (5.2, 0)); c.term((7, 3.2)); c.term((7, 0)); c.txt((7.1, 1.6), "audio\nout", ha="left"); c.save("", "m10_10")
@fig
def m10_11():
    f, a = graph(6, 2.6); t = np.linspace(0, 2, 6000); e, y = am(t, .55, 1, 15); o = np.zeros_like(t); k = np.exp(-(t[1] - t[0]) / .16)
    for i in range(1, len(t)): o[i] = max(y[i], o[i - 1] * k)
    a.plot(t, y, color="#a9b4c2", lw=1, label="AM input"); a.plot(t, o, color=RED, lw=2, label="detector output"); a.axhline(0, color="#777", lw=.8); bare(a, "time"); a.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, 1.2), fontsize=10); a.set_xlim(0, 2); save(f, "", "m10_11")
@fig
def m10_12():
    f, a = graph(5.4, 3.1); x = np.linspace(-2.4, 2.4, 500); R = lambda d: 1 / np.sqrt(1 + (1.5 * d) ** 2); y = R(x - 1.33) - R(x + 1.33); y /= y.max(); a.axvspan(-.8, .8, color=LYEL); a.plot(x, y, color=BLUE, lw=2.4); a.axhline(0, color="#777", lw=.9); a.axvline(0, color="#777", lw=.9); lbl(a, 0, -1.1, "linear range", "#7a5a10", ha="center"); a.set(xlim=(-2.4, 2.4), ylim=(-1.2, 1.2)); bare(a, "frequency", "output voltage"); a.set_xticks([-1.33, 0, 1.33]); a.set_xticklabels([T("f_b"), T("f_c"), T("f_a")]); save(f, "", "m10_12")
@fig
def m10_13():
    f, a = graph(5.2, 3.3); a.plot([0, 30], [0, 30], color=GREY, lw=2); a.plot([5, 10, 13, 25], [5, 13, 30, 42], color=BLUE, lw=2.4); a.axvline(13, color=RED, ls=":", lw=1.5); lbl(a, 13.4, 2, "threshold: 13 dB", RED); a.annotate("", (20, 20.3), (20, 36.7), arrowprops=dict(arrowstyle="<|-|>", color=RED)); lbl(a, 20.5, 27.5, "17 dB", RED, 11); lbl(a, 17.5, 37, "FM", BLUE, 12, ha="right"); lbl(a, 26.5, 23.5, "AM", "#666", 12); a.set(xlim=(0, 30), ylim=(0, 45), xticks=[0, 10, 20, 30], yticks=[0, 15, 30, 45]); a.set_xlabel("S/N in (dB)"); a.set_ylabel("S/N out (dB)"); save(f, "", "m10_13")
@fig
def m10_14():
    f, a = graph(6.8, 2.6)
    for P_, fc, ec in (([(0, 0), (0, .8), (15, .62), (15, 0)], LBLUE, BLUE), ([(23, 0), (23, .55), (38, .72), (53, .55), (53, 0)], LRED, RED), ([(60, 0), (60, .35), (74, .35), (74, 0)], LGREY, "#667")): a.fill(*zip(*P_), fc=fc, ec=ec, lw=1.8)
    a.plot([19, 19], [0, .5], color=GREEN, lw=3.5); lbl(a, 7.5, .32, "L + R", BLUE, 11.5, ha="center"); lbl(a, 38, .3, "L − R (DSBSC)", RED, 11.5, ha="center"); lbl(a, 67, .15, "SCA", "#444", 11.5, ha="center"); lbl(a, 19, .54, "pilot", GREEN, 11, ha="center"); a.set(xlim=(0, 78), ylim=(0, .95)); bare(a, "frequency (kHz)"); a.set_xticks([0, 15, 19, 23, 38, 53, 67]); a.tick_params(axis="x", labelsize=9.5); save(f, "", "m10_14")
@fig
def m10_15():
    f, a = graph(4.8, 3.1); a.plot([0, 1], [1, 0], color=BLUE, lw=2.4); a.plot([0, .5, .5], [.5, .5, 0], ls="--", color="#777", lw=1.1); a.plot(.5, .5, "o", color=RED, ms=8); lbl(a, .53, .52, "Q (midpoint)", RED, 11); lbl(a, .06, .99, "saturation", "#555", va="center"); lbl(a, .93, .11, "cutoff", "#555", ha="left"); a.set(xlim=(0, 1.15), ylim=(0, 1.1), xticks=[.5, 1], yticks=[.5, 1]); a.set_xticklabels([T("V_CC / 2"), T("V_CC")]); a.set_yticklabels([T("I_CQ"), T("I_{C(sat)}")]); a.set_xlabel(T("V_CE (V)")); a.set_ylabel(T("I_C (mA)")); save(f, "", "m10_15")
@fig
def m10_16():
    c = Ckt(U=.4); c.rail(-1.8, .55, 5, "V_CC = 12 V"); c.res((-1.8, 5), (-1.8, 0), "R_B = 470 kΩ", "l"); c.w([(-1.8, 0), (-.8, 0)]); c.res((.55, 5), (.55, 1.8), "R_C = 2.2 kΩ"); c.w([(.55, 1.8), (.55, 1)]); c.bjt((0, 0)); c.gnd((.55, -1)); c.txt((1.2, 0), "β = 100", ha="left"); c.save("", "m10_16")

if __name__ == "__main__":
    for n, f in FIGS.items():
        if len(sys.argv) < 2 or n in sys.argv[1:]: f(); (OUT / f"{n}.png").unlink(missing_ok=True)
    print(len(FIGS), "drawn; PNGs left:", [p.name for p in OUT.glob("*.png")])

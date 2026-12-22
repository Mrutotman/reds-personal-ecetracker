"""Electronics 1 study-guide figures. Run: python3 tools/courses/edct_figs.py  (writes content/edct/fig and reviewers/edct/fig)."""
import shutil, sys
from ckt import *

S = "edct"; FIGS = {}
def fig(f): FIGS[f.__name__] = f; return f
def graph(w=4.6, h=3.1, n=1):
    f, a = plt.subplots(1, n, figsize=(w, h)); f.subplots_adjust(wspace=.32); return f, a
def lbl(a, x, y, s, c=INK, fs=10, **k): a.text(x, y, T(s), color=c, fontsize=fs, **k)
def grid(a): a.grid(color="#e6e8eb", lw=.8); a.set_axisbelow(True)

# ── Module 1 ──
@fig
def bands():
    c = Ckt()
    for i, (n, g, t) in enumerate((("Insulator", 2.6, "E_g > 5 eV"), ("Semiconductor", 1.4, "E_g = 1.1 eV\n(Si)"), ("Conductor", -.5, "bands\noverlap"))):
        c.at(i * 6.2, 0); c.arrow((-.4, -.3), (-.4, 6.3), c="#444", lw=1.1, head=8); c.txt((-.4, 6.6), "energy", c="#555", fs=10)
        c.box(0, 0, 3.6, 1.6, "valence band", fc=LGREY, ec="#667", r=0, fs=10.5); b = 1.6 + g
        c.box(0, b, 3.6, 1.6, "conduction band" if g > 0 else None, r=0, fs=10.5)
        if g > 0: c.arrow((1.1, 1.65), (1.1, b - .05), c=INK, both=True, lw=1.2, head=8); c.txt((1.35, 1.6 + g / 2), t, fs=10, ha="left")
        else: c.txt((1.8, 2.3), "conduction band", fs=10.5); c.ax.add_patch(P.Rectangle((i * 6.2, b), 3.6, .5, fc="#f3d9a8", ec="none", zorder=4)); c.txt((3.8, 1.35), t, fs=10, ha="left")
        if i == 1:
            for x in (.6, 3.0): c.circ((x, b + .3), .11, fc=BLUE, ec=BLUE, z=5); c.circ((x, 1.3), .11, ec=RED, z=5)
        c.txt((1.8, -.7), n, bold=True)
    c.save(S, "bands")

@fig
def lattice():
    c = Ckt()
    for i, (n, sub, m, col) in enumerate((("Intrinsic Si", "", "Si", LGREY), ("n-type", "donor: 5 valence electrons", "P", LBLUE), ("p-type", "acceptor: 3 valence electrons", "B", LRED))):
        c.at(i * 6.4, 0)
        for x in range(3):
            for y in range(3):
                X, Y = x * 1.8, y * 1.8
                for dx, dy in ((1, 0), (0, 1)):
                    if (dx and x < 2) or (dy and y < 2):
                        c.line([(X, Y), (X + 1.8 * dx, Y + 1.8 * dy)], c="#b9c0c8", lw=1.1, z=1)
                        for k in (.75, 1.05):
                            hole = i == 2 and dx and (x, y) == (1, 1) and k > 1
                            c.circ((X + k * dx, Y + k * dy), .12, fc="white" if hole else BLUE, ec=RED if hole else BLUE, z=5)
                mid = (x, y) == (1, 1); c.circ((X, Y), .5, fc=col if mid else "white"); c.txt((X, Y), m if mid else "Si", fs=10.5)
        if i == 1: c.circ((2.75, 2.65), .13, fc=ORANGE, ec=ORANGE, z=5); c.txt((2.7, 4.5), "free electron", c=ORANGE, fs=10); c.line([(2.75, 2.85), (2.7, 4.2)], c=ORANGE, lw=.9)
        if i == 2: c.txt((2.7, 4.5), "hole", c=RED, fs=10); c.line([(2.85, 1.98), (2.7, 4.2)], c=RED, lw=.9)
        c.title(1.8, -.8, n, sub or "no added atoms")
    c.save(S, "lattice")

@fig
def pn():
    c = Ckt(U=.42); rng = np.random.default_rng(4)
    c.box(0, 0, 5, 2.8, fc=LRED, ec="none", r=0); c.box(5, 0, 2.4, 2.8, fc=LYEL, ec="none", r=0); c.box(7.4, 0, 5, 2.8, fc=LBLUE, ec="none", r=0); c.w([(0, 0), (12.4, 0), (12.4, 2.8), (0, 2.8), (0, 0)], z=4)
    for x in (5, 7.4): c.line([(x, 0), (x, 2.8)], ls="--", c="#666", lw=1.1, z=4)
    for i in range(5):
        for j in range(3):
            d = rng.uniform(-.14, .14, 2); c.circ((.6 + i * .95 + d[0], .5 + j * .9 + d[1]), .15, ec=RED, z=4); c.circ((7.95 + i * .95 + d[1], .5 + j * .9 + d[0]), .15, fc=BLUE, ec=BLUE, z=4)
    for j in range(3): c.txt((5.65, .5 + j * .9), "⊖", fs=12, c=RED); c.txt((6.75, .5 + j * .9), "⊕", fs=12, c=BLUE)
    c.w([(-1, 1.4), (0, 1.4)]); c.w([(12.4, 1.4), (13.4, 1.4)]); c.term((-1, 1.4), "A"); c.term((13.4, 1.4), "K", "r")
    c.txt((2.5, 3.25), "p-type: holes are the majority"); c.txt((9.9, 3.25), "n-type: electrons are the majority"); c.txt((6.2, -.45), "depletion region: fixed ions only, no free carriers", c="#555", fs=10.5)
    c.diode((4.7, -1.5), (7.7, -1.5)); c.txt((4.5, -1.5), "anode", ha="right"); c.txt((7.9, -1.5), "cathode", ha="left"); c.save(S, "pn")

# ── Module 2 ──
def knee(v, vk, i0=20, n=.045): return i0 * np.exp((v - vk) / n)
@fig
def ivfwd():
    f, a = graph(); grid(a); v = np.linspace(0, 1.45, 900)
    for vk, c, n in ((.3, ORANGE, "Ge"), (.7, BLUE, "Si"), (1.2, GREEN, "GaAs")):
        i = knee(v, vk + .09); m = i <= 20.2; a.plot(v[m], i[m], color=c, lw=2.2); a.axvline(vk, ymax=.12, color="#666", ls="--", lw=1); lbl(a, vk + .115, 18.6, n, c, 11, ha="left")
    a.set(xlim=(0, 1.5), ylim=(0, 21), xticks=[.3, .7, 1.2], yticks=[0, 5, 10, 15, 20]); a.set_xlabel(T("V_D (V)")); a.set_ylabel(T("I_D (mA)")); save(f, S, "ivfwd")

def cross(a, xl, yl):
    for s in ("left", "bottom"): a.spines[s].set_position("zero")
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.annotate(T(xl), (1, 0), xycoords=("axes fraction", "data"), xytext=(4, 0), textcoords="offset points", va="center", fontsize=11); a.annotate(T(yl), (0, 1), xycoords=("data", "axes fraction"), xytext=(0, 4), textcoords="offset points", ha="center", va="bottom", fontsize=11)

def fullcurve(a, vb=-5):
    v = np.linspace(0, 1.4, 400); i = knee(v, 1.1, 1.6, .16); m = i < 5; a.plot(v[m], i[m], color=BLUE, lw=2.3)
    a.plot([0, -4.6, -4.85, -4.97, -5.05, -5.12], [0, -.22, -.4, -.9, -2.4, -4.8], color=RED, lw=2.3)

@fig
def ivfull():
    f, a = graph(5.6, 3.5); fullcurve(a); a.set(xlim=(-6.2, 4.6), ylim=(-5, 5)); cross(a, "V_D", "I_D")
    lbl(a, 1.75, 4.1, "forward bias", BLUE, 11); lbl(a, 1.75, 2.5, "current rises sharply\nonce V_D passes V_K", "#555"); lbl(a, 1.12, -.75, "V_K", ha="center"); a.plot([1.1, 1.1], [0, 1.5], ls="--", color="#666", lw=1)
    lbl(a, -2.6, .5, "reverse bias", RED, 11, ha="center"); lbl(a, -2.6, -1.1, "I_S: nA to µA", "#555", ha="center"); lbl(a, -4.75, -3.6, "breakdown", RED); lbl(a, -5, .45, "V_BV", ha="center"); save(f, S, "ivfull")

@fig
def models():
    c = Ckt()
    for i, (n, note) in enumerate((("Ideal", "on: short, V_D = 0\noff: open, I_D = 0"), ("Constant voltage", "V_K = 0.7 V (Si), 0.3 V (Ge),\n1.2 V (GaAs)"), ("Piecewise linear", "V_D = V_K + I_D r_av"))):
        c.at(i * 7.2, 0); c.axes(-1.4, 4.2, -.4, 4, xl="V_D", yl="I_D"); k = 0 if i == 0 else 1.5
        c.plot([-1.3, k, k + (1.4 if i == 2 else 0)], [0, 0, 3.4], c=BLUE, lw=2.6)
        if k: c.txt((k, -.45), "V_K")
        if i == 2: c.txt((2.95, 1.5), "slope 1/r_av", c="#555", fs=10, ha="left")
        y = -2.4; c.term((-1.2, y), "A", "t"); c.term((4, y), "K", "t")
        if i == 0: c.diode((-1.08, y), (3.88, y), "ideal", "t")
        else:
            e = 3.88 if i == 1 else 2.3; c.diode((-1.08, y), (.7, y), "ideal", "t"); c.batt((e, y), (.7, y), "V_K", "t", signs=False); m = (.7 + e) / 2; c.txt((m - .42, y - .38), "+"); c.txt((m + .42, y - .38), "−")
            if i == 2: c.res((2.3, y), (3.88, y), "r_av", "t")
        c.title(1.4, -3.4, n, note)
    c.save(S, "models")

@fig
def rd():
    f, a = graph(); grid(a); v = np.linspace(.55, .83, 400); i = 10 * np.exp((v - .77) / .052); a.plot(v[i < 22], i[i < 22], color=BLUE, lw=2.3); s = 10 / .052
    a.plot([.725, .822], [10 + s * (.725 - .77), 10 + s * .052], ls="--", color=RED, lw=1.8); a.plot(.77, 10, "o", color=RED); lbl(a, .761, 10.6, "Q", RED, 12, ha="right")
    x0 = .744; a.plot([x0, .77, .77], [5, 5, 10], color=INK, lw=1.3); lbl(a, .757, 3.3, "ΔV_d", ha="center"); lbl(a, .774, 6.8, "ΔI_d"); lbl(a, .565, 18, "r_d = ΔV_d / ΔI_d at Q", "#333", 11)
    a.set(xlim=(.55, .84), ylim=(0, 22), xticks=[.6, .7, .8], yticks=[0, 5, 10, 15, 20]); a.set_xlabel(T("V_D (V)")); a.set_ylabel(T("I_D (mA)")); save(f, S, "rd")

@fig
def ex_series():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3.4), "E = 10 V"); c.diode((0, 3.4), (5.4, 3.4), "Si", "t"); c.res((5.4, 3.4), (5.4, 0), "R = 1 kΩ"); c.w([(5.4, 0), (0, 0)])
    c.arrow((2.1, 2.8), (3.3, 2.8), t="I_D", side="b", off=.12); c.txt((4.95, 2.6), "+"); c.txt((4.95, .8), "−"); c.txt((4.85, 1.7), "V_R", ha="right"); c.save(S, "ex_series")
@fig
def ex_pwl():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3), "20 V")
    for i in range(5): c.diode((i * 1.5, 3), (i * 1.5 + 1.5, 3), f"D_{i+1}", "t")
    c.w([(7.5, 3), (7.5, 0), (0, 0)]); c.txt((3.75, 1.5), "each diode: V_K = 0.5 V, r_F = 20 Ω", c="#444"); c.save(S, "ex_pwl")
@fig
def ex_par():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3.4), "12 V"); c.res((0, 3.4), (4, 3.4), "R = 1 kΩ", "t"); c.w([(4, 3.4), (6, 3.4)]); c.diode((4, 3.4), (4, 0), "D_1", "l"); c.diode((6, 3.4), (6, 0), "D_2"); c.w([(6, 0), (0, 0)]); c.dot((4, 3.4), (4, 0)); c.save(S, "ex_par")

@fig
def symbols():
    c = Ckt(U=.42)
    for i, (n, k) in enumerate((("Rectifier", ""), ("Zener", "zener"), ("Schottky", "schottky"), ("Tunnel", "tunnel"), ("Varactor", "varactor"), ("LED", "led"), ("Laser diode", "laser"), ("Photodiode", "photo"))):
        c.at(i % 4 * 4, -(i // 4) * 2.9); c.diode((.12, 0), (2.68, 0), kind=k); c.term((0, 0), "A", "b"); c.term((2.8, 0), "K", "b"); c.txt((1.4, -1), n, bold=True, fs=11)
    c.save(S, "symbols")

# ── Module 3 ──
@fig
def filters():
    f, A = plt.subplots(2, 2, figsize=(7.2, 4.6)); f.subplots_adjust(hspace=.55, wspace=.36); w = np.logspace(-2, 2, 500)
    lp = 1 / np.sqrt(1 + w ** 2); hp = w / np.sqrt(1 + w ** 2); q = (w - 1 / w) * .9; bp = 1 / np.sqrt(1 + q ** 2); bs = np.abs(q) / np.sqrt(1 + q ** 2); r = np.sqrt(1 + (1 / 1.8) ** 2); d = 1 / 1.8; lo, hi = r - d, r + d
    for a, y, n, xt in zip(A.flat, (lp, hp, bp, bs), ("Low-pass: passes f < f_c", "High-pass: passes f > f_c", "Band-pass: passes f_L to f_H", "Band-stop (notch): rejects f_L to f_H"), ([1], [1], [lo, hi], [lo, hi])):
        a.semilogx(w, y, color=BLUE, lw=2.2); a.axhline(.707, color="#777", ls="--", lw=1); a.vlines(xt, 0, .707, color=RED, ls=":", lw=1.3); a.plot(xt, [.707] * len(xt), "o", color=RED, ms=4)
        a.set(ylim=(0, 1.15), xlim=(.01, 100), yticks=[0, .707, 1]); a.set_yticklabels(["0", "0.707", "1"]); a.minorticks_off(); a.set_xticks(xt); a.set_xticklabels([T("f_c")] if len(xt) == 1 else [T("f_L"), T("f_H")]); a.set_title(T(n, True), fontsize=10.5, fontweight="bold"); a.set_ylabel(T("V_o / V_i")); a.annotate("f (log)", (1, 0), xycoords="axes fraction", xytext=(0, -9), textcoords="offset points", ha="right", va="top", fontsize=9.5, color="#555")
    save(f, S, "filters")
@fig
def rcfilt():
    c = Ckt()
    for i in range(2):
        c.at(i * 8.4, 0); (c.res if i == 0 else c.cap)((0, 3), (4, 3), "RC"[i], "t"); (c.cap if i == 0 else c.res)((4, 3), (4, 0), "CR"[i], "r"); c.w([(4, 3), (6, 3)]); c.w([(0, 0), (6, 0)]); c.dot((4, 3), (4, 0))
        for p in ((0, 3), (0, 0), (6, 3), (6, 0)): c.term(p)
        c.txt((0, 1.5), "v_i"); c.txt((6, 1.5), "v_o"); c.title(3, -.7, ("RC low-pass", "RC high-pass")[i], ("C shorts high f to ground", "C blocks low f")[i])
    c.save(S, "rcfilt")

def clip_ckt(c, k):
    """Input source on the left, output terminals on the right; k = which circuit."""
    c.src((0, 0), (0, 2.8), "v_i"); c.w([(0, 0), (5.4, 0)])
    if k == 1: c.diode((0, 2.8), (3.4, 2.8), "D", "t")
    elif k == 2: c.diode((3.4, 2.8), (0, 2.8), "D", "t")
    elif k >= 8: c.cap((0, 2.8), (2.8, 2.8), "C", "t"); c.w([(2.8, 2.8), (3.4, 2.8)])
    else: c.res((0, 2.8), (2.4 if k == 7 else 3.4, 2.8), "R", "t")
    if k in (1, 2): c.res((3.4, 2.8), (3.4, 0), "R")
    elif k == 3: c.diode((3.4, 2.8), (3.4, 0))
    elif k == 4: c.diode((3.4, 0), (3.4, 2.8))
    elif k == 5: c.diode((3.4, 2.8), (3.4, 1.3)); c.batt((3.4, 0), (3.4, 1.3), "V_B")
    elif k == 6: c.diode((3.4, 1.3), (3.4, 2.8)); c.batt((3.4, 1.3), (3.4, 0), "V_B")
    elif k == 7: c.diode((2.4, 2.8), (2.4, 1.3)); c.batt((2.4, 0), (2.4, 1.3), "V_B"); c.diode((4, 1.3), (4, 2.8)); c.batt((4, 1.3), (4, 0), "V_B", "r"); c.w([(2.4, 2.8), (4, 2.8)]); c.dot((2.4, 2.8), (2.4, 0))
    else:
        c.diode(*((2.8, 0), (2.8, 2.8))[:: 1 if k == 8 else -1]); c.res((4.3, 2.8), (4.3, 0), "R"); c.dot((2.8, 2.8), (2.8, 0))
    x = 4 if k == 7 else 4.3 if k >= 8 else 3.4; c.w([(min(x, 3.4), 2.8), (5.4, 2.8)]); c.dot((x, 2.8), (x, 0)); c.term((5.4, 2.8)); c.term((5.4, 0)); c.txt((5.75, 1.4), "v_o")

def clip_wave(v, k, B=4, K=.7):
    return {1: np.maximum(v - K, 0), 2: np.minimum(v + K, 0), 3: np.minimum(v, K), 4: np.maximum(v, -K), 5: np.minimum(v, B + K), 6: np.maximum(v, -B - K), 7: np.clip(v, -B - K, B + K), 8: v + 10 - K, 9: v - 10 + K}[k]

@fig
def clipgal():
    c = Ckt(U=.33, fs=10.5, lw=1.4); t = np.linspace(0, 2, 400); v = 10 * np.sin(2 * np.pi * t)
    N = (("Negative series clipper", "keeps the positive half"), ("Positive series clipper", "keeps the negative half"), ("Positive shunt clipper", "v_o stops at +V_K"), ("Negative shunt clipper", "v_o stops at −V_K"), ("Biased positive shunt", "v_o stops at V_B + V_K"), ("Biased negative shunt", "v_o stops at −(V_B + V_K)"),
         ("Combination clipper", "limited to ±(V_B + V_K)"), ("Positive clamper", "shifts up; lowest point −V_K"), ("Negative clamper", "shifts down; highest point +V_K"))
    for k in range(1, 10):
        x, y = (k - 1) % 3 * 8, -((k - 1) // 3) * 10.6; c.at(x, y); clip_ckt(c, k); base = -3 if k < 8 else (-4 if k == 8 else -2.2); s = .125 if k < 8 else .1
        c.at(x, y + base); o = clip_wave(v, k); c.axes(-.1, 5.7, -1.7 if k != 9 else -2.2, 1.7 if k != 8 else 2.3); c.plot(t * 2.7, v * s, c=ORANGE, lw=1.4, ls="--"); c.plot(t * 2.7, o * s, c=BLUE, lw=2.2)
        for val in {5: [4.7], 6: [-4.7], 7: [4.7, -4.7], 8: [19.3], 9: [-19.3]}.get(k, [10] if k in (1, 4) else [-10]): c.txt((-.2, val * s), f"{val:g}".replace("-", "−"), fs=9.5, ha="right", c="#555"); c.line([(-.08, val * s), (.08, val * s)], c="#444", lw=1)
        c.at(x, y); c.title(2.8, -5.1, *N[k - 1])
    c.at(0, 0); c.line([(4.6, 4.3), (5.6, 4.3)], c=ORANGE, ls="--"); c.txt((5.8, 4.3), "input v_i", ha="left"); c.line([(10.2, 4.3), (11.2, 4.3)], c=BLUE, lw=2.2); c.txt((11.4, 4.3), "output v_o", ha="left"); c.save(S, "clipgal")

@fig
def lab_clip():
    c = Ckt(); clip_ckt(c, 1); c.at(8, 1.4); t = np.linspace(0, 2, 500); v = 10 * np.sin(2 * np.pi * t); c.axes(-.2, 8.6, -2.1, 2.4, xl="t", yl="V"); c.plot(t * 4, v * .18, c=ORANGE, ls="--", lw=1.6); c.plot(t * 4, clip_wave(v, 1) * .18, lw=2.4)
    for q in (10, -10): c.txt((-.25, q * .18), f"{q}".replace("-", "−"), fs=10, ha="right", c="#555"); c.line([(-.09, q * .18), (.09, q * .18)], c="#444", lw=1)
    c.txt((2.2, 1.95), "v_o", c=BLUE, ha="left"); c.txt((3.45, -2), "v_i", c=ORANGE, ha="left"); c.save(S, "lab_clip")
@fig
def doubler():
    c = Ckt(U=.42); c.src((0, 0), (0, 3.4), "V_m"); c.cap((0, 3.4), (3, 3.4), "C_1"); c.diode((3, 0), (3, 3.4), "D_1", "l"); c.diode((3, 3.4), (6, 3.4), "D_2", "t"); c.cap((6, 3.4), (6, 0), "C_2", "l"); c.w([(6, 3.4), (7.8, 3.4)]); c.w([(0, 0), (7.8, 0)]); c.dot((3, 3.4), (3, 0), (6, 3.4), (6, 0))
    c.term((7.8, 3.4)); c.term((7.8, 0)); c.txt((7.8, 1.7), "2V_m", c=BLUE); c.txt((6.35, 2.3), "+"); c.txt((6.35, 1.1), "−"); c.save(S, "doubler")

# ── Module 4 ──
@fig
def zener_iv():
    f, a = graph(5.6, 3.5); fullcurve(a); a.set(xlim=(-7, 4), ylim=(-5.4, 5)); cross(a, "V", "I"); a.plot([-4.85, -5.12], [-.4, -4.7], "o", color=RED, ms=6); a.plot([-5, -5], [0, -1], ls="--", color="#666", lw=1)
    lbl(a, -5, .35, "−V_Z", ha="center"); lbl(a, -4.6, -1.05, "I_ZK (knee)"); lbl(a, -4.85, -4.9, "I_ZM (maximum)"); lbl(a, -4.75, -2.9, "regulation region", RED); lbl(a, 1.75, 3.2, "forward: like an\nordinary diode", BLUE); lbl(a, 1.15, -.75, "0.7 V", ha="center"); save(f, S, "zener_iv")
@fig
def zener_reg():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3.6), "V_i = 16 V"); c.res((0, 3.6), (4.4, 3.6), "R_s = 1 kΩ", "t"); c.arrow((1.6, 3), (2.8, 3), t=None); c.txt((2.2, 2.65), "I_R", c=BLUE); c.diode((4.4, 0), (4.4, 3.6), None, "l", "zener"); c.txt((3.85, 1.55), "V_Z = 10 V\nP_ZM = 30 mW", ha="right"); c.arrow((4.95, 2.4), (4.95, 1.2), t="I_Z", side="r", off=.15)
    c.res((7.4, 3.6), (7.4, 0), "R_L = 3 kΩ"); c.arrow((6.85, 2.4), (6.85, 1.2), t="I_L", side="l", off=.12); c.w([(4.4, 3.6), (7.4, 3.6)]); c.w([(0, 0), (7.4, 0)]); c.dot((4.4, 3.6), (4.4, 0)); c.save(S, "zener_reg")
@fig
def led_iv():
    f, a = graph(); grid(a); v = np.linspace(0, 3.6, 1500)
    for vk, c, n in ((1.8, RED, "red\n≈1.8 V"), (2.2, GREEN, "green\n≈2.2 V"), (3, BLUE, "blue\n≈3.0 V")):
        i = 30 * np.exp((v - vk - .17) / .075); a.plot(v[i < 31], i[i < 31], color=c, lw=2.3)
        lbl(a, {1.8: 1.86, 2.2: 2.42, 3: 3.22}[vk], 21.5, n, c, ha="right" if vk == 1.8 else "left")
    a.set(xlim=(0, 4), ylim=(0, 31), xticks=[0, 1, 2, 3], yticks=[0, 10, 20, 30]); a.set_xlabel(T("V_F (V)")); a.set_ylabel(T("I_F (mA)")); save(f, S, "led_iv")
@fig
def led_ckt():
    c = Ckt(U=.42); c.batt((0, 0), (0, 3.4), "V_S = 5 V"); c.res((0, 3.4), (5, 3.4), "R = ?", "t"); c.diode((5, 3.4), (5, 0), kind="led"); c.txt((6.1, 1.7), "red LED\n2 V, 20 mA", ha="left"); c.w([(5, 0), (0, 0)]); c.save(S, "led_ckt")
@fig
def schottky():
    f, a = graph(); grid(a); v = np.linspace(0, .9, 900)
    for vk, c, n in ((.2, GREEN, "Schottky\n≈0.2 V"), (.7, BLUE, "Si p–n\n≈0.7 V")): i = knee(v, vk + .09); a.plot(v[i < 20.5], i[i < 20.5], color=c, lw=2.3); lbl(a, vk + .11, 15, n, c, ha="left") if vk < .5 else lbl(a, .735, 15, n, c, ha="right")
    a.set(xlim=(0, .95), ylim=(0, 20.5), xticks=[0, .2, .4, .6, .8], yticks=[0, 10, 20]); a.set_xlabel(T("V_D (V)")); a.set_ylabel(T("I_D (mA)")); save(f, S, "schottky")
@fig
def varactor():
    f, a = graph(); grid(a); v = np.linspace(0, 20, 400); a.plot(v, 80 / np.sqrt(1 + v / .7), color=BLUE, lw=2.3); a.plot(4.2, 30.2, "o", color=RED); lbl(a, 4.9, 32.5, "4.2 V → 30.2 pF", RED); a.set(xlim=(0, 20), ylim=(0, 85), xticks=range(0, 21, 5), yticks=range(0, 81, 20)); a.set_xlabel(T("V_R (V)")); a.set_ylabel(T("C_T (pF)")); save(f, S, "varactor")
@fig
def tunnel():
    from scipy.interpolate import PchipInterpolator as Pc
    f, a = graph(); grid(a); a.axvspan(.08, .36, color=LYEL); v = np.linspace(0, .6, 400); a.plot(v, Pc([0, .04, .08, .13, .2, .28, .36, .44, .5, .55, .6], [0, 7, 10, 8.6, 5, 2.3, 1.5, 2.2, 5, 9, 14])(v), color=BLUE, lw=2.3); a.plot([.08, .36], [10, 1.5], "o", color=RED)
    lbl(a, .095, 10.5, "I_P (peak)", RED); lbl(a, .36, 3.3, "I_V (valley)", RED, ha="center", va="center"); lbl(a, .22, 12.6, "negative resistance", "#7a5a10", ha="center"); a.set(xlim=(0, .6), ylim=(0, 14), xticks=[0, .1, .2, .3, .4, .5], yticks=[0, 5, 10]); a.set_xlabel("V (V)"); a.set_ylabel("I (mA)"); save(f, S, "tunnel")
@fig
def pin():
    c = Ckt(U=.44); c.box(0, 0, 2, 2, "P+", fc=LRED, ec="none", r=0, bold=True, fs=13); c.box(2, 0, 6, 2, "I (intrinsic)", fc=LGREY, ec="none", r=0, bold=True, fs=13); c.box(8, 0, 2, 2, "N+", ec="none", r=0, bold=True, fs=13)
    c.w([(0, 0), (10, 0), (10, 2), (0, 2), (0, 0)], z=5); c.w([(2, 0), (2, 2)], z=5); c.w([(8, 0), (8, 2)], z=5); c.w([(-1.3, 1), (0, 1)]); c.w([(10, 1), (11.3, 1)]); c.term((-1.3, 1), "A"); c.term((11.3, 1), "K", "r")
    c.arrow((2.05, -.35), (7.95, -.35), c="#666", both=True, lw=1.2, head=8); c.txt((5, -.7), "wide undoped layer", va="top"); c.txt((5, -1.35), "very low capacitance, high breakdown voltage,\nlarge volume for collecting light", c="#555", fs=11, va="top"); c.save(S, "pin")
@fig
def laser():
    c = Ckt()
    def ph(x, y): t = np.linspace(0, 1.2, 60); c.plot(x + t, y + .14 * np.sin(t * 5 * np.pi / 1.0), c=ORANGE, lw=1.6); c.arrow((x + 1.15, y), (x + 1.6, y), c=ORANGE, lw=1.4, head=8)
    for i, n in enumerate(("Absorption", "Spontaneous emission", "Stimulated emission")):
        c.at(i * 7, 0); c.line([(0, 0), (4.6, 0)]); c.line([(0, 3), (4.6, 3)]); c.txt((4.8, 0), "E_1", ha="left"); c.txt((4.8, 3), "E_2", ha="left"); up = i == 0
        c.arrow((2.3, .2), (2.3, 2.8)) if up else c.arrow((2.3, 2.8), (2.3, .2)); c.circ((2.3, 0), .16, fc="white" if up else BLUE, ec=BLUE, z=5); c.circ((2.3, 3), .16, fc=BLUE if up else "white", ec=BLUE, z=5)
        if i != 1: ph(.2, 1.5)
        if i == 1: ph(2.8, 1.5)
        if i == 2: ph(2.8, 1.95); ph(2.8, 1.05)
        c.title(2.3, -.6, n, ("photon in, electron rises", "photon out at random", "one photon in, two out")[i])
    c.save(S, "laser")

# ── Module 5 ──
@fig
def psblock():
    c = Ckt(U=.38); t = np.linspace(0, 2.6, 300); s = np.sin(t / 1.3 * 2 * np.pi)
    W = (.85 * s, .45 * s, .45 * abs(s), .3 + .07 * (((t / .65) % 1) * -2 + 1), .3 + 0 * t); N = ("220 V rms, 60 Hz", "stepped-down ac", "pulsating dc", "dc + ripple", "steady dc")
    for i in range(5):
        x = i * 3.9
        c.plot(x + t - 1.3, W[i] - 2, c=BLUE, lw=2); c.line([(x - 1.4, -2), (x + 1.4, -2)], c="#c5cad0", lw=1, z=1); c.txt((x, -3.25), N[i], fs=10, c="#555")
        if i < 4: c.box(x + .75, .0, 2.4, 1.1, ("Transformer", "Rectifier", "Filter", "Regulator")[i], bold=True, fs=10.5); c.arrow((x - .5, .55), (x + .75, .55), c=INK, lw=1.4)
    c.arrow((15.1 - .25, .55), (16, .55), c=INK, lw=1.4); c.txt((16.15, .55), "load", ha="left"); c.txt((-.65, .55), "mains", ha="right"); c.save(S, "psblock")
@fig
def hw():
    c = Ckt(U=.42); c.src((0, 0), (0, 3.4), "v_s"); c.diode((0, 3.4), (4.6, 3.4), "D", "t"); c.res((4.6, 3.4), (4.6, 0), "R_L", "l"); c.w([(4.6, 3.4), (6.2, 3.4)]); c.w([(0, 0), (6.2, 0)]); c.dot((4.6, 3.4), (4.6, 0)); c.term((6.2, 3.4), "+", "r"); c.term((6.2, 0), "−", "r"); c.txt((6.2, 1.7), "v_o", c=BLUE); c.txt((3.1, -.7), "PIV = V_m", c="#555"); c.save(S, "hw")
@fig
def ct():
    c = Ckt(U=.42); c.src((0, .7), (0, 4.3), "v_p"); c.w([(0, 4.3), (2, 4.3), (2, 3.2)]); c.w([(0, .7), (2, .7), (2, 1.8)]); c.ind((2, 3.6), (2, 1.4)); c.line([(2.55, 1.6), (2.55, 3.4)]); c.line([(2.72, 1.6), (2.72, 3.4)])
    c.w([(3.3, 5), (3.3, 4.4)]); c.ind((3.3, 2.5), (3.3, 4.6)); c.ind((3.3, .4), (3.3, 2.5)); c.w([(3.3, 0), (3.3, .5)]); c.diode((3.3, 5), (7, 5), "D_1", "t"); c.diode((3.3, 0), (7, 0), "D_2", "b"); c.w([(7, 5), (7, 0)]); c.dot((7, 3.9), (3.3, 2.5)); c.w([(7, 3.9), (8.4, 3.9)]); c.res((8.4, 3.9), (8.4, 1.5), "R_L"); c.gnd((8.4, 1.5)); c.w([(3.3, 2.5), (4.6, 2.5)]); c.gnd((4.6, 2.5)); c.txt((4.05, 2.85), "CT"); c.txt((5.2, -1.4), "PIV = 2V_m per diode", c="#555"); c.save(S, "ct")
@fig
def bridge():
    c = Ckt(U=.42); T_, B, L, R = (4.6, 5), (4.6, 1), (2.6, 3), (6.6, 3); c.src((0, .2), (0, 5.8), "v_s"); c.w([(0, 5.8), (4.6, 5.8), T_]); c.w([(0, .2), (4.6, .2), B])
    c.diode(L, T_); c.diode(T_, R); c.diode(L, B); c.diode(B, R)
    for t, p in (("D_1", (3.05, 4.5)), ("D_2", (6.15, 4.5)), ("D_3", (3.05, 1.5)), ("D_4", (6.15, 1.5))): c.txt(p, t)
    c.w([R, (9, 3)]); c.res((9, 3), (9, -.8), "R_L"); c.w([(9, -.8), (1.6, -.8), (1.6, .02)]); th = np.linspace(-np.pi / 2, np.pi / 2, 20); c.w([(1.6 + .18 * np.cos(q), .2 + .18 * np.sin(q)) for q in th]); c.w([(1.6, .38), (1.6, 3), L]); c.dot(T_, B, L, R); c.txt((8.6, 2.5), "+"); c.txt((8.6, -.3), "−"); c.save(S, "bridge")
@fig
def rectwave():
    f, A = graph(7.2, 2.6, 2); t = np.linspace(0, 2, 600); s = np.sin(2 * np.pi * t)
    for a, y, d, n in zip(A, (np.maximum(s, 0), abs(s)), (.318, .636), ("Half-wave: one pulse per cycle", "Full-wave: two pulses per cycle")):
        a.plot(t, s, color=ORANGE, ls="--", lw=1.4); a.plot(t, y, color=BLUE, lw=2.3); a.axhline(d, color=RED, ls=":", lw=1.5); a.spines["bottom"].set_position("zero"); a.set_xticks([]); a.set_yticks([-1, d, 1]); a.set_yticklabels([T("−V_m"), T(f"{d}V_m"), T("V_m")]); a.get_yticklabels()[1].set_color(RED); a.set_title(n, fontsize=10.5, fontweight="bold"); a.set_ylim(-1.1, 1.15)
    A[0].annotate(T("V_dc"), (1.75, .33), ha="center", va="bottom", color=RED, fontsize=10); f.subplots_adjust(wspace=.4); save(f, S, "rectwave")
@fig
def lab_rect():
    f, a = graph(6, 3.2); grid(a); t = np.linspace(0, 50, 5000); v = 22 * np.sqrt(2) * np.sin(2 * np.pi * .06 * t); o = np.zeros_like(t); k = np.exp(-(t[1] - t[0]) / 56)
    for i in range(1, len(t)): o[i] = max(abs(v[i]) - 1.4, o[i - 1] * k)
    a.plot(t, v, color=ORANGE, ls="--", lw=1.5, label="input"); a.plot(t, o, color=BLUE, lw=2.3, label="output"); a.axhline(28.04, color=RED, ls=":", lw=1.4, label=T("V_dc = 28.04 V")); a.spines["bottom"].set_position("zero"); a.set(xlim=(0, 50), ylim=(-34, 34), yticks=[-31, 0, 31], xticks=[10, 20, 30, 40]); a.tick_params(axis="x", pad=2); a.set_ylabel("V"); a.set_title("t (ms)", loc="right", fontsize=10, y=.36); a.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(.5, -.18), fontsize=10); save(f, S, "lab_rect")
@fig
def regs():
    c = Ckt(); c.batt((0, 0), (0, 3.6), "V_i"); c.res((0, 3.6), (4, 3.6), "R_s", "t"); c.diode((4, 0), (4, 3.6), "V_Z", "l", "zener"); c.w([(4, 3.6), (6, 3.6)]); c.res((6, 3.6), (6, 0), "R_L"); c.w([(0, 0), (6, 0)]); c.dot((4, 3.6), (4, 0)); c.title(3, -.7, "Zener shunt regulator", "V_o = V_Z")
    c.at(9.8, 0); c.batt((0, 0), (0, 3.6), "V_i"); c.res((0, 3.6), (3.2, 3.6), "R_s", "t"); c.diode((3.2, 1.8), (3.2, 3.6), "V_Z", "l", "zener"); c.res((3.2, 1.8), (3.2, 0), "R_B", "l"); c.bjt((4.7, 1.8)); c.w([(3.2, 1.8), (3.9, 1.8)]); c.w([(5.25, 2.8), (5.25, 3.6)]); c.w([(5.25, .8), (5.25, 0)]); c.w([(3.2, 3.6), (7.2, 3.6)]); c.res((7.2, 3.6), (7.2, 0), "R_L"); c.w([(0, 0), (7.2, 0)]); c.dot((3.2, 3.6), (3.2, 1.8), (3.2, 0), (5.25, 3.6), (5.25, 0)); c.title(3.6, -.7, "Transistor shunt regulator", "V_o = V_Z + V_BE"); c.save(S, "regs")
@fig
def pwm():
    c = Ckt(U=.42); c.axes(0, 10.6, 0, 3.4, xl="t", yl="v"); c.plot([0, 1.4, 1.4, 3.6, 3.6, 5, 5, 7.2, 7.2, 8.6, 8.6, 10], [2, 2, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0], lw=2.4)
    c.arrow((3.6, 2.4), (5, 2.4), c=INK, both=True, lw=1.2, t="t_on", off=.15, head=8); c.arrow((5, .8), (7.2, .8), c=INK, both=True, lw=1.2, t="t_off", off=.12, head=8); c.arrow((3.6, -.6), (7.2, -.6), c=RED, both=True, lw=1.2, t="T = t_on + t_off        D = t_on / T", side="b", off=.15, head=8)
    for x in (3.6, 7.2): c.line([(x, 0), (x, -.75)], c=GREY, ls=":", lw=1)
    c.save(S, "pwm")
@fig
def smps():
    c = Ckt(U=.35, fs=11)
    for i, (n, note) in enumerate((("Buck (step-down)", "V_o = D V_in"), ("Boost (step-up)", "V_o = V_in / (1 − D)"), ("Buck-boost (inverting)", "V_o = −D V_in / (1 − D)"))):
        c.at(i * 9.2, 0); c.batt((0, 0), (0, 3), "V_in"); c.w([(0, 0), (6, 0)])
        if i == 0: c.switch((0, 3), (2, 3), "S"); c.diode((2, 0), (2, 3), "D", "l"); c.ind((2, 3), (4.2, 3), "L", "t")
        elif i == 1: c.ind((0, 3), (2, 3), "L", "t"); c.switch((2, 3), (2, 0), "S", "l"); c.diode((2, 3), (4.2, 3), "D", "t")
        else: c.switch((0, 3), (2, 3), "S"); c.ind((2, 3), (2, 0), "L", "l"); c.diode((4.2, 3), (2, 3), "D", "t")
        c.cap((4.2, 3), (4.2, 0), "C", "l"); c.res((6, 3), (6, 0), "R_L"); c.w([(4.2, 3), (6, 3)]); c.dot((2, 3), (2, 0), (4.2, 3), (4.2, 0)); c.txt((5.6, 2.6), "+" if i < 2 else "−"); c.txt((5.6, .4), "−" if i < 2 else "+"); c.title(3, -.6, n, note)
    c.save(S, "smps")

# ── Module 6 ──
@fig
def bjtconst():
    c = Ckt()
    for i in range(2):
        c.at(i * 9.8, 0); a, b = (LBLUE, LRED) if i == 0 else (LRED, LBLUE); m = ("n+", "p", "n") if i == 0 else ("p+", "n", "p")
        c.box(0, 0, 2.6, 2.4, f"{m[0]}\nemitter", fc=a, ec=INK, r=0); c.box(2.6, 0, .8, 2.4, m[1], fc=b, ec=INK, r=0); c.box(3.4, 0, 3.4, 2.4, f"{m[2]}\ncollector", fc=a, ec=INK, r=0); c.w([(-.8, 1.2), (0, 1.2)]); c.w([(6.8, 1.2), (7.6, 1.2)]); c.w([(3, 2.4), (3, 3.1)]); c.term((-.8, 1.2), "E"); c.term((7.6, 1.2), "C", "r"); c.term((3, 3.1), "B", "t")
        for x, t in ((1.3, "heavy"), (3, "thin,\nlight"), (5.1, "moderate")): c.txt((x, -.2), t, c="#555", fs=10, va="top")
        c.txt((3.4, -1.7), ("npn transistor", "pnp transistor")[i], bold=True)
    c.save(S, "bjtconst")
@fig
def bjtsym():
    c = Ckt(U=.46, fs=12)
    for i, k in enumerate(("npn", "pnp")):
        c.at(i * 7.4, 0); c.bjt((0, 0), k); c.w([(-1.5, 0), (-.8, 0)]); c.w([(.55, 1), (.55, 1.4)]); c.w([(.55, -1), (.55, -1.4)]); c.term((-1.5, 0), "B"); c.term((.55, 1.4), "C", "t"); c.term((.55, -1.4), "E", "b"); d = 1 if i == 0 else -1
        a, b = (-1.35, .35), (-.7, .35); c.arrow(*((a, b)[::d]), t="I_B", off=.1); a, b = (1.15, 1.4), (1.15, .7); c.arrow(*((a, b)[::d]), t="I_C", side="r", off=.15); a, b = (1.15, -.7), (1.15, -1.4); c.arrow(*((a, b)[::d]), t="I_E", side="r", off=.15)
        c.title(.2, -2.35, k, ("emitter arrow points out", "emitter arrow points in;\ncurrents reverse")[i])
    c.save(S, "bjtsym")
@fig
def lab_bjt():
    f, a = graph(6, 3.8); grid(a); v = np.linspace(0, 14, 600); I = lambda ib, v: .05 * ib * (1 + v / 120) * (1 - np.exp(-v / .18)); a.axvspan(0, .35, color=LYEL)
    for ib in range(20, 121, 20): a.plot(v, I(ib, v), color=GREY, lw=1.4); lbl(a, 14.1, I(ib, 14), f"{ib} µA", "#555", 9.5, va="center")
    a.plot(v, I(47.1, v), color=ORANGE, lw=2.3); lbl(a, 9.3, I(47.1, 10), "I_BQ = 47.1 µA", ORANGE, va="center", bbox=dict(fc="white", ec="none", pad=1.5)); a.plot([0, 12], [12 / 2.2, 0], color=BLUE, lw=2.3); lbl(a, 2.9, 4.3, "dc load line", BLUE, 11)
    q = v[np.argmin(abs(I(47.1, v) - (12 - v) / 2.2))]; a.plot(q, (12 - q) / 2.2, "o", color=RED, ms=7); lbl(a, q + .15, (12 - q) / 2.2 + .28, "Q", RED, 12); a.annotate("saturation", (.2, 6.3), (1.6, 6.3), color="#7a5a10", fontsize=10, va="center", bbox=dict(fc="white", ec="none", pad=1.5), arrowprops=dict(arrowstyle="-|>", color="#7a5a10", lw=1)); lbl(a, 6, .15, "cutoff along this axis", "#555")
    a.set(xlim=(0, 14), ylim=(0, 6.6), xticks=[3, 6, 9, 12], yticks=[0, 2.73, 5.45]); a.set_yticklabels(["0", "2.73", "5.45"]); a.set_xlabel(T("V_CE (V)")); a.set_ylabel(T("I_C (mA)")); save(f, S, "lab_bjt")

def ce_common(c, kind):
    if kind == "ce":
        c.rail(-1.6, .55, 4.6, "+V_CC"); c.res((-1.6, 4.6), (-1.6, 0), "R_B", "l"); c.res((.55, 4.6), (.55, 2.4), "R_C"); c.w([(.55, 2.4), (.55, 1)]); c.bjt((0, 0)); c.cap((-3.9, 0), (-1.6, 0), "C_1"); c.w([(-1.6, 0), (-.8, 0)]); c.term((-3.9, 0), "v_i", "t"); c.gnd((.55, -1)); c.w([(.55, 1.7), (2.4, 1.7)]); c.term((2.4, 1.7), "v_o", "t"); c.dot((-1.6, 0), (.55, 1.7))
    if kind == "cb":
        c.rail(-.4, 1.5, 4.6, "+V_CC"); c.res((.55, 4.6), (.55, 2.4), "R_C"); c.w([(.55, 2.4), (.55, 1)]); c.bjt((0, 0)); c.w([(-.8, 0), (-1.7, 0)]); c.gnd((-1.7, 0)); c.w([(.55, 1.7), (2.4, 1.7)]); c.term((2.4, 1.7), "v_o", "t"); c.w([(.55, -1), (.55, -1.5)]); c.cap((-3.6, -1.5), (.55, -1.5), "C_1", "b"); c.term((-3.6, -1.5), "v_i", "t"); c.res((.55, -1.5), (.55, -3.5), "R_E"); c.txt((.55, -3.85), "−V_EE"); c.dot((.55, 1.7), (.55, -1.5))
    if kind == "cc":
        c.rail(-1.6, .55, 4.6, "+V_CC"); c.res((-1.6, 4.6), (-1.6, 0), "R_B", "l"); c.w([(.55, 4.6), (.55, 1)]); c.bjt((0, 0)); c.cap((-3.9, 0), (-1.6, 0), "C_1"); c.w([(-1.6, 0), (-.8, 0)]); c.term((-3.9, 0), "v_i", "t"); c.w([(.55, -1), (.55, -1.3)]); c.res((.55, -1.3), (.55, -3.3), "R_E"); c.gnd((.55, -3.3)); c.w([(.55, -1.3), (2.4, -1.3)]); c.term((2.4, -1.3), "v_o", "t"); c.dot((-1.6, 0), (.55, -1.3))
@fig
def cfgs():
    c = Ckt(U=.35, fs=11)
    for i, (k, n, t) in enumerate((("ce", "Common emitter", "in: base, out: collector\ninverted (180°)"), ("cb", "Common base", "in: emitter, out: collector\nin phase"), ("cc", "Common collector\n(emitter follower)", "in: base, out: emitter\nin phase, A_v ≈ 1"))):
        c.at(i * 8.2, 0); ce_common(c, k); c.txt((-.6, -4.5), n.split("\n")[0], bold=True, va="top"); c.txt((-.6, -5.2), t, c="#555", fs=10, va="top")
    c.save(S, "cfgs")

def bias(c, k, V="+V_CC", L=None, wide=False):
    L = L or {}; g = lambda n: L.get(n, n)
    if k == "fb": c.rail(-1.8, 1.6, 5, V, .55); c.res((.55, 5), (.55, 2.8), g("R_C")); c.res((-1.8, 2.8), (.55, 2.8), g("R_F"), "t"); c.w([(-1.8, 2.8), (-1.8, 0), (-.8, 0)])
    elif k == "vd": c.rail(-1.8, .55, 5, V); c.res((-1.8, 5), (-1.8, 0), g("R_1"), "l"); c.res((-1.8, 0), (-1.8, -3.4), g("R_2"), "l"); c.gnd((-1.8, -3.4)); c.w([(-1.8, 0), (-.8, 0)]); c.dot((-1.8, 0)); c.res((.55, 5), (.55, 2.8), g("R_C"))
    else: c.rail(-1.8, .55, 5, V); c.res((-1.8, 5), (-1.8, 0), g("R_B"), "l"); c.w([(-1.8, 0), (-.8, 0)]); c.res((.55, 5), (.55, 2.8), g("R_C"))
    c.bjt((0, 0)); c.w([(.55, 2.8), (.55, 1)]); y = 2.8 if k == "fb" else 2.1; c.w([(.55, y), (2.2, y)]); c.term((2.2, y), "V_C", "r"); c.dot((.55, y))
    if k == "fixed": c.gnd((.55, -1))
    else: c.res((.55, -1), (.55, -3.4), g("R_E")); c.gnd((.55, -3.4))
@fig
def biasall():
    c = Ckt(U=.37)
    for i, (k, n, t) in enumerate((("fixed", "Fixed bias", "simplest; Q moves with β"), ("e", "Emitter-stabilized", "R_E adds negative feedback"), ("vd", "Voltage divider", "most stable; nearly independent of β"), ("fb", "Collector feedback", "R_F runs from collector to base"))):
        c.at(i % 2 * 9, -(i // 2) * 12); bias(c, k); c.title(-.2, -4.5, n, t)
    c.save(S, "biasall")
@fig
def ex_fixed(): c = Ckt(U=.4); bias(c, "fixed", "+12 V", {"R_B": "240 kΩ", "R_C": "2.2 kΩ"}); c.txt((1.2, 0), "β = 50", ha="left"); c.save(S, "ex_fixed")
@fig
def ex_vdb(): c = Ckt(U=.4); bias(c, "vd", "+22 V", {"R_1": "39 kΩ", "R_2": "3.9 kΩ", "R_C": "10 kΩ", "R_E": "1.5 kΩ"}); c.txt((1.2, 0), "β = 100", ha="left"); c.save(S, "ex_vdb")
@fig
def ex_fb(): c = Ckt(U=.4); bias(c, "fb", "+10 V", {"R_F": "250 kΩ", "R_C": "4.7 kΩ", "R_E": "1.2 kΩ"}); c.txt((1.2, 0), "β = 90", ha="left"); c.save(S, "ex_fb")

# ── Module 7 ──
@fig
def ceinv():
    f, a = graph(5.6, 2.9); t = np.linspace(0, 2, 500); s = np.sin(2 * np.pi * t); a.plot(t, .18 * s, color=ORANGE, lw=2.3, label=T("v_i (10 mV peak)")); a.plot(t, -s, color=BLUE, lw=2.3, label=T("v_o (≈0.5 V peak, inverted)")); a.spines["bottom"].set_position("zero"); a.set_xticks([]); a.set_yticks([]); [a.axvline(x, color="#dfe2e6", lw=1) for x in (.5, 1, 1.5, 2)]
    a.set_ylim(-1.15, 1.15); a.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, 1.18), fontsize=10.5); a.annotate("t", (1, .5), xycoords="axes fraction", xytext=(5, 0), textcoords="offset points", va="center"); save(f, S, "ceinv")
@fig
def acconv():
    c = Ckt(U=.38); c.src((-6.4, -2.4), (-6.4, 0), "v_s"); c.gnd((-6.4, -2.4)); c.res((-6.4, 0), (-4, 0), "R_s", "t"); c.cap((-4, 0), (-2, 0), "C_1"); c.w([(-2, 0), (-.8, 0)]); c.rail(-2, .55, 4.4, "+V_CC"); c.res((-2, 4.4), (-2, 0), "R_1", "l"); c.res((-2, 0), (-2, -3.4), "R_2", "l"); c.gnd((-2, -3.4)); c.res((.55, 4.4), (.55, 2), "R_C"); c.w([(.55, 2), (.55, 1)]); c.bjt((0, 0)); c.cap((.55, 1.7), (4, 1.7), "C_2"); c.res((4, 1.7), (4, -1), "R_L"); c.gnd((4, -1)); c.w([(.55, -1), (.55, -1.2)]); c.res((.55, -1.2), (.55, -3.4), "R_E", "l"); c.gnd((.55, -3.4)); c.w([(.55, -1.2), (2.4, -1.2)]); c.cap((2.4, -1.2), (2.4, -3.4), "C_E", "r"); c.gnd((2.4, -3.4)); c.dot((-2, 0), (.55, 1.7), (.55, -1.2)); c.title(-1.2, -4.7, "Original", "voltage-divider CE amplifier, R_E bypassed")
    c.at(0, -9.6); c.src((-6.4, -2.4), (-6.4, 0), "v_s"); c.gnd((-6.4, -2.4)); c.res((-6.4, 0), (-3, 0), "R_s", "t"); c.w([(-3, 0), (-.8, 0)]); c.res((-3, 0), (-3, -2.4), "R_1 || R_2", "l"); c.gnd((-3, -2.4)); c.bjt((0, 0)); c.gnd((.55, -1)); c.w([(.55, 1), (.55, 1.5), (5, 1.5)]); c.res((2.8, 1.5), (2.8, -1), "R_C"); c.gnd((2.8, -1)); c.res((5, 1.5), (5, -1), "R_L"); c.gnd((5, -1)); c.dot((-3, 0), (2.8, 1.5)); c.title(-.8, -3.6, "AC equivalent", "V_CC becomes ground, capacitors become shorts,\nR_E drops out, R_1 and R_2 combine in parallel"); c.save(S, "acconv")

def twoport(c, a, b, com, ri, isrc, ro, iin, dep=None):
    c.w([(0, 0), (8, 0)]); c.term((0, 3), a); c.term((0, 0), com); c.term((8, 3), b, "r"); c.term((8, 0), com, "r"); c.w([(.12, 3), (1.9, 3)]); c.res((1.9, 3), (1.9, 0), ri); c.src((4.6, 3), (4.6, 0), isrc, "r", "i"); c.w([(4.6, 3), (7.88, 3)]); c.dot((1.9, 0), (4.6, 0)); c.arrow((.4, 3.4), (1.5, 3.4), t=iin, off=.1)
    if ro: c.res((6.6, 3), (6.6, 0), ro); c.dot((6.6, 3), (6.6, 0))
@fig
def remodel():
    c = Ckt(U=.36); twoport(c, "b", "c", "e", "βr_e", "βI_b", "r_o", "I_b"); c.title(4, -.6, "CE model", "Z_i = βr_e,  Z_o ≈ r_o,  r_e = 26 mV / I_E"); c.at(11, 0); twoport(c, "e", "c", "b", "r_e", "αI_e", "r_o", "I_e"); c.title(4, -.6, "CB model", "Z_i = r_e (very low),  α ≈ 1"); c.save(S, "remodel")
@fig
def hybrid():
    c = Ckt(U=.36); c.w([(0, 0), (9, 0)]); c.res((.12, 3), (2.6, 3), "h_i", "t"); c.src((2.6, 0), (2.6, 3), "h_r V_o", "r", "dep"); c.src((6.7, 3), (6.7, 0), "h_f I_i", "l", "i"); c.res((8, 3), (8, 0), "1/h_o"); c.w([(6.7, 3), (9.88, 3)]); c.w([(9, 0), (9.88, 0)])
    for p in ((0, 3), (0, 0), (10, 3), (10, 0)): c.term(p)
    c.dot((8, 3), (8, 0), (6.7, 0), (2.6, 0)); c.txt((0, 1.5), "V_i"); c.txt((10, 1.5), "V_o"); c.arrow((.1, 3.95), (1, 3.95), t="I_i", off=.1); c.arrow((9.9, 3.4), (8.9, 3.4), t="I_o", off=.1); c.title(4.6, -.6, "Complete hybrid model", "V_i = h_i I_i + h_r V_o\nI_o = h_f I_i + h_o V_o"); c.at(13, 0); twoport(c, "b", "c", "e", "h_ie", "h_fe I_b", None, "I_b"); c.title(4, -.6, "Approximate CE model", "h_re → 0,  1/h_oe → ∞\nh_ie ≈ βr_e,  h_fe ≈ β"); c.save(S, "hybrid")

# ── Module 8 ──
@fig
def jfetconst():
    c = Ckt(U=.42); c.box(0, 0, 10, 2.6, fc=LBLUE, ec="none", r=0); c.poly([(2.6, 2.6), (7.2, 2.6), (7.2, 1.75), (2.6, 2.2)], fc=LYEL, ec="#a98a3a", lw=1); c.poly([(2.6, 0), (7.2, 0), (7.2, .85), (2.6, .4)], fc=LYEL, ec="#a98a3a", lw=1); c.w([(0, 0), (10, 0), (10, 2.6), (0, 2.6), (0, 0)], z=4)
    c.box(2.6, 2.6, 4.6, .8, "p", fc=LRED, ec=INK, r=0, bold=True); c.box(2.6, -.8, 4.6, .8, "p", fc=LRED, ec=INK, r=0, bold=True); c.w([(-1.2, 1.3), (0, 1.3)]); c.w([(10, 1.3), (11.2, 1.3)]); c.w([(4.9, 3.4), (4.9, 4.1)]); c.term((-1.2, 1.3), "S"); c.term((11.2, 1.3), "D", "r"); c.term((4.9, 4.1), "G", "t"); c.txt((1.2, 1.3), "n-channel", fs=11)
    c.arrow((2.8, 1.3), (6.9, 1.3)); c.txt((4.9, -1.2), "electrons flow from source to drain through the gap (arrow)", c=BLUE, fs=10.5); c.txt((4.9, -1.85), "yellow: depletion regions; both p gates connect to G", c="#555", fs=10.5); c.save(S, "jfetconst")
@fig
def fetsym():
    c = Ckt(U=.42)
    for i, (n, k, ch) in enumerate((("JFET\nn-channel", "j", "n"), ("D-MOSFET\nn-channel", "d", "n"), ("E-MOSFET\nn-channel", "e", "n"), ("JFET\np-channel", "j", "p"), ("D-MOSFET\np-channel", "d", "p"), ("E-MOSFET\np-channel", "e", "p"))):
        c.at(i % 3 * 5, -(i // 3) * 5.2); c.fet((0, 0), k, ch); c.term((-.8, 0), "G"); c.term((.55, 1), "D", "t"); c.term((.55, -1), "S", "b"); c.txt((0, -2), n, bold=True, va="top", fs=11)
    c.save(S, "fetsym")
sq = lambda v, i, p: i * np.clip(1 - v / p, 0, None) ** 2
@fig
def jfetcurves():
    f, A = graph(7.4, 3.1, 2); f.subplots_adjust(wspace=.38); a = A[0]; grid(a); v = np.linspace(-4.5, 0, 200); a.plot(v, np.where(v < -4, 0, sq(v, 8, -4)), color=BLUE, lw=2.3); a.plot([0, -1, -2, -4], [8, 4.5, 2, 0], "o", color=RED, ms=5); lbl(a, -.2, 8.05, "I_DSS", RED, ha="right", va="center"); lbl(a, -4, .4, "V_P", RED, ha="center"); lbl(a, -2.1, 2.3, "I_DSS / 4", "#555", ha="right")
    a.spines["left"].set_position(("data", 0)); a.yaxis.tick_right(); a.set(xlim=(-4.6, .25), ylim=(0, 8.8), xticks=[-4, -3, -2, -1, 0], yticks=[2, 4.5, 8]); a.set_xlabel(T("V_GS (V)")); a.set_title(T("Transfer curve: I_D (mA)", True), fontsize=10.5, fontweight="bold")
    a = A[1]; grid(a); x = np.linspace(0, 12, 400); u = np.linspace(0, 4, 100); a.plot(u, 8 * (u / 4) ** 2, ls="--", color=RED, lw=1.5)
    for g in (0, -1, -2, -3):
        p = 4 + g; I = sq(g, 8, -4); y = np.where(x < p, I * (2 * x / p - (x / p) ** 2), I * (1 + .004 * (x - p))); a.plot(x, y, color=BLUE, lw=2); lbl(a, 12.15, y[-1], f"{g} V".replace("-", "−"), "#555", 9.5, va="center")
    lbl(a, 5.2, 6.2, "saturation region", "#555"); lbl(a, 12.15, 9.05, "V_GS", "#555", 9.5, va="center"); a.set(xlim=(0, 12), ylim=(0, 8.8), xticks=[0, 4, 8, 12], yticks=[.5, 2, 4.5, 8]); a.set_xlabel(T("V_DS (V)")); a.set_title(T("Drain curves: I_D (mA)", True), fontsize=10.5, fontweight="bold"); f.text(.72, -.1, "left of the dashed line: ohmic region", ha="center", fontsize=9.5, color=RED); save(f, S, "jfetcurves")
@fig
def mostr():
    f, A = graph(7.4, 3.1, 2); a = A[0]; a.axvspan(-4.5, 0, color=LBLUE, alpha=.6); a.axvspan(0, 2.4, color=LYEL); v = np.linspace(-4.5, 2.05, 300); a.plot(v, np.where(v < -4, 0, sq(v, 8, -4)), color=BLUE, lw=2.3); a.plot([0, 2], [8, 18], "o", color=RED); a.axvline(0, color="#444", lw=1); lbl(a, -.2, 8.4, "I_DSS = 8 mA", RED, ha="right"); lbl(a, 1.75, 18.1, "18 mA", RED, ha="right"); lbl(a, -2.3, 13.5, "depletion", BLUE, ha="center"); lbl(a, 1.25, 1, "enhance-\nment", "#7a5a10", 9.5, ha="center")
    a.set(xlim=(-4.5, 2.4), ylim=(0, 19.8), xticks=[-4, -2, 0, 2], yticks=[0, 8, 18]); a.set_xlabel(T("V_GS (V)")); a.set_ylabel(T("I_D (mA)")); a.set_title("Depletion MOSFET", fontsize=10.5, fontweight="bold")
    a = A[1]; grid(a); v = np.linspace(0, 9.4, 300); a.plot(v, .24 * np.clip(v - 3, 0, None) ** 2, color=BLUE, lw=2.3); a.plot(8, 6, "o", color=RED); lbl(a, 7.7, 6.2, "I_D(on)".replace("_D(on)", "_{D(on)}"), RED, ha="right"); lbl(a, .3, 1.1, "no current until\nV_GS passes V_T", "#555", 9.5); a.set(xlim=(0, 9.6), ylim=(0, 10), xticks=[0, 3, 8], yticks=[0, 6]); a.set_xticklabels(["0", T("V_T = 3"), "8"]); a.set_xlabel(T("V_GS (V)")); a.set_ylabel(T("I_D (mA)")); a.set_title("Enhancement MOSFET", fontsize=10.5, fontweight="bold"); save(f, S, "mostr")

def fbias(c, k, V="+V_DD", L=None):
    L = L or {}; g = lambda n: L.get(n, n); m = k == "efb"
    if k == "vd": c.rail(-1.8, .55, 5, V); c.res((-1.8, 5), (-1.8, 0), g("R_1"), "l"); c.res((-1.8, 0), (-1.8, -3.4), g("R_2"), "l"); c.gnd((-1.8, -3.4)); c.dot((-1.8, 0)); c.w([(-1.8, 0), (-.8, 0)])
    else: c.rail(-.35, 1.45, 5, V)
    if m: c.res((-1.8, 2.8), (.55, 2.8), g("R_G"), "t"); c.w([(-1.8, 2.8), (-1.8, 0), (-.8, 0)]); c.dot((.55, 2.8))
    c.res((.55, 5), (.55, 2.8), g("R_D")); c.w([(.55, 2.8), (.55, 1)]); c.fet((0, 0), "e" if m else "j")
    if k == "fixed": c.w([(-.8, 0), (-1.8, 0)]); c.res((-1.8, 0), (-1.8, -2), g("R_G"), "l"); c.batt((-1.8, -2), (-1.8, -3.4), g("V_GG"), signs=False); c.txt((-1.35, -3), "+"); c.gnd((-1.8, -3.4)); c.gnd((.55, -1))
    if k == "self": c.w([(-.8, 0), (-1.8, 0)]); c.res((-1.8, 0), (-1.8, -3.4), g("R_G"), "l"); c.gnd((-1.8, -3.4))
    if k in ("self", "vd"): c.res((.55, -1), (.55, -3.4), g("R_S")); c.gnd((.55, -3.4))
    if m: c.gnd((.55, -1))
@fig
def fetbias():
    c = Ckt(U=.37)
    for i, (k, n, t) in enumerate((("fixed", "Fixed bias", "V_GS = −V_GG"), ("self", "Self-bias", "V_GS = −I_D R_S"), ("vd", "Voltage divider", "V_GS = V_G − I_D R_S"), ("efb", "E-MOSFET feedback", "V_GS = V_DS, since I_G = 0"))): c.at(i % 2 * 9, -(i // 2) * 12); fbias(c, k); c.title(-.2, -4.5, n, t)
    c.save(S, "fetbias")
@fig
def ex_ffix(): c = Ckt(U=.4); fbias(c, "fixed", "+16 V", {"R_D": "2 kΩ", "R_G": "1 MΩ", "V_GG": "2 V"}); c.save(S, "ex_ffix")
@fig
def ex_fself(): c = Ckt(U=.4); fbias(c, "self", "+20 V", {"R_D": "3.3 kΩ", "R_G": "1 MΩ", "R_S": "1 kΩ"}); c.save(S, "ex_fself")
@fig
def ex_efb(): c = Ckt(U=.4); fbias(c, "efb", "+12 V", {"R_D": "2 kΩ", "R_G": "10 MΩ"}); c.save(S, "ex_efb")
@fig
def lab_jfet():
    f, a = graph(5.4, 3.5); grid(a); v = np.linspace(-6.6, 0, 300); a.plot(v, np.where(v < -6, 0, sq(v, 8, -6)), color=BLUE, lw=2.3); a.plot([-6.6, 0], [6.6, 0], color=RED, lw=2.3); a.plot(-2.59, 2.59, "o", color=INK, ms=7, zorder=5); lbl(a, -2.45, 2.95, "Q", INK, 12, ha="right"); lbl(a, -1.15, 5.9, "Shockley\ncurve", BLUE, ha="right"); lbl(a, -5.3, 5.8, "bias line: V_GS = −I_D R_S", RED); a.annotate("(−2.59 V, 2.59 mA)", (-2.59, 2.59), (-3.5, 2.1), fontsize=10, ha="right", arrowprops=dict(arrowstyle="-", color="#777"))
    a.spines["left"].set_position(("data", 0)); a.yaxis.tick_right(); a.set(xlim=(-6.6, .1), ylim=(0, 8.6), xticks=[-6, -3, 0], yticks=[4, 8]); a.set_xlabel(T("V_GS (V)")); a.set_title(T("I_D (mA)", True), loc="right", fontsize=11); save(f, S, "lab_jfet")

# ── Module 9 ──
@fig
def gm():
    f, A = graph(7.4, 3.1, 2); f.subplots_adjust(wspace=.38); a = A[0]; grid(a); v = np.linspace(-4.5, 0, 200); a.plot(v, np.where(v < -4, 0, sq(v, 8, -4)), color=BLUE, lw=2.3); a.plot([-3, -.6], [0, 4.8], ls="--", color=RED, lw=1.8); a.plot([-2, -1, -1], [2, 2, 4], color=INK, lw=1.3); a.plot(-2, 2, "o", color=RED); lbl(a, -2.1, 2.35, "Q", RED, 12, ha="right"); lbl(a, -1.5, 1.2, "1 V", ha="center"); lbl(a, -.93, 2.75, "2 mA"); a.set_title(T("Slope at Q: g_m = 2 mA / 1 V = 2 mS", True), fontsize=10.5, fontweight="bold"); a.set(xlim=(-4.5, .1), ylim=(0, 8.6), xticks=[-4, -2, 0], yticks=[2, 4, 8]); a.set_ylabel(T("I_D (mA)")); a.set_xlabel(T("V_GS (V)"))
    a = A[1]; grid(a); a.plot([-4, 0], [0, 4], color=GREEN, lw=2.3); a.plot(-2, 2, "o", color=RED); lbl(a, -2.15, 2.3, "at V_P/2: g_m0 / 2", "#333", ha="right"); lbl(a, -.15, 4.1, "g_m0", GREEN, ha="right", va="center"); a.set(xlim=(-4.5, .1), ylim=(0, 4.5), xticks=[-4, -2, 0], yticks=[0, 2, 4]); a.set_ylabel(T("g_m (mS)")); a.set_xlabel(T("V_GS (V)")); a.set_title(T("g_m falls linearly to 0 at V_P", True), fontsize=10.5, fontweight="bold"); save(f, S, "gm")
@fig
def fetmodel():
    c = Ckt(U=.42); c.w([(0, 0), (8.6, 0)]); c.w([(0, 3), (1.4, 3)]); c.circ((1.4, 3), .06, fc=INK); c.txt((1.6, 3), "open", c="#555", ha="left"); c.src((4.4, 3), (4.4, 0), "g_m V_gs", "l", "i"); c.res((6.8, 3), (6.8, 0), "r_d"); c.w([(4.4, 3), (8.6, 3)]); c.term((0, 3), "G"); c.term((0, 0), "S"); c.term((8.6, 3), "D", "r"); c.term((8.6, 0), "S", "r"); c.dot((4.4, 0), (6.8, 3), (6.8, 0)); c.txt((0, 2.4), "+"); c.txt((0, 1.5), "V_gs"); c.txt((0, .6), "−"); c.txt((4.3, -.7), "Z_i ≈ ∞ (the gate draws no current)", c="#555"); c.save(S, "fetmodel")
@fig
def famps():
    c = Ckt(U=.35, fs=11)
    for i, (n, t) in enumerate((("Common source", "A_v = −g_m (r_d || R_D)\ninverted (180°)"), ("Common gate", "low Z_i ≈ 1/g_m\nin phase"), ("Common drain", "source follower: A_v < 1,\nhigh Z_i, low Z_o"))):
        c.at(i * 9, 0); c.rail(-.35, 1.45, 4.8, "+V_DD"); c.fet((0, 0))
        if i < 2: c.res((.55, 4.8), (.55, 2.6), "R_D"); c.w([(.55, 2.6), (.55, 1)]); c.cap((.55, 1.9), (2.9, 1.9), "C_2"); c.term((2.9, 1.9), "v_o", "t"); c.dot((.55, 1.9))
        else: c.w([(.55, 4.8), (.55, 1)]); c.cap((.55, -1.3), (2.9, -1.3), "C_2"); c.term((2.9, -1.3), "v_o", "t"); c.dot((.55, -1.3))
        if i != 1: c.cap((-3.9, 0), (-1.8, 0), "C_1"); c.w([(-1.8, 0), (-.8, 0)]); c.res((-1.8, 0), (-1.8, -3.4), "R_G", "l"); c.gnd((-1.8, -3.4)); c.dot((-1.8, 0)); c.term((-3.9, 0), "v_i", "t")
        else: c.w([(-.8, 0), (-1.5, 0)]); c.gnd((-1.5, 0)); c.cap((-3.4, -1.3), (.55, -1.3), "C_1", "b"); c.term((-3.4, -1.3), "v_i", "t"); c.dot((.55, -1.3))
        c.w([(.55, -1), (.55, -1.3)]); c.res((.55, -1.3), (.55, -3.4), "R_S", "l" if i == 0 else "r"); c.gnd((.55, -3.4))
        if i == 0: c.w([(.55, -1.3), (2.1, -1.3)]); c.cap((2.1, -1.3), (2.1, -3.4), "C_S", "r"); c.gnd((2.1, -3.4)); c.dot((.55, -1.3))
        c.txt((-.4, -4.4), n, bold=True, va="top"); c.txt((-.4, -5.1), t, c="#555", fs=10, va="top")
    c.save(S, "famps")

if __name__ == "__main__":
    for n, f in FIGS.items():
        if len(sys.argv) < 2 or n in sys.argv[1:]: f(); shutil.copy(ROOT / f"content/edct/fig/{n}.svg", ROOT / f"reviewers/edct/fig/{n}.svg")
    old = {p.stem for p in (ROOT / "content/edct/fig").glob("*.svg")}; print(len(FIGS), "drawn; not covered:", sorted(old - set(FIGS)))

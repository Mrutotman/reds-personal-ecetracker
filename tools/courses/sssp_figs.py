"""Figures for ECEN 302 Signals, Spectra & Signal Processing. Run: python3 tools/courses/sssp_figs.py [names…]  → content/sssp/fig/*.svg"""
import sys
from ckt import *
S = "sssp"; FIG = {}
def fig(f): FIG[f.__name__] = f; return f
def ax(w=5.2, h=2.8, n=1, m=1, **k): return plt.subplots(m, n, figsize=(w, h), **k)
def clean(a, xt=None, yt=None, xl=None, yl=None, t=None, zero=True):
    xs = [(x, x) if not isinstance(x, tuple) else x for x in (xt or [])]; ys = [(y, y) if not isinstance(y, tuple) else y for y in (yt or [])]
    a.set_xticks([x[0] for x in xs]); a.set_xticklabels([T(str(x[1])) for x in xs]); a.set_yticks([y[0] for y in ys]); a.set_yticklabels([T(str(y[1])) for y in ys])
    if xl: a.set_xlabel(T(xl))
    if yl: a.set_ylabel(T(yl))
    if t: a.set_title(T(t), fontsize=11)
    if zero: a.axhline(0, color="#444", lw=.8)
def stem(a, n, x, c=BLUE, ms=5): a.vlines(n, 0, x, color=c, lw=2); a.plot(n, x, "o", color=c, ms=ms)
def row(c, x, y, names, w=2.7, gap=.8, h=1.2, first=None, last=None, red=()):
    W = w if isinstance(w, (list, tuple)) else [w] * len(names); X = []
    if first: c.txt((x - 1.1, y), first, ha="right"); c.arrow((x - .95, y), (x, y), c=INK, lw=1.4)
    for i, (n, wi) in enumerate(zip(names, W)):
        r = i in red; c.box(x, y - h / 2, wi, h, n, fc=LRED if r else LBLUE, ec=RED if r else BLUE, fs=10.5); X.append(x + wi / 2); x += wi
        if i < len(names) - 1: c.arrow((x, y), (x + gap, y), c=INK, lw=1.4); x += gap
    if last: c.arrow((x, y), (x + .95, y), c=INK, lw=1.4); c.txt((x + 1.1, y), last, ha="left")
    return X
def summ(c, p, r=.35): c.circ(p, r, fc=LYEL, ec=ORANGE); c.txt(p, "+", fs=14)
def gain(c, p, t, d="r", s=.42):
    x, y = p; P_ = {"r": [(x - s, y - s), (x - s, y + s), (x + s, y)], "d": [(x - s, y + s), (x + s, y + s), (x, y - s)], "l": [(x + s, y - s), (x + s, y + s), (x - s, y)]}[d]; c.poly(P_, fc=LBLUE, ec=BLUE)
    c.txt((x + (0 if d in "rl" else s + .1), y + (s + .25 if d in "rl" else .05)), t, ha="center" if d in "rl" else "left", fs=10.5)

@fig
def sysblock(): c = Ckt(U=.42); row(c, 0, 0, ["System"], w=3, h=1.4, first="x(t) or x[n]", last="y(t) or y[n]"); c.save(S, "sysblock")
@fig
def blocks():
    f, A = ax(8.2, 1.9, 4); t = np.linspace(-1, 3, 400)
    A[0].plot([-1, 0, 0, 3], [0, 0, 1, 1], color=BLUE, lw=2.2); clean(A[0], [0], [1], t="step u(t)"); A[1].annotate("", (0, 1.02), (0, 0), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.2)); A[1].set(xlim=(-1, 3)); clean(A[1], [0], [], t="impulse δ(t)"); A[1].text(.15, .9, "area 1")
    A[2].plot(t, np.where(t >= 0, np.exp(-t), 0), color=BLUE, lw=2.2); clean(A[2], [0], [1], t="exponential"); n = np.arange(-1, 8); stem(A[3], n, np.where(n >= 0, .7 ** np.maximum(n, 0), 0)); clean(A[3], [0, 4], [1], t="discrete, 0.7ⁿ")
    for a in A: a.set_ylim(-.08, 1.2)
    f.tight_layout(w_pad=1.6); save(f, S, "blocks")
@fig
def shift():
    f, A = ax(8.2, 1.7, 4); P_ = ([0, 0, 1, 2, 2], [0, 1, 1, .4, 0])
    for a, fn, t in zip(A, (lambda x: x, lambda x: x + 2, lambda x: x / 2, lambda x: -x), ("x(t)", "x(t − 2): delayed", "x(2t): compressed", "x(−t): flipped")): X = [fn(x) for x in P_[0]]; a.fill(X, P_[1], color=LBLUE); a.plot(X, P_[1], color=BLUE, lw=2.2); a.set(xlim=(-2.5, 4.5), ylim=(0, 1.2)); clean(a, [-2, 0, 2, 4], [], t=t); a.axvline(0, color=GREY, lw=.7, ls=":")
    f.tight_layout(w_pad=1.2); save(f, S, "shift")
@fig
def square():
    f, a = ax(5.6, 2.7); t = np.linspace(0, 2, 1500); a.plot(t, np.where(t % 1 < .5, 1, -1), color=GREY, lw=1.4)
    for K, c_, l in ((1, GREEN, "1st only"), (5, ORANGE, "up to 5th"), (21, BLUE, "up to 21st")): a.plot(t, 4 / np.pi * sum(np.sin(2 * np.pi * k * t) / k for k in range(1, K + 1, 2)), color=c_, lw=1.7, label=l)
    a.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(.5, 1), fontsize=10); clean(a, [(0, "0"), (.5, "T_0/2"), (1, "T_0"), (1.5, "3T_0/2"), (2, "2T_0")], [-1, 1]); save(f, S, "square")
@fig
def lines():
    f, a = ax(5.6, 2.6); k = np.arange(-12, 13); d = .2; x = np.linspace(-12.5, 12.5, 600); a.plot(x, d * np.sinc(x * d), "--", color=GREY, lw=1.3); stem(a, k, d * np.sinc(k * d), ms=4); clean(a, [-10, -5, 0, 5, 10], [(0, "0"), (.2, "Ad")], "harmonic number k", "c_k"); save(f, S, "lines")
@fig
def pair():
    f, A = ax(7.4, 3.6, 2, 2); w = np.linspace(-14, 14, 700)
    for r, T0 in enumerate((1, 2)): a, b = A[r]; a.fill([-T0 / 2, -T0 / 2, T0 / 2, T0 / 2], [0, 1, 1, 0], color=LBLUE); a.plot([-2, -T0 / 2, -T0 / 2, T0 / 2, T0 / 2, 2], [0, 0, 1, 1, 0, 0], color=BLUE, lw=2.2); a.set(ylim=(0, 1.25)); clean(a, [(-T0 / 2, f"−{T0/2:g}"), 0, (T0 / 2, f"{T0/2:g}")], [1], "t", t="pulse" if r == 0 else "twice as long"); b.plot(w, T0 * np.sinc(w * T0 / 2 / np.pi), color=RED, lw=2.1); b.set(ylim=(-.5, 2.1)); clean(b, [(-2 * np.pi / T0, "−2π" if T0 == 1 else "−π"), 0, (2 * np.pi / T0, "2π" if T0 == 1 else "π")], [T0], "ω", t="spectrum" if r == 0 else "half as wide, twice as tall")
    f.tight_layout(w_pad=2, h_pad=1); save(f, S, "pair")
@fig
def rcbode():
    f, A = ax(7.2, 2.6, 2); w = np.logspace(-2, 2, 300); H = 1 / (1 + 1j * w); L = [(.01, "0.01"), (.1, "0.1"), (1, "1"), (10, "10"), (100, "100")]
    A[0].semilogx(w, 20 * np.log10(abs(H)), color=BLUE, lw=2.2); A[0].plot(1, -3.01, "o", color=RED); A[0].text(1.5, -4, "−3 dB", color=RED); A[1].semilogx(w, np.degrees(np.angle(H)), color=BLUE, lw=2.2); A[1].plot(1, -45, "o", color=RED); A[1].text(1.5, -43, "−45°", color=RED)
    for a, y, t in zip(A, ([-40, -20, 0], [-90, -45, 0]), ("gain (dB)", "phase (degrees)")): a.grid(True, color="#e3e7ec"); a.minorticks_off(); clean(a, L, y, "ω/ω_c", t, zero=False)
    f.tight_layout(w_pad=2); save(f, S, "rcbode")
@fig
def chain(): c = Ckt(U=.36, fs=11); row(c, 0, 0, ["anti-alias\nlow-pass", "sample\nand hold", "quantizer\nand coder", "processor", "DAC\n(hold)", "low-pass"], w=2.7, gap=.7, h=1.5, first="x_a(t)", last="y_a(t)", red=(3,)); c.w([(3.4, -1), (3.4, -1.3), (9.5, -1.3), (9.5, -1)], lw=1.2); c.txt((6.45, -1.75), "ADC"); c.save(S, "chain")
@fig
def copies():
    f, A = ax(6, 3.3, 1, 2)
    for a, ws, t in zip(A, (2.6, 1.6), ("ω_s > 2ω_M: copies apart, signal can be recovered", "ω_s < 2ω_M: copies overlap, aliasing")):
        for k in range(-2, 3):
            X = [k * ws - 1, k * ws, k * ws + 1]; a.fill(X, [0, 1, 0], color=LBLUE if k else LYEL, alpha=.85); a.plot(X, [0, 1, 0], color=BLUE if k else ORANGE, lw=1.9)
            if ws < 2 and k < 2: m = k * ws + ws / 2; a.fill([m - .2, m, m + .2], [0, .2, 0], color=RED)
        a.set(xlim=(-4, 4), ylim=(0, 1.2)); clean(a, [(-ws, "−ω_s"), (-1, "−ω_M"), (0, 0), (1, "ω_M"), (ws, "ω_s")] if ws > 2 else [(-ws, "−ω_s"), (0, 0), (ws, "ω_s")], [], t=t)
    f.tight_layout(h_pad=1.2); save(f, S, "copies")
@fig
def alias():
    f, a = ax(5.6, 2.7); t = np.linspace(0, .8, 900); n = np.arange(0, .81, .1); a.plot(t, np.cos(18 * np.pi * t), color=GREY, lw=1.2, label="9 Hz"); a.plot(t, np.cos(2 * np.pi * t), color=BLUE, lw=2.2, label="1 Hz (alias)"); a.plot(n, np.cos(2 * np.pi * n), "o", color=RED, ms=6, label="samples"); a.legend(frameon=False, ncol=3, loc="lower center", bbox_to_anchor=(.5, 1), fontsize=10); clean(a, [0, .2, .4, .6, .8], [-1, 0, 1], "time (s)"); save(f, S, "alias")
@fig
def stems():
    f, A = ax(8, 1.8, 4); n = np.arange(-1, 4); x = np.array([0, 2, -1, 3, 0]); L = ["x[n]", "2δ[n]", "(−δ[n − 1])", "3δ[n − 2]"]
    for i, a in enumerate(A): y = x if i == 0 else np.where(n == i - 1, x, 0); stem(a, n, y, BLUE if i == 0 else ORANGE); a.set(ylim=(-1.6, 3.6), xlim=(-1.5, 3.5)); clean(a, [0, 1, 2, 3], [], t=("" if i == 0 else "= " if i == 1 else "+ ") + L[i])
    f.tight_layout(w_pad=1); save(f, S, "stems")
@fig
def connect():
    c = Ckt(U=.36); row(c, 0, 0, ["h_1", "h_2"], w=1.8, first="x", last="y"); c.txt((2.2, -2.2), "Cascade: h = h_1 * h_2")
    c.at(9.2, 0); c.txt((-1.2, 0), "x"); c.w([(-.9, 0), (0, 0)]); c.dot((0, 0)); [(c.w([(0, 0), (0, y)]), c.arrow((0, y), (.7, y), c=INK, lw=1.4), c.box(.7, y - .55, 1.8, 1.1, n, fs=10.5), c.w([(2.5, y), (3.6, y)]), c.arrow((3.6, y), (3.6, .35 if y > 0 else -.35), c=INK, lw=1.4)) for y, n in ((.9, "h_1"), (-.9, "h_2"))]; summ(c, (3.6, 0)); c.arrow((3.95, 0), (4.9, 0), c=INK, lw=1.4); c.txt((5.15, 0), "y"); c.txt((2, -2.2), "Parallel: h = h_1 + h_2")
    c.at(18, 0); c.txt((-1.2, 0), "x"); c.arrow((-.9, 0), (0, 0), c=INK, lw=1.4); summ(c, (.35, 0)); c.arrow((.7, 0), (1.5, 0), c=INK, lw=1.4); c.box(1.5, -.55, 1.8, 1.1, "G", fs=10.5); c.arrow((3.3, 0), (5, 0), c=INK, lw=1.4); c.txt((5.25, 0), "y"); c.dot((4.1, 0)); c.w([(4.1, 0), (4.1, -1.3), (3.3, -1.3)]); c.box(1.5, -1.85, 1.8, 1.1, "F", fc=LRED, ec=RED, fs=10.5); c.w([(1.5, -1.3), (.35, -1.3)]); c.arrow((.35, -1.3), (.35, -.35), c=INK, lw=1.4); c.txt((.65, -.62), "−"); c.txt((2, -2.6), "Feedback: H = G / (1 + GF)"); c.save(S, "connect")
@fig
def dtft():
    f, a = ax(5.4, 2.5); w = np.linspace(-2 * np.pi, 2 * np.pi, 900); a.plot(w, 1 / abs(1 - .8 * np.exp(-1j * w)), color=BLUE, lw=2.2); a.axvspan(-np.pi, np.pi, color=LYEL, alpha=.6); a.text(0, 5.35, "one period", ha="center", color="#555"); clean(a, [(-2 * np.pi, "−2π"), (-np.pi, "−π"), (0, 0), (np.pi, "π"), (2 * np.pi, "2π")], [(.556, "0.56"), 5], "Ω (rad/sample)"); a.set_ylim(0, 6); save(f, S, "dtft")
@fig
def convdt():
    f, A = ax(8, 1.9, 4); n = np.arange(0, 5)
    for a, y, t, c_ in zip(A, ([1, 2, 3, 0, 0], [1, 2, 3, 0, 0], [0, 1, 2, 3, 0], [1, 3, 5, 3, 0]), ("x[n]", "h[0] · x[n]", "h[1] · x[n − 1]", "sum = y[n]"), (GREY, ORANGE, ORANGE, BLUE)):
        stem(a, n, np.array(y), c_); a.set(ylim=(0, 6)); clean(a, [0, 1, 2, 3], [], t=t); [a.text(i, v + .35, str(v), ha="center", fontsize=10) for i, v in enumerate(y) if v]
    f.tight_layout(w_pad=1); save(f, S, "convdt")
@fig
def flip():
    f, A = ax(8, 1.9, 4); t = np.linspace(-3, 4, 800); h = lambda x: np.where(x >= 0, np.exp(-np.maximum(x, 0)), 0); u = (t >= 0) * 1.0
    for a, s, tt in zip(A[:3], (None, -1.2, 2), ("x(τ) and h(τ)", "t < 0: no overlap", "t > 0: overlap")):
        a.plot(t, u, color=GREY, lw=1.6)
        if s is None: a.plot(t, h(t), color=BLUE, lw=2.2); clean(a, [0], [], "τ", t=tt)
        else:
            a.plot(t, h(s - t), color=BLUE, lw=2.2); clean(a, [0, (s, "t")], [], "τ", t=tt)
            if s > 0: a.fill_between(t, 0, h(s - t) * u, color=LYEL)
        a.set_ylim(0, 1.25)
    a = A[3]; a.plot(t, np.where(t > 0, 1 - np.exp(-np.maximum(t, 0)), 0), color=RED, lw=2.2); clean(a, [0], [1], "t", t="y(t)"); a.set_ylim(0, 1.25); f.tight_layout(w_pad=1); save(f, S, "flip")
@fig
def corr():
    f, A = ax(6.4, 3.8, 1, 3); r = np.random.default_rng(5); N = 160; p = np.zeros(N); p[10:30] = np.sin(np.arange(20) * .9) * np.hanning(20) * 1.4; y = np.roll(p, 60) * .8 + r.normal(0, .16, N); c_ = [np.dot(p[:N - k], y[k:]) for k in range(110)]
    A[0].plot(p, color=BLUE, lw=1.7); clean(A[0], t="sent x[n]"); A[1].plot(y, color=GREY, lw=1.2); clean(A[1], t="received y[n]: weak, delayed and noisy"); A[2].plot(c_, color=RED, lw=1.7); k = int(np.argmax(c_)); A[2].plot(k, c_[k], "o", color=INK); A[2].text(k + 4, c_[k] * .82, f"peak at lag {k}"); clean(A[2], [0, 60, 100], [], "lag k", t="cross-correlation"); f.tight_layout(h_pad=.8); save(f, S, "corr")
@fig
def doa():
    c = Ckt(U=.4)
    for x in (0, 5): c.circ((x, 0), .3, fc=LYEL, ec=ORANGE); c.w([(x, -.3), (x, -1)])
    c.txt((0, -1.35), "mic 1"); c.txt((5, -1.35), "mic 2"); th = math.radians(35); u = (math.sin(th), math.cos(th))
    for x in (0, 5): c.arrow((x + 4.2 * u[0], 4.2 * u[1]), (x + .38 * u[0], .38 * u[1]))
    c.line([(0, 0), (5 * math.sin(th) * u[0], 5 * math.sin(th) * u[1])], c=RED, lw=3); q = (5 * math.sin(th) * u[0], 5 * math.sin(th) * u[1]); c.line([q, (5, 0)], ls="--", c=GREY); c.txt((.1, 1.7), "extra path\nv τ_d", c=RED, ha="right"); c.line([(5, 0), (5, 3.3)], ls="--", c=GREY); t = np.linspace(90, 55, 20); c.line([(5 + 2.2 * math.cos(math.radians(a)), 2.2 * math.sin(math.radians(a))) for a in t], lw=1.3); c.txt((5.75, 2.65), "θ"); c.arrow((0, -1.9), (5, -1.9), c=INK, both=True, lw=1.2, t="d_s", side="b"); c.txt((6.6, 3.85), "sound", c=BLUE, ha="right"); c.save(S, "doa")
@fig
def roc():
    f, A = ax(7.6, 2.6, 3); th = np.linspace(0, 2 * np.pi, 200)
    for a, t, lo, hi, ps in zip(A, ("Right-sided: |z| > |a|", "Left-sided: |z| < |b|", "Two-sided: ring"), (.5, 0, .5), (2.2, 1.6, 1.6), ((.5,), (1.6,), (.5, 1.6))):
        a.add_patch(P.Circle((0, 0), hi, fc=LBLUE, ec="none")); a.add_patch(P.Circle((0, 0), lo, fc="white", ec="none")) if lo else None; [a.plot(p * np.cos(th), p * np.sin(th), "--", color=BLUE, lw=1.2) for p in ps]; a.plot(np.cos(th), np.sin(th), color=GREY, lw=1.3); [a.plot(p, 0, "x", color=RED, ms=9, mew=2.4) for p in ps]; a.axhline(0, color="#444", lw=.6); a.axvline(0, color="#444", lw=.6); a.set(xlim=(-2.2, 2.2), ylim=(-2.2, 2.2), aspect="equal"); a.axis("off"); a.set_title(t, fontsize=11)
    f.text(.5, .0, "shaded: region of convergence     gray circle: unit circle     ×: pole", ha="center", color="#555", fontsize=10); save(f, S, "roc")
@fig
def polepos():
    f, A = ax(8.2, 3.4, 4, 2); n = np.arange(0, 14); L = [("pole 0.7: decays", .7 ** n), ("pole −0.7: alternates", (-.7) ** n), ("pair at 0.85∠45°: rings", .85 ** n * np.cos(n * np.pi / 4)), ("pole 1: constant", 1.0 ** n), ("pair on the circle", np.cos(n * np.pi / 4)), ("pole 1.15: grows", 1.15 ** n / 6), ("pair outside: grows", 1.15 ** n * np.cos(n * np.pi / 4) / 6)]
    a = A[0, 0]; th = np.linspace(0, 2 * np.pi, 200); a.plot(np.cos(th), np.sin(th), color=GREY); [a.plot(z.real, z.imag, "x", color=RED, ms=6, mew=1.8) for z in (.7, -.7, .85 * np.exp(.785j), .85 * np.exp(-.785j), 1, np.exp(.785j), np.exp(-.785j), 1.15)]; a.set(aspect="equal", xlim=(-1.35, 1.35), ylim=(-1.35, 1.35)); a.axhline(0, color="#444", lw=.6); a.axvline(0, color="#444", lw=.6); a.axis("off"); a.set_title("pole positions", fontsize=10.5)
    for a, (t, y) in zip(A.flat[1:], L): stem(a, n, y, BLUE if "grow" not in t else RED, ms=3); clean(a); a.set_ylim(-1.25, 1.25); a.set_title(t, fontsize=10.5)
    f.tight_layout(w_pad=1, h_pad=1.2); save(f, S, "polepos")
@fig
def circ():
    c = Ckt(U=.42)
    for i, (v, t) in enumerate((("1234", "x[n]"), ("4123", "x[(n − 1) mod 4]"))):
        c.at(i * 6.4, 0); c.circ((0, 0), 1.5, ec=GREY)
        for k, s in enumerate(v): a = math.radians(-90 * k); p = (1.5 * math.cos(a), 1.5 * math.sin(a)); c.circ(p, .4, fc=LYEL if s == "4" else LBLUE, ec=ORANGE if s == "4" else BLUE); c.txt(p, s, bold=True); c.txt((p[0] * 1.55, p[1] * 1.5), f"n={k}", c="#555", fs=10)
        c.txt((0, -3), t)
    c.at(0, 0); c.arrow((2.55, .9), (3.85, .9)); c.txt((3.2, 1.35), "shift by 1", c=BLUE); c.save(S, "circ")
@fig
def butterfly():
    c = Ckt(U=.4); c.txt((0, 2), "a", ha="right"); c.txt((0, 0), "b", ha="right"); c.w([(.2, 2), (3.4, 2)]); c.w([(.2, 0), (3.4, 0)]); c.line([(1.5, 2), (3, 0)]); c.line([(1.5, 0), (3, 2)]); c.dot((1.5, 2), (1.5, 0), (3, 2), (3, 0)); c.txt((.85, -.4), "W^k".replace("^k", "ᵏ"), c=RED); c.txt((3.2, -.4), "−1", c=RED); c.txt((3.6, 2), "a + Wᵏ b", ha="left"); c.txt((3.6, 0), "a − Wᵏ b", ha="left"); c.txt((2.4, -1.5), "One butterfly", bold=True)
    c.at(9, -.6); Y = [3, 2, 1, 0]
    for y, i, o in zip(Y, (0, 2, 1, 3), range(4)): c.txt((-.2, y), f"x[{i}]", ha="right"); c.w([(0, y), (6, y)]); c.txt((6.2, y), f"X[{o}]", ha="left")
    for p, q in ((3, 2), (1, 0)): c.line([(1, p), (2.2, q)]); c.line([(1, q), (2.2, p)]); c.dot((1, p), (1, q), (2.2, p), (2.2, q))
    for p, q in ((3, 1), (2, 0)): c.line([(3.6, p), (5.2, q)]); c.line([(3.6, q), (5.2, p)]); c.dot((3.6, p), (3.6, q), (5.2, p), (5.2, q))
    c.txt((2.95, 1.28), "1", c=RED); c.txt((2.95, .28), "−j", c=RED); c.txt((3, -.9), "4-point FFT: bit-reversed input", bold=True); c.save(S, "butterfly")
@fig
def leak():
    f, A = ax(8, 2.3, 3); N = 64; n = np.arange(N); k = np.arange(33)
    for a, fr, w, t in zip(A, (8, 8.5, 8.5), (np.ones(N), np.ones(N), .5 - .5 * np.cos(2 * np.pi * n / N)), ("8 cycles: on a bin", "8.5 cycles: leakage", "8.5 cycles, Hann window")): X = 20 * np.log10(abs(np.fft.rfft(np.cos(2 * np.pi * fr * n / N) * w)) / w.sum() * 2 + 1e-9); X = np.maximum(X, -80); a.vlines(k, -80, X, color=BLUE, lw=2); clean(a, [0, 8, 16, 32], [-80, -40, 0], "bin k", t=t, zero=False); a.set_ylim(-80, 5)
    A[0].set_ylabel("dB"); f.tight_layout(w_pad=1.2); save(f, S, "leak")
@fig
def spec():
    f, a = ax(5.4, 3); a.fill([0, 1, 1, 0], [1.08, 1.08, 1.25, 1.25], color=LRED); a.fill([0, 1, 1, 0], [0, 0, .92, .92], color=LRED); a.fill([1.7, 3.14, 3.14, 1.7], [.1, .1, 1.25, 1.25], color=LRED); w = np.linspace(0, np.pi, 400); H = np.where(w < 1, 1 + .06 * np.cos(9 * w), 0); m = (w >= 1) & (w < 1.7); H[m] = np.interp(w[m], [1, 1.35, 1.7], [.945, .5, .08]); q = w >= 1.7; H[q] = .08 * abs(np.cos(6 * (w[q] - 1.7))); a.plot(w, H, color=BLUE, lw=2.2); a.text(.5, .45, "passband", ha="center"); a.text(1.35, 1.12, "transition", ha="center", fontsize=10); a.text(2.45, .55, "stopband", ha="center"); clean(a, [(0, 0), (1, "Ω_p"), (1.7, "Ω_s"), (3.14, "π")], [(.1, "δ_s"), (.92, "1−δ_p"), (1.08, "1+δ_p")], yl="gain", zero=False); a.set(xlim=(0, 3.14), ylim=(0, 1.25)); save(f, S, "spec")
@fig
def winfir():
    f, a = ax(5.6, 2.8); n = np.arange(31); h = .4 * np.sinc(.4 * (n - 15)); W = np.linspace(0, 1, 1200)
    for w, c_, l in ((np.ones(31), GREY, "rectangular"), (np.hamming(31), BLUE, "Hamming")): H = abs(np.exp(-1j * np.pi * np.outer(W, n)) @ (h * w)); a.plot(W, np.maximum(20 * np.log10(H + 1e-9), -80), color=c_, lw=1.8, label=l)
    a.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(.5, 1)); clean(a, [0, .2, (.4, "0.4"), .6, .8, 1], [-80, -60, -40, -20, 0], "Ω/π", "gain (dB)", zero=False); a.grid(True, color="#e8ebee"); a.set(xlim=(0, 1), ylim=(-80, 5)); save(f, S, "winfir")
@fig
def firform():
    c = Ckt(U=.42); c.txt((-1.1, 3), "x[n]", ha="right"); c.arrow((-1, 3), (0, 3), c=INK, lw=1.4); c.dot((0, 3)); X = [0, 3, 6, 9]
    for i, x in enumerate(X):
        if i < 3: c.arrow((x, 3), (x + .95, 3), c=INK, lw=1.4); c.box(x + .95, 2.5, 1.1, 1, "z⁻¹", fs=11); c.w([(x + 2.05, 3), (x + 3, 3)]); c.dot((x + 3, 3)) if i < 2 else None
        c.w([(x, 3), (x, 2.1)]); gain(c, (x, 1.7), f"b_{i}", "d"); 
        if i: c.arrow((x, 1.28), (x, .35), c=INK, lw=1.4); summ(c, (x, 0)); c.arrow((X[i - 1] + (.35 if i > 1 else 0), 0), (x - .35, 0), c=INK, lw=1.4)
        else: c.w([(0, 1.28), (0, 0)])
    c.arrow((9.35, 0), (10.4, 0), c=INK, lw=1.4); c.txt((10.55, 0), "y[n]", ha="left"); c.save(S, "firform")
@fig
def butter():
    f, a = ax(5.2, 2.8); w = np.linspace(0, 3, 500)
    for N, c_ in ((1, GREY), (2, GREEN), (4, ORANGE), (8, BLUE)): a.plot(w, 1 / np.sqrt(1 + w ** (2 * N)), color=c_, lw=2, label=f"N = {N}")
    a.plot(1, .7071, "o", color=RED, zorder=5); a.text(1.08, .74, "−3 dB for every N", color=RED); a.legend(frameon=False); clean(a, [0, (1, "Ω_c"), (2, "2Ω_c"), (3, "3Ω_c")], [0, (.707, "0.707"), 1], yl="gain"); a.set(xlim=(0, 3), ylim=(0, 1.1)); save(f, S, "butter")
@fig
def bpoles():
    f, A = ax(5.6, 2.7, 2); th = np.linspace(0, 2 * np.pi, 200)
    for a, N in zip(A, (3, 4)):
        a.axvspan(-1.5, 0, color=LYEL, alpha=.6); a.plot(np.cos(th), np.sin(th), "--", color=GREY); [a.plot(np.cos(t), np.sin(t), "x", color=RED, ms=10, mew=2.5) for t in (np.pi * (2 * k + N - 1) / (2 * N) for k in range(1, N + 1))]; a.axhline(0, color="#444", lw=.8); a.axvline(0, color="#444", lw=.8); a.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal"); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]; a.set_title(f"N = {N}: {180//N}° apart", fontsize=11); a.text(1.38, .08, "σ", ha="right"); a.text(.07, 1.25, "jω")
    save(f, S, "bpoles")
@fig
def df2():
    c = Ckt(U=.42); c.txt((-1.1, 4), "x[n]", ha="right"); c.arrow((-1, 4), (-.35, 4), c=INK, lw=1.4); summ(c, (0, 4)); c.arrow((.35, 4), (5.6 - .42, 4), c=INK, lw=1.4); c.dot((3, 4)); c.txt((3, 4.4), "w[n]"); gain(c, (5.6, 4), "b_0"); c.arrow((6.02, 4), (8.65, 4), c=INK, lw=1.4); summ(c, (9, 4)); c.arrow((9.35, 4), (10.4, 4), c=INK, lw=1.4); c.txt((10.55, 4), "y[n]", ha="left"); c.w([(3, 4), (3, 3.5)])
    for i, y in ((1, 2), (2, 0)): c.box(2.45, y + .55, 1.1, .95, "z⁻¹", fs=11); c.w([(3, y + .55), (3, y)]); c.dot((3, y)); (c.w([(3, y), (3, y - .5)]) if i == 1 else None); c.arrow((3, y), (1.92, y), c=INK, lw=1.4); gain(c, (1.5, y), f"−a_{i}", "l"); c.arrow((3, y), (5.18, y), c=INK, lw=1.4); gain(c, (5.6, y), f"b_{i}"); c.w([(1.08, y), (0, y)]); c.w([(6.02, y), (9, y)])
    c.w([(0, 0), (0, 2)]); c.arrow((0, 2), (0, 3.65), c=INK, lw=1.4); c.w([(9, 0), (9, 2)]); c.arrow((9, 2), (9, 3.65), c=INK, lw=1.4); c.dot((0, 2), (9, 2)); c.save(S, "df2")
@fig
def gauss3():
    f, a = ax(5.4, 2.7); x = np.linspace(-3.8, 3.8, 600); y = np.exp(-x ** 2 / 2)
    for k, c_ in ((3, "#eef4fc"), (2, LBLUE), (1, "#a9c4e8")): m = abs(x) <= k; a.fill_between(x[m], y[m], color=c_)
    a.plot(x, y, color=BLUE, lw=2.2); [(a.annotate("", (-k, h), (k, h), arrowprops=dict(arrowstyle="<->", color=INK, lw=1)), a.text(0, h, t, ha="center", va="center", fontsize=9.5, bbox=dict(fc="white", ec="none", pad=1.5))) for k, h, t in ((1, .5, "68.3%"), (2, .11, "95.4%"), (3, -.1, "99.7%"))]; clean(a, [(-3, "−3σ"), (-2, "−2σ"), (-1, "−σ"), (0, "μ"), (1, "σ"), (2, "2σ"), (3, "3σ")], []); a.set_ylim(-.16, 1.08); a.spines["left"].set_visible(False); save(f, S, "gauss3")
@fig
def white():
    f, A = ax(8, 1.9, 3); x = np.linspace(-4, 4, 400); H = 1 / (1 + x ** 2)
    for a, y, t, c_ in zip(A, (np.ones_like(x), H, H), ("S_X = N_0/2 (white)", "× |H(f)|²", "= S_Y (coloured)"), (GREY, BLUE, RED)): a.fill_between(x, y, color=c_, alpha=.22); a.plot(x, y, color=c_, lw=2.2); a.set(ylim=(0, 1.3)); clean(a, [0], [], "f", t=t)
    f.tight_layout(w_pad=1.5); save(f, S, "white")
@fig
def welch():
    f, A = ax(7.4, 2.5, 2); r = np.random.default_rng(3); N = 8192; w = r.normal(size=N); y = np.zeros(N)
    for n in range(2, N): y[n] = w[n] + 1.2 * y[n - 1] - .8 * y[n - 2]
    A[0].semilogy(np.linspace(0, 500, 1025), abs(np.fft.rfft(y[:2048])) ** 2 / 2048, color=GREY, lw=.7); L = 256; win = np.hanning(L); Pw = np.mean([abs(np.fft.rfft(y[i:i + L] * win)) ** 2 for i in range(0, N - L, 128)], axis=0) / (win ** 2).sum(); A[1].semilogy(np.linspace(0, 500, 129), Pw, color=BLUE, lw=2)
    for a, t in zip(A, ("One periodogram: ragged", "Welch average: smooth")): a.set_ylim(1e-3, 1e3); a.minorticks_off(); a.set_xticks([0, 250, 500]); a.set_yticks([1e-2, 1, 1e2]); a.set_yticklabels(["0.01", "1", "100"]); a.set_xlabel("f (Hz)"); a.set_title(t, fontsize=11)
    A[0].set_ylabel("PSD"); f.tight_layout(w_pad=2); save(f, S, "welch")
@fig
def comb():
    f, a = ax(5.4, 2.5); w = np.linspace(0, np.pi, 900); a.plot(w, abs(1 + .5 * np.exp(-8j * w)), color=BLUE, lw=2.2); a.axhline(1.5, ls="--", color=RED, lw=1); a.axhline(.5, ls="--", color=GREEN, lw=1); clean(a, [(0, 0), (np.pi / 4, "2π/D"), (np.pi / 2, "π/2"), (np.pi, "π")], [(.5, "1 − a"), 1, (1.5, "1 + a")], "Ω", "gain", zero=False); a.set(xlim=(0, np.pi), ylim=(0, 1.75)); save(f, S, "comb")
@fig
def constel():
    f, A = ax(7, 2.6, 3)
    for a, p, t in zip(A, ([(-1, 0), (1, 0)], [(i, q) for i in (-.7, .7) for q in (-.7, .7)], [(i / 3, q / 3) for i in (-3, -1, 1, 3) for q in (-3, -1, 1, 3)]), ("BPSK: 1 bit", "QPSK: 2 bits", "16-QAM: 4 bits")): a.axhline(0, color="#444", lw=.8); a.axvline(0, color="#444", lw=.8); a.plot(*zip(*p), "o", color=BLUE, ms=7); a.set(xlim=(-1.4, 1.4), ylim=(-1.4, 1.4), aspect="equal"); a.axis("off"); a.set_title(t, fontsize=11); a.text(1.38, .09, "I", ha="right"); a.text(.08, 1.25, "Q")
    save(f, S, "constel")

if __name__ == "__main__":
    for n in sys.argv[1:] or FIG: FIG[n]()
    print(len(FIG), "figures")

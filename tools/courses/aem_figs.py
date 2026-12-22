"""Graphs for the AEM lessons → content/aem/fig/*.svg.   python3 tools/courses/aem_figs.py"""
import math
import numpy as np
from figs import save as _save, axes, blank, arrow, plt, P, BLUE, RED, GREEN, ORANGE, GREY, INK

save = lambda fig, name: _save(fig, "aem", name)
def zero(ax, x=True, y=True):
    if x: ax.axhline(0, color="#888", lw=0.8, zorder=0)
    if y: ax.axvline(0, color="#888", lw=0.8, zorder=0)
def stem(ax, n, x, c=BLUE, ms=4.5, label=None):
    ax.vlines(n, 0, x, color=c, lw=1.4); ax.plot(n, x, "o", color=c, ms=ms, label=label)
def circle(ax, r=1, **k): ax.add_patch(P.Circle((0, 0), r, fill=False, **{"color": INK, "lw": 1.3, **k}))
def cross(ax, z, c=RED, ms=8): ax.plot(np.real(z), np.imag(z), "x", color=c, ms=ms, mew=2)
leg = dict(fontsize=8, frameon=False)


def m1():
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
    ax = axs[0]; ax.set_aspect("equal"); zero(ax); arrow(ax, 0, 0, 3, 2, BLUE); arrow(ax, 0, 0, 3, -2, GREY)
    ax.plot([3, 3], [0, 2], ":", color=INK); ax.text(3.15, 2.05, "$z=x+jy$", color=BLUE); ax.text(3.15, -2.2, r"$\bar z=x-jy$", color="#666")
    ax.text(1.2, 1.15, "$r$", color=BLUE); ax.text(1.5, -0.42, "$x$"); ax.text(3.1, 0.9, "$y$"); ax.add_patch(P.Arc((0, 0), 1.7, 1.7, theta1=0, theta2=33.7, color=RED)); ax.text(0.95, 0.2, r"$\theta$", color=RED)
    ax.set_xlim(-0.6, 5); ax.set_ylim(-2.7, 2.7); ax.set_xlabel("Re"); ax.set_ylabel("Im"); ax.set_title("polar and rectangular form", fontsize=10)
    ax = axs[1]; ax.set_aspect("equal"); zero(ax); circle(ax, 2, ls="--", color=GREY)
    for d, l in [(30, r"$\sqrt{3}+j$"), (150, r"$-\sqrt{3}+j$"), (270, "$-2j$")]:
        a = math.radians(d); x, y = 2 * math.cos(a), 2 * math.sin(a); arrow(ax, 0, 0, x, y, RED); ax.text(x * 1.42, y * 1.2 + (0.35 if y > 0 else 0), l, ha="center", va="center", fontsize=10)
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3, 2.7); ax.set_xlabel("Re"); ax.set_title("cube roots of $8j$: 120° apart", fontsize=10); fig.tight_layout(); save(fig, "argand")

    fig, axs = plt.subplots(1, 3, figsize=(8.6, 2.6)); n = np.arange(1, 21)
    for ax, t, s, lim, c in [(axs[0], r"$\sum (1/2)^n$: converges to 1", np.cumsum(0.5 ** n), 1, GREEN), (axs[1], r"$\sum (-1)^{n+1}/n$: converges to $\ln 2$", np.cumsum((-1.0) ** (n + 1) / n), math.log(2), BLUE),
                             (axs[2], r"$\sum 1/n$: keeps growing", np.cumsum(1 / n), None, RED)]:
        ax.plot(n, s, "o-", ms=3, lw=0.9, color=c); ax.set_title(t, fontsize=9); ax.set_xlabel("$N$"); ax.set_ylim(0, None)
        if lim: ax.axhline(lim, ls="--", color=GREY, lw=1)
    axs[0].set_ylabel("partial sum $s_N$"); fig.tight_layout(); save(fig, "partial_sums")

    fig, ax = axes(4.4, 2.8); x = np.linspace(0.9, 8, 200); ax.plot(x, 1 / x ** 1.2, color=BLUE, lw=2)
    for k in range(2, 9): ax.add_patch(P.Rectangle((k - 1, 0), 1, 1 / k ** 1.2, fc="#c9dcf2", ec=BLUE, lw=0.7))
    ax.text(2.5, 0.62, "curve $f(x)$, bars $a_n=f(n)$\nfinite area ⇒ finite sum", fontsize=9); ax.set_xlabel("$x$"); ax.set_ylim(0, 1.15); ax.set_xlim(0.8, 8.2); save(fig, "integral_test")

    fig, ax = axes(4.6, 2.7); n = np.arange(1, 13); s = np.cumsum((-1.0) ** (n + 1) / n); ax.plot(n, s, "o-", color=BLUE, ms=4, lw=1); ax.axhline(math.log(2), ls="--", color=RED, lw=1.2)
    ax.text(9.3, 0.55, "$S$", color=RED); ax.annotate("", xy=(4, s[4]), xytext=(4, s[3]), arrowprops=dict(arrowstyle="<->", color=GREEN)); ax.text(4.2, 0.61, "$a_5$", color=GREEN, fontsize=10)
    ax.set_xlabel("$N$"); ax.set_ylabel("$s_N$"); ax.set_title(r"alternating series: $|S-s_N|\leq a_{N+1}$", fontsize=10); save(fig, "alternating")

    fig, ax = axes(4.8, 2.9); x = np.linspace(-7, 7, 400); ax.plot(x, np.sin(x), color=INK, lw=2.4, label=r"$\sin x$"); y = np.zeros_like(x)
    for k, c in zip(range(4), [RED, ORANGE, GREEN, BLUE]):
        y = y + (-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1); ax.plot(x, y, color=c, lw=1.2, label=f"to $x^{2*k+1}$")
    zero(ax); ax.set_ylim(-3, 3); ax.legend(ncol=1, loc="center left", bbox_to_anchor=(1, 0.5), **leg); ax.set_xlabel("$x$"); save(fig, "taylor_sin")

    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.8)); ax = axs[0]; ax.set_aspect("equal"); ax.add_patch(P.Circle((0, 0), 1, fc="#d7ead8", ec=GREEN, lw=1.6)); zero(ax); cross(ax, 1)
    ax.text(0, 0.35, "converges\n$|z-a|<R$", ha="center", fontsize=9); ax.text(0.9, 1.05, "diverges outside", fontsize=9, color=RED); ax.text(1.1, -0.35, "nearest\nsingularity", fontsize=8, color=RED); ax.text(-0.17, -0.2, "$a$"); ax.set_xlim(-1.5, 2.2); ax.set_ylim(-1.3, 1.35); ax.set_xticks([]); ax.set_yticks([]); ax.set_title("complex: disk of convergence", fontsize=9)
    ax = axs[1]; ax.axis("off"); ax.plot([-1.7, 1.7], [0, 0], color=GREY); ax.plot([-1, 1], [0, 0], color=GREEN, lw=4); ax.plot([-1, 1], [0, 0], "o", color=ORANGE, ms=9)
    for xx, t in [(-1, "$a-R$"), (0, "$a$"), (1, "$a+R$")]: ax.text(xx, -0.28, t, ha="center")
    ax.text(0, 0.2, "converges", ha="center", color=GREEN); ax.text(-1, 0.4, "test this\nendpoint", ha="center", fontsize=8, color=ORANGE); ax.text(1, 0.4, "test this\nendpoint", ha="center", fontsize=8, color=ORANGE); ax.set_ylim(-0.8, 0.9); ax.set_title("real: interval of convergence", fontsize=9); save(fig, "convergence_disk")


def m2():
    fig, axs = plt.subplots(1, 3, figsize=(8.2, 2.5)); x = np.linspace(-1, 4, 10)
    for ax, t, l2 in [(axs[0], "unique solution: $\\det A\\neq0$", x - 1), (axs[1], "no solution: parallel", 1.5 - x), (axs[2], "infinitely many: same line", 3 - x)]:
        ax.plot(x, 3 - x, color=BLUE, lw=2); ax.plot(x, l2, color=RED, lw=2, ls="--"); ax.set_title(t, fontsize=9); ax.set_xticks([]); ax.set_yticks([]); zero(ax); ax.set_ylim(-1.5, 4)
    axs[0].plot(2, 1, "o", color=INK); fig.tight_layout(); save(fig, "systems")
    fig, ax = axes(4.4, 3.2); ax.set_aspect("equal"); zero(ax)
    for v, c, l in [((1, 1), BLUE, r"$\mathbf{v}_1=(1,1),\ \lambda=5$"), ((1, -2), GREEN, r"$\mathbf{v}_2=(1,-2),\ \lambda=2$"), ((0, 1), GREY, "not an eigenvector")]:
        w = (4 * v[0] + v[1], 2 * v[0] + 3 * v[1]); arrow(ax, 0, 0, *w, c=c, lw=1.2); arrow(ax, 0, 0, *v, c=c, lw=3); ax.plot([], [], color=c, lw=2, label=l)
    ax.set_xlim(-0.8, 5.6); ax.set_ylim(-4.6, 5.6); ax.legend(loc="center left", bbox_to_anchor=(1, 0.5), **leg); ax.set_title(r"thick $\mathbf{v}$, thin $A\mathbf{v}$", fontsize=10); save(fig, "eigen")


def m3():
    fig, axs = plt.subplots(2, 3, figsize=(8.4, 4.2)); t = np.linspace(0, 6, 400)
    data = [("$s=-1$", np.exp(-t), GREEN), (r"$s=-0.5\pm j4$", np.exp(-0.5 * t) * np.cos(4 * t), GREEN), ("double $s=-1$", t * np.exp(-t), GREEN), (r"$s=\pm j4$", np.cos(4 * t), ORANGE), ("$s=+0.5$", np.exp(0.5 * t), RED), (r"$s=0.3\pm j4$", np.exp(0.3 * t) * np.cos(4 * t), RED)]
    for ax, (l, y, c) in zip(axs.flat, data): ax.plot(t, y, color=c, lw=1.6); zero(ax, y=False); ax.set_title(l, fontsize=10); ax.set_xticks([]); ax.set_yticks([])
    for ax in axs[1]: ax.set_xlabel("$t$")
    fig.tight_layout(); save(fig, "poles_time")
    fig, ax = axes(4.4, 2.7); t = np.linspace(0, 0.3, 200); ax.plot(t, 2 * (1 - np.exp(-20 * t)), color=BLUE, lw=2); ax.axhline(2, ls="--", color=GREY); ax.plot([0.05, 0.05, 0], [0, 1.264, 1.264], ":", color=RED)
    ax.plot(0.05, 1.264, "o", color=RED); ax.text(0.057, 1.1, r"63.2% at $\tau=L/R=0.05$ s", fontsize=9, color=RED); ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$i$ (A)"); ax.set_ylim(0, 2.3); save(fig, "rl_step")
    fig, ax = axes(4.6, 2.4); t = np.linspace(0, 6, 400); ax.plot(t, np.exp(-t), color=GREY, lw=1.6, ls="--", label="$f(t)$"); ax.plot(t, np.where(t >= 2, np.exp(-(t - 2)), 0), color=BLUE, lw=2, label="$f(t-2)u(t-2)$"); ax.set_xticks([0, 2, 4, 6]); ax.set_xlabel("$t$"); ax.legend(**leg); save(fig, "tshift")


def m4():
    fig, ax = axes(5, 2.9); t = np.linspace(-0.4, 2 * np.pi + 0.4, 1600); ax.plot(t, np.sign(np.sin(t)), color=GREY, lw=1.4)
    for N, c in [(1, RED), (5, ORANGE), (25, BLUE)]: ax.plot(t, sum(4 / np.pi * np.sin(k * t) / k for k in range(1, N + 1, 2)), color=c, lw=1.2, label=f"up to $n={N}$")
    ax.annotate("Gibbs overshoot ≈ 9%", xy=(0.13, 1.18), xytext=(0.9, 1.5), fontsize=8, arrowprops=dict(arrowstyle="->")); ax.set_ylim(-1.5, 1.7); ax.set_xlabel("$t$"); ax.legend(loc="center left", bbox_to_anchor=(1, 0.5), **leg); save(fig, "gibbs")
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.4)); n = np.arange(1, 12)
    stem(axs[0], n, np.where(n % 2, 4 / (np.pi * n), 0)); axs[0].set_title("square wave: falls as $1/n$", fontsize=9)
    stem(axs[1], n, np.where(n % 2, 8 / (np.pi * n) ** 2, 0), GREEN); axs[1].set_title("triangle wave: falls as $1/n^2$", fontsize=9)
    for ax in axs: ax.set_xlabel("harmonic $n$"); ax.set_ylim(0, 1.4)
    axs[0].set_ylabel("amplitude $c_n$"); fig.tight_layout(); save(fig, "spectra")
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.5))
    for tau, c in [(1, BLUE), (2, RED)]:
        t = np.linspace(-2, 2, 801); axs[0].plot(t, (abs(t) <= tau / 2) * 1.0, color=c, lw=1.8, label=rf"$\tau={tau}$"); w = np.linspace(-15, 15, 600); axs[1].plot(w, tau * np.sinc(w * tau / 2 / np.pi), color=c, lw=1.8)
    axs[0].legend(**leg); axs[0].set_xlabel("$t$"); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"$F(\omega)$: zeros at $\pm2\pi/\tau$", fontsize=9); axs[0].set_title("pulse $f(t)$", fontsize=9); axs[0].set_ylim(0, 1.35); zero(axs[1]); fig.tight_layout(); save(fig, "rect_sinc")


def m5():
    fig, axs = plt.subplots(1, 3, figsize=(8.2, 2.8)); th = np.linspace(0, 2 * np.pi, 200)
    for ax, t, k in zip(axs, ["causal $a^nu[n]$: $|z|>|a|$", "left-sided $-a^nu[-n-1]$: $|z|<|a|$", "two-sided: a ring"], range(3)):
        ax.set_aspect("equal"); ax.set_facecolor("white")
        if k == 0: ax.add_patch(P.Rectangle((-1.7, -1.7), 3.4, 3.4, fc="#c9dcf2")); ax.add_patch(P.Circle((0, 0), 0.7, fc="white", ec=BLUE, ls="--"))
        if k == 1: ax.add_patch(P.Circle((0, 0), 0.7, fc="#c9dcf2", ec=BLUE, ls="--"))
        if k == 2: ax.add_patch(P.Circle((0, 0), 1.35, fc="#c9dcf2", ec=BLUE, ls="--")); ax.add_patch(P.Circle((0, 0), 0.7, fc="white", ec=BLUE, ls="--")); cross(ax, 1.35)
        circle(ax); zero(ax); cross(ax, 0.7); ax.set_xlim(-1.7, 1.7); ax.set_ylim(-1.7, 1.7); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t, fontsize=8.5)
    fig.tight_layout(); save(fig, "roc")

    fig, axs = plt.subplots(2, 3, figsize=(8.4, 4)); n = np.arange(0, 13)
    for ax, (l, x, c) in zip(axs.flat, [("$z=0.7$: decays", 0.7 ** n, GREEN), ("$z=-0.7$: decays, alternates", (-0.7) ** n, GREEN), (r"$z=0.85e^{\pm j\pi/4}$: damped oscillation", 0.85 ** n * np.cos(np.pi * n / 4), GREEN),
                                        ("$z=1$: constant", 1.0 ** n, ORANGE), (r"$z=e^{\pm j\pi/4}$: sustained", np.cos(np.pi * n / 4), ORANGE), ("$z=1.2$: grows", 1.2 ** n, RED)]):
        stem(ax, n, x, c, 3.5); zero(ax, y=False); ax.set_title(l, fontsize=9); ax.set_xticks([0, 4, 8, 12])
    for ax in axs[1]: ax.set_xlabel("$n$")
    fig.tight_layout(); save(fig, "poles_seq")

    fig, ax = blank(6.2, 2.2); ax.set_xlim(-0.3, 7.6); ax.set_ylim(-1.9, 0.8)      # y[n] = b x[n] + a y[n-1]
    arrow(ax, 0, 0, 1.2, 0); ax.add_patch(P.Polygon([(1.2, .4), (1.2, -.4), (2, 0)], fc="#eaf1fa", ec=BLUE)); ax.text(1.42, 0, "$b$", va="center"); arrow(ax, 2, 0, 3.05, 0); ax.add_patch(P.Circle((3.3, 0), .25, fc="white", ec=INK)); ax.text(3.3, 0, "+", ha="center", va="center", fontsize=14)
    arrow(ax, 3.55, 0, 7, 0); ax.plot([6, 6], [0, -1.4], color=INK, lw=1.6); arrow(ax, 6, -1.4, 5.6, -1.4); ax.add_patch(P.Rectangle((4.7, -1.75), .9, .7, fc="#eaf1fa", ec=BLUE)); ax.text(5.15, -1.4, "$z^{-1}$", ha="center", va="center")
    arrow(ax, 4.7, -1.4, 4.3, -1.4); ax.add_patch(P.Polygon([(4.3, -1.0), (4.3, -1.8), (3.6, -1.4)], fc="#eaf1fa", ec=BLUE)); ax.text(4.1, -1.4, "$a$", ha="center", va="center"); ax.plot([3.6, 3.3], [-1.4, -1.4], color=INK, lw=1.6); arrow(ax, 3.3, -1.4, 3.3, -.27)
    ax.text(0, .2, "$x[n]$"); ax.text(6.5, .2, "$y[n]$"); ax.text(6.1, -1, "$y[n]$", fontsize=9); ax.text(4.3, -.85, "$y[n-1]$", fontsize=9); ax.plot(6, 0, "o", color=INK, ms=4); save(fig, "block_diagram")

    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.6)); n = np.arange(0, 11)
    stem(axs[0], n, 2 - 0.5 ** n); axs[0].axhline(2, ls="--", color=GREY); axs[0].set_title("$y[n]-0.5y[n-1]=u[n]$, at rest", fontsize=9)
    y = 5 - 3 * 0.6 ** n; stem(axs[1], n, y, INK); axs[1].plot(n, 5 + 0 * n, "--", color=GREEN, label="steady state 5"); axs[1].plot(n, -3 * 0.6 ** n, "s", color=RED, ms=3.5, label="transient $-3(0.6)^n$"); axs[1].set_ylim(-6.5, 5.5); axs[1].legend(loc="lower right", **leg); zero(axs[1], y=False); axs[1].set_title("$y[n]-0.6y[n-1]=2$, $y[0]=2$", fontsize=9)
    for ax in axs: ax.set_xlabel("$n$")
    fig.tight_layout(); save(fig, "diff_eq")

    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.6)); w = np.linspace(-2 * np.pi, 2 * np.pi, 600); axs[0].plot(w, abs(1 / (1 - 0.6 * np.exp(-1j * w))), color=BLUE, lw=1.8); axs[0].set_xticks([-2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi], [r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])
    axs[0].axvspan(-np.pi, np.pi, color="#eaf1fa", zorder=0); axs[0].set_title(r"DTFT of $(0.6)^nu[n]$: period $2\pi$", fontsize=9); axs[0].set_ylim(0, 2.8)
    w = np.linspace(0, 2 * np.pi, 300); axs[1].plot(w * 2 / np.pi, abs(1 + np.exp(-1j * w)), color=GREY); stem(axs[1], np.arange(4), abs(np.fft.fft([1, 1, 0, 0])), RED); axs[1].set_xlabel("$k$"); axs[1].set_xticks(range(5)); axs[1].set_title("4-point DFT samples the DTFT of [1, 1, 0, 0]", fontsize=9); fig.tight_layout(); save(fig, "dtft_dft")


def m678():
    f = lambda x, y: x + y; ex = lambda x: 2 * np.exp(x) - x - 1; h = 0.5
    fig, ax = axes(4.6, 3); x = np.linspace(0, 1.5, 100); ax.plot(x, ex(x), color=INK, lw=2, label="exact")
    X = np.arange(0, 4) * h; E, H, R = [1.0], [1.0], [1.0]
    for a in X[:-1]:
        E.append(E[-1] + h * f(a, E[-1])); y = H[-1]; H.append(y + h / 2 * (f(a, y) + f(a + h, y + h * f(a, y)))); y = R[-1]
        k1 = f(a, y); k2 = f(a + h / 2, y + h / 2 * k1); k3 = f(a + h / 2, y + h / 2 * k2); k4 = f(a + h, y + h * k3); R.append(y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
    for Y, c, l, m in [(E, RED, "Euler", "o-"), (H, ORANGE, "Heun", "s-"), (R, BLUE, "RK4", "^")]: ax.plot(X, Y, m, color=c, ms=5, lw=1, label=l)
    ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.legend(**leg); ax.set_title("$y'=x+y$, $y(0)=1$, $h=0.5$", fontsize=10); save(fig, "ode_methods")
    fig, ax = axes(4.6, 2.9); hs = np.array([0.2, 0.1, 0.05, 0.025])
    def err(kind, h):
        y, n = 1.0, round(1 / h)
        for i in range(n):
            a = i * h; k1 = f(a, y); k2 = f(a + h / 2, y + h / 2 * k1); k3 = f(a + h / 2, y + h / 2 * k2); k4 = f(a + h, y + h * k3)
            y += h * k1 if kind == 0 else h / 2 * (k1 + f(a + h, y + h * k1)) if kind == 1 else h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return abs(y - ex(1))
    for k, l, c in [(0, "Euler, slope 1", RED), (1, "Heun, slope 2", ORANGE), (2, "RK4, slope 4", BLUE)]: ax.loglog(hs, [err(k, q) for q in hs], "o-", color=c, ms=4, label=l)
    ax.set_xticks(hs, ["0.2", "0.1", "0.05", "0.025"]); ax.minorticks_off(); ax.set_xlabel("step size $h$"); ax.set_ylabel("error at $x=1$"); ax.legend(loc="center left", bbox_to_anchor=(1, .5), **leg); save(fig, "ode_error")

    fig, axs = plt.subplots(1, 3, figsize=(8, 2.5))
    for ax, t, pts, new, xl, yl in [(axs[0], "Laplace (5-point)", [(-1, 0), (1, 0), (0, 1), (0, -1)], (0, 0), "$i$", "$j$"), (axs[1], "heat, explicit", [(-1, 0), (0, 0), (1, 0)], (0, 1), "$i$", "time $j$"), (axs[2], "wave, explicit", [(-1, 0), (0, 0), (1, 0), (0, -1)], (0, 1), "$i$", "time $j$")]:
        for q in range(-1, 2): ax.axhline(q, color="#ddd", lw=.8, zorder=0); ax.axvline(q, color="#ddd", lw=.8, zorder=0)
        for a, b in pts: ax.plot([a, new[0]], [b, new[1]], color=GREY, lw=1); ax.plot(a, b, "o", color=BLUE, ms=10)
        ax.plot(*new, "o", color=RED, ms=11); ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(xl); ax.set_ylabel(yl); ax.set_title(t, fontsize=9)
    fig.tight_layout(); save(fig, "stencils")
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.6), sharex=True)
    for ax, r in zip(axs, (0.4, 0.6)):
        u = np.zeros(21); u[8:13] = 100; ax.plot(np.linspace(0, 1, 21), u, color=GREY, lw=1.2, label="start")
        for s in range(1, 19):
            u[1:-1] = r * u[:-2] + (1 - 2 * r) * u[1:-1] + r * u[2:]
            if s in (3, 18): ax.plot(np.linspace(0, 1, 21), u, color=BLUE if s == 3 else RED, lw=1.5, label=f"{s} steps")
        ax.set_title(f"$r={r}$: " + ("smooth, stable" if r < .5 else "wiggles grow, unstable"), fontsize=9); ax.set_xlabel("$x$")
    axs[0].legend(**leg); fig.tight_layout(); save(fig, "heat_stability")

    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.8)); g = lambda x: x ** 2 - 2; x = np.linspace(0.6, 2.2, 100)
    ax = axs[0]; ax.plot(x, g(x), color=INK, lw=2); zero(ax, y=False); ax.plot([1, 1.5], [g(1), 0], color=RED); ax.plot([1.5, 1.5], [0, g(1.5)], ":", color=RED); ax.plot([1, 1], [0, g(1)], ":", color=RED); ax.plot([1, 1.5], [g(1), g(1.5)], "o", color=RED, ms=5)
    ax.text(0.95, 0.15, "$x_0$"); ax.text(1.5, -0.45, "$x_1$"); ax.set_title("Newton–Raphson: follow the tangent", fontsize=9)
    ax = axs[1]; ax.plot(x, g(x), color=INK, lw=2); zero(ax, y=False)
    for i, (a, b) in enumerate([(1, 2), (1, 1.5), (1.25, 1.5), (1.375, 1.5)]): ax.plot([a, b], [-1.25 - .3 * i] * 2, "|-", color=BLUE, ms=9, lw=1.6)
    ax.set_ylim(-2.5, 2.8); ax.set_title("bisection: halve the bracket", fontsize=9)
    for ax in axs: ax.set_xlabel("$x$")
    fig.tight_layout(); save(fig, "roots")
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.6)); F = lambda x: 1 + np.sin(1.6 * x); x = np.linspace(0, 2, 200); X = np.linspace(0, 2, 3)
    axs[0].fill_between(X, F(X), color="#c9dcf2"); axs[0].plot(X, F(X), "o-", color=BLUE, ms=5, lw=1); c = np.polyfit(X, F(X), 2); axs[1].fill_between(x, np.polyval(c, x), color="#d7ead8"); axs[1].plot(x, np.polyval(c, x), color=GREEN, lw=1); axs[1].plot(X, F(X), "o", color=GREEN, ms=5)
    for ax, t in zip(axs, ["trapezoidal: straight lines", "Simpson 1/3: a parabola"]): ax.plot(x, F(x), color=INK, lw=2); ax.set_title(t, fontsize=9); ax.set_xticks(X, ["$x_0$", "$x_1$", "$x_2$"]); ax.set_ylim(0, 2.3)
    fig.tight_layout(); save(fig, "quadrature")
    fig, ax = axes(4.4, 2.7); X = np.array([1, 2, 3]); x = np.linspace(.7, 3.3, 200)
    for i, c in enumerate([BLUE, GREEN, RED]):
        y = np.ones_like(x)
        for j in range(3):
            if j != i: y *= (x - X[j]) / (X[i] - X[j])
        ax.plot(x, y, color=c, lw=1.6, label=f"$L_{i}(x)$")
    ax.plot(X, [1] * 3, "o", color=INK, ms=4); ax.plot(X, [0] * 3, "o", color=INK, ms=4); zero(ax, y=False); ax.set_xticks(X); ax.legend(loc="center left", bbox_to_anchor=(1, .5), **leg); ax.set_title("Lagrange basis for nodes 1, 2, 3", fontsize=9); save(fig, "lagrange")


if __name__ == "__main__":
    for g in (m1, m2, m3, m4, m5, m678): g()

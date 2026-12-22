"""Figures for the generated courses (matplotlib / schemdraw -> SVG in content/<slug>/fig/).

Each build_<slug>() draws its figures and returns (lesson, quest):
  lesson = {module_no: [(name, caption), ...]}   -> inserted into that module's lesson
  quest  = {template_function_name: (name, width_px)} -> figure shown under that problem's question
common.add_figs() wires them in.
"""
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
from matplotlib import patches as P

ROOT = Path(__file__).resolve().parents[2]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "path",
                     "axes.edgecolor": "#444", "axes.labelcolor": "#222", "xtick.color": "#444", "ytick.color": "#444", "figure.dpi": 100})
BLUE, RED, GREEN, ORANGE, GREY, INK = "#1d4f91", "#b8322a", "#2e7d32", "#c96f00", "#9aa0a6", "#222"


def save(fig, slug, name):
    out = ROOT / "content" / slug / "fig"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.svg", bbox_inches="tight", pad_inches=0.08, facecolor="white")
    plt.close(fig)


def axes(w=4.2, h=2.9, **kw):
    fig, ax = plt.subplots(figsize=(w, h), **kw)
    return fig, ax


def blank(w=4.0, h=2.8):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def origin_axes(ax):
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")


def arrow(ax, x0, y0, x1, y1, c=INK, lw=1.6, txt=None, tx=0, ty=0, fs=12):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=13))
    if txt: ax.text(x1 + tx, y1 + ty, txt, color=c, fontsize=fs, ha="center", va="center")


def dim(ax, x0, y0, x1, y1, txt, off=(0, 0), c="#555"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="<->", color=c, lw=1))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], txt, ha="center", va="center", fontsize=12, color=c)


def angle_arc(ax, x, y, r, a0, a1, txt, c="#555", tr=1.35):
    ax.add_patch(P.Arc((x, y), 2 * r, 2 * r, theta1=a0, theta2=a1, color=c, lw=1))
    am = math.radians((a0 + a1) / 2)
    ax.text(x + tr * r * math.cos(am), y + tr * r * math.sin(am), txt, ha="center", va="center", fontsize=12, color=c)


def ground(ax, x0, x1, y=0, n=14):
    ax.plot([x0, x1], [y, y], color=INK, lw=1.5)
    for xx in np.linspace(x0, x1, n):
        ax.plot([xx, xx - 0.15], [y, y - 0.15], color=GREY, lw=0.8)


# ═════════════════════════ CALCULUS 1 ═════════════════════════
def build_calc1():
    s = "calc1"
    fig, axs = plt.subplots(1, 4, figsize=(8.4, 2.2))
    x = np.linspace(-2.5, 2.5, 400)
    for ax, (f, lab) in zip(axs, [(x ** 2, r"$y=x^2$"), (np.abs(x), r"$y=|x|$"), (x ** 3, r"$y=x^3$"), (np.where(x >= 0, np.sqrt(np.abs(x)), np.nan), r"$y=\sqrt{x}$")]):
        ax.plot(x, f, color=BLUE, lw=2); origin_axes(ax); ax.set_title(lab, fontsize=11); ax.set_ylim(-3, 4); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "basic_graphs")

    fig, ax = axes()
    x1 = np.linspace(-1, 2, 100); x2 = np.linspace(2, 4, 100)
    ax.plot(x1, 0.5 * x1 + 1, color=BLUE, lw=2); ax.plot(x2, 4 - 0.5 * (x2 - 2) ** 2 + 0.5, color=BLUE, lw=2)
    ax.plot(2, 2, "o", mfc="white", mec=BLUE, ms=7); ax.plot(2, 4.5, "o", color=BLUE, ms=6)
    ax.axvline(2, color=GREY, ls=":", lw=1); origin_axes(ax); ax.set_xticks([2]); ax.set_yticks([2, 4.5]); ax.set_ylim(0, 5.2)
    ax.text(0.2, 3.0, r"$\lim_{x\to2^-}f=2$", color=RED); ax.text(2.5, 4.9, r"$\lim_{x\to2^+}f=4.5$", color=RED)
    save(fig, s, "one_sided")

    fig, ax = axes()
    x = np.linspace(0, 3.2, 200); f = lambda t: 0.4 * t ** 2 + 0.5
    ax.plot(x, f(x), color=BLUE, lw=2)
    a = 1.2
    for h, c in [(1.6, GREY), (0.9, GREY), (0.4, ORANGE)]:
        m = (f(a + h) - f(a)) / h; xx = np.linspace(0.2, 3.1, 10); ax.plot(xx, f(a) + m * (xx - a), color=c, lw=1, ls="--"); ax.plot(a + h, f(a + h), "o", color=c, ms=4)
    m = 0.8 * a; xx = np.linspace(0.2, 3.1, 10); ax.plot(xx, f(a) + m * (xx - a), color=RED, lw=1.8)
    ax.plot(a, f(a), "o", color=RED); ax.text(a - 0.1, f(a) + 0.45, r"$(a,f(a))$", color=RED, ha="right")
    ax.text(2.0, 0.4, "secants → tangent\nas $h\\to0$", fontsize=10, color="#555"); ax.set_ylim(0, 4.6); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "secant_tangent")

    fig, axs = plt.subplots(1, 2, figsize=(8, 2.6))
    x = np.linspace(-2 * np.pi, 2 * np.pi, 400)
    axs[0].plot(x, np.sin(x), color=BLUE, lw=2, label=r"$\sin x$"); axs[0].plot(x, np.cos(x), color=RED, lw=2, label=r"$\cos x$"); axs[0].legend(loc="upper right", fontsize=9, frameon=False)
    x2 = np.linspace(0.05, 3, 300); axs[1].plot(np.linspace(-2, 1.4, 200), np.exp(np.linspace(-2, 1.4, 200)), color=BLUE, lw=2, label=r"$e^x$"); axs[1].plot(x2, np.log(x2), color=RED, lw=2, label=r"$\ln x$")
    axs[1].plot([-2, 3], [-2, 3], color=GREY, ls=":", lw=1); axs[1].legend(loc="upper left", fontsize=9, frameon=False); axs[1].set_ylim(-2.5, 4)
    for ax in axs: origin_axes(ax); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "transcendental")

    fig, ax = axes(3.4, 3.4); t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(5 * np.cos(t), 5 * np.sin(t), color=BLUE, lw=2); xx = np.linspace(0, 7, 10); ax.plot(xx, 4 - 0.75 * (xx - 3), color=RED, lw=1.6)
    ax.plot(3, 4, "o", color=RED); ax.text(3.3, 4.4, "(3, 4)", color=RED); ax.text(-0.5, 5.6, r"$x^2+y^2=25$", color=BLUE, ha="right")
    ax.text(-0.25, -2.0, r"$y'=-\frac{x}{y}=-\frac{3}{4}$", color=RED, fontsize=10, ha="right"); origin_axes(ax); ax.set_aspect("equal"); ax.set_xlim(-6, 7.5); ax.set_ylim(-6, 7); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "implicit_circle")

    fig, ax = axes(); x = np.linspace(-2.2, 3.3, 300); f = x ** 3 - 1.5 * x ** 2 - 2.25 * x + 2
    ax.plot(x, f, color=BLUE, lw=2); origin_axes(ax)
    for xc, lab, c in [(-0.5, "local max\n$f'=0,\\ f''<0$", GREEN), (1.5, "local min\n$f'=0,\\ f''>0$", RED)]:
        yc = xc ** 3 - 1.5 * xc ** 2 - 2.25 * xc + 2; ax.plot(xc, yc, "o", color=c); ax.text(xc if c == RED else xc - 0.6, yc + (0.6 if c == GREEN else -1.6), lab, ha="center" if c == RED else "right", fontsize=9, color=c)
    ax.plot(0.5, 0.5 ** 3 - 1.5 * 0.25 - 2.25 * 0.5 + 2, "s", color=ORANGE, ms=5); ax.text(0.7, 0.9, "inflection\n$f''=0$", fontsize=9, color=ORANGE)
    ax.set_xlim(-3.4, 3.5); ax.set_ylim(-4, 5); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "extrema")

    fig, ax = blank(3.4, 3.0)
    ax.plot([0, 0], [0, 4.2], color=INK, lw=3); ground(ax, -0.4, 4.2)
    ax.plot([0, 2.6], [3.3, 0], color=ORANGE, lw=4, solid_capstyle="round")
    ax.text(1.55, 1.95, "$L$", fontsize=13, color=ORANGE); dim(ax, 0.05, -0.45, 2.6, -0.45, "$x$", (0, -0.25)); dim(ax, -0.45, 0.02, -0.45, 3.3, "$y$", (-0.25, 0))
    arrow(ax, 2.7, 0.25, 3.6, 0.25, c=RED, txt=r"$dx/dt$", ty=0.3, fs=11); arrow(ax, 0.25, 3.0, 0.25, 2.2, c=BLUE); ax.text(0.3, 3.75, r"$dy/dt$", color=BLUE, fontsize=11, ha="left")
    ax.text(1.9, 3.6, r"$x^2+y^2=L^2$", fontsize=11); ax.set_xlim(-1, 4.2); ax.set_ylim(-1, 4.3)
    save(fig, s, "ladder")

    fig, ax = blank(2.8, 3.0)
    ax.plot([-1.5, 0, 1.5, -1.5], [3, 0, 3, 3], color=INK, lw=1.6); ax.add_patch(P.Polygon([[-1, 2], [0, 0], [1, 2]], color="#9ec5f0"))
    ax.plot([-1, 1], [2, 2], color=BLUE, lw=1.5); dim(ax, 1.9, 0, 1.9, 3, "$H$", (0.3, 0)); dim(ax, 0, 3.3, 1.5, 3.3, "$R$", (0, 0.25)); dim(ax, 0.05, 2.15, 1, 2.15, "$r$", (0, 0.22), c=BLUE)
    dim(ax, -1.3, 0, -1.3, 2, "$h$", (-0.3, 0), c=BLUE); ax.text(-1.4, -0.5, r"$\frac{r}{h}=\frac{R}{H},\ V=\frac{1}{3}\pi r^2h$", fontsize=10)
    ax.set_xlim(-2, 2.6); ax.set_ylim(-0.8, 3.8)
    save(fig, s, "cone")

    fig, ax = blank(3.4, 2.6); a = 4
    ax.add_patch(P.Rectangle((0, 0), a, a, fill=False, lw=1.6, ec=INK))
    for (x0, y0) in [(0, 0), (a - 0.8, 0), (0, a - 0.8), (a - 0.8, a - 0.8)]: ax.add_patch(P.Rectangle((x0, y0), 0.8, 0.8, color="#f3c9a1", ec=ORANGE))
    ax.plot([0.8, 0.8, a - 0.8, a - 0.8, 0.8], [0.8, a - 0.8, a - 0.8, 0.8, 0.8], ls="--", color=BLUE, lw=1)
    dim(ax, 0, -0.35, a, -0.35, "$a$", (0, -0.3)); dim(ax, a + 0.3, 0, a + 0.3, 0.8, "$x$", (0.3, 0)); ax.text(a / 2, a / 2, "fold up\n$V=x(a-2x)^2$", ha="center", va="center", fontsize=10, color=BLUE)
    ax.set_xlim(-0.5, a + 1.2); ax.set_ylim(-1.0, a + 0.3)
    save(fig, s, "box")

    fig, ax = blank(3.6, 2.4)
    ax.add_patch(P.Rectangle((-0.5, 2.2), 5, 0.6, color="#9ec5f0")); ax.text(2, 2.5, "river (no fence)", ha="center", color=BLUE, fontsize=10)
    ax.plot([0, 0, 4, 4], [2.2, 0.5, 0.5, 2.2], color=GREEN, lw=2.5); dim(ax, 0, 0.15, 4, 0.15, "$y$", (0, -0.25)); dim(ax, -0.35, 0.5, -0.35, 2.2, "$x$", (-0.25, 0))
    ax.text(2, 1.35, "$2x+y=P$\n$A=xy$", ha="center", fontsize=10); ax.set_xlim(-1, 4.8); ax.set_ylim(-0.4, 2.9)
    save(fig, s, "fence")

    fig, ax = axes(); t = np.linspace(0, 4 * np.pi, 400); ax.plot(t - np.sin(t), 1 - np.cos(t), color=BLUE, lw=2)
    ax.add_patch(P.Circle((np.pi, 1), 1, fill=False, ls="--", color=GREY)); ax.set_title(r"$x=a(t-\sin t),\ y=a(1-\cos t)$", fontsize=10)
    ax.set_aspect("equal"); origin_axes(ax); ax.set_ylim(0, 2.3); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "cycloid")

    fig, ax = axes(3.6, 3.2); X, Y = np.meshgrid(np.linspace(-3, 3, 200), np.linspace(-3, 3, 200)); Z = X ** 2 + 2 * Y ** 2
    cs = ax.contour(X, Y, Z, levels=[1, 3, 6, 10, 15], colors=[BLUE]); ax.clabel(cs, fontsize=8); ax.set_aspect("equal")
    ax.set_title(r"level curves of $z=x^2+2y^2$", fontsize=10); arrow(ax, 1.5, 0.5, 2.1, 1.1, c=RED); ax.text(2.2, 1.3, r"$\nabla z$", color=RED); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
    save(fig, s, "contours")

    lesson = {1: [("basic_graphs", "Basic graphs to recognize on sight.")], 2: [("one_sided", "A jump: the one-sided limits differ, so the two-sided limit does not exist.")],
              3: [("secant_tangent", "The derivative is the limit of secant slopes.")], 4: [("transcendental", "sin, cos, eˣ and its inverse ln x (mirror images in y = x).")],
              5: [("implicit_circle", "Implicit slope on a circle.")], 6: [("extrema", "Critical points and the second-derivative test.")],
              7: [("ladder", "Sliding ladder: differentiate x² + y² = L² with respect to t.")], 8: [("cycloid", "A cycloid: the path of a point on a rolling wheel.")],
              9: [("contours", "Level curves; the gradient points uphill, perpendicular to them.")]}
    quest = {"t_ladder": ("ladder", 240), "t_cone": ("cone", 200), "t_box": ("box", 230), "t_fence": ("fence", 250), "t_impl_circle": ("implicit_circle", 220)}
    return lesson, quest


# ═════════════════════════ CALCULUS 2 ═════════════════════════
def build_calc2():
    s = "calc2"
    fig, ax = axes(); x = np.linspace(0, 4, 300); f = 0.3 * x ** 2 + 0.5
    ax.plot(x, f, color=BLUE, lw=2); xs = np.linspace(0.5, 3.5, 7)
    for i in range(6): ax.add_patch(P.Rectangle((xs[i], 0), xs[1] - xs[0], 0.3 * ((xs[i] + xs[i + 1]) / 2) ** 2 + 0.5, fill=True, fc="#cfe0f5", ec=BLUE, lw=0.8))
    ax.text(2, 4.2, r"$\int_a^b f(x)\,dx=\lim_{n\to\infty}\sum f(x_i^*)\Delta x$", ha="center", fontsize=11); ax.set_xticks([0.5, 3.5]); ax.set_xticklabels(["$a$", "$b$"]); ax.set_yticks([]); ax.set_ylim(0, 4.8)
    save(fig, s, "riemann")

    fig, ax = axes(); x = np.linspace(-0.3, 3.3, 300); ax.plot(x, x ** 2, color=BLUE, lw=2, label=r"$y=x^2$"); ax.plot(x, 3 * x, color=RED, lw=2, label=r"$y=kx$")
    xf = np.linspace(0, 3, 200); ax.fill_between(xf, xf ** 2, 3 * xf, color="#f6d2cf"); ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.05)); origin_axes(ax)
    ax.text(0.15, 6.3, r"$A=\int_0^k(kx-x^2)\,dx=\frac{k^3}{6}$", fontsize=10); ax.set_ylim(-0.5, 10); ax.set_xticks([3]); ax.set_xticklabels(["$k$"]); ax.set_yticks([])
    save(fig, s, "area_between")

    fig, axs = plt.subplots(1, 2, figsize=(8, 2.8))
    x = np.linspace(0, 2, 200); ax = axs[0]; ax.plot(x, np.sqrt(x), color=BLUE, lw=2); ax.plot(x, -np.sqrt(x), color=BLUE, lw=1, ls="--")
    ax.add_patch(P.Ellipse((1.3, 0), 0.18, 2 * np.sqrt(1.3), fill=False, color=RED, lw=1.5)); ax.add_patch(P.Rectangle((1.25, 0), 0.1, np.sqrt(1.3), color=RED, alpha=0.4))
    ax.set_title(r"disk: $V=\int\pi[f(x)]^2dx$", fontsize=10); origin_axes(ax); ax.set_xticks([]); ax.set_yticks([])
    ax = axs[1]; x = np.linspace(0, 2, 200); ax.plot(x, 0.6 * x ** 2, color=BLUE, lw=2); ax.plot(-x, 0.6 * x ** 2, color=BLUE, lw=1, ls="--")
    ax.add_patch(P.Rectangle((1.2, 0), 0.12, 0.6 * 1.26 ** 2, color=GREEN, alpha=0.5)); ax.add_patch(P.Rectangle((-1.32, 0), 0.12, 0.6 * 1.26 ** 2, color=GREEN, alpha=0.25))
    ax.annotate("", xy=(1.2, -0.25), xytext=(0, -0.25), arrowprops=dict(arrowstyle="<->", color=GREEN)); ax.text(0.6, -0.5, "$x$", color=GREEN, ha="center")
    ax.set_title(r"shell: $V=\int 2\pi x\,f(x)\,dx$", fontsize=10); origin_axes(ax); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-0.8, 2.6)
    save(fig, s, "disk_shell")

    fig, ax = axes(); x = np.linspace(0.5, 10, 300); ax.plot(x, 1 / x ** 2, color=BLUE, lw=2, label=r"$1/x^2$ (converges)"); ax.plot(x, 1 / x, color=RED, lw=2, label=r"$1/x$ (diverges)")
    ax.fill_between(np.linspace(1, 10, 200), 0, 1 / np.linspace(1, 10, 200) ** 2, color="#cfe0f5"); ax.legend(frameon=False); ax.set_ylim(0, 2.2); ax.set_xticks([1]); ax.set_yticks([])
    ax.text(5, 0.9, r"$\int_1^\infty\frac{dx}{x^p}$ converges iff $p>1$", fontsize=10)
    save(fig, s, "improper")

    fig, ax = blank(3.0, 3.2)
    ax.add_patch(P.Rectangle((-1, 0), 2, 3, fill=False, lw=1.6, ec=INK)); ax.add_patch(P.Rectangle((-1, 0), 2, 3, color="#9ec5f0", alpha=0.7))
    ax.add_patch(P.Rectangle((-1, 1.6), 2, 0.18, color=BLUE)); arrow(ax, 0, 1.8, 0, 3.6, c=RED); ax.text(-0.15, 3.75, "lift $(H-y)$", color=RED, fontsize=9, ha="right")
    dim(ax, 1.35, 0, 1.35, 3, "$H$", (0.3, 0)); dim(ax, 0, 0.3, 1, 0.3, "$R$", (0, 0.22)); dim(ax, -1.35, 0, -1.35, 1.6, "$y$", (-0.3, 0))
    ax.text(-1, -0.95, r"$W=\int_0^H\rho g\pi R^2(H-y)\,dy$", fontsize=10); ax.set_xlim(-2, 2); ax.set_ylim(-1.2, 3.9)
    save(fig, s, "tank")

    fig, ax = blank(4.0, 1.6)
    ax.plot([0, 0], [-0.6, 0.6], color=INK, lw=3); xs = np.linspace(0, 2.6, 300); ax.plot(xs, 0.25 * np.sin(xs * 2 * np.pi * 3.5 / 2.6), color=GREY, lw=1.4)
    ax.add_patch(P.Rectangle((2.6, -0.35), 0.6, 0.7, color="#cfe0f5", ec=BLUE)); arrow(ax, 3.3, 0, 4.1, 0, c=RED, txt="$F=kx$", ty=0.25, fs=11)
    dim(ax, 2.0, -0.6, 2.6, -0.6, "$x$", (0, -0.25)); ax.text(0.3, 0.75, r"$W=\int_{x_1}^{x_2}kx\,dx$", fontsize=10); ax.set_xlim(-0.2, 4.4); ax.set_ylim(-1.0, 1.0)
    save(fig, s, "spring")

    fig, ax = axes(); x = np.linspace(0, 4, 200); y = np.sqrt(x); ax.fill_between(x, 0, y, color="#cfe0f5"); ax.plot(x, y, color=BLUE, lw=2)
    xb = 0.6 * 4; yb = 0.375 * 2; ax.plot(xb, yb, "P", color=RED, ms=10); ax.text(xb + 0.1, yb + 0.25, r"$(\bar x,\bar y)$", color=RED)
    ax.text(0.2, 1.75, r"$\bar x=\frac{\int x\,f\,dx}{\int f\,dx}$", fontsize=11); origin_axes(ax); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "centroid")

    fig, ax = axes(3.4, 3.0); ax.add_patch(P.Rectangle((0, 0), 3, 2, color="#cfe0f5", ec=BLUE)); ax.add_patch(P.Rectangle((1.6, 0.8), 0.3, 0.3, color=RED))
    ax.text(1.95, 1.2, "$dA=dx\\,dy$", color=RED, fontsize=10); ax.text(1.5, 2.3, r"$\iint_R f\,dA=\int_a^b\int_c^d f\,dy\,dx$", ha="center", fontsize=10)
    ax.set_xticks([0, 3]); ax.set_xticklabels(["$a$", "$b$"]); ax.set_yticks([0, 2]); ax.set_yticklabels(["$c$", "$d$"]); ax.set_xlim(-0.3, 3.4); ax.set_ylim(-0.2, 2.7)
    save(fig, s, "double")

    fig, ax = axes(); x = np.linspace(0, 2 * np.pi, 400); ax.plot(x, np.sin(x) ** 2, color=BLUE, lw=2, label=r"$\sin^2x$"); ax.plot(x, np.cos(x) ** 2, color=RED, lw=2, label=r"$\cos^2x$")
    ax.axhline(0.5, color=GREY, ls=":"); ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.22), ncol=2, fontsize=9); ax.text(6.75, 0.5, r"average $=\frac{1}{2}$", fontsize=9, color="#555", va="center"); ax.set_xticks([0, np.pi, 2 * np.pi]); ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$"])
    save(fig, s, "sin2")

    lesson = {1: [("riemann", "The definite integral as a limit of Riemann sums.")], 3: [("area_between", "Area between y = kx and y = x².")],
              4: [("sin2", "sin²x and cos²x average ½ over a period: the half-angle identities.")], 6: [("improper", "p-integrals on [1, ∞).")],
              7: [("area_between", "Area between curves."), ("disk_shell", "Disk vs shell slices.")], 8: [("tank", "Pumping a tank: each slice is lifted (H − y)."), ("centroid", "Centroid of a plane region.")],
              9: [("double", "A double integral over a rectangle.")]}
    quest = {"t_area_par": ("area_between", 260), "t_pump": ("tank", 200), "t_spring": ("spring", 260), "t_disk": ("disk_shell", 380), "t_shell": ("disk_shell", 380)}
    return lesson, quest


# ═════════════════════════ DIFFERENTIAL EQUATIONS ═════════════════════════
def circuit_rlc(slug, name, parts=("R", "L", "C")):
    import schemdraw, schemdraw.elements as e
    schemdraw.use("svg")
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.SourceV().up().label("$E(t)$"))
        el = {"R": e.Resistor, "L": e.Inductor2, "C": e.Capacitor}
        d += el[parts[0]]().right().label(f"${parts[0]}$")
        if len(parts) == 3:
            d += el[parts[1]]().down().label(f"${parts[1]}$", loc="bot")
            d += el[parts[2]]().left().label(f"${parts[2]}$", loc="bot")
            d += e.Line().up().toy(V.start).at(d.here) if False else e.Line().left().tox(V.start)
        else:
            d += el[parts[1]]().down().label(f"${parts[1]}$", loc="bot"); d += e.Line().left().tox(V.start)
        out = ROOT / "content" / slug / "fig"; out.mkdir(parents=True, exist_ok=True); d.save(str(out / f"{name}.svg"), transparent=False)


def build_de():
    s = "de"
    fig, ax = axes(4.0, 3.0); X, Y = np.meshgrid(np.linspace(-2, 2, 15), np.linspace(-2, 2, 15)); dY = X - Y
    N = np.sqrt(1 + dY ** 2); ax.quiver(X, Y, 1 / N, dY / N, color=GREY, angles="xy", scale=22, width=0.004)
    xs = np.linspace(-2, 2, 200)
    for c in [-2, 0, 1.5, 3]: ax.plot(xs, xs - 1 + c * np.exp(-xs), lw=1.8)
    ax.set_ylim(-2, 2); ax.set_xlim(-2, 2); ax.set_title(r"direction field of $y'=x-y$", fontsize=10); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "slope_field")

    fig, ax = axes(); t = np.linspace(0, 5, 300)
    ax.plot(t, 100 * np.exp(-0.5 * t), color=RED, lw=2, label="decay $y_0e^{-kt}$"); ax.plot(t, 10 * np.exp(0.45 * t), color=BLUE, lw=2, label="growth $y_0e^{kt}$")
    ax.plot(t, 25 + 70 * np.exp(-0.7 * t), color=ORANGE, lw=2, label="cooling to $T_s$"); ax.axhline(25, color=ORANGE, ls=":", lw=1)
    ax.legend(frameon=False, fontsize=9); ax.set_xlabel("$t$"); ax.set_yticks([25]); ax.set_yticklabels(["$T_s$"]); ax.set_ylim(0, 110)
    save(fig, s, "growth_decay")

    fig, ax = blank(3.6, 2.8)
    ax.add_patch(P.Rectangle((0, 0), 2.4, 2, fill=False, lw=1.6, ec=INK)); ax.add_patch(P.Rectangle((0, 0), 2.4, 1.6, color="#9ec5f0", alpha=0.7))
    arrow(ax, -1.0, 1.8, 0.2, 1.8, c=BLUE, txt="in: rate $r$, $c_{in}$", tx=-0.6, ty=0.35, fs=9); arrow(ax, 2.3, 0.3, 3.5, 0.3, c=RED, txt="out: rate $r$, $\\frac{A}{V}$", tx=0.2, ty=0.35, fs=9)
    ax.text(1.2, 0.8, "$V$ litres\n$A(t)$ kg salt", ha="center", fontsize=10); ax.text(-0.3, -0.5, r"$\frac{dA}{dt}=rc_{in}-\frac{r}{V}A$", fontsize=11)
    ax.set_xlim(-1.6, 3.8); ax.set_ylim(-0.9, 2.5)
    save(fig, s, "mixing")

    fig, ax = blank(2.6, 3.0)
    ax.plot([-0.8, 0.8], [3, 3], color=INK, lw=3)
    for xx in np.linspace(-0.8, 0.8, 8): ax.plot([xx, xx + 0.15], [3, 3.15], color=GREY, lw=0.8)
    ys = np.linspace(3, 1.4, 300); ax.plot(0.2 * np.sin((3 - ys) * 2 * np.pi * 5 / 1.6), ys, color=GREY, lw=1.4)
    ax.add_patch(P.Rectangle((-0.5, 0.7), 1, 0.7, color="#cfe0f5", ec=BLUE)); ax.text(0, 1.05, "$m$", ha="center", va="center", fontsize=13)
    ax.text(0.3, 2.2, "$k$", fontsize=13); ax.add_patch(P.Rectangle((0.7, 0.2), 0.3, 0.5, fill=False, ec=INK)); ax.plot([0.85, 0.85], [0.7, 1.05], color=INK); ax.plot([0.5, 0.85], [1.05, 1.05], color=INK); ax.text(1.1, 0.4, "$c$", fontsize=13)
    arrow(ax, -0.9, 1.05, -0.9, 0.2, c=RED, txt="$x$", tx=-0.2, fs=12); ax.text(-1.0, -0.3, r"$mx''+cx'+kx=F(t)$", fontsize=10)
    ax.set_xlim(-1.4, 1.6); ax.set_ylim(-0.5, 3.3)
    save(fig, s, "spring_mass")

    fig, ax = axes(); t = np.linspace(0, 10, 400)
    ax.plot(t, np.exp(-0.25 * t) * np.cos(2 * t), color=BLUE, lw=2, label="underdamped"); ax.plot(t, (1 + 1.2 * t) * np.exp(-1.2 * t), color=GREEN, lw=2, label="critically damped")
    ax.plot(t, 1.4 * np.exp(-0.35 * t) - 0.4 * np.exp(-2.5 * t), color=RED, lw=2, label="overdamped"); ax.axhline(0, color=GREY, lw=0.8); ax.legend(frameon=False, fontsize=9); ax.set_xlabel("$t$"); ax.set_ylabel("$x(t)$"); ax.set_yticks([0])
    save(fig, s, "damping")

    fig, ax = axes(); t = np.linspace(-0.5, 5, 500); ax.plot(t, np.where(t >= 2, 1, 0), color=BLUE, lw=2); ax.plot(2, 0, "o", mfc="white", mec=BLUE); ax.plot(2, 1, "o", color=BLUE)
    ax.set_xticks([2]); ax.set_xticklabels(["$a$"]); ax.set_yticks([0, 1]); ax.set_ylim(-0.2, 1.5); ax.text(2.6, 1.15, r"$\mathcal{L}\{u(t-a)\}=\frac{e^{-as}}{s}$", fontsize=11); ax.set_title("unit step $u(t-a)$", fontsize=10)
    save(fig, s, "unit_step")

    fig, ax = axes(); x = np.linspace(-0.5, 4, 300)
    for c, col in [(1, BLUE), (2, RED), (-1, GREEN)]: ax.plot(x, c * np.exp(0.5 * x), color=col, lw=2, label=f"$C={c}$")
    ax.legend(frameon=False, fontsize=9, loc="center right"); origin_axes(ax); ax.set_title(r"family $y=Ce^{x/2}$: one curve per IVP", fontsize=10); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "family")

    circuit_rlc(s, "rlc", ("R", "L", "C")); circuit_rlc(s, "rc", ("R", "C"))
    lesson = {1: [("family", "A one-parameter family of solutions.")], 2: [("slope_field", "A direction field with solution curves.")],
              5: [("growth_decay", "Exponential growth, decay and Newton's cooling."), ("mixing", "Mixing tank model.")], 6: [("damping", "Three cases of the characteristic roots.")],
              8: [("spring_mass", "Spring–mass–damper."), ("rlc", "Series RLC: Lq'' + Rq' + q/C = E(t).")], 9: [("unit_step", "Unit step function.")]}
    quest = {"t_mix": ("mixing", 260), "t_rc_q": ("rc", 220), "t_omega": ("spring_mass", 150), "t_ccrit": ("spring_mass", 150), "t_lc": ("rlc", 230)}
    return lesson, quest


# ═════════════════════════ PHYSICS 1 ═════════════════════════
def incline(ax, th=30, L=4, block=True, fric=True):
    t = math.radians(th); ax.add_patch(P.Polygon([[0, 0], [L, 0], [0, L * math.tan(t)]], color="#eee", ec=INK, lw=1.4)) if False else None
    ax.add_patch(P.Polygon([[0, 0], [L, 0], [L, L * math.tan(t)]], fc="#efefef", ec=INK, lw=1.4))
    angle_arc(ax, 0, 0, 0.8, 0, th, r"$\theta$")
    if block:
        cx, cy = 0.62 * L, 0.62 * L * math.tan(t); w, h = 0.8, 0.5
        R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
        pts = [R @ np.array(p) + np.array([cx, cy]) for p in [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]]
        ax.add_patch(P.Polygon(pts, fc="#cfe0f5", ec=BLUE)); c = R @ np.array([0, h / 2]) + np.array([cx, cy])
        arrow(ax, *c, c[0], c[1] - 1.3, c=RED, txt="$mg$", tx=0.36, ty=0.2)
        n = R @ np.array([0, 1.2]); arrow(ax, *c, c[0] + n[0], c[1] + n[1], c=GREEN, txt="$N$", tx=-0.2, ty=0.1)
        if fric: f = R @ np.array([0.9, 0]); arrow(ax, *c, c[0] + f[0], c[1] + f[1], c=ORANGE, txt="$f$", tx=0.15, ty=0.2)


def build_phys1():
    s = "phys1"
    fig, ax = axes(4.4, 2.6); v, th = 20, math.radians(45); T_ = 2 * v * math.sin(th) / 9.81; t = np.linspace(0, T_, 200)
    x, y = v * math.cos(th) * t, v * math.sin(th) * t - 4.905 * t ** 2; ax.plot(x, y, color=BLUE, lw=2); origin_axes(ax)
    arrow(ax, 0, 0, 7, 7, c=RED, txt="$v_0$", tx=-0.5, ty=0.6); angle_arc(ax, 0, 0, 3, 0, 45, r"$\theta$")
    ax.plot([x.max() / 2] * 2, [0, y.max()], ls=":", color=GREY); ax.text(x.max() / 2 + 0.6, y.max() / 2, "$H$"); ax.text(x.max() / 2, -1.6, "$R$", ha="center")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal"); ax.set_ylim(-2, 12)
    save(fig, s, "projectile")

    fig, ax = blank(4.0, 2.6); incline(ax, 30); ax.set_xlim(-0.3, 4.5); ax.set_ylim(-0.3, 3)
    save(fig, s, "incline")

    fig, ax = blank(3.6, 2.6); th = 20; t = math.radians(th)
    ax.add_patch(P.Polygon([[-2, 0], [2, 0], [2, 4 * math.tan(t)]], fc="#efefef", ec=INK)); angle_arc(ax, -2, 0, 0.9, 0, th, r"$\theta$")
    cx = 0.6; cy = (cx + 2) * math.tan(t) + 0.22; ax.add_patch(P.Circle((cx, cy), 0.22, color=BLUE))
    arrow(ax, cx, cy, cx, cy - 1.1, c=RED, txt="$mg$", tx=0.38, ty=0.22)
    arrow(ax, cx, cy, cx - 1.2 * math.sin(t), cy + 1.2 * math.cos(t), c=GREEN, txt="$N$", tx=-0.25, ty=0.15)
    arrow(ax, cx - 0.3, cy + 0.15, cx - 1.6, cy + 0.15, c=ORANGE, txt="to center", tx=-0.1, ty=0.25, fs=9)
    ax.text(1.0, 2.1, r"$\tan\theta=\frac{v^2}{rg}$", fontsize=12); ax.set_xlim(-2.5, 2.6); ax.set_ylim(-0.7, 2.6)
    save(fig, s, "banked")

    fig, ax = blank(2.6, 3.2)
    ax.plot([-1, 1], [3, 3], color=INK, lw=3); ax.add_patch(P.Circle((0, 2.5), 0.35, fill=False, lw=1.6, ec=INK)); ax.plot([0, 0], [2.5, 3], color=INK)
    ax.plot([-0.35, -0.35], [2.5, 1.0], color=INK); ax.plot([0.35, 0.35], [2.5, 1.6], color=INK)
    ax.add_patch(P.Rectangle((-0.65, 0.4), 0.6, 0.6, color="#cfe0f5", ec=BLUE)); ax.text(-0.35, 0.7, "$m_1$", ha="center", va="center")
    ax.add_patch(P.Rectangle((0.1, 1.15), 0.5, 0.45, color="#f6d2cf", ec=RED)); ax.text(0.35, 1.37, "$m_2$", ha="center", va="center", fontsize=10)
    arrow(ax, -1.0, 1.2, -1.0, 0.4, c=ORANGE, txt="$a$", tx=-0.2); ax.text(-0.15, 1.8, "$T$", fontsize=11); ax.set_xlim(-1.4, 1.2); ax.set_ylim(0.2, 3.2)
    save(fig, s, "atwood")

    fig, ax = blank(4.2, 2.0)
    ax.add_patch(P.Rectangle((0, 0.6), 4, 0.25, color="#d9c7a1", ec=INK)); ax.add_patch(P.Polygon([[0, 0.6], [-0.25, 0.1], [0.25, 0.1]], fc="#bbb", ec=INK)); ax.add_patch(P.Polygon([[4, 0.6], [3.75, 0.1], [4.25, 0.1]], fc="#bbb", ec=INK))
    arrow(ax, 1.4, 1.6, 1.4, 0.87, c=RED, txt="$w$ (load)", tx=0, ty=0.9, fs=10); arrow(ax, 2, 0.72, 2, 0.2, c=GREY, txt="$W$", tx=0.25, fs=10)
    arrow(ax, 0, -0.5, 0, 0.1, c=GREEN, txt="$R_A$", tx=-0.35, ty=-0.45); arrow(ax, 4, -0.5, 4, 0.1, c=GREEN, txt="$R_B$", tx=0.35, ty=-0.45)
    dim(ax, 0, 1.15, 1.4, 1.15, "$x$", (0, 0.2)); ax.text(0, -0.85, "A", ha="center"); ax.text(4, -0.85, "B", ha="center"); ax.set_xlim(-0.6, 4.6); ax.set_ylim(-1.0, 2.0)
    save(fig, s, "beam")

    fig, ax = blank(3.4, 3.2)
    ax.plot([0, 0], [0, 3.9], color=INK, lw=3); ground(ax, -0.2, 2.8); th = math.radians(65); L = 4; fx = L * math.cos(th); ty_ = L * math.sin(th)
    ax.plot([fx, 0], [0, ty_], color=ORANGE, lw=4); angle_arc(ax, fx, 0, 0.45, 180 - 65, 180, r"$\theta$", tr=1.9)
    arrow(ax, 0.05, ty_ - 0.15, 0.95, ty_ - 0.15, c=GREEN, txt="$F_w$", tx=0.35)
    m = (fx / 2, ty_ / 2); arrow(ax, *m, m[0], m[1] - 1.0, c=RED, txt="$W$", tx=-0.3, ty=0.1)
    arrow(ax, fx, 0.02, fx, 1.1, c=GREEN, txt="$N$", tx=0.3); arrow(ax, fx, 0.06, fx - 0.9, 0.06, c=ORANGE, txt="$f$", tx=-0.2, ty=0.2)
    ax.set_xlim(-0.6, 3.2); ax.set_ylim(-0.5, 4.1)
    save(fig, s, "ladder")

    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.4)); x = np.linspace(0, 1, 300)
    for n in (1, 2, 3): axs[0].plot(x, n * 0 + np.sin(n * np.pi * x) * 0.8 + 0 * n, lw=1.6, label=f"$n={n}$")
    axs[0].set_title("string fixed at both ends: $f_n=nv/2L$", fontsize=10); axs[0].legend(frameon=False, fontsize=8, loc="lower left"); axs[0].axis("off")
    for n, c in [(1, BLUE), (3, RED)]: axs[1].plot(x, np.cos(n * np.pi * x / 2) * 0.8, color=c, lw=1.6, label=f"$n={n}$"); axs[1].plot(x, -np.cos(n * np.pi * x / 2) * 0.8, color=c, lw=1, ls="--")
    axs[1].plot([0, 0], [-1, 1], color=INK, lw=3); axs[1].set_title("pipe closed at one end: odd $n$, $f_n=nv/4L$", fontsize=10); axs[1].legend(frameon=False, fontsize=8, loc="lower right"); axs[1].axis("off")
    save(fig, s, "standing")

    fig, ax = blank(3.8, 2.6)
    ax.add_patch(P.Rectangle((0, 0), 1.2, 2.2, color="#9ec5f0", alpha=0.6)); ax.add_patch(P.Rectangle((2.6, 0), 1.2, 1.8, color="#9ec5f0", alpha=0.6))
    ax.add_patch(P.Rectangle((1.2, 0.3), 1.4, 0.35, color="#9ec5f0", alpha=0.6)); ax.add_patch(P.Rectangle((0, 2.2), 1.2, 0.15, color=INK)); ax.add_patch(P.Rectangle((2.6, 1.8), 1.2, 0.15, color=INK))
    arrow(ax, 0.6, 3.1, 0.6, 2.4, c=RED, txt="$F_1$", tx=0.35, ty=0.5); arrow(ax, 3.2, 2.0, 3.2, 2.8, c=GREEN, txt="$F_2$", tx=0.35, ty=0.05)
    ax.text(0.6, 1.0, "$A_1$", ha="center"); ax.text(3.2, 1.0, "$A_2$", ha="center"); ax.text(1.9, -0.4, r"$\frac{F_1}{A_1}=\frac{F_2}{A_2}$", ha="center", fontsize=11)
    ax.set_xlim(-0.3, 4.1); ax.set_ylim(-0.7, 3.3)
    save(fig, s, "hydraulic")

    fig, ax = blank(4.2, 1.8)
    xs = np.linspace(0, 4, 200); top = np.where(xs < 1.5, 0.8, np.where(xs > 2.5, 0.8, 0.4)); ax.fill_between(xs, -top, top, color="#cfe0f5")
    ax.plot(xs, top, color=INK); ax.plot(xs, -top, color=INK); arrow(ax, 0.2, 0, 1.1, 0, c=BLUE, txt="$v_1$", ty=0.3); arrow(ax, 1.6, 0, 2.6, 0, c=RED, txt="$v_2$", ty=0.25)
    ax.text(0.6, -0.6, "$A_1$", ha="center"); ax.text(2.0, -0.6, "$A_2$", ha="center", fontsize=10); ax.text(3.0, -1.2, "$A_1v_1=A_2v_2$", fontsize=11); ax.set_xlim(-0.1, 4.1); ax.set_ylim(-1.4, 1.0)
    save(fig, s, "continuity")

    fig, ax = axes(4.0, 2.6); T = np.linspace(0, 4, 100)
    ax.plot([0, 1], [-20, 0], color=BLUE, lw=2); ax.plot([1, 2], [0, 0], color=RED, lw=2); ax.plot([2, 3], [0, 100], color=BLUE, lw=2); ax.plot([3, 4], [100, 100], color=RED, lw=2); ax.plot([4, 4.4], [100, 120], color=BLUE, lw=2)
    ax.text(1.0, -14, "melting ($mL_f$)", fontsize=9, color=RED); ax.text(2.6, 110, "boiling ($mL_v$)", fontsize=9, color=RED); ax.text(2.6, 40, "$mc\\Delta T$", color=BLUE, fontsize=10)
    ax.set_xlabel("heat added $Q$"); ax.set_ylabel("$T$ (°C)"); ax.set_xticks([]); ax.set_yticks([0, 100])
    save(fig, s, "heating_curve")

    fig, ax = blank(3.8, 2.6)
    for q, x, c in [("+", 0, RED), ("−", 3, BLUE)]: ax.add_patch(P.Circle((x, 0), 0.25, color=c)); ax.text(x, 0, q, color="white", ha="center", va="center", fontsize=14)
    for a in np.linspace(-1.1, 1.1, 7):
        t = np.linspace(0, 1, 100); xx = 3 * t; yy = a * 4 * t * (1 - t) * 1.6; ax.plot(xx, yy, color=GREY, lw=1)
        ax.annotate("", xy=(1.55, a * 1.6 * 4 * 0.5167 * 0.4833), xytext=(1.45, a * 1.6 * 4 * 0.4833 * 0.5167), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=1))
    ax.text(1.5, -2.4, "field lines run from + to −", ha="center", fontsize=10); ax.set_xlim(-0.6, 3.6); ax.set_ylim(-2.7, 2.0)
    save(fig, s, "dipole")

    fig, ax = blank(3.6, 2.4)
    ax.add_patch(P.Circle((0, 0), 0.18, fc="white", ec=INK)); ax.plot(0, 0, "o", color=INK, ms=3); ax.text(0, -2.0, "$I$ out of page", ha="center", fontsize=9)
    for r in (0.6, 1.1, 1.6): ax.add_patch(P.Circle((0, 0), r, fill=False, color=BLUE, lw=1.2)); ax.annotate("", xy=(-0.05, r), xytext=(0.05, r), arrowprops=dict(arrowstyle="-|>", color=BLUE))
    ax.text(1.7, 1.3, r"$B=\frac{\mu_0I}{2\pi r}$", fontsize=12); ax.set_xlim(-1.9, 2.8); ax.set_ylim(-2.2, 1.8)
    save(fig, s, "wire_field")

    fig, ax = blank(4.4, 2.2)
    ax.plot([-3, 3], [0, 0], color=GREY, lw=1); ax.add_patch(P.Ellipse((0, 0), 0.35, 2.4, fc="#cfe0f5", ec=BLUE))
    ax.plot([-1, 1], [0, 0], "o", color=INK, ms=4); ax.text(-1, -0.35, "$F$", ha="center"); ax.text(1, -0.35, "$F$", ha="center")
    ax.annotate("", xy=(-2.5, 0.8), xytext=(-2.5, 0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2)); ax.text(-2.5, 1.0, "object", ha="center", fontsize=9, color=RED)
    ax.plot([-2.5, 0, 1.67], [0.8, 0.8, -0.53], color=ORANGE, lw=1); ax.plot([-2.5, 1.67], [0.8, -0.53], color=ORANGE, lw=1)
    ax.annotate("", xy=(1.67, -0.53), xytext=(1.67, 0), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2)); ax.text(1.67, -0.8, "image", ha="center", fontsize=9, color=GREEN)
    dim(ax, -2.5, 1.25, 0, 1.25, "$d_o$", (0, 0.2)); dim(ax, 0, -1.1, 1.67, -1.1, "$d_i$", (0, -0.2)); ax.set_xlim(-3, 3); ax.set_ylim(-1.5, 1.6)
    save(fig, s, "lens")

    fig, ax = blank(3.4, 2.6)
    ax.add_patch(P.Rectangle((-2, -1.4), 4, 1.4, color="#cfe0f5")); ax.plot([-2, 2], [0, 0], color=INK); ax.plot([0, 0], [-1.4, 1.4], color=GREY, ls="--", lw=1)
    t1, t2 = math.radians(40), math.radians(25); ax.plot([-1.2 * math.tan(t1) * 1.2, 0], [1.2 * 1.2, 0], color=RED, lw=1.8) if False else ax.plot([-1.3 * math.sin(t1) / math.cos(t1), 0], [1.3, 0], color=RED, lw=1.8)
    ax.plot([0, 1.3 * math.tan(t2)], [0, -1.3], color=RED, lw=1.8); angle_arc(ax, 0, 0, 0.6, 90, 90 + 40 * 1.0, r"$\theta_1$", tr=1.5); angle_arc(ax, 0, 0, 0.6, 270, 270 + 25, r"$\theta_2$", tr=1.6)
    ax.text(-1.9, 0.2, "$n_1$", fontsize=12); ax.text(-1.9, -0.4, "$n_2$", fontsize=12); ax.text(0.5, 0.9, r"$n_1\sin\theta_1=n_2\sin\theta_2$", fontsize=10)
    ax.set_xlim(-2.1, 2.3); ax.set_ylim(-1.5, 1.5)
    save(fig, s, "snell")

    lesson = {1: [("projectile", "Projectile: horizontal motion is uniform, vertical is free fall.")], 2: [("incline", "Free-body diagram on an incline."), ("banked", "Frictionless banked curve.")],
              4: [("atwood", "Atwood machine.")] if False else [], 5: [], 6: [("beam", "Beam on two supports: ΣF = 0 and Στ = 0."), ("ladder", "Ladder against a frictionless wall.")],
              7: [("standing", "Standing-wave harmonics.")], 8: [("hydraulic", "Pascal's principle in a hydraulic press."), ("continuity", "Continuity: narrower pipe, faster flow.")],
              9: [("heating_curve", "Heating curve of water.")], 10: [("dipole", "Field lines of a dipole.")], 11: [("wire_field", "Field around a long straight wire.")], 12: [("snell", "Refraction at a boundary."), ("lens", "Ray diagram for a converging lens.")]}
    lesson[2].append(("atwood", "Atwood machine."))
    lesson = {k: v for k, v in lesson.items() if v}
    quest = {"t_range": ("projectile", 260), "t_height": ("projectile", 260), "t_incline": ("incline", 240), "t_bank": ("banked", 220), "t_atwood": ("atwood", 150),
             "t_beam": ("beam", 260), "t_ladder": ("ladder", 190), "t_hyd": ("hydraulic", 220), "t_cont": ("continuity", 250), "t_lens": ("lens", 270), "t_mag": ("lens", 270), "t_snell": ("snell", 210), "t_bwire": ("wire_field", 200)}
    return lesson, quest


# ═════════════════════════ PHYSICS 2 ═════════════════════════
def build_phys2():
    s = "phys2"
    import schemdraw, schemdraw.elements as e
    schemdraw.use("svg")
    out = ROOT / "content" / s / "fig"; out.mkdir(parents=True, exist_ok=True)
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.BatteryCell().up().label("$\\varepsilon$")); d += e.Resistor().right().label("$R_1$"); d.push()
        d += e.Resistor().down().label("$R_2$", loc="bot"); d += e.Line().left().tox(V.start); d.pop()
        d += e.Line().right(); d += e.Resistor().down().label("$R_3$", loc="bot"); d += e.Line().left().length(d.unit)
        d.save(str(out / "series_parallel.svg"), transparent=False)
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.SourceSin().up().label("$v(t)$")); d += e.Resistor().right().label("$R$"); d += e.Inductor2().down().label("$L$", loc="bot"); d += e.Capacitor().left().label("$C$", loc="bot")
        d.save(str(out / "rlc.svg"), transparent=False)
    with schemdraw.Drawing(show=False) as d:
        d.config(fontsize=13, unit=2.4)
        d += (V := e.BatteryCell().up().label("$\\varepsilon$")); d += e.Switch().right().label("S"); d += e.Resistor().right().label("$R$"); d += e.Capacitor().down().label("$C$", loc="bot"); d += e.Line().left().tox(V.start)
        d.save(str(out / "rc.svg"), transparent=False)

    fig, ax = axes(4.0, 2.8); V = np.linspace(1, 4, 200)
    ax.plot(V, 4 / V, color=BLUE, lw=2, label="isotherm $pV=c$"); ax.plot(V, 4 / V ** 1.67, color=RED, lw=2, label="adiabat $pV^\\gamma=c$")
    ax.plot([1, 3], [2.5, 2.5], color=GREEN, lw=2, label="isobaric"); ax.plot([3.5, 3.5], [0.5, 2.5], color=ORANGE, lw=2, label="isochoric")
    ax.legend(frameon=False, fontsize=8); ax.set_xlabel("$V$"); ax.set_ylabel("$p$"); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "pv")

    fig, ax = blank(3.0, 3.0)
    ax.add_patch(P.Rectangle((-0.9, 2.0), 1.8, 0.6, color="#f6d2cf", ec=RED)); ax.text(0, 2.3, "hot $T_H$", ha="center")
    ax.add_patch(P.Circle((0, 1.1), 0.4, fc="#eee", ec=INK)); ax.text(0, 1.1, "E", ha="center", va="center", fontsize=13)
    ax.add_patch(P.Rectangle((-0.9, -0.4), 1.8, 0.6, color="#cfe0f5", ec=BLUE)); ax.text(0, -0.1, "cold $T_C$", ha="center")
    arrow(ax, 0, 2.0, 0, 1.5, c=RED, txt="$Q_H$", tx=0.35, ty=0.25); arrow(ax, 0, 0.7, 0, 0.2, c=BLUE, txt="$Q_C$", tx=0.35, ty=0.25); arrow(ax, 0.4, 1.1, 1.3, 1.1, c=GREEN, txt="$W$", ty=0.25)
    ax.text(-1.3, -0.95, r"$e=\frac{W}{Q_H}\leq 1-\frac{T_C}{T_H}$", fontsize=10); ax.set_xlim(-1.4, 1.7); ax.set_ylim(-1.2, 2.8)
    save(fig, s, "engine")

    fig, axs = plt.subplots(1, 3, figsize=(7.8, 2.3))
    ax = axs[0]; ax.add_patch(P.Circle((0, 0), 0.5, color="#f6d2cf", ec=RED)); ax.add_patch(P.Circle((0, 0), 1.2, fill=False, ls="--", color=GREY)); ax.text(0, -1.5, "sphere: $E=kQ/r^2$", ha="center", fontsize=9)
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]: arrow(ax, 0.55 * math.cos(a), 0.55 * math.sin(a), 1.5 * math.cos(a), 1.5 * math.sin(a), c=RED, lw=1)
    ax = axs[1]; ax.plot([0, 0], [-1.4, 1.4], color=RED, lw=4); ax.add_patch(P.Ellipse((0, 0), 1.6, 2.2, fill=False, ls="--", color=GREY)); ax.text(0, -1.7, r"line: $E=\frac{\lambda}{2\pi\varepsilon_0r}$", ha="center", fontsize=9)
    for y in (-0.7, 0, 0.7): arrow(ax, 0.1, y, 1.1, y, c=RED, lw=1); arrow(ax, -0.1, y, -1.1, y, c=RED, lw=1)
    ax = axs[2]; ax.plot([0, 0], [-1.4, 1.4], color=RED, lw=4); ax.text(0, -1.7, r"plane: $E=\frac{\sigma}{2\varepsilon_0}$", ha="center", fontsize=9)
    for y in (-1, -0.3, 0.4, 1.1): arrow(ax, 0.1, y, 1.0, y, c=RED, lw=1); arrow(ax, -0.1, y, -1.0, y, c=RED, lw=1)
    for ax in axs: ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.7, 1.7); ax.set_ylim(-1.9, 1.6)
    save(fig, s, "gauss")

    fig, ax = blank(3.4, 2.4)
    ax.plot([-1.3, 1.3], [0.8, 0.8], color=RED, lw=3); ax.plot([-1.3, 1.3], [-0.8, -0.8], color=BLUE, lw=3)
    for x in np.linspace(-1.1, 1.1, 6): ax.text(x, 1.0, "+", color=RED, ha="center", fontsize=11); ax.text(x, -1.15, "−", color=BLUE, ha="center", fontsize=11); arrow(ax, x, 0.7, x, -0.7, c=GREY, lw=1)
    dim(ax, 1.6, -0.8, 1.6, 0.8, "$d$", (0.25, 0)); ax.text(-1.3, -1.6, r"$C=\frac{\kappa\varepsilon_0A}{d},\ E=\frac{V}{d}$", fontsize=11); ax.set_xlim(-1.6, 2.1); ax.set_ylim(-1.8, 1.3)
    save(fig, s, "capacitor")

    fig, ax = blank(3.4, 2.6)
    for x in np.linspace(-1.5, 1.5, 6):
        for y in np.linspace(-1, 1, 4): ax.text(x, y, "×", color=GREY, ha="center", va="center", fontsize=10)
    ax.add_patch(P.Arc((0, -0.1), 2.0, 2.0, theta1=200, theta2=340, color=RED, lw=2)); ax.add_patch(P.Circle((-0.94, -0.44), 0.1, color=RED))
    arrow(ax, -0.94, -0.44, -0.94 + 0.35, -0.44 - 0.85, c=RED, txt="$v$", tx=-0.3) if False else arrow(ax, -0.94, -0.44, -0.6, -1.0, c=RED, txt="$v$", tx=-0.3)
    arrow(ax, -0.94, -0.44, -0.4, -0.2, c=GREEN, txt="$F$", ty=0.2); ax.text(0.6, 1.4, r"$\vec B$ into page;  $r=\frac{mv}{qB}$", fontsize=10, ha="center"); ax.set_xlim(-1.8, 1.8); ax.set_ylim(-1.4, 1.6)
    save(fig, s, "orbit")

    fig, ax = blank(3.8, 2.4)
    ax.plot([0, 3], [1, 1], color=INK, lw=2); ax.plot([0, 3], [-1, -1], color=INK, lw=2); ax.plot([0, 0], [-1, 1], color=INK, lw=2); ax.text(-0.4, 0, "$R$", fontsize=12)
    ax.plot([2, 2], [-1.15, 1.15], color=ORANGE, lw=4); arrow(ax, 2.1, 0, 3.0, 0, c=RED, txt="$v$", ty=0.25)
    for x in np.linspace(0.4, 3.4, 6):
        for y in (-0.5, 0.5): ax.text(x, y, "·", color=GREY, ha="center", va="center", fontsize=16)
    dim(ax, 1.65, -1, 1.65, 1, "$L$", (-0.22, 0)); ax.text(0.3, -1.6, r"$\varepsilon=BLv,\ I=\frac{BLv}{R}$", fontsize=11); ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.8, 1.4)
    save(fig, s, "rails")

    fig, ax = axes(4.0, 2.6); x = np.linspace(-3, 3, 1000); I = np.cos(np.pi * x * 2) ** 2 * np.sinc(x * 0.6) ** 2
    ax.plot(x, I, color=RED, lw=1.6); ax.set_xlabel("position on screen $y$"); ax.set_ylabel("$I$"); ax.set_yticks([]); ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(["", "", "0", r"$\Delta y$", ""])
    ax.set_title(r"double slit: $\Delta y=\lambda L/d$ (single-slit envelope)", fontsize=10)
    save(fig, s, "double_slit")

    fig, ax = blank(4.0, 3.0); lv = [-13.6, -3.4, -1.51, -0.85]; ys = [0, 2.2, 2.9, 3.3]
    for n, (E, y) in enumerate(zip(lv, ys), 1): ax.plot([0, 2.4], [y, y], color=INK, lw=1.4); ax.text(2.5, y, f"$n={n}$   {E} eV", va="center", fontsize=9)
    ax.plot([0, 2.4], [3.65, 3.65], color=GREY, ls=":"); ax.text(2.5, 3.7, "$n=\\infty$   0 eV", va="center", fontsize=9)
    arrow(ax, 0.6, 2.9, 0.6, 2.2, c=RED); ax.text(0.7, 2.55, "Hα 656 nm", color=RED, fontsize=8)
    arrow(ax, 1.6, 2.2, 1.6, 0, c=BLUE); ax.text(1.7, 1.1, "Lyman α\n122 nm", color=BLUE, fontsize=8)
    ax.text(0, -0.5, r"$E_n=-13.6/n^2$ eV (not to scale)", fontsize=9); ax.set_xlim(-0.2, 4.4); ax.set_ylim(-0.8, 3.9)
    save(fig, s, "bohr_levels")

    fig, ax = blank(4.2, 2.6)
    for x0, lab, gap in [(0, "metal", -0.3), (1.6, "semiconductor", 0.5), (3.2, "insulator", 1.3)]:
        ax.add_patch(P.Rectangle((x0, 0), 1, 0.8, color="#cfe0f5", ec=BLUE)); ax.add_patch(P.Rectangle((x0, 0.8 + gap), 1, 0.8, color="#f6d2cf", ec=RED, alpha=0.85))
        ax.text(x0 + 0.5, -0.3, lab, ha="center", fontsize=9)
        if gap > 0: dim(ax, x0 + 1.15, 0.8, x0 + 1.15, 0.8 + gap, "$E_g$", (0.25, 0))
    ax.text(0, 3.1, "red: conduction band   blue: valence band", fontsize=9); ax.text(0.5, 1.95, "overlap", ha="center", fontsize=8); ax.set_xlim(-0.2, 4.9); ax.set_ylim(-0.5, 3.3)
    save(fig, s, "bands")

    lesson = {2: [("pv", "Four basic processes on a pV diagram."), ("engine", "Heat engine energy flow.")], 3: [("gauss", "Gaussian surfaces for the three standard symmetries.")],
              4: [("capacitor", "Parallel-plate capacitor.")], 5: [("series_parallel", "Series–parallel network."), ("rc", "RC charging circuit.")], 6: [("orbit", "Charged particle in a uniform field.")],
              7: [("rails", "Rod on rails: motional emf.")], 8: [("rlc", "Series RLC circuit.")], 9: [("double_slit", "Double-slit pattern.")], 10: [("bohr_levels", "Hydrogen energy levels."), ("bands", "Band structure of solids.")]}
    quest = {"t_sp": ("series_parallel", 230), "t_rcq": ("rc", 230), "t_z": ("rlc", 220), "t_pw": ("rlc", 220), "t_rodI": ("rails", 230), "t_power": ("rails", 230), "t_eorbit": ("orbit", 210), "t_bohr": ("bohr_levels", 240), "t_plane": ("gauss", 380)}
    return lesson, quest


# ═════════════════════════ CHEMISTRY ═════════════════════════
def cube3d(ax, pts_extra, title):
    from mpl_toolkits.mplot3d.art3d import Line3DCollection
    edges = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1)), ((1, 1, 0), (1, 0, 0)), ((1, 1, 0), (0, 1, 0)), ((1, 1, 0), (1, 1, 1)),
             ((1, 0, 1), (1, 0, 0)), ((1, 0, 1), (0, 0, 1)), ((1, 0, 1), (1, 1, 1)), ((0, 1, 1), (0, 1, 0)), ((0, 1, 1), (0, 0, 1)), ((0, 1, 1), (1, 1, 1))]
    ax.add_collection3d(Line3DCollection(edges, colors=GREY, linewidths=1))
    corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    ax.scatter(*zip(*corners), s=160, color=BLUE, depthshade=False)
    if pts_extra: ax.scatter(*zip(*pts_extra), s=160, color=RED, depthshade=False)
    ax.set_title(title, fontsize=10); ax.set_axis_off(); ax.view_init(18, 30); ax.set_box_aspect((1, 1, 1))


def build_chem():
    s = "chem"
    fig = plt.figure(figsize=(7.8, 2.8))
    for i, (pts, t) in enumerate([([], "SC: 1 atom, APF 0.52"), ([(0.5, 0.5, 0.5)], "BCC: 2 atoms, APF 0.68"),
                                  ([(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5)], "FCC: 4 atoms, APF 0.74")]):
        cube3d(fig.add_subplot(1, 3, i + 1, projection="3d"), pts, t)
    save(fig, s, "unit_cells")

    fig, ax = axes(4.4, 2.6); Z = np.arange(1, 37)
    IE = [13.6, 24.6, 5.4, 9.3, 8.3, 11.3, 14.5, 13.6, 17.4, 21.6, 5.1, 7.6, 6.0, 8.2, 10.5, 10.4, 13.0, 15.8, 4.3, 6.1, 6.6, 6.8, 6.7, 6.8, 7.4, 7.9, 7.9, 7.6, 7.7, 9.4, 6.0, 7.9, 9.8, 9.8, 11.8, 14.0]
    ax.plot(Z, IE, "-o", color=BLUE, ms=3, lw=1.4)
    for z, n in [(2, "He"), (10, "Ne"), (18, "Ar"), (36, "Kr"), (3, "Li"), (11, "Na"), (19, "K")]: ax.text(z, IE[z - 1] + 0.8, n, ha="center", fontsize=8, va="bottom") if IE[z - 1] > 12 else ax.text(z, IE[z - 1] - 0.7, n, ha="center", fontsize=8, va="top")
    ax.set_ylim(2, 27); ax.set_xlabel("atomic number $Z$"); ax.set_ylabel("1st ionization energy (eV)")
    save(fig, s, "ionization")

    fig, axs = plt.subplots(1, 4, figsize=(8.2, 2.2))
    shapes = [("linear\n180°", [(1, 0), (-1, 0)], 0), ("trigonal planar\n120°", [(1, 0), (-0.5, 0.87), (-0.5, -0.87)], 0),
              ("tetrahedral\n109.5°", [(0, 1), (0.94, -0.33), (-0.47, -0.33), (-0.2, -0.8)], 0), ("bent (H₂O)\n104.5°", [(0.79, -0.61), (-0.79, -0.61)], 2)]
    for ax, (lab, bonds, lp) in zip(axs, shapes):
        ax.add_patch(P.Circle((0, 0), 0.22, color=RED))
        for bx, by in bonds: ax.plot([0, bx], [0, by], color=INK, lw=2); ax.add_patch(P.Circle((bx, by), 0.15, color="#ccc", ec=INK))
        for k in range(lp): ax.add_patch(P.Ellipse((-0.3 + 0.6 * k, 0.45), 0.25, 0.45, angle=(25 if k == 0 else -25), color="#f3c9a1"))
        ax.set_title(lab, fontsize=9); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.2, 1.2)
    save(fig, s, "vsepr")

    fig, ax = blank(4.2, 2.6)
    ax.add_patch(P.Rectangle((0, 0), 1.2, 1.4, fc="#cfe0f5", ec=INK)); ax.add_patch(P.Rectangle((2.6, 0), 1.2, 1.4, fc="#f6d2cf", ec=INK))
    ax.add_patch(P.Rectangle((0.4, 0.4), 0.25, 1.6, color="#888")); ax.add_patch(P.Rectangle((3.15, 0.4), 0.25, 1.6, color="#b87333"))
    ax.plot([0.52, 0.52, 3.27, 3.27], [2.0, 2.5, 2.5, 2.0], color=INK); ax.add_patch(P.Circle((1.9, 2.5), 0.22, fc="white", ec=INK)); ax.text(1.9, 2.5, "V", ha="center", va="center")
    ax.plot([0.9, 0.9, 2.9, 2.9], [0.9, 1.7, 1.7, 0.9], color=ORANGE, lw=6, alpha=0.6); ax.text(1.9, 1.95, "salt bridge", ha="center", fontsize=8)
    ax.text(0.6, -0.15, "Zn anode (−)\noxidation", ha="center", va="top", fontsize=8); ax.text(3.2, -0.15, "Cu cathode (+)\nreduction", ha="center", va="top", fontsize=8)
    arrow(ax, 0.7, 2.68, 1.5, 2.68, c=BLUE, txt="e⁻", tx=-0.4, ty=0.2, fs=10); arrow(ax, 2.3, 2.68, 3.1, 2.68, c=BLUE, txt="e⁻", tx=-0.4, ty=0.2, fs=10); ax.set_xlim(-0.3, 4.1); ax.set_ylim(-1.1, 3.1)
    save(fig, s, "galvanic")

    fig, ax = axes(4.0, 2.6); t = np.linspace(0, 5, 200); ax.plot(t, 100 * 0.5 ** t, color=RED, lw=2)
    for k in range(1, 4): ax.plot([k, k, 0], [0, 100 * 0.5 ** k, 100 * 0.5 ** k], ls=":", color=GREY)
    ax.set_xlabel("time (half-lives)"); ax.set_ylabel("% remaining"); ax.set_yticks([100, 50, 25, 12.5]); ax.set_xticks([0, 1, 2, 3, 4, 5])
    save(fig, s, "halflife")

    fig, ax = axes(4.2, 2.6); A = np.array([2, 4, 7, 12, 16, 20, 30, 40, 56, 80, 100, 120, 150, 200, 238]); BE = np.array([1.1, 7.1, 5.6, 7.7, 8.0, 8.0, 8.5, 8.6, 8.79, 8.7, 8.6, 8.5, 8.3, 7.9, 7.6])
    ax.plot(A, BE, "-o", color=BLUE, ms=3); ax.annotate("Fe-56 (most stable)", xy=(56, 8.79), xytext=(70, 5.0), arrowprops=dict(arrowstyle="->"), fontsize=9)
    ax.text(5, 3.5, "fusion →", color=GREEN, fontsize=10); ax.text(170, 6.9, "← fission", color=RED, fontsize=10); ax.set_xlabel("mass number $A$"); ax.set_ylabel("BE per nucleon (MeV)")
    save(fig, s, "binding")

    fig, ax = axes(4.0, 2.6); x = np.linspace(0, 10, 300)
    sm = lambda u: np.clip(u, 0, 1) ** 2 * (3 - 2 * np.clip(u, 0, 1)); ax.plot(x, 3 + 4 * sm((x - 2.2) / 2.3) - 5.5 * sm((x - 4.5) / 2.6), color=BLUE, lw=2); ax.plot([2, 9.4], [3, 3], ls=":", color=GREY); ax.plot([2, 4.5], [7, 7], ls=":", color=GREY); ax.text(0.2, 3.3, "reactants", fontsize=9); ax.text(7.2, 0.95, "products", fontsize=9)
    dim(ax, 9.0, 1.5, 9.0, 3, r"$\Delta H<0$", (0, 1.2)); dim(ax, 2.3, 3, 2.3, 7, "$E_a$", (-0.5, 0)); ax.set_ylim(0.6, 7.6); ax.set_xlabel("reaction progress"); ax.set_ylabel("enthalpy"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("exothermic reaction", fontsize=10)
    save(fig, s, "energy_diagram")

    fig, ax = axes(4.0, 2.4); d = np.logspace(0, 2.3, 100); ax.plot(d, 6 / d, color=BLUE, lw=2); ax.set_xscale("log")
    ax.set_xlabel("particle diameter (nm)"); ax.set_ylabel("$S/V$ (nm$^{-1}$)"); ax.axvspan(1, 100, color="#eef4fb"); ax.text(3, 4.5, "nanoscale 1–100 nm", fontsize=9)
    save(fig, s, "surface_volume")

    fig, ax = blank(4.6, 1.6); cols = ["#c0392b", "#e67e22", "#f1c40f", "#2ecc71", "#27ae60", "#3498db", "#2c3e50", "#8e44ad"]
    for i in range(15): ax.add_patch(P.Rectangle((i * 0.3, 0), 0.3, 0.4, color=matplotlib.colormaps["RdYlBu"](i / 14)))
    for i in (0, 7, 14): ax.text(i * 0.3 + 0.15, -0.2, str(i), ha="center", fontsize=9)
    for x, lab, yy in [(0.75, "lemon ~2", 0.75), (1.7, "acid rain <5.6", 1.15), (2.25, "pure water 7", 0.75), (3.15, "soap ~10", 1.15)]: ax.annotate(lab, xy=(x, 0.42), xytext=(x, yy), ha="center", fontsize=7, arrowprops=dict(arrowstyle="-", color=GREY))
    ax.text(0, 1.5, "pH scale", fontsize=10); ax.set_xlim(-0.1, 4.6); ax.set_ylim(-0.4, 1.7)
    save(fig, s, "ph_scale")

    fig, ax = blank(4.0, 1.9)
    for i in range(5):
        for j in range(3):
            c = (i, j) == (2, 1); ax.add_patch(P.Circle((i * 0.7, j * 0.6), 0.18, color=(RED if c else "#bbb"))); ax.text(i * 0.7, j * 0.6, "P" if c else "Si", ha="center", va="center", fontsize=8, color="white" if c else INK)
    ax.add_patch(P.Circle((1.75, 0.9), 0.07, color=BLUE)); ax.text(1.4, 1.45, "free e⁻", color=BLUE, fontsize=8, ha="center"); ax.text(3.2, 0.6, "n-type:\nP donates\nan electron", fontsize=9, va="center")
    ax.set_xlim(-0.3, 4.2); ax.set_ylim(-0.3, 1.5)
    save(fig, s, "doping")

    lesson = {1: [("ionization", "Ionization energy peaks at noble gases and drops at alkali metals.")], 2: [("vsepr", "Common VSEPR shapes.")], 4: [("energy_diagram", "Enthalpy diagram.")],
              5: [("galvanic", "A Daniell (Zn–Cu) galvanic cell.")], 6: [("halflife", "Each half-life halves what is left."), ("binding", "Binding-energy curve.")], 7: [("unit_cells", "Cubic unit cells.")],
              8: [("surface_volume", "Surface-to-volume ratio climbs steeply below ~100 nm.")], 9: [("ph_scale", "The pH scale.")], 10: [("doping", "Phosphorus donor in silicon.")]}
    quest = {"t_rho": ("unit_cells", 360), "t_lat": ("unit_cells", 360), "t_apf": ("unit_cells", 360), "t_shape": ("vsepr", 380), "t_ecell": ("galvanic", 250), "t_hl": ("halflife", 230)}
    return lesson, quest


# ═════════════════════════ EDA ═════════════════════════
def build_eda():
    from scipy import stats as st
    s = "eda"
    fig, axs = plt.subplots(1, 2, figsize=(8, 2.6)); rng = np.random.default_rng(12); data = rng.gamma(3, 2, 300)
    axs[0].hist(data, bins=20, color="#9ec5f0", ec=BLUE); axs[0].axvline(np.mean(data), color=RED, lw=2, label="mean"); axs[0].axvline(np.median(data), color=GREEN, lw=2, ls="--", label="median")
    axs[0].legend(frameon=False, fontsize=9); axs[0].set_title("right-skewed: mean > median", fontsize=10)
    axs[1].boxplot([data], vert=False, widths=0.5, patch_artist=True, boxprops=dict(facecolor="#cfe0f5")); axs[1].set_yticks([]); axs[1].set_title("box plot: min, Q1, median, Q3, max", fontsize=10)
    save(fig, s, "hist_box")

    fig, ax = blank(3.4, 2.4)
    ax.add_patch(P.Rectangle((0, 0), 3.6, 2.4, fill=False, ec=INK)); ax.add_patch(P.Circle((1.3, 1.2), 0.8, color=BLUE, alpha=0.35)); ax.add_patch(P.Circle((2.3, 1.2), 0.8, color=RED, alpha=0.35))
    ax.text(0.9, 1.2, "$A$", fontsize=13); ax.text(2.6, 1.2, "$B$", fontsize=13); ax.text(1.8, 1.2, r"$A\cap B$", fontsize=9, ha="center"); ax.text(0.15, 2.1, "$S$", fontsize=12)
    ax.text(1.8, -0.35, r"$P(A\cup B)=P(A)+P(B)-P(A\cap B)$", ha="center", fontsize=10); ax.set_xlim(-0.1, 3.7); ax.set_ylim(-0.6, 2.5)
    save(fig, s, "venn")

    fig, ax = blank(3.8, 2.4)
    ax.plot([0, 1.4], [1, 1.8], color=INK); ax.plot([0, 1.4], [1, 0.2], color=INK); ax.text(0.5, 1.6, "$P(A)$", fontsize=9); ax.text(0.5, 0.25, "$P(B)$", fontsize=9)
    for y0, s1 in [(1.8, "A"), (0.2, "B")]:
        ax.plot([1.6, 2.9], [y0, y0 + 0.4], color=INK); ax.plot([1.6, 2.9], [y0, y0 - 0.4], color=INK); ax.text(1.45, y0, s1, fontsize=11, va="center")
        ax.text(3.0, y0 + 0.4, "D", va="center", fontsize=10, color=RED); ax.text(3.0, y0 - 0.4, "D′", va="center", fontsize=10); ax.text(2.0, y0 + 0.45, f"$P(D|{s1})$", fontsize=8)
    ax.text(0, -0.55, r"$P(B|D)=\frac{P(D|B)P(B)}{P(D|A)P(A)+P(D|B)P(B)}$", fontsize=10); ax.set_xlim(-0.1, 3.8); ax.set_ylim(-0.9, 2.4)
    save(fig, s, "tree")

    fig, axs = plt.subplots(1, 2, figsize=(8, 2.5)); k = np.arange(0, 11)
    axs[0].bar(k, st.binom.pmf(k, 10, 0.3), color="#9ec5f0", ec=BLUE); axs[0].set_title("binomial $n=10,\\ p=0.3$", fontsize=10)
    axs[1].bar(k, st.poisson.pmf(k, 3), color="#f6d2cf", ec=RED); axs[1].set_title("Poisson $\\lambda=3$", fontsize=10)
    for ax in axs: ax.set_xlabel("$x$")
    save(fig, s, "discrete")

    fig, ax = axes(4.2, 2.6); z = np.linspace(-3.5, 3.5, 400); ax.plot(z, st.norm.pdf(z), color=BLUE, lw=2)
    for a, c in [(3, "#e8f0fa"), (2, "#cfe0f5"), (1, "#9ec5f0")]: zz = np.linspace(-a, a, 200); ax.fill_between(zz, st.norm.pdf(zz), color=c)
    for a, t in [(1, "68%"), (2, "95%"), (3, "99.7%")]: ax.text(0, 0.42 - 0.07 * a + 0.07, t, ha="center", fontsize=9) if False else None
    ax.text(0, 0.15, "68%", ha="center", fontsize=9); ax.text(1.5, 0.05, "95%", ha="center", fontsize=8); ax.annotate("99.7%", xy=(2.5, 0.01), xytext=(3.0, 0.12), fontsize=8, arrowprops=dict(arrowstyle="-", color=GREY))
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3]); ax.set_xticklabels([r"$\mu-3\sigma$", "", r"$\mu-\sigma$", r"$\mu$", r"$\mu+\sigma$", "", r"$\mu+3\sigma$"], fontsize=8); ax.set_yticks([])
    save(fig, s, "empirical")

    fig, ax = axes(4.0, 2.4); z = np.linspace(-3.5, 3.5, 400); ax.plot(z, st.norm.pdf(z), color=BLUE, lw=2); zz = np.linspace(1.2, 3.5, 200); ax.fill_between(zz, st.norm.pdf(zz), color="#f6d2cf")
    ax.text(2.0, 0.12, r"$P(Z>z)=1-\Phi(z)$", fontsize=10, color=RED); ax.set_xticks([0, 1.2]); ax.set_xticklabels(["0", "$z$"]); ax.set_yticks([])
    save(fig, s, "normal_tail")

    fig, ax = axes(4.0, 2.5); x = np.linspace(0, 5, 300)
    for lam, c in [(0.5, BLUE), (1, RED), (2, GREEN)]: ax.plot(x, lam * np.exp(-lam * x), color=c, lw=2, label=f"$\\lambda={lam}$")
    ax.legend(frameon=False, fontsize=9); ax.set_title(r"exponential pdf $\lambda e^{-\lambda x}$", fontsize=10); ax.set_xlabel("$x$")
    save(fig, s, "exponential")

    fig, axs = plt.subplots(1, 3, figsize=(8, 2.3)); rng = np.random.default_rng(3); x = rng.normal(0, 1, 80)
    for ax, rho in zip(axs, (0.9, 0.0, -0.7)):
        y = rho * x + math.sqrt(1 - rho ** 2) * rng.normal(0, 1, 80); ax.scatter(x, y, s=8, color=BLUE); ax.set_title(f"$r\\approx{rho}$", fontsize=10); ax.set_xticks([]); ax.set_yticks([])
    save(fig, s, "correlation")

    fig, ax = axes(4.0, 2.6); n = st.norm.pdf; z = np.linspace(-4, 4, 400); ax.plot(z, n(z), color=GREY, lw=1, ls="--", label="population")
    for k, c in [(4, ORANGE), (16, RED)]: ax.plot(z, n(z, 0, 1 / math.sqrt(k)), color=c, lw=2, label=f"$\\bar x$, $n={k}$")
    ax.legend(frameon=False, fontsize=9); ax.set_title(r"sampling distribution: SE $=\sigma/\sqrt{n}$", fontsize=10); ax.set_yticks([]); ax.set_xticks([0]); ax.set_xticklabels([r"$\mu$"])
    save(fig, s, "clt")

    fig, ax = axes(4.0, 2.4); rng = np.random.default_rng(7)
    for i in range(20):
        c = rng.normal(0, 1); hit = abs(c) < 1.96; ax.plot([c - 1.96, c + 1.96], [i, i], color=(BLUE if hit else RED), lw=2); ax.plot(c, i, "o", color=(BLUE if hit else RED), ms=3)
    ax.axvline(0, color=INK, lw=1); ax.set_yticks([]); ax.set_xticks([0]); ax.set_xticklabels([r"$\mu$"]); ax.set_title("95% CIs: about 1 in 20 misses μ", fontsize=10)
    save(fig, s, "ci_coverage")

    fig, ax = axes(4.2, 2.5); z = np.linspace(-3.5, 3.5, 400); ax.plot(z, st.norm.pdf(z), color=BLUE, lw=2)
    for a, b in [(-3.5, -1.96), (1.96, 3.5)]: zz = np.linspace(a, b, 100); ax.fill_between(zz, st.norm.pdf(zz), color="#f6d2cf")
    ax.text(2.5, 0.1, r"$\alpha/2$", color=RED); ax.text(-2.9, 0.1, r"$\alpha/2$", color=RED); ax.text(0, 0.17, "fail to reject $H_0$", ha="center", fontsize=9)
    ax.set_xticks([-1.96, 0, 1.96]); ax.set_xticklabels([r"$-z_{\alpha/2}$", "0", r"$z_{\alpha/2}$"]); ax.set_yticks([]); ax.set_title("two-sided rejection region", fontsize=10)
    save(fig, s, "reject_region")

    fig, ax = axes(4.0, 2.7); rng = np.random.default_rng(9); x = np.linspace(1, 10, 14); y = 2 + 1.5 * x + rng.normal(0, 1.5, 14)
    b1, b0 = np.polyfit(x, y, 1); ax.scatter(x, y, color=BLUE, s=14); ax.plot(x, b0 + b1 * x, color=RED, lw=2)
    for xi, yi in zip(x[::3], y[::3]): ax.plot([xi, xi], [yi, b0 + b1 * xi], color=GREY, lw=1)
    ax.text(1, max(y) - 1, r"$\hat y=\hat\beta_0+\hat\beta_1x$", color=RED); ax.text(6.5, 3, "residuals $e_i$", fontsize=9, color="#555"); ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
    save(fig, s, "regression")

    fig, axs = plt.subplots(1, 2, figsize=(8, 2.5))
    ax = axs[0]; ax.plot([0, 1], [10, 20], "-o", color=BLUE, label="B low"); ax.plot([0, 1], [14, 24], "-o", color=RED, label="B high"); ax.set_title("no interaction (parallel)", fontsize=10)
    ax = axs[1]; ax.plot([0, 1], [10, 20], "-o", color=BLUE, label="B low"); ax.plot([0, 1], [18, 12], "-o", color=RED, label="B high"); ax.set_title("A×B interaction (lines cross)", fontsize=10)
    for ax in axs: ax.set_xticks([0, 1]); ax.set_xticklabels(["A low", "A high"]); ax.legend(frameon=False, fontsize=8); ax.set_ylabel("response")
    save(fig, s, "interaction")

    fig, ax = axes(4.0, 2.6); rng = np.random.default_rng(4)
    for i, m in enumerate([10, 12, 15]): ys = m + rng.normal(0, 1, 6); ax.scatter([i] * 6, ys, color=BLUE, s=14); ax.plot([i - 0.2, i + 0.2], [ys.mean()] * 2, color=RED, lw=2)
    ax.axhline(12.3, color=GREY, ls=":"); ax.text(2.3, 12.3, "grand mean", fontsize=8, va="center"); ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["trt 1", "trt 2", "trt 3"]); ax.set_xlim(-0.5, 3)
    ax.set_title("ANOVA: between- vs within-treatment spread", fontsize=10)
    save(fig, s, "anova")

    lesson = {1: [("hist_box", "Histogram and box plot of skewed data.")], 2: [("venn", "Addition rule on a Venn diagram."), ("tree", "Bayes' theorem as a tree.")],
              3: [("discrete", "Binomial and Poisson pmfs.")], 4: [("empirical", "Normal curve: the 68–95–99.7 rule."), ("exponential", "Exponential densities.")], 5: [("correlation", "Scatter plots and correlation.")],
              6: [("clt", "The mean of n readings narrows by √n.")], 7: [("ci_coverage", "What '95% confidence' means.")], 8: [("reject_region", "Two-sided test at level α.")],
              9: [("regression", "Least-squares line and residuals.")], 10: [("anova", "One-way ANOVA."), ("interaction", "Interaction plots in a factorial design.")]}
    quest = {"t_normgt": ("normal_tail", 240), "t_bayes": ("tree", 260), "t_union": ("venn", 220), "t_p2": ("reject_region", 250), "t_effect": ("interaction", 360)}
    return lesson, quest



# ═════════════════════════ MATERIALS SCIENCE ═════════════════════════
def build_matsci():
    s = "matsci"
    # bonding energy
    fig, ax = axes(4.2, 2.8); r = np.linspace(0.2, 0.8, 300); A_, B, n = 1.436, 5.86e-6, 9
    ax.plot(r, -A_ / r, color=BLUE, ls="--", lw=1.2, label="attractive $-A/r$"); ax.plot(r, B / r ** n, color=RED, ls="--", lw=1.2, label="repulsive $B/r^n$")
    ax.plot(r, -A_ / r + B / r ** n, color=INK, lw=2, label="net $E_N$"); r0 = (n * B / A_) ** (1 / (n - 1)); E0 = -A_ / r0 + B / r0 ** n
    ax.plot([r0, r0], [-8, E0], ls=":", color=GREY); ax.plot(r0, E0, "o", color=INK); ax.text(r0 + 0.015, E0 - 1.1, "$(r_0,\\ E_0)$", fontsize=10)
    ax.axhline(0, color="#999", lw=0.8); ax.set_ylim(-8, 6); ax.set_xlabel("separation $r$ (nm)"); ax.set_ylabel("energy (eV)"); ax.legend(fontsize=8, frameon=False, loc="upper right")
    save(fig, s, "bond_energy")
    # unit cells
    fig = plt.figure(figsize=(7.8, 2.8))
    for i, (pts, t) in enumerate([([], "SC: n = 1, APF 0.52"), ([(0.5, 0.5, 0.5)], "BCC: n = 2, APF 0.68"),
                                  ([(0.5, 0.5, 0), (0.5, 0.5, 1), (0.5, 0, 0.5), (0.5, 1, 0.5), (0, 0.5, 0.5), (1, 0.5, 0.5)], "FCC: n = 4, APF 0.74")]):
        cube3d(fig.add_subplot(1, 3, i + 1, projection="3d"), pts, t)
    save(fig, s, "unit_cells")
    # Miller planes
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection
    fig = plt.figure(figsize=(7.8, 2.7))
    edges = [((0,0,0),(1,0,0)),((0,0,0),(0,1,0)),((0,0,0),(0,0,1)),((1,1,0),(1,0,0)),((1,1,0),(0,1,0)),((1,1,0),(1,1,1)),((1,0,1),(1,0,0)),((1,0,1),(0,0,1)),((1,0,1),(1,1,1)),((0,1,1),(0,1,0)),((0,1,1),(0,0,1)),((0,1,1),(1,1,1))]
    for i, (poly, t) in enumerate([([(1,0,0),(1,1,0),(1,1,1),(1,0,1)], "(100)"), ([(1,0,0),(0,1,0),(0,1,1),(1,0,1)], "(110)"), ([(1,0,0),(0,1,0),(0,0,1)], "(111)")]):
        ax = fig.add_subplot(1, 3, i + 1, projection="3d"); ax.add_collection3d(Line3DCollection(edges, colors=GREY, linewidths=1))
        ax.add_collection3d(Poly3DCollection([poly], facecolors="#9ec3ec", edgecolors=BLUE, alpha=0.75))
        for (x, y, z), lab in [((1.25, 0, 0), "x"), ((0, 1.25, 0), "y"), ((0, 0, 1.25), "z")]: ax.text(x, y, z, lab, fontsize=10)
        ax.set_title(" ", y=1.12); ax.text2D(0.5, -0.06, t, transform=ax.transAxes, fontsize=11, ha="center"); ax.set_axis_off(); ax.view_init(20, 30); ax.set_box_aspect((1, 1, 1))
    save(fig, s, "miller")
    # Bragg
    fig, ax = blank(4.0, 2.4)
    for yy in (0, -0.7, -1.4):
        for xx in np.arange(0, 4.2, 0.6): ax.add_patch(P.Circle((xx, yy), 0.08, color=BLUE))
        ax.plot([-0.2, 4.0], [yy, yy], color="#cfd8e3", lw=0.8, zorder=0)
    th = math.radians(30)
    for x0, yy in [(1.2, 0), (1.6, -0.7)]:
        ax.plot([x0 - 1.4 * math.cos(th) * 1.2, x0], [yy + 1.4 * math.sin(th) * 1.2, yy], color=RED, lw=1.4)
        ax.plot([x0, x0 + 1.4 * math.cos(th) * 1.2], [yy, yy + 1.4 * math.sin(th) * 1.2], color=RED, lw=1.4)
    dim(ax, 3.7, 0, 3.7, -0.7, "$d$", (0.25, 0)); angle_arc(ax, 1.2, 0, 0.45, 0, 30, r"$\theta$")
    ax.text(0.1, 1.15, "incident", color=RED, fontsize=9); ax.text(2.2, 1.15, "diffracted", color=RED, fontsize=9); ax.set_xlim(-0.5, 4.2); ax.set_ylim(-1.7, 1.4)
    save(fig, s, "xrd")
    # edge dislocation
    fig, ax = blank(3.4, 2.6)
    for i in range(7):
        for j in range(6):
            x = i * 0.5; y = j * 0.45
            if i == 3 and j < 3: continue
            dx = 0.08 * (3 - i) / 3 * (1 if j < 3 else 0) * (-1 if i > 3 else 1) if j < 3 else 0
            ax.add_patch(P.Circle((x + dx, y), 0.09, color=BLUE if i != 3 else ORANGE))
    ax.text(1.5, 1.0, "⊥", fontsize=20, ha="center", va="center", color=RED); ax.text(1.5, 2.55, "extra half-plane", ha="center", fontsize=9, color=ORANGE)
    arrow(ax, 0.3, -0.45, 0.8, -0.45, c=INK, txt="b", tx=0.15, ty=0)
    ax.set_xlim(-0.3, 3.3); ax.set_ylim(-0.7, 2.8)
    save(fig, s, "dislocation")
    # diffusion profiles
    from math import erf
    fig, ax = axes(4.2, 2.7); x = np.linspace(0, 3, 200)
    for t, c in [(0.05, GREY), (0.25, BLUE), (1.0, RED), (4.0, GREEN)]:
        ax.plot(x, [0.25 + 0.95 * (1 - erf(xx / (2 * math.sqrt(t)))) for xx in x], color=c, lw=1.8, label=f"$Dt$ = {t}")
    ax.axhline(0.25, color="#999", lw=0.8, ls=":"); ax.text(2.2, 0.29, "$C_0$", fontsize=10); ax.text(0.05, 1.23, "$C_s$", fontsize=10)
    ax.set_xlabel("depth $x$ (mm)"); ax.set_ylabel("carbon (wt%)"); ax.set_ylim(0.1, 1.35); ax.legend(fontsize=8, frameon=False)
    save(fig, s, "diffusion_profile")
    # Arrhenius
    fig, ax = axes(4.2, 2.7); invT = np.linspace(0.6e-3, 1.4e-3, 50)
    for lab, D0, Q, c in [("C in α-Fe", 1.1e-6, 87.4e3, BLUE), ("C in γ-Fe", 2.3e-5, 148e3, GREEN), ("Cu in Cu", 7.8e-5, 211e3, ORANGE), ("Fe in α-Fe", 2.8e-4, 251e3, RED)]:
        ax.semilogy(invT * 1000, D0 * np.exp(-Q * invT / 8.314), color=c, lw=1.8, label=lab)
    ax.set_xlabel("$1000/T$ (K$^{-1}$)"); ax.set_ylabel("$D$ (m²/s)"); ax.legend(fontsize=8, frameon=False)
    save(fig, s, "arrhenius")
    # stress-strain
    fig, ax = axes(4.4, 2.9); e = np.linspace(0, 0.27, 600); ep = 0.0017
    sig_ = np.where(e < ep, 200000 * e, 340 + 230 * (1 - np.exp(-np.clip(e - ep, 0, None) / 0.05)))
    sig_ = sig_ - np.where(e > 0.17, 2200 * (e - 0.17) ** 2, 0)
    ax.plot(e, sig_, color=BLUE, lw=2); ax.plot([0.002, 0.002 + 365 / 200000], [0, 365], color=RED, ls="--", lw=1)
    imax = np.argmax(sig_); ax.plot(e[imax], sig_[imax], "o", color=INK); ax.text(e[imax], sig_[imax] + 22, "TS", ha="center", fontsize=9)
    ax.plot(0.0037, 352, "o", color=RED); ax.text(0.015, 300, r"$\sigma_y$ (0.2 % offset)", fontsize=9, color=RED)
    ax.plot(e[-1], sig_[-1], "x", color=INK, ms=8); ax.text(e[-1], sig_[-1] - 50, "fracture", ha="center", fontsize=9)
    ax.annotate("necking begins", xy=(e[imax], sig_[imax]), xytext=(0.11, 420), fontsize=8, arrowprops=dict(arrowstyle="->", color=GREY))
    ax.set_xlabel("engineering strain"); ax.set_ylabel("engineering stress (MPa)"); ax.set_ylim(0, 640)
    save(fig, s, "stress_strain")
    # Cu-Ni
    fig, ax = axes(4.2, 2.9); c = np.linspace(0, 100, 200) / 100
    Tl = 1085 + 370 * (1 - (1 - c) ** 1.5675); Ts = 1085 + 370 * c ** 0.9441
    ax.plot(c * 100, Tl, color=RED, lw=1.8); ax.plot(c * 100, Ts, color=BLUE, lw=1.8); ax.text(12, 1420, "L", fontsize=12); ax.text(72, 1150, "α", fontsize=12); ax.text(60, 1330, "α + L", fontsize=10)
    ax.text(55, 1425, "liquidus", color=RED, fontsize=8); ax.text(92, 1330, "solidus", color=BLUE, fontsize=8)
    ax.plot([31.5, 42.5], [1250, 1250], color=INK, lw=1.5); ax.plot([35, 35], [1050, 1250], color=GREEN, ls=":"); ax.plot(35, 1250, "o", color=GREEN, ms=5)
    ax.text(29.5, 1262, "$C_L$", ha="right", fontsize=9); ax.text(44, 1236, r"$C_\alpha$", ha="left", fontsize=9)
    ax.text(36, 1065, "$C_0$", fontsize=9, color=GREEN); ax.set_xlabel("composition (wt% Ni)"); ax.set_ylabel("temperature (°C)"); ax.set_xlim(0, 100); ax.set_ylim(1050, 1500)
    save(fig, s, "cuni")
    # Fe-C (steel region)
    fig, ax = axes(4.4, 2.9)
    ax.plot([0, 0.022], [912, 727], color=INK, lw=1.5); ax.plot([0, 0.76], [912, 727], color=INK, lw=1.5); ax.plot([0.76, 2.14], [727, 1147], color=INK, lw=1.5)
    ax.plot([0.022, 2.14], [727, 727], color=INK, lw=1.5); ax.plot([0.022, 0.0], [727, 400], color=INK, lw=1.0)
    ax.text(0.9, 950, "γ (austenite)", fontsize=10); ax.text(0.15, 800, "α + γ", fontsize=9); ax.text(1.35, 820, "γ + Fe₃C", fontsize=9); ax.text(0.95, 480, "α + Fe₃C", fontsize=10)
    ax.plot(0.76, 727, "o", color=RED); ax.annotate("eutectoid\n0.76 %, 727 °C", xy=(0.76, 727), xytext=(1.15, 610), fontsize=8, arrowprops=dict(arrowstyle="->"))
    ax.plot([0.40, 0.40], [400, 850], ls=":", color=GREEN); ax.text(0.42, 420, "$C_0$", color=GREEN, fontsize=9)
    ax.set_xlim(0, 2.2); ax.set_ylim(400, 1200); ax.set_xlabel("composition (wt% C)"); ax.set_ylabel("temperature (°C)")
    save(fig, s, "fec")
    # radius ratio
    fig, axs = plt.subplots(1, 4, figsize=(8.0, 2.2))
    for ax, (cn, rng_, pts) in zip(axs, [(3, "0.155–0.225", [(math.cos(a), math.sin(a)) for a in np.radians([90, 210, 330])]), (4, "0.225–0.414", [(math.cos(a), math.sin(a) * 0.6) for a in np.radians([90, 200, 340, 270])]),
                                     (6, "0.414–0.732", [(1, 0), (-1, 0), (0, 1), (0, -1), (0.45, 0.35), (-0.45, -0.35)]), (8, "0.732–1.0", [(x, y) for x in (-0.7, 0.7) for y in (-0.7, 0.7)] + [(x * 0.55 + 0.2, y * 0.55 + 0.25) for x in (-0.7, 0.7) for y in (-0.7, 0.7)])]):
        for x, y in pts: ax.add_patch(P.Circle((x, y), 0.32, color="#cfd8e3", ec=GREY))
        ax.add_patch(P.Circle((0, 0), 0.2, color=RED)); ax.set_title(f"CN {cn}\n$r_C/r_A$ {rng_}", fontsize=9); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.4, 1.4)
    save(fig, s, "radius_ratio")
    # polymer chains
    fig, axs = plt.subplots(1, 4, figsize=(8.0, 2.0)); rr = np.random.default_rng(3)
    def chain(ax, x0, y0, n=14):
        xs, ys = [x0], [y0]
        for _ in range(n): xs.append(xs[-1] + 0.25); ys.append(ys[-1] + rr.uniform(-0.18, 0.18))
        ax.plot(xs, ys, color=BLUE, lw=1.6); return xs, ys
    for k, (ax, t) in enumerate(zip(axs, ["linear", "branched", "crosslinked", "network"])):
        chains = [chain(ax, 0, y) for y in (0.3, 1.0, 1.7)]
        if k == 1:
            for xs, ys in chains:
                for j in (4, 9): ax.plot([xs[j], xs[j] + 0.25], [ys[j], ys[j] + 0.3], color=BLUE, lw=1.4)
        if k >= 2:
            for j in ((5, 10) if k == 2 else (2, 5, 8, 11)):
                for a_, b_ in ((0, 1), (1, 2)): ax.plot([chains[a_][0][j]] * 2, [chains[a_][1][j], chains[b_][1][j]], color=RED, lw=1.4)
        ax.set_title(t, fontsize=9); ax.axis("off"); ax.set_xlim(-0.2, 3.8); ax.set_ylim(-0.2, 2.2)
    save(fig, s, "chains")
    # composite bounds
    fig, ax = axes(4.2, 2.7); V = np.linspace(0, 1, 100); Ef, Em = 72.5, 2.4
    ax.plot(V, Em * (1 - V) + Ef * V, color=RED, lw=2, label="isostrain (along fibres)"); ax.plot(V, Em * Ef / ((1 - V) * Ef + V * Em), color=BLUE, lw=2, label="isostress (across)")
    ax.set_xlabel("fibre volume fraction $V_f$"); ax.set_ylabel("$E_c$ (GPa)"); ax.legend(fontsize=8, frameon=False); ax.set_title("glass fibre in polyester", fontsize=9)
    save(fig, s, "composite")
    # bands
    fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.6))
    for ax, (t, gap, fill) in zip(axs, [("metal", -0.3, 0.6), ("semiconductor ($E_g$ < 2 eV)", 0.5, 0), ("insulator ($E_g$ > 2 eV)", 1.6, 0)]):
        lo_top = 1.0; hi_bot = lo_top + gap
        ax.add_patch(P.Rectangle((0, 0), 1, lo_top, fc=BLUE, alpha=0.75)); ax.add_patch(P.Rectangle((0, max(hi_bot, 0.7)), 1, 1.0, fc="#dde7f3", ec=GREY))
        if fill: ax.add_patch(P.Rectangle((0, 0.7), 1, fill * 0.5, fc=BLUE, alpha=0.75))
        if gap > 0: dim(ax, 1.15, lo_top, 1.15, hi_bot, "$E_g$", (0.22, 0))
        ax.set_title(t, fontsize=9); ax.set_xlim(-0.1, 1.6); ax.set_ylim(-0.1, 3.8); ax.axis("off")
    axs[0].text(0.5, 0.5, "filled", ha="center", color="white", fontsize=9); axs[1].text(0.5, 0.5, "valence", ha="center", color="white", fontsize=9); axs[1].text(0.5, 2.0, "conduction", ha="center", fontsize=9)
    save(fig, s, "bands")
    # hysteresis
    fig, ax = axes(4.2, 2.9); Hh = np.linspace(-1, 1, 300)
    for Hc, Bs, c, lab in [(0.08, 1.0, BLUE, "soft"), (0.5, 0.9, RED, "hard")]:
        k = 4.0 if Hc > 0.2 else 12
        ax.plot(Hh, Bs * np.tanh(k * (Hh + Hc)), color=c, lw=1.8, label=lab); ax.plot(Hh, Bs * np.tanh(k * (Hh - Hc)), color=c, lw=1.8)
    origin_axes(ax); ax.text(-0.3, 0.74, "$B_r$", fontsize=10, color=RED); ax.text(-0.56, -0.15, "$-H_c$", fontsize=10, color=RED)
    ax.set_xlabel("$H$", loc="right"); ax.set_ylabel("$B$", loc="top"); ax.set_xticks([]); ax.set_yticks([]); ax.legend(fontsize=8, frameon=False, loc="lower right")
    save(fig, s, "hysteresis")
    # expansion: asymmetric well
    fig, ax = axes(4.0, 2.7); r = np.linspace(0.75, 2.6, 300); U = (1 - np.exp(-2.2 * (r - 1))) ** 2 - 1
    ax.plot(r, U, color=INK, lw=2)
    for En, c in [(-0.85, BLUE), (-0.6, GREEN), (-0.35, RED)]:
        rs = r[U <= En]; ax.plot([rs.min(), rs.max()], [En, En], color=c, lw=1.2); ax.plot((rs.min() + rs.max()) / 2, En, "o", color=c, ms=4)
    ax.annotate("mean spacing grows\nas T rises", xy=(1.25, -0.4), xytext=(1.7, -0.75), fontsize=8, arrowprops=dict(arrowstyle="->"))
    ax.set_xlabel("interatomic distance $r$"); ax.set_ylabel("energy"); ax.set_xticks([]); ax.set_yticks([]); ax.set_ylim(-1.05, 0.4)
    save(fig, s, "expansion")
    quest = {"t_lever": ("cuni", 340), "t_steel": ("fec", 340), "t_rho": ("unit_cells", 380)}
    return {}, quest

BUILD = {"calc1": build_calc1, "calc2": build_calc2, "de": build_de, "phys1": build_phys1, "phys2": build_phys2, "chem": build_chem, "eda": build_eda, "matsci": build_matsci}

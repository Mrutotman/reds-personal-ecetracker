r"""Build content/de/course.js — Differential Equations (MATH 209).
  python3 tools/courses/de.py
Answers come from closed-form solutions computed with SymPy (each verified by substituting back where cheap).
References: Zill, A First Course in Differential Equations; Rainville & Bedient, Elementary Differential Equations.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sympy as sp
from common import box, fgrid, assemble, sig

x, t, s, C1, C2 = sp.symbols("x t s C_1 C_2", real=True)
Y = sp.Function("y")
L = sp.latex
def m(e): return "\\(" + L(e) + "\\)"
def nz(r, lo=1, hi=5):
    v = 0
    while v == 0: v = r.randint(lo, hi)
    return v
def fnum(v): return float(sp.N(v))
def co(c, term):
    """Signed coefficient for an ODE term: co(1,"y'") -> "+y'", co(-1,"y") -> "-y", co(0,..) -> ""."""
    c = sp.sympify(c)
    if c == 0: return ""
    if c == 1: return "+" + term
    if c == -1: return "-" + term
    return (f"+{L(c)}" if c > 0 else L(c)) + term
def ex(k, v=None): return L(sp.exp(k * (v if v is not None else x)))
M, C, T = {}, {}, {n: [] for n in range(1, 11)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def check(ode_lhs, sol, var=x):
    """Assert sol satisfies ode_lhs(y)=0 (ode_lhs is a function of an expression)."""
    assert sp.simplify(ode_lhs(sol)) == 0, "solution check failed"

# ═════════════ M1 ═════════════
M[1] = dict(title="Definitions, classification and solutions", short="Classification", ref="Zill Ch. 1",
  goals=["Identify order, degree and linearity of an ODE.", "Verify a solution; distinguish general, particular and singular solutions.", "Form the ODE of a family of curves by eliminating constants."],
  lesson=r"""
<h3>1. Vocabulary</h3>
<ul><li><b>Order</b>: highest derivative present. <b>Degree</b>: power of that highest derivative once the equation is polynomial in the derivatives.</li>
<li><b>Linear</b>: \(y\) and its derivatives appear to the first power, not multiplied together, not inside functions (\(\sin y\), \(e^y\)). Coefficients may depend on \(x\).</li>
<li>ODE vs PDE: one vs several independent variables.</li></ul>
<h3>2. Solutions</h3>
<p>A <b>general</b> solution of an n-th order ODE has n arbitrary constants. A <b>particular</b> solution fixes them from conditions (an IVP gives \(y(x_0)\), \(y'(x_0)\), …). A <b>singular</b> solution cannot be obtained from the general one.</p>
<h3>3. Eliminating constants</h3>
<p>A family with n constants gives an n-th order ODE: differentiate n times and eliminate. Example: \(y=Ce^{kx}\Rightarrow y'=ky\). \(y=C_1\cos\omega x+C_2\sin\omega x\Rightarrow y''+\omega^2y=0\).</p>
""" + box("example", "Worked example", r"""
<p>\((y''')^2+4(y')^5-xy=0\): order 3, degree 2, nonlinear. \(x^2y''+xy'+y=\sin x\): order 2, degree 1, linear.</p>
<p>Check \(y=e^{2x}\) in \(y''-5y'+6y=0\): \(4-10+6=0\) ✓.</p>"""),
  formulas=fgrid([("Order", r"\text{highest derivative}"), ("Degree", r"\text{power of highest derivative}"), ("Linear form", r"a_n(x)y^{(n)}+\cdots+a_0(x)y=g(x)"),
                  ("Constants", r"n\text{-th order}\Rightarrow n\text{ constants}"), ("Family", r"y=Ce^{kx}\Rightarrow y'=ky")]))
C[1] = [
 (r"The order of \(y''+3(y')^4=x\) is", ["2", "4", "1", "3"], r"Highest derivative is y''."),
 (r"The degree of \((y'')^3+y'=0\) is", ["3", "2", "1", "6"], r"Power of the highest derivative."),
 (r"\(y''+\sin y=0\) is", ["nonlinear", "linear", "first order", "a PDE"], r"\(\sin y\)."),
 (r"\(x^2y''+xy'+(x^2-4)y=0\) is", ["linear", "nonlinear", "a PDE", "first order"], r"Coefficients in x are allowed."),
 (r"The general solution of a third-order ODE contains", ["3 arbitrary constants", "1 constant", "2 constants", "no constants"], r"One per order."),
 (r"A solution not obtainable from the general solution is called", ["singular", "particular", "trivial", "homogeneous"], r"Definition."),
 (r"An equation with partial derivatives is a", ["PDE", "ODE", "difference equation", "integral equation"], r"Several independent variables."),
 (r"\(yy'+x=0\) is", ["nonlinear", "linear", "second order", "a PDE"], r"Product \(yy'\)."),
 (r"The family \(y=C_1\cos x+C_2\sin x\) satisfies", [r"\(y''+y=0\)", r"\(y''-y=0\)", r"\(y'+y=0\)", r"\(y''+2y=0\)"], r"Eliminate both constants."),
 (r"An initial value problem for a second-order ODE needs", [r"\(y(x_0)\) and \(y'(x_0)\)", r"\(y(x_0)\) only", "two boundary points only", "nothing"], r"Two conditions at one point."),
 (r"The family \(y=Cx^2\) satisfies", [r"\(xy'=2y\)", r"\(y'=2y\)", r"\(y'=2x\)", r"\(xy'=y\)"], r"\(C=y/x^2\), \(y'=2Cx\)."),
 (r"\(\dfrac{\partial^2u}{\partial t^2}=c^2\dfrac{\partial^2u}{\partial x^2}\) is the", ["wave equation", "heat equation", "Laplace equation", "Bessel equation"], r"Second order in time."),
]
@tpl(1)
def t_order(r):
    o, d, k = r.choice([1, 2, 3]), r.choice([1, 2, 3]), r.choice([2, 3, 4, 5])
    der = {1: "y'", 2: "y''", 3: "y'''"}
    lower = der[o - 1] if o > 1 else "y"
    eq = f"\\(({der[o]})^{{{d}}}+{r.randint(2, 6)}({lower})^{{{k}}}+xy=\\sin x\\)" if d > 1 else f"\\({der[o]}+{r.randint(2, 6)}({lower})^{{{k}}}=e^x\\)"
    right = f"order {o}, degree {d}"
    wr = [f"order {d}, degree {o}" if d != o else f"order {o}, degree {k}", f"order {o}, degree {k}" if k != d else f"order {o + 1}, degree {d}", f"order {o + 1}, degree {d}"]
    ch = [right] + list(dict.fromkeys(w for w in wr if w != right))
    while len(ch) < 4: ch.append(f"order {o}, degree {d + len(ch)}")
    return ("mcq", f"Give the order and degree of {eq}.", ch[:4], f"Highest derivative \\({der[o]}\\) → order {o}; its power → degree {d}. <span class='ans'>{right}</span>.")
@tpl(1)
def t_verify(r):
    a, b = sorted(r.sample(range(-4, 5), 2)); p, q = -(a + b), a * b
    k = r.choice([a, b]); wrong = [-k, k + 1 if k + 1 not in (a, b) else k + 2, a + b if a + b not in (a, b) else k - 2]
    ws = [w for w in dict.fromkeys(wrong + [k + 3, k - 3, k + 4]) if w not in (a, b)][:3]
    return ("mcq", f"For which k is \\(y=e^{{kx}}\\) a solution of \\(y''{co(p, "y'")}{co(q, "y")}=0\\)?", [f"\\(k={k}\\)"] + [f"\\(k={w}\\)" for w in ws],
            f"\\(k^2{p:+d}k{q:+d}=0\\Rightarrow k={a},{b}\\). <span class='ans'>\\(k={k}\\)</span> works.")
@tpl(1)
def t_family(r):
    a = nz(r, -4, 4); fam = sp.exp(a * x)
    return ("mcq", f"The family \\(y=C{ex(a)}\\) satisfies", [f"\\(y'={a}y\\)", f"\\(y'={-a}y\\)", f"\\(y'={a}x\\)", f"\\(y''={a}y\\)"], f"\\(y'={a}C{ex(a)}={a}y\\). <span class='ans'>\\(y'={a}y\\)</span>")
@tpl(1)
def t_family2(r):
    w = nz(r, 2, 6)
    return ("mcq", f"Eliminating \\(C_1,C_2\\) from \\(y=C_1\\cos {w}x+C_2\\sin {w}x\\) gives", [f"\\(y''+{w * w}y=0\\)", f"\\(y''-{w * w}y=0\\)", f"\\(y''+{w}y=0\\)", f"\\(y'+{w}y=0\\)"],
            f"\\(y''=-{w * w}y\\). <span class='ans'>\\(y''+{w * w}y=0\\)</span>")
@tpl(1)
def t_lin(r):
    ex = r.choice([("y''+x^2y'+e^xy=\\cos x", "linear"), ("y''+yy'=0", "nonlinear"), ("y'+e^y=x", "nonlinear"), ("x^3y'''-xy'+y=0", "linear"),
                   ("(1-x)y''-4xy'+5y=\\cos x", "linear"), ("y''+\\sin(x+y)=\\sin x", "nonlinear"), ("y'=\\sqrt{1+y^2}", "nonlinear"), ("y''+9y=\\sin x", "linear")])
    other = "nonlinear" if ex[1] == "linear" else "linear"
    return ("mcq", f"The equation \\({ex[0]}\\) is", [ex[1], other, "a partial differential equation", "of order 3" if "'''" not in ex[0] else "of order 1"],
            f"Check how y and its derivatives appear: <span class='ans'>{ex[1]}</span>.")

# ═════════════ M2 ═════════════
M[2] = dict(title="Separable and homogeneous equations", short="Separable, homogeneous", ref="Zill Ch. 2",
  goals=["Separate variables and integrate both sides.", "Solve homogeneous equations with \\(y=vx\\).", "Apply initial conditions."],
  lesson=r"""
<h3>1. Separable</h3>
<p>\(\dfrac{dy}{dx}=g(x)h(y)\Rightarrow\displaystyle\int\frac{dy}{h(y)}=\int g(x)\,dx+C\). Watch for lost solutions where \(h(y)=0\).</p>
<h3>2. Homogeneous (degree zero)</h3>
<p>\(\dfrac{dy}{dx}=F\!\left(\dfrac yx\right)\), or \(M\,dx+N\,dy=0\) with M, N homogeneous of the same degree. Substitute \(y=vx\), \(dy=v\,dx+x\,dv\); the equation becomes separable in \(v\) and \(x\).</p>
""" + box("example", "Worked examples", r"""
<p>\(y'=2xy\), \(y(0)=3\): \(\int\frac{dy}{y}=\int2x\,dx\Rightarrow y=3e^{x^2}\). At \(x=1\): <span class="ans">\(3e\approx8.155\)</span>.</p>
<p>\(y'=\frac{x+y}{x}\): \(v+xv'=1+v\Rightarrow v=\ln x+C\Rightarrow y=x\ln x+Cx\).</p>"""),
  formulas=fgrid([("Separable", r"\int\frac{dy}{h(y)}=\int g(x)dx"), ("Homogeneous", r"y=vx,\ dy=v\,dx+x\,dv"), ("Test", r"F(tx,ty)=t^nF(x,y)"),
                  ("Exponential growth", r"y'=ky\Rightarrow y=y_0e^{kx}")]))
C[2] = [
 (r"\(\frac{dy}{dx}=x^2y^3\) is", ["separable", "linear", "exact only", "homogeneous of degree zero"], r"\(g(x)h(y)\)."),
 (r"A homogeneous equation \(y'=F(y/x)\) is solved by substituting", [r"\(y=vx\)", r"\(y=e^v\)", r"\(v=y^{1-n}\)", r"\(x=\tan\theta\)"], r"Reduces to separable."),
 (r"\(M(x,y)=x^2+xy\) is homogeneous of degree", ["2", "1", "3", "0"], r"\(M(tx,ty)=t^2M\)."),
 (r"\(y'=ky\) has general solution", [r"\(y=Ce^{kx}\)", r"\(y=kx+C\)", r"\(y=Ce^{x/k}\)", r"\(y=C+e^{kx}\)"], r"Separable."),
 (r"\(y'=x/y\) with \(y(0)=2\) gives", [r"\(y^2-x^2=4\)", r"\(y^2+x^2=4\)", r"\(y=x+2\)", r"\(y=2e^x\)"], r"\(y\,dy=x\,dx\)."),
 (r"In separating variables, a solution lost by dividing by \(h(y)\) occurs where", [r"\(h(y)=0\)", r"\(g(x)=0\)", r"\(y=1\)", "nowhere"], r"Constant solutions."),
 (r"\(\frac{dy}{dx}=\frac{x+y}{x-y}\) is", ["homogeneous", "separable as written", "linear", "Bernoulli"], r"Ratio of degree-1 homogeneous functions."),
 (r"\(y'=e^{x+y}\) separates into", [r"\(e^{-y}dy=e^xdx\)", r"\(e^ydy=e^xdx\)", r"\(dy=e^{x}dx\)", "cannot be separated"], r"\(e^{x+y}=e^xe^y\)."),
 (r"\(y'=-y/x\) has solutions", [r"\(xy=C\)", r"\(y=Cx\)", r"\(y=C/x^2\)", r"\(y=Ce^{-x}\)"], r"\(\ln y=-\ln x+c\)."),
 (r"With \(y=vx\), \(dy/dx\) equals", [r"\(v+x\,dv/dx\)", r"\(dv/dx\)", r"\(x\,dv/dx\)", r"\(v\,dv/dx\)"], r"Product rule."),
 (r"\(y'=y^2\) with \(y(0)=1\) gives", [r"\(y=\frac{1}{1-x}\)", r"\(y=e^x\)", r"\(y=1+x\)", r"\(y=\frac1{1+x}\)"], r"\(-1/y=x-1\)."),
 (r"\(y'=\cos x\) with \(y(0)=1\) gives", [r"\(y=\sin x+1\)", r"\(y=\cos x\)", r"\(y=-\sin x+1\)", r"\(y=\sin x\)"], r"Direct integration."),
]
@tpl(2)
def t_sep_exp(r):
    k, y0, X = nz(r, 1, 3), nz(r, 1, 5), r.choice([1, sp.Rational(1, 2), 2])
    sol = y0 * sp.exp(k * x ** 2); check(lambda f: sp.diff(f, x) - 2 * k * x * f, sol)
    v = sol.subs(x, X)
    return ("sym", f"Solve \\(y'={2 * k}xy\\), \\(y(0)={y0}\\), and find \\(y({L(X)})\\).", v, [y0 * sp.exp(2 * k * X), y0 * sp.exp(k * X), y0 + k * X ** 2], f"\\(y={L(sol)}\\); \\(y({L(X)})=\\)<span class='ans'>{m(v)}</span> \\(\\approx{sig(fnum(v))}\\).")
@tpl(2)
def t_sep_xy(r):
    a, X = nz(r, 1, 5), nz(r, 1, 5); sol = sp.sqrt(x ** 2 + a ** 2); check(lambda f: f * sp.diff(f, x) - x, sol); v = sol.subs(x, X)
    return ("sym", f"Solve \\(\\dfrac{{dy}}{{dx}}=\\dfrac xy\\), \\(y(0)={a}\\) (y > 0). Find \\(y({X})\\).", v, [sp.sqrt(a ** 2 - X ** 2) if X < a else sp.Integer(X + a), sp.Integer(X + a), sp.sqrt(X ** 2 + a)], f"\\(y^2=x^2+{a * a}\\); \\(y({X})=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_sep_y2(r):
    y0, X = r.choice([1, 2, sp.Rational(1, 2)]), r.choice([sp.Rational(1, 4), sp.Rational(1, 3), sp.Rational(1, 2)])
    if y0 * X >= 1: X = sp.Rational(1, 4)
    sol = y0 / (1 - y0 * x); check(lambda f: sp.diff(f, x) - f ** 2, sol); v = sol.subs(x, X)
    return ("sym", f"Solve \\(y'=y^2\\), \\(y(0)={L(y0)}\\). Find \\(y({L(X)})\\).", v, [y0 / (1 + y0 * X), y0 * sp.exp(X), y0 + X], f"\\(-1/y=x-1/y_0\\Rightarrow y=\\dfrac{{y_0}}{{1-y_0x}}\\); \\(y({L(X)})=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_homog(r):
    c, X = r.randint(-2, 3), r.choice([sp.E, sp.E ** 2, 2])
    sol = x * sp.log(x) + c * x; check(lambda f: x * sp.diff(f, x) - (x + f), sol); v = sp.simplify(sol.subs(x, X))
    return ("sym", f"Solve \\(\\dfrac{{dy}}{{dx}}=\\dfrac{{x+y}}{{x}}\\) with \\(y(1)={c}\\). Find \\(y({L(X)})\\).", v, [sp.simplify(X * sp.log(X)), sp.simplify(X * (c + 1)), sp.simplify(sp.log(X) + c)],
            f"\\(y=vx\\): \\(v'x=1\\Rightarrow v=\\ln x+C\\); \\(y=x\\ln x+{c}x\\). \\(y({L(X)})=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_sep_cos(r):
    a, y0 = nz(r, 1, 4), r.randint(-3, 3); X = r.choice([sp.pi / 2, sp.pi / 6, sp.pi]); sol = sp.sin(a * x) / a + y0; v = sol.subs(x, X)
    return ("sym", f"Solve \\(y'=\\cos {a}x\\), \\(y(0)={y0}\\). Find \\(y({L(X)})\\).", sp.nsimplify(v), [sp.nsimplify(sp.sin(a * X) + y0), sp.nsimplify(-sp.sin(a * X) / a + y0), sp.nsimplify(sp.cos(a * X) + y0)],
            f"\\(y=\\tfrac{{\\sin {a}x}}{{{a}}}+{y0}\\); \\(y({L(X)})=\\)<span class='ans'>{m(sp.nsimplify(v))}</span>.")

# ═════════════ M3 ═════════════
M[3] = dict(title="Exact equations and integrating factors", short="Exact, integrating factors", ref="Zill Ch. 2",
  goals=["Test \\(M\\,dx+N\\,dy=0\\) for exactness.", "Find the potential function \\(F(x,y)=C\\).", "Use integrating factors that depend on x or y alone."],
  lesson=r"""
<h3>1. Exactness</h3>
<p>\(M\,dx+N\,dy=0\) is exact if \(\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}\). Then a function \(F\) exists with \(F_x=M\), \(F_y=N\), and the solution is \(F(x,y)=C\).</p>
<p>Recipe: \(F=\int M\,dx+g(y)\); choose \(g\) so \(F_y=N\).</p>
<h3>2. Integrating factors</h3>
<p>If \(\dfrac{M_y-N_x}{N}\) depends on \(x\) only: \(\mu=e^{\int\frac{M_y-N_x}{N}dx}\). If \(\dfrac{N_x-M_y}{M}\) depends on \(y\) only: \(\mu=e^{\int\frac{N_x-M_y}{M}dy}\). Multiply through and solve as exact.</p>
""" + box("example", "Worked example", r"""
<p>\((2xy+3)\,dx+(x^2+4y)\,dy=0\): \(M_y=2x=N_x\) ✓. \(F=x^2y+3x+g(y)\), \(F_y=x^2+g'=x^2+4y\Rightarrow g=2y^2\). Solution: <span class="ans">\(x^2y+3x+2y^2=C\)</span>.</p>"""),
  formulas=fgrid([("Exact test", r"M_y=N_x"), ("Potential", r"F_x=M,\ F_y=N"), ("Solution", r"F(x,y)=C"), ("μ(x)", r"\mu=e^{\int\frac{M_y-N_x}{N}dx}"), ("μ(y)", r"\mu=e^{\int\frac{N_x-M_y}{M}dy}")]))
C[3] = [
 (r"\(M\,dx+N\,dy=0\) is exact when", [r"\(M_y=N_x\)", r"\(M_x=N_y\)", r"\(M=N\)", r"\(M_y=-N_x\)"], r"Mixed partials of F agree."),
 (r"The solution of an exact equation is", [r"\(F(x,y)=C\)", r"\(y=Ce^x\)", r"\(M=N\)", r"\(F_x=0\)"], r"Level curves of the potential."),
 (r"If \((M_y-N_x)/N\) depends only on x, the integrating factor is", [r"\(e^{\int (M_y-N_x)/N\,dx}\)", r"\(e^{\int (N_x-M_y)/M\,dy}\)", r"\(1/(xM+yN)\)", r"\(x^ny^m\) always"], r"Standard."),
 (r"\(y\,dx+x\,dy=0\) has solution", [r"\(xy=C\)", r"\(x+y=C\)", r"\(y=Cx\)", r"\(x^2+y^2=C\)"], r"\(d(xy)=0\)."),
 (r"\(x\,dx+y\,dy=0\) has solution", [r"\(x^2+y^2=C\)", r"\(xy=C\)", r"\(y=Cx\)", r"\(x-y=C\)"], r"\(d(x^2+y^2)/2\)."),
 (r"\(\frac{x\,dy-y\,dx}{x^2}\) is the differential of", [r"\(y/x\)", r"\(x/y\)", r"\(\ln(xy)\)", r"\(xy\)"], r"Quotient rule."),
 (r"After multiplying by an integrating factor, the equation becomes", ["exact", "linear", "separable always", "homogeneous"], r"Purpose of μ."),
 (r"Is \((3x^2y)\,dx+(x^3+2y)\,dy=0\) exact?", ["yes", "no", "only if x = y", "only at the origin"], r"\(M_y=3x^2=N_x\)."),
 (r"Is \((y)\,dx+(2x)\,dy=0\) exact?", ["no", "yes", "only for y > 0", "it is not an ODE"], r"\(1\ne2\)."),
 (r"For an exact equation, \(F\) can be found by integrating", ["M with respect to x, then fixing g(y)", "M with respect to y", "N with respect to x only", "M·N"], r"Recipe."),
 (r"\(\frac{y\,dx-x\,dy}{y^2}\) is the differential of", [r"\(x/y\)", r"\(y/x\)", r"\(-x/y\)", r"\(xy\)"], r"\(d(x/y)\)."),
 (r"A linear first-order ODE written as \(M\,dx+N\,dy=0\) always has an integrating factor depending on", ["x only", "y only", "both", "neither"], r"\(e^{\int P\,dx}\)."),
]
@tpl(3)
def t_exactk(r):
    a, b = nz(r, 2, 5), nz(r, 1, 4); k = sp.Symbol("k")
    Mx, Nx = a * x * y_ ** 2 + b, k * x ** 2 * y_ + 1
    kv = sp.solve(sp.Eq(sp.diff(Mx, y_), sp.diff(Nx, x)), k)[0]
    return ("sym", f"For what k is \\(({L(Mx)})\\,dx+({L(Nx)})\\,dy=0\\) exact?", kv, [sp.Integer(a), sp.Integer(2 * a), kv / 2], f"\\(M_y={L(sp.diff(Mx, y_))}\\), \\(N_x=2kxy\\Rightarrow k=\\)<span class='ans'>{m(kv)}</span>.")
y_ = sp.Symbol("y", real=True)
@tpl(3)
def t_exactF(r):
    a, b, c = nz(r, 1, 4), nz(r, 1, 5), nz(r, 1, 3)
    F = a * x ** 2 * y_ + b * x + c * y_ ** 2; X, Yv = r.randint(0, 2), r.randint(1, 2); Cv = F.subs({x: X, y_: Yv})
    Mx, Nx = sp.diff(F, x), sp.diff(F, y_)
    opts = [m(sp.Eq(F, Cv)), m(sp.Eq(F, Cv + 1)), m(sp.Eq(a * x ** 2 * y_ + b * x, Cv)), m(sp.Eq(F + c * y_ ** 2, Cv))]
    return ("mcq", f"Solve \\(({L(Mx)})\\,dx+({L(Nx)})\\,dy=0\\) through \\(({X},{Yv})\\).", opts,
            f"\\(M_y=N_x={L(sp.diff(Mx, y_))}\\). \\(F={L(F)}\\); at \\(({X},{Yv})\\): \\(C={Cv}\\). <span class='ans'>{m(sp.Eq(F, Cv))}</span>")
@tpl(3)
def t_ifx(r):
    n = r.choice([1, 2, 3, -1])
    return ("mcq", f"An integrating factor for \\(y'+{L(n / x)}y=x^2\\) is", [f"\\({L(x ** n)}\\)", f"\\({L(x ** -n)}\\)", f"\\({ex(n)}\\)", f"\\({L(sp.log(x) * n)}\\)"],
            f"\\(\\mu=e^{{\\int {n}/x\\,dx}}=e^{{{n}\\ln x}}=\\)<span class='ans'>\\({L(x ** n)}\\)</span>.")
@tpl(3)
def t_exact_test(r):
    a, b = nz(r, 1, 4), nz(r, 1, 4); ok = r.random() < 0.5
    Mx = a * x * y_ + b; Nx = (sp.Rational(a, 2) * x ** 2 + y_) if ok else (a * x ** 2 + y_)
    ex = sp.simplify(sp.diff(Mx, y_) - sp.diff(Nx, x)) == 0
    return ("mcq", f"Is \\(({L(Mx)})\\,dx+({L(Nx)})\\,dy=0\\) exact?", [("yes" if ex else "no") + f", since \\(M_y={L(sp.diff(Mx, y_))}\\) and \\(N_x={L(sp.diff(Nx, x))}\\)", ("no" if ex else "yes"), "only for x > 0", "it cannot be tested"],
            f"Compare \\(M_y\\) and \\(N_x\\): <span class='ans'>{'exact' if ex else 'not exact'}</span>.")
@tpl(3)
def t_ify(r):
    return ("mcq", "An integrating factor for \\(y\\,dx+(2x-ye^y)\\,dy=0\\) is", ["\\(y\\)", "\\(x\\)", "\\(e^y\\)", "\\(1/y\\)"],
            "\\((N_x-M_y)/M=(2-1)/y=1/y\\Rightarrow\\mu=e^{\\int dy/y}=\\)<span class='ans'>\\(y\\)</span>.")

# ═════════════ M4 ═════════════
M[4] = dict(title="Linear first-order and Bernoulli equations", short="Linear, Bernoulli", ref="Zill Ch. 2",
  goals=["Solve \\(y'+P(x)y=Q(x)\\) with the integrating factor \\(e^{\\int P\\,dx}\\).", "Reduce Bernoulli equations to linear form."],
  lesson=r"""
<h3>1. Linear first-order</h3>
<p>Standard form \(y'+P(x)y=Q(x)\). Integrating factor \(\mu=e^{\int P\,dx}\). Then \((\mu y)'=\mu Q\), so</p>
\[y=\frac{1}{\mu}\left(\int\mu Q\,dx+C\right)\]
<h3>2. Bernoulli</h3>
<p>\(y'+P(x)y=Q(x)y^n\) (\(n\ne0,1\)). Substitute \(v=y^{1-n}\): \(v'+(1-n)Pv=(1-n)Q\), which is linear in \(v\).</p>
""" + box("trap", "Trap", r""r"<p>Put the equation in standard form first (coefficient of \(y'\) equal to 1) before reading off \(P(x)\).</p>""") + box("example", "Worked example", r"""
<p>\(y'+\frac1xy=x\), \(y(1)=1\): \(\mu=x\); \((xy)'=x^2\Rightarrow xy=\frac{x^3}{3}+C\). \(C=\frac23\): \(y=\frac{x^2}{3}+\frac{2}{3x}\). At \(x=2\): <span class="ans">5/3</span>.</p>"""),
  formulas=fgrid([("Standard form", r"y'+P(x)y=Q(x)"), ("Integrating factor", r"\mu=e^{\int P\,dx}"), ("Solution", r"y=\frac1\mu\Big(\int\mu Q\,dx+C\Big)"),
                  ("Bernoulli", r"v=y^{1-n}"), ("Constant coefficients", r"y'+ay=b\Rightarrow y=\tfrac ba+Ce^{-ax}")]))
C[4] = [
 (r"The integrating factor of \(y'+P(x)y=Q(x)\) is", [r"\(e^{\int P\,dx}\)", r"\(e^{\int Q\,dx}\)", r"\(e^{-\int P\,dx}\)", r"\(\int P\,dx\)"], r"Standard."),
 (r"Bernoulli's equation \(y'+Py=Qy^n\) uses the substitution", [r"\(v=y^{1-n}\)", r"\(v=y^n\)", r"\(y=vx\)", r"\(v=y'\)"], r"Makes it linear."),
 (r"\(y'+2y=0\) has solution", [r"\(y=Ce^{-2x}\)", r"\(y=Ce^{2x}\)", r"\(y=-2x+C\)", r"\(y=Cx^{-2}\)"], r"Separable."),
 (r"The steady-state solution of \(y'+ay=b\) (a > 0) is", [r"\(b/a\)", r"\(a/b\)", r"\(b\)", "0"], r"Transient decays."),
 (r"\(xy'+y=x^2\) in standard form has \(P(x)=\)", [r"\(1/x\)", r"\(x\)", "1", r"\(x^2\)"], r"Divide by x."),
 (r"\(y'=y+y^2\) is a", ["Bernoulli equation", "linear equation", "exact equation only", "homogeneous equation"], r"n = 2."),
 (r"For \(y'+Py=Qy^3\), the substitution is", [r"\(v=y^{-2}\)", r"\(v=y^3\)", r"\(v=y^2\)", r"\(v=1/y\)"], r"\(1-n=-2\)."),
 (r"After multiplying \(y'+Py=Q\) by \(\mu\), the left side equals", [r"\((\mu y)'\)", r"\(\mu'y\)", r"\(\mu y'\)", r"\((\mu+y)'\)"], r"Product rule in reverse."),
 (r"A linear first-order ODE has a general solution with", ["one arbitrary constant", "two constants", "no constants", "infinitely many"], r"First order."),
 (r"\(y'-\frac2xy=0\) has solution", [r"\(y=Cx^2\)", r"\(y=Cx^{-2}\)", r"\(y=Ce^{2x}\)", r"\(y=2\ln x+C\)"], r"\(\mu=x^{-2}\)."),
 (r"\(y'+y=e^{-x}\) has particular solution", [r"\(xe^{-x}\)", r"\(e^{-x}\)", r"\(\tfrac12e^{-x}\)", r"\(e^{x}\)"], r"\((e^xy)'=1\)."),
 (r"Bernoulli with n = 0 or n = 1 is", ["already linear", "nonlinear", "exact", "unsolvable"], r"Special cases."),
]
@tpl(4)
def t_lin_const(r):
    a, b = nz(r, 1, 4), nz(r, 1, 9); X = r.choice([1, 2, sp.Rational(1, 2)]); sol = sp.Rational(b, a) * (1 - sp.exp(-a * x))
    check(lambda f: sp.diff(f, x) + a * f - b, sol); v = sol.subs(x, X)
    return ("sym", f"Solve \\(y'+{a}y={b}\\), \\(y(0)=0\\). Find \\(y({L(X)})\\).", v, [sp.Rational(b, a) * sp.exp(-a * X), b * (1 - sp.exp(-a * X)), sp.Rational(b, a) * (1 + sp.exp(-a * X))],
            f"\\(y={L(sol)}\\); \\(y({L(X)})=\\)<span class='ans'>{m(v)}</span> \\(\\approx{sig(fnum(v))}\\).")
@tpl(4)
def t_lin_x(r):
    y1 = nz(r, 1, 3); X = r.choice([2, 3]); Cv = y1 - sp.Rational(1, 3); sol = x ** 2 / 3 + Cv / x
    check(lambda f: sp.diff(f, x) + f / x - x, sol); v = sol.subs(x, X)
    return ("sym", f"Solve \\(y'+\\dfrac1xy=x\\), \\(y(1)={y1}\\). Find \\(y({X})\\).", v, [sp.Rational(X ** 2, 3) + y1, sp.Rational(X ** 2, 2) + Cv / X, sp.Rational(X ** 2, 3)], f"\\(\\mu=x\\); \\(xy=\\tfrac{{x^3}}{{3}}+C\\), \\(C={L(Cv)}\\); \\(y({X})=\\)<span class='ans'>{m(v)}</span>.")
@tpl(4)
def t_lin_exp(r):
    a, k = nz(r, 1, 3), nz(r, 1, 3)
    if k == -a: k += 1
    yp = sp.exp(k * x) / (k + a); check(lambda f: sp.diff(f, x) + a * f - sp.exp(k * x), yp)
    return ("sym", f"A particular solution of \\(y'+{a}y={ex(k)}\\) is", yp, [sp.exp(k * x) / k, sp.exp(k * x) / (a - k) if a != k else sp.exp(k * x) * 2, sp.exp(k * x) / a], f"Try \\(A{ex(k)}\\): \\(A({k}+{a})=1\\). <span class='ans'>{m(yp)}</span>", lambda s_: "y_p=" + s_)
@tpl(4)
def t_bern(r):
    n = r.choice([2, 3, 4, -1, sp.Rational(1, 2)])
    return ("sym", f"For the Bernoulli equation \\(y'+P(x)y=Q(x)y^{{{L(n)}}}\\), the substitution \\(v=y^p\\) uses p =", 1 - sp.sympify(n), [sp.sympify(n), sp.sympify(n) - 1, 1 / sp.sympify(n)], f"\\(p=1-n=\\)<span class='ans'>{m(1 - sp.sympify(n))}</span>.")
@tpl(4)
def t_lin_mu(r):
    a = nz(r, 1, 4)
    return ("sym", f"The integrating factor of \\(y'+{2 * a}xy=x\\) is", sp.exp(a * x ** 2), [sp.exp(2 * a * x), sp.exp(-a * x ** 2), sp.exp(2 * a * x ** 2)], f"\\(e^{{\\int {2 * a}x\\,dx}}=\\)<span class='ans'>{m(sp.exp(a * x ** 2))}</span>.")

# ═════════════ M5 ═════════════
M[5] = dict(title="First-order applications", short="First-order applications", ref="Zill Ch. 3",
  goals=["Model growth/decay and half-life.", "Apply Newton's law of cooling.", "Solve mixing-tank and RC/RL circuit problems."],
  lesson=r"""
<h3>1. Growth and decay</h3>
<p>\(\dfrac{dN}{dt}=kN\Rightarrow N=N_0e^{kt}\). Half-life \(T_{1/2}=\dfrac{\ln2}{|k|}\); doubling time \(\dfrac{\ln2}{k}\). Radiocarbon: \(T_{1/2}\approx5730\) years.</p>
<h3>2. Newton's law of cooling</h3>
<p>\(\dfrac{dT}{dt}=-k(T-T_s)\Rightarrow T=T_s+(T_0-T_s)e^{-kt}\). Find \(k\) from one reading, then answer the question.</p>
<h3>3. Mixing</h3>
<p>Salt amount \(A(t)\): \(\dfrac{dA}{dt}=(\text{rate in})(\text{conc. in})-(\text{rate out})\dfrac{A}{V(t)}\). With equal in/out rates \(r\) and pure water in: \(A=A_0e^{-rt/V}\).</p>
<h3>4. Circuits</h3>
<p>RC: \(Rq'+q/C=E\Rightarrow q=CE(1-e^{-t/RC})\). RL: \(Li'+Ri=E\Rightarrow i=\frac ER(1-e^{-Rt/L})\).</p>
""" + box("example", "Worked example", r"""
<p>A 90 °C cup cools to 70 °C in 10 min in a 20 °C room. \(e^{-10k}=\frac{50}{70}\Rightarrow k=0.03365\). Time to 40 °C: \(t=\frac{\ln(70/20)}{k}=\)<span class="ans">37.2 min</span>.</p>"""),
  formulas=fgrid([("Growth / decay", r"N=N_0e^{kt}"), ("Half-life", r"T_{1/2}=\frac{\ln2}{|k|}"), ("Cooling", r"T=T_s+(T_0-T_s)e^{-kt}"),
                  ("Mixing (pure in)", r"A=A_0e^{-rt/V}"), ("RC charge", r"q=CE(1-e^{-t/RC})"), ("RL current", r"i=\frac ER(1-e^{-Rt/L})")]))
C[5] = [
 (r"Half-life is related to the decay constant k by", [r"\(T=\ln2/k\)", r"\(T=k/\ln2\)", r"\(T=2/k\)", r"\(T=e^{k}/2\)"], r"\(e^{-kT}=1/2\)."),
 (r"Newton's law of cooling states the rate of change of temperature is proportional to", ["the difference from the surroundings", "the temperature itself", "time", "the square of the difference"], r"\(T-T_s\)."),
 (r"In a decay model, after three half-lives the fraction remaining is", ["1/8", "1/3", "1/6", "1/4"], r"\((1/2)^3\)."),
 (r"A population growing at 5% continuously doubles in about", ["13.9 years", "20 years", "10 years", "5 years"], r"\(\ln2/0.05\)."),
 (r"In a mixing problem with equal inflow and outflow rates, the volume", ["stays constant", "increases", "decreases", "oscillates"], r"In = out."),
 (r"The concentration leaving a well-stirred tank is", [r"\(A(t)/V(t)\)", "the inflow concentration", "zero", "constant"], r"Well-mixed assumption."),
 (r"Radiocarbon dating uses a half-life of about", ["5730 years", "1600 years", "4.5 billion years", "24 000 years"], r"C-14."),
 (r"The time constant of an RL circuit is", [r"\(L/R\)", r"\(RL\)", r"\(R/L\)", r"\(RC\)"], r"First-order linear."),
 (r"As \(t\to\infty\), an object cooling in a room approaches", ["the room temperature", "0 °C", "its initial temperature", "infinity"], r"\(e^{-kt}\to0\)."),
 (r"Logistic growth \(P'=kP(1-P/K)\) approaches", ["the carrying capacity K", "zero", "infinity", "K/2"], r"Stable equilibrium."),
 (r"Compound interest compounded continuously gives", [r"\(A=Pe^{rt}\)", r"\(A=P(1+r)^t\)", r"\(A=P+rt\)", r"\(A=Pe^{-rt}\)"], r"Growth model."),
 (r"In the logistic model, growth is fastest when P equals", ["K/2", "K", "0", "2K"], r"Maximum of \(P(1-P/K)\)."),
]
@tpl(5)
def t_halflife(r):
    T_, t_ = r.choice([5, 10, 20, 30, 50, 5730]), r.choice([1, 2, 3, 1.5, 0.5]); frac = 0.5 ** t_
    return ("num", f"A substance has a half-life of {T_} years. What fraction remains after {sig(t_ * T_)} years?", frac, [1 - frac, 0.5 * t_, frac * 2], None, f"\\((1/2)^{{t/T}}=(1/2)^{{{sig(t_)}}}=\\)<span class='ans'>{sig(frac)}</span>.")
@tpl(5)
def t_decay_k(r):
    N0, Nt, t_ = 100, r.choice([80, 75, 60, 50, 90]), r.choice([1, 2, 5, 10]); k = math.log(N0 / Nt) / t_; T_ = math.log(2) / k
    return ("num", f"A sample decays from {N0} g to {Nt} g in {t_} h. Its half-life (h) is", T_, [t_ * N0 / Nt, 1 / k, T_ / math.log(2)], None, f"\\(k=\\ln({N0}/{Nt})/{t_}={sig(k)}\\); \\(T=\\ln2/k=\\)<span class='ans'>{sig(T_)}</span> h.")
@tpl(5)
def t_cool(r):
    T0, Ts, T1, t1, Tq = r.choice([(90, 20, 70, 10, 40), (100, 25, 80, 5, 50), (80, 30, 60, 10, 40), (95, 15, 75, 8, 35), (200, 30, 150, 15, 60)])
    k = math.log((T0 - Ts) / (T1 - Ts)) / t1; tq = math.log((T0 - Ts) / (Tq - Ts)) / k
    return ("num", f"A body at {T0} °C cools to {T1} °C in {t1} min in a {Ts} °C room. When (min) does it reach {Tq} °C?", tq, [t1 * (T0 - Tq) / (T0 - T1), math.log(T0 / Tq) / k, tq / 2], None,
            f"\\(k=\\tfrac1{{{t1}}}\\ln\\tfrac{{{T0 - Ts}}}{{{T1 - Ts}}}={sig(k)}\\); \\(t=\\tfrac1k\\ln\\tfrac{{{T0 - Ts}}}{{{Tq - Ts}}}=\\)<span class='ans'>{sig(tq)}</span> min.")
@tpl(5)
def t_mix(r):
    V, A0, rate, t_ = r.choice([100, 200, 500, 1000]), r.choice([10, 20, 50]), r.choice([2, 5, 10]), r.choice([10, 20, 30, 60])
    A = A0 * math.exp(-rate * t_ / V)
    return ("num", f"A tank holds {V} L of brine with {A0} kg of salt. Pure water flows in at {rate} L/min and the mixture flows out at the same rate. Salt (kg) after {t_} min:", A, [A0 * (1 - rate * t_ / V), A0 * math.exp(-rate * t_), A0 - A], None,
            f"\\(A=A_0e^{{-rt/V}}={A0}e^{{-{rate}({t_})/{V}}}=\\)<span class='ans'>{sig(A)}</span> kg.")
@tpl(5)
def t_double(r):
    pct = r.choice([2, 3, 4, 5, 6, 8, 10]); T_ = math.log(2) / (pct / 100)
    return ("num", f"A population grows continuously at {pct}% per year. Its doubling time (years) is", T_, [100 / pct, 72 / pct * 1.2, math.log(2) * pct], None, f"\\(\\ln2/{pct / 100}=\\)<span class='ans'>{sig(T_)}</span> years.")
@tpl(5)
def t_rc_q(r):
    R_, Cc, E, t_ = r.choice([1e3, 10e3]), r.choice([10e-6, 100e-6]), r.choice([6, 12, 24]), r.choice([0.005, 0.01, 0.5, 1]); tau = R_ * Cc
    if t_ / tau > 6 or t_ / tau < 0.2: t_ = tau
    q = Cc * E * (1 - math.exp(-t_ / tau))
    return ("num", f"In an RC circuit \\(Rq'+q/C=E\\) with R = {sig(R_)} Ω, C = {sig(Cc * 1e6)} µF, E = {E} V and q(0) = 0, find q (µC) at t = {sig(t_)} s.", q * 1e6, [Cc * E * 1e6, Cc * E * math.exp(-t_ / tau) * 1e6, q * 1e6 * 2], None,
            f"\\(q=CE(1-e^{{-t/RC}})\\), \\(RC={sig(tau)}\\) s: \\(q=\\)<span class='ans'>{sig(q * 1e6)}</span> µC.")

# ═════════════ M6 ═════════════
M[6] = dict(title="Higher-order linear homogeneous equations with constant coefficients", short="Homogeneous, constant coefficients", ref="Zill Ch. 4",
  goals=["Write the characteristic equation and find its roots.", "Build the general solution for real, repeated and complex roots.", "Solve initial value problems."],
  lesson=r"""
<p>For \(ay''+by'+cy=0\), try \(y=e^{mx}\): \(am^2+bm+c=0\).</p>
<ul><li>Distinct real roots: \(y=C_1e^{m_1x}+C_2e^{m_2x}\).</li><li>Repeated root \(m\): \(y=(C_1+C_2x)e^{mx}\).</li>
<li>Complex \(\alpha\pm\beta i\): \(y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)\).</li></ul>
<p>Higher order works the same way; a root of multiplicity k contributes \(e^{mx},xe^{mx},\ldots,x^{k-1}e^{mx}\).</p>
""" + box("tip", "Wronskian", r""r"<p>Solutions \(y_1,y_2\) are independent if \(W=y_1y_2'-y_1'y_2\ne0\). For \(e^{m_1x},e^{m_2x}\): \(W=(m_2-m_1)e^{(m_1+m_2)x}\).</p>""") + box("example", "Worked example", r"""
<p>\(y''-5y'+6y=0\), \(y(0)=1\), \(y'(0)=0\): \(m=2,3\); \(y=C_1e^{2x}+C_2e^{3x}\); \(C_1+C_2=1\), \(2C_1+3C_2=0\Rightarrow C_1=3,C_2=-2\). <span class="ans">\(y=3e^{2x}-2e^{3x}\)</span>.</p>"""),
  formulas=fgrid([("Characteristic", r"am^2+bm+c=0"), ("Distinct", r"C_1e^{m_1x}+C_2e^{m_2x}"), ("Repeated", r"(C_1+C_2x)e^{mx}"),
                  ("Complex", r"e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)"), ("Wronskian", r"W=y_1y_2'-y_1'y_2")]))
C[6] = [
 (r"The characteristic equation of \(y''+4y'+3y=0\) is", [r"\(m^2+4m+3=0\)", r"\(m^2+3m+4=0\)", r"\(m+4=0\)", r"\(4m^2+3=0\)"], r"Replace derivatives with powers of m."),
 (r"A repeated root m gives the solutions", [r"\(e^{mx}\) and \(xe^{mx}\)", r"\(e^{mx}\) and \(e^{-mx}\)", r"\(e^{mx}\) only", r"\(\cos mx\) and \(\sin mx\)"], r"Multiply by x."),
 (r"Roots \(\pm3i\) give", [r"\(C_1\cos3x+C_2\sin3x\)", r"\(C_1e^{3x}+C_2e^{-3x}\)", r"\((C_1+C_2x)e^{3x}\)", r"\(e^{3x}\cos x\)"], r"α = 0, β = 3."),
 (r"Roots \(-1\pm2i\) give", [r"\(e^{-x}(C_1\cos2x+C_2\sin2x)\)", r"\(e^{2x}(C_1\cos x+C_2\sin x)\)", r"\(C_1e^{-x}+C_2e^{2x}\)", r"\(e^{-x}(C_1+C_2x)\)"], r"\(e^{\alpha x}\)."),
 (r"\(y''+9y=0\) has period", [r"\(2\pi/3\)", r"\(2\pi/9\)", r"\(\pi/3\)", r"\(9\pi\)"], r"ω = 3."),
 (r"Two solutions are linearly independent if their Wronskian is", ["nonzero", "zero", "positive", "constant"], r"Abel's theorem."),
 (r"A fourth-order linear ODE has a general solution with", ["4 constants", "2 constants", "1 constant", "8 constants"], r"One per order."),
 (r"\(y''-y=0\) has solutions", [r"\(C_1e^x+C_2e^{-x}\)", r"\(C_1\cos x+C_2\sin x\)", r"\((C_1+C_2x)e^x\)", r"\(C_1+C_2x\)"], r"m = ±1."),
 (r"\(y''=0\) has general solution", [r"\(C_1+C_2x\)", r"\(C_1e^x\)", r"\(C_1\cos x\)", r"\(C_1x^2\)"], r"m = 0 repeated."),
 (r"The Wronskian of \(e^{2x}\) and \(e^{3x}\) is", [r"\(e^{5x}\)", r"\(e^{6x}\)", r"\(5e^{5x}\)", "0"], r"\((3-2)e^{5x}\)."),
 (r"For \(y''+by'+cy=0\) to have oscillating solutions you need", [r"\(b^2<4c\)", r"\(b^2>4c\)", r"\(b^2=4c\)", r"\(c<0\)"], r"Complex roots."),
 (r"\(\cosh x\) and \(\sinh x\) solve", [r"\(y''-y=0\)", r"\(y''+y=0\)", r"\(y'-y=0\)", r"\(y''+2y'+y=0\)"], r"Combinations of \(e^{\pm x}\)."),
]
@tpl(6)
def t_hom_distinct(r):
    a, b = sorted(r.sample(range(-4, 5), 2)); p, q = -(a + b), a * b; gen = C1 * sp.exp(a * x) + C2 * sp.exp(b * x)
    check(lambda f: sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f, gen)
    return ("sym", f"The general solution of \\(y''{co(p, "y'")}{co(q, "y")}=0\\) is", gen, [C1 * sp.exp(-a * x) + C2 * sp.exp(-b * x), (C1 + C2 * x) * sp.exp(a * x), C1 * sp.cos(a * x) + C2 * sp.sin(b * x) if a and b else C1 * sp.exp(p * x) + C2 * sp.exp(q * x)],
            f"\\(m^2{p:+d}m{q:+d}=0\\Rightarrow m={a},{b}\\). <span class='ans'>{m(gen)}</span>", lambda s_: "y=" + s_)
@tpl(6)
def t_hom_rep(r):
    a = nz(r, -4, 4); gen = (C1 + C2 * x) * sp.exp(a * x)
    check(lambda f: sp.diff(f, x, 2) - 2 * a * sp.diff(f, x) + a * a * f, gen)
    return ("sym", f"The general solution of \\(y''{co(-2 * a, "y'")}+{a * a}y=0\\) is", gen, [C1 * sp.exp(a * x) + C2 * sp.exp(-a * x), (C1 + C2 * x) * sp.exp(-a * x), C1 * sp.cos(a * x) + C2 * sp.sin(a * x)],
            f"\\((m{-a:+d})^2=0\\), repeated root \\({a}\\). <span class='ans'>{m(gen)}</span>", lambda s_: "y=" + s_)
@tpl(6)
def t_hom_cx(r):
    al, be = r.randint(-3, 3), nz(r, 1, 4); p, q = -2 * al, al * al + be * be; gen = sp.exp(al * x) * (C1 * sp.cos(be * x) + C2 * sp.sin(be * x))
    check(lambda f: sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f, gen)
    return ("sym", f"The general solution of \\(y''{co(p, "y'")}+{q}y=0\\) is", gen, [sp.exp(be * x) * (C1 * sp.cos(al * x) + C2 * sp.sin(al * x)), C1 * sp.exp((al + be) * x) + C2 * sp.exp((al - be) * x), sp.exp(-al * x) * (C1 * sp.cos(be * x) + C2 * sp.sin(be * x))],
            f"\\(m={al}\\pm{be}i\\). <span class='ans'>{m(gen)}</span>", lambda s_: "y=" + s_)
@tpl(6)
def t_hom_ivp(r):
    a, b = sorted(r.sample(range(-3, 4), 2)); y0, yp0 = r.randint(0, 3), r.randint(-3, 3)
    c2 = sp.Rational(yp0 - a * y0, b - a); c1 = y0 - c2; sol = c1 * sp.exp(a * x) + c2 * sp.exp(b * x)
    p, q = -(a + b), a * b; check(lambda f: sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f, sol); assert sol.subs(x, 0) == y0
    return ("sym", f"Solve \\(y''{co(p, "y'")}{co(q, "y")}=0\\), \\(y(0)={y0}\\), \\(y'(0)={yp0}\\).", sol, [c2 * sp.exp(a * x) + c1 * sp.exp(b * x), y0 * sp.exp(a * x) + yp0 * sp.exp(b * x), c1 * sp.exp(-a * x) + c2 * sp.exp(-b * x)],
            f"\\(m={a},{b}\\); \\(C_1+C_2={y0}\\), \\({a}C_1+{b}C_2={yp0}\\Rightarrow C_1={L(c1)},C_2={L(c2)}\\). <span class='ans'>{m(sol)}</span>", lambda s_: "y=" + s_)
@tpl(6)
def t_wron(r):
    a, b = sorted(r.sample([-3, -2, -1, 1, 2, 3, 4], 2)); W = (b - a) * sp.exp((a + b) * x)
    return ("sym", f"The Wronskian of \\({ex(a)}\\) and \\({ex(b)}\\) is", W, [sp.exp((a + b) * x), (a - b) * sp.exp((a + b) * x), a * b * sp.exp((a + b) * x)], f"\\(W=(m_2-m_1)e^{{(m_1+m_2)x}}=\\)<span class='ans'>{m(W)}</span>.", lambda s_: "W=" + s_)

# ═════════════ M7 ═════════════
M[7] = dict(title="Undetermined coefficients and variation of parameters", short="Nonhomogeneous equations", ref="Zill Ch. 4",
  goals=["Choose the trial form \\(y_p\\) for polynomial, exponential and sinusoidal forcing.", "Adjust the trial form when it duplicates a homogeneous solution.", "Use variation of parameters."],
  lesson=r"""
<p>General solution: \(y=y_c+y_p\) (complementary + particular).</p>
<h3>1. Undetermined coefficients</h3>
<table><tr><th>g(x)</th><th>Trial \(y_p\)</th></tr><tr><td>constant</td><td>\(A\)</td></tr><tr><td>\(x^n\)</td><td>\(A_nx^n+\cdots+A_0\)</td></tr>
<tr><td>\(e^{kx}\)</td><td>\(Ae^{kx}\)</td></tr><tr><td>\(\cos\omega x\) or \(\sin\omega x\)</td><td>\(A\cos\omega x+B\sin\omega x\)</td></tr></table>
<p>If a term of the trial form already solves the homogeneous equation, multiply the trial by \(x\) (or \(x^2\) for a double root).</p>
<p>Shortcut: for \(ay''+by'+cy=e^{kx}\), \(y_p=\dfrac{e^{kx}}{ak^2+bk+c}\) when the denominator is not 0.</p>
<h3>2. Variation of parameters</h3>
<p>For \(y''+P y'+Qy=g\) with \(y_c=C_1y_1+C_2y_2\): \(y_p=-y_1\displaystyle\int\frac{y_2g}{W}dx+y_2\int\frac{y_1g}{W}dx\). Works for any \(g\) (e.g. \(\sec x\), \(\tan x\)).</p>
""" + box("example", "Worked example", r"""
<p>\(y''-3y'+2y=e^{3x}\): \(y_p=\dfrac{e^{3x}}{9-9+2}=\)<span class="ans">\(\tfrac12e^{3x}\)</span>. For \(e^{x}\) (a root), use \(Axe^x\): \(A=-1\).</p>"""),
  formulas=fgrid([("Structure", r"y=y_c+y_p"), ("Exponential", r"y_p=\frac{e^{kx}}{ak^2+bk+c}"), ("Constant", r"y_p=\frac{g}{c}"), ("Resonance", r"\text{multiply trial by }x"),
                  ("Variation", r"y_p=-y_1\!\int\!\frac{y_2g}{W}+y_2\!\int\!\frac{y_1g}{W}")]))
C[7] = [
 (r"The general solution of a nonhomogeneous linear ODE is", [r"\(y_c+y_p\)", r"\(y_c\) only", r"\(y_p\) only", r"\(y_cy_p\)"], r"Superposition."),
 (r"For \(g(x)=e^{2x}\) where 2 is not a characteristic root, try", [r"\(Ae^{2x}\)", r"\(Axe^{2x}\)", r"\(A\cos2x\)", r"\(Ax^2\)"], r"Same form."),
 (r"For \(g(x)=\sin3x\), try", [r"\(A\cos3x+B\sin3x\)", r"\(A\sin3x\)", r"\(Ae^{3x}\)", r"\(Ax\sin3x\) always"], r"Both sin and cos."),
 (r"If the trial \(Ae^{kx}\) duplicates a homogeneous solution (simple root), use", [r"\(Axe^{kx}\)", r"\(Ae^{2kx}\)", r"\(Ax^2e^{kx}\)", r"\(A\)"], r"Multiply by x."),
 (r"For \(g(x)=x^2\) (0 not a root), try", [r"\(Ax^2+Bx+C\)", r"\(Ax^2\)", r"\(Ae^{x}\)", r"\(Ax^3\)"], r"Full polynomial."),
 (r"Variation of parameters requires", ["the Wronskian of the homogeneous solutions", "constant g(x)", "exactness", "Laplace transforms"], r"Formula uses W."),
 (r"Undetermined coefficients works for g(x) like", ["polynomials, exponentials, sines and cosines", r"\(\sec x\) and \(\ln x\)", "any function", r"\(1/x\) only"], r"Finite derivative families."),
 (r"\(y''+y=\sec x\) is best solved by", ["variation of parameters", "undetermined coefficients", "separation of variables", "exact equations"], r"sec has infinitely many derivative forms."),
 (r"For \(y''+4y=\cos2x\), the trial is", [r"\(x(A\cos2x+B\sin2x)\)", r"\(A\cos2x+B\sin2x\)", r"\(Ae^{2x}\)", r"\(Ax^2\cos2x\)"], r"Resonance: ±2i are roots."),
 (r"\(y''-2y'+y=e^x\) needs the trial", [r"\(Ax^2e^x\)", r"\(Axe^x\)", r"\(Ae^x\)", r"\(Ae^{-x}\)"], r"1 is a double root."),
 (r"A particular solution of \(y''+3y'+2y=4\) is", [r"\(y_p=2\)", r"\(y_p=4\)", r"\(y_p=4x\)", r"\(y_p=\tfrac43\)"], r"\(2A=4\)."),
 (r"The superposition principle for nonhomogeneous terms lets you", ["split g into parts and add the particular solutions", "ignore y_c", "multiply solutions", "drop constants"], r"Linearity."),
]
@tpl(7)
def t_yp_const(r):
    a, b = sorted(r.sample(range(-4, 5), 2))
    if a * b == 0: b += 6
    p, q = -(a + b), a * b; g = nz(r, 1, 12); yp = sp.Rational(g, q)
    return ("sym", f"A particular solution of \\(y''{co(p, "y'")}{co(q, "y")}={g}\\) is", yp, [sp.Integer(g), sp.Rational(g, p) if p else sp.Integer(-g), sp.Rational(g, 1) * x], f"\\(y_p=A\\): \\({q}A={g}\\). <span class='ans'>\\(y_p={L(yp)}\\)</span>", lambda s_: "y_p=" + s_)
@tpl(7)
def t_yp_exp(r):
    a, b = sorted(r.sample(range(-3, 4), 2)); p, q = -(a + b), a * b
    k = r.choice([v for v in range(-3, 5) if v not in (a, b, 0) and v * v + p * v + q != 0])
    den = k * k + p * k + q; yp = sp.exp(k * x) / den; check(lambda f: sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f - sp.exp(k * x), yp)
    return ("sym", f"A particular solution of \\(y''{co(p, "y'")}{co(q, "y")}={ex(k)}\\) is", yp, [sp.exp(k * x) / (k * k), sp.exp(k * x), sp.exp(k * x) / (k * k - p * k + q) if k * k - p * k + q not in (0, den) else 2 * yp],
            f"\\(y_p=\\dfrac{{{ex(k)}}}{{{k}^2{p:+d}({k}){q:+d}}}=\\)<span class='ans'>{m(yp)}</span>.", lambda s_: "y_p=" + s_)
@tpl(7)
def t_yp_res(r):
    a, b = sorted(r.sample(range(-3, 4), 2)); p, q = -(a + b), a * b; k = r.choice([a, b])
    A_ = sp.Rational(1, 2 * k + p); yp = A_ * x * sp.exp(k * x); check(lambda f: sp.diff(f, x, 2) + p * sp.diff(f, x) + q * f - sp.exp(k * x), yp)
    return ("sym", f"A particular solution of \\(y''{co(p, "y'")}{co(q, "y")}={ex(k)}\\) is", yp, [A_ * sp.exp(k * x), x * sp.exp(k * x), A_ * x ** 2 * sp.exp(k * x)],
            f"\\({ex(k)}\\) solves the homogeneous equation, so try \\(Ax{ex(k)}\\): \\(A=\\tfrac{{1}}{{2k{p:+d}}}={L(A_)}\\). <span class='ans'>{m(yp)}</span>", lambda s_: "y_p=" + s_)
@tpl(7)
def t_yp_trig(r):
    w0, w = nz(r, 1, 4), nz(r, 1, 5)
    if w == w0: w += 1
    yp = sp.cos(w * x) / (w0 ** 2 - w ** 2); check(lambda f: sp.diff(f, x, 2) + w0 ** 2 * f - sp.cos(w * x), yp)
    return ("sym", f"A particular solution of \\(y''+{w0 * w0}y=\\cos {w}x\\) is", yp, [sp.cos(w * x) / (w0 ** 2 + w ** 2), sp.sin(w * x) / (w0 ** 2 - w ** 2), x * sp.sin(w * x) / (2 * w)],
            f"Try \\(A\\cos{w}x\\): \\(A({w0 * w0}-{w * w})=1\\). <span class='ans'>{m(yp)}</span>", lambda s_: "y_p=" + s_)
@tpl(7)
def t_trialform(r):
    k = nz(r, 1, 4); mult = r.choice([0, 1, 2])
    if mult == 0: eq, right = f"y''-{2 * (k + 1)}y'+{(k + 1) ** 2}y={ex(k)}", f"\\(A{ex(k)}\\)"
    elif mult == 1: eq, right = f"y''-{2 * k + 1}y'+{k * (k + 1)}y={ex(k)}", f"\\(Ax{ex(k)}\\)"
    else: eq, right = f"y''-{2 * k}y'+{k * k}y={ex(k)}", f"\\(Ax^2{ex(k)}\\)"
    opts = [f"\\(A{ex(k)}\\)", f"\\(Ax{ex(k)}\\)", f"\\(Ax^2{ex(k)}\\)", f"\\(A\\cos{k}x+B\\sin{k}x\\)"]
    return ("mcq", f"The correct trial form of \\(y_p\\) for \\({eq}\\) is", [right] + [o for o in opts if o != right], f"\\({k}\\) is a root of multiplicity {mult}: multiply by \\(x^{mult}\\). <span class='ans'>{right}</span>")

# ═════════════ M8 ═════════════
M[8] = dict(title="Higher-order applications: spring-mass and RLC", short="Spring-mass, RLC", ref="Zill Ch. 5",
  goals=["Model free and damped vibrations \\(my''+cy'+ky=F(t)\\).", "Find natural frequency, period and damping type.", "Map the series RLC circuit onto the same equation."],
  lesson=r"""
<h3>1. Spring-mass</h3>
<p>\(my''+cy'+ky=F(t)\). Undamped free: \(\omega=\sqrt{k/m}\), period \(T=2\pi/\omega\), frequency \(f=\omega/2\pi\). Stiffness from a static stretch: \(k=mg/\delta\).</p>
<p>Damping: \(c^2-4mk>0\) overdamped, \(=0\) critical (\(c_c=2\sqrt{km}\)), \(<0\) underdamped with \(\omega_d=\sqrt{\omega^2-(c/2m)^2}\).</p>
<p>Undamped forcing at \(\omega\) causes <b>resonance</b>: amplitude grows like \(t\).</p>
<h3>2. Series RLC</h3>
<p>\(Lq''+Rq'+\frac1Cq=E(t)\): same form with \(m\to L\), \(c\to R\), \(k\to1/C\). Natural frequency \(\omega_0=1/\sqrt{LC}\).</p>
""" + box("example", "Worked example", r"""
<p>A 2 kg mass stretches a spring 0.0981 m. \(k=2(9.81)/0.0981=200\,\mathrm{N/m}\); \(\omega=\sqrt{200/2}=10\,\mathrm{rad/s}\); period \(T=\)<span class="ans">0.6283 s</span>. Critical damping \(c_c=2\sqrt{400}=40\,\mathrm{N\cdot s/m}\).</p>"""),
  formulas=fgrid([("Equation", r"my''+cy'+ky=F(t)"), ("Natural frequency", r"\omega=\sqrt{k/m}"), ("Period", r"T=\frac{2\pi}{\omega}"), ("Critical damping", r"c_c=2\sqrt{km}"),
                  ("Damped", r"\omega_d=\sqrt{\omega^2-(c/2m)^2}"), ("RLC", r"Lq''+Rq'+\tfrac{q}{C}=E")]))
C[8] = [
 (r"The natural angular frequency of an undamped spring-mass system is", [r"\(\sqrt{k/m}\)", r"\(\sqrt{m/k}\)", r"\(k/m\)", r"\(2\pi\sqrt{k/m}\)"], r"From \(m\omega^2=k\)."),
 (r"Critical damping occurs when", [r"\(c^2=4mk\)", r"\(c=0\)", r"\(c^2>4mk\)", r"\(c=k\)"], r"Repeated root."),
 (r"Resonance in an undamped system happens when the forcing frequency equals", ["the natural frequency", "zero", "twice the natural frequency", "the damping constant"], r"Amplitude grows."),
 (r"In the RLC analogy, the spring constant k corresponds to", [r"\(1/C\)", r"\(C\)", r"\(R\)", r"\(L\)"], r"Charge acts like displacement."),
 (r"In the RLC analogy, the mass m corresponds to", [r"\(L\)", r"\(R\)", r"\(C\)", r"\(1/L\)"], r"Inertia."),
 (r"Doubling the mass on a spring makes the period", [r"\(\sqrt2\) times larger", "twice as large", "half", "unchanged"], r"\(T\propto\sqrt m\)."),
 (r"An overdamped system", ["returns to equilibrium without oscillating", "oscillates forever", "oscillates with growing amplitude", "never returns"], r"Real roots."),
 (r"The spring constant from a static stretch δ under mass m is", [r"\(mg/\delta\)", r"\(m/\delta\)", r"\(\delta/mg\)", r"\(mg\delta\)"], r"Hooke at equilibrium."),
 (r"Underdamped motion has the form", [r"\(e^{-\lambda t}(c_1\cos\omega_dt+c_2\sin\omega_dt)\)", r"\(c_1e^{m_1t}+c_2e^{m_2t}\)", r"\((c_1+c_2t)e^{-\lambda t}\)", r"\(c_1\cos\omega t\) only"], r"Complex roots."),
 (r"With damping, the steady-state response to sinusoidal forcing is", ["a sinusoid at the forcing frequency", "zero", "at the natural frequency", "growing linearly"], r"Transient dies out."),
 (r"The natural frequency of an LC circuit is", [r"\(1/\sqrt{LC}\)", r"\(\sqrt{LC}\)", r"\(1/(LC)\)", r"\(R/2L\)"], r"\(k/m\to1/LC\)."),
 (r"Increasing damping c in an underdamped system makes \(\omega_d\)", ["smaller", "larger", "unchanged", "negative"], r"\(\omega_d=\sqrt{\omega^2-(c/2m)^2}\)."),
]
@tpl(8)
def t_omega(r):
    mm, kk = r.choice([0.5, 1, 2, 4, 5]), r.choice([8, 20, 50, 100, 200, 400]); w = math.sqrt(kk / mm)
    return ("num", f"A {mm} kg mass on a spring with k = {kk} N/m. The natural angular frequency (rad/s) is", w, [kk / mm, math.sqrt(mm / kk), w / (2 * math.pi)], None, f"\\(\\omega=\\sqrt{{k/m}}=\\)<span class='ans'>{sig(w)}</span> rad/s.")
@tpl(8)
def t_period(r):
    mm, d = r.choice([0.5, 1, 2, 4]), r.choice([0.05, 0.0981, 0.1, 0.2]); kk = mm * 9.81 / d; T_ = 2 * math.pi * math.sqrt(mm / kk)
    return ("num", f"A {mm} kg mass stretches a spring {d} m at rest. The period (s) of free oscillation is", T_, [2 * math.pi * math.sqrt(kk / mm), math.sqrt(mm / kk), 2 * math.pi * d], None,
            f"\\(k=mg/\\delta={sig(kk)}\\); \\(T=2\\pi\\sqrt{{m/k}}=2\\pi\\sqrt{{\\delta/g}}=\\)<span class='ans'>{sig(T_)}</span> s.")
@tpl(8)
def t_ccrit(r):
    mm, kk = r.choice([1, 2, 4, 5]), r.choice([16, 25, 50, 100]); cc = 2 * math.sqrt(kk * mm)
    return ("num", f"For m = {mm} kg and k = {kk} N/m, the critical damping coefficient (N·s/m) is", cc, [math.sqrt(kk * mm), 4 * kk * mm, 2 * kk / mm], None, f"\\(c_c=2\\sqrt{{km}}=\\)<span class='ans'>{sig(cc)}</span>.")
@tpl(8)
def t_dtype(r):
    mm, kk, c = r.choice([1, 2]), r.choice([8, 18, 50]), r.choice([2, 4, 8, 12, 20, 30]); disc = c * c - 4 * mm * kk
    ans = "overdamped" if disc > 0 else ("critically damped" if disc == 0 else "underdamped")
    return ("mcq", f"The system \\({mm}y''+{c}y'+{kk}y=0\\) is", [ans] + [x_ for x_ in ["overdamped", "critically damped", "underdamped", "undamped"] if x_ != ans][:3],
            f"\\(c^2-4mk={c * c}-{4 * mm * kk}={disc}\\): <span class='ans'>{ans}</span>.")
@tpl(8)
def t_wd(r):
    mm, kk, c = 1, r.choice([25, 100, 400]), r.choice([2, 4, 6, 8]); w = math.sqrt(kk / mm); lam = c / (2 * mm); wd = math.sqrt(w * w - lam * lam)
    return ("num", f"For \\(y''+{c}y'+{kk}y=0\\), the damped angular frequency (rad/s) is", wd, [w, math.sqrt(w * w + lam * lam), w - lam], None, f"\\(\\omega={sig(w)}\\), \\(\\lambda=c/2m={sig(lam)}\\); \\(\\omega_d=\\sqrt{{\\omega^2-\\lambda^2}}=\\)<span class='ans'>{sig(wd)}</span>.")
@tpl(8)
def t_lc(r):
    Lh, Cf = r.choice([0.1, 0.25, 1, 2]), r.choice([1e-6, 10e-6, 25e-6, 100e-6]); w = 1 / math.sqrt(Lh * Cf)
    return ("num", f"A series LC circuit has L = {Lh} H and C = {sig(Cf * 1e6)} µF. The natural angular frequency (rad/s) of the charge is", w, [1 / (Lh * Cf), math.sqrt(Lh * Cf), w / (2 * math.pi)], None, f"\\(\\omega_0=1/\\sqrt{{LC}}=\\)<span class='ans'>{sig(w)}</span> rad/s.")

# ═════════════ M9 ═════════════
M[9] = dict(title="Laplace transforms", short="Laplace transforms", ref="Zill Ch. 7",
  goals=["Transform polynomials, exponentials and sinusoids from the table.", "Use the first shifting theorem and \\(t\\,f(t)\\) rule.", "Transform derivatives with initial conditions."],
  lesson=r"""
\[\mathcal L\{f(t)\}=F(s)=\int_0^\infty e^{-st}f(t)\,dt\]
<table><tr><th>\(f(t)\)</th><th>\(F(s)\)</th></tr><tr><td>1</td><td>\(1/s\)</td></tr><tr><td>\(t^n\)</td><td>\(n!/s^{n+1}\)</td></tr><tr><td>\(e^{at}\)</td><td>\(1/(s-a)\)</td></tr>
<tr><td>\(\sin bt\)</td><td>\(b/(s^2+b^2)\)</td></tr><tr><td>\(\cos bt\)</td><td>\(s/(s^2+b^2)\)</td></tr><tr><td>\(\sinh bt\)</td><td>\(b/(s^2-b^2)\)</td></tr><tr><td>\(\cosh bt\)</td><td>\(s/(s^2-b^2)\)</td></tr></table>
<h3>Properties</h3>
<ul><li>Linearity. First shift: \(\mathcal L\{e^{at}f\}=F(s-a)\).</li><li>\(\mathcal L\{tf(t)\}=-F'(s)\).</li>
<li>Derivatives: \(\mathcal L\{y'\}=sY-y(0)\), \(\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)\).</li><li>Unit step: \(\mathcal L\{u(t-a)f(t-a)\}=e^{-as}F(s)\).</li></ul>
""" + box("example", "Worked example", r"""
<p>\(\mathcal L\{e^{-2t}\cos3t\}=\dfrac{s+2}{(s+2)^2+9}\). \(\mathcal L\{t\sin t\}=-\dfrac{d}{ds}\dfrac{1}{s^2+1}=\)<span class="ans">\(\dfrac{2s}{(s^2+1)^2}\)</span>.</p>"""),
  formulas=fgrid([("Power", r"\mathcal L\{t^n\}=\frac{n!}{s^{n+1}}"), ("Exponential", r"\frac1{s-a}"), ("sin / cos", r"\frac{b}{s^2+b^2},\ \frac{s}{s^2+b^2}"),
                  ("Shift", r"\mathcal L\{e^{at}f\}=F(s-a)"), ("t·f", r"\mathcal L\{tf\}=-F'(s)"), ("Derivative", r"\mathcal L\{y''\}=s^2Y-sy_0-y_0'"), ("Step", r"e^{-as}F(s)")]))
C[9] = [
 (r"\(\mathcal L\{1\}\) equals", [r"\(1/s\)", "1", r"\(s\)", r"\(1/s^2\)"], r"Table."),
 (r"\(\mathcal L\{e^{at}\}\) equals", [r"\(1/(s-a)\)", r"\(1/(s+a)\)", r"\(a/s\)", r"\(e^{as}\)"], r"Table."),
 (r"\(\mathcal L\{\sin bt\}\) equals", [r"\(b/(s^2+b^2)\)", r"\(s/(s^2+b^2)\)", r"\(b/(s^2-b^2)\)", r"\(1/(s^2+b^2)\)"], r"Table."),
 (r"\(\mathcal L\{\cos bt\}\) equals", [r"\(s/(s^2+b^2)\)", r"\(b/(s^2+b^2)\)", r"\(s/(s^2-b^2)\)", r"\(1/(s+b)\)"], r"Table."),
 (r"The first shifting theorem states \(\mathcal L\{e^{at}f(t)\}=\)", [r"\(F(s-a)\)", r"\(F(s+a)\)", r"\(e^{-as}F(s)\)", r"\(aF(s)\)"], r"Shift in s."),
 (r"\(\mathcal L\{y'\}\) equals", [r"\(sY(s)-y(0)\)", r"\(sY(s)\)", r"\(Y(s)/s\)", r"\(s^2Y-y(0)\)"], r"Integration by parts."),
 (r"\(\mathcal L\{tf(t)\}\) equals", [r"\(-F'(s)\)", r"\(F'(s)\)", r"\(sF(s)\)", r"\(F(s)/s\)"], r"Differentiation in s."),
 (r"\(\mathcal L\{u(t-a)f(t-a)\}\) equals", [r"\(e^{-as}F(s)\)", r"\(F(s-a)\)", r"\(e^{as}F(s)\)", r"\(F(s)/a\)"], r"Second shifting theorem."),
 (r"\(\mathcal L\{t^3\}\) equals", [r"\(6/s^4\)", r"\(3/s^4\)", r"\(6/s^3\)", r"\(1/s^4\)"], r"\(3!/s^4\)."),
 (r"\(\mathcal L\{\cosh bt\}\) equals", [r"\(s/(s^2-b^2)\)", r"\(s/(s^2+b^2)\)", r"\(b/(s^2-b^2)\)", r"\(1/(s-b)\)"], r"Table."),
 (r"\(\mathcal L\{\delta(t)\}\) equals", ["1", "0", r"\(1/s\)", r"\(s\)"], r"Impulse."),
 (r"The Laplace transform turns a linear ODE with constant coefficients into", ["an algebraic equation in s", "a PDE", "a nonlinear ODE", "an integral equation in t"], r"Main advantage."),
]
s_ = sp.Symbol("s", positive=True)
@tpl(9)
def t_lt_poly(r):
    n, c = r.choice([1, 2, 3, 4]), nz(r, 1, 5); F = c * sp.factorial(n) / s_ ** (n + 1)
    return ("sym", f"Find \\(\\mathcal L\\{{{L(c * t ** n)}\\}}\\).", F, [c * n / s_ ** (n + 1), c * sp.factorial(n) / s_ ** n, c / s_ ** (n + 1)], f"\\({c}\\cdot\\dfrac{{{n}!}}{{s^{{{n + 1}}}}}=\\)<span class='ans'>{m(F)}</span>.", lambda q: "F(s)=" + q)
@tpl(9)
def t_lt_trig(r):
    b, fn = nz(r, 1, 6), r.choice(["sin", "cos"]); F = b / (s_ ** 2 + b ** 2) if fn == "sin" else s_ / (s_ ** 2 + b ** 2)
    alt = s_ / (s_ ** 2 + b ** 2) if fn == "sin" else b / (s_ ** 2 + b ** 2)
    return ("sym", f"Find \\(\\mathcal L\\{{\\{fn} {b}t\\}}\\).", F, [alt, F.subs(s_ ** 2 + b ** 2, s_ ** 2 - b ** 2) if False else (b / (s_ ** 2 - b ** 2) if fn == "sin" else s_ / (s_ ** 2 - b ** 2)), 1 / (s_ ** 2 + b ** 2)],
            f"Table: <span class='ans'>{m(F)}</span>.", lambda q: "F(s)=" + q)
@tpl(9)
def t_lt_shift(r):
    a, b = nz(r, -4, 4), nz(r, 1, 5); F = b / ((s_ - a) ** 2 + b ** 2)
    return ("sym", f"Find \\(\\mathcal L\\{{{ex(a, t)}\\sin {b}t\\}}\\).", F, [b / ((s_ + a) ** 2 + b ** 2), b / (s_ ** 2 + b ** 2) / (s_ - a), (s_ - a) / ((s_ - a) ** 2 + b ** 2)],
            f"Shift \\(s\\to s-({a})\\) in \\(\\tfrac{{{b}}}{{s^2+{b * b}}}\\): <span class='ans'>{m(F)}</span>.", lambda q: "F(s)=" + q)
@tpl(9)
def t_lt_exp(r):
    a, c = nz(r, -5, 5), nz(r, 1, 6); F = c / (s_ - a)
    return ("sym", f"Find \\(\\mathcal L\\{{{c}{ex(a, t)}\\}}\\).", F, [c / (s_ + a), sp.Integer(c) / s_ - a, c * a / s_], f"\\(\\dfrac{{{c}}}{{s-({a})}}\\): <span class='ans'>{m(F)}</span>.", lambda q: "F(s)=" + q)
@tpl(9)
def t_lt_tsin(r):
    b = nz(r, 1, 4); F = sp.simplify(-sp.diff(b / (s_ ** 2 + b ** 2), s_))
    return ("sym", f"Find \\(\\mathcal L\\{{t\\sin {b}t\\}}\\).", F, [sp.diff(b / (s_ ** 2 + b ** 2), s_), b / (s_ ** 2 + b ** 2) / s_ ** 2, (s_ ** 2 - b ** 2) / (s_ ** 2 + b ** 2) ** 2],
            f"\\(-\\dfrac{{d}}{{ds}}\\dfrac{{{b}}}{{s^2+{b * b}}}=\\)<span class='ans'>{m(F)}</span>.", lambda q: "F(s)=" + q)
@tpl(9)
def t_lt_deriv(r):
    y0, yp0 = r.randint(-3, 3), r.randint(-3, 3); Ys = sp.Symbol("Y")
    e = s_ ** 2 * Ys - s_ * y0 - yp0
    return ("sym", f"If \\(y(0)={y0}\\) and \\(y'(0)={yp0}\\), then \\(\\mathcal L\\{{y''\\}}\\) equals", e, [s_ ** 2 * Ys - y0 - s_ * yp0, s_ ** 2 * Ys + s_ * y0 + yp0, s_ * Ys - y0],
            f"\\(s^2Y-sy(0)-y'(0)\\): <span class='ans'>{m(e)}</span>.")

# ═════════════ M10 ═════════════
M[10] = dict(title="Inverse Laplace transforms and initial value problems", short="Inverse Laplace, IVPs", ref="Zill Ch. 7",
  goals=["Invert transforms with tables, completing the square and partial fractions.", "Solve linear IVPs with Laplace transforms.", "Use the convolution theorem."],
  lesson=r"""
<h3>1. Inverting</h3>
<ul><li>Match the table: \(\frac{1}{s-a}\to e^{at}\), \(\frac{s}{s^2+b^2}\to\cos bt\).</li><li>Complete the square: \(\frac{s+2}{s^2+4s+13}=\frac{s+2}{(s+2)^2+9}\to e^{-2t}\cos3t\).</li>
<li>Partial fractions: \(\frac{1}{(s-a)(s-b)}=\frac{1}{a-b}\left(\frac1{s-a}-\frac1{s-b}\right)\to\frac{e^{at}-e^{bt}}{a-b}\).</li></ul>
<h3>2. Solving an IVP</h3>
<ol><li>Transform both sides using the derivative rules (initial values enter here).</li><li>Solve for \(Y(s)\).</li><li>Invert.</li></ol>
<p>Convolution: \(\mathcal L^{-1}\{F(s)G(s)\}=\displaystyle\int_0^tf(\tau)g(t-\tau)\,d\tau\).</p>
""" + box("example", "Worked example", r"""
<p>\(y'+2y=0\), \(y(0)=3\): \(sY-3+2Y=0\Rightarrow Y=\frac{3}{s+2}\Rightarrow y=\)<span class="ans">\(3e^{-2t}\)</span>.</p>
<p>\(y''+4y=0\), \(y(0)=1\), \(y'(0)=2\): \(Y=\frac{s+2}{s^2+4}\Rightarrow y=\cos2t+\sin2t\).</p>"""),
  formulas=fgrid([("Exponential", r"\mathcal L^{-1}\Big\{\frac1{s-a}\Big\}=e^{at}"), ("Shifted cos", r"\frac{s-a}{(s-a)^2+b^2}\to e^{at}\cos bt"),
                  ("Two poles", r"\frac{1}{(s-a)(s-b)}\to\frac{e^{at}-e^{bt}}{a-b}"), ("Convolution", r"F G\to\int_0^tf(\tau)g(t-\tau)d\tau"), ("Repeated pole", r"\frac{1}{(s-a)^2}\to te^{at}")]))
C[10] = [
 (r"\(\mathcal L^{-1}\{1/s^2\}\) equals", [r"\(t\)", "1", r"\(t^2\)", r"\(e^{t}\)"], r"Table."),
 (r"\(\mathcal L^{-1}\{\frac{1}{(s-a)^2}\}\) equals", [r"\(te^{at}\)", r"\(e^{at}\)", r"\(t^2e^{at}\)", r"\(e^{2at}\)"], r"Shift of \(1/s^2\)."),
 (r"\(\mathcal L^{-1}\{\frac{s}{s^2+9}\}\) equals", [r"\(\cos3t\)", r"\(\sin3t\)", r"\(\tfrac13\sin3t\)", r"\(\cosh3t\)"], r"Table."),
 (r"\(\mathcal L^{-1}\{\frac{1}{s^2+9}\}\) equals", [r"\(\tfrac13\sin3t\)", r"\(\sin3t\)", r"\(\cos3t\)", r"\(3\sin3t\)"], r"Need b on top."),
 (r"To invert \(\frac{s+1}{s^2+2s+5}\), first", ["complete the square", "use the convolution theorem", "differentiate", "multiply by s"], r"\((s+1)^2+4\)."),
 (r"The convolution theorem says \(\mathcal L\{f*g\}=\)", [r"\(F(s)G(s)\)", r"\(F(s)+G(s)\)", r"\(F(s)/G(s)\)", r"\(F(G(s))\)"], r"Products in s."),
 (r"In solving an IVP by Laplace, initial conditions enter", ["when transforming derivatives", "at the end only", "never", "through convolution"], r"\(sY-y(0)\)."),
 (r"\(\mathcal L^{-1}\{e^{-2s}/s\}\) equals", [r"\(u(t-2)\)", r"\(e^{-2t}\)", r"\(t-2\)", r"\(\delta(t-2)\)"], r"Second shift of 1/s."),
 (r"\(\mathcal L^{-1}\{\frac{1}{s(s+1)}\}\) equals", [r"\(1-e^{-t}\)", r"\(e^{-t}\)", r"\(1+e^{-t}\)", r"\(te^{-t}\)"], r"Partial fractions."),
 (r"\(\mathcal L^{-1}\{\frac{2}{s^3}\}\) equals", [r"\(t^2\)", r"\(2t^2\)", r"\(t^3\)", r"\(t\)"], r"\(2!/s^3\)."),
 (r"\(\mathcal L^{-1}\{\frac{1}{s^2-1}\}\) equals", [r"\(\sinh t\)", r"\(\sin t\)", r"\(\cosh t\)", r"\(e^{t}\)"], r"Table."),
 (r"After transforming an IVP, you solve for Y(s) by", ["algebra", "integration", "differentiation", "separation of variables"], r"Algebraic equation."),
]
@tpl(10)
def t_il_two(r):
    a, b = sorted(r.sample(range(-3, 4), 2)); f = (sp.exp(a * t) - sp.exp(b * t)) / (a - b)
    return ("sym", f"Find \\(\\mathcal L^{{-1}}\\left\\{{\\dfrac{{1}}{{{L((s_ - a) * (s_ - b))}}}\\right\\}}\\).", sp.simplify(f), [sp.exp(a * t) + sp.exp(b * t), sp.exp(a * t) * sp.exp(b * t), (sp.exp(b * t) - sp.exp(a * t)) / (a - b) * 2],
            f"\\(\\dfrac{{1}}{{{a - b}}}\\left(\\dfrac{{1}}{{s-({a})}}-\\dfrac{{1}}{{s-({b})}}\\right)\\to\\)<span class='ans'>{m(sp.simplify(f))}</span>.", lambda q: "f(t)=" + q)
@tpl(10)
def t_il_sq(r):
    a, b = nz(r, -3, 3), nz(r, 1, 4); den = sp.expand((s_ - a) ** 2 + b ** 2); f = sp.exp(a * t) * sp.cos(b * t)
    return ("sym", f"Find \\(\\mathcal L^{{-1}}\\left\\{{\\dfrac{{{L(s_ - a)}}}{{{L(den)}}}\\right\\}}\\).", f, [sp.exp(-a * t) * sp.cos(b * t), sp.exp(a * t) * sp.sin(b * t), sp.cos(b * t)],
            f"\\({L(den)}=({L(s_ - a)})^2+{b * b}\\); shifted cosine: <span class='ans'>{m(f)}</span>.", lambda q: "f(t)=" + q)
@tpl(10)
def t_ivp1(r):
    a, y0 = nz(r, 1, 5), nz(r, 1, 5); sol = y0 * sp.exp(-a * t)
    return ("sym", f"Use Laplace transforms to solve \\(y'+{a}y=0\\), \\(y(0)={y0}\\).", sol, [y0 * sp.exp(a * t), sp.exp(-a * t), y0 * a * sp.exp(-a * t)], f"\\(sY-{y0}+{a}Y=0\\Rightarrow Y=\\tfrac{{{y0}}}{{s+{a}}}\\). <span class='ans'>{m(sol)}</span>", lambda q: "y=" + q)
@tpl(10)
def t_ivp2(r):
    b, y0, yp0 = nz(r, 1, 4), r.randint(0, 3), r.randint(0, 4)
    if y0 == yp0 == 0: yp0 = 2
    sol = y0 * sp.cos(b * t) + sp.Rational(yp0, b) * sp.sin(b * t); check(lambda f: sp.diff(f, t, 2) + b * b * f, sol, t)
    return ("sym", f"Use Laplace transforms to solve \\(y''+{b * b}y=0\\), \\(y(0)={y0}\\), \\(y'(0)={yp0}\\).", sol, [y0 * sp.cos(b * t) + yp0 * sp.sin(b * t), yp0 * sp.cos(b * t) + sp.Rational(y0, b) * sp.sin(b * t), y0 * sp.cosh(b * t) + sp.Rational(yp0, b) * sp.sinh(b * t)],
            f"\\(Y=\\dfrac{{{y0}s+{yp0}}}{{s^2+{b * b}}}\\). <span class='ans'>{m(sol)}</span>", lambda q: "y=" + q)
@tpl(10)
def t_il_pow(r):
    a, n = nz(r, -3, 3), r.choice([1, 2, 3]); F = 1 / (s_ - a) ** (n + 1); f = t ** n * sp.exp(a * t) / sp.factorial(n)
    return ("sym", f"Find \\(\\mathcal L^{{-1}}\\left\\{{{L(F)}\\right\\}}\\).", f, [t ** n * sp.exp(a * t), t ** (n + 1) * sp.exp(a * t) / sp.factorial(n + 1), t ** n * sp.exp(-a * t) / sp.factorial(n)],
            f"\\(\\dfrac{{n!}}{{(s-a)^{{n+1}}}}\\to t^ne^{{at}}\\), so divide by \\({n}!\\): <span class='ans'>{m(f)}</span>.", lambda q: "f(t)=" + q)
@tpl(10)
def t_il_step(r):
    a, c = nz(r, 1, 5), nz(r, 1, 4)
    return ("mcq", f"\\(\\mathcal L^{{-1}}\\left\\{{\\dfrac{{{c}e^{{-{a}s}}}}{{s}}\\right\\}}\\) equals", [f"\\({c}u(t-{a})\\)", f"\\({c}e^{{-{a}t}}\\)", f"\\({c}(t-{a})\\)", f"\\({c}\\delta(t-{a})\\)"],
            f"Second shift of \\({c}/s\\): <span class='ans'>\\({c}u(t-{a})\\)</span>.")


if __name__ == "__main__":
    from de_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from de_sheets import S as SHEETS      # full formula sheet: every formula the lesson teaches
    for n, rows in SHEETS.items():
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in rows])
    from common import add_figs
    add_figs("de", M, T)
    assemble("de", "MATH 209", "Differential Equations", "Zill; Rainville & Bedient", M, C, T, seed=209, prefix="DE",
             blurb="classification, first-order methods and applications, higher-order linear equations, vibrations and RLC, Laplace transforms")

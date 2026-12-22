r"""Build content/calc2/course.js — Calculus 2 (MATH 103), integral calculus.
  python3 tools/courses/calc2.py
Every computed answer comes from SymPy. References: Stewart, Calculus; Love & Rainville.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sympy as sp
from common import box, fgrid, assemble, sig

x, y, z, t, r_, th = sp.symbols("x y z t r theta", real=True)
L = sp.latex
def m(e): return "\\(" + L(e) + "\\)"
def nz(r, lo=1, hi=5):
    v = 0
    while v == 0: v = r.randint(lo, hi)
    return v
def fnum(v): return float(sp.N(v))
PC = lambda s: s + "+C"
M, C, T = {}, {}, {n: [] for n in range(1, 10)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def I(f, *lim): return sp.integrate(f, *lim) if lim else sp.integrate(f, x)

# ═════════════ M1 ═════════════
M[1] = dict(title="Antiderivatives and basic formulas", short="Basic integration", ref="Stewart Ch. 4–5",
  goals=["Integrate powers, sums and constant multiples.", "Evaluate definite integrals with the Fundamental Theorem.", "Use properties of definite integrals."],
  lesson=r"""
<h3>1. Antiderivatives</h3>
<p>\(F\) is an antiderivative of \(f\) if \(F'=f\). The indefinite integral adds an arbitrary constant: \(\int f\,dx=F(x)+C\).</p>
\[\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\ (n\ne-1),\qquad \int\frac{dx}{x}=\ln|x|+C,\qquad \int(ax+b)^n dx=\frac{(ax+b)^{n+1}}{a(n+1)}+C\]
<h3>2. Fundamental Theorem of Calculus</h3>
<p>\(\displaystyle\int_a^b f(x)\,dx=F(b)-F(a)\), and \(\dfrac{d}{dx}\displaystyle\int_a^{x}f(t)\,dt=f(x)\) (with the chain rule if the upper limit is \(g(x)\)).</p>
<p>Properties: \(\int_a^a f=0\), \(\int_b^a f=-\int_a^b f\), \(\int_a^b f=\int_a^c f+\int_c^b f\). Odd function on \([-a,a]\): integral 0. Even: \(2\int_0^a\).</p>
""" + box("trap", "Traps", r""r"<ul><li>\(\int x^{-1}dx\) is \(\ln|x|\), not \(x^0/0\).</li><li>\(\int(ax+b)^n dx\) needs the \(1/a\).</li><li>Average value on \([a,b]\): \(\frac{1}{b-a}\int_a^bf\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(\displaystyle\int_1^2(3x^2-4x+1)\,dx=\big[x^3-2x^2+x\big]_1^2=(8-8+2)-(1-2+1)=\)<span class="ans">2</span>.</p>"""),
  formulas=fgrid([("Power", r"\int x^ndx=\frac{x^{n+1}}{n+1}+C"), ("Reciprocal", r"\int\frac{dx}{x}=\ln|x|+C"), ("Linear inside", r"\int(ax+b)^ndx=\frac{(ax+b)^{n+1}}{a(n+1)}"),
                  ("FTC", r"\int_a^bf=F(b)-F(a)"), ("FTC 2", r"\frac{d}{dx}\int_a^{g(x)}f(t)dt=f(g)g'"), ("Average value", r"\bar f=\frac{1}{b-a}\int_a^bf")]))
C[1] = [
 (r"\(\int x^{-1}dx\) equals", [r"\(\ln|x|+C\)", r"\(-x^{-2}+C\)", r"\(x^0/0\)", r"\(1/x^2+C\)"], r"Special case n = −1."),
 (r"The constant of integration appears in", ["indefinite integrals", "definite integrals", "derivatives", "limits"], r"Family of antiderivatives."),
 (r"\(\int_a^a f(x)dx\) equals", ["0", r"\(f(a)\)", "1", r"\(2f(a)\)"], r"Zero width."),
 (r"\(\int_b^a f\,dx\) equals", [r"\(-\int_a^b f\,dx\)", r"\(\int_a^b f\,dx\)", "0", r"\(2\int_a^bf\)"], r"Swapping limits changes the sign."),
 (r"The integral of an odd function over \([-a,a]\) is", ["0", r"\(2\int_0^af\)", r"\(\int_0^af\)", "undefined"], r"Areas cancel."),
 (r"The integral of an even function over \([-a,a]\) equals", [r"\(2\int_0^af\)", "0", r"\(\int_0^af\)", r"\(-2\int_0^af\)"], r"Symmetric."),
 (r"\(\frac{d}{dx}\int_0^x\sin t\,dt\) equals", [r"\(\sin x\)", r"\(\cos x\)", r"\(-\cos x\)", "0"], r"FTC part 1."),
 (r"\(\frac{d}{dx}\int_0^{x^2}e^t\,dt\) equals", [r"\(2xe^{x^2}\)", r"\(e^{x^2}\)", r"\(e^x\)", r"\(2x e^x\)"], r"Chain rule."),
 (r"The average value of f on [a, b] is", [r"\(\frac1{b-a}\int_a^bf\,dx\)", r"\(\int_a^bf\,dx\)", r"\(\frac{f(a)+f(b)}{2}\)", r"\((b-a)\int_a^bf\)"], r"Mean value."),
 (r"\(\int k\,dx\) (k constant) equals", [r"\(kx+C\)", r"\(k+C\)", r"\(kx^2/2+C\)", "0"], r"Power rule with n = 0."),
 (r"A definite integral of a positive function represents", ["area under the curve", "slope", "arc length", "volume always"], r"Riemann sum."),
 (r"\(\int(f+g)\,dx\) equals", [r"\(\int f\,dx+\int g\,dx\)", r"\(\int f\,dx\cdot\int g\,dx\)", r"\(f\int g\,dx\)", r"\((f+g)x\)"], r"Linearity."),
]
@tpl(1)
def t_ipoly(r):
    f = sum(r.randint(-6, 6) * x ** k for k in range(4)) + nz(r, 1, 4) * x ** 3; F = I(f)
    return ("sym", f"Evaluate \\(\\displaystyle\\int ({L(f)})\\,dx\\).", F, [sp.diff(f, x), F * 2 - f.subs(x, 0) * x, sum(c * x ** (k + 1) for k, c in enumerate(sp.Poly(f, x).all_coeffs()[::-1]))],
            f"Term by term: <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(1)
def t_idef(r):
    f = sum(r.randint(-5, 5) * x ** k for k in range(3)) + nz(r, 1, 3) * x ** 2; a, b = sorted(r.sample(range(-2, 4), 2)); v = I(f, (x, a, b))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_{{{a}}}^{{{b}}}({L(f)})\\,dx\\).", v, [-v, f.subs(x, b) - f.subs(x, a), I(f, (x, 0, b))], f"\\(F={L(I(f))}\\); \\(F({b})-F({a})=\\)<span class='ans'>{m(v)}</span>.")
@tpl(1)
def t_ilin(r):
    a, b, n = nz(r, 2, 5), r.randint(-5, 5), r.choice([3, 4, 5, -2, -3]); f = (a * x + b) ** n; F = sp.factor(I(f))
    return ("sym", f"Evaluate \\(\\displaystyle\\int {L(f)}\\,dx\\).", F, [(a * x + b) ** (n + 1) / (n + 1), a * (a * x + b) ** (n + 1) / (n + 1), (a * x + b) ** (n + 1) / (a * n)],
            f"\\(\\dfrac{{(ax+b)^{{n+1}}}}{{a(n+1)}}\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(1)
def t_iroot(r):
    a = r.choice([4, 9, 16, 25]); v = I(sp.sqrt(x), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\sqrt x\\,dx\\).", v, [sp.sqrt(a), sp.Rational(1, 2) * a ** sp.Rational(3, 2), sp.Rational(3, 2) * a ** sp.Rational(3, 2)],
            f"\\(\\tfrac23x^{{3/2}}\\Big|_0^{{{a}}}=\\)<span class='ans'>{m(v)}</span>.")
@tpl(1)
def t_avg(r):
    a, b = r.choice([(0, 2), (0, 3), (1, 3), (0, 1)]); k = nz(r, 1, 4); f = k * x ** 2; v = I(f, (x, a, b)) / (b - a)
    return ("sym", f"The average value of \\(f(x)={L(f)}\\) on \\([{a},{b}]\\) is", v, [I(f, (x, a, b)), (f.subs(x, a) + f.subs(x, b)) / 2, f.subs(x, sp.Rational(a + b, 2))],
            f"\\(\\dfrac{{1}}{{{b - a}}}\\int_{{{a}}}^{{{b}}}{L(f)}\\,dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(1)
def t_ftc(r):
    k = nz(r, 2, 4); f = sp.sin(t) if r.random() < .5 else sp.exp(t); up = x ** k; d = sp.diff(sp.Integral(f, (t, 0, up)).doit(), x)
    ans = f.subs(t, up) * sp.diff(up, x)
    return ("sym", f"Find \\(\\dfrac{{d}}{{dx}}\\displaystyle\\int_0^{{{L(up)}}}{L(f)}\\,dt\\).", ans, [f.subs(t, up), f.subs(t, x) * sp.diff(up, x), sp.integrate(f, (t, 0, up))],
            f"FTC with chain rule: \\(f(x^{k})\\cdot{L(sp.diff(up, x))}=\\)<span class='ans'>{m(ans)}</span>.")

# ═════════════ M2 ═════════════
M[2] = dict(title="Integrals of transcendental functions", short="Transcendental integrals", ref="Stewart Ch. 5–7",
  goals=["Integrate exponential, logarithmic and trig functions.", "Use the inverse-trig forms \\(\\int\\frac{du}{a^2+u^2}\\) and \\(\\int\\frac{du}{\\sqrt{a^2-u^2}}\\)."],
  lesson=r"""
<h3>1. Basic forms</h3>
\[\int e^{au}du=\frac{e^{au}}{a},\quad \int a^u du=\frac{a^u}{\ln a},\quad \int\sin au\,du=-\frac{\cos au}{a},\quad \int\cos au\,du=\frac{\sin au}{a}\]
\[\int\sec^2u\,du=\tan u,\ \int\csc^2u\,du=-\cot u,\ \int\tan u\,du=\ln|\sec u|,\ \int\sec u\,du=\ln|\sec u+\tan u|\]
<h3>2. Inverse-trig forms</h3>
\[\int\frac{du}{a^2+u^2}=\frac1a\tan^{-1}\frac ua,\qquad \int\frac{du}{\sqrt{a^2-u^2}}=\sin^{-1}\frac ua,\qquad \int\frac{du}{u\sqrt{u^2-a^2}}=\frac1a\sec^{-1}\frac{|u|}{a}\]
""" + box("trap", "Traps", r""r"<ul><li>\(\int\sin x\,dx=-\cos x\) (minus sign).</li><li>\(\int\frac{dx}{a^2+x^2}\) has the \(1/a\) in front; \(\int\frac{dx}{\sqrt{a^2-x^2}}\) does not.</li></ul>""") + box("example", "Worked example", r"""
<p>\(\displaystyle\int_0^{3}\frac{dx}{9+x^2}=\frac13\tan^{-1}\frac x3\Big|_0^3=\frac13\cdot\frac\pi4=\)<span class="ans">\(\pi/12\)</span>.</p>"""),
  formulas=fgrid([("Exponential", r"\int e^{au}du=\frac{e^{au}}a"), ("General base", r"\int a^udu=\frac{a^u}{\ln a}"), ("sin", r"\int\sin u=-\cos u"),
                  ("tan", r"\int\tan u=\ln|\sec u|"), ("sec", r"\int\sec u=\ln|\sec u+\tan u|"), ("arctan form", r"\int\frac{du}{a^2+u^2}=\frac1a\tan^{-1}\frac ua"),
                  ("arcsin form", r"\int\frac{du}{\sqrt{a^2-u^2}}=\sin^{-1}\frac ua")]))
C[2] = [
 (r"\(\int\sin x\,dx\) equals", [r"\(-\cos x+C\)", r"\(\cos x+C\)", r"\(-\sin x+C\)", r"\(\sec x+C\)"], r"Derivative of −cos is sin."),
 (r"\(\int e^x dx\) equals", [r"\(e^x+C\)", r"\(xe^{x-1}+C\)", r"\(e^{x+1}/(x+1)+C\)", r"\(\ln x+C\)"], r"Its own antiderivative."),
 (r"\(\int\sec^2x\,dx\) equals", [r"\(\tan x+C\)", r"\(\sec x+C\)", r"\(-\cot x+C\)", r"\(\sec x\tan x+C\)"], r"Derivative of tan."),
 (r"\(\int\tan x\,dx\) equals", [r"\(\ln|\sec x|+C\)", r"\(\sec^2x+C\)", r"\(-\ln|\sin x|+C\)", r"\(\ln|\tan x|+C\)"], r"\(=-\ln|\cos x|\)."),
 (r"\(\int\dfrac{dx}{1+x^2}\) equals", [r"\(\tan^{-1}x+C\)", r"\(\ln(1+x^2)+C\)", r"\(\sin^{-1}x+C\)", r"\(\frac{1}{2x}+C\)"], r"Inverse tangent."),
 (r"\(\int\dfrac{dx}{\sqrt{1-x^2}}\) equals", [r"\(\sin^{-1}x+C\)", r"\(\tan^{-1}x+C\)", r"\(\ln|x|+C\)", r"\(\sqrt{1-x^2}+C\)"], r"Inverse sine."),
 (r"\(\int 2^x dx\) equals", [r"\(\dfrac{2^x}{\ln2}+C\)", r"\(2^x\ln2+C\)", r"\(\dfrac{2^{x+1}}{x+1}+C\)", r"\(2^x+C\)"], r"\(a^x/\ln a\)."),
 (r"\(\int\sec x\,dx\) equals", [r"\(\ln|\sec x+\tan x|+C\)", r"\(\sec x\tan x+C\)", r"\(\tan x+C\)", r"\(\ln|\sec x|+C\)"], r"Standard form."),
 (r"\(\int\cos 3x\,dx\) equals", [r"\(\tfrac13\sin3x+C\)", r"\(3\sin3x+C\)", r"\(-\tfrac13\sin3x+C\)", r"\(\sin3x+C\)"], r"Divide by the inner coefficient."),
 (r"\(\int\csc^2x\,dx\) equals", [r"\(-\cot x+C\)", r"\(\cot x+C\)", r"\(\tan x+C\)", r"\(-\csc x+C\)"], r"Derivative of cot is −csc²."),
 (r"\(\int\dfrac{f'(x)}{f(x)}dx\) equals", [r"\(\ln|f(x)|+C\)", r"\(f(x)+C\)", r"\(1/f(x)+C\)", r"\(f'(x)\ln x+C\)"], r"Log form."),
 (r"\(\int_0^{\pi}\sin x\,dx\) equals", ["2", "0", "1", r"\(\pi\)"], r"\([-\cos x]_0^\pi=2\)."),
]
@tpl(2)
def t_iexp(r):
    a, k = nz(r, 2, 6), nz(r, 1, 5); f = k * sp.exp(a * x); F = I(f)
    return ("sym", f"Evaluate \\(\\displaystyle\\int {L(f)}\\,dx\\).", F, [f, k * a * sp.exp(a * x), k * sp.exp(a * x + 1) / (a * x + 1)], f"\\(\\int e^{{ax}}=e^{{ax}}/a\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(2)
def t_isin(r):
    a, fn = nz(r, 2, 6), r.choice([sp.sin, sp.cos]); f = fn(a * x); F = I(f)
    return ("sym", f"Evaluate \\(\\displaystyle\\int {L(f)}\\,dx\\).", F, [-F, a * I(fn(x)).subs(x, a * x), I(fn(x)).subs(x, a * x)], f"Divide by \\({a}\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(2)
def t_iatan(r):
    a = nz(r, 2, 6); f = 1 / (a ** 2 + x ** 2); v = I(f, (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\frac{{dx}}{{{a ** 2}+x^2}}\\).", v, [sp.pi / 4, a * sp.pi / 4, sp.pi / (2 * a)], f"\\(\\tfrac1{a}\\tan^{{-1}}\\tfrac x{a}\\Big|_0^{{{a}}}=\\tfrac1{a}\\cdot\\tfrac\\pi4=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_iasin(r):
    a = nz(r, 2, 6); v = I(1 / sp.sqrt(a ** 2 - x ** 2), (x, 0, sp.Rational(a, 2)))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{sp.latex(sp.Rational(a, 2))}}}\\frac{{dx}}{{\\sqrt{{{a ** 2}-x^2}}}}\\).", v, [v / a, sp.pi / 3, a * sp.pi / 6], f"\\(\\sin^{{-1}}\\tfrac x{a}\\Big|_0^{{{a}/2}}=\\sin^{{-1}}\\tfrac12=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_iln(r):
    a, b = nz(r, 1, 5), nz(r, 1, 9); f = (2 * a * x) / (a * x ** 2 + b); F = I(f)
    return ("sym", f"Evaluate \\(\\displaystyle\\int {L(f)}\\,dx\\).", F, [2 * sp.log(a * x ** 2 + b), sp.log(a * x ** 2 + b) / (2 * a), 1 / (a * x ** 2 + b)], f"Numerator is the derivative of the denominator: <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(2)
def t_iax(r):
    a = r.choice([2, 3, 5, 10]); v = I(a ** x, (x, 0, 1))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^1 {a}^x\\,dx\\).", sp.simplify(v), [sp.Integer(a - 1), (a - 1) * sp.log(a), sp.Rational(a, 2)], f"\\(\\dfrac{{{a}^x}}{{\\ln {a}}}\\Big|_0^1=\\)<span class='ans'>{m(sp.simplify(v))}</span>.")

# ═════════════ M3 ═════════════
M[3] = dict(title="Substitution and integration by parts", short="Substitution, by parts", ref="Stewart Ch. 5, 7",
  goals=["Choose u for u-substitution and change the limits.", "Integrate by parts with LIATE; use the tabular method."],
  lesson=r"""
<h3>1. u-substitution</h3>
<p>Look for a function and its derivative: \(\int f(g(x))g'(x)\,dx=\int f(u)\,du\). For definite integrals, change the limits to \(u\)-values (or substitute back).</p>
<h3>2. Integration by parts</h3>
\[\int u\,dv=uv-\int v\,du\]
<p>Pick \(u\) by <b>LIATE</b> (Log, Inverse trig, Algebraic, Trig, Exponential): the earlier type becomes \(u\). Tabular method for \(x^ne^{ax}\), \(x^n\sin ax\): differentiate \(u\) to 0, integrate \(dv\), alternate signs.</p>
""" + box("tip", "Useful results", r""r"<ul><li>\(\int\ln x\,dx=x\ln x-x\).</li><li>\(\int xe^{ax}dx=\frac{e^{ax}}{a^2}(ax-1)\).</li><li>\(\int e^{ax}\sin bx\,dx=\frac{e^{ax}(a\sin bx-b\cos bx)}{a^2+b^2}\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(\int_0^1xe^x\,dx\): \(u=x\), \(dv=e^xdx\): \(xe^x-e^x\big|_0^1=(e-e)-(0-1)=\)<span class="ans">1</span>.</p>
<p>\(\int x(x^2+1)^3dx\): \(u=x^2+1\), \(du=2x\,dx\): \(\frac18(x^2+1)^4+C\).</p>"""),
  formulas=fgrid([("Substitution", r"\int f(g)g'dx=\int f(u)du"), ("By parts", r"\int u\,dv=uv-\int v\,du"), ("LIATE", r"\text{L, I, A, T, E}"),
                  ("ln x", r"\int\ln x=x\ln x-x"), ("x e^{ax}", r"\int xe^{ax}=\frac{e^{ax}}{a^2}(ax-1)")]))
C[3] = [
 (r"Integration by parts formula", [r"\(\int u\,dv=uv-\int v\,du\)", r"\(\int u\,dv=uv+\int v\,du\)", r"\(\int uv=u'v'\)", r"\(\int u\,dv=u'v-\int v\,du\)"], r"From the product rule."),
 (r"In LIATE, which is chosen as u first?", ["Logarithmic", "Exponential", "Trigonometric", "Algebraic"], r"L comes first."),
 (r"For \(\int x e^x dx\), u should be", [r"\(x\)", r"\(e^x\)", r"\(xe^x\)", r"\(dx\)"], r"Algebraic before exponential."),
 (r"\(\int\ln x\,dx\) equals", [r"\(x\ln x-x+C\)", r"\(1/x+C\)", r"\(\ln^2x/2+C\)", r"\(x\ln x+C\)"], r"Parts with \(u=\ln x\), \(dv=dx\)."),
 (r"For \(\int 2x\cos(x^2)dx\), the best method is", [r"u-substitution with \(u=x^2\)", "integration by parts", "partial fractions", "trig substitution"], r"Derivative of \(x^2\) is present."),
 (r"In a definite integral with substitution, the limits should be", ["changed to u-values", "left as x-values while integrating in u", "set to 0 and 1", "squared"], r"Or substitute back first."),
 (r"The tabular method is efficient for", [r"\(\int x^ne^{ax}dx\)", r"\(\int\frac{dx}{x^2-1}\)", r"\(\int\sqrt{1-x^2}dx\)", r"\(\int\tan x\,dx\)"], r"Repeated parts."),
 (r"\(\int e^x\sin x\,dx\) is solved by parts twice and", ["solving for the original integral", "it never ends", "it is zero", "using partial fractions"], r"The integral reappears."),
 (r"\(\int\frac{\ln x}{x}dx\) equals", [r"\(\tfrac12(\ln x)^2+C\)", r"\(\ln(\ln x)+C\)", r"\(x\ln x+C\)", r"\(1/x^2+C\)"], r"\(u=\ln x\)."),
 (r"\(\int\tan^{-1}x\,dx\) is found by", [r"parts with \(u=\tan^{-1}x\), \(dv=dx\)", "u-substitution", "partial fractions", "it has no antiderivative"], r"Inverse trig is I in LIATE."),
 (r"\(\int\frac{x}{x^2+1}dx\) equals", [r"\(\tfrac12\ln(x^2+1)+C\)", r"\(\tan^{-1}x+C\)", r"\(\ln(x^2+1)+C\)", r"\(\tfrac{x^2}{2}+C\)"], r"\(u=x^2+1\)."),
 (r"\(\int\cos x\,e^{\sin x}dx\) equals", [r"\(e^{\sin x}+C\)", r"\(\sin x\,e^{\sin x}+C\)", r"\(e^{\cos x}+C\)", r"\(-e^{\sin x}+C\)"], r"\(u=\sin x\)."),
]
@tpl(3)
def t_usub(r):
    a, n = nz(r, 1, 5), r.choice([2, 3, 4]); f = x * (x ** 2 + a) ** n; F = sp.factor(I(f))
    return ("sym", f"Evaluate \\(\\displaystyle\\int {L(f)}\\,dx\\).", F, [(x ** 2 + a) ** (n + 1) / (n + 1), x ** 2 * (x ** 2 + a) ** (n + 1) / (2 * (n + 1)), (x ** 2 + a) ** (n + 1) / (4 * (n + 1))],
            f"\\(u=x^2+{a}\\), \\(du=2x\\,dx\\): \\(\\tfrac12\\int u^{n}du=\\)<span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(3)
def t_xeax(r):
    a = nz(r, 1, 4); F = sp.factor(I(x * sp.exp(a * x)))
    return ("sym", f"Evaluate \\(\\displaystyle\\int x e^{{{a}x}}\\,dx\\).", F, [x * sp.exp(a * x) / a, sp.exp(a * x) * (a * x + 1) / a ** 2, x ** 2 * sp.exp(a * x) / 2], f"Parts: \\(u=x\\), \\(dv=e^{{{a}x}}dx\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(3)
def t_xsin(r):
    a = nz(r, 1, 4); F = I(x * sp.sin(a * x))
    return ("sym", f"Evaluate \\(\\displaystyle\\int x\\sin {a}x\\,dx\\).", F, [-x * sp.cos(a * x) / a, x * sp.cos(a * x) / a + sp.sin(a * x) / a ** 2, -x * sp.cos(a * x) / a - sp.sin(a * x) / a ** 2], f"Parts: <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(3)
def t_xex_def(r):
    b = r.choice([1, 2]); v = I(x * sp.exp(x), (x, 0, b))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{b}}} x e^{{x}}\\,dx\\).", sp.simplify(v), [sp.exp(b) * b, sp.exp(b) - 1, b * b * sp.exp(b) / 2], f"\\((x-1)e^x\\big|_0^{{{b}}}=\\)<span class='ans'>{m(sp.simplify(v))}</span>.")
@tpl(3)
def t_lnx(r):
    b = r.choice([2, 3, sp.E]); v = sp.simplify(I(sp.log(x), (x, 1, b)))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_1^{{{L(b)}}}\\ln x\\,dx\\).", v, [sp.log(b), b * sp.log(b), 1 / b - 1], f"\\(x\\ln x-x\\big|_1^{{{L(b)}}}=\\)<span class='ans'>{m(v)}</span>.")
@tpl(3)
def t_usub_def(r):
    a = nz(r, 1, 3); v = sp.simplify(I(2 * x * sp.exp(x ** 2), (x, 0, a)))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}2x e^{{x^2}}\\,dx\\).", v, [sp.exp(a ** 2), sp.exp(a) - 1, 2 * a * sp.exp(a ** 2)], f"\\(u=x^2\\): \\(e^{{u}}\\big|_0^{{{a * a}}}=\\)<span class='ans'>{m(v)}</span>.")

# ═════════════ M4 ═════════════
M[4] = dict(title="Trigonometric integrals and trigonometric substitution", short="Trig integrals, trig substitution", ref="Stewart Ch. 7",
  goals=["Integrate powers of sin, cos, tan and sec.", "Use half-angle identities.", "Apply the substitutions \\(x=a\\sin\\theta\\), \\(a\\tan\\theta\\), \\(a\\sec\\theta\\)."],
  lesson=r"""
<h3>1. Powers of sine and cosine</h3>
<ul><li>One odd power: save one factor, convert the rest with \(\sin^2+\cos^2=1\), substitute.</li>
<li>Both even: half-angle, \(\sin^2x=\frac{1-\cos2x}{2}\), \(\cos^2x=\frac{1+\cos2x}{2}\).</li>
<li>Products: \(\sin A\cos B=\tfrac12[\sin(A-B)+\sin(A+B)]\).</li></ul>
<p>Wallis: \(\displaystyle\int_0^{\pi/2}\sin^n x\,dx=\int_0^{\pi/2}\cos^nx\,dx\) — e.g. \(n=2\): \(\pi/4\); \(n=3\): \(2/3\); \(n=4\): \(3\pi/16\).</p>
<h3>2. Trig substitution</h3>
<ul><li>\(\sqrt{a^2-x^2}\): \(x=a\sin\theta\).</li><li>\(\sqrt{a^2+x^2}\): \(x=a\tan\theta\).</li><li>\(\sqrt{x^2-a^2}\): \(x=a\sec\theta\).</li></ul>
""" + box("tip", "Geometry shortcut", r""r"<p>\(\int_0^a\sqrt{a^2-x^2}\,dx=\dfrac{\pi a^2}{4}\): a quarter circle. \(\int_{-a}^a\sqrt{a^2-x^2}\,dx=\dfrac{\pi a^2}{2}\).</p>""") + box("example", "Worked example", r"""
<p>\(\int_0^\pi\sin^2x\,dx=\int_0^\pi\frac{1-\cos2x}{2}dx=\)<span class="ans">\(\pi/2\)</span>. \(\int\sin^3x\,dx=-\cos x+\frac{\cos^3x}{3}+C\).</p>"""),
  formulas=fgrid([("Half-angle", r"\sin^2x=\tfrac{1-\cos2x}2"), ("Half-angle", r"\cos^2x=\tfrac{1+\cos2x}2"), ("Double angle", r"\sin x\cos x=\tfrac12\sin2x"),
                  ("Wallis n=2", r"\int_0^{\pi/2}\sin^2=\frac\pi4"), ("Quarter circle", r"\int_0^a\sqrt{a^2-x^2}=\frac{\pi a^2}4"),
                  ("Substitutions", r"a\sin\theta,\ a\tan\theta,\ a\sec\theta")]))
C[4] = [
 (r"For \(\sqrt{a^2-x^2}\), substitute", [r"\(x=a\sin\theta\)", r"\(x=a\tan\theta\)", r"\(x=a\sec\theta\)", r"\(x=a\cos^2\theta\)"], r"\(a^2-a^2\sin^2=a^2\cos^2\)."),
 (r"For \(\sqrt{a^2+x^2}\), substitute", [r"\(x=a\tan\theta\)", r"\(x=a\sin\theta\)", r"\(x=a\sec\theta\)", r"\(x=a\theta\)"], r"\(1+\tan^2=\sec^2\)."),
 (r"For \(\sqrt{x^2-a^2}\), substitute", [r"\(x=a\sec\theta\)", r"\(x=a\sin\theta\)", r"\(x=a\tan\theta\)", r"\(x=a\cot\theta\)"], r"\(\sec^2-1=\tan^2\)."),
 (r"\(\sin^2x\) can be rewritten as", [r"\(\frac{1-\cos2x}{2}\)", r"\(\frac{1+\cos2x}{2}\)", r"\(2\sin x\cos x\)", r"\(1-\sin x\)"], r"Half-angle."),
 (r"\(\int_0^{\pi/2}\sin^2x\,dx\) equals", [r"\(\pi/4\)", r"\(\pi/2\)", "1", r"\(1/2\)"], r"Half of \(\pi/2\)."),
 (r"\(\int_0^{\pi/2}\cos^3x\,dx\) equals", [r"\(2/3\)", r"\(\pi/4\)", r"\(3\pi/16\)", r"\(1/3\)"], r"Wallis odd: \(\frac{2}{3}\)."),
 (r"For \(\int\sin^3x\cos^2x\,dx\), first", ["save one sin and convert the rest to cos", "use half-angle", "use partial fractions", "use parts"], r"Odd power of sine."),
 (r"\(\int_0^a\sqrt{a^2-x^2}dx\) equals", [r"\(\pi a^2/4\)", r"\(\pi a^2/2\)", r"\(\pi a^2\)", r"\(a^2/2\)"], r"Quarter circle."),
 (r"\(\int\sin x\cos x\,dx\) equals", [r"\(\tfrac12\sin^2x+C\)", r"\(\sin x\cos x+C\)", r"\(\cos^2x+C\)", r"\(-\sin^2x+C\)"], r"\(u=\sin x\)."),
 (r"\(\int\tan^2x\,dx\) equals", [r"\(\tan x-x+C\)", r"\(\sec^2x+C\)", r"\(\tan^3x/3+C\)", r"\(x-\tan x+C\)"], r"\(\tan^2=\sec^2-1\)."),
 (r"\(\int_0^{2\pi}\sin^2x\,dx\) equals", [r"\(\pi\)", r"\(2\pi\)", "0", r"\(\pi/2\)"], r"Average \(1/2\) over \(2\pi\)."),
 (r"\(\int_0^{\pi}\sin mx\sin nx\,dx\) for integers \(m\ne n\) is", ["0", r"\(\pi/2\)", r"\(\pi\)", "1"], r"Orthogonality."),
]
@tpl(4)
def t_sin2(r):
    b = r.choice([sp.pi, sp.pi / 2, 2 * sp.pi]); fn = r.choice([sp.sin, sp.cos]); v = I(fn(x) ** 2, (x, 0, b))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{L(b)}}}{L(fn(x) ** 2)}\\,dx\\).", v, [b, v / 2, sp.Integer(1)], f"Half-angle: \\(\\tfrac12\\int_0^{{{L(b)}}}(1\\mp\\cos2x)dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(4)
def t_wallis(r):
    n = r.choice([3, 4, 5, 6]); fn = r.choice([sp.sin, sp.cos]); v = I(fn(x) ** n, (x, 0, sp.pi / 2))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{\\pi/2}}{L(fn(x) ** n)}\\,dx\\).", v, [sp.pi / 4, sp.Rational(1, n), v * 2], f"Wallis: <span class='ans'>{m(v)}</span>.")
@tpl(4)
def t_sin3(r):
    F = I(sp.sin(x) ** 3)
    return ("sym", "Evaluate \\(\\displaystyle\\int\\sin^3x\\,dx\\).", F, [sp.sin(x) ** 4 / 4, -sp.cos(x) ** 3 / 3, sp.cos(x) - sp.cos(x) ** 3 / 3], f"\\(\\int(1-\\cos^2x)\\sin x\\,dx\\), \\(u=\\cos x\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(4)
def t_circle(r):
    a = nz(r, 2, 8); v = I(sp.sqrt(a ** 2 - x ** 2), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\sqrt{{{a * a}-x^2}}\\,dx\\).", v, [sp.pi * a ** 2 / 2, sp.pi * a ** 2, sp.Rational(a * a, 2)], f"Quarter circle of radius {a}: \\(\\pi a^2/4=\\)<span class='ans'>{m(v)}</span>.")
@tpl(4)
def t_tsub(r):
    a = nz(r, 2, 5); v = I(1 / (x ** 2 + a ** 2) ** sp.Rational(3, 2), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\frac{{dx}}{{(x^2+{a * a})^{{3/2}}}}\\) (use \\(x={a}\\tan\\theta\\)).", sp.simplify(v), [sp.pi / (4 * a), sp.sqrt(2) / (2 * a), sp.sqrt(2) / (2 * a ** 3) * 2], f"\\(\\dfrac{{1}}{{{a * a}}}\\sin\\theta\\Big|_0^{{\\pi/4}}=\\)<span class='ans'>{m(sp.simplify(v))}</span>.")
@tpl(4)
def t_sincos(r):
    a = nz(r, 1, 4); b = r.choice([sp.pi / 2, sp.pi / 4]); v = sp.simplify(I(sp.sin(a * x) * sp.cos(a * x), (x, 0, b)))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{L(b)}}}\\sin{a}x\\cos{a}x\\,dx\\).", v, [v + sp.Rational(1, 2), sp.Rational(1, 2), b / 2], f"\\(\\tfrac12\\int\\sin{2 * a}x\\,dx=\\)<span class='ans'>{m(v)}</span>.")

# ═════════════ M5 ═════════════
M[5] = dict(title="Partial fractions and other substitutions", short="Partial fractions", ref="Stewart Ch. 7",
  goals=["Decompose proper rational functions (distinct linear, repeated, quadratic factors).", "Do long division first for improper fractions.", "Know the Weierstrass substitution."],
  lesson=r"""
<h3>1. Decomposition</h3>
<ul><li>Distinct linear: \(\dfrac{P}{(x-a)(x-b)}=\dfrac{A}{x-a}+\dfrac{B}{x-b}\). Cover-up: \(A=\dfrac{P(a)}{a-b}\).</li>
<li>Repeated: \(\dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}\).</li><li>Irreducible quadratic: \(\dfrac{Ax+B}{x^2+c}\).</li></ul>
<p>If the degree of the top ≥ the bottom, divide first.</p>
\[\int\frac{dx}{x^2-a^2}=\frac{1}{2a}\ln\left|\frac{x-a}{x+a}\right|+C\]
<h3>2. Other substitutions</h3>
<p>Weierstrass \(t=\tan\frac x2\): \(\sin x=\frac{2t}{1+t^2}\), \(\cos x=\frac{1-t^2}{1+t^2}\), \(dx=\frac{2\,dt}{1+t^2}\). Radicals \(\sqrt[n]{ax+b}\): let \(u=\sqrt[n]{ax+b}\).</p>
""" + box("example", "Worked example", r"""
<p>\(\dfrac{1}{(x-1)(x-3)}=\dfrac{-1/2}{x-1}+\dfrac{1/2}{x-3}\). So \(\int_4^5\frac{dx}{(x-1)(x-3)}=\frac12\ln\frac{x-3}{x-1}\Big|_4^5=\frac12\ln\frac{1/2}{1/3}=\)<span class="ans">\(\tfrac12\ln1.5\approx0.2027\)</span>.</p>"""),
  formulas=fgrid([("Distinct", r"\frac{A}{x-a}+\frac{B}{x-b}"), ("Cover-up", r"A=\frac{P(a)}{a-b}"), ("Repeated", r"\frac{A}{x-a}+\frac{B}{(x-a)^2}"),
                  ("Difference of squares", r"\int\frac{dx}{x^2-a^2}=\frac1{2a}\ln\left|\frac{x-a}{x+a}\right|"), ("Weierstrass", r"t=\tan\tfrac x2,\ dx=\tfrac{2dt}{1+t^2}")]))
C[5] = [
 (r"Before using partial fractions on an improper rational function, you must", ["do polynomial long division", "factor the numerator", "use parts", "substitute u = x²"], r"Make it proper."),
 (r"\(\dfrac{1}{(x-1)(x+2)}\) decomposes as", [r"\(\frac{A}{x-1}+\frac{B}{x+2}\)", r"\(\frac{Ax+B}{(x-1)(x+2)}\)", r"\(\frac{A}{x-1}\)", r"\(\frac{A}{(x-1)^2}+\frac{B}{x+2}\)"], r"Distinct linear factors."),
 (r"A repeated factor \((x-a)^2\) needs terms", [r"\(\frac{A}{x-a}+\frac{B}{(x-a)^2}\)", r"\(\frac{A}{(x-a)^2}\) only", r"\(\frac{Ax+B}{(x-a)^2}\) only", r"\(\frac{A}{x-a}\) only"], r"One term per power."),
 (r"An irreducible quadratic factor \(x^2+1\) needs numerator", [r"\(Ax+B\)", r"\(A\)", r"\(Ax^2\)", r"\(A/x\)"], r"Linear over quadratic."),
 (r"The Weierstrass substitution is", [r"\(t=\tan(x/2)\)", r"\(t=\sin x\)", r"\(t=\sec x\)", r"\(t=e^x\)"], r"Turns rational trig into rational t."),
 (r"\(\int\frac{dx}{x^2-a^2}\) equals", [r"\(\frac1{2a}\ln\left|\frac{x-a}{x+a}\right|+C\)", r"\(\frac1a\tan^{-1}\frac xa+C\)", r"\(\ln|x^2-a^2|+C\)", r"\(\sin^{-1}\frac xa+C\)"], r"Partial fractions."),
 (r"The cover-up method gives the coefficient of \(\frac{A}{x-a}\) by", [r"covering \(x-a\) and substituting \(x=a\)", "setting x = 0", "differentiating", "integrating"], r"Heaviside."),
 (r"A rational function is proper when", ["the numerator degree is less than the denominator degree", "the numerator is constant", "the degrees are equal", "the denominator factors"], r"Definition."),
 (r"\(\frac{x}{x^2-1}\) integrates to", [r"\(\tfrac12\ln|x^2-1|+C\)", r"\(\ln|x^2-1|+C\)", r"\(\tan^{-1}x+C\)", r"\(\tfrac12\ln|x|+C\)"], r"u-substitution works directly."),
 (r"For \(\int\frac{dx}{1+\sqrt x}\), a good substitution is", [r"\(u=\sqrt x\)", r"\(u=1+x\)", r"\(u=x^2\)", r"\(x=\tan\theta\)"], r"Rationalizing substitution."),
 (r"Under Weierstrass, \(dx\) becomes", [r"\(\frac{2\,dt}{1+t^2}\)", r"\(\frac{dt}{1+t^2}\)", r"\(2t\,dt\)", r"\(\frac{2t\,dt}{1-t^2}\)"], r"From \(x=2\tan^{-1}t\)."),
 (r"\(\frac{3x+5}{(x+1)(x+2)}\) has A (for \(x+1\)) equal to", ["2", "1", "−1", "3"], r"Cover-up at \(x=-1\): \((−3+5)/(1)=2\)."),
]
@tpl(5)
def t_pf_ind(r):
    a, b = sorted(r.sample(range(-4, 5), 2)); f = 1 / ((x - a) * (x - b)); F = sp.simplify(I(f))
    return ("sym", f"Evaluate \\(\\displaystyle\\int{L(f)}\\,dx\\).", F, [sp.log((x - a) * (x - b)), sp.log(x - a) - sp.log(x - b), (sp.log(x - b) + sp.log(x - a)) / (b - a)],
            f"\\(\\dfrac{{1}}{{{b - a}}}\\left(\\dfrac{{1}}{{x-{b}}}-\\dfrac{{1}}{{x-{a}}}\\right)\\Rightarrow\\)<span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(5)
def t_pf_def(r):
    a, b = r.choice([(1, 3), (0, 2), (-1, 1), (1, 2)]); lo = b + 1; hi = b + r.choice([2, 3]); f = 1 / ((x - a) * (x - b)); v = sp.simplify(I(f, (x, lo, hi)))
    return ("num", f"Evaluate \\(\\displaystyle\\int_{{{lo}}}^{{{hi}}}{L(f)}\\,dx\\).", fnum(v), [fnum(sp.log(sp.Rational(hi - b, lo - b))), fnum(-v), fnum(v) * (b - a) * 2], None,
            f"\\(\\dfrac{{1}}{{{b - a}}}\\ln\\left|\\dfrac{{x-{b}}}{{x-{a}}}\\right|\\Big|_{{{lo}}}^{{{hi}}}=\\)<span class='ans'>{m(v)}</span> \\(\\approx{sig(fnum(v))}\\).")
@tpl(5)
def t_pf_coef(r):
    a, b = sorted(r.sample(range(-4, 5), 2)); p, q = nz(r, 1, 5), r.randint(-6, 6)
    A_ = sp.Rational(p * a + q, a - b)
    return ("sym", f"In \\(\\dfrac{{{L(p * x + q)}}}{{{L(sp.expand((x - a) * (x - b)))}}}=\\dfrac{{A}}{{{L(x - a)}}}+\\dfrac{{B}}{{{L(x - b)}}}\\), A equals", A_, [sp.Rational(p * b + q, b - a), sp.Rational(p * a + q, b - a), sp.Integer(p)],
            f"Cover-up at \\(x={a}\\): \\(A=\\dfrac{{{p}({a})+{q}}}{{{a}-({b})}}=\\)<span class='ans'>{m(A_)}</span>.")
@tpl(5)
def t_pf_sq(r):
    a = nz(r, 1, 5); f = 1 / (x ** 2 - a ** 2); F = sp.simplify(I(f))
    return ("sym", f"Evaluate \\(\\displaystyle\\int\\frac{{dx}}{{x^2-{a * a}}}\\).", F, [sp.atan(x / a) / a, sp.log(x ** 2 - a ** 2), (sp.log(x - a) - sp.log(x + a)) / a], f"\\(\\dfrac{{1}}{{2a}}\\ln\\left|\\dfrac{{x-a}}{{x+a}}\\right|\\): <span class='ans'>{m(F)}</span> \\(+C\\).", PC)
@tpl(5)
def t_pf_lin(r):
    a = nz(r, 1, 4); f = (x + 2 * a) / (x * (x + a)); F = sp.simplify(I(f))
    return ("sym", f"Evaluate \\(\\displaystyle\\int{L(f)}\\,dx\\).", sp.expand_log(F, force=True), [2 * sp.log(x) + sp.log(x + a), sp.log(x) + sp.log(x + a), 2 * sp.log(x + a) - sp.log(x)],
            f"\\(\\dfrac{{2}}{{x}}-\\dfrac{{1}}{{x+{a}}}\\Rightarrow\\)<span class='ans'>{m(sp.expand_log(F, force=True))}</span> \\(+C\\).", PC)

# ═════════════ M6 ═════════════
M[6] = dict(title="Improper integrals", short="Improper integrals", ref="Stewart Ch. 7",
  goals=["Evaluate integrals over infinite intervals and with infinite discontinuities as limits.", "Use the p-test and comparison to decide convergence."],
  lesson=r"""
<h3>1. Two types</h3>
<p>Type I (infinite limit): \(\displaystyle\int_a^\infty f=\lim_{b\to\infty}\int_a^bf\). Type II (integrand blows up at an endpoint): \(\displaystyle\int_0^1\frac{dx}{\sqrt x}=\lim_{c\to0^+}\int_c^1\). It <b>converges</b> if the limit is finite.</p>
<h3>2. p-test</h3>
\[\int_1^\infty\frac{dx}{x^p}=\frac{1}{p-1}\ (p>1),\ \text{diverges for }p\le1;\qquad \int_0^1\frac{dx}{x^p}=\frac{1}{1-p}\ (p<1),\ \text{diverges for }p\ge1\]
""" + box("tip", "Results worth memorizing", r""r"<ul><li>\(\int_0^\infty e^{-ax}dx=1/a\); \(\int_0^\infty x^ne^{-ax}dx=n!/a^{n+1}\) (gamma function).</li><li>\(\int_{-\infty}^\infty\frac{dx}{1+x^2}=\pi\).</li><li>\(\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi\).</li></ul>""") + box("trap", "Trap", r""r"<p>\(\int_{-1}^1\frac{dx}{x^2}\) is improper (blows up at 0) and diverges; blindly applying FTC gives −2, which is wrong.</p>""") + box("example", "Worked example", r"""
<p>\(\int_0^\infty xe^{-2x}dx=\dfrac{1!}{2^2}=\)<span class="ans">1/4</span>. \(\int_1^\infty x^{-3}dx=\dfrac{1}{2}\).</p>"""),
  formulas=fgrid([("Type I", r"\int_a^\infty f=\lim_{b\to\infty}\int_a^bf"), ("p-test (∞)", r"\int_1^\infty x^{-p}=\tfrac{1}{p-1},\ p>1"), ("p-test (0)", r"\int_0^1x^{-p}=\tfrac1{1-p},\ p<1"),
                  ("Gamma", r"\int_0^\infty x^ne^{-ax}=\frac{n!}{a^{n+1}}"), ("Gaussian", r"\int_{-\infty}^{\infty}e^{-x^2}=\sqrt\pi")]))
C[6] = [
 (r"\(\int_1^\infty\frac{dx}{x}\)", ["diverges", "equals 1", "equals 0", r"equals \(\pi\)"], r"p = 1."),
 (r"\(\int_1^\infty\frac{dx}{x^2}\)", ["converges to 1", "diverges", "equals 2", "equals 1/2"], r"p = 2: 1/(p−1)."),
 (r"\(\int_0^1\frac{dx}{\sqrt x}\)", ["converges to 2", "diverges", "equals 1/2", "equals 1"], r"p = 1/2 < 1."),
 (r"\(\int_0^1\frac{dx}{x^2}\)", ["diverges", "converges to 1", "equals −1", "equals 1/2"], r"p = 2 ≥ 1 near 0."),
 (r"An improper integral converges if", ["the defining limit is finite", "the integrand is positive", "the interval is infinite", "the integrand is continuous"], r"Definition."),
 (r"\(\int_0^\infty e^{-x}dx\) equals", ["1", "0", r"\(\infty\)", "e"], r"1/a with a = 1."),
 (r"\(\int_{-\infty}^\infty\frac{dx}{1+x^2}\) equals", [r"\(\pi\)", r"\(\pi/2\)", r"\(2\pi\)", "diverges"], r"\(\tan^{-1}\) from −π/2 to π/2."),
 (r"\(\int_{-1}^1\frac{dx}{x^2}\)", ["diverges", "equals −2", "equals 2", "equals 0"], r"Infinite discontinuity at 0."),
 (r"\(\int_0^\infty x^2e^{-x}dx\) equals", ["2", "1", "6", "1/2"], r"\(2!/1^3\)."),
 (r"The Gamma function satisfies \(\Gamma(n+1)=\)", [r"\(n!\)", r"\((n+1)!\)", r"\(n\)", r"\(e^n\)"], r"For integers."),
 (r"\(\int_{-\infty}^\infty e^{-x^2}dx\) equals", [r"\(\sqrt\pi\)", r"\(\pi\)", "1", r"\(\sqrt{2\pi}\)"], r"Gaussian integral."),
 (r"If \(0\le f\le g\) and \(\int g\) converges, then \(\int f\)", ["converges", "diverges", "is negative", "cannot be decided"], r"Comparison test."),
]
@tpl(6)
def t_ptest(r):
    p = sp.sympify(r.choice([2, 3, 4, sp.Rational(3, 2), sp.Rational(5, 2)])); v = I(x ** -p, (x, 1, sp.oo))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_1^\\infty {L(x ** -p)}\\,dx\\).", v, [1 / (p + 1), 1 / p, p - 1], f"\\(\\dfrac{{1}}{{p-1}}\\) with \\(p={L(p)}\\): <span class='ans'>{m(v)}</span>.")
@tpl(6)
def t_exp(r):
    a = sp.sympify(r.choice([1, 2, 3, 4, 5, sp.Rational(1, 2)])); n = r.choice([0, 1, 2]); v = I(x ** n * sp.exp(-a * x), (x, 0, sp.oo))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^\\infty {L(x ** n * sp.exp(-a * x))}\\,dx\\).", v, [1 / a, sp.factorial(n) / a ** n if n else a, sp.factorial(n + 1) / a ** (n + 1)], f"\\(n!/a^{{n+1}}\\): <span class='ans'>{m(v)}</span>.")
@tpl(6)
def t_type2(r):
    p = r.choice([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(2, 3), sp.Rational(1, 4)]); b = r.choice([1, 8, 4]); v = I(x ** -p, (x, 0, b))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{b}}} {L(x ** -p)}\\,dx\\).", sp.simplify(v), [1 / (1 - p), b ** (1 - p), 1 / p], f"\\(\\dfrac{{x^{{1-p}}}}{{1-p}}\\Big|_0^{{{b}}}=\\)<span class='ans'>{m(sp.simplify(v))}</span>.")
@tpl(6)
def t_atan_inf(r):
    a = nz(r, 1, 5); v = I(1 / (x ** 2 + a ** 2), (x, 0, sp.oo))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^\\infty\\frac{{dx}}{{x^2+{a * a}}}\\).", v, [sp.pi / 2, sp.pi / a, sp.pi * a / 2], f"\\(\\tfrac1{a}\\tan^{{-1}}\\tfrac x{a}\\Big|_0^\\infty=\\)<span class='ans'>{m(v)}</span>.")
@tpl(6)
def t_conv(r):
    p = r.choice([sp.Rational(1, 2), 1, 2, 3, sp.Rational(3, 2)]); conv = p > 1
    ans = "converges" if conv else "diverges"
    return ("mcq", f"\\(\\displaystyle\\int_1^\\infty {L(x ** -p)}\\,dx\\)", [ans + (f" to {L(1 / (p - 1))}" if conv else ""), ("diverges" if conv else "converges to 1"), "equals 0", "converges to 1/2" if not (conv and 1 / (p - 1) == sp.Rational(1, 2)) else "converges to 2"],
            f"p-test with \\(p={L(p)}\\): <span class='ans'>{ans}</span>.")

# ═════════════ M7 ═════════════
M[7] = dict(title="Plane area and volumes of revolution", short="Area, volumes", ref="Stewart Ch. 6",
  goals=["Find the area between curves.", "Compute volumes by disk, washer and shell methods.", "Use Pappus's theorem."],
  lesson=r"""
<h3>1. Area between curves</h3>
<p>\(A=\displaystyle\int_a^b[f(x)-g(x)]\,dx\) with \(f\ge g\), where a, b are intersection points. Use horizontal strips (\(dy\)) when the region is easier "right minus left".</p>
<h3>2. Volumes of revolution</h3>
<ul><li><b>Disk</b> (about x-axis): \(V=\pi\int_a^b[f(x)]^2dx\).</li><li><b>Washer</b>: \(V=\pi\int_a^b(R^2-r^2)\,dx\).</li>
<li><b>Shell</b> (about y-axis): \(V=2\pi\int_a^b x\,f(x)\,dx\) — radius × height.</li></ul>
<p><b>Pappus</b>: \(V=2\pi\bar r A\) (area × distance traveled by its centroid).</p>
""" + box("tip", "Known results", r""r"<ul><li>Area between \(y=x^2\) and \(y=kx\): \(k^3/6\).</li><li>Area under a parabolic arch: \(\tfrac23\) × base × height.</li><li>Torus (tube radius r, center distance R): \(V=2\pi^2Rr^2\).</li></ul>""") + box("example", "Worked example", r"""
<p>Rotate \(y=\sqrt x\), \(0\le x\le4\), about the x-axis: \(V=\pi\int_0^4x\,dx=\)<span class="ans">\(8\pi\)</span>.</p>
<p>Area between \(y=x^2\) and \(y=2x\): \(\int_0^2(2x-x^2)dx=\)<span class="ans">4/3</span>.</p>"""),
  formulas=fgrid([("Area", r"A=\int_a^b(f-g)\,dx"), ("Disk", r"V=\pi\int_a^bf^2dx"), ("Washer", r"V=\pi\int_a^b(R^2-r^2)dx"), ("Shell", r"V=2\pi\int_a^bxf(x)dx"),
                  ("Pappus", r"V=2\pi\bar rA"), ("Parabolic arch", r"A=\tfrac23bh")]))
C[7] = [
 (r"The disk method about the x-axis uses", [r"\(\pi\int f(x)^2dx\)", r"\(2\pi\int xf(x)dx\)", r"\(\int f(x)dx\)", r"\(\pi\int f(x)dx\)"], r"Area of a disk πr²."),
 (r"The shell method about the y-axis uses", [r"\(2\pi\int xf(x)dx\)", r"\(\pi\int f(x)^2dx\)", r"\(\pi\int x^2dx\)", r"\(2\pi\int f(x)dx\)"], r"Circumference × height × thickness."),
 (r"Pappus's theorem: volume equals area times", ["the distance traveled by the centroid", "the radius", "π", "the perimeter"], r"\(V=2\pi\bar rA\)."),
 (r"The area under a parabolic arch of base b and height h is", [r"\(\tfrac23bh\)", r"\(\tfrac12bh\)", r"\(bh\)", r"\(\tfrac13bh\)"], r"Archimedes."),
 (r"The washer method is used when the region", ["does not touch the axis of rotation", "touches the axis", "is a triangle", "is unbounded"], r"Hole in the middle."),
 (r"The area between \(y=x^2\) and \(y=x\) is", [r"\(1/6\)", r"\(1/3\)", r"\(1/2\)", r"\(1/12\)"], r"\(\int_0^1(x-x^2)\)."),
 (r"Rotating a right triangle with legs r and h about the leg h gives a", [r"cone of volume \(\tfrac13\pi r^2h\)", "cylinder", "sphere", "hemisphere"], r"Cone."),
 (r"The volume of a torus with tube radius r and center radius R is", [r"\(2\pi^2Rr^2\)", r"\(\pi^2Rr^2\)", r"\(4\pi Rr\)", r"\(2\pi Rr^2\)"], r"Pappus."),
 (r"Area between curves requires the integrand", ["top minus bottom", "bottom minus top", "top plus bottom", "the product"], r"Positive height."),
 (r"To find limits of integration for the area between two curves, you", ["solve for their intersections", "use 0 to 1 always", "use their y-intercepts", "differentiate"], r"Where they meet."),
 (r"Rotating the semicircle \(y=\sqrt{r^2-x^2}\) about the x-axis gives volume", [r"\(\tfrac43\pi r^3\)", r"\(\tfrac23\pi r^3\)", r"\(\pi r^3\)", r"\(\pi r^2\)"], r"A sphere."),
 (r"In the shell method, the factor x is the", ["radius of the shell", "height of the shell", "thickness", "volume"], r"Distance to the axis."),
]
@tpl(7)
def t_area_par(r):
    k = nz(r, 1, 6); v = I(k * x - x ** 2, (x, 0, k))
    return ("sym", f"Find the area bounded by \\(y=x^2\\) and \\(y={k}x\\).", v, [sp.Rational(k ** 3, 3), sp.Rational(k ** 3, 2), sp.Rational(k ** 2, 6)], f"\\(\\int_0^{{{k}}}({k}x-x^2)dx=k^3/6=\\)<span class='ans'>{m(v)}</span>.")
@tpl(7)
def t_area_under(r):
    a = nz(r, 1, 3); b = r.randint(1, 3); f = a * x ** 2 + b; c = r.randint(1, 3); v = I(f, (x, 0, c))
    return ("sym", f"The area under \\(y={L(f)}\\) from \\(x=0\\) to \\(x={c}\\) is", v, [f.subs(x, c) * c, sp.diff(f, x).subs(x, c), v * 2], f"\\(\\int_0^{{{c}}}({L(f)})dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(7)
def t_disk(r):
    h = r.choice([2, 3, 4, 6, 9]); v = sp.pi * I(x, (x, 0, h))
    return ("sym", f"The region under \\(y=\\sqrt x\\), \\(0\\le x\\le{h}\\), is rotated about the x-axis. The volume is", v, [2 * sp.pi * I(x * sp.sqrt(x), (x, 0, h)), sp.pi * I(sp.sqrt(x), (x, 0, h)), sp.Rational(h * h, 2)], f"\\(\\pi\\int_0^{{{h}}}x\\,dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(7)
def t_shell(r):
    k = nz(r, 1, 3); b = r.choice([1, 2, 3]); v = 2 * sp.pi * I(x * k * x ** 2, (x, 0, b))
    return ("sym", f"The region under \\(y={L(k * x ** 2)}\\), \\(0\\le x\\le{b}\\), is rotated about the y-axis. The volume is", v, [sp.pi * I((k * x ** 2) ** 2, (x, 0, b)), 2 * sp.pi * I(k * x ** 2, (x, 0, b)), v / 2],
            f"Shells: \\(2\\pi\\int_0^{{{b}}}x({L(k * x ** 2)})dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(7)
def t_washer(r):
    k = nz(r, 1, 3); v = sp.pi * I((k * x) ** 2 - (x ** 2) ** 2, (x, 0, k))
    return ("sym", f"The region between \\(y=x^2\\) and \\(y={k}x\\) is rotated about the x-axis. The volume is", v, [sp.pi * I((k * x - x ** 2) ** 2, (x, 0, k)), 2 * sp.pi * I(x * (k * x - x ** 2), (x, 0, k)), sp.pi * I(k * x - x ** 2, (x, 0, k))],
            f"Washers: \\(\\pi\\int_0^{{{k}}}[({k}x)^2-(x^2)^2]dx=\\)<span class='ans'>{m(v)}</span>.")
@tpl(7)
def t_pappus(r):
    R_, rr = r.choice([(3, 1), (4, 1), (5, 2), (6, 2), (10, 3)]); v = 2 * sp.pi ** 2 * R_ * rr ** 2
    return ("sym", f"A circle of radius {rr} whose center is {R_} units from an axis is rotated about that axis. The torus volume is", v, [sp.pi ** 2 * R_ * rr ** 2, 4 * sp.pi ** 2 * R_ * rr, 2 * sp.pi * R_ * rr ** 2],
            f"Pappus: \\(V=(2\\pi R)(\\pi r^2)=\\)<span class='ans'>{m(v)}</span>.")

# ═════════════ M8 ═════════════
M[8] = dict(title="Arc length, surface area, centroid and work", short="Arc length, centroid, work", ref="Stewart Ch. 6, 8",
  goals=["Compute arc length and surface area of revolution.", "Locate centroids of plane regions.", "Compute work: springs, pumping, lifting."],
  lesson=r"""
<h3>1. Arc length and surface area</h3>
\[s=\int_a^b\sqrt{1+(y')^2}\,dx,\qquad S=2\pi\int_a^b y\sqrt{1+(y')^2}\,dx\ \text{(about x-axis)}\]
<h3>2. Centroid of a region under \(y=f(x)\)</h3>
\[\bar x=\frac{\int xf\,dx}{\int f\,dx},\qquad \bar y=\frac{\tfrac12\int f^2dx}{\int f\,dx}\]
<p>Known: triangle \(\bar y=h/3\) from base; semicircle \(\bar y=4r/3\pi\); quarter circle \((4r/3\pi,4r/3\pi)\); region under \(y=x^n\) on \([0,b]\): \(\bar x=\frac{n+1}{n+2}b\).</p>
<h3>3. Work</h3>
<ul><li>Spring (Hooke, \(F=kx\)): \(W=\tfrac12k(x_2^2-x_1^2)\).</li><li>Pumping liquid out over the top: \(W=\int\rho g\,A(y)\,(\text{lift distance})\,dy\). Water: \(\rho g=9.81\,\mathrm{kN/m^3}\) (62.4 lb/ft³).</li>
<li>Lifting a hanging chain/rope of length L, weight w per length: \(W=\tfrac12wL^2\).</li></ul>
""" + box("example", "Worked example", r"""
<p>A cylindrical tank, radius 2 m, height 5 m, full of water, pumped out over the top: \(W=\int_0^5 9.81(\pi\cdot4)(5-y)\,dy=9.81(4\pi)(12.5)=\)<span class="ans">1541 kJ</span>.</p>
<p>A spring with \(k=200\,\mathrm{N/m}\) stretched from 0.1 m to 0.3 m: \(W=\tfrac12(200)(0.09-0.01)=\)<span class="ans">8 J</span>.</p>"""),
  formulas=fgrid([("Arc length", r"s=\int\sqrt{1+y'^2}dx"), ("Surface", r"S=2\pi\int y\sqrt{1+y'^2}dx"), ("Centroid x", r"\bar x=\frac{\int xf}{\int f}"),
                  ("Centroid y", r"\bar y=\frac{\frac12\int f^2}{\int f}"), ("Spring", r"W=\tfrac12k(x_2^2-x_1^2)"), ("Pumping", r"W=\int\rho gA(y)\,d(y)\,dy"),
                  ("Semicircle", r"\bar y=\frac{4r}{3\pi}")]))
C[8] = [
 (r"Arc length of \(y=f(x)\) uses the integrand", [r"\(\sqrt{1+(f')^2}\)", r"\(1+(f')^2\)", r"\(\sqrt{1+f^2}\)", r"\(f'\)"], r"Pythagoras on ds."),
 (r"The centroid of a triangle is located from the base at", [r"\(h/3\)", r"\(h/2\)", r"\(2h/3\)", r"\(h/4\)"], r"Medians meet at 1/3."),
 (r"The centroid of a semicircular area is at a distance from the diameter of", [r"\(4r/3\pi\)", r"\(r/2\)", r"\(2r/\pi\)", r"\(3r/8\)"], r"Standard."),
 (r"The work to stretch a spring from 0 to x is", [r"\(\tfrac12kx^2\)", r"\(kx\)", r"\(kx^2\)", r"\(\tfrac12kx\)"], r"Area under F = kx."),
 (r"The weight density of water in SI is about", [r"\(9.81\,\mathrm{kN/m^3}\)", r"\(1000\,\mathrm{N/m^3}\)", r"\(62.4\,\mathrm{kN/m^3}\)", r"\(9.81\,\mathrm{N/m^3}\)"], r"ρg = 1000 × 9.81."),
 (r"The weight density of water in English units is", ["62.4 lb/ft³", "32.2 lb/ft³", "1000 lb/ft³", "8.34 lb/ft³"], r"Standard."),
 (r"The work to lift a uniform hanging chain of length L and weight w per length to the top is", [r"\(\tfrac12wL^2\)", r"\(wL^2\)", r"\(wL\)", r"\(\tfrac13wL^2\)"], r"Average lift L/2."),
 (r"The surface area of a sphere of radius r is", [r"\(4\pi r^2\)", r"\(\tfrac43\pi r^3\)", r"\(2\pi r^2\)", r"\(\pi r^2\)"], r"Rotating a semicircle."),
 (r"The arc length of a circle of radius r is", [r"\(2\pi r\)", r"\(\pi r^2\)", r"\(\pi r\)", r"\(4r\)"], r"Circumference."),
 (r"For pumping liquid, each layer's work is weight times", ["the distance it is lifted", "the depth of the tank", "the radius", "the time"], r"W = Fd."),
 (r"The centroid of the region under \(y=x^2\) on \([0,b]\) has \(\bar x=\)", [r"\(3b/4\)", r"\(b/2\)", r"\(2b/3\)", r"\(b/3\)"], r"\((n+1)/(n+2)\cdot b\)."),
 (r"Hooke's law states that spring force is", ["proportional to displacement", "constant", "proportional to velocity", "inversely proportional to displacement"], r"F = kx."),
]
@tpl(8)
def t_spring(r):
    k, x1, x2 = r.choice([100, 200, 300, 500, 800]), r.choice([0, 0.05, 0.1]), r.choice([0.2, 0.3, 0.4])
    w = 0.5 * k * (x2 ** 2 - x1 ** 2)
    return ("num", f"A spring has \\(k={k}\\,\\mathrm{{N/m}}\\). The work (J) to stretch it from {x1} m to {x2} m beyond natural length is", w, [k * (x2 - x1), 0.5 * k * (x2 - x1) ** 2, k * (x2 ** 2 - x1 ** 2)], None,
            f"\\(W=\\tfrac12k(x_2^2-x_1^2)=\\)<span class='ans'>{sig(w)}</span> J.")
@tpl(8)
def t_pump(r):
    R_, H = r.choice([1, 2, 3]), r.choice([3, 4, 5, 6]); w = 9.81 * math.pi * R_ ** 2 * H ** 2 / 2
    return ("num", f"A full vertical cylindrical tank (radius {R_} m, height {H} m) of water is pumped out over the top. The work (kJ) is", w, [9.81 * math.pi * R_ ** 2 * H ** 2, 9.81 * math.pi * R_ ** 2 * H, w / 9.81], None,
            f"\\(W=\\int_0^{{{H}}}9.81\\pi({R_})^2({H}-y)dy=9.81\\pi r^2\\tfrac{{H^2}}{{2}}=\\)<span class='ans'>{sig(w)}</span> kJ.")
@tpl(8)
def t_chain(r):
    Lc, wpm = r.choice([10, 20, 30, 50]), r.choice([2, 5, 10, 15]); W = 0.5 * wpm * Lc ** 2
    return ("num", f"A {Lc} m cable weighing {wpm} N/m hangs from a winch. The work (J) to wind it all up is", W, [wpm * Lc ** 2, wpm * Lc, W / 3 * 2], None, f"\\(W=\\tfrac12wL^2=\\)<span class='ans'>{sig(W)}</span> J.")
@tpl(8)
def t_arc(r):
    a = r.choice([3, 8, 15, 24]); f = sp.Rational(2, 3) * x ** sp.Rational(3, 2); v = I(sp.sqrt(1 + sp.diff(f, x) ** 2), (x, 0, a))
    return ("sym", f"Find the arc length of \\(y=\\tfrac23x^{{3/2}}\\) from \\(x=0\\) to \\(x={a}\\).", sp.simplify(v), [f.subs(x, a), sp.Rational(2, 3) * (a + 1) ** sp.Rational(3, 2), sp.sqrt(a ** 2 + f.subs(x, a) ** 2)],
            f"\\(y'=\\sqrt x\\); \\(s=\\int_0^{{{a}}}\\sqrt{{1+x}}\\,dx=\\tfrac23[(1+x)^{{3/2}}]_0^{{{a}}}=\\)<span class='ans'>{m(sp.simplify(v))}</span>.")
@tpl(8)
def t_centroid(r):
    n, b = r.choice([1, 2, 3]), r.choice([1, 2, 3, 4]); f = x ** n; xb = sp.simplify(I(x * f, (x, 0, b)) / I(f, (x, 0, b)))
    return ("sym", f"The x-coordinate of the centroid of the region under \\(y={L(f)}\\), \\(0\\le x\\le{b}\\), is", xb, [sp.Rational(b, 2), sp.Rational(n * b, n + 1), sp.Rational(b, n + 2)],
            f"\\(\\bar x=\\dfrac{{\\int_0^{{{b}}}x^{{{n + 1}}}dx}}{{\\int_0^{{{b}}}x^{{{n}}}dx}}=\\tfrac{{n+1}}{{n+2}}b=\\)<span class='ans'>{m(xb)}</span>.")
@tpl(8)
def t_surf(r):
    a, h = nz(r, 1, 3), r.choice([1, 2, 3, 4]); f = a * x; S = 2 * sp.pi * I(f * sp.sqrt(1 + a ** 2), (x, 0, h))
    return ("sym", f"The line \\(y={L(f)}\\), \\(0\\le x\\le{h}\\), is rotated about the x-axis. The lateral surface area of the cone is", sp.simplify(S), [2 * sp.pi * I(f, (x, 0, h)), sp.pi * (a * h) ** 2 * h / 3, sp.pi * a * h * h],
            f"\\(S=2\\pi\\int_0^{{{h}}}{L(f)}\\sqrt{{1+{a * a}}}\\,dx=\\pi rl=\\)<span class='ans'>{m(sp.simplify(S))}</span>.")

# ═════════════ M9 ═════════════
M[9] = dict(title="Double and triple integrals", short="Multiple integrals", ref="Stewart Ch. 15",
  goals=["Evaluate iterated integrals over rectangles and general regions.", "Change the order of integration.", "Use polar coordinates and triple integrals for volume."],
  lesson=r"""
<h3>1. Double integrals</h3>
<p>Over a rectangle, integrate inside out: \(\displaystyle\int_a^b\int_c^d f(x,y)\,dy\,dx\). If \(f=g(x)h(y)\), it splits into a product. Over a general region, the inner limits may depend on the outer variable. \(\iint_R 1\,dA\) = area; \(\iint_R f\,dA\) = volume under \(z=f\).</p>
<h3>2. Polar coordinates</h3>
<p>\(dA=r\,dr\,d\theta\) (don't forget the \(r\)). Area of a circle: \(\int_0^{2\pi}\int_0^a r\,dr\,d\theta=\pi a^2\).</p>
<h3>3. Triple integrals</h3>
<p>\(\iiint_E 1\,dV\) = volume. Cylindrical: \(dV=r\,dz\,dr\,d\theta\). Spherical: \(dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\).</p>
""" + box("trap", "Traps", r""r"<ul><li>Missing the Jacobian \(r\) in polar or \(\rho^2\sin\phi\) in spherical.</li><li>When reversing the order, redraw the region; limits are not simply swapped.</li></ul>""") + box("example", "Worked example", r"""
<p>\(\int_0^1\int_0^2 xy^2\,dy\,dx=\left(\int_0^1x\,dx\right)\left(\int_0^2y^2dy\right)=\tfrac12\cdot\tfrac83=\)<span class="ans">4/3</span>.</p>
<p>Volume under \(z=6-2x-3y\) in the first octant: region \(2x+3y\le6\); \(V=\tfrac16(3)(2)(6)=\)<span class="ans">6</span>.</p>"""),
  formulas=fgrid([("Iterated", r"\int_a^b\int_c^d f\,dy\,dx"), ("Separable", r"\iint g(x)h(y)=\int g\int h"), ("Polar", r"dA=r\,dr\,d\theta"),
                  ("Cylindrical", r"dV=r\,dz\,dr\,d\theta"), ("Spherical", r"dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta"), ("Tetrahedron", r"V=\tfrac16abc")]))
C[9] = [
 (r"In polar coordinates, \(dA\) equals", [r"\(r\,dr\,d\theta\)", r"\(dr\,d\theta\)", r"\(r^2dr\,d\theta\)", r"\(\theta\,dr\,dr\)"], r"Jacobian r."),
 (r"In spherical coordinates, \(dV\) equals", [r"\(\rho^2\sin\phi\,d\rho\,d\phi\,d\theta\)", r"\(\rho\,d\rho\,d\phi\,d\theta\)", r"\(\rho^2d\rho\,d\phi\,d\theta\)", r"\(r\,dz\,dr\,d\theta\)"], r"Standard."),
 (r"\(\iint_R1\,dA\) gives", ["the area of R", "the volume over R", "zero", "the perimeter"], r"Integrand 1."),
 (r"\(\iiint_E1\,dV\) gives", ["the volume of E", "the surface area", "the mass always", "zero"], r"Integrand 1."),
 (r"For \(f(x,y)=g(x)h(y)\) over a rectangle, the double integral equals", ["the product of single integrals", "the sum of single integrals", "zero", "g times h"], r"Fubini."),
 (r"The volume of the tetrahedron bounded by the coordinate planes and \(x/a+y/b+z/c=1\) is", [r"\(abc/6\)", r"\(abc/3\)", r"\(abc\)", r"\(abc/2\)"], r"Standard."),
 (r"Changing the order of integration requires", ["redrawing the region and finding new limits", "swapping the limits only", "nothing", "changing the integrand"], r"Region-based."),
 (r"In cylindrical coordinates, \(dV\) equals", [r"\(r\,dz\,dr\,d\theta\)", r"\(dz\,dr\,d\theta\)", r"\(r^2dz\,dr\,d\theta\)", r"\(\rho^2\sin\phi\,d\rho\)"], r"Polar plus z."),
 (r"\(\iint_R f\,dA\) with \(f\ge0\) represents", ["the volume under z = f over R", "the area of R", "the average of f", "the centroid"], r"Geometric meaning."),
 (r"The area of a circle of radius a via polar integration is", [r"\(\int_0^{2\pi}\int_0^ar\,dr\,d\theta=\pi a^2\)", r"\(\int_0^{2\pi}\int_0^adr\,d\theta=2\pi a\)", r"\(\int_0^{\pi}\int_0^ar\,dr\,d\theta\)", r"\(\pi a\)"], r"With r."),
 (r"Fubini's theorem allows", ["switching the order of integration for continuous f on a rectangle", "differentiating under the integral", "dropping the Jacobian", "integrating discontinuous f only"], r"Iterated order."),
 (r"The mass of a lamina with density δ over R is", [r"\(\iint_R\delta\,dA\)", r"\(\iint_R1\,dA\)", r"\(\int\delta\,dx\)", r"\(\delta\cdot\pi\)"], r"Density times area."),
]
@tpl(9)
def t_dbl_rect(r):
    p, q = r.choice([1, 2]), r.choice([1, 2, 3]); a, b = r.choice([1, 2]), r.choice([1, 2, 3]); f = x ** p * y ** q; v = sp.integrate(f, (y, 0, b), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\int_0^{{{b}}}{L(f)}\\,dy\\,dx\\).", v, [f.subs({x: a, y: b}), sp.integrate(f, (y, 0, b)).subs(x, a), v * (p + 1)], f"Separable: \\(\\int_0^{{{a}}}x^{p}dx\\cdot\\int_0^{{{b}}}y^{q}dy=\\)<span class='ans'>{m(v)}</span>.")
@tpl(9)
def t_dbl_var(r):
    a = r.choice([1, 2]); f = r.choice([x * y, x + y, x ** 2]); v = sp.integrate(f, (y, 0, x), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\int_0^{{x}}({L(f)})\\,dy\\,dx\\).", v, [sp.integrate(f, (y, 0, a), (x, 0, a)), sp.integrate(f, (x, 0, y), (y, 0, a)) * 2 + 1, v * 2], f"Inner: \\({L(sp.integrate(f, (y, 0, x)))}\\); outer: <span class='ans'>{m(v)}</span>.")
@tpl(9)
def t_polar(r):
    a = nz(r, 1, 5); v = sp.integrate(r_, (r_, 0, a), (th, 0, 2 * sp.pi))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{2\\pi}}\\int_0^{{{a}}} r\\,dr\\,d\\theta\\).", v, [2 * sp.pi * a, sp.pi * a ** 2 / 2, sp.pi * a], f"\\(2\\pi\\cdot\\tfrac{{a^2}}{{2}}=\\)<span class='ans'>{m(v)}</span> (area of a circle).")
@tpl(9)
def t_tetra(r):
    a, b, c = nz(r, 1, 6), nz(r, 1, 6), nz(r, 1, 6); v = sp.Rational(a * b * c, 6)
    return ("sym", f"Find the volume of the tetrahedron bounded by the coordinate planes and \\(\\dfrac x{{{a}}}+\\dfrac y{{{b}}}+\\dfrac z{{{c}}}=1\\).", v, [sp.Integer(a * b * c), sp.Rational(a * b * c, 3), sp.Rational(a * b * c, 2)], f"\\(V=\\tfrac16abc=\\)<span class='ans'>{m(v)}</span>.")
@tpl(9)
def t_triple(r):
    a, b, c = nz(r, 1, 3), nz(r, 1, 3), nz(r, 1, 3); f = x * y * z; v = sp.integrate(f, (z, 0, c), (y, 0, b), (x, 0, a))
    return ("sym", f"Evaluate \\(\\displaystyle\\int_0^{{{a}}}\\int_0^{{{b}}}\\int_0^{{{c}}}xyz\\,dz\\,dy\\,dx\\).", v, [sp.Integer(a * b * c), sp.Rational(a * b * c, 2), sp.Rational(a * a * b * b * c * c, 4)], f"\\(\\tfrac{{a^2}}{{2}}\\tfrac{{b^2}}{{2}}\\tfrac{{c^2}}{{2}}=\\)<span class='ans'>{m(v)}</span>.")
@tpl(9)
def t_vol_plane(r):
    a, b = nz(r, 1, 3), nz(r, 1, 3); c = r.choice([4, 6, 8]); f = c - a * x - b * y
    v = sp.integrate(f, (y, 0, (c - a * x) / b), (x, 0, sp.Rational(c, a)))
    return ("sym", f"Find the volume in the first octant under the plane \\(z={L(f)}\\).", v, [v * 2, v / 2, sp.Rational(c ** 3, a * b * 2)], f"Tetrahedron with intercepts \\({L(sp.Rational(c, a))},{L(sp.Rational(c, b))},{c}\\): \\(V=\\tfrac16\\cdot\\)product \\(=\\)<span class='ans'>{m(v)}</span>.")


if __name__ == "__main__":
    from calc2_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from calc2_sheets import S as SHEETS      # full formula sheet: every formula the lesson teaches
    for n, rows in SHEETS.items():
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in rows])
    from common import add_figs
    add_figs("calc2", M, T)
    assemble("calc2", "MATH 103", "Calculus 2", "Stewart, Calculus; Love & Rainville", M, C, T, seed=103, prefix="CA2",
             blurb="integration formulas and techniques, improper integrals, areas and volumes, arc length, centroids, work and multiple integrals")

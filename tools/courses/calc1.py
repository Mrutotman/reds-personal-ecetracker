r"""Build content/calc1/course.js — Calculus 1 (MATH 101), differential calculus.
  python3 tools/courses/calc1.py
Every computed answer comes from SymPy. References: Stewart, Calculus; Love & Rainville, Differential and Integral Calculus.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import sympy as sp
from common import box, fgrid, assemble, sig

x, y, t, u = sp.symbols("x y t u", real=True)
L = sp.latex
def m(e): return "\\(" + L(e) + "\\)"
def nz(r, lo=1, hi=5):            # nonzero int
    v = 0
    while v == 0: v = r.randint(-hi, hi) if lo < 0 else r.randint(lo, hi)
    return v
def fnum(v): return float(sp.N(v))

M, C, T = {}, {}, {n: [] for n in range(1, 10)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d

# ═════════════ M1 Functions ═════════════
M[1] = dict(title="Functions, graphs and inverse functions", short="Functions, inverses", ref="Stewart Ch. 1",
  goals=["Find domain and range of algebraic, radical, log and rational functions.", "Evaluate and form composite functions.",
         "Find inverse functions; recognize even and odd functions."],
  lesson=r"""
<h3>1. Functions, domain and range</h3>
<p>A function assigns exactly one output to each input. The <b>domain</b> is every input that gives a real output. Rules of thumb:</p>
<ul><li>Denominator \(\ne0\).</li><li>Even root: radicand \(\ge0\).</li><li>Logarithm: argument \(>0\).</li><li>\(\tan x\): \(x\ne\frac{\pi}{2}+k\pi\).</li></ul>
<h3>2. Composition and inverses</h3>
<p>\((f\circ g)(x)=f(g(x))\): apply \(g\) first. Generally \(f\circ g\ne g\circ f\).</p>
<p>A one-to-one function has an inverse with \(f(f^{-1}(x))=x\). To find it: write \(y=f(x)\), swap \(x\) and \(y\), solve for \(y\). The graph of \(f^{-1}\) is the mirror of \(f\) across \(y=x\); domain and range swap.</p>
""" + box("tip", "Even, odd, periodic", r"""<p>Even: \(f(-x)=f(x)\), symmetric about the y-axis (\(x^2,\cos x\)). Odd: \(f(-x)=-f(x)\), symmetric about the origin (\(x^3,\sin x\)). Period of \(\sin(bx)\) and \(\cos(bx)\) is \(2\pi/|b|\); of \(\tan(bx)\), \(\pi/|b|\).</p>""") + box("example", "Worked example", r"""
<p>\(f(x)=\dfrac{2x+3}{x-1}\). Inverse: \(x=\dfrac{2y+3}{y-1}\Rightarrow xy-x=2y+3\Rightarrow y(x-2)=x+3\), so \(f^{-1}(x)=\)<span class="ans">\(\dfrac{x+3}{x-2}\)</span>. Domain of \(f\): \(x\ne1\); range of \(f\): \(y\ne2\).</p>"""),
  formulas=fgrid([("Composition", r"(f\circ g)(x)=f(g(x))"), ("Inverse", r"f(f^{-1}(x))=x"), ("Even / odd", r"f(-x)=\pm f(x)"),
                  ("Period", r"\sin bx:\ \tfrac{2\pi}{|b|},\ \tan bx:\ \tfrac{\pi}{|b|}"), ("Möbius inverse", r"y=\frac{ax+b}{cx+d}\Rightarrow x=\frac{b-dy}{cy-a}")]))
C[1] = [
 (r"The domain of \(f(x)=\sqrt{x-3}\) is", [r"\(x\ge3\)", r"\(x>3\)", r"\(x\le3\)", "all real x"], r"Radicand \(\ge0\)."),
 (r"The domain of \(f(x)=\ln(x+2)\) is", [r"\(x>-2\)", r"\(x\ge-2\)", r"\(x>2\)", "all real x"], r"Log argument must be positive."),
 (r"\(f(x)=x^4-3x^2\) is", ["even", "odd", "neither", "both"], r"\(f(-x)=f(x)\)."),
 (r"\(f(x)=x^3+\sin x\) is", ["odd", "even", "neither", "periodic"], r"Both terms are odd."),
 (r"The period of \(\sin 3x\) is", [r"\(2\pi/3\)", r"\(3\pi\)", r"\(\pi/3\)", r"\(6\pi\)"], r"\(2\pi/b\)."),
 (r"The graph of \(f^{-1}\) is the reflection of \(f\) across", [r"the line \(y=x\)", "the x-axis", "the y-axis", "the origin"], r"Swapping x and y."),
 (r"A function has an inverse function only if it is", ["one-to-one", "even", "continuous", "periodic"], r"Horizontal line test."),
 (r"If \(f(x)=2x\) and \(g(x)=x+1\), then \(f(g(x))\) is", [r"\(2x+2\)", r"\(2x+1\)", r"\(2x^2+2x\)", r"\(x+2\)"], r"\(f(x+1)=2(x+1)\)."),
 (r"The range of \(f(x)=x^2+1\) is", [r"\(y\ge1\)", r"\(y\ge0\)", "all real y", r"\(y>1\)"], r"\(x^2\ge0\)."),
 (r"The domain of \(f(x)=\dfrac{1}{x^2-4}\) is all real x except", [r"\(\pm2\)", "2 only", "0", r"\(\pm4\)"], r"Denominator zero at \(x=\pm2\)."),
 (r"The period of \(\tan 2x\) is", [r"\(\pi/2\)", r"\(\pi\)", r"\(2\pi\)", r"\(4\pi\)"], r"\(\pi/b\)."),
 (r"The inverse of \(f(x)=e^x\) is", [r"\(\ln x\)", r"\(e^{-x}\)", r"\(1/e^x\)", r"\(\log_{10}x\)"], r"Natural log."),
]
@tpl(1)
def t_comp(r):
    a, b, c, k = nz(r, 1, 4), r.randint(-5, 5), nz(r, 1, 3), r.randint(-3, 3)
    f, g = a * x + b, c * x ** 2 - 1
    v = f.subs(x, g.subs(x, k)); w = g.subs(x, f.subs(x, k))
    return ("num", f"If \\(f(x)={L(f)}\\) and \\(g(x)={L(g)}\\), find \\(f(g({k}))\\).", fnum(v), [fnum(w), fnum(f.subs(x, k) * g.subs(x, k)), fnum(f.subs(x, k) + g.subs(x, k))], None,
            f"\\(g({k})={L(g.subs(x, k))}\\); \\(f({L(g.subs(x, k))})=\\)<span class='ans'>{L(v)}</span>. (\\(g(f({k}))={L(w)}\\) is different.)")
@tpl(1)
def t_inv(r):
    a, b, c, d = nz(r, 1, 5), r.randint(-5, 5), nz(r, 1, 3), r.randint(-4, 4)
    if a * d - b * c == 0: d += 1
    f = (a * x + b) / (c * x + d); inv = (b - d * x) / (c * x - a)
    return ("sym", f"Find the inverse of \\(f(x)={L(f)}\\).", inv, [(d * x - b) / (a - c * x) * -1 + 0 * x if False else (c * x + d) / (a * x + b), (b + d * x) / (c * x + a), (x - b) / a],
            f"Swap: \\(x=\\dfrac{{ay+b}}{{cy+d}}\\Rightarrow y(cx-a)=b-dx\\Rightarrow f^{{-1}}(x)=\\)<span class='ans'>{m(inv)}</span>.", lambda s: "f^{-1}(x)=" + s)
@tpl(1)
def t_invval(r):
    a, b, k = nz(r, 2, 6), r.randint(-6, 6), r.randint(-5, 10)
    f = a * x + b; v = sp.Rational(k - b, a)
    return ("num", f"If \\(f(x)={L(f)}\\), find \\(f^{{-1}}({k})\\).", float(v), [a * k + b, 1 / (a * k + b) if a * k + b else 7, float(sp.Rational(k + b, a))], None,
            f"Solve \\({L(f)}={k}\\): \\(x=\\)<span class='ans'>{m(v)}</span>.")
@tpl(1)
def t_domain(r):
    a, b = nz(r, 1, 4), r.randint(-8, 8)
    kind = r.choice(["sqrt", "log", "rsqrt"]); c = sp.Rational(-b, a)
    if kind == "sqrt": q, right, wr = f"\\(\\sqrt{{{L(a * x + b)}}}\\)", f"\\(x\\ge {L(c)}\\)", [f"\\(x> {L(c)}\\)", f"\\(x\\le {L(c)}\\)", f"\\(x\\ge {L(-c)}\\)"]
    elif kind == "log": q, right, wr = f"\\(\\ln({L(a * x + b)})\\)", f"\\(x> {L(c)}\\)", [f"\\(x\\ge {L(c)}\\)", f"\\(x< {L(c)}\\)", f"\\(x> {L(-c)}\\)"]
    else: q, right, wr = f"\\(\\dfrac{{1}}{{\\sqrt{{{L(a * x + b)}}}}}\\)", f"\\(x> {L(c)}\\)", [f"\\(x\\ge {L(c)}\\)", f"\\(x\\ne {L(c)}\\)", f"\\(x< {L(c)}\\)"]
    ch = [right] + [w for w in wr if w != right][:3]
    if len(set(ch)) < 4: ch = [right, wr[0], wr[1], "all real x"]
    return ("mcq", f"The domain of {q} is", ch, f"Set the argument {'≥ 0' if kind == 'sqrt' else '> 0'}: \\({L(a * x + b)}{'\\ge' if kind == 'sqrt' else '>'}0\\Rightarrow\\)<span class='ans'>{right}</span>.")
@tpl(1)
def t_period(r):
    b = r.choice([2, 3, 4, 5, sp.Rational(1, 2), sp.Rational(1, 3)]); fn = r.choice(["sin", "cos", "tan"])
    p = (sp.pi if fn == "tan" else 2 * sp.pi) / b
    return ("sym", f"The period of \\(\\{fn}({L(b * x)})\\) is", p, [p * 2 if fn == "tan" else p / 2, 2 * sp.pi * b, sp.pi * b], f"Period \\(={'\\pi' if fn == 'tan' else '2\\pi'}/|b|=\\)<span class='ans'>{m(p)}</span>.")

# ═════════════ M2 Limits ═════════════
M[2] = dict(title="Limits and continuity", short="Limits, continuity", ref="Stewart Ch. 2",
  goals=["Evaluate limits by substitution, factoring and rationalizing.", "Evaluate limits at infinity and the special limits.",
         "Use L'Hôpital's rule for 0/0 and ∞/∞.", "Test continuity at a point."],
  lesson=r"""
<h3>1. Techniques</h3>
<ol><li><b>Substitute.</b> If you get a number, done.</li><li><b>0/0:</b> factor and cancel, rationalize, or use L'Hôpital: \(\lim\frac fg=\lim\frac{f'}{g'}\).</li>
<li><b>Nonzero/0:</b> the limit is infinite or does not exist (check one-sided limits).</li></ol>
<h3>2. Limits at infinity</h3>
<p>Rational function \(\dfrac{a_nx^n+\cdots}{b_mx^m+\cdots}\) as \(x\to\infty\): if \(n<m\), 0; if \(n=m\), \(a_n/b_m\); if \(n>m\), \(\pm\infty\).</p>
<h3>3. Special limits</h3>
\[\lim_{x\to0}\frac{\sin x}{x}=1,\quad \lim_{x\to0}\frac{1-\cos x}{x}=0,\quad \lim_{x\to0}\frac{e^x-1}{x}=1,\quad \lim_{x\to\infty}\left(1+\frac ax\right)^{x}=e^a\]
<h3>4. Continuity</h3>
<p>\(f\) is continuous at \(a\) if \(f(a)\) exists, \(\lim_{x\to a}f(x)\) exists, and they are equal. Polynomials, \(\sin\), \(\cos\), \(e^x\) are continuous everywhere; rational functions except where the denominator is 0.</p>
""" + box("trap", "Traps", r"""<ul><li>\(\lim\frac{\sin kx}{x}=k\), not 1.</li><li>L'Hôpital needs 0/0 or ∞/∞; differentiate top and bottom separately (not the quotient rule).</li><li>A removable discontinuity (hole) still means "not continuous".</li></ul>""") + box("example", "Worked example", r"""
<p>\(\displaystyle\lim_{x\to3}\frac{x^2-9}{x-3}=\lim_{x\to3}(x+3)=\)<span class="ans">6</span>. \(\displaystyle\lim_{x\to\infty}\frac{3x^2-x}{5x^2+2}=\)<span class="ans">3/5</span>. \(\displaystyle\lim_{x\to0}\frac{\sin 4x}{x}=\)<span class="ans">4</span>.</p>"""),
  formulas=fgrid([("sin x / x", r"\lim_{x\to0}\frac{\sin x}{x}=1"), ("e limit", r"\lim_{x\to\infty}\Big(1+\frac ax\Big)^x=e^a"), ("e^x", r"\lim_{x\to0}\frac{e^x-1}{x}=1"),
                  ("L'Hôpital", r"\lim\frac fg=\lim\frac{f'}{g'}"), ("Degree rule", r"n=m:\ \frac{a_n}{b_m}"), ("Continuity", r"\lim_{x\to a}f=f(a)")]))
C[2] = [
 (r"\(\displaystyle\lim_{x\to0}\frac{\sin x}{x}\) equals", ["1", "0", r"\(\infty\)", "does not exist"], r"Standard limit."),
 (r"L'Hôpital's rule applies to the indeterminate forms", ["0/0 and ∞/∞", "1/0 only", "0·∞ directly", "any quotient"], r"Other forms must be rewritten first."),
 (r"If \(\lim_{x\to a^-}f\ne\lim_{x\to a^+}f\), then \(\lim_{x\to a}f\)", ["does not exist", "is the average", "is zero", "is infinite"], r"Both one-sided limits must agree."),
 (r"\(\lim_{x\to\infty}\dfrac{1}{x}\) equals", ["0", "1", r"\(\infty\)", "−1"], r"Grows without bound in the denominator."),
 (r"A function with a hole at \(x=a\) has", ["a removable discontinuity", "a jump discontinuity", "an infinite discontinuity", "no discontinuity"], r"The limit exists but \(f(a)\) is missing or different."),
 (r"\(\lim_{x\to\infty}\left(1+\frac1x\right)^x\) equals", [r"\(e\)", "1", r"\(\infty\)", "0"], r"Definition of e."),
 (r"For a rational function, if the degree of the numerator is less than the denominator, the limit as \(x\to\infty\) is", ["0", "the ratio of leading coefficients", r"\(\infty\)", "1"], r"Bottom grows faster."),
 (r"Polynomials are continuous", ["everywhere", "only for x > 0", "except at their roots", "only on closed intervals"], r"Standard result."),
 (r"\(\lim_{x\to0}\dfrac{1-\cos x}{x}\) equals", ["0", "1", r"\(1/2\)", "does not exist"], r"Multiply by \(1+\cos x\) or use L'Hôpital."),
 (r"\(1^\infty\) is", ["an indeterminate form", "always 1", "always infinite", "0"], r"Like \((1+1/x)^x\to e\)."),
 (r"\(\lim_{x\to0^+}\ln x\) is", [r"\(-\infty\)", "0", r"\(\infty\)", "1"], r"Log falls without bound near 0."),
 (r"The Intermediate Value Theorem requires the function to be", ["continuous on a closed interval", "differentiable everywhere", "increasing", "a polynomial"], r"Continuity on [a, b]."),
]
@tpl(2)
def t_lim_factor(r):
    a, k = nz(r, 1, 6), nz(r, 1, 3)
    f = (x ** 2 - a ** 2) * k / (x - a); v = 2 * a * k
    return ("num", f"Evaluate \\(\\displaystyle\\lim_{{x\\to{a}}}{L(sp.factor((x**2-a**2)*k))}\\big/({L(x - a)})\\).", v, [0, a * k, a * a * k], None,
            f"Factor: \\(\\dfrac{{{k}(x-{a})(x+{a})}}{{x-{a}}}={k}(x+{a})\\to\\)<span class='ans'>{v}</span>.")
@tpl(2)
def t_lim_inf(r):
    a, b, c, d, e = nz(r, 1, 7), r.randint(-5, 5), nz(r, 1, 7), r.randint(-5, 5), r.randint(1, 9)
    f = (a * x ** 2 + b * x + e) / (c * x ** 2 + d); v = sp.Rational(a, c)
    return ("sym", f"Evaluate \\(\\displaystyle\\lim_{{x\\to\\infty}}{L(f)}\\).", v, [sp.Integer(0), sp.oo, sp.Rational(e, d) if d else sp.Rational(b, c)], f"Same degree: ratio of leading coefficients \\(={L(v)}\\). <span class='ans'>{m(v)}</span>")
@tpl(2)
def t_lim_sin(r):
    a, b = nz(r, 1, 9), nz(r, 1, 6); v = sp.Rational(a, b)
    return ("sym", f"Evaluate \\(\\displaystyle\\lim_{{x\\to0}}\\frac{{\\sin {a}x}}{{{b}x}}\\).", v, [sp.Integer(1), sp.Rational(b, a), sp.Integer(0)], f"\\(\\dfrac{{\\sin {a}x}}{{{b}x}}=\\dfrac{{{a}}}{{{b}}}\\cdot\\dfrac{{\\sin {a}x}}{{{a}x}}\\to\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_lim_e(r):
    a, b = nz(r, -4, 4), r.choice([1, 2, 3])
    v = sp.exp(a * b)
    return ("sym", f"Evaluate \\(\\displaystyle\\lim_{{x\\to\\infty}}\\left(1+\\frac{{{a}}}{{x}}\\right)^{{{b}x}}\\).", v, [sp.Integer(1), sp.exp(a), sp.exp(sp.Rational(a, b))], f"\\((1+a/x)^{{bx}}\\to e^{{ab}}=\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_lim_lhop(r):
    a, b = nz(r, 1, 5), nz(r, 1, 5)
    f = (sp.exp(a * x) - 1) / sp.sin(b * x); v = sp.Rational(a, b)
    return ("sym", f"Evaluate \\(\\displaystyle\\lim_{{x\\to0}}{L(f)}\\).", v, [sp.Integer(1), sp.Rational(b, a), sp.Integer(0)], f"0/0, L'Hôpital: \\(\\dfrac{{{a}e^{{{a}x}}}}{{{b}\\cos {b}x}}\\to\\)<span class='ans'>{m(v)}</span>.")
@tpl(2)
def t_lim_rat(r):
    a = nz(r, 1, 9) ** 2; s = int(math.isqrt(a))
    f = (sp.sqrt(x) - s) / (x - a); v = sp.Rational(1, 2 * s)
    return ("sym", f"Evaluate \\(\\displaystyle\\lim_{{x\\to{a}}}{L(f)}\\).", v, [sp.Integer(0), sp.Rational(1, s), sp.Integer(2 * s)], f"Rationalize: \\(\\dfrac{{1}}{{\\sqrt x+{s}}}\\to\\)<span class='ans'>{m(v)}</span>.")

# ═════════════ M3 Algebraic derivatives ═════════════
M[3] = dict(title="Derivatives of algebraic functions; chain rule", short="Algebraic derivatives, chain rule", ref="Stewart Ch. 3",
  goals=["Apply the power, sum, product and quotient rules.", "Use the chain rule for compositions such as \\((ax+b)^n\\) and \\(\\sqrt{g(x)}\\).", "Interpret the derivative as slope and rate."],
  lesson=r"""
<h3>1. Definition</h3>
<p>\(f'(x)=\displaystyle\lim_{h\to0}\frac{f(x+h)-f(x)}{h}\): the slope of the tangent line, or the instantaneous rate of change.</p>
<h3>2. Rules</h3>
\[\frac{d}{dx}x^n=nx^{n-1},\quad (uv)'=u'v+uv',\quad \left(\frac uv\right)'=\frac{u'v-uv'}{v^2},\quad \frac{d}{dx}f(g(x))=f'(g(x))\,g'(x)\]
<p>Power rule works for any real \(n\): \(\frac{d}{dx}\sqrt x=\frac1{2\sqrt x}\), \(\frac{d}{dx}\frac1x=-\frac1{x^2}\).</p>
""" + box("tip", "Chain rule in one line", r"""<p>\(\dfrac{d}{dx}[g(x)]^n=n[g(x)]^{n-1}g'(x)\). Example: \(\frac{d}{dx}(3x^2+1)^5=5(3x^2+1)^4(6x)\).</p>""") + box("trap", "Traps", r"""<ul><li>Forgetting the inner derivative \(g'(x)\).</li><li>Quotient rule order: \(u'v-uv'\) (top derivative first), over \(v^2\).</li><li>\((uv)'\ne u'v'\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(y=\dfrac{x^2}{x+1}\): \(y'=\dfrac{2x(x+1)-x^2}{(x+1)^2}=\)<span class="ans">\(\dfrac{x^2+2x}{(x+1)^2}\)</span>. At \(x=1\): \(3/4\).</p>"""),
  formulas=fgrid([("Power", r"(x^n)'=nx^{n-1}"), ("Product", r"(uv)'=u'v+uv'"), ("Quotient", r"\Big(\frac uv\Big)'=\frac{u'v-uv'}{v^2}"),
                  ("Chain", r"[f(g)]'=f'(g)\,g'"), ("Root", r"(\sqrt u)'=\frac{u'}{2\sqrt u}"), ("Reciprocal", r"\Big(\frac1u\Big)'=-\frac{u'}{u^2}")]))
C[3] = [
 (r"The derivative of a constant is", ["0", "1", "the constant", "undefined"], r"No change."),
 (r"The derivative represents the", ["slope of the tangent line", "area under the curve", "average value", "y-intercept"], r"Instantaneous rate of change."),
 (r"\(\frac{d}{dx}(uv)\) equals", [r"\(u'v+uv'\)", r"\(u'v'\)", r"\(u'v-uv'\)", r"\(uv'\)"], r"Product rule."),
 (r"\(\frac{d}{dx}\sqrt x\) equals", [r"\(\dfrac{1}{2\sqrt x}\)", r"\(2\sqrt x\)", r"\(\dfrac{1}{\sqrt x}\)", r"\(\dfrac{\sqrt x}{2}\)"], r"\(x^{1/2}\to\tfrac12x^{-1/2}\)."),
 (r"\(\frac{d}{dx}\dfrac1x\) equals", [r"\(-\dfrac1{x^2}\)", r"\(\dfrac1{x^2}\)", r"\(\ln x\)", r"\(-\dfrac1x\)"], r"\(x^{-1}\to-x^{-2}\)."),
 (r"In the quotient rule, the denominator of the result is", [r"\(v^2\)", r"\(v\)", r"\(u^2\)", r"\(uv\)"], r"\((u'v-uv')/v^2\)."),
 (r"A function differentiable at a point is", ["also continuous there", "not necessarily continuous", "always zero there", "always increasing"], r"Differentiability implies continuity."),
 (r"\(|x|\) at \(x=0\) is", ["continuous but not differentiable", "differentiable", "discontinuous", "undefined"], r"Corner point."),
 (r"\(\frac{d}{dx}(ax+b)^n\) equals", [r"\(an(ax+b)^{n-1}\)", r"\(n(ax+b)^{n-1}\)", r"\(a(ax+b)^{n}\)", r"\(n(ax+b)^{n+1}\)"], r"Chain rule factor a."),
 (r"The derivative of \(f(x)=x^n\) at \(x=1\) is", [r"\(n\)", "1", "0", r"\(n-1\)"], r"\(n\cdot1^{n-1}\)."),
 (r"The limit definition of the derivative is", [r"\(\lim_{h\to0}\frac{f(x+h)-f(x)}{h}\)", r"\(\lim_{h\to0}\frac{f(x+h)+f(x)}{h}\)", r"\(\lim_{h\to\infty}\frac{f(x+h)-f(x)}{h}\)", r"\(\frac{f(b)-f(a)}{b-a}\)"], r"Standard definition."),
 (r"\(\frac{d}{dx}[f(x)]^2\) equals", [r"\(2f(x)f'(x)\)", r"\(2f(x)\)", r"\([f'(x)]^2\)", r"\(2f'(x)\)"], r"Chain rule."),
]
def pick_poly(r, deg=3):
    return sum(r.randint(-6, 6) * x ** k for k in range(deg + 1)) + nz(r, 1, 4) * x ** deg
@tpl(3)
def t_dpoly(r):
    f = sp.expand(pick_poly(r, r.choice([3, 4]))); d = sp.diff(f, x)
    return ("sym", f"Find \\(\\dfrac{{dy}}{{dx}}\\) if \\(y={L(f)}\\).", d, [sp.integrate(f, x), sp.diff(f, x) + sp.diff(f, x, 2), d.subs(x, -x)], f"Power rule term by term: <span class='ans'>{m(d)}</span>.", lambda s: "y'=" + s)
@tpl(3)
def t_dchain(r):
    a, b, n = nz(r, 2, 5), nz(r, -6, 6), r.choice([3, 4, 5, -2, sp.Rational(1, 2)])
    f = (a * x ** 2 + b) ** n; d = sp.diff(f, x)
    return ("sym", f"Differentiate \\(y={L(f)}\\).", d, [n * (a * x ** 2 + b) ** (n - 1), n * (a * x ** 2 + b) ** (n - 1) * a, 2 * a * x * (a * x ** 2 + b) ** n],
            f"Chain rule: \\(n(\\ldots)^{{n-1}}\\cdot {L(2 * a * x)}\\) \\(=\\) <span class='ans'>{m(sp.factor(d))}</span>.", lambda s: "y'=" + s)
@tpl(3)
def t_dquot(r):
    a, b, c = nz(r, 1, 4), r.randint(-5, 5), nz(r, 1, 5)
    f = (a * x ** 2 + b) / (x + c); d = sp.simplify(sp.diff(f, x)); k = r.randint(0, 3)
    v = d.subs(x, k)
    if (k + c) == 0: k += 1; v = d.subs(x, k)
    return ("num", f"If \\(y={L(f)}\\), find \\(y'\\) at \\(x={k}\\).", fnum(v), [fnum(sp.diff(a * x ** 2 + b, x).subs(x, k) / 1), fnum(((2 * a * x) * (x + c) + (a * x ** 2 + b)) / (x + c) ** 2).subs(x, k) if False else fnum((((2 * a * x) * (x + c) + (a * x ** 2 + b)) / (x + c) ** 2).subs(x, k)), fnum(f.subs(x, k))], None,
            f"Quotient rule: \\(y'={L(sp.factor(d))}\\); at \\(x={k}\\): <span class='ans'>{m(v)}</span>.")
@tpl(3)
def t_dprod(r):
    a, b, n = nz(r, 1, 5), r.randint(-4, 4), r.choice([2, 3])
    f = (a * x + b) * x ** n; k = r.randint(1, 3); v = sp.diff(f, x).subs(x, k)
    return ("num", f"Find the slope of \\(y={L(f)}\\) at \\(x={k}\\).", int(v), [int(a * n * k ** (n - 1)), int(f.subs(x, k)), int(a * k ** n)], None,
            f"\\(y'={L(sp.expand(sp.diff(f, x)))}\\); at \\(x={k}\\): <span class='ans'>{v}</span>.")
@tpl(3)
def t_dsqrt(r):
    a, b, k = nz(r, 1, 5), r.randint(0, 9), r.randint(1, 5)
    f = sp.sqrt(a * x ** 2 + b); v = sp.diff(f, x).subs(x, k)
    return ("num", f"Find \\(\\dfrac{{dy}}{{dx}}\\) at \\(x={k}\\) for \\(y={L(f)}\\).", fnum(v), [fnum(1 / (2 * f.subs(x, k))), fnum(a * k / (2 * f.subs(x, k))), fnum(2 * a * k / f.subs(x, k))], None,
            f"\\(y'=\\dfrac{{{2 * a}x}}{{2\\sqrt{{{L(a * x ** 2 + b)}}}}}\\); at \\(x={k}\\): <span class='ans'>{m(sp.nsimplify(v))}</span> \\(\\approx{sig(fnum(v))}\\).")

# ═════════════ M4 Transcendental ═════════════
M[4] = dict(title="Derivatives of trig, inverse trig, log and exponential functions", short="Transcendental derivatives", ref="Stewart Ch. 3",
  goals=["Differentiate the six trig functions and the inverse trig functions.", "Differentiate \\(e^u\\), \\(a^u\\), \\(\\ln u\\), \\(\\log_a u\\).", "Use logarithmic differentiation for \\(x^x\\)-type functions."],
  lesson=r"""
<h3>1. Trig and inverse trig</h3>
\[(\sin u)'=\cos u\,u',\ (\cos u)'=-\sin u\,u',\ (\tan u)'=\sec^2u\,u',\ (\sec u)'=\sec u\tan u\,u'\]
\[(\cot u)'=-\csc^2u\,u',\ (\csc u)'=-\csc u\cot u\,u',\ (\sin^{-1}u)'=\frac{u'}{\sqrt{1-u^2}},\ (\tan^{-1}u)'=\frac{u'}{1+u^2}\]
<p>The "co-" functions (cos, cot, csc, and \(\cos^{-1}\), \(\cot^{-1}\), \(\csc^{-1}\)) carry a minus sign.</p>
<h3>2. Exponential and log</h3>
\[(e^u)'=e^u\,u',\quad (a^u)'=a^u\ln a\,u',\quad (\ln u)'=\frac{u'}{u},\quad (\log_a u)'=\frac{u'}{u\ln a}\]
""" + box("tip", "Logarithmic differentiation", r"""<p>For \(y=x^x\): \(\ln y=x\ln x\Rightarrow \frac{y'}{y}=\ln x+1\Rightarrow y'=x^x(\ln x+1)\). Also useful for messy products and quotients.</p>""") + box("example", "Worked example", r"""
<p>\(y=e^{2x}\sin3x\): \(y'=2e^{2x}\sin3x+3e^{2x}\cos3x=\)<span class="ans">\(e^{2x}(2\sin3x+3\cos3x)\)</span>.</p>
<p>\(y=\ln(x^2+4)\): \(y'=\dfrac{2x}{x^2+4}\).</p>"""),
  formulas=fgrid([("sin / cos", r"(\sin u)'=\cos u\,u'"), ("tan", r"(\tan u)'=\sec^2u\,u'"), ("sec", r"(\sec u)'=\sec u\tan u\,u'"),
                  ("arcsin", r"\frac{u'}{\sqrt{1-u^2}}"), ("arctan", r"\frac{u'}{1+u^2}"), ("e^u", r"(e^u)'=e^uu'"), ("a^u", r"a^u\ln a\,u'"),
                  ("ln u", r"\frac{u'}{u}"), ("log base a", r"\frac{u'}{u\ln a}")]))
C[4] = [
 (r"\(\frac{d}{dx}\cos x\) equals", [r"\(-\sin x\)", r"\(\sin x\)", r"\(-\cos x\)", r"\(\sec^2x\)"], r"Co-function: minus sign."),
 (r"\(\frac{d}{dx}\tan x\) equals", [r"\(\sec^2x\)", r"\(-\csc^2x\)", r"\(\sec x\tan x\)", r"\(\cot x\)"], r"Standard."),
 (r"\(\frac{d}{dx}e^x\) equals", [r"\(e^x\)", r"\(xe^{x-1}\)", r"\(e^x\ln x\)", "1"], r"Its own derivative."),
 (r"\(\frac{d}{dx}\ln x\) equals", [r"\(1/x\)", r"\(\ln x/x\)", r"\(e^x\)", r"\(x\)"], r"Standard."),
 (r"\(\frac{d}{dx}2^x\) equals", [r"\(2^x\ln2\)", r"\(x2^{x-1}\)", r"\(2^x\)", r"\(2^x/\ln2\)"], r"\(a^x\ln a\)."),
 (r"\(\frac{d}{dx}\tan^{-1}x\) equals", [r"\(\dfrac{1}{1+x^2}\)", r"\(\dfrac{1}{\sqrt{1-x^2}}\)", r"\(\sec^2x\)", r"\(-\dfrac1{1+x^2}\)"], r"Standard."),
 (r"\(\frac{d}{dx}\sin^{-1}x\) equals", [r"\(\dfrac{1}{\sqrt{1-x^2}}\)", r"\(\dfrac{1}{1+x^2}\)", r"\(-\dfrac{1}{\sqrt{1-x^2}}\)", r"\(\cos^{-1}x\)"], r"Standard."),
 (r"\(\frac{d}{dx}\sec x\) equals", [r"\(\sec x\tan x\)", r"\(\sec^2x\)", r"\(-\csc x\cot x\)", r"\(\tan^2x\)"], r"Standard."),
 (r"\(\frac{d}{dx}\log_{10}x\) equals", [r"\(\dfrac{1}{x\ln10}\)", r"\(\dfrac1x\)", r"\(\dfrac{\ln10}{x}\)", r"\(10^x\)"], r"\(1/(x\ln a)\)."),
 (r"The best method to differentiate \(y=x^x\) is", ["logarithmic differentiation", "power rule", "exponential rule only", "quotient rule"], r"Variable in base and exponent."),
 (r"\(\frac{d}{dx}\cot x\) equals", [r"\(-\csc^2x\)", r"\(\csc^2x\)", r"\(-\sec^2x\)", r"\(\tan x\)"], r"Co-function: minus."),
 (r"\(\frac{d}{dx}\cos^{-1}x\) equals", [r"\(-\dfrac{1}{\sqrt{1-x^2}}\)", r"\(\dfrac{1}{\sqrt{1-x^2}}\)", r"\(\dfrac{1}{1+x^2}\)", r"\(\sin^{-1}x\)"], r"Negative of arcsin's."),
]
@tpl(4)
def t_dtrig(r):
    a, b = nz(r, 2, 5), nz(r, 1, 4)
    fn = r.choice([sp.sin, sp.cos, sp.tan]); f = fn(a * x ** 2 + b); d = sp.diff(f, x)
    wrong = [sp.diff(fn(u), u).subs(u, a * x ** 2 + b), -d, d / (2 * a * x) * a]
    return ("sym", f"Differentiate \\(y={L(f)}\\).", d, wrong, f"Chain rule with \\(u={L(a * x ** 2 + b)}\\), \\(u'={L(2 * a * x)}\\): <span class='ans'>{m(d)}</span>.", lambda s: "y'=" + s)
@tpl(4)
def t_dexpo(r):
    a, b = nz(r, -4, 4), nz(r, 1, 5)
    f = sp.exp(a * x) * sp.sin(b * x); d = sp.diff(f, x)
    return ("sym", f"Differentiate \\(y={L(f)}\\).", sp.factor(d), [a * b * sp.exp(a * x) * sp.cos(b * x), sp.exp(a * x) * (a * sp.sin(b * x) - b * sp.cos(b * x)), sp.exp(a * x) * (sp.sin(b * x) + b * sp.cos(b * x))],
            f"Product rule: <span class='ans'>{m(sp.factor(d))}</span>.", lambda s: "y'=" + s)
@tpl(4)
def t_dln(r):
    a, b, k = nz(r, 1, 5), nz(r, 1, 9), r.randint(1, 4)
    f = sp.log(a * x ** 2 + b); v = sp.diff(f, x).subs(x, k)
    return ("num", f"Find \\(y'\\) at \\(x={k}\\) for \\(y={L(f)}\\).", fnum(v), [fnum(1 / (a * k ** 2 + b)), fnum(2 * a * k), fnum(sp.log(2 * a * k))], None,
            f"\\(y'=\\dfrac{{{2 * a}x}}{{{L(a * x ** 2 + b)}}}\\); at \\(x={k}\\): <span class='ans'>{m(v)}</span>.")
@tpl(4)
def t_datan(r):
    a = nz(r, 2, 6); f = sp.atan(a * x); d = sp.diff(f, x)
    return ("sym", f"Differentiate \\(y={L(f)}\\).", d, [1 / (1 + a ** 2 * x ** 2), a / sp.sqrt(1 - a ** 2 * x ** 2), a / (1 + a * x ** 2)], f"\\(\\dfrac{{u'}}{{1+u^2}}\\) with \\(u={a}x\\): <span class='ans'>{m(d)}</span>.", lambda s: "y'=" + s)
@tpl(4)
def t_dax(r):
    a, b = r.choice([2, 3, 5, 10]), nz(r, 2, 4); f = a ** (b * x); d = sp.diff(f, x)
    return ("sym", f"Differentiate \\(y={L(f)}\\).", d, [b * x * a ** (b * x - 1), a ** (b * x) * sp.log(a), b * a ** (b * x) / sp.log(a)], f"\\((a^u)'=a^u\\ln a\\,u'\\): <span class='ans'>{m(d)}</span>.", lambda s: "y'=" + s)
@tpl(4)
def t_dxx(r):
    k = r.choice([1, 2, 3]); f = x ** x; v = sp.diff(f, x).subs(x, k)
    return ("num", f"For \\(y=x^x\\), find \\(y'\\) at \\(x={k}\\).", fnum(v), [k * k ** (k - 1), fnum(k ** k * sp.log(k)) if k > 1 else 0.5, fnum(k ** k)], None,
            f"\\(y'=x^x(\\ln x+1)\\); at \\(x={k}\\): \\({k ** k}(\\ln{k}+1)=\\)<span class='ans'>{sig(fnum(v))}</span>.")

# ═════════════ M5 Implicit / higher order ═════════════
M[5] = dict(title="Implicit and higher-order derivatives", short="Implicit, higher-order", ref="Stewart Ch. 3",
  goals=["Differentiate implicitly and solve for \\(dy/dx\\).", "Find second and higher derivatives.", "Spot patterns for the n-th derivative."],
  lesson=r"""
<h3>1. Implicit differentiation</h3>
<p>When \(y\) is not isolated, differentiate both sides with respect to \(x\), treating \(y\) as a function of \(x\): every \(y\)-term gets a factor \(y'\) (chain rule). Then solve for \(y'\).</p>
<p>Circle \(x^2+y^2=r^2\): \(2x+2yy'=0\Rightarrow y'=-x/y\).</p>
<h3>2. Higher derivatives</h3>
<p>\(y''=\dfrac{d}{dx}y'\), etc. For implicit curves, differentiate \(y'\) again and substitute \(y'\). Patterns: \(\dfrac{d^n}{dx^n}e^{ax}=a^ne^{ax}\); \(\dfrac{d^n}{dx^n}\sin x\) cycles every 4; \(\dfrac{d^n}{dx^n}x^n=n!\).</p>
""" + box("trap", "Traps", r"""<ul><li>\(\frac{d}{dx}(xy)=y+xy'\) (product rule), not \(y'\).</li><li>\(\frac{d}{dx}y^3=3y^2y'\), not \(3y^2\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(x^3+y^3=6xy\) at \((3,3)\): \(3x^2+3y^2y'=6y+6xy'\Rightarrow y'=\dfrac{2y-x^2}{y^2-2x}\). At \((3,3)\): \(\dfrac{6-9}{9-6}=\)<span class="ans">−1</span>.</p>"""),
  formulas=fgrid([("Implicit", r"\frac{d}{dx}f(y)=f'(y)\,y'"), ("Circle", r"y'=-\frac xy"), ("Exponential", r"\frac{d^n}{dx^n}e^{ax}=a^ne^{ax}"),
                  ("Polynomial", r"\frac{d^n}{dx^n}x^n=n!"), ("Sine cycle", r"\sin\to\cos\to-\sin\to-\cos")]))
C[5] = [
 (r"In implicit differentiation, \(\frac{d}{dx}(y^2)\) is", [r"\(2yy'\)", r"\(2y\)", r"\(2x\)", r"\(y'^2\)"], r"Chain rule."),
 (r"\(\frac{d}{dx}(xy)\) is", [r"\(y+xy'\)", r"\(y'\)", r"\(xy'\)", r"\(1\cdot y'\)"], r"Product rule."),
 (r"For \(x^2+y^2=25\), \(dy/dx\) is", [r"\(-x/y\)", r"\(x/y\)", r"\(-y/x\)", r"\(2x+2y\)"], r"\(2x+2yy'=0\)."),
 (r"The fourth derivative of \(\sin x\) is", [r"\(\sin x\)", r"\(-\sin x\)", r"\(\cos x\)", r"\(-\cos x\)"], r"Cycle of 4."),
 (r"The n-th derivative of \(e^{ax}\) is", [r"\(a^ne^{ax}\)", r"\(e^{ax}\)", r"\(na\,e^{ax}\)", r"\(a e^{nx}\)"], r"Each derivative brings out a."),
 (r"The 5th derivative of \(x^5\) is", ["120", "5", "0", r"\(5x^4\)"], r"\(5!\)."),
 (r"The 6th derivative of \(x^5\) is", ["0", "120", "720", "6"], r"Past the degree."),
 (r"The second derivative gives information about", ["concavity", "the y-intercept", "the domain", "periodicity"], r"Sign of \(y''\)."),
 (r"If \(y''>0\) on an interval, the graph is", ["concave up", "concave down", "decreasing", "linear"], r"Holds water."),
 (r"The physical meaning of the second derivative of position is", ["acceleration", "velocity", "jerk", "displacement"], r"\(a=s''\)."),
 (r"Implicit differentiation is used when", ["y is not easily isolated", "the function is linear", "only x appears", "the curve is a line"], r"E.g. \(x^3+y^3=6xy\)."),
 (r"The third derivative of \(\cos x\) is", [r"\(\sin x\)", r"\(-\sin x\)", r"\(\cos x\)", r"\(-\cos x\)"], r"\(\cos\to-\sin\to-\cos\to\sin\)."),
]
@tpl(5)
def t_impl_circle(r):
    a, b = r.choice([(3, 4), (5, 12), (6, 8), (8, 15), (1, 2), (2, 3)]); s = r.choice([1, -1])
    X, Y = a, s * b; v = sp.Rational(-X, Y)
    return ("sym", f"For \\(x^2+y^2={X ** 2 + Y ** 2}\\), find \\(dy/dx\\) at \\(({X},{Y})\\).", v, [-v, sp.Rational(-Y, X), sp.Rational(Y, X)], f"\\(y'=-x/y=\\)<span class='ans'>{m(v)}</span>.")
@tpl(5)
def t_impl_gen(r):
    a, b = nz(r, 1, 4), nz(r, 1, 4)
    F = x ** 2 + a * x * y + b * y ** 2
    X, Y = r.randint(1, 3), r.randint(1, 3); c = F.subs({x: X, y: Y})
    yp = -sp.diff(F, x) / sp.diff(F, y); v = yp.subs({x: X, y: Y})
    return ("sym", f"Find \\(dy/dx\\) at \\(({X},{Y})\\) on the curve \\({L(F)}={c}\\).", sp.nsimplify(v), [sp.nsimplify(-v), sp.nsimplify(sp.diff(F, x).subs({x: X, y: Y}) / sp.diff(F, y).subs({x: X, y: Y}) * 0 + (-(2 * X) / (2 * b * Y))), sp.nsimplify(-(2 * X + a * Y) / (2 * b * Y))],
            f"\\(y'=-\\dfrac{{F_x}}{{F_y}}=-\\dfrac{{{L(sp.diff(F, x))}}}{{{L(sp.diff(F, y))}}}\\); at \\(({X},{Y})\\): <span class='ans'>{m(sp.nsimplify(v))}</span>.")
@tpl(5)
def t_second(r):
    f = sp.expand(pick_poly(r, 4)); k = r.randint(-2, 2); v = sp.diff(f, x, 2).subs(x, k)
    return ("num", f"If \\(f(x)={L(f)}\\), find \\(f''({k})\\).", int(v), [int(sp.diff(f, x).subs(x, k)), int(sp.diff(f, x, 3).subs(x, k)), int(f.subs(x, k))], None,
            f"\\(f''(x)={L(sp.diff(f, x, 2))}\\); \\(f''({k})=\\)<span class='ans'>{v}</span>.")
@tpl(5)
def t_nth(r):
    a, n = nz(r, 2, 4), r.randint(3, 6); f = sp.exp(a * x); d = sp.diff(f, x, n)
    return ("sym", f"Find the {n}th derivative of \\(y={L(f)}\\).", d, [a * sp.exp(a * x), n * a * sp.exp(a * x), a ** (n - 1) * sp.exp(a * x)], f"\\(a^ne^{{ax}}=\\)<span class='ans'>{m(d)}</span>.", lambda s: f"y^{{({n})}}=" + s)
@tpl(5)
def t_sec_trig(r):
    a = nz(r, 2, 5); f = sp.sin(a * x); d = sp.diff(f, x, 2)
    return ("sym", f"Find \\(y''\\) for \\(y={L(f)}\\).", d, [-sp.sin(a * x), a * sp.cos(a * x), a ** 2 * sp.sin(a * x)], f"\\(y'={L(sp.diff(f, x))}\\), \\(y''=\\)<span class='ans'>{m(d)}</span>.", lambda s: "y''=" + s)

# ═════════════ M6 Applications ═════════════
M[6] = dict(title="Applications: tangent/normal lines, maxima and minima", short="Tangents, maxima/minima", ref="Stewart Ch. 3–4",
  goals=["Write tangent and normal lines.", "Find critical points; classify with the first or second derivative test.", "Solve optimization word problems."],
  lesson=r"""
<h3>1. Tangent and normal lines</h3>
<p>At \((x_0,y_0)\): tangent slope \(m=f'(x_0)\); tangent \(y-y_0=m(x-x_0)\); normal slope \(-1/m\).</p>
<h3>2. Extrema</h3>
<p>Critical points: \(f'(x)=0\) or undefined. <b>Second derivative test</b>: \(f''<0\) → local max; \(f''>0\) → local min; \(f''=0\) → inconclusive. Inflection points: \(f''\) changes sign. On a closed interval, compare critical values and endpoints (absolute extrema).</p>
<h3>3. Optimization recipe</h3>
<ol><li>Draw and label. Write the quantity to optimize.</li><li>Use the constraint to reduce to one variable.</li><li>Set the derivative to 0, solve, and check it is a max/min.</li></ol>
""" + box("tip", "Classic results", r"""<ul><li>Fixed perimeter \(P\): largest rectangle is a square, side \(P/4\).</li><li>Fence on 3 sides (river on the fourth) with length \(L\): side parallel to river \(L/2\), the others \(L/4\).</li><li>Open box from a square sheet of side \(a\) by cutting corners \(x\): \(x=a/6\).</li><li>Max area of rectangle inscribed in a circle of radius r: square, area \(2r^2\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(f(x)=x^3-6x^2+9x+1\). \(f'=3x^2-12x+9=3(x-1)(x-3)\). \(f''=6x-12\): \(f''(1)=-6\) → local max at \(x=1\) (\(f=5\)); \(f''(3)=6\) → local min at \(x=3\) (\(f=1\)). Inflection at \(x=2\).</p>"""),
  formulas=fgrid([("Tangent", r"y-y_0=f'(x_0)(x-x_0)"), ("Normal slope", r"m_n=-\frac1{f'(x_0)}"), ("Critical point", r"f'(x)=0"),
                  ("2nd derivative test", r"f''<0\ \max,\ f''>0\ \min"), ("Inflection", r"f''\ \text{changes sign}")]))
C[6] = [
 (r"At a local maximum of a smooth function, \(f'(x)\) is", ["0", "positive", "negative", "undefined always"], r"Horizontal tangent."),
 (r"If \(f'(c)=0\) and \(f''(c)>0\), then c is a", ["local minimum", "local maximum", "inflection point", "saddle"], r"Concave up."),
 (r"An inflection point is where", ["concavity changes", r"\(f'=0\)", "the function is maximum", "the function is undefined"], r"\(f''\) changes sign."),
 (r"The slope of the normal line is", ["the negative reciprocal of the tangent slope", "equal to the tangent slope", "zero", "the reciprocal"], r"Perpendicular lines."),
 (r"For a fixed perimeter, the rectangle of maximum area is a", ["square", "rectangle twice as long as wide", "golden rectangle", "line"], r"Symmetry."),
 (r"If \(f''(c)=0\) at a critical point, the second derivative test is", ["inconclusive", "a maximum", "a minimum", "an inflection always"], r"Use the first derivative test."),
 (r"Absolute extrema on a closed interval occur at", ["critical points or endpoints", "only critical points", "only endpoints", "inflection points"], r"Extreme Value Theorem."),
 (r"A function is increasing where", [r"\(f'>0\)", r"\(f'<0\)", r"\(f''>0\)", r"\(f=0\)"], r"Positive slope."),
 (r"The tangent line to \(y=x^2\) at \(x=0\) is", [r"\(y=0\)", r"\(x=0\)", r"\(y=x\)", r"\(y=2x\)"], r"Slope 0 through origin."),
 (r"An open box is made from a square sheet of side a by cutting squares of side x. Maximum volume occurs at x =", [r"\(a/6\)", r"\(a/4\)", r"\(a/3\)", r"\(a/8\)"], r"\(V=x(a-2x)^2\)."),
 (r"The first derivative test classifies a critical point by", ["the sign change of f′", "the value of f″", "the value of f", "the y-intercept"], r"+ to − is a max."),
 (r"A critical point where \(f'\) does not change sign is", ["neither a max nor a min", "a max", "a min", "an endpoint"], r"E.g. \(x^3\) at 0."),
]
@tpl(6)
def t_tan(r):
    f = sp.expand(pick_poly(r, 2)); k = r.randint(-2, 3); s = sp.diff(f, x).subs(x, k); y0 = f.subs(x, k)
    line = sp.expand(s * (x - k) + y0)
    return ("sym", f"The tangent line to \\(y={L(f)}\\) at \\(x={k}\\) is", line, [sp.expand(s * x + y0), sp.expand(-1 / s * (x - k) + y0) if s != 0 else line + 1, sp.expand(s * (x + k) + y0)],
            f"\\(y({k})={y0}\\), \\(y'({k})={s}\\): \\({L(y - y0)}={s}\\left({L(x - k)}\\right)\\Rightarrow\\) <span class='ans'>\\(y={L(line)}\\)</span>.", lambda s_: "y=" + s_)
@tpl(6)
def t_normal(r):
    f = sp.expand(pick_poly(r, 2)); k = r.randint(-2, 3); s = sp.diff(f, x).subs(x, k)
    if s == 0: s_n = None; return t_tan(r)
    v = sp.Rational(-1, 1) / s
    return ("sym", f"The slope of the normal line to \\(y={L(f)}\\) at \\(x={k}\\) is", v, [s, -s, 1 / s], f"Tangent slope \\({s}\\); normal slope \\(-1/{s}=\\)<span class='ans'>{m(v)}</span>.")
@tpl(6)
def t_crit(r):
    p, q = sorted(r.sample(range(-3, 5), 2)); a = r.choice([1, 2, 3])
    f = a * sp.integrate((x - p) * (x - q), x) + r.randint(-5, 5)
    return ("num", f"\\(f(x)={L(sp.expand(f))}\\) has a local maximum at x =", p, [q, (p + q) / 2, -p if -p not in (p, q) else p - 1], None,
            f"\\(f'={a}(x-{p})(x-{q})\\); \\(f''={L(sp.diff(f, x, 2))}\\) is negative at \\(x={p}\\): local max at <span class='ans'>\\(x={p}\\)</span>.")
@tpl(6)
def t_fence(r):
    Lf = r.choice([100, 120, 200, 240, 400, 600])
    return ("num", f"A farmer has {Lf} m of fence to enclose a rectangle along a straight river (no fence on the river side). The maximum area (m²) is", Lf * Lf / 8, [Lf * Lf / 16, Lf * Lf / 4, Lf * Lf / 9], None,
            f"\\(A=x(L-2x)\\), \\(A'=L-4x=0\\Rightarrow x=L/4\\); \\(A=\\dfrac{{L^2}}{{8}}=\\)<span class='ans'>{sig(Lf * Lf / 8)}</span> m².")
@tpl(6)
def t_box(r):
    a = r.choice([6, 12, 18, 24, 30, 36]); xb = a / 6; v = xb * (a - 2 * xb) ** 2
    return ("num", f"An open box is made from a {a} cm square sheet by cutting equal squares from the corners. The maximum volume (cm³) is", v, [(a / 4) * (a / 2) ** 2, (a / 3) * (a / 3) ** 2, a ** 3 / 20], None,
            f"\\(V=x(a-2x)^2\\), \\(V'=0\\Rightarrow x=a/6={sig(xb)}\\); \\(V=\\)<span class='ans'>{sig(v)}</span> cm³.")
@tpl(6)
def t_minval(r):
    a, b = nz(r, 1, 4), r.randint(-10, 10); c = r.randint(-9, 9)
    f = a * x ** 2 + b * x + c; xv = sp.Rational(-b, 2 * a); v = f.subs(x, xv)
    return ("sym", f"The minimum value of \\(f(x)={L(f)}\\) is", v, [xv, sp.Integer(c), v + sp.Rational(b * b, 4 * a)], f"Vertex at \\(x=-b/2a={L(xv)}\\); \\(f={L(v)}\\). <span class='ans'>{m(v)}</span>")

# ═════════════ M7 Related rates / motion ═════════════
M[7] = dict(title="Related rates and rectilinear motion", short="Related rates, motion", ref="Stewart Ch. 3",
  goals=["Set up and solve related-rates problems.", "Find velocity, acceleration and when a particle is at rest or reverses."],
  lesson=r"""
<h3>1. Related rates recipe</h3>
<ol><li>Draw; name variables that change with time.</li><li>Write an equation linking them (Pythagoras, volume, similar triangles).</li>
<li>Differentiate with respect to \(t\).</li><li><b>Only then</b> substitute the instant's values and solve.</li></ol>
""" + box("tip", "Standard setups", r"""<ul><li>Ladder: \(x^2+y^2=L^2\Rightarrow x\dot x+y\dot y=0\).</li><li>Sphere: \(V=\frac43\pi r^3\Rightarrow\dot V=4\pi r^2\dot r\).</li>
<li>Cone filling (height h, radius r = kh): \(V=\frac13\pi k^2h^3\Rightarrow \dot V=\pi k^2h^2\dot h\).</li><li>Circle area: \(\dot A=2\pi r\dot r\).</li></ul>""") + r"""
<h3>2. Rectilinear motion</h3>
<p>Position \(s(t)\), velocity \(v=s'\), acceleration \(a=v'=s''\). At rest: \(v=0\). Changes direction where \(v\) changes sign. Speeding up when \(v\) and \(a\) have the same sign.</p>
""" + box("trap", "Trap", r"""<p>Do not plug in the instant's values before differentiating: constants become zero only for things that truly stay constant.</p>""") + box("example", "Worked example", r"""
<p>A 10 m ladder slides; the foot moves away at 2 m/s. When the foot is 6 m out, the top is 8 m high: \(6(2)+8\dot y=0\Rightarrow\dot y=\)<span class="ans">−1.5 m/s</span> (falling).</p>"""),
  formulas=fgrid([("Ladder", r"x\dot x+y\dot y=0"), ("Sphere", r"\dot V=4\pi r^2\dot r"), ("Circle", r"\dot A=2\pi r\dot r"),
                  ("Cone", r"V=\tfrac13\pi r^2h"), ("Motion", r"v=\frac{ds}{dt},\ a=\frac{dv}{dt}")]))
C[7] = [
 (r"In related rates, values at the instant should be substituted", ["after differentiating", "before differentiating", "never", "only for constants"], r"Otherwise variables become constants."),
 (r"Velocity is the derivative of", ["position", "acceleration", "speed squared", "time"], r"\(v=ds/dt\)."),
 (r"A particle is at rest when", [r"\(v=0\)", r"\(a=0\)", r"\(s=0\)", r"\(t=0\)"], r"Velocity zero."),
 (r"A particle speeds up when", ["v and a have the same sign", "a is positive", "v is positive", "a = 0"], r"Same direction."),
 (r"For a sphere, \(dV/dt\) equals", [r"\(4\pi r^2\,dr/dt\)", r"\(\frac43\pi r^2\,dr/dt\)", r"\(2\pi r\,dr/dt\)", r"\(4\pi r\,dr/dt\)"], r"Surface area times dr/dt."),
 (r"For a circle, \(dA/dt\) equals", [r"\(2\pi r\,dr/dt\)", r"\(\pi r^2\,dr/dt\)", r"\(\pi r\,dr/dt\)", r"\(2\pi\,dr/dt\)"], r"Circumference times dr/dt."),
 (r"A ladder slides down a wall. As the foot moves out at a constant rate, the top falls", ["faster and faster", "at a constant rate", "slower and slower", "not at all"], r"\(\dot y=-x\dot x/y\) grows as y shrinks."),
 (r"Acceleration is the second derivative of", ["position", "velocity", "force", "jerk"], r"\(a=s''\)."),
 (r"A particle changes direction where", ["v changes sign", "a = 0", "s = 0", "v is maximum"], r"Reversal."),
 (r"Speed is", ["the absolute value of velocity", "velocity squared", "acceleration", "displacement"], r"\(|v|\)."),
 (r"In related rates, the equation relating the variables is differentiated with respect to", ["time t", "x", "y", "the constant"], r"Implicitly in t."),
 (r"Water flows into a cone at constant rate. The water level rises", ["slower as it fills (vertex down)", "at constant rate", "faster as it fills", "not at all"], r"Cross-section grows."),
]
@tpl(7)
def t_ladder(r):
    Lh, xf, rate = r.choice([(5, 3), (10, 6), (13, 5), (25, 7), (17, 8), (10, 8)]) + (r.choice([1, 2, 3, 0.5]),)
    yv = math.sqrt(Lh * Lh - xf * xf); v = -xf * rate / yv
    return ("num", f"A {Lh} m ladder leans on a wall. Its foot slides away at {rate} m/s. How fast is the top moving (m/s) when the foot is {xf} m from the wall?", v, [-rate, xf * rate / yv, -yv * rate / xf], None,
            f"\\(x\\dot x+y\\dot y=0\\), \\(y=\\sqrt{{{Lh}^2-{xf}^2}}={sig(yv)}\\): \\(\\dot y=-\\dfrac{{{xf}({rate})}}{{{sig(yv)}}}=\\)<span class='ans'>{sig(v)}</span> m/s (falling).")
@tpl(7)
def t_balloon(r):
    rr, dv = r.choice([2, 3, 5, 10]), r.choice([10, 50, 100, 200])
    v = dv / (4 * math.pi * rr * rr)
    return ("num", f"Air is pumped into a spherical balloon at {dv} cm³/s. How fast is the radius increasing (cm/s) when r = {rr} cm?", v, [dv / (math.pi * rr * rr * 4 / 3), dv / (2 * math.pi * rr), dv / (4 * math.pi * rr)], None,
            f"\\(\\dot V=4\\pi r^2\\dot r\\Rightarrow\\dot r=\\dfrac{{{dv}}}{{4\\pi({rr})^2}}=\\)<span class='ans'>{sig(v)}</span> cm/s.")
@tpl(7)
def t_cone(r):
    R_, H, h, q = r.choice([(2, 4), (3, 6), (4, 8), (5, 10), (3, 9)]) + (r.choice([2, 3, 4]), r.choice([1, 2, 5]))
    k = R_ / H; v = q / (math.pi * k * k * h * h)
    return ("num", f"Water flows at {q} m³/min into a conical tank (vertex down) of radius {R_} m and height {H} m. How fast does the level rise (m/min) when the water is {h} m deep?", v,
            [q / (math.pi * h * h), q / (math.pi * k * h * h) , 3 * v], None,
            f"\\(r=\\tfrac{{{R_}}}{{{H}}}h\\), \\(V=\\tfrac13\\pi k^2h^3\\), \\(\\dot V=\\pi k^2h^2\\dot h\\Rightarrow\\dot h=\\)<span class='ans'>{sig(v)}</span> m/min.")
@tpl(7)
def t_motion_v(r):
    a, b, c = nz(r, 1, 3), r.randint(-9, 0), r.randint(0, 12); s = a * t ** 3 + b * t ** 2 + c * t; k = r.randint(1, 4)
    v = sp.diff(s, t).subs(t, k)
    return ("num", f"A particle moves with \\(s={L(s)}\\) (m, t in s). Its velocity at t = {k} s (m/s) is", int(v), [int(s.subs(t, k)), int(sp.diff(s, t, 2).subs(t, k)), int(s.subs(t, k) / k)], None,
            f"\\(v=s'={L(sp.diff(s, t))}\\); \\(v({k})=\\)<span class='ans'>{v}</span> m/s.")
@tpl(7)
def t_motion_a(r):
    a, b, c = nz(r, 1, 3), r.randint(-9, 0), r.randint(0, 12); s = a * t ** 3 + b * t ** 2 + c * t; k = r.randint(1, 4)
    v = sp.diff(s, t, 2).subs(t, k)
    return ("num", f"A particle moves with \\(s={L(s)}\\). Its acceleration at t = {k} s (m/s²) is", int(v), [int(sp.diff(s, t).subs(t, k)), int(6 * a), int(s.subs(t, k))], None,
            f"\\(a=s''={L(sp.diff(s, t, 2))}\\); \\(a({k})=\\)<span class='ans'>{v}</span>.")
@tpl(7)
def t_rest(r):
    p, q = sorted(r.sample(range(1, 7), 2)); s = sp.expand(sp.integrate((t - p) * (t - q), t) * 3)
    return ("mcq", f"A particle moves with \\(s={L(s)}\\). It is at rest at", [f"\\(t={p}\\) and \\(t={q}\\)", f"\\(t={p + q}\\) only", f"\\(t=0\\) and \\(t={p * q}\\)", f"\\(t={sp.Rational(p + q, 2)}\\) only"],
            f"\\(v=3(t-{p})(t-{q})=0\\Rightarrow\\) <span class='ans'>\\(t={p},\\ {q}\\)</span>.")

# ═════════════ M8 Parametric & curvature ═════════════
M[8] = dict(title="Parametric equations and curvature", short="Parametric, curvature", ref="Stewart Ch. 10, 13",
  goals=["Find \\(dy/dx\\) and \\(d^2y/dx^2\\) of parametric curves.", "Eliminate the parameter.", "Compute curvature and radius of curvature."],
  lesson=r"""
<h3>1. Parametric derivatives</h3>
\[\frac{dy}{dx}=\frac{dy/dt}{dx/dt},\qquad \frac{d^2y}{dx^2}=\frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{dx/dt}\]
<p>Horizontal tangent: \(dy/dt=0\) (with \(dx/dt\ne0\)). Vertical tangent: \(dx/dt=0\).</p>
<p>Eliminate the parameter to identify the curve: \(x=a\cos t,y=a\sin t\) is a circle; \(x=a\cos t,y=b\sin t\) an ellipse.</p>
<h3>2. Curvature</h3>
\[\kappa=\frac{|y''|}{\left[1+(y')^2\right]^{3/2}},\qquad \rho=\frac1\kappa\]
<p>Parametric: \(\kappa=\dfrac{|x'y''-y'x''|}{(x'^2+y'^2)^{3/2}}\). A circle of radius \(r\) has \(\kappa=1/r\) everywhere; a line has 0. For \(y=ax^2\) at the vertex, \(\rho=\frac{1}{2a}\).</p>
""" + box("trap", "Trap", r"""<p>\(d^2y/dx^2\ne\dfrac{d^2y/dt^2}{d^2x/dt^2}\). Differentiate \(dy/dx\) with respect to \(t\), then divide by \(dx/dt\).</p>""") + box("example", "Worked example", r"""
<p>\(x=t^2\), \(y=t^3\): \(\frac{dy}{dx}=\frac{3t^2}{2t}=\frac32t\); \(\frac{d^2y}{dx^2}=\frac{3/2}{2t}=\frac{3}{4t}\). At \(t=1\): slope 1.5, second derivative 0.75.</p>
<p>Curvature of \(y=x^2\) at \(x=1\): \(\kappa=\dfrac{2}{(1+4)^{3/2}}=\)<span class="ans">0.1789</span>.</p>"""),
  formulas=fgrid([("Slope", r"\frac{dy}{dx}=\frac{\dot y}{\dot x}"), ("Second derivative", r"\frac{d^2y}{dx^2}=\frac{d(dy/dx)/dt}{\dot x}"),
                  ("Curvature", r"\kappa=\frac{|y''|}{(1+y'^2)^{3/2}}"), ("Parametric κ", r"\kappa=\frac{|\dot x\ddot y-\dot y\ddot x|}{(\dot x^2+\dot y^2)^{3/2}}"), ("Radius", r"\rho=\frac1\kappa")]))
C[8] = [
 (r"For a parametric curve, \(dy/dx\) equals", [r"\(\dfrac{dy/dt}{dx/dt}\)", r"\(\dfrac{dx/dt}{dy/dt}\)", r"\(\dfrac{dy}{dt}\cdot\dfrac{dx}{dt}\)", r"\(\dfrac{d^2y}{dt^2}\)"], r"Chain rule."),
 (r"The curvature of a circle of radius r is", [r"\(1/r\)", r"\(r\)", r"\(r^2\)", "0"], r"Constant."),
 (r"The curvature of a straight line is", ["0", "1", r"\(\infty\)", "undefined"], r"Does not bend."),
 (r"\(x=3\cos t\), \(y=3\sin t\) describes a", ["circle of radius 3", "ellipse", "line", "parabola"], r"\(x^2+y^2=9\)."),
 (r"\(x=a\cos t\), \(y=b\sin t\) with \(a\ne b\) is a", ["ellipse", "circle", "hyperbola", "parabola"], r"\(x^2/a^2+y^2/b^2=1\)."),
 (r"A parametric curve has a vertical tangent where", [r"\(dx/dt=0\)", r"\(dy/dt=0\)", r"\(t=0\)", r"\(dy/dx=0\)"], r"Slope undefined."),
 (r"A parametric curve has a horizontal tangent where", [r"\(dy/dt=0\) and \(dx/dt\ne0\)", r"\(dx/dt=0\)", "t = 1", "both are zero"], r"Slope zero."),
 (r"The radius of curvature is", ["the reciprocal of curvature", "equal to curvature", "the square of curvature", "the slope"], r"\(\rho=1/\kappa\)."),
 (r"The radius of curvature of \(y=ax^2\) at its vertex is", [r"\(1/(2a)\)", r"\(2a\)", r"\(a\)", r"\(1/a\)"], r"\(\kappa=2a\) at x = 0."),
 (r"\(x=t\), \(y=t^2\) describes", ["a parabola", "a line", "a circle", "a cubic"], r"\(y=x^2\)."),
 (r"\(x=\sec t\), \(y=\tan t\) describes a", ["hyperbola", "circle", "ellipse", "parabola"], r"\(\sec^2-\tan^2=1\)."),
 (r"The cycloid is traced by", ["a point on a rolling circle", "the center of a rolling circle", "a pendulum", "a spring"], r"\(x=a(t-\sin t),y=a(1-\cos t)\)."),
]
@tpl(8)
def t_pslope(r):
    a, b, p, q = nz(r, 1, 4), nz(r, 1, 4), r.choice([2, 3]), r.choice([1, 2, 3])
    X, Y = a * t ** p, b * t ** (p + 1) + q * t; k = r.randint(1, 3)
    v = (sp.diff(Y, t) / sp.diff(X, t)).subs(t, k)
    return ("sym", f"For \\(x={L(X)}\\), \\(y={L(Y)}\\), find \\(dy/dx\\) at \\(t={k}\\).", v, [1 / v if v != 0 else sp.Integer(2), sp.diff(Y, t).subs(t, k), (Y / X).subs(t, k)],
            f"\\(\\dfrac{{dy}}{{dx}}=\\dfrac{{{L(sp.diff(Y, t))}}}{{{L(sp.diff(X, t))}}}\\); at \\(t={k}\\): <span class='ans'>{m(v)}</span>.")
@tpl(8)
def t_psecond(r):
    X, Y = t ** 2, r.choice([t ** 3, t ** 3 - 3 * t, 2 * t ** 3]); k = r.randint(1, 3)
    dydx = sp.diff(Y, t) / sp.diff(X, t); d2 = sp.simplify(sp.diff(dydx, t) / sp.diff(X, t)); v = d2.subs(t, k)
    return ("sym", f"For \\(x={L(X)}\\), \\(y={L(Y)}\\), find \\(d^2y/dx^2\\) at \\(t={k}\\).", v, [(sp.diff(Y, t, 2) / sp.diff(X, t, 2)).subs(t, k), sp.diff(dydx, t).subs(t, k), dydx.subs(t, k)],
            f"\\(\\dfrac{{dy}}{{dx}}={L(sp.simplify(dydx))}\\); \\(\\dfrac{{d^2y}}{{dx^2}}=\\dfrac{{d(dy/dx)/dt}}{{dx/dt}}={L(d2)}\\); at \\(t={k}\\): <span class='ans'>{m(v)}</span>.")
@tpl(8)
def t_curv(r):
    a, k = nz(r, 1, 3), r.randint(0, 2); f = a * x ** 2
    kap = sp.diff(f, x, 2) / (1 + sp.diff(f, x) ** 2) ** sp.Rational(3, 2); v = kap.subs(x, k)
    return ("num", f"The curvature of \\(y={L(f)}\\) at \\(x={k}\\) is", fnum(v), [2 * a, fnum(1 / v), fnum(sp.diff(f, x, 2).subs(x, k) / (1 + sp.diff(f, x).subs(x, k) ** 2))], None,
            f"\\(\\kappa=\\dfrac{{|y''|}}{{(1+y'^2)^{{3/2}}}}=\\dfrac{{{2 * a}}}{{(1+{L(sp.diff(f, x).subs(x, k) ** 2)})^{{3/2}}}}=\\)<span class='ans'>{sig(fnum(v))}</span>.")
@tpl(8)
def t_rho(r):
    a, b, c, k = nz(r, 1, 3), r.randint(-4, 4), r.randint(-3, 3), r.randint(-1, 2); f = a * x ** 2 + b * x + c
    kap = abs(sp.diff(f, x, 2)) / (1 + sp.diff(f, x) ** 2) ** sp.Rational(3, 2); rho = (1 / kap).subs(x, k)
    return ("num", f"The radius of curvature of \\(y={L(f)}\\) at \\(x={k}\\) is", fnum(rho), [fnum(kap.subs(x, k)), fnum(1 / (2 * a)) if fnum(rho) != fnum(1 / (2 * a)) else fnum(rho) * 2, fnum(rho) ** 2], None,
            f"\\(y'({k})={sp.diff(f, x).subs(x, k)}\\), \\(y''={2 * a}\\); \\(\\rho=\\dfrac{{(1+y'^2)^{{3/2}}}}{{|y''|}}=\\)<span class='ans'>{sig(fnum(rho))}</span>.")
@tpl(8)
def t_elim(r):
    a, b = r.choice([2, 3, 4, 5]), r.choice([3, 4, 6, 7])
    return ("mcq", f"Eliminating t from \\(x={a}\\cos t\\), \\(y={b}\\sin t\\) gives", [f"\\(\\dfrac{{x^2}}{{{a * a}}}+\\dfrac{{y^2}}{{{b * b}}}=1\\)", f"\\(x^2+y^2={a * b}\\)", f"\\(\\dfrac{{x^2}}{{{a * a}}}-\\dfrac{{y^2}}{{{b * b}}}=1\\)", f"\\(\\dfrac{{x}}{{{a}}}+\\dfrac{{y}}{{{b}}}=1\\)"],
            f"\\(\\cos^2t+\\sin^2t=1\\Rightarrow\\) <span class='ans'>ellipse \\(\\tfrac{{x^2}}{{{a * a}}}+\\tfrac{{y^2}}{{{b * b}}}=1\\)</span>.")

# ═════════════ M9 Partial derivatives ═════════════
M[9] = dict(title="Partial derivatives and total differential", short="Partial derivatives", ref="Stewart Ch. 14",
  goals=["Compute first and second partial derivatives.", "Use the total differential for approximations and error estimates.", "Apply the multivariable chain rule."],
  lesson=r"""
<h3>1. Partial derivatives</h3>
<p>\(f_x=\partial f/\partial x\): differentiate with respect to \(x\), holding \(y\) constant. Second partials: \(f_{xx}, f_{yy}\), and mixed \(f_{xy}=f_{yx}\) (Clairaut, for smooth functions).</p>
<h3>2. Total differential</h3>
\[dz=f_x\,dx+f_y\,dy\]
<p>Use it to approximate the change \(\Delta z\) from small changes \(dx,dy\), or to estimate propagated error. Relative error of a product \(z=x^ay^b\): \(\dfrac{dz}{z}=a\dfrac{dx}{x}+b\dfrac{dy}{y}\).</p>
<h3>3. Chain rule</h3>
<p>If \(z=f(x,y)\) with \(x(t),y(t)\): \(\dfrac{dz}{dt}=f_x\dfrac{dx}{dt}+f_y\dfrac{dy}{dt}\). Implicit: \(\dfrac{dy}{dx}=-\dfrac{F_x}{F_y}\).</p>
""" + box("tip", "Error rule of thumb", r"""<p>Volume of a cylinder \(V=\pi r^2h\): a 1% error in r and 1% in h gives about 2% + 1% = 3% error in V.</p>""") + box("example", "Worked example", r"""
<p>\(f=x^2y+3xy^3\): \(f_x=2xy+3y^3\), \(f_y=x^2+9xy^2\), \(f_{xy}=2x+9y^2\). At \((1,2)\): \(f_x=28\), \(f_y=37\).</p>
<p>Approximate change from \((1,2)\) to \((1.01,1.98)\): \(dz=28(0.01)+37(-0.02)=\)<span class="ans">−0.46</span>.</p>"""),
  formulas=fgrid([("Partial", r"f_x=\frac{\partial f}{\partial x}\Big|_{y\ \text{const}}"), ("Mixed", r"f_{xy}=f_{yx}"), ("Total differential", r"dz=f_xdx+f_ydy"),
                  ("Chain rule", r"\frac{dz}{dt}=f_x\dot x+f_y\dot y"), ("Implicit", r"\frac{dy}{dx}=-\frac{F_x}{F_y}"), ("Relative error", r"\frac{dz}{z}=a\frac{dx}{x}+b\frac{dy}{y}")]))
C[9] = [
 (r"When finding \(\partial f/\partial x\), the variable y is treated as", ["a constant", "zero", "a function of x", "the same as x"], r"Hold y fixed."),
 (r"For smooth functions, \(f_{xy}\) and \(f_{yx}\) are", ["equal", "negatives", "unrelated", "reciprocals"], r"Clairaut's theorem."),
 (r"The total differential of \(z=f(x,y)\) is", [r"\(f_xdx+f_ydy\)", r"\(f_x+f_y\)", r"\(f_xf_y\,dxdy\)", r"\(f_{xx}dx^2\)"], r"Linear approximation."),
 (r"For \(z=xy\), the relative error in z is about", ["the sum of the relative errors of x and y", "the product of the errors", "the larger error", "half the sum"], r"\(dz/z=dx/x+dy/y\)."),
 (r"For \(V=\pi r^2h\), a 2% error in r causes about what % error in V (h exact)?", ["4%", "2%", "1%", "8%"], r"Exponent 2."),
 (r"\(\frac{\partial}{\partial x}(x^2y^3)\) equals", [r"\(2xy^3\)", r"\(3x^2y^2\)", r"\(6xy^2\)", r"\(2xy^3+3x^2y^2\)"], r"y constant."),
 (r"\(\frac{\partial}{\partial y}(x^2y^3)\) equals", [r"\(3x^2y^2\)", r"\(2xy^3\)", r"\(x^2y^2\)", r"\(6xy^2\)"], r"x constant."),
 (r"For \(F(x,y)=0\), \(dy/dx\) equals", [r"\(-F_x/F_y\)", r"\(F_x/F_y\)", r"\(-F_y/F_x\)", r"\(F_xF_y\)"], r"Implicit function theorem."),
 (r"The gradient of \(f(x,y)\) is", [r"\(\langle f_x,f_y\rangle\)", r"\(f_x+f_y\)", r"\(f_{xy}\)", r"\(\langle f_y,f_x\rangle\)"], r"Vector of partials."),
 (r"\(f_{xx}\) means", ["differentiate twice with respect to x", "multiply f_x by x", "differentiate once in x and once in y", r"\((f_x)^2\)"], r"Second partial."),
 (r"For \(z=x^2y\), the relative error \(dz/z\) is", [r"\(2\,dx/x+dy/y\)", r"\(dx/x+dy/y\)", r"\(2\,dx/x+2\,dy/y\)", r"\(dx/x+2\,dy/y\)"], r"Exponents as weights."),
 (r"The multivariable chain rule for \(z=f(x(t),y(t))\) gives \(dz/dt=\)", [r"\(f_x\,x'+f_y\,y'\)", r"\(f_xf_y\)", r"\(f_x+f_y\)", r"\(f_x\,y'+f_y\,x'\)"], r"Sum over paths."),
]
def poly2(r):
    a, b, c = nz(r, 1, 4), nz(r, -3, 3), r.randint(-5, 5)
    return a * x ** 2 * y + b * x * y ** 2 + c * x + r.randint(1, 3) * y ** 3
@tpl(9)
def t_fx(r):
    f = poly2(r); X, Y = r.randint(-2, 2), r.randint(-2, 2); v = sp.diff(f, x).subs({x: X, y: Y})
    return ("num", f"For \\(f={L(f)}\\), find \\(f_x\\) at \\(({X},{Y})\\).", int(v), [int(sp.diff(f, y).subs({x: X, y: Y})), int(f.subs({x: X, y: Y})), int(sp.diff(f, x, y).subs({x: X, y: Y}))], None,
            f"\\(f_x={L(sp.diff(f, x))}\\); at \\(({X},{Y})\\): <span class='ans'>{v}</span>.")
@tpl(9)
def t_fy(r):
    f = poly2(r); X, Y = r.randint(-2, 2), r.randint(-2, 2); v = sp.diff(f, y).subs({x: X, y: Y})
    return ("num", f"For \\(f={L(f)}\\), find \\(f_y\\) at \\(({X},{Y})\\).", int(v), [int(sp.diff(f, x).subs({x: X, y: Y})), int(f.subs({x: X, y: Y})), int(sp.diff(f, y, 2).subs({x: X, y: Y}))], None,
            f"\\(f_y={L(sp.diff(f, y))}\\); at \\(({X},{Y})\\): <span class='ans'>{v}</span>.")
@tpl(9)
def t_fxy(r):
    f = poly2(r) + nz(r, 1, 3) * sp.exp(x) * y; d = sp.diff(f, x, y)
    return ("sym", f"Find \\(f_{{xy}}\\) for \\(f={L(f)}\\).", d, [sp.diff(f, x, 2), sp.diff(f, y, 2), sp.diff(f, x) * sp.diff(f, y)], f"\\(f_x={L(sp.diff(f, x))}\\); \\(f_{{xy}}=\\)<span class='ans'>{m(d)}</span>.", lambda s: "f_{xy}=" + s)
@tpl(9)
def t_dz(r):
    f = poly2(r); X, Y = r.randint(1, 2), r.randint(1, 2); dx_, dy_ = r.choice([0.01, 0.02, -0.01]), r.choice([0.01, -0.02, 0.03])
    fx, fy = sp.diff(f, x).subs({x: X, y: Y}), sp.diff(f, y).subs({x: X, y: Y}); dz = float(fx * dx_ + fy * dy_)
    return ("num", f"Use the total differential to estimate the change in \\(f={L(f)}\\) from \\(({X},{Y})\\) to \\(({X + dx_:g},{Y + dy_:g})\\).", dz, [float(fx * dx_), float(fx * dy_ + fy * dx_), float(fx + fy) * 0.01], None,
            f"\\(f_x={fx}\\), \\(f_y={fy}\\); \\(dz={fx}({dx_})+{fy}({dy_})=\\)<span class='ans'>{sig(dz)}</span>.")
@tpl(9)
def t_err(r):
    a, b, ex, ey = r.choice([1, 2, 3]), r.choice([1, 2]), r.choice([1, 2, 0.5]), r.choice([1, 3, 2])
    v = a * ex + b * ey; shape = {(2, 1): "\\pi r^2h (cylinder volume)", (1, 1): "xy"}.get((a, b), f"x^{a}y^{b}")
    return ("num", f"For \\(z={shape}\\) with a {ex}% error in the first variable and {ey}% in the second, the maximum percent error in z is about", v, [ex + ey, a * b * ex * ey, max(a * ex, b * ey)], None,
            f"\\(\\dfrac{{dz}}{{z}}={a}({ex}\\%)+{b}({ey}\\%)=\\)<span class='ans'>{sig(v)}%</span>.")
@tpl(9)
def t_chain(r):
    a, b = nz(r, 1, 3), nz(r, 1, 3); f = x ** 2 * y; X, Y = a * t, b * t ** 2; k = r.randint(1, 2)
    v = sp.diff(f.subs({x: X, y: Y}), t).subs(t, k)
    return ("num", f"\\(z=x^2y\\) with \\(x={L(X)}\\), \\(y={L(Y)}\\). Find \\(dz/dt\\) at \\(t={k}\\).", int(v), [int(sp.diff(f, x).subs({x: X, y: Y}).subs(t, k)), int(f.subs({x: X, y: Y}).subs(t, k)), int(v / 2)], None,
            f"\\(z={L(sp.expand(f.subs({x: X, y: Y})))}\\), \\(dz/dt={L(sp.diff(f.subs({x: X, y: Y}), t))}\\); at \\(t={k}\\): <span class='ans'>{v}</span>.")


if __name__ == "__main__":
    from calc1_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from calc1_sheets import S as SHEETS      # full formula sheet: every formula the lesson teaches
    for n, rows in SHEETS.items():
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in rows])
    from common import add_figs
    add_figs("calc1", M, T)
    assemble("calc1", "MATH 101", "Calculus 1", "Stewart, Calculus; Love & Rainville", M, C, T, seed=101, prefix="CA1",
             blurb="functions and limits, derivative rules, implicit and higher derivatives, tangents and optimization, related rates, parametric curves and partial derivatives")

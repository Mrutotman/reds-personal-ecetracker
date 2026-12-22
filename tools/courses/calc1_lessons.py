r"""Calculus 1 (MATH 101) — full lesson text, one entry per module."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson, FIGS

L = {}

L[1] = lesson(
p(r"Calculus studies how quantities change, and its raw material is the function. This module reviews what a function is, how functions combine, "
  r"how to undo them with inverses, and the shapes of the graphs you will meet again and again."),
sec("1. Functions, domain and range",
  p(r"A function assigns exactly one output to each input. Its <b>domain</b> is the set of allowed inputs, and its <b>range</b> the set of outputs it actually produces. "
    r"When a function is given by a formula, its natural domain excludes inputs that break the formula:"),
  ul(r"division by zero: \(\frac{1}{x-3}\) needs \(x \ne 3\);",
     r"even roots of negatives: \(\sqrt{x-2}\) needs \(x \ge 2\);",
     r"logarithms of non-positive numbers: \(\ln(x+1)\) needs \(x > -1\)."),
  p(r"A graph is a function if every vertical line crosses it at most once (vertical line test).")),
sec("2. Combining functions",
  p(r"Functions add, subtract, multiply and divide point by point. The most important combination is <b>composition</b> — feed one function's output into another:"),
  eq(r"(f\circ g)(x) = f\big(g(x)\big)"),
  p(r"Order matters: \(f(g(x))\) and \(g(f(x))\) are usually different. For example, with \(f(x) = x^2\) and \(g(x) = x + 1\), "
    r"\(f(g(x)) = (x+1)^2\) but \(g(f(x)) = x^2 + 1\).")),
sec("3. Inverse functions",
  p(r"A one-to-one function (passing the horizontal line test) has an inverse that undoes it:"),
  eq(r"f\big(f^{-1}(x)\big) = x,\qquad f^{-1}\big(f(x)\big) = x"),
  p(r"To find \(f^{-1}\): write \(y = f(x)\), swap \(x\) and \(y\), and solve for \(y\). The graph of \(f^{-1}\) is the mirror image of \(f\) in the line \(y = x\), "
    r"and the domain of \(f\) becomes the range of \(f^{-1}\). A useful pattern is the linear fraction:"),
  eq(r"y = \frac{ax + b}{cx + d}\quad\Longrightarrow\quad f^{-1}(x) = \frac{b - dx}{cx - a}")),
FIGS,
sec("4. Symmetry and periodicity",
  tbl(["Property", "Test", "Graph"], ["Even", "\\(f(-x) = f(x)\\)", "symmetric about the y-axis (\\(x^2, \\cos x\\))"],
      ["Odd", "\\(f(-x) = -f(x)\\)", "symmetric about the origin (\\(x^3, \\sin x\\))"]),
  p(r"A function is periodic with period \(T\) if \(f(x + T) = f(x)\). For the trigonometric functions,"),
  eq(r"\sin bx,\ \cos bx:\ T = \frac{2\pi}{|b|},\qquad \tan bx:\ T = \frac{\pi}{|b|}")),
tip("Key ideas", r"Domain: no zero denominators, no even roots of negatives, no logs of non-positives.",
    r"\(f\circ g\) means 'do \(g\) first'.", r"Inverse: swap \(x\) and \(y\), solve; graph reflects in \(y = x\)."),
trap(r"Writing \(f^{-1}(x) = \frac{1}{f(x)}\) — the inverse is not the reciprocal.", r"Computing \(g(f(x))\) when \(f(g(x))\) was asked.",
     r"Forgetting that \(\sqrt{\ }\) in a denominator needs a strict inequality."),
ex("domain", r"Find the domain of \(f(x) = \dfrac{\sqrt{x+4}}{x - 1}\).",
   [r"x + 4 \ge 0 &\;\Rightarrow\; x \ge -4", r"x - 1 \ne 0 &\;\Rightarrow\; x \ne 1"], r"\([-4, 1)\cup(1, \infty)\)."),
ex("inverse", r"Find the inverse of \(f(x) = \dfrac{2x + 3}{x - 1}\).",
   [r"x &= \frac{2y + 3}{y - 1}", r"xy - x &= 2y + 3", r"y(x - 2) &= x + 3 \;\Rightarrow\; f^{-1}(x) = \frac{x + 3}{x - 2}"], r"\(f^{-1}(x) = \dfrac{x+3}{x-2}\)."),
)

L[2] = lesson(
p(r"The limit is the foundation of calculus: derivatives and integrals are both defined as limits. This module explains what a limit means, how to compute one, "
  r"and what it means for a function to be continuous."),
sec("1. The idea of a limit",
  p(r"\(\lim_{x\to a} f(x) = L\) means that \(f(x)\) can be made as close to \(L\) as we like by taking \(x\) close enough to \(a\) — without ever needing \(x = a\). "
    r"The value of \(f(a)\) itself does not matter, and may not even exist."),
  p(r"The two-sided limit exists only when both one-sided limits exist and agree:"),
  eq(r"\lim_{x\to a} f(x) = L \iff \lim_{x\to a^-} f(x) = \lim_{x\to a^+} f(x) = L")),
FIGS,
sec("2. Computing limits",
  ol(r"<b>Substitute.</b> If \(f\) is continuous at \(a\), the limit is \(f(a)\).",
     r"<b>Factor and cancel</b> when substitution gives \(\frac00\): \(\lim_{x\to2}\frac{x^2-4}{x-2} = \lim_{x\to2}(x+2) = 4\).",
     r"<b>Rationalize</b> expressions with square roots.",
     r"<b>L'Hôpital's rule</b> for \(\frac00\) or \(\frac\infty\infty\) forms: \(\lim\frac fg = \lim\frac{f'}{g'}\)."),
  p(r"Three standard limits appear constantly:"),
  eq(r"\lim_{x\to0}\frac{\sin x}{x} = 1,\qquad \lim_{x\to0}\frac{e^x - 1}{x} = 1,\qquad \lim_{x\to\infty}\left(1 + \frac ax\right)^x = e^a")),
sec("3. Limits at infinity",
  p(r"For a rational function as \(x\to\infty\), compare the degrees of the numerator and denominator:"),
  tbl(["Degrees", "Limit", "Example"], ["top < bottom", "0", "\\(\\frac{3x}{x^2+1}\\to0\\)"], ["top = bottom", "ratio of leading coefficients", "\\(\\frac{2x^2+1}{5x^2-x}\\to\\frac25\\)"],
      ["top > bottom", "\\(\\pm\\infty\\) (no finite limit)", "\\(\\frac{x^3}{x+1}\\to\\infty\\)"])),
sec("4. Continuity",
  p(r"\(f\) is continuous at \(a\) when three things hold: \(f(a)\) is defined, \(\lim_{x\to a}f(x)\) exists, and they are equal. "
    r"Discontinuities are <b>removable</b> (a hole), <b>jump</b> (one-sided limits differ) or <b>infinite</b> (vertical asymptote). "
    r"The <b>Intermediate Value Theorem</b> says a continuous function on \([a,b]\) takes every value between \(f(a)\) and \(f(b)\) — the basis of root-finding by bisection.")),
tip("Key ideas", r"Always try substitution first.", r"\(\frac00\) is a signal to simplify, not an answer.", r"Rational functions at ∞: compare degrees."),
trap(r"Concluding a limit doesn't exist because \(f(a)\) is undefined.", r"Applying L'Hôpital when the form is not \(\frac00\) or \(\frac\infty\infty\).",
     r"Using the quotient rule inside L'Hôpital — differentiate top and bottom separately."),
ex("factoring", r"Find \(\displaystyle\lim_{x\to3}\frac{x^2 - 9}{x^2 - 2x - 3}\).",
   [r"\frac{(x-3)(x+3)}{(x-3)(x+1)} &= \frac{x+3}{x+1}", r"\lim_{x\to3}\frac{x+3}{x+1} &= \frac64 = \frac32"], r"\(\tfrac32\)."),
ex("standard limit", r"Find \(\displaystyle\lim_{x\to0}\frac{\sin 5x}{3x}\).",
   [r"\frac{\sin5x}{3x} &= \frac53\cdot\frac{\sin5x}{5x} \;\to\; \frac53(1)"], r"\(\tfrac53\)."),
)

L[3] = lesson(
p(r"The derivative measures an instantaneous rate of change — the slope of the tangent line. This module defines it and builds the rules that let you "
  r"differentiate any algebraic function quickly."),
sec("1. Definition",
  eq(r"f'(x) = \lim_{h\to0}\frac{f(x + h) - f(x)}{h}"),
  p(r"Geometrically, \(f'(a)\) is the slope of the tangent at \(x = a\); physically, it is the rate of change (velocity is the derivative of position). "
    r"A function is not differentiable at corners, cusps, vertical tangents or discontinuities.")),
FIGS,
sec("2. Basic rules",
  tbl(["Rule", "Formula"], ["Constant", "\\(\\frac{d}{dx}c = 0\\)"], ["Power", "\\(\\frac{d}{dx}x^n = nx^{n-1}\\) (any real \\(n\\))"],
      ["Constant multiple", "\\((cf)' = cf'\\)"], ["Sum", "\\((f \\pm g)' = f' \\pm g'\\)"]),
  p(r"Rewrite roots and reciprocals as powers first: \(\sqrt x = x^{1/2}\), so \(\frac{d}{dx}\sqrt x = \frac{1}{2\sqrt x}\); \(\frac1x = x^{-1}\), so its derivative is \(-\frac1{x^2}\).")),
sec("3. Product, quotient and chain rules",
  eq(r"(uv)' = u'v + uv'", r"\left(\frac uv\right)' = \frac{u'v - uv'}{v^2}", r"\frac{d}{dx}f\big(g(x)\big) = f'\big(g(x)\big)\,g'(x)"),
  p(r"The chain rule handles compositions: differentiate the outside function, keep the inside unchanged, then multiply by the derivative of the inside. "
    r"For a power of a function this becomes the general power rule:"),
  eq(r"\frac{d}{dx}\big[g(x)\big]^n = n\big[g(x)\big]^{n-1}g'(x)")),
sec("4. Chain-rule versions of the basic rules",
  p(r"Most derivatives you meet have an inner function \(u(x)\). Combining the power rule with the chain rule gives the general forms to memorise:"),
  eq(r"\left[f(g)\right]' = f'(g)\,g',\qquad \left(u^n\right)' = nu^{n-1}u',\qquad \left(\sqrt u\right)' = \frac{u'}{2\sqrt u},\qquad \left(\frac1u\right)' = -\frac{u'}{u^2}"),
  p(r"Read each as 'derivative of the outside, evaluated at the inside, times the derivative of the inside'. "
    r"For instance \(\frac{d}{dx}\sqrt{x^2 + 9} = \frac{2x}{2\sqrt{x^2 + 9}} = \frac{x}{\sqrt{x^2 + 9}}\), and \(\frac{d}{dx}\frac{1}{3x - 1} = -\frac{3}{(3x - 1)^2}\).")),
tip("Key ideas", r"Convert roots and fractions to powers before differentiating.", r"Quotient rule: 'low d-high minus high d-low, over low squared'.",
    r"Chain rule: outside derivative × inside derivative."),
trap(r"Forgetting the inner derivative in the chain rule.", r"Reversing the order in the quotient rule numerator.", r"Writing \((uv)' = u'v'\)."),
ex("chain rule", r"Differentiate \(y = (3x^2 + 1)^5\).", [r"y' &= 5(3x^2+1)^4\cdot6x = 30x(3x^2+1)^4"], r"\(30x(3x^2+1)^4\)."),
ex("quotient rule", r"Differentiate \(y = \dfrac{x^2}{x + 1}\).",
   [r"y' &= \frac{2x(x+1) - x^2(1)}{(x+1)^2} = \frac{x^2 + 2x}{(x+1)^2}"], r"\(\dfrac{x(x+2)}{(x+1)^2}\)."),
)

L[4] = lesson(
p(r"Exponential, logarithmic, trigonometric and inverse trigonometric functions model growth, decay, oscillation and angles. Each has a derivative worth knowing by heart."),
sec("1. Trigonometric functions",
  tbl(["\\(f(x)\\)", "\\(f'(x)\\)", "\\(f(x)\\)", "\\(f'(x)\\)"],
      ["\\(\\sin x\\)", "\\(\\cos x\\)", "\\(\\cot x\\)", "\\(-\\csc^2x\\)"], ["\\(\\cos x\\)", "\\(-\\sin x\\)", "\\(\\sec x\\)", "\\(\\sec x\\tan x\\)"],
      ["\\(\\tan x\\)", "\\(\\sec^2x\\)", "\\(\\csc x\\)", "\\(-\\csc x\\cot x\\)"]),
  p(r"These hold only for \(x\) in <b>radians</b>. Every 'co-' function has a minus sign in its derivative.")),
FIGS,
sec("2. Exponentials and logarithms",
  eq(r"\frac{d}{dx}e^x = e^x,\qquad \frac{d}{dx}a^x = a^x\ln a", r"\frac{d}{dx}\ln x = \frac1x,\qquad \frac{d}{dx}\log_a x = \frac{1}{x\ln a}"),
  p(r"With the chain rule: \(\frac{d}{dx}e^{u} = e^{u}u'\) and \(\frac{d}{dx}\ln u = \frac{u'}{u}\). Log rules simplify before differentiating: "
    r"\(\ln(ab) = \ln a + \ln b\), \(\ln(a/b) = \ln a - \ln b\), \(\ln a^n = n\ln a\).")),
sec("3. Inverse trigonometric functions",
  eq(r"\frac{d}{dx}\sin^{-1}x = \frac{1}{\sqrt{1-x^2}},\qquad \frac{d}{dx}\tan^{-1}x = \frac{1}{1+x^2},\qquad \frac{d}{dx}\sec^{-1}x = \frac{1}{|x|\sqrt{x^2-1}}"),
  p(r"The derivatives of \(\cos^{-1}\), \(\cot^{-1}\) and \(\csc^{-1}\) are the negatives of these.")),
sec("4. Logarithmic differentiation",
  p(r"For variable bases and exponents such as \(y = x^x\), take the log of both sides and differentiate implicitly:"),
  eq(r"\ln y = x\ln x \;\Rightarrow\; \frac{y'}{y} = \ln x + 1 \;\Rightarrow\; y' = x^x(\ln x + 1)")),
sec("5. The chain-rule forms to memorise",
  p(r"Every formula above holds with an inner function \(u(x)\) in place of \(x\), multiplied by \(u'\). This is the form used on the formula sheet:"),
  tbl([r"\(f\)", r"\(f'\)", r"\(f\)", r"\(f'\)"],
      [r"\(\sin u\)", r"\(\cos u\,u'\)", r"\(\sin^{-1}u\)", r"\(\dfrac{u'}{\sqrt{1 - u^2}}\)"],
      [r"\(\cos u\)", r"\(-\sin u\,u'\)", r"\(\tan^{-1}u\)", r"\(\dfrac{u'}{1 + u^2}\)"],
      [r"\(\tan u\)", r"\(\sec^2u\,u'\)", r"\(e^u\)", r"\(e^uu'\)"],
      [r"\(\sec u\)", r"\(\sec u\tan u\,u'\)", r"\(a^u\)", r"\(a^u\ln a\,u'\)"],
      [r"\(\ln u\)", r"\(\dfrac{u'}{u}\)", r"\(\log_a u\)", r"\(\dfrac{u'}{u\ln a}\)"]),
  p(r"Example: \(\frac{d}{dx}\tan^{-1}(2x) = \frac{2}{1 + 4x^2}\) and \(\frac{d}{dx}10^{x^2} = 10^{x^2}\ln10\cdot2x\).")),
tip("Key ideas", r"\(e^x\) is its own derivative.", r"\(\frac{d}{dx}\ln u = u'/u\).", r"Radians, always."),
trap(r"Writing \(\frac{d}{dx}a^x = xa^{x-1}\) — that's the power rule, which needs a constant exponent.", r"Losing the minus sign on \(\cos\) and the co-functions.",
     r"Forgetting the chain-rule factor in \(e^{3x}\) or \(\sin(2x)\)."),
ex("exponential with chain rule", r"Differentiate \(y = e^{x^2}\sin3x\).", [r"y' &= 2xe^{x^2}\sin3x + 3e^{x^2}\cos3x"], r"\(e^{x^2}(2x\sin3x + 3\cos3x)\)."),
ex("logarithm", r"Differentiate \(y = \ln(x^2 + 4)\).", [r"y' &= \frac{2x}{x^2+4}"], r"\(\dfrac{2x}{x^2+4}\)."),
)

L[5] = lesson(
p(r"Some curves, like circles, are easier to describe by an equation in both \(x\) and \(y\) than by \(y = f(x)\). Implicit differentiation finds their slopes. "
  r"This module also covers second and higher derivatives."),
sec("1. Implicit differentiation",
  p(r"Differentiate both sides with respect to \(x\), treating \(y\) as a function of \(x\) — so every \(y\)-term picks up a factor \(y'\) from the chain rule. Then solve for \(y'\)."),
  eq(r"x^2 + y^2 = 25 \;\Rightarrow\; 2x + 2yy' = 0 \;\Rightarrow\; y' = -\frac xy"),
  p(r"In general, for \(F(x, y) = 0\):"),
  eq(r"\frac{dy}{dx} = -\frac{F_x}{F_y}")),
FIGS,
sec("2. Higher derivatives",
  p(r"The second derivative \(y''\) is the derivative of \(y'\). It measures how the slope changes — acceleration if \(y\) is position, and concavity of the graph. "
    r"Repeated differentiation shows patterns:"),
  eq(r"\frac{d^n}{dx^n}e^{ax} = a^ne^{ax},\qquad \frac{d^n}{dx^n}x^n = n!,\qquad \frac{d^4}{dx^4}\sin x = \sin x"),
  p(r"For implicit curves, differentiate \(y'\) again and substitute \(y'\) back in. For the circle above, \(y'' = -\frac{x^2 + y^2}{y^3} = -\frac{25}{y^3}\).")),
sec("3. Repeating derivatives of sine and cosine",
  p(r"Derivatives of \(\sin x\) repeat every four steps:"),
  eq(r"\sin x \to \cos x \to -\sin x \to -\cos x \to \sin x"),
  p(r"So the \(n\)-th derivative depends only on the remainder of \(n\) divided by 4. For \(\frac{d^{27}}{dx^{27}}\sin x\): \(27 = 4(6) + 3\), "
    r"so it equals the third derivative, \(-\cos x\). With \(\sin ax\), each step also multiplies by \(a\).")),
tip("Key ideas", r"Every \(y\) term gets a \(y'\) when differentiated.", r"\(y' = -F_x/F_y\) is a quick check.", r"Second derivative = rate of change of slope."),
trap(r"Forgetting the product rule on terms like \(xy\): \(\frac{d}{dx}(xy) = y + xy'\).", r"Not substituting \(y'\) when finding \(y''\) implicitly."),
ex("implicit slope", r"Find the slope of \(x^3 + y^3 = 6xy\) at \((3, 3)\).",
   [r"3x^2 + 3y^2y' &= 6y + 6xy'", r"y'(3y^2 - 6x) &= 6y - 3x^2", r"y' &= \frac{6(3) - 3(9)}{3(9) - 6(3)} = \frac{-9}{9} = -1"], r"slope −1."),
ex("second derivative", r"Find \(y''\) for \(y = x^4 - 3x^2 + 5\).", [r"y' &= 4x^3 - 6x", r"y'' &= 12x^2 - 6"], r"\(12x^2 - 6\)."),
)

L[6] = lesson(
p(r"Derivatives describe the shape of a graph and locate its highest and lowest points. That makes them the main tool for tangent lines and for optimization — "
  r"finding the best design under a constraint."),
sec("1. Tangent and normal lines",
  eq(r"\text{tangent: } y - y_0 = f'(x_0)(x - x_0),\qquad \text{normal: } y - y_0 = -\frac{1}{f'(x_0)}(x - x_0)")),
sec("2. Increasing, decreasing and extrema",
  p(r"\(f\) increases where \(f' > 0\) and decreases where \(f' < 0\). <b>Critical points</b> are where \(f' = 0\) or \(f'\) is undefined. Classify them:"),
  ul(r"<b>First-derivative test:</b> \(f'\) changes + to − → local max; − to + → local min.",
     r"<b>Second-derivative test:</b> \(f'(c) = 0\) and \(f''(c) < 0\) → max; \(f''(c) > 0\) → min; \(f''(c) = 0\) → test fails."),
  p(r"Concavity: up where \(f'' > 0\), down where \(f'' < 0\). An <b>inflection point</b> is where concavity changes. "
    r"On a closed interval, the absolute max and min occur at critical points or at the endpoints — check them all.")),
FIGS,
sec("3. Optimization",
  ol(r"Draw a diagram and name the variables.", r"Write the quantity to optimize as a function.", r"Use the constraint to reduce it to one variable.",
     r"Differentiate, set equal to zero, solve.", r"Check that it is a max or min (and within the allowed range)."),
  p(r"Classic results worth remembering: a fence of length \(P\) along a river (three sides) encloses the most area with the side parallel to the river \(P/2\); "
    r"an open box from a square sheet of side \(a\) has maximum volume when the cut squares have side \(a/6\).")),
tip("Key ideas", r"Critical point: \(f' = 0\) or undefined.", r"\(f'' < 0\) at a critical point → maximum.", r"Absolute extrema: compare critical points and endpoints."),
trap(r"Forgetting endpoints on a closed interval.", r"Optimizing before eliminating the extra variable.", r"Calling every \(f'' = 0\) point an inflection point without checking a sign change."),
ex("fence along a river", r"200 m of fence encloses a rectangle along a river (no fence on the river side). Find the largest area.",
   [r"2x + y &= 200 \;\Rightarrow\; A = x(200 - 2x)", r"A' &= 200 - 4x = 0 \;\Rightarrow\; x = 50,\ y = 100", r"A_{max} &= 50(100) = 5000\ \mathrm{m^2}"], r"5000 m²."),
ex("tangent line", r"Find the tangent to \(y = x^3 - 2x\) at \(x = 1\).", [r"y(1) &= -1,\qquad y'(1) = 3(1)^2 - 2 = 1", r"y + 1 &= 1(x - 1) \;\Rightarrow\; y = x - 2"], r"\(y = x - 2\)."),
)

L[7] = lesson(
p(r"When several quantities change with time and are linked by an equation, their rates are linked too. This module solves related-rates problems "
  r"and applies derivatives to straight-line motion."),
sec("1. Related rates",
  ol(r"Draw a picture; label constants and variables.", r"Write an equation linking the variables (Pythagoras, similar triangles, volume formulas).",
     r"Differentiate both sides with respect to \(t\).", r"Substitute the known values <b>only after</b> differentiating, then solve."),
  p(r"For a ladder of length \(L\) sliding down a wall, \(x^2 + y^2 = L^2\) gives \(x\dot x + y\dot y = 0\), so \(\dot y = -\frac xy\dot x\). "
    r"For water in a conical tank with \(r/h = R/H\), \(V = \frac13\pi\left(\frac RH\right)^2h^3\) gives \(\dot V = \pi\left(\frac RH\right)^2h^2\dot h\).")),
FIGS,
sec("2. Rectilinear motion",
  eq(r"v(t) = s'(t),\qquad a(t) = v'(t) = s''(t)"),
  p(r"The object is at rest when \(v = 0\), moves forward when \(v > 0\), and speeds up when \(v\) and \(a\) have the same sign. "
    r"Total distance needs the times where \(v\) changes sign; displacement does not.")),
sec("3. Standard related-rates formulas",
  p(r"Most problems use one of these geometric relations, differentiated with respect to time (a dot means \(d/dt\)):"),
  tbl(["Shape", "Relation", "Rates"],
      ["Sphere", r"\(V = \tfrac43\pi r^3\)", r"\(\dot V = 4\pi r^2\dot r\)"],
      ["Circle", r"\(A = \pi r^2\)", r"\(\dot A = 2\pi r\dot r\)"],
      ["Cone", r"\(V = \tfrac13\pi r^2h\)", r"use \(r/h\) fixed by similar triangles, then differentiate"],
      ["Right triangle (ladder)", r"\(x^2 + y^2 = L^2\)", r"\(x\dot x + y\dot y = 0\)"]),
  p(r"Note that \(\dot V = 4\pi r^2\dot r\) is the surface area times \(\dot r\): a balloon's volume grows fastest when it is largest. "
    r"For straight-line motion, the rates are \(v = \dfrac{ds}{dt}\) and \(a = \dfrac{dv}{dt}\).")),
tip("Key ideas", r"Differentiate first, substitute second.", r"Use similar triangles to remove an extra variable.", r"Speeding up ⇔ \(v\) and \(a\) same sign."),
trap(r"Plugging numbers in before differentiating, which freezes a variable.", r"Sign of the rate: a decreasing quantity has a negative derivative.", r"Confusing displacement with distance."),
ex("sliding ladder", r"A 10 m ladder slides away from a wall at 2 m/s. How fast does the top fall when the foot is 6 m out?",
   [r"y &= \sqrt{100 - 36} = 8\ \mathrm m", r"\dot y &= -\frac xy\dot x = -\frac68(2) = -1.5\ \mathrm{m/s}"], r"the top falls at 1.5 m/s."),
ex("motion", r"\(s(t) = t^3 - 6t^2 + 9t\). When is the particle at rest?", [r"v &= 3t^2 - 12t + 9 = 3(t-1)(t-3) = 0"], r"at \(t = 1\) s and \(t = 3\) s."),
)

L[8] = lesson(
p(r"Curves traced by a moving point are naturally described with a parameter \(t\): \(x = x(t)\), \(y = y(t)\). This module finds their slopes and second derivatives, "
  r"then measures how sharply any curve bends — its curvature."),
sec("1. Parametric derivatives",
  eq(r"\frac{dy}{dx} = \frac{dy/dt}{dx/dt},\qquad \frac{d^2y}{dx^2} = \frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{dx/dt}"),
  p(r"The second formula is easy to get wrong: differentiate the slope with respect to \(t\), then divide by \(dx/dt\) again. "
    r"To eliminate the parameter, solve one equation for \(t\) or use an identity such as \(\cos^2t + \sin^2t = 1\).")),
FIGS,
sec("2. Curvature",
  p(r"Curvature \(\kappa\) measures how fast the direction of a curve changes per unit length; the radius of curvature is its reciprocal."),
  eq(r"\kappa = \frac{|y''|}{\left(1 + y'^2\right)^{3/2}},\qquad \rho = \frac1\kappa"),
  p(r"For a parametric curve, \(\kappa = \dfrac{|\dot x\ddot y - \dot y\ddot x|}{(\dot x^2 + \dot y^2)^{3/2}}\). A circle of radius \(R\) has constant curvature \(1/R\); a straight line has zero curvature.")),
tip("Key ideas", r"\(dy/dx = \dot y/\dot x\).", r"Second derivative: divide by \(\dot x\) again.", r"Radius of curvature \(= 1/\kappa\)."),
trap(r"Writing \(d^2y/dx^2 = \ddot y/\ddot x\).", r"Forgetting the 3/2 power in the curvature formula."),
ex("parametric slope", r"For \(x = t^2\), \(y = t^3\), find \(dy/dx\) and \(d^2y/dx^2\) at \(t = 1\).",
   [r"\frac{dy}{dx} &= \frac{3t^2}{2t} = \frac32t \;\Rightarrow\; \frac32", r"\frac{d^2y}{dx^2} &= \frac{3/2}{2t} = \frac{3}{4t} \;\Rightarrow\; \frac34"], r"\(\tfrac32\) and \(\tfrac34\)."),
ex("curvature", r"Find the radius of curvature of \(y = x^2\) at the origin.", [r"y' &= 0,\quad y'' = 2", r"\kappa &= \frac{2}{(1+0)^{3/2}} = 2 \;\Rightarrow\; \rho = 0.5"], r"0.5."),
)

L[9] = lesson(
p(r"Many engineering quantities depend on several variables at once. Partial derivatives measure how a function changes when one variable moves and the others are held fixed."),
sec("1. Partial derivatives",
  p(r"For \(z = f(x, y)\), \(\partial z/\partial x\) differentiates with respect to \(x\) while treating \(y\) as a constant, and vice versa:"),
  eq(r"f_x = \frac{\partial f}{\partial x},\qquad f_y = \frac{\partial f}{\partial y},\qquad f_{xy} = \frac{\partial^2 f}{\partial y\,\partial x}"),
  p(r"For well-behaved functions the mixed partials are equal: \(f_{xy} = f_{yx}\) (Clairaut's theorem).")),
FIGS,
sec("2. Total differential and error estimates",
  eq(r"dz = f_x\,dx + f_y\,dy"),
  p(r"The total differential estimates the change in \(z\) from small changes in \(x\) and \(y\), which makes it the standard tool for error propagation. "
    r"For products and quotients, relative errors add: if \(V = \pi r^2h\), then \(\frac{dV}{V} = 2\frac{dr}{r} + \frac{dh}{h}\).")),
sec("3. Chain rule and gradient",
  eq(r"\frac{dz}{dt} = \frac{\partial z}{\partial x}\frac{dx}{dt} + \frac{\partial z}{\partial y}\frac{dy}{dt}"),
  p(r"The gradient \(\nabla f = \langle f_x, f_y\rangle\) points in the direction of steepest increase and is perpendicular to the level curves.")),
sec("4. Implicit differentiation with partials",
  p(r"If \(F(x, y) = 0\) defines \(y\) as a function of \(x\), differentiating gives \(F_x + F_y\,y' = 0\), so"),
  eq(r"\frac{dy}{dx} = -\frac{F_x}{F_y}"),
  p(r"For \(x^3 + y^3 - 6xy = 0\): \(F_x = 3x^2 - 6y\), \(F_y = 3y^2 - 6x\), so \(y' = -\dfrac{x^2 - 2y}{y^2 - 2x}\)."),
  p(r"The relative-error rule for a power product \(z = kx^ay^b\) follows from the total differential of \(\ln z\):"),
  eq(r"\frac{dz}{z} = a\,\frac{dx}{x} + b\,\frac{dy}{y}"),
  p(r"Each percentage error is weighted by its exponent; a 1% error in \(r\) gives a 2% error in \(\pi r^2h\).")),
tip("Key ideas", r"Hold every other variable constant.", r"Mixed partials are equal.", r"Relative errors in products add, weighted by the exponents."),
trap(r"Differentiating a held-constant variable.", r"Forgetting the \(dx/dt\), \(dy/dt\) factors in the chain rule."),
ex("partials", r"Find \(f_x\) and \(f_y\) for \(f(x,y) = x^2y^3 + e^{xy}\).", [r"f_x &= 2xy^3 + ye^{xy}", r"f_y &= 3x^2y^2 + xe^{xy}"], r"as shown."),
ex("error estimate", r"A cylinder has \(r = 5\) cm and \(h = 10\) cm, each measured to ±1%. Estimate the maximum percent error in its volume.",
   [r"\frac{dV}{V} &= 2\frac{dr}{r} + \frac{dh}{h} = 2(1\%) + 1\% = 3\%"], r"about ±3%."),
)

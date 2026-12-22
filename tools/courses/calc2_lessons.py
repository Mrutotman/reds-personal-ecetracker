r"""Calculus 2 (MATH 103) — full lesson text, one entry per module."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson, FIGS

L = {}

L[1] = lesson(
p(r"Integration reverses differentiation and adds up quantities over an interval. This module introduces the antiderivative, the basic integration formulas, "
  r"and the Fundamental Theorem of Calculus that connects antiderivatives to areas."),
sec("1. Antiderivatives",
  p(r"\(F\) is an antiderivative of \(f\) if \(F' = f\). Antiderivatives differ only by a constant, so the indefinite integral always carries \(+C\):"),
  eq(r"\int f(x)\,dx = F(x) + C"),
  tbl(["Integral", "Result"], ["\\(\\int x^n\\,dx\\) (\\(n \\ne -1\\))", "\\(\\dfrac{x^{n+1}}{n+1} + C\\)"], ["\\(\\int \\frac1x\\,dx\\)", "\\(\\ln|x| + C\\)"],
      ["\\(\\int k\\,dx\\)", "\\(kx + C\\)"], ["\\(\\int (f \\pm g)\\,dx\\)", "\\(\\int f\\,dx \\pm \\int g\\,dx\\)"]),
  p(r"Rewrite roots and fractions as powers first: \(\int\sqrt x\,dx = \int x^{1/2}dx = \tfrac23x^{3/2} + C\). For a linear inside, divide by its coefficient: \(\int(ax+b)^n dx = \frac{(ax+b)^{n+1}}{a(n+1)} + C\).")),
FIGS,
sec("2. The definite integral and the Fundamental Theorem",
  p(r"The definite integral is the limit of Riemann sums — the signed area between the curve and the x-axis. The Fundamental Theorem makes it easy to compute:"),
  eq(r"\int_a^b f(x)\,dx = F(b) - F(a),\qquad \frac{d}{dx}\int_a^x f(t)\,dt = f(x)"),
  p(r"Properties: reversing the limits changes the sign; \(\int_a^a f = 0\); integrals over adjacent intervals add. Area below the axis counts as negative.")),
sec("3. Average value",
  eq(r"f_{avg} = \frac{1}{b - a}\int_a^b f(x)\,dx")),
tip("Key ideas", r"Indefinite integrals need \(+C\); definite integrals give a number.", r"Power rule for integrals: raise the power, divide by the new power.",
    r"\(\frac{d}{dx}\int_a^x f(t)dt = f(x)\)."),
trap(r"Using the power rule for \(n = -1\) (it gives \(\ln|x|\)).", r"Forgetting the chain-rule factor with a variable upper limit: \(\frac{d}{dx}\int_0^{x^2}f = f(x^2)\cdot2x\).",
     r"Treating area below the axis as positive in a definite integral."),
ex("definite integral", r"Evaluate \(\displaystyle\int_1^4\left(3\sqrt x - \frac2{x^2}\right)dx\).",
   [r"\int &= \left[2x^{3/2} + \frac2x\right]_1^4", r"&= \left(16 + 0.5\right) - (2 + 2) = 12.5"], r"12.5."),
ex("average value", r"Find the average of \(f(x) = x^2\) on \([0, 3]\).", [r"f_{avg} &= \frac13\int_0^3x^2dx = \frac13\cdot9 = 3"], r"3."),
)

L[2] = lesson(
p(r"Each derivative formula from Calculus 1 gives an integral formula read backward. This module collects the integrals of exponential, logarithmic, trigonometric "
  r"and inverse-trigonometric type."),
sec("1. Exponentials and logarithms",
  eq(r"\int e^{u}\,du = e^{u} + C,\qquad \int a^{u}\,du = \frac{a^{u}}{\ln a} + C,\qquad \int\frac{du}{u} = \ln|u| + C"),
  p(r"Whenever the numerator is the derivative of the denominator, the integral is a logarithm: \(\int\frac{2x}{x^2+1}dx = \ln(x^2+1) + C\).")),
sec("2. Trigonometric integrals",
  tbl(["\\(\\int\\)", "Result", "\\(\\int\\)", "Result"],
      ["\\(\\sin u\\,du\\)", "\\(-\\cos u\\)", "\\(\\sec^2u\\,du\\)", "\\(\\tan u\\)"], ["\\(\\cos u\\,du\\)", "\\(\\sin u\\)", "\\(\\csc^2u\\,du\\)", "\\(-\\cot u\\)"],
      ["\\(\\tan u\\,du\\)", "\\(\\ln|\\sec u|\\)", "\\(\\sec u\\tan u\\,du\\)", "\\(\\sec u\\)"], ["\\(\\cot u\\,du\\)", "\\(\\ln|\\sin u|\\)", "\\(\\sec u\\,du\\)", "\\(\\ln|\\sec u + \\tan u|\\)"])),
sec("3. Integrals giving inverse trig functions",
  eq(r"\int\frac{du}{\sqrt{a^2 - u^2}} = \sin^{-1}\frac ua + C", r"\int\frac{du}{a^2 + u^2} = \frac1a\tan^{-1}\frac ua + C", r"\int\frac{du}{u\sqrt{u^2 - a^2}} = \frac1a\sec^{-1}\frac{|u|}{a} + C"),
  p(r"Complete the square to reach these forms, e.g. \(x^2 + 4x + 13 = (x+2)^2 + 9\).")),
FIGS,
tip("Key ideas", r"Numerator = derivative of denominator → logarithm.", r"Constant inside: divide by its coefficient, \(\int e^{3x}dx = \tfrac13e^{3x}\).", r"\(a^2 + u^2\) → arctangent."),
trap(r"Sign of \(\int\sin u\,du = -\cos u\).", r"Forgetting the \(\frac1a\) in the arctangent formula.", r"Writing \(\int\frac{dx}{x^2}\) as a logarithm (it is \(-\frac1x\))."),
ex("arctangent form", r"Evaluate \(\displaystyle\int\frac{dx}{x^2 + 4x + 13}\).", [r"\int\frac{dx}{(x+2)^2 + 3^2} &= \frac13\tan^{-1}\frac{x+2}{3} + C"], r"\(\tfrac13\tan^{-1}\frac{x+2}{3} + C\)."),
ex("exponential", r"Evaluate \(\displaystyle\int_0^1 xe^{x^2}dx\).", [r"u &= x^2,\ du = 2x\,dx", r"\int &= \tfrac12\int_0^1e^udu = \tfrac12(e - 1) = 0.859"], r"\(\tfrac12(e-1)\approx0.859\)."),
)

L[3] = lesson(
p(r"Most integrals are not on the basic list. Substitution and integration by parts are the two workhorse techniques that reduce them to known forms."),
sec("1. Substitution",
  p(r"Substitution reverses the chain rule. Look for a function whose derivative also appears (up to a constant):"),
  eq(r"\int f\big(g(x)\big)\,g'(x)\,dx = \int f(u)\,du,\qquad u = g(x)"),
  p(r"For a definite integral, change the limits to \(u\)-values too, so you never have to switch back. Example: \(\int_0^2 x(x^2+1)^3dx\) with \(u = x^2 + 1\) runs from 1 to 5.")),
sec("2. Integration by parts",
  p(r"By parts reverses the product rule:"),
  eq(r"\int u\,dv = uv - \int v\,du"),
  p(r"Choose \(u\) so that it gets simpler when differentiated. The <b>LIATE</b> order picks \(u\): Logarithmic, Inverse trig, Algebraic, Trigonometric, Exponential. "
    r"Some integrals need parts twice (\(\int x^2e^xdx\)); for \(\int e^{ax}\sin bx\,dx\), apply parts twice and solve for the integral algebraically."),
  p(r"For repeated parts with a polynomial times \(e^{ax}\) or a trig function, the <b>tabular method</b> is fastest: differentiate the polynomial down to zero, "
    r"integrate the other factor alongside, and combine diagonally with alternating signs.")),
FIGS,
tip("Key ideas", r"Substitution: spot \(g(x)\) and \(g'(x)\) together.", r"By parts: LIATE for \(u\).", r"Change the limits when substituting in a definite integral."),
trap(r"Keeping \(x\)-limits after switching to \(u\).", r"Choosing \(u = e^x\) in \(\int xe^xdx\) — it makes the integral harder.", r"Dropping the minus sign in \(uv - \int v\,du\)."),
ex("by parts", r"Evaluate \(\displaystyle\int x\cos x\,dx\).", [r"u &= x,\ dv = \cos x\,dx \;\Rightarrow\; du = dx,\ v = \sin x", r"\int &= x\sin x - \int\sin x\,dx = x\sin x + \cos x + C"], r"\(x\sin x + \cos x + C\)."),
ex("logarithm", r"Evaluate \(\displaystyle\int_1^e\ln x\,dx\).", [r"u &= \ln x,\ dv = dx \;\Rightarrow\; \int = x\ln x - x", r"[x\ln x - x]_1^e &= (e - e) - (0 - 1) = 1"], r"1."),
)

L[4] = lesson(
p(r"Integrals of powers of sines, cosines, tangents and secants yield to identities. Expressions containing \(\sqrt{a^2 - x^2}\), \(\sqrt{a^2 + x^2}\) or \(\sqrt{x^2 - a^2}\) "
  r"yield to trigonometric substitution."),
sec("1. Powers of sine and cosine",
  ul(r"<b>An odd power</b> of \(\sin\) or \(\cos\): save one factor, convert the rest with \(\sin^2 + \cos^2 = 1\), and substitute.",
     r"<b>Both powers even</b>: use the half-angle identities."),
  eq(r"\sin^2x = \frac{1 - \cos2x}{2},\qquad \cos^2x = \frac{1 + \cos2x}{2}"),
  p(r"So \(\int\sin^2x\,dx = \frac x2 - \frac{\sin2x}{4} + C\). Over a full period, \(\sin^2\) and \(\cos^2\) each average ½.")),
FIGS,
sec("2. Wallis's formula",
  p(r"For \(\int_0^{\pi/2}\sin^nx\,dx\) (same for \(\cos\)):"),
  eq(r"\int_0^{\pi/2}\sin^nx\,dx = \frac{(n-1)(n-3)\cdots}{n(n-2)\cdots}\cdot\alpha,\qquad \alpha = \begin{cases}\pi/2 & n \text{ even}\\ 1 & n \text{ odd}\end{cases}")),
sec("3. Trigonometric substitution",
  tbl(["Expression", "Substitute", "Identity used"], ["\\(\\sqrt{a^2 - x^2}\\)", "\\(x = a\\sin\\theta\\)", "\\(1 - \\sin^2\\theta = \\cos^2\\theta\\)"],
      ["\\(\\sqrt{a^2 + x^2}\\)", "\\(x = a\\tan\\theta\\)", "\\(1 + \\tan^2\\theta = \\sec^2\\theta\\)"], ["\\(\\sqrt{x^2 - a^2}\\)", "\\(x = a\\sec\\theta\\)", "\\(\\sec^2\\theta - 1 = \\tan^2\\theta\\)"]),
  p(r"After integrating, convert back to \(x\) with a reference triangle. The area of a circle, \(\int_{-r}^{r}2\sqrt{r^2 - x^2}\,dx = \pi r^2\), is the classic example.")),
tip("Key ideas", r"Odd power: peel one off and substitute.", r"Even powers: half-angle identities.", r"Square roots of sums/differences of squares → trig substitution."),
trap(r"Forgetting \(dx = a\cos\theta\,d\theta\) when substituting.", r"Not converting back to \(x\) at the end.", r"Wallis: multiplying by \(\pi/2\) for odd powers."),
ex("Wallis", r"Evaluate \(\displaystyle\int_0^{\pi/2}\sin^4x\,dx\).", [r"\int &= \frac{3\cdot1}{4\cdot2}\cdot\frac\pi2 = \frac{3\pi}{16}"], r"\(3\pi/16 \approx 0.589\)."),
ex("odd power", r"Evaluate \(\displaystyle\int\sin^3x\,dx\).",
   [r"\int\sin^2x\sin x\,dx &= \int(1 - \cos^2x)\sin x\,dx", r"u = \cos x:\quad &= -\cos x + \frac{\cos^3x}{3} + C"], r"\(-\cos x + \tfrac13\cos^3x + C\)."),
)

L[5] = lesson(
p(r"A rational function (polynomial over polynomial) can be split into simpler fractions, each of which integrates to a logarithm or an arctangent."),
sec("1. When to use partial fractions",
  p(r"First make sure the fraction is <b>proper</b> (degree of top < degree of bottom); if not, divide first. Then factor the denominator completely.")),
sec("2. The decomposition",
  tbl(["Factor in the denominator", "Terms to write"], ["\\((ax + b)\\)", "\\(\\dfrac{A}{ax+b}\\)"], ["\\((ax + b)^2\\)", "\\(\\dfrac{A}{ax+b} + \\dfrac{B}{(ax+b)^2}\\)"],
      ["\\((ax^2 + bx + c)\\) irreducible", "\\(\\dfrac{Ax + B}{ax^2+bx+c}\\)"]),
  p(r"Multiply through by the denominator and find the constants — substitute the roots (the <b>cover-up</b> method for distinct linear factors) or match coefficients.")),
FIGS,
sec("3. Integrating the pieces",
  eq(r"\int\frac{A}{x - a}\,dx = A\ln|x - a|,\qquad \int\frac{B}{(x-a)^2}\,dx = -\frac{B}{x - a},\qquad \int\frac{dx}{x^2 + a^2} = \frac1a\tan^{-1}\frac xa"),
  p(r"Other substitutions turn non-rational integrals into rational ones: \(u = \sqrt[n]{x}\) for roots, and the Weierstrass substitution \(t = \tan(x/2)\) for rational functions of \(\sin x\) and \(\cos x\).")),
tip("Key ideas", r"Improper fraction? Divide first.", r"Distinct linear factors: cover-up gives each constant instantly.", r"Repeated factor: one term for each power."),
trap(r"Using a constant numerator over an irreducible quadratic (it needs \(Ax + B\)).", r"Forgetting the lower powers of a repeated factor."),
ex("distinct factors", r"Evaluate \(\displaystyle\int\frac{dx}{x^2 - 1}\).",
   [r"\frac{1}{(x-1)(x+1)} &= \frac{1/2}{x-1} - \frac{1/2}{x+1}", r"\int &= \tfrac12\ln\left|\frac{x-1}{x+1}\right| + C"], r"\(\tfrac12\ln\left|\frac{x-1}{x+1}\right| + C\)."),
ex("definite", r"Evaluate \(\displaystyle\int_2^3\frac{dx}{x(x-1)}\).", [r"\frac1{x(x-1)} &= \frac1{x-1} - \frac1x", r"\int_2^3 &= [\ln(x-1) - \ln x]_2^3 = \ln2 - \ln3 + \ln2 = \ln\tfrac43"], r"\(\ln\tfrac43\approx0.288\)."),
)

L[6] = lesson(
p(r"An improper integral has an infinite limit or an integrand that blows up inside the interval. It is defined as a limit, and it either converges to a number or diverges."),
sec("1. Type 1: infinite limits",
  eq(r"\int_a^\infty f(x)\,dx = \lim_{b\to\infty}\int_a^b f(x)\,dx")),
sec("2. Type 2: infinite integrand",
  eq(r"\int_a^b f(x)\,dx = \lim_{t\to a^+}\int_t^b f(x)\,dx\quad\text{when } f \text{ blows up at } a"),
  p(r"Watch for discontinuities in the middle of the interval: \(\int_{-1}^{1}\frac{dx}{x^2}\) is improper at 0 and diverges, even though careless evaluation gives −2.")),
FIGS,
sec("3. The p-test and comparison",
  eq(r"\int_1^\infty\frac{dx}{x^p}\ \text{converges} \iff p > 1,\qquad \int_0^1\frac{dx}{x^p}\ \text{converges} \iff p < 1"),
  p(r"Useful values: \(\int_0^\infty e^{-ax}dx = \frac1a\); \(\int_0^\infty\frac{dx}{1+x^2} = \frac\pi2\). If \(0 \le f \le g\) and \(\int g\) converges, so does \(\int f\) (comparison test).")),
tip("Key ideas", r"Write the limit explicitly.", r"\(1/x^p\) on \([1,\infty)\): converges only for \(p > 1\).", r"Check for blow-ups inside the interval."),
trap(r"Evaluating straight through a vertical asymptote.", r"Mixing up the two p-tests (at ∞ vs at 0)."),
ex("type 1", r"Evaluate \(\displaystyle\int_1^\infty\frac{dx}{x^3}\).", [r"\lim_{b\to\infty}\left[-\frac{1}{2x^2}\right]_1^b &= 0 + \frac12 = \frac12"], r"converges to ½."),
ex("type 2", r"Evaluate \(\displaystyle\int_0^4\frac{dx}{\sqrt x}\).", [r"\lim_{t\to0^+}\left[2\sqrt x\right]_t^4 &= 4 - 0 = 4"], r"converges to 4."),
)

L[7] = lesson(
p(r"Definite integrals add up thin slices. Slicing a region gives its area; spinning the slices around an axis gives volumes of solids of revolution."),
sec("1. Area between curves",
  eq(r"A = \int_a^b\big[f(x) - g(x)\big]\,dx\qquad (f \ge g)"),
  p(r"Find the limits where the curves intersect. If it is easier, slice horizontally and integrate right curve minus left curve with respect to \(y\).")),
FIGS,
sec("2. Volumes of revolution",
  tbl(["Method", "Slice", "Volume (about x-axis)"], ["Disk", "perpendicular to axis, solid", "\\(V = \\pi\\int_a^b[f(x)]^2dx\\)"],
      ["Washer", "perpendicular, with a hole", "\\(V = \\pi\\int_a^b\\left(R^2 - r^2\\right)dx\\)"], ["Shell", "parallel to axis", "\\(V = 2\\pi\\int_a^b(\\text{radius})(\\text{height})\\,dx\\)"]),
  p(r"Revolving about the y-axis, shells are usually easier: \(V = 2\pi\int_a^b x\,f(x)\,dx\). Pick whichever method gives one integral instead of two.")),
sec("3. Pappus's theorem",
  eq(r"V = 2\pi\bar r\,A"),
  p(r"The volume swept out by a plane region equals its area times the distance its centroid travels. A torus from a circle of radius \(r\) whose centre is \(R\) from the axis has \(V = 2\pi^2Rr^2\).")),
tip("Key ideas", r"Area: top minus bottom.", r"Washer: outer² minus inner², not (outer − inner)².", r"Shells: 2π × radius × height."),
trap(r"Squaring the difference in the washer formula.", r"Using \(x\) as the shell radius when revolving around a line other than the y-axis."),
ex("area between curves", r"Find the area between \(y = x^2\) and \(y = 2x\).", [r"x^2 = 2x \;\Rightarrow\; x = 0, 2", r"A &= \int_0^2(2x - x^2)dx = 4 - \tfrac83 = \tfrac43"], r"\(\tfrac43\)."),
ex("disk method", r"Revolve the region under \(y = \sqrt x\), \(0\le x\le4\), about the x-axis.", [r"V &= \pi\int_0^4x\,dx = \pi\cdot8 = 8\pi"], r"\(8\pi \approx 25.1\)."),
)

L[8] = lesson(
p(r"The same slicing idea measures curve lengths, surface areas, centroids and the work done by varying forces."),
sec("1. Arc length and surface area",
  eq(r"s = \int_a^b\sqrt{1 + [f'(x)]^2}\,dx,\qquad S = 2\pi\int_a^b f(x)\sqrt{1 + [f'(x)]^2}\,dx")),
FIGS,
sec("2. Centroids",
  eq(r"\bar x = \frac{\int_a^b x\,f(x)\,dx}{\int_a^b f(x)\,dx},\qquad \bar y = \frac{\tfrac12\int_a^b[f(x)]^2dx}{\int_a^b f(x)\,dx}"),
  p(r"Symmetry gives centroids for free. Standard results: a triangle's centroid is a third of the height from its base; a semicircle's is \(4r/(3\pi)\) from its diameter.")),
sec("3. Work",
  ul(r"<b>Variable force:</b> \(W = \int_a^b F(x)\,dx\).", r"<b>Spring</b> (\(F = kx\)): \(W = \tfrac12k(x_2^2 - x_1^2)\).",
     r"<b>Pumping a liquid:</b> each slice of weight \(\rho gA\,dy\) is lifted its own distance, \(W = \int\rho g A(y)(\text{lift})\,dy\).",
     r"<b>Lifting a hanging chain</b> of density \(\lambda\) and length \(L\): \(W = \tfrac12\lambda gL^2\)."),
  p(r"For a full cylindrical tank of radius \(R\) and height \(H\) pumped over the top, \(W = \tfrac12\rho g\pi R^2H^2\).")),
tip("Key ideas", r"Arc length: \(\sqrt{1 + y'^2}\).", r"Pumping: weight of slice × its own lift distance.", r"Use symmetry for centroids."),
trap(r"Forgetting \(g\) (and using mass instead of weight) in pumping problems.", r"Measuring the lift distance from the wrong reference."),
ex("spring work", r"A spring with \(k = 200\) N/m is stretched from 0.10 m to 0.30 m beyond natural length. Find the work.", [r"W &= \tfrac12(200)(0.30^2 - 0.10^2) = 8.0\ \mathrm J"], r"8.0 J."),
ex("arc length", r"Find the length of \(y = \tfrac23x^{3/2}\) from 0 to 3.", [r"y' &= x^{1/2} \;\Rightarrow\; \sqrt{1 + x}", r"s &= \int_0^3\sqrt{1+x}\,dx = \tfrac23\left[(1+x)^{3/2}\right]_0^3 = \tfrac23(8 - 1) = \tfrac{14}{3}"], r"\(\tfrac{14}3\approx4.67\)."),
)

L[9] = lesson(
p(r"Double and triple integrals add up a quantity over an area or a volume. They compute volumes under surfaces, masses, centroids and moments of inertia."),
sec("1. Double integrals",
  eq(r"\iint_R f(x,y)\,dA = \int_a^b\int_{g_1(x)}^{g_2(x)} f(x,y)\,dy\,dx"),
  p(r"Integrate the inner variable first, treating the outer one as a constant. For a rectangle the order does not matter; for other regions, sketch the region and choose limits that cover it. "
    r"\(\iint_R 1\,dA\) is the area of \(R\); \(\iint_R f\,dA\) is the volume under \(z = f\).")),
FIGS,
sec("2. Polar coordinates",
  eq(r"\iint_R f\,dA = \int_\alpha^\beta\int_{r_1}^{r_2} f(r\cos\theta, r\sin\theta)\,r\,dr\,d\theta"),
  p(r"Never forget the extra factor \(r\). Polar coordinates turn circles and sectors into rectangles.")),
sec("3. Triple integrals",
  eq(r"\iiint_E f\,dV = \int\int\int f(x,y,z)\,dz\,dy\,dx"),
  p(r"With \(f = 1\) it gives volume. The tetrahedron cut from the first octant by \(\frac xa + \frac yb + \frac zc = 1\) has volume \(\frac{abc}{6}\).")),
tip("Key ideas", r"Inner integral first, outer variable held constant.", r"Polar: \(dA = r\,dr\,d\theta\).", r"Sketch the region before writing limits."),
trap(r"Leaving out the \(r\) in polar integrals.", r"Inner limits that depend on the inner variable itself."),
ex("double integral", r"Evaluate \(\displaystyle\int_0^1\int_0^2(x + y)\,dy\,dx\).", [r"\int_0^2(x + y)dy &= 2x + 2", r"\int_0^1(2x + 2)dx &= 1 + 2 = 3"], r"3."),
ex("polar", r"Find the volume under \(z = x^2 + y^2\) over the disk \(x^2 + y^2 \le 4\).", [r"V &= \int_0^{2\pi}\int_0^2 r^2\cdot r\,dr\,d\theta = 2\pi\cdot\frac{16}{4} = 8\pi"], r"\(8\pi\)."),
)

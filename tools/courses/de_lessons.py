r"""Differential Equations (MATH 105) — full lesson text, one entry per module.
Every formula on a module's formula sheet is explained here, in the same notation."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson, FIGS

L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"A differential equation (DE) is an equation that contains derivatives of an unknown function. Circuits, springs, heat flow, "
  r"population and chemical reactions are all described this way, because physical laws usually say how fast something changes "
  r"rather than what its value is. Before solving anything, you need the vocabulary used to classify an equation, because the class "
  r"decides which method works."),
sec("1. Order, degree and linearity",
  p(r"The <b>order</b> of a DE is the order of the highest derivative that appears. The <b>degree</b> is the power of that highest "
    r"derivative, once the equation has been cleared of radicals and fractions so that it is a polynomial in the derivatives. "
    r"If the equation cannot be written that way (for example, the derivative sits inside \(\sin\) or \(e^{\,}\)), its degree is not defined."),
  eq(r"\left(y''\right)^3 + 4\left(y'\right)^5 - y = x \quad\Rightarrow\quad \text{order } 2,\ \text{degree } 3"),
  p(r"A DE is <b>linear</b> when the unknown \(y\) and all its derivatives appear only to the first power, are never multiplied together, "
    r"and never sit inside another function. The coefficients may depend on \(x\). Every linear DE of order \(n\) can be written in the form"),
  eq(r"a_n(x)\,y^{(n)} + a_{n-1}(x)\,y^{(n-1)} + \cdots + a_1(x)\,y' + a_0(x)\,y = g(x)"),
  where((r"a_k(x)", "coefficients, functions of \\(x\\) only"), (r"g(x)", "the forcing (input) term; \\(g = 0\\) makes the equation homogeneous")),
  tbl(["Equation", "Order", "Degree", "Linear?"],
      [r"\(y' + 2xy = e^x\)", "1", "1", "yes"],
      [r"\(y'' + y\,y' = 0\)", "2", "1", "no (product \\(yy'\\))"],
      [r"\(y'' + \sin y = 0\)", "2", "1", "no (\\(\\sin y\\))"],
      [r"\(\left(y'\right)^2 = 4y\)", "1", "2", "no (power 2)"]),
  p(r"An <b>ordinary</b> DE (ODE) has one independent variable; a <b>partial</b> DE (PDE) has partial derivatives in several.")),
FIGS,
sec("2. Solutions and arbitrary constants",
  p(r"A <b>solution</b> is a function that makes the equation true when substituted. To verify one, differentiate it as many times "
    r"as the order requires and substitute. Each integration introduces one arbitrary constant, so"),
  eq(r"n\text{-th order ODE} \;\Rightarrow\; \text{general solution has } n \text{ arbitrary constants}"),
  ul(r"<b>General solution</b>: contains all \(n\) constants, e.g. \(y = C_1\cos x + C_2\sin x\) for \(y'' + y = 0\).",
     r"<b>Particular solution</b>: the constants are fixed by conditions — an <b>initial value problem</b> (IVP) gives \(y(x_0)\), \(y'(x_0)\), … at one point.",
     r"<b>Singular solution</b>: satisfies the DE but cannot be obtained from the general solution by any choice of constants "
     r"(e.g. \(y = 0\) for \(y' = 2\sqrt y\), whose general solution is \(y = (x + C)^2\)).")),
sec("3. Forming the DE of a family of curves",
  p(r"Going the other way, a family of curves with \(n\) constants satisfies a DE of order \(n\). Differentiate \(n\) times and "
    r"eliminate the constants. The simplest case is the exponential family:"),
  eq(r"y = Ce^{kx} \;\Rightarrow\; y' = Cke^{kx} = ky"),
  p(r"so every member of \(y = Ce^{kx}\) obeys \(y' = ky\), no matter what \(C\) is. For two constants, differentiate twice and solve "
    r"the three equations (\(y\), \(y'\), \(y''\)) for a relation free of both constants.")),
tip("Key ideas", "Order = highest derivative; degree = its power.", "Linear: \\(y\\) and its derivatives to the first power only.",
    "\\(n\\)-th order ⇒ \\(n\\) constants ⇒ \\(n\\) conditions to fix them."),
trap("Reading the degree before clearing radicals: \\(y'' = \\sqrt{1 + (y')^2}\\) squares to degree 2.",
     "Calling \\(y'' + x^2y = 0\\) nonlinear — \\(x^2\\) is a coefficient, not a power of \\(y\\)."),
ex("family of curves", r"Find the DE of the family \(y = C_1e^{x} + C_2e^{-x}\).",
   [r"y' &= C_1e^{x} - C_2e^{-x}", r"y'' &= C_1e^{x} + C_2e^{-x} = y"], r"\(y'' - y = 0\) — second order, as expected for two constants."),
ex("verifying a solution", r"Show that \(y = x^2 + \frac{C}{x}\) solves \(xy' + y = 3x^2\).",
   [r"y' &= 2x - \frac{C}{x^2}", r"xy' + y &= 2x^2 - \frac Cx + x^2 + \frac Cx = 3x^2"], r"it does, for every \(C\)."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"The first equations you can solve by hand are those whose variables can be pulled apart, or turned into such an equation by "
  r"a substitution. Separable and homogeneous equations cover most first-order growth, decay and geometry problems."),
sec("1. Separable equations",
  p(r"A first-order equation is <b>separable</b> when the right side factors into a function of \(x\) times a function of \(y\): "
    r"\(\dfrac{dy}{dx} = g(x)\,h(y)\). Move every \(y\) to the left with \(dy\), every \(x\) to the right with \(dx\), and integrate both sides:"),
  eq(r"\int\frac{dy}{h(y)} = \int g(x)\,dx + C"),
  p(r"Only one constant is needed — the two constants of integration combine. Before dividing by \(h(y)\), note any \(y\) where "
    r"\(h(y) = 0\): those constant functions are also solutions and may be lost in the division."),
  p(r"The most important separable equation is exponential growth or decay, where the rate is proportional to the amount present:"),
  eq(r"y' = ky \;\Rightarrow\; \int\frac{dy}{y} = \int k\,dx \;\Rightarrow\; \ln|y| = kx + C \;\Rightarrow\; y = y_0e^{kx}"),
  where(("y_0", "the value at \\(x = 0\\)"), ("k", "rate constant: \\(k > 0\\) growth, \\(k < 0\\) decay"))),
FIGS,
sec("2. Homogeneous equations",
  p(r"A function \(F(x, y)\) is <b>homogeneous of degree \(n\)</b> when scaling both variables by \(t\) scales the function by \(t^n\):"),
  eq(r"F(tx, ty) = t^nF(x, y)"),
  p(r"For example \(x^2 + xy\) is homogeneous of degree 2, while \(x^2 + y\) is not homogeneous. The equation \(M\,dx + N\,dy = 0\) is "
    r"<b>homogeneous</b> when \(M\) and \(N\) are homogeneous of the <i>same</i> degree; equivalently \(\dfrac{dy}{dx} = F\!\left(\dfrac yx\right)\). "
    r"The substitution"),
  eq(r"y = vx,\qquad dy = v\,dx + x\,dv"),
  p(r"turns it into a separable equation in \(v\) and \(x\). Solve that, then put \(v = y/x\) back. When \(M\) is simpler than \(N\), "
    r"\(x = vy\) can be the easier choice.")),
sec("3. Initial conditions",
  p(r"Solve for the general solution first, then substitute the given point to find \(C\). Leave the solution implicit if solving for \(y\) "
    r"is awkward — \(x^2 + y^2 = Cx\) is a perfectly good answer.")),
tip("Key ideas", "Separable: get each variable with its own differential, then integrate.", "Homogeneous: test with \\(F(tx, ty) = t^nF\\), then \\(y = vx\\).",
    "\\(y' = ky\\) always gives \\(y = y_0e^{kx}\\)."),
trap("Forgetting \\(dy = v\\,dx + x\\,dv\\) — writing \\(dy = dv\\) is the most common error.",
     "Adding \\(+C\\) only after exponentiating: \\(e^{kx + C} = C'e^{kx}\\), not \\(e^{kx} + C\\)."),
ex("separable", r"Solve \(y' = xy^2\), \(y(0) = 1\).",
   [r"\int y^{-2}\,dy &= \int x\,dx \;\Rightarrow\; -\frac1y = \frac{x^2}2 + C", r"y(0) = 1 &\;\Rightarrow\; C = -1", r"y &= \frac{2}{2 - x^2}"],
   r"\(y = \dfrac{2}{2 - x^2}\)."),
ex("homogeneous", r"Solve \((x + y)\,dx - x\,dy = 0\).",
   [r"y = vx:\quad (x + vx)\,dx - x(v\,dx + x\,dv) &= 0", r"x\,dx - x^2\,dv &= 0 \;\Rightarrow\; dv = \frac{dx}x", r"v = \ln|x| + C &\;\Rightarrow\; y = x\ln|x| + Cx"],
   r"\(y = x\ln|x| + Cx\)."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"Some first-order equations are the total differential of a function. Recognising this lets you write the solution down "
  r"almost directly. When an equation is not quite exact, multiplying by the right factor can make it exact."),
sec("1. The exactness test",
  p(r"Write the equation as \(M(x, y)\,dx + N(x, y)\,dy = 0\). It is <b>exact</b> if there is a function \(F\) with \(dF = M\,dx + N\,dy\). "
    r"Because mixed partial derivatives are equal, this happens exactly when"),
  eq(r"M_y = N_x,\qquad\text{that is}\qquad \frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}")),
sec("2. Finding the potential function",
  p(r"If the test passes, find \(F\) with"),
  eq(r"F_x = M,\qquad F_y = N"),
  ol(r"Integrate \(M\) with respect to \(x\), treating \(y\) as a constant: \(F = \int M\,dx + g(y)\).",
     r"Differentiate this \(F\) with respect to \(y\) and set it equal to \(N\); solve for \(g'(y)\).",
     r"Integrate \(g'(y)\) to get \(g(y)\) — it must not contain \(x\); if it does, the equation was not exact."),
  p(r"The solution is then the level curve"),
  eq(r"F(x, y) = C")),
FIGS,
sec("3. Integrating factors",
  p(r"If \(M_y \ne N_x\), look for a factor \(\mu\) that makes \(\mu M\,dx + \mu N\,dy = 0\) exact. Two cases can always be checked quickly:"),
  eq(r"\frac{M_y - N_x}{N} \text{ depends on } x \text{ only} &\;\Rightarrow\; \mu(x) = e^{\int\frac{M_y - N_x}{N}dx}",
     r"\frac{N_x - M_y}{M} \text{ depends on } y \text{ only} &\;\Rightarrow\; \mu(y) = e^{\int\frac{N_x - M_y}{M}dy}"),
  p(r"After multiplying, check \(M_y = N_x\) again, then solve as an exact equation. Grouping tricks also work: "
    r"\(x\,dy + y\,dx = d(xy)\), \(\dfrac{x\,dy - y\,dx}{x^2} = d\!\left(\dfrac yx\right)\).")),
tip("Key ideas", "Exact ⇔ \\(M_y = N_x\\).", "Build \\(F\\) from \\(F_x = M\\), fix the leftover \\(g(y)\\) from \\(F_y = N\\).",
    "Not exact? Try \\(\\mu(x)\\) with \\((M_y - N_x)/N\\), or \\(\\mu(y)\\) with \\((N_x - M_y)/M\\)."),
trap("Mixing up the two quotients: the \\(x\\)-only factor divides by \\(N\\), the \\(y\\)-only factor divides by \\(M\\).",
     "Adding the terms of \\(\\int M\\,dx\\) and \\(\\int N\\,dy\\) and counting shared terms twice."),
ex("exact", r"Solve \((2xy + 3)\,dx + (x^2 - 1)\,dy = 0\).",
   [r"M_y &= 2x = N_x \;\Rightarrow\; \text{exact}", r"F &= \int(2xy + 3)\,dx = x^2y + 3x + g(y)", r"F_y &= x^2 + g'(y) = x^2 - 1 \;\Rightarrow\; g = -y"],
   r"\(x^2y + 3x - y = C\)."),
ex("integrating factor", r"Make \((x^2 + y)\,dx - x\,dy = 0\) exact.",
   [r"M_y - N_x &= 1 - (-1) = 2,\qquad \frac{2}{N} = -\frac2x", r"\mu &= e^{\int -2/x\,dx} = x^{-2}", r"(1 + yx^{-2})\,dx - x^{-1}\,dy = 0 &\;\Rightarrow\; x - \frac yx = C"],
   r"\(x - \dfrac yx = C\), i.e. \(y = x^2 - Cx\)."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Linear first-order equations appear whenever a quantity changes at a rate that depends linearly on itself plus an outside input — "
  r"an RC circuit, a mixing tank, a body cooling in a room. They always have a closed-form solution by one method: the integrating factor."),
sec("1. Standard form",
  p(r"First divide by the coefficient of \(y'\) so the equation reads"),
  eq(r"y' + P(x)\,y = Q(x)"),
  where(("P(x)", "coefficient of \\(y\\) after dividing"), ("Q(x)", "the forcing term"))),
sec("2. The integrating factor",
  p(r"Multiply both sides by"),
  eq(r"\mu = e^{\int P\,dx}"),
  p(r"This choice makes the left side the derivative of a product, \(\mu y' + \mu Py = (\mu y)'\), because \(\mu' = P\mu\). "
    r"The equation becomes \((\mu y)' = \mu Q\); integrate and divide by \(\mu\):"),
  eq(r"y = \frac{1}{\mu}\left(\int\mu Q\,dx + C\right)"),
  p(r"No constant is needed inside \(\mu\) — any one integrating factor works. Keep the \(+C\) in the final integral; dividing it by \(\mu\) "
    r"gives the transient part of the solution.")),
FIGS,
sec("3. Constant coefficients",
  p(r"When \(P = a\) and \(Q = b\) are constants, \(\mu = e^{ax}\) and the formula gives"),
  eq(r"y' + ay = b \;\Rightarrow\; y = \frac ba + Ce^{-ax}"),
  p(r"The first term \(b/a\) is the steady state; the exponential term dies out when \(a > 0\). This one line solves RC and RL charging, "
    r"Newton cooling and mixing problems.")),
sec("4. Bernoulli equations",
  p(r"An equation \(y' + P(x)y = Q(x)\,y^n\) with \(n \ne 0, 1\) is not linear, but the substitution"),
  eq(r"v = y^{1-n},\qquad v' = (1 - n)\,y^{-n}y'"),
  p(r"turns it into the linear equation \(v' + (1 - n)P\,v = (1 - n)Q\). Solve for \(v\), then return to \(y = v^{1/(1-n)}\).")),
tip("Key ideas", "Standard form first: coefficient of \\(y'\\) must be 1.", "\\(\\mu = e^{\\int P\\,dx}\\), then \\(y = \\frac1\\mu(\\int\\mu Q\\,dx + C)\\).",
    "Bernoulli: \\(v = y^{1-n}\\) makes it linear."),
trap("Taking \\(P\\) before dividing through by the coefficient of \\(y'\\).", "Dividing only \\(\\int\\mu Q\\,dx\\) by \\(\\mu\\) and leaving \\(C\\) alone."),
ex("linear", r"Solve \(y' + \frac2xy = x\), \(x > 0\).",
   [r"\mu &= e^{\int 2/x\,dx} = x^2", r"(x^2y)' &= x^3 \;\Rightarrow\; x^2y = \frac{x^4}4 + C", r"y &= \frac{x^2}4 + \frac{C}{x^2}"], r"\(y = \dfrac{x^2}{4} + \dfrac{C}{x^2}\)."),
ex("Bernoulli", r"Solve \(y' + y = y^2\).",
   [r"n = 2:\quad v = y^{-1},\quad v' - v = -1", r"\mu = e^{-x}:\quad (ve^{-x})' = -e^{-x} &\;\Rightarrow\; v = 1 + Ce^{x}"], r"\(y = \dfrac{1}{1 + Ce^{x}}\)."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"This module turns the first-order methods into models. Each problem follows the same plan: write the rate equation from the physics, "
  r"solve it (usually separable or linear), use the data to find the constants, then answer the question."),
sec("1. Growth and decay",
  p(r"When the rate of change is proportional to the amount present, \(\dfrac{dN}{dt} = kN\), and"),
  eq(r"N = N_0e^{kt}"),
  p(r"Populations and compound interest have \(k > 0\); radioactive decay and drug elimination have \(k < 0\). The time for the amount to halve "
    r"(or double, for growth) is constant:"),
  eq(r"T_{1/2} = \frac{\ln 2}{|k|}"),
  p(r"Two data points give \(k\): \(k = \dfrac{1}{t}\ln\dfrac{N}{N_0}\).")),
FIGS,
sec("2. Newton's law of cooling",
  p(r"A body cools (or warms) at a rate proportional to its temperature difference from the surroundings, \(\dfrac{dT}{dt} = -k(T - T_s)\):"),
  eq(r"T = T_s + (T_0 - T_s)\,e^{-kt}"),
  where(("T_s", "surrounding (ambient) temperature"), ("T_0", "initial temperature of the body"), ("k", "cooling constant, found from a second reading"))),
sec("3. Mixing tanks",
  p(r"For a tank of volume \(V\) with inflow and outflow rate \(r\), the salt amount \(A\) obeys"),
  eq(r"\frac{dA}{dt} = (\text{rate in}) - (\text{rate out}) = r\,c_{in} - r\,\frac AV"),
  p(r"With pure water flowing in (\(c_{in} = 0\)) this is pure decay:"),
  eq(r"A = A_0e^{-rt/V}"),
  p(r"If the inflow and outflow rates differ, \(V\) changes with time and the equation becomes linear with a variable coefficient.")),
sec("4. RC and RL circuits",
  p(r"Kirchhoff's voltage law gives first-order linear equations with constant coefficients. For a capacitor charging through a resistor from a source \(E\), "
    r"\(R\dfrac{dq}{dt} + \dfrac qC = E\), and for an inductor, \(L\dfrac{di}{dt} + Ri = E\):"),
  eq(r"q = CE\left(1 - e^{-t/RC}\right),\qquad i = \frac ER\left(1 - e^{-Rt/L}\right)"),
  p(r"The time constants are \(\tau = RC\) and \(\tau = L/R\); after \(5\tau\) the circuit is within 1% of its final state.")),
tip("Key ideas", "Rate ∝ amount ⇒ exponential; half-life \\(\\ln2/|k|\\).", "Cooling: exponential approach to \\(T_s\\).",
    "Mixing: rate in − rate out, concentration = \\(A/V\\)."),
trap("Using \\(T\\) instead of \\(T - T_s\\) in the cooling exponent.", "Mixing units: litres vs. gallons, minutes vs. hours."),
ex("half-life", r"A sample loses 20% of its mass in 10 years. Find its half-life.",
   [r"0.8 &= e^{10k} \;\Rightarrow\; k = \frac{\ln 0.8}{10} = -0.02231", r"T_{1/2} &= \frac{\ln2}{0.02231} = 31.1\ \text{yr}"], r"about 31 years."),
ex("cooling", r"Coffee at 90 °C is in a 25 °C room and is 70 °C after 5 min. When is it 50 °C?",
   [r"45 &= 65e^{-5k} \;\Rightarrow\; k = 0.07355", r"25 &= 65e^{-0.07355t} \;\Rightarrow\; t = \frac{\ln(65/25)}{0.07355} = 13.0\ \text{min}"], r"after about 13 minutes."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"Second-order linear equations with constant coefficients describe every vibrating system and every RLC circuit. "
  r"Their homogeneous solutions are found algebraically, by guessing an exponential."),
sec("1. The characteristic equation",
  p(r"For \(ay'' + by' + cy = 0\), try \(y = e^{mx}\). Each derivative brings down a factor \(m\), so the equation becomes \(e^{mx}(am^2 + bm + c) = 0\):"),
  eq(r"am^2 + bm + c = 0"),
  p(r"The roots decide the shape of the solution. Higher-order equations work the same way with a higher-degree polynomial.")),
sec("2. The three root cases",
  tbl(["Roots", "General solution"],
      [r"real, distinct \(m_1 \ne m_2\)", r"\(y = C_1e^{m_1x} + C_2e^{m_2x}\)"],
      [r"real, repeated \(m\)", r"\(y = (C_1 + C_2x)\,e^{mx}\)"],
      [r"complex \(m = \alpha \pm j\beta\)", r"\(y = e^{\alpha x}\left(C_1\cos\beta x + C_2\sin\beta x\right)\)"]),
  p(r"The discriminant \(b^2 - 4ac\) tells you which case applies before you solve. A repeated root needs the extra factor \(x\) "
    r"because \(e^{mx}\) alone gives only one independent solution. Complex roots give oscillation with growth or decay set by \(\alpha\). "
    r"For higher orders, a root repeated \(k\) times contributes \((C_1 + C_2x + \dots + C_kx^{k-1})e^{mx}\).")),
FIGS,
sec("3. Independence and the Wronskian",
  p(r"Two solutions form a valid general solution only if they are linearly independent. The test is the Wronskian:"),
  eq(r"W = \begin{vmatrix}y_1 & y_2\\ y_1' & y_2'\end{vmatrix} = y_1y_2' - y_1'y_2 \ne 0"),
  p(r"For example \(W(e^{x}, xe^{x}) = e^{2x} \ne 0\), which confirms the repeated-root case. The Wronskian also appears in variation of parameters (Module 7).")),
sec("4. Initial value problems",
  p(r"With \(y(0)\) and \(y'(0)\) given, write \(y\) and \(y'\), substitute \(x = 0\), and solve the two equations for \(C_1, C_2\).")),
tip("Key ideas", "\\(y = e^{mx}\\) ⇒ \\(am^2 + bm + c = 0\\).", "Repeated root ⇒ multiply by \\(x\\).", "Complex roots ⇒ \\(e^{\\alpha x}(\\cos, \\sin)\\)."),
trap("Writing \\(e^{\\beta x}\\) instead of \\(\\cos\\beta x\\), \\(\\sin\\beta x\\) for complex roots.", "Forgetting to differentiate the product \\(xe^{mx}\\) when applying \\(y'(0)\\)."),
ex("IVP", r"Solve \(y'' - 4y' + 13y = 0\), \(y(0) = 1\), \(y'(0) = 0\).",
   [r"m^2 - 4m + 13 = 0 &\;\Rightarrow\; m = 2 \pm 3j", r"y &= e^{2x}(C_1\cos3x + C_2\sin3x),\quad C_1 = 1", r"y'(0) &= 2C_1 + 3C_2 = 0 \;\Rightarrow\; C_2 = -\tfrac23"],
   r"\(y = e^{2x}\left(\cos3x - \tfrac23\sin3x\right)\)."),
ex("repeated root", r"Solve \(y'' + 6y' + 9y = 0\).", [r"(m + 3)^2 = 0 &\;\Rightarrow\; m = -3,\ -3"], r"\(y = (C_1 + C_2x)e^{-3x}\)."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"A forced equation \(ay'' + by' + cy = g(x)\) has a solution made of two parts: the natural response and a response that follows the input."),
sec("1. Structure of the solution",
  eq(r"y = y_c + y_p"),
  where(("y_c", "complementary solution: the general solution of the homogeneous equation (Module 6), with the constants"),
        ("y_p", "any one particular solution of the full equation, with no constants")),
  p(r"Apply the initial conditions to the <i>sum</i>, never to \(y_c\) alone.")),
sec("2. Undetermined coefficients",
  p(r"When \(g(x)\) is a polynomial, exponential, sine/cosine, or a product of these, guess \(y_p\) of the same form with unknown coefficients, "
    r"substitute, and match coefficients."),
  tbl(["\\(g(x)\\)", "Trial \\(y_p\\)"],
      [r"constant \(g\)", r"\(A\)"], [r"polynomial of degree \(n\)", r"\(A_nx^n + \dots + A_0\)"], [r"\(e^{kx}\)", r"\(Ae^{kx}\)"],
      [r"\(\cos\omega x\) or \(\sin\omega x\)", r"\(A\cos\omega x + B\sin\omega x\)"], [r"\(x^ne^{kx}\)", r"\((A_nx^n + \dots + A_0)e^{kx}\)"]),
  p(r"Two shortcuts come straight from substituting the trial. For a constant input \(g\), \(y_p = A\) gives \(cA = g\); for \(e^{kx}\), "
    r"each derivative brings down \(k\):"),
  eq(r"y_p = \frac gc,\qquad y_p = \frac{e^{kx}}{ak^2 + bk + c}\quad(ak^2 + bk + c \ne 0)")),
FIGS,
sec("3. The resonance (duplication) rule",
  p(r"If any term of the trial already solves the homogeneous equation — that is, the denominator \(ak^2 + bk + c\) is zero — "
    r"the trial gives \(0 = g\) and fails. <b>Multiply the trial by \(x\)</b>, or by \(x^2\) if the matching root is repeated. "
    r"In vibrations this is resonance: forcing at the natural frequency makes the amplitude grow like \(x\).")),
sec("4. Variation of parameters",
  p(r"For any \(g(x)\) (such as \(\tan x\) or \(1/x\)), with \(y_c = C_1y_1 + C_2y_2\), the equation in the form \(y'' + py' + qy = g\) has"),
  eq(r"y_p = -y_1\int\frac{y_2\,g}{W}\,dx + y_2\int\frac{y_1\,g}{W}\,dx"),
  p(r"where \(W = y_1y_2' - y_1'y_2\). Divide by \(a\) first so that \(g\) is the right side of the normalised equation.")),
tip("Key ideas", "\\(y = y_c + y_p\\); constants only in \\(y_c\\), fixed after adding.", "Trial duplicates \\(y_c\\)? Multiply by \\(x\\).",
    "Variation of parameters works for any \\(g\\)."),
trap("Using \\(A\\cos\\omega x\\) alone for \\(\\cos\\omega x\\) forcing — the sine term is needed when \\(b \\ne 0\\).",
     "Applying initial conditions before adding \\(y_p\\)."),
ex("undetermined coefficients", r"Solve \(y'' - 3y' + 2y = 4e^{3x}\).",
   [r"m = 1, 2:\quad y_c &= C_1e^{x} + C_2e^{2x}", r"y_p &= \frac{4e^{3x}}{9 - 9 + 2} = 2e^{3x}"], r"\(y = C_1e^{x} + C_2e^{2x} + 2e^{3x}\)."),
ex("resonance", r"Find \(y_p\) for \(y'' - y = e^{x}\).",
   [r"ak^2 + bk + c = 1 - 1 = 0 &\;\Rightarrow\; y_p = Axe^{x}", r"y_p'' - y_p = 2Ae^{x} = e^{x} &\;\Rightarrow\; A = \tfrac12"], r"\(y_p = \tfrac12xe^{x}\)."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"A mass on a spring and a series RLC circuit obey the same second-order equation. Solving one solves the other, and the "
  r"root cases of Module 6 become the three kinds of physical behaviour."),
sec("1. The spring–mass equation",
  p(r"Newton's second law with a spring force \(-ky\), a damping force \(-cy'\) and an applied force \(F(t)\) gives"),
  eq(r"my'' + cy' + ky = F(t)"),
  where(("m", "mass (kg); in English units \\(m = W/g\\) slugs"), ("c", "damping coefficient (N·s/m)"), ("k", "spring constant (N/m), from a static stretch \\(k = mg/\\delta\\)"))),
sec("2. Free undamped motion",
  p(r"With \(c = 0\) and \(F = 0\), \(y = A\cos\omega t + B\sin\omega t\), a pure oscillation at the natural frequency:"),
  eq(r"\omega = \sqrt{\frac km},\qquad T = \frac{2\pi}{\omega},\qquad f = \frac{\omega}{2\pi}"),
  p(r"The amplitude is \(\sqrt{A^2 + B^2}\). A stiffer spring raises \(\omega\); a heavier mass lowers it.")),
FIGS,
sec("3. Damped motion",
  p(r"The characteristic equation \(mr^2 + cr + k = 0\) has discriminant \(c^2 - 4mk\). The boundary case defines the critical damping"),
  eq(r"c_c = 2\sqrt{km}"),
  tbl(["Case", "Condition", "Motion"],
      ["overdamped", r"\(c > c_c\)", "two decaying exponentials, no oscillation"],
      ["critically damped", r"\(c = c_c\)", "fastest return without overshoot"],
      ["underdamped", r"\(c < c_c\)", "oscillation inside a decaying envelope"]),
  p(r"In the underdamped case the oscillation is slower than the natural frequency:"),
  eq(r"\omega_d = \sqrt{\omega^2 - \left(\frac{c}{2m}\right)^2},\qquad y = e^{-ct/2m}\left(A\cos\omega_dt + B\sin\omega_dt\right)")),
sec("4. The series RLC circuit",
  p(r"Kirchhoff's voltage law around an inductor, resistor and capacitor gives, in terms of the charge \(q\),"),
  eq(r"Lq'' + Rq' + \frac qC = E(t)"),
  p(r"This is the spring equation with \(m \to L\), \(c \to R\), \(k \to 1/C\). So \(\omega_0 = 1/\sqrt{LC}\), the critical resistance is "
    r"\(R_c = 2\sqrt{L/C}\), and the current is \(i = q'\).")),
tip("Key ideas", "\\(\\omega = \\sqrt{k/m}\\), \\(T = 2\\pi/\\omega\\).", "Compare \\(c\\) with \\(c_c = 2\\sqrt{km}\\) to classify damping.", "RLC: \\(L\\leftrightarrow m\\), \\(R\\leftrightarrow c\\), \\(1/C\\leftrightarrow k\\)."),
trap("Using weight in place of mass in English units.", "Quoting \\(\\omega\\) (rad/s) when the question asks for \\(f\\) (Hz)."),
ex("spring", r"A 2 kg mass stretches a spring 0.49 m. Find \(\omega\) and the period.",
   [r"k &= \frac{mg}{\delta} = \frac{2(9.8)}{0.49} = 40\ \mathrm{N/m}", r"\omega &= \sqrt{40/2} = 4.47\ \mathrm{rad/s},\qquad T = \frac{2\pi}{4.47} = 1.40\ \mathrm s"], r"\(\omega = 4.47\) rad/s, \(T = 1.40\) s."),
ex("RLC damping", r"\(L = 1\) H, \(C = 0.04\) F. What \(R\) gives critical damping?",
   [r"R_c &= 2\sqrt{L/C} = 2\sqrt{25} = 10\ \Omega"], r"\(R = 10\ \Omega\); smaller \(R\) oscillates."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"The Laplace transform changes a linear DE in \(t\) into an algebraic equation in \(s\). Initial conditions enter automatically, "
  r"and discontinuous inputs such as switches are easy to handle."),
sec("1. Definition",
  eq(r"\mathcal L\{f(t)\} = F(s) = \int_0^\infty e^{-st}f(t)\,dt"),
  p(r"The integral converges for \(s\) larger than the growth rate of \(f\). The transform is linear: \(\mathcal L\{af + bg\} = aF + bG\).")),
sec("2. The basic table",
  tbl(["\\(f(t)\\)", "\\(F(s)\\)", "\\(f(t)\\)", "\\(F(s)\\)"],
      [r"\(1\)", r"\(\dfrac1s\)", r"\(\sin bt\)", r"\(\dfrac{b}{s^2 + b^2}\)"],
      [r"\(t^n\)", r"\(\dfrac{n!}{s^{n+1}}\)", r"\(\cos bt\)", r"\(\dfrac{s}{s^2 + b^2}\)"],
      [r"\(e^{at}\)", r"\(\dfrac{1}{s - a}\)", r"\(\sinh bt\)", r"\(\dfrac{b}{s^2 - b^2}\)"]),
  p(r"Each entry comes from the definition; for example \(\int_0^\infty e^{-st}e^{at}dt = \dfrac{1}{s - a}\) for \(s > a\).")),
FIGS,
sec("3. Properties",
  tbl(["Property", "Rule"],
      ["First shift", r"\(\mathcal L\{e^{at}f(t)\} = F(s - a)\)"],
      ["Multiply by \\(t\\)", r"\(\mathcal L\{t\,f(t)\} = -F'(s)\)"],
      ["Derivative", r"\(\mathcal L\{y'\} = sY - y_0\)"],
      ["Second derivative", r"\(\mathcal L\{y''\} = s^2Y - sy_0 - y_0'\)"],
      ["Step (second shift)", r"\(\mathcal L\{f(t - a)u(t - a)\} = e^{-as}F(s)\)"]),
  p(r"The derivative rule is why Laplace transforms solve IVPs: \(y_0 = y(0)\) and \(y_0' = y'(0)\) appear inside the transformed equation. "
    r"The step rule handles inputs that switch on at \(t = a\): delay the function and multiply its transform by \(e^{-as}\).")),
tip("Key ideas", "Use the table plus linearity first.", "\\(e^{at}\\) in time ⇒ replace \\(s\\) by \\(s - a\\).", "Derivatives bring in the initial values."),
trap("Writing \\(\\mathcal L\\{t^n\\} = n!/s^n\\) — the power is \\(n + 1\\).", "Transforming a product as the product of transforms; it is not."),
ex("shift", r"Find \(\mathcal L\{e^{-2t}\cos3t\}\).", [r"\mathcal L\{\cos3t\} = \frac{s}{s^2 + 9} &\;\Rightarrow\; F(s + 2) = \frac{s + 2}{(s + 2)^2 + 9}"], r"\(\dfrac{s + 2}{s^2 + 4s + 13}\)."),
ex("t·f rule", r"Find \(\mathcal L\{t\sin t\}\).", [r"-\frac{d}{ds}\left(\frac{1}{s^2 + 1}\right) &= \frac{2s}{(s^2 + 1)^2}"], r"\(\dfrac{2s}{(s^2 + 1)^2}\)."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
p(r"To finish a Laplace solution, the transform \(Y(s)\) must be turned back into \(y(t)\). Almost every inverse is a table entry "
  r"after one of three algebraic moves: completing the square, partial fractions, or recognising a product as a convolution."),
sec("1. Reading the table backwards",
  eq(r"\mathcal L^{-1}\left\{\frac{1}{s - a}\right\} = e^{at},\qquad \mathcal L^{-1}\left\{\frac{1}{(s - a)^2}\right\} = te^{at},\qquad \mathcal L^{-1}\left\{\frac{n!}{s^{n+1}}\right\} = t^n"),
  p(r"A repeated pole gives the factor \(t\): \(1/s^2 \to t\), shifted by \(a\) to \(1/(s - a)^2 \to te^{at}\).")),
sec("2. Completing the square",
  p(r"An irreducible quadratic \(s^2 + bs + c\) is rewritten as \((s - a)^2 + \beta^2\); the first shift then gives damped sines and cosines:"),
  eq(r"\frac{s - a}{(s - a)^2 + b^2} \to e^{at}\cos bt,\qquad \frac{b}{(s - a)^2 + b^2} \to e^{at}\sin bt"),
  p(r"Adjust the numerator to match: \(\dfrac{s + 4}{(s + 2)^2 + 9} = \dfrac{s + 2}{(s + 2)^2 + 9} + \dfrac23\cdot\dfrac{3}{(s + 2)^2 + 9}\).")),
FIGS,
sec("3. Partial fractions",
  p(r"For distinct real poles, split and invert term by term. Two poles give a ready-made formula:"),
  eq(r"\frac{1}{(s - a)(s - b)} = \frac{1}{a - b}\left(\frac{1}{s - a} - \frac{1}{s - b}\right) \to \frac{e^{at} - e^{bt}}{a - b}"),
  p(r"The cover-up rule finds each coefficient: cover the factor \((s - a)\) and evaluate the rest at \(s = a\).")),
sec("4. Convolution",
  p(r"A product of transforms is the transform of a convolution:"),
  eq(r"F(s)\,G(s) \to (f * g)(t) = \int_0^t f(\tau)\,g(t - \tau)\,d\tau"),
  p(r"Use it when partial fractions are awkward, or when the input is left as a general \(g(t)\).")),
sec("5. Solving an IVP",
  ol(r"Transform the DE, substituting the initial values.", r"Solve the algebraic equation for \(Y(s)\).", r"Invert \(Y(s)\) with the table, completing the square or partial fractions.")),
tip("Key ideas", "Repeated pole ⇒ factor \\(t\\).", "Quadratic denominator ⇒ complete the square ⇒ \\(e^{at}\\cos, \\sin\\).", "Product of transforms ⇒ convolution."),
trap("Inverting \\(\\frac{s + 4}{(s + 2)^2 + 9}\\) as \\(e^{-2t}\\cos3t\\) without fixing the numerator.", "Sign of \\(a\\): \\((s + 2)\\) means \\(a = -2\\)."),
ex("IVP by Laplace", r"Solve \(y'' + 3y' + 2y = 0\), \(y(0) = 1\), \(y'(0) = 0\).",
   [r"s^2Y - s + 3(sY - 1) + 2Y &= 0 \;\Rightarrow\; Y = \frac{s + 3}{(s + 1)(s + 2)}", r"Y &= \frac{2}{s + 1} - \frac{1}{s + 2}"], r"\(y = 2e^{-t} - e^{-2t}\)."),
ex("convolution", r"Find \(\mathcal L^{-1}\left\{\dfrac{1}{s^2(s - 1)}\right\}\).",
   [r"\frac1{s^2}\cdot\frac{1}{s - 1} &\to \int_0^t \tau\,e^{t - \tau}\,d\tau = e^{t} - t - 1"], r"\(e^{t} - t - 1\)."),
)

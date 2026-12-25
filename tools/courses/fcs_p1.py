from fcs_core import *

# ---------------------------------------------------------------- M1
c.module(1, "Introduction to control and LTI systems", "Intro & Laplace", "Nise Ch. 1, 2.1 to 2.3", r"""
Name the parts of a control system and compare open loop with closed loop
State the three goals of a design: transient response, stability and steady-state error
Use the Laplace transform and partial fractions to solve a linear differential equation
Turn a differential equation into a transfer function, and use the final value theorem
""", r"""
Laplace transform :: F(s)=\int_{0^-}^{\infty}f(t)e^{-st}\,dt
Pairs: impulse, step, ramp, parabola :: \delta(t)\to1,\qquad u(t)\to\frac1s,\qquad tu(t)\to\frac{1}{s^2},\qquad\tfrac12t^2u(t)\to\frac1{s^3}
Pairs: exponential and power :: e^{-at}u(t)\to\frac{1}{s+a},\qquad t^ne^{-at}u(t)\to\frac{n!}{(s+a)^{n+1}}
Pairs: sine and cosine :: \sin\omega t\,u(t)\to\frac{\omega}{s^2+\omega^2},\qquad\cos\omega t\,u(t)\to\frac{s}{s^2+\omega^2}
Pairs: damped sine and cosine :: e^{-at}\sin\omega t\to\frac{\omega}{(s+a)^2+\omega^2},\qquad e^{-at}\cos\omega t\to\frac{s+a}{(s+a)^2+\omega^2}
Derivatives :: \mathcal L\left\{\frac{df}{dt}\right\}=sF(s)-f(0^-),\qquad\mathcal L\left\{\frac{d^2f}{dt^2}\right\}=s^2F(s)-sf(0^-)-f'(0^-)
Integral and delay :: \mathcal L\left\{\int_0^tf\,d\tau\right\}=\frac{F(s)}{s},\qquad\mathcal L\{f(t-T)u(t-T)\}=e^{-sT}F(s)
Final and initial value :: f(\infty)=\lim_{s\to0}sF(s),\qquad f(0^+)=\lim_{s\to\infty}sF(s)
Partial fractions, distinct roots :: F(s)=\sum\frac{K_i}{s+p_i},\qquad K_i=(s+p_i)F(s)\Big|_{s=-p_i}
Partial fractions, repeated root :: \frac{N(s)}{(s+p)^2}:\quad K_1=\left[(s+p)^2F\right]_{s=-p},\quad K_2=\frac{d}{ds}\left[(s+p)^2F\right]_{s=-p}
Transfer function :: G(s)=\frac{C(s)}{R(s)}\ \text{(zero initial conditions)}
Dc gain :: G(0)=\lim_{s\to0}G(s)
Closed loop, unity feedback :: T(s)=\frac{G(s)}{1+G(s)},\qquad E(s)=\frac{R(s)}{1+G(s)}
""", r"""
A control system makes an output follow what we want: a thermostat holds a temperature, cruise control holds a speed, a drone holds its attitude. This module covers the vocabulary and the one mathematical tool behind the whole course, the Laplace transform.

# 1.1 What a control system is
A control system takes a wanted value (the **reference** or input) and drives a **plant** (the thing being controlled) so that the output follows it.
We use control systems for four reasons: to amplify power, to control from a distance, to change the form of an input (such as temperature to voltage), and to cancel disturbances.
| | Open loop | Closed loop (feedback)
| Uses the output? | no | yes: it measures the output and compares
| Example | toaster with a timer | air conditioner with a thermostat
| Disturbances | not corrected | corrected
| Cost and complexity | low | higher
| Can become unstable? | not because of feedback | yes, if badly designed
!loop | A closed-loop system. The sensor sends the output back to be compared with the input. | 600
- **Summing junction**: subtracts the feedback from the input and gives the **actuating signal** (the error, when the feedback is unity).
- **Controller**: decides how hard to push.
- **Actuator and plant**: a motor and its load, for example.
- **Sensor** (transducer): measures the output.
- **Disturbance**: an unwanted input, such as wind.

# 1.2 The three design goals
1. **Transient response**: how fast and how smoothly it moves to the new value (module 5).
2. **Stability**: the natural response must die out. An unstable system is useless, so this comes first (module 6).
3. **Steady-state error**: how close the final value is to the wanted one (module 7).
!goals | Transient response and steady-state error of a step response. | 460
The total response has two parts: the **natural** response, set by the system itself, and the **forced** response, set by the input.

# 1.3 Linear time-invariant systems
This course uses systems that are **linear** (superposition holds) and **time-invariant** (constant coefficients). Such a system is described by a differential equation with constant coefficients. Real systems saturate and have friction and dead zones; near one operating point we replace them with a straight-line model (**linearization**).

# 1.4 The Laplace transform
The Laplace transform turns calculus into algebra. A derivative becomes a multiplication by s.
@Laplace transform
@Pairs: impulse, step, ramp, parabola
@Pairs: exponential and power
@Pairs: sine and cosine
@Pairs: damped sine and cosine
@Derivatives
@Integral and delay
The final value theorem gives the steady state without inverting. Use it only when the response really settles: all poles of \(sF(s)\) must lie in the left half plane.
@Final and initial value

# 1.5 Going back: partial fractions
Split F(s) into simple terms that appear in the table.
@Partial fractions, distinct roots
ex: distinct real roots
Find f(t) for F(s) = 6/[(s + 2)(s + 5)].
$ K_1&=\frac{6}{s+5}\bigg|_{s=-2}=2,\qquad K_2=\frac{6}{s+2}\bigg|_{s=-5}=-2
ans: \(f(t)=(2e^{-2t}-2e^{-5t})u(t)\)
@Partial fractions, repeated root
ex: repeated root
Find f(t) for F(s) = 18/[s(s + 3)²].
$ A&=\frac{18}{(s+3)^2}\bigg|_{s=0}=2
$ K_1&=\frac{18}{s}\bigg|_{s=-3}=-6
$ K_2&=\frac{d}{ds}\left(\frac{18}{s}\right)\bigg|_{s=-3}=-\frac{18}{s^2}\bigg|_{s=-3}=-2
ans: \(f(t)=(2-6te^{-3t}-2e^{-3t})u(t)\). Check: f(0) = 0.
For **complex roots**, complete the square and match the damped sine and cosine.
ex: complex roots
Find f(t) for F(s) = 20/[s(s² + 4s + 20)].
$ F(s)&=\frac1s-\frac{s+4}{s^2+4s+20}
$ &=\frac1s-\frac{(s+2)+0.5(4)}{(s+2)^2+4^2}
ans: \(f(t)=1-e^{-2t}(\cos4t+0.5\sin4t)\)

# 1.6 The transfer function
With zero initial conditions, transform both sides of the differential equation and divide output by input.
@Transfer function
where: C(s) = transform of the output ; R(s) = transform of the input
@Dc gain
The denominator set to zero is the **characteristic equation**. Its roots, the **poles**, decide the natural response.
ex: from equation to response
dc/dt + 4c = 8r. Find G(s) and the unit step response.
$ G(s)&=\frac{8}{s+4}
$ C(s)&=\frac{8}{s(s+4)}=\frac2s-\frac{2}{s+4}
ans: \(c(t)=2(1-e^{-4t})\). The dc gain is 8/4 = 2.
Adding feedback changes the transfer function. The derivation is in module 3.
@Closed loop, unity feedback
ex: what feedback does
G(s) = 12/(s + 3) is placed in a unity feedback loop. Compare the poles and the dc gains.
$ T(s)&=\frac{12}{s+3+12}=\frac{12}{s+15}
ans: the pole moves from −3 to −15, so it is five times faster. The dc gain changes from 4 to 0.8.

tip: Key ideas
- Feedback corrects errors and disturbances, but it can cause instability.
- Stability first, then transient response, then steady-state error.
- In the s domain a derivative is a multiplication by s.
- The transfer function assumes zero initial conditions.

trap:
- Using the final value theorem on an unstable or oscillating system.
- Losing the \(1/s\) of the step input before inverting.
- Forgetting the initial conditions in the derivative formula.
- Writing the pole of \(1/(s+3)\) as +3. It is −3.
""", r"""
What makes a control system closed loop? :: The output is measured and compared with the input :: It has an actuator :: It runs on electricity :: It has a timer :: The feedback path closes the loop.
Which is an open-loop system? :: A toaster with a timer :: A refrigerator with a thermostat :: Cruise control :: An autopilot :: The toaster never checks how brown the bread is.
Which design goal must be met before the others have any meaning? :: Stability :: Small steady-state error :: Fast rise time :: Low cost :: An unstable output grows without limit.
The transfer function is defined with :: zero initial conditions :: a unit step input :: zero input :: a constant output :: Only then is output over input a property of the system alone.
The roots of the denominator of a transfer function are its :: poles :: zeros :: gains :: residues :: They are also the roots of the characteristic equation.
Which part of the response depends on the poles of the system? :: The natural response :: The forced response :: The reference input :: The disturbance :: Each pole adds a term such as \(e^{-at}\) to the natural response.
Which device compares the reference with the feedback signal? :: The summing junction :: The actuator :: The plant :: The sensor :: Its output is the error or actuating signal.
When can the final value theorem be used? :: When all poles of \(sF(s)\) are in the left half plane :: For any F(s) :: Only for sinusoids :: Only when \(F(0)=0\) :: If the signal never settles, the theorem gives a false number.
An unwanted signal such as a gust of wind on an antenna is called :: a disturbance :: an actuating signal :: a reference :: a feedback signal :: Closed-loop systems can reduce its effect.
Replacing a nonlinear system by a straight-line model near an operating point is called :: linearization :: normalization :: compensation :: discretization :: It is accurate only for small changes.
The Laplace transform of \(f(t-T)u(t-T)\) is :: \(e^{-sT}F(s)\) :: \(e^{sT}F(s)\) :: \(F(s-T)\) :: \(F(s)/T\) :: A delay in time is an exponential factor in s.
Which is a disadvantage of closed-loop control? :: It is more complex and can become unstable :: It cannot correct disturbances :: It has no sensor :: It cannot follow an input :: The extra parts cost more, and too much gain can cause oscillation.
""")

@c.t(1)
def lt(r):
    a, w, A = r.randint(1, 9), r.randint(2, 9), r.randint(1, 6); k = r.choice([0, 1, 2, 3]); q = [(r"‹A›e^{-‹a›t}\sin‹w›t", (A * w, f"(s+{a})^2+{w*w}"), (f"{sci(A)}(s+{a})" if A > 1 else f"s+{a}", f"(s+{a})^2+{w*w}"), (A, f"(s+{a})^2+{w*w}"), (A * w, f"(s-{a})^2+{w*w}")),
        (r"‹A›e^{-‹a›t}\cos‹w›t", (f"{sci(A)}(s+{a})" if A > 1 else f"s+{a}", f"(s+{a})^2+{w*w}"), (A * w, f"(s+{a})^2+{w*w}"), ((sci(A) if A > 1 else "") + "s", f"(s+{a})^2+{w*w}"), (f"{sci(A)}(s-{a})" if A > 1 else f"s-{a}", f"(s-{a})^2+{w*w}")),
        (r"‹A›t\,e^{-‹a›t}", (A, f"(s+{a})^2"), (A, f"s+{a}"), (A, f"(s-{a})^2"), (A, f"s^2+{a}")), (r"‹A›(1-e^{-‹a›t})", (A * a, f"s(s+{a})"), (A, f"s(s+{a})") if a > 1 else (2 * A, f"s(s+{a})"), (A * a, f"s+{a}"), (A * a, f"s(s-{a})"))][k]
    f = lambda x: L(r"\frac{" + (sci(x[0])) + "}{" + x[1] + "}")
    return Mc("Find the Laplace transform of \\(" + q[0] + "\\) for \\(t\\ge0\\).", [f(x) for x in q[1:]], ["The sine pair with \\(\\omega=‹w›\\), with s replaced by \\(s+‹a›\\). The numerator is \\(‹A›\\times‹w›=‹A*w›\\).", "The cosine pair with s replaced by \\(s+‹a›\\) everywhere, also in the numerator.", "The ramp pair \\(1/s^2\\) with s replaced by \\(s+‹a›\\).", "\\(\\frac{‹A›}{s}-\\frac{‹A›}{s+‹a›}=\\frac{‹A*a›}{s(s+‹a›)}\\)."][k])
@c.t(1)
def pf(r):
    a, b = sorted(r.sample(range(1, 9), 2)); N0 = r.randint(1, 5) * (b - a); K = N0 // (b - a); f = lambda x, p, y, q: L(f"{sci(x) if x != 1 else ''}e^{{-{p}t}}{'+' if y > 0 else '-'}{sci(abs(y)) if abs(y) != 1 else ''}e^{{-{q}t}}")
    return Mc(r"Find \(f(t)\) for \(F(s)=\frac{‹N0›}{(s+‹a›)(s+‹b›)}\), \(t\ge0\).", [f(K, a, -K, b), f(K, b, -K, a), f(K, a, K, b), f(N0, a, -N0, b) if N0 != K else f(2 * K, a, -2 * K, b), f(K * 2, a, -K, b)], r"\(K_1=\frac{‹N0›}{-‹a›+‹b›}=‹K›\). \(K_2=\frac{‹N0›}{-‹b›+‹a›}=-‹K›\). Each pole at \(-p\) gives \(e^{-pt}\).")
@c.t(1)
def resid(r):
    z, a, b = r.randint(1, 9), *r.sample(range(1, 10), 2); K = r.randint(1, 5); w = r.choice(["0", "a"]); v = K * z / (a * b) if w == "0" else K * (z - a) / (-a * (b - a))
    if v == 0: return resid(r)
    return N(r"In the partial fractions of \(\frac{‹K›(s+‹z›)}{s(s+‹a›)(s+‹b›)}\), find the residue at the pole \(s=‹'0' if w=='0' else '-'+str(a)›\).", v, [-v, K * (z - b) / (-b * (a - b)) if z != b else 2 * v, K * z, K * z / (a + b), v / 2], "", (r"Cover up s and set \(s=0\). \(K=\frac{‹K›(‹z›)}{(‹a›)(‹b›)}=\)‹ANS›." if w == "0" else r"Cover up \((s+‹a›)\) and set \(s=-‹a›\). \(K=\frac{‹K›(‹z-a›)}{(-‹a›)(‹b-a›)}=\)‹ANS›."))
@c.t(1)
def fvt(r):
    K, a, b, A = r.randint(2, 40), r.randint(1, 9), r.randint(1, 9), r.choice([1, 1, 2, 5]); v = K * A / (a * b)
    return N(r"\(G(s)=\frac{‹K›}{(s+‹a›)(s+‹b›)}\) gets a step of size ‹A›. Find the final value of the output.", v, [K * A, K * A / (a + b), 0, v * 2, A], "", r"\(c(\infty)=\lim_{s\to0}s\cdot\frac{‹A›}{s}G(s)=\frac{‹A›(‹K›)}{(‹a›)(‹b›)}=\)‹ANS›.")
@c.t(1)
def ode(r):
    a, b, d, e = r.randint(1, 9), r.randint(1, 20), r.randint(1, 9), r.randint(0, 9)
    n = [d, e] if e else [d]; D = [1, a, b]; f = lambda x, y: L(tf(x, y)); rh = (rf"{sci(d) if d>1 else ''}\frac{{dr}}{{dt}}+{e}r" if e else f"{sci(d) if d>1 else ''}r")
    return Mc(r"Find \(C(s)/R(s)\) for \(\frac{d^2c}{dt^2}+‹a›\frac{dc}{dt}+‹b›c=‹rh›\) with zero initial conditions.", [f(n, D), f(D, n), f(n, [1, -a, -b]), f(n, [a, b]), f(n, [1, b, a]) if a != b else f(n, [1, a + 1, b])], r"Each derivative becomes a factor of s. \((‹poly(D)›)C(s)=(‹poly(n)›)R(s)\).")
@c.t(1)
def step1(r):
    K, a, t = r.randint(1, 30), r.choice([.5, 1, 2, 4, 5, 10]), r.choice([.1, .2, .5, 1, 2])
    if a * t > 4: t = .2
    v = K / a * (1 - math.exp(-a * t))
    return N(r"\(G(s)=\frac{‹K›}{s+‹a›}\) gets a unit step. Find \(c(t)\) at \(t=‹t›\) s.", v, [K * (1 - math.exp(-a * t)) if a != 1 else K, K / a, K / a * math.exp(-a * t), K * math.exp(-a * t) if a != 1 else 2 * v, v / 2], "", r"\(c(t)=\frac{‹K›}{‹a›}(1-e^{-‹a›t})\). \(c(‹t›)=‹K/a›(1-‹math.exp(-a*t)›)=\)‹ANS›.")
@c.t(1)
def dinit(r):
    a, b, y0, v0 = r.randint(1, 9), r.randint(1, 9), ri(r, -4, 5), ri(r, -4, 5); m = v0 + a * y0; f = lambda p, q: L(r"\frac{" + poly([p, q]) + "}{" + poly([1, a, b]) + "}")
    if m == 0 or m == v0: return dinit(r)
    return Mc(r"\(\ddot y+‹a›\dot y+‹b›y=0\) with \(y(0)=‹y0›\) and \(\dot y(0)=‹v0›\). Find \(Y(s)\).", [f(y0, m), f(y0, v0), f(v0, y0) if v0 != y0 else f(y0, -m), f(-y0, -m), f(y0, m + b)], r"\(s^2Y-(‹y0›)s-(‹v0›)+‹a›(sY-(‹y0›))+‹b›Y=0\). Collect the terms: \((‹poly([1,a,b])›)Y=‹poly([y0,m])›\).")
@c.t(1)
def clp(r):
    K, a = r.randint(2, 40), r.randint(1, 10); w = r.choice([0, 1]); v = [-(a + K), K / (a + K)][w]
    return N(r"\(G(s)=\frac{‹K›}{s+‹a›}\) is in a unity negative feedback loop. Find the ‹['closed-loop pole','closed-loop dc gain'][w]›.", v, [[-a, a + K, -K, K - a if K != a else -2 * a], [K / a, a / (a + K), 1, K / abs(a - K) if a != K else 2]][w], "", r"\(T(s)=\frac{G}{1+G}=\frac{‹K›}{s+‹a+K›}\). " + [r"The pole is at \(s=\)‹ANS›.", r"\(T(0)=\frac{‹K›}{‹a+K›}=\)‹ANS›."][w])
@c.t(1)
def ivt(r):
    a, b, p, q = r.randint(1, 9), r.randint(1, 30), r.randint(1, 9), r.randint(1, 20); w = r.random() < .5; v = a if w else b / q
    return N(r"\(F(s)=\frac{‹poly([a,b])›}{s^2+‹p›s+‹q›}\). Find \(f(0^+)\)." if w else r"\(F(s)=\frac{‹poly([a,b])›}{s(s^2+‹p›s+‹q›)}\). Find the final value \(f(\infty)\).", v, [b, b / q, 0, a / p] if w else [a, b, 0, a / p, b / p], "", r"\(f(0^+)=\lim_{s\to\infty}sF(s)\). The highest powers give \(\frac{‹a›s^2}{s^2}=\)‹ANS›." if w else r"\(f(\infty)=\lim_{s\to0}sF(s)=\frac{‹b›}{‹q›}=\)‹ANS›.")
@c.t(1)
def oscf(r):
    s, w = r.randint(1, 8), r.randint(2, 12); k = r.random() < .5; v = w if k else 1 / s; b, d = 2 * s, s * s + w * w
    return N(r"The natural response of \(\frac{‹r.randint(1,50)›}{s^2+‹b›s+‹d›}\) is a decaying oscillation. Find its ‹'frequency' if k else 'time constant of decay'›.", v, [math.sqrt(d), b, s, d / b] if k else [1 / b, 1 / w if w != s else 2 * v, s if s > 1 else .3, 1 / math.sqrt(d)], "rad/s" if k else "s", r"Complete the square: \((s+‹s›)^2+‹w›^2\). " + (r"The frequency is ‹ANS›." if k else r"The envelope is \(e^{-‹s›t}\). \(\tau=\frac{1}{‹s›}=\)‹ANS›."))

# ---------------------------------------------------------------- M2
c.module(2, "System modeling: electrical and mechanical transfer functions", "Modeling", "Nise Ch. 2", r"""
Write transfer functions of passive circuits with impedances, mesh and node equations
Find the transfer function of inverting and noninverting op-amp circuits
Model translational and rotational mechanical systems, including gears
Find the electric circuit that is analogous to a mechanical system, and model a dc motor
""", r"""
Impedances :: Z_R=R,\qquad Z_L=Ls,\qquad Z_C=\frac{1}{Cs}
Series RLC, output across C :: \frac{V_C(s)}{V(s)}=\frac{1/LC}{s^2+\dfrac RLs+\dfrac1{LC}}
RC low-pass and high-pass :: \frac{V_C}{V}=\frac{1/RC}{s+1/RC},\qquad\frac{V_R}{V}=\frac{s}{s+1/RC}
Inverting op-amp :: \frac{V_o(s)}{V_i(s)}=-\frac{Z_2(s)}{Z_1(s)}
Noninverting op-amp :: \frac{V_o(s)}{V_i(s)}=\frac{Z_1(s)+Z_2(s)}{Z_1(s)}
Translational elements :: F=Kx,\qquad F=f_v\frac{dx}{dt},\qquad F=M\frac{d^2x}{dt^2}
Mass, spring and damper :: \frac{X(s)}{F(s)}=\frac{1}{Ms^2+f_vs+K}
Rotational elements :: T=K\theta,\qquad T=D\frac{d\theta}{dt},\qquad T=J\frac{d^2\theta}{dt^2}
Inertia, spring and damper :: \frac{\theta(s)}{T(s)}=\frac{1}{Js^2+Ds+K}
Gears :: \frac{\theta_2}{\theta_1}=\frac{N_1}{N_2},\qquad\frac{T_2}{T_1}=\frac{N_2}{N_1}
Reflecting through gears :: Z_{at\ dest}=Z_{at\ source}\left(\frac{N_{dest}}{N_{source}}\right)^2
Dc motor equations :: v_b=K_b\,\omega_m,\qquad T_m=K_t\,i_a
Dc motor transfer function :: \frac{\theta_m(s)}{E_a(s)}=\frac{K_t/(R_aJ_m)}{s\left[s+\dfrac{1}{J_m}\left(D_m+\dfrac{K_tK_b}{R_a}\right)\right]}
Motor constants from the torque-speed curve :: \frac{K_t}{R_a}=\frac{T_{stall}}{e_a},\qquad K_b=\frac{e_a}{\omega_{no-load}}
Load seen by the motor :: J_m=J_a+J_L\left(\frac{N_1}{N_2}\right)^2,\qquad D_m=D_a+D_L\left(\frac{N_1}{N_2}\right)^2
""", r"""
Before you can control something you need its equation. The good news: circuits, masses, shafts and motors all give the **same kind** of equation, so one method covers them all.

# 2.1 Electrical networks
Replace every element by its impedance and use ordinary circuit rules in s.
@Impedances
@RC low-pass and high-pass
The RLC circuit is the electrical model of nearly every second-order system.
@Series RLC, output across C
ex: series RLC
R = 6 Ω, L = 2 H and C = 0.125 F. Find V_C/V and the poles.
$ \frac{1}{LC}&=\frac{1}{0.25}=4,\qquad\frac RL=3
$ \frac{V_C}{V}&=\frac{4}{s^2+3s+4}
ans: the poles are at −1.5 ± j‹sci(sqrt(4-2.25))›
For more than one loop, write **mesh** equations: (sum of impedances around the mesh)·I₁ − (shared impedance)·I₂ = sources. Then solve with Cramer's rule. **Node** equations work the same way with admittances.
!twomesh | A two-mesh network. | 420
ex: two meshes
In the figure R₁ = 1 Ω, L = 1 H (shared), R₂ = 1 Ω and C = 1 F. Find I₂/V.
$ (1+s)I_1-sI_2&=V
$ -sI_1+\left(1+s+\frac1s\right)I_2&=0
$ \frac{I_2}{V}&=\frac{s}{(1+s)\left(1+s+\frac1s\right)-s^2}=\frac{s^2}{2s^2+2s+1}
ans: \(\dfrac{I_2}{V}=\dfrac{s^2}{2s^2+2s+1}\)

# 2.2 Operational amplifiers
With an ideal op-amp the two inputs are at the same voltage and draw no current.
@Inverting op-amp
@Noninverting op-amp
where: Z_1 = input impedance (from the source, or to ground in the noninverting circuit) ; Z_2 = feedback impedance
Op-amp circuits can add, integrate and differentiate, so they can build the controllers of module 10.
| Z₁ | Z₂ | Inverting circuit gives
| R₁ | R₂ | gain \(-R_2/R_1\)
| R | C | integrator \(-1/(RCs)\)
| C | R | differentiator \(-RCs\)
| R₁ | R₂ in series with C | PI controller
ex: inverting PI circuit
Z₁ = 100 kΩ. Z₂ is 200 kΩ in series with 1 μF. Find the transfer function.
$ Z_2&=2\times10^5+\frac{10^6}{s}
$ \frac{V_o}{V_i}&=-\frac{2\times10^5+10^6/s}{10^5}=-\left(2+\frac{10}{s}\right)=-\frac{2(s+5)}{s}
ans: a PI controller with K_P = 2 and K_I = 10 (inverted)

# 2.3 Translational mechanical systems
There are three elements. Each relates force to position.
@Translational elements
where: K = spring constant (N/m) ; f_v = viscous friction (N·s/m) ; M = mass (kg)
Draw a free-body diagram, add the forces, and take the Laplace transform.
!msd | Mass, spring and damper. | 420
@Mass, spring and damper
For two moving masses, use the same pattern as in mesh equations: (sum of impedances connected to the motion at x₁)·X₁ − (sum of impedances **between** x₁ and x₂)·X₂ = forces at x₁.
ex: mass, spring and damper
M = 2 kg, f_v = 8 N·s/m and K = 50 N/m. A 100 N step is applied. Find X/F and the final position.
$ \frac{X}{F}&=\frac{1}{2s^2+8s+50}=\frac{0.5}{s^2+4s+25}
$ x(\infty)&=\frac{100}{50}=2\ \mathrm m
ans: at the end only the spring balances the force

# 2.4 Rotational systems and gears
Rotation is the same with torque for force, angle for position and inertia for mass.
@Rotational elements
@Inertia, spring and damper
where: J = moment of inertia (kg·m²) ; D = rotational friction (N·m·s/rad) ; K = torsional spring (N·m/rad)
Gears trade speed for torque.
@Gears
To move an inertia, friction or spring from one side of a gear pair to the other, multiply by the square of the ratio of teeth.
@Reflecting through gears
!gears | A gear pair. The larger gear turns more slowly with more torque. | 420
ex: reflecting an inertia
J₂ = 9 kg·m² sits on a 60-tooth gear driven by a 20-tooth gear with J₁ = 1 kg·m². Find the inertia seen at the input shaft.
$ J_e&=1+9\left(\frac{20}{60}\right)^2=1+1=2\ \mathrm{kg\,m^2}
ans: 2 kg·m². Gearing down hides the load from the motor.

# 2.5 The dc motor
The armature-controlled dc motor joins the two worlds. Its **back emf** is proportional to speed, and its torque to current. In SI units \(K_b=K_t\) numerically.
@Dc motor equations
Neglecting the small armature inductance:
@Dc motor transfer function
The lone s in the denominator is there because position is the integral of speed.
A motor test gives the constants. Plot torque against speed at a fixed voltage: a straight line from the **stall torque** to the **no-load speed**.
@Motor constants from the torque-speed curve
@Load seen by the motor
where: J_a,\ D_a = inertia and friction of the armature ; J_L,\ D_L = inertia and friction of the load ; N_1/N_2 = motor gear teeth over load gear teeth
ex: motor with a load
At 50 V the stall torque is 100 N·m and the no-load speed is 25 rad/s. J_m = 4 kg·m² and D_m = 6 N·m·s/rad. Find θ_m/E_a.
$ \frac{K_t}{R_a}&=\frac{100}{50}=2,\qquad K_b=\frac{50}{25}=2
$ \frac{\theta_m}{E_a}&=\frac{2/4}{s\left[s+\frac14(6+2\cdot2)\right]}=\frac{0.5}{s(s+2.5)}
ans: \(\dfrac{\theta_m}{E_a}=\dfrac{0.5}{s(s+2.5)}\)

# 2.6 Electrical analogs
Because the equations match, a mechanical system can be studied as a circuit.
| Mechanical | Series analog (force as voltage) | Parallel analog (force as current)
| force F | voltage | current
| velocity v | mesh current | node voltage
| mass M | inductor, L = M | capacitor, C = M
| damper \(f_v\) | resistor, \(R=f_v\) | resistor, \(R=1/f_v\)
| spring K | capacitor, \(C=1/K\) | inductor, \(L=1/K\)

tip: Key ideas
- Capacitor \(1/Cs\), inductor \(Ls\), resistor R.
- Mass \(Ms^2\), damper \(f_vs\), spring K.
- Reflect through gears with the square of the ratio (destination over source).
- A motor's position transfer function has a pole at the origin.

trap:
- Using \(Cs\) as the impedance of a capacitor. That is its admittance.
- Turning the gear ratio upside down. Check: gearing down makes the load look **smaller** to the motor.
- Forgetting \(K_tK_b/R_a\), the damping that comes from the back emf.
- Using rev/min in place of rad/s.
""", r"""
In the s domain, the impedance of a capacitor is :: \(1/Cs\) :: \(Cs\) :: \(C/s\) :: \(s/C\) :: From \(i=C\,dv/dt\), \(V/I=1/Cs\).
In the force-voltage (series) analog, a mass corresponds to :: an inductor :: a capacitor :: a resistor :: a voltage source :: \(F=M\,dv/dt\) has the same form as \(v=L\,di/dt\).
In the force-voltage (series) analog, a spring K corresponds to a capacitor of value :: \(1/K\) :: \(K\) :: \(K^2\) :: \(\sqrt K\) :: Force is \(K\int v\,dt\), and capacitor voltage is \(\frac1C\int i\,dt\).
A load inertia is moved from the output shaft to the input shaft of a gear pair by multiplying by :: \((N_1/N_2)^2\) :: \(N_1/N_2\) :: \((N_2/N_1)^2\) :: \(N_2/N_1\) :: Destination teeth over source teeth, squared.
The back emf of a dc motor is proportional to its :: speed :: current :: torque :: position :: \(v_b=K_b\omega_m\).
Why does the position transfer function of a motor have a pole at \(s=0\)? :: Position is the integral of speed :: The armature has inductance :: The load has inertia :: The motor has friction :: With constant voltage the shaft keeps turning, so the angle grows forever.
An inverting op-amp with a resistor at the input and a capacitor in the feedback acts as :: an integrator :: a differentiator :: a constant gain :: a PD controller :: \(-Z_2/Z_1=-1/(RCs)\).
When a load is geared down (motor gear small, load gear large), the inertia seen by the motor is :: smaller than the load inertia :: larger than the load inertia :: equal to the load inertia :: zero :: It is multiplied by \((N_1/N_2)^2\lt1\).
A step force acts on a mass-spring-damper system. The final position is set by :: the spring only :: the mass only :: the damper only :: the mass and the damper :: At rest there is no velocity or acceleration, so \(x=F/K\).
The torque of a dc motor when its shaft is held still is the :: stall torque :: no-load torque :: rated torque :: friction torque :: Then the speed and the back emf are zero.
The number of independent motions of a mechanical system is its number of :: degrees of freedom :: springs :: poles at the origin :: gears :: One equation of motion is needed for each.
In a mesh equation the shared impedance between two meshes appears with :: a minus sign times the other mesh current :: a plus sign times the other mesh current :: no current :: the voltage source :: The other current flows through it in the opposite direction.
The two inputs of an ideal op-amp with negative feedback :: are at the same voltage and draw no current :: draw equal currents :: are at 0 V always :: differ by the supply voltage :: These two rules give every op-amp transfer function.
""")

@c.t(2)
def rlc(r):
    R, Lh, Cc = r.choice([1, 2, 3, 4, 6, 10]), r.choice([.5, 1, 2]), r.choice([.05, .1, .2, .25, .5]); a, b = R / Lh, 1 / (Lh * Cc); f = lambda n, d: L(tf(n, d))
    k = r.choice([0, 1]); n = [[b], [a, 0]][k]
    return Mc(r"A series RLC circuit has \(R=‹R›\ \Omega\), \(L=‹Lh›\) H and \(C=‹Cc›\) F. Find ‹['V_C/V','V_R/V'][k].replace('V_C/V',chr(92)+'(V_C/V'+chr(92)+')').replace('V_R/V',chr(92)+'(V_R/V'+chr(92)+')')›.", [f(n, [1, a, b]), f([[a, 0], [b]][k], [1, a, b]), f(n, [1, b, a]) if a != b else f(n, [1, 2 * a, b]), f([1], [1, a, b]) if n != [1] else f([2], [1, a, b]), f([1, 0, 0], [1, a, b])], r"Use the voltage divider with \(Ls+R+\frac{1}{Cs}\), then multiply top and bottom by \(s/L\). \(\frac RL=‹a›\) and \(\frac{1}{LC}=‹b›\).")
@c.t(2)
def msd(r):
    M, D, K, F = r.choice([1, 2, 4, 5]), r.randint(1, 12), r.choice([10, 20, 25, 50, 100]), r.choice([5, 10, 20, 50]); k = r.choice([0, 1])
    if k: v = F / K; return N(r"A mass-spring-damper has \(M=‹M›\) kg, \(f_v=‹D›\) N·s/m and \(K=‹K›\) N/m. Find its final position for a \(‹F›\) N step force.", v, [F / (M * K) if M > 1 else 2 * v, F / D, K / F if K != F else 3, F / (K + D), v / 2], "m", r"At rest only the spring acts. \(x(\infty)=\frac FK=\frac{‹F›}{‹K›}=\)‹ANS›.")
    f = lambda n, d: L(tf(n, d)); return Mc(r"Find \(X(s)/F(s)\) for \(M=‹M›\) kg, \(f_v=‹D›\) N·s/m and \(K=‹K›\) N/m.", [f([1], [M, D, K]), f([M, D, K], [1]).replace(r"\frac{", r"\frac{", 1) if False else f([1], [K, D, M]), f([1], [D, M, K]) if D != M else f([1], [M, K, D]), f([1, 0], [M, D, K]), f([K], [M, D, K])], r"\((Ms^2+f_vs+K)X(s)=F(s)\). Put in the numbers and divide.")
@c.t(2)
def gref(r):
    n1, n2 = r.choice([(10, 40), (20, 60), (25, 100), (12, 60), (15, 45), (20, 50), (10, 100), (30, 120)]); J1, J2 = r.choice([.5, 1, 2, 3]), r.choice([4, 9, 16, 20, 25, 50]); k = (n1 / n2) ** 2; v = J1 + J2 * k
    return N(r"A \(‹J1›\ \mathrm{kg\,m^2}\) inertia is on the input shaft with a ‹n1›-tooth gear. It drives a ‹n2›-tooth gear carrying \(‹J2›\ \mathrm{kg\,m^2}\). Find the inertia seen at the input.", v, [J1 + J2 / k, J1 + J2 * n1 / n2, J1 + J2, J2 * k, J1 * k + J2], r"kg\,m^2", r"\(J_e=J_1+J_2\left(\frac{N_1}{N_2}\right)^2=‹J1›+‹J2›\left(\frac{‹n1›}{‹n2›}\right)^2=\)‹ANS›.")
@c.t(2)
def gspd(r):
    n1, n2, w, T = *r.choice([(12, 60), (20, 80), (25, 100), (15, 45), (18, 72)]), r.choice([100, 150, 300, 600]), r.choice([.5, 2, 3, 5]); k = r.random() < .5; v = w * n1 / n2 if k else T * n2 / n1
    return N(r"A motor with a ‹n1›-tooth gear drives a ‹n2›-tooth gear at \(‹w›\) rad/s with \(‹T›\) N·m. Find the ‹'speed' if k else 'torque'› of the output shaft (no losses).", v, [w * n2 / n1 if k else T * n1 / n2, (w if k else T) * (n1 / n2) ** (2 if k else -2), w if k else T, v / 2], "rad/s" if k else r"N\,m", r"\(\omega_2=\omega_1\frac{N_1}{N_2}=‹w›\left(\frac{‹n1›}{‹n2›}\right)=\)‹ANS›." if k else r"\(T_2=T_1\frac{N_2}{N_1}=‹T›\left(\frac{‹n2›}{‹n1›}\right)=\)‹ANS›.")
@c.t(2)
def mot(r):
    ea, ts, w0 = r.choice([(100, 500, 50), (50, 100, 25), (24, 12, 8), (12, 6, 4), (100, 200, 20), (48, 96, 24), (10, 50, 5)]); J, D = r.choice([1, 2, 4, 5, 10]), r.choice([1, 2, 3, 5, 6, 8]); kt, kb = ts / ea, ea / w0; p, K = (D + kt * kb) / J, kt / J; f = lambda n, q: L(r"\frac{" + sci(n) + "}{s(s+" + sci(q) + ")}")
    return Mc(r"At \(‹ea›\) V a dc motor has a stall torque of \(‹ts›\) N·m and a no-load speed of \(‹w0›\) rad/s. \(J_m=‹J›\) and \(D_m=‹D›\) (SI units). Find \(\theta_m/E_a\).", [f(K, p), f(K, D / J), f(kt, p) if J > 1 else f(2 * K, p), f(K, kt * kb / J), f(K, p * J) if J > 1 else f(K, p + 1), f(K / 2, p)], r"\(\frac{K_t}{R_a}=\frac{‹ts›}{‹ea›}=‹kt›\). \(K_b=\frac{‹ea›}{‹w0›}=‹kb›\). The pole is at \(\frac{1}{‹J›}(‹D›+‹kt›\times‹kb›)=‹p›\) and the gain is \(\frac{‹kt›}{‹J›}=‹K›\).")
@c.t(2)
def opa(r):
    R1, R2, Cc = r.choice([10, 20, 50, 100]), r.choice([100, 200, 400, 500]), r.choice([1, 2, 5, 10]); k = r.choice([0, 1, 2]); g = R2 / R1
    if k == 0: z = 1e3 / (R2 * Cc); f = lambda a, b, s="-": L(s + r"\frac{" + sci(a) + "(s+" + sci(b) + ")}{s}"); return Mc(r"An inverting op-amp has \(Z_1=‹R1›\ \mathrm{k\Omega}\) and \(Z_2=‹R2›\ \mathrm{k\Omega}\) in series with \(‹Cc›\ \mathrm{\mu F}\). Find \(V_o/V_i\).", [f(g, z), f(g, z, ""), f(1 / g, z), f(g, 1 / z) if z != 1 else f(g, 2), f(g, 1e3 / (R1 * Cc))], r"\(Z_2=R_2+\frac{1}{Cs}=R_2\frac{s+1/R_2C}{s}\). \(\frac{R_2}{R_1}=‹g›\) and \(\frac{1}{R_2C}=‹z›\).")
    v = [0, 1e3 / (R1 * Cc), g + 1][k]
    if k == 1: return N(r"An op-amp integrator has \(R=‹R1›\ \mathrm{k\Omega}\) and \(C=‹Cc›\ \mathrm{\mu F}\). Its transfer function is \(-K/s\). Find K.", v, [1 / v, v / 2, R1 * Cc, v * 10], "s^{-1}", r"\(K=\frac{1}{RC}=\frac{1}{(‹R1›\times10^3)(‹Cc›\times10^{-6})}=\)‹ANS›.")
    return N(r"A noninverting op-amp has \(Z_1=‹R1›\ \mathrm{k\Omega}\) to ground and \(Z_2=‹R2›\ \mathrm{k\Omega}\) in the feedback. Find its gain.", v, [g, -g, g - 1, 1 + 1 / g], "", r"\(\frac{Z_1+Z_2}{Z_1}=1+\frac{‹R2›}{‹R1›}=\)‹ANS›.")
@c.t(2)
def rcp(r):
    R, Cc = r.choice([1, 2.2, 4.7, 10, 47, 100]), r.choice([.1, 1, 2.2, 4.7, 10]); v = -1 / (R * 1e3 * Cc * 1e-6)
    return N(r"Find the pole of an RC low-pass with \(R=‹R›\ \mathrm{k\Omega}\) and \(C=‹Cc›\ \mathrm{\mu F}\).", v, [-v, v / (2 * math.pi), -R * Cc, v / 2], "rad/s", r"\(s=-\frac{1}{RC}=-\frac{1}{(‹R›\times10^3)(‹Cc›\times10^{-6})}=\)‹ANS›.")
@c.t(2)
def jds(r):
    w, z, J = r.choice([2, 3, 4, 5, 10]), r.choice([.2, .25, .3, .4, .5, .6]), r.choice([1, 2, 4, 5]); K, D = J * w * w, 2 * z * w * J; k = r.choice([0, 1]); v = [w, z][k]
    return N(r"A shaft has \(J=‹J›\ \mathrm{kg\,m^2}\), \(D=‹D›\) N·m·s/rad and \(K=‹K›\) N·m/rad. Find its ‹['natural frequency','damping ratio'][k]›.", v, [[K / J, math.sqrt(K) if J > 1 else w / 2, D / J, w / (2 * math.pi)], [D / (2 * K), z / 2, 2 * z, D / math.sqrt(K * J)]][k], ["rad/s", ""][k], r"Divide by J: \(s^2+‹D/J›s+‹K/J›\). \(\omega_n=\sqrt{‹K/J›}=‹w›\) rad/s. " + [r"The natural frequency is ‹ANS›.", r"\(\zeta=\frac{‹D/J›}{2(‹w›)}=\)‹ANS›."][k])
@c.t(2)
def twom(r):
    M1, M2, K1, K2, f1, f2 = (r.randint(1, 5) for _ in range(6)); f = lambda *a: L(poly(a))
    return Mc(r"Mass \(M_1=‹M1›\) is tied to a wall by a spring \(K_1=‹K1›\) and damper \(f_1=‹f1›\), and to \(M_2\) by a spring \(K_2=‹K2›\) and damper \(f_2=‹f2›\). What multiplies \(X_1(s)\) in the equation of \(M_1\)?", [f(M1, f1 + f2, K1 + K2), f(M1, f1, K1), f(M1, f2, K2) if (f2, K2) != (f1, K1) else f(M1, f1 * f2 + 9, K1 + K2), f(M1 + M2, f1 + f2, K1 + K2), f(M1, f1 + f2, K2)], r"Add every impedance that touches \(M_1\): \(M_1s^2+(f_1+f_2)s+(K_1+K_2)\).")
@c.t(2)
def anal(r):
    M, D, K = r.choice([1, 2, 5]), r.choice([2, 4, 5, 10]), r.choice([10, 20, 25, 50]); s = r.random() < .5
    a = f"L={sci(M)} H, R={sci(D)} Ω, C={sci(1/K)} F"; b = f"C={sci(M)} F, R={sci(1/D)} Ω, L={sci(1/K)} H"
    return Mc(r"Give the ‹'series (force-voltage)' if s else 'parallel (force-current)'› electrical analog of a system with \(M=‹M›\) kg, \(f_v=‹D›\) N·s/m and \(K=‹K›\) N/m.", [a if s else b, b if s else a, f"L={sci(M)} H, R={sci(D)} Ω, C={sci(K)} F" if s else f"C={sci(M)} F, R={sci(D)} Ω, L={sci(K)} H", f"L={sci(1/M)} H, R={sci(1/D)} Ω, C={sci(K)} F" if s else f"C={sci(1/M)} F, R={sci(D)} Ω, L={sci(1/K)} H"], "Mass becomes an inductor, the damper a resistor of the same value, and the spring a capacitor of 1/K." if s else "Mass becomes a capacitor, the damper a resistor of \\(1/f_v\\), and the spring an inductor of 1/K.")
@c.t(2)
def mbk(r):
    kt, ra, J, D = r.choice([.05, .1, .5, 1, 2]), r.choice([.5, 1, 2, 5, 8]), r.choice([.01, .02, .1, .5]), r.choice([.01, .02, .1]); v = (D + kt * kt / ra) / J
    return N(r"A dc motor has \(K_t=K_b=‹kt›\), \(R_a=‹ra›\ \Omega\), \(J_m=‹J›\) and \(D_m=‹D›\) (SI units). Find the size of its nonzero pole.", v, [D / J, kt * kt / ra / J, (D + kt / ra) / J, (D + kt * kt * ra) / J, v / 2], "rad/s", r"\(\frac{1}{J_m}\left(D_m+\frac{K_tK_b}{R_a}\right)=\frac{1}{‹J›}\left(‹D›+\frac{‹kt*kt›}{‹ra›}\right)=\)‹ANS›.")

# ---------------------------------------------------------------- M3
c.module(3, "Block diagram reduction", "Block diagrams", "Nise Ch. 5.1 to 5.3", r"""
Combine blocks in cascade, in parallel and in a feedback loop
Move summing junctions and pickoff points past a block
Reduce a multi-loop diagram to one transfer function
Find the gain that gives a wanted overshoot in a feedback system
""", r"""
Cascade :: G_e(s)=G_1(s)\,G_2(s)\,G_3(s)
Parallel :: G_e(s)=\pm G_1(s)\pm G_2(s)\pm G_3(s)
Negative feedback :: T(s)=\frac{C(s)}{R(s)}=\frac{G(s)}{1+G(s)H(s)}
Positive feedback :: T(s)=\frac{G(s)}{1-G(s)H(s)}
Error signal :: E(s)=\frac{R(s)}{1+G(s)H(s)}\quad\text{(actuating signal)}
Open-loop transfer function :: G(s)H(s)
Characteristic equation :: 1+G(s)H(s)=0
Moving a summing junction :: \text{left past }G:\ \text{add }\tfrac1G,\qquad\text{right past }G:\ \text{add }G
Moving a pickoff point :: \text{left past }G:\ \text{add }G,\qquad\text{right past }G:\ \text{add }\tfrac1G
Output with a disturbance :: C(s)=\frac{G_1G_2}{1+G_1G_2H}R(s)+\frac{G_2}{1+G_1G_2H}D(s)
Second-order loop :: G=\frac{K}{s(s+a)}\ \Rightarrow\ T=\frac{K}{s^2+as+K},\qquad\omega_n=\sqrt K,\quad\zeta=\frac{a}{2\sqrt K}
""", r"""
A real control system is many small transfer functions joined together. Block diagram algebra turns the whole picture into a single one.

# 3.1 The four parts
- **Signal**: an arrow.
- **Block**: multiplies the signal by a transfer function.
- **Summing junction**: adds or subtracts signals. The signs are written beside the arrows.
- **Pickoff point**: sends the **same** signal to several places. It does not divide it.

# 3.2 The three basic forms
@Cascade
This is true only if the second block does not load the first. In real circuits an amplifier or buffer between stages takes care of that.
@Parallel
!forms | Cascade, parallel and feedback forms with their equivalents. | 640
**Feedback form.** Write what the diagram says: \(E=R-HC\) and \(C=GE\). Eliminate E.
$ C&=G(R-HC)
$ C(1+GH)&=GR
@Negative feedback
where: G = forward path ; H = feedback path ; GH = open-loop transfer function (loop gain)
If the feedback is **added** instead of subtracted, the sign in the denominator changes.
@Positive feedback
@Open-loop transfer function
@Characteristic equation
@Error signal
ex: one loop
G = 10/(s + 2) and H = 0.5. Find T(s).
$ T&=\frac{\frac{10}{s+2}}{1+\frac{10(0.5)}{s+2}}=\frac{10}{s+2+5}=\frac{10}{s+7}
ans: 10/(s + 7). A quick form: T = N_G D_H / (D_G D_H + N_G N_H).

# 3.3 Moving junctions and pickoff points
Loops often overlap. Move a junction or pickoff point past a block until one basic form appears. The rule is always the same: **the signal that arrives must not change.**
@Moving a summing junction
@Moving a pickoff point
!moves | Moving a summing junction or a pickoff point past a block. | 620
"Left" means against the direction of the signal (toward the input), and "right" means with it. Two neighbouring summing junctions may be swapped or merged. Do not swap a summing junction with a pickoff point.

# 3.4 Reducing a multi-loop diagram
1. Combine cascades and parallels.
2. Close the innermost loop.
3. If loops overlap, move a junction or a pickoff point.
4. Repeat until one block is left.
!nested | A system with an inner loop and an outer loop. | 560
ex: inner and outer loops
In the figure G₁ = 5, G₂ = 1/(s + 1), G₃ = 1/s, the inner feedback around G₂ is H₁ = 2, and the outer feedback is unity. Find C/R.
$ \text{inner loop}&=\frac{\frac1{s+1}}{1+\frac{2}{s+1}}=\frac{1}{s+3}
$ G&=5\cdot\frac{1}{s+3}\cdot\frac1s=\frac{5}{s(s+3)}
$ T&=\frac{G}{1+G}=\frac{5}{s^2+3s+5}
ans: \(\dfrac{C}{R}=\dfrac{5}{s^2+3s+5}\)
ex: overlapping loops
The forward path is G₁G₂G₃. H₁ goes from the output of G₂ back to the input of G₁, and H₂ goes from the output of G₃ back to the input of G₂. Both are negative. Find C/R.
$ &\text{Move the pickoff of }H_1\text{ right past }G_3:\ H_1\to\frac{H_1}{G_3}
$ &\text{Close the }H_2\text{ loop: }\ \frac{G_2G_3}{1+G_2G_3H_2}
$ T&=\frac{G_1G_2G_3}{1+G_2G_3H_2+G_1G_2H_1}
ans: check it with Mason's rule in module 4

# 3.5 Disturbances
For two inputs use superposition: set one to zero, find the output, then swap and add.
@Output with a disturbance
where: G_1 = controller, before the disturbance enters ; G_2 = plant, after it
A large G₁ makes the disturbance term small. That is the main benefit of feedback.
ex: effect of a disturbance
G₁ = 50, G₂ = 1/(s + 2), H = 1. A unit step disturbance enters before G₂. Find its final effect on the output.
$ \frac{C}{D}&=\frac{G_2}{1+G_1G_2}=\frac{1}{s+52}
$ c(\infty)&=\frac{1}{52}=‹1/52›
ans: ‹sci(1/52)›, compared with 0.5 with no feedback

# 3.6 Gain and transient response
A motor position loop has \(G=K/[s(s+a)]\). Closing it gives a second-order system whose damping depends on K.
@Second-order loop
ex: gain for a damping ratio
G(s) = K/[s(s + 8)] with unity feedback. Find K for ζ = 0.5.
$ \omega_n&=\frac{a}{2\zeta}=\frac{8}{2(0.5)}=8\ \mathrm{rad/s}
$ K&=\omega_n^2=64
ans: K = 64. A larger K makes it faster but less damped.

tip: Key ideas
- Closed loop = forward / (1 + loop).
- Move a junction or pickoff so that the signals stay the same.
- Innermost loop first.
- Feedback reduces the effect of disturbances.

trap:
- Writing \(1-GH\) for negative feedback.
- Using H for the forward path.
- Forgetting the added block when moving a pickoff point.
- Cancelling before clearing the fractions inside a fraction.
""", r"""
Blocks in cascade are combined by :: multiplying their transfer functions :: adding their transfer functions :: dividing the first by the second :: convolving their transfer functions in s :: \(G_e=G_1G_2G_3\).
The closed-loop transfer function of a negative feedback system is :: \(G/(1+GH)\) :: \(G/(1-GH)\) :: \(GH/(1+G)\) :: \(1/(1+GH)\) :: From \(E=R-HC\) and \(C=GE\).
The open-loop transfer function of a feedback system is :: \(G(s)H(s)\) :: \(G(s)/H(s)\) :: \(G(s)\) only, for any H :: \(1+G(s)H(s)\) :: It is the product around the loop.
A pickoff point is moved to the right past a block G. What is added to the branch? :: A block \(1/G\) :: A block \(G\) :: A summing junction :: Nothing :: The signal is now G times too large, so divide it.
A summing junction is moved to the left past a block G. What is added to the other input? :: A block \(1/G\) :: A block \(G\) :: A minus sign :: Nothing :: That input now passes through G, so divide it first.
Cascading transfer functions is valid only when :: the second block does not load the first :: both blocks have the same gain :: both blocks are stable :: the feedback is unity :: Loading changes the first block's transfer function.
The poles of a closed-loop system are the roots of :: \(1+GH=0\) :: \(GH=0\) :: \(G=0\) :: \(1-G=0\) :: This is the characteristic equation.
A pickoff point sends to each branch :: the full signal :: an equal share of the signal :: the signal divided by the gain :: only the ac part of the signal :: It copies the signal; it does not split it.
In a loop with a disturbance, a large controller gain before the disturbance :: reduces its effect on the output :: increases its effect on the output :: has no effect :: removes the need for a sensor :: \(C/D=G_2/(1+G_1G_2H)\) falls as \(G_1\) grows.
In a system with unity feedback, H(s) is :: 1 :: 0 :: equal to G(s) :: \(1/s\) :: The output is compared directly with the input.
Raising K in \(G=K/[s(s+a)]\) with unity feedback makes the response :: faster and less damped :: slower and less damped :: faster and more damped :: unchanged :: \(\omega_n=\sqrt K\) rises and \(\zeta=a/2\sqrt K\) falls.
Which step comes first when loops are nested? :: Close the innermost loop :: Close the outermost loop :: Remove the feedback :: Move every pickoff point :: The inner loop becomes a single block in the outer one.
""")

@c.t(3)
def fb1(r):
    K, a, h = r.randint(2, 30), r.randint(1, 9), r.choice([1, 1, .5, 2, .1, 4]); f = lambda n, d: L(tf([n], [1, d]))
    return Mc(r"\(G(s)=\frac{‹K›}{s+‹a›}\) with negative feedback \(H=‹h›\). Find \(C/R\).", [f(K, a + K * h), f(K, a - K * h) if a != K * h else f(K, a), f(K * h, a + K * h) if h != 1 else f(K, a + 1), f(K, a + h) if h != K * h else f(K, 2 * a), f(1, a + K * h)], r"\(T=\frac{G}{1+GH}=\frac{‹K›}{s+‹a›+‹K›(‹h›)}\).")
@c.t(3)
def fb2(r):
    K, a, b = r.randint(2, 40), r.randint(1, 9), r.randint(1, 9); f = lambda n, d: L(tf(n, d)); t = r.random() < .5
    if t: return Mc(r"\(G(s)=\frac{‹K›}{s(s+‹a›)}\) with unity negative feedback. Find \(C/R\).", [f([K], [1, a, K]), f([K], [1, a, 0]), f([K], [1, a, -K]), f([K], [1, a + K, 0]), f([1], [1, a, K])], r"Add the numerator to the denominator of G: \(s^2+‹a›s+‹K›\).")
    return Mc(r"\(G(s)=\frac{‹K›}{s}\) with negative feedback \(H(s)=\frac{‹b›}{s+‹a›}\). Find \(C/R\).", [f([K, K * a], [1, a, K * b]), f([K], [1, a, K * b]), f([K, K * a], [1, a, -K * b]), f([K * b], [1, a, K * b]) if b > 1 else f([K, 0], [1, a, K * b]), f([K, K * a], [1, a + b, K])], r"\(T=\frac{N_GD_H}{D_GD_H+N_GN_H}=\frac{‹K›(s+‹a›)}{s(s+‹a›)+‹K*b›}\).")
@c.t(3)
def inner(r):
    a, h, K = r.randint(1, 6), r.randint(1, 6), r.randint(2, 30); f = lambda n, d: L(tf(n, d))
    return Mc(r"The forward path is \(‹K›\), then \(\frac{1}{s+‹a›}\) with its own negative feedback of ‹h›, then \(\frac1s\). The outer loop has unity feedback. Find \(C/R\).", [f([K], [1, a + h, K]), f([K], [1, a, K]), f([K], [1, a + h, K * h]) if h > 1 else f([K], [1, a + h, 0]), f([K], [1, a * h + 7, K]), f([1], [1, a + h, K])], r"The inner loop is \(\frac{1}{s+‹a›+‹h›}=\frac{1}{s+‹a+h›}\). \(G=\frac{‹K›}{s(s+‹a+h›)}\). Close the outer loop: \(\frac{‹K›}{‹poly([1,a+h,K])›}\).")
@c.t(3)
def kz(r):
    a, z = r.choice([2, 4, 5, 6, 8, 10, 12, 20]), r.choice([.4, .5, .6, .7, .707, .8, 1]); v = (a / (2 * z)) ** 2
    return N(r"\(G(s)=\frac{K}{s(s+‹a›)}\) with unity feedback. Find K for a damping ratio of \(‹z›\).", v, [a / (2 * z), (a * z) ** 2, (a / z) ** 2, v / 2, 2 * v], "", r"\(2\zeta\omega_n=‹a›\), so \(\omega_n=‹a/2/z›\) rad/s. \(K=\omega_n^2=\)‹ANS›.")
@c.t(3)
def kos(r):
    a, o = r.choice([3, 5, 8, 10, 12, 16, 20]), r.choice([2, 5, 10, 15, 20, 25, 30]); z = zeta_os(o); v = (a / (2 * z)) ** 2
    return N(r"\(G(s)=\frac{K}{s(s+‹a›)}\) with unity feedback. Find K for \(‹o›\)% overshoot.", v, [a / (2 * z), (a * z) ** 2, a * a * z, v / 2, 2 * v], "", r"\(\zeta=\frac{-\ln(‹o/100›)}{\sqrt{\pi^2+\ln^2(‹o/100›)}}=‹z›\). \(K=\left(\frac{‹a›}{2\zeta}\right)^2=\)‹ANS›.")
@c.t(3)
def dist(r):
    g1, a, k = r.choice([5, 10, 20, 50, 100]), r.randint(1, 9), r.randint(1, 5); v = k / (a + g1 * k)
    return N(r"\(G_1=‹g1›\) and \(G_2=\frac{‹k›}{s+‹a›}\) with unity feedback. A unit step disturbance enters between them. Find its final effect on the output.", v, [k / a, g1 * k / (a + g1 * k), 1 / (1 + g1), v / 2, 1 / (a + g1 * k) if k > 1 else 2 * v], "", r"\(\frac CD=\frac{G_2}{1+G_1G_2}=\frac{‹k›}{s+‹a›+‹g1*k›}\). At \(s=0\) the value is \(\frac{‹k›}{‹a+g1*k›}=\)‹ANS›.")
@c.t(3)
def actE(r):
    g, h, R = r.choice([4, 9, 20, 50, 100]), r.choice([.1, .2, .5, 1]), r.choice([1, 2, 5, 10]); w = r.random() < .5; v = R / (1 + g * h) if w else g * R / (1 + g * h)
    return N(r"A dc loop has \(G=‹g›\), \(H=‹h›\) and \(R=‹R›\) V. Find the ‹'actuating signal E' if w else 'output C'›.", v, [g * R / (1 + g * h) if w else R / (1 + g * h), R, g * R, R / (g * h), v * h if h != 1 else 2 * v], "V", r"\(E=\frac{R}{1+GH}=\frac{‹R›}{1+‹g*h›}=\)‹ANS›." if w else r"\(C=\frac{G}{1+GH}R=\frac{‹g›(‹R›)}{1+‹g*h›}=\)‹ANS›.")
@c.t(3)
def par(r):
    A, B, a, b = r.randint(1, 6), ri(r, -5, 6), *r.sample(range(1, 9), 2); n = [A + B, A * b + B * a]; d = [1, a + b, a * b]; f = lambda x, y: L(tf(x, y))
    if n[0] == 0 and n[1] == 0 or A + B == 0: return par(r)
    return Mc(r"\(\frac{‹A›}{s+‹a›}\) and \(\frac{‹B›}{s+‹b›}\) are in parallel (their outputs are added). Find the equivalent block.", [f(n, d), f([A * B], d), f([A + B, A * a + B * b], d) if A * a + B * b != n[1] else f([A + B, 1], d), f([A + B], [1, a + b]), f([A + B], d)], r"\(\frac{‹A›(s+‹b›)+(‹B›)(s+‹a›)}{(s+‹a›)(s+‹b›)}=\frac{‹poly(n)›}{‹poly(d)›}\).")
@c.t(3)
def sens(r):
    K, h = r.choice([10, 20, 50, 100, 200]), r.choice([.05, .1, .2, .5]); p = r.choice([10, 20, 25, 50]); v = 100 * (1 - (K * (1 - p / 100) / (1 + K * (1 - p / 100) * h)) / (K / (1 + K * h)))
    return N(r"A loop has \(G=‹K›\) and \(H=‹h›\). G falls by \(‹p›\)%. By what percentage does the closed-loop gain fall?", v, [p, p / (1 + K * h) * 2, p * h, v / 2, 100 / (1 + K * h)], r"\%", r"Before: \(\frac{‹K›}{1+‹K*h›}=‹K/(1+K*h)›\). After: \(\frac{‹K*(1-p/100)›}{1+‹K*(1-p/100)*h›}=‹K*(1-p/100)/(1+K*(1-p/100)*h)›\). The fall is ‹ANS›.")
@c.t(3)
def multi(r):
    g = [r.randint(1, 6) for _ in range(3)]; h1, h2 = r.choice([.5, 1, 2]), r.choice([.1, .5, 1]); D = 1 + g[1] * g[2] * h2 + g[0] * g[1] * h1; v = g[0] * g[1] * g[2] / D
    return N(r"\(G_1=‹g[0]›,\ G_2=‹g[1]›,\ G_3=‹g[2]›\) in cascade. \(H_1=‹h1›\) feeds back from after \(G_2\) to before \(G_1\), and \(H_2=‹h2›\) from after \(G_3\) to before \(G_2\) (both negative). Find \(C/R\).", v, [g[0] * g[1] * g[2] / (1 + g[0] * g[1] * g[2] * h1 * h2) if abs(g[0]*g[1]*g[2]*h1*h2 + 1 - D) > .5 else v * 3, g[0] * g[1] * g[2] / ((1 + g[1] * g[2] * h2) * (1 + g[0] * g[1] * h1)), g[0] * g[1] * g[2], g[0] * g[1] * g[2] / (D - 1), v / 2], "", r"The loops overlap. \(\frac CR=\frac{G_1G_2G_3}{1+G_2G_3H_2+G_1G_2H_1}=\frac{‹g[0]*g[1]*g[2]›}{1+‹g[1]*g[2]*h2›+‹g[0]*g[1]*h1›}=\)‹ANS›.")
@c.t(3)
def ideal(r):
    G, h = r.choice([100, 500, 1000, 1e4, 1e5]), r.choice([.01, .02, .05, .1, .2]); v = G / (1 + G * h)
    return N(r"An amplifier with a gain of \(‹G›\) has negative feedback \(H=‹h›\). Find the closed-loop gain.", v, [G * h, G / abs(1 - G * h) if abs(1 - G * h) > .5 and abs(G / abs(1 - G * h) - v) > .05 * v else G * h + 1, G, v / 2, 2 * v], "", r"\(T=\frac{G}{1+GH}=\frac{‹G›}{1+‹G*h›}=\)‹ANS›. For a large loop gain it is close to \(1/H=‹1/h›\).")

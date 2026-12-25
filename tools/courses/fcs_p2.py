from fcs_core import *

# ---------------------------------------------------------------- M4
c.module(4, "Signal-flow graphs and Mason's rule", "Mason's rule", "Nise Ch. 5.4 to 5.7", r"""
Draw a signal-flow graph from a block diagram or from equations
Find forward paths, loops and nontouching loops
Apply Mason's rule to get a transfer function in one step
Draw the graph of a set of state equations
""", r"""
Node rule :: X_j=\sum_{i}G_{ij}\,X_i\quad\text{(add the signals that enter)}
Mason's rule :: T(s)=\frac{C(s)}{R(s)}=\frac{\sum_kT_k\Delta_k}{\Delta}
Graph determinant :: \Delta=1-\sum L_i+\sum L_iL_j-\sum L_iL_jL_k+\cdots
Cofactor of a path :: \Delta_k=\Delta\ \text{without the loops that touch path }k
One path, all loops touching :: T=\frac{\text{path gain}}{1-(L_1+L_2+\cdots)}
Two nontouching loops :: \Delta=1-(L_1+L_2)+L_1L_2
Loop gain of a negative feedback loop :: L=-GH
Characteristic equation :: \Delta(s)=0
""", r"""
Reducing a block diagram step by step is slow when loops overlap. A **signal-flow graph** shows the same system with only lines and dots, and **Mason's rule** gives the answer in one formula.

# 4.1 Signal-flow graphs
- A **node** (dot) is a signal.
- A **branch** (arrow) is a transfer function. It multiplies the signal at its tail.
@Node rule
A node adds everything that enters it and sends the full sum along every branch that leaves. So one node replaces both a summing junction and a pickoff point.
!sfg | A block diagram and its signal-flow graph. | 600
**From a block diagram**: draw a node for each signal, then a branch for each block. A minus sign at a summing junction goes into the branch gain.
**From equations**: solve each equation for one variable, draw a node for each variable, then the branches.

# 4.2 The words you need
| Term | Meaning
| Source node | only outgoing branches (the input)
| Sink node | only incoming branches (the output)
| Forward path | from input to output without passing any node twice
| Path gain \(T_k\) | product of the gains along a forward path
| Loop | a closed path that returns to its start without passing any other node twice
| Loop gain \(L_i\) | product of the gains around the loop, **with signs**
| Nontouching | having no node in common
@Loop gain of a negative feedback loop

# 4.3 Mason's rule
@Mason's rule
where: T_k = gain of forward path k ; \Delta = graph determinant ; \Delta_k = cofactor of path k
@Graph determinant
The first sum is over all loops, the second over all **pairs** of nontouching loops, the third over all sets of three, and so on. The signs alternate.
@Cofactor of a path
If a path touches every loop, its cofactor is 1.
Follow these steps every time.
1. List the forward paths and their gains.
2. List the loops and their gains, with signs.
3. Look for pairs (then sets of three) of nontouching loops.
4. Write Δ.
5. For each path, remove the loops it touches to get \(\Delta_k\).
6. Put everything into the formula.
Many systems have one path and no nontouching loops. Then the rule is very short.
@One path, all loops touching
@Two nontouching loops
ex: one path, two touching loops
The forward path is G₁G₂G₃. The loops are −G₁G₂H₁ and −G₂G₃H₂. Both use the node between G₁ and G₂.
$ \Delta&=1+G_1G_2H_1+G_2G_3H_2
$ \Delta_1&=1
$ T&=\frac{G_1G_2G_3}{1+G_1G_2H_1+G_2G_3H_2}
ans: the same as the block-diagram answer in module 3, in three lines
!nontouch | A graph with two loops that do not touch. | 520
ex: nontouching loops
In the figure the path gain is G₁G₂G₃G₄, L₁ = −G₂H₁ and L₂ = −G₄H₂. Find T when G₁ = 2, G₂ = 3, G₃ = 4, G₄ = 5, H₁ = 1 and H₂ = 0.4.
$ L_1&=-3,\qquad L_2=-5(0.4)=-2
$ \Delta&=1-(-3-2)+(-3)(-2)=12
$ T&=\frac{2(3)(4)(5)}{12}=10
ans: 10. Leaving out L₁L₂ would give 120/6 = 20, which is wrong.
ex: two forward paths
Paths: T₁ = G₁G₂G₃ and T₂ = G₄ straight from the input node to the output node. The only loop is L₁ = −G₂H₁, on the first path. Find T.
$ \Delta&=1+G_2H_1
$ \Delta_1&=1\quad\text{(path 1 touches the loop)}
$ \Delta_2&=1+G_2H_1\quad\text{(path 2 does not)}
$ T&=\frac{G_1G_2G_3+G_4(1+G_2H_1)}{1+G_2H_1}
ans: \(T=\dfrac{G_1G_2G_3}{1+G_2H_1}+G_4\)
The closed-loop poles come from setting the graph determinant to zero.
@Characteristic equation

# 4.4 Graphs of state equations
State equations (module 10) turn into a graph directly. Draw one integrator, \(1/s\), for each state, from \(sX_i\) to \(X_i\). Then add a branch for each coefficient. A transfer function with \(1/s\) branches can be read back with Mason's rule.
ex: graph with integrators
A graph has two integrators in a chain. The feedback from x₁ is −6 and from x₂ is −5, both to the input of the first integrator (x₂ = first integrator's output, x₁ = second's). The input branch is 1 and c = 4x₁. Find C/R.
$ T_1&=\frac{4}{s^2},\qquad L_1=-\frac5s,\qquad L_2=-\frac{6}{s^2}
$ T&=\frac{4/s^2}{1+5/s+6/s^2}=\frac{4}{s^2+5s+6}
ans: this is the phase-variable form of module 10

tip: Key ideas
- Nodes are signals; branches are gains.
- Loops carry their own sign: negative feedback gives a negative loop gain.
- Only **nontouching** loops are multiplied together.
- A path's cofactor keeps only the loops that the path does not touch.

trap:
- Losing the minus sign of a loop, then using \(1-\sum L\) with positive values.
- Calling loops nontouching because they share no **branch**. They must share no **node**.
- Missing a forward path that skips some blocks.
- Setting \(\Delta_k=1\) without checking.
""", r"""
In a signal-flow graph, a node represents :: a signal :: a transfer function :: a loop :: a gain :: Branches carry the transfer functions.
A branch of a signal-flow graph represents :: a transfer function :: a signal :: a summing junction :: a pickoff point :: The signal at its tail is multiplied by the branch gain.
Two loops are nontouching when they :: have no node in common :: have no branch in common :: have different gains :: are both negative :: Sharing even one node makes them touching.
In Mason's rule, the determinant Δ begins with :: 1 minus the sum of all loop gains :: 1 plus the sum of all loop gains :: the product of all loop gains :: the sum of the path gains :: Products of pairs of nontouching loops are then added.
A forward path touches every loop in the graph. Its cofactor \(\Delta_k\) is :: 1 :: 0 :: Δ :: the sum of the loop gains :: Nothing is left after removing the touching loops.
The gain of a loop formed by G with negative feedback H is :: \(-GH\) :: \(GH\) :: \(1+GH\) :: \(-G/H\) :: The minus sign of the summing junction belongs to the loop.
A forward path may pass through any node :: only once :: twice at most :: any number of times :: only if it is a source :: Passing a node twice would include a loop.
Mason's rule replaces which procedure? :: Step-by-step block diagram reduction :: Partial fractions :: The Laplace transform :: The Routh table :: It gives the transfer function in one formula.
Setting \(\Delta(s)=0\) gives :: the characteristic equation :: the zeros of the system :: the steady-state error :: the dc gain :: Δ is the denominator of the transfer function.
In a signal-flow graph the signal at a node equals :: the sum of the signals entering it :: the product of the signals entering it :: the sum of the signals leaving it :: the largest signal entering it :: The full sum then travels along each outgoing branch.
Three loops all touch one another. How many product terms does Δ have? :: None :: One :: Two :: Three :: Products appear only for nontouching loops.
A source node has :: only outgoing branches :: only incoming branches :: one loop :: no branches :: It represents the input.
""")

@c.t(4)
def onep(r):
    g = [r.randint(1, 6) for _ in range(3)]; h = [r.choice([.5, 1, 2]), r.choice([.5, 1, 2])]; a, b = g[0] * g[1] * h[0], g[1] * g[2] * h[1]; P_ = g[0] * g[1] * g[2]; v = P_ / (1 + a + b)
    return N(r"A graph has one forward path with gain \(‹P_›\) and two touching loops with gains \(-‹a›\) and \(-‹b›\). Find the transfer function.", v, [P_ / (1 + a + b + a * b), P_ / abs(1 - a - b) if abs(abs(1 - a - b) - (1 + a + b)) > .1 and a + b != 1 else 2 * v, P_ / (a + b), P_, v / 2], "", r"\(\Delta=1-(-‹a›-‹b›)=‹1+a+b›\). No product term, because the loops touch. \(T=\frac{‹P_›}{‹1+a+b›}=\)‹ANS›.")
@c.t(4)
def nont(r):
    a, b, P_ = r.randint(1, 6), r.randint(1, 6), r.randint(10, 120); v = P_ / ((1 + a) * (1 + b))
    return N(r"A graph has one forward path with gain \(‹P_›\), which touches two loops with gains \(-‹a›\) and \(-‹b›\). The loops do not touch each other. Find the transfer function.", v, [P_ / (1 + a + b), P_ / (1 + a + b - a * b) if 1 + a + b - a * b > 0 else P_, P_ / (1 + a * b), P_ / (a * b) if a * b != (1 + a) * (1 + b) else 2 * v, v / 2], "", r"\(\Delta=1+‹a›+‹b›+(‹a›)(‹b›)=‹(1+a)*(1+b)›\). \(T=\frac{‹P_›}{‹(1+a)*(1+b)›}=\)‹ANS›.")
@c.t(4)
def twop(r):
    a, P1, P2 = r.randint(1, 9), r.randint(5, 60), r.randint(1, 9); v = (P1 + P2 * (1 + a)) / (1 + a)
    return N(r"Forward path 1 has gain \(‹P1›\) and touches the only loop, whose gain is \(-‹a›\). Forward path 2 has gain \(‹P2›\) and does not touch the loop. Find the transfer function.", v, [(P1 + P2) / (1 + a), P1 / (1 + a), P1 + P2, (P1 * (1 + a) + P2) / (1 + a), v / 2], "", r"\(\Delta=1+‹a›=‹1+a›\), \(\Delta_1=1\), \(\Delta_2=‹1+a›\). \(T=\frac{‹P1›+‹P2›(‹1+a›)}{‹1+a›}=\)‹ANS›.")
@c.t(4)
def three(r):
    a, b, d = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5); v = 1 + a + b + d + a * d
    return N(r"A graph has loops \(L_1=-‹a›\), \(L_2=-‹b›\) and \(L_3=-‹d›\). Only \(L_1\) and \(L_3\) do not touch. Find Δ.", v, [1 + a + b + d, (1 + a) * (1 + b) * (1 + d), 1 - a - b - d + a * d, 1 + a + b + d - a * d if a * d != 0 else 1, a * b * d + 1], "", r"\(\Delta=1-(L_1+L_2+L_3)+L_1L_3=1+‹a+b+d›+(‹a›)(‹d›)=\)‹ANS›.")
@c.t(4)
def sgraph(r):
    a, b, K = r.randint(1, 9), r.randint(1, 20), r.randint(1, 12); f = lambda n, d: L(tf(n, d)); d0 = r.choice([0, r.randint(1, 5)]); n = [d0, K] if d0 else [K]
    out = f"c={K}x_1" + (f"+{d0 if d0 > 1 else ''}x_2" if d0 else "")
    return Mc(r"Two integrators are in a chain: \(\dot x_1=x_2\) and \(\dot x_2=-‹b›x_1-‹a›x_2+r\), with \(‹out›\). Use Mason's rule to find \(C/R\).", [f(n, [1, a, b]), f(n, [1, -a, -b]), f(n, [1, b, a]) if a != b else f(n, [1, a + 1, b]), f([K, d0] if d0 else [1], [1, a, b]) if [K, d0] != n and (d0 or K != 1) else f([K + 1], [1, a, b]), f(n, [a, b]), f([b], [1, a, K])], r"The loops are \(-\frac{‹a›}{s}\) and \(-\frac{‹b›}{s^2}\), so \(\Delta=1+\frac{‹a›}{s}+\frac{‹b›}{s^2}\). Multiply top and bottom by \(s^2\) to get \(\frac{‹poly(n)›}{‹poly([1,a,b])›}\).")
@c.t(4)
def signs(r):
    g, h = r.randint(2, 20), r.choice([.1, .2, .5, 1, 2]); p = r.random() < .5; v = g / (1 - g * h) if p else g / (1 + g * h)
    if abs(1 - g * h) < .15: return signs(r)
    return N(r"A graph has the path \(R\to E\to C\) with gains 1 and \(‹g›\), and a branch from C to E with gain \(‹h if p else -h›\). Find \(C/R\).", v, [g / (1 + g * h) if p else g / (1 - g * h), g * h, g, -v, v / 2], "", r"The loop gain is \(L=‹g*h if p else -g*h›\). \(T=\frac{‹g›}{1-(‹g*h if p else -g*h›)}=\)‹ANS›.")
@c.t(4)
def eqs(r):
    a, b, d, e = r.randint(1, 6), r.randint(1, 6), r.choice([.1, .2, .5]), r.randint(1, 5); v = a * b / (1 + b * d)
    return N(r"\(x_1=‹a›r-‹d›x_2\) and \(x_2=‹b›x_1\). The output is \(x_2\). Find \(x_2/r\).", v, [a * b, a * b / abs(1 - b * d) if b * d != 1 else 3 * v, a * b / (1 + a * b * d) if a > 1 else 2 * v, a / (1 + b * d) if b > 1 else v / 3, v / 2], "", r"The path gain is \((‹a›)(‹b›)=‹a*b›\) and the loop gain is \(-(‹d›)(‹b›)=‹-d*b›\). \(T=\frac{‹a*b›}{1+‹b*d›}=\)‹ANS›.")
@c.t(4)
def cnt(r):
    k = r.choice([(r"three loops, none of which touch each other", 4, "3 pairs and 1 set of three"), (r"three loops, where only two pairs do not touch", 2, "2 pairs"), (r"four loops, where exactly one pair does not touch", 1, "1 pair"), (r"four loops, none of which touch each other", 11, "6 pairs, 4 sets of three and 1 set of four"), ("two loops that share one node", 0, "no products")])
    return N(r"A graph has ‹k[0]›. How many product terms (of two or more loop gains) does Δ contain?", k[1], [k[1] + 1, k[1] + 2, abs(k[1] - 1) if k[1] != 1 else 5, 2 * k[1] + 3, 7 if k[1] != 7 else 9], "", r"Products are formed only from nontouching loops: ‹k[2]›. The number is ‹ANS›.")
@c.t(4)
def fourg(r):
    g, h1, h2 = [r.randint(1, 5) for _ in range(4)], r.choice([.2, .5, 1]), r.choice([.2, .5, 1]); a, b, P_ = g[1] * h1, g[3] * h2, g[0] * g[1] * g[2] * g[3]; v = P_ / ((1 + a) * (1 + b))
    return N(r"\(G_1\) to \(G_4\) are \(‹g[0]›,\ ‹g[1]›,\ ‹g[2]›,\ ‹g[3]›\) in cascade. \(H_1=‹h1›\) is around \(G_2\) only and \(H_2=‹h2›\) around \(G_4\) only (both negative). Find \(C/R\).", v, [P_ / (1 + a + b), P_, P_ / (1 + P_ * h1 * h2), P_ / (1 + a * b), v / 2], "", r"\(L_1=-‹a›\) and \(L_2=-‹b›\) do not touch. \(\Delta=1+‹a+b›+‹a*b›=‹(1+a)*(1+b)›\). \(T=\frac{‹P_›}{‹(1+a)*(1+b)›}=\)‹ANS›.")
@c.t(4)
def masch(r):
    a, K = r.randint(1, 9), r.randint(1, 30); b = r.randint(0, 6); f = lambda p: L(poly(p) + "=0")
    return Mc(r"A graph has loops \(-\frac{‹K›}{s(s+‹a›)}\) and \(-\frac{‹b+1›}{s+‹a›}\), which touch. Find the characteristic equation.", [f([1, a + b + 1, K]), f([1, a, K]), f([1, a + b + 1, -K]), f([1, a - b - 1, -K]), f([1, a, K + b + 1])], r"\(\Delta=1+\frac{‹K›}{s(s+‹a›)}+\frac{‹b+1›}{s+‹a›}=0\). Multiply by \(s(s+‹a›)\): \(s(s+‹a›)+‹K›+‹b+1›s=0\).")

# ---------------------------------------------------------------- M5
c.module(5, "Poles, zeros and time response of first- and second-order systems", "Time response", "Nise Ch. 4", r"""
Read the natural response from the poles of a system
Find the time constant, rise time and settling time of a first-order system
Classify a second-order system and find overshoot, peak time and settling time
Go from a specification to pole positions, and decide when extra poles can be ignored
""", r"""
First-order system :: G(s)=\frac{K}{\tau s+1}=\frac{K/\tau}{s+1/\tau},\qquad c(t)=K\left(1-e^{-t/\tau}\right)
First-order times :: \tau=\frac1a,\qquad T_r=\frac{2.2}{a},\qquad T_s=\frac4a\qquad(\text{pole at }-a)
Standard second-order form :: G(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_ns+\omega_n^2}
Poles of the standard form :: s_{1,2}=-\zeta\omega_n\pm j\omega_n\sqrt{1-\zeta^2}=-\sigma_d\pm j\omega_d
Damped frequency and pole angle :: \omega_d=\omega_n\sqrt{1-\zeta^2},\qquad\zeta=\cos\theta
Underdamped step response :: c(t)=1-\frac{e^{-\zeta\omega_nt}}{\sqrt{1-\zeta^2}}\cos(\omega_dt-\phi),\qquad\phi=\tan^{-1}\frac{\zeta}{\sqrt{1-\zeta^2}}
Peak time :: T_p=\frac{\pi}{\omega_n\sqrt{1-\zeta^2}}=\frac{\pi}{\omega_d}
Settling time (2%) :: T_s\approx\frac{4}{\zeta\omega_n}=\frac{4}{\sigma_d}
Percent overshoot :: \%OS=100\,e^{-\zeta\pi/\sqrt{1-\zeta^2}}
Damping ratio from overshoot :: \zeta=\frac{-\ln(\%OS/100)}{\sqrt{\pi^2+\ln^2(\%OS/100)}}
Overshoot from the peak value :: \%OS=\frac{c_{max}-c_{final}}{c_{final}}\times100
Rise time (approximate) :: \omega_nT_r\approx1.76\zeta^3-0.417\zeta^2+1.039\zeta+1
Dominant pole rule :: \text{extra pole at }-\alpha_r\ \text{can be ignored if }\alpha_r\ge5\,\zeta\omega_n
""", r"""
Poles tell you how a system will move before you solve anything. This module links the position of the poles to the shape of the step response, in both directions.

# 5.1 Poles, zeros and response
- A **pole** of the input makes the **forced** response.
- A **pole** of the transfer function makes the **natural** response.
- A pole at −a on the real axis gives \(e^{-at}\). Farther left means faster.
- **Zeros** (and poles) set the sizes of the terms.
!splane | Pole position and the response it produces. | 560

# 5.2 First-order systems
@First-order system
@First-order times
where: \tau = time constant: time to reach 63.2% of the final value (s) ; T_r = rise time from 10% to 90% (s) ; T_s = settling time, to stay within 2% (s)
!first | Step response of a first-order system. | 460
To find the transfer function from a test: read the final value and the time at 63%.
ex: first-order system from a test
A unit step gives a final value of 0.6. The output reaches 0.379 (63%) at 0.2 s. Find G(s).
$ a&=\frac{1}{0.2}=5
$ \frac Ka&=0.6\ \Rightarrow\ K=3
ans: \(G(s)=\dfrac{3}{s+5}\)

# 5.3 Second-order systems: four types
@Standard second-order form
where: \omega_n = natural frequency: the frequency with no damping (rad/s) ; \zeta = damping ratio
| ζ | Type | Poles | Step response
| 0 | undamped | on the imaginary axis | oscillates forever
| 0 to 1 | **underdamped** | complex pair | overshoots, then settles
| 1 | critically damped | two equal, real | fastest with no overshoot
| above 1 | overdamped | two different, real | slow, no overshoot
!second | Step responses for different damping ratios. | 480
ex: classify
Classify 196/(s² + 14s + 196).
$ \omega_n&=\sqrt{196}=14,\qquad2\zeta\omega_n=14\ \Rightarrow\ \zeta=0.5
ans: underdamped

# 5.4 Underdamped systems
@Poles of the standard form
@Damped frequency and pole angle
where: \sigma_d = real part of the pole (size), sets the settling time ; \omega_d = imaginary part, sets the peak time ; \theta = angle of the pole from the **negative** real axis
@Underdamped step response
!specs | Peak time, overshoot and settling time of an underdamped response. | 480
@Peak time
@Settling time (2%)
@Percent overshoot
@Damping ratio from overshoot
@Overshoot from the peak value
@Rise time (approximate)
**What moves what:**
| Move the poles along | Stays the same | Changes
| a vertical line | settling time | overshoot, peak time
| a horizontal line | peak time | overshoot, settling time
| a ray from the origin | overshoot | peak time, settling time
!lines | Lines of constant settling time, peak time and overshoot. | 520
ex: response of a second-order system
G(s) = 100/(s² + 12s + 100). Find ζ, ω_n, %OS, T_p and T_s.
$ \omega_n&=10,\qquad\zeta=\frac{12}{2(10)}=0.6
$ \%OS&=100e^{-0.6\pi/0.8}=‹100*exp(-.75*pi)›\%
$ T_p&=\frac{\pi}{10(0.8)}=‹pi/8›\ \mathrm s
$ T_s&=\frac{4}{6}=‹4/6›\ \mathrm s
ans: about 9.5% overshoot, with a peak at 0.39 s and settled at 0.67 s
ex: from specifications to poles
Find the poles for 15% overshoot and a settling time of 2 s.
$ \zeta&=\frac{-\ln0.15}{\sqrt{\pi^2+\ln^20.15}}=‹-log(.15)/sqrt(pi**2+log(.15)**2)›
$ \sigma_d&=\frac42=2
$ \omega_d&=\sigma_d\tan(\cos^{-1}\zeta)=‹2*tan(acos(-log(.15)/sqrt(pi**2+log(.15)**2)))›
ans: s = −2 ± j‹sci(2*tan(acos(-log(.15)/sqrt(pi**2+log(.15)**2))))›

# 5.5 Extra poles and zeros
The formulas above are exact only for two poles and no zeros.
@Dominant pole rule
If the extra pole is at least five times farther left than the complex pair, its part dies out so quickly that the pair is **dominant**.
- An extra **pole** close to the pair makes the response slower.
- A **zero** in the left half plane makes it faster and increases the overshoot. The closer to the origin, the stronger the effect.
- A zero in the **right** half plane makes the output start in the wrong direction (a **nonminimum-phase** system).
- A zero very close to a pole nearly cancels it.
ex: is the approximation valid?
The poles are −3 ± j4 and −20. Can the third pole be ignored?
$ \frac{20}{3}=6.67\ge5
ans: yes. Use ζ = 0.6 and ω_n = 5 rad/s.

tip: Key ideas
- Real part of the pole: settling time. Imaginary part: peak time. Angle: overshoot.
- %OS depends only on ζ.
- \(T_s=4/\sigma_d\); \(T_p=\pi/\omega_d\).
- Poles far to the left can be ignored (5 times rule).

trap:
- Putting \(\omega_n\) where \(\omega_d\) belongs in the peak time.
- Reading \(2\zeta\omega_n\) as ζ.
- Using the overshoot formula for ζ ≥ 1. There is no overshoot.
- Forgetting to make the \(s^2\) coefficient 1 first.
""", r"""
The percent overshoot of a standard second-order system depends on :: the damping ratio only :: the natural frequency only :: both damping ratio and natural frequency :: the settling time :: Only ζ appears in the formula.
A second-order system with ζ = 1 is :: critically damped :: underdamped :: overdamped :: undamped :: It has two equal real poles.
The step response of a system overshoots and then settles. Its poles are :: a complex pair in the left half plane :: two different real poles :: on the imaginary axis :: in the right half plane :: This is the underdamped case.
Poles are moved along a vertical line in the s-plane. What stays the same? :: Settling time :: Peak time :: Percent overshoot :: Natural frequency :: The real part \(\sigma_d\) does not change.
Poles are moved along a line from the origin. What stays the same? :: Percent overshoot :: Peak time :: Settling time :: Damped frequency :: The angle, and so ζ, does not change.
In one time constant a first-order step response reaches about :: 63% of its final value :: 50% of its final value :: 90% of its final value :: 98% of its final value :: \(1-e^{-1}=0.632\).
A system with poles on the imaginary axis (a single pair) has a natural response that :: oscillates with constant size :: decays :: grows :: is constant :: This is the undamped case, ζ = 0.
When can a third real pole be ignored? :: When it is at least five times farther left than the dominant pair :: When it is closer to the origin than the pair :: Always :: When it is in the right half plane :: Its response has died out before the pair settles.
A step response first moves in the wrong direction. The system has :: a zero in the right half plane :: a pole in the right half plane :: no zeros :: two equal poles :: This is a nonminimum-phase system.
A real pole is moved farther to the left. Its part of the response :: dies out faster :: dies out more slowly :: grows :: oscillates :: \(e^{-at}\) with a larger a.
Adding a left-half-plane zero near the dominant poles :: increases the overshoot :: decreases the overshoot :: makes the system unstable :: does not change the response :: The zero adds a part proportional to the derivative.
The cosine of the angle between the negative real axis and the line to a complex pole equals :: the damping ratio :: the natural frequency :: the overshoot :: the damped frequency :: \(\cos\theta=\zeta\omega_n/\omega_n\).
The forced response of a system comes from the poles of :: the input :: the transfer function :: the feedback path :: the zeros :: The system poles give the natural response.
""")

Z = lambda r: r.choice([.2, .3, .4, .5, .6, .7, .8]); W = lambda r: r.choice([2, 3, 4, 5, 8, 10, 12, 20])
def so(r): z, w = Z(r), W(r); return z, w, float(sig(2 * z * w, 6)), w * w
@c.t(5)
def fo(r):
    a, k = r.choice([.5, 2, 4, 5, 8, 10, 20, 25, 50]), r.choice([0, 1, 2]); K = r.randint(1, 60); v = [1 / a, 2.2 / a, 4 / a][k]
    return N(r"Find the ‹['time constant','rise time','settling time'][k]› of \(G(s)=\frac{‹K›}{s+‹a›}\).", v, [[a, 4 / a, 2.2 / a, K / a], [1 / a, 4 / a, 2.2 * a, v / 2], [1 / a, 2.2 / a, 4 * a, v / 2]][k], "s", r"The pole is at \(-‹a›\). " + [r"\(\tau=\frac{1}{‹a›}=\)‹ANS›.", r"\(T_r=\frac{2.2}{‹a›}=\)‹ANS›.", r"\(T_s=\frac{4}{‹a›}=\)‹ANS›."][k])
@c.t(5)
def zw(r):
    z, w, b, d = so(r); k = r.random() < .5; v = z if k else w
    return N(r"Find the ‹'damping ratio' if k else 'natural frequency'› of \(\frac{‹d›}{s^2+‹b›s+‹d›}\).", v, [2 * z, b / d, z / 2, b / w / 4 + .01] if k else [d, b, w * math.sqrt(1 - z * z), b / 2], "" if k else "rad/s", r"\(\omega_n=\sqrt{‹d›}=‹w›\) rad/s. " + (r"\(\zeta=\frac{‹b›}{2(‹w›)}=\)‹ANS›." if k else r"The natural frequency is ‹ANS›."))
@c.t(5)
def osq(r):
    z, w, b, d = so(r); v = os_z(z)
    return N(r"Find the percent overshoot of \(\frac{‹d›}{s^2+‹b›s+‹d›}\) for a step input.", v, [100 * math.exp(-math.pi * z), 100 * (1 - z), 100 * math.exp(-z / math.sqrt(1 - z * z)), v / 2, 2 * v if v < 45 else v * .7], r"\%", r"\(\omega_n=‹w›\) and \(\zeta=\frac{‹b›}{2(‹w›)}=‹z›\). \(\%OS=100e^{-‹z›\pi/\sqrt{1-‹z›^2}}=\)‹ANS›.")
@c.t(5)
def tpq(r):
    z, w, b, d = so(r); k = r.random() < .5; wd = w * math.sqrt(1 - z * z); v = math.pi / wd if k else 4 / (z * w)
    return N(r"Find the ‹'peak time' if k else 'settling time'› of the step response of \(\frac{‹d›}{s^2+‹b›s+‹d›}\).", v, [math.pi / w, 4 / (z * w), 2 * math.pi / wd, 1 / wd] if k else [4 / b, 4 / w, math.pi / wd, 4 / wd], "s", r"\(\omega_n=‹w›\), \(\zeta=‹z›\). " + (r"\(\omega_d=‹w›\sqrt{1-‹z›^2}=‹wd›\) rad/s. \(T_p=\frac{\pi}{\omega_d}=\)‹ANS›." if k else r"\(T_s=\frac{4}{\zeta\omega_n}=\frac{4}{‹z*w›}=\)‹ANS›."))
@c.t(5)
def poleq(r):
    s, w = r.choice([(3, 4), (4, 3), (6, 8), (8, 6), (5, 12), (2, 5), (1, 3), (3, 7), (7, 24), (4, 10)]); k = r.choice([0, 1, 2, 3]); wn = math.hypot(s, w); z = s / wn; v = [z, wn, os_z(z), math.pi / w][k]
    return N(r"A system has poles at \(-‹s›\pm j‹w›\) and no zeros. Find its ‹['damping ratio','natural frequency','percent overshoot','peak time'][k]›.", v, [[w / wn if s != w else .5, s / w, z / 2, 1 - z if abs(1 - z - z) > .03 else .9], [s, w, s + w, wn * wn], [100 * math.exp(-math.pi * z), os_z(z) / 2, 100 * math.exp(-w / s), min(95, 1.5 * v)], [math.pi / wn, 4 / s, math.pi / s, 1 / w]][k], ["", "rad/s", r"\%", "s"][k], r"\(\omega_n=\sqrt{‹s›^2+‹w›^2}=‹wn›\) and \(\zeta=\frac{‹s›}{\omega_n}=‹z›\). " + [r"The damping ratio is ‹ANS›.", r"The natural frequency is ‹ANS›.", r"\(\%OS=100e^{-\pi(‹s›/‹w›)}=\)‹ANS›.", r"\(T_p=\frac{\pi}{‹w›}=\)‹ANS›."][k])
@c.t(5)
def zos(r):
    o = r.choice([1, 2, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50]); v = zeta_os(o)
    return N(r"What damping ratio gives \(‹o›\)% overshoot?", v, [-math.log(o / 100) / math.pi, 1 - o / 100, v / 2, math.sqrt(1 - v * v), v * v], "", r"\(\zeta=\frac{-\ln(‹o/100›)}{\sqrt{\pi^2+\ln^2(‹o/100›)}}=\frac{‹-math.log(o/100)›}{‹math.hypot(math.pi,math.log(o/100))›}=\)‹ANS›.")
@c.t(5)
def desp(r):
    o, Ts = r.choice([5, 10, 15, 20, 25, 30]), r.choice([.5, 1, 2, 4]); z = zeta_os(o); s = 4 / Ts; w = s * math.sqrt(1 - z * z) / z; f = lambda a, b: L(f"-{sci(a)}\\pm j{sci(b)}")
    return Mc(r"Where must the poles be for \(‹o›\)% overshoot and a settling time of \(‹Ts›\) s?", [f(s, w), f(w, s), f(s, s / z), f(1 / Ts, w / 4), f(s, w / 2)], r"\(\zeta=‹z›\). \(\sigma_d=\frac{4}{‹Ts›}=‹s›\). \(\omega_d=\sigma_d\frac{\sqrt{1-\zeta^2}}{\zeta}=‹w›\) rad/s.")
@c.t(5)
def cls(r):
    k = r.choice([0, 1, 2, 3]); w = r.choice([2, 3, 4, 5, 6, 8, 10]); b = [0, w, 2 * w, 3 * w][k]; o = ["undamped", "underdamped", "critically damped", "overdamped"]; d = f"s^2+{b}s+{w*w}" if b else f"s^2+{w*w}"
    return Mc(r"Classify the step response of \(\frac{‹w*w›}{‹d›}\).", [o[k]] + [x for i, x in enumerate(o) if i != k], r"\(\omega_n=‹w›\) and \(\zeta=\frac{‹b›}{2(‹w›)}=‹b/2/w›\).")
@c.t(5)
def pkv(r):
    A, z = r.choice([1, 2, 5, 10, 24]), Z(r); o = os_z(z) / 100; k = r.random() < .5; pk = float(sig(A * (1 + o), 4))
    if k: return N(r"A step response settles at \(‹A›\) and has a damping ratio of \(‹z›\). Find its peak value.", A * (1 + o), [A * o, A * (1 + o / 2), A * (1 + z), A, 2 * A], "", r"\(\%OS=‹100*o›\%\). \(c_{max}=‹A›(1+‹o›)=\)‹ANS›.")
    v = 100 * (pk - A) / A; return N(r"A step response peaks at \(‹pk›\) and settles at \(‹A›\). Find the percent overshoot.", v, [100 * (pk - A) / pk, 100 * (pk - A) if A > 1 else v / 2, v * 1.5, 100 - v], r"\%", r"\(\%OS=\frac{‹pk›-‹A›}{‹A›}\times100=\)‹ANS›.")
@c.t(5)
def ident(r):
    f, t = r.choice([.5, .8, 2, 4, 5, 10]), r.choice([.02, .05, .1, .25, .5, 2]); a = 1 / t; K = f * a; g = lambda n, d: L(tf([n], [1, d]))
    return Mc(r"A unit step gives a final value of \(‹f›\). The output reaches 63.2% of it in \(‹t›\) s. Find \(G(s)\).", [g(K, a), g(f, a) if f != K else g(2 * K, a), g(K, t) if t != a else g(K, 2 * a), g(f, t), g(a, K) if a != K else g(a, 3 * a), g(K / 2, a)], r"\(a=\frac1\tau=‹a›\). The dc gain is \(\frac Ka=‹f›\), so \(K=‹K›\).")
@c.t(5)
def motz(r):
    z, w, J = r.choice([.4, .5, .6, .7]), r.choice([2, 4, 5, 10]), r.choice([1, 2, 5]); K, D = J * w * w, 2 * z * w * J; Ts, o = 4 / (z * w), r.choice([5, 10, 20]); zz = zeta_os(o); sd = 4 / r.choice([1, 2, 4]); wn = sd / zz; k = r.random() < .5; v = 2 * sd * J if k else wn * wn * J; T_ = 4 / sd
    return N(r"A shaft with \(J=‹J›\ \mathrm{kg\,m^2}\) has a spring K and damper D. Find ‹'D' if k else 'K'› for \(‹o›\)% overshoot and \(T_s=‹T_›\) s.", v, [sd * J, 2 * wn * J, v / 2, 2 * v] if k else [wn * J, sd * sd * J, v / 2, 2 * v], r"N\,m\,s/rad" if k else r"N\,m/rad", r"\(\zeta\omega_n=\frac{4}{‹T_›}=‹sd›\) and \(\zeta=‹zz›\), so \(\omega_n=‹wn›\) rad/s. " + (r"\(D=2\zeta\omega_nJ=\)‹ANS›." if k else r"\(K=\omega_n^2J=\)‹ANS›."))
@c.t(5)
def domp(r):
    s, w = r.choice([(2, 3), (3, 4), (1, 2), (4, 6), (2, 5)]); m = r.choice([2, 3, 6, 8, 10]); p = s * m; ok = m >= 5
    return Mc(r"The closed-loop poles are \(-‹s›\pm j‹w›\) and \(-‹p›\) (no zeros). Can the real pole be ignored?", ["Yes, it is ‹m› times farther left than the pair" if ok else "No, it is only ‹m› times farther left than the pair", "No, it is only ‹m› times farther left than the pair" if ok else "Yes, it is ‹m› times farther left than the pair", "Yes, a real pole can always be ignored", "No, a third pole can never be ignored"], r"Compare the real parts: \(\frac{‹p›}{‹s›}=‹m›\). The rule asks for at least 5.")

# ---------------------------------------------------------------- M6
c.module(6, "Routh-Hurwitz stability", "Stability", "Nise Ch. 6", r"""
Say when a system is stable, unstable or marginally stable from its poles
Build a Routh table and count the poles in the right half plane
Handle a zero in the first column and a row of zeros
Find the range of gain for stability and the frequency of oscillation
""", r"""
Stable system :: \text{all closed-loop poles in the left half plane}
Necessary condition :: \text{all coefficients of the characteristic polynomial present, with the same sign}
Routh table, first new row :: b_1=\frac{a_{n-1}a_{n-2}-a_na_{n-3}}{a_{n-1}},\qquad b_2=\frac{a_{n-1}a_{n-4}-a_na_{n-5}}{a_{n-1}}
Routh-Hurwitz criterion :: \text{poles in the right half plane}=\text{sign changes in the first column}
Second-order test :: s^2+a_1s+a_0:\quad a_1\gt0,\ a_0\gt0
Third-order test :: a_3s^3+a_2s^2+a_1s+a_0:\quad\text{all}\gt0\ \text{and}\ a_2a_1\gt a_3a_0
Zero in the first column :: 0\to\epsilon\quad(\epsilon\text{ small and positive})
Row of zeros :: P(s)=\text{row above},\qquad\text{replace the zeros by the coefficients of }\frac{dP}{ds}
Marginal gain, third order :: s^3+as^2+bs+K:\quad K_{max}=ab,\qquad\omega=\sqrt b
""", r"""
An unstable system runs away until something breaks or saturates. Stability therefore comes before every other goal. The Routh-Hurwitz test answers the question **without finding the poles**.

# 6.1 What stability means
Look at the natural response as time goes on.
| System | Natural response | Closed-loop poles
| Stable | dies out | all in the left half plane
| Unstable | grows | at least one in the right half plane, **or** repeated poles on the imaginary axis
| Marginally stable | neither: constant or steady oscillation | single poles on the imaginary axis, the rest on the left
@Stable system
In terms of input and output: a system is stable if **every** bounded input gives a bounded output (BIBO).
The poles that matter are those of the **closed** loop. An open loop that is stable can give an unstable closed loop.

# 6.2 A quick look
@Necessary condition
If one coefficient is missing or has a different sign, the system is certainly **not** stable. But having them all positive is not enough for order 3 and above; then build the table.

# 6.3 The Routh table
Write the coefficients in the first two rows, taking every second one. For \(a_4s^4+a_3s^3+a_2s^2+a_1s+a_0\):
| Row | Column 1 | Column 2 | Column 3
| \(s^4\) | \(a_4\) | \(a_2\) | \(a_0\)
| \(s^3\) | \(a_3\) | \(a_1\) | 0
| \(s^2\) | \(b_1\) | \(b_2=a_0\) | 0
| \(s^1\) | \(c_1\) | 0 | 0
| \(s^0\) | \(a_0\) | 0 | 0
Each new entry comes from the two rows above it: (first of the lower × next of the upper − first of the upper × next of the lower) / first of the lower.
@Routh table, first new row
@Routh-Hurwitz criterion
You may multiply or divide a whole row by a **positive** number to keep the figures small.
ex: count the right-half-plane poles
Test s³ + 4s² + 6s + 60.
$ s^3:&\quad1\qquad6
$ s^2:&\quad4\qquad60\ \to\ 1\qquad15
$ s^1:&\quad\frac{1(6)-1(15)}{1}=-9
$ s^0:&\quad15
ans: the first column is 1, 1, −9, 15. Two sign changes: two poles in the right half plane, unstable.
For low orders the table gives short rules.
@Second-order test
@Third-order test

# 6.4 Special case 1: a zero in the first column only
You cannot divide by zero. Replace it with a small positive number ε, finish the table, and then let ε go to 0 to read the signs.
@Zero in the first column
ex: zero in the first column
Test s⁴ + s³ + 2s² + 2s + 3.
$ s^4:&\quad1\qquad2\qquad3
$ s^3:&\quad1\qquad2
$ s^2:&\quad0\to\epsilon\qquad3
$ s^1:&\quad\frac{2\epsilon-3}{\epsilon}\to-\infty
$ s^0:&\quad3
ans: the signs are +, +, +, −, +. Two changes: two poles in the right half plane.

# 6.5 Special case 2: a whole row of zeros
This happens when the polynomial has roots that are symmetric about the origin, often a pair on the imaginary axis.
1. Take the row **above** the zeros. It gives the **auxiliary polynomial** P(s), with every second power.
2. Differentiate P(s) and use its coefficients in place of the zeros.
3. Continue the table.
@Row of zeros
P(s) divides the original polynomial exactly, so its roots are poles of the system. From the P(s) row down, **no** sign change means its roots all lie on the imaginary axis.
ex: row of zeros
Test s⁴ + 3s³ + 6s² + 12s + 8.
$ s^4:&\quad1\qquad6\qquad8
$ s^3:&\quad3\qquad12\ \to\ 1\qquad4
$ s^2:&\quad2\qquad8\ \to\ 1\qquad4
$ s^1:&\quad0\qquad0\quad\Rightarrow\ P(s)=s^2+4,\quad P'(s)=2s\ \to\ 2
$ s^0:&\quad4
ans: no sign changes. Two poles at ±j2 and two in the left half plane: marginally stable.

# 6.6 Range of gain
Leave K in the table and ask that every entry in the first column be positive.
ex: gain for stability
G(s) = K/[s(s + 3)(s + 6)] with unity feedback. Find the range of K and the frequency at the limit.
$ &s^3+9s^2+18s+K=0
$ s^1:&\quad\frac{162-K}{9}\gt0\ \Rightarrow\ K\lt162
$ s^0:&\quad K\gt0
$ &9s^2+162=0\ \Rightarrow\ s=\pm j\sqrt{18}=\pm j4.243
ans: 0 < K < 162. At K = 162 the system oscillates at 4.243 rad/s.
@Marginal gain, third order
Routh can also test a **settling time**: replace s by \(s'-\sigma\). If the new polynomial is stable, all poles lie to the left of −σ.

tip: Key ideas
- Stable means every closed-loop pole is in the left half plane.
- The number of sign changes equals the number of right-half-plane poles.
- A row of zeros points to poles that are symmetric about the origin.
- At the edge of stability the auxiliary polynomial gives the oscillation frequency.

trap:
- Testing the open-loop denominator instead of \(1+GH=0\).
- Leaving out a zero for a missing coefficient in the first two rows.
- Reading a change from + to − to + as one change. It is two.
- Dividing a row by a negative number.
""", r"""
The Routh-Hurwitz criterion counts :: poles in the right half plane :: zeros in the right half plane :: poles at the origin :: poles in the left half plane that are complex :: The count equals the sign changes in the first column.
A characteristic polynomial has a missing power of s. The system is :: not stable :: stable :: critically damped :: of type 1 :: A stable polynomial has every power present with the same sign.
All coefficients of a cubic polynomial are positive. The system is :: possibly unstable; a Routh table is needed :: certainly stable :: certainly unstable :: marginally stable :: Positive coefficients are necessary but not sufficient above second order.
The first column of a Routh table is 1, 4, −2, 5. How many poles are in the right half plane? :: 2 :: 1 :: 0 :: 3 :: The sign changes twice: + to −, then − to +.
A full row of zeros in the Routh table shows that :: some poles are symmetric about the origin :: the system is certainly stable :: a calculation error was made :: all poles are real :: A pair on the imaginary axis is the usual case.
A system with a single pair of poles on the imaginary axis and the rest on the left is :: marginally stable :: stable :: unstable :: overdamped :: The natural response keeps oscillating with constant size.
Repeated poles on the imaginary axis make a system :: unstable :: marginally stable :: stable :: critically damped :: The response contains \(t\cos\omega t\), which grows.
When only the first element of a row is zero, you :: replace it with a small positive number ε :: differentiate the row above :: stop, because the system is stable :: delete the row :: Let ε go to zero at the end to find the signs.
When a whole row is zero, it is replaced by :: the coefficients of the derivative of the auxiliary polynomial :: ones :: the row two places above :: ε in every place :: The auxiliary polynomial is formed from the row above the zeros.
Which poles decide the stability of a feedback system? :: The closed-loop poles :: The open-loop poles :: The open-loop zeros :: The poles of the sensor only :: They are the roots of \(1+GH=0\).
Multiplying a row of the Routh table by a positive constant :: does not change the conclusion :: reverses the signs :: adds a pole :: makes the test invalid :: Signs in the first column stay the same.
By the BIBO definition a system is stable if :: every bounded input gives a bounded output :: a step input gives a bounded output :: the output is always zero :: its gain is less than 1 :: One bad bounded input is enough to show that it is not stable.
""")

@c.t(6)
def r3(r):
    a, b, d = r.randint(1, 10), r.randint(1, 20), r.randint(1, 120); n = 2 if a * b < d else 0
    if a * b == d: return r3(r)
    o = [f"Stable, {n} poles in the right half plane".replace("0 poles", "no poles") if n == 0 else "Unstable, 2 poles in the right half plane"]; al = ["Stable, no poles in the right half plane", "Unstable, 2 poles in the right half plane", "Unstable, 1 pole in the right half plane", "Marginally stable, 2 poles on the imaginary axis"]
    return Mc(r"Test \(‹poly([1,a,b,d])›\) with a Routh table.", o + [x for x in al if x != o[0]], r"The \(s^1\) entry is \(\frac{(‹a›)(‹b›)-‹d›}{‹a›}=‹(a*b-d)/a›\). The first column is \(1,\ ‹a›,\ ‹(a*b-d)/a›,\ ‹d›\), with ‹n› sign changes.")
@c.t(6)
def b1(r):
    a = [r.randint(1, 9) for _ in range(5)]; v = (a[1] * a[2] - a[0] * a[3]) / a[1]
    if v == 0: return b1(r)
    return N(r"Find the first entry of the \(s^2\) row of the Routh table of \(‹poly(a)›\).", v, [-v, (a[0] * a[3] - a[1] * a[4]) / a[1], a[1] * a[2] - a[0] * a[3] if a[1] > 1 else 2 * v, a[2], v / 2], "", r"\(b_1=\frac{(‹a[1]›)(‹a[2]›)-(‹a[0]›)(‹a[3]›)}{‹a[1]›}=\)‹ANS›.")
@c.t(6)
def cnt4(r):
    p = [1] + [r.randint(1, 9) for _ in range(4)]; b = (p[1] * p[2] - p[3]) / p[1]
    if abs(b) < .01: return cnt4(r)
    d = (b * p[3] - p[1] * p[4]) / b
    if abs(d) < .01: return cnt4(r)
    n = rhp(p); return N(r"How many roots of \(‹poly(p)›\) are in the right half plane?", n, [x for x in (0, 1, 2, 3, 4) if x != n], "", r"The first column is \(1,\ ‹p[1]›,\ ‹b›,\ ‹d›,\ ‹p[4]›\). The number of sign changes is ‹ANS›.")
@c.t(6)
def kr(r):
    a, b = r.randint(1, 9), r.randint(1, 12); s, q = a + b, a * b; k = r.random() < .6; v = s * q if k else math.sqrt(q)
    return N(r"\(G(s)=\frac{K}{s(s+‹a›)(s+‹b›)}\) with unity feedback. Find the ‹'largest K before the system becomes unstable' if k else 'frequency of oscillation at the limit of stability'›.", v, [q, s, q / s, s + q, 2 * v] if k else [q, s, math.sqrt(s * q), v / 2], "" if k else "rad/s", r"\(s^3+‹s›s^2+‹q›s+K=0\). " + (r"The \(s^1\) row needs \(‹s›(‹q›)-K\gt0\). \(K_{max}=\)‹ANS›." if k else r"At \(K=‹s*q›\) the \(s^2\) row gives \(‹s›s^2+‹s*q›=0\). \(\omega=\sqrt{‹q›}=\)‹ANS›."))
@c.t(6)
def krz(r):
    a, b, z = r.randint(1, 5), r.randint(1, 6), r.randint(1, 30); s, q = a + b, a * b
    if z <= s: z = s + r.randint(1, 10)
    v = s * q / (z - s)
    return N(r"\(G(s)=\frac{K(s+‹z›)}{s(s+‹a›)(s+‹b›)}\) with unity feedback. Find the largest K for stability.", v, [s * q, s * q / z, q / (z - s), 2 * v, v / 2], "", r"\(s^3+‹s›s^2+(‹q›+K)s+‹z›K=0\). Stability needs \(‹s›(‹q›+K)\gt‹z›K\), so \(‹s*q›\gt‹z-s›K\). \(K_{max}=\)‹ANS›.")
@c.t(6)
def row0(r):
    w, a, b = r.randint(1, 6), r.randint(1, 5), r.randint(1, 6); p = np.polymul([1, 0, w * w], [1, a, b]); p = [int(x) for x in p]
    return N(r"\(‹poly(p)›\) gives a row of zeros in the Routh table. At what frequency can the system oscillate?", w, [w * w if w > 1 else 3, math.sqrt(b) if b != w * w else w + 1, a if a != w else a + 2, w / 2, w + 3], "rad/s", r"The row above the zeros is \(‹b›s^2+‹b*w*w›\) (before any scaling). Set it to zero: \(s=\pm j‹w›\). \(\omega=\)‹ANS›.")
@c.t(6)
def sc(r):
    n = r.randint(4, 5); s = [1] + [r.choice([1, -1]) for _ in range(n - 1)]; v = [x * r.choice([.5, 1, 2, 3, 4, 6, 7.5, 12]) for x in s]; k = sum(1 for x, y in zip(s, s[1:]) if x != y); t = ",\\ ".join(map(sci, v))
    return N(r"The first column of a Routh table is \(‹t›\). How many poles are in the right half plane?", k, [x for x in (sum(1 for q in s if q < 0), 0, 1, 2, 3, 4) if x != k], "", r"Count the changes of sign from one entry to the next. The number is ‹ANS›.")
@c.t(6)
def k2(r):
    a, b = r.randint(2, 10), r.randint(1, 20); k = r.choice([0, 1])
    if k: v = a; return N(r"For what K is \(s^2+(‹a›-K)s+‹b›\) marginally stable?", v, [0, b if b != a else b + 1, -a, a / 2, 2 * a], "", r"The s term must disappear. \(‹a›-K=0\), so \(K=\)‹ANS›.")
    v = a * b; return N(r"\(s^3+‹a›s^2+‹b›s+K=0\). Find the value of K at which the system is marginally stable.", v, [a + b, b / a if a != 1 else 3, a * a * b if a > 1 else 2 * v, b * b + .5, v / 2], "", r"The \(s^1\) entry is \(\frac{(‹a›)(‹b›)-K}{‹a›}\). It is zero when \(K=\)‹ANS›.")
@c.t(6)
def rng(r):
    a, b, d = r.randint(2, 9), r.randint(3, 12), r.randint(0, 20); m = a * b - d
    if m <= 0 or d == 0: return rng(r)
    f = lambda lo, hi: L(rf"{sci(lo)}\lt K\lt{sci(hi)}")
    return Mc(r"Find the range of K for which \(s^3+‹a›s^2+‹b›s+(K+‹d›)=0\) has only left-half-plane roots.", [f(-d, m), f(0, m), f(-d, a * b), f(0, a * b), f(-m, d) if m != d else f(-m, 2 * d)], r"The last term: \(K+‹d›\gt0\). The \(s^1\) row: \((‹a›)(‹b›)-K-‹d›\gt0\), so \(K\lt‹m›\).")
@c.t(6)
def quick(r):
    ps = [([1, r.randint(1, 9), -r.randint(1, 9), r.randint(1, 9)], "a coefficient is negative"), ([1, 0, r.randint(1, 9), r.randint(1, 9)], "a power of s is missing")]; p, w = r.choice(ps); a, b = r.randint(2, 6), r.randint(2, 9)
    good, bad = [1, a, b, a * b - 1], [1, a, b, a * b + r.randint(1, 9)]
    return Mc(r"Which polynomial has all its roots in the left half plane?", [L(poly(good)), L(poly(bad)), L(poly(p)), L(poly([1, r.randint(1, 9), 0, r.randint(1, 9)]))], r"For a cubic, all coefficients must be positive and \(a_2a_1\gt a_0\). Only \(‹poly(good)›\) passes: \((‹a›)(‹b›)=‹a*b›\gt‹a*b-1›\).")
@c.t(6)
def relst(r):
    p, q, s = r.randint(1, 6), r.randint(1, 6), r.randint(1, 3); b, d = p + q, p * q; B, D = b - 2 * s, d - b * s + s * s; f = lambda *x: L("s'^2" + "".join((("+" if v > 0 else "-") + (sci(abs(v)) if abs(v) != 1 or t == "" else "") + t) if v else "" for v, t in zip(x, ("s'", ""))))
    if B == 0 or D == 0: return relst(r)
    return Mc(r"To test whether the poles of \(s^2+‹b›s+‹d›\) lie to the left of \(-‹s›\), put \(s=s'-‹s›\). What polynomial results?", [f(B, D), f(b + 2 * s, d + b * s + s * s), f(B, d), f(b - s, D) if s else f(b, D), f(-B, D)], r"\((s'-‹s›)^2+‹b›(s'-‹s›)+‹d›\). The s' term is \(‹b›-2(‹s›)=‹B›\) and the constant is \(‹s*s›-‹b*s›+‹d›=‹D›\).")

# ---------------------------------------------------------------- M7
c.module(7, "Steady-state error", "Steady-state error", "Nise Ch. 7", r"""
Find the steady-state error of a unity feedback system for step, ramp and parabolic inputs
Find the system type and its static error constants
Choose a gain to meet an error specification
Handle disturbances, nonunity feedback and sensitivity
""", r"""
Error, unity feedback :: E(s)=\frac{R(s)}{1+G(s)},\qquad e(\infty)=\lim_{s\to0}\frac{sR(s)}{1+G(s)}
Error from the closed loop :: e(\infty)=\lim_{s\to0}sR(s)\left[1-T(s)\right]
Position constant and step error :: K_p=\lim_{s\to0}G(s),\qquad e_{step}(\infty)=\frac{1}{1+K_p}
Velocity constant and ramp error :: K_v=\lim_{s\to0}sG(s),\qquad e_{ramp}(\infty)=\frac{1}{K_v}
Acceleration constant and parabola error :: K_a=\lim_{s\to0}s^2G(s),\qquad e_{parabola}(\infty)=\frac{1}{K_a}
System type :: G(s)=\frac{K(s+z_1)\cdots}{s^n(s+p_1)\cdots}:\quad\text{type}=n
Scaled inputs :: r=Au(t),\ Atu(t),\ \tfrac12At^2u(t):\quad\frac{A}{1+K_p},\ \frac{A}{K_v},\ \frac{A}{K_a}
Error due to a disturbance :: e_D(\infty)=-\lim_{s\to0}\frac{sG_2(s)}{1+G_1(s)G_2(s)}D(s)
Step disturbance :: e_D(\infty)=-\frac{1}{\lim_{s\to0}\frac{1}{G_2(s)}+\lim_{s\to0}G_1(s)}
Nonunity feedback, equivalent G :: G_e(s)=\frac{G(s)}{1+G(s)H(s)-G(s)}
Sensitivity :: S_{F:P}=\frac{P}{F}\frac{\partial F}{\partial P},\qquad S_{T:G}=\frac{1}{1+GH}
""", r"""
When all the motion has died out, how far is the output from where it should be? That distance is the **steady-state error**. It has a meaning only for a **stable** system, so check stability first.

# 7.1 The three test inputs
| Input | r(t) | R(s) | Real example
| Step | u(t) | \(1/s\) | move to a new position and stay
| Ramp | t u(t) | \(1/s^2\) | follow something at constant speed
| Parabola | ½t² u(t) | \(1/s^3\) | follow something that accelerates
!inputs | Following a step, a ramp and a parabola, with a constant error. | 600

# 7.2 Error of a unity feedback system
Use \(E=R-C\) and the final value theorem.
@Error, unity feedback
@Error from the closed loop
Look at the first formula: the error becomes zero only if G(s) grows without limit as s goes to 0. That needs an **integrator**, a pole at the origin, in the forward path.

# 7.3 Static error constants
@Position constant and step error
@Velocity constant and ramp error
@Acceleration constant and parabola error
A larger constant means a smaller error.
@Scaled inputs

# 7.4 System type
@System type
where: n = number of pure integrators in the forward path
| Input | Type 0 | Type 1 | Type 2
| Step | \(\dfrac{1}{1+K_p}\) | 0 | 0
| Ramp | ∞ | \(\dfrac{1}{K_v}\) | 0
| Parabola | ∞ | ∞ | \(\dfrac1{K_a}\)
Each integrator lets the system follow one more level of input with no error. But each one also makes it harder to keep the loop stable.
ex: a type 0 and a type 1 system
Find the errors for a unit step and a unit ramp: (a) G = 90(s + 4)/[(s + 2)(s + 9)], (b) G = 60(s + 3)(s + 5)/[s(s + 2)(s + 9)].
$ \text{(a)}\quad K_p&=\frac{90(4)}{18}=20,\quad e_{step}=\frac1{21}=‹1/21›,\quad e_{ramp}=\infty
$ \text{(b)}\quad K_p&=\infty,\quad e_{step}=0,\quad K_v=\frac{60(3)(5)}{18}=50,\quad e_{ramp}=0.02
ans: the integrator in (b) removes the step error
ex: choose the gain
G(s) = K(s + 4)/[s(s + 5)(s + 8)(s + 10)]. Find K for a 10% error with a ramp.
$ \frac{1}{K_v}&=0.1\ \Rightarrow\ K_v=10=\frac{4K}{5(8)(10)}
$ K&=\frac{10(400)}{4}=1000
ans: K = 1000. A Routh table confirms that the loop is stable at this gain.
What a specification such as \(K_v=500\) tells you: the system is stable, it is type 1, a ramp is the test input, and the error is 1/500 of the ramp's slope.

# 7.5 Disturbances
A disturbance D enters between the controller \(G_1\) and the plant \(G_2\).
@Error due to a disturbance
@Step disturbance
To make this error small, increase the gain of \(G_1\) (the part **before** the disturbance), not of \(G_2\). An integrator in \(G_1\) removes the error of a step disturbance completely.
ex: step disturbance
G₁ = 500 and G₂ = 1/[s(s + 8)]. Find the error due to a unit step disturbance.
$ e_D(\infty)&=-\frac{1}{0+500}=-0.002
ans: −0.002. The integrator in G₂ does not help here; only G₁ counts.

# 7.6 Nonunity feedback
If H(s) is not 1, change the system to an equal one with unity feedback. Then use the type and constants of \(G_e\).
@Nonunity feedback, equivalent G
ex: nonunity feedback
G = 60/[s(s + 8)] and H = 1/(s + 3). Find the type and the step error.
$ G_e&=\frac{60(s+3)}{s^3+11s^2+24s+60-60s-180}=\frac{60(s+3)}{s^3+11s^2-36s-120}
$ K_p&=\frac{180}{-120}=-1.5,\qquad e_{step}=\frac{1}{1-1.5}=-2
ans: type 0. The error is −2: the output (3) is larger than the input, because the sensor has a dc gain of only 1/3.

# 7.7 Sensitivity
Parts change with age and temperature. Sensitivity is the percentage change of a result divided by the percentage change of the part.
@Sensitivity
With a large loop gain, changes in G hardly matter. Changes in the **sensor** H are not reduced, so buy a good sensor.

tip: Key ideas
- Type = number of integrators in G (unity feedback).
- Step needs type 1 for zero error, ramp type 2, parabola type 3.
- Larger error constants mean smaller errors.
- For disturbances, put gain or an integrator before the point where they enter.

trap:
- Finding the error of an unstable system.
- Counting integrators in the closed loop. Count them in G(s).
- Using \(1/K_p\) for a step. It is \(1/(1+K_p)\).
- Forgetting the size A of the input, or the ½ in the parabola.
""", r"""
The type of a unity feedback system is the number of :: integrators in the forward path :: poles of the closed loop :: zeros of G(s) :: feedback loops :: It is the power n of s in the denominator of G(s).
A type 1 system follows a unit step with an error of :: zero :: \(1/K_v\) :: \(1/(1+K_p)\) :: infinity :: One integrator makes \(K_p\) infinite.
A type 0 system is asked to follow a ramp. Its error is :: infinite :: zero :: \(1/K_v\), finite :: \(1/(1+K_p)\) :: \(K_v=0\), so the error keeps growing.
A type 1 system follows a ramp with an error of :: \(1/K_v\) :: zero :: infinity :: \(1/K_a\) :: The error is constant and gets smaller as \(K_v\) grows.
What is the smallest type that gives zero error for a ramp? :: Type 2 :: Type 0 :: Type 1 :: Type 3 :: Two integrators make \(K_v\) infinite.
Before calculating a steady-state error, you must check that the system is :: stable :: underdamped :: of second order :: of type 1 :: An unstable output never settles.
The effect of a step disturbance on the error is reduced by increasing :: the gain before the point where the disturbance enters :: the gain after that point :: the size of the reference :: the sampling time :: \(e_D=-1/[1/G_2(0)+G_1(0)]\).
The units of \(K_v\) are :: 1/s :: s :: no unit :: 1/s² :: It is s times G(s), so it has the unit of frequency.
Adding an integrator to the forward path improves the steady-state error but usually :: makes the system less stable :: makes it a type 0 system :: removes the overshoot :: lowers the number of poles :: It adds 90° of phase lag.
The specification \(K_p=1000\) tells you that the system is :: type 0, tested with a step :: type 1, tested with a ramp :: type 2, tested with a parabola :: unstable :: Only a type 0 system has a finite, nonzero \(K_p\).
In a loop with high loop gain, the output is most sensitive to changes in :: the sensor H :: the plant G :: the controller gain :: the load :: \(T\approx1/H\) when GH is large.
A system with nonunity feedback can be analysed with error constants after :: changing it to an equivalent unity feedback form :: removing the feedback :: squaring G(s) :: setting G(s) to 1 :: \(G_e=G/(1+GH-G)\).
""")

@c.t(7)
def kpe(r):
    K, z, a, b, A = r.randint(5, 200), r.randint(1, 9), r.randint(1, 12), r.randint(1, 12), r.choice([1, 1, 5, 10]); kp = K * z / (a * b); v = A / (1 + kp)
    return N(r"\(G(s)=\frac{‹K›(s+‹z›)}{(s+‹a›)(s+‹b›)}\) with unity feedback. Find the steady-state error for a step of size ‹A›.", v, [A / kp, A * kp / (1 + kp), 0, A / (1 + K), v / 2], "", r"\(K_p=\frac{‹K›(‹z›)}{(‹a›)(‹b›)}=‹kp›\). \(e(\infty)=\frac{‹A›}{1+‹kp›}=\)‹ANS›.")
@c.t(7)
def kve(r):
    K, z, a, b, A = r.randint(5, 200), r.randint(1, 9), r.randint(1, 12), r.randint(1, 12), r.choice([1, 1, 2, 5]); kv = K * z / (a * b); v = A / kv
    if (a + b) * (a * b + K) <= K * z: return kve(r)
    return N(r"\(G(s)=\frac{‹K›(s+‹z›)}{s(s+‹a›)(s+‹b›)}\) with unity feedback (stable). Find the steady-state error for \(r(t)=‹str(A) if A>1 else ''›t\,u(t)\).", v, [A / (1 + kv), kv, 0, A / K, v / 2], "", r"\(K_v=\lim_{s\to0}sG(s)=\frac{‹K›(‹z›)}{(‹a›)(‹b›)}=‹kv›\). \(e(\infty)=\frac{‹A›}{‹kv›}=\)‹ANS›.")
@c.t(7)
def kae(r):
    K, z, a, A = r.randint(5, 200), r.randint(1, 9), r.randint(10, 20), r.choice([1, 2, 5, 10]); ka = K * z / a; k = r.random() < .5; v = 2 * A / ka if k else 1 / ka
    return N((r"\(G(s)=\frac{‹K›(s+‹z›)}{s^2(s+‹a›)}\) with unity feedback (stable). Find the steady-state error for \(r(t)=‹A›t^2u(t)\)." if k else r"\(G(s)=\frac{‹K›(s+‹z›)}{s^2(s+‹a›)}\) with unity feedback (stable). Find the steady-state error for a unit parabola \(\frac12t^2u(t)\)."), v, [A / ka if k else 2 / ka, ka, 0, v / 3, 1 / (1 + ka)], "", r"\(K_a=\lim_{s\to0}s^2G(s)=\frac{‹K›(‹z›)}{‹a›}=‹ka›\). " + (r"\(‹A›t^2=\frac12(‹2*A›)t^2\). \(e(\infty)=\frac{‹2*A›}{‹ka›}=\)‹ANS›." if k else r"\(e(\infty)=\frac{1}{‹ka›}=\)‹ANS›."))
@c.t(7)
def desK(r):
    z, a, b, e = r.randint(1, 9), r.randint(1, 12), r.randint(1, 12), r.choice([1, 2, 4, 5, 10, 20]); w = r.random() < .5; v = (100 / e) * a * b / z if w else (100 / e - 1) * a * b / z
    if w and (a + b) * (a * b + v) <= v * z: return desK(r)
    return N(r"\(G(s)=\frac{K(s+‹z›)}{‹'s' if w else ''›(s+‹a›)(s+‹b›)}\) with unity feedback. Find K for a \(‹e›\)% error with a unit ‹'ramp' if w else 'step'›.", v, [(100 / e) * z / (a * b), 100 / e, v / 2, 2 * v, e * a * b / z], "", (r"\(K_v=\frac{1}{‹e/100›}=‹100/e›=\frac{‹z›K}{‹a*b›}\). " if w else r"\(\frac{1}{1+K_p}=‹e/100›\), so \(K_p=‹100/e-1›=\frac{‹z›K}{‹a*b›}\). ") + r"\(K=\)‹ANS›.")
@c.t(7)
def typ(r):
    n = r.choice([0, 1, 2, 3]); K, a, b = r.randint(1, 60), r.randint(1, 9), r.randint(1, 9); d = ["", "s", "s^2", "s^3"][n]
    return Mc(r"What type is the unity feedback system with \(G(s)=\frac{‹K›(s+‹a+b›)}{‹d›(s+‹a›)(s^2+‹b›s+‹a+9›)}\)?", [f"Type {n}"] + [f"Type {i}" for i in range(5) if i != n], r"Count the factors of s in the denominator of G(s). There ‹'is 1' if n==1 else 'are '+str(n)›.")
@c.t(7)
def tabl(r):
    n, k = r.choice([0, 1, 2]), r.choice([0, 1, 2]); I = ["step", "ramp", "parabola"][k]; o = ["zero", "finite and not zero", "infinite"]; v = o[0] if k < n else o[1] if k == n else o[2]
    A = r.choice([1, 2, 3, 5, 10])
    return Mc(r"A stable type ‹n› system follows a ‹I› input of size ‹A›. What is its steady-state error?", [v] + [x for x in o if x != v] + ["it depends on the damping ratio"], "A type n system has zero error for inputs below its level, a finite error at its level, and an infinite error above it. Step is level 0, ramp level 1, parabola level 2.")
@c.t(7)
def distq(r):
    g1, g2, a = r.choice([10, 20, 50, 100, 200]), r.randint(1, 20), r.randint(1, 20); integ = r.random() < .4; v = -1 / g1 if integ else -1 / (a / g2 + g1); d = f"s(s+{a})" if integ else f"s+{a}"
    return N(r"\(G_1=‹g1›\) and \(G_2=\frac{‹g2›}{‹d›}\) with unity feedback. Find the steady-state error due to a unit step disturbance between them.", v, [-v, -g2 / a, -g1 / (1 + g1), v / 2, 2 * v], "", r"\(\lim\frac{1}{G_2}=‹0 if integ else a/g2›\) and \(\lim G_1=‹g1›\). \(e_D=-\frac{1}{‹0 if integ else a/g2›+‹g1›}=\)‹ANS›.")
@c.t(7)
def fromT(r):
    b, d = r.randint(2, 15), r.randint(4, 60); n = r.choice([d, max(1, d - r.randint(1, 3))]); w = n == d; v = b / d if w else 1 - n / d; I = "ramp" if w else "step"
    return N(r"\(T(s)=\frac{‹n›}{s^2+‹b›s+‹d›}\) is the closed-loop transfer function of a unity feedback system. Find the error for a unit ‹I›.", v, [d / b, 0, v / 2, 2 * v, 1 / d if d != b else .5] if w else [n / d, 0, b / d, v / 2, 1 / (1 + d)], "", (r"\(1-T(s)=\frac{s^2+‹b›s}{s^2+‹b›s+‹d›}\). With \(R=\frac{1}{s^2}\), \(e(\infty)=\frac{‹b›}{‹d›}=\)‹ANS›." if w else r"\(e(\infty)=1-T(0)=1-\frac{‹n›}{‹d›}=\)‹ANS›."))
@c.t(7)
def nonu(r):
    g, a, h = r.choice([10, 20, 50, 100]), r.randint(1, 10), r.choice([.5, .8, .9, 2, 4]); T_ = g / (a + g * h); v = 1 - T_
    if abs(v) < .02: return nonu(r)
    return N(r"\(G(s)=\frac{‹g›}{s+‹a›}\) and \(H=‹h›\). Find \(e(\infty)=r-c\) for a unit step.", v, [a / (a + g * h), T_, -v, 1 / (1 + g / a), v / 2], "", r"\(T(0)=\frac{‹g›}{‹a›+‹g*h›}=‹T_›\). \(e(\infty)=1-‹T_›=\)‹ANS›.")
@c.t(7)
def senG(r):
    K, a, h = r.choice([5, 10, 20, 50, 100]), r.randint(1, 10), r.choice([1, 1, .5, 2]); v = a / (a + K * h)
    return N(r"\(G(s)=\frac{‹K›}{s+‹a›}\) and \(H=‹h›\). Find the sensitivity of the closed-loop dc gain to changes in K.", v, [1, K * h / (a + K * h), 1 / (1 + K * h) if a != 1 else v / 2, -v, 2 * v], "", r"\(S=\frac{1}{1+GH}\) at \(s=0\). \(S=\frac{1}{1+‹K*h/a›}=\)‹ANS›.")
@c.t(7)
def kvsec(r):
    w, z = r.choice([2, 4, 5, 10]), r.choice([.4, .5, .6, .7, .8]); a, K = 2 * z * w, w * w; v = w / (2 * z)
    return N(r"\(G(s)=\frac{‹K›}{s(s+‹a›)}\) with unity feedback. Find its velocity constant \(K_v\).", v, [K, a, 1 / v, v / 2, w], "s^{-1}", r"\(K_v=\lim_{s\to0}sG(s)=\frac{‹K›}{‹a›}=\)‹ANS›.")

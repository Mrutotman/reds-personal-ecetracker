from fcs_core import *

def rl(p, z):
    """Asymptote centre and count, and real-axis breakaway points for K = -1/G with real poles p and zeros z (values, e.g. -3)."""
    n = len(p) - len(z); s = (sum(p) - sum(z)) / n if n else None
    N_, D_ = np.poly(z) if z else np.array([1.0]), np.poly(p); q = np.polysub(np.polymul(np.polyder(D_), N_), np.polymul(D_, np.polyder(N_))) if len(N_) > 1 else np.polyder(D_)
    b = [x.real for x in np.roots(q) if abs(x.imag) < 1e-7 and sum(1 for a in [*p, *z] if a > x.real) % 2 == 1]
    return n, s, b
fr = lambda *x: fac(*x)

# ---------------------------------------------------------------- M8
c.module(8, "Root locus", "Root locus", "Nise Ch. 8, 9", r"""
Say what the root locus shows and test whether a point is on it
Sketch a locus: branches, real-axis segments, asymptotes, breakaway points and axis crossings
Find angles of departure and the gain at any point
Design with gain, and choose between lag, lead, PI and PD compensation
""", r"""
Magnitude and angle criteria :: \lvert KG(s)H(s)\rvert=1,\qquad\angle KG(s)H(s)=(2k+1)180^\circ
Angle at a point :: \sum\angle(\text{from zeros})-\sum\angle(\text{from poles})=(2k+1)180^\circ
Gain at a point :: K=\frac{\prod\text{distances to the poles}}{\prod\text{distances to the zeros}}
Real-axis rule :: \text{the locus lies left of an odd number of real poles and zeros}
Asymptotes :: \sigma_a=\frac{\sum\text{finite poles}-\sum\text{finite zeros}}{n-m},\qquad\theta_a=\frac{(2k+1)180^\circ}{n-m}
Breakaway and break-in points :: \frac{dK}{d\sigma}=0\ \text{with}\ K=-\frac{1}{G(\sigma)H(\sigma)}
Transition method :: \sum_i\frac{1}{\sigma-z_i}=\sum_j\frac{1}{\sigma-p_j}
Crossing the imaginary axis :: \begin{gathered}\text{Routh row of zeros, or solve}\\1+KG(j\omega)H(j\omega)=0\end{gathered}
Angle of departure from a complex pole :: \begin{aligned}\theta_d=180^\circ&+\sum\angle(\text{from zeros})\\&-\sum\angle(\text{from the other poles})\end{aligned}
Damping line :: \theta=\cos^{-1}\zeta\ \text{from the negative real axis}
PI and lag compensators :: G_{PI}=K\,\frac{s+z_c}{s},\qquad G_{lag}=K\,\frac{s+z_c}{s+p_c}\ (z_c\gt p_c),\qquad\frac{K_{v,new}}{K_{v,old}}=\frac{z_c}{p_c}
PD and lead compensators :: G_{PD}=K(s+z_c),\qquad G_{lead}=K\,\frac{s+z_c}{s+p_c}\ (p_c\gt z_c)
""", r"""
Turn up the gain of a loop and its closed-loop poles move. The **root locus** is the path they follow as K goes from 0 to infinity. One sketch shows stability, speed and overshoot for every gain at once.

# 8.1 What is on the locus?
The closed-loop poles satisfy \(1+KG(s)H(s)=0\), so \(KG(s)H(s)=-1\). A complex number equal to −1 has size 1 and an angle that is an odd multiple of 180°.
@Magnitude and angle criteria
The **angle** decides whether a point is on the locus. The **magnitude** then gives the gain there.
@Angle at a point
@Gain at a point
where: \text{distances} = lengths of the lines drawn from each open-loop pole or zero to the point
ex: is the point on the locus?
G(s) = K/[s(s + 4)], H = 1. Test s = −2 + j3 and find K.
$ \angle\text{ from pole }0&=180^\circ-\tan^{-1}\tfrac32=123.7^\circ
$ \angle\text{ from pole }-4&=\tan^{-1}\tfrac32=56.3^\circ
$ -(123.7^\circ+56.3^\circ)&=-180^\circ
$ K&=\sqrt{2^2+3^2}\,\sqrt{2^2+3^2}=13
ans: it is on the locus, with K = 13

# 8.2 Rules for the sketch
Let n be the number of finite open-loop poles and m the number of finite zeros.
1. **Branches**: as many as there are poles.
2. **Symmetry**: the locus is symmetric about the real axis.
3. **Start and end**: it starts at the open-loop poles (K = 0) and ends at the zeros (K = ∞). If there are fewer zeros than poles, n − m branches go to infinity.
4. **Real axis**: see the rule below. Complex poles and zeros do not count, because their angles cancel.
5. **Asymptotes**: the branches that go to infinity follow straight lines.
@Real-axis rule
@Asymptotes
| n − m | Asymptote angles
| 1 | 180°
| 2 | ±90°
| 3 | ±60°, 180°
| 4 | ±45°, ±135°
!locus | Root locus of K/[s(s + 2)(s + 5)] with its asymptotes, breakaway point and axis crossings. | 500

# 8.3 Refining the sketch
**Breakaway and break-in points.** Two branches meet on the real axis and leave it. K is largest there along that part of the axis (or smallest, for a break-in point).
@Breakaway and break-in points
@Transition method
Keep only the solution that lies on the locus.
**Crossing the imaginary axis.** This is the limit of stability.
@Crossing the imaginary axis
**Angle of departure.** It tells which way a branch leaves a complex pole. For the angle of arrival at a complex zero, exchange poles and zeros and change the sign.
@Angle of departure from a complex pole
ex: complete sketch
G(s) = K/[s(s + 2)(s + 5)], H = 1.
$ \text{real axis}&:\ [-2,\,0]\ \text{and}\ (-\infty,\,-5]
$ \sigma_a&=\frac{0-2-5}{3}=-2.333,\qquad\theta_a=\pm60^\circ,\,180^\circ
$ K&=-(\sigma^3+7\sigma^2+10\sigma)\ \Rightarrow\ 3\sigma^2+14\sigma+10=0
$ \sigma&=‹(-14+sqrt(76))/6›\ \text{or}\ ‹(-14-sqrt(76))/6›\ \text{(not on the locus)}
$ s^3+7s^2+10s+K&=0:\ K=70,\qquad\omega=\sqrt{10}=3.162
ans: it breaks away at ‹sci((-14+sqrt(76))/6)›, crosses at ±j3.162, and is stable for 0 < K < 70

# 8.4 Designing with gain
Draw the line for the wanted damping ratio. Where it crosses the locus are the dominant poles; the magnitude rule gives K.
@Damping line
Then check that the second-order approximation holds: the other poles must be at least five times farther left, or nearly cancelled by zeros.
ex: gain for a damping ratio
For G(s) = K/[s(s + 6)] find K for ζ = 0.6, and the settling time.
$ \sigma_d&=3\ \text{(the locus is the vertical line at }-3)
$ \omega_n&=\frac{3}{0.6}=5,\qquad K=\omega_n^2=25
$ T_s&=\frac43=1.333\ \mathrm s
ans: K = 25. The settling time cannot be improved by gain alone.

# 8.5 Compensators
If no gain meets all the goals, add poles and zeros to change the locus.
| Compensator | Adds | Improves | Side effect
| PI | pole at 0, zero near it | steady-state error becomes 0 | needs an active circuit; slow tail
| Lag | pole and zero close to 0 | steady-state error, by \(z_c/p_c\) | passive; slow tail
| PD | a zero | transient response | amplifies noise
| Lead | a zero and a far pole | transient response | passive; less noise
| PID or lag-lead | both | both | more parts
@PI and lag compensators
@PD and lead compensators
A lag pair very near the origin hardly moves the dominant poles, because its two angles almost cancel. A lead zero pulls the locus to the left, which makes the response faster.
ex: lag compensator
A type 1 system has K_v = 4. Choose a lag pole of 0.01 to raise K_v to 40.
$ \frac{z_c}{p_c}&=\frac{40}{4}=10\ \Rightarrow\ z_c=0.1
ans: \(G_c=\dfrac{s+0.1}{s+0.01}\)

tip: Key ideas
- The locus starts at poles and ends at zeros.
- Angle: is the point on it? Magnitude: what is K?
- Real axis: left of an odd count.
- Lag for error, lead for speed.

trap:
- Plotting the closed-loop poles as the starting points. The locus starts at the **open-loop** poles.
- Subtracting the wrong way round in \(\sigma_a\). It is poles minus zeros.
- Accepting a breakaway point that is not on the locus.
- Counting complex poles in the real-axis rule.
""", r"""
The root locus shows how the closed-loop poles move as which quantity changes? :: The gain K :: The frequency ω :: The time t :: The input size :: K goes from 0 to infinity.
The branches of a root locus start at the :: open-loop poles :: open-loop zeros :: closed-loop zeros :: origin :: At K = 0 the closed-loop poles equal the open-loop poles.
The branches of a root locus end at the :: open-loop zeros or infinity :: open-loop poles :: imaginary axis :: breakaway points :: At very large K the closed-loop poles go to the zeros.
How many branches does the locus of a system with 4 poles and 1 zero have? :: 4 :: 1 :: 3 :: 5 :: One branch for each open-loop pole.
A system has 4 poles and 1 zero. How many branches go to infinity? :: 3 :: 4 :: 1 :: 5 :: \(n-m=4-1\).
A point on the real axis is on the locus (K > 0) if the number of real poles and zeros to its right is :: odd :: even :: zero :: equal to n − m :: Each adds 180°, so an odd number gives an odd multiple of 180°.
Which condition decides whether a point lies on the root locus? :: The angle condition :: The magnitude condition :: The final value theorem :: The Routh condition :: The magnitude condition then gives the value of K.
The point where the locus crosses the imaginary axis gives :: the gain at the limit of stability :: the steady-state error :: the breakaway gain :: the dc gain :: Beyond this gain the poles are in the right half plane.
The root locus is always symmetric about the :: real axis :: imaginary axis :: origin :: asymptotes :: Complex poles of a real system come in conjugate pairs.
A lag compensator is used mainly to improve the :: steady-state error :: settling time :: peak time :: rise time :: It raises the error constant by the ratio \(z_c/p_c\).
A lead compensator is used mainly to improve the :: transient response :: steady-state error :: system type :: disturbance rejection at dc :: It moves the locus to the left.
Adding a zero to the open loop in the left half plane tends to pull the locus :: to the left :: to the right :: to the origin :: onto the imaginary axis :: This makes the system faster and more stable.
At a breakaway point on the real axis, the gain K along that segment is :: at its maximum :: at its minimum :: zero :: infinite :: The gain rises from both poles until the two branches meet.
""")

@c.t(8)
def asy(r):
    n, m = r.choice([(3, 0), (3, 1), (4, 1), (4, 0), (4, 2)]); p = [0] + [-x for x in sorted(r.sample(range(1, 13), n - 1))]; z = [-x for x in r.sample([x for x in range(1, 15) if -x not in p], m)]; k, s, b = rl(p, z); num = "K" + (fac(*sorted(z, reverse=True)) if z else "")
    return N(r"\(G(s)=\frac{‹num›}{‹fac(*p)›}\) with unity feedback. Where do the asymptotes meet on the real axis?", s, [-s, sum(p) / k if z else sum(p) / n - 1, (sum(p) + sum(z)) / k if z else sum(p) / (n - 1), (sum(p) - sum(z)) / n if m else sum(p) / (n + 1), s / 2], "", r"\(\sigma_a=\frac{\sum p-\sum z}{n-m}=\frac{(‹sum(p)›)-(‹sum(z)›)}{‹n›-‹m›}=\)‹ANS›.")
@c.t(8)
def ang(r):
    n, m = r.choice([(2, 0), (3, 0), (4, 0), (3, 1), (4, 1), (5, 1), (4, 2), (5, 2), (5, 0), (6, 2)]); A = {2: "±90°", 3: "±60° and 180°", 4: "±45° and ±135°", 5: "±36°, ±108° and 180°"}
    return Mc(r"An open-loop system has ‹n› finite poles and ‹m› finite zero‹'' if m==1 else 's'›. What are the asymptote angles of its root locus?", [A[n - m]] + [v for k, v in A.items() if k != n - m], r"\(\theta_a=\frac{(2k+1)180^\circ}{n-m}=\frac{(2k+1)180^\circ}{‹n-m›}\).")
@c.t(8)
def brk(r):
    a, b = sorted(r.sample(range(1, 13), 2)); two = r.random() < .3; p = [0, -a] if two else [0, -a, -b]; v = rl(p, [])[2][0]; o = -(a + b) / 3
    return N(r"\(G(s)=\frac{K}{‹fac(*p)›}\) with unity feedback. Find the breakaway point.", v, [-a, v - a * .4, o if abs(o - v) > .05 and not two else -a / 3, -v, -(a + b) / 2], "", r"\(K=-(‹poly(np.poly(p)).replace('s',chr(92)+'sigma ')›)\). Set \(\frac{dK}{d\sigma}=0\): \(‹poly(np.polyder(np.poly(p))).replace('s',chr(92)+'sigma ')›=0\). The root between \(-‹a›\) and 0 is \(\sigma=\)‹ANS›.")
@c.t(8)
def cros(r):
    a, b = r.sample(range(1, 13), 2); w = r.random() < .5; v = math.sqrt(a * b) if w else (a + b) * a * b
    return N(r"The root locus of \(\frac{K}{s(s+‹a›)(s+‹b›)}\) crosses the imaginary axis. Find the ‹'frequency' if w else 'gain'› there.", v, [a * b, a + b, math.sqrt(a + b) if a + b != a * b else 3 * v, v / 2] if w else [a * b, a + b, math.sqrt(a * b), v / 2, 2 * v], "rad/s" if w else "", r"\(s^3+‹a+b›s^2+‹a*b›s+K=0\). The Routh row of zeros appears at \(K=‹a+b›(‹a*b›)=‹(a+b)*a*b›\), with \(s=\pm j\sqrt{‹a*b›}\). The answer is ‹ANS›.")
@c.t(8)
def kpt(r):
    a = r.choice([4, 6, 8, 10]); w = r.randint(1, 9); s = complex(-a / 2, w); v = abs(s) * abs(s + a)
    return N(r"The point \(s=-‹a/2›+j‹w›\) is on the root locus of \(\frac{K}{s(s+‹a›)}\). Find K.", v, [math.sqrt(v), a / 2 * w, (a / 2) ** 2 if abs((a / 2) ** 2 - v) > .05 * v else v * 3, a * w, v / 2], "", r"Multiply the distances to the poles. \(K=\sqrt{‹a/2›^2+‹w›^2}\,\sqrt{‹a/2›^2+‹w›^2}=\)‹ANS›.")
@c.t(8)
def kax(r):
    a, b = sorted(r.sample(range(1, 13), 2)); z = b + r.randint(1, 5); x = r.choice([.25, .5, .75]) * a; hz = r.random() < .5; v = x * (a - x) * (b - x) / ((z - x) if hz else 1); num = f"K(s+{z})" if hz else "K"
    return N(r"For \(G(s)=\frac{‹num›}{s(s+‹a›)(s+‹b›)}\) with unity feedback, what K puts a closed-loop pole at \(s=-‹x›\)?", v, [x * (a + x) * (b + x) / ((z + x) if hz else 1), 1 / v if abs(1 / v - v) > .05 * v else 3 * v, x * (a - x) * (b - x) * ((z - x) if hz else 2), v / 2, a * b / (z if hz else 1)], "", r"\(K=\frac{(‹x›)(‹a-x›)(‹b-x›)}{‹z-x if hz else 1›}=\)‹ANS›.")
@c.t(8)
def dep(r):
    s, w = r.randint(1, 4), r.randint(1, 5); z = r.choice([x for x in range(1, 9)]); q = r.choice([x for x in range(0, 9)]); P0 = complex(-s, w)
    if z == s or q == s: return dep(r)
    az, ap = math.degrees(cmath.phase(P0 + z)), math.degrees(cmath.phase(P0 + q)); v = (180 + az - ap - 90 + 180) % 360 - 180; qd = fac(-q) if q else "s"; b, d = 2 * s, s * s + w * w
    f = lambda x: (x + 180) % 360 - 180
    return N(r"\(G(s)H(s)=\frac{K(s+‹z›)}{‹qd›(s^2+‹b›s+‹d›)}\). Find the angle of departure from the pole at \(-‹s›+j‹w›\).", v, [f(180 - az + ap - 90), f(v + 90), f(v + 180), f(-v), f(v / 2)], r"^\circ", r"The zero gives \(‹az›^\circ\), the pole at \(-‹q›\) gives \(‹ap›^\circ\), and the conjugate pole gives \(90^\circ\). \(\theta_d=180^\circ+‹az›^\circ-‹ap›^\circ-90^\circ=\)‹ANS› (after removing full turns).")
@c.t(8)
def seg(r):
    v = sorted(r.sample(range(1, 11), 3)); a, b, d = v; k = r.choice([0, 1]); f = lambda *x: ", ".join(x); I = lambda p, q: L(rf"[-{q},\ -{p}]" if p else rf"[-{q},\ 0]"); inf = lambda q: L(rf"(-\infty,\ -{q}]")
    if k: g = rf"\frac{{K(s+{b})}}{{s(s+{a})(s+{d})}}"; right = I(0, a) + " and " + I(b, d); ot = [I(a, b) + " and " + inf(d), I(0, a) + " and " + inf(d), I(b, d) + " only", I(0, a) + " only"]
    else: g = rf"\frac{{K}}{{s(s+{a})(s+{b})(s+{d})}}"; right = I(0, a) + " and " + I(b, d); ot = [I(a, b) + " and " + inf(d), I(0, a) + " and " + inf(d), I(0, a) + " only", I(0, d)]
    return Mc(r"Which parts of the real axis are on the root locus of \(‹g›\) (\(K\gt0\))?", [right] + ot, "Count the real poles and zeros to the right of each segment. The locus lies where the number is odd: between the first and second, and between the third and fourth.")
@c.t(8)
def lagc(r):
    k0, m, p = r.choice([1, 2, 4, 5, 8, 12]), r.choice([5, 8, 10, 20]), r.choice([.001, .005, .01, .02]); w = r.random() < .5
    if w: return N(r"A system has \(K_v=‹k0›\). A lag compensator has its pole at \(-‹p›\). Where must its zero be to give \(K_v=‹k0*m›\)?", -p * m, [p * m, -p / m, -m, -p * m / 2], "", r"\(\frac{z_c}{p_c}=\frac{‹k0*m›}{‹k0›}=‹m›\). \(z_c=‹m›(‹p›)\), so the zero is at \(s=\)‹ANS›.")
    return N(r"A lag compensator \(\frac{s+‹p*m›}{s+‹p›}\) is added to a type 1 system with a ramp error of \(‹1/k0›\). Find the new ramp error (same K).", 1 / k0 / m, [m / k0, 1 / k0, p * m / k0 if abs(p * m - 1 / m) > .05 / m else 3 / k0 / m, 2 / k0 / m], "", r"\(K_v\) grows by \(\frac{‹p*m›}{‹p›}=‹m›\). The error becomes \(\frac{‹1/k0›}{‹m›}=\)‹ANS›.")
@c.t(8)
def angz(r):
    z, w, a = r.choice([.4, .5, .6, .7, .707, .8]), r.choice([1, 2, 3, 5]), 0; k = r.random() < .5; v = math.degrees(math.acos(z)) if k else 180 - math.degrees(math.acos(z))
    return N(r"At what angle ‹'from the negative' if k else 'from the positive'› real axis is the radial line for \(\zeta=‹z›\)?", v, [math.degrees(math.asin(z)), 180 - v, z * 90, 90 + math.degrees(math.asin(z)) / 2, v / 2], r"^\circ", r"\(\cos^{-1}‹z›=‹math.degrees(math.acos(z))›^\circ\) from the negative real axis. The answer is ‹ANS›.")
@c.t(8)
def pdc(r):
    s, w, a, b = r.choice([2, 3, 4]), r.choice([2, 3, 4, 5, 6]), r.randint(1, 6), 0; P0 = complex(-s, w); ph = -(math.degrees(cmath.phase(P0)) + math.degrees(cmath.phase(P0 + a))); need = (-180 - ph) % 360
    if not 10 < need < 85 : return pdc(r)
    x = w / math.tan(math.radians(need)); v = -(s + x)
    return N(r"\(G(s)=\frac{K}{s(s+‹a›)}\). Where must a PD zero be placed so that the locus passes through \(-‹s›+j‹w›\)?", v, [-(s - x) if abs(s - x) > .2 else -2 * s - x, -v, -x, -(s + w * math.tan(math.radians(need))), v / 2], "", r"The poles give \(‹ph›^\circ\), so the zero must add \(‹need›^\circ\). \(\tan‹need›^\circ=\frac{‹w›}{z_c-‹s›}\), so \(z_c=‹-v›\) and the zero is at \(s=\)‹ANS›.")

# ---------------------------------------------------------------- M9
c.module(9, "Frequency response: Bode and Nyquist", "Bode & Nyquist", "Nise Ch. 10, 11", r"""
Find the magnitude and phase of a transfer function at any frequency
Sketch Bode plots with straight-line approximations
Use the Nyquist criterion to decide closed-loop stability
Find gain margin, phase margin and bandwidth, and link them to the transient response
""", r"""
Frequency response :: M(\omega)=\lvert G(j\omega)\rvert,\qquad\phi(\omega)=\angle G(j\omega)
Decibels :: 20\log_{10}M
Factor (s + a) :: \text{break at }\omega=a:\quad\text{slope}+20\ \mathrm{dB/dec},\quad\text{phase }0\to90^\circ
Integrator and differentiator :: \frac1s:\ -20\ \mathrm{dB/dec},\ -90^\circ,\qquad s:\ +20\ \mathrm{dB/dec},\ +90^\circ
Second-order factor :: \omega_n^2/(s^2+2\zeta\omega_ns+\omega_n^2):\quad-40\ \mathrm{dB/dec}\ \text{after }\omega_n,\quad\text{phase }0\to-180^\circ
Error at a corner :: \text{first order: }3.01\ \mathrm{dB},\qquad\text{second order: }-20\log_{10}(2\zeta)\ \mathrm{dB}
Nyquist criterion :: Z=P-N
Gain margin :: G_M=\frac{1}{\lvert G(j\omega_{180})H(j\omega_{180})\rvert},\qquad G_M(\mathrm{dB})=-20\log_{10}\lvert GH(j\omega_{180})\rvert
Phase margin :: \Phi_M=180^\circ+\angle GH(j\omega_{\Phi})\quad\text{where }\lvert GH(j\omega_{\Phi})\rvert=1
Phase margin and damping :: \Phi_M=\tan^{-1}\frac{2\zeta}{\sqrt{-2\zeta^2+\sqrt{1+4\zeta^4}}}\approx100\,\zeta
Resonant peak :: M_p=\frac{1}{2\zeta\sqrt{1-\zeta^2}},\qquad\omega_p=\omega_n\sqrt{1-2\zeta^2}
Bandwidth, second order :: \omega_{BW}=\omega_n\sqrt{(1-2\zeta^2)+\sqrt{4\zeta^4-4\zeta^2+2}}
Bandwidth and settling time :: \omega_{BW}=\frac{4}{T_s\zeta}\sqrt{(1-2\zeta^2)+\sqrt{4\zeta^4-4\zeta^2+2}}
Time delay :: e^{-j\omega T}:\ \text{gain }1,\quad\text{phase }-\omega T\ \mathrm{rad}
""", r"""
Feed a sine wave into a stable linear system. After a while the output is a sine wave of the **same frequency**, with a new size and a phase shift. How these two change with frequency is the frequency response. It can be measured in a laboratory without knowing any equation.

# 9.1 Magnitude and phase
Put \(s=j\omega\).
@Frequency response
Multiply the magnitudes of the factors and add their angles.
@Decibels
ex: one frequency
G(s) = 20/[(s + 2)(s + 5)]. Find M and φ at ω = 3 rad/s.
$ M&=\frac{20}{\sqrt{4+9}\,\sqrt{25+9}}=‹20/sqrt(13*34)›
$ \phi&=-\tan^{-1}\tfrac32-\tan^{-1}\tfrac35=‹-degrees(atan(1.5)+atan(.6))›^\circ
ans: M = ‹sci(20/sqrt(13*34))› (‹sci(20*log10(20/sqrt(13*34)))› dB), φ = ‹sci(-degrees(atan(1.5)+atan(.6)))›°

# 9.2 Bode plots
Plot the gain in dB and the phase in degrees against the **logarithm** of ω. Multiplication becomes addition, and each factor is nearly two straight lines.
@Factor (s + a)
@Integrator and differentiator
A pole does the opposite of a zero: −20 dB/dec and 0 to −90°. The phase line of a first-order factor runs from 0.1a to 10a, with 45° at the break.
@Second-order factor
@Error at a corner
| Factor | Slope after the break | Phase at the break | Final phase
| zero (s + a) | +20 dB/dec | +45° | +90°
| pole 1/(s + a) | −20 dB/dec | −45° | −90°
| pole pair | −40 dB/dec | −90° | −180°
| 1/s | −20 dB/dec everywhere | −90° always | −90°
| gain K | 0 | 0 | 0
Steps for a sketch:
1. Write each factor as \((s/a+1)\) and collect the constant.
2. Find the gain and slope at low frequency.
3. At each break frequency change the slope.
4. Draw the phase of each factor and add.
!bode | Bode plot of 100/[s(s + 10)]: straight lines and true curve. | 520
ex: starting value and slopes
G(s) = 200(s + 2)/[s(s + 10)(s + 40)]. Describe the magnitude sketch.
$ G(s)&=\frac{200(2)}{10(40)}\cdot\frac{(s/2+1)}{s(s/10+1)(s/40+1)}=\frac{1\,(s/2+1)}{s(s/10+1)(s/40+1)}
$ \text{at }\omega&=0.1:\quad20\log_{10}\frac{1}{0.1}=20\ \mathrm{dB}
ans: start at 20 dB with −20 dB/dec; 0 dB/dec from ω = 2; −20 from 10; −40 from 40

# 9.3 The Nyquist criterion
Draw \(GH(j\omega)\) in the complex plane for all ω, from −∞ to ∞, as one closed curve. Count how it circles the point **−1**.
@Nyquist criterion
where: Z = closed-loop poles in the right half plane ; P = open-loop poles in the right half plane ; N = **counterclockwise** turns around −1 (clockwise turns are negative)
The closed loop is stable when Z = 0. If the open loop is already stable (P = 0), the rule is simple: **the curve must not go around −1**.
!nyq | The same loop at three gains, near the point −1. Solid: ω from 0 to ∞. Dashed: the mirror image. | 600
Poles of GH on the imaginary axis (such as an integrator) need a small detour around them; this adds a very large arc that closes the curve.
ex: Nyquist count
GH has one pole in the right half plane. Its Nyquist curve circles −1 once counterclockwise. Is the closed loop stable?
$ Z=P-N=1-1=0
ans: stable, although the open loop is not

# 9.4 Gain margin and phase margin
They tell how far a stable system is from the edge.
@Gain margin
@Phase margin
- **Gain margin**: how much the gain can grow before instability. Read it where the phase is −180°.
- **Phase margin**: how much more phase lag can be added. Read it where the gain is 0 dB.
!margins | Gain margin and phase margin on a Bode plot. | 520
For the usual (minimum-phase) loop both must be positive. Common targets are a phase margin of 45° to 60° and a gain margin above 6 dB.
ex: margins of a third-order loop
GH(s) = 40/[(s + 1)(s + 2)(s + 5)]. Find the gain margin.
$ \text{phase}=-180^\circ&:\ \omega^2=1(2)+1(5)+2(5)=17,\quad\omega=4.123
$ \lvert GH\rvert&=\frac{40}{\sqrt{18}\sqrt{21}\sqrt{42}}=‹40/sqrt(18*21*42)›
$ G_M&=\frac{1}{‹40/sqrt(18*21*42)›}=‹sqrt(18*21*42)/40›
ans: ‹sci(sqrt(18*21*42)/40)›, or ‹sci(20*log10(sqrt(18*21*42)/40))› dB. The loop becomes unstable at a gain of 126 in place of 40.

# 9.5 Links to the transient response
For a second-order loop the frequency and time responses are tied together.
@Phase margin and damping
@Resonant peak
A closed-loop peak exists only for ζ < 0.707.
@Bandwidth, second order
@Bandwidth and settling time
where: \omega_{BW} = frequency where the closed-loop gain is 3 dB below its dc value (rad/s)
| In frequency | In time
| larger phase margin | less overshoot
| larger bandwidth | faster response
| higher low-frequency gain | smaller steady-state error
The error constants can be read from the Bode plot. For type 0, \(20\log K_p\) is the flat low-frequency level. For type 1, the first line (or its extension) crosses 0 dB at \(\omega=K_v\). For type 2, at \(\omega=\sqrt{K_a}\).
ex: bandwidth needed
Find the closed-loop bandwidth for ζ = 0.5 and T_s = 2 s.
$ \omega_n&=\frac{4}{\zeta T_s}=4\ \mathrm{rad/s}
$ \omega_{BW}&=4\sqrt{0.5+\sqrt{0.25-1+2}}=‹4*sqrt(.5+sqrt(1.25))›\ \mathrm{rad/s}
ans: ‹sci(4*sqrt(.5+sqrt(1.25)))› rad/s
**Lag** compensation keeps the high-frequency gain and raises the low-frequency gain (smaller error). **Lead** compensation adds phase near the 0 dB crossing (larger phase margin, larger bandwidth).

# 9.6 Time delay
A delay does not change the gain, but it adds lag that grows with frequency, so it eats the phase margin.
@Time delay
ex: delay and phase margin
A loop has Φ_M = 50° at ω = 4 rad/s. How long a delay can it take?
$ \omega T&=50^\circ=0.8727\ \mathrm{rad}\ \Rightarrow\ T=\frac{0.8727}{4}=0.2182\ \mathrm s
ans: 0.218 s

tip: Key ideas
- Same frequency out, with a new size and phase.
- Each pole: −20 dB/dec and −90°. Each zero: +20 and +90°.
- Z = P − N; the closed loop is stable when Z = 0.
- Phase margin in degrees is about 100ζ (up to about 60°).

trap:
- Reading the gain margin at the 0 dB crossing. It is read at −180°.
- Using 10 log for a gain. For amplitude it is 20 log.
- Reversing the sign of clockwise and counterclockwise turns.
- Forgetting to normalise the factors before finding the low-frequency gain.
""", r"""
A sine wave is applied to a stable linear system. In steady state the output has the same :: frequency :: amplitude :: phase :: amplitude and phase :: Only the size and the phase change.
The slope of a Bode magnitude plot far above a single real pole is :: −20 dB/decade :: −40 dB/decade :: +20 dB/decade :: −6 dB/decade :: The same slope is −6 dB per octave.
At its break frequency, a first-order pole has a phase of :: −45° :: −90° :: 0° :: −180° :: \(-\tan^{-1}(a/a)\).
The gain margin is read at the frequency where :: the phase is −180° :: the gain is 0 dB :: the phase is −90° :: the gain is greatest :: It is the distance of the gain below 0 dB there.
The phase margin is read at the frequency where :: the gain is 0 dB :: the phase is −180° :: the phase is 0° :: the gain is −3 dB :: It is the distance of the phase above −180° there.
In the Nyquist criterion Z = P − N, the closed loop is stable when :: Z = 0 :: N = 0 always :: P = 0 always :: Z = P :: Z counts closed-loop poles in the right half plane.
The Nyquist criterion studies the turns of the curve around which point? :: −1 + j0 :: the origin :: +1 + j0 :: 0 + j1 :: There \(1+GH=0\).
A larger phase margin usually means :: less overshoot :: more overshoot :: a larger steady-state error :: a less stable system :: For a second-order loop \(\Phi_M\approx100\zeta\).
A larger closed-loop bandwidth means :: a faster response :: a slower response :: more damping :: a smaller phase margin always :: Bandwidth is inversely proportional to settling time.
A pure time delay in a loop :: adds phase lag but does not change the gain :: reduces the gain only :: adds phase lead :: changes the system type :: The lag grows in proportion to frequency.
For which damping ratio does a second-order closed loop show a resonant peak? :: Below 0.707 :: Above 0.707 :: Only at 1 :: At every value :: \(\omega_p=\omega_n\sqrt{1-2\zeta^2}\) must be real.
A gain of 1 equals how many decibels? :: 0 dB :: 1 dB :: 10 dB :: 20 dB :: \(20\log_{10}1=0\).
An integrator \(1/s\) has a phase of :: −90° at all frequencies :: −45° at ω = 1 :: +90° at all frequencies :: 0° at low frequency :: \(1/j\omega=-j/\omega\).
Lead compensation in the frequency domain mainly :: adds phase near the 0 dB crossing :: raises the low-frequency gain only :: lowers the bandwidth :: removes a pole at the origin :: It increases both phase margin and speed.
""")

@c.t(9)
def mph(r):
    K, a, b = r.randint(5, 100), r.randint(1, 10), r.randint(1, 20); w = r.choice([1, 2, 3, 5, 8, 10]); it = r.random() < .4; g = K / (1j * w * (1j * w + a)) if it else K / ((1j * w + a) * (1j * w + b)); d = f"s(s+{a})" if it else f"(s+{a})(s+{b})"; k = r.choice([0, 1, 2]); ph = -(90 if it else math.degrees(math.atan2(w, b))) - math.degrees(math.atan2(w, a)); v = [abs(g), 20 * math.log10(abs(g)), ph][k]
    if k == 1 and abs(v) < .5: return mph(r)
    return N(r"\(G(s)=\frac{‹K›}{‹d›}\). Find its ‹['magnitude','magnitude in decibels','phase'][k]› at \(\omega=‹w›\) rad/s.", v, [[K / ((w + a) * (w if it else w + b)), K / (a * (1 if it else b)), 1 / abs(g), v / 2], [10 * math.log10(abs(g)), -v, v + 6.02, 20 * math.log(abs(g))], [-ph, ph / 2, -180 - ph if abs(-180 - 2 * ph) > 8 else ph - 30, ph + 90 if abs(ph + 90) > 3 else ph - 45]][k], ["", "dB", r"^\circ"][k], [r"\(M=\frac{‹K›}{‹(w if it else math.hypot(w,b))›(‹math.hypot(w,a)›)}=\)‹ANS›.", r"\(M=\frac{‹K›}{‹(w if it else math.hypot(w,b))›(‹math.hypot(w,a)›)}=‹abs(g)›\). \(20\log_{10}M=\)‹ANS›.", r"\(\phi=‹'-90^'+chr(92)+'circ' if it else '-'+chr(92)+'tan^{-1}('+str(w)+'/'+str(b)+')'›-\tan^{-1}(‹w›/‹a›)=\)‹ANS›."][k])
@c.t(9)
def dbs(r):
    if r.random() < .5: g = r.choice([.01, .05, .2, .5, 2, 4, 5, 20, 50, 200, 1000]); v = 20 * math.log10(g); return N(r"Express a gain of \(‹g›\) in decibels.", v, [v / 2, -v, 20 * math.log(g), v + 3], "dB", r"\(20\log_{10}(‹g›)=\)‹ANS›.")
    d = r.choice([-40, -26, -12, -6, 6, 10, 14, 26, 32, 40]); v = 10 ** (d / 20); return N(r"Express \(‹d›\) dB as a gain.", v, [10 ** (d / 10), 1 / v, v / 2, d / 20 if d > 0 else 3 * v], "", r"\(10^{‹d›/20}=\)‹ANS›.")
@c.t(9)
def lowdb(r):
    K, z, a, b = r.choice([50, 100, 200, 400, 1000]), r.choice([1, 2, 5, 20]), r.choice([3, 10, 25]), r.choice([40, 50, 100]); t1 = r.random() < .5; k0 = K * z / (a * b); w = .1; v = 20 * math.log10(k0 / w) if t1 else 20 * math.log10(k0)
    if abs(v) < .3: return lowdb(r)
    return N(r"\(G(s)=\frac{‹K›(s+‹z›)}{‹'s' if t1 else ''›(s+‹a›)(s+‹b›)}\). Find the low-frequency magnitude ‹'at '+chr(92)+'('+chr(92)+'omega=0.1'+chr(92)+') rad/s (straight-line sketch)' if t1 else '(as '+chr(92)+'('+chr(92)+'omega'+chr(92)+'to0'+chr(92)+'))'›.", v, [20 * math.log10(K), 20 * math.log10(k0) if t1 else 20 * math.log10(K * z), 10 * math.log10(k0 / w if t1 else k0), v + 20, -v], "dB", r"Set the first-order factors to their dc values: \(\frac{‹K›(‹z›)}{(‹a›)(‹b›)}=‹k0›\). " + (r"With \(\frac1\omega=10\): \(20\log_{10}(‹k0*10›)=\)‹ANS›." if t1 else r"\(20\log_{10}(‹k0›)=\)‹ANS›."))
@c.t(9)
def slop(r):
    n, m, i = r.randint(1, 4), r.randint(0, 2), r.choice([0, 1, 2]); T_ = n + i; v = 20 * (m - T_)
    if v == 0: return slop(r)
    return N(r"An open-loop transfer function has ‹m› zero‹'' if m==1 else 's'›, ‹n› pole‹'' if n==1 else 's'› away from the origin and ‹i› pole‹'' if i==1 else 's'› at the origin. Find the final slope of its magnitude plot.", v, [20 * (m - n) if i else 20 * m - 20 * n - 20, -v, v / 2, v - 20, v + 20], "dB/dec", r"Each pole gives −20 and each zero +20 dB/dec. \(20(‹m›)-20(‹T_›)=\)‹ANS›.", 5)
@c.t(9)
def gm3(r):
    a, b, d = r.randint(1, 6), r.randint(1, 8), r.randint(2, 12); Km = (a + b + d) * (a * b + b * d + a * d) - a * b * d; K = round(Km / r.choice([2, 3, 4, 5, 8, 10])); g = Km / K; k = r.random() < .5; v = 20 * math.log10(g) if k else g; w2 = a * b + b * d + a * d
    return N(r"\(GH(s)=\frac{‹K›}{(s+‹a›)(s+‹b›)(s+‹d›)}\). Find the gain margin‹' in decibels' if k else ' as a ratio'›.", v, [10 * math.log10(g), -v, v + 6.02, v / 2 + 1] if k else [1 / g, a * b * d / K if abs(a * b * d / K - g) > .05 * g else 3 * g, 2 * g, g + 1], "dB" if k else "", r"The phase is −180° at \(\omega^2=ab+bc+ac=‹a*b›+‹b*d›+‹a*d›=‹w2›\). There \(\lvert GH\rvert=\frac{‹K›}{‹Km›}=‹1/g›\). " + (r"\(G_M=-20\log_{10}(‹1/g›)=\)‹ANS›." if k else r"\(G_M=\frac{1}{‹1/g›}=\)‹ANS›."))
@c.t(9)
def pm1(r):
    a = r.choice([2, 4, 5, 8, 10, 20]); w = r.choice([.25, .5, 1, 1.5, 2]) * a; K = w * math.hypot(w, a); v = 180 - 90 - math.degrees(math.atan2(w, a)); Ks = float(sig(K, 4))
    return N(r"\(GH(s)=\frac{‹Ks›}{s(s+‹a›)}\) has a gain of 1 at \(\omega=‹w›\) rad/s. Find the phase margin.", v, [180 - v, 90 - v if abs(90 - 2 * v) > 4 else v / 3, -v, v / 2, v + 90], r"^\circ", r"\(\angle GH=-90^\circ-\tan^{-1}\frac{‹w›}{‹a›}=‹-90-math.degrees(math.atan2(w,a))›^\circ\). \(\Phi_M=180^\circ+(‹-90-math.degrees(math.atan2(w,a))›^\circ)=\)‹ANS›.")
@c.t(9)
def nyqz(r):
    P_, N_ = r.randint(0, 3), r.randint(-3, 3); Z_ = P_ - N_
    if Z_ < 0: return nyqz(r)
    t = "does not go around the point −1" if N_ == 0 else f"goes around the point −1 {['', 'once', 'twice', 'three times'][abs(N_)]}, {'counterclockwise' if N_ > 0 else 'clockwise'}"
    return N(r"GH has ‹P_› pole‹'' if P_==1 else 's'› in the right half plane, and its Nyquist curve ‹t›. How many closed-loop poles are in the right half plane?", Z_, [abs(P_ + N_), P_, abs(N_), Z_ + 1, Z_ + 2, 0, Z_ + 3], "", r"\(Z=P-N=‹P_›-(‹N_›)=\)‹ANS›. The closed loop is " + ("stable." if Z_ == 0 else "unstable."))
@c.t(9)
def pmz(r):
    z = r.choice([.2, .3, .4, .5, .6]); k = r.random() < .5; v = math.degrees(math.atan(2 * z / math.sqrt(-2 * z * z + math.sqrt(1 + 4 * z ** 4)))); o = os_z(z)
    return N(r"A second-order type 1 loop must have a damping ratio of \(‹z›\) (overshoot \(‹o›\)%). What phase margin does it need?", v, [math.degrees(math.acos(z)), 90 - v, v / 2, v + 20], r"^\circ", r"\(\Phi_M=\tan^{-1}\frac{2(‹z›)}{\sqrt{-2(‹z›)^2+\sqrt{1+4(‹z›)^4}}}=\)‹ANS›. The quick rule \(100\zeta\) gives about \(‹100*z›^\circ\).")
@c.t(9)
def bwz(r):
    z, w = r.choice([.3, .4, .5, .6, .7, .8]), r.choice([2, 4, 5, 10, 20]); f = math.sqrt(1 - 2 * z * z + math.sqrt(4 * z ** 4 - 4 * z * z + 2)); k = r.random() < .5; Ts = 4 / (z * w); v = w * f
    return N((r"A closed loop has \(\zeta=‹z›\) and \(\omega_n=‹w›\) rad/s. Find its bandwidth." if k else r"A closed loop has \(\zeta=‹z›\) and a settling time of \(‹Ts›\) s. Find its bandwidth."), v, [w * math.sqrt(1 - z * z), w if abs(f - 1) > .04 else 2 * v, w * math.sqrt(abs(1 - 2 * z * z)), v / 2, w * f * f if abs(f - 1) > .04 else 3 * v], "rad/s", ("" if k else r"\(\omega_n=\frac{4}{\zeta T_s}=‹w›\) rad/s. ") + r"\(\omega_{BW}=‹w›\sqrt{(1-2\zeta^2)+\sqrt{4\zeta^4-4\zeta^2+2}}=‹w›(‹f›)=\)‹ANS›.")
@c.t(9)
def res(r):
    z, w = r.choice([.1, .2, .25, .3, .4, .5, .6]), r.choice([2, 5, 8, 10, 20]); k = r.random() < .5; v = 1 / (2 * z * math.sqrt(1 - z * z)) if k else w * math.sqrt(1 - 2 * z * z)
    return N(r"A closed loop has \(\zeta=‹z›\) and \(\omega_n=‹w›\) rad/s. Find its resonant ‹'peak (as a ratio)' if k else 'frequency'›.", v, [1 / (2 * z) if z > .3 else 1 / z, 1 / math.sqrt(1 - z * z), 2 * z, v / 2] if k else [w * math.sqrt(1 - z * z) if z > .25 else w * z, w / v * w if z > .25 else 2 * w, 2 * v, v / 2], "" if k else "rad/s", r"\(M_p=\frac{1}{2\zeta\sqrt{1-\zeta^2}}=\)‹ANS›." if k else r"\(\omega_p=‹w›\sqrt{1-2(‹z›)^2}=\)‹ANS›.")
@c.t(9)
def dly(r):
    p, w = r.choice([30, 40, 45, 50, 60, 70]), r.choice([1, 2, 4, 5, 10, 20]); k = r.random() < .5; T_ = r.choice([.01, .02, .05, .1]); v = math.radians(p) / w if k else p - math.degrees(w * T_)
    if v < 3 and not k: return dly(r)
    return N((r"A loop has a phase margin of \(‹p›^\circ\) at \(\omega=‹w›\) rad/s. What delay makes it unstable?" if k else r"A loop has a phase margin of \(‹p›^\circ\) at \(\omega=‹w›\) rad/s. A delay of \(‹T_›\) s is added. Find the new phase margin."), v, [p / w, math.radians(p) * w if w > 1 else 2 * v, v * 2 * math.pi, v / 2] if k else [p + math.degrees(w * T_), p - w * T_ if math.degrees(w * T_) > .08 * p else p / 2, p, math.degrees(w * T_)], "s" if k else r"^\circ", r"\(T=\frac{\Phi_M\ (\mathrm{rad})}{\omega}=\frac{‹math.radians(p)›}{‹w›}=\)‹ANS›." if k else r"The extra lag is \(\omega T=‹w*T_›\) rad \(=‹math.degrees(w*T_)›^\circ\). \(\Phi_M=‹p›^\circ-‹math.degrees(w*T_)›^\circ=\)‹ANS›.")

# ---------------------------------------------------------------- M10
c.module(10, "State space and PID control", "State space & PID", "Nise Ch. 3, 4.10, 9, 12", r"""
Write state equations from a circuit, a differential equation or a transfer function
Go from state space to a transfer function and find the eigenvalues
Test controllability and observability, and place poles with state feedback
Explain P, I and D action, build a PID controller and tune it
""", r"""
State equations :: \dot{\mathbf x}=\mathbf A\mathbf x+\mathbf B\mathbf u,\qquad\mathbf y=\mathbf C\mathbf x+\mathbf D\mathbf u
Phase-variable form :: \mathbf A=\begin{bmatrix}0&1&0\\0&0&1\\-a_0&-a_1&-a_2\end{bmatrix},\quad\mathbf B=\begin{bmatrix}0\\0\\1\end{bmatrix},\quad\mathbf C=\begin{bmatrix}b_0&b_1&b_2\end{bmatrix}
State space to transfer function :: T(s)=\mathbf C(s\mathbf I-\mathbf A)^{-1}\mathbf B+\mathbf D
Characteristic equation :: \det(s\mathbf I-\mathbf A)=0
Two-by-two characteristic polynomial :: s^2-(a_{11}+a_{22})s+(a_{11}a_{22}-a_{12}a_{21})
State transition matrix :: \boldsymbol\Phi(t)=e^{\mathbf At}=\mathcal L^{-1}\{(s\mathbf I-\mathbf A)^{-1}\},\qquad\mathbf x(t)=\boldsymbol\Phi(t)\mathbf x(0)+\int_0^t\boldsymbol\Phi(t-\tau)\mathbf B\mathbf u(\tau)\,d\tau
Controllability :: \mathbf C_M=\begin{bmatrix}\mathbf B&\mathbf A\mathbf B&\cdots&\mathbf A^{n-1}\mathbf B\end{bmatrix},\qquad\det\mathbf C_M\ne0
Observability :: \mathbf O_M=\begin{bmatrix}\mathbf C\\\mathbf C\mathbf A\\\vdots\\\mathbf C\mathbf A^{n-1}\end{bmatrix},\qquad\det\mathbf O_M\ne0
State feedback :: u=-\mathbf K\mathbf x+r,\qquad\mathbf A_{cl}=\mathbf A-\mathbf B\mathbf K
Gains in phase-variable form :: k_{i+1}=d_i-a_i
PID controller :: u(t)=K_Pe+K_I\int e\,dt+K_D\frac{de}{dt},\qquad G_c(s)=K_P+\frac{K_I}{s}+K_Ds
PID, single form :: G_c(s)=\frac{K_D\left(s^2+\frac{K_P}{K_D}s+\frac{K_I}{K_D}\right)}{s}=K_P\left(1+\frac{1}{T_Is}+T_Ds\right)
Ziegler-Nichols, ultimate gain :: K_P=0.6K_u,\qquad T_I=0.5P_u,\qquad T_D=0.125P_u
Digital PID :: u[n]=K_Pe[n]+K_IT\sum_{k\le n}e[k]+\frac{K_D}{T}\left(e[n]-e[n-1]\right)
""", r"""
Transfer functions handle one input and one output. **State space** handles any number of each, works directly on a computer, and shows what goes on inside the system. The second half of this module covers the controller used in most of industry, the **PID**.

# 10.1 State variables
The **state** is the smallest set of variables that, together with the input, tells everything about the future. Good choices are the quantities that store energy: capacitor voltages, inductor currents, positions and velocities.
@State equations
where: \mathbf x = state vector ; \mathbf u = input ; \mathbf y = output ; \mathbf A,\ \mathbf B,\ \mathbf C,\ \mathbf D = system, input, output and feedforward matrices
The number of state variables equals the order of the system. The choice is not unique: many sets describe the same system, and all have the same poles.
ex: a series RLC circuit
R = 3 Ω, L = 0.5 H and C = 0.2 F with source v. States: x₁ = v_C and x₂ = i. Output: v_C.
$ \dot x_1&=\frac{1}{C}i=5x_2
$ \dot x_2&=\frac1L(v-v_C-Ri)=-2x_1-6x_2+2v
ans: \(\mathbf A=\begin{bmatrix}0&5\\-2&-6\end{bmatrix},\ \mathbf B=\begin{bmatrix}0\\2\end{bmatrix},\ \mathbf C=\begin{bmatrix}1&0\end{bmatrix}\)

# 10.2 From a transfer function to state space
Take the output (or the intermediate variable) and its derivatives as states. These are **phase variables**. The last row of A holds the denominator coefficients with the **signs changed**, and C holds the numerator.
@Phase-variable form
ex: phase variables
Write G(s) = (4s + 12)/(s³ + 6s² + 11s + 20) in phase-variable form.
$ \mathbf A&=\begin{bmatrix}0&1&0\\0&0&1\\-20&-11&-6\end{bmatrix},\quad\mathbf B=\begin{bmatrix}0\\0\\1\end{bmatrix},\quad\mathbf C=\begin{bmatrix}12&4&0\end{bmatrix}
ans: the numerator goes into C from the constant term upward
!phase | Phase-variable form as a chain of integrators. | 600

# 10.3 From state space to a transfer function
@State space to transfer function
The poles are the **eigenvalues** of A.
@Characteristic equation
@Two-by-two characteristic polynomial
ex: transfer function from matrices
A = [0 1; −8 −6], B = [0; 1], C = [2 1], D = 0.
$ s\mathbf I-\mathbf A&=\begin{bmatrix}s&-1\\8&s+6\end{bmatrix},\qquad\det=s^2+6s+8
$ (s\mathbf I-\mathbf A)^{-1}\mathbf B&=\frac{1}{s^2+6s+8}\begin{bmatrix}1\\s\end{bmatrix}
$ T(s)&=\frac{s+2}{s^2+6s+8}=\frac{1}{s+4}
ans: a zero cancels the pole at −2, so the eigenvalues (−2, −4) show more than the transfer function does

# 10.4 Solving the state equation
@State transition matrix
At t = 0 the transition matrix is the identity. It carries the state from one time to another.

# 10.5 Controllability and observability
- **Controllable**: the input can drive every state to any value in finite time.
- **Observable**: every state can be worked out from the output.
@Controllability
@Observability
ex: test a system
A = [0 1; −6 −5], B = [0; 1], C = [1 0].
$ \mathbf C_M&=\begin{bmatrix}0&1\\1&-5\end{bmatrix},\qquad\det=-1
$ \mathbf O_M&=\begin{bmatrix}1&0\\0&1\end{bmatrix},\qquad\det=1
ans: controllable and observable

# 10.6 Pole placement
Feed back every state through a gain. If the system is controllable, the closed-loop poles can be put anywhere.
@State feedback
In phase-variable form each gain is the difference of two coefficients.
@Gains in phase-variable form
where: d_i = wanted characteristic coefficients ; a_i = present ones
ex: placing poles
The plant is 1/(s² + 2s + 5). Move the poles to −4 ± j3.
$ \text{wanted}&:\ (s+4)^2+9=s^2+8s+25
$ k_1&=25-5=20,\qquad k_2=8-2=6
ans: K = [20 6]
If some states cannot be measured, an **observer** (a model that runs beside the plant) estimates them from the output. Its poles are placed about ten times faster than the controller's.

# 10.7 PID control
A PID controller acts on the error in three ways at once.
@PID controller
| Term | Looks at | Rise time | Overshoot | Settling time | Steady-state error
| P (larger \(K_P\)) | the present error | shorter | larger | small change | smaller
| I (larger \(K_I\)) | the sum of past errors | shorter | larger | longer | becomes zero
| D (larger \(K_D\)) | the trend of the error | small change | smaller | shorter | no change
!pid | A PID controller in a loop. | 560
- **PI** has a pole at 0 and a zero at \(-K_I/K_P\). It raises the system type by one.
- **PD** has a zero at \(-K_P/K_D\). It adds damping but amplifies noise, so a real D term includes a low-pass filter.
- **PID** has a pole at 0 and two zeros.
@PID, single form
where: T_I = K_P/K_I, integral time (s) ; T_D = K_D/K_P, derivative time (s)
!pidresp | The same plant with P, PI and PID control. | 480
ex: reading a PID
G_c(s) = 5(s + 2)(s + 6)/s. Find the three gains.
$ G_c&=\frac{5(s^2+8s+12)}{s}=40+\frac{60}{s}+5s
ans: K_P = 40, K_I = 60 and K_D = 5

# 10.8 Tuning
**Ziegler-Nichols (closed loop).** Turn off I and D. Raise K_P until the output oscillates steadily. That gain is the **ultimate gain** \(K_u\), and the period is \(P_u\).
@Ziegler-Nichols, ultimate gain
| Controller | \(K_P\) | \(T_I\) | \(T_D\)
| P | \(0.5K_u\) | &nbsp; | &nbsp;
| PI | \(0.45K_u\) | \(P_u/1.2\) | &nbsp;
| PID | \(0.6K_u\) | \(0.5P_u\) | \(0.125P_u\)
The result usually overshoots by about 25% or more. Treat it as a starting point and tune by hand from there.
ex: Ziegler-Nichols
The plant is 1/[s(s + 1)(s + 4)] with unity feedback. Find the PID settings.
$ K_u&=(1+4)(1\cdot4)=20,\qquad\omega=\sqrt4=2\ \mathrm{rad/s}
$ P_u&=\frac{2\pi}{2}=3.142\ \mathrm s
$ K_P&=12,\qquad T_I=1.571\ \mathrm s,\qquad T_D=0.3927\ \mathrm s
$ K_I&=\frac{12}{1.571}=7.639,\qquad K_D=12(0.3927)=4.712
ans: K_P = 12, K_I = 7.64, K_D = 4.71
A microcontroller runs the sampled version once every T seconds.
@Digital PID
Two practical points: limit the integral when the actuator is at its maximum (**anti-windup**), and take the derivative of the measured output instead of the error, so that a step in the set point does not give a kick.

tip: Key ideas
- Poles = eigenvalues of A.
- Phase-variable form: last row of A is the denominator with the signs changed.
- Controllable systems allow any pole positions.
- P: present, I: past, D: future.

trap:
- Writing the coefficients of A without changing their signs, or in the wrong order.
- Forgetting to divide by the leading coefficient first.
- Using \(s^2+(a_{11}+a_{22})s\). The trace enters with a minus sign.
- Mixing up \(K_I\) with \(T_I\): \(K_I=K_P/T_I\).
""", r"""
The poles of a system in state space are the :: eigenvalues of A :: eigenvalues of B :: elements of C :: diagonal elements of A, always :: They solve \(\det(s\mathbf I-\mathbf A)=0\).
Which action of a PID controller removes the steady-state error to a step? :: Integral :: Proportional :: Derivative :: None of the three :: It adds a pole at the origin, which raises the system type.
Which action of a PID controller mainly reduces overshoot by reacting to the trend of the error? :: Derivative :: Integral :: Proportional :: Feedforward :: It adds damping.
How many state variables does a third-order system need? :: 3 :: 1 :: 2 :: 6 :: One for each independent energy-storing element.
Good state variables for an electric circuit are :: capacitor voltages and inductor currents :: resistor voltages and currents :: source voltages :: node resistances :: They describe the stored energy.
A system is controllable if :: the input can move every state to any value :: every state can be found from the output :: all its poles are real :: its output is bounded :: The test is that \(\mathbf C_M\) has full rank.
A system is observable if :: every state can be determined from the output :: the input can move every state :: all states are measured :: its poles are in the left half plane :: The test is that \(\mathbf O_M\) has full rank.
With state feedback \(u=-\mathbf K\mathbf x+r\), the closed-loop system matrix is :: \(\mathbf A-\mathbf B\mathbf K\) :: \(\mathbf A+\mathbf B\mathbf K\) :: \(\mathbf A\mathbf B-\mathbf K\) :: \(\mathbf A-\mathbf K\mathbf C\) :: Put u into \(\dot{\mathbf x}=\mathbf A\mathbf x+\mathbf Bu\).
Raising the derivative gain too far usually :: amplifies noise :: increases the steady-state error :: makes the system type 2 :: removes the damping :: The derivative of fast noise is large.
In the Ziegler-Nichols closed-loop method, the ultimate gain is the one at which the output :: oscillates with constant size :: first overshoots :: has no error :: settles fastest :: The loop is then at the limit of stability.
Two engineers choose different state variables for the same system. Their models have the same :: poles :: A matrix :: B matrix :: state vectors :: A change of variables does not change the eigenvalues.
An observer is used to :: estimate states that are not measured :: remove the integrator :: measure the disturbance :: raise the system order on purpose :: It runs a model of the plant and corrects it with the output.
The error builds up in the integrator while the actuator is at its limit. This is called :: integral windup :: derivative kick :: aliasing :: resonance :: It causes a large overshoot; anti-windup stops the integration.
""")

@c.t(10)
def eig(r):
    p, q = sorted(r.sample(range(1, 10), 2)); a, b = r.randint(-3, 3), 0; tr = -(p + q); a11 = r.randint(-6, 3); a22 = tr - a11; m = a11 * a22 - p * q; a12 = r.choice([x for x in range(1, 10) if m % x == 0]) if m else 1; a21 = m // a12 if m else 0; f = lambda x, y: L(f"{sci(x)}") + " and " + L(sci(y))
    return Mc(r"Find the poles of a system with \(\mathbf A=‹mat([[a11,a12],[a21,a22]])›\).", [f(-p, -q), f(p, q), f(a11, a22) if {a11, a22} != {-p, -q} else f(-p - 1, -q), f(-p, q), f(-p - 1, -q - 1)], r"\(\det(s\mathbf I-\mathbf A)=s^2-(‹tr›)s+(‹p*q›)=s^2+‹p+q›s+‹p*q›=(s+‹p›)(s+‹q›)\).")
@c.t(10)
def cpoly(r):
    a = [[r.randint(-6, 6) for _ in range(2)] for _ in range(2)]; t, d = a[0][0] + a[1][1], a[0][0] * a[1][1] - a[0][1] * a[1][0]
    if t == 0 or d == 0: return cpoly(r)
    f = lambda x, y: L(poly([1, x, y])); return Mc(r"Find the characteristic polynomial of \(\mathbf A=‹mat(a)›\).", [f(-t, d), f(t, d), f(-t, -d), f(-t, a[0][0] * a[1][1] + a[0][1] * a[1][0]) if a[0][1] * a[1][0] else f(d, -t), f(t, -d)], r"The sum of the diagonal is \(‹t›\) and the determinant is \((‹a[0][0]›)(‹a[1][1]›)-(‹a[0][1]›)(‹a[1][0]›)=‹d›\). The polynomial is \(s^2-(‹t›)s+(‹d›)\).")
@c.t(10)
def pv(r):
    a2, a1, a0 = r.randint(1, 9), r.randint(1, 20), r.randint(1, 30); K = r.randint(1, 40); f = lambda x: L(mat([[0, 1, 0], [0, 0, 1], x]))
    if len({a0, a1, a2}) < 3: return pv(r)
    return Mc(r"Write the phase-variable \(\mathbf A\) matrix of \(\frac{‹K›}{‹poly([1,a2,a1,a0])›}\).", [f([-a0, -a1, -a2]), f([a0, a1, a2]), f([-a2, -a1, -a0]), f([-a0, -a2, -a1]), f([a2, a1, a0])], r"The last row holds the denominator coefficients from \(a_0\) up, with the signs changed: \(-‹a0›,\ -‹a1›,\ -‹a2›\).")
@c.t(10)
def ss2tf(r):
    a, b, c0, c1 = r.randint(1, 20), r.randint(1, 9), r.randint(1, 12), r.randint(0, 5); n = [c1, c0] if c1 else [c0]; f = lambda x, y: L(tf(x, y))
    return Mc(r"\(\mathbf A=‹mat([[0,1],[-a,-b]])›,\ \mathbf B=‹mat([[0],[1]])›,\ \mathbf C=‹mat([[c0,c1]])›,\ \mathbf D=0\). Find the transfer function.", [f(n, [1, b, a]), f(n, [1, -b, -a]), f(n, [1, a, b]) if a != b else f(n, [1, a + 1, b]), f([c0, c1] if c1 and c1 != c0 else [c0 + 1], [1, b, a]), f([1], [1, b, a]) if n != [1] else f([2], [1, b, a])], r"This is phase-variable form. The denominator is \(s^2+‹b›s+‹a›\), and the numerator is read from C: \(‹poly(n)›\).")
@c.t(10)
def kfb(r):
    a1, a0, s, w = r.randint(0, 6), r.randint(0, 12), r.randint(2, 8), r.randint(1, 8); d1, d0 = 2 * s, s * s + w * w; f = lambda x, y: L(mat([[x, y]]))
    if d0 == a0 or d1 == a1: return kfb(r)
    return Mc(r"The plant \(\frac{1}{‹poly([1,a1,a0])›}\) is in phase-variable form. Find \(\mathbf K=[k_1\ \ k_2]\) that puts the poles at \(-‹s›\pm j‹w›\).", [f(d0 - a0, d1 - a1), f(d1 - a1, d0 - a0) if d1 - a1 != d0 - a0 else f(d0, 2 * d1), f(d0 + a0, d1 + a1) if a0 or a1 else f(d0 + 1, d1), f(d0, d1) if a0 or a1 else f(d0, s), f(a0 - d0, a1 - d1)], r"Wanted: \((s+‹s›)^2+‹w›^2=s^2+‹d1›s+‹d0›\). \(k_1=‹d0›-‹a0›=‹d0-a0›\) and \(k_2=‹d1›-‹a1›=‹d1-a1›\).")
@c.t(10)
def ctrb(r):
    a = [[r.randint(-4, 4) for _ in range(2)] for _ in range(2)]; b = [r.randint(0, 3), r.randint(0, 3)]; ab = [a[0][0] * b[0] + a[0][1] * b[1], a[1][0] * b[0] + a[1][1] * b[1]]; v = b[0] * ab[1] - b[1] * ab[0]
    if b == [0, 0]: return ctrb(r)
    return N(r"\(\mathbf A=‹mat(a)›\) and \(\mathbf B=‹mat([[b[0]],[b[1]]])›\). Find the determinant of the controllability matrix.", v, [-v if v else 1, a[0][0] * a[1][1] - a[0][1] * a[1][0], b[0] * ab[0] - b[1] * ab[1], v + 2, v - 3], "", r"\(\mathbf A\mathbf B=‹mat([[ab[0]],[ab[1]]])›\). \(\det[\mathbf B\ \ \mathbf A\mathbf B]=(‹b[0]›)(‹ab[1]›)-(‹b[1]›)(‹ab[0]›)=\)‹ANS›. " + (r"It is zero, so the system is not controllable." if v == 0 else r"It is not zero, so the system is controllable."))
@c.t(10)
def pidk(r):
    K, a, b = r.choice([1, 2, 4, 5, 10]), r.randint(1, 9), r.randint(1, 9); k = r.choice([0, 1, 2]); v = [K * (a + b), K * a * b, K][k]
    return N(r"\(G_c(s)=\frac{‹K›(s+‹a›)(s+‹b›)}{s}\) is a PID controller. Find ‹['K_P','K_I','K_D'][k].join([chr(92)+'(',chr(92)+')'])›.", v, [K * (a + b), K * a * b, K, a + b, a * b, v * 2], "", r"Expand: \(‹K›s+‹K*(a+b)›+\frac{‹K*a*b›}{s}\). The gain is ‹ANS›.")
@c.t(10)
def zn(r):
    a, b = r.randint(1, 6), r.randint(2, 10); Ku, w = (a + b) * a * b, math.sqrt(a * b); Pu = 2 * math.pi / w; k = r.choice([0, 1, 2, 3]); kp = .6 * Ku; v = [kp, .5 * Pu, .125 * Pu, kp / (.5 * Pu)][k]
    return N(r"Use the Ziegler-Nichols ultimate-gain rules for a PID controller on \(\frac{1}{s(s+‹a›)(s+‹b›)}\). Find ‹['K_P','T_I','T_D','K_I'][k].join([chr(92)+'(',chr(92)+')'])›.", v, [[Ku, .5 * Ku, .45 * Ku, 1.2 * Ku], [Pu, .125 * Pu, Pu / 1.2, 2 * v], [.5 * Pu, Pu, v / 2, 2 * v], [kp * .5 * Pu, kp / Pu, Ku / Pu if abs(Ku / Pu - v) > .05 * v else 3 * v, v / 3]][k], ["", "s", "s", ""][k], r"\(K_u=‹a+b›(‹a*b›)=‹Ku›\) and \(\omega=\sqrt{‹a*b›}\), so \(P_u=\frac{2\pi}{‹w›}=‹Pu›\) s. " + [r"\(K_P=0.6K_u=\)‹ANS›.", r"\(T_I=0.5P_u=\)‹ANS›.", r"\(T_D=0.125P_u=\)‹ANS›.", r"\(K_P=‹kp›\) and \(T_I=‹.5*Pu›\) s. \(K_I=\frac{K_P}{T_I}=\)‹ANS›."][k])
@c.t(10)
def pit(r):
    kp, x = r.choice([1.5, 2, 4, 5, 8, 10, 12]), r.choice([.2, .5, 1, 2, 4]); k = r.choice([0, 1, 2]); td = x / 4; v = [kp / x, kp * td, -1 / x][k]
    return N([r"A PI controller has \(K_P=‹kp›\) and \(T_I=‹x›\) s. Find \(K_I\).", r"A PD controller has \(K_P=‹kp›\) and \(T_D=‹td›\) s. Find \(K_D\).", r"A PI controller has \(K_P=‹kp›\) and \(K_I=‹kp/x›\). Where is its zero?"][k], v, [[kp * x if x != 1 else 2 * v, x / kp, v / 2, kp + x], [kp / td, td / kp, v / 2, kp + td], [1 / x, -x if x != 1 else -3, -kp, v / 2]][k], "", [r"\(K_I=\frac{K_P}{T_I}=\frac{‹kp›}{‹x›}=\)‹ANS›.", r"\(K_D=K_PT_D=‹kp›(‹td›)=\)‹ANS›.", r"\(K_P+\frac{K_I}{s}=\frac{K_P(s+K_I/K_P)}{s}\). The zero is at \(s=-\frac{K_I}{K_P}=\)‹ANS›."][k])
@c.t(10)
def dpid(r):
    kp, ki, kd, T_ = r.choice([1, 2, 4]), r.choice([.5, 1, 2, 5]), r.choice([.1, .2, .5]), r.choice([.1, .2, .5]); e = [r.randint(1, 6), r.randint(-2, 6)]; S_ = sum(e); v = kp * e[1] + ki * T_ * S_ + kd / T_ * (e[1] - e[0])
    if abs(v) < .05: return dpid(r)
    return N(r"A digital PID has \(K_P=‹kp›\), \(K_I=‹ki›\), \(K_D=‹kd›\) and \(T=‹T_›\) s. The errors are \(e[0]=‹e[0]›\) and \(e[1]=‹e[1]›\). Find \(u[1]\).", v, [kp * e[1] + ki * S_ + kd * (e[1] - e[0]), kp * e[1], kp * e[1] + ki * T_ * S_, kp * e[1] + ki * T_ * S_ - kd / T_ * (e[1] - e[0]), v / 2], "", r"P: \(‹kp*e[1]›\). I: \(‹ki›(‹T_›)(‹S_›)=‹ki*T_*S_›\). D: \(\frac{‹kd›}{‹T_›}(‹e[1]-e[0]›)=‹kd/T_*(e[1]-e[0])›\). \(u[1]=\)‹ANS›.")
@c.t(10)
def rlcss(r):
    R, Lh, Cc = r.randint(1, 10), r.choice([.1, .2, .25, .5, 1, 2]), r.choice([.1, .2, .25, .5, 1]); p, q, t = 1 / Cc, -1 / Lh, -R / Lh; f = lambda *x: L(mat([x[:2], x[2:]]))
    return Mc(r"A series RLC circuit has \(R=‹R›\ \Omega\), \(L=‹Lh›\) H and \(C=‹Cc›\) F. With \(x_1=v_C\) and \(x_2=i\), find \(\mathbf A\).", [f(0, p, q, t), f(0, p, -q, -t), f(0, q, p, t), f(0, Cc, q, t) if p != Cc else f(0, 2 * p, q, t), f(t, p, q, 0), f(0, p, t, q)], r"\(\dot v_C=\frac{i}{C}=‹p›i\). \(\frac{di}{dt}=\frac{v-v_C-Ri}{L}\) gives \(-\frac1L=‹q›\) and \(-\frac RL=‹t›\).")

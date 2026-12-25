from sssp_core import *

# ---------------------------------------------------------------- M1
c.module(1, "Classification of signals and systems", "Signals & systems", "Lecture notes Ch. 1; Oppenheim Ch. 1", r"""
Tell continuous-time, discrete-time and digital signals apart, and use the step, impulse and ramp
Shift, scale and flip a signal in the right order
Find the energy, power, period, and even and odd parts of a signal
Test a system for linearity, time invariance, causality, memory, stability and invertibility
""", r"""
Step and impulse :: \delta(t)=\frac{du(t)}{dt},\qquad u(t)=\int_{-\infty}^{t}\delta(\tau)\,d\tau
Discrete step and impulse :: \delta[n]=u[n]-u[n-1],\qquad u[n]=\sum_{k=-\infty}^{n}\delta[k]
Sifting property :: \int_{-\infty}^{\infty}x(t)\,\delta(t-t_0)\,dt=x(t_0),\qquad \sum_nx[n]\,\delta[n-n_0]=x[n_0]
Scaled impulse :: \delta(at)=\frac{1}{\lvert a\rvert}\delta(t)
Shift and scale :: x(at+b)=x\!\left(a\left(t+\tfrac ba\right)\right),\qquad t=\frac{\tau-b}{a}
Energy :: E=\int_{-\infty}^{\infty}\lvert x(t)\rvert^2dt,\qquad E=\sum_{n=-\infty}^{\infty}\lvert x[n]\rvert^2
Average power :: P=\lim_{T\to\infty}\frac{1}{2T}\int_{-T}^{T}\lvert x(t)\rvert^2dt,\qquad P=\lim_{N\to\infty}\frac{1}{2N+1}\sum_{-N}^{N}\lvert x[n]\rvert^2
Power of a sinusoid :: P=\frac{A^2}{2},\qquad X_{rms}=\frac{A}{\sqrt2}
Period, continuous time :: T_0=\frac{2\pi}{\omega_0},\qquad T_0=\mathrm{LCM}(T_1,T_2)
Period, discrete time :: \frac{\Omega_0}{2\pi}=\frac kN\ \text{(must be rational)},\qquad N=\frac{2\pi k}{\Omega_0}
Even and odd parts :: x_e(t)=\tfrac12[x(t)+x(-t)],\qquad x_o(t)=\tfrac12[x(t)-x(-t)]
Euler's formula :: e^{j\theta}=\cos\theta+j\sin\theta,\qquad\cos\theta=\tfrac12\left(e^{j\theta}+e^{-j\theta}\right)
Linearity test :: T\{ax_1+bx_2\}=a\,T\{x_1\}+b\,T\{x_2\}
Time-invariance test :: x(t-t_0)\to y(t-t_0)
BIBO stability test :: \lvert x\rvert\le B_x\lt\infty\ \Rightarrow\ \lvert y\rvert\le B_y\lt\infty
""", r"""
A **signal** is a quantity that carries information as it changes: a microphone voltage, an ECG, the pixels of a photo. A **system** takes a signal in and gives a signal out: an amplifier, a filter, a line of code. This module gives the vocabulary that the rest of the course uses.
!sysblock | A system turns an input signal into an output signal. | 380

# 1.1 Continuous-time, discrete-time and digital signals
| Type | Time | Amplitude | Example
| Continuous-time (CT), \(x(t)\) | every instant | any value | microphone voltage
| Discrete-time (DT), \(x[n]\) | whole numbers n only | any value | daily temperature
| Digital | whole numbers n only | a fixed set of levels | output of an ADC
Round brackets mean continuous time. Square brackets mean discrete time. Sampling every \(T_s\) seconds turns one into the other: \(x[n]=x(nT_s)\).

# 1.2 Building blocks
A few simple signals are used to build all the others.
!blocks | Step, impulse, decaying exponential and a discrete exponential. | 620
| Signal | Continuous | Discrete
| Unit step | \(u(t)=1\) for \(t\gt0\), 0 for \(t\lt0\) | \(u[n]=1\) for \(n\ge0\), 0 for \(n\lt0\)
| Unit impulse | \(\delta(t)\): zero except at 0, area 1 | \(\delta[n]=1\) at \(n=0\), else 0
| Ramp | \(r(t)=t\,u(t)\) | \(r[n]=n\,u[n]\)
| Exponential | \(Ce^{at}\) | \(C\alpha^n\)
| Sinusoid | \(A\cos(\omega_0t+\phi)\), \(\omega_0\) in rad/s | \(A\cos(\Omega_0n+\phi)\), \(\Omega_0\) in rad/sample
The impulse is the slope of the step, and the step is the running total of the impulse.
@Step and impulse
@Discrete step and impulse
Multiplying by an impulse and integrating picks out one value of the signal. This is the most used property of the impulse.
@Sifting property
@Scaled impulse
Complex exponentials are linked to sinusoids by Euler's formula.
@Euler's formula
ex: sifting
Evaluate (a) the integral of (t² + 3) δ(t − 2), and (b) the integral of cos(πt) δ(2t − 1).
$ \text{(a)}\quad&2^2+3=7
$ \text{(b)}\quad&\delta(2t-1)=\tfrac12\,\delta\!\left(t-\tfrac12\right)\ \Rightarrow\ \tfrac12\cos\frac\pi2=0
ans: (a) 7; (b) 0

# 1.3 Shifting, scaling and flipping
- \(x(t-3)\) is **delayed**: moved right by 3.
- \(x(t+3)\) is **advanced**: moved left by 3.
- \(x(2t)\) is compressed to half its width. \(x(t/2)\) is stretched to twice its width.
- \(x(-t)\) is flipped about t = 0.
For a mixture, shift first and then scale.
@Shift and scale
The second formula is the quick check: whatever happened at time \(\tau\) in the old signal now happens at \(t=(\tau-b)/a\).
!shift | The same signal delayed, compressed and flipped. | 620
ex: find where the signal moves
x(t) = 1 for 0 ≤ t ≤ 4 and zero elsewhere. Where is y(t) = x(−2t + 6) nonzero?
$ \tau=0:\quad t&=\frac{0-6}{-2}=3
$ \tau=4:\quad t&=\frac{4-6}{-2}=1
ans: for 1 ≤ t ≤ 3. It is half as wide and flipped.

# 1.4 Energy and power signals
Think of x(t) as the voltage across 1 Ω. Then \(x^2\) is power, and its integral is energy.
@Energy
@Average power
- **Energy signal**: E is finite, so P = 0. Pulses and decaying exponentials are energy signals.
- **Power signal**: P is finite and not zero, so E is infinite. Periodic signals and steps are power signals.
- Some signals, like the ramp, are neither.
For a periodic signal, average over one period. The most useful result is the sinusoid. Its power does not depend on frequency or phase.
@Power of a sinusoid
ex: energy of an exponential
Find the energy of x(t) = 3e^(−2t) u(t) and of x[n] = 3(0.5)ⁿ u[n].
$ E&=\int_0^\infty9e^{-4t}\,dt=\frac94=2.25
$ E&=\sum_{n=0}^{\infty}9(0.25)^n=\frac{9}{1-0.25}=12
ans: 2.25 J and 12. Both are energy signals.

# 1.5 Periodic signals
A CT signal is periodic if it repeats after a fixed time. A sum is periodic only if the ratio of the periods is a ratio of whole numbers.
@Period, continuous time
Discrete time has a surprise. N must be a **whole number** of samples, so not every DT sinusoid is periodic.
@Period, discrete time
Also, \(\cos((\Omega_0+2\pi)n)=\cos\Omega_0n\). Frequencies repeat every \(2\pi\), so the fastest possible DT oscillation is \(\Omega=\pi\), which is \((-1)^n\).
ex: which are periodic?
Test (a) cos 3t + sin 5t, (b) cos(3πn/8), (c) cos(n/4).
$ \text{(a)}\quad&\frac{T_1}{T_2}=\frac{2\pi/3}{2\pi/5}=\frac53\ \Rightarrow\ T_0=3T_1=2\pi\ \mathrm s
$ \text{(b)}\quad&\frac{3\pi/8}{2\pi}=\frac{3}{16}\ \Rightarrow\ N=16
$ \text{(c)}\quad&\frac{1/4}{2\pi}=\frac{1}{8\pi}\ \text{is irrational}
ans: (a) periodic, 2π s; (b) periodic, 16 samples; (c) not periodic

# 1.6 Even and odd parts
An **even** signal is symmetric about t = 0. An **odd** signal flips sign, and is zero at t = 0. Every signal is the sum of one of each.
@Even and odd parts
ex: even and odd parts of a sequence
x[n] = {1, 2, 3} at n = 0, 1, 2. Find both parts.
$ x_e&=\{1.5,\ 1,\ 1,\ 1,\ 1.5\},\quad n=-2\dots2
$ x_o&=\{-1.5,\ -1,\ 0,\ 1,\ 1.5\}
ans: adding them gives back {0, 0, 1, 2, 3}

# 1.7 Properties of systems
Ask these six questions about any system.
| Property | Meaning | Quick test
| Linear | superposition holds | zero in must give zero out; no powers or products of x
| Time-invariant | same behaviour today and tomorrow | no t or n outside x(·); time is not scaled
| Causal | uses only present and past input | no x(t + 1), no x(−t)
| Memoryless | uses only the present input | y(t) depends on x at the same t only
| Stable (BIBO) | bounded input gives bounded output | look for an input that makes y grow
| Invertible | x can be recovered from y | different inputs give different outputs
@Linearity test
@Time-invariance test
@BIBO stability test
A system that is both linear and time-invariant is called **LTI**. LTI systems are the heart of this course: one signal, the impulse response, describes them completely.
ex: classify a system
Classify y(t) = 3x(t) + 2.
- **Linear?** No. Zero input gives 2.
- **Time-invariant?** Yes. There is no t outside x.
- **Causal and memoryless?** Yes. It uses only x at time t.
- **Stable?** Yes. \(\lvert y\rvert\le3B+2\).
- **Invertible?** Yes. \(x=(y-2)/3\).
ans: nonlinear, time-invariant, causal, memoryless, stable, invertible

tip: Key ideas
- Finite energy means zero average power. A periodic signal is a power signal.
- A DT sinusoid is periodic only if \(\Omega_0/2\pi\) is rational.
- For x(at + b): shift by b first, then scale by a.
- LTI = linear + time-invariant.

trap:
- Calling y = 3x + 2 linear because its graph is a straight line.
- Moving x(t − 3) to the left. A minus sign means a delay, to the right.
- Reading \(x(-t+3)\) as "flip, then move right 3" and also shifting before flipping. Check with \(t=(\tau-b)/a\).
- Forgetting that N must be a whole number.
""", r"""
A signal has finite nonzero energy. Its average power is :: zero :: infinite :: equal to its energy :: one half of its energy :: Finite energy divided by an infinite time gives zero.
Which signal is a power signal? :: \(5\cos(100t)\) :: \(e^{-2t}u(t)\) :: a single rectangular pulse :: \(t\,u(t)\) :: Periodic signals have finite average power and infinite energy.
Which system is linear? :: \(y(t)=t\,x(t)\) :: \(y(t)=x^2(t)\) :: \(y(t)=x(t)+2\) :: \(y(t)=\lvert x(t)\rvert\) :: Multiplying by t keeps superposition, although the system is time-varying.
Which system is time-invariant? :: \(y[n]=x[n]-x[n-1]\) :: \(y[n]=x[2n]\) :: \(y[n]=n\,x[n]\) :: \(y[n]=x[-n]\) :: No n appears outside x, and time is not scaled.
Which system is not causal? :: \(y(t)=x(t+1)\) :: \(y(t)=x(t-1)\) :: \(y(t)=x^2(t)\) :: \(y(t)=\int_{-\infty}^{t}x(\tau)\,d\tau\) :: It needs the input one second in the future.
What is the highest possible frequency of a discrete-time sinusoid? :: \(\pi\) rad/sample :: \(2\pi\) rad/sample :: \(\infty\) :: \(\pi/2\) rad/sample :: At \(\Omega=\pi\) the signal is \((-1)^n\), which changes sign every sample.
The accumulator \(y[n]=\sum_{k\le n}x[k]\) is :: unstable :: stable :: memoryless :: nonlinear :: A bounded step input makes the output grow without limit.
The unit impulse \(\delta(t)\) is the derivative of :: the unit step :: the ramp :: the cosine :: the rectangular pulse :: The step jumps by 1 at \(t=0\), so its slope has unit area there.
The value of an odd continuous signal at \(t=0\) is :: 0 :: 1 :: its maximum :: undefined :: \(x(0)=-x(0)\) is true only for zero.
The signal \(x(2t)\) compared with \(x(t)\) is :: compressed to half the width :: stretched to twice the width :: delayed by 2 :: twice as tall :: Events happen at half their original times.
A digital signal differs from a discrete-time signal because :: its amplitude is also quantized :: it is defined at every instant :: it must be periodic :: it has infinite energy :: Digital means discrete in both time and amplitude.
A memoryless system is always :: causal :: linear :: time-invariant :: invertible :: It uses only the present input, never the future.
The system \(y(t)=x^2(t)\) is not invertible because :: \(x\) and \(-x\) give the same output :: it is unstable :: it has memory :: it depends on t :: The sign of the input is lost.
The product of two odd signals is :: even :: odd :: zero :: neither even nor odd :: \([-x(t)][-y(t)]=x(t)y(t)\).
""")

@c.t(1)
def en(r):
    A, a = r.randint(2, 9), r.randint(1, 9); v = A * A / (2 * a)
    return N(r"Find the energy of \(x(t)=‹A›e^{-‹a›t}u(t)\).", v, [A * A / a, A / a, A / (2 * a), A * A / 2 / a / a if a != 1 else v * 3, 2 * v], "J", r"Square the signal first. \(E=\int_0^\infty‹A*A›e^{-‹2*a›t}\,dt=\frac{‹A*A›}{‹2*a›}=\)‹ANS›.")
@c.t(1)
def end(r):
    A, a = r.randint(1, 6), r.choice([.2, .25, .4, .5, .6, .8, .9]); v = A * A / (1 - a * a)
    return N(r"Find the energy of \(x[n]=‹A›(‹a›)^nu[n]\).", v, [A / (1 - a), A * A / (1 - a), A * A * a * a / (1 - a * a), A * A / (1 - a) ** 2, v / 2], "", r"The squares form a geometric series. \(\lvert x[n]\rvert^2=‹A*A›(‹a*a›)^n\). \(E=\frac{‹A*A›}{1-‹a*a›}=\)‹ANS›.")
@c.t(1)
def pw(r):
    d, a, b = r.randint(0, 5), r.randint(2, 9), r.randint(1, 8); f, g = r.choice([(100, 300), (50, 120), (10, 25), (200, 350)]); v = d * d + a * a / 2 + b * b / 2; t = f"{d}+" if d else ""
    return N(r"Find the average power of \(x(t)=‹t›‹a›\cos ‹f›t+‹b›\sin ‹g›t\).", v, [d * d + a * a + b * b, d + a / 2 + b / 2, (d + a + b) ** 2 / 2, d * d / 2 + a * a / 2 + b * b / 2 if d else v * 2, v / 2], "W", r"Different frequencies do not interact, so the powers add. \(P=" + (r"‹d›^2+" if d else "") + r"\frac{‹a›^2}{2}+\frac{‹b›^2}{2}=\)‹ANS›.")
@c.t(1)
def ndt(r):
    from math import gcd
    p, q = r.randint(1, 9), r.choice([4, 5, 6, 7, 8, 9, 10, 12, 15, 16]); g = gcd(p, 2 * q); N0 = 2 * q // g
    return N(r"Find the fundamental period of \(\cos\left(\frac{‹p›\pi n}{‹q›}\right)\).", N0, [2 * q / p if 2 * q % p else 4 * q, q, 2 * q if g > 1 else N0 * 2, N0 / 2, N0 * 3], "samples", r"\(\frac{\Omega_0}{2\pi}=\frac{‹p›}{‹2*q›}=\frac{‹p//g›}{‹N0›}\) in lowest terms. \(N=\)‹ANS›.")
@c.t(1)
def tct(r):
    from math import gcd
    a, b = r.sample(range(2, 13), 2); g = gcd(a, b); w = r.random() < .5; v = 2 / g if w else 1000 / (10 * g)
    if w: return N(r"Find the fundamental period of \(\cos ‹a›\pi t+\sin ‹b›\pi t\).", v, [2 / (a + b), 2 / max(a, b), 2 / min(a, b), g / 2 if g != 2 else 3, 2 / (a * b)], "s", r"The highest common factor of ‹a›π and ‹b›π is \(\omega_0=‹g›\pi\) rad/s. \(T_0=\frac{2\pi}{\omega_0}=\)‹ANS›.")
    return N(r"A signal is the sum of tones at ‹10*a› Hz and ‹10*b› Hz. Find its fundamental period.", v, [1000 / (10 * (a + b)), 1000 / (10 * a), 1000 / (10 * b), 1000 / (10 * abs(a - b)) if abs(a - b) != g else v * 2, v / 2], "ms", r"The highest common factor of the frequencies is \(f_0=‹10*g›\) Hz. \(T_0=\frac{1}{f_0}=\)‹ANS›.")
@c.t(1)
def sift(r):
    a, b, t0 = r.randint(1, 5), r.randint(-6, 6), r.choice([-3, -2, -1, 1, 2, 3, 4]); k = r.choice([1, 1, 2, 4]); v = (a * t0 ** 2 + b) / k
    if v == 0: b += 1; v = (a * t0 ** 2 + b) / k
    s = "-" if t0 > 0 else "+"; m = abs(t0 * k)
    return N(r"Evaluate \(\int_{-\infty}^{\infty}(‹a›t^2‹'+' if b>=0 else '-'›‹abs(b)›)\,\delta(‹k›t‹s›‹m›)\,dt\).", v, [(a * t0 ** 2 + b) * (k if k > 1 else 2), b if b else 0.5, a * t0 * t0 if b else v * 2, a * (t0 * k) ** 2 + b if k > 1 else -v, 0], "", r"The impulse sits at \(t=‹t0›\)" + (r" and has an area of \(\frac{1}{‹k›}\)" if k > 1 else "") + r". The value of the rest at that point is \(‹a›(‹t0›)^2‹'+' if b>=0 else '-'›‹abs(b)›=‹a*t0**2+b›\). The integral is ‹ANS›.")
@c.t(1)
def where_(r):
    w, a, b = r.choice([2, 3, 4, 6]), r.choice([-3, -2, 2, 3, 4]), r.choice([-8, -6, -4, 4, 6, 8, 9]); p, q = sorted([(0 - b) / a, (w - b) / a]); f = lambda x, y: r"\(" + sci(min(x, y)) + r"\le t\le" + sci(max(x, y)) + r"\)"
    return Mc(r"\(x(t)=1\) for \(0\le t\le‹w›\) and zero elsewhere. Where is \(x(‹a›t‹'+' if b>0 else '-'›‹abs(b)›)\) nonzero?", [f(p, q), f(-p, -q), f(a * 0 + b, a * w + b), f((0 - b) * abs(a), (w - b) * abs(a)), f(-b, w - b), f(b / a, (w + b) / a)], r"Use \(t=\frac{\tau-b}{a}\) at both ends. \(\tau=0\) gives \(t=‹(0-b)/a›\). \(\tau=‹w›\) gives \(t=‹(w-b)/a›\).")
@c.t(1)
def evod(r):
    x = [r.randint(-4, 6) for _ in range(3)]; 
    if x[1] == 0 or x[2] == 0 or x[0] == 0 or x[1] == x[2]: return evod(r)
    e = [x[2] / 2, x[1] / 2, x[0], x[1] / 2, x[2] / 2]; o = [-x[2] / 2, -x[1] / 2, 0, x[1] / 2, x[2] / 2]; w = r.random() < .5; k, n = (e, o) if w else (o, e)
    return Mc(r"\(x[n]=‹seq(x)›\) starts at \(n=0\). Find its ‹'even' if w else 'odd'› part for \(n=-2\) to 2.", [L(seq(k)), L(seq(n)), L(seq([2 * t for t in k])), L(seq([x[2], x[1], x[0], x[1], x[2]])), L(seq([0, 0, *[t / 2 for t in x]])), L(seq([-t for t in k]))], (r"\(x_e[n]=\frac12(x[n]+x[-n])\)" if w else r"\(x_o[n]=\frac12(x[n]-x[-n])\)") + r". \(x[-n]\) has the values \(‹seq(x[::-1])›\) at \(n=-2,-1,0\). The result is \(‹seq(k)›\).")
@c.t(1)
def lab(r):
    S = r.choice([("y(t)=‹k›x(t)+‹m›", "nonlinear, time-invariant", "A zero input gives ‹m›, so it is not linear. No t appears outside x."), ("y(t)=t\\,x(t-‹k›)", "linear, time-varying", "Superposition holds, but t appears outside x."), ("y[n]=x[n]\\,x[n-‹k›]", "nonlinear, time-invariant", "A product of inputs breaks superposition. A shift of the input shifts the output."), ("y[n]=x[‹k+1›n]", "linear, time-varying", "Superposition holds, but time is scaled."), ("y[n]=‹k›x[n]-‹m›x[n-1]", "linear, time-invariant", "It is a constant-coefficient sum of shifted inputs."), ("y(t)=\\cos(‹k›t)\\,x^2(t)", "nonlinear, time-varying", "The square breaks superposition and the cosine depends on t.")])
    k, m = r.randint(1, 5), r.randint(1, 6); o = ["linear, time-invariant", "linear, time-varying", "nonlinear, time-invariant", "nonlinear, time-varying"]
    return Mc(f"Classify the system \\({S[0]}\\).", [S[1]] + [x for x in o if x != S[1]], S[2])
@c.t(1)
def rms(r):
    a, b = r.randint(2, 12), r.randint(1, 9); v = math.sqrt(a * a / 2 + b * b)
    return N(r"Find the rms value of \(x(t)=‹b›+‹a›\cos(‹r.choice([10,50,100,377])›t)\).", v, [a / math.sqrt(2) + b, v * v, (a + b) / math.sqrt(2), a / math.sqrt(2), math.hypot(a, b)], "V", r"The rms value is the square root of the average power. \(X_{rms}=\sqrt{‹b›^2+\frac{‹a›^2}{2}}=\)‹ANS›.")

# ---------------------------------------------------------------- M2
c.module(2, "Fourier series, Fourier transform and spectra", "Fourier analysis", "Lecture notes Ch. 3; Oppenheim Ch. 3, 4", r"""
Find the Fourier series of a periodic signal and draw its line spectrum
Use the standard transform pairs and properties to find a Fourier transform without integrating
Find power and energy in the frequency domain with Parseval's theorem
Find the output of an LTI system from its frequency response
""", r"""
Fourier series, exponential :: x(t)=\sum_{k=-\infty}^{\infty}c_ke^{jk\omega_0t},\qquad c_k=\frac1{T_0}\int_{T_0}x(t)e^{-jk\omega_0t}\,dt
Fourier series, trigonometric :: x(t)=a_0+\sum_{k=1}^{\infty}\left[a_k\cos k\omega_0t+b_k\sin k\omega_0t\right]
Trigonometric coefficients :: a_0=\frac1{T_0}\int_{T_0}x\,dt,\quad a_k=\frac2{T_0}\int_{T_0}x\cos k\omega_0t\,dt,\quad b_k=\frac2{T_0}\int_{T_0}x\sin k\omega_0t\,dt
Linking the two forms :: c_0=a_0,\qquad c_k=\tfrac12(a_k-jb_k),\qquad c_{-k}=c_k^*
Square wave (±A) :: x(t)=\frac{4A}{\pi}\sum_{k\ \mathrm{odd}}\frac{\sin k\omega_0t}{k}
Pulse train :: c_k=Ad\,\mathrm{sinc}(kd),\qquad \mathrm{sinc}(x)=\frac{\sin\pi x}{\pi x},\qquad d=\frac{\tau}{T_0}
Parseval, periodic :: P=\frac{1}{T_0}\int_{T_0}\lvert x\rvert^2dt=\sum_{k}\lvert c_k\rvert^2=a_0^2+\tfrac12\sum_{k\ge1}(a_k^2+b_k^2)
Fourier transform :: X(\omega)=\int_{-\infty}^{\infty}x(t)e^{-j\omega t}\,dt,\qquad x(t)=\frac1{2\pi}\int_{-\infty}^{\infty}X(\omega)e^{j\omega t}\,d\omega
One-sided exponential :: e^{-at}u(t)\ \leftrightarrow\ \frac{1}{a+j\omega}\qquad(a\gt0)
Two-sided exponential :: e^{-a\lvert t\rvert}\ \leftrightarrow\ \frac{2a}{a^2+\omega^2}
Rectangular pulse of width τ :: \mathrm{rect}(t/\tau)\ \leftrightarrow\ \tau\,\frac{\sin(\omega\tau/2)}{\omega\tau/2}
Sinc in time :: \frac{\sin Wt}{\pi t}\ \leftrightarrow\ 1\ \text{for }\lvert\omega\rvert\lt W,\ \text{else }0
Impulse and constant :: \delta(t)\leftrightarrow1,\qquad 1\leftrightarrow2\pi\delta(\omega)
Cosine :: \cos\omega_0t\ \leftrightarrow\ \pi[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]
Time and frequency shift :: x(t-t_0)\leftrightarrow e^{-j\omega t_0}X(\omega),\qquad e^{j\omega_0t}x(t)\leftrightarrow X(\omega-\omega_0)
Scaling :: x(at)\ \leftrightarrow\ \frac1{\lvert a\rvert}X\!\left(\frac\omega a\right)
Differentiation and duality :: \frac{dx}{dt}\leftrightarrow j\omega X(\omega),\qquad X(t)\leftrightarrow2\pi x(-\omega)
Convolution and multiplication :: x*h\leftrightarrow XH,\qquad x(t)p(t)\leftrightarrow\frac{1}{2\pi}X*P
Modulation :: x(t)\cos\omega_0t\ \leftrightarrow\ \tfrac12[X(\omega-\omega_0)+X(\omega+\omega_0)]
Parseval, energy :: E=\int\lvert x(t)\rvert^2dt=\frac{1}{2\pi}\int\lvert X(\omega)\rvert^2d\omega
Sinusoid through an LTI system :: A\cos(\omega_0t+\theta)\ \to\ A\lvert H(\omega_0)\rvert\cos(\omega_0t+\theta+\angle H(\omega_0))
RC low-pass :: H(\omega)=\frac{1}{1+j\omega RC},\qquad f_c=\frac{1}{2\pi RC}
""", r"""
Any practical signal can be built by adding sinusoids. The list of which frequencies are present, and how strong they are, is the **spectrum**. It is useful because an LTI system treats each sinusoid separately: it changes the size and phase, but never the frequency.

# 2.1 Fourier series of a periodic signal
A signal with period \(T_0\) contains only the fundamental \(\omega_0=2\pi/T_0\) and its whole-number multiples, the **harmonics**.
@Fourier series, exponential
@Fourier series, trigonometric
@Trigonometric coefficients
where: a_0 = average (dc) value ; a_k,\ b_k = size of the k-th cosine and sine ; c_k = complex coefficient; exists for negative k too
@Linking the two forms
Symmetry saves work:
| Symmetry | What disappears
| Even, x(−t) = x(t) | all \(b_k\); only cosines remain
| Odd, x(−t) = −x(t) | \(a_0\) and all \(a_k\); only sines remain
| Half-wave, x(t − T₀/2) = −x(t) | all even harmonics, and the dc
!square | Adding odd harmonics builds a square wave. | 480
@Square wave (±A)
The small overshoot at each jump (about 9%) does not vanish as more terms are added; it only gets narrower. This is the **Gibbs phenomenon**.
ex: reading coefficients directly
x(t) = 3 + 4cos 6t + 2 sin 9t. Find ω₀ and the coefficients.
$ \omega_0&=\gcd(6,9)=3\ \mathrm{rad/s}
$ c_0&=3,\qquad c_{\pm2}=\tfrac12(4)=2,\qquad c_{\pm3}=\mp j\tfrac12(2)=\mp j
ans: the terms are harmonics 2 and 3. There is no fundamental.

# 2.2 Line spectrum of a pulse train
A train of pulses of height A, width τ and period \(T_0\) has a **duty cycle** \(d=\tau/T_0\). Its lines follow the shape of a sinc function.
@Pulse train
Lines vanish when kd is a whole number. A duty cycle of 1/5 has no 5th, 10th, 15th… harmonics.
!lines | Line spectrum of a pulse train with d = 1/5. The lines lie under a sinc envelope. | 480
The power can be added up in either domain.
@Parseval, periodic
ex: pulse-train harmonics
A = 10 V and d = 0.25. Find the dc value and the first two harmonics.
$ c_0&=10(0.25)=2.5\ \mathrm V
$ c_1&=10\,\frac{\sin(0.25\pi)}{\pi}=‹10*sin(pi/4)/pi›\ \mathrm V
$ c_2&=10\,\frac{\sin(0.5\pi)}{2\pi}=‹10/(2*pi)›\ \mathrm V
ans: the 4th harmonic is zero, because 4(0.25) = 1

# 2.3 The Fourier transform
Let the period grow without limit. The lines move closer until they merge into a continuous spectrum. This handles signals that never repeat.
@Fourier transform
Learn the pairs below. Most problems need only one of them plus one or two properties.
@One-sided exponential
@Two-sided exponential
@Rectangular pulse of width τ
@Sinc in time
@Impulse and constant
@Cosine
A short event in time has a wide spectrum, and a long event has a narrow one. The two extremes are the impulse (all frequencies) and the constant (one frequency).
!pair | A pulse and its spectrum. Stretching one compresses the other. | 560

# 2.4 Properties
| In time | In frequency
| Delay | adds a phase that is linear in ω; the magnitude does not change
| Multiply by \(e^{j\omega_0t}\) | the spectrum slides to \(\omega_0\)
| Compress | the spectrum stretches and shrinks in height
| Differentiate | multiply by \(j\omega\); high frequencies grow
| Convolve | multiply the spectra
@Time and frequency shift
@Scaling
@Differentiation and duality
@Convolution and multiplication
@Modulation
Modulation is the basis of radio: multiplying by a carrier moves a voice signal up to a frequency that an antenna can send.
ex: using the properties
Find the transform of (a) e^(−3|t|), (b) e^(−2(t−1)) u(t − 1), (c) x(3t − 6) in terms of X(ω).
$ \text{(a)}\quad&\frac{2(3)}{9+\omega^2}=\frac{6}{9+\omega^2}
$ \text{(b)}\quad&\frac{e^{-j\omega}}{2+j\omega}
$ \text{(c)}\quad&x(3(t-2))\ \Rightarrow\ \tfrac13X\!\left(\tfrac\omega3\right)e^{-j2\omega}
ans: in (c), rewrite 3t − 6 as 3(t − 2) first; the delay is 2, not 6

# 2.5 Energy in the frequency domain
@Parseval, energy
\(\lvert X(\omega)\rvert^2\) is the **energy spectral density**. Integrate it over a band to see how much energy the band holds.
ex: energy inside a band
x(t) = e^(−t) u(t). What fraction of its energy lies below 1 rad/s?
$ E&=\int_0^\infty e^{-2t}\,dt=0.5
$ E_{1}&=\frac1{2\pi}\int_{-1}^{1}\frac{d\omega}{1+\omega^2}=\frac{1}{2\pi}(2\tan^{-1}1)=0.25
ans: 50%

# 2.6 Frequency response and filtering
The transform of the impulse response is the **frequency response** H(ω). For a steady sinusoid, read its magnitude and angle at that one frequency.
@Sinusoid through an LTI system
@RC low-pass
!rcbode | Magnitude and phase of an RC low-pass filter against ω/ω_c. | 560
| Filter | Passes
| Low-pass | below the cutoff
| High-pass | above the cutoff
| Band-pass | a band between two cutoffs
| Band-stop (notch) | everything except a band
An ideal low-pass filter has a sinc impulse response. It starts before t = 0, so it is not causal and cannot be built exactly.
ex: sinusoid through an RC filter
RC = 1 ms and x(t) = 10 cos(1000t) V. Find the output.
$ H(1000)&=\frac{1}{1+j1}=0.7071\angle-45^\circ
$ y(t)&=7.071\cos(1000t-45^\circ)\ \mathrm V
ans: this is the cutoff frequency, so the output is 3 dB down

tip: Key ideas
- Periodic: line spectrum. Not periodic: continuous spectrum.
- Narrow in time means wide in frequency.
- A delay changes phase only.
- Convolution in time is multiplication in frequency.

trap:
- Using the wrong sinc. Here \(\mathrm{sinc}(x)=\sin(\pi x)/(\pi x)\).
- Forgetting \(1/2\pi\) in Parseval's theorem with ω, or the factor 2π for a constant.
- Taking the delay of x(3t − 6) as 6.
- Adding amplitudes to get power. Square first.
""", r"""
The spectrum of a periodic continuous-time signal is :: a set of discrete lines :: continuous :: always flat :: always zero at dc :: Only multiples of the fundamental frequency are present.
An odd periodic signal has a Fourier series with only :: sine terms :: cosine terms :: a dc term :: even harmonics :: The product of an odd signal and a cosine averages to zero.
Delaying a signal changes which part of its spectrum? :: The phase only :: The magnitude only :: Both magnitude and phase :: The bandwidth :: The factor \(e^{-j\omega t_0}\) has magnitude 1.
A signal is compressed in time by 2. Its spectrum :: becomes twice as wide :: becomes half as wide :: does not change :: is shifted by 2 :: \(x(2t)\leftrightarrow\frac12X(\omega/2)\).
Convolution in the time domain corresponds to :: multiplication in the frequency domain :: convolution in the frequency domain :: addition of the spectra :: differentiation of the spectra :: \(x*h\leftrightarrow X(\omega)H(\omega)\).
The Fourier transform of a unit impulse is :: 1 at all frequencies :: an impulse at \(\omega=0\) :: a sinc function :: \(1/j\omega\) :: An impulse holds all frequencies equally.
The impulse response of an ideal low-pass filter is a :: sinc function :: rectangular pulse :: decaying exponential :: single impulse :: By duality, a rectangle in frequency is a sinc in time.
A square wave with half-wave symmetry contains only :: odd harmonics :: even harmonics :: the fundamental :: dc and even harmonics :: The two half cycles cancel all even harmonics.
The overshoot of a truncated Fourier series near a jump is called :: the Gibbs phenomenon :: aliasing :: spectral leakage :: the Nyquist effect :: It stays near 9% of the jump however many terms are used.
A pulse train has a duty cycle of 1/4. Which harmonic is missing? :: The 4th :: The 2nd :: The 3rd :: The 5th :: \(\mathrm{sinc}(kd)=0\) when \(kd\) is a whole number.
Differentiating a signal multiplies its transform by :: \(j\omega\) :: \(1/j\omega\) :: \(\omega^2\) :: \(e^{j\omega}\) :: Fast changes, that is high frequencies, are made stronger.
A sinusoid enters an LTI system. The steady output is a sinusoid with the same :: frequency :: amplitude :: phase :: amplitude and phase :: An LTI system cannot create new frequencies.
For a real signal, the magnitude spectrum is :: even :: odd :: zero for negative frequencies :: always constant :: \(X(-\omega)=X^*(\omega)\), so the magnitudes match and the phases are opposite.
Multiplying a signal by \(\cos\omega_0t\) :: moves copies of its spectrum to \(\pm\omega_0\) :: removes its high frequencies :: delays it :: doubles its bandwidth at dc :: Each copy has half the height. This is amplitude modulation.
""")

@c.t(2)
def fund(r):
    from math import gcd
    g = r.randint(2, 9); a, b = r.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (1, 4), (3, 7)]); d = r.randint(1, 5); w = r.random() < .5
    if w: return N(r"Find the fundamental frequency of \(x(t)=‹d›+\cos‹a*g›t+\sin‹b*g›t\).", g, [a * g if a > 1 else 2 * g, b * g, (a + b) * g, a * b * g, g / 2], "rad/s", r"Both terms must be whole multiples of \(\omega_0\). \(‹a*g›=‹a›(‹g›)\) and \(‹b*g›=‹b›(‹g›)\). \(\omega_0=\)‹ANS›.")
    A = r.randint(2, 12); return N(r"\(x(t)=‹d›+‹A›\cos‹a*g›t\). Find the size of the exponential coefficient \(\lvert c_k\rvert\) at the cosine's frequency.", A / 2, [A, A / 4, d if d != A / 2 else A * 3, A / math.sqrt(2), A * A / 2], "", r"Euler's formula splits the cosine into two halves, at \(+\omega\) and \(-\omega\). \(\lvert c_k\rvert=\frac{‹A›}{2}=\)‹ANS›.")
@c.t(2)
def ptr(r):
    A, q, k = r.choice([1, 2, 5, 10, 12]), r.choice([3, 4, 5, 8, 10]), r.randint(1, 4); d = 1 / q
    if k % q == 0: k = 1
    v = A * math.sin(math.pi * k * d) / (math.pi * k)
    return N(r"A pulse train has height \(‹A›\) V and duty cycle \(1/‹q›\). Find \(\lvert c_{‹k›}\rvert\).", abs(v), [A * d, 2 * abs(v), A * abs(math.sin(math.pi * k * d)), A * d * abs(math.sin(k * d) / (k * d)), abs(v) / 2], "V", r"\(c_k=\frac{A\sin(\pi kd)}{\pi k}=\frac{‹A›\sin(‹k›\pi/‹q›)}{‹k›\pi}=\)‹ANS›.")
@c.t(2)
def sqw(r):
    A, k = r.choice([1, 2, 5, 10, 12, 24]), r.choice([1, 3, 5, 7]); v = 4 * A / (math.pi * k)
    return N(r"A square wave switches between \(+‹A›\) V and \(-‹A›\) V. Find the peak of its harmonic number ‹k›.", v, [v / 2, 2 * v, A / k, 4 * A / math.pi if k > 1 else A, v / math.sqrt(2)], "V", r"\(b_k=\frac{4A}{\pi k}=\frac{4(‹A›)}{‹k›\pi}=\)‹ANS›.")
@c.t(2)
def parsv(r):
    a0, a, b = r.randint(1, 5), r.randint(1, 6), r.randint(1, 5); v = a0 ** 2 + 2 * a * a + 2 * b * b
    return N(r"A real periodic signal has \(c_0=‹a0›\), \(\lvert c_1\rvert=‹a›\), \(\lvert c_2\rvert=‹b›\) and no other harmonics for \(k\gt0\). Find its average power.", v, [a0 ** 2 + a * a + b * b, a0 ** 2 + (a * a + b * b) / 2, (a0 + 2 * a + 2 * b) ** 2, 2 * (a0 ** 2 + a * a + b * b), a0 + 2 * a + 2 * b], "W", r"Negative harmonics count too, because \(\lvert c_{-k}\rvert=\lvert c_k\rvert\). \(P=‹a0›^2+2(‹a›^2)+2(‹b›^2)=\)‹ANS›.")
@c.t(2)
def ftm(r):
    A, a, w = r.randint(1, 9), r.randint(1, 9), r.randint(1, 12); v = A / math.hypot(a, w)
    return N(r"\(x(t)=‹A›e^{-‹a›t}u(t)\). Find \(\lvert X(\omega)\rvert\) at \(\omega=‹w›\) rad/s.", v, [A / (a + w), A / a, A / (a * a + w * w), 2 * A * a / (a * a + w * w), v * 2], "", r"\(X(\omega)=\frac{‹A›}{‹a›+j\omega}\). \(\lvert X\rvert=\frac{‹A›}{\sqrt{‹a›^2+‹w›^2}}=\)‹ANS›.")
@c.t(2)
def two(r):
    a, A = r.randint(2, 9), r.randint(1, 6); f = lambda s: L(r"\frac{" + s[0] + "}{" + s[1] + "}")
    return Mc(r"Find the Fourier transform of \(‹A›e^{-‹a›\lvert t\rvert}\).", [f((sci(2 * A * a), sci(a * a) + r"+\omega^2")), f((sci(A), sci(a) + r"+j\omega")), f((sci(2 * A * a), sci(a) + r"+\omega^2")), f((sci(A * a), sci(a * a) + r"+\omega^2")), f((sci(2 * A * a), sci(a * a) + r"-\omega^2"))], r"Use the pair \(e^{-a\lvert t\rvert}\leftrightarrow\frac{2a}{a^2+\omega^2}\) with \(a=‹a›\), then multiply by ‹A›. The numerator is \(2(‹a›)(‹A›)=‹2*A*a›\).")
@c.t(2)
def shft(r):
    a, b = r.choice([2, 3, 4, 5]), r.randint(1, 5); k = a * b; f = lambda g, s, d: L((r"\tfrac{1}{" + sci(g) + "}" if g > 1 else "") + r"X\!\left(" + s + r"\right)e^{-j" + (sci(d) if d != 1 else "") + r"\omega}")
    return Mc(r"\(x(t)\leftrightarrow X(\omega)\). Find the transform of \(x(‹a›t-‹k›)\).", [f(a, rf"\tfrac{{\omega}}{{{a}}}", b), f(a, rf"\tfrac{{\omega}}{{{a}}}", k), f(1, rf"\tfrac{{\omega}}{{{a}}}", b), f(1, rf"{a}\omega", k), f(a, rf"{a}\omega", b)], r"Rewrite the argument: \(‹a›t-‹k›=‹a›(t-‹b›)\). Scaling gives \(\frac{1}{‹a›}X(\omega/‹a›)\). The delay of ‹b› adds the phase factor \(e^{-j‹b›\omega}\).")
@c.t(2)
def bw(r):
    t, u, k = r.choice([(1, r"\mu s", 1e-6), (2, r"\mu s", 1e-6), (5, r"\mu s", 1e-6), (10, r"\mu s", 1e-6), (25, r"\mu s", 1e-6), (50, r"\mu s", 1e-6), (200, r"\mu s", 1e-6)]); v = 1 / (t * k) / 1e3
    return N(r"A single rectangular pulse is \(‹t›\ \mathrm{‹u›}\) wide. At what frequency is the first zero of its spectrum?", v, [v / 2, 2 * v, v * 2 * math.pi, v / (2 * math.pi), v * 3], "kHz", r"The spectrum is zero when \(\omega\tau/2=\pi\), so \(f=1/\tau\). \(f=\frac{1}{‹t›\times10^{-6}}=\)‹ANS›.")
@c.t(2)
def rc(r):
    A, x = r.choice([1, 2, 5, 10, 12]), r.choice([.2, .5, 1, 2, 3, 5]); RC = r.choice([.1, .5, 1, 2]); w = x / RC * 1000; g = r.random() < .5; v = A / math.hypot(1, x) if g else -math.degrees(math.atan(x))
    return N(r"An RC low-pass has \(RC=‹RC›\) ms. The input is \(‹A›\cos(‹w›t)\) V. Find the ‹'amplitude' if g else 'phase shift'› of the output.", v, [A / (1 + x), A / (1 + x * x) if x != 1 else A / 3, A, A * x / math.hypot(1, x) if x != 1 else 2 * v] if g else [-v, -90 - v if x != 1 else -30, -math.degrees(x) if x < 1 else v / 2, 2 * v if x < 1 else -15], "V" if g else r"^\circ", r"\(\omega RC=‹x›\), so \(H=\frac{1}{1+j‹x›}\). " + (r"\(A_{out}=\frac{‹A›}{\sqrt{1+‹x›^2}}=\)‹ANS›." if g else r"\(\angle H=-\tan^{-1}(‹x›)=\)‹ANS›."))
@c.t(2)
def fcrc(r):
    R, C = r.choice([1, 1.5, 2.2, 3.3, 4.7, 10, 15]), r.choice([1, 2.2, 4.7, 10, 22, 47, 100]); v = 1 / (2 * math.pi * R * 1e3 * C * 1e-9)
    return N(r"Find the cutoff frequency of an RC low-pass with \(R=‹R›\ \mathrm{k\Omega}\) and \(C=‹C›\) nF.", v, [v * 2 * math.pi, v / 2, v / (2 * math.pi), v * 2, v * math.pi], "Hz", r"\(f_c=\frac{1}{2\pi RC}=\frac{1}{2\pi(‹R›\times10^3)(‹C›\times10^{-9})}=\)‹ANS›.")

# ---------------------------------------------------------------- M3
c.module(3, "Sampling theorem and aliasing", "Sampling & aliasing", "Lecture notes Ch. 4; Oppenheim Ch. 7", r"""
Find the Nyquist rate of a signal and choose a sampling rate
Find the frequency at which a tone appears after aliasing
Explain reconstruction, the zero-order hold and the anti-aliasing filter
Find the step size, SQNR and data rate of an ADC
""", r"""
Sampling :: x[n]=x_a(nT_s),\qquad f_s=\frac{1}{T_s}
Digital frequency :: \Omega=\omega T_s=\frac{2\pi f}{f_s}
Spectrum after sampling :: X_s(\omega)=\frac{1}{T_s}\sum_{k=-\infty}^{\infty}X_a(\omega-k\omega_s)
Sampling theorem :: f_s\gt2f_M,\qquad\text{Nyquist rate}=2f_M,\qquad\text{folding frequency}=\frac{f_s}{2}
Alias frequency :: f_a=\lvert f_0-kf_s\rvert,\qquad 0\le f_a\le\frac{f_s}{2}
Ideal reconstruction :: x_a(t)=\sum_nx[n]\,\mathrm{sinc}\!\left(\frac{t-nT_s}{T_s}\right)
Zero-order hold :: \lvert H_0(f)\rvert=T_s\,\lvert\mathrm{sinc}(f/f_s)\rvert,\qquad\text{droop at }f_s/2=3.92\ \mathrm{dB}
Anti-aliasing filter order (Butterworth) :: N\ge\frac{\log_{10}(10^{A/10}-1)}{2\log_{10}(f/f_c)}
Quantizer step :: \Delta=\frac{V_{FS}}{2^N},\qquad\lvert e_q\rvert\le\frac\Delta2
Quantization noise power :: \sigma_q^2=\frac{\Delta^2}{12}
SQNR of a full-scale sinusoid :: \mathrm{SQNR}\approx6.02N+1.76\ \mathrm{dB}
Oversampling gain :: 10\log_{10}M\ \mathrm{dB}\qquad\left(M=\frac{f_s}{2f_M}\right)
Data rate :: R=f_s\times N\times\text{channels}
""", r"""
A processor can only work with a list of numbers. Sampling turns a continuous voltage into that list. This module answers two questions: how often must we sample, and how many bits does each sample need?
!chain | The path of a signal through a digital processing system. | 640

# 3.1 Ideal sampling
Take one value every \(T_s\) seconds.
@Sampling
An analog frequency f becomes a digital frequency Ω. The whole range from 0 to \(f_s/2\) maps to 0 to π.
@Digital frequency
In the frequency domain, sampling makes **copies** of the spectrum at every multiple of the sampling rate.
@Spectrum after sampling
!copies | Copies of the spectrum. Top: sampled fast enough. Bottom: the copies overlap (aliasing). | 520

# 3.2 The sampling theorem
If the copies do not touch, one of them can be cut out with a low-pass filter and the signal is recovered **exactly**. The copies stay apart when the sampling rate is more than twice the highest frequency.
@Sampling theorem
where: f_M = highest frequency in the signal (Hz) ; f_s = sampling rate (samples/s)
First find the highest frequency. Squaring or multiplying sinusoids creates higher ones.
ex: Nyquist rates
Find the Nyquist rate of (a) cos 400πt + sin 700πt, (b) cos²(300πt), (c) cos(200πt) cos(500πt).
$ \text{(a)}\quad&f=200,\ 350\ \mathrm{Hz}\ \Rightarrow\ 700\ \mathrm{Hz}
$ \text{(b)}\quad&\tfrac12+\tfrac12\cos600\pi t\ \Rightarrow\ f_M=300,\ \text{rate}=600\ \mathrm{Hz}
$ \text{(c)}\quad&\text{sum frequency}=100+250=350\ \mathrm{Hz}\ \Rightarrow\ 700\ \mathrm{Hz}
ans: 700 Hz, 600 Hz and 700 Hz

# 3.3 Aliasing
When sampling is too slow, a high frequency gives exactly the same samples as a low one. The high tone takes on a false identity, an **alias**.
@Alias frequency
Choose the whole number k that puts the answer between 0 and \(f_s/2\).
!alias | A 9 Hz and a 1 Hz cosine give the same samples at 10 samples per second. | 480
Nothing done after sampling can undo aliasing, because the samples hold no trace of which tone was real. So an **analog** low-pass filter, the anti-aliasing filter, must come **before** the ADC.
A real filter needs room between its passband and the first frequency that folds back, \(f_s-f_M\). **Oversampling** widens that room, so a simple filter is enough.
@Anti-aliasing filter order (Butterworth)
where: A = attenuation needed at frequency f (dB) ; f_c = −3 dB frequency of the filter
ex: alias of a tone
A 7 kHz tone is sampled at 10 kHz. Then a 26 kHz tone is sampled at the same rate.
$ f_a&=\lvert7-10\rvert=3\ \mathrm{kHz}
$ f_a&=\lvert26-3(10)\rvert=4\ \mathrm{kHz}
ans: 3 kHz and 4 kHz. Both lie between 0 and 5 kHz.

# 3.4 Getting the signal back
Ideal reconstruction adds one sinc for each sample.
@Ideal reconstruction
A real DAC simply holds each value until the next one arrives, which gives a staircase. This **zero-order hold** acts as a mild low-pass filter. It weakens the top of the band and leaves small images that an analog low-pass filter removes.
@Zero-order hold

# 3.5 Quantization
An N-bit ADC rounds each sample to one of \(2^N\) levels. Rounding adds an error that behaves like noise.
@Quantizer step
@Quantization noise power
where: V_{FS} = full-scale range (V) ; \Delta = one step, also called one LSB (V)
Comparing the power of a full-scale sinusoid with this noise gives the best-known rule in data conversion: **each extra bit adds about 6 dB**.
@SQNR of a full-scale sinusoid
@Oversampling gain
@Data rate
| System | Sampling rate | Bits
| Telephone speech | 8 kHz | 8 (μ-law or A-law)
| CD audio | 44.1 kHz | 16
| Studio audio | 48 or 96 kHz | 24
ex: ADC design
A 12-bit ADC has a 0 to 5 V range. Find the step, the rms noise and the SQNR.
$ \Delta&=\frac{5}{2^{12}}=‹5000/4096›\ \mathrm{mV}
$ \sigma_q&=\frac{\Delta}{\sqrt{12}}=‹5000/4096/sqrt(12)›\ \mathrm{mV}
$ \mathrm{SQNR}&=6.02(12)+1.76=74\ \mathrm{dB}
ans: ‹sci(5000/4096)› mV, ‹sci(5000/4096/sqrt(12))› mV and 74 dB

tip: Key ideas
- Sample faster than twice the highest frequency.
- An alias always lies between 0 and \(f_s/2\).
- The anti-aliasing filter is analog and sits before the ADC.
- One more bit: 6 dB better, and half the step.

trap:
- Reading 200π as 200 Hz. Divide ω by 2π: it is 100 Hz.
- Forgetting that cos² doubles the frequency.
- Leaving the alias negative or above \(f_s/2\).
- Trying to remove aliasing with a digital filter.
""", r"""
The Nyquist rate of a signal whose highest frequency is \(f_M\) is :: \(2f_M\) :: \(f_M\) :: \(f_M/2\) :: \(4f_M\) :: The sampling rate must be greater than this value.
Where must an anti-aliasing filter be placed? :: Before the ADC :: After the ADC :: After the DAC :: Inside the processor :: After sampling, an alias cannot be told from a true signal.
Adding one bit to an ADC improves the SQNR by about :: 6 dB :: 3 dB :: 1.76 dB :: 10 dB :: The step halves, so the noise power falls by a factor of four.
In the frequency domain, sampling causes :: copies of the spectrum at multiples of \(f_s\) :: a shift of the spectrum by \(f_s\) :: removal of high frequencies :: a narrower spectrum :: Each copy is scaled by \(1/T_s\).
The folding frequency is :: \(f_s/2\) :: \(f_s\) :: \(2f_s\) :: \(f_M\) :: Frequencies above it fold back below it.
Ideal reconstruction adds together shifted :: sinc functions :: rectangles :: impulses only :: exponentials :: The sinc is the impulse response of the ideal low-pass filter.
A zero-order hold DAC output has the shape of :: a staircase :: straight lines between the samples :: a smooth sinusoid :: narrow impulses :: Each value is held until the next one.
Quantization error with rounding is never larger than :: half a step :: one step :: two steps :: the full-scale range :: The nearest level is at most \(\Delta/2\) away.
The digital frequency \(\Omega=\pi\) corresponds to which analog frequency? :: \(f_s/2\) :: \(f_s\) :: \(2f_s\) :: \(f_s/4\) :: \(\Omega=2\pi f/f_s\).
What is the main benefit of oversampling? :: A simpler analog anti-aliasing filter :: Fewer samples to store :: A lower data rate :: No need for an ADC :: The gap between the band and the first alias becomes wide.
Wagon wheels in films sometimes seem to turn backward. The cause is :: aliasing :: quantization :: leakage :: the Gibbs phenomenon :: The camera samples the motion too slowly.
Sampling at exactly \(2f_M\) can fail for a sinusoid because :: every sample can land on a zero crossing :: the ADC becomes unstable :: the spectrum disappears at dc :: the sinc function is infinite :: The theorem requires \(f_s\) to be greater than \(2f_M\).
""")

@c.t(3)
def nyq(r):
    a, b = r.sample(range(50, 1000, 50), 2); k = r.choice([0, 1, 2]); m = max(a, b)
    if k == 0: return N(r"Find the Nyquist rate of \(\cos(‹a›\pi t)+\sin(‹b›\pi t)\).", m, [m / 2, 2 * m, a + b, (a + b) / 2, min(a, b)], "Hz", r"The highest frequency is \(\frac{‹m›\pi}{2\pi}=‹m/2›\) Hz. \(2f_M=\)‹ANS›.")
    if k == 1: return N(r"Find the Nyquist rate of \(\cos^2(‹a›\pi t)\).", 2 * a, [a, a / 2, 4 * a, a * 1.5], "Hz", r"\(\cos^2\theta=\frac12+\frac12\cos2\theta\), so the frequency is \(\frac{‹2*a›\pi}{2\pi}=‹a›\) Hz. \(2f_M=\)‹ANS›.")
    return N(r"Find the Nyquist rate of \(\cos(‹a›\pi t)\cos(‹b›\pi t)\).", a + b, [m, (a + b) / 2, abs(a - b), 2 * (a + b)], "Hz", r"The product has the sum and difference frequencies. The highest is \(\frac{‹a›+‹b›}{2}=‹(a+b)/2›\) Hz. \(2f_M=\)‹ANS›.")
@c.t(3)
def ali(r):
    fs = r.choice([8, 10, 12, 20, 44.1, 48]); f = r.choice([round(fs * x, 1) for x in (.6, .7, .8, .9, 1.1, 1.3, 1.45, 1.7, 2.2, 2.6, 3.1)]); k = round(f / fs); v = round(abs(f - k * fs), 6)
    if v == 0: return ali(r)
    return N(r"A \(‹f›\) kHz tone is sampled at \(‹fs›\) kHz with no filter. At what frequency does it appear?", v, [abs(f - fs / 2), f, abs(fs - v), fs / 2, abs(f - fs) if k != 1 else f / 2], "kHz", r"The nearest multiple of the sampling rate is \(‹k›\times‹fs›=‹k*fs›\) kHz. \(f_a=\lvert‹f›-‹k*fs›\rvert=\)‹ANS›.")
@c.t(3)
def omg(r):
    fs, x = r.choice([8, 10, 16, 20, 40, 48]), r.choice([.05, .1, .125, .2, .25, .3, .4]); f = fs * x; v = 2 * x
    return N(r"A \(‹f›\) kHz tone is sampled at \(‹fs›\) kHz. Find its digital frequency as a multiple of \(\pi\) rad/sample.", v, [x, 4 * x, 1 / x, x / 2, 1 - v if v != .5 else .75], r"\pi", r"\(\Omega=\frac{2\pi f}{f_s}=\frac{2\pi(‹f›)}{‹fs›}=\)‹ANS› rad/sample.")
@c.t(3)
def stepq(r):
    n, V0 = r.choice([8, 10, 12, 14, 16]), r.choice([1, 2, 3.3, 5, 10]); w = r.random() < .5; d = V0 / 2 ** n * 1e3; v = d if w else d / math.sqrt(12)
    return N(r"A \(‹n›\)-bit ADC has a full-scale range of \(‹V0›\) V. Find its ‹'step size' if w else 'rms quantization noise'›.", v, [v / 2, v * 2, d / 12 if not w else d * 1024 / 1000 * 4, d if not w else V0 / n, v * 10], "mV", r"\(\Delta=\frac{‹V0›}{2^{‹n›}}=‹d›\) mV. " + (r"The step is ‹ANS›." if w else r"\(\sigma_q=\frac{\Delta}{\sqrt{12}}=\)‹ANS›."))
@c.t(3)
def sq(r):
    if r.random() < .5:
        n = r.choice([6, 8, 10, 12, 14, 16, 18, 20, 24]); v = 6.02 * n + 1.76
        return N(r"Find the ideal SQNR of a \(‹n›\)-bit converter with a full-scale sinusoid.", v, [6.02 * n - 3.5 * 1.76, 3.01 * n + 1.76, 10 * n, 6.02 * (n + 2), 6.02 * (n - 3)], "dB", r"\(\mathrm{SQNR}=6.02(‹n›)+1.76=\)‹ANS›.")
    S = r.choice([45, 58, 65, 72, 80, 90, 96, 105]); v = math.ceil((S - 1.76) / 6.02)
    return N(r"What is the smallest number of bits that gives an SQNR of at least \(‹S›\) dB?", v, [v - 1, v + 1, v + 3, v - 3, math.ceil(S / 3)], "bits", r"\(N\ge\frac{‹S›-1.76}{6.02}=‹(S-1.76)/6.02›\). Round up. \(N=\)‹ANS›.")
@c.t(3)
def rate(r):
    fs, n, ch, t = r.choice([8, 16, 44.1, 48, 96]), r.choice([8, 12, 16, 24]), r.choice([1, 2, 6]), 0; v = fs * n * ch
    return N(r"Audio is sampled at \(‹fs›\) kHz with \(‹n›\) bits on \(‹ch›\) channel‹'s' if ch>1 else ''›. Find the bit rate.", v, [fs * n / 8 * ch, fs * 2 ** (n / 4) * ch, v / ch if ch > 1 else 2 * v, fs * n * ch / 2, v * 1.5], "kbit/s", r"\(R=f_s\times N\times\text{channels}=(‹fs›)(‹n›)(‹ch›)=\)‹ANS›.")
@c.t(3)
def mem(r):
    fs, n, ch, t = r.choice([8, 16, 44.1, 48]), r.choice([8, 16, 24]), r.choice([1, 2]), r.choice([10, 30, 60, 180]); v = fs * 1e3 * n * ch * t / 8 / 1e6
    return N(r"How much storage does \(‹t›\) s of audio need at \(‹fs›\) kHz, \(‹n›\) bits and \(‹ch›\) channel‹'s' if ch>1 else ''›?", v, [v * 8, v / 2, v / 8, v * 2, v * 1.5], "MB", r"Eight bits make one byte. \(\frac{(‹fs›\times10^3)(‹n›)(‹ch›)(‹t›)}{8}=\)‹ANS›.")
@c.t(3)
def aaf(r):
    fm, fs, A = r.choice([(20, 48), (20, 96), (20, 192), (4, 10), (4, 16), (10, 40)]) + (r.choice([40, 50, 60, 72, 80, 96]),); f = fs - fm; x = math.log10(10 ** (A / 10) - 1) / (2 * math.log10(f / fm)); v = math.ceil(x)
    return N(r"A Butterworth anti-aliasing filter has \(f_c=‹fm›\) kHz and must give \(‹A›\) dB at \(‹f›\) kHz. Find the lowest order.", v, [v - 1 if v > 1 else 5, v + 2, 2 * v, math.ceil(v / 2) if v > 2 else v + 4, v + 1], "", r"\(N\ge\frac{\log_{10}(10^{‹A/10›}-1)}{2\log_{10}(‹f›/‹fm›)}=‹x›\). Round up. \(N=\)‹ANS›.")
@c.t(3)
def osr(r):
    M = r.choice([2, 4, 8, 16, 32, 64, 128, 256]); v = 10 * math.log10(M)
    return N(r"A converter oversamples by a factor of \(‹M›\) and then filters digitally. By how much does the SQNR improve?", v, [2 * v, v / 2, 6.02 * math.log2(M), 1.76 * M if M < 9 else v + 6.02, v + 1.76], "dB", r"The noise spreads over a band \(‹M›\) times wider, and the filter removes the rest. \(10\log_{10}‹M›=\)‹ANS›.")
@c.t(3)
def code(r):
    n, Vr = r.choice([8, 10, 12]), r.choice([2.5, 3.3, 5]); x = round(Vr * r.choice([.12, .2, .33, .45, .61, .75, .9]), 2); v = math.floor(x / Vr * 2 ** n)
    return N(r"A \(‹n›\)-bit ADC has \(V_{ref}=‹Vr›\) V. What output code does \(‹x›\) V give? (Round down.)", v, [math.floor(x / Vr * 2 ** (n - 1)), 2 ** n - v, math.floor(x / Vr * 1000) if n != 10 else math.floor(v * 1.2), math.floor(x * 2 ** n / 10), 2 * v], "", r"\(\text{code}=\left\lfloor\frac{V_{in}}{V_{ref}}2^N\right\rfloor=\left\lfloor\frac{‹x›}{‹Vr›}(‹2**n›)\right\rfloor=\)‹ANS›.", 5)

# ---------------------------------------------------------------- M4
c.module(4, "Discrete-time signals and LTI systems", "DT signals & LTI", "Lecture notes Ch. 2, 3.3; Oppenheim Ch. 2, 5", r"""
Write any sequence as a sum of shifted impulses
Read causality, stability and memory from the impulse response
Combine systems in cascade and in parallel, and find step responses
Find the frequency response of a DT system with the DTFT
""", r"""
Impulse decomposition :: x[n]=\sum_{k=-\infty}^{\infty}x[k]\,\delta[n-k]
Geometric sums :: \sum_{n=0}^{\infty}a^n=\frac{1}{1-a}\ (\lvert a\rvert\lt1),\qquad\sum_{n=0}^{N-1}a^n=\frac{1-a^N}{1-a}
Causal system :: h[n]=0\ \text{for }n\lt0,\qquad h(t)=0\ \text{for }t\lt0
Stable system :: \sum_n\lvert h[n]\rvert\lt\infty,\qquad\int\lvert h(t)\rvert\,dt\lt\infty
Memoryless system :: h[n]=K\delta[n]
Step response :: s[n]=\sum_{k=-\infty}^{n}h[k],\qquad h[n]=s[n]-s[n-1]
Step response, continuous :: s(t)=\int_{-\infty}^{t}h(\tau)\,d\tau,\qquad h(t)=\frac{ds}{dt}
Cascade and parallel :: h=h_1*h_2\ \text{(cascade)},\qquad h=h_1+h_2\ \text{(parallel)}
Inverse system :: h[n]*h_{inv}[n]=\delta[n]
RC step response :: s(t)=\left(1-e^{-t/RC}\right)u(t),\qquad h(t)=\frac{1}{RC}e^{-t/RC}u(t)
DTFT :: X(e^{j\Omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\Omega n},\qquad x[n]=\frac1{2\pi}\int_{-\pi}^{\pi}X(e^{j\Omega})e^{j\Omega n}\,d\Omega
DTFT pairs :: \delta[n]\leftrightarrow1,\qquad a^nu[n]\leftrightarrow\frac{1}{1-ae^{-j\Omega}},\qquad\delta[n-n_0]\leftrightarrow e^{-j\Omega n_0}
DTFT of an L-point pulse :: \frac{\sin(L\Omega/2)}{\sin(\Omega/2)}\,e^{-j\Omega(L-1)/2}
Gain at dc and at the top frequency :: H(e^{j0})=\sum_nh[n],\qquad H(e^{j\pi})=\sum_n(-1)^nh[n]
Decimation and interpolation :: x_d[n]=x[Mn],\qquad x_u[n]=x[n/L]\ \text{(zeros between)}
""", r"""
Discrete-time systems run on sequences of numbers. When a system is linear and time-invariant, its response to **one** impulse tells you its response to everything.

# 4.1 Sequences and impulses
A sequence is a list with a marked origin. An arrow under a value shows n = 0. Every sequence is a sum of scaled, shifted impulses.
@Impulse decomposition
For example, {2, −1, 3} starting at n = 0 is \(2\delta[n]-\delta[n-1]+3\delta[n-2]\).
!stems | A sequence split into three shifted impulses. | 600
Sums of exponentials appear in almost every problem.
@Geometric sums
ex: a finite geometric sum
Find the sum of (0.8)ⁿ from n = 0 to 9.
$ \sum_{n=0}^{9}0.8^n=\frac{1-0.8^{10}}{1-0.8}=‹(1-.8**10)/.2›
ans: ‹sci((1-.8**10)/.2)›. The infinite sum would be 5.

# 4.2 The impulse response
Feed \(\delta[n]\) into an LTI system. The output is its **impulse response** h[n]. By time invariance a later impulse gives a later copy, and by linearity a scaled impulse gives a scaled copy. The output for any input is the sum of those copies. That sum is convolution, the subject of module 5.
Everything about an LTI system can be read from h.
| Property | Condition on h
| Causal | zero before n = 0
| Stable | the sum of its absolute values is finite
| Memoryless | a single impulse at n = 0
| FIR | has a finite number of nonzero values; always stable
| IIR | goes on forever
@Causal system
@Stable system
@Memoryless system
ex: causal? stable?
Check (a) h[n] = 2ⁿ u[n], (b) h[n] = 0.9^|n|, (c) h[n] = u[n].
$ \text{(a)}\quad&\sum2^n=\infty
$ \text{(b)}\quad&1+2\sum_{n=1}^{\infty}0.9^n=1+2(9)=19
$ \text{(c)}\quad&\sum1=\infty
ans: (a) causal, unstable; (b) not causal, stable; (c) causal, unstable (the accumulator)

# 4.3 Step response
The step response is the running sum of h. Go back by taking differences.
@Step response
In continuous time the sum becomes an integral.
@Step response, continuous
The RC low-pass is the standard example. It reaches 63.2% after one time constant and 99% after 4.6.
@RC step response
ex: moving average
y[n] = (x[n] + x[n−1] + x[n−2] + x[n−3])/4. Find h and the step response.
$ h&=\{0.25,\ 0.25,\ 0.25,\ 0.25\}
$ s&=\{0.25,\ 0.5,\ 0.75,\ 1,\ 1,\dots\}
ans: it settles after 3 samples, with a gain of 1

# 4.4 Connecting systems
@Cascade and parallel
The order of a cascade does not matter for LTI systems. A system and its **inverse** in cascade give back the input.
@Inverse system
!connect | Cascade, parallel and feedback connections. | 620
ex: inverse systems
The first difference h₁ = δ[n] − δ[n−1] is followed by the accumulator h₂ = u[n]. Find the total.
$ h=h_1*h_2=u[n]-u[n-1]=\delta[n]
ans: they undo each other

# 4.5 The DTFT and frequency response
The discrete-time Fourier transform gives the spectrum of a sequence. The transform of h is the frequency response of the system.
@DTFT
It repeats every \(2\pi\). Low frequencies are near 0 (and \(2\pi\)); the highest is at \(\pi\).
@DTFT pairs
@DTFT of an L-point pulse
Two quick checks tell you what kind of filter you have.
@Gain at dc and at the top frequency
A larger gain at dc means low-pass. A larger gain at \(\pi\) means high-pass.
!dtft | Magnitude of the DTFT of (0.8)ⁿu[n]. It repeats every 2π and is low-pass. | 480
| Signal | Transform | Spectrum
| Periodic, continuous time | Fourier series | lines
| Not periodic, continuous time | Fourier transform | continuous
| Any sequence | DTFT | continuous, repeats every 2π
| Finite sequence, on a computer | DFT | N samples
ex: what kind of filter?
h[n] = (0.6)ⁿ u[n]. Find the gain at Ω = 0 and Ω = π.
$ \lvert H(e^{j0})\rvert&=\frac{1}{1-0.6}=2.5
$ \lvert H(e^{j\pi})\rvert&=\frac{1}{1+0.6}=0.625
ans: a low-pass filter

# 4.6 Changing the sampling rate
**Decimation** keeps every M-th sample. **Interpolation** puts L − 1 zeros between samples and then smooths them with a low-pass filter.
@Decimation and interpolation
Low-pass filter to \(\pi/M\) before decimating, or aliasing occurs, just as in module 3.

tip: Key ideas
- An LTI system is completely described by h[n].
- Causal: h starts at 0 or later. Stable: h can be summed in absolute value.
- Step response is the running sum of h.
- dc gain is the sum of h.

trap:
- Checking stability with \(\sum h\) instead of \(\sum\lvert h\rvert\).
- Thinking that a causal system must be stable. The two are separate.
- Adding impulse responses in a cascade. Add for parallel, convolve for cascade.
- Forgetting that the DTFT repeats every \(2\pi\).
""", r"""
An LTI system is completely described by its :: impulse response :: input signal :: sampling rate :: output power :: Every output is a sum of scaled, shifted impulse responses.
A discrete LTI system is BIBO stable when :: \(\sum\lvert h[n]\rvert\) is finite :: \(h[n]=0\) for \(n\lt0\) :: \(\sum h[n]=0\) :: \(h[n]\) is periodic :: The impulse response must be absolutely summable.
A discrete LTI system is causal when :: \(h[n]=0\) for \(n\lt0\) :: \(\sum\lvert h[n]\rvert\) is finite :: \(h[0]=0\) :: \(h[n]=h[-n]\) :: It cannot respond before the impulse arrives.
Every FIR system is :: stable :: unstable :: memoryless :: noncausal :: A finite number of finite values always has a finite sum.
The impulse responses of two systems in parallel are :: added :: multiplied :: convolved :: subtracted :: Both get the same input, and their outputs add.
The DTFT of any sequence is periodic in \(\Omega\) with period :: \(2\pi\) :: \(\pi\) :: \(\pi/2\) :: \(f_s\) :: \(e^{-j(\Omega+2\pi)n}=e^{-j\Omega n}\) for whole n.
The step response of a discrete LTI system is :: the running sum of \(h[n]\) :: the first difference of \(h[n]\) :: \(h[n]\) times \(n\) :: the square of \(h[n]\) :: A step is a sum of impulses, so the responses add up.
The system with \(h[n]=\delta[n-3]\) :: delays the input by 3 samples :: advances the input by 3 samples :: multiplies the input by 3 :: keeps every third sample :: Convolving with a shifted impulse shifts the signal.
The first difference system \(y[n]=x[n]-x[n-1]\) is :: a high-pass filter :: a low-pass filter :: an all-pass filter :: unstable :: Its gain is 0 at \(\Omega=0\) and 2 at \(\Omega=\pi\).
A system with \(h[n]=0.9^{\lvert n\rvert}\) is :: stable but not causal :: causal but unstable :: causal and stable :: neither causal nor stable :: It is nonzero for negative n, but its sum is finite (19).
The dc gain of a discrete system equals :: the sum of \(h[n]\) :: \(h[0]\) :: the largest value of \(h[n]\) :: the number of samples in \(h[n]\) :: Set \(\Omega=0\) in the DTFT.
Before keeping every M-th sample, a signal should be :: low-pass filtered to \(\pi/M\) :: high-pass filtered :: multiplied by M :: padded with zeros :: Otherwise the slower rate causes aliasing.
The inverse of the accumulator is :: the first difference :: another accumulator :: a one-sample delay :: a moving average :: \(u[n]-u[n-1]=\delta[n]\).
""")

@c.t(4)
def geo(r):
    a, n = r.choice([.2, .4, .5, .6, .7, .8, .9]), r.choice([4, 5, 6, 8, 10]); w = r.random() < .5; v = 1 / (1 - a) if w else (1 - a ** n) / (1 - a)
    return N((r"Evaluate \(\sum_{n=0}^{\infty}(‹a›)^n\)." if w else r"Evaluate \(\sum_{n=0}^{‹n-1›}(‹a›)^n\)."), v, [a / (1 - a), 1 / (1 + a), (1 - a ** (n - 1)) / (1 - a), 1 / (1 - a * a), v * 1.3], "", r"\(\frac{1}{1-‹a›}=\)‹ANS›." if w else r"There are ‹n› terms. \(\frac{1-(‹a›)^{‹n›}}{1-‹a›}=\)‹ANS›.")
@c.t(4)
def absum(r):
    K, a = r.randint(1, 5), r.choice([-.9, -.8, -.5, -.4, .5, .6, .8]); b = r.random() < .5; v = K / (1 - abs(a)) if not b else K * (1 + 2 * abs(a) / (1 - abs(a)))
    return N(r"Find \(\sum\lvert h[n]\rvert\) for \(h[n]=‹K›(‹a›)^{" + (r"\lvert n\rvert" if b else "n") + r"}‹'' if b else 'u[n]'›\).", v, [K / (1 - a) if a < 0 else K * a / (1 - a), K / (1 - abs(a)) if b else K / (1 - a * a), 2 * v, K / (1 + abs(a)), 2 * K / (1 - abs(a)) if b else v / 2], "", (r"Both sides of \(n=0\) count. \(‹K›\left[1+\frac{2(‹abs(a)›)}{1-‹abs(a)›}\right]=\)‹ANS›." if b else r"Take absolute values first. \(\frac{‹K›}{1-‹abs(a)›}=\)‹ANS›.") + " It is finite, so the system is stable.")
@c.t(4)
def stp(r):
    h = [ri(r, -4, 6) for _ in range(4)]; k = r.choice([2, 3]); s = [sum(h[:i + 1]) for i in range(4)]
    return Mc(r"\(h[n]=‹seq(h)›\) starts at \(n=0\). Find the first four values of the step response.", [L(seq(s)), L(seq([h[0]] + [h[i] - h[i - 1] for i in range(1, 4)])), L(seq(h)), L(seq([sum(h[i:]) for i in range(4)])), L(seq([s[0], s[1], s[2], s[2]])), L(seq([-t for t in s]))], r"Keep a running sum of h. \(s=\{‹h[0]›,\ ‹h[0]›+(‹h[1]›),\ \dots\}=‹seq(s)›\).")
@c.t(4)
def fromstep(r):
    h = [ri(r, -5, 7) for _ in range(4)]; s = [sum(h[:i + 1]) for i in range(4)]
    return Mc(r"An LTI system has the step response \(s[n]=‹seq(s)›\) for \(n=0\) to 3, then stays constant. Find \(h[n]\).", [L(seq(h)), L(seq([sum(s[:i + 1]) for i in range(4)])), L(seq(s)), L(seq([h[0], *[-t for t in h[1:]]])), L(seq(h[::-1])), L(seq([h[0] + 1, *h[1:]]))], r"\(h[n]=s[n]-s[n-1]\). The differences are \(‹seq(h)›\).")
@c.t(4)
def casc(r):
    a, b = [ri(r, -3, 4), ri(r, -3, 4)], [ri(r, -3, 4), ri(r, -3, 4)]; y = conv(a, b)
    return Mc(r"\(h_1=‹seq(a)›\) and \(h_2=‹seq(b)›\), both starting at \(n=0\), are in cascade. Find the overall impulse response.", [L(seq(y)), L(seq([a[0] + b[0], a[1] + b[1]])), L(seq([a[0] * b[0], a[1] * b[1]])), L(seq([y[0], a[0] * b[1] - a[1] * b[0], y[2]])), L(seq([y[0], y[1] + 1, y[2]])), L(seq([*a, *b]))], r"Convolve. \(y[0]=‹a[0]*b[0]›\), \(y[1]=(‹a[0]›)(‹b[1]›)+(‹a[1]›)(‹b[0]›)=‹y[1]›\), \(y[2]=‹y[2]›\).")
@c.t(4)
def dcg(r):
    h = [ri(r, -3, 6) for _ in range(r.choice([3, 4, 5]))]; w = r.random() < .5; a, b = sum(h), sum(v * (-1) ** i for i, v in enumerate(h)); v = a if w else b
    if a == b or v == 0: return dcg(r)
    return N(r"\(h[n]=‹seq(h)›\) starts at \(n=0\). Find \(H(e^{j\Omega})\) at \(\Omega=‹'0' if w else chr(960)›\).", v, [b if w else a, max(h), -v, sum(map(abs, h)), h[0]], "", r"Put \(\Omega=0\): add all the values. \(H=\)‹ANS›." if w else r"Put \(\Omega=\pi\): the signs alternate. \(H=h[0]-h[1]+h[2]-\dots=\)‹ANS›.")
@c.t(4)
def dt1(r):
    a = r.choice([-.8, -.5, .4, .5, .6, .7, .8, .9]); t, W = r.choice([("0", 0), (r"\pi/3", math.pi / 3), (r"\pi/2", math.pi / 2), (r"2\pi/3", 2 * math.pi / 3), (r"\pi", math.pi)]); v = 1 / abs(1 - a * cmath.exp(-1j * W))
    return N(r"\(h[n]=(‹a›)^nu[n]\). Find \(\lvert H(e^{j\Omega})\rvert\) at \(\Omega=‹t›\).", v, [1 / abs(1 + a * cmath.exp(-1j * W)) if abs(W - math.pi / 2) > .1 else 1 / (1 - a), 1 / v, v * v if abs(v - 1) > .05 else 2 * v, 1 / math.sqrt(1 - a * a) , 1 / (1 - a * a)], "", r"\(\lvert H\rvert=\frac{1}{\lvert1-(‹a›)e^{-j‹t›}\rvert}=\frac{1}{\sqrt{1-2(‹a›)\cos\Omega+(‹a›)^2}}=\)‹ANS›.")
@c.t(4)
def rcst(r):
    V0, tau, k = r.choice([3.3, 5, 9, 12]), r.choice([.5, 1, 2, 4.7, 10]), r.choice([.5, 1, 1.5, 2, 3]); w = r.random() < .5
    if w: v = V0 * (1 - math.exp(-k)); return N(r"An RC low-pass with \(RC=‹tau›\) ms gets a \(‹V0›\) V step. Find the output after \(‹k*tau›\) ms.", v, [V0 * math.exp(-k), V0 * k / (1 + k), V0 * .632 if k != 1 else V0 * .5, V0, v / 2], "V", r"\(y=‹V0›(1-e^{-t/RC})=‹V0›(1-e^{-‹k›})=\)‹ANS›.")
    p = r.choice([50, 80, 90, 95, 99]); v = tau * math.log(100 / (100 - p)); return N(r"An RC low-pass has \(RC=‹tau›\) ms. How long does its step response take to reach \(‹p›\)% of the final value?", v, [tau * p / 100, tau * math.log(100 / p), 5 * tau, tau * math.log10(100 / (100 - p)), 2 * v], "ms", r"\(1-e^{-t/RC}=‹p/100›\). \(t=RC\ln\frac{1}{‹1-p/100›}=\)‹ANS›.")
@c.t(4)
def mavg(r):
    n = r.choice([3, 4, 5, 6, 8, 10]); fs = r.choice([100, 240, 500, 1000, 8000]); v = fs / n
    return N(r"An \(‹n›\)-point moving average runs at \(f_s=‹fs›\) Hz. What is the lowest frequency that it removes completely?", v, [fs / (2 * n), fs / 2, 2 * fs / n, fs / (n + 1), fs / (n - 1)], "Hz", r"\(\sin(L\Omega/2)=0\) first at \(\Omega=\frac{2\pi}{‹n›}\). \(f=\frac{\Omega f_s}{2\pi}=\frac{‹fs›}{‹n›}=\)‹ANS›.")
@c.t(4)
def delayh(r):
    a, b, p, q = ri(r, 1, 5), ri(r, 1, 5), r.randint(0, 2), r.randint(3, 5); k = r.randint(1, 3); f = lambda A, m, B, n: L((sci(A) if A != 1 else "") + rf"\delta[n-{m}]+" + (sci(B) if B != 1 else "") + rf"\delta[n-{n}]")
    d = lambda m: r"\delta[n]" if m == 0 else rf"\delta[n-{m}]"
    return Mc(r"\(h_1=\delta[n-‹k›]\) is followed by \(h_2=‹a›‹d(p)›\) and \(h_3=‹b›‹d(q)›\) in parallel. Find the overall \(h[n]\).", [f(a, p + k, b, q + k), f(a, p + k, b, q), f(a * b, p + k, a * b, q + k) if a * b > max(a, b) else f(a + b, p + k, a + b, q + k), f(b, p + k, a, q + k) if a != b else f(a + 1, p + k, b, q + k), f(a, p + k + 1, b, q + k + 1)], r"\(h=h_1*(h_2+h_3)\). Convolving with \(\delta[n-‹k›]\) delays each term by ‹k›.")

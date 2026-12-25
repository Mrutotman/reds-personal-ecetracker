from sssp_core import *

# ---------------------------------------------------------------- M5
c.module(5, "Convolution", "Convolution", "Lecture notes Ch. 2; Oppenheim Ch. 2", r"""
Convolve two finite sequences with the table method and check the length
Convolve signals that go on forever with a geometric sum
Evaluate the convolution integral by flipping and sliding
Use the properties of convolution to save work
""", r"""
Convolution sum :: y[n]=x[n]*h[n]=\sum_{k=-\infty}^{\infty}x[k]\,h[n-k]
Convolution integral :: y(t)=x(t)*h(t)=\int_{-\infty}^{\infty}x(\tau)\,h(t-\tau)\,d\tau
Length and start :: L_y=L_x+L_h-1,\qquad n_y=n_x+n_h
Sum check :: \sum_ny[n]=\left(\sum_nx[n]\right)\left(\sum_nh[n]\right)
Commutative and associative :: x*h=h*x,\qquad(x*h_1)*h_2=x*(h_1*h_2)
Distributive :: x*(h_1+h_2)=x*h_1+x*h_2
Impulse and shift :: x[n]*\delta[n-n_0]=x[n-n_0],\qquad x(t)*\delta(t-t_0)=x(t-t_0)
Convolving with a step :: x(t)*u(t)=\int_{-\infty}^{t}x(\tau)\,d\tau
Step and exponential :: u(t)*e^{-at}u(t)=\frac1a\left(1-e^{-at}\right)u(t)
Two different exponentials :: e^{-at}u(t)*e^{-bt}u(t)=\frac{e^{-at}-e^{-bt}}{b-a}\,u(t)
Two equal exponentials :: e^{-at}u(t)*e^{-at}u(t)=t\,e^{-at}u(t)
Discrete step and exponential :: u[n]*a^nu[n]=\frac{1-a^{n+1}}{1-a}\,u[n]
Two discrete exponentials :: a^nu[n]*b^nu[n]=\frac{a^{n+1}-b^{n+1}}{a-b}\,u[n]
""", r"""
Convolution answers the main question about an LTI system: **given the input and the impulse response, what comes out?**

# 5.1 Where the formula comes from
Follow three short steps.
1. The input is a sum of impulses: \(x[n]=\sum x[k]\,\delta[n-k]\).
2. The system turns each impulse \(\delta[n-k]\) into \(h[n-k]\) (time invariance).
3. The output is the sum of these scaled, shifted copies (linearity).
@Convolution sum
In continuous time the sum becomes an integral.
@Convolution integral
where: x = input ; h = impulse response ; k,\ \tau = the variable that is summed or integrated; it disappears from the answer

# 5.2 Finite sequences: the table method
Write one sequence under the other and multiply, as in long multiplication, but **without carrying**. Each column adds up to one output sample.
| | n = 0 | n = 1 | n = 2 | n = 3
| x × h[0] = {1, 2, 3} × 1 | 1 | 2 | 3 | &nbsp;
| x × h[1] = {1, 2, 3} × 1, moved one place | &nbsp; | 1 | 2 | 3
| **y[n]** | **1** | **3** | **5** | **3**
!convdt | The table above as a sum of scaled, shifted copies. | 560
Always check the length, the starting index and the total.
@Length and start
@Sum check
In the example: 3 + 2 − 1 = 4 samples, and (1 + 2 + 3)(1 + 1) = 12 = 1 + 3 + 5 + 3.
ex: table method with signs
x = {2, −1, 3} starts at n = −1 and h = {1, 4} starts at n = 0. Find y.
$ x\cdot1&:\ \ 2,\ -1,\ \ 3
$ x\cdot4&:\quad\ \ \ \ 8,\ -4,\ 12
$ y&=\{2,\ 7,\ -1,\ 12\}
ans: y starts at n = −1 + 0 = −1. Check: (4)(5) = 20 = 2 + 7 − 1 + 12.

# 5.3 The convolution integral: flip and slide
1. Draw \(x(\tau)\).
2. Flip h to get \(h(-\tau)\).
3. Slide it by t to get \(h(t-\tau)\).
4. For each range of t, integrate the product where the two overlap.
!flip | Flip and slide for a step input and a decaying exponential. The shaded overlap is y(t). | 620
ex: step into an RC-type system
x(t) = u(t) and h(t) = e^(−3t) u(t). Find y(t).
$ t\lt0:\quad y&=0\quad\text{(no overlap)}
$ t\gt0:\quad y&=\int_0^te^{-3(t-\tau)}\,d\tau=e^{-3t}\left[\frac{e^{3\tau}}{3}\right]_0^t=\tfrac13\left(1-e^{-3t}\right)
ans: \(y(t)=\frac13(1-e^{-3t})u(t)\). It settles at 1/3.
ex: two rectangles
x(t) and h(t) are both 1 for 0 ≤ t ≤ 2. Find y(t).
$ 0\le t\le2:\quad y&=\int_0^td\tau=t
$ 2\le t\le4:\quad y&=\int_{t-2}^2d\tau=4-t
ans: a triangle of height 2 at t = 2, from 0 to 4. Rectangles of **different** widths give a trapezoid.

# 5.4 Results worth remembering
@Step and exponential
@Two different exponentials
@Two equal exponentials
@Discrete step and exponential
@Two discrete exponentials
ex: two exponentials
Convolve e^(−t) u(t) with e^(−4t) u(t) and find the value at t = 0.5 s.
$ y(t)&=\frac{e^{-t}-e^{-4t}}{4-1}u(t)
$ y(0.5)&=\frac{0.6065-0.1353}{3}=‹(exp(-.5)-exp(-2))/3›
ans: ‹sci((exp(-.5)-exp(-2))/3)›

# 5.5 Properties
@Commutative and associative
Commutative means you may flip whichever signal is easier. Associative means a cascade can be replaced by one system.
@Distributive
@Impulse and shift
An impulse is the "1" of convolution: it returns the signal unchanged, only shifted.
@Convolving with a step
In the frequency domain (module 2) and in the z domain (module 7) convolution becomes ordinary multiplication. For long signals this is much faster.

tip: Key ideas
- Output length = sum of the lengths − 1.
- Flip **one** signal, not both.
- The starting indices add.
- Two equal rectangles give a triangle; two unequal ones give a trapezoid.

trap:
- Carrying digits in the table method.
- Forgetting the range of t for which each answer holds.
- Losing the starting index of the output.
- Multiplying the two sequences sample by sample. That is not convolution.
""", r"""
Two sequences of lengths 6 and 4 are convolved. The output has length :: 9 :: 10 :: 24 :: 6 :: \(L_x+L_h-1=6+4-1\).
What is \(x(t)*\delta(t-3)\)? :: \(x(t-3)\) :: \(x(3)\) :: \(x(t+3)\) :: \(3x(t)\) :: Convolving with a shifted impulse shifts the signal by the same amount.
Convolving two identical rectangular pulses gives :: a triangle :: a wider rectangle :: a trapezoid with a flat top :: a sinc function :: The overlap grows to a maximum and then falls at the same rate.
Convolving two rectangles of different widths gives :: a trapezoid :: a triangle :: a rectangle :: an exponential :: The overlap stays constant while the narrow pulse is fully inside the wide one.
Which operation is done first on \(h\) in the flip-and-slide method? :: It is flipped about the vertical axis :: It is differentiated :: It is squared :: It is stretched :: \(h(t-\tau)\) is \(h(-\tau)\) moved by t.
Because convolution is commutative, :: either signal can be flipped :: both signals must be flipped :: no signal needs flipping :: the output equals the input :: \(x*h=h*x\).
Convolving a signal with a unit step is the same as :: integrating it :: differentiating it :: squaring it :: flipping it :: \(\int x(\tau)u(t-\tau)\,d\tau=\int_{-\infty}^{t}x(\tau)\,d\tau\).
x starts at \(n=-2\) and h starts at \(n=3\). The output starts at :: \(n=1\) :: \(n=-2\) :: \(n=3\) :: \(n=5\) :: The starting indices add.
In the frequency domain, convolution becomes :: multiplication :: addition :: division :: another convolution :: This is why filters are often analysed through \(H(\omega)\).
The sum of all output samples of \(x*h\) equals :: the product of the sums of x and h :: the sum of the sums of x and h :: the product of the lengths :: the largest value of x times the largest of h :: It is a quick check on hand calculations.
Two LTI systems in cascade can be replaced by one system whose impulse response is :: \(h_1*h_2\) :: \(h_1+h_2\) :: \(h_1h_2\) :: \(h_1-h_2\) :: This is the associative property.
For t where the flipped, shifted h does not overlap x, the output is :: zero :: one :: equal to x(t) :: undefined :: The product inside the integral is zero everywhere.
""")

@c.t(5)
def cv(r):
    a = [ri(r, -3, 5) for _ in range(3)]; b = [ri(r, -3, 4) for _ in range(r.choice([2, 3]))]; y = conv(a, b); m = min(len(a), len(b))
    corr = conv(a, b[::-1]); alt = list(y); alt[1] += r.choice([-2, 2, 3])
    return Mc(r"Find \(‹seq(a)›*‹seq(b)›\). Both start at \(n=0\).", [L(seq(y)), L(seq(corr)), L(seq(alt)), L(seq([p * q for p, q in zip(a, b)])), L(seq([-t if i % 2 else t for i, t in enumerate(y)])), L(seq(y[:-1]))], r"Multiply without carrying and add the columns. The length is \(‹len(a)›+‹len(b)›-1=‹len(y)›\). Check the total: \((‹sum(a)›)(‹sum(b)›)=‹sum(y)›\). \(y=‹seq(y)›\).")
@c.t(5)
def one(r):
    a = [ri(r, -4, 6) for _ in range(4)]; b = [ri(r, -3, 5) for _ in range(3)]; y = conv(a, b); k = r.choice([2, 3]); v = y[k]; ts = "+".join(f"({a[i]})({b[k-i]})" for i in range(4) if 0 <= k - i < 3)
    if v == 0: return one(r)
    w = sum(a[i] * b[2 - (k - i)] for i in range(4) if 0 <= k - i < 3)
    return N(r"\(x=‹seq(a)›\) and \(h=‹seq(b)›\) start at \(n=0\). Find \(y[‹k›]\) for \(y=x*h\).", v, [w, y[k - 1], y[k + 1], -v, a[k] * b[2]], "", r"Add the products whose indices sum to ‹k›. \(y[‹k›]=‹ts›=\)‹ANS›.")
@c.t(5)
def lens(r):
    a, b = r.randint(5, 200), r.randint(3, 64); s, t = r.randint(-9, 5), r.randint(-5, 9); w = r.random() < .5
    if w: return N(r"A \(‹a›\)-sample signal passes through a \(‹b›\)-tap FIR filter. How many output samples are there?", a + b - 1, [a + b, a * b, a, a + b + 1, abs(a - b) + 1], "samples", r"\(L_y=L_x+L_h-1=‹a›+‹b›-1=\)‹ANS›.", 5)
    e = s + a - 1 + t + b - 1; return Mc(r"x is nonzero for \(‹s›\le n\le‹s+a-1›\) and h for \(‹t›\le n\le‹t+b-1›\). Where can \(x*h\) be nonzero?", [L(rf"{s+t}\le n\le{e}"), L(rf"{min(s,t)}\le n\le{max(s+a-1,t+b-1)}"), L(rf"{s+t}\le n\le{e+1}"), L(rf"{s-t}\le n\le{s+a-1-t}"), L(rf"0\le n\le{a+b-2}"), L(rf"{s+t+1}\le n\le{e+1}")], r"Add the starting indices and add the ending indices. The start is \(‹s›+(‹t›)=‹s+t›\) and the end is \(‹s+a-1›+‹t+b-1›=‹e›\).")
@c.t(5)
def su(r):
    a, t, A = r.choice([.5, 1, 2, 3, 4, 5]), r.choice([.1, .2, .5, 1, 2]), r.randint(1, 6); v = A / a * (1 - math.exp(-a * t))
    return N(r"\(x(t)=‹A›u(t)\) and \(h(t)=e^{-‹a›t}u(t)\). Find \(y(‹t›)\).", v, [A * (1 - math.exp(-a * t)) if a != 1 else A * math.exp(-t), A * math.exp(-a * t), A / a, A / a * math.exp(-a * t), v * 2], "", r"For positive t: \(y(t)=\frac{‹A›}{‹a›}(1-e^{-‹a›t})\). \(y(‹t›)=\)‹ANS›.")
@c.t(5)
def ee(r):
    a, b = r.sample([1, 2, 3, 4, 5, 6], 2); a, b = min(a, b), max(a, b); t = r.choice([.1, .2, .25, .5, 1]); v = (math.exp(-a * t) - math.exp(-b * t)) / (b - a)
    return N(r"\(x(t)=e^{-‹a›t}u(t)\) and \(h(t)=e^{-‹b›t}u(t)\). Find \((x*h)(t)\) at \(t=‹t›\) s.", v, [math.exp(-a * t) - math.exp(-b * t) if b - a != 1 else v * 3, math.exp(-(a + b) * t), (math.exp(-a * t) + math.exp(-b * t)) / (a + b), t * math.exp(-a * t), v / 2], "", r"\(y(t)=\frac{e^{-‹a›t}-e^{-‹b›t}}{‹b›-‹a›}\). \(y(‹t›)=\frac{‹math.exp(-a*t)›-‹math.exp(-b*t)›}{‹b-a›}=\)‹ANS›.")
@c.t(5)
def rect2(r):
    A, B, p, q = r.randint(1, 5), r.randint(1, 5), r.randint(1, 4), r.randint(5, 9); w = r.choice([0, 1]); v = [A * B * p, p + q][w]
    return N(r"x(t) is a pulse of height \(‹A›\) from 0 to \(‹p›\) s, and h(t) a pulse of height \(‹B›\) from 0 to \(‹q›\) s. Find the ‹['greatest value','duration'][w]› of \(x*h\).", v, [[A * B * q, A * B, A * B * p * q, (A + B) * p, v / 2], [q, q - p, p * q, p + q + 1, p]][w], ["", "s"][w], [r"The overlap is never longer than the shorter pulse. \(y_{max}=(‹A›)(‹B›)(‹p›)=\)‹ANS›.", r"The durations add. \(‹p›+‹q›=\)‹ANS›."][w])
@c.t(5)
def tri(r):
    A, B, T = r.randint(1, 4), r.randint(1, 4), r.randint(2, 6); t = r.choice([.25, .5, .75, 1.25, 1.5]) * T; v = A * B * (t if t <= T else 2 * T - t)
    return N(r"Two pulses, of heights ‹A› and ‹B›, both last from 0 to \(‹T›\) s. Find the value of their convolution at \(t=‹t›\) s.", v, [A * B * T, A * B, A * B * (2 * T - t if t <= T else t), v / 2, (A + B) * t], "", (r"While the pulses still slide together, the overlap is t. \(y=(‹A›)(‹B›)(‹t›)=\)‹ANS›." if t <= T else r"The pulses are sliding apart, so the overlap is \(2T-t=‹2*T-t›\). \(y=(‹A›)(‹B›)(‹2*T-t›)=\)‹ANS›."))
@c.t(5)
def dstep(r):
    a, n = r.choice([.2, .4, .5, .6, .8, .9]), r.randint(2, 6); f = r.random() < .35; v = 1 / (1 - a) if f else (1 - a ** (n + 1)) / (1 - a)
    if f: return N(r"\(h[n]=(‹a›)^nu[n]\) gets a unit step. What value does the output settle at?", v, [a / (1 - a), 1 / (1 + a), 1, 1 / a if abs(1/a - v) > .05 else 3 * v, v / 2], "", r"As n grows, \(a^{n+1}\to0\). \(y[\infty]=\frac{1}{1-‹a›}=\)‹ANS›.")
    return N(r"\(y[n]=u[n]*(‹a›)^nu[n]\). Find \(y[‹n›]\).", v, [(1 - a ** n) / (1 - a), 1 / (1 - a), a ** n, a ** (n + 1) / (1 - a), v / 2], "", r"\(y[‹n›]=\frac{1-(‹a›)^{‹n+1›}}{1-‹a›}=\)‹ANS›.")
@c.t(5)
def dee(r):
    a, b = r.sample([.2, .3, .4, .5, .6, .8, .9], 2); n = r.randint(1, 4); v = (a ** (n + 1) - b ** (n + 1)) / (a - b)
    return N(r"\(y[n]=(‹a›)^nu[n]*(‹b›)^nu[n]\). Find \(y[‹n›]\).", v, [(a ** n - b ** n) / (a - b), (a * b) ** n, a ** n + b ** n, (a + b) ** n, v / 2], "", r"\(y[n]=\frac{a^{n+1}-b^{n+1}}{a-b}\). \(y[‹n›]=\frac{(‹a›)^{‹n+1›}-(‹b›)^{‹n+1›}}{‹a›-‹b›}=\)‹ANS›.")
@c.t(5)
def findh(r):
    h = [ri(r, -3, 5), ri(r, -4, 5)]; x = [ri(r, 1, 4), ri(r, -4, 5)]; y = conv(x, h)
    return Mc(r"An FIR system gives \(y=‹seq(y)›\) for \(x=‹seq(x)›\), both from \(n=0\). Find \(h\).", [L(seq(h)), L(seq(h[::-1])), L(seq([h[0], -h[1]])), L(seq([y[0], y[1]])), L(seq([h[0], h[1] + 1])), L(seq([y[i] - x[i] for i in range(2)]))], r"Solve one sample at a time. \(h[0]=\frac{y[0]}{x[0]}=\frac{‹y[0]›}{‹x[0]›}=‹h[0]›\). \(h[1]=\frac{y[1]-x[1]h[0]}{x[0]}=\frac{‹y[1]›-(‹x[1]*h[0]›)}{‹x[0]›}=‹h[1]›\).")

# ---------------------------------------------------------------- M6
c.module(6, "Correlation", "Correlation", "Lecture notes Ch. 8.3; Oppenheim Ch. 2 problems", r"""
Find the autocorrelation and cross-correlation of finite sequences
Say how correlation differs from convolution
Use the properties of autocorrelation to reject a wrong answer
Find a time delay, distance or direction from the peak of a cross-correlation
""", r"""
Cross-correlation :: r_{xy}[k]=\sum_{n=-\infty}^{\infty}x[n]\,y[n+k]
Autocorrelation :: r_{xx}[k]=\sum_{n=-\infty}^{\infty}x[n]\,x[n+k]
Continuous-time correlation :: r_{xy}(\tau)=\int_{-\infty}^{\infty}x(t)\,y(t+\tau)\,dt
Correlation as a convolution :: r_{xy}[k]=x[-k]*y[k]
Symmetry :: r_{xx}[-k]=r_{xx}[k],\qquad r_{xy}[-k]=r_{yx}[k]
Peak of the autocorrelation :: \lvert r_{xx}[k]\rvert\le r_{xx}[0]=E_x
Bound on the cross-correlation :: \lvert r_{xy}[k]\rvert\le\sqrt{E_xE_y}
Normalized correlation coefficient :: \rho_{xy}[k]=\frac{r_{xy}[k]}{\sqrt{r_{xx}[0]\,r_{yy}[0]}},\qquad-1\le\rho\le1
Power signals :: R_{xx}(\tau)=\frac{1}{T_0}\int_{T_0}x(t)\,x(t+\tau)\,dt
Autocorrelation of a sinusoid :: A\cos(\omega_0t+\phi)\ \Rightarrow\ R_{xx}(\tau)=\frac{A^2}{2}\cos\omega_0\tau
Autocorrelation of a decaying exponential :: a^nu[n]\ \Rightarrow\ r_{xx}[k]=\frac{a^{\lvert k\rvert}}{1-a^2}
Energy spectrum :: r_{xx}[k]\ \leftrightarrow\ \lvert X(e^{j\Omega})\rvert^2
Delay from the peak :: \tau_d=\frac{k_{peak}}{f_s},\qquad d=v\,\tau_d
Direction of arrival, two sensors :: \sin\theta=\frac{v\,\tau_d}{d_s}
""", r"""
Convolution tells you what a system does to a signal. **Correlation** tells you how much two signals look alike, and at what shift they match best. It is how radar measures distance, how GPS locks on to a satellite, and how a microphone array finds the direction of a sound.

# 6.1 Definition
Slide one signal past the other. At each shift k (the **lag**), multiply the signals and add. A large sum means they match.
@Cross-correlation
Comparing a signal with itself gives the autocorrelation.
@Autocorrelation
@Continuous-time correlation
where: k,\ \tau = lag; how far y is moved relative to x
With this definition, if y is a copy of x that arrives D samples **late**, the peak is at k = +D. Some books use x[n+k]y[n] or x[n]y[n−k]; their lag axis is reversed, so check the definition before you read a sign.
!corr | Correlating a pulse with a delayed, noisy copy. The peak shows the delay. | 560

# 6.2 Correlation and convolution
| | Convolution | Correlation
| Flip? | yes, one signal is flipped | no flip
| Order | x*h = h*x | order matters: it reverses the lag axis
| Purpose | output of a system | likeness and delay
Correlation is convolution with one signal flipped beforehand, so the same table method works.
@Correlation as a convolution
ex: autocorrelation by the table method
x = {1, 2, 3}. Find its autocorrelation.
$ r[0]&=1^2+2^2+3^2=14
$ r[1]&=1(2)+2(3)=8
$ r[2]&=1(3)=3
ans: r = {3, 8, **14**, 8, 3} for lags −2 to 2
ex: cross-correlation
x = {1, 2, 1} and y = {0, 1, 2}, both from n = 0. Find r_xy at lags −1, 0, 1.
$ r_{xy}[0]&=1(0)+2(1)+1(2)=4
$ r_{xy}[1]&=x[0]y[1]+x[1]y[2]=1(1)+2(2)=5
$ r_{xy}[-1]&=x[1]y[0]+x[2]y[1]=2(0)+1(1)=1
ans: 1, 4, 5. The best match is at lag +1, so y looks like x delayed by one sample.

# 6.3 Properties
An autocorrelation is always even, and its largest value is at lag zero, where it equals the energy.
@Symmetry
@Peak of the autocorrelation
@Bound on the cross-correlation
Divide by the energies to remove the effect of size. A value of 1 means the same shape, −1 means the same shape upside down, and 0 means no likeness at that lag.
@Normalized correlation coefficient
These properties are a fast test. A function that is not even, or that is larger somewhere than at zero, cannot be an autocorrelation.

# 6.4 Signals that go on forever
Power signals have infinite energy, so average instead of just adding.
@Power signals
@Autocorrelation of a sinusoid
The phase φ disappears. A periodic signal has a periodic autocorrelation, which makes it possible to find a weak periodic signal buried in noise: noise matches itself only at zero lag, but the periodic part keeps coming back.
@Autocorrelation of a decaying exponential
The autocorrelation and the energy spectrum are a transform pair. This is the bridge to the power spectral density in module 11.
@Energy spectrum
ex: autocorrelation of a sinusoid
x(t) = 6 cos(100t + 30°). Find R(0) and R(τ).
$ R_{xx}(\tau)&=\frac{6^2}{2}\cos100\tau=18\cos100\tau
$ R_{xx}(0)&=18
ans: R(0) = 18 is the average power

# 6.5 Finding delay, distance and direction
Send a known signal, record the echo, and correlate. The lag of the peak is the travel time.
@Delay from the peak
For an echo (radar, sonar) the signal travels there **and back**, so divide the distance by 2.
Two microphones a distance \(d_s\) apart hear the same sound at slightly different times. The delay gives the angle from the broadside direction.
@Direction of arrival, two sensors
!doa | A sound from the side reaches one microphone later than the other. | 420
ex: two microphones
Two microphones 20 cm apart record at 48 kHz. The peak is at lag 14. The speed of sound is 343 m/s. Find the direction.
$ \tau_d&=\frac{14}{48\,000}=‹14/48000*1e6›\ \mathrm{\mu s}
$ \sin\theta&=\frac{343(‹14/48000›)}{0.20}=‹343*14/48000/.2›
ans: θ = ‹sci(degrees(asin(343*14/48000/.2)))›° from broadside

tip: Key ideas
- Correlation measures likeness as a function of shift. There is no flip.
- r(0) of an autocorrelation is the energy, or the power for a power signal.
- Autocorrelation is even with its peak at zero.
- The lag of the cross-correlation peak is the delay.

trap:
- Flipping a signal as in convolution.
- Ignoring the order in a cross-correlation: \(r_{xy}[k]=r_{yx}[-k]\).
- Forgetting to halve the distance for an echo.
- Reading a big cross-correlation as a good match without normalizing.
""", r"""
The main difference between correlation and convolution is that correlation :: does not flip either signal :: flips both signals :: works only for periodic signals :: divides by the length :: Convolution flips one signal before sliding.
The autocorrelation of an energy signal at zero lag equals :: its energy :: zero :: its mean :: its length :: \(\sum x[n]x[n]=\sum\lvert x[n]\rvert^2\).
Every autocorrelation function of a real signal is :: even :: odd :: causal :: periodic :: \(r_{xx}[-k]=r_{xx}[k]\).
Where is the largest value of an autocorrelation? :: At zero lag :: At the largest lag :: At the lag equal to the length :: It can be anywhere :: A signal matches itself best when it is not shifted.
Which function cannot be an autocorrelation? :: \(e^{-\tau}u(\tau)\) :: \(e^{-\lvert\tau\rvert}\) :: \(5\cos3\tau\) :: \(e^{-\tau^2}\) :: It is not even.
A radar correlates the echo with the sent pulse. The lag of the peak gives :: the round-trip travel time :: the one-way travel time :: the speed of the target :: the pulse width :: The pulse goes to the target and back.
The normalized correlation coefficient of two signals is −1. They have :: the same shape, one inverted :: no likeness :: the same shape and sign :: equal energy only :: The signals match exactly after one is multiplied by a negative constant.
The autocorrelation of a periodic signal is :: periodic with the same period :: a single impulse :: always zero :: periodic with twice the period :: Shifting by a full period brings the signal back onto itself.
The autocorrelation of ideal white noise is :: an impulse at zero lag :: a constant :: a cosine :: a triangle :: Its samples at different times are unrelated.
How is \(r_{xy}[k]\) related to \(r_{yx}[k]\)? :: \(r_{xy}[k]=r_{yx}[-k]\) :: They are equal :: \(r_{xy}[k]=-r_{yx}[k]\) :: Their sum is zero :: Exchanging the signals reverses the lag axis.
The autocorrelation of \(A\cos(\omega_0t+\phi)\) does not contain :: the phase \(\phi\) :: the amplitude \(A\) :: the frequency \(\omega_0\) :: the average power :: Autocorrelation removes phase information.
The autocorrelation sequence and which spectrum form a transform pair? :: The energy spectrum \(\lvert X\rvert^2\) :: The phase spectrum :: The magnitude spectrum \(\lvert X\rvert\) :: The impulse response :: This is the energy form of the Wiener-Khinchin relation.
""")

def corr(x, y, k): return sum(x[n] * y[n + k] for n in range(len(x)) if 0 <= n + k < len(y))
@c.t(6)
def ac(r):
    x = [ri(r, -4, 5) for _ in range(3)]; a = [corr(x, x, k) for k in range(-2, 3)]; cv_ = conv(x, x)
    return Mc(r"Find the autocorrelation of \(x=‹seq(x)›\) for lags −2 to 2.", [L(seq(a)), L(seq(cv_)) if cv_ != a else L(seq([-t for t in a])), L(seq([a[0], a[1], a[2] / 3, a[3], a[4]])), L(seq([a[1], a[0], a[2], a[0], a[1]])) if a[0] != a[1] else L(seq([a[0] + 1, a[1], a[2], a[3], a[4] + 1])), L(seq([a[0], -a[1], a[2], -a[3], a[4]])) if a[1] else L(seq([a[0], 1, a[2], 1, a[4]]))], r"\(r[0]=‹x[0]**2›+‹x[1]**2›+‹x[2]**2›=‹a[2]›\). \(r[1]=(‹x[0]›)(‹x[1]›)+(‹x[1]›)(‹x[2]›)=‹a[3]›\). \(r[2]=(‹x[0]›)(‹x[2]›)=‹a[4]›\). Negative lags are the same.")
@c.t(6)
def xc(r):
    x, y = [ri(r, -4, 5) for _ in range(4)], [ri(r, -4, 5) for _ in range(4)]; k = r.choice([-2, -1, 1, 2]); v = corr(x, y, k); ts = "+".join(f"({x[n]})({y[n+k]})" for n in range(4) if 0 <= n + k < 4)
    if v == 0: return xc(r)
    return N(r"\(x=‹seq(x)›\) and \(y=‹seq(y)›\) start at \(n=0\). With \(r_{xy}[k]=\sum x[n]y[n+k]\), find \(r_{xy}[‹k›]\).", v, [corr(y, x, k), corr(x, y, 0), conv(x, y)[abs(k)], -v, corr(x, y, k + 1)], "", r"Pair each \(x[n]\) with \(y[n‹'+' if k>0 else '-'›‹abs(k)›]\). \(r_{xy}[‹k›]=‹ts›=\)‹ANS›.")
@c.t(6)
def rho(r):
    x, y = [ri(r, -4, 5) for _ in range(3)], [ri(r, -4, 5) for _ in range(3)]; s = corr(x, y, 0); a, b = corr(x, x, 0), corr(y, y, 0); v = s / math.sqrt(a * b)
    if abs(v) < .1 or abs(v) > .99: return rho(r)
    return N(r"Find the normalized correlation coefficient at zero lag of \(x=‹seq(x)›\) and \(y=‹seq(y)›\).", v, [s / (a * b), -v, s / (a + b), v * v, s / max(a, b) if a != b else v / 2], "", r"\(r_{xy}[0]=‹s›\), \(E_x=‹a›\), \(E_y=‹b›\). \(\rho=\frac{‹s›}{\sqrt{(‹a›)(‹b›)}}=\)‹ANS›.")
@c.t(6)
def sinR(r):
    A, w = r.randint(2, 12), r.choice([10, 50, 100, 200, 400]); t = r.choice([0, 1, 2, 5]); v = A * A / 2 * math.cos(w * t / 1000)
    if abs(v) < .5: t = 0; v = A * A / 2
    return N(r"\(x(t)=‹A›\cos(‹w›t+‹r.choice([20,30,45,60])›^\circ)\). Find its autocorrelation at \(\tau=‹t›\) ms.", v, [A * A * math.cos(w * t / 1000), A * math.cos(w * t / 1000), A / 2, -v, A * A / 4], "", r"The phase drops out. \(R(\tau)=\frac{‹A›^2}{2}\cos‹w›\tau\). \(R=\)‹ANS›.")
@c.t(6)
def rexp(r):
    a, k, A = r.choice([.3, .4, .5, .6, .7, .8, .9]), r.randint(0, 4), r.randint(1, 4); v = A * A * a ** k / (1 - a * a)
    return N(r"\(x[n]=‹A›(‹a›)^nu[n]\). Find \(r_{xx}[‹k›]\).", v, [A * A * a ** k / (1 - a), A * A * a ** k, A * a ** k / (1 - a * a) if A > 1 else v * 2, A * A / (1 - a * a) if k else v / 2, A * A * a ** (2 * k) / (1 - a * a) if k else v * 1.5], "", r"\(r_{xx}[k]=A^2\frac{a^{\lvert k\rvert}}{1-a^2}=‹A*A›\frac{(‹a›)^{‹k›}}{1-(‹a›)^2}=\)‹ANS›.")
@c.t(6)
def echo(r):
    m, s, u = r.choice([("sound in air", 343, "m"), ("sound in sea water", 1500, "m")]); fs, k = r.choice([8, 16, 44.1, 48, 96]), r.randint(40, 900); t = k / (fs * 1e3); v = s * t / 2
    return N(r"An echo sounder uses ‹m› (‹s› m/s) and samples at \(‹fs›\) kHz. The correlation peak is at lag \(‹k›\). How far away is the target?", v, [2 * v, v / 2, s / (fs * 10), s * k / 1e5 if fs != 100 else 3 * v, v * math.pi], "m", r"The sound travels there and back. \(\tau_d=\frac{‹k›}{‹fs*1000›}=‹t*1000›\) ms. \(d=\frac{(‹s›)(‹t›)}{2}=\)‹ANS›.")
@c.t(6)
def tdoa(r):
    fs, d = r.choice([16, 44.1, 48, 96]), r.choice([5, 10, 15, 20, 30]); km = int(d / 100 / 343 * fs * 1e3); 
    if km < 2: return tdoa(r)
    k = r.randint(1, km - 1) if km > 2 else 1; s = 343 * k / (fs * 1e3) / (d / 100); v = math.degrees(math.asin(s))
    return N(r"Two microphones \(‹d›\) cm apart record at \(‹fs›\) kHz. The cross-correlation peaks at lag \(‹k›\). Take 343 m/s. Find the direction of the sound from broadside.", v, [90 - v, math.degrees(math.atan(s)) if s > .3 else v / 2, math.degrees(s) if s > .6 else v * 2, v / 2, 180 - v], r"^\circ", r"\(\tau_d=\frac{‹k›}{‹fs*1000›}=‹k/fs*1000›\ \mathrm{\mu s}\). \(\sin\theta=\frac{343\,\tau_d}{‹d/100›}=‹s›\). \(\theta=\)‹ANS›.")
@c.t(6)
def pathd(r):
    fs, k = r.choice([8, 16, 44.1, 48]), r.randint(5, 120); v = 343 * k / fs / 10
    return N(r"The same sound reaches a second microphone \(‹k›\) samples later at \(f_s=‹fs›\) kHz. Find the extra path length (343 m/s).", v, [v / 2, 2 * v, v / 10, 343 * fs / k / 10 if abs(fs - k) > 1 else 3 * v, v * 1.5], "cm", r"\(\tau_d=\frac{‹k›}{‹fs*1000›}=‹k/fs›\) ms. \(\Delta d=343\,\tau_d=\)‹ANS›.")
@c.t(6)
def lagp(r):
    p = [r.randint(2, 6), r.randint(1, 5), -r.randint(1, 4)]; D = r.randint(1, 3); y = [0] * D + p; 
    return N(r"\(x=‹seq(p)›\) and \(y=‹seq(y)›\), both from \(n=0\). At what lag is \(r_{xy}[k]=\sum x[n]y[n+k]\) largest, and so what is the delay of y?", D, [-D, 0, D + 1, D + 3, 2 * D + 2], "", r"y is x moved right by ‹D›, so the best match is at \(k=‹D›\), where \(r_{xy}=‹corr(p,y,D)›\). The delay is ‹ANS› samples.")
@c.t(6)
def rpow(r):
    d, A, B = r.randint(1, 5), r.randint(2, 8), r.randint(1, 6); v = d * d + A * A / 2 + B * B / 2
    return N(r"\(R(\tau)=‹d*d›+‹A*A/2›\cos50\tau+‹B*B/2›\cos200\tau\) is the autocorrelation of a signal. Find its total average power.", v, [A * A / 2 + B * B / 2, d + A + B, d * d, v / 2, 2 * v], "W", r"The power is the value at zero lag. \(R(0)=‹d*d›+‹A*A/2›+‹B*B/2›=\)‹ANS›.")

# ---------------------------------------------------------------- M7
c.module(7, "Z-transform and pole-zero-gain", "Z-transform", "Lecture notes Ch. 5; Oppenheim Ch. 10", r"""
Find the z-transform and region of convergence of a sequence
Invert a z-transform with partial fractions or long division
Turn a difference equation into a system function, and find its poles, zeros and gain
Decide causality and stability, and sketch the frequency response from the pole-zero plot
""", r"""
Z-transform :: X(z)=\sum_{n=-\infty}^{\infty}x[n]\,z^{-n}
Right-sided exponential :: a^nu[n]\ \leftrightarrow\ \frac{1}{1-az^{-1}}=\frac{z}{z-a},\qquad\lvert z\rvert\gt\lvert a\rvert
Left-sided exponential :: -a^nu[-n-1]\ \leftrightarrow\ \frac{1}{1-az^{-1}},\qquad\lvert z\rvert\lt\lvert a\rvert
Impulse and step :: \delta[n-k]\leftrightarrow z^{-k},\qquad u[n]\leftrightarrow\frac{1}{1-z^{-1}}
Ramp exponential :: n\,a^nu[n]\ \leftrightarrow\ \frac{az^{-1}}{(1-az^{-1})^2}
Damped cosine :: r^n\cos(\Omega_0n)u[n]\ \leftrightarrow\ \frac{1-r\cos\Omega_0\,z^{-1}}{1-2r\cos\Omega_0\,z^{-1}+r^2z^{-2}}
Damped sine :: r^n\sin(\Omega_0n)u[n]\ \leftrightarrow\ \frac{r\sin\Omega_0\,z^{-1}}{1-2r\cos\Omega_0\,z^{-1}+r^2z^{-2}}
Time shift :: x[n-k]\ \leftrightarrow\ z^{-k}X(z)
Scaling and reversal in z :: a^nx[n]\leftrightarrow X(z/a),\qquad x[-n]\leftrightarrow X(1/z)
Differentiation in z :: n\,x[n]\ \leftrightarrow\ -z\frac{dX}{dz}
Convolution property :: x*h\ \leftrightarrow\ X(z)H(z)
Initial and final value :: x[0]=\lim_{z\to\infty}X(z),\qquad x[\infty]=\lim_{z\to1}(1-z^{-1})X(z)
Partial fractions :: X(z)=\sum_k\frac{A_k}{1-p_kz^{-1}},\qquad A_k=(1-p_kz^{-1})X(z)\Big|_{z=p_k}
System function :: H(z)=\frac{Y(z)}{X(z)}=\frac{b_0+b_1z^{-1}+\dots+b_Mz^{-M}}{1+a_1z^{-1}+\dots+a_Nz^{-N}}
Zero-pole-gain form :: H(z)=G\,\frac{\prod_k(1-z_kz^{-1})}{\prod_k(1-p_kz^{-1})}
Stability of a causal system :: \lvert p_k\rvert\lt1\ \text{for every pole}
Magnitude from the pole-zero plot :: \lvert H(e^{j\Omega})\rvert=\lvert G\rvert\,\frac{\prod(\text{distances to the zeros})}{\prod(\text{distances to the poles})}
Notch filter :: H(z)=G\,\frac{1-2\cos\Omega_0\,z^{-1}+z^{-2}}{1-2r\cos\Omega_0\,z^{-1}+r^2z^{-2}}
""", r"""
The z-transform does for sequences what the Laplace transform does for continuous signals. It turns a difference equation into algebra, and it shows stability and filtering in one picture, the pole-zero plot.

# 7.1 Definition and region of convergence
@Z-transform
where: z = a complex number, \(z=re^{j\Omega}\)
The sum does not converge for every z. The set of values where it does is the **region of convergence** (ROC). For the exponential, the sum is a geometric series.
@Right-sided exponential
@Left-sided exponential
These two signals have the **same** formula. Only the ROC tells them apart, so an answer without its ROC is incomplete.
!roc | The ROC of right-sided, left-sided and two-sided signals. | 600
| Signal | ROC
| Right-sided (causal) | outside the outermost pole
| Left-sided | inside the innermost pole
| Two-sided | a ring between two poles
| Finite length | everywhere, except perhaps z = 0 or ∞
The ROC never contains a pole. If it contains the unit circle, the DTFT exists: put \(z=e^{j\Omega}\).

# 7.2 Common pairs and properties
@Impulse and step
@Ramp exponential
@Damped cosine
@Damped sine
A finite sequence can be read off directly: {3, −2, 5} from n = 0 is \(3-2z^{-1}+5z^{-2}\).
@Time shift
@Scaling and reversal in z
@Differentiation in z
@Convolution property
@Initial and final value
The final value theorem works only if the signal really settles, that is, if the poles of \((1-z^{-1})X(z)\) lie inside the unit circle.
ex: transform of a sum
Find X(z) for x[n] = 2(0.5)ⁿu[n] + (0.25)ⁿu[n].
$ X(z)&=\frac{2}{1-0.5z^{-1}}+\frac{1}{1-0.25z^{-1}}
$ &=\frac{2(1-0.25z^{-1})+(1-0.5z^{-1})}{(1-0.5z^{-1})(1-0.25z^{-1})}=\frac{3-z^{-1}}{1-0.75z^{-1}+0.125z^{-2}}
ans: ROC |z| > 0.5, outside both poles. Check: x[0] = 3 = X(∞).

# 7.3 The inverse z-transform
Follow these steps.
1. Write X(z) in powers of \(z^{-1}\) and factor the denominator.
2. If the power of the numerator is not smaller than that of the denominator, divide first.
3. Expand in partial fractions.
4. Invert each term using the ROC.
@Partial fractions
ex: partial fractions
X(z) = (3 − z⁻¹)/[(1 − 0.5z⁻¹)(1 − 0.25z⁻¹)], |z| > 0.5. Find x[n].
$ A_1&=\frac{3-z^{-1}}{1-0.25z^{-1}}\bigg|_{z=0.5}=\frac{3-2}{1-0.5}=2
$ A_2&=\frac{3-z^{-1}}{1-0.5z^{-1}}\bigg|_{z=0.25}=\frac{3-4}{1-2}=1
ans: x[n] = [2(0.5)ⁿ + (0.25)ⁿ] u[n], as we started with
**Long division** gives the first few samples without factoring: divide the numerator by the denominator in rising powers of \(z^{-1}\).

# 7.4 The system function
Take the z-transform of a difference equation. Each delay becomes \(z^{-1}\).
$ y[n]+a_1y[n-1]+a_2y[n-2]=b_0x[n]+b_1x[n-1]
@System function
Factor it to see the zeros (where H = 0), the poles (where H is infinite) and the gain.
@Zero-pole-gain form
ex: zeros, poles and gain
y[n] = 0.9y[n−1] − 0.2y[n−2] + 2x[n] − 2x[n−1]. Find H(z), its zeros, poles and gain.
$ H(z)&=\frac{2-2z^{-1}}{1-0.9z^{-1}+0.2z^{-2}}
$ z^2-0.9z+0.2&=0\ \Rightarrow\ z=0.5,\ 0.4
ans: G = 2; zeros at 1 and 0; poles at 0.5 and 0.4. It blocks dc because of the zero at z = 1.

# 7.5 Stability and causality
- **Causal**: the ROC is outside the outermost pole.
- **Stable**: the ROC contains the unit circle.
- **Both**: every pole is inside the unit circle.
@Stability of a causal system
FIR filters have all their poles at z = 0, so they are always stable.
!polepos | How the position of a pole shapes the impulse response. | 620
| Pole position | Response
| real, 0 to 1 | smooth decay
| real, −1 to 0 | decay with alternating sign
| complex pair inside | ringing that dies out
| on the unit circle | constant or steady oscillation
| outside | grows without limit

# 7.6 Frequency response from the pole-zero plot
Move a point around the unit circle from Ω = 0 to π. Its distances to the zeros and the poles give the gain.
@Magnitude from the pole-zero plot
- Close to a **pole**: the gain rises to a peak.
- Close to a **zero**: the gain falls. A zero **on** the circle removes that frequency completely.
Put zeros on the circle at \(\pm\Omega_0\) to remove one frequency, and poles just inside them to keep the notch narrow.
@Notch filter
where: \Omega_0 = the frequency to remove, \(2\pi f_0/f_s\) ; r = pole radius, just below 1
ex: notch for mains hum
Remove 60 Hz at f_s = 480 Hz with r = 0.95. Find the coefficients.
$ \Omega_0&=2\pi\frac{60}{480}=\frac\pi4,\qquad2\cos\Omega_0=1.414
$ H(z)&=G\,\frac{1-1.414z^{-1}+z^{-2}}{1-‹2*.95*cos(pi/4)›z^{-1}+0.9025z^{-2}}
ans: choose G so that the gain at dc is 1

tip: Key ideas
- A z-transform needs its ROC.
- A delay of k samples is \(z^{-k}\).
- Causal and stable: all poles inside the unit circle.
- Poles make peaks; zeros make dips.

trap:
- Giving the same inverse for every ROC.
- Sign errors in H(z): bring all y terms to the left first.
- Using the final value theorem on an unstable signal.
- Reading the poles in \(z^{-1}\) and forgetting that \(1-0.5z^{-1}\) has its pole at z = 0.5, not 2.
""", r"""
A causal system is stable when all its poles are :: inside the unit circle :: outside the unit circle :: on the unit circle :: in the left half plane :: The ROC, which lies outside the outermost pole, then includes the unit circle.
Multiplying \(X(z)\) by \(z^{-1}\) :: delays the sequence by one sample :: advances it by one sample :: flips it :: differentiates it :: \(x[n-1]\leftrightarrow z^{-1}X(z)\).
Two different sequences have the same \(X(z)\) formula. What tells them apart? :: The region of convergence :: The gain :: The zeros :: The sampling rate :: Example: \(a^nu[n]\) and \(-a^nu[-n-1]\).
The ROC of a right-sided sequence is :: outside the outermost pole :: inside the innermost pole :: a ring between poles :: the unit circle only :: The sum converges when \(\lvert z\rvert\) is large enough.
A zero on the unit circle at \(\Omega_0\) :: removes the frequency \(\Omega_0\) :: makes a peak at \(\Omega_0\) :: makes the system unstable :: has no effect on the gain :: The distance from the point to the zero becomes zero.
A pole close to the unit circle at angle \(\Omega_0\) gives :: a peak in the gain near \(\Omega_0\) :: a notch at \(\Omega_0\) :: a gain of zero at dc :: linear phase :: The small distance to the pole is in the denominator.
The DTFT is found from the z-transform by setting :: \(z=e^{j\Omega}\) :: \(z=j\Omega\) :: \(z=0\) :: \(z=\Omega\) :: This is allowed when the ROC contains the unit circle.
A causal system has a pole at \(z=1.2\). It is :: unstable :: stable :: stable only for small inputs :: an FIR system :: Its response contains \((1.2)^n\), which grows.
A real pole between −1 and 0 gives an impulse response that :: decays with alternating signs :: decays smoothly :: grows :: stays constant :: \((-0.5)^n\) changes sign each sample.
FIR filters are always stable because their poles are all at :: \(z=0\) :: \(z=1\) :: \(z=\infty\) :: \(z=-1\) :: Only powers of \(z^{-1}\) appear, with no feedback.
Convolution of two sequences corresponds to which operation in the z domain? :: Multiplication :: Addition :: Convolution :: Division :: \(x*h\leftrightarrow X(z)H(z)\).
The z-transform of \(\delta[n-3]\) is :: \(z^{-3}\) :: \(z^{3}\) :: \(3z^{-1}\) :: \(1\) :: Only the term with \(n=3\) is left in the sum.
The unit circle in the z-plane corresponds to what in the s-plane? :: The imaginary axis :: The real axis :: The left half plane :: The origin :: \(z=e^{sT}\) with \(s=j\omega\) has magnitude 1.
A system function has a pole at 0.5 and another at 2. It can be stable only if it is :: two-sided (not causal) :: causal :: FIR :: memoryless :: The ROC must be the ring \(0.5\lt\lvert z\rvert\lt2\).
""")

@c.t(7)
def zseq(r):
    x = [ri(r, -5, 6) for _ in range(4)]; z = r.choice([1, -1, 2, .5]); v = sum(a * z ** -i for i, a in enumerate(x))
    if abs(v) < 1e-9: return zseq(r)
    return N(r"\(x[n]=‹seq(x)›\) starts at \(n=0\). Evaluate \(X(z)\) at \(z=‹z›\).", v, [sum(a * z ** i for i, a in enumerate(x)) if abs(z) != 1 else sum(a * (-z) ** -i for i, a in enumerate(x)), x[0], -v, sum(x), sum(map(abs, x))], "", r"\(X(z)=‹zp(x)›\). Put in \(z=‹z›\). \(X=\)‹ANS›.")
@c.t(7)
def zsum(r):
    A, B, a, b = r.randint(1, 5), ri(r, -4, 5), *r.sample([-.5, -.25, .2, .25, .4, .5, .6, .8], 2); n, d = [A + B, -(A * b + B * a)], [1, -(a + b), a * b]; f = lambda p, q: L(r"\frac{" + zp(p) + "}{" + zp(q) + "}")
    if A + B == 0: return zsum(r)
    return Mc(r"Find \(X(z)\) for \(x[n]=\left[‹A›(‹a›)^n‹'+' if B>0 else '-'›‹abs(B)›(‹b›)^n\right]u[n]\).", [f(n, d), f([n[0], -n[1]], d), f(n, [1, a + b, a * b]), f([A + B], d), f([n[0], -(A * a + B * b)], d) if abs(A * a + B * b + n[1]) > 1e-9 else f([n[0], 1], d)], r"\(X(z)=\frac{‹A›}{1-(‹a›)z^{-1}}+\frac{‹B›}{1-(‹b›)z^{-1}}\). Put them over a common denominator. The numerator is \(‹A›(1-(‹b›)z^{-1})+(‹B›)(1-(‹a›)z^{-1})=‹zp(n)›\).")
@c.t(7)
def ipf(r):
    A, B, a, b = r.randint(1, 5), ri(r, -4, 5), *r.sample([.2, .25, .4, .5, .8], 2); n, d = [A + B, -(A * b + B * a)], [1, -(a + b), a * b]
    if A + B == 0 or A == B: return ipf(r)
    f = lambda P, Q, p=a, q=b: L(rf"\left[{sci(P) if abs(P)!=1 else ('-' if P<0 else '')}({sci(p)})^n{'+' if Q>0 else '-'}{sci(abs(Q)) if abs(Q)!=1 else ''}({sci(q)})^n\right]u[n]")
    return Mc(r"Find the causal inverse of \(X(z)=\frac{‹zp(n)›}{(1-‹a›z^{-1})(1-‹b›z^{-1})}\).", [f(A, B), f(B, A), f(A, -B), f(A + B, B) if A + B != B else f(A + 1, B), f(-A, B)], r"At the pole \(z=‹a›\): \(A_1=\frac{‹zp(n)›}{1-‹b›z^{-1}}=‹A›\). At the pole \(z=‹b›\): \(A_2=\frac{‹zp(n)›}{1-‹a›z^{-1}}=‹B›\). Causal, so both terms are right-sided.")
@c.t(7)
def poles(r):
    p, q = r.sample([-.8, -.5, -.4, .2, .3, .4, .5, .6, .8, .9, 1.1, 1.25], 2); s, m = p + q, p * q; f = lambda x, y, w: f"{L('z=' + sci(x) + r',\ ' + sci(y))}, {w}"
    st = "stable" if max(abs(p), abs(q)) < 1 else "unstable"; ot = "unstable" if st == "stable" else "stable"
    return Mc(r"A causal system is \(y[n]=‹s›y[n-1]‹'+' if -m>0 else '-'›‹abs(m)›y[n-2]+x[n]\). Find its poles and stability.", [f(max(p, q), min(p, q), st), f(max(p, q), min(p, q), ot), f(-min(p, q), -max(p, q), st), f(1 / max(p, q, key=abs), 1 / min(p, q, key=abs), ot), f(s, m, st)], r"Move the y terms to the left. \(z^2-(‹s›)z+(‹m›)=0\). The roots are \(‹max(p,q)›\) and \(‹min(p,q)›\). The largest magnitude is ‹max(abs(p),abs(q))›, so the causal system is ‹st›.")
@c.t(7)
def hz(r):
    b0, b1, a1, a2 = r.randint(1, 4), ri(r, -3, 4), r.choice([-.9, -.5, .3, .6, .7, .8]), r.choice([-.4, -.3, -.2, .1, .2, .25]); f = lambda n, d: L(r"\frac{" + zp(n) + "}{" + zp(d) + "}"); sg = lambda v: ("+" if v >= 0 else "-") + sci(abs(v))
    return Mc(r"Find \(H(z)\) for \(y[n]=‹a1›y[n-1]‹sg(a2)›y[n-2]+‹b0›x[n]‹sg(b1)›x[n-1]\).", [f([b0, b1], [1, -a1, -a2]), f([b0, b1], [1, a1, a2]), f([1, -a1, -a2], [b0, b1]), f([b0, -b1], [1, -a1, -a2]), f([b0, b1], [1, -a1, a2])], r"Move the y terms to the left: their signs change. Then replace each delay by \(z^{-1}\). \(Y(z)(‹zp([1,-a1,-a2])›)=X(z)(‹zp([b0,b1])›)\).")
@c.t(7)
def ivfv(r):
    p, K = r.choice([.2, .4, .5, .6, .75, .8, .9]), r.randint(1, 9); w = r.random() < .6; v = K / (1 - p)
    if w: return N(r"\(X(z)=\frac{‹K›}{(1-z^{-1})(1-‹p›z^{-1})}\). Find the final value \(x[\infty]\).", v, [K, 0, K / (1 + p), K * p / (1 - p), v / 2], "", r"Multiply by \((1-z^{-1})\) and let \(z\to1\). \(x[\infty]=\frac{‹K›}{1-‹p›}=\)‹ANS›.")
    G = r.randint(2, 9); v = G / (1 - p); return N(r"A system has \(H(z)=\frac{‹G›}{1-‹p›z^{-1}}\). Find its gain at dc.", v, [G / (1 + p), G, G * p, v / 2, G / p], "", r"dc means \(z=1\). \(H(1)=\frac{‹G›}{1-‹p›}=\)‹ANS›.")
@c.t(7)
def hmag(r):
    z0, p, t = r.choice([-1, 1, 0, -.5]), r.choice([.5, .6, .8, .9, -.5, -.8]), r.choice([("0", 1), (r"\pi/2", 1j), (r"\pi", -1)]); z = t[1]; v = abs((z - z0) / (z - p)); s = f"z{'-' if z0>0 else '+'}{sci(abs(z0))}" if z0 else "z"
    if v < 1e-9: return hmag(r)
    q = f"z{'-' if p>0 else '+'}{sci(abs(p))}"
    return N(r"\(H(z)=\frac{‹s›}{‹q›}\). Find its gain at \(\Omega=‹t[0]›\).", v, [abs((-z - z0) / (-z - p)), 1 / v, v * v, abs(z - p), abs(z - z0) + .01], "", r"Put \(z=e^{j‹t[0]›}=‹cs(z)›\). The distance to the zero is \(‹abs(z-z0)›\) and to the pole \(‹abs(z-p)›\). \(\lvert H\rvert=\frac{‹abs(z-z0)›}{‹abs(z-p)›}=\)‹ANS›.")
@c.t(7)
def notch(r):
    f0, fs, R = *r.choice([(60, 240), (60, 480), (60, 360), (50, 400), (60, 600), (50, 500), (60, 1000)]), r.choice([.9, .95, .98]); W = 2 * math.pi * f0 / fs; w = r.random() < .5; v = 2 * math.cos(W) * (R if w else 1)
    if abs(v) < .05: f0, fs = 60, 480; W = math.pi / 4; v = 2 * math.cos(W) * (R if w else 1)
    return N(r"A notch filter removes \(‹f0›\) Hz at \(f_s=‹fs›\) Hz with pole radius \(‹R›\). In \(H=\frac{1-b_1z^{-1}+z^{-2}}{1-a_1z^{-1}+a_2z^{-2}}\), find \(‹'a_1' if w else 'b_1'›\).", v, [v / 2, 2 * math.sin(W), 2 * math.cos(W / 2), 2 * math.cos(W) * R * R * .9, v * 1.3], "", r"\(\Omega_0=\frac{2\pi(‹f0›)}{‹fs›}=‹W›\) rad. " + (r"\(a_1=2r\cos\Omega_0=2(‹R›)(‹math.cos(W)›)=\)‹ANS›." if w else r"\(b_1=2\cos\Omega_0=2(‹math.cos(W)›)=\)‹ANS›."))
@c.t(7)
def cpole(r):
    R, d = r.choice([.5, .7, .8, .9, .95]), r.choice([30, 45, 60, 120]); a1, a2 = 2 * R * math.cos(math.radians(d)), R * R; w = r.random() < .5; v = R if w else d; sg = "-" if a1 > 0 else "+"
    return N(r"The denominator of \(H(z)\) is \(1‹sg›‹abs(a1)›z^{-1}+‹a2›z^{-2}\). Find the ‹'magnitude' if w else 'angle'› of its complex poles.", v, [a2, abs(a1) / 2, abs(a1), math.sqrt(R), 1 - R if R != .5 else .9] if w else [180 - d if d != 90 else 45, d / 2, 2 * d if d != 120 else 40, 90 - d if d < 90 else 100], "" if w else r"^\circ", (r"The product of the pair is \(r^2=‹a2›\). \(r=\)‹ANS›." if w else r"\(r=\sqrt{‹a2›}=‹R›\) and \(2r\cos\Omega_0=‹a1›\). \(\Omega_0=\cos^{-1}\frac{‹a1›}{2(‹R›)}=\)‹ANS›."))
@c.t(7)
def roc(r):
    a, b = r.choice([.2, .25, .5, .8]), r.choice([1.5, 2, 3, 4]); A, B = r.randint(1, 4), r.randint(1, 4)
    return Mc(r"Find the ROC of \(x[n]=‹A›(‹a›)^nu[n]+‹B›(‹b›)^nu[-n-1]\).", [L(rf"{a}\lt\lvert z\rvert\lt{b}"), L(rf"\lvert z\rvert\gt{b}"), L(rf"\lvert z\rvert\lt{a}"), L(rf"\lvert z\rvert\gt{a}")], r"The right-sided part needs \(\lvert z\rvert\gt‹a›\). The left-sided part needs \(\lvert z\rvert\lt‹b›\). Both hold in the ring between them.")

# ---------------------------------------------------------------- M8
c.module(8, "DFT and FFT", "DFT & FFT", "Lecture notes Ch. 6; Oppenheim Ch. 5 problems", r"""
Compute a small DFT and its inverse by hand
Turn a bin number into a frequency and find the resolution of a spectrum
Use the properties of the DFT, and tell circular from linear convolution
Explain how the FFT saves work, and how leakage and windows affect a spectrum
""", r"""
DFT :: X[k]=\sum_{n=0}^{N-1}x[n]\,W_N^{kn},\qquad W_N=e^{-j2\pi/N}
Inverse DFT :: x[n]=\frac1N\sum_{k=0}^{N-1}X[k]\,W_N^{-kn}
Matrix form, N = 4 :: \mathbf W_4=\begin{bmatrix}1&1&1&1\\1&-j&-1&j\\1&-1&1&-1\\1&j&-1&-j\end{bmatrix}
Bin frequency :: f_k=\frac{k\,f_s}{N},\qquad k\gt\frac N2:\ f=\frac{(k-N)f_s}{N}
Resolution :: \Delta f=\frac{f_s}{N}=\frac{1}{NT_s}
Sum checks :: X[0]=\sum_nx[n],\qquad X[N/2]=\sum_n(-1)^nx[n]
Symmetry for a real signal :: X[N-k]=X^*[k]
Circular shift :: x[(n-m)_N]\ \leftrightarrow\ W_N^{km}X[k]
Circular convolution :: x_1\circledast x_2=\sum_{m=0}^{N-1}x_1[m]\,x_2[(n-m)_N]\ \leftrightarrow\ X_1[k]X_2[k]
Parseval for the DFT :: \sum_{n}\lvert x[n]\rvert^2=\frac1N\sum_k\lvert X[k]\rvert^2
Linear convolution with the DFT :: N\ge L+M-1
Radix-2 butterfly :: X[k]=G[k]+W_N^kH[k],\qquad X\!\left[k+\tfrac N2\right]=G[k]-W_N^kH[k]
Cost :: \text{DFT: }N^2,\qquad\text{FFT: }\frac N2\log_2N\quad\text{complex multiplications}
Peak of a sinusoid in the DFT :: \lvert X[k_0]\rvert=\frac{AN}{2}\quad\text{(tone exactly on a bin)}
""", r"""
The DTFT gives a continuous curve, which a computer cannot store. The **discrete Fourier transform** (DFT) samples that curve at N equally spaced points. The **fast Fourier transform** (FFT) is a quick way to compute the same numbers.

# 8.1 The DFT and its inverse
N samples in, N spectral values out.
@DFT
@Inverse DFT
where: k = bin number, 0 to N − 1 ; W_N = twiddle factor, a step of \(2\pi/N\) around the unit circle
For N = 4 the twiddle factors are only 1, −j, −1 and j, so a hand calculation is easy.
@Matrix form, N = 4
ex: a 4-point DFT
Find the DFT of x = {2, 1, 0, 3}.
$ X[0]&=2+1+0+3=6
$ X[1]&=2+1(-j)+0(-1)+3(j)=2+j2
$ X[2]&=2-1+0-3=-2
$ X[3]&=2+1(j)+0(-1)+3(-j)=2-j2
ans: {6, 2 + j2, −2, 2 − j2}. X[3] is the conjugate of X[1], as it must be for a real signal.
@Sum checks

# 8.2 What frequency is each bin?
Bin k sits at a fraction k/N of the sampling rate. Bins above N/2 are negative frequencies.
@Bin frequency
@Resolution
To separate two tones that are close together, the **observation time** \(NT_s\) must be longer. Adding zeros to the end (**zero padding**) draws the same curve with more points; it does not add resolution.
A sinusoid of amplitude A that falls exactly on a bin shows as a single pair of peaks.
@Peak of a sinusoid in the DFT
ex: bins and frequencies
A 512-point FFT runs at f_s = 16 kHz. Find the spacing, the bin of a 2 kHz tone, and the frequency of bin 400.
$ \Delta f&=\frac{16000}{512}=31.25\ \mathrm{Hz}
$ k&=\frac{2000}{31.25}=64
$ f_{400}&=(400-512)(31.25)=-3500\ \mathrm{Hz}
ans: 31.25 Hz; bin 64; −3.5 kHz

# 8.3 Properties
The DFT treats the N samples as one turn of a circle. Every index is taken modulo N, so a shift pushes samples off one end and back in at the other.
@Symmetry for a real signal
@Circular shift
@Circular convolution
@Parseval for the DFT
!circ | A circular shift. The last sample wraps around to the front. | 440

# 8.4 Circular and linear convolution
Filtering needs **linear** convolution. Multiplying two DFTs gives **circular** convolution, in which the tail wraps around and adds to the beginning.
@Linear convolution with the DFT
Pad both sequences with zeros to at least this length and the two results agree. Long signals are processed in blocks with the **overlap-add** or **overlap-save** method.
ex: circular against linear
x₁ = {1, 2, 3, 4} and x₂ = {1, 0, 2, 0}. Find the 4-point circular convolution from the linear one.
$ \text{linear}&=\{1,\ 2,\ 5,\ 8,\ 6,\ 8,\ 0\}
$ \text{wrap}&:\ n=4\to0,\quad5\to1,\quad6\to2
$ \text{circular}&=\{1+6,\ 2+8,\ 5+0,\ 8\}=\{7,\ 10,\ 5,\ 8\}
ans: use N ≥ 4 + 4 − 1 = 7 to avoid the wrap

# 8.5 The fast Fourier transform
Split the samples into even-numbered and odd-numbered halves. Two half-size DFTs, joined by one set of multiplications, give the full DFT. Repeat until only 2-point DFTs are left. This is the **radix-2 decimation-in-time** FFT.
@Radix-2 butterfly
where: G = N/2-point DFT of the even samples ; H = N/2-point DFT of the odd samples
!butterfly | One butterfly, and the flow graph of a 4-point FFT. | 600
@Cost
- N must be a power of 2. There are \(\log_2N\) stages with N/2 butterflies each.
- The input goes in **bit-reversed** order. For N = 8 that is 0, 4, 2, 6, 1, 5, 3, 7.
- Decimation in **frequency** splits the outputs instead: natural order in, bit-reversed order out.
ex: how much faster?
Compare the multiplications for N = 4096.
$ N^2&=4096^2=16\,777\,216
$ \frac N2\log_2N&=2048(12)=24\,576
ans: about 683 times fewer

# 8.6 Leakage and windows
The DFT assumes that the N samples repeat forever. If a tone does not make a whole number of cycles, the ends do not meet, and its energy **leaks** into every bin. Multiplying the data by a smooth **window** brings the ends to zero. Leakage falls, but each peak becomes wider.
!leak | Left: a tone on a bin. Centre: a tone between bins leaks. Right: the same tone with a Hann window. | 640
| Window | Main lobe width (bins) | Highest side lobe
| Rectangular (none) | 2 | −13 dB
| Hann | 4 | −31 dB
| Hamming | 4 | −43 dB (approx.)
| Blackman | 6 | −58 dB

tip: Key ideas
- The DFT is N samples of the DTFT.
- Resolution is \(f_s/N\); only a longer record improves it.
- Multiplying DFTs gives circular convolution. Pad with zeros for linear.
- The FFT is not an approximation. It gives exactly the DFT.

trap:
- Forgetting 1/N in the inverse.
- Reading bins above N/2 as high positive frequencies.
- Believing that zero padding improves resolution.
- Using a DFT that is too short for a convolution.
""", r"""
Zero padding a record before an FFT :: gives more points on the same spectrum :: improves the frequency resolution :: removes leakage :: raises the sampling rate :: Resolution depends on the length of the real data.
The frequency resolution of an N-point DFT at sampling rate \(f_s\) is :: \(f_s/N\) :: \(N/f_s\) :: \(f_s/2\) :: \(Nf_s\) :: It is the spacing between bins.
Multiplying two N-point DFTs corresponds in time to :: circular convolution :: linear convolution :: multiplication :: correlation :: The DFT treats sequences as periodic with period N.
For a real signal of N samples, \(X[N-k]\) equals :: \(X^*[k]\) :: \(X[k]\) :: \(-X[k]\) :: \(0\) :: The upper half of the bins holds no new information.
The FFT compared with the DFT gives :: exactly the same values, faster :: an approximation of the DFT :: a better resolution :: only the magnitude :: It is an algorithm for computing the DFT.
Spectral leakage happens when :: a tone does not complete a whole number of cycles in the record :: the sampling rate is too high :: N is a power of 2 :: the signal is real :: The ends of the record do not join smoothly.
A Hann window compared with no window gives :: lower side lobes and a wider main lobe :: higher side lobes and a narrower main lobe :: a better resolution and lower side lobes :: no change :: This is the basic trade-off of all windows.
A radix-2 FFT needs N to be :: a power of 2 :: a prime number :: any even number :: a multiple of 10 :: The data is halved again and again until 2 points are left.
What does bin 0 of a DFT represent? :: The sum of the samples (dc) :: The first sample :: The Nyquist frequency :: The energy :: \(X[0]=\sum x[n]\).
In an 8-point decimation-in-time FFT, the second input sample in bit-reversed order is :: x[4] :: x[1] :: x[2] :: x[7] :: 001 reversed is 100, which is 4.
Two sequences of lengths L and M are convolved with DFTs. To get linear convolution, N must be at least :: \(L+M-1\) :: \(L+M\) :: \(\max(L,M)\) :: \(LM\) :: Otherwise the tail wraps around.
How many stages does a 1024-point radix-2 FFT have? :: 10 :: 1024 :: 512 :: 5 :: \(\log_2 1024=10\).
To separate two close tones better you should :: record for a longer time :: add zeros :: use a wider window shape :: raise the sampling rate with the same N :: \(\Delta f=1/(NT_s)\), so a longer record is needed.
The DFT of a unit impulse \(\delta[n]\) is :: 1 in every bin :: 1 in bin 0 only :: zero in every bin :: N in every bin :: All frequencies are present equally.
""")

def x4(r): return [r.randint(-5, 6) for _ in range(4)]
@c.t(8)
def d4(r):
    x = x4(r); X = [cl(z) for z in dft(x)]
    if X[1].imag == 0 or X[1].real == 0: return d4(r)
    f = lambda V: L(r"\{" + r",\ ".join(cs(z) for z in V) + r"\}")
    return Mc(r"Find the 4-point DFT of \(x=‹seq(x)›\).", [f(X), f([X[0], X[3], X[2], X[1]]), f([z / 4 for z in X]), f([X[0], X[1], -X[2], X[3]]) if X[2] else f([X[0], X[1], 4, X[3]]), f([X[0], X[1], X[2], X[1]]), f([X[2], X[1], X[0], X[3]])], r"\(X[0]=‹cs(X[0])›\) (the sum). \(X[1]=x[0]-x[2]-j(x[1]-x[3])=‹cs(X[1])›\). \(X[2]=x[0]-x[1]+x[2]-x[3]=‹cs(X[2])›\). \(X[3]=X^*[1]=‹cs(X[3])›\).")
@c.t(8)
def d1(r):
    x = x4(r); X = cl(dft(x)[1]); v = abs(X)
    if v < 1: return d1(r)
    return N(r"\(x=‹seq(x)›\). Find \(\lvert X[1]\rvert\) of its 4-point DFT.", v, [abs(sum(x)), abs(X.real) + abs(X.imag), v / 4, abs(x[0] - x[1] + x[2] - x[3]), v * v], "", r"\(X[1]=(x[0]-x[2])-j(x[1]-x[3])=‹cs(X)›\). \(\lvert X[1]\rvert=\)‹ANS›.")
@c.t(8)
def idft(r):
    x = x4(r); X = [cl(z) for z in dft(x)]
    if len(set(x)) < 3: return idft(r)
    return Mc(r"Find \(x[n]\) from its 4-point DFT \(X=\{‹cs(X[0])›,\ ‹cs(X[1])›,\ ‹cs(X[2])›,\ ‹cs(X[3])›\}\).", [L(seq(x)), L(seq([4 * t for t in x])), L(seq([x[0], x[3], x[2], x[1]])) if x[1] != x[3] else L(seq([x[1], x[0], x[2], x[3]])), L(seq([x[2], x[1], x[0], x[3]])), L(seq(x[::-1])), L(seq([-t for t in x]))], r"Use \(x[n]=\frac14\sum X[k]j^{kn}\). The first sample is a quarter of the sum of all bins, \(‹x[0]›\). Repeat for the other samples to get \(‹seq(x)›\).")
@c.t(8)
def binf(r):
    N_, fs = r.choice([128, 256, 512, 1024, 2048]), r.choice([1, 2, 8, 16, 44.1, 48]); k = r.randint(3, N_ - 3); w = r.random() < .5
    if w: v = fs * 1e3 / N_; return N(r"Find the bin spacing of a \(‹N_›\)-point FFT at \(f_s=‹fs›\) kHz.", v, [2 * v, v / 2, N_ / fs / 1e0 if abs(N_ / fs - v) > .05 * v else 3 * v, v * 4, v / 4], "Hz", r"\(\Delta f=\frac{f_s}{N}=\frac{‹fs*1000›}{‹N_›}=\)‹ANS›.")
    kk = k if k <= N_ / 2 else k - N_; v = kk * fs * 1e3 / N_; return N(r"Which frequency does bin \(‹k›\) of a \(‹N_›\)-point FFT represent at \(f_s=‹fs›\) kHz?", v, [-v, k * fs * 1e3 / N_ if k > N_ / 2 else (k - N_) * fs * 1e3 / N_, v / 2, 2 * v, k * fs], "Hz", (r"The bin is below \(N/2\). " if kk == k else r"The bin is above \(N/2=‹N_//2›\), so subtract N: \(‹k›-‹N_›=‹kk›\). ") + r"\(f=\frac{‹kk›(‹fs*1000›)}{‹N_›}=\)‹ANS›.")
@c.t(8)
def cconv(r):
    a, b = [r.randint(-3, 5) for _ in range(4)], [r.randint(-2, 3) for _ in range(4)]; y = [sum(a[m] * b[(n - m) % 4] for m in range(4)) for n in range(4)]; ln = conv(a, b)
    if ln[4] == 0 and ln[5] == 0: return cconv(r)
    return Mc(r"Find the 4-point circular convolution of \(‹seq(a)›\) and \(‹seq(b)›\).", [L(seq(y)), L(seq(ln[:4])), L(seq([p * q for p, q in zip(a, b)])), L(seq([sum(a[m] * b[(m + n) % 4] for m in range(4)) for n in range(4)])), L(seq([y[3], y[0], y[1], y[2]])), L(seq(y[::-1])), L(seq([y[0] + 1, *y[1:]]))], r"The linear result is \(‹seq(ln)›\). Wrap samples 4, 5 and 6 onto 0, 1 and 2. \(y=‹seq(y)›\).")
@c.t(8)
def cost(r):
    n = r.choice([64, 128, 256, 512, 1024, 2048, 4096]); m = int(math.log2(n)); w = r.random() < .5; v = n / 2 * m if w else 2 * n / m
    return N((r"How many complex multiplications does a \(‹n›\)-point radix-2 FFT need?" if w else r"By what factor does a \(‹n›\)-point radix-2 FFT cut the complex multiplications of a direct DFT?"), v, [n * m, n * n, n / 2, n * m / 4, n * (m - 1) / 2] if w else [n / m, n / 2, n, m, v / 4], "" , r"\(\frac N2\log_2N=‹n//2›(‹m›)=\)‹ANS›." if w else r"\(\frac{N^2}{\frac N2\log_2N}=\frac{2N}{\log_2N}=\frac{2(‹n›)}{‹m›}=\)‹ANS›.", 5)
@c.t(8)
def resl(r):
    fs, d = r.choice([1, 2, 8, 10, 16, 48]), r.choice([1, 2, 4, 5, 10, 20, 25]); v = fs * 1e3 / d; w = r.random() < .5
    if w: return N(r"Two tones ‹d› Hz apart are sampled at \(‹fs›\) kHz. How many samples are needed to separate them with no window?", v, [v / 2, 2 * v, v / 10, v * d if d > 1 else 4 * v, v / 4], "samples", r"\(\Delta f=\frac{f_s}{N}\le‹d›\) Hz. \(N\ge\frac{‹fs*1000›}{‹d›}=\)‹ANS›.", 5)
    return N(r"How long must a signal be recorded to separate two tones ‹d› Hz apart (no window)?", 1000 / d, [500 / d, 2000 / d, d, 1000 / d / fs if fs > 1 else 4000 / d, 1000 * d if d > 1 else 100], "ms", r"\(\Delta f=\frac{1}{T}\). \(T\ge\frac{1}{‹d›}=\)‹ANS›.", 5)
@c.t(8)
def fftn(r):
    a, b = r.choice([50, 100, 200, 300, 500, 900, 1000]), r.choice([21, 31, 50, 64, 101, 129]); m = a + b - 1; v = 2 ** math.ceil(math.log2(m)); w = r.random() < .4
    return N(r"Sequences of ‹a› and ‹b› samples are convolved with an FFT. Find the smallest ‹'DFT length that works' if w else 'power of 2 that works'›.", m if w else v, [a, a + b, a * b, max(a, b) + 1, b] if w else [v / 2, 2 * v, 4 * v, v * 8], "", r"\(N\ge L+M-1=‹a›+‹b›-1=‹m›\). " + (r"The answer is ‹ANS›." if w else r"Round up to a power of 2. \(N=\)‹ANS›."), 5)
@c.t(8)
def par(r):
    x = x4(r); X = [cl(z) for z in dft(x)]; S = sum(abs(z) ** 2 for z in X); v = S / 4
    if v == 0: return par(r)
    return N(r"The 4-point DFT of a sequence is \(\{‹cs(X[0])›,\ ‹cs(X[1])›,\ ‹cs(X[2])›,\ ‹cs(X[3])›\}\). Find the energy \(\sum\lvert x[n]\rvert^2\).", v, [S, S / 2, S / 16, abs(sum(X)), 2 * S], "", r"Parseval: \(\frac14\sum\lvert X[k]\rvert^2=\frac{‹S›}{4}=\)‹ANS›.")
@c.t(8)
def pk(r):
    A, n = r.choice([.5, 1, 2, 3, 5]), r.choice([64, 128, 256, 512, 1000, 1024]); v = A * n / 2
    return N(r"A cosine of amplitude \(‹A›\) falls exactly on a bin of a \(‹n›\)-point DFT. Find the height \(\lvert X[k]\rvert\) of its peak.", v, [A * n, A / 2, A * A * n / 2 if A not in (1,) else 3 * v, n / 2 if A != 1 else v / 2, A * n / 4], "", r"Half of the amplitude goes to each of the two bins. \(\lvert X\rvert=\frac{AN}{2}=\frac{(‹A›)(‹n›)}{2}=\)‹ANS›.", 5)
@c.t(8)
def bitr(r):
    n = r.choice([8, 16]); b = 3 if n == 8 else 4; k = r.choice([i for i in range(1, n - 1) if int(format(i, f"0{b}b")[::-1], 2) != i]); v = int(format(k, f"0{b}b")[::-1], 2); s = format(k, f"0{b}b")
    return N(r"In ‹'an 8' if n==8 else 'a 16'›-point radix-2 decimation-in-time FFT, which sample index goes to input position ‹k› (counting from 0)?", v, [k, n - k, n - v, (v + 1) % n, (k + n // 2) % n, v // 2, (v + 3) % n], "", r"\(‹k›\) in ‹b› bits is ‹s›. Reversed it is ‹s[::-1]›. The index is ‹ANS›.")

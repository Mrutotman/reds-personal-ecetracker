from sssp_core import *

# ---------------------------------------------------------------- M9
c.module(9, "Difference equations and FIR filter design", "FIR filters", "Lecture notes Ch. 2.5, 7.1, 7.2, 7.4; Oppenheim Ch. 2, 6", r"""
Solve a difference equation by recursion and with the z-transform
Read a filter specification: passband, stopband, ripple and transition width
Design an FIR filter with the window method and choose the window and the length
Explain linear phase and draw the direct-form structures
""", r"""
Difference equation :: \sum_{k=0}^{N}a_k\,y[n-k]=\sum_{k=0}^{M}b_k\,x[n-k]
FIR filter :: y[n]=\sum_{k=0}^{M}b_k\,x[n-k],\qquad h[n]=b_n
First-order recursion :: y[n]=a\,y[n-1]+x[n]\ \Rightarrow\ h[n]=a^nu[n]
Passband and stopband in dB :: A_p=-20\log_{10}(1-\delta_p),\qquad A_s=-20\log_{10}\delta_s
Transition width and cutoff :: \Delta\Omega=\Omega_s-\Omega_p,\qquad\Omega_c=\frac{\Omega_p+\Omega_s}{2}
Digital frequency of a filter edge :: \Omega=\frac{2\pi f}{f_s}
Linear phase condition :: h[n]=\pm h[M-n]\ \Rightarrow\ \text{delay}=\frac M2\ \text{samples}
Ideal low-pass impulse response :: h_d[n]=\frac{\sin\Omega_c(n-\alpha)}{\pi(n-\alpha)},\qquad h_d[\alpha]=\frac{\Omega_c}{\pi},\qquad\alpha=\frac M2
Windowed design :: h[n]=h_d[n]\,w[n],\qquad0\le n\le M
High-pass and band-pass :: h_{HP}=\delta[n-\alpha]-h_{LP},\qquad h_{BP}=h_{LP}(\Omega_2)-h_{LP}(\Omega_1)
Hann window :: w[n]=0.5-0.5\cos\frac{2\pi n}{M}
Hamming window :: w[n]=0.54-0.46\cos\frac{2\pi n}{M}
Blackman window :: w[n]=0.42-0.5\cos\frac{2\pi n}{M}+0.08\cos\frac{4\pi n}{M}
Filter length from the window :: N=\frac{C\pi}{\Delta\Omega},\qquad C=1.8\text{ (rect)},\ 6.2\text{ (Hann)},\ 6.6\text{ (Hamming)},\ 11\text{ (Blackman)}
""", r"""
A digital filter is a difference equation: a short recipe that turns input samples into output samples. This module first solves such equations, then designs filters that use only the **input** samples (FIR).

# 9.1 Difference equations
@Difference equation
Solve for y[n] and you have a program. Old outputs feed back into new ones.
**Solving by recursion.** Start from rest and compute one sample at a time.
ex: recursion
y[n] = 0.5y[n−1] + x[n] + 2x[n−1], initially at rest. Find the first four outputs for x = δ[n].
$ y[0]&=0+1+0=1
$ y[1]&=0.5(1)+0+2(1)=2.5
$ y[2]&=0.5(2.5)=1.25,\qquad y[3]=0.625
ans: {1, 2.5, 1.25, 0.625, …}. Since the input is an impulse, this is h[n].
**Solving with the z-transform** gives a formula for every n at once.
ex: closed form
y[n] − 0.5y[n−1] = x[n], x[n] = u[n], at rest. Find y[n].
$ Y(z)&=\frac{1}{(1-0.5z^{-1})(1-z^{-1})}=\frac{A}{1-0.5z^{-1}}+\frac{B}{1-z^{-1}}
$ A&=\frac{1}{1-2}=-1,\qquad B=\frac{1}{1-0.5}=2
ans: y[n] = [2 − (0.5)ⁿ] u[n]. It starts at 1 and settles at 2.
@First-order recursion
| | FIR (finite impulse response) | IIR (infinite impulse response)
| Feedback | none, all \(a_k=0\) for \(k\ge1\) | uses past outputs
| Impulse response | ends after M + 1 samples | goes on forever
| Stability | always | only if the poles are inside the unit circle
| Linear phase | easy | not possible exactly
| Coefficients for a sharp cutoff | many | few
@FIR filter

# 9.2 Filter specifications
A real filter cannot be perfectly flat or infinitely steep. A specification says how much error is allowed.
!spec | A low-pass specification: passband ripple, transition band and stopband. | 460
@Passband and stopband in dB
@Transition width and cutoff
@Digital frequency of a filter edge
ex: reading a specification
f_s = 8 kHz, passband to 1 kHz, stopband from 1.4 kHz, δ_s = 0.01. Find ΔΩ, Ω_c and A_s.
$ \Omega_p&=0.25\pi,\qquad\Omega_s=0.35\pi
$ \Delta\Omega&=0.1\pi,\qquad\Omega_c=0.3\pi
$ A_s&=-20\log_{10}0.01=40\ \mathrm{dB}
ans: 0.1π, 0.3π and 40 dB

# 9.3 Linear phase
If the coefficients read the same forward and backward, every frequency is delayed by the **same** time. The shape of the signal is kept. This matters for audio, ECG and data pulses.
@Linear phase condition
where: M = filter order; the length is N = M + 1
ex: check for linear phase
h = {1, 2, 3, 2, 1}. Find H and the delay.
$ H&=e^{-j2\Omega}\left[3+2(e^{j\Omega}+e^{-j\Omega})+(e^{j2\Omega}+e^{-j2\Omega})\right]
$ &=e^{-j2\Omega}(3+4\cos\Omega+2\cos2\Omega)
ans: linear phase with a delay of 2 samples

# 9.4 The window method
The ideal low-pass has an infinitely long sinc as its impulse response. The method is simple: delay the sinc, cut it, and smooth the cut.
1. Find \(\Omega_c\) in the middle of the transition band.
2. Choose the window from the stopband attenuation you need.
3. Find the length N from the transition width. Round up to an odd number so that the delay is whole.
4. Compute the ideal response and multiply by the window.
@Ideal low-pass impulse response
@Windowed design
| Window | Transition width | Stopband attenuation
| Rectangular | 1.8π/N | 21 dB
| Hann | 6.2π/N | 44 dB
| Hamming | 6.6π/N | 53 dB
| Blackman | 11π/N | 74 dB
@Hann window
@Hamming window
@Blackman window
@Filter length from the window
!winfir | The same 31-tap low-pass filter with a rectangular and with a Hamming window. | 480
Simply cutting the sinc (the rectangular window) leaves about 9% ripple near the edge. A longer filter does not reduce it: this is the **Gibbs phenomenon** again. Only a smoother window does.
@High-pass and band-pass
ex: choose the window and the length
A low-pass needs 50 dB of attenuation and a transition width of 0.1π. Choose the window and N.
$ &\text{Rectangular 21 dB and Hann 44 dB are too weak; Hamming gives 53 dB}
$ N&\ge\frac{6.6\pi}{0.1\pi}=66
ans: Hamming window, N = 67 taps, delay 33 samples
ex: compute the taps
Design a 5-tap low-pass with Ω_c = 0.4π, rectangular then Hamming.
$ h_d[2]&=0.4,\qquad h_d[1]=h_d[3]=\frac{\sin0.4\pi}{\pi}=‹sin(.4*pi)/pi›
$ h_d[0]&=h_d[4]=\frac{\sin0.8\pi}{2\pi}=‹sin(.8*pi)/(2*pi)›
$ w&=\{0.08,\ 0.54,\ 1,\ 0.54,\ 0.08\}
ans: with Hamming, h = {‹sci(.08*sin(.8*pi)/(2*pi))›, ‹sci(.54*sin(.4*pi)/pi)›, 0.4, ‹sci(.54*sin(.4*pi)/pi)›, ‹sci(.08*sin(.8*pi)/(2*pi))›}

# 9.5 Structures
An FIR filter is a **tapped delay line**: a chain of delays, one multiplier for each tap, and an adder. For linear phase, equal taps can share a multiplier, which halves the multiplications.
!firform | Direct form of an FIR filter with four taps. | 520

tip: Key ideas
- No feedback: FIR, always stable.
- Symmetric taps: linear phase, delay M/2.
- The window sets the attenuation. The length sets the transition width.
- The impulse response of an FIR filter is its list of coefficients.

trap:
- Trying to fix stopband ripple with a longer filter instead of a better window.
- Mixing the order M and the length N = M + 1.
- Using f in place of Ω in the sinc formula.
- Evaluating the centre tap as 0/0. It is \(\Omega_c/\pi\).
""", r"""
A filter whose output uses only present and past inputs is :: FIR :: IIR :: recursive :: unstable :: With no feedback the impulse response is finite.
Why can an FIR filter have exactly linear phase? :: Its coefficients can be made symmetric :: It has feedback :: Its poles are outside the unit circle :: Its gain is always 1 :: \(h[n]=h[M-n]\) gives every frequency the same delay.
In the window method, the stopband attenuation depends mainly on :: the shape of the window :: the filter length :: the cutoff frequency :: the sampling rate :: Each window has its own fixed side-lobe level.
A longer FIR filter with the same window has :: a narrower transition band :: a larger stopband attenuation :: a shorter delay :: no change in response :: The transition width is proportional to \(1/N\).
Which window gives the largest stopband attenuation? :: Blackman :: Hamming :: Hann :: Rectangular :: About 74 dB, at the cost of the widest transition.
A 41-tap symmetric FIR filter delays the signal by :: 20 samples :: 41 samples :: 40 samples :: 10 samples :: The delay is \(M/2=(N-1)/2\).
The ripple that stays near the band edge with a rectangular window is due to :: the Gibbs phenomenon :: aliasing :: quantization :: an unstable pole :: Cutting the sinc suddenly causes it, however long the filter is.
"Initially at rest" means that :: the output is zero before the input starts :: the input is always zero :: the first output is 1 :: the system has no delay :: All past outputs in the recursion start at zero.
The band between the passband edge and the stopband edge is the :: transition band :: guard interval :: ripple band :: folding band :: The gain falls from about 1 to nearly 0 there.
A high-pass FIR filter can be made from a low-pass one by :: subtracting it from a delayed impulse :: reversing its taps :: doubling its length :: squaring its taps :: \(h_{HP}=\delta[n-\alpha]-h_{LP}\): everything minus the low part.
The impulse response of an FIR filter with coefficients \(b_k\) is :: the list of coefficients itself :: the running sum of the coefficients :: a decaying exponential :: always a sinc :: An impulse picks out each tap in turn.
What is the main cost of an FIR filter compared with an IIR filter? :: Many more coefficients for the same sharpness :: It can become unstable :: Its phase is not linear :: It needs feedback :: Tens or hundreds of taps against an order of 4 to 10.
""")

WIN = {"rectangular": (1.8, 21), "Hann": (6.2, 44), "Hamming": (6.6, 53), "Blackman": (11, 74)}
@c.t(9)
def rec(r):
    a, b0, b1 = r.choice([-.5, .2, .4, .5, .8]), r.randint(1, 4), ri(r, -3, 4); k = r.choice([2, 3]); s = r.random() < .5; x = [1, 1, 1, 1] if s else [1, 0, 0, 0]; y = []
    for n in range(4): y.append((a * y[-1] if y else 0) + b0 * x[n] + (b1 * x[n - 1] if n else 0))
    v = y[k]; z = [0, *y]
    if abs(v) < 1e-9: return rec(r)
    return N(r"\(y[n]=‹a›y[n-1]+‹b0›x[n]‹'+' if b1>0 else '-'›‹abs(b1)›x[n-1]\) starts at rest. Find \(y[‹k›]\) for \(x[n]=‹'u[n]' if s else chr(92)+'delta[n]'›\).", v, [y[k - 1], (y[k + 1] if k < 3 else a * v), -v, b0 * abs(a) ** k + .013, v + b0], "", r"Work one sample at a time. \(y[0]=‹y[0]›\). \(y[1]=‹y[1]›\). " + (r"\(y[2]=‹y[2]›\). " if k == 3 else "") + r"\(y[‹k›]=‹a›(‹y[k-1]›)‹'+'+sci(b0+b1) if s else ''›=\)‹ANS›.")
@c.t(9)
def ssv(r):
    a, b = r.choice([.2, .4, .5, .6, .75, .8, .9, .95]), r.randint(1, 6); v = b / (1 - a)
    return N(r"\(y[n]=‹a›y[n-1]+‹b›x[n]\) gets a unit step. What value does the output settle at?", v, [b, b / a, b / (1 + a), a * b / (1 - a), v / 2], "", r"At the end \(y[n]=y[n-1]=y\). \(y=\frac{‹b›}{1-‹a›}=\)‹ANS›.")
@c.t(9)
def clos(r):
    a = r.choice([.2, .25, .5, .6, .8]); K = 1 / (1 - a); q = -a / (1 - a); f = lambda A, B: L(rf"\left[{sci(A)}{'+' if B>0 else '-'}{sci(abs(B)) if abs(abs(B)-1)>1e-9 else ''}({sci(a)})^n\right]u[n]")
    return Mc(r"Solve \(y[n]-‹a›y[n-1]=u[n]\), initially at rest.", [f(K, q), f(K, -q), f(1, q), f(-q, K), f(K, -K)], r"\(Y=\frac{1}{(1-‹a›z^{-1})(1-z^{-1})}\). The pole at 1 gives \(\frac{1}{1-‹a›}=‹K›\). The pole at ‹a› gives \(\frac{1}{1-1/‹a›}=‹q›\). Check: \(y[0]=‹K›+(‹q›)=1\).")
@c.t(9)
def ntap(r):
    w = r.choice(list(WIN)); C_, A = WIN[w]; d = r.choice([.02, .04, .05, .08, .1, .12, .15, .2]); x = C_ / d; v = math.ceil(x - 1e-9)
    return N(r"An FIR filter uses the ‹w› window (\(\Delta\Omega=‹C_›\pi/N\)) and needs a transition width of \(‹d›\pi\). Find the smallest length N.", v, [math.ceil(x / 2), math.ceil(2 * x), math.ceil(x * math.pi), math.ceil(4 / d) if abs(4 / d - v) > .06 * v else 3 * v, math.ceil(x * 1.5)], "taps", r"\(N\ge\frac{‹C_›\pi}{‹d›\pi}=‹x›\). Round up. \(N=\)‹ANS›.", 5)
@c.t(9)
def pick(r):
    A = r.choice([18, 20, 30, 35, 40, 43, 46, 50, 52, 56, 60, 65, 70, 73]); o = list(WIN); g = next(k for k in o if WIN[k][1] >= A); d = r.choice([.05, .1, .2])
    return Mc(r"Which window meets ‹A› dB of stopband attenuation with the fewest taps for a transition width of \(‹d›\pi\)?", [g] + [k for k in o if k != g], r"The attenuations are 21 (rectangular), 44 (Hann), 53 (Hamming) and 74 dB (Blackman). Take the first that reaches ‹A› dB: ‹g›. It has the smallest \(N\) that works, \(‹WIN[g][0]›\pi/‹d›\pi=‹WIN[g][0]/d›\) taps.")
@c.t(9)
def tap(r):
    M, wc, h = r.choice([4, 6, 8, 10]), r.choice([.2, .25, .3, .4, .5, .6]), r.random() < .5; a = M // 2; n = r.randint(0, a - 1); m = n - a; hd = math.sin(wc * math.pi * m) / (math.pi * m); wn = .54 - .46 * math.cos(2 * math.pi * n / M); v = hd * wn if h else hd
    if abs(v) < 1e-4: return tap(r)
    return N(r"A low-pass FIR filter has \(M=‹M›\) and \(\Omega_c=‹wc›\pi\). Find \(h[‹n›]\) with ‹'a Hamming' if h else 'a rectangular'› window.", v, [hd if h else hd * wn, wc, math.sin(wc * math.pi * m) / m, -v, hd * (.5 - .5 * math.cos(2 * math.pi * n / M)) if n else v / 2], "", r"\(\alpha=‹a›\), so \(h_d[‹n›]=\frac{\sin(‹wc›\pi(‹m›))}{\pi(‹m›)}=‹hd›\). " + (r"\(w[‹n›]=0.54-0.46\cos\frac{2\pi(‹n›)}{‹M›}=‹wn›\). \(h[‹n›]=\)‹ANS›." if h else r"The rectangular window is 1. \(h[‹n›]=\)‹ANS›."))
@c.t(9)
def wv(r):
    M = r.choice([4, 8, 10, 12, 20]); n = r.randint(1, M // 2 - 1); k = r.choice(["Hann", "Hamming", "Blackman"]); co = math.cos(2 * math.pi * n / M); F = {"Hann": .5 - .5 * co, "Hamming": .54 - .46 * co, "Blackman": .42 - .5 * co + .08 * math.cos(4 * math.pi * n / M)}; v = F[k]; f = {"Hann": r"0.5-0.5\cos\frac{2\pi n}{M}", "Hamming": r"0.54-0.46\cos\frac{2\pi n}{M}", "Blackman": r"0.42-0.5\cos\frac{2\pi n}{M}+0.08\cos\frac{4\pi n}{M}"}[k]
    return N(r"Find the ‹k› window value \(w[‹n›]\) for \(M=‹M›\).", v, [F[q] for q in F if q != k] + [1 - v, n / M, math.sin(math.pi * n / M)], "", r"\(w[n]=‹f›\). With \(\frac{2\pi n}{M}=‹2*math.pi*n/M›\) rad, \(w[‹n›]=\)‹ANS›.")
@c.t(9)
def dly(r):
    n, fs = r.choice([21, 31, 41, 51, 65, 101, 129, 201]), r.choice([1, 2, 8, 10, 16, 44.1, 48]); v = (n - 1) / 2 / fs
    return N(r"A ‹n›-tap linear-phase FIR filter runs at \(f_s=‹fs›\) kHz. How long does it delay the signal?", v, [n / fs, 2 * v, v / 2, v * fs if fs != 1 else 3 * v, (n - 1) * fs / 1e3], "ms", r"\(\frac M2=\frac{‹n›-1}{2}=‹(n-1)/2›\) samples. \(t=\frac{‹(n-1)/2›}{‹fs›\times10^3}=\)‹ANS›.")
@c.t(9)
def dbs(r):
    if r.random() < .5:
        d = r.choice([.1, .05, .02, .01, .005, .002, .001]); v = -20 * math.log10(d); return N(r"A filter lets through at most \(‹d›\) of the amplitude in its stopband. Find the stopband attenuation.", v, [v / 2, 2 * v, v + 6.02, 1 / d if abs(1 / d - v) > 2 else 5], "dB", r"\(A_s=-20\log_{10}(‹d›)=\)‹ANS›.")
    A = r.choice([26, 30, 35, 40, 44, 50, 53, 60, 74]); v = 10 ** (-A / 20); return N(r"A stopband attenuation of \(‹A›\) dB leaves what fraction of the amplitude?", v, [10 ** (-A / 10), 1 / A, 2 * v, v / 2, v * 10], "", r"\(\delta_s=10^{-‹A›/20}=\)‹ANS›.")
@c.t(9)
def firout(r):
    b = [ri(r, -3, 4) for _ in range(3)]; x = [ri(r, -4, 6) for _ in range(4)]; k = r.choice([2, 3]); v = sum(b[i] * x[k - i] for i in range(3)); T_ = "+".join(f"({b[i]})({x[k-i]})" for i in range(3))
    if v == 0: return firout(r)
    return N(r"\(y[n]=‹b[0]›x[n]‹'+' if b[1]>0 else '-'›‹abs(b[1])›x[n-1]‹'+' if b[2]>0 else '-'›‹abs(b[2])›x[n-2]\) and \(x=‹seq(x)›\) from \(n=0\). Find \(y[‹k›]\).", v, [sum(b[i] * x[k - 2 + i] for i in range(3)), b[0] * x[k], -v, sum(b) * x[k], v + b[1]], "", r"Use the newest sample with the first tap. \(y[‹k›]=‹T_›=\)‹ANS›.")

# ---------------------------------------------------------------- M10
c.module(10, "IIR filter design", "IIR filters", "Lecture notes Ch. 7.3, 7.4; Oppenheim Ch. 6, 9, 10", r"""
Find the order and cutoff of a Butterworth or Chebyshev filter from a specification
Write the transfer function of a normalized Butterworth filter from its poles
Turn an analog filter into a digital one with the bilinear transform and prewarping
Choose between FIR and IIR, and draw Direct Form I, II, cascade and parallel structures
""", r"""
Butterworth magnitude :: \lvert H(j\Omega)\rvert^2=\frac{1}{1+(\Omega/\Omega_c)^{2N}}
Butterworth attenuation :: A=10\log_{10}\!\left[1+\left(\frac{\Omega}{\Omega_c}\right)^{2N}\right]\ \mathrm{dB}
Butterworth order :: N\ge\frac{\log_{10}\!\left(\dfrac{10^{A_s/10}-1}{10^{A_p/10}-1}\right)}{2\log_{10}(\Omega_s/\Omega_p)}
Cutoff that meets the passband edge :: \Omega_c=\frac{\Omega_p}{(10^{A_p/10}-1)^{1/2N}}
Butterworth poles :: s_k=\Omega_ce^{j\pi(2k+N-1)/2N},\qquad k=1,\dots,N
Chebyshev type I magnitude :: \lvert H(j\Omega)\rvert^2=\frac{1}{1+\varepsilon^2T_N^2(\Omega/\Omega_p)},\qquad\varepsilon^2=10^{A_p/10}-1
Chebyshev order :: N\ge\frac{\cosh^{-1}\sqrt{(10^{A_s/10}-1)/\varepsilon^2}}{\cosh^{-1}(\Omega_s/\Omega_p)}
Chebyshev polynomials :: T_0=1,\quad T_1=x,\quad T_{N+1}=2x\,T_N-T_{N-1}
Bilinear transform :: s=\frac2T\cdot\frac{1-z^{-1}}{1+z^{-1}}
Frequency warping (prewarp) :: \Omega_{analog}=\frac2T\tan\frac{\omega_d}{2}
Impulse invariance :: h[n]=T\,h_a(nT),\qquad z_k=e^{s_kT}
First-order digital low-pass :: H(z)=\frac{K(1+z^{-1})}{(1+K)-(1-K)z^{-1}},\qquad K=\tan\frac{\omega_c}{2}
Direct Form II :: w[n]=x[n]-a_1w[n-1]-a_2w[n-2],\qquad y[n]=b_0w[n]+b_1w[n-1]+b_2w[n-2]
Delays needed :: \text{DF-I: }M+N,\qquad\text{DF-II: }\max(M,N)
""", r"""
IIR filters use feedback, so a few coefficients can make a sharp filter. The usual way to design one is to take a well-known **analog** filter and convert it to digital form.

# 10.1 Butterworth filters
The Butterworth response is as flat as possible in the passband and falls smoothly. At \(\Omega_c\) it is always 3 dB down, for any order.
@Butterworth magnitude
@Butterworth attenuation
Far above the cutoff it falls 20N dB per decade (6N dB per octave).
!butter | Butterworth low-pass responses of order 1, 2, 4 and 8. | 460
From a specification, find the order first and round **up**.
@Butterworth order
where: A_p = largest loss allowed at the passband edge (dB) ; A_s = smallest loss needed at the stopband edge (dB)
@Cutoff that meets the passband edge
ex: order of a Butterworth filter
At most 1 dB loss up to 2 kHz and at least 30 dB from 6 kHz. Find N and f_c.
$ N&\ge\frac{\log_{10}\!\left(\frac{10^3-1}{10^{0.1}-1}\right)}{2\log_{10}3}=\frac{\log_{10}(‹999/(10**.1-1)›)}{0.9542}=‹log10(999/(10**.1-1))/(2*log10(3))›
$ f_c&=\frac{2000}{(0.2589)^{1/8}}=‹2000/(10**.1-1)**.125›\ \mathrm{Hz}
ans: N = 4 and f_c = ‹sci(2000/(10**.1-1)**.125)› Hz
The poles are spread evenly on a circle of radius \(\Omega_c\), in the left half plane.
@Butterworth poles
!bpoles | Butterworth poles for N = 3 and N = 4. | 440
| N | Normalized denominator (Ω_c = 1)
| 1 | \(s+1\)
| 2 | \(s^2+1.414s+1\)
| 3 | \((s+1)(s^2+s+1)\)
| 4 | \((s^2+0.7654s+1)(s^2+1.848s+1)\)
To move the cutoff to \(\Omega_c\), replace s with \(s/\Omega_c\).

# 10.2 Chebyshev and other types
Allow a small ripple in the passband and the filter falls faster. The same specification then needs a lower order.
@Chebyshev type I magnitude
@Chebyshev polynomials
@Chebyshev order
| Type | Passband | Stopband | Order for the same specification
| Butterworth | flat | smooth | highest
| Chebyshev I | ripple | smooth | lower
| Chebyshev II | flat | ripple | lower
| Elliptic (Cauer) | ripple | ripple | lowest
| Bessel | gentle slope | smooth | nearly constant delay, poor cutoff
ex: Chebyshev order
Repeat the example above with a Chebyshev I filter.
$ N&\ge\frac{\cosh^{-1}\sqrt{999/0.2589}}{\cosh^{-1}3}=\frac{‹acosh(sqrt(999/(10**.1-1)))›}{1.763}=‹acosh(sqrt(999/(10**.1-1)))/acosh(3)›
ans: N = 3, one order less than the Butterworth filter

# 10.3 The bilinear transform
This substitution turns H(s) into H(z).
@Bilinear transform
It maps the whole \(j\Omega\) axis once around the unit circle, and the left half plane to the inside. So a stable analog filter always gives a stable digital filter, and there is **no aliasing**. The price is that the frequency axis is squeezed.
@Frequency warping (prewarp)
where: \omega_d = digital frequency (rad/sample) ; T = sampling period; it cancels, so T = 2 is convenient
Design steps:
1. **Prewarp** the digital band edges to analog ones.
2. Design the analog filter for those edges.
3. Substitute the bilinear transform and simplify.
ex: first-order low-pass
Design a first-order low-pass with a cutoff of 1 kHz at f_s = 8 kHz.
$ \omega_c&=2\pi\frac{1000}{8000}=0.25\pi,\qquad K=\tan\frac{0.25\pi}{2}=0.4142
$ H(z)&=\frac{0.4142(1+z^{-1})}{1.4142-0.5858z^{-1}}=\frac{0.2929(1+z^{-1})}{1-0.4142z^{-1}}
ans: gain 1 at dc, 0.7071 at 1 kHz and 0 at 4 kHz
@First-order digital low-pass
**Impulse invariance** is another method: sample the analog impulse response. It keeps the shape in time, but the copies of the spectrum overlap, so it suits only low-pass and band-pass filters.
@Impulse invariance

# 10.4 Structures
The same H(z) can be computed in several ways.
@Direct Form II
@Delays needed
!df2 | Direct Form II of a second-order section (biquad): two delays only. | 460
- **Direct Form I**: separate delays for x and y.
- **Direct Form II**: shares them. It uses the fewest delays possible, so it is called **canonic**.
- **Cascade**: a chain of second-order sections (biquads). This is the standard in practice, because high-order polynomials are very sensitive to rounding.
- **Parallel**: a sum of sections from partial fractions.

# 10.5 FIR or IIR?
| Need | Choose
| exactly linear phase | FIR
| guaranteed stability | FIR
| sharp cutoff with little computing | IIR
| copying a known analog filter | IIR

tip: Key ideas
- Butterworth: flat, 3 dB down at the cutoff.
- Chebyshev: ripple in return for a lower order.
- Always round the order up.
- Prewarp before using the bilinear transform.

trap:
- Rounding the order to the nearest number. 3.2 becomes 4.
- Leaving out prewarping. The cutoff lands too low.
- Using the passband edge as \(\Omega_c\) when \(A_p\) is not 3 dB.
- Forgetting the sign of the feedback terms: \(-a_1\), \(-a_2\).
""", r"""
A Butterworth filter of any order has what loss at its cutoff frequency? :: 3 dB :: 1 dB :: 6 dB :: 20 dB :: \(\lvert H\rvert^2=\frac{1}{1+1}=\frac12\).
Which analog filter has the flattest passband? :: Butterworth :: Chebyshev type I :: Elliptic :: Notch :: It is called maximally flat.
For the same specification, a Chebyshev I filter usually needs :: a lower order than a Butterworth :: a higher order than a Butterworth :: the same order :: no feedback :: Allowing ripple gives a steeper fall.
The bilinear transform maps the left half of the s-plane to :: the inside of the unit circle :: the outside of the unit circle :: the unit circle :: the right half of the z-plane :: Stable analog poles become stable digital poles.
Why is prewarping needed? :: The bilinear transform bends the frequency axis :: To remove aliasing :: To make the phase linear :: To lower the order :: The relation is \(\tan(\omega/2)\), so the edges must be corrected first.
The bilinear transform avoids aliasing because :: the whole analog axis maps once onto the unit circle :: it uses a high sampling rate :: it samples the impulse response :: it adds zeros :: Every analog frequency gets its own digital frequency.
Which structure uses the fewest delays? :: Direct Form II :: Direct Form I :: FIR direct form :: All use the same number :: It needs only \(\max(M,N)\) delays.
Why are high-order IIR filters built as a cascade of biquads? :: They are less sensitive to rounding of the coefficients :: They have linear phase :: They need no multipliers :: They remove the feedback :: Small errors move the poles of a high-order polynomial a lot.
An order of 4.1 is calculated for a filter. The order to use is :: 5 :: 4 :: 4.1 :: 3 :: Rounding down would miss the specification.
How fast does a third-order Butterworth low-pass fall far above cutoff? :: 60 dB per decade :: 20 dB per decade :: 30 dB per decade :: 3 dB per decade :: The slope is \(20N\) dB per decade.
Which filter has ripple in both the passband and the stopband? :: Elliptic :: Butterworth :: Chebyshev type I :: Bessel :: It gives the lowest order for a given specification.
Impulse invariance is not suitable for high-pass filters because of :: aliasing :: warping :: instability :: ripple :: The spectrum of a high-pass filter never ends, so its copies overlap.
Which filter would you choose when the waveform shape must be kept exactly? :: A symmetric FIR filter :: A Butterworth IIR filter :: A Chebyshev IIR filter :: An elliptic IIR filter :: Only symmetric FIR filters have exactly linear phase.
""")

@c.t(10)
def bord(r):
    Ap, As, fp, k = r.choice([.5, 1, 2, 3]), r.choice([20, 30, 40, 50, 60]), r.choice([1, 2, 3, 5]), r.choice([1.5, 2, 2.5, 3, 4]); x = math.log10((10 ** (As / 10) - 1) / (10 ** (Ap / 10) - 1)) / (2 * math.log10(k)); y = math.acosh(math.sqrt((10 ** (As / 10) - 1) / (10 ** (Ap / 10) - 1))) / math.acosh(k); w = r.random() < .55; q = x if w else y; v = math.ceil(q)
    return N(r"A low-pass filter allows \(‹Ap›\) dB loss up to \(‹fp›\) kHz and needs \(‹As›\) dB from \(‹fp*k›\) kHz. Find the order of a ‹'Butterworth' if w else 'Chebyshev I'› filter.", v, [v - 1 if v > 1 else v + 3, v + 1, math.ceil(y) if w else math.ceil(x), 2 * v, v + 2], "", (r"\(N\ge\frac{\log_{10}\left[(10^{‹As/10›}-1)/(10^{‹Ap/10›}-1)\right]}{2\log_{10}‹k›}=‹x›\). " if w else r"\(N\ge\frac{\cosh^{-1}\sqrt{(10^{‹As/10›}-1)/(10^{‹Ap/10›}-1)}}{\cosh^{-1}‹k›}=‹y›\). ") + r"Round up. \(N=\)‹ANS›.")
@c.t(10)
def batt(r):
    n, k = r.randint(1, 6), r.choice([.5, .8, 1.2, 1.5, 2, 3, 5]); v = 10 * math.log10(1 + k ** (2 * n))
    if v < .01: return batt(r)
    return N(r"Find the loss of an order-‹n› Butterworth low-pass at \(‹k›\) times its cutoff frequency.", v, [20 * math.log10(1 + k ** (2 * n)), 10 * math.log10(1 + k ** n), 20 * n * abs(math.log10(k)), 3.01 * n, v / 2], "dB", r"\(A=10\log_{10}\left[1+(‹k›)^{‹2*n›}\right]=10\log_{10}(‹1+k**(2*n)›)=\)‹ANS›.")
@c.t(10)
def bfc(r):
    n, Ap, fp = r.randint(2, 6), r.choice([.2, .5, 1, 2]), r.choice([.5, 1, 2, 4, 10]); e = 10 ** (Ap / 10) - 1; v = fp / e ** (1 / (2 * n)) * 1e3
    return N(r"An order-‹n› Butterworth low-pass must have exactly \(‹Ap›\) dB loss at \(‹fp›\) kHz. Find its −3 dB frequency.", v, [fp * e ** (1 / (2 * n)) * 1e3, fp / e ** (1 / n) * 1e3, fp / math.sqrt(e) * 1e3, fp * 1e3, v * 1.5], "Hz", r"\(f_c=\frac{f_p}{(10^{A_p/10}-1)^{1/2N}}=\frac{‹fp*1000›}{(‹e›)^{1/‹2*n›}}=\)‹ANS›.")
@c.t(10)
def prew(r):
    fs = r.choice([8, 10, 16, 20, 48]); f = r.choice([.05, .1, .125, .15, .2, .25, .3, .35, .4]) * fs; v = fs / math.pi * math.tan(math.pi * f / fs)
    return N(r"A digital filter needs a cutoff of \(‹f›\) kHz at \(f_s=‹fs›\) kHz. To what analog frequency (kHz) must the prototype be prewarped?", v, [f, fs / math.pi * math.atan(math.pi * f / fs), 2 * v, v / 2, v * 2 * math.pi], "kHz", r"\(\Omega_a=2f_s\tan\frac{\omega_c}{2}\), and \(f_a=\frac{\Omega_a}{2\pi}\). \(f_a=\frac{‹fs›}{\pi}\tan\frac{\pi(‹f›)}{‹fs›}=\)‹ANS›.")
@c.t(10)
def fo(r):
    fs, x = r.choice([1, 2, 8, 10, 48]), r.choice([.05, .1, .125, .15, .2, .25, .3]); K = math.tan(math.pi * x); b, a = K / (1 + K), (1 - K) / (1 + K); f = lambda B, A: L(rf"\frac{{{sci(B)}(1+z^{{-1}})}}{{1{'-' if A>=0 else '+'}{sci(abs(A))}z^{{-1}}}}")
    if abs(a) < 1e-9: return fo(r)
    return Mc(r"Use the bilinear transform to design a first-order low-pass with a cutoff of \(‹x*fs›\) kHz at \(f_s=‹fs›\) kHz.", [f(b, a), f(b, -a), f(K, a), f(1 - b, a), f(a, b)], r"\(K=\tan\frac{\omega_c}{2}=\tan(\pi\times‹x›)=‹K›\). \(H(z)=\frac{K(1+z^{-1})}{(1+K)-(1-K)z^{-1}}\). Divide by \(1+K=‹1+K›\) to get \(b=‹b›\) and \(a=‹a›\).")
@c.t(10)
def bpole(r):
    n = r.choice([2, 3, 4, 5]); wc = r.choice([1, 2, 5, 10, 100]); k = r.randint(1, n // 2); t = 180 * (2 * k + n - 1) / (2 * n); w = r.random() < .5
    if w: return N(r"Find the angle of pole number ‹k› of an order-‹n› Butterworth filter (measured from the positive real axis).", t, [180 * k / n, 90 + 180 * k / n if abs(90 + 180 * k / n - t) > 2 else t + 20, 180 - t, t / 2, 180 * (2 * k - 1) / (2 * n)], r"^\circ", r"\(\theta_k=\frac{180^\circ(2k+N-1)}{2N}=\frac{180^\circ(‹2*k+n-1›)}{‹2*n›}=\)‹ANS›.")
    v = wc * math.cos(math.radians(t)); return N(r"An order-‹n› Butterworth filter has \(\Omega_c=‹wc›\) rad/s. Find the real part of its pole number ‹k›.", v, [-v, wc * math.sin(math.radians(t)), -wc, v / 2, -wc / n if abs(wc / n + v) > .04 * wc else -wc * 1.5], "rad/s", r"The angle is \(\frac{180^\circ(‹2*k+n-1›)}{‹2*n›}=‹t›^\circ\). \(\sigma=‹wc›\cos‹t›^\circ=\)‹ANS›.")
@c.t(10)
def cheb(r):
    n, x, Ap = r.choice([2, 3, 4]), r.choice([1.2, 1.5, 2, 2.5, 3]), r.choice([.5, 1, 2, 3]); T = [1, x]
    for i in range(3): T.append(2 * x * T[-1] - T[-2])
    e2 = 10 ** (Ap / 10) - 1; v = 10 * math.log10(1 + e2 * T[n] ** 2)
    return N(r"An order-‹n› Chebyshev I low-pass has \(‹Ap›\) dB ripple. Find its loss at \(‹x›\) times the passband edge.", v, [10 * math.log10(1 + x ** (2 * n)), 20 * n * math.log10(x), 10 * math.log10(1 + e2 * T[n]), Ap * n, v / 2], "dB", r"\(\varepsilon^2=10^{‹Ap/10›}-1=‹e2›\). \(T_‹n›(‹x›)=‹T[n]›\). \(A=10\log_{10}(1+\varepsilon^2T_‹n›^2)=10\log_{10}(‹1+e2*T[n]**2›)=\)‹ANS›.")
@c.t(10)
def iinv(r):
    a, T = r.choice([1, 2, 5, 10, 50, 100, 200]), r.choice([.001, .002, .005, .01, .02]); v = math.exp(-a * T)
    if v > .985: return iinv(r)
    return N(r"\(H(s)=\frac{‹a›}{s+‹a›}\) is converted by impulse invariance with \(T=‹T*1000›\) ms. Where is the digital pole?", v, [-a, (2 - a * T) / (2 + a * T) if abs((2 - a * T) / (2 + a * T) - v) > .04 else 1 - v, 1 / v, 1 - v, v / 2], "", r"\(z=e^{sT}\) with \(s=-‹a›\). \(z=e^{-‹a›(‹T›)}=\)‹ANS›.")
@c.t(10)
def bpolz(r):
    p, T = r.choice([1, 2, 4, 5, 10, 20]), r.choice([.05, .1, .2, .5]); v = (2 - p * T) / (2 + p * T)
    if abs(v) < .02: return bpolz(r)
    return N(r"An analog filter has a pole at \(s=-‹p›\). Where does the bilinear transform with \(T=‹T›\) s put it?", v, [-v, math.exp(-p * T) if abs(math.exp(-p * T) - v) > .04 else 1 - abs(v), 1 / v, (2 + p * T) / 4, v / 2], "", r"Solve for z: \(z=\frac{2+sT}{2-sT}\). \(z=\frac{2-‹p*T›}{2+‹p*T›}=\)‹ANS›.")
@c.t(10)
def delc(r):
    M, n = r.randint(1, 8), r.randint(2, 8); w = r.random() < .5; v = max(M, n) if w else M + n
    return N(r"\(H(z)\) has a numerator of order ‹M› and a denominator of order ‹n›. How many delays does Direct Form ‹'II' if w else 'I'› need?", v, [M + n if w else max(M, n), min(M, n) if min(M, n) != v else v + 3, M + n + 1, 2 * (M + n), abs(M - n) + 1 if abs(M - n) + 1 != v else v + 2], "", r"\(\max(M,N)=\max(‹M›,‹n›)=\)‹ANS›. The two delay lines are shared." if w else r"\(M+N=‹M›+‹n›=\)‹ANS›. The input and the output each have their own delay line.")
@c.t(10)
def df2(r):
    a1, a2, b0, b1 = r.choice([-.9, -.5, .4, .6]), r.choice([-.2, .1, .2, .25]), r.randint(1, 3), ri(r, -2, 3); w0 = 1; w1 = -a1; w2 = -a1 * w1 - a2; v = b0 * w2 + b1 * w1
    if abs(v) < .01: return df2(r)
    return N(r"\(H(z)=\frac{‹zp([b0,b1])›}{‹zp([1,a1,a2])›}\) is run in Direct Form II with \(x=\delta[n]\). Find \(y[2]\).", v, [b0 * w1 + b1 * w0, b0 * (a1 * w1 - a2) + b1 * w1 + .001, w2, -v, v + b1], "", r"\(w[0]=1\), \(w[1]=‹w1›\), \(w[2]=-(‹a1›)(‹w1›)-(‹a2›)=‹w2›\). \(y[2]=‹b0›(‹w2›)+(‹b1›)(‹w1›)=\)‹ANS›.")

# ---------------------------------------------------------------- M11
c.module(11, "Random signals and power spectral density", "Random signals & PSD", "Lecture notes Ch. 8", r"""
Find means, variances and probabilities for uniform and Gaussian variables
Test a random process for wide-sense stationarity
Go between autocorrelation and power spectral density
Find the noise power at the output of a filter, and read a PSD estimate
""", r"""
Probability from a PDF :: P(a\lt X\le b)=\int_a^bf_X(x)\,dx,\qquad f_X(x)=\frac{dF_X}{dx}
Mean :: \mu_X=E[X]=\int x\,f_X(x)\,dx=\sum x_ip_i
Variance :: \sigma_X^2=E[X^2]-\mu_X^2
Uniform variable on [a, b] :: \mu=\frac{a+b}{2},\qquad\sigma^2=\frac{(b-a)^2}{12}
Gaussian variable :: f(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2},\qquad P(X\gt\mu+k\sigma)=Q(k)
Covariance and correlation coefficient :: C_{XY}=E[XY]-\mu_X\mu_Y,\qquad\rho=\frac{C_{XY}}{\sigma_X\sigma_Y}
Sum of independent variables :: \mu_{X+Y}=\mu_X+\mu_Y,\qquad\sigma_{X+Y}^2=\sigma_X^2+\sigma_Y^2
Wide-sense stationary process :: E[X(t)]=\mu\ \text{(constant)},\qquad R_X(\tau)=E[X(t)X(t+\tau)]
Power from autocorrelation :: P=R_X(0)=E[X^2],\qquad R_X(\infty)=\mu_X^2
Wiener-Khinchin theorem :: S_X(f)=\int_{-\infty}^{\infty}R_X(\tau)e^{-j2\pi f\tau}d\tau,\qquad P=\int_{-\infty}^{\infty}S_X(f)\,df
Exponential autocorrelation :: R_X(\tau)=Ae^{-a\lvert\tau\rvert}\ \leftrightarrow\ S_X(\omega)=\frac{2aA}{a^2+\omega^2}
PSD through a filter :: S_Y(f)=\lvert H(f)\rvert^2S_X(f),\qquad\mu_Y=H(0)\,\mu_X
White noise :: S_X(f)=\frac{N_0}{2}\ \leftrightarrow\ R_X(\tau)=\frac{N_0}{2}\delta(\tau)
Noise-equivalent bandwidth :: B_N=\frac{1}{\lvert H(0)\rvert^2}\int_0^\infty\lvert H(f)\rvert^2df,\qquad P_Y=N_0B_N\lvert H(0)\rvert^2
Noise bandwidth of an RC low-pass :: B_N=\frac{1}{4RC}=\frac\pi2f_{3dB}
Thermal noise :: v_n=\sqrt{4kTRB},\qquad k=1.38\times10^{-23}\ \mathrm{J/K}
Periodogram and Welch's method :: \hat S(f_k)=\frac{\lvert X[k]\rvert^2}{Nf_s},\qquad\Delta f=\frac{f_s}{L_{seg}},\qquad\text{variance}\approx\frac1K
""", r"""
Nobody can predict the exact shape of noise. But its **statistics** are steady and can be predicted: its average, its spread, and how its power is shared among frequencies. This is chapter 8 of your lecture notes.

# 11.1 Random variables
A random variable is a number that depends on chance. Its **PDF** \(f_X\) shows where the values are likely to fall. The area under it between two points is a probability.
@Probability from a PDF
@Mean
@Variance
where: \mu_X = mean, the dc part ; \sigma_X = standard deviation, the rms value of the ac part
Two distributions cover most of the course.
@Uniform variable on [a, b]
@Gaussian variable
The function Q(k) is the area of the tail beyond k standard deviations.
| k | 1 | 1.5 | 2 | 2.5 | 3
| Q(k) | 0.1587 | 0.0668 | 0.0228 | 0.0062 | 0.00135
So 68.3% of the values lie within ±σ, 95.4% within ±2σ and 99.73% within ±3σ.
!gauss3 | The Gaussian PDF and the share of values within 1, 2 and 3 standard deviations. | 460
ex: Gaussian noise
Noise has zero mean and σ = 2 mV. Find the chance that it is greater than 5 mV.
$ k&=\frac{5-0}{2}=2.5
$ P&=Q(2.5)=0.0062
ans: 0.62%
For two variables, the correlation coefficient tells how closely they move together, from −1 to 1.
@Covariance and correlation coefficient
@Sum of independent variables
Variances add. Standard deviations do **not**: two independent 3 mV and 4 mV noises give 5 mV, not 7 mV.

# 11.2 Random processes
A random process is a whole family of possible waveforms (an **ensemble**). Fix the time and you have a random variable. Fix the outcome and you have one ordinary waveform.
A process is **wide-sense stationary** (WSS) if its mean is constant and its autocorrelation depends only on the time difference.
@Wide-sense stationary process
It is **ergodic** if averages over one long recording equal averages over the ensemble. That is what lets us measure noise from a single recording.
@Power from autocorrelation
The autocorrelation is even and largest at τ = 0, as in module 6.
ex: random-phase sinusoid
X(t) = A cos(ω₀t + Θ), Θ uniform from 0 to 2π. Is it WSS?
$ E[X]&=0
$ R_X(\tau)&=\frac{A^2}{2}\cos\omega_0\tau
ans: yes. The mean is constant and R depends only on τ. The power is A²/2.

# 11.3 Power spectral density
The **power spectral density** (PSD) shows how many watts lie in each hertz. It is the Fourier transform of the autocorrelation.
@Wiener-Khinchin theorem
A PSD is never negative, and for a real process it is even. The area under it is the total power.
@Exponential autocorrelation
| Autocorrelation | PSD
| wide in τ (slow signal) | narrow
| narrow in τ (fast signal) | wide
| impulse | flat (white)
ex: PSD from an autocorrelation
R_X(τ) = 9 + 4e^(−3|τ|). Find the power, the mean and the ac power.
$ P&=R_X(0)=13
$ \mu^2&=R_X(\infty)=9\ \Rightarrow\ \lvert\mu\rvert=3
$ \sigma^2&=13-9=4
ans: 13 W in total, 9 W of dc and 4 W of ac

# 11.4 Noise through a filter
The filter multiplies the PSD by the **square** of its gain.
@PSD through a filter
**White noise** has the same density at every frequency. The two-sided level is written \(N_0/2\).
@White noise
!white | White noise becomes coloured noise after a filter. | 600
To save integrating each time, replace the filter by an ideal one of width \(B_N\) that passes the same noise power.
@Noise-equivalent bandwidth
@Noise bandwidth of an RC low-pass
ex: white noise into an RC filter
S_X = 2×10⁻⁶ V²/Hz (two-sided) enters an RC low-pass with RC = 0.5 ms. Find the rms output.
$ B_N&=\frac{1}{4(0.5\times10^{-3})}=500\ \mathrm{Hz}
$ P_Y&=2S_XB_N=2(2\times10^{-6})(500)=2\times10^{-3}\ \mathrm{V^2}
$ v_{rms}&=\sqrt{2\times10^{-3}}=‹sqrt(2e-3)*1e3›\ \mathrm{mV}
ans: ‹sci(sqrt(2e-3)*1e3)› mV
Every resistor makes thermal noise.
@Thermal noise

# 11.5 Estimating a PSD from data
One FFT gives the **periodogram**. It is very ragged, and a longer record does not make it smoother. **Welch's method** cuts the record into K segments, windows each one, and averages their periodograms. The variance falls by about K, but the resolution gets worse because each segment is short.
@Periodogram and Welch's method
!welch | The same data: one periodogram and a Welch average. | 560

tip: Key ideas
- Independent noise powers add. Voltages add as the root of the sum of squares.
- R(0) is the power, and R(∞) is the square of the mean.
- PSD and autocorrelation are a Fourier pair.
- A filter multiplies the PSD by \(\lvert H\rvert^2\).

trap:
- Multiplying the PSD by \(\lvert H\rvert\) instead of \(\lvert H\rvert^2\).
- Mixing one-sided (\(N_0\)) and two-sided (\(N_0/2\)) densities.
- Adding standard deviations.
- Using the 3 dB bandwidth as the noise bandwidth. For an RC filter it is 57% larger.
""", r"""
The area under a power spectral density curve is the :: average power :: mean value :: energy per cycle :: autocorrelation at infinity :: \(P=\int S_X(f)\,df=R_X(0)\).
White noise passes through a filter with gain \(H(f)\). The output PSD is the input PSD times :: \(\lvert H(f)\rvert^2\) :: \(\lvert H(f)\rvert\) :: \(H(f)\) :: \(1/\lvert H(f)\rvert\) :: Power is proportional to the square of the gain.
For a wide-sense stationary process the autocorrelation depends only on :: the time difference :: the starting time :: the amplitude :: the ensemble size :: The mean must also be constant.
The PSD and the autocorrelation function are related by :: the Fourier transform :: the z-transform :: differentiation :: convolution :: This is the Wiener-Khinchin theorem.
Two independent noise sources have rms values of 3 mV and 4 mV. The total is :: 5 mV :: 7 mV :: 1 mV :: 12 mV :: Variances add: \(\sqrt{9+16}\).
About what share of Gaussian values lies within ±2σ of the mean? :: 95.4% :: 68.3% :: 99.7% :: 50% :: The two tails hold \(2Q(2)=4.6\%\).
A process is ergodic when :: time averages equal ensemble averages :: its mean is zero :: its PSD is flat :: it is periodic :: Then one long recording is enough to measure its statistics.
The value \(R_X(\tau)\) as \(\tau\to\infty\) (no periodic part) equals :: the square of the mean :: the total power :: the variance :: zero always :: Samples far apart are unrelated, so \(E[X(t)X(t+\tau)]\to\mu^2\).
Welch's method compared with a single periodogram gives :: a smoother estimate with poorer resolution :: a rougher estimate with better resolution :: a smoother estimate and better resolution :: exactly the same estimate :: Averaging lowers the variance; short segments widen the bins.
Quantization error is usually modelled as :: uniformly distributed over one step :: Gaussian with unit variance :: a constant :: a sinusoid :: This gives a variance of \(\Delta^2/12\).
Which function can be a power spectral density? :: \(\frac{5}{4+f^2}\) :: \(\frac{f}{4+f^2}\) :: \(-3\) for all f :: \(\cos f\) :: A PSD must be even and never negative.
The thermal noise voltage of a resistor doubles when the bandwidth is made :: 4 times larger :: 2 times larger :: 8 times larger :: 16 times larger :: \(v_n\propto\sqrt B\).
The noise-equivalent bandwidth of a first-order RC low-pass compared with its 3 dB bandwidth is :: larger by a factor of \(\pi/2\) :: equal :: smaller by a factor of 2 :: larger by a factor of 4 :: The slow roll-off lets extra noise through.
""")

Q = {1: .1587, 1.5: .0668, 2: .0228, 2.5: .0062, 3: .00135}
@c.t(11)
def uni(r):
    a, w = r.randint(-5, 5), r.randint(2, 12); b = a + w; k = r.choice([0, 1, 2]); t = a + w * r.choice([.2, .25, .4, .6, .75]); v = [w * w / 12, w / math.sqrt(12), (b - t) / w][k]
    return N(r"X is uniform from \(‹a›\) to \(‹b›\). Find ‹['its variance','its standard deviation','the probability that X is greater than '+sci(t)][k]›.", v, [[w * w / 4, w / 12, w * w / 3, w / math.sqrt(12)], [w / 12, w / 2, w / math.sqrt(3), w * w / 12], [1 - v if v != .5 else .1, 1 / w, v / 2, v * v]][k], "", [r"\(\sigma^2=\frac{(b-a)^2}{12}=\frac{‹w›^2}{12}=\)‹ANS›.", r"\(\sigma=\frac{b-a}{\sqrt{12}}=\frac{‹w›}{\sqrt{12}}=\)‹ANS›.", r"The PDF is flat at \(\frac1{‹w›}\). \(P=\frac{‹b›-(‹t›)}{‹w›}=\)‹ANS›."][k])
@c.t(11)
def gsn(r):
    s, k = r.choice([.5, 1, 2, 4, 5, 10]), r.choice([1, 1.5, 2, 2.5, 3]); m = r.choice([0, 0, 5, 10, -3]); two = r.random() < .5; v = Q[k] * (2 if two else 1) * 100; x = m + k * s
    q = r"the probability that it differs from its mean by more than \(‹k*s›\) mV" if two else r"the probability that it is greater than \(‹x›\) mV"
    return N(r"Gaussian noise has a mean of \(‹m›\) mV and \(\sigma=‹s›\) mV. Find " + q + ". Use the Q table.", v, [100 * Q[k] if two else 200 * Q[k], 100 - v, 50 - v if v < 49 else 5, v * 5], r"\%", r"\(k=\frac{‹k*s›}{‹s›}=‹k›\) standard deviations. " + (r"\(P=2Q(‹k›)=\)‹ANS›." if two else r"\(P=Q(‹k›)=\)‹ANS›."))
@c.t(11)
def disc(r):
    x = sorted(r.sample(range(-3, 8), 3)); p = r.choice([(.2, .3, .5), (.5, .25, .25), (.1, .6, .3), (.4, .4, .2)]); m = sum(a * b for a, b in zip(x, p)); s = sum(a * a * b for a, b in zip(x, p)); w = r.random() < .5; v = s - m * m if w else m
    if abs(m) < .01: return disc(r)
    return N(r"X takes the values \(‹x[0]›,\ ‹x[1]›,\ ‹x[2]›\) with probabilities \(‹p[0]›,\ ‹p[1]›,\ ‹p[2]›\). Find its ‹'variance' if w else 'mean'›.", v, [s, math.sqrt(v), s + m * m, sum(x) / 3 + .01, m] if w else [sum(x) / 3, s, -m, m * 2], "", r"\(\mu=\sum x_ip_i=‹m›\). " + (r"\(E[X^2]=‹s›\). \(\sigma^2=‹s›-(‹m›)^2=\)‹ANS›." if w else r"The mean is ‹ANS›."))
@c.t(11)
def rfn(r):
    m, A, a = r.randint(1, 5), r.randint(1, 9), r.randint(1, 5); k = r.choice([0, 1, 2]); v = [m * m + A, m, A][k]
    return N(r"\(R_X(\tau)=‹m*m›+‹A›e^{-‹a›\lvert\tau\rvert}\). Find the ‹['total average power','size of the mean','variance'][k]› of the process.", v, [[A, m * m, m + A, v / 2], [m * m if m > 1 else A + 2, A, m * m + A, math.sqrt(m * m + A)], [m * m + A, m * m, A * a if a > 1 else 2 * A, math.sqrt(A) if A > 1 else 3]][k], "", [r"The power is the value at \(\tau=0\). \(R_X(0)=‹m*m›+‹A›=\)‹ANS›.", r"\(R_X(\infty)=\mu^2=‹m*m›\). \(\lvert\mu\rvert=\)‹ANS›.", r"\(\sigma^2=R_X(0)-R_X(\infty)=\)‹ANS›."][k])
@c.t(11)
def psde(r):
    A, a = r.randint(1, 9), r.randint(1, 6); f = lambda n, d: L(r"\frac{" + sci(n) + "}{" + sci(d) + r"+\omega^2}")
    return Mc(r"Find the power spectral density \(S_X(\omega)\) of a process with \(R_X(\tau)=‹A›e^{-‹a›\lvert\tau\rvert}\).", [f(2 * a * A, a * a), f(a * A, a * a), f(2 * A, a * a) if a > 1 else f(4 * A, 1), f(2 * a * A, a) if a > 1 else f(2 * A, 4), f(A, a * a), f(2 * a * A, 2 * a)], r"Use the pair \(e^{-a\lvert\tau\rvert}\leftrightarrow\frac{2a}{a^2+\omega^2}\) with \(a=‹a›\). The numerator is \(2(‹a›)(‹A›)=‹2*a*A›\).")
@c.t(11)
def rcn(r):
    S, RC = r.choice([1, 2, 5, 10]), r.choice([.1, .2, .5, 1, 2]); Bn = 1 / (4 * RC * 1e-3); P = 2 * S * 1e-6 * Bn; v = math.sqrt(P) * 1e3
    return N(r"White noise with a two-sided density of \(‹S›\times10^{-6}\ \mathrm{V^2/Hz}\) enters an RC low-pass with \(RC=‹RC›\) ms. Find the rms output voltage.", v, [math.sqrt(P / 2) * 1e3, math.sqrt(P * 2 / math.pi) * 1e3, P * 1e6 / 10, 2 * v, v / 2], "mV", r"\(B_N=\frac{1}{4RC}=‹Bn›\) Hz. \(P_Y=2S_XB_N=‹P›\ \mathrm{V^2}\). \(v_{rms}=\sqrt{P_Y}=\)‹ANS›.")
@c.t(11)
def bn(r):
    if r.random() < .5:
        R, C = r.choice([1, 2.2, 4.7, 10, 22]), r.choice([1, 4.7, 10, 22, 47]); v = 1 / (4 * R * C * 1e-6); return N(r"Find the noise-equivalent bandwidth of an RC low-pass with \(R=‹R›\ \mathrm{k\Omega}\) and \(C=‹C›\) nF.", v, [v * 2 / math.pi, 2 * v, 4 * v, v / 2], "Hz", r"\(B_N=\frac{1}{4RC}=\frac{1}{4(‹R›\times10^3)(‹C›\times10^{-9})}=\)‹ANS›.")
    f = r.choice([100, 159, 500, 1000, 3400, 20000]); v = f * math.pi / 2; return N(r"A first-order low-pass has a 3 dB bandwidth of \(‹f›\) Hz. Find its noise-equivalent bandwidth.", v, [f, 2 * f, f / 2, f * math.pi, f * 2 / math.pi], "Hz", r"\(B_N=\frac\pi2f_{3dB}=1.571(‹f›)=\)‹ANS›.")
@c.t(11)
def thn(r):
    R, B, T = r.choice([50, 600, 1e3, 1e4, 1e5]), r.choice([1e4, 2e4, 1e5, 1e6]), r.choice([290, 300]); v = math.sqrt(4 * 1.38e-23 * T * R * B) * 1e6
    return N(r"Find the rms thermal noise voltage of a \(‹R›\ \Omega\) resistor at \(‹T›\) K over \(‹B/1000›\) kHz.", v, [v / 2, math.sqrt(1.38e-23 * T * R * B) * 1e6 * 3, v * v, v / math.sqrt(2), v * 2], r"\mu V", r"\(v_n=\sqrt{4kTRB}=\sqrt{4(1.38\times10^{-23})(‹T›)(‹R›)(‹B›)}=\)‹ANS›.")
@c.t(11)
def wel(r):
    n, K, fs = r.choice([1024, 2048, 4096, 8192, 16384]), r.choice([4, 8, 16, 32]), r.choice([.5, 1, 2, 8, 10, 48]); v = fs * 1e3 * K / n
    return N(r"A record of \(‹n›\) samples at \(‹fs›\) kHz is split into ‹K› segments that do not overlap. Find the resolution of the Welch estimate.", v, [v / K, v / 2, 2 * v, v * K, v / math.sqrt(K)], "Hz", r"Each segment has \(\frac{‹n›}{‹K›}=‹n//K›\) samples. \(\Delta f=\frac{f_s}{L}=\frac{‹fs*1000›}{‹n//K›}=\)‹ANS›. The variance falls by about ‹K›.")
@c.t(11)
def summ(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12), (2, 3), (1, 7), (4, 9), (10, 24), (2, 5)]); w = r.random() < .5; v = math.hypot(a, b) if w else a * a + b * b
    return N(r"Two independent noise voltages have rms values of ‹a› mV and ‹b› mV. Find the ‹'rms value' if w else 'variance'› of their sum.", v, [a + b, abs(a - b), math.sqrt(a + b), (a + b) / 2 + .01] if w else [(a + b) ** 2, a + b, math.hypot(a, b), abs(a * a - b * b)], "mV" if w else "mV^2", r"The variances add. \(\sigma^2=‹a*a›+‹b*b›=‹a*a+b*b›\ \mathrm{mV^2}\). " + (r"\(\sigma=\)‹ANS›." if w else r"The variance is ‹ANS›."))
@c.t(11)
def corrc(r):
    mx, my, sx, sy, rh = r.randint(0, 5), r.randint(0, 5), r.randint(1, 6), r.randint(1, 6), r.choice([-.8, -.5, -.25, .25, .4, .5, .6, .8]); E = rh * sx * sy + mx * my
    return N(r"\(E[X]=‹mx›\), \(E[Y]=‹my›\), \(\sigma_X=‹sx›\), \(\sigma_Y=‹sy›\) and \(E[XY]=‹E›\). Find the correlation coefficient.", rh, [E / (sx * sy) if mx * my else rh / 2, rh * sx * sy if sx * sy > 1 else -rh, -rh, rh * rh, rh / 2], "", r"\(C_{XY}=E[XY]-\mu_X\mu_Y=‹E›-‹mx*my›=‹rh*sx*sy›\). \(\rho=\frac{‹rh*sx*sy›}{(‹sx›)(‹sy›)}=\)‹ANS›.")

# ---------------------------------------------------------------- M12
c.module(12, "Practical DSP applications", "DSP applications", "Lecture notes Ch. 9; Oppenheim Ch. 8", r"""
Design audio effects and speech processing blocks as simple difference equations
Filter an image with a small kernel and equalize its histogram
Find bandwidth, power and bit rate for AM, FM, PSK and QAM
Explain matched filters, pulse shaping and OFDM
""", r"""
Echo :: y[n]=x[n]+a\,x[n-D],\qquad D=t_{delay}\,f_s
Comb filter gains :: \lvert H\rvert_{max}=1+a,\qquad\lvert H\rvert_{min}=1-a,\qquad\text{spacing of peaks}=\frac{f_s}{D}
Reverberation (feedback echo) :: y[n]=x[n]+a\,y[n-D],\qquad H(z)=\frac{1}{1-az^{-D}}
Pre-emphasis :: y[n]=x[n]-0.95\,x[n-1]
Two-dimensional convolution :: y[m,n]=\sum_i\sum_jh[i,j]\,x[m-i,n-j]
Edge strength and direction :: \lvert\nabla\rvert=\sqrt{G_x^2+G_y^2},\qquad\theta=\tan^{-1}\frac{G_y}{G_x}
Histogram equalization :: s_k=\mathrm{round}\left[(L-1)\,\mathrm{CDF}(r_k)\right]
AM :: s(t)=A_c[1+\mu\,m(t)]\cos\omega_ct,\qquad B=2f_m
AM power and efficiency :: P_t=P_c\left(1+\frac{\mu^2}{2}\right),\qquad\eta=\frac{\mu^2}{2+\mu^2}
FM bandwidth (Carson) :: B\approx2(\Delta f+f_m)
Bits per symbol :: k=\log_2M,\qquad R_b=k\,R_s
Raised-cosine bandwidth :: B=R_s(1+\alpha)\ \text{(passband)}
Matched filter :: h(t)=p(T-t),\qquad\mathrm{SNR}_{max}=\frac{2E_p}{N_0}
BPSK bit error rate :: P_b=Q\!\left(\sqrt{\frac{2E_b}{N_0}}\right)
OFDM subcarrier spacing :: \Delta f=\frac{f_s}{N},\qquad T_{sym}=\frac{N+N_{cp}}{f_s}
""", r"""
Everything so far was preparation. This last module, chapter 9 of your lecture notes, uses the same few tools (difference equations, convolution, the DFT and correlation) for sound, pictures and communications.

# 12.1 Audio and speech
An **echo** is the signal plus a weaker, delayed copy.
@Echo
where: D = delay in samples ; a = strength of the echo, less than 1
In frequency, the two copies add at some frequencies and cancel at others. The response looks like the teeth of a comb.
@Comb filter gains
Feeding the output back gives echoes of echoes, which sounds like a large room. It is stable only when \(\lvert a\rvert\lt1\).
@Reverberation (feedback echo)
!comb | Comb filter response of an echo with a = 0.5 and D = 8. | 480
ex: design an echo
f_s = 44.1 kHz. Design an echo 250 ms later at 60% strength. Find D and the smallest gain.
$ D&=0.250(44\,100)=11\,025\ \text{samples}
$ \lvert H\rvert_{min}&=1-0.6=0.4
ans: y[n] = x[n] + 0.6x[n − 11025]
**Speech** uses several blocks in a row.
- **Pre-emphasis** lifts the weak high frequencies of a voice.
- The signal is cut into **frames** of 20 to 30 ms, short enough for the voice to be nearly steady, and each frame is windowed.
- The energy and the number of zero crossings separate voiced sounds (vowels) from unvoiced sounds (such as "s").
- The **autocorrelation** peak gives the pitch: \(f_0=f_s/k_{peak}\).
- Coders such as LPC send a few filter numbers instead of the waveform.
@Pre-emphasis

# 12.2 Images
A gray image is a two-dimensional signal x[m, n] with values from 0 (black) to 255 (white). Filtering slides a small **kernel** over it.
@Two-dimensional convolution
| Kernel | Effect
| all 1/9 (box blur) | low-pass: smooths and removes noise
| centre 5, sides −1, corners 0 | sharpens
| Sobel \(G_x\): columns −1 0 1, −2 0 2, −1 0 1 | finds vertical edges
| Sobel \(G_y\): the same, turned 90° | finds horizontal edges
@Edge strength and direction
If the numbers of a kernel add to 1, the brightness stays the same. If they add to 0, flat areas turn black and only changes remain. A **median filter** is not linear; it removes isolated white and black dots (salt-and-pepper noise) without blurring edges.
**Histogram equalization** spreads crowded gray levels over the full range.
@Histogram equalization
where: L = number of gray levels (256 for 8 bits) ; \mathrm{CDF}(r_k) = fraction of pixels at or below level \(r_k\)
JPEG cuts the image into 8 × 8 blocks, takes the DCT of each, and rounds the high-frequency numbers coarsely, because the eye hardly notices them.
ex: Sobel edge
G_x = 120 and G_y = 50 at a pixel. Find the edge strength and direction.
$ \lvert\nabla\rvert&=\sqrt{120^2+50^2}=130
$ \theta&=\tan^{-1}\frac{50}{120}=‹degrees(atan(50/120))›^\circ
ans: 130 at ‹sci(degrees(atan(50/120)))›°

# 12.3 Analog modulation
Multiplying by a carrier moves the message to a radio frequency. This is the frequency-shift property from module 2.
@AM
@AM power and efficiency
With μ = 1, only one third of the power carries the message; the rest is the carrier.
@FM bandwidth (Carson)
ex: AM and FM
P_c = 10 kW and μ = 0.8. Then FM with Δf = 75 kHz and f_m = 15 kHz.
$ P_t&=10\left(1+\frac{0.64}{2}\right)=13.2\ \mathrm{kW},\qquad\eta=\frac{0.64}{2.64}=24.2\%
$ B&=2(75+15)=180\ \mathrm{kHz}
ans: 13.2 kW, 24.2% and 180 kHz

# 12.4 Digital modulation
Bits are sent in groups. Each group chooses one point (symbol) in the I-Q plane.
@Bits per symbol
!constel | BPSK, QPSK and 16-QAM constellations. | 560
| Scheme | M | Bits per symbol
| BPSK | 2 | 1
| QPSK | 4 | 2
| 16-QAM | 16 | 4
| 64-QAM | 64 | 6
More points carry more bits, but they are closer together and need a better SNR.
A sharp pulse needs infinite bandwidth. The **raised-cosine** pulse limits the band and is zero at every other sampling instant, so neighbouring symbols do not interfere (no **ISI**). The roll-off α is from 0 to 1.
@Raised-cosine bandwidth
The **matched filter** is the pulse itself, reversed in time. It gives the greatest SNR at the sampling instant. It does the same as correlating with the pulse.
@Matched filter
@BPSK bit error rate
ex: a QAM link
A 16-QAM modem sends 2 Msymbol/s with α = 0.25. Find the bit rate and the bandwidth.
$ R_b&=\log_2(16)\times2=8\ \mathrm{Mbit/s}
$ B&=2(1+0.25)=2.5\ \mathrm{MHz}
ans: 8 Mbit/s in 2.5 MHz, which is 3.2 bit/s per Hz

# 12.5 OFDM
Instead of one fast stream, OFDM sends hundreds of slow ones side by side. An **IFFT** builds the signal and an **FFT** takes it apart. A copy of the end of each symbol, the **cyclic prefix**, is put in front, so that echoes shorter than the prefix do no harm. Wi-Fi, LTE and 5G all use it.
@OFDM subcarrier spacing
ex: Wi-Fi symbol
f_s = 20 MHz, N = 64 and a prefix of 16 samples. Find the spacing and the symbol time.
$ \Delta f&=\frac{20\times10^6}{64}=312.5\ \mathrm{kHz}
$ T_{sym}&=\frac{64+16}{20\times10^6}=4\ \mathrm{\mu s}
ans: 312.5 kHz and 4 μs

tip: Key ideas
- Echo = delay + add. It makes a comb filter.
- Kernel sum 1 keeps brightness; kernel sum 0 finds edges.
- More bits per symbol need a better SNR.
- Matched filter = correlation with the known pulse.

trap:
- Giving the delay in ms where D must be in samples.
- Mixing symbol rate and bit rate.
- Using \(E_b/N_0\) in dB inside the Q function. Change it to a ratio first.
- Forgetting the cyclic prefix in the symbol time.
""", r"""
An echo added to a signal gives a frequency response called a :: comb filter :: notch filter at one frequency :: low-pass filter :: all-pass filter :: Peaks and dips repeat evenly along the frequency axis.
A 3 × 3 kernel with every value equal to 1/9 :: blurs the image :: sharpens the image :: finds edges :: inverts the image :: Averaging the neighbours is a low-pass filter.
Which filter removes salt-and-pepper noise best? :: Median filter :: Box blur :: Sobel filter :: Sharpening filter :: The median ignores isolated extreme values and keeps edges.
The numbers of an edge-detection kernel add up to :: 0 :: 1 :: 9 :: 255 :: A flat area then gives zero output.
How many bits does one 64-QAM symbol carry? :: 6 :: 64 :: 8 :: 4 :: \(\log_2 64=6\).
The cyclic prefix in OFDM protects against :: multipath echoes :: thermal noise :: quantization error :: carrier leakage :: Echoes shorter than the prefix fall inside it.
A matched filter has an impulse response that is :: the pulse reversed in time :: the pulse delayed by one symbol :: a constant :: the derivative of the pulse :: It gives the greatest SNR at the sampling instant.
Which block builds an OFDM signal in the transmitter? :: IFFT :: FFT :: ADC :: Matched filter :: It adds all the subcarriers in one step.
With 100% modulation, what fraction of AM power carries the message? :: One third :: One half :: Two thirds :: All of it :: \(\eta=\mu^2/(2+\mu^2)=1/3\).
Speech is processed in frames of about 20 to 30 ms because :: the voice is nearly steady over that time :: the ear cannot hear shorter sounds :: the FFT needs exactly 20 ms :: microphones respond that slowly :: Longer frames would mix different sounds.
A raised-cosine pulse is used to :: avoid intersymbol interference in a limited band :: increase the carrier power :: remove the need for a carrier :: encrypt the data :: It is zero at the sampling instants of all other symbols.
Pre-emphasis of speech :: strengthens the high frequencies :: strengthens the low frequencies :: removes the pitch :: lowers the sampling rate :: \(x[n]-0.95x[n-1]\) is a high-pass filter.
Histogram equalization improves an image that has :: low contrast :: too many edges :: salt-and-pepper noise :: motion blur :: It spreads crowded gray levels over the full range.
""")

@c.t(12)
def ech(r):
    fs, t, a = r.choice([8, 16, 22.05, 44.1, 48]), r.choice([20, 50, 100, 150, 200, 250, 400]), r.choice([.3, .4, .5, .6, .7, .8]); k = r.choice([0, 1, 2]); v = [fs * t, 20 * math.log10((1 + a) / (1 - a)), 1000 / t][k]
    return N(r"\(y[n]=x[n]+‹a›x[n-D]\) adds an echo after \(‹t›\) ms at \(f_s=‹fs›\) kHz. Find ‹['D in samples','the ratio of its largest to its smallest gain','the spacing between its gain peaks'][k]›.", v, [[t, fs * t / 2, fs * t * 2, fs * 1000 / t], [20 * math.log10(1 + a), 20 * math.log10(1 / a), 10 * math.log10((1 + a) / (1 - a)), v + 6], [500 / t, 2000 / t, t, fs * 1000 / t]][k], ["samples", "dB", "Hz"][k], [r"\(D=(‹t›\times10^{-3})(‹fs›\times10^3)=\)‹ANS›.", r"\(20\log_{10}\frac{1+‹a›}{1-‹a›}=\)‹ANS›.", r"\(\frac{f_s}{D}=\frac{1}{t_{delay}}=\frac{1}{‹t/1000›}=\)‹ANS›."][k], 5)
@c.t(12)
def pit(r):
    fs = r.choice([8, 10, 16, 44.1]); k = round(fs * 1000 / r.randint(85, 340)); v = fs * 1000 / k
    return N(r"The autocorrelation of a vowel recorded at \(‹fs›\) kHz has its first strong peak at lag ‹k›. Find the pitch of the voice.", v, [v / 2, 2 * v, k, fs * k / 10, v * math.pi], "Hz", r"The lag is one period. \(f_0=\frac{f_s}{k}=\frac{‹fs*1000›}{‹k›}=\)‹ANS›.")
@c.t(12)
def sob(r):
    g = [[r.choice([10, 20, 50, 80, 100, 150, 200]) for _ in range(3)] for _ in range(3)]; gx = -g[0][0] + g[0][2] - 2 * g[1][0] + 2 * g[1][2] - g[2][0] + g[2][2]; gy = -g[0][0] - 2 * g[0][1] - g[0][2] + g[2][0] + 2 * g[2][1] + g[2][2]
    if gx == 0 or gy == 0 or gx == gy: return sob(r)
    M_ = r"\begin{bmatrix}" + r"\\".join("&".join(map(str, q)) for q in g) + r"\end{bmatrix}"; w = r.random() < .5; v = gx if w else math.hypot(gx, gy)
    return N(r"A patch of an image is \(‹M_›\). Find ‹'the Sobel value \\(G_x\\) (right column minus left column)' if w else 'the Sobel edge strength'›.", v, [gy, -gx, gx / 2, g[0][2] + g[1][2] + g[2][2] - g[0][0] - g[1][0] - g[2][0], gx * 2] if w else [abs(gx) + abs(gy), abs(gx), abs(gy), v / 2], "", r"\(G_x=(‹g[0][2]›+2(‹g[1][2]›)+‹g[2][2]›)-(‹g[0][0]›+2(‹g[1][0]›)+‹g[2][0]›)=‹gx›\). " + (r"The value is ‹ANS›." if w else r"\(G_y=‹gy›\). \(\sqrt{G_x^2+G_y^2}=\)‹ANS›."))
@c.t(12)
def blur(r):
    g = [r.randint(0, 25) * 10 for _ in range(9)]; g[4] = r.choice([0, 255]); w = r.random() < .5; s = sorted(g); v = s[4] if w else sum(g) / 9; t = ", ".join(map(str, g))
    if v == 0: return blur(r)
    return N(r"The nine pixels under a 3 × 3 window are ‹t› (the fifth is the centre). Find the output of a ‹'median filter' if w else 'box blur'›.", v, [sum(g) / 9 if w else s[4], g[4], (s[0] + s[8]) / 2, sum(g) / 8, v * 1.2], "", (r"Sort the values: ‹', '.join(map(str,s))›. The middle one is ‹ANS›." if w else r"\(\frac{‹sum(g)›}{9}=\)‹ANS›."))
@c.t(12)
def hist(r):
    n = r.choice([1000, 2000, 4096, 10000]); c_ = r.choice([.1, .25, .35, .4, .55, .6, .72, .8, .9]); L_ = r.choice([8, 16, 64, 256]); v = round((L_ - 1) * c_ + 1e-9)
    return N(r"In a ‹n›-pixel image with ‹L_› gray levels, ‹round(n*c_)› pixels are at or below level \(r_k\). Which new level does histogram equalization give it?", v, [round(L_ * (1 - c_)), round((L_ - 1) * c_ / 2), L_ - 1, round((L_ - 1) * c_) + max(2, L_ // 10), round((L_ - 1) * c_ * 1.3)], "", r"\(\text{CDF}=\frac{‹round(n*c_)›}{‹n›}=‹c_›\). \(s_k=\text{round}[(‹L_›-1)(‹c_›)]=\text{round}(‹(L_-1)*c_›)=\)‹ANS›.")
@c.t(12)
def amp(r):
    P, m = r.choice([1, 5, 10, 25, 50]), r.choice([.3, .4, .5, .6, .7, .8, .9, 1]); w = r.random() < .5; v = P * (1 + m * m / 2) if w else 100 * m * m / (2 + m * m)
    return N(r"An AM transmitter has a carrier power of \(‹P›\) kW and \(\mu=‹m›\). Find its ‹'total power' if w else 'efficiency'›.", v, [P * (1 + m * m), P * (1 + m / 2), P * m * m / 2, P * (1 + m)] if w else [100 * m * m / 2, 100 * m / (2 + m), 100 * m * m, 100 - v], "kW" if w else r"\%", r"\(P_t=P_c\left(1+\frac{\mu^2}{2}\right)=‹P›\left(1+\frac{‹m*m›}{2}\right)=\)‹ANS›." if w else r"\(\eta=\frac{\mu^2}{2+\mu^2}=\frac{‹m*m›}{‹2+m*m›}=\)‹ANS›.")
@c.t(12)
def cars(r):
    d, f = r.choice([2.5, 5, 25, 50, 75]), r.choice([3, 3.4, 5, 10, 15]); v = 2 * (d + f)
    return N(r"An FM signal has a peak deviation of \(‹d›\) kHz and a highest message frequency of \(‹f›\) kHz. Estimate its bandwidth.", v, [2 * d, 2 * f, d + f, 2 * d * f / 5 if abs(2 * d * f / 5 - v) > .05 * v else 3 * v], "kHz", r"Carson's rule. \(B=2(\Delta f+f_m)=2(‹d›+‹f›)=\)‹ANS›.")
@c.t(12)
def qam(r):
    M, Rs, a = r.choice([2, 4, 8, 16, 64, 256]), r.choice([.5, 1, 2, 5, 10, 20]), r.choice([.2, .22, .25, .35, .5]); k = int(math.log2(M)); w = r.choice([0, 1, 2]); n = {2: "BPSK", 4: "QPSK", 8: "8-PSK"}.get(M, f"{M}-QAM"); v = [k * Rs, Rs * (1 + a), k / (1 + a)][w]
    return N(r"A ‹n› link sends \(‹Rs›\) Msymbol/s with roll-off \(‹a›\). Find its ‹['bit rate','bandwidth','spectral efficiency'][w]›.", v, [[M * Rs if M > 2 else 3 * v, Rs / k if k > 1 else Rs / 2, Rs * (1 + a), 2 * v], [Rs * (1 + a) * k if k > 1 else 2 * v, Rs * (1 + a) / 2, Rs, 2 * v], [k, k * (1 + a), M / (1 + a) if M > 2 else 3 * v, v / 2]][w], ["Mbit/s", "MHz", "bit/s/Hz"][w], [r"The bits per symbol: \(k=\log_2(‹M›)=‹k›\). \(R_b=‹k›(‹Rs›)=\)‹ANS›.", r"\(B=R_s(1+\alpha)=‹Rs›(1+‹a›)=\)‹ANS›.", r"\(k=\log_2(‹M›)=‹k›\). \(\frac{R_b}{B}=\frac{k}{1+\alpha}=\frac{‹k›}{‹1+a›}=\)‹ANS›."][w])
@c.t(12)
def ofdm(r):
    fs, n, cp = r.choice([(20, 64, 16), (20, 64, 8), (30.72, 2048, 144), (30.72, 2048, 160), (15.36, 1024, 72), (40, 128, 32), (8, 256, 64), (10, 1024, 128)]); w = r.choice([0, 1, 2]); v = [fs * 1e3 / n, (n + cp) / fs, 100 * cp / (n + cp)][w]
    return N(r"An OFDM system has \(f_s=‹fs›\) MHz, \(N=‹n›\) and a cyclic prefix of ‹cp› samples. Find ‹['the subcarrier spacing','the total symbol time','the share of time used by the prefix'][w]›.", v, [[v / 2, 2 * v, fs * 1e3 / (n + cp) if cp / n > .05 else 3 * v, v * 10], [n / fs if cp / n > .05 else v / 3, cp / fs, v / 2, 2 * v], [100 * cp / n if cp / n > .05 else 3 * v, 100 - v, v / 2, 2 * v]][w], ["kHz", r"\mu s", r"\%"][w], [r"\(\Delta f=\frac{‹fs›\times10^6}{‹n›}=\)‹ANS›.", r"\(T=\frac{‹n›+‹cp›}{‹fs›\times10^6}=\)‹ANS›.", r"\(\frac{‹cp›}{‹n›+‹cp›}=\)‹ANS›."][w])
@c.t(12)
def ber(r):
    k, q = r.choice(list({1: .1587, 1.5: .0668, 2: .0228, 2.5: .0062, 3: .00135}.items())); e = k * k / 2; d = 10 * math.log10(e)
    return N(r"BPSK is received with \(E_b/N_0=‹d›\) dB. Use the Q table to find the bit error rate.", q, [2 * q, q / 2, 10 * q if q < .05 else q / 3, q * q], "", r"As a ratio, \(10^{‹d/10›}=‹e›\). \(P_b=Q(\sqrt{2(‹e›)})=Q(‹k›)=\)‹ANS›.")

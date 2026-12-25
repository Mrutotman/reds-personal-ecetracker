from authoring import *
import cmath
c = Course("sssp", "ECEN 302", "Signals, Spectra & Signal Processing",
           "PUP lecture notes, Signals, Spectra and Signal Processing; Oppenheim & Willsky, Signals and Systems, 2nd ed.",
           "Signals and systems, Fourier analysis, sampling, convolution, correlation, the z-transform, DFT and FFT, FIR and IIR filters, random signals and DSP applications.", 302, "SP")
def seq(x, o=None): return r"\{" + ",\\ ".join((r"\underset{\uparrow}{" + sci(v) + "}") if i == o else sci(v) for i, v in enumerate(x)) + r"\}"
def conv(a, b):
    y = [0] * (len(a) + len(b) - 1)
    for i, p in enumerate(a):
        for j, q in enumerate(b): y[i + j] += p * q
    return y
def dft(x): n = len(x); return [sum(v * cmath.exp(-2j * math.pi * k * i / n) for i, v in enumerate(x)) for k in range(n)]
def cl(z): return complex(round(z.real, 9) + 0.0, round(z.imag, 9) + 0.0)
def cs(z): return sci(cl(complex(z)))
def zp(c_):
    """Polynomial in z^-1 from [c0, c1, …]."""
    s = ""
    for k, v in enumerate(c_):
        if abs(v) < 1e-12: continue
        t = sci(abs(v)); t = "" if t == "1" and k else t
        s += ("-" if v < 0 else "+" if s else "") + t + ("" if k == 0 else f"z^{{-{k}}}")
    return s or "0"
def L(s): return r"\(" + s + r"\)"
def ri(r, a, b, z=False):
    while True:
        v = r.randint(a, b)
        if v or z: return v
def erfcQ(x): return .5 * math.erfc(x / math.sqrt(2))

from authoring import *
import cmath
c = Course("comm4", "ECEN 304", "Communications 4: Transmission Media and Antennas",
           "Tomasi, Advanced Electronic Communications Systems, 6th ed.; Frenzel, Principles of Electronic Communication Systems, 4th ed.",
           "Transmission lines, reflections and matching, the Smith chart, wave propagation, link budgets, antennas, waveguides and optical fiber.", 304, "TA")
C0, KB, E0 = 3e8, 1.38e-23, 8.854e-12
def L(s): return r"\(" + s + r"\)"
def db(x): return 10 * math.log10(x)
def undb(x): return 10 ** (x / 10)
def rad(x): return math.radians(x)
def om(z): return r"\(" + sci(z) + r"\ \Omega\)"
def zl(z0, zr, deg):
    """Input impedance of a lossless line of electrical length deg."""
    t = math.tan(rad(deg)) if abs(math.cos(rad(deg))) > 1e-9 else 1e15
    return z0 * (zr + 1j * z0 * t) / (z0 + 1j * zr * t)
def gam(zr, z0): return (zr - z0) / (zr + z0)
def swr(g): return (1 + abs(g)) / (1 - abs(g))
def pathl(f, d): return 92.4 + 20 * math.log10(f) + 20 * math.log10(d)
def clean(z): return complex(0 if abs(z.real) < 1e-9 * max(1, abs(z)) else z.real, 0 if abs(z.imag) < 1e-9 * max(1, abs(z)) else z.imag)
ENV.update(math=math, db=db, undb=undb, pathl=pathl, asin=math.asin)

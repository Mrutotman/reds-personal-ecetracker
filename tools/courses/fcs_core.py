from authoring import *
import cmath
import numpy as np
c = Course("fcs", "ECEN 305", "Feedback and Control Systems",
           "Nise, Control Systems Engineering, 6th ed.",
           "Modeling, block diagrams, signal-flow graphs, time response, stability, steady-state error, root locus, frequency response, state space and PID control.", 305, "FC")
def L(s): return r"\(" + s + r"\)"
def tf(n, d): return r"\frac{" + (poly(n) if not isinstance(n, str) else n) + "}{" + (poly(d) if not isinstance(d, str) else d) + "}"
def fac(*p):
    """Product of factors from the pole (or zero) values: 0 → s, -3 → (s+3)."""
    s = "s" * (sum(1 for x in p if x == 0) == 1) + (f"s^{sum(1 for x in p if x == 0)}" if sum(1 for x in p if x == 0) > 1 else "")
    for x in p:
        if x: s += f"(s{'+' if x < 0 else '-'}{sci(abs(x))})"
    return s or "1"
def ri(r, a, b, z=False):
    while True:
        v = r.randint(a, b)
        if v or z: return v
def dg(x): return math.degrees(x)
def pol(z, n=4): return f"{sci(abs(z), n)}\\angle{sci(math.degrees(cmath.phase(z)), n)}^\\circ"
def zeta_os(o): l = math.log(o / 100); return -l / math.sqrt(math.pi ** 2 + l * l)
def os_z(z): return 100 * math.exp(-math.pi * z / math.sqrt(1 - z * z))
def rhp(p): return sum(1 for x in np.roots(p) if x.real > 1e-7)
def mat(m): return r"\begin{bmatrix}" + r"\\".join("&".join(sci(float(v)) for v in row) for row in m) + r"\end{bmatrix}"

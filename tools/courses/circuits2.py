r"""Build content/circuits2/course.js — Circuits 2 (ELEN 014). Same layout as circuits1.py.
  python3 tools/courses/circuits2.py
"""
import cmath, math, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import Bank, eng, num, sig, pol, rect, write_course
from circuits2_lessons import M
from circuits2_concepts import C
import circuits2_figs

FIG = lambda name, w=300: f'<div class="fig"><img src="content/circuits2/fig/{name}.svg" alt="circuit" style="max-width:{w}px"></div>'
D = math.degrees
P = lambda r, deg: cmath.rect(r, math.radians(deg))
def par(a, b): return a * b / (a + b)
def Ohm(x): return eng(x, "\\Omega")
def V(x): return eng(x, "V")
def A(x): return eng(x, "A")
def W(x): return eng(x, "W")
def pz(z):   # complex value safe to put in front of a variable: (2-j3), (-j5), 4
    t = rect(z)[2:-2]
    return t if t.startswith("(") or "j" not in t and not t.startswith("-") else f"({t})"
deg = lambda x: f"\\({sig(x)}^\\circ\\)"

T = {n: [] for n in range(1, 11)}
def tpl(n):
    def deco(f): T[n].append(f); return f
    return deco
# Each template returns ("num", q, right, wrong, unit, sol) or ("fmt", q, right, wrong, fmtfunc, sol)


# ─────────── M1 sinusoids ───────────
@tpl(1)
def t_rms(r):
    vm = r.choice([10, 50, 100, 155.6, 170, 311, 325]); v = vm / math.sqrt(2)
    return ("num", f"The rms value of \\(v={sig(vm)}\\sin(377t)\\) V is", v, [vm * 2 / math.pi, vm / 2, vm], "V", f"\\(V_m/\\sqrt2=\\)<span class='ans'>{V(v)}</span>.")

@tpl(1)
def t_avg(r):
    vm = r.choice([10, 20, 100, 170, 311]); v = 2 * vm / math.pi
    return ("num", f"The half-cycle average of a sine wave with peak {V(vm)} is", v, [vm / math.sqrt(2), vm / math.pi, vm / 2], "V", f"\\(2V_m/\\pi=\\)<span class='ans'>{V(v)}</span>.")

@tpl(1)
def t_freq(r):
    w = r.choice([314.16, 377, 628.3, 1000, 2513, 6283]); f = w / (2 * math.pi)
    return ("num", f"\\(i=5\\sin({sig(w)}t+20^\\circ)\\) A has a frequency of", f, [w, 1 / f, w / math.pi], "Hz", f"\\(f=\\omega/2\\pi=\\)<span class='ans'>{eng(f, 'Hz')}</span>.")

@tpl(1)
def t_phase(r):
    a, b = r.choice([10, 20, 30, 45, 60]), r.choice([-15, -30, 10, 25])
    diff = (a + 90) - b      # cos(wt+a) = sin(wt+a+90)
    while diff > 180: diff -= 360
    return ("num", f"By how many degrees does \\(v_1=5\\cos(\\omega t+{a}^\\circ)\\) lead \\(v_2=8\\sin(\\omega t{b:+d}^\\circ)\\)?", diff, [a - b, a - b - 90, diff - 180 if diff > 0 else diff + 180], None,
            f"\\(\\cos(\\omega t+{a}^\\circ)=\\sin(\\omega t+{a + 90}^\\circ)\\); lead \\(={a + 90}-({b})=\\)<span class='ans'>{sig(diff)}°</span>.")

@tpl(1)
def t_sum(r):
    a1, p1, a2, p2 = r.choice([5, 10, 12, 20]), r.choice([0, 30, 45, 60]), r.choice([8, 10, 15, 25]), r.choice([-30, -45, -60, 90])
    z = P(a1, p1) + P(a2, p2)
    return ("fmt", f"Express \\(v_1+v_2\\) as one phasor (amplitude), where \\(v_1={a1}\\sin(\\omega t+{p1}^\\circ)\\) and \\(v_2={a2}\\sin(\\omega t{p2:+d}^\\circ)\\).",
            z, [complex(a1 + a2, 0) * cmath.exp(1j * math.radians((p1 + p2) / 2)), P(abs(z), -D(cmath.phase(z))), P(a1 + a2, D(cmath.phase(z)))], lambda x: pol(x),
            f"\\({a1}\\angle{p1}^\\circ+{a2}\\angle{p2}^\\circ={rect(z)[2:-2]}=\\)<span class='ans'>{pol(z)}</span>.")

@tpl(1)
def t_inst(r):
    vm, f, ph, t = r.choice([10, 100, 170]), r.choice([50, 60]), r.choice([0, 30, -45]), r.choice([1, 2, 3.5, 5]) * 1e-3
    v = vm * math.sin(2 * math.pi * f * t + math.radians(ph))
    return ("num", f"\\(v={vm}\\sin(2\\pi({f})t{ph:+d}^\\circ)\\) V. Its value at \\(t={sig(t * 1e3)}\\,\\mathrm{{ms}}\\) is", v,
            [vm * math.sin(math.radians(2 * math.pi * f * t) + math.radians(ph)), vm * math.cos(2 * math.pi * f * t + math.radians(ph)), -v if abs(v) > 0.05 else vm / 2], "V",
            f"Angle \\(={sig(360 * f * t + ph)}^\\circ\\) (radian argument converted); \\(v=\\)<span class='ans'>{V(v)}</span>. Use radians for \\(\\omega t\\) or convert all to degrees.")


# ─────────── M2 impedance ───────────
@tpl(2)
def t_xl(r):
    L, f = r.choice([10e-3, 50e-3, 0.1, 0.25, 0.5]), r.choice([50, 60, 400, 1000]); x = 2 * math.pi * f * L
    return ("num", f"The reactance of a {eng(L, 'H')} inductor at {f} Hz is", x, [f * L, 1 / x, x / (2 * math.pi)], "\\Omega", f"\\(X_L=2\\pi fL=\\)<span class='ans'>{Ohm(x)}</span>.")

@tpl(2)
def t_xc(r):
    c, f = r.choice([1, 4.7, 10, 47, 100]) * 1e-6, r.choice([50, 60, 400, 1000]); x = 1 / (2 * math.pi * f * c)
    return ("num", f"The reactance of a {eng(c, 'F')} capacitor at {f} Hz is", x, [2 * math.pi * f * c * 1e6, 1 / (f * c), x * 2 * math.pi], "\\Omega", f"\\(X_C=1/(2\\pi fC)=\\)<span class='ans'>{Ohm(x)}</span>.")

def rlc(r):
    R_, L, c, f = r.choice([10, 20, 30, 40, 50]), r.choice([0.05, 0.1, 0.2]), r.choice([47, 100, 220]) * 1e-6, r.choice([50, 60])
    xl, xc = 2 * math.pi * f * L, 1 / (2 * math.pi * f * c); z = complex(R_, xl - xc)
    g = f"A series circuit has \\(R={R_}\\,\\Omega\\), \\(L={sig(L)}\\,\\mathrm H\\), \\(C={sig(c * 1e6)}\\,\\mu\\mathrm F\\) at {f} Hz." + FIG("series_rlc", 280)
    s = f"\\(X_L={sig(xl)}\\), \\(X_C={sig(xc)}\\,\\Omega\\); \\(Z={rect(z)[2:-2]}={pol(z)[2:-2]}\\,\\Omega\\)."
    return R_, xl, xc, z, g, s

@tpl(2)
def t_zmag(r):
    R_, xl, xc, z, g, s = rlc(r)
    return ("num", g + " The impedance magnitude is", abs(z), [R_ + xl + xc, math.hypot(R_, xl + xc), math.hypot(R_, xl)], "\\Omega", s + f" <span class='ans'>{Ohm(abs(z))}</span>")

@tpl(2)
def t_zang(r):
    R_, xl, xc, z, g, s = rlc(r); a = D(cmath.phase(z))
    return ("num", g + " The impedance angle (degrees) is", a, [-a, D(math.atan2(xl + xc, R_)), D(math.atan2(R_, xl - xc))], None, s + f" Angle <span class='ans'>{sig(a)}°</span> ({'inductive' if a > 0 else 'capacitive'}).")

@tpl(2)
def t_i(r):
    R_, xl, xc, z, g, s = rlc(r); vs = r.choice([120, 220, 230]); i = vs / abs(z)
    return ("num", g + f" With {V(vs)} applied, the current magnitude is", i, [vs / R_, vs / (R_ + xl + xc), vs / abs(complex(R_, xl + xc))], "A", s + f" \\(I=V/|Z|=\\)<span class='ans'>{A(i)}</span>.")

@tpl(2)
def t_pf(r):
    R_, xl, xc, z, g, s = rlc(r); pf = R_ / abs(z)
    return ("num", g + " The power factor is", pf, [abs(z.imag) / abs(z), math.cos(math.atan2(xl, R_)), R_ / (R_ + abs(z.imag))], None,
            s + f" pf \\(=R/|Z|=\\)<span class='ans'>{sig(pf)}</span> {'lagging' if z.imag > 0 else 'leading'}.")

@tpl(2)
def t_adm(r):
    R_, X = r.choice([3, 6, 8, 12, 20]), r.choice([4, -4, 8, -6, 16]); y = 1 / complex(R_, X)
    return ("fmt", f"The admittance of \\(Z={rect(complex(R_, X))[2:-2]}\\,\\Omega\\) is", y, [complex(1 / R_, 1 / X), complex(1 / R_, -1 / X), y.conjugate()], lambda x: rect(x, "S"),
            f"\\(Y=\\dfrac{{1}}{{Z}}=\\dfrac{{R-jX}}{{R^2+X^2}}=\\)<span class='ans'>{rect(y, 'S')}</span>. Note \\(G\\ne1/R\\).")

@tpl(2)
def t_par_z(r):
    R_, xl = r.choice([10, 20, 30]), r.choice([10, 20, 40]); z = par(complex(R_, 0), complex(0, xl))
    return ("fmt", f"A {Ohm(R_)} resistor is in parallel with an inductive reactance of {Ohm(xl)}. The equivalent impedance is", z, [complex(R_, xl), complex(R_ / 2, xl / 2), z.conjugate()], lambda x: pol(x, "\\Omega"),
            f"\\(Z=\\dfrac{{(R)(jX)}}{{R+jX}}=\\)<span class='ans'>{pol(z, '\\Omega')}</span>.")


# ─────────── M3 AC mesh / nodal ───────────
def acmesh(r):
    v1 = P(r.choice([10, 20, 50]), 0); v2 = P(r.choice([5, 10, 20]), r.choice([0, 30, -30, 90]))
    z1, z2, z3 = complex(r.choice([2, 4, 5]), r.choice([2, 3, -2])), complex(r.choice([3, 4, 6]), r.choice([-4, 4, 5])), complex(r.choice([2, 5, 10]), r.choice([0, -5, 5]))
    a, b, d = z1 + z3, -z3, z2 + z3; det = a * d - b * b
    i1 = (v1 * d - b * (-v2)) / det; i2 = (a * (-v2) - b * v1) / det
    g = (f"In the circuit, \\(V_1={pol(v1)[2:-2]}\\,\\mathrm V\\), \\(V_2={pol(v2)[2:-2]}\\,\\mathrm V\\), \\(Z_1={rect(z1)[2:-2]}\\), "
         f"\\(Z_2={rect(z2)[2:-2]}\\), \\(Z_3={rect(z3)[2:-2]}\\,\\Omega\\)." + FIG("ac_mesh", 330))
    s = f"Mesh: \\({pz(a)}I_1-{pz(z3)}I_2=V_1\\), \\(-{pz(z3)}I_1+{pz(d)}I_2=-V_2\\). \\(I_1={pol(i1)[2:-2]}\\), \\(I_2={pol(i2)[2:-2]}\\,\\mathrm A\\)."
    return v1, v2, z1, z2, z3, i1, i2, g, s

@tpl(3)
def t_am_i1(r):
    v1, v2, z1, z2, z3, i1, i2, g, s = acmesh(r)
    return ("fmt", g + " Mesh current \\(I_1\\) is", i1, [i1 - i2, i2, v1 / (z1 + z3)], lambda x: pol(x, "A"), s + f" Answer <span class='ans'>{pol(i1, 'A')}</span>.")

@tpl(3)
def t_am_z3(r):
    v1, v2, z1, z2, z3, i1, i2, g, s = acmesh(r); x = i1 - i2
    return ("fmt", g + " The current down through \\(Z_3\\) is", x, [i1 + i2, i1, x.conjugate() if abs(x.imag) > 1e-6 else -x], lambda x: pol(x, "A"), s + f" \\(I_1-I_2=\\)<span class='ans'>{pol(x, 'A')}</span>.")

@tpl(3)
def t_am_vz3(r):
    v1, v2, z1, z2, z3, i1, i2, g, s = acmesh(r); v = (i1 - i2) * z3
    return ("fmt", g + " The voltage across \\(Z_3\\) (top +) is", v, [i1 * z3, (i1 + i2) * z3, v1 - v2], lambda x: pol(x, "V"), s + f" \\(V=Z_3(I_1-I_2)=\\)<span class='ans'>{pol(v, 'V')}</span>.")

@tpl(3)
def t_ndiv(r):
    vs = r.choice([10, 20, 50, 100]); z1 = complex(r.choice([2, 4, 10]), r.choice([0, 3])); z3 = complex(0, r.choice([-2, -4, -10, 5]))
    v = vs * z3 / (z1 + z3)
    return ("fmt", f"A {pol(vs, 'V')} source drives \\(Z_1={rect(z1)[2:-2]}\\,\\Omega\\) in series with \\(Z_2={rect(z3)[2:-2]}\\,\\Omega\\). The voltage across \\(Z_2\\) is", v,
            [vs * abs(z3) / (abs(z1) + abs(z3)), vs * z1 / (z1 + z3), v.conjugate()], lambda x: pol(x, "V"),
            f"\\(V_2=V_s\\dfrac{{Z_2}}{{Z_1+Z_2}}=\\)<span class='ans'>{pol(v, 'V')}</span>. Magnitudes do not divide like resistors.")

@tpl(3)
def t_nmill(r):
    v1, v2 = P(r.choice([10, 20]), 0), P(r.choice([10, 20]), r.choice([90, -90, 45]))
    z1, z2, z3 = complex(r.choice([2, 5]), 0), complex(0, r.choice([4, 5])), complex(0, r.choice([-4, -5, -10]))
    va = (v1 / z1 + v2 / z2) / (1 / z1 + 1 / z2 + 1 / z3)
    return ("fmt", f"Node A: \\(V_1={pol(v1)[2:-2]}\\,\\mathrm V\\) through \\(Z_1={rect(z1)[2:-2]}\\), \\(V_2={pol(v2)[2:-2]}\\,\\mathrm V\\) through \\(Z_2={rect(z2)[2:-2]}\\), and \\(Z_3={rect(z3)[2:-2]}\\,\\Omega\\) to ground. Find \\(V_A\\).",
            va, [(v1 + v2) / 2, (v1 / z1 + v2 / z2) / (1 / z1 + 1 / z2), va.conjugate()], lambda x: pol(x, "V"),
            f"\\(V_A=\\dfrac{{V_1/Z_1+V_2/Z_2}}{{1/Z_1+1/Z_2+1/Z_3}}=\\)<span class='ans'>{pol(va, 'V')}</span>.")


# ─────────── M4 AC theorems ───────────
def acth(r):
    vs = P(r.choice([10, 20, 50, 100]), r.choice([0, 30]))
    z1, z2 = complex(r.choice([2, 3, 4, 6]), r.choice([2, 4, 8])), complex(r.choice([0, 0, 5]), r.choice([-5, -10, -8]))
    vth = vs * z2 / (z1 + z2); zth = par(z1, z2)
    g = f"\\(V_s={pol(vs)[2:-2]}\\,\\mathrm V\\) (rms), \\(Z_1={rect(z1)[2:-2]}\\), \\(Z_2={rect(z2)[2:-2]}\\,\\Omega\\)." + FIG("ac_thev", 300)
    return vs, z1, z2, vth, zth, g

@tpl(4)
def t_avth(r):
    vs, z1, z2, vth, zth, g = acth(r)
    return ("fmt", g + " The Thevenin voltage at a–b is", vth, [vs * z1 / (z1 + z2), vs * abs(z2) / (abs(z1) + abs(z2)), vth.conjugate()], lambda x: pol(x, "V"),
            f"\\(V_{{Th}}=V_s\\dfrac{{Z_2}}{{Z_1+Z_2}}=\\)<span class='ans'>{pol(vth, 'V')}</span>.")

@tpl(4)
def t_azth(r):
    vs, z1, z2, vth, zth, g = acth(r)
    return ("fmt", g + " The Thevenin impedance at a–b is", zth, [z1 + z2, zth.conjugate(), z1], lambda x: rect(x, "\\Omega"),
            f"\\(Z_{{Th}}=Z_1\\parallel Z_2=\\)<span class='ans'>{rect(zth, '\\Omega')}</span>.")

@tpl(4)
def t_azl(r):
    vs, z1, z2, vth, zth, g = acth(r)
    return ("fmt", g + " The load impedance for maximum average power is", zth.conjugate(), [zth, complex(abs(zth), 0), -zth], lambda x: rect(x, "\\Omega"),
            f"\\(Z_L=Z_{{Th}}^*=\\)<span class='ans'>{rect(zth.conjugate(), '\\Omega')}</span>.")

@tpl(4)
def t_apmax(r):
    vs, z1, z2, vth, zth, g = acth(r)
    if zth.real < 0.05: return t_apmax(r)
    p = abs(vth) ** 2 / (4 * zth.real)
    return ("num", g + " The maximum average power the load can receive is", p, [abs(vth) ** 2 / (4 * abs(zth)), abs(vth) ** 2 / zth.real, abs(vs) ** 2 / (4 * zth.real)], "W",
            f"\\(P_{{max}}=\\dfrac{{|V_{{Th}}|^2}}{{4R_{{Th}}}}=\\dfrac{{{sig(abs(vth))}^2}}{{4({sig(zth.real)})}}=\\)<span class='ans'>{W(p)}</span>.")

@tpl(4)
def t_arl(r):
    zt = complex(r.choice([3, 4, 6, 8, 12]), r.choice([4, 3, 8, 5]))
    return ("num", f"A source has \\(Z_{{Th}}={rect(zt)[2:-2]}\\,\\Omega\\). If the load must be a pure resistor, the best value is", abs(zt), [zt.real, zt.imag, zt.real + zt.imag], "\\Omega",
            f"\\(R_L=|Z_{{Th}}|=\\)<span class='ans'>{Ohm(abs(zt))}</span>.")

@tpl(4)
def t_ain(r):
    vs, z1, z2, vth, zth, g = acth(r); i = vth / zth
    return ("fmt", g + " The Norton current at a–b is", i, [vs / z1 * -1, vth / z2, i.conjugate()], lambda x: pol(x, "A"),
            f"\\(I_N=V_{{Th}}/Z_{{Th}}=V_s/Z_1=\\)<span class='ans'>{pol(i, 'A')}</span>.")


# ─────────── M5 AC power ───────────
@tpl(5)
def t_p(r):
    v, i, th = r.choice([120, 220, 230, 240]), r.choice([2, 5, 8, 10, 15]), r.choice([20, 30, 36.87, 45, 60])
    p = v * i * math.cos(math.radians(th))
    return ("num", f"A load draws {A(i)} at {V(v)} with the current lagging by {th}°. The real power is", p, [v * i, v * i * math.sin(math.radians(th)), v * i * math.cos(th)], "W",
            f"\\(P=VI\\cos\\theta=\\)<span class='ans'>{W(p)}</span>.")

@tpl(5)
def t_q(r):
    v, i, th = r.choice([120, 220, 230]), r.choice([3, 5, 10]), r.choice([25, 30, 45, 53.13])
    q = v * i * math.sin(math.radians(th))
    return ("num", f"A load draws {A(i)} at {V(v)}, pf angle {th}° lagging. The reactive power is", q, [v * i * math.cos(math.radians(th)), v * i, -q], "var", f"\\(Q=VI\\sin\\theta=\\)<span class='ans'>{eng(q, 'var')}</span>.")

@tpl(5)
def t_s(r):
    vv, iv = P(r.choice([100, 120, 230]), r.choice([0, 10, 30])), P(r.choice([2, 4, 5]), r.choice([-20, -30, 15]))
    s = vv * iv.conjugate()
    return ("fmt", f"\\(\\mathbf V={pol(vv)[2:-2]}\\,\\mathrm V\\) and \\(\\mathbf I={pol(iv)[2:-2]}\\,\\mathrm A\\) (rms). The complex power \\(S\\) is", s, [vv * iv, s.conjugate(), complex(abs(s), 0)], lambda x: rect(x, "VA"),
            f"\\(S=\\mathbf V\\mathbf I^*=\\)<span class='ans'>{rect(s, 'VA')}</span> (P in W, Q in var).")

@tpl(5)
def t_pfc(r):
    p, pf1, pf2, v, f = r.choice([5, 10, 20, 50]) * 1e3, r.choice([0.6, 0.7, 0.75, 0.8]), r.choice([0.9, 0.95, 1.0]), r.choice([220, 230, 240, 440]), r.choice([60])
    qc = p * (math.tan(math.acos(pf1)) - math.tan(math.acos(pf2))); c = qc / (2 * math.pi * f * v * v)
    return ("num", f"A {eng(p, 'W')} load at {pf1} pf lagging on {V(v)}, {f} Hz is to be corrected to {pf2} lagging. The parallel capacitor needed is", c,
            [p * math.tan(math.acos(pf1)) / (2 * math.pi * f * v * v), qc / (f * v * v), qc / (2 * math.pi * f * v)], "F",
            f"\\(Q_C=P(\\tan\\theta_1-\\tan\\theta_2)={eng(qc, 'var')[2:-2]}\\); \\(C=\\dfrac{{Q_C}}{{\\omega V^2}}=\\)<span class='ans'>{eng(c, 'F')}</span>.")

@tpl(5)
def t_pf2(r):
    p1, pf1, p2, pf2 = r.choice([2, 4, 5, 10]) * 1e3, r.choice([0.6, 0.8]), r.choice([3, 6, 8]) * 1e3, r.choice([0.9, 1.0, 0.7])
    q = p1 * math.tan(math.acos(pf1)) + p2 * math.tan(math.acos(pf2)); pf = (p1 + p2) / math.hypot(p1 + p2, q)
    return ("num", f"Two parallel loads: {eng(p1, 'W')} at {pf1} pf lagging and {eng(p2, 'W')} at {pf2} pf lagging. The combined power factor is", pf, [(pf1 + pf2) / 2, (p1 * pf1 + p2 * pf2) / (p1 + p2), pf1 * pf2], None,
            f"\\(P={sig((p1 + p2) / 1e3)}\\,\\mathrm{{kW}}\\), \\(Q={sig(q / 1e3)}\\,\\mathrm{{kvar}}\\); pf \\(=P/\\sqrt{{P^2+Q^2}}=\\)<span class='ans'>{sig(pf)}</span>. Average of pf's is wrong.")

@tpl(5)
def t_i2r(r):
    i, R_, X = r.choice([2, 3, 5, 10]), r.choice([4, 6, 8, 10]), r.choice([3, 6, 8])
    return ("num", f"A current of {A(i)} rms flows in \\(Z={R_}+j{X}\\,\\Omega\\). The average power is", i * i * R_, [i * i * math.hypot(R_, X), i * i * X, i * i * (R_ + X)], "W",
            f"Only R absorbs average power: \\(P=I^2R=\\)<span class='ans'>{W(i * i * R_)}</span>.")


# ─────────── M6 resonance ───────────
@tpl(6)
def t_f0(r):
    L, c = r.choice([1e-3, 10e-3, 50e-3, 0.1]), r.choice([0.01, 0.1, 1, 10]) * 1e-6; f0 = 1 / (2 * math.pi * math.sqrt(L * c))
    return ("num", f"The resonant frequency of {eng(L, 'H')} and {eng(c, 'F')} is", f0, [1 / math.sqrt(L * c), 1 / (2 * math.pi * L * c), f0 * 2 * math.pi], "Hz",
            f"\\(f_0=\\dfrac{{1}}{{2\\pi\\sqrt{{LC}}}}=\\)<span class='ans'>{eng(f0, 'Hz')}</span>.")

@tpl(6)
def t_q(r):
    R_, L, c = r.choice([5, 10, 20, 50]), r.choice([1e-3, 10e-3, 0.1]), r.choice([0.01, 0.1, 1]) * 1e-6; q = math.sqrt(L / c) / R_
    return ("num", f"Series RLC: \\(R={R_}\\,\\Omega\\), \\(L=\\){eng(L, 'H')}, \\(C=\\){eng(c, 'F')}. The quality factor Q is", q, [R_ * math.sqrt(c / L), math.sqrt(L / c), q * q], None,
            f"\\(Q=\\dfrac1R\\sqrt{{\\dfrac LC}}=\\)<span class='ans'>{sig(q)}</span>.")

@tpl(6)
def t_bw(r):
    R_, L = r.choice([5, 10, 20, 50, 100]), r.choice([1e-3, 5e-3, 10e-3, 0.1]); bw = R_ / (2 * math.pi * L)
    return ("num", f"A series RLC circuit has \\(R={R_}\\,\\Omega\\) and \\(L=\\){eng(L, 'H')}. Its bandwidth is", bw, [R_ / L, 2 * math.pi * L / R_, bw / 2], "Hz",
            f"\\(BW=\\dfrac{{R}}{{2\\pi L}}=\\)<span class='ans'>{eng(bw, 'Hz')}</span>.")

@tpl(6)
def t_vc(r):
    R_, L, c, vs = r.choice([5, 10, 20]), r.choice([10e-3, 50e-3, 0.1]), r.choice([0.1, 1]) * 1e-6, r.choice([1, 2, 5, 10]); q = math.sqrt(L / c) / R_
    return ("num", f"Series RLC at resonance: \\(R={R_}\\,\\Omega\\), \\(L=\\){eng(L, 'H')}, \\(C=\\){eng(c, 'F')}, source {V(vs)}. The capacitor voltage is", q * vs, [vs, vs / q, q * vs / 2], "V",
            f"\\(V_C=QV_s\\), \\(Q={sig(q)}\\): <span class='ans'>{V(q * vs)}</span>.")

@tpl(6)
def t_halfp(r):
    f0, q = r.choice([1e3, 10e3, 455e3, 1e6]), r.choice([10, 20, 50, 100]); bw = f0 / q; f2 = f0 + bw / 2
    return ("num", f"A high-Q resonant circuit has \\(f_0=\\){eng(f0, 'Hz')} and \\(Q={q}\\). The upper half-power frequency is about", f2, [f0 + bw, f0 * (1 + 1 / q) ** 2, f0 + bw / 4], "Hz",
            f"\\(BW=f_0/Q={eng(bw, 'Hz')[2:-2]}\\); \\(f_2\\approx f_0+BW/2=\\)<span class='ans'>{eng(f2, 'Hz')}</span>.")

@tpl(6)
def t_pq(r):
    R_, L, c = r.choice([1e3, 5e3, 10e3, 50e3]), r.choice([1e-3, 10e-3]), r.choice([1, 10, 100]) * 1e-9; q = R_ * math.sqrt(c / L)
    return ("num", f"A parallel RLC tank has \\(R=\\){Ohm(R_)}, \\(L=\\){eng(L, 'H')}, \\(C=\\){eng(c, 'F')}. Its Q is", q, [math.sqrt(L / c) / R_, R_ * math.sqrt(L / c) / 1e3, q * 2], None,
            f"\\(Q_p=R\\sqrt{{C/L}}=\\)<span class='ans'>{sig(q)}</span>.")


# ─────────── M7 three-phase ───────────
@tpl(7)
def t_3p_y(r):
    vl, R_, X = r.choice([208, 380, 400, 415, 480]), r.choice([6, 8, 12, 16]), r.choice([6, 8, 9, 12])
    z = math.hypot(R_, X); vp = vl / math.sqrt(3); i = vp / z; p = 3 * i * i * R_
    return ("num", f"A balanced Y load of \\(({R_}+j{X})\\,\\Omega\\) per phase is fed at {V(vl)} line-to-line. The total power is", p, [3 * (vl / z) ** 2 * R_, math.sqrt(3) * vl * i, i * i * R_], "W",
            f"\\(V_p={sig(vp)}\\), \\(I={sig(i)}\\,\\mathrm A\\); \\(P=3I^2R=\\)<span class='ans'>{W(p)}</span>.")

@tpl(7)
def t_3p_d(r):
    vl, R_, X = r.choice([220, 240, 400, 440]), r.choice([10, 15, 20, 30]), r.choice([10, 20, 15])
    z = math.hypot(R_, X); ip = vl / z; il = math.sqrt(3) * ip
    return ("num", f"A balanced Δ load of \\(({R_}+j{X})\\,\\Omega\\) per phase is on a {V(vl)} line. The line current is", il, [ip, vl / math.sqrt(3) / z, 3 * ip], "A",
            f"\\(I_p=V_L/|Z|={sig(ip)}\\); \\(I_L=\\sqrt3I_p=\\)<span class='ans'>{A(il)}</span>.")

@tpl(7)
def t_3p_p(r):
    vl, il, pf = r.choice([208, 400, 415, 480]), r.choice([10, 20, 50, 100]), r.choice([0.8, 0.85, 0.9])
    p = math.sqrt(3) * vl * il * pf
    return ("num", f"A balanced three-phase load draws {A(il)} line current at {V(vl)} line voltage and {pf} pf. Its total power is", p, [3 * vl * il * pf, vl * il * pf, math.sqrt(3) * vl * il], "W",
            f"\\(P=\\sqrt3V_LI_L\\cos\\theta=\\)<span class='ans'>{W(p)}</span>.")

@tpl(7)
def t_2w(r):
    w1, w2 = r.choice([2, 3, 4, 5]) * 1e3, r.choice([6, 7, 8, 10]) * 1e3
    pf = math.cos(math.atan(math.sqrt(3) * (w2 - w1) / (w1 + w2)))
    return ("num", f"Two wattmeters on a balanced load read {eng(w1, 'W')} and {eng(w2, 'W')}. The power factor is", pf, [w1 / w2, (w1 + w2) / (2 * w2), math.cos(math.atan((w2 - w1) / (w1 + w2)))], None,
            f"\\(\\tan\\theta=\\sqrt3\\dfrac{{W_2-W_1}}{{W_1+W_2}}={sig(math.sqrt(3) * (w2 - w1) / (w1 + w2))}\\); pf \\(=\\)<span class='ans'>{sig(pf)}</span>. Total \\(P={eng(w1 + w2, 'W')[2:-2]}\\).")

@tpl(7)
def t_vp(r):
    vl = r.choice([208, 380, 400, 415, 480, 13800]); vp = vl / math.sqrt(3)
    return ("num", f"The phase voltage of a balanced Y system with {V(vl)} line voltage is", vp, [vl * math.sqrt(3), vl / 3, vl], "V", f"\\(V_p=V_L/\\sqrt3=\\)<span class='ans'>{V(vp)}</span>.")

@tpl(7)
def t_dy(r):
    zd = complex(r.choice([9, 12, 15, 30]), r.choice([6, 12, 21])); zy = zd / 3
    return ("fmt", f"A balanced Δ load of \\({rect(zd)[2:-2]}\\,\\Omega\\) per phase converts to an equivalent Y impedance of", zy, [zd * 3, zd / math.sqrt(3), zd], lambda x: rect(x, "\\Omega"),
            f"\\(Z_Y=Z_\\Delta/3=\\)<span class='ans'>{rect(zy, '\\Omega')}</span>.")


# ─────────── M8 coupled / transformers ───────────
@tpl(8)
def t_m(r):
    l1, l2, k = r.choice([4, 9, 16, 25]) * 1e-3, r.choice([1, 4, 9, 36]) * 1e-3, r.choice([0.5, 0.6, 0.8, 0.9]); m = k * math.sqrt(l1 * l2)
    return ("num", f"Coils of {eng(l1, 'H')} and {eng(l2, 'H')} have \\(k={k}\\). The mutual inductance is", m, [k * (l1 + l2) / 2, k * l1 * l2 * 1e3, math.sqrt(l1 * l2)], "H",
            f"\\(M=k\\sqrt{{L_1L_2}}=\\)<span class='ans'>{eng(m, 'H')}</span>.")

@tpl(8)
def t_aid(r):
    l1, l2, m = r.choice([10, 20, 30]) * 1e-3, r.choice([15, 25, 40]) * 1e-3, r.choice([2, 5, 8]) * 1e-3
    return ("num", f"Coils {eng(l1, 'H')} and {eng(l2, 'H')} with \\(M=\\){eng(m, 'H')} are in series opposing. The total inductance is", l1 + l2 - 2 * m, [l1 + l2 + 2 * m, l1 + l2 - m, l1 + l2], "H",
            f"\\(L=L_1+L_2-2M=\\)<span class='ans'>{eng(l1 + l2 - 2 * m, 'H')}</span>.")

@tpl(8)
def t_mfrom(r):
    la, lo = r.choice([60, 80, 100, 120]) * 1e-3, r.choice([20, 30, 40]) * 1e-3; m = (la - lo) / 4
    return ("num", f"Two coupled coils measure {eng(la, 'H')} in series aiding and {eng(lo, 'H')} in series opposing. The mutual inductance is", m, [(la - lo) / 2, la - lo, (la + lo) / 4], "H",
            f"\\(L_{{aid}}-L_{{opp}}=4M\\Rightarrow M=\\)<span class='ans'>{eng(m, 'H')}</span>.")

@tpl(8)
def t_xv(r):
    n1, n2, v1 = r.choice([500, 1000, 1200, 2400]), r.choice([50, 100, 120, 200]), r.choice([120, 220, 240, 480]); v2 = v1 * n2 / n1
    return ("num", f"An ideal transformer has {n1} primary and {n2} secondary turns, with {V(v1)} on the primary. The secondary voltage is", v2, [v1 * n1 / n2, v1 * (n2 / n1) ** 2, v1], "V",
            f"\\(V_2=V_1\\dfrac{{N_2}}{{N_1}}=\\)<span class='ans'>{V(v2)}</span>.")

@tpl(8)
def t_xz(r):
    a, zl = r.choice([2, 4, 5, 10, 20]), r.choice([4, 8, 16, 50]); z = zl * a * a
    return ("num", f"A {a}:1 step-down transformer feeds a {Ohm(zl)} load. The impedance seen at the primary is", z, [zl * a, zl / a ** 2, zl / a], "\\Omega",
            f"\\(Z_{{in}}=Z_L(N_1/N_2)^2=\\)<span class='ans'>{Ohm(z)}</span>.")

@tpl(8)
def t_xi(r):
    n, v1, rl = r.choice([5, 10, 20]), r.choice([240, 480, 1200]), r.choice([4, 8, 10, 12]); v2 = v1 / n; i2 = v2 / rl; i1 = i2 / n
    return ("num", f"A {n}:1 ideal transformer has {V(v1)} on the primary and a {Ohm(rl)} load. The primary current is", i1, [i2, v1 / rl, i2 / n ** 2], "A",
            f"\\(V_2={sig(v2)}\\,\\mathrm V\\), \\(I_2={sig(i2)}\\,\\mathrm A\\), \\(I_1=I_2/{n}=\\)<span class='ans'>{A(i1)}</span>.")

@tpl(8)
def t_match(r):
    rs, rl = r.choice([200, 800, 1600, 5000, 8000]), r.choice([4, 8, 16, 50]); a = math.sqrt(rs / rl)
    return ("num", f"The turns ratio \\(N_1/N_2\\) that matches a {Ohm(rl)} load to a {Ohm(rs)} source is", a, [rs / rl, math.sqrt(rl / rs), rs / rl / 2], None,
            f"\\(N_1/N_2=\\sqrt{{R_s/R_L}}=\\)<span class='ans'>{sig(a)}</span>.")


# ─────────── M9 frequency response ───────────
@tpl(9)
def t_fc(r):
    R_, c = r.choice([1, 2.2, 4.7, 10, 47]) * 1e3, r.choice([1, 10, 47, 100]) * 1e-9; fc = 1 / (2 * math.pi * R_ * c)
    return ("num", f"The cutoff frequency of an RC lowpass filter with \\(R=\\){Ohm(R_)} and \\(C=\\){eng(c, 'F')} is", fc, [1 / (R_ * c), 2 * math.pi * R_ * c, fc * 2], "Hz",
            f"\\(f_c=\\dfrac{{1}}{{2\\pi RC}}=\\)<span class='ans'>{eng(fc, 'Hz')}</span>.")

@tpl(9)
def t_gain(r):
    R_, c, mult = r.choice([1, 4.7, 10]) * 1e3, r.choice([10, 100]) * 1e-9, r.choice([0.5, 2, 3, 5, 10]); fc = 1 / (2 * math.pi * R_ * c); f = fc * mult
    g = 20 * math.log10(1 / math.sqrt(1 + mult ** 2))
    return ("num", f"RC lowpass, \\(R=\\){Ohm(R_)}, \\(C=\\){eng(c, 'F')}. The gain at {eng(f, 'Hz')} is (dB)" + FIG("lowpass", 260), g, [-20 * math.log10(mult) if mult != 1 else -6, 10 * math.log10(1 / (1 + mult ** 2)) / 2 - 3, -3 * mult], None,
            f"\\(f/f_c={sig(mult)}\\); \\(|H|=1/\\sqrt{{1+{sig(mult ** 2)}}}\\); \\(20\\log|H|=\\)<span class='ans'>{sig(g)} dB</span>.")

@tpl(9)
def t_phase9(r):
    mult = r.choice([0.25, 0.5, 2, 3, 4, 10]); ph = -D(math.atan(mult))
    return ("num", f"An RC lowpass filter is driven at {mult} times its cutoff frequency. The output phase (degrees) is", ph, [-45 * mult if mult < 2 else -90, D(math.atan(mult)), -D(math.atan(1 / mult))], None,
            f"\\(\\phi=-\\tan^{{-1}}(f/f_c)=\\)<span class='ans'>{sig(ph)}°</span>.")

@tpl(9)
def t_db(r):
    v = r.choice([0.1, 0.25, 0.5, 2, 5, 20, 50, 1000]); d = 20 * math.log10(v)
    return ("num", f"A voltage gain of {sig(v)} in decibels is", d, [10 * math.log10(v), d / 2 if abs(d) > 1 else d + 3, v / 20 * 10], None, f"\\(20\\log_{{10}}{sig(v)}=\\)<span class='ans'>{sig(d)} dB</span>.")

@tpl(9)
def t_rl(r):
    R_, L = r.choice([10, 47, 100, 1000]), r.choice([1e-3, 10e-3, 0.1]); fc = R_ / (2 * math.pi * L)
    return ("num", f"An RL lowpass filter (output across R) has \\(R={R_}\\,\\Omega\\), \\(L=\\){eng(L, 'H')}. Its cutoff frequency is", fc, [1 / (2 * math.pi * R_ * L), 2 * math.pi * L / R_, R_ / L], "Hz",
            f"\\(f_c=\\dfrac{{R}}{{2\\pi L}}=\\)<span class='ans'>{eng(fc, 'Hz')}</span>.")

@tpl(9)
def t_slope(r):
    n, dec = r.choice([1, 2, 3]), r.choice([1, 2])
    drop = 20 * n * dec
    return ("num", f"A filter with {n} pole(s) at the same corner frequency. How many dB does the gain drop from 1 decade to {1 + dec} decades above the corner (asymptotic)?", drop, [6 * n * dec, 20 * dec, 40 * n * dec], None,
            f"\\(20n\\) dB/decade \\(\\times\\) {dec} decade(s) \\(=\\)<span class='ans'>{drop} dB</span>.")


# ─────────── M10 two-port ───────────
def tnet(r):
    za, zb, zc = r.choice([1, 2, 3, 4, 5]), r.choice([2, 4, 6, 8]), r.choice([3, 5, 6, 10, 12])
    z11, z22, z12 = za + zc, zb + zc, zc; dz = z11 * z22 - z12 * z12
    g = f"A T network has series arms \\(Z_a={za}\\,\\Omega\\) (port 1), \\(Z_b={zb}\\,\\Omega\\) (port 2) and shunt \\(Z_c={zc}\\,\\Omega\\)." + FIG("tnet", 240)
    s = ("For a T network the z parameters read straight off the arms:"
         f"\\[z_{{11}}=Z_a+Z_c={z11}\\,\\Omega,\\qquad z_{{22}}=Z_b+Z_c={z22}\\,\\Omega,\\qquad z_{{12}}=z_{{21}}=Z_c={z12}\\,\\Omega\\]"
         f"\\[\\Delta_z=z_{{11}}z_{{22}}-z_{{12}}z_{{21}}={z11}({z22})-{z12}({z12})={dz}\\]")
    return za, zb, zc, z11, z22, z12, dz, g, s

@tpl(10)
def t_z11(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r)
    return ("num", g + " \\(z_{11}\\) is", z11, [za, za + zb + zc, zc], "\\Omega", f"With port 2 open, \\(Z_a\\) and \\(Z_c\\) are in series at port 1:\\[z_{{11}}=Z_a+Z_c={za}+{zc}={z11}\\,\\Omega\\]Taking \\(Z_a\\) alone forgets the shunt arm.")

@tpl(10)
def t_y11(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r); y = z22 / dz
    return ("num", g + " \\(y_{11}\\) is", y, [1 / z11, z11 / dz, 1 / za], "S", s + f"Convert with the determinant:\\[y_{{11}}=\\frac{{z_{{22}}}}{{\\Delta_z}}=\\frac{{{z22}}}{{{dz}}}={eng(y, 'S')[2:-2]}\\]Taking \\(1/z_{{11}}\\) instead is the usual trap.")

@tpl(10)
def t_y12(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r); y = -z12 / dz
    return ("num", g + " \\(y_{12}\\) is", y, [z12 / dz, -1 / z12, 1 / zc], "S", s + f"Convert with the determinant:\\[y_{{12}}=\\frac{{-z_{{12}}}}{{\\Delta_z}}=\\frac{{-{z12}}}{{{dz}}}={eng(y, 'S')[2:-2]}\\]Don't drop the minus sign.")

@tpl(10)
def t_abcd(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r); b = dz / z12
    return ("num", g + " The transmission parameter \\(B\\) is", b, [z11 / z12, dz / z11, za + zb], "\\Omega", s + f"Convert to transmission parameters:\\[B=\\frac{{\\Delta_z}}{{z_{{21}}}}=\\frac{{{dz}}}{{{z12}}}={Ohm(b)[2:-2]}\\]")

@tpl(10)
def t_a(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r); a = z11 / z12
    return ("num", g + " The transmission parameter \\(A\\) is", a, [z22 / z12, z12 / z11, dz / z12], None, s + f"Convert to transmission parameters:\\[A=\\frac{{z_{{11}}}}{{z_{{21}}}}=\\frac{{{z11}}}{{{z12}}}={sig(a)}\\]")

@tpl(10)
def t_h11(r):
    za, zb, zc, z11, z22, z12, dz, g, s = tnet(r); h = dz / z22
    return ("num", g + " \\(h_{11}\\) is", h, [z11, dz / z11, z11 - z12], "\\Omega", s + f"\\(h_{{11}}\\) is the input impedance with port 2 shorted:\\[h_{{11}}=\\frac{{\\Delta_z}}{{z_{{22}}}}=\\frac{{{dz}}}{{{z22}}}={Ohm(h)[2:-2]}\\]")

@tpl(10)
def t_vgain(r):
    z11, z12, z22 = r.choice([10, 20, 40]), r.choice([5, 8, 10]), r.choice([15, 20, 30])
    g = z12 / z11
    return ("num", f"A two-port has \\(z_{{11}}={z11}\\), \\(z_{{12}}=z_{{21}}={z12}\\), \\(z_{{22}}={z22}\\,\\Omega\\). With port 2 open, \\(V_2/V_1\\) is", g, [z12 / z22, z22 / z11, z11 / z12], None,
            f"With port 2 open, \\(I_2=0\\), so\\[V_1=z_{{11}}I_1,\\qquad V_2=z_{{21}}I_1\\]\\[\\frac{{V_2}}{{V_1}}=\\frac{{z_{{21}}}}{{z_{{11}}}}=\\frac{{{z12}}}{{{z11}}}={sig(g)}\\]")


# ─────────── assemble ───────────
def build():
    circuits2_figs.build_all()
    from circuits2_full import L as LESSONS        # full lesson text
    from circuits2_sheets import S as SHEETS       # formula sheet: every formula the lesson teaches
    from common import fgrid
    for n in LESSONS:
        M[n]["lesson"] = LESSONS[n]
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in SHEETS[n]])
    bank = Bank("circuits2", seed=2027)
    modules, finals = [], {"A": [], "B": [], "C": []}
    for n in range(1, 11):
        info, concepts, temps = M[n], C[n], T[n]
        assert len(concepts) >= 12 and len(temps) >= 5, (n, len(concepts), len(temps))
        rng = random.Random(2000 + n)
        cidx = list(range(len(concepts))); rng.shuffle(cidx)

        def comp(k, base):
            out = temps[k % len(temps)](rng)
            m = re.search(r'<div class="fig">.*?</div>', out[1])      # a figure always goes under the full question text
            if m: out = (out[0], out[1].replace(m.group(0), "") + m.group(0)) + tuple(out[2:])
            if out[0] == "num":
                _, q, right, wrong, unit, sol = out
                return bank.mcq_num(base, n, q, right, wrong, unit, sol)
            _, q, right, wrong, fmt, sol = out
            return bank.mcq_fmt(base, n, q, right, wrong, fmt, sol)

        con = [bank.add(f"C2-M{n}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]) for i in cidx[:6]]
        cmp_ = [comp(k, f"C2-M{n}") for k in range(14)]
        items = []
        for k in range(6): items += [con[k]] + cmp_[k * 2: k * 2 + 2]
        items += cmp_[12:]
        modules.append({"n": n, "title": info["title"], "short": info["short"], "ref": info.get("ref", ""), "goals": info["goals"],
                        "lesson": info["lesson"], "formulas": info["formulas"], "items": items})
        rest = cidx[6:]
        for s, F in enumerate("ABC"):
            for i in rest[s * 2: s * 2 + 2]:
                finals[F].append(bank.add(f"C2-F{F}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]))
            for k in range(8):
                finals[F].append(comp(k + 3 * s, f"C2-F{F}"))
    sheet = "".join(f'<h3>M{m["n"]}. {m["title"]}</h3>{m["formulas"]}' for m in modules)
    write_course({"slug": "circuits2", "code": "ELEN 014", "title": "Circuits 2",
                  "ref": "Alexander & Sadiku; Hayt, Kemmerly & Durbin; Boylestad",
                  "kind": "course", "sheet": sheet, "modules": modules,
                  "legacy": {"key": "circuits2-tracker-v1", "fmt": "mark"},
                  "finals": [{"id": F, "items": finals[F]} for F in "ABC"]})


if __name__ == "__main__":
    build()

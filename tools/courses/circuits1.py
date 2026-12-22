r"""Build content/circuits1/course.js — Circuits 1 (ELEN 013).

  python3 tools/courses/circuits1.py

Per module: quiz = 6 concept + 14 computed items. Finals A/B/C = 100 items each:
per module 2 concept (not used in the quiz) + 8 computed (fresh values).
Every computed answer is calculated here; distractors are the usual mistakes.
"""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import Bank, eng, num, sig, write_course
from circuits1_lessons import M
from circuits1_concepts import C
import circuits1_figs

E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]
FIG = lambda name, w=320: f'<div class="fig"><img src="content/circuits1/fig/{name}.svg" alt="circuit" style="max-width:{w}px"></div>'


def R(rng, lo=1, hi=3):   # E12 resistor, decades 10^lo .. 10^hi
    return rng.choice(E12) * 10 ** rng.randint(lo, hi)


def Ohm(x): return eng(x, "\\Omega")
def V(x): return eng(x, "V")
def A(x): return eng(x, "A")
def W(x): return eng(x, "W")
def par(a, b): return a * b / (a + b)


# Each template: rng -> (question html, right, [wrong...], unit, solution html)
T = {n: [] for n in range(1, 11)}
def tpl(n):
    def deco(f): T[n].append(f); return f
    return deco


# ─────────── M1 ───────────
@tpl(1)
def t_ohm(r):
    v = r.choice([5, 9, 12, 24, 48, 110, 220]); res = R(r, 1, 4); i = v / res
    return (f"A {Ohm(res)} resistor has {V(v)} across it. The current is", i, [i * 1000, res / v, i / 1000], "A",
            f"\\(I=V/R={sig(v)}/{sig(res)}=\\)<span class='ans'>{A(i)}</span>.")

@tpl(1)
def t_p_i2r(r):
    i = r.choice([0.5, 1.2, 2, 2.5, 3, 4.5, 6]); res = r.choice([2.2, 4.7, 10, 15, 22, 47, 68])
    p = i * i * res
    return (f"A current of {A(i)} flows through {Ohm(res)}. The power dissipated is", p, [i * res, i * res * res, p / 2], "W",
            f"\\(P=I^2R={sig(i)}^2({sig(res)})=\\)<span class='ans'>{W(p)}</span>.")

@tpl(1)
def t_p_v2r(r):
    v = r.choice([12, 24, 110, 120, 220, 230]); p_rated = r.choice([40, 60, 75, 100, 500, 1000, 1500])
    res = v * v / p_rated; i = v / res
    return (f"A heater is rated {W(p_rated)} at {V(v)}. Its hot resistance is", res, [v / p_rated, p_rated / v, v * v * p_rated / 1000], "\\Omega",
            f"\\(R=V^2/P={sig(v)}^2/{sig(p_rated)}=\\)<span class='ans'>{Ohm(res)}</span>. (Current \\(I=P/V={sig(i)}\\) A.)")

@tpl(1)
def t_cost(r):
    p = r.choice([60, 100, 750, 1200, 1500, 2000]); h = r.choice([2, 3, 4, 5, 8]); days = r.choice([30, 31]); rate = r.choice([10, 11.5, 12, 13.5])
    kwh = p * h * days / 1000; cost = kwh * rate
    return (f"A {W(p)} appliance runs {h} h a day for {days} days. At ₱{rate} per kWh, the cost is (in pesos)", cost, [cost * 1000, cost / days, p * h * rate / 1000], None,
            f"\\(W={sig(p)}\\times{h}\\times{days}/1000={sig(kwh)}\\,\\mathrm{{kWh}}\\); cost \\(={sig(kwh)}\\times{rate}=\\)<span class='ans'>₱{sig(cost)}</span>.")

@tpl(1)
def t_wire(r):
    L = r.choice([50, 100, 150, 200, 500]); d = r.choice([0.5, 0.8, 1.0, 1.2, 1.6, 2.0]); rho = 1.72e-8
    Aa = math.pi * (d * 1e-3) ** 2 / 4; res = rho * L / Aa
    return (f"Find the resistance of {L} m of copper wire, diameter {d} mm (\\(\\rho=1.72\\times10^{{-8}}\\,\\Omega\\cdot\\mathrm m\\)).", res, [res / 4, res * 4, res * math.pi / 4], "\\Omega",
            f"\\(A=\\pi d^2/4={sig(Aa)}\\,\\mathrm{{m^2}}\\); \\(R=\\rho L/A=\\)<span class='ans'>{Ohm(res)}</span>. Using \\(d\\) as the radius gives one fourth of this.")

@tpl(1)
def t_temp(r):
    r1 = r.choice([10, 20, 50, 100, 120]); t1 = r.choice([20, 25]); t2 = r.choice([60, 75, 80, 100, 150])
    r2 = r1 * (234.5 + t2) / (234.5 + t1)
    return (f"A copper coil measures {Ohm(r1)} at {t1}°C. Its resistance at {t2}°C is", r2, [r1 * t2 / t1, r1 * (1 + 0.00393 * t2), r1 * (234.5 + t1) / (234.5 + t2)], "\\Omega",
            f"\\(R_2=R_1\\dfrac{{234.5+T_2}}{{234.5+T_1}}={sig(r1)}\\cdot\\dfrac{{{234.5+t2}}}{{{234.5+t1}}}=\\)<span class='ans'>{Ohm(r2)}</span>.")

@tpl(1)
def t_charge(r):
    i = r.choice([0.2, 0.5, 1.5, 2, 3, 5]); t = r.choice([10, 30, 60, 120, 300]); q = i * t
    return (f"A steady current of {A(i)} flows for {t} s. The charge that passes is", q, [i / t, q * 60, q / 60], "C",
            f"\\(Q=It={sig(i)}\\times{t}=\\)<span class='ans'>{eng(q, 'C')}</span>.")

@tpl(1)
def t_eff(r):
    pin = r.choice([500, 800, 1000, 1500, 2000]); eta = r.choice([0.75, 0.8, 0.85, 0.9]); pout = pin * eta; loss = pin - pout
    return (f"A motor draws {W(pin)} and delivers {W(pout)} of mechanical power. Its losses are", loss, [pout, pin + pout, loss / eta], "W",
            f"Losses \\(=P_{{in}}-P_{{out}}=\\)<span class='ans'>{W(loss)}</span>; \\(\\eta={sig(eta * 100)}\\%\\).")


# ─────────── M2 ───────────
@tpl(2)
def t_vdiv(r):
    vs = r.choice([9, 12, 15, 24, 36, 48]); r1, r2, r3 = R(r, 2, 3), R(r, 2, 3), R(r, 2, 3); v2 = vs * r2 / (r1 + r2 + r3)
    return (f"{V(vs)} is applied across \\(R_1={sig(r1)}\\), \\(R_2={sig(r2)}\\), \\(R_3={sig(r3)}\\,\\Omega\\) in series. The voltage across \\(R_2\\) is",
            v2, [vs * r2 / (r1 + r2), vs / 3, vs * (r1 + r3) / (r1 + r2 + r3)], "V",
            f"\\(v_2=V\\dfrac{{R_2}}{{R_1+R_2+R_3}}={sig(vs)}\\cdot\\dfrac{{{sig(r2)}}}{{{sig(r1 + r2 + r3)}}}=\\)<span class='ans'>{V(v2)}</span>.")

@tpl(2)
def t_par2(r):
    a, b = R(r, 1, 3), R(r, 1, 3); req = par(a, b)
    return (f"The equivalent of {Ohm(a)} in parallel with {Ohm(b)} is", req, [a + b, (a + b) / 2, a * b / abs(a - b) if a != b else 2 * req], "\\Omega",
            f"\\(R=\\dfrac{{R_1R_2}}{{R_1+R_2}}=\\)<span class='ans'>{Ohm(req)}</span>.")

@tpl(2)
def t_par3(r):
    a, b, c = R(r, 1, 2), R(r, 1, 2), R(r, 1, 2); req = 1 / (1 / a + 1 / b + 1 / c)
    return (f"Three resistors {sig(a)}, {sig(b)} and {sig(c)} Ω are in parallel. The equivalent resistance is", req, [a + b + c, (a + b + c) / 3, 1 / (a + b + c) * 100], "\\Omega",
            f"\\(1/R=1/{sig(a)}+1/{sig(b)}+1/{sig(c)}\\Rightarrow R=\\)<span class='ans'>{Ohm(req)}</span>.")

@tpl(2)
def t_idiv(r):
    i = r.choice([1, 2, 3, 5, 10]); a, b = R(r, 1, 2), R(r, 1, 2)
    while a == b: b = R(r, 1, 2)
    i1 = i * b / (a + b)
    return (f"A current of {A(i)} divides between {Ohm(a)} (\\(R_1\\)) and {Ohm(b)} in parallel. The current in \\(R_1\\) is", i1, [i * a / (a + b), i / 2, i * a / b], "A",
            f"\\(i_1=I\\dfrac{{R_2}}{{R_1+R_2}}={sig(i)}\\cdot\\dfrac{{{sig(b)}}}{{{sig(a + b)}}}=\\)<span class='ans'>{A(i1)}</span>. The numerator is the <i>other</i> resistor.")

@tpl(2)
def t_sp(r):
    vs = r.choice([12, 24, 30, 48, 100]); r1, r2, r3 = R(r, 1, 2), R(r, 1, 2), R(r, 1, 2); req = r1 + par(r2, r3); i = vs / req
    return (f"A {V(vs)} source feeds \\(R_1={sig(r1)}\\,\\Omega\\) in series with (\\(R_2={sig(r2)}\\,\\Omega\\) parallel \\(R_3={sig(r3)}\\,\\Omega\\)). The source current is",
            i, [vs / (r1 + r2 + r3), vs / par(r1, par(r2, r3)), vs / r1], "A",
            f"\\(R_{{eq}}={sig(r1)}+{sig(r2)}\\parallel{sig(r3)}={sig(req)}\\,\\Omega\\); \\(I=\\)<span class='ans'>{A(i)}</span>.")

@tpl(2)
def t_dy(r):
    r1, r2, r3 = R(r, 1, 2), R(r, 1, 2), R(r, 1, 2); ra = r1 * r3 / (r1 + r2 + r3)
    return (f"A delta has \\(R_1={sig(r1)}\\) (a–c), \\(R_2={sig(r2)}\\) (c–b), \\(R_3={sig(r3)}\\,\\Omega\\) (a–b). The equivalent wye resistor at node a is" + FIG("deltawye", 300),
            ra, [r1 * r2 / (r1 + r2 + r3), (r1 + r3) / 3, (r1 * r2 + r2 * r3 + r3 * r1) / r2], "\\Omega",
            f"\\(R_a=\\dfrac{{R_1R_3}}{{R_1+R_2+R_3}}=\\dfrac{{{sig(r1)}\\cdot{sig(r3)}}}{{{sig(r1 + r2 + r3)}}}=\\)<span class='ans'>{Ohm(ra)}</span>.")

@tpl(2)
def t_yd(r):
    a, b, c = R(r, 1, 2), R(r, 1, 2), R(r, 1, 2); s = a * b + b * c + c * a; rab = s / c
    return (f"A wye has \\(R_a={sig(a)}\\), \\(R_b={sig(b)}\\), \\(R_c={sig(c)}\\,\\Omega\\). The equivalent delta resistor between a and b is",
            rab, [s / a, a + b, a * b / c], "\\Omega",
            f"\\(R_{{ab}}=\\dfrac{{R_aR_b+R_bR_c+R_cR_a}}{{R_c}}=\\dfrac{{{sig(s)}}}{{{sig(c)}}}=\\)<span class='ans'>{Ohm(rab)}</span> (divide by the resistor opposite a–b).")

@tpl(2)
def t_kcl(r):
    i1, i2, i3 = r.choice([2, 3, 5, 7]), r.choice([1, 4, 6, 8]), r.choice([1.5, 2.5, 3.5])
    x = i1 + i2 - i3
    return (f"At a node, {A(i1)} and {A(i2)} enter, {A(i3)} leaves, and one unknown current leaves. The unknown current is", x, [i1 + i2 + i3, i3 - i1 - i2 if i3 - i1 - i2 else 1, i1 - i2 + i3], "A",
            f"KCL: \\({sig(i1)}+{sig(i2)}={sig(i3)}+i\\Rightarrow i=\\)<span class='ans'>{A(x)}</span>.")


# ─────────── M3: two-mesh circuit (figure mesh2) ───────────
def mesh2(r):
    v1 = r.choice([10, 12, 15, 20, 24, 30]); v2 = r.choice([3, 5, 6, 8, 9, 12])
    r1, r2, r3 = r.choice([2, 3, 4, 5, 6, 8, 10]), r.choice([2, 3, 4, 5, 6, 8, 10]), r.choice([2, 4, 5, 6, 8, 10, 12])
    a, b, c, d = r1 + r3, -r3, -r3, r2 + r3; det = a * d - b * c
    i1 = (v1 * d - b * (-v2)) / det; i2 = (a * (-v2) - c * v1) / det
    given = f"In the circuit, \\(V_1={v1}\\,\\mathrm V\\), \\(V_2={v2}\\,\\mathrm V\\), \\(R_1={r1}\\), \\(R_2={r2}\\), \\(R_3={r3}\\,\\Omega\\)." + FIG("mesh2", 330)
    sol = (f"Mesh equations: \\({a}I_1-{r3}I_2={v1}\\), \\(-{r3}I_1+{d}I_2=-{v2}\\). \\(\\Delta={det}\\). "
           f"\\(I_1={sig(i1)}\\,\\mathrm A\\), \\(I_2={sig(i2)}\\,\\mathrm A\\).")
    return v1, v2, r1, r2, r3, i1, i2, given, sol

@tpl(3)
def t_m_i1(r):
    v1, v2, r1, r2, r3, i1, i2, g, s = mesh2(r)
    return (g + " The mesh current \\(I_1\\) is", i1, [i1 - i2, i2, (v1 + v2) / (r1 + r3)], "A", s + f" Answer <span class='ans'>{A(i1)}</span>.")

@tpl(3)
def t_m_r3(r):
    v1, v2, r1, r2, r3, i1, i2, g, s = mesh2(r)
    x = i1 - i2
    return (g + " The current flowing down through \\(R_3\\) is", x, [i1 + i2, i1, i2 if abs(i2) > 1e-9 else i1 / 2], "A", s + f" \\(R_3\\) carries \\(I_1-I_2=\\)<span class='ans'>{A(x)}</span>.")

@tpl(3)
def t_m_p(r):
    v1, v2, r1, r2, r3, i1, i2, g, s = mesh2(r)
    p = v1 * i1
    return (g + " The power delivered by \\(V_1\\) is", p, [v1 * (i1 - i2), i1 * i1 * r1, v1 * v1 / (r1 + r3)], "W", s + f" \\(P=V_1I_1=\\)<span class='ans'>{W(p)}</span>.")

@tpl(3)
def t_m_vr3(r):
    v1, v2, r1, r2, r3, i1, i2, g, s = mesh2(r)
    v = (i1 - i2) * r3
    return (g + " The voltage across \\(R_3\\) (top +) is", v, [i1 * r3, (i1 + i2) * r3, v1 - v2], "V", s + f" \\(V_{{R3}}=R_3(I_1-I_2)=\\)<span class='ans'>{V(v)}</span>.")

@tpl(3)
def t_m_sys(r):
    a, b, d = r.choice([5, 6, 7, 8, 9]), r.choice([1, 2, 3]), r.choice([4, 5, 6, 7, 10]); e1, e2 = r.choice([10, 12, 20, 24]), r.choice([0, 4, 6, -5])
    det = a * d - b * b; i2 = (a * e2 + b * e1) / det; i1 = (e1 * d + b * e2) / det
    return (f"Mesh equations: \\({a}I_1-{b}I_2={e1}\\) and \\(-{b}I_1+{d}I_2={e2}\\). Find \\(I_2\\) (A).", i2, [i1, (e2 - b * i1) / d + 1, e2 / d], None,
            f"\\(\\Delta={a}\\cdot{d}-{b}^2={det}\\); \\(I_2=\\dfrac{{{a}({e2})+{b}({e1})}}{{{det}}}=\\)<span class='ans'>{sig(i2)}</span>.")

@tpl(3)
def t_m_cs(r):
    i_s = r.choice([1, 2, 3]); v = r.choice([10, 12, 18, 24]); r1, r2 = r.choice([2, 3, 4, 6]), r.choice([2, 4, 5, 6])
    # Left mesh: V and R1; right mesh: R2 with current source Is on outer right edge (I2 = -Is, i.e. Is counterclockwise). Shared R? keep simple: shared R2.
    # Circuit: V - R1 - node - (R2 shared) ; right outer branch current source Is upward => I2 = -Is (clockwise reference).
    i2 = -i_s; i1 = (v + r2 * i2) / (r1 + r2)
    return (f"Mesh 1 has source {V(v)} and \\(R_1={r1}\\,\\Omega\\); \\(R_2={r2}\\,\\Omega\\) is shared with mesh 2, whose outer branch is a {A(i_s)} current source pushing current <b>counterclockwise</b> around mesh 2. With clockwise mesh currents, \\(I_1\\) is",
            i1, [(v - r2 * i2) / (r1 + r2), v / r1, v / (r1 + r2)], "A",
            f"The source fixes \\(I_2=-{i_s}\\,\\mathrm A\\). Mesh 1: \\(({r1}+{r2})I_1-{r2}I_2={v}\\Rightarrow I_1=\\dfrac{{{v}+{r2}({i2})}}{{{r1 + r2}}}=\\)<span class='ans'>{A(i1)}</span>.")


# ─────────── M4: one-node (millman) and two-node ───────────
def mill(r):
    v1, v2 = r.choice([6, 9, 12, 18, 24]), r.choice([3, 5, 6, 10, 12]); r1, r2, r3 = r.choice([2, 3, 4, 6, 8]), r.choice([2, 3, 4, 6, 12]), r.choice([2, 4, 6, 8, 12])
    va = (v1 / r1 + v2 / r2) / (1 / r1 + 1 / r2 + 1 / r3)
    g = f"\\(V_1={v1}\\,\\mathrm V\\), \\(R_1={r1}\\), \\(V_2={v2}\\,\\mathrm V\\), \\(R_2={r2}\\), \\(R_3={r3}\\,\\Omega\\)." + FIG("millman", 330)
    s = f"\\(V_A=\\dfrac{{{v1}/{r1}+{v2}/{r2}}}{{1/{r1}+1/{r2}+1/{r3}}}={sig(va)}\\,\\mathrm V\\)."
    return v1, v2, r1, r2, r3, va, g, s

@tpl(4)
def t_n_va(r):
    v1, v2, r1, r2, r3, va, g, s = mill(r)
    return (g + " The node voltage \\(V_A\\) is", va, [(v1 + v2) / 2, (v1 / r1 + v2 / r2) / (1 / r1 + 1 / r2), v1 * r3 / (r1 + r3)], "V", s + f" <span class='ans'>{V(va)}</span>")

@tpl(4)
def t_n_i3(r):
    v1, v2, r1, r2, r3, va, g, s = mill(r)
    i = va / r3
    return (g + " The current down through \\(R_3\\) is", i, [(v1 - va) / r1, (v1 + v2) / (r1 + r2 + r3), v1 / (r1 + r3)], "A", s + f" \\(I_3=V_A/R_3=\\)<span class='ans'>{A(i)}</span>.")

@tpl(4)
def t_n_i1(r):
    v1, v2, r1, r2, r3, va, g, s = mill(r)
    i = (v1 - va) / r1
    if abs(i) < 1e-6: v1 += 3; return t_n_i1(r)
    return (g + " The current delivered by \\(V_1\\) is", i, [va / r1, v1 / r1, (v1 - v2) / (r1 + r2)], "A", s + f" \\(I_1=(V_1-V_A)/R_1=\\)<span class='ans'>{A(i)}</span>.")

@tpl(4)
def t_n_cs(r):
    v1, r1, r3, i_s = r.choice([6, 10, 12, 20]), r.choice([2, 4, 5, 10]), r.choice([4, 5, 10, 20]), r.choice([0.5, 1, 2, 3])
    va = (v1 / r1 + i_s) / (1 / r1 + 1 / r3)
    return (f"Node A connects to a {V(v1)} source through \\(R_1={r1}\\,\\Omega\\), to ground through \\(R_3={r3}\\,\\Omega\\), and a {A(i_s)} current source injects into A. Find \\(V_A\\).",
            va, [(v1 / r1 - i_s) / (1 / r1 + 1 / r3), v1 * r3 / (r1 + r3), i_s * r3], "V",
            f"\\(V_A=\\dfrac{{{v1}/{r1}+{i_s}}}{{1/{r1}+1/{r3}}}=\\)<span class='ans'>{V(va)}</span>.")

@tpl(4)
def t_n_2node(r):
    ia, ib = r.choice([1, 2, 3, 4]), r.choice([1, 2, 3])
    g1, g2, g3 = [1 / x for x in (r.choice([2, 4, 5, 10]), r.choice([2, 4, 5, 10]), r.choice([2, 4, 5, 10]))]
    a, b, d = g1 + g2, -g2, g2 + g3; det = a * d - b * b
    v1 = (ia * d - b * ib) / det; v2 = (a * ib - b * ia) / det
    return (f"Node 1: {A(ia)} injected, {Ohm(1/g1)} to ground. Node 2: {A(ib)} injected, {Ohm(1/g3)} to ground. {Ohm(1/g2)} connects nodes 1 and 2. Find \\(V_1\\).",
            v1, [v2, ia / g1, (ia + ib) / (g1 + g3)], "V",
            f"\\(\\begin{{bmatrix}}{sig(a)}&{sig(b)}\\\\{sig(b)}&{sig(d)}\\end{{bmatrix}}\\begin{{bmatrix}}V_1\\\\V_2\\end{{bmatrix}}=\\begin{{bmatrix}}{ia}\\\\{ib}\\end{{bmatrix}}\\) gives \\(V_1=\\)<span class='ans'>{V(v1)}</span>, \\(V_2={sig(v2)}\\,\\mathrm V\\).")


# ─────────── M5 ───────────
@tpl(5)
def t_st_vi(r):
    v, res = r.choice([6, 9, 12, 20, 24, 50]), R(r, 0, 2); i = v / res
    return (f"A {V(v)} source in series with {Ohm(res)} is transformed to a Norton form. The current source value is", i, [v * res, res / v, v / (2 * res)], "A",
            f"\\(I_s=V_s/R=\\)<span class='ans'>{A(i)}</span>, in parallel with the same {Ohm(res)}.")

@tpl(5)
def t_st_iv(r):
    i, res = r.choice([0.5, 1, 2, 4, 5]), R(r, 0, 2); v = i * res
    return (f"A {A(i)} current source in parallel with {Ohm(res)} is transformed to a Thevenin form. The voltage source value is", v, [i / res, res / i, v / 2], "V",
            f"\\(V_s=I_sR=\\)<span class='ans'>{V(v)}</span>, in series with {Ohm(res)}.")

def sup(r):
    v1, v2, r1, r2, r3, va, g, s = mill(r)
    p1 = par(r2, r3); va1 = v1 * p1 / (r1 + p1); p2 = par(r1, r3); va2 = v2 * p2 / (r2 + p2)
    return v1, v2, r1, r2, r3, va, va1, va2, g

@tpl(5)
def t_sup1(r):
    v1, v2, r1, r2, r3, va, va1, va2, g = sup(r)
    i = va1 / r3
    return (g + " By superposition, the part of the \\(R_3\\) current due to \\(V_1\\) alone is", i, [va / r3, v1 / (r1 + r3), va2 / r3 if abs(va2 - va1) > 1e-9 else i * 2], "A",
            f"Short \\(V_2\\): \\(R_2\\parallel R_3={sig(par(r2, r3))}\\,\\Omega\\), \\(V_A'={sig(va1)}\\,\\mathrm V\\), \\(i'=V_A'/R_3=\\)<span class='ans'>{A(i)}</span>.")

@tpl(5)
def t_sup_tot(r):
    v1, v2, r1, r2, r3, va, va1, va2, g = sup(r)
    i = (va1 + va2) / r3
    return (g + " Using superposition, the total current down through \\(R_3\\) is", i, [abs(va1 - va2) / r3 if abs(va1 - va2) > 1e-9 else i / 2, va1 / r3, (v1 + v2) / (r1 + r2 + r3)], "A",
            f"\\(V_A'={sig(va1)}\\), \\(V_A''={sig(va2)}\\,\\mathrm V\\); \\(i=(V_A'+V_A'')/R_3=\\)<span class='ans'>{A(i)}</span>.")

@tpl(5)
def t_sup_p(r):
    v1, v2, r1, r2, r3, va, va1, va2, g = sup(r)
    p = (va1 + va2) ** 2 / r3; wrong = (va1 ** 2 + va2 ** 2) / r3
    return (g + " The power absorbed by \\(R_3\\) is", p, [wrong, va1 ** 2 / r3, p / 2], "W",
            f"Find the total voltage first: \\(V_A={sig(va1 + va2)}\\,\\mathrm V\\), \\(P=V_A^2/R_3=\\)<span class='ans'>{W(p)}</span>. Adding the two partial powers gives {W(wrong)}, which is wrong.")

@tpl(5)
def t_st_merge(r):
    i1, i2, r1, r2 = r.choice([1, 2, 3]), r.choice([1, 2, 4]), r.choice([2, 4, 6, 12]), r.choice([3, 4, 6, 12])
    v = (i1 + i2) * par(r1, r2)
    return (f"A {A(i1)} source with {Ohm(r1)} in parallel and a {A(i2)} source with {Ohm(r2)} in parallel are connected in parallel (same direction). The open-circuit voltage is",
            v, [(i1 + i2) * (r1 + r2), i1 * r1 + i2 * r2, abs(i1 - i2) * par(r1, r2) if i1 != i2 else v / 2], "V",
            f"Combine: \\(I={i1 + i2}\\,\\mathrm A\\), \\(R={sig(par(r1, r2))}\\,\\Omega\\); \\(V=IR=\\)<span class='ans'>{V(v)}</span>.")


# ─────────── M6 ───────────
def thev(r):
    vs = r.choice([12, 18, 24, 30, 36, 48]); r1, r2, r3 = r.choice([2, 3, 4, 6, 8, 10]), r.choice([3, 4, 6, 8, 12]), r.choice([1, 2, 3, 4, 5])
    vth = vs * r2 / (r1 + r2); rth = par(r1, r2) + r3
    g = f"\\(V_s={vs}\\,\\mathrm V\\), \\(R_1={r1}\\), \\(R_2={r2}\\), \\(R_3={r3}\\,\\Omega\\)." + FIG("thevenin", 330)
    return vs, r1, r2, r3, vth, rth, g

@tpl(6)
def t_vth(r):
    vs, r1, r2, r3, vth, rth, g = thev(r)
    return (g + " The Thevenin voltage at a–b is", vth, [vs * r2 / (r1 + r2 + r3), vs, vs * r1 / (r1 + r2)], "V",
            f"Open a–b: no current in \\(R_3\\). \\(V_{{Th}}=V_s\\dfrac{{R_2}}{{R_1+R_2}}=\\)<span class='ans'>{V(vth)}</span>.")

@tpl(6)
def t_rth(r):
    vs, r1, r2, r3, vth, rth, g = thev(r)
    return (g + " The Thevenin resistance at a–b is", rth, [par(r1, r2), r1 + r2 + r3, par(r1 + r3, r2)], "\\Omega",
            f"Short \\(V_s\\): \\(R_{{Th}}=R_1\\parallel R_2+R_3=\\)<span class='ans'>{Ohm(rth)}</span>.")

@tpl(6)
def t_in(r):
    vs, r1, r2, r3, vth, rth, g = thev(r)
    i = vth / rth
    return (g + " The Norton current at a–b is", i, [vs / rth, vth / par(r1, r2), vs / r1], "A",
            f"\\(I_N=V_{{Th}}/R_{{Th}}={sig(vth)}/{sig(rth)}=\\)<span class='ans'>{A(i)}</span>.")

@tpl(6)
def t_pmax(r):
    vs, r1, r2, r3, vth, rth, g = thev(r)
    p = vth ** 2 / (4 * rth)
    return (g + " The maximum power that can be delivered to \\(R_L\\) is", p, [vth ** 2 / rth, vs ** 2 / (4 * rth), vth ** 2 / (2 * rth)], "W",
            f"At \\(R_L=R_{{Th}}={sig(rth)}\\,\\Omega\\): \\(P_{{max}}=\\dfrac{{V_{{Th}}^2}}{{4R_{{Th}}}}=\\)<span class='ans'>{W(p)}</span>.")

@tpl(6)
def t_il(r):
    vs, r1, r2, r3, vth, rth, g = thev(r)
    rl = r.choice([2, 4, 5, 8, 10]); i = vth / (rth + rl)
    return (g + f" A load \\(R_L={rl}\\,\\Omega\\) is connected. The load current is", i, [vth / rl, vs / (rth + rl), vth / (par(r1, r2) + rl)], "A",
            f"\\(I_L=\\dfrac{{V_{{Th}}}}{{R_{{Th}}+R_L}}=\\dfrac{{{sig(vth)}}}{{{sig(rth + rl)}}}=\\)<span class='ans'>{A(i)}</span>.")

@tpl(6)
def t_ocsc(r):
    voc, isc = r.choice([6, 9, 12, 15, 24]), r.choice([0.5, 1.5, 2, 3, 4]); rth = voc / isc
    return (f"A network has an open-circuit voltage of {V(voc)} and a short-circuit current of {A(isc)}. Its maximum deliverable power is", voc * isc / 4, [voc * isc, voc * isc / 2, voc ** 2 / rth], "W",
            f"\\(R_{{Th}}={sig(rth)}\\,\\Omega\\); \\(P_{{max}}=V_{{oc}}I_{{sc}}/4=\\)<span class='ans'>{W(voc * isc / 4)}</span>.")


# ─────────── M7 ───────────
uF = lambda x: eng(x, "F")
H = lambda x: eng(x, "H")

@tpl(7)
def t_cs(r):
    c1, c2 = r.choice([2, 4, 6, 10, 20, 47]) * 1e-6, r.choice([3, 5, 10, 22, 33, 40]) * 1e-6; cs = par(c1, c2)
    return (f"{uF(c1)} and {uF(c2)} are connected in series. The equivalent capacitance is", cs, [c1 + c2, (c1 + c2) / 2, c1 * c2 * 1e6], "F",
            f"\\(C_s=\\dfrac{{C_1C_2}}{{C_1+C_2}}=\\)<span class='ans'>{uF(cs)}</span>.")

@tpl(7)
def t_cvdiv(r):
    c1, c2 = r.choice([2, 5, 10, 20]) * 1e-6, r.choice([3, 8, 30, 40]) * 1e-6; v = r.choice([50, 100, 120, 200]); v1 = v * c2 / (c1 + c2)
    return (f"{uF(c1)} (\\(C_1\\)) and {uF(c2)} in series across {V(v)}. The voltage across \\(C_1\\) is", v1, [v * c1 / (c1 + c2), v / 2, v], "V",
            f"Same charge: \\(v_1=V\\dfrac{{C_2}}{{C_1+C_2}}=\\)<span class='ans'>{V(v1)}</span>.")

@tpl(7)
def t_wc(r):
    c, v = r.choice([1, 2.2, 4.7, 10, 47, 100, 470]) * 1e-6, r.choice([5, 12, 25, 50, 100, 400]); w = 0.5 * c * v * v
    return (f"The energy stored in {uF(c)} charged to {V(v)} is", w, [c * v * v, 0.5 * c * v, c * v], "J",
            f"\\(w=\\tfrac12CV^2=\\)<span class='ans'>{eng(w, 'J')}</span>.")

@tpl(7)
def t_wl(r):
    L, i = r.choice([10e-3, 50e-3, 0.1, 0.5, 2]), r.choice([0.2, 0.5, 1, 2, 5]); w = 0.5 * L * i * i
    return (f"The energy stored in a {H(L)} inductor carrying {A(i)} is", w, [L * i * i, 0.5 * L * i, L * i], "J",
            f"\\(w=\\tfrac12LI^2=\\)<span class='ans'>{eng(w, 'J')}</span>.")

@tpl(7)
def t_icdv(r):
    c, rate = r.choice([0.1, 1, 2, 4.7, 10]) * 1e-6, r.choice([100, 500, 1000, 5000, 1e4]); i = c * rate
    return (f"The voltage across {uF(c)} rises at {sig(rate)} V/s. The capacitor current is", i, [rate / c * 1e-12, c / rate, i * 1000], "A",
            f"\\(i=C\\,dv/dt=\\)<span class='ans'>{A(i)}</span>.")

@tpl(7)
def t_vldi(r):
    L, rate = r.choice([5e-3, 20e-3, 0.1, 0.25, 1]), r.choice([10, 50, 100, 400, 1000]); v = L * rate
    return (f"The current in a {H(L)} inductor changes at {sig(rate)} A/s. The induced voltage is", v, [rate / L, L / rate, v * 2], "V",
            f"\\(v=L\\,di/dt=\\)<span class='ans'>{V(v)}</span>.")

@tpl(7)
def t_plate(r):
    A_ = r.choice([1e-4, 4e-4, 1e-3, 0.01]); d = r.choice([0.1e-3, 0.5e-3, 1e-3, 2e-3]); er = r.choice([1, 2.2, 4, 5, 6.5]); c = 8.854e-12 * er * A_ / d
    return (f"A parallel-plate capacitor has plate area {sig(A_ * 1e4)} cm², separation {sig(d * 1e3)} mm, and \\(\\varepsilon_r={er}\\). Its capacitance is", c, [c / er, 8.854e-12 * er * d / A_, c * 100], "F",
            f"\\(C=\\dfrac{{\\varepsilon_0\\varepsilon_rA}}{{d}}=\\dfrac{{(8.854\\times10^{{-12}})({er})({sig(A_)})}}{{{sig(d)}}}=\\)<span class='ans'>{uF(c)}</span>.")

@tpl(7)
def t_lpar(r):
    l1, l2, l3 = r.choice([10, 20, 30, 60]) * 1e-3, r.choice([15, 20, 40]) * 1e-3, r.choice([12, 24, 60]) * 1e-3
    lp = 1 / (1 / l1 + 1 / l2 + 1 / l3)
    return (f"Inductors of {H(l1)}, {H(l2)} and {H(l3)} (no coupling) are in parallel. The equivalent inductance is", lp, [l1 + l2 + l3, (l1 + l2 + l3) / 3, par(l1, l2) + l3], "H",
            f"\\(1/L=1/L_1+1/L_2+1/L_3\\Rightarrow L=\\)<span class='ans'>{H(lp)}</span>.")


# ─────────── M8 ───────────
@tpl(8)
def t_rc_v(r):
    vs, Rr, c = r.choice([5, 10, 12, 20, 24]), r.choice([1, 2.2, 4.7, 10, 22]) * 1e3, r.choice([1, 4.7, 10, 22, 47, 100]) * 1e-6
    tau = Rr * c; t = r.choice([0.5, 1, 1.5, 2, 3]) * tau * r.choice([1, 0.8, 1.2]); v = vs * (1 - math.exp(-t / tau))
    return (f"In the RC circuit, \\(V_s={vs}\\,\\mathrm V\\), \\(R={Ohm(Rr)[2:-2]}\\), \\(C={uF(c)[2:-2]}\\), and C starts uncharged. The capacitor voltage at \\(t=\\){eng(t, 's')} is" + FIG("rc", 300),
            v, [vs * math.exp(-t / tau), vs * (1 - math.exp(-t * tau)) if t * tau < 50 else vs * 0.5, vs * t / tau if t < tau else vs * 0.95], "V",
            f"\\(\\tau=RC={eng(tau, 's')[2:-2]}\\); \\(v_C=V_s(1-e^{{-t/\\tau}})={vs}(1-e^{{-{sig(t / tau)}}})=\\)<span class='ans'>{V(v)}</span>.")

@tpl(8)
def t_rc_t(r):
    vs, Rr, c = r.choice([10, 12, 15, 20]), r.choice([1, 4.7, 10, 47, 100]) * 1e3, r.choice([1, 2.2, 10, 22, 100]) * 1e-6
    frac = r.choice([0.5, 0.6, 0.75, 0.8, 0.9, 0.95]); tau = Rr * c; t = -tau * math.log(1 - frac)
    return (f"A {V(vs)} source charges {uF(c)} through {Ohm(Rr)} from 0 V. How long until \\(v_C={sig(vs * frac)}\\,\\mathrm V\\)?",
            t, [tau * frac, -tau * math.log(frac), tau / (1 - frac)], "s",
            f"\\(t=-\\tau\\ln\\left(1-\\dfrac{{v}}{{V_s}}\\right)=-{eng(tau, 's')[2:-2]}\\ln({sig(1 - frac)})=\\)<span class='ans'>{eng(t, 's')}</span>.")

@tpl(8)
def t_rc_dis(r):
    v0, Rr, c = r.choice([10, 50, 100, 200]), r.choice([10, 47, 100, 220]) * 1e3, r.choice([1, 10, 22, 47]) * 1e-6
    tau = Rr * c; t = tau * r.choice([0.5, 1, 2, 3]); v = v0 * math.exp(-t / tau)
    return (f"A capacitor charged to {V(v0)} discharges through {Ohm(Rr)}; \\(C=\\){uF(c)}. The voltage after {eng(t, 's')} is", v, [v0 * (1 - math.exp(-t / tau)), v0 * (1 - t / (5 * tau)), v0 / (t / tau + 1)], "V",
            f"\\(v=V_0e^{{-t/\\tau}}={v0}e^{{-{sig(t / tau)}}}=\\)<span class='ans'>{V(v)}</span>.")

@tpl(8)
def t_rc_tau(r):
    r1, r2, c = r.choice([2, 4, 6, 10]) * 1e3, r.choice([3, 4, 6, 12]) * 1e3, r.choice([10, 47, 100]) * 1e-6
    tau = par(r1, r2) * c
    return (f"After the source is removed, a capacitor of {uF(c)} sees {Ohm(r1)} and {Ohm(r2)} in parallel. The time constant is", tau, [(r1 + r2) * c, r1 * c, c / par(r1, r2) * 1e6], "s",
            f"\\(\\tau=R_{{Th}}C=({sig(par(r1, r2))}\\,\\Omega)({uF(c)[2:-2]})=\\)<span class='ans'>{eng(tau, 's')}</span>.")

@tpl(8)
def t_rl_i(r):
    vs, Rr, L = r.choice([10, 12, 24, 48]), r.choice([4, 6, 10, 20, 50]), r.choice([0.1, 0.2, 0.5, 1, 2])
    tau = L / Rr; t = tau * r.choice([0.5, 1, 2]); i = vs / Rr * (1 - math.exp(-t / tau))
    return (f"A {V(vs)} source is switched onto {Ohm(Rr)} in series with {H(L)}. The current at \\(t=\\){eng(t, 's')} is", i, [vs / Rr * math.exp(-t / tau), vs / Rr, vs * (1 - math.exp(-t * Rr * L)) / Rr if t * Rr * L < 20 else vs / Rr / 2], "A",
            f"\\(\\tau=L/R={eng(tau, 's')[2:-2]}\\); \\(i=\\dfrac{{V_s}}{{R}}(1-e^{{-t/\\tau}})=\\)<span class='ans'>{A(i)}</span>.")

@tpl(8)
def t_rl_vl(r):
    vs, Rr, L = r.choice([12, 24, 50, 100]), r.choice([10, 20, 50, 100]), r.choice([0.05, 0.1, 0.5, 1])
    tau = L / Rr; t = tau * r.choice([0.5, 1, 2]); v = vs * math.exp(-t / tau)
    return (f"A {V(vs)} source is switched onto {Ohm(Rr)} in series with {H(L)} (no initial current). The inductor voltage at \\(t=\\){eng(t, 's')} is", v, [vs * (1 - math.exp(-t / tau)), vs, vs / 2], "V",
            f"\\(v_L=V_se^{{-t/\\tau}}\\), \\(\\tau={eng(tau, 's')[2:-2]}\\): \\(v_L=\\)<span class='ans'>{V(v)}</span>.")

@tpl(8)
def t_rc_i0(r):
    vs, Rr = r.choice([5, 12, 24, 100]), R(r, 2, 4); i = vs / Rr
    return (f"An uncharged capacitor is switched through {Ohm(Rr)} onto {V(vs)}. The current at \\(t=0^+\\) is", i, [0.0001 * i if False else i / math.e, 0.632 * i, i * 5], "A",
            f"At \\(0^+\\) the capacitor acts as a short: \\(i=V_s/R=\\)<span class='ans'>{A(i)}</span>.")


# ─────────── M9 ───────────
@tpl(9)
def t_alpha(r):
    Rr, L = r.choice([10, 20, 40, 50, 100, 200]), r.choice([0.01, 0.05, 0.1, 0.2, 0.5]); a = Rr / (2 * L)
    return (f"A series RLC circuit has \\(R={Rr}\\,\\Omega\\) and \\(L=\\){H(L)}. The neper frequency \\(\\alpha\\) is (s⁻¹)", a, [Rr / L, Rr * 2 * L, 2 * L / Rr], None,
            f"\\(\\alpha=R/2L=\\)<span class='ans'>{sig(a)}</span> s⁻¹.")

@tpl(9)
def t_w0(r):
    L, c = r.choice([1e-3, 10e-3, 0.1, 0.5, 1]), r.choice([0.1, 1, 10, 25, 100]) * 1e-6; w = 1 / math.sqrt(L * c)
    return (f"With \\(L=\\){H(L)} and \\(C=\\){uF(c)}, the undamped natural frequency \\(\\omega_0\\) (rad/s) is", w, [1 / (L * c), w / (2 * math.pi), math.sqrt(L * c) * 1e6], None,
            f"\\(\\omega_0=1/\\sqrt{{LC}}=\\)<span class='ans'>{sig(w)}</span> rad/s.")

@tpl(9)
def t_wd(r):
    while True:
        Rr, L, c = r.choice([10, 20, 40, 60, 100]), r.choice([0.05, 0.1, 0.2]), r.choice([1, 5, 10, 20]) * 1e-6
        a, w0 = Rr / (2 * L), 1 / math.sqrt(L * c)
        if a < 0.9 * w0: break
    wd = math.sqrt(w0 * w0 - a * a)
    return (f"Series RLC: \\(R={Rr}\\,\\Omega\\), \\(L=\\){H(L)}, \\(C=\\){uF(c)}. The damped frequency \\(\\omega_d\\) (rad/s) is", wd, [math.sqrt(w0 * w0 + a * a), w0 - a, w0], None,
            f"\\(\\alpha={sig(a)}\\), \\(\\omega_0={sig(w0)}\\); \\(\\omega_d=\\sqrt{{\\omega_0^2-\\alpha^2}}=\\)<span class='ans'>{sig(wd)}</span> rad/s.")

@tpl(9)
def t_zeta(r):
    Rr, L, c = r.choice([5, 10, 50, 100, 200, 500]), r.choice([0.01, 0.1, 0.5]), r.choice([1, 10, 100]) * 1e-6
    z = (Rr / (2 * L)) * math.sqrt(L * c)
    return (f"Series RLC: \\(R={Rr}\\,\\Omega\\), \\(L=\\){H(L)}, \\(C=\\){uF(c)}. The damping ratio \\(\\zeta\\) is", z, [1 / z, z * 2, z * z], None,
            f"\\(\\zeta=\\alpha/\\omega_0=\\dfrac{{R}}{{2}}\\sqrt{{C/L}}=\\)<span class='ans'>{sig(z)}</span> ({'over' if z > 1 else 'under' if z < 1 else 'critically '}damped).")

@tpl(9)
def t_rcrit(r):
    L, c = r.choice([0.01, 0.1, 0.25, 1]), r.choice([1, 4, 10, 25, 100]) * 1e-6; rc = 2 * math.sqrt(L / c)
    return (f"For a series RLC with \\(L=\\){H(L)} and \\(C=\\){uF(c)}, the resistance for critical damping is", rc, [math.sqrt(L / c) / 2, math.sqrt(L / c), 2 * math.sqrt(c / L)], "\\Omega",
            f"\\(R_c=2\\sqrt{{L/C}}=\\)<span class='ans'>{Ohm(rc)}</span>.")

@tpl(9)
def t_palpha(r):
    Rr, c = r.choice([100, 200, 500, 1000, 2000]), r.choice([1, 2, 5, 10, 20]) * 1e-6; a = 1 / (2 * Rr * c)
    return (f"A parallel RLC has \\(R={Rr}\\,\\Omega\\) and \\(C=\\){uF(c)}. Its neper frequency \\(\\alpha\\) (s⁻¹) is", a, [Rr / (2 * c) * 1e-12 if False else 2 * a, 1 / (Rr * c), Rr * c * 1e3], None,
            f"\\(\\alpha=\\dfrac{{1}}{{2RC}}=\\)<span class='ans'>{sig(a)}</span> s⁻¹.")

@tpl(9)
def t_roots(r):
    while True:
        Rr, L, c = r.choice([100, 200, 300, 400, 500]), r.choice([0.1, 0.2, 0.5]), r.choice([10, 20, 50, 100]) * 1e-6
        a, w0 = Rr / (2 * L), 1 / math.sqrt(L * c)
        if a > 1.1 * w0: break
    d = math.sqrt(a * a - w0 * w0); s1 = -a + d
    return (f"Series RLC: \\(R={Rr}\\,\\Omega\\), \\(L=\\){H(L)}, \\(C=\\){uF(c)} (overdamped). The root with the smaller magnitude, \\(s_1\\), is", s1, [-a - d, -a, -w0], None,
            f"\\(\\alpha={sig(a)}\\), \\(\\omega_0={sig(w0)}\\); \\(s_{{1,2}}=-\\alpha\\pm\\sqrt{{\\alpha^2-\\omega_0^2}}\\): \\(s_1=\\)<span class='ans'>{sig(s1)}</span>, \\(s_2={sig(-a - d)}\\).")


# ─────────── M10 ───────────
@tpl(10)
def t_bridge(r):
    r1, r2, r3 = r.choice([100, 200, 500, 1000]), r.choice([150, 330, 470, 1000]), r.choice([220, 300, 680, 1200]); rx = r2 * r3 / r1
    return (f"A Wheatstone bridge balances with \\(R_1={r1}\\), \\(R_2={r2}\\), \\(R_3={r3}\\,\\Omega\\) as in the figure. The unknown \\(R_x\\) is" + FIG("bridge", 260),
            rx, [r1 * r3 / r2, r1 * r2 / r3, r2 * r1 / r3 + r3], "\\Omega", f"Balance: \\(R_x=\\dfrac{{R_2R_3}}{{R_1}}=\\)<span class='ans'>{Ohm(rx)}</span>.")

@tpl(10)
def t_bridge_out(r):
    v = r.choice([5, 10, 12]); r1, r2, r3, rx = 1000, 1000, 1000, r.choice([1050, 1100, 900, 1200])
    vcd = v * (r3 / (r1 + r3) - rx / (r2 + rx))
    return (f"A bridge with \\(R_1=R_2=R_3=1\\,\\mathrm{{k\\Omega}}\\) and \\(R_x={rx}\\,\\Omega\\) is fed by {V(v)}. The open-circuit voltage \\(V_{{cd}}\\) is" + FIG("bridge", 240),
            vcd, [-vcd, v * (rx - 1000) / 1000, v / 2], "V", f"\\(V_{{cd}}=V\\left(\\dfrac{{R_3}}{{R_1+R_3}}-\\dfrac{{R_x}}{{R_2+R_x}}\\right)=\\)<span class='ans'>{V(vcd)}</span>.")

@tpl(10)
def t_shunt(r):
    im, rm, i = r.choice([50e-6, 100e-6, 1e-3, 2e-3]), r.choice([50, 100, 500, 1000, 2000]), r.choice([0.1, 1, 5, 10])
    rsh = im * rm / (i - im)
    return (f"A {A(im)}, {Ohm(rm)} movement is to read {A(i)} full scale. The shunt resistance is", rsh, [im * rm / i * 1000, rm * (i - im) / im, rm / i], "\\Omega",
            f"\\(R_{{sh}}=\\dfrac{{I_mR_m}}{{I-I_m}}=\\)<span class='ans'>{Ohm(rsh)}</span>.")

@tpl(10)
def t_mult(r):
    im, rm, v = r.choice([50e-6, 100e-6, 1e-3]), r.choice([100, 500, 1000, 2000]), r.choice([10, 50, 100, 250])
    rs = v / im - rm
    return (f"A {A(im)}, {Ohm(rm)} movement is to read {V(v)} full scale. The series multiplier is", rs, [v / im, v / im + rm, v * im], "\\Omega",
            f"\\(R_s=\\dfrac{{V}}{{I_m}}-R_m=\\)<span class='ans'>{Ohm(rs)}</span>.")

@tpl(10)
def t_batt(r):
    e_, ri, rl = r.choice([1.5, 6, 9, 12, 24]), r.choice([0.05, 0.1, 0.2, 0.5, 1]), r.choice([1, 2, 4, 5, 10]); i = e_ / (ri + rl); vt = e_ - i * ri
    return (f"A battery with emf {V(e_)} and internal resistance {Ohm(ri)} supplies a {Ohm(rl)} load. The terminal voltage is", vt, [e_, e_ * ri / (ri + rl), e_ - e_ / rl * ri], "V",
            f"\\(I=\\dfrac{{E}}{{r+R_L}}={sig(i)}\\,\\mathrm A\\); \\(V=E-Ir=\\)<span class='ans'>{V(vt)}</span>.")

@tpl(10)
def t_cells(r):
    n, m, e_, ri, rl = r.choice([2, 3, 4]), r.choice([2, 3]), 1.5, r.choice([0.1, 0.2, 0.5]), r.choice([1, 2, 5])
    E, rr = n * e_, n * ri / m; i = E / (rr + rl)
    return (f"{m} parallel strings, each of {n} cells in series (each cell 1.5 V, {Ohm(ri)}), feed a {Ohm(rl)} load. The load current is", i, [n * m * e_ / (n * m * ri + rl), e_ / (ri / (n * m) + rl), E / (n * ri + rl)], "A",
            f"\\(E={n}\\times1.5={sig(E)}\\,\\mathrm V\\), \\(r=\\dfrac{{{n}({ri})}}{{{m}}}={sig(rr)}\\,\\Omega\\); \\(I=\\dfrac{{E}}{{r+R_L}}=\\)<span class='ans'>{A(i)}</span>.")

@tpl(10)
def t_ladder(r):
    a, b, c, d = r.choice([2, 4, 6]), r.choice([6, 12]), r.choice([2, 4, 8]), r.choice([4, 12, 6])
    req = a + par(b, c + d)
    return (f"A ladder: {a} Ω in series from the input, then {b} Ω to ground, then {c} Ω in series and {d} Ω to ground at the end. The input resistance is", req, [a + b + c + d, a + par(b, c) + d, par(a + b, c + d)], "\\Omega",
            f"From the far end: \\({c}+{d}={c + d}\\); in parallel with {b}: \\({sig(par(b, c + d))}\\); plus {a}: <span class='ans'>{Ohm(req)}</span>.")

@tpl(10)
def t_loading(r):
    v, r1, r2, rv = r.choice([10, 20, 50, 100]), r.choice([10e3, 100e3, 1e6]), r.choice([10e3, 100e3, 1e6]), r.choice([100e3, 1e6, 10e6])
    p = par(r2, rv); vm = v * p / (r1 + p)
    return (f"{V(v)} feeds \\(R_1=\\){Ohm(r1)} in series with \\(R_2=\\){Ohm(r2)}. A voltmeter of {Ohm(rv)} is placed across \\(R_2\\). It reads", vm, [v * r2 / (r1 + r2) if abs(v * r2 / (r1 + r2) - vm) > 1e-3 else vm * 1.2, v * rv / (r1 + rv), v / 2], "V",
            f"Meter in parallel: \\(R_2\\parallel R_V={Ohm(p)[2:-2]}\\); \\(V_m=V\\dfrac{{R_2\\parallel R_V}}{{R_1+R_2\\parallel R_V}}=\\)<span class='ans'>{V(vm)}</span>.")


# ─────────── assemble ───────────
def build():
    from circuits1_full import L as LESSONS        # full lesson text
    from circuits1_sheets import S as SHEETS       # formula sheet: every formula the lesson teaches
    from common import fgrid
    for n in LESSONS:
        M[n]["lesson"] = LESSONS[n]
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in SHEETS[n]])
    circuits1_figs.build_all()
    bank = Bank("circuits1", seed=2026)
    modules, finals = [], {"A": [], "B": [], "C": []}
    for n in range(1, 11):
        info, concepts, temps = M[n], C[n], T[n]
        assert len(concepts) >= 12, (n, len(concepts))
        rng = random.Random(1000 + n)
        cidx = list(range(len(concepts))); rng.shuffle(cidx)

        def comp(k, base):
            t = temps[k % len(temps)]
            q, right, wrong, unit, sol = t(rng)
            return bank.mcq_num(base, n, q, right, wrong, unit, sol)

        items = [bank.add(f"C1-M{n}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]) for i in cidx[:6]]
        items += [comp(k, f"C1-M{n}") for k in range(14)]
        # interleave concept and computed for a natural flow
        items = [items[i] for i in [0, 6, 7, 1, 8, 9, 2, 10, 11, 3, 12, 13, 4, 14, 15, 5, 16, 17, 18, 19]]
        modules.append({"n": n, "title": info["title"], "short": info["short"], "ref": info.get("ref", ""), "goals": info["goals"],
                        "lesson": info["lesson"], "formulas": info["formulas"], "items": items})
        rest = cidx[6:]
        for s, F in enumerate("ABC"):
            for i in rest[s * 2: s * 2 + 2]:
                finals[F].append(bank.add(f"C1-F{F}", n, concepts[i][0], concepts[i][1], 0, concepts[i][2]))
            for k in range(8):
                finals[F].append(comp(k + 3 * s, f"C1-F{F}"))
    sheet = "".join(f'<h3>M{m["n"]}. {m["title"]}</h3>{m["formulas"]}' for m in modules)
    write_course({"slug": "circuits1", "code": "ELEN 013", "title": "Circuits 1",
                  "ref": "Alexander & Sadiku, Fundamentals of Electric Circuits; Hayt, Kemmerly & Durbin",
                  "kind": "course", "sheet": sheet, "modules": modules,
                  "legacy": {"key": "circuits1-tracker-v1", "fmt": "mark"},
                  "finals": [{"id": F, "items": finals[F]} for F in "ABC"]})


if __name__ == "__main__":
    build()

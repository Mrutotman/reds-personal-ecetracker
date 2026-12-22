r"""Build content/phys2/course.js — Physics 2 (PHYS 107).
  python3 tools/courses/phys2.py
References: Young & Freedman, University Physics; Serway & Jewett.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import box, fgrid, assemble, sig, eng

g, k_, e_, me, h_, c_, NA, R_g, kB = 9.81, 8.99e9, 1.602e-19, 9.109e-31, 6.626e-34, 3e8, 6.022e23, 8.314, 1.381e-23
eps0, mu0, sigma = 8.854e-12, 4 * math.pi * 1e-7, 5.67e-8
M, C, T = {}, {}, {n: [] for n in range(1, 11)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def num(q, right, wrong, unit, sol): return ("num", q, right, wrong, unit, sol)
A = lambda v, u=None: f"<span class='ans'>{eng(v, u) if u else sig(v)}</span>"
rad, deg = math.radians, math.degrees

# ═══ M1 ═══
M[1] = dict(title="Temperature, thermal expansion and calorimetry", short="Temperature, calorimetry", ref="Young & Freedman Ch. 17",
  goals=["Convert temperature scales.", "Compute linear, area and volume expansion.", "Solve calorimetry problems with phase changes."],
  lesson=r"""
<p>\(T_K=T_C+273.15\), \(T_F=\tfrac95T_C+32\), \(T_R=T_F+459.67\). Expansion: \(\Delta L=\alpha L_0\Delta T\), \(\Delta A=2\alpha A_0\Delta T\), \(\Delta V=\beta V_0\Delta T\) (\(\beta=3\alpha\) for solids). Water is densest at 4 °C.</p>
<p>Calorimetry: \(\sum Q=0\) with \(Q=mc\Delta T\) and \(Q=\pm mL\). Water: \(c=4186\,\mathrm{J/kg\,K}\), ice \(2090\), steam \(2010\); \(L_f=334\,\mathrm{kJ/kg}\), \(L_v=2256\,\mathrm{kJ/kg}\). 1 cal = 4.186 J; 1 BTU = 1055 J.</p>
""" + box("example", "Worked example", r"""<p>0.1 kg of ice at 0 °C is dropped into 0.5 kg of water at 40 °C. Heat to melt ice: 33.4 kJ; water can give \(0.5(4186)(40)=83.7\,\mathrm{kJ}\). Final: \(0.5(4186)(40-T)=33\,400+0.1(4186)T\Rightarrow T=\)<span class="ans">20.0 °C</span>.</p>"""),
  formulas=fgrid([("Kelvin", r"T_K=T_C+273.15"), ("Linear", r"\Delta L=\alpha L_0\Delta T"), ("Volume", r"\Delta V=\beta V_0\Delta T"), ("Heat", r"Q=mc\Delta T"), ("Latent", r"Q=mL"), ("Balance", r"\sum Q=0"), ("Conduction", r"H=\frac{kA\,\Delta T}{L}"), ("Series layers", r"H=\frac{\Delta T}{\sum L_i/(k_iA)}"), ("Convection", r"H=hA\,\Delta T"), ("Radiation", r"P=e\sigma AT^4"), ("Net radiation", r"P=e\sigma A(T^4-T_s^4)"), ("Wien", r"\lambda_{max}T=2.898\times10^{-3}\ \mathrm{m\,K}")]))
C[1] = [
 (r"Water has its maximum density at", ["4 °C", "0 °C", "100 °C", "−4 °C"], r"Anomalous expansion."),
 (r"A hole in a metal plate, when the plate is heated,", ["gets larger", "gets smaller", "stays the same", "closes"], r"Expands like the material."),
 (r"One calorie equals", ["4.186 J", "1 J", "1055 J", "4186 J"], r"Definition."),
 (r"The area expansion coefficient is about", [r"\(2\alpha\)", r"\(\alpha\)", r"\(3\alpha\)", r"\(\alpha^2\)"], r"Two dimensions."),
 (r"A temperature difference of 1 K equals a difference of", ["1 °C", "1.8 °C", "273 °C", "0.556 °C"], r"Same size degree."),
 (r"Heat required for a phase change at constant temperature is called", ["latent heat", "specific heat", "heat capacity", "enthalpy of mixing"], r"Hidden heat."),
 (r"Rankine temperature is related to Fahrenheit by", [r"\(T_R=T_F+459.67\)", r"\(T_R=T_F+273\)", r"\(T_R=1.8T_F\)", r"\(T_R=T_F-32\)"], r"Absolute Fahrenheit."),
 (r"Which has the larger specific heat?", ["water", "copper", "iron", "lead"], r"4186 J/kg·K."),
 (r"In a calorimetry problem with no losses, the algebraic sum of heats is", ["zero", "positive", "negative", "the mass"], r"Conservation."),
 (r"One BTU raises 1 lb of water by", ["1 °F", "1 °C", "1 K", "10 °F"], r"Definition."),
 (r"The latent heat of vaporization of water is about", ["2256 kJ/kg", "334 kJ/kg", "4186 kJ/kg", "540 kJ/kg"], r"Also 540 cal/g."),
 (r"Bimetallic strips bend when heated because the metals have different", ["expansion coefficients", "densities", "specific heats", "conductivities"], r"Unequal expansion."),
]
@tpl(1)
def t_ktoc(r):
    tf = r.choice([-40, 32, 68, 98.6, 212, 451]); tk = (tf - 32) * 5 / 9 + 273.15
    return num(f"{tf} °F in kelvin is", tk, [(tf - 32) * 5 / 9, tf + 273.15, (tf + 459.67)], None, f"\\(T_C=\\tfrac59(T_F-32)\\); \\(T_K=T_C+273.15=\\){A(tk)} K.")
@tpl(1)
def t_vol(r):
    V0, beta, dT = r.choice([1, 2, 5, 10]), r.choice([(207e-6, "water"), (950e-6, "gasoline"), (182e-6, "mercury")]), r.choice([10, 20, 30]); dV = beta[0] * V0 * dT
    return num(f"{V0} L of {beta[1]} (β = {sig(beta[0] * 1e6)}×10⁻⁶ /K) warms by {dT} K. Volume increase (mL):", dV * 1000, [dV * 3000, dV, dV * 1000 / 3], None, f"\\(\\Delta V=\\beta V_0\\Delta T=\\){A(dV * 1000)} mL.")
@tpl(1)
def t_mixice(r):
    mi, mw, Tw = r.choice([0.05, 0.1]), r.choice([0.5, 1]), r.choice([40, 50, 60]); Tf = (mw * 4186 * Tw - mi * 334e3) / (4186 * (mw + mi))
    return num(f"{mi} kg of ice at 0 °C melts in {mw} kg of water at {Tw} °C. Final temperature (°C):", Tf, [(mw * Tw) / (mw + mi), Tw - mi * 334e3 / (mw * 4186), (Tw) / 2], None,
               f"\\(m_wc(T_w-T)=m_iL_f+m_icT\\Rightarrow T=\\){A(Tf)} °C.")
@tpl(1)
def t_cal(r):
    mm, c, Tm, mw, Tw = r.choice([0.2, 0.5]), r.choice([(385, "copper"), (900, "aluminum"), (450, "iron")]), r.choice([100, 150, 200]), r.choice([0.5, 1]), r.choice([20, 25])
    Tf = (mm * c[0] * Tm + mw * 4186 * Tw) / (mm * c[0] + mw * 4186)
    return num(f"A {mm} kg {c[1]} block (c = {c[0]}) at {Tm} °C is dropped into {mw} kg of water at {Tw} °C. Final temperature (°C):", Tf, [(Tm + Tw) / 2, (mm * Tm + mw * Tw) / (mm + mw), Tf + 8], None,
               f"\\(T=\\dfrac{{m_mc_mT_m+m_wc_wT_w}}{{m_mc_m+m_wc_w}}=\\){A(Tf)} °C.")
@tpl(1)
def t_steam(r):
    m = r.choice([0.1, 0.2, 0.5]); Q = m * (4186 * 80 + 2256e3)
    return num(f"Heat to turn {m} kg of water at 20 °C completely into steam at 100 °C:", Q, [m * 2256e3, m * 4186 * 80, m * (4186 * 100 + 2256e3)], "J", f"\\(Q=mc(80)+mL_v=\\){A(Q, 'J')}.")

# ═══ M2 ═══
M[2] = dict(title="Laws of thermodynamics and heat engines", short="Thermodynamics, engines", ref="Young & Freedman Ch. 18–20",
  goals=["Use the ideal gas law.", "Apply the first law to isobaric, isochoric, isothermal and adiabatic processes.", "Compute efficiency of engines, Carnot limits, COP and entropy change."],
  lesson=r"""
<p>Ideal gas \(pV=nRT\), \(R=8.314\,\mathrm{J/mol\,K}\). First law \(\Delta U=Q-W\) (W by the gas). Work: isobaric \(p\Delta V\); isothermal \(nRT\ln(V_2/V_1)\); isochoric 0; adiabatic \(pV^\gamma=\) const, \(Q=0\).</p>
<p>Monatomic ideal gas \(U=\tfrac32nRT\), \(\gamma=5/3\); diatomic \(\gamma=7/5\). Engine efficiency \(e=W/Q_H=1-Q_C/Q_H\). Carnot \(e_C=1-T_C/T_H\) (kelvin). Refrigerator \(COP=Q_C/W\le T_C/(T_H-T_C)\). Entropy \(\Delta S=Q/T\) (reversible, constant T).</p>
""" + box("example", "Worked example", r"""<p>An engine between 500 K and 300 K: \(e_C=1-300/500=\)<span class="ans">40%</span>. Isothermal expansion of 1 mol at 300 K to double volume: \(W=8.314(300)\ln2=1729\,\mathrm J\).</p>"""),
  formulas=fgrid([("Ideal gas", r"pV=nRT"), ("First law", r"\Delta U=Q-W"), ("Isothermal", r"W=nRT\ln\frac{V_2}{V_1}"), ("Adiabatic", r"pV^\gamma=c"), ("Carnot", r"e=1-\frac{T_C}{T_H}"), ("Otto", r"e=1-\frac{1}{r^{\gamma-1}}"), ("Diesel", r"e=1-\frac{1}{r^{\gamma-1}}\frac{r_c^\gamma-1}{\gamma(r_c-1)}"), ("Brayton", r"e=1-\frac{1}{r_p^{(\gamma-1)/\gamma}}"), ("COP", r"\frac{Q_C}{W}"), ("Entropy", r"\Delta S=\frac QT")]))
C[2] = [
 (r"In an isothermal process of an ideal gas, \(\Delta U\) is", ["zero", "Q", "−W", "maximum"], r"U depends on T only."),
 (r"In an adiabatic process", [r"\(Q=0\)", r"\(W=0\)", r"\(\Delta U=0\)", r"\(\Delta T=0\)"], r"No heat exchange."),
 (r"In an isochoric process, the work done by the gas is", ["zero", r"\(p\Delta V\)", "Q", r"\(nR\Delta T\)"], r"No volume change."),
 (r"The second law implies no heat engine can have", ["100% efficiency", "positive work", "a cold reservoir", "a cycle"], r"Kelvin-Planck."),
 (r"Carnot efficiency depends only on", ["the reservoir temperatures", "the working substance", "the engine size", "the pressure"], r"\(1-T_C/T_H\)."),
 (r"Temperatures in the Carnot formula must be in", ["kelvin", "Celsius", "Fahrenheit", "any unit"], r"Absolute scale."),
 (r"The entropy of an isolated system", ["never decreases", "always decreases", "stays zero", "oscillates"], r"Second law."),
 (r"γ for a monatomic ideal gas is", ["5/3", "7/5", "4/3", "1"], r"\(C_p/C_v\)."),
 (r"The universal gas constant R is about", ["8.314 J/mol·K", "1.381×10⁻²³ J/K", "6.022×10²³ /mol", "0.0821 J/mol·K"], r"Also 0.0821 L·atm/mol·K."),
 (r"The zeroth law of thermodynamics defines", ["temperature (thermal equilibrium)", "energy conservation", "entropy", "absolute zero"], r"Transitivity of equilibrium."),
 (r"The third law says absolute zero is", ["unattainable in a finite number of steps", "easily reached", "0 °C", "where entropy is maximum"], r"Third law."),
 (r"A refrigerator's coefficient of performance is", [r"\(Q_C/W\)", r"\(W/Q_C\)", r"\(Q_H/Q_C\)", r"\(1-T_C/T_H\)"], r"Heat removed per work."),
]
@tpl(2)
def t_carnot(r):
    TH, TC = r.choice([400, 500, 600, 800, 1000]), r.choice([273, 300, 320, 350]); e = (1 - TC / TH) * 100
    return num(f"The maximum efficiency (%) of an engine between {TH} K and {TC} K is", e, [TC / TH * 100, (TH - TC) / TC * 100, e / 2], None, f"\\(e=1-T_C/T_H=\\){A(e)}%.")
@tpl(2)
def t_iso(r):
    n, T_, ratio = r.choice([1, 2, 3]), r.choice([273, 300, 400]), r.choice([2, 3, 4, 0.5]); W = n * R_g * T_ * math.log(ratio)
    return num(f"{n} mol of ideal gas expands isothermally at {T_} K to {ratio} times its volume. Work done by the gas (J):", W, [n * R_g * T_ * ratio, n * R_g * T_ * (ratio - 1), n * R_g * T_], None, f"\\(W=nRT\\ln(V_2/V_1)=\\){A(W)} J.")
@tpl(2)
def t_pv(r):
    n, T_, V = r.choice([1, 2, 0.5]), r.choice([273, 300, 350]), r.choice([0.01, 0.02, 0.0224, 0.05]); p = n * R_g * T_ / V
    return num(f"{n} mol of ideal gas at {T_} K occupies {sig(V * 1000)} L. Its pressure is", p, [n * R_g * T_ / (V * 1000), n * R_g * T_ * V, p / 101325], "Pa", f"\\(p=nRT/V=\\){A(p, 'Pa')}.")
@tpl(2)
def t_eff(r):
    QH, W = r.choice([1000, 2000, 5000]), r.choice([200, 300, 500, 800]); QC = QH - W
    return num(f"An engine takes {QH} J from the hot reservoir and does {W} J of work per cycle. Heat rejected (J):", QC, [QH + W, W, QH], None, f"\\(Q_C=Q_H-W=\\){A(QC)} J; \\(e={sig(W / QH * 100)}\\%\\).")
@tpl(2)
def t_cop(r):
    TC, TH = r.choice([253, 263, 268, 273]), r.choice([293, 300, 303, 313]); cop = TC / (TH - TC)
    return num(f"The maximum COP of a refrigerator between {TC} K and {TH} K is", cop, [TH / (TH - TC), (TH - TC) / TC, 1 - TC / TH], None, f"\\(COP=T_C/(T_H-T_C)=\\){A(cop)}.")
@tpl(2)
def t_entropy(r):
    m = r.choice([0.1, 0.5, 1]); dS = m * 334e3 / 273.15
    return num(f"The entropy change (J/K) when {m} kg of ice melts at 0 °C is", dS, [m * 334e3 / 273.15 * 273.15 / 100, m * 334e3, m * 334e3 / 373.15], None, f"\\(\\Delta S=mL_f/T=\\){A(dS)} J/K.")

# ═══ M3 ═══
M[3] = dict(title="Electric charge, field and Gauss's law", short="Electric field, Gauss", ref="Young & Freedman Ch. 21–22",
  goals=["Add Coulomb forces and fields as vectors.", "Use Gauss's law for spheres, lines and planes."],
  lesson=r"""
<p>Coulomb \(F=k\dfrac{|q_1q_2|}{r^2}\); field \(\vec E=\vec F/q_0\). Superpose vectorially. Dipole moment \(p=qd\).</p>
<p>Gauss: \(\oint\vec E\cdot d\vec A=Q_{enc}/\varepsilon_0\). Results: point/sphere (outside) \(E=kQ/r^2\); infinite line \(E=\dfrac{\lambda}{2\pi\varepsilon_0r}\); infinite plane \(E=\dfrac{\sigma}{2\varepsilon_0}\); conductor surface \(E=\sigma/\varepsilon_0\); inside a conductor \(E=0\); inside a uniformly charged solid sphere \(E=kQr/R^3\).</p>
""" + box("example", "Worked example", r"""<p>Line charge 2 nC/m, field 10 cm away: \(\frac{2\times10^{-9}}{2\pi(8.854\times10^{-12})(0.1)}=\)<span class="ans">359.5 N/C</span>.</p>"""),
  formulas=fgrid([("Gauss", r"\Phi_E=\frac{Q_{enc}}{\varepsilon_0}"), ("Line", r"E=\frac{\lambda}{2\pi\varepsilon_0r}"), ("Plane", r"E=\frac{\sigma}{2\varepsilon_0}"), ("Conductor surface", r"E=\frac\sigma{\varepsilon_0}"), ("Inside sphere", r"E=\frac{kQr}{R^3}")]))
C[3] = [
 (r"The electric flux through a closed surface depends only on", ["the enclosed charge", "the surface shape", "charges outside", "the surface area"], r"Gauss's law."),
 (r"The field of an infinite charged plane", ["does not depend on distance", "falls as 1/r", "falls as 1/r²", "is zero"], r"\(\sigma/2\varepsilon_0\)."),
 (r"The field of an infinite line charge falls off as", [r"\(1/r\)", r"\(1/r^2\)", r"\(1/r^3\)", "constant"], r"Cylindrical Gauss surface."),
 (r"Excess charge on a conductor resides", ["on its outer surface", "uniformly through its volume", "at its center", "nowhere"], r"Field inside is 0."),
 (r"Inside a uniformly charged solid sphere, E grows", ["linearly with r", "as 1/r²", "is zero", "as r²"], r"\(kQr/R^3\)."),
 (r"The flux through a closed surface with no enclosed charge is", ["zero", "positive", "negative", "infinite"], r"In = out."),
 (r"ε₀ is about", [r"\(8.854\times10^{-12}\) C²/N·m²", r"\(8.99\times10^9\)", r"\(4\pi\times10^{-7}\)", r"\(1.6\times10^{-19}\)"], r"Permittivity of free space."),
 (r"Electric field lines never", ["cross each other", "start on positive charges", "end on negative charges", "bend"], r"Unique direction."),
 (r"A dipole in a uniform field experiences", ["a torque but no net force", "a net force only", "no torque", "no effect"], r"Equal and opposite forces."),
 (r"Charge is quantized in units of", ["e = 1.602×10⁻¹⁹ C", "1 C", "the electron mass", "the proton mass"], r"Millikan."),
 (r"Just outside a conductor's surface, E equals", [r"\(\sigma/\varepsilon_0\)", r"\(\sigma/2\varepsilon_0\)", "0", r"\(k\sigma\)"], r"Perpendicular to the surface."),
 (r"Two charges +q and −q form a", ["dipole", "quadrupole", "monopole", "capacitor"], r"Definition."),
]
@tpl(3)
def t_line(r):
    lam, d = r.choice([1, 2, 5, 10]) * 1e-9, r.choice([0.05, 0.1, 0.2, 0.5]); E = lam / (2 * math.pi * eps0 * d)
    return num(f"The field {sig(d * 100)} cm from a long line charge of {sig(lam * 1e9)} nC/m is", E, [lam / (4 * math.pi * eps0 * d ** 2), E * 2, lam / (eps0 * d)], "N/C", f"\\(E=\\dfrac{{\\lambda}}{{2\\pi\\varepsilon_0r}}=\\){A(E)} N/C.")
@tpl(3)
def t_plane(r):
    sg = r.choice([1, 2, 5, 10]) * 1e-6; E = sg / (2 * eps0)
    return num(f"The field near a large plane with surface charge {sig(sg * 1e6)} µC/m² is", E, [sg / eps0, sg / (4 * math.pi * eps0), E / 2], "N/C", f"\\(E=\\sigma/2\\varepsilon_0=\\){A(E, 'N/C')}.")
@tpl(3)
def t_flux(r):
    q = r.choice([1, 2, 5, 10]) * 1e-9; F = q / eps0
    return num(f"The electric flux through a closed surface enclosing {sig(q * 1e9)} nC is (N·m²/C)", F, [q * eps0 * 1e21, k_ * q, F / (4 * math.pi)], None, f"\\(\\Phi=Q/\\varepsilon_0=\\){A(F)} N·m²/C.")
@tpl(3)
def t_net(r):
    q1, q2, d = r.choice([2, 3, 4]) * 1e-6, r.choice([2, 3, 5]) * 1e-6, r.choice([0.2, 0.4, 0.6]); E = k_ * (q1 - q2) / (d / 2) ** 2
    return num(f"Charges +{sig(q1 * 1e6)} µC and +{sig(q2 * 1e6)} µC are {d} m apart. The field magnitude at the midpoint is", abs(E) if E else 1, [k_ * (q1 + q2) / (d / 2) ** 2, k_ * abs(q1 - q2) / d ** 2, k_ * (q1 + q2) / d ** 2], "N/C",
               f"Fields point opposite: \\(E=k|q_1-q_2|/(d/2)^2=\\){A(abs(E), 'N/C')}.")
@tpl(3)
def t_inside(r):
    Q, R, rr = r.choice([1, 2, 5]) * 1e-9, r.choice([0.1, 0.2]), None
    rr = R / r.choice([2, 4]); E = k_ * Q * rr / R ** 3
    return num(f"A solid sphere of radius {R} m carries {sig(Q * 1e9)} nC spread uniformly. The field at r = {sig(rr)} m is", E, [k_ * Q / rr ** 2, k_ * Q / R ** 2, 0.5 * E], "N/C", f"\\(E=kQr/R^3=\\){A(E)} N/C.")

# ═══ M4 ═══
M[4] = dict(title="Electric potential and capacitance", short="Potential, capacitance", ref="Young & Freedman Ch. 23–24",
  goals=["Compute potential and potential energy of charge systems.", "Combine capacitors; find stored energy.", "Include dielectrics."],
  lesson=r"""
<p>\(V=kq/r\) (scalar, add algebraically). \(U=kq_1q_2/r\). \(E=-dV/dx\).</p>
<p>\(C=Q/V\); parallel plate \(C=\kappa\varepsilon_0A/d\); isolated sphere \(C=4\pi\varepsilon_0R\). Parallel: \(C=\sum C_i\); series: \(1/C=\sum1/C_i\). Energy \(U=\tfrac12CV^2=\tfrac{Q^2}{2C}\); energy density \(u=\tfrac12\varepsilon_0E^2\).</p>
""" + box("example", "Worked example", r"""<p>3 µF and 6 µF in series across 12 V: \(C=2\,\mu\mathrm F\), \(Q=24\,\mu\mathrm C\), energy \(\tfrac12(2\mu)(144)=\)<span class="ans">144 µJ</span>.</p>"""),
  formulas=fgrid([("Potential", r"V=\frac{kq}r"), ("PE of pair", r"U=\frac{kq_1q_2}{r}"), ("Plate", r"C=\frac{\kappa\varepsilon_0A}d"), ("Series", r"\frac1C=\sum\frac1{C_i}"), ("Energy", r"U=\tfrac12CV^2"), ("Density", r"u=\tfrac12\varepsilon_0E^2")]))
C[4] = [
 (r"Electric potential is a", ["scalar", "vector", "tensor", "constant"], r"Adds algebraically."),
 (r"A dielectric inserted into an isolated charged capacitor makes the voltage", ["decrease", "increase", "stay the same", "zero"], r"C up, Q fixed."),
 (r"Capacitors in parallel have the same", ["voltage", "charge", "capacitance", "energy"], r"Connected across the same nodes."),
 (r"Capacitors in series have the same", ["charge", "voltage", "capacitance", "energy"], r"Same current path."),
 (r"The capacitance of an isolated sphere of radius R is", [r"\(4\pi\varepsilon_0R\)", r"\(\varepsilon_0R\)", r"\(R/4\pi\varepsilon_0\)", r"\(4\pi\varepsilon_0R^2\)"], r"\(V=kQ/R\)."),
 (r"The electric field points toward", ["lower potential", "higher potential", "zero potential", "perpendicular to V"], r"\(E=-\nabla V\)."),
 (r"The energy stored per volume in an electric field is", [r"\(\tfrac12\varepsilon_0E^2\)", r"\(\varepsilon_0E\)", r"\(\tfrac12E^2\)", r"\(\varepsilon_0E^2\)"], r"Energy density."),
 (r"The unit of capacitance is the", ["farad", "henry", "coulomb", "ohm"], r"C/V."),
 (r"Dielectric constant κ of a vacuum is", ["1", "0", "8.85", "∞"], r"Reference."),
 (r"Halving the plate separation of a parallel-plate capacitor (fixed V) makes stored energy", ["double", "half", "four times", "unchanged"], r"C doubles."),
 (r"A positive charge released from rest moves toward", ["lower potential", "higher potential", "zero field", "the nearest conductor"], r"Loses potential energy."),
 (r"The potential at the midpoint of +q and −q (equal magnitudes) is", ["zero", "2kq/r", "kq/r", "undefined"], r"Contributions cancel."),
]
@tpl(4)
def t_series(r):
    c1, c2, V = r.choice([2, 3, 4, 6]), r.choice([3, 6, 12]), r.choice([6, 12, 24]); Cs = c1 * c2 / (c1 + c2); U = 0.5 * Cs * 1e-6 * V * V
    return num(f"{c1} µF and {c2} µF capacitors are in series across {V} V. The stored energy is", U, [0.5 * (c1 + c2) * 1e-6 * V * V, Cs * 1e-6 * V * V, 0.5 * Cs * 1e-6 * V], "J", f"\\(C={sig(Cs)}\\,\\mu\\mathrm F\\); \\(U=\\tfrac12CV^2=\\){A(U, 'J')}.")
@tpl(4)
def t_par(r):
    cs = [r.choice([1, 2, 4.7]), r.choice([2, 3, 10]), r.choice([0.5, 1, 6])]; Cp = sum(cs)
    return num(f"Capacitors of {cs[0]}, {cs[1]} and {cs[2]} µF are in parallel. The equivalent (µF) is", Cp, [1 / sum(1 / c for c in cs), Cp / 3, max(cs)], None, f"\\(C=\\sum C_i=\\){A(Cp)} µF.")
@tpl(4)
def t_diel(r):
    A_, d, kap = r.choice([0.01, 0.02, 0.05]), r.choice([0.1, 0.5, 1]) * 1e-3, r.choice([2.1, 3.5, 4.5, 6]); C_ = kap * eps0 * A_ / d
    return num(f"A capacitor with plates of {A_} m², {sig(d * 1e3)} mm apart, filled with dielectric κ = {kap}, has capacitance", C_, [eps0 * A_ / d, C_ / kap ** 2, kap * eps0 * d / A_], "F", f"\\(C=\\kappa\\varepsilon_0A/d=\\){A(C_, 'F')}.")
@tpl(4)
def t_upair(r):
    q1, q2, d = r.choice([1, 2, 3]) * 1e-6, r.choice([-2, 2, 4]) * 1e-6, r.choice([0.1, 0.2, 0.5]); U = k_ * q1 * q2 / d
    return num(f"The potential energy (J) of charges {sig(q1 * 1e6)} µC and {sig(q2 * 1e6)} µC separated by {d} m is", U, [k_ * q1 * q2 / d ** 2, -U, U / 2], None, f"\\(U=kq_1q_2/r=\\){A(U)} J.")
@tpl(4)
def t_vsum(r):
    q1, q2, d1, d2 = r.choice([1, 2, 3]) * 1e-9, r.choice([-1, -2, 4]) * 1e-9, r.choice([0.1, 0.2]), r.choice([0.3, 0.4]); V = k_ * (q1 / d1 + q2 / d2)
    return num(f"Point P is {d1} m from a {sig(q1 * 1e9)} nC charge and {d2} m from a {sig(q2 * 1e9)} nC charge. The potential at P (V):", V, [k_ * (q1 / d1 ** 2 + q2 / d2 ** 2), k_ * (abs(q1) / d1 + abs(q2) / d2), k_ * (q1 + q2) / (d1 + d2)], None, f"\\(V=k\\sum q_i/r_i=\\){A(V)} V.")

# ═══ M5 ═══
M[5] = dict(title="Current, resistance and DC circuits", short="Current, DC circuits", ref="Young & Freedman Ch. 25–26",
  goals=["Relate current to drift velocity and resistivity.", "Analyze series-parallel and Kirchhoff circuits.", "Analyze RC charging."],
  lesson=r"""
<p>\(I=nqv_dA\); \(R=\rho L/A\); \(\rho_T=\rho_0[1+\alpha(T-T_0)]\). EMF with internal resistance: \(V=\varepsilon-Ir\). Power \(P=I^2R=V^2/R\).</p>
<p>Series \(R=\sum R_i\); parallel \(1/R=\sum1/R_i\). Kirchhoff: junction rule (charge), loop rule (energy). RC: \(\tau=RC\); charging \(q=Q(1-e^{-t/\tau})\).</p>
""" + box("example", "Worked example", r"""<p>Copper wire, 1 mm² cross-section, 2 A, \(n=8.5\times10^{28}\,\mathrm{m^{-3}}\): \(v_d=\frac{2}{8.5\times10^{28}(1.602\times10^{-19})(10^{-6})}=\)<span class="ans">0.147 mm/s</span>.</p>"""),
  formulas=fgrid([("Drift", r"I=nqv_dA"), ("Resistance", r"R=\rho\frac LA"), ("Terminal V", r"V=\varepsilon-Ir"), ("Power", r"P=I^2R"), ("RC", r"\tau=RC")]))
C[5] = [
 (r"Drift velocity of electrons in a wire is typically", ["fractions of a mm/s", "the speed of light", "about 1 km/s", "zero"], r"Very slow."),
 (r"Kirchhoff's junction rule is based on conservation of", ["charge", "energy", "momentum", "mass"], r"KCL."),
 (r"Kirchhoff's loop rule is based on conservation of", ["energy", "charge", "momentum", "current"], r"KVL."),
 (r"Resistivity of metals with temperature", ["increases", "decreases", "stays constant", "drops to zero"], r"More scattering."),
 (r"A battery's terminal voltage is less than its emf when", ["current flows", "it is open-circuited", "it is new", "it is ideal"], r"Internal drop."),
 (r"The unit of resistivity is", ["Ω·m", "Ω/m", "S", "Ω"], r"From \(R=\rho L/A\)."),
 (r"Adding a resistor in parallel to a circuit makes the total resistance", ["decrease", "increase", "unchanged", "zero"], r"More paths."),
 (r"Bulbs in series: if one burns out, the others", ["go out", "get brighter", "stay the same", "flicker"], r"Open circuit."),
 (r"An ideal ammeter has", ["zero resistance", "infinite resistance", "1 Ω", "equal resistance to the load"], r"No drop."),
 (r"A capacitor charges to 63% of its final voltage in", ["one time constant", "two time constants", "5τ", "τ/2"], r"\(1-e^{-1}\)."),
 (r"Superconductors have", ["zero resistance below a critical temperature", "infinite resistance", "negative resistance", "constant resistance"], r"Definition."),
 (r"The power delivered to a resistor is", [r"\(I^2R\)", r"\(IR^2\)", r"\(V/R\)", r"\(I/R\)"], r"Joule heating."),
]
@tpl(5)
def t_drift(r):
    I, A_ = r.choice([1, 2, 5, 10]), r.choice([0.5, 1, 2.5]) * 1e-6; vd = I / (8.5e28 * e_ * A_)
    return num(f"Copper (n = 8.5×10²⁸ m⁻³) wire of cross-section {sig(A_ * 1e6)} mm² carries {I} A. Drift speed:", vd, [I / (8.5e28 * A_), vd * 1e3, vd / 10], "m/s", f"\\(v_d=I/nqA=\\){A(vd, 'm/s')}.")
@tpl(5)
def t_term(r):
    E, ri, R = r.choice([6, 9, 12]), r.choice([0.2, 0.5, 1]), r.choice([2, 4, 10]); V = E * R / (R + ri)
    return num(f"A {E} V battery with internal resistance {ri} Ω drives a {R} Ω load. Terminal voltage (V):", V, [E, E - E / R * ri, E * ri / (R + ri)], None, f"\\(I=E/(R+r)\\), \\(V=E-Ir=\\){A(V)} V.")
@tpl(5)
def t_sp(r):
    E, R1, R2, R3 = r.choice([12, 24]), r.choice([2, 4]), r.choice([6, 12]), r.choice([3, 6, 12]); Req = R1 + R2 * R3 / (R2 + R3); I = E / Req
    return num(f"A {E} V source feeds {R1} Ω in series with ({R2} Ω ∥ {R3} Ω). Source current (A):", I, [E / (R1 + R2 + R3), E / R1, E / (R2 * R3 / (R2 + R3))], None, f"\\(R={sig(Req)}\\,\\Omega\\); \\(I=\\){A(I)} A.")
@tpl(5)
def t_rho(r):
    rho, L_, d = r.choice([(1.72e-8, "copper"), (2.82e-8, "aluminum"), (1.0e-6, "nichrome")]), r.choice([1, 10, 100]), r.choice([0.5, 1, 2]); R = rho[0] * L_ / (math.pi * (d * 1e-3) ** 2 / 4)
    return num(f"Resistance of a {L_} m {rho[1]} wire (ρ = {sig(rho[0])} Ω·m), diameter {d} mm:", R, [R / 4, R * 4, rho[0] * L_ / (d * 1e-3)], "\\Omega", f"\\(R=\\rho L/A=\\){A(R, '\\Omega')}.")
@tpl(5)
def t_rcq(r):
    Rr, Cc, E, n = r.choice([1e3, 10e3]), r.choice([10e-6, 100e-6]), r.choice([9, 12]), r.choice([1, 2, 3]); q = Cc * E * (1 - math.exp(-n))
    return num(f"An RC circuit (R = {sig(Rr)} Ω, C = {sig(Cc * 1e6)} µF) charges from a {E} V source. Charge after {n} time constant(s):", q, [Cc * E, Cc * E * math.exp(-n), q / 2], "C", f"\\(q=CE(1-e^{{-{n}}})=\\){A(q, 'C')}.")

# ═══ M6 ═══
M[6] = dict(title="Magnetic fields and forces", short="Magnetic fields", ref="Young & Freedman Ch. 27–28",
  goals=["Use the Lorentz force and circular orbits.", "Compute torque on current loops.", "Use Biot-Savart and Ampère results."],
  lesson=r"""
<p>\(\vec F=q\vec v\times\vec B\); \(r=\dfrac{mv}{qB}\); cyclotron frequency \(f=\dfrac{qB}{2\pi m}\). Wire: \(\vec F=I\vec L\times\vec B\). Loop torque \(\tau=NIAB\sin\theta\); magnetic moment \(\mu=NIA\).</p>
<p>Fields: long wire \(\frac{\mu_0I}{2\pi r}\); loop center \(\frac{\mu_0NI}{2R}\); solenoid \(\mu_0nI\); toroid \(\frac{\mu_0NI}{2\pi r}\). Velocity selector: \(v=E/B\). Hall voltage \(V_H=\dfrac{IB}{nqt}\).</p>
""" + box("example", "Worked example", r"""<p>A 50-turn, 10 cm × 5 cm coil with 2 A in a 0.3 T field: max torque \(=50(2)(0.005)(0.3)=\)<span class="ans">0.15 N·m</span>.</p>"""),
  formulas=fgrid([("Lorentz", r"F=qvB\sin\theta"), ("Orbit", r"r=\frac{mv}{qB}"), ("Cyclotron", r"f=\frac{qB}{2\pi m}"), ("Loop torque", r"\tau=NIAB\sin\theta"), ("Loop center", r"B=\frac{\mu_0NI}{2R}"), ("Selector", r"v=E/B")]))
C[6] = [
 (r"The cyclotron frequency of a charged particle depends on", ["q, B and m (not speed)", "its speed", "its radius", "its kinetic energy"], r"\(qB/2\pi m\)."),
 (r"A velocity selector passes particles with speed", [r"\(E/B\)", r"\(B/E\)", r"\(EB\)", r"\(\sqrt{E/B}\)"], r"qE = qvB."),
 (r"The torque on a current loop is maximum when its plane is", ["parallel to B", "perpendicular to B", "at 45°", "irrelevant"], r"Moment ⟂ B."),
 (r"The magnetic moment of a coil is", [r"\(NIA\)", r"\(NIB\)", r"\(IA/N\)", r"\(NIAB\)"], r"Definition."),
 (r"The Hall effect can determine", ["the sign of the charge carriers", "resistance only", "capacitance", "the speed of light"], r"Polarity of V_H."),
 (r"The field at the center of a circular loop is", [r"\(\mu_0I/2R\)", r"\(\mu_0I/2\pi R\)", r"\(\mu_0nI\)", "zero"], r"Biot-Savart."),
 (r"Ampère's law relates", ["the line integral of B to enclosed current", "flux to charge", "emf to flux change", "force to current"], r"\(\oint B\cdot dl=\mu_0I\)."),
 (r"A magnetic field cannot change a charged particle's", ["speed", "direction", "path curvature", "momentum direction"], r"Force ⟂ v."),
 (r"The field inside a toroid", ["varies as 1/r", "is uniform everywhere", "is zero", "grows with r"], r"\(\mu_0NI/2\pi r\)."),
 (r"Ferromagnetic materials have", ["large positive susceptibility", "small negative susceptibility", "zero susceptibility", "negative permeability"], r"Iron, nickel, cobalt."),
 (r"Diamagnetic materials are", ["weakly repelled by magnets", "strongly attracted", "unaffected", "permanent magnets"], r"Negative susceptibility."),
 (r"The Earth's magnetic field is about", ["50 µT", "1 T", "50 mT", "1 nT"], r"0.5 gauss."),
]
@tpl(6)
def t_cyc(r):
    B = r.choice([0.1, 0.5, 1, 1.5]); f = e_ * B / (2 * math.pi * 1.673e-27)
    return num(f"The cyclotron frequency of a proton (m = 1.673×10⁻²⁷ kg) in a {B} T field is", f, [e_ * B / 1.673e-27, f * 2, f / 2 / math.pi], "Hz", f"\\(f=qB/2\\pi m=\\){A(f, 'Hz')}.")
@tpl(6)
def t_loop(r):
    N, I, a, b, B = r.choice([10, 50, 100]), r.choice([0.5, 1, 2]), r.choice([0.05, 0.1]), r.choice([0.05, 0.1, 0.2]), r.choice([0.1, 0.3, 0.5]); tau = N * I * a * b * B
    return num(f"A {N}-turn {sig(a * 100)} cm × {sig(b * 100)} cm coil carries {I} A in a {B} T field. Maximum torque (N·m):", tau, [I * a * b * B, N * I * B, tau * 2], None, f"\\(\\tau=NIAB=\\){A(tau)} N·m.")
@tpl(6)
def t_eorbit(r):
    V, B = r.choice([100, 500, 1000]), r.choice([1e-3, 5e-3, 0.01]); v = math.sqrt(2 * e_ * V / me); R = me * v / (e_ * B)
    return num(f"An electron accelerated through {V} V enters a {sig(B * 1e3)} mT field perpendicularly. Orbit radius:", R, [me * v / (e_ * B) * 2, me / (e_ * B), R / 10], "m", f"\\(v=\\sqrt{{2eV/m}}={sig(v)}\\); \\(r=mv/eB=\\){A(R, 'm')}.")
@tpl(6)
def t_selector(r):
    E, B = r.choice([1e3, 5e3, 1e4, 2e4]), r.choice([0.01, 0.05, 0.1]); v = E / B
    return num(f"In a velocity selector with E = {sig(E)} V/m and B = {B} T, the undeflected speed is", v, [B / E, E * B, v / 10], "m/s", f"\\(v=E/B=\\){A(v, 'm/s')}.")
@tpl(6)
def t_loopB(r):
    N, I, R = r.choice([1, 10, 50, 100]), r.choice([1, 2, 5]), r.choice([0.05, 0.1, 0.2]); B = mu0 * N * I / (2 * R)
    return num(f"The field at the center of a {N}-turn circular coil of radius {R} m carrying {I} A is", B, [mu0 * N * I / (2 * math.pi * R), mu0 * I / (2 * R), B * 2], "T", f"\\(B=\\mu_0NI/2R=\\){A(B, 'T')}.")
@tpl(6)
def t_pwires(r):
    I1, I2, d = r.choice([5, 10, 20]), r.choice([5, 10, 15]), r.choice([0.01, 0.05, 0.1]); f = mu0 * I1 * I2 / (2 * math.pi * d)
    return num(f"Two long parallel wires {sig(d * 100)} cm apart carry {I1} A and {I2} A. The force per meter between them is", f, [mu0 * I1 * I2 / d, f * 2, mu0 * (I1 + I2) / (2 * math.pi * d)], "N/m", f"\\(F/L=\\mu_0I_1I_2/2\\pi d=\\){A(f, 'N/m')}.")

# ═══ M7 ═══
M[7] = dict(title="Electromagnetic induction: Faraday and Lenz", short="EM induction", ref="Young & Freedman Ch. 29",
  goals=["Compute induced emf from changing flux and motion.", "Determine induced current direction with Lenz's law.", "Analyze generators and eddy currents."],
  lesson=r"""
<p>Flux \(\Phi=BA\cos\theta\). Faraday \(\varepsilon=-N\dfrac{d\Phi}{dt}\). Motional \(\varepsilon=BLv\). Rotating coil (generator): \(\varepsilon=NBA\omega\sin\omega t\), peak \(NBA\omega\).</p>
<p>Lenz: induced current produces a field opposing the change. Eddy currents (magnetic braking) dissipate energy; laminated cores reduce them.</p>
""" + box("example", "Worked example", r"""<p>A 100-turn coil of 0.02 m² spinning at 60 Hz in 0.5 T: peak emf \(=100(0.5)(0.02)(2\pi\cdot60)=\)<span class="ans">377 V</span>.</p>"""),
  formulas=fgrid([("Flux", r"\Phi=BA\cos\theta"), ("Faraday", r"\varepsilon=-N\frac{d\Phi}{dt}"), ("Motional", r"\varepsilon=BLv"), ("Generator", r"\varepsilon_{max}=NBA\omega")]))
C[7] = [
 (r"The induced emf in a coil is proportional to", ["the rate of change of flux", "the flux itself", "the resistance", "the current"], r"Faraday."),
 (r"The minus sign in Faraday's law expresses", ["Lenz's law", "Ohm's law", "Coulomb's law", "Ampère's law"], r"Opposition."),
 (r"Laminating transformer cores reduces", ["eddy current losses", "hysteresis to zero", "copper losses", "flux"], r"Breaks current loops."),
 (r"A generator converts", ["mechanical to electrical energy", "electrical to mechanical", "heat to electricity", "light to electricity"], r"Induction."),
 (r"A magnet falling through a copper tube falls", ["slower than free fall", "faster", "at g", "not at all"], r"Eddy current braking."),
 (r"Doubling the rotation speed of a generator makes its peak emf", ["double", "half", "four times", "unchanged"], r"\(\propto\omega\)."),
 (r"No emf is induced in a loop when", ["the flux through it is constant", "it moves in a uniform field without flux change", "both", "neither"], r"Need dΦ/dt ≠ 0."),
 (r"The unit of magnetic flux, weber, equals", ["T·m²", "T/m²", "V/s", "A·m"], r"Also V·s."),
 (r"An AC generator's output is", ["sinusoidal", "constant", "square", "triangular"], r"\(\sin\omega t\)."),
 (r"A rod moving parallel to B develops", ["no emf", "maximum emf", "BLv", "half BLv"], r"No flux cut."),
 (r"Induction stoves heat pans by", ["eddy currents", "infrared radiation", "convection", "microwaves"], r"Changing B in the pan."),
 (r"The emf of a rotating coil is maximum when its plane is", ["parallel to B", "perpendicular to B", "at 45°", "always"], r"Flux changing fastest."),
]
@tpl(7)
def t_gen(r):
    N, B, A_, f = r.choice([50, 100, 200]), r.choice([0.1, 0.2, 0.5]), r.choice([0.01, 0.02, 0.05]), r.choice([50, 60]); e = N * B * A_ * 2 * math.pi * f
    return num(f"A {N}-turn coil of area {A_} m² rotates at {f} Hz in a {B} T field. Peak emf:", e, [N * B * A_ * f, B * A_ * 2 * math.pi * f, e / math.sqrt(2)], "V", f"\\(\\varepsilon=NBA\\omega=\\){A(e, 'V')}.")
@tpl(7)
def t_fl(r):
    N, A_, B1, B2, dt = r.choice([20, 50, 100]), r.choice([0.01, 0.04]), r.choice([0.1, 0.5]), r.choice([0, 0.2, 1]), r.choice([0.01, 0.05, 0.1]); e = N * abs(B2 - B1) * A_ / dt
    if e == 0: B2 = B1 + 0.3; e = N * abs(B2 - B1) * A_ / dt
    return num(f"The field through a {N}-turn coil (area {A_} m²) changes from {B1} T to {sig(B2)} T in {dt} s. Average emf magnitude:", e, [abs(B2 - B1) * A_ / dt, N * B2 * A_ / dt, e * dt], "V", f"\\(|\\varepsilon|=N|\\Delta B|A/\\Delta t=\\){A(e, 'V')}.")
@tpl(7)
def t_rodI(r):
    B, L_, v, R = r.choice([0.2, 0.5, 1]), r.choice([0.2, 0.5]), r.choice([2, 5, 10]), r.choice([1, 2, 5]); I = B * L_ * v / R
    return num(f"A {L_} m rod slides at {v} m/s on rails in a {B} T field; the circuit resistance is {R} Ω. Induced current (A):", I, [B * L_ * v, B * v / (L_ * R), I * R * R], None, f"\\(I=BLv/R=\\){A(I)} A.")
@tpl(7)
def t_flux(r):
    B, A_, th = r.choice([0.2, 0.5, 1]), r.choice([0.01, 0.05, 0.1]), r.choice([0, 30, 60]); P = B * A_ * math.cos(rad(th))
    return num(f"A {A_} m² loop is in a {B} T field; the field makes {th}° with the loop's normal. Flux:", P, [B * A_ * math.sin(rad(th)) if th else P / 2, B * A_, B / A_ / 100], "Wb", f"\\(\\Phi=BA\\cos\\theta=\\){A(P, 'Wb')}.")
@tpl(7)
def t_power(r):
    B, L_, v, R = r.choice([0.5, 1]), r.choice([0.5, 1]), r.choice([2, 4]), r.choice([1, 2, 4]); P = (B * L_ * v) ** 2 / R
    return num(f"A {L_} m rod moves at {v} m/s in a {B} T field on rails closed by {R} Ω. Power dissipated (W):", P, [B * L_ * v / R, (B * L_ * v) ** 2 * R, P / 2], None, f"\\(P=\\varepsilon^2/R=(BLv)^2/R=\\){A(P)} W.")

# ═══ M8 ═══
M[8] = dict(title="Inductance and AC circuits", short="Inductance, AC", ref="Young & Freedman Ch. 30–31",
  goals=["Use self- and mutual inductance and energy in inductors.", "Analyze RL, LC and RLC circuits with reactance and impedance.", "Use transformers and rms values."],
  lesson=r"""
<p>\(\varepsilon=-L\,di/dt\); solenoid \(L=\mu_0N^2A/l\); energy \(\tfrac12LI^2\). RL: \(\tau=L/R\). LC: \(\omega=1/\sqrt{LC}\).</p>
<p>AC: \(V_{rms}=V_m/\sqrt2\). \(X_L=\omega L\), \(X_C=1/\omega C\), \(Z=\sqrt{R^2+(X_L-X_C)^2}\), \(\tan\phi=(X_L-X_C)/R\). Average power \(V_{rms}I_{rms}\cos\phi\). Resonance \(f_0=\frac{1}{2\pi\sqrt{LC}}\). Transformer \(V_s/V_p=N_s/N_p\).</p>
""" + box("example", "Worked example", r"""<p>R = 30 Ω, \(X_L=60\), \(X_C=20\,\Omega\) on 120 V rms: \(Z=50\,\Omega\), \(I=2.4\,\mathrm A\), \(P=2.4^2(30)=\)<span class="ans">172.8 W</span>.</p>"""),
  formulas=fgrid([("Solenoid L", r"L=\frac{\mu_0N^2A}{l}"), ("Energy", r"U=\tfrac12LI^2"), ("Impedance", r"Z=\sqrt{R^2+(X_L-X_C)^2}"), ("Power", r"P=V_{rms}I_{rms}\cos\phi"), ("Resonance", r"f_0=\frac1{2\pi\sqrt{LC}}"), ("Transformer", r"\frac{V_s}{V_p}=\frac{N_s}{N_p}")]))
C[8] = [
 (r"An inductor opposes changes in", ["current", "voltage", "resistance", "charge"], r"Back emf."),
 (r"The unit of inductance is the", ["henry", "farad", "tesla", "weber"], r"V·s/A."),
 (r"At resonance in a series RLC circuit, the impedance equals", ["R", "zero", r"\(X_L\)", "infinity"], r"Reactances cancel."),
 (r"The rms value of a sinusoid is its peak divided by", [r"\(\sqrt2\)", "2", r"\(\pi\)", r"\(\sqrt3\)"], r"0.707."),
 (r"Capacitive reactance decreases as frequency", ["increases", "decreases", "stays the same", "goes to zero"], r"\(1/\omega C\)."),
 (r"A step-up transformer increases", ["voltage", "power", "frequency", "current"], r"Power conserved (ideal)."),
 (r"Energy stored in an inductor is", [r"\(\tfrac12LI^2\)", r"\(LI^2\)", r"\(\tfrac12LI\)", r"\(\tfrac12CV^2\)"], r"Magnetic field energy."),
 (r"The power factor of an RLC circuit is", [r"\(\cos\phi=R/Z\)", r"\(\sin\phi\)", r"\(Z/R\)", r"\(X/R\)"], r"Real over apparent."),
 (r"An LC circuit oscillates at", [r"\(1/\sqrt{LC}\) rad/s", r"\(\sqrt{LC}\)", r"\(LC\)", r"\(1/LC\)"], r"Energy sloshes between L and C."),
 (r"In an inductive circuit, current", ["lags voltage", "leads voltage", "is in phase", "is zero"], r"ELI."),
 (r"Doubling the turns of a solenoid (same length) makes L", ["four times", "double", "half", "unchanged"], r"\(N^2\)."),
 (r"Power lines use high voltage to reduce", [r"\(I^2R\) losses", "voltage", "frequency", "resistance"], r"Lower current."),
]
@tpl(8)
def t_z(r):
    R, XL, XC, V = r.choice([30, 40, 60]), r.choice([60, 80, 100]), r.choice([20, 40, 50]), r.choice([110, 120, 220]); Z = math.hypot(R, XL - XC); I = V / Z
    return num(f"A series circuit has R = {R} Ω, X_L = {XL} Ω, X_C = {XC} Ω on {V} V rms. rms current (A):", I, [V / (R + XL + XC), V / R, V / math.hypot(R, XL + XC)], None, f"\\(Z={sig(Z)}\\,\\Omega\\); \\(I=V/Z=\\){A(I)} A.")
@tpl(8)
def t_pw(r):
    R, XL, XC, V = r.choice([30, 40]), r.choice([60, 70, 80]), r.choice([20, 40]), r.choice([120, 220]); Z = math.hypot(R, XL - XC); P = (V / Z) ** 2 * R
    return num(f"R = {R} Ω, X_L = {XL} Ω, X_C = {XC} Ω in series on {V} V rms. Average power (W):", P, [V * V / Z, V * V / R, (V / Z) ** 2 * Z], None, f"\\(P=I^2R=\\){A(P)} W.")
@tpl(8)
def t_res(r):
    L_, C_ = r.choice([1e-3, 10e-3, 0.1]), r.choice([1e-9, 10e-9, 1e-6]); f = 1 / (2 * math.pi * math.sqrt(L_ * C_))
    return num(f"Resonant frequency of L = {eng(L_, 'H')} and C = {eng(C_, 'F')}:", f, [1 / math.sqrt(L_ * C_), f * 2 * math.pi, 1 / (2 * math.pi * L_ * C_) / 1e6], "Hz", f"\\(f_0=1/2\\pi\\sqrt{{LC}}=\\){A(f, 'Hz')}.")
@tpl(8)
def t_solL(r):
    N, d, l = r.choice([100, 200, 500, 1000]), r.choice([0.01, 0.02, 0.05]), r.choice([0.1, 0.2, 0.5]); L_ = mu0 * N * N * math.pi * d * d / 4 / l
    return num(f"Inductance of a {N}-turn solenoid, {sig(d * 100)} cm diameter, {l} m long (air core):", L_, [mu0 * N * math.pi * d * d / 4 / l, L_ * 4, mu0 * N * N * d / l], "H", f"\\(L=\\mu_0N^2A/l=\\){A(L_, 'H')}.")
@tpl(8)
def t_xfmr(r):
    Np, Ns, Vp = r.choice([100, 500, 1000, 2000]), r.choice([50, 100, 4000, 10000]), r.choice([120, 220, 240]); Vs = Vp * Ns / Np
    return num(f"A transformer with {Np} primary and {Ns} secondary turns has {Vp} V on the primary. Secondary voltage:", Vs, [Vp * Np / Ns, Vp, Vp * (Ns / Np) ** 2], "V", f"\\(V_s=V_pN_s/N_p=\\){A(Vs, 'V')}.")
@tpl(8)
def t_ul(r):
    L_, I = r.choice([0.1, 0.5, 2]), r.choice([1, 2, 5, 10]); U = 0.5 * L_ * I * I
    return num(f"Energy stored in a {L_} H inductor carrying {I} A:", U, [L_ * I * I, 0.5 * L_ * I, L_ * I], "J", f"\\(U=\\tfrac12LI^2=\\){A(U)} J.")

# ═══ M9 ═══
M[9] = dict(title="Geometric and wave optics", short="Optics", ref="Young & Freedman Ch. 33–36",
  goals=["Apply reflection, refraction and lens/mirror equations.", "Analyze interference (double slit, thin films) and diffraction.", "Use Malus's law and Brewster's angle."],
  lesson=r"""
<p>Snell \(n_1\sin\theta_1=n_2\sin\theta_2\); \(\frac1f=\frac1{d_o}+\frac1{d_i}\); lensmaker \(\frac1f=(n-1)\left(\frac1{R_1}-\frac1{R_2}\right)\).</p>
<p>Double slit bright \(d\sin\theta=m\lambda\). Single slit dark \(a\sin\theta=m\lambda\). Grating \(d\sin\theta=m\lambda\) with \(d=1/N\). Thin film (one phase flip): bright \(2nt=(m+\tfrac12)\lambda\). Resolution \(\theta=1.22\lambda/D\).</p>
<p>Polarization: Malus \(I=I_0\cos^2\theta\) (unpolarized through first polarizer: \(I_0/2\)). Brewster \(\tan\theta_B=n_2/n_1\).</p>
""" + box("example", "Worked example", r"""<p>A grating with 600 lines/mm and 500 nm light: \(d=1.667\,\mu\mathrm m\); first order \(\sin\theta=0.3\Rightarrow\theta=\)<span class="ans">17.46°</span>.</p>"""),
  formulas=fgrid([("Lensmaker", r"\frac1f=(n-1)\Big(\frac1{R_1}-\frac1{R_2}\Big)"), ("Grating", r"d\sin\theta=m\lambda"), ("Single slit dark", r"a\sin\theta=m\lambda"), ("Malus", r"I=I_0\cos^2\theta"), ("Brewster", r"\tan\theta_B=\frac{n_2}{n_1}"), ("Rayleigh", r"\theta=1.22\frac\lambda D")]))
C[9] = [
 (r"Unpolarized light through an ideal polarizer keeps", ["half its intensity", "all its intensity", "a quarter", "none"], r"Average of cos²."),
 (r"At Brewster's angle, the reflected light is", ["completely polarized", "unpolarized", "absent", "doubled"], r"Parallel component vanishes."),
 (r"In single-slit diffraction, a narrower slit makes the central maximum", ["wider", "narrower", "unchanged", "disappear"], r"\(\sin\theta=\lambda/a\)."),
 (r"Thin-film colors (soap bubbles) are due to", ["interference", "diffraction only", "dispersion", "polarization"], r"Path difference."),
 (r"Diffraction is most noticeable when the opening is", ["comparable to the wavelength", "much larger than λ", "zero", "infinite"], r"Scale."),
 (r"A grating with more lines per mm spreads the spectrum", ["more", "less", "the same", "not at all"], r"Smaller d."),
 (r"Resolving power of a telescope improves with", ["larger aperture", "longer wavelength", "smaller aperture", "dimmer light"], r"\(1.22\lambda/D\)."),
 (r"Light reflecting from a medium of higher index undergoes a phase shift of", ["180°", "90°", "0°", "45°"], r"Half wavelength."),
 (r"Coherent sources have", ["a constant phase difference", "equal amplitude only", "different frequencies", "random phase"], r"Needed for stable interference."),
 (r"Two polarizers at 90° transmit", ["no light", "half the light", "all the light", "a quarter"], r"\(\cos^290^\circ=0\)."),
 (r"The lensmaker equation relates focal length to", ["the index and surface radii", "object distance", "magnification", "wavelength only"], r"Lens design."),
 (r"Rainbows are produced mainly by", ["dispersion and internal reflection", "diffraction", "polarization", "interference only"], r"Water droplets."),
]
@tpl(9)
def t_grating(r):
    N, lam, m = r.choice([300, 500, 600, 800]), r.choice([450, 500, 589, 633]), r.choice([1, 2]); d = 1e-3 / N; s = m * lam * 1e-9 / d
    if s >= 1: m = 1; s = lam * 1e-9 / d
    th = deg(math.asin(s))
    return num(f"A grating with {N} lines/mm is lit by {lam} nm light. The order-{m} angle (°) is", th, [deg(math.asin(min(.99, lam * 1e-9 / d / 2))), s * 57.3 * 1.2, 90 - th], None, f"\\(d={sig(d * 1e6)}\\,\\mu\\mathrm m\\); \\(\\sin\\theta=m\\lambda/d\\Rightarrow\\theta=\\){A(th)}°.")
@tpl(9)
def t_malus(r):
    I0, th = r.choice([100, 200, 400, 800]), r.choice([30, 45, 60]); I = I0 / 2 * math.cos(rad(th)) ** 2
    return num(f"Unpolarized light of intensity {I0} W/m² passes two polarizers at {th}° to each other. Transmitted intensity (W/m²):", I, [I0 * math.cos(rad(th)) ** 2, I0 / 2 * math.cos(rad(th)), I0 / 2], None, f"\\(I=\\tfrac{{I_0}}{{2}}\\cos^2\\theta=\\){A(I)} W/m².")
@tpl(9)
def t_brew(r):
    n = r.choice([1.33, 1.5, 1.6, 2.42]); th = deg(math.atan(n))
    return num(f"Brewster's angle (°) for light in air reflecting off a surface of n = {n}:", th, [deg(math.asin(1 / n)), 90 - th, deg(math.atan(1 / n)) + 5], None, f"\\(\\tan\\theta_B=n\\Rightarrow\\theta_B=\\){A(th)}°.")
@tpl(9)
def t_single(r):
    lam, a = r.choice([500, 600, 633]) * 1e-9, r.choice([0.02, 0.05, 0.1]) * 1e-3; L_ = r.choice([1, 2]); w = 2 * lam * L_ / a
    return num(f"Light of {sig(lam * 1e9)} nm passes a {sig(a * 1e3)} mm slit; screen {L_} m away. Width of the central maximum:", w, [lam * L_ / a, 4 * lam * L_ / a, lam * a / L_], "m", f"\\(w=2\\lambda L/a=\\){A(w, 'm')}.")
@tpl(9)
def t_lensmaker(r):
    n, R1, R2 = r.choice([1.5, 1.6]), r.choice([10, 20, 30]), r.choice([-10, -20, -30, 40, 60]); f = 1 / ((n - 1) * (1 / R1 - 1 / R2))
    if R1 == R2 or 1 / R1 + 1 / R2 == 0: R2 = -R1 - 5; f = 1 / ((n - 1) * (1 / R1 - 1 / R2))
    return num(f"A lens (n = {n}) has R₁ = {R1} cm and R₂ = {R2} cm. Its focal length (cm) is", f, [1 / ((n - 1) * (1 / R1 + 1 / R2)), 1 / (n * (1 / R1 - 1 / R2)), f * 2], None, f"\\(\\tfrac1f=(n-1)(\\tfrac1{{R_1}}-\\tfrac1{{R_2}})\\Rightarrow f=\\){A(f)} cm.")
@tpl(9)
def t_rayleigh(r):
    lam, D = r.choice([500, 550, 600]) * 1e-9, r.choice([0.005, 0.1, 1, 2.4]); th = 1.22 * lam / D
    return num(f"The angular resolution (rad) of a {D} m aperture at {sig(lam * 1e9)} nm is", th, [lam / D, th * 2, 1.22 * D / lam * 1e-12], None, f"\\(\\theta=1.22\\lambda/D=\\){A(th)} rad.")

# ═══ M10 ═══
M[10] = dict(title="Modern physics: atomic, nuclear and condensed matter", short="Modern physics", ref="Young & Freedman Ch. 37–44",
  goals=["Use photon energy, the photoelectric effect and de Broglie wavelength.", "Apply the Bohr model of hydrogen.", "Handle radioactive decay, binding energy and basic band theory."],
  lesson=r"""
<p>Photon \(E=hf=hc/\lambda\) (\(hc=1240\,\mathrm{eV\,nm}\)). Photoelectric \(K_{max}=hf-\phi\). de Broglie \(\lambda=h/p\). Relativity: \(\gamma=1/\sqrt{1-v^2/c^2}\), \(E=mc^2\).</p>
<p>Bohr hydrogen: \(E_n=-13.6/n^2\) eV, \(r_n=0.0529n^2\) nm. Transition photon \(\Delta E=13.6(1/n_f^2-1/n_i^2)\).</p>
<p>Decay \(N=N_0e^{-\lambda t}\), \(T_{1/2}=\ln2/\lambda\). Mass defect: binding energy \(=\Delta m(931.5\,\mathrm{MeV/u})\). Alpha: A − 4, Z − 2; beta-minus: Z + 1.</p>
<p>Solids: conductors (overlapping bands), insulators (large gap), semiconductors (~1 eV: Si 1.1 eV, Ge 0.67 eV). Doping: n-type (donors, e.g. P), p-type (acceptors, e.g. B).</p>
""" + box("example", "Worked example", r"""<p>A 500 nm photon: \(E=1240/500=\)<span class="ans">2.48 eV</span>. Hydrogen 3 → 2: \(13.6(1/4-1/9)=1.889\,\mathrm{eV}\Rightarrow\lambda=656\,\mathrm{nm}\) (red Hα).</p>"""),
  formulas=fgrid([("Photon", r"E=\frac{hc}{\lambda}=\frac{1240}{\lambda[\mathrm{nm}]}\,\mathrm{eV}"), ("Photoelectric", r"K=hf-\phi"), ("de Broglie", r"\lambda=\frac hp"), ("Bohr", r"E_n=-\frac{13.6}{n^2}\,\mathrm{eV}"), ("Decay", r"N=N_0e^{-\lambda t}"), ("Mass–energy", r"1\,\mathrm u=931.5\,\mathrm{MeV}")]))
C[10] = [
 (r"The photoelectric effect shows that light", ["comes in quanta (photons)", "is a wave only", "has no energy", "travels slower in vacuum"], r"Einstein 1905."),
 (r"Increasing light intensity (above threshold) increases", ["the number of photoelectrons", "their maximum KE", "the work function", "the threshold frequency"], r"More photons."),
 (r"The ground-state energy of hydrogen is", ["−13.6 eV", "13.6 eV", "−3.4 eV", "0"], r"Bohr."),
 (r"Alpha decay reduces the mass number by", ["4", "2", "1", "0"], r"Helium nucleus."),
 (r"Beta-minus decay increases the atomic number by", ["1", "2", "0", "4"], r"Neutron → proton."),
 (r"Gamma decay changes", ["neither A nor Z", "A only", "Z only", "both"], r"Photon emission."),
 (r"The band gap of silicon is about", ["1.1 eV", "0.01 eV", "5.5 eV", "13.6 eV"], r"Semiconductor."),
 (r"Doping silicon with phosphorus creates a", ["n-type semiconductor", "p-type semiconductor", "insulator", "superconductor"], r"Extra electron (donor)."),
 (r"Doping silicon with boron creates a", ["p-type semiconductor", "n-type semiconductor", "conductor", "insulator"], r"Acceptor (hole)."),
 (r"1 atomic mass unit is equivalent to", ["931.5 MeV", "1 MeV", "13.6 eV", "0.511 MeV"], r"E = mc²."),
 (r"The de Broglie wavelength of a particle is", [r"\(h/p\)", r"\(p/h\)", r"\(hc/E\) always", r"\(h/m\)"], r"Matter waves."),
 (r"Nuclear fusion releases energy when", ["light nuclei combine", "heavy nuclei split", "electrons orbit", "neutrons decay"], r"Binding energy per nucleon rises toward iron."),
]
@tpl(10)
def t_photon(r):
    lam = r.choice([200, 400, 500, 600, 700, 1000]); E = 1240 / lam
    return num(f"The energy (eV) of a {lam} nm photon is", E, [lam / 1240, 1240 * lam / 1e5, E * 2], None, f"\\(E=1240/\\lambda=\\){A(E)} eV.")
@tpl(10)
def t_pe(r):
    lam, phi = r.choice([200, 250, 300, 400]), r.choice([(2.3, "sodium"), (4.3, "zinc"), (2.1, "cesium")]); K = 1240 / lam - phi[0]
    return num(f"Light of {lam} nm hits {phi[1]} (work function {phi[0]} eV). Maximum photoelectron KE (eV):", K, [1240 / lam, 1240 / lam + phi[0], phi[0]], None, f"\\(K=hc/\\lambda-\\phi=\\){A(K)} eV.")
@tpl(10)
def t_bohr(r):
    ni, nf = r.choice([(3, 2), (4, 2), (2, 1), (3, 1), (5, 2)]); dE = 13.6 * (1 / nf ** 2 - 1 / ni ** 2); lam = 1240 / dE
    return num(f"Wavelength (nm) emitted when hydrogen drops from n = {ni} to n = {nf}:", lam, [1240 / (13.6 / nf ** 2), 1240 / (13.6 * (1 / nf - 1 / ni)), lam / 2], None, f"\\(\\Delta E=13.6(1/{nf}^2-1/{ni}^2)={sig(dE)}\\) eV; \\(\\lambda=1240/\\Delta E=\\){A(lam)} nm.")
@tpl(10)
def t_decay(r):
    T_, t_ = r.choice([2, 5, 8, 10]), r.choice([1, 3, 4, 6, 20]); f = 0.5 ** (t_ / T_) * 100
    return num(f"An isotope has a half-life of {T_} days. Percent remaining after {t_} days:", f, [100 - f, 100 * (1 - t_ / (2 * T_)) if t_ < 2 * T_ else 5, f / 2], None, f"\\(100(1/2)^{{t/T}}=\\){A(f)}%.")
@tpl(10)
def t_debroglie(r):
    V = r.choice([10, 50, 100, 150, 1000]); lam = h_ / math.sqrt(2 * me * e_ * V)
    return num(f"The de Broglie wavelength of an electron accelerated through {V} V is", lam, [h_ / (me * math.sqrt(2 * e_ * V)), lam * 10, h_ / (2 * me * e_ * V)], "m", f"\\(\\lambda=h/\\sqrt{{2meV}}=\\){A(lam, 'm')}.")
@tpl(10)
def t_be(r):
    dm = r.choice([0.0304, 0.0080, 0.1, 0.5]); E = dm * 931.5
    return num(f"A nucleus has a mass defect of {dm} u. Its binding energy (MeV):", E, [dm * 0.511, dm * 931.5 / 4, dm * 9e16 / 1e6], None, f"\\(E=\\Delta m(931.5)=\\){A(E)} MeV.")


if __name__ == "__main__":
    from phys2_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from common import add_figs
    add_figs("phys2", M, T)
    assemble("phys2", "PHYS 107", "Physics 2", "Young & Freedman; Serway & Jewett", M, C, T, seed=107, prefix="PH2",
             blurb="calorimetry and thermodynamics, electric fields and Gauss's law, potential and capacitance, DC circuits, magnetism, induction, AC circuits, optics and modern physics")

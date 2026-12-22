r"""Build content/chem/course.js — Chemistry for Engineers (CHEM 015).
  python3 tools/courses/chem.py
References: Brown, LeMay & Bursten, Chemistry: The Central Science; Brady & Senese, Chemistry; Callister, Materials Science and Engineering.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import box, fgrid, assemble, sig

R_g, NA, F_ = 8.314, 6.022e23, 96485
AM = dict(H=1.008, C=12.011, N=14.007, O=15.999, Na=22.990, Mg=24.305, Al=26.982, S=32.06, Cl=35.45, K=39.098, Ca=40.078, Fe=55.845, Cu=63.546, Zn=65.38, Ag=107.87)
M, C, T = {}, {}, {n: [] for n in range(1, 11)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def num(q, right, wrong, unit, sol): return ("num", q, right, wrong, unit, sol)
A = lambda v: f"<span class='ans'>{sig(v)}</span>"
def mm(formula):  # formula as list of (el, n)
    return sum(AM[e] * n for e, n in formula)
CMP = {  # name: (latex, formula)
    "water": (r"\(\mathrm{H_2O}\)", [("H", 2), ("O", 1)]), "carbon dioxide": (r"\(\mathrm{CO_2}\)", [("C", 1), ("O", 2)]),
    "methane": (r"\(\mathrm{CH_4}\)", [("C", 1), ("H", 4)]), "ammonia": (r"\(\mathrm{NH_3}\)", [("N", 1), ("H", 3)]),
    "sodium chloride": (r"\(\mathrm{NaCl}\)", [("Na", 1), ("Cl", 1)]), "glucose": (r"\(\mathrm{C_6H_{12}O_6}\)", [("C", 6), ("H", 12), ("O", 6)]),
    "sulfuric acid": (r"\(\mathrm{H_2SO_4}\)", [("H", 2), ("S", 1), ("O", 4)]), "calcium carbonate": (r"\(\mathrm{CaCO_3}\)", [("Ca", 1), ("C", 1), ("O", 3)]),
    "iron(III) oxide": (r"\(\mathrm{Fe_2O_3}\)", [("Fe", 2), ("O", 3)]), "aluminum oxide": (r"\(\mathrm{Al_2O_3}\)", [("Al", 2), ("O", 3)]),
}

# ═══ M1 ═══
M[1] = dict(title="Matter, atomic structure and periodic properties", short="Atoms, periodic table", ref="Brown et al. Ch. 1–2, 6–7",
  goals=["Classify matter and its changes.", "Count protons, neutrons, electrons; compute average atomic mass.", "Write electron configurations and predict periodic trends."],
  lesson=r"""
<h3>1. Matter</h3><p>Pure substances (elements, compounds) vs mixtures (homogeneous, heterogeneous). Physical changes keep identity; chemical changes make new substances. Intensive properties (density, boiling point) don't depend on amount; extensive ones (mass, volume) do.</p>
<h3>2. The atom</h3><p>Atomic number Z = protons; mass number A = protons + neutrons. Isotopes: same Z, different A. Average atomic mass \(=\sum(\text{fraction}\times\text{isotope mass})\). Models: Dalton → Thomson (plum pudding) → Rutherford (nucleus) → Bohr (orbits) → quantum (orbitals).</p>
<h3>3. Electrons</h3><p>Quantum numbers n, l, \(m_l\), \(m_s\). Aufbau order 1s 2s 2p 3s 3p 4s 3d 4p…; Pauli exclusion (2 per orbital), Hund's rule (fill singly first). Valence electrons decide bonding.</p>
<h3>4. Periodic trends</h3><p>Across a period (left → right): atomic radius ↓, ionization energy ↑, electronegativity ↑. Down a group: radius ↑, ionization energy ↓. Fluorine is the most electronegative element (3.98).</p>
""" + box("example", "Worked example", r"""<p>Chlorine: 75.77% Cl-35 (34.969 u) and 24.23% Cl-37 (36.966 u): \(0.7577(34.969)+0.2423(36.966)=\)<span class="ans">35.45 u</span>.</p>"""),
  formulas=fgrid([("Mass number", r"A=Z+N"), ("Average mass", r"\bar m=\sum f_im_i"), ("Density", r"\rho=m/V"), ("Max electrons per shell", r"2n^2")]))
C[1] = [
 (r"Isotopes have the same number of", ["protons", "neutrons", "nucleons", "mass number"], r"Same element."),
 (r"Atomic radius across a period (left to right)", ["decreases", "increases", "stays the same", "doubles"], r"Higher effective nuclear charge."),
 (r"The most electronegative element is", ["fluorine", "oxygen", "chlorine", "cesium"], r"3.98 on the Pauling scale."),
 (r"Ionization energy down a group", ["decreases", "increases", "stays the same", "is zero"], r"Outer electrons farther out."),
 (r"An example of a chemical change is", ["rusting of iron", "melting ice", "dissolving sugar", "boiling water"], r"New substance formed."),
 (r"The maximum number of electrons in the n = 3 shell is", ["18", "8", "32", "2"], r"\(2n^2\)."),
 (r"Rutherford's gold-foil experiment showed", ["a small dense nucleus", "electrons in shells", "the plum-pudding model", "neutrons"], r"Most alpha particles passed through."),
 (r"Hund's rule says electrons fill degenerate orbitals", ["singly first with parallel spins", "in pairs first", "randomly", "only in s orbitals"], r"Maximum multiplicity."),
 (r"Density is an example of an", ["intensive property", "extensive property", "chemical property", "isotope"], r"Independent of amount."),
 (r"Air is a", ["homogeneous mixture", "compound", "element", "heterogeneous mixture"], r"Uniform composition."),
 (r"Elements in the same group share the same number of", ["valence electrons", "neutrons", "shells", "isotopes"], r"Similar chemistry."),
 (r"The Pauli exclusion principle limits each orbital to", ["two electrons of opposite spin", "one electron", "eight electrons", "two electrons of the same spin"], r"No two identical sets of quantum numbers."),
]
@tpl(1)
def t_avg(r):
    el, m1, m2 = r.choice([("Cl", 34.969, 36.966), ("Cu", 62.930, 64.928), ("B", 10.013, 11.009), ("Ga", 68.926, 70.925)]); f = r.choice([0.6, 0.69, 0.7577, 0.8, 0.55])
    m = f * m1 + (1 - f) * m2
    return num(f"An element has two isotopes: {sig(m1)} u ({sig(f * 100)}%) and {sig(m2)} u ({sig((1 - f) * 100)}%). Average atomic mass (u):", m, [(m1 + m2) / 2, (1 - f) * m1 + f * m2, m1 * f], None, f"\\(\\bar m=\\sum f_im_i=\\){A(m)} u.")
@tpl(1)
def t_neut(r):
    el, Z, Aa = r.choice([("Fe", 26, 56), ("U", 92, 238), ("Cl", 17, 37), ("Cu", 29, 63), ("Ag", 47, 108), ("Pb", 82, 207)])
    return ("mcq", f"How many neutrons are in an atom of {el}-{Aa} (Z = {Z})?", [str(Aa - Z), str(Aa), str(Z), str(Aa + Z)], f"\\(N=A-Z={Aa}-{Z}=\\){A(Aa - Z)}.")
@tpl(1)
def t_dens(r):
    m, V = r.choice([10, 27, 50, 89.6, 193]), r.choice([2, 3.7, 10, 18.6]); d = m / V
    return num(f"A {m} g metal sample displaces {V} mL of water. Its density (g/cm³) is", d, [V / m, m * V, m / V / 10], None, f"\\(\\rho=m/V=\\){A(d)} g/cm³.")
@tpl(1)
def t_val(r):
    el, cfg, v = r.choice([("O", "1s² 2s² 2p⁴", 6), ("N", "1s² 2s² 2p³", 5), ("Na", "[Ne] 3s¹", 1), ("Cl", "[Ne] 3s² 3p⁵", 7), ("Si", "[Ne] 3s² 3p²", 4), ("Mg", "[Ne] 3s²", 2)])
    return ("mcq", f"{el} has the configuration {cfg}. How many valence electrons does it have?", [str(v), str(v + 1), str(8 - v if 8 - v != v else 3), str(v + 2)], f"Count the outermost-shell electrons: {A(v)}.")
@tpl(1)
def t_cfg(r):
    Z, ans, w = r.choice([(11, "1s² 2s² 2p⁶ 3s¹", ["1s² 2s² 2p⁷", "1s² 2s² 2p⁵ 3s²", "1s² 2s⁸ 3s¹"]), (16, "1s² 2s² 2p⁶ 3s² 3p⁴", ["1s² 2s² 2p⁶ 3s² 3d⁴", "1s² 2s² 2p⁶ 3p⁶", "1s² 2s² 2p⁸ 3s² 3p²"]),
                           (20, "[Ar] 4s²", ["[Ar] 3d²", "[Ne] 3s² 3p⁶ 3d²", "[Ar] 4p²"]), (26, "[Ar] 4s² 3d⁶", ["[Ar] 3d⁸", "[Ar] 4s² 4p⁶", "[Kr] 4s² 3d⁶"])])
    return ("mcq", f"The ground-state electron configuration of the element with Z = {Z} is", [ans] + w, f"Fill by Aufbau order: {ans}.")

# ═══ M2 ═══
M[2] = dict(title="Chemical bonding and intermolecular forces", short="Bonding, IMFs", ref="Brown et al. Ch. 8–9, 11",
  goals=["Distinguish ionic, covalent and metallic bonds using electronegativity.", "Predict molecular shape with VSEPR and polarity.", "Rank intermolecular forces and their effect on boiling points."],
  lesson=r"""
<p>Electronegativity difference ΔEN: &lt; 0.4 nonpolar covalent; 0.4–1.7 polar covalent; &gt; 1.7 mostly ionic. Metallic bonding: a sea of delocalized electrons (conductivity, malleability).</p>
<p>VSEPR shapes (electron domains → shape): 2 linear (180°), 3 trigonal planar (120°), 4 tetrahedral (109.5°), 4 with 1 lone pair trigonal pyramidal (~107°, NH₃), 4 with 2 lone pairs bent (~104.5°, H₂O), 5 trigonal bipyramidal, 6 octahedral. Formal charge \(=V-N-B/2\).</p>
<p>Intermolecular forces (weak → strong): London dispersion &lt; dipole-dipole &lt; hydrogen bonding (H on N, O, F) &lt; ion-dipole. Stronger IMFs → higher boiling point, higher viscosity, lower vapor pressure.</p>
""" + box("tip", "Quick polarity check", r"""<p>A molecule with polar bonds can still be nonpolar if it is symmetric: CO₂, CCl₄, BF₃ are nonpolar; H₂O, NH₃, CHCl₃ are polar.</p>"""),
  formulas=fgrid([("Ionic test", r"\Delta EN>1.7"), ("Formal charge", r"FC=V-N-\tfrac B2"), ("Dipole moment", r"\mu=qd"), ("Bond order", r"\tfrac12(n_b-n_a)")]))
C[2] = [
 (r"Water's high boiling point compared with H₂S is due to", ["hydrogen bonding", "London forces only", "ionic bonds", "metallic bonds"], r"O–H···O."),
 (r"The shape of NH₃ is", ["trigonal pyramidal", "trigonal planar", "tetrahedral", "bent"], r"One lone pair."),
 (r"CO₂ is nonpolar because", ["its linear shape cancels the bond dipoles", "C and O have equal electronegativity", "it has no bonds", "it is ionic"], r"Symmetry."),
 (r"The bond angle in methane is about", ["109.5°", "120°", "180°", "90°"], r"Tetrahedral."),
 (r"The weakest intermolecular force is", ["London dispersion", "hydrogen bonding", "dipole-dipole", "ion-dipole"], r"Induced dipoles."),
 (r"Metals conduct electricity because of", ["delocalized electrons", "ions in solution", "covalent networks", "hydrogen bonds"], r"Electron sea."),
 (r"Hydrogen bonding requires H bonded to", ["N, O or F", "C", "any nonmetal", "metals"], r"Highly electronegative atoms."),
 (r"A triple bond consists of", ["one sigma and two pi bonds", "three sigma bonds", "two sigma and one pi", "three pi bonds"], r"Only one sigma between two atoms."),
 (r"The shape of SF₆ is", ["octahedral", "trigonal bipyramidal", "tetrahedral", "square planar"], r"Six bonding domains."),
 (r"Diamond is an example of a", ["covalent network solid", "molecular solid", "ionic solid", "metallic solid"], r"Very hard, high melting."),
 (r"Stronger intermolecular forces mean a", ["lower vapor pressure", "higher vapor pressure", "lower boiling point", "lower viscosity"], r"Molecules held tighter."),
 (r"The water molecule's bond angle is about", ["104.5°", "109.5°", "120°", "180°"], r"Two lone pairs compress it."),
]
EN = dict(H=2.20, C=2.55, N=3.04, O=3.44, F=3.98, Na=0.93, Mg=1.31, Cl=3.16, K=0.82, S=2.58, Ca=1.00, Li=0.98)
@tpl(2)
def t_bondtype(r):
    a, b = r.choice([("H", "Cl"), ("Na", "Cl"), ("C", "H"), ("O", "H"), ("K", "F"), ("C", "O"), ("Mg", "O"), ("N", "H"), ("C", "S"), ("Li", "F")]); d = abs(EN[a] - EN[b])
    t = "nonpolar covalent" if d < 0.4 else ("polar covalent" if d <= 1.7 else "ionic")
    return ("mcq", f"Electronegativities: {a} = {EN[a]}, {b} = {EN[b]}. The {a}–{b} bond is best described as", [t] + [x for x in ["nonpolar covalent", "polar covalent", "ionic", "metallic"] if x != t][:3], f"\\(\\Delta EN={sig(d)}\\) → {t}.")
@tpl(2)
def t_shape(r):
    mol, shape = r.choice([("H₂O", "bent"), ("NH₃", "trigonal pyramidal"), ("CH₄", "tetrahedral"), ("BF₃", "trigonal planar"), ("CO₂", "linear"), ("PCl₅", "trigonal bipyramidal"), ("SF₆", "octahedral"), ("XeF₄", "square planar")])
    pool = ["bent", "trigonal pyramidal", "tetrahedral", "trigonal planar", "linear", "trigonal bipyramidal", "octahedral", "square planar"]
    w = [p for p in pool if p != shape]; r.shuffle(w)
    return ("mcq", f"By VSEPR, the molecular shape of {mol} is", [shape] + w[:3], f"Count bonding domains and lone pairs: {shape}.")
@tpl(2)
def t_polar(r):
    mol, pol = r.choice([("CCl₄", "nonpolar"), ("CHCl₃", "polar"), ("CO₂", "nonpolar"), ("H₂O", "polar"), ("BF₃", "nonpolar"), ("NH₃", "polar"), ("SO₂", "polar"), ("CH₄", "nonpolar")])
    other = "polar" if pol == "nonpolar" else "nonpolar"
    return ("mcq", f"The molecule {mol} is", [pol, other, "ionic", "metallic"], f"Shape decides whether bond dipoles cancel: {pol}.")
@tpl(2)
def t_bp(r):
    s, hi = r.choice([(["CH₄", "C₂H₆", "C₃H₈", "C₄H₁₀"], "C₄H₁₀"), (["H₂O", "H₂S", "H₂Se", "CH₄"], "H₂O"), (["HF", "HCl", "HBr", "F₂"], "HF"), (["CH₃OH", "CH₄", "CH₃Cl", "H₂"], "CH₃OH")])
    return ("mcq", f"Which has the highest boiling point: {', '.join(s)}?", [hi] + [x for x in s if x != hi], f"{hi} has the strongest intermolecular forces (H-bonding or largest dispersion).")
@tpl(2)
def t_fc(r):
    V, N, B = r.choice([(6, 4, 4), (6, 6, 2), (5, 2, 6), (4, 0, 8), (6, 2, 6), (5, 0, 8)]); fc = V - N - B // 2
    return ("mcq", f"An atom with {V} valence electrons has {N} nonbonding electrons and {B} bonding electrons in a Lewis structure. Its formal charge is", [str(fc), str(fc + 1), str(fc - 1), str(-fc if fc else 2)], f"\\(FC=V-N-B/2={V}-{N}-{B // 2}=\\){A(fc)}.")

# ═══ M3 ═══
M[3] = dict(title="Stoichiometry and gas laws", short="Stoichiometry, gases", ref="Brown et al. Ch. 3, 10",
  goals=["Convert grams, moles and particles; compute molar mass and percent composition.", "Use mole ratios, limiting reactant and percent yield.", "Apply the ideal gas law and combined gas law."],
  lesson=r"""
<p>Mole \(=6.022\times10^{23}\) particles. \(n=m/M\). Percent composition \(=\dfrac{n_iA_i}{M}\times100\%\). Empirical formula: grams → moles → divide by smallest.</p>
<p>Use the balanced equation's coefficients as mole ratios. The <b>limiting reactant</b> runs out first. Percent yield \(=\dfrac{\text{actual}}{\text{theoretical}}\times100\%\). Molarity \(M=n/V_L\); dilution \(M_1V_1=M_2V_2\).</p>
<p>Gases: \(PV=nRT\) (R = 0.08206 L·atm/mol·K = 8.314 J/mol·K). Combined \(\dfrac{P_1V_1}{T_1}=\dfrac{P_2V_2}{T_2}\). STP (0 °C, 1 atm): 22.4 L/mol. Dalton: \(P=\sum P_i\). Graham: \(\dfrac{r_1}{r_2}=\sqrt{M_2/M_1}\).</p>
""" + box("example", "Worked example", r"""<p>Grams of H₂O from 4 g H₂ and excess O₂ (\(2\mathrm{H_2}+\mathrm{O_2}\to2\mathrm{H_2O}\)): 4/2.016 = 1.984 mol H₂ → 1.984 mol H₂O × 18.015 = <span class="ans">35.75 g</span>.</p>"""),
  formulas=fgrid([("Moles", r"n=\frac mM"), ("Ideal gas", r"PV=nRT"), ("Combined", r"\frac{P_1V_1}{T_1}=\frac{P_2V_2}{T_2}"), ("Molarity", r"M=\frac{n}{V}"), ("Dilution", r"M_1V_1=M_2V_2"), ("Graham", r"\frac{r_1}{r_2}=\sqrt{\frac{M_2}{M_1}}")]))
C[3] = [
 (r"One mole of any gas at STP occupies about", ["22.4 L", "24.5 L", "1 L", "8.314 L"], r"0 °C, 1 atm."),
 (r"Avogadro's number is", [r"\(6.022\times10^{23}\)", r"\(6.626\times10^{-34}\)", r"\(1.602\times10^{-19}\)", r"\(9.81\)"], r"Particles per mole."),
 (r"The limiting reactant is the one that", ["is used up first", "is in excess", "has the larger mass", "has the larger molar mass"], r"Sets the theoretical yield."),
 (r"Boyle's law: at constant T, pressure and volume are", ["inversely proportional", "directly proportional", "unrelated", "equal"], r"PV = const."),
 (r"Charles's law relates volume to", ["absolute temperature at constant pressure", "pressure at constant T", "moles", "density"], r"V/T = const."),
 (r"In gas-law calculations, temperature must be in", ["kelvin", "Celsius", "Fahrenheit", "any unit"], r"Absolute scale."),
 (r"A lighter gas effuses", ["faster", "slower", "at the same rate", "not at all"], r"Graham's law."),
 (r"Dalton's law says the total pressure of a gas mixture is", ["the sum of partial pressures", "the largest partial pressure", "the average", "constant"], r"Independent contributions."),
 (r"Molarity is moles of solute per", ["liter of solution", "kilogram of solvent", "liter of solvent", "mole of solvent"], r"mol/L."),
 (r"The empirical formula of glucose (C₆H₁₂O₆) is", [r"\(\mathrm{CH_2O}\)", r"\(\mathrm{C_6H_{12}O_6}\)", r"\(\mathrm{C_2H_4O_2}\)", r"\(\mathrm{CHO}\)"], r"Divide by 6."),
 (r"Real gases deviate most from ideal behavior at", ["high pressure and low temperature", "low pressure and high temperature", "STP", "room conditions"], r"Molecular volume and attractions matter."),
 (r"The R value 0.08206 has units of", ["L·atm/mol·K", "J/mol·K", "cal/mol·K", "Pa·m³/K"], r"Use with atm and L."),
]
@tpl(3)
def t_molar(r):
    name = r.choice(list(CMP)); lt, f = CMP[name]; Mm = mm(f)
    return num(f"The molar mass (g/mol) of {name}, {lt}, is", Mm, [Mm + AM["O"], Mm - AM["H"] * 2 if Mm > 20 else Mm * 2, sum(AM[e] for e, n in f)], None, f"Sum of atomic masses: {A(Mm)} g/mol.")
@tpl(3)
def t_pct(r):
    name, el = r.choice([("water", "O"), ("carbon dioxide", "C"), ("methane", "H"), ("ammonia", "N"), ("sulfuric acid", "S"), ("calcium carbonate", "Ca"), ("iron(III) oxide", "Fe"), ("glucose", "C")])
    lt, f = CMP[name]; Mm = mm(f); n = dict(f)[el]; p = n * AM[el] / Mm * 100
    return num(f"Mass percent of {el} in {lt}:", p, [AM[el] / Mm * 100 if n > 1 else p / 2, 100 - p, n / sum(k for _, k in f) * 100], None, f"\\({n}\\times{sig(AM[el])}/{sig(Mm)}=\\){A(p)}%.")
@tpl(3)
def t_gas(r):
    n, T_, V = r.choice([0.5, 1, 2, 3]), r.choice([273, 298, 300, 350]), r.choice([5, 10, 22.4, 50]); P = n * 0.08206 * T_ / V
    return num(f"{n} mol of gas at {T_} K in a {V} L container exerts a pressure (atm) of", P, [n * 8.314 * T_ / V, n * 0.08206 * (T_ - 273) / V if T_ > 273 else P * 2, V / (n * 0.08206 * T_)], None, f"\\(P=nRT/V=\\){A(P)} atm.")
@tpl(3)
def t_comb(r):
    P1, V1, T1, P2, T2 = r.choice([1, 2, 1.5]), r.choice([2, 5, 10]), r.choice([273, 300]), r.choice([0.5, 1, 3]), r.choice([350, 400, 546]); V2 = P1 * V1 * T2 / (T1 * P2)
    return num(f"A gas occupies {V1} L at {P1} atm and {T1} K. Its volume (L) at {P2} atm and {T2} K is", V2, [P1 * V1 * T1 / (T2 * P2), P2 * V1 * T2 / (T1 * P1), V1 * T2 / T1], None, f"\\(V_2=\\dfrac{{P_1V_1T_2}}{{T_1P_2}}=\\){A(V2)} L.")
@tpl(3)
def t_yield(r):
    g = r.choice([2, 4, 6, 10]); nH2 = g / (2 * AM["H"]); mw = nH2 * mm(CMP["water"][1]); act = mw * r.choice([0.7, 0.8, 0.85, 0.9]); py = act / mw * 100
    return num(f"{g} g of H₂ burns in excess O₂ (\\(2\\mathrm{{H_2}}+\\mathrm{{O_2}}\\to2\\mathrm{{H_2O}}\\)), giving {sig(act)} g of water. Percent yield:", py, [act / (mw / 2) * 100 if act < mw / 2 else py - 10, act / g * 10, 100 - py], None,
               f"Theoretical: {sig(mw)} g; yield \\(={sig(act)}/{sig(mw)}=\\){A(py)}%.")
@tpl(3)
def t_dil(r):
    M1, V1, V2 = r.choice([6, 12, 18]), r.choice([10, 25, 50]), r.choice([250, 500, 1000]); M2 = M1 * V1 / V2
    return num(f"{V1} mL of {M1} M acid is diluted to {V2} mL. The new concentration (M) is", M2, [M1 * V2 / V1 / 100, M1 / V1, M2 * 10], None, f"\\(M_2=M_1V_1/V_2=\\){A(M2)} M.")
@tpl(3)
def t_graham(r):
    g1, g2 = r.choice([("H₂", 2.016, "O₂", 32.0), ("He", 4.003, "CH₄", 16.04), ("NH₃", 17.03, "HCl", 36.46), ("CH₄", 16.04, "SO₂", 64.07)])[:2], None
    a = r.choice([("H₂", 2.016, "O₂", 32.0), ("He", 4.003, "CH₄", 16.04), ("NH₃", 17.03, "HCl", 36.46), ("CH₄", 16.04, "SO₂", 64.07)]); ratio = math.sqrt(a[3] / a[1])
    return num(f"How many times faster does {a[0]} (M = {a[1]}) effuse than {a[2]} (M = {a[3]})?", ratio, [a[3] / a[1], math.sqrt(a[1] / a[3]), ratio ** 3], None, f"\\(r_1/r_2=\\sqrt{{M_2/M_1}}=\\){A(ratio)}.")

# ═══ M4 ═══
M[4] = dict(title="Thermochemistry and fuels", short="Thermochemistry, fuels", ref="Brown et al. Ch. 5",
  goals=["Use enthalpy of reaction, Hess's law and heats of formation.", "Do coffee-cup and bomb calorimetry.", "Compare fuels by heating value."],
  lesson=r"""
<p>Exothermic: ΔH &lt; 0 (heat released); endothermic: ΔH &gt; 0. \(\Delta H^\circ_{rxn}=\sum n\Delta H_f^\circ(\text{products})-\sum n\Delta H_f^\circ(\text{reactants})\); elements in standard state have \(\Delta H_f^\circ=0\). Hess's law: add steps, add their ΔH (reverse → change sign; multiply → multiply ΔH).</p>
<p>Calorimetry \(q=mc\Delta T\); bomb \(q=C_{cal}\Delta T\). Fuels: heating value is energy per kg (gasoline ≈ 46 MJ/kg, coal ≈ 24–33 MJ/kg, hydrogen ≈ 142 MJ/kg HHV). Higher heating value includes condensing the water formed. Octane number measures knock resistance (iso-octane = 100, n-heptane = 0).</p>
""" + box("example", "Worked example", r"""<p>Combustion of methane: \(\mathrm{CH_4+2O_2\to CO_2+2H_2O(l)}\). \(\Delta H=[-393.5+2(-285.8)]-[-74.8]=\)<span class="ans">−890.3 kJ/mol</span>.</p>"""),
  formulas=fgrid([("Heat", r"q=mc\Delta T"), ("Bomb", r"q=C_{cal}\Delta T"), ("Formation", r"\Delta H=\sum\Delta H_f(\text{p})-\sum\Delta H_f(\text{r})"), ("Fuel energy", r"E=m\cdot HV")]))
C[4] = [
 (r"An exothermic reaction has", ["negative ΔH", "positive ΔH", "zero ΔH", "no heat change"], r"Heat released."),
 (r"The standard enthalpy of formation of an element in its standard state is", ["zero", "positive", "negative", "100 kJ/mol"], r"Reference."),
 (r"Hess's law follows from enthalpy being a", ["state function", "path function", "vector", "rate constant"], r"Path independent."),
 (r"Reversing a reaction changes the sign of", ["ΔH", "the rate", "the catalyst", "the temperature"], r"Exo ↔ endo."),
 (r"Octane number measures a fuel's", ["resistance to knocking", "heating value", "density", "sulfur content"], r"Iso-octane = 100."),
 (r"A bomb calorimeter measures heat at constant", ["volume", "pressure", "temperature", "mass of water only"], r"Gives ΔU."),
 (r"The fuel with the highest heating value per kilogram is", ["hydrogen", "coal", "wood", "ethanol"], r"~142 MJ/kg."),
 (r"Higher heating value differs from lower heating value by", ["the latent heat of water formed", "the fuel's ash", "sulfur", "nothing"], r"Water condensed or not."),
 (r"Coal ranked by increasing carbon content:", ["peat, lignite, bituminous, anthracite", "anthracite, bituminous, lignite, peat", "lignite, peat, anthracite, bituminous", "bituminous, peat, lignite, anthracite"], r"Coalification."),
 (r"Complete combustion of a hydrocarbon produces", ["CO₂ and H₂O", "CO and H₂", "C and H₂O", "CH₄"], r"Excess oxygen."),
 (r"Incomplete combustion produces the toxic gas", ["carbon monoxide", "carbon dioxide", "nitrogen", "argon"], r"Too little oxygen."),
 (r"The specific heat of liquid water is about", ["4.184 J/g·°C", "1 J/g·°C", "0.385 J/g·°C", "2.26 J/g·°C"], r"1 cal/g·°C."),
]
HF = {"CO₂(g)": -393.5, "H₂O(l)": -285.8, "CH₄(g)": -74.8, "C₂H₆(g)": -84.7, "C₃H₈(g)": -103.8, "C₂H₅OH(l)": -277.7, "CO(g)": -110.5}
@tpl(4)
def t_comb_h(r):
    fuel, a, b, oxy = r.choice([("CH₄(g)", 1, 2, 2), ("C₂H₆(g)", 2, 3, 3.5), ("C₃H₈(g)", 3, 4, 5), ("C₂H₅OH(l)", 2, 3, 3)])
    dH = a * HF["CO₂(g)"] + b * HF["H₂O(l)"] - HF[fuel]
    return num(f"Using \\(\\Delta H_f^\\circ\\) (kJ/mol): CO₂ −393.5, H₂O(l) −285.8, {fuel} {HF[fuel]}. ΔH (kJ/mol) for burning 1 mol of {fuel} to CO₂ and H₂O(l):", dH, [a * HF["CO₂(g)"] + b * HF["H₂O(l)"] + HF[fuel], -dH, HF["CO₂(g)"] + HF["H₂O(l)"] - HF[fuel]], None,
               f"\\(\\Delta H={a}(-393.5)+{b}(-285.8)-({HF[fuel]})=\\){A(dH)} kJ/mol.")
@tpl(4)
def t_cup(r):
    m, dT, n = r.choice([50, 100, 200]), r.choice([3.2, 5.5, 6.8, 10.4]), r.choice([0.025, 0.05, 0.1]); q = m * 4.184 * dT; dH = -q / n / 1000
    return num(f"A reaction of {n} mol in {m} g of solution (c = 4.184 J/g·°C) raises the temperature by {dT} °C. ΔH (kJ/mol):", dH, [-dH, -q / 1000, -q / n], None, f"\\(q=mc\\Delta T={sig(q)}\\) J; \\(\\Delta H=-q/n=\\){A(dH)} kJ/mol.")
@tpl(4)
def t_bomb(r):
    Cc, dT, g = r.choice([5.0, 8.5, 10.2]), r.choice([2.5, 3.1, 4.7]), r.choice([0.5, 1.0, 1.5]); hv = Cc * dT / g
    return num(f"Burning {g} g of fuel in a bomb calorimeter (C = {Cc} kJ/°C) raises T by {dT} °C. Heat released per gram (kJ/g):", hv, [Cc * dT, Cc * dT * g, Cc / dT / g], None, f"\\(q=C\\Delta T/m=\\){A(hv)} kJ/g.")
@tpl(4)
def t_hess(r):
    h1, h2, k = r.choice([-393.5, -395.4]), r.choice([-283.0, -110.5]), None
    # C + O2 -> CO2 (h1); CO + 1/2 O2 -> CO2 (h2); find C + 1/2 O2 -> CO
    h1, h2 = -393.5, -283.0; ans = h1 - h2
    return num(r"Given \(\mathrm{C+O_2\to CO_2}\), ΔH = −393.5 kJ and \(\mathrm{CO+\tfrac12O_2\to CO_2}\), ΔH = −283.0 kJ, find ΔH (kJ) for \(\mathrm{C+\tfrac12O_2\to CO}\).", ans, [h1 + h2, h2 - h1, -ans * 2], None,
               f"Reverse the second and add: \\(-393.5+283.0=\\){A(ans)} kJ.")
@tpl(4)
def t_fuel(r):
    fuel, hv = r.choice([("gasoline", 46), ("diesel", 45), ("coal", 30), ("ethanol", 29.7), ("LPG", 49)]); m, eff = r.choice([1, 2, 5, 10]), r.choice([0.25, 0.3, 0.35])
    W = m * hv * eff
    return num(f"An engine burns {m} kg of {fuel} (heating value {hv} MJ/kg) at {int(eff * 100)}% efficiency. Useful work (MJ):", W, [m * hv, m * hv * (1 - eff), W / m / 2], None, f"\\(W=\\eta mHV=\\){A(W)} MJ.")

# ═══ M5 ═══
M[5] = dict(title="Electrochemistry: cells, batteries, corrosion", short="Electrochemistry", ref="Brown et al. Ch. 20",
  goals=["Assign oxidation states; identify oxidation and reduction.", "Compute cell potential, ΔG and use the Nernst equation.", "Apply Faraday's law to electrolysis; explain batteries and corrosion protection."],
  lesson=r"""
<p>OIL RIG: oxidation is loss of electrons (at the anode), reduction is gain (at the cathode). Galvanic cell: spontaneous, \(E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}>0\). \(\Delta G^\circ=-nFE^\circ\), F = 96 485 C/mol.</p>
<p>Nernst (25 °C): \(E=E^\circ-\dfrac{0.0592}{n}\log Q\). Electrolysis (Faraday): \(m=\dfrac{ItM}{nF}\).</p>
<p>Batteries: primary (alkaline Zn–MnO₂, 1.5 V), secondary (lead-acid 2 V/cell, Li-ion ~3.6 V, NiMH 1.2 V). Fuel cells convert H₂ + O₂ directly to electricity. Corrosion: iron oxidizes to rust in moist air. Protection: coatings, galvanizing (zinc), cathodic protection with a sacrificial anode (Mg, Zn).</p>
""" + box("example", "Worked example", r"""<p>Daniell cell: \(E^\circ=0.34-(-0.76)=\)<span class="ans">1.10 V</span>; \(\Delta G^\circ=-2(96\,485)(1.10)=-212\,\mathrm{kJ}\).</p>"""),
  formulas=fgrid([("Cell", r"E^\circ=E^\circ_{cat}-E^\circ_{an}"), ("Free energy", r"\Delta G^\circ=-nFE^\circ"), ("Nernst", r"E=E^\circ-\frac{0.0592}{n}\log Q"), ("Faraday", r"m=\frac{ItM}{nF}")]))
C[5] = [
 (r"Oxidation occurs at the", ["anode", "cathode", "salt bridge", "electrolyte"], r"An Ox."),
 (r"In a galvanic cell, electrons flow from", ["anode to cathode", "cathode to anode", "salt bridge to anode", "nowhere"], r"External circuit."),
 (r"A spontaneous cell reaction has", [r"\(E^\circ>0\) and \(\Delta G<0\)", r"\(E^\circ<0\)", r"\(\Delta G>0\)", r"\(E^\circ=0\)"], r"\(\Delta G=-nFE\)."),
 (r"The salt bridge in a cell", ["maintains electrical neutrality", "carries electrons", "is the anode", "stores energy"], r"Ion flow."),
 (r"Galvanizing protects iron by coating it with", ["zinc", "copper", "tin only", "lead"], r"Sacrificial metal."),
 (r"A sacrificial anode must be", ["more active (easier to oxidize) than iron", "less active than iron", "a noble metal", "an insulator"], r"It corrodes instead."),
 (r"A lead-acid cell produces about", ["2 V", "1.5 V", "3.7 V", "12 V"], r"Six cells make 12 V."),
 (r"Lithium-ion cells are", ["rechargeable (secondary)", "primary only", "fuel cells", "capacitors"], r"Secondary."),
 (r"The Faraday constant is about", ["96 485 C/mol", "8.314 C/mol", "6.022×10²³ C", "1.602×10⁻¹⁹ C"], r"Charge per mole of electrons."),
 (r"Rust is mainly hydrated", ["iron(III) oxide", "iron(II) sulfide", "iron carbonate", "iron chloride"], r"Fe₂O₃·xH₂O."),
 (r"The reference electrode with E° = 0 V is the", ["standard hydrogen electrode", "calomel electrode", "silver electrode", "zinc electrode"], r"By definition."),
 (r"A hydrogen fuel cell's by-product is", ["water", "carbon dioxide", "carbon monoxide", "sulfur dioxide"], r"2H₂ + O₂ → 2H₂O."),
]
EST = {"Ag⁺/Ag": (0.80, 1), "Cu²⁺/Cu": (0.34, 2), "Zn²⁺/Zn": (-0.76, 2), "Fe²⁺/Fe": (-0.44, 2), "Mg²⁺/Mg": (-2.37, 2), "Ni²⁺/Ni": (-0.25, 2), "Al³⁺/Al": (-1.66, 3)}
@tpl(5)
def t_ecell(r):
    a, b = r.sample(list(EST), 2); Ea, Eb = EST[a][0], EST[b][0]; cat, an = (a, b) if Ea > Eb else (b, a); E = EST[cat][0] - EST[an][0]
    return num(f"Standard potentials: {a} {EST[a][0]:+} V, {b} {EST[b][0]:+} V. The standard emf (V) of the galvanic cell made from them is", E, [EST[cat][0] + EST[an][0], -E, abs(EST[cat][0]) + abs(EST[an][0]) + 0.1 if EST[cat][0] * EST[an][0] < 0 else E / 2], None,
               f"Cathode = higher E°: \\(E={sig(EST[cat][0])}-({sig(EST[an][0])})=\\){A(E)} V.")
@tpl(5)
def t_dg(r):
    n, E = r.choice([1, 2, 3]), r.choice([0.46, 1.10, 1.56, 2.71]); dG = -n * F_ * E / 1000
    return num(f"A cell reaction transfers {n} mol of electrons with E° = {E} V. ΔG° (kJ) is", dG, [-dG, -F_ * E / 1000, dG * 1000], None, f"\\(\\Delta G^\\circ=-nFE^\\circ=\\){A(dG)} kJ.")
@tpl(5)
def t_faraday(r):
    I, t_, met = r.choice([1, 2, 5, 10]), r.choice([600, 1800, 3600]), r.choice([("Cu", 63.55, 2), ("Ag", 107.87, 1), ("Zn", 65.38, 2), ("Al", 26.98, 3)]); m = I * t_ * met[1] / (met[2] * F_)
    return num(f"A {I} A current flows for {t_ // 60} min through a {met[0]} plating bath ({met[0]}^{{{met[2]}+}}). Mass deposited (g):", m, [I * t_ * met[1] / F_, m * met[2] ** 2 if met[2] > 1 else m * 2, I * t_ / (met[2] * F_)], None,
               f"\\(m=\\dfrac{{ItM}}{{nF}}=\\){A(m)} g.")
@tpl(5)
def t_nernst(r):
    E0, n, Q = r.choice([1.10, 0.46, 0.78]), r.choice([1, 2]), r.choice([0.01, 0.1, 10, 100]); E = E0 - 0.0592 / n * math.log10(Q)
    return num(f"A cell has E° = {E0} V, n = {n}, and reaction quotient Q = {Q} at 25 °C. Its emf (V) is", E, [E0 + 0.0592 / n * math.log10(Q), E0 - 0.0592 * math.log10(Q) * n, E0], None, f"\\(E=E^\\circ-\\dfrac{{0.0592}}{{n}}\\log Q=\\){A(E)} V.")
@tpl(5)
def t_ox(r):
    sp, el, ox = r.choice([("H₂SO₄", "S", 6), ("KMnO₄", "Mn", 7), ("K₂Cr₂O₇", "Cr", 6), ("NH₃", "N", -3), ("Fe₂O₃", "Fe", 3), ("HNO₃", "N", 5), ("H₂O₂", "O", -1), ("CO", "C", 2)])
    w = [x for x in [ox + 1, ox - 1, ox + 2, -ox if ox else 4] if x != ox][:3]
    return ("mcq", f"The oxidation state of {el} in {sp} is", [f"{ox:+d}"] + [f"{x:+d}" for x in w], f"Sum of oxidation states equals the charge: {el} is {A(ox)}.")

# ═══ M6 ═══
M[6] = dict(title="Nuclear chemistry", short="Nuclear chemistry", ref="Brown et al. Ch. 21",
  goals=["Balance nuclear equations for α, β, γ and positron decay.", "Use first-order decay and half-life.", "Compute mass defect and binding energy; compare fission and fusion."],
  lesson=r"""
<p>Decays: alpha \(^4_2\mathrm{He}\) (A − 4, Z − 2); beta-minus \(^{\ 0}_{-1}e\) (Z + 1); positron \(^0_{+1}e\) (Z − 1); electron capture (Z − 1); gamma (no change). Balance A and Z on both sides.</p>
<p>First-order: \(N=N_0e^{-kt}\), \(t_{1/2}=0.693/k\), \(N=N_0(1/2)^{t/t_{1/2}}\). Carbon-14 dating uses \(t_{1/2}=5730\) yr.</p>
<p>Mass defect Δm → binding energy \(E=\Delta m\cdot931.5\) MeV/u. Iron-56 has the highest binding energy per nucleon. Fission splits heavy nuclei (U-235 with neutrons, chain reaction); fusion joins light nuclei (H isotopes in the Sun). Penetrating power: α &lt; β &lt; γ.</p>
""" + box("example", "Worked example", r"""<p>A sample with \(t_{1/2}=8\) days: after 24 days, \((1/2)^3=\)<span class="ans">12.5%</span> remains.</p>"""),
  formulas=fgrid([("Decay", r"N=N_0e^{-kt}"), ("Half-life", r"t_{1/2}=\frac{0.693}{k}"), ("Fraction", r"\frac N{N_0}=\left(\tfrac12\right)^{t/t_{1/2}}"), ("Binding energy", r"E=\Delta m\,(931.5\,\mathrm{MeV/u})")]))
C[6] = [
 (r"Alpha decay reduces Z by", ["2", "1", "4", "0"], r"Helium-4 nucleus."),
 (r"Beta-minus decay converts a", ["neutron into a proton", "proton into a neutron", "neutron into an electron only", "proton into a positron"], r"Z increases by 1."),
 (r"The most penetrating radiation is", ["gamma", "alpha", "beta", "positron"], r"High-energy photons."),
 (r"Alpha particles are stopped by", ["a sheet of paper", "lead only", "concrete only", "nothing"], r"Least penetrating."),
 (r"The nucleus with the greatest binding energy per nucleon is about", ["Fe-56", "U-235", "H-2", "He-4"], r"Peak of the curve."),
 (r"Nuclear power plants use", ["fission", "fusion", "alpha decay", "combustion"], r"U-235."),
 (r"The Sun's energy comes from", ["fusion of hydrogen", "fission of uranium", "combustion", "radioactive decay of carbon"], r"p-p chain."),
 (r"Radioactive decay follows", ["first-order kinetics", "zero-order kinetics", "second-order kinetics", "no pattern"], r"Constant half-life."),
 (r"Carbon-14 has a half-life of about", ["5730 years", "1600 years", "4.5 billion years", "12 years"], r"Radiocarbon dating."),
 (r"Gamma emission changes", ["neither A nor Z", "Z only", "A only", "both"], r"Energy release."),
 (r"A control rod in a reactor", ["absorbs neutrons", "speeds up neutrons", "produces fuel", "cools the core"], r"Boron or cadmium."),
 (r"A moderator in a reactor", ["slows neutrons down", "absorbs all neutrons", "adds fuel", "stops gamma rays"], r"Water or graphite."),
]
@tpl(6)
def t_hl(r):
    th, t_ = r.choice([2, 5, 8, 12, 30]), r.choice([4, 10, 16, 24, 36, 60, 90]); f = 0.5 ** (t_ / th) * 100
    return num(f"A radioisotope has a half-life of {th} days. Percent remaining after {t_} days:", f, [100 - f, 100 / (t_ / th) if t_ > th else 75, f * 2], None, f"\\(100(1/2)^{{{t_}/{th}}}=\\){A(f)}%.")
@tpl(6)
def t_k(r):
    th = r.choice([5730, 8.02, 28.8, 1600, 12.3]); k = 0.693 / th
    return num(f"The decay constant (per unit time) of an isotope with half-life {th} is", k, [th / 0.693, 0.5 / th, k * 2.303], None, f"\\(k=0.693/t_{{1/2}}=\\){A(k)}.")
@tpl(6)
def t_c14(r):
    f = r.choice([0.5, 0.25, 0.125, 0.7, 0.4]); t_ = 5730 * math.log(1 / f) / math.log(2)
    return num(f"A wooden artifact has {sig(f * 100)}% of the C-14 of living wood (t½ = 5730 yr). Its age (years):", t_, [5730 * f, 5730 / f, t_ / 2], None, f"\\(t=t_{{1/2}}\\dfrac{{\\ln(1/f)}}{{\\ln2}}=\\){A(t_)} yr.")
@tpl(6)
def t_bind(r):
    dm = r.choice([0.0304, 0.0989, 0.5284, 1.9]); E = dm * 931.5
    return num(f"A nucleus has a mass defect of {dm} u. Its total binding energy (MeV):", E, [dm * 0.511, dm * 931.5 / 2, dm * 9e16], None, f"\\(E=\\Delta m(931.5)=\\){A(E)} MeV.")
@tpl(6)
def t_decayeq(r):
    p, Z, Aa, mode = r.choice([("U", 92, 238, "alpha"), ("Ra", 88, 226, "alpha"), ("C", 6, 14, "beta-minus"), ("Co", 27, 60, "beta-minus"), ("Th", 90, 234, "beta-minus"), ("Na", 11, 22, "positron")])
    if mode == "alpha": z, a = Z - 2, Aa - 4
    elif mode == "beta-minus": z, a = Z + 1, Aa
    else: z, a = Z - 1, Aa
    return ("mcq", f"{p}-{Aa} (Z = {Z}) undergoes {mode} decay. The daughter nucleus has", [f"Z = {z}, A = {a}", f"Z = {Z}, A = {a if a != Aa else Aa - 1}", f"Z = {Z - 2 if mode != 'alpha' else Z + 1}, A = {Aa - 4 if mode != 'alpha' else Aa}", f"Z = {z + 2}, A = {a + 4}"],
            f"Balance mass and atomic numbers: Z = {z}, A = {a}.")

# ═══ M7 ═══
M[7] = dict(title="Metals, polymers and engineering materials", short="Engineering materials", ref="Callister Ch. 1–4, 14; Brown et al. Ch. 12",
  goals=["Relate crystal structure (SC, BCC, FCC) to density and packing.", "Classify polymers and compute degree of polymerization.", "Describe ceramics, composites, alloys and their uses."],
  lesson=r"""
<p>Unit cells: simple cubic (1 atom, \(a=2r\), APF 0.52), BCC (2 atoms, \(a=4r/\sqrt3\), APF 0.68), FCC (4 atoms, \(a=2\sqrt2\,r\), APF 0.74). Density \(\rho=\dfrac{nA}{V_cN_A}\).</p>
<p>Metals: alloys (steel = Fe + C; brass = Cu + Zn; bronze = Cu + Sn; solder = Sn + Pb or Sn-Ag-Cu). Ceramics: hard, brittle, insulating (alumina, silicon carbide, glass). Polymers: thermoplastics (re-meltable: PE, PVC, PP) vs thermosets (cross-linked: epoxy, Bakelite); elastomers (rubber, vulcanized with sulfur). Addition vs condensation polymerization. Degree of polymerization \(n=M_{polymer}/M_{mer}\). Composites: matrix + reinforcement (FR-4 PCB = glass fiber + epoxy).</p>
""" + box("example", "Worked example", r"""<p>Copper (FCC, r = 0.128 nm, A = 63.55): \(a=2\sqrt2(0.128)=0.3620\,\mathrm{nm}\); \(\rho=\frac{4(63.55)}{(3.620\times10^{-8})^3(6.022\times10^{23})}=\)<span class="ans">8.89 g/cm³</span>.</p>"""),
  formulas=fgrid([("Density", r"\rho=\frac{nA}{a^3N_A}"), ("BCC", r"a=\frac{4r}{\sqrt3}"), ("FCC", r"a=2\sqrt2\,r"), ("Degree of polymerization", r"n=\frac{M_p}{M_{mer}}")]))
C[7] = [
 (r"The number of atoms per FCC unit cell is", ["4", "2", "1", "6"], r"8×1/8 + 6×1/2."),
 (r"The atomic packing factor of BCC is", ["0.68", "0.74", "0.52", "1.00"], r"Standard."),
 (r"Brass is an alloy of", ["copper and zinc", "copper and tin", "iron and carbon", "lead and tin"], r"Cu–Zn."),
 (r"Steel is iron alloyed mainly with", ["carbon", "copper", "zinc", "aluminum"], r"Up to ~2% C."),
 (r"A thermoplastic", ["softens on heating and can be reshaped", "cannot be remelted", "is always cross-linked", "is a ceramic"], r"PE, PVC."),
 (r"Vulcanization of rubber uses", ["sulfur", "oxygen", "chlorine", "nitrogen"], r"Cross-links chains."),
 (r"FR-4 circuit boards are", ["glass fiber–epoxy composites", "pure ceramics", "metals", "thermoplastics"], r"Composite laminate."),
 (r"Ceramics are typically", ["hard, brittle and insulating", "ductile and conductive", "soft and flexible", "magnetic"], r"Ionic/covalent bonding."),
 (r"Nylon is formed by", ["condensation polymerization", "addition polymerization", "fission", "vulcanization"], r"Water released."),
 (r"Polyethylene is made from the monomer", ["ethylene", "styrene", "vinyl chloride", "propylene"], r"C₂H₄."),
 (r"Copper, aluminum and gold have the crystal structure", ["FCC", "BCC", "HCP", "simple cubic"], r"Face-centered cubic."),
 (r"Bronze is an alloy of", ["copper and tin", "copper and zinc", "iron and nickel", "aluminum and copper"], r"Cu–Sn."),
]
@tpl(7)
def t_rho(r):
    met, st, rr, Aa = r.choice([("copper", "FCC", 0.128, 63.55), ("aluminum", "FCC", 0.143, 26.98), ("iron (α)", "BCC", 0.124, 55.85), ("chromium", "BCC", 0.125, 52.00), ("nickel", "FCC", 0.125, 58.69)])
    n = 4 if st == "FCC" else 2; a = (2 * math.sqrt(2) * rr if st == "FCC" else 4 * rr / math.sqrt(3)) * 1e-7; rho = n * Aa / (a ** 3 * NA)
    return num(f"{met.capitalize()} is {st} with atomic radius {rr} nm and atomic mass {Aa}. Its density (g/cm³):", rho, [rho / 2 if n == 4 else rho * 2, Aa / (a ** 3 * NA), rho * 1.3], None, f"\\(a={sig(a * 1e7)}\\) nm, \\(n={n}\\); \\(\\rho=nA/(a^3N_A)=\\){A(rho)} g/cm³.")
@tpl(7)
def t_lat(r):
    rr, st = r.choice([0.124, 0.128, 0.143, 0.144]), r.choice(["FCC", "BCC"]); a = 2 * math.sqrt(2) * rr if st == "FCC" else 4 * rr / math.sqrt(3)
    return num(f"The lattice parameter (nm) of a {st} metal with atomic radius {rr} nm is", a, [4 * rr / math.sqrt(3) if st == "FCC" else 2 * math.sqrt(2) * rr, 2 * rr, 4 * rr], None, f"{'\\(a=2\\sqrt2\\,r\\)' if st == 'FCC' else '\\(a=4r/\\sqrt3\\)'} \\(=\\){A(a)} nm.")
@tpl(7)
def t_dp(r):
    poly, mer = r.choice([("polyethylene", 28.05), ("polypropylene", 42.08), ("PVC", 62.50), ("polystyrene", 104.15)]); Mw = r.choice([1e5, 2.5e5, 5e5, 1e6]); n = Mw / mer
    return num(f"A {poly} sample (repeat unit {mer} g/mol) has an average molar mass of {sig(Mw)} g/mol. Degree of polymerization:", n, [mer / Mw * 1e8, Mw / mer / 2, Mw * mer / 1e6], None, f"\\(n=M/M_{{mer}}=\\){A(n)}.")
@tpl(7)
def t_alloy(r):
    al, comp = r.choice([("brass", "copper and zinc"), ("bronze", "copper and tin"), ("steel", "iron and carbon"), ("stainless steel", "iron, chromium and nickel"), ("traditional solder", "tin and lead"), ("nichrome", "nickel and chromium")])
    pool = ["copper and zinc", "copper and tin", "iron and carbon", "iron, chromium and nickel", "tin and lead", "nickel and chromium"]; w = [p for p in pool if p != comp]; r.shuffle(w)
    return ("mcq", f"{al.capitalize()} is mainly composed of", [comp] + w[:3], f"{al.capitalize()}: {comp}.")
@tpl(7)
def t_apf(r):
    st, apf = r.choice([("simple cubic", 0.52), ("BCC", 0.68), ("FCC", 0.74)]); pool = ["0.52", "0.68", "0.74", "0.34"]
    return ("mcq", f"The atomic packing factor of a {st} structure is", [f"{apf:.2f}"] + [p for p in pool if p != f"{apf:.2f}"][:3], f"Atom volume ÷ cell volume: {apf}.")

# ═══ M8 ═══
M[8] = dict(title="Nanomaterials", short="Nanomaterials", ref="Brown et al. Ch. 12; Callister Ch. 1",
  goals=["Define nanoscale and explain why properties change at that size.", "Compute surface-to-volume ratios.", "Name carbon nanomaterials and their uses in electronics."],
  lesson=r"""
<p>Nanoscale: 1–100 nm. As size shrinks, surface-to-volume ratio grows (\(3/r\) for a sphere), so a larger fraction of atoms sit on the surface. Properties change: melting point drops, color changes (gold nanoparticles look red), quantum confinement shifts band gaps (quantum dots emit by size: smaller → bluer).</p>
<p>Carbon nanomaterials: fullerenes (C₆₀), carbon nanotubes (metallic or semiconducting by chirality; very strong), graphene (one-atom-thick sheet, high mobility). Synthesis: top-down (lithography, milling) vs bottom-up (CVD, sol-gel, self-assembly). Uses: transistors, sensors, catalysts, drug delivery. Risks: toxicity and inhalation hazards.</p>
""" + box("example", "Worked example", r"""<p>Cubes of side L have \(S/V=6/L\). Going from 1 cm to 10 nm raises S/V by a factor of <span class="ans">10⁶</span>.</p>"""),
  formulas=fgrid([("Sphere S/V", r"\frac SV=\frac3r"), ("Cube S/V", r"\frac SV=\frac6L"), ("Count", r"N=\frac{V_{total}}{V_{particle}}")]))
C[8] = [
 (r"The nanoscale range is about", ["1–100 nm", "1–100 µm", "0.01–0.1 nm", "1–100 mm"], r"Definition."),
 (r"As particle size decreases, surface-to-volume ratio", ["increases", "decreases", "stays constant", "becomes zero"], r"\(3/r\)."),
 (r"Graphene is", ["a single layer of carbon atoms", "a carbon nanotube bundle", "C₆₀", "diamond film"], r"2-D sheet."),
 (r"Buckminsterfullerene has the formula", [r"\(\mathrm{C_{60}}\)", r"\(\mathrm{C_{6}}\)", r"\(\mathrm{C_{12}}\)", r"\(\mathrm{C_{100}}\)"], r"Soccer-ball shape."),
 (r"Smaller quantum dots emit light of", ["shorter wavelength (bluer)", "longer wavelength (redder)", "the same color", "no light"], r"Larger band gap."),
 (r"Gold nanoparticles in solution can appear", ["red", "gold", "black", "colorless"], r"Surface plasmon resonance."),
 (r"Chemical vapor deposition is a", ["bottom-up method", "top-down method", "milling method", "etching method only"], r"Atoms build up."),
 (r"Photolithography is a", ["top-down method", "bottom-up method", "self-assembly method", "sol-gel method"], r"Carving down."),
 (r"Carbon nanotubes can be metallic or semiconducting depending on their", ["chirality (roll-up angle)", "length only", "color", "mass"], r"Electronic structure."),
 (r"Quantum confinement occurs when particle size approaches", ["the electron's de Broglie wavelength scale", "1 mm", "the wavelength of radio waves", "1 m"], r"Nanometers."),
 (r"Nanoparticles are good catalysts mainly because of their", ["large surface area", "high density", "large size", "low reactivity"], r"More active sites."),
 (r"A key safety concern with nanoparticles is", ["inhalation toxicity", "radioactivity", "explosive decay", "magnetism"], r"Small enough to enter cells."),
]
@tpl(8)
def t_sv(r):
    d = r.choice([2, 5, 10, 20, 50, 100]); sv = 3 / (d / 2)
    return num(f"Surface-to-volume ratio (nm⁻¹) of a spherical nanoparticle {d} nm in diameter:", sv, [6 / (d / 2), 3 / d, (d / 2) / 3], None, f"\\(S/V=3/r=3/{sig(d / 2)}=\\){A(sv)} nm⁻¹.")
@tpl(8)
def t_svratio(r):
    L1, L2 = r.choice([(1e-2, 1e-8), (1e-3, 1e-8), (1e-6, 1e-9), (1e-4, 1e-7)]); f = L1 / L2
    return num(f"By what factor does surface-to-volume ratio grow when cubes of side {sig(L1)} m are cut into cubes of side {sig(L2)} m?", f, [f ** 2, f ** 3, math.sqrt(f)], None, f"\\(S/V=6/L\\), so ratio \\(=L_1/L_2=\\){A(f)}.")
@tpl(8)
def t_count(r):
    D, d = r.choice([1, 2, 10]), r.choice([10, 20, 50]); N = (D * 1e3 / d) ** 3
    return num(f"How many {d} nm spheres have the same total volume as one {D} µm sphere?", N, [D * 1e3 / d, (D * 1e3 / d) ** 2, N / 8], None, f"\\(N=(D/d)^3=\\){A(N)}.")
@tpl(8)
def t_frac(r):
    d = r.choice([3, 5, 10, 20]); a = 0.25; f = 1 - ((d - 2 * a) / d) ** 3
    return num(f"Treat the outer 0.25 nm of a {d} nm sphere as its 'surface shell'. Fraction (%) of the volume in that shell:", f * 100, [(1 - (d - a) / d) * 100, 6 * a / d * 100 * 2, f * 50], None, f"\\(1-\\left(\\dfrac{{d-2(0.25)}}{{d}}\\right)^3=\\){A(f * 100)}%.")
@tpl(8)
def t_nano(r):
    item, ans = r.choice([("one-atom-thick carbon sheet", "graphene"), ("rolled-up graphene cylinder", "carbon nanotube"), ("C₆₀ cage molecule", "fullerene"), ("semiconductor nanocrystal that emits light by size", "quantum dot")])
    pool = ["graphene", "carbon nanotube", "fullerene", "quantum dot"]
    return ("mcq", f"A {item} is called a", [ans] + [p for p in pool if p != ans], f"{ans.capitalize()}.")

# ═══ M9 ═══
M[9] = dict(title="Chemistry of water, air and soil", short="Environmental chemistry", ref="Brown et al. Ch. 16, 18",
  goals=["Compute pH, pOH and concentrations of acids and bases.", "Use ppm, hardness and BOD in water quality.", "Explain air pollutants, acid rain, ozone depletion and the greenhouse effect."],
  lesson=r"""
<p>\(\mathrm{pH}=-\log[\mathrm{H^+}]\), pH + pOH = 14 at 25 °C. Strong acids dissociate fully. Neutralization: \(M_aV_a=M_bV_b\) (1:1). Natural rain pH ≈ 5.6 (dissolved CO₂); acid rain &lt; 5.6 (SO₂, NOₓ → H₂SO₄, HNO₃).</p>
<p>Water quality: ppm = mg/L (dilute water). Hardness from Ca²⁺ and Mg²⁺ (reported as mg/L CaCO₃); temporary hardness removed by boiling. BOD: oxygen needed by microbes to break down organics (higher = more polluted). Treatment: coagulation, sedimentation, filtration, disinfection (chlorine, UV).</p>
<p>Air: CO, SO₂, NOₓ, particulates (PM2.5), ground-level ozone (smog). Stratospheric ozone is destroyed by CFCs (Cl radicals). Greenhouse gases: CO₂, CH₄, N₂O, water vapor. Soil: pH and nutrients N, P, K; heavy-metal contamination (Pb, Cd, Hg).</p>
""" + box("example", "Worked example", r"""<p>0.001 M HCl: pH = 3. 0.01 M NaOH: pOH = 2, pH = <span class="ans">12</span>.</p>"""),
  formulas=fgrid([("pH", r"\mathrm{pH}=-\log[\mathrm H^+]"), ("Water", r"\mathrm{pH}+\mathrm{pOH}=14"), ("Titration", r"M_aV_a=M_bV_b"), ("ppm", r"1\,\mathrm{ppm}=1\,\mathrm{mg/L}"), ("Hardness as CaCO₃", r"\mathrm{mg\,Ca^{2+}}\times\frac{100.09}{40.08}")]))
C[9] = [
 (r"Natural (unpolluted) rain has a pH of about", ["5.6", "7.0", "3.0", "8.5"], r"Dissolved CO₂."),
 (r"Acid rain is mainly caused by", ["SO₂ and NOₓ", "CO₂ only", "O₃", "CH₄"], r"Form strong acids."),
 (r"Stratospheric ozone is depleted mainly by", ["CFCs", "CO₂", "methane", "water vapor"], r"Chlorine radicals."),
 (r"Water hardness is caused mainly by", ["Ca²⁺ and Mg²⁺", "Na⁺ and K⁺", "Cl⁻", "dissolved O₂"], r"Divalent cations."),
 (r"A high BOD indicates", ["much organic pollution", "clean water", "high pH", "high hardness"], r"Microbes consume O₂."),
 (r"The main greenhouse gas from fossil fuel burning is", ["carbon dioxide", "nitrogen", "argon", "oxygen"], r"CO₂."),
 (r"A solution with pH 3 has [H⁺] of", [r"\(10^{-3}\) M", r"\(10^{3}\) M", "3 M", r"\(10^{-11}\) M"], r"Definition."),
 (r"Temporary hardness can be removed by", ["boiling", "adding salt", "freezing", "filtration only"], r"Precipitates CaCO₃."),
 (r"PM2.5 refers to", ["particles smaller than 2.5 µm", "pH 2.5 rain", "2.5 ppm ozone", "a CO standard"], r"Fine particulates."),
 (r"Chlorination of water is used for", ["disinfection", "softening", "removing salt", "adding fluoride"], r"Kills pathogens."),
 (r"Ground-level ozone is a component of", ["photochemical smog", "the ozone layer", "acid rain only", "clean air"], r"Secondary pollutant."),
 (r"One ppm in dilute water equals about", ["1 mg/L", "1 g/L", "1 µg/L", "1 kg/L"], r"1 mg per kg."),
]
@tpl(9)
def t_ph(r):
    c, kind = r.choice([1e-1, 1e-2, 5e-3, 2.5e-4, 1e-3, 3e-2]), r.choice(["HCl", "NaOH", "HNO₃", "KOH"]); acid = kind in ("HCl", "HNO₃")
    pH = -math.log10(c) if acid else 14 + math.log10(c)
    return num(f"pH of a {sig(c)} M {kind} solution at 25 °C:", pH, [14 - pH, -math.log10(c) if not acid else 14 + math.log10(c) + 0.5, pH / 2 + 1], None, f"{'\\(\\mathrm{pH}=-\\log c\\)' if acid else '\\(\\mathrm{pOH}=-\\log c\\), pH = 14 − pOH'} \\(=\\){A(pH)}.")
@tpl(9)
def t_hplus(r):
    pH = r.choice([2.5, 3.7, 4.2, 5.6, 8.3, 10.5]); h = 10 ** -pH
    return num(f"[H⁺] (M) of a solution with pH {pH}:", h, [10 ** -(14 - pH), pH * 1e-3, h * 10], None, f"\\([\\mathrm{{H^+}}]=10^{{-{pH}}}=\\){A(h)} M.")
@tpl(9)
def t_titr(r):
    Mb, Vb, Va = r.choice([0.1, 0.2, 0.25]), r.choice([20, 25, 30]), r.choice([10, 15, 25]); Ma = Mb * Vb / Va
    return num(f"{Va} mL of HCl is neutralized by {Vb} mL of {Mb} M NaOH. Concentration of the HCl (M):", Ma, [Mb * Va / Vb, Mb, Ma / 2], None, f"\\(M_a=M_bV_b/V_a=\\){A(Ma)} M.")
@tpl(9)
def t_ppm(r):
    mg, L = r.choice([5, 12, 25, 150]), r.choice([0.5, 2, 5, 10]); ppm = mg / L
    return num(f"{mg} mg of lead is found in {L} L of water. Concentration (ppm):", ppm, [mg * L, ppm * 1000, ppm / 1000], None, f"ppm = mg/L \\(=\\){A(ppm)} ppm.")
@tpl(9)
def t_hard(r):
    ca = r.choice([20, 40, 60, 80, 120]); h = ca * 100.09 / 40.08
    return num(f"Water contains {ca} mg/L of Ca²⁺. Hardness as mg/L CaCO₃:", h, [ca, ca * 40.08 / 100.09, ca * 2], None, f"\\({ca}\\times100.09/40.08=\\){A(h)} mg/L.")

# ═══ M10 ═══
M[10] = dict(title="Special topics: semiconductor chemistry and e-waste", short="Semiconductors, e-waste", ref="Brown et al. Ch. 12; Callister Ch. 18",
  goals=["Relate band gap to conductivity; explain intrinsic and doped semiconductors.", "Outline wafer processing chemistry (Czochralski, oxidation, etching, doping).", "Identify hazards and recovery in electronic waste."],
  lesson=r"""
<p>Band gap: conductors ~0, semiconductors ~0.5–3 eV (Si 1.12, Ge 0.67, GaAs 1.42), insulators &gt; 4 eV. Group 15 dopants (P, As) donate electrons → n-type; group 13 (B, Ga) accept → p-type. Compound semiconductors: III-V (GaAs, GaN for blue LEDs). Photon of band-gap energy: \(\lambda=1240/E_g\) nm.</p>
<p>Wafer chemistry: sand (SiO₂) → metallurgical Si → purified (Siemens process via SiHCl₃) → single crystal by Czochralski pulling → thermal oxidation grows SiO₂ → photolithography (photoresist) → etching (HF for SiO₂, plasma) → doping (diffusion or ion implantation) → metallization (Al, Cu).</p>
<p>E-waste contains Pb (solder), Hg (switches, lamps), Cd (batteries), brominated flame retardants, and valuable Au, Ag, Cu, Pd. Safe handling: collection, dismantling, controlled recovery (not open burning). RoHS restricts Pb, Hg, Cd, Cr(VI), PBB and PBDE in electronics.</p>
""" + box("example", "Worked example", r"""<p>An LED made from GaAs (\(E_g=1.42\,\mathrm{eV}\)) emits at \(\lambda=1240/1.42=\)<span class="ans">873 nm</span> (infrared).</p>"""),
  formulas=fgrid([("Band-gap photon", r"\lambda=\frac{1240}{E_g[\mathrm{eV}]}\ \mathrm{nm}"), ("Carrier density (n-type)", r"n\approx N_D"), ("Mass action", r"np=n_i^2")]))
C[10] = [
 (r"Doping silicon with phosphorus produces", ["n-type silicon", "p-type silicon", "an insulator", "a metal"], r"Group 15 donor."),
 (r"Doping silicon with boron produces", ["p-type silicon", "n-type silicon", "an insulator", "a superconductor"], r"Group 13 acceptor."),
 (r"The band gap of silicon at room temperature is about", ["1.12 eV", "0.67 eV", "5.5 eV", "3.4 eV"], r"Standard value."),
 (r"Single-crystal silicon ingots are usually grown by the", ["Czochralski process", "Haber process", "Bessemer process", "Solvay process"], r"Crystal pulling."),
 (r"Hydrofluoric acid is used in wafer processing to", ["etch silicon dioxide", "dope silicon", "grow crystals", "deposit copper"], r"Dissolves SiO₂."),
 (r"Blue LEDs are commonly made from", ["gallium nitride", "silicon", "germanium", "copper"], r"Wide band gap."),
 (r"RoHS restricts the use of", ["lead, mercury and cadmium in electronics", "silicon", "copper", "gold"], r"Hazardous substances."),
 (r"A valuable metal recovered from e-waste is", ["gold", "uranium", "sodium", "radium"], r"Connectors and pins."),
 (r"Open burning of e-waste releases", ["toxic fumes such as dioxins", "pure oxygen", "only water vapor", "nothing harmful"], r"Hazardous."),
 (r"Intrinsic semiconductor conductivity increases with temperature because", ["more electrons are excited across the gap", "the gap widens", "atoms stop vibrating", "doping increases"], r"Thermal excitation."),
 (r"GaAs is a", ["III–V compound semiconductor", "II–VI compound", "elemental semiconductor", "metal"], r"Ga group 13, As group 15."),
 (r"Thermal oxidation of silicon grows a layer of", [r"\(\mathrm{SiO_2}\)", r"\(\mathrm{Si_3N_4}\)", "SiC", r"\(\mathrm{SiH_4}\)"], r"Gate oxide."),
]
@tpl(10)
def t_led(r):
    mat, Eg = r.choice([("GaAs", 1.42), ("GaP", 2.26), ("GaN", 3.4), ("Si", 1.12), ("InP", 1.34), ("GaAsP", 1.9)]); lam = 1240 / Eg
    return num(f"Wavelength (nm) of photons with the band-gap energy of {mat} (Eg = {Eg} eV):", lam, [Eg * 1240 / 1000, 1240 / Eg / 2, 1240 * Eg / 10], None, f"\\(\\lambda=1240/E_g=\\){A(lam)} nm.")
@tpl(10)
def t_dopetype(r):
    dop, t = r.choice([("phosphorus", "n-type"), ("arsenic", "n-type"), ("antimony", "n-type"), ("boron", "p-type"), ("gallium", "p-type"), ("aluminum", "p-type")])
    return ("mcq", f"Silicon doped with {dop} is", [t, "p-type" if t == "n-type" else "n-type", "intrinsic", "an insulator"], f"{dop.capitalize()} is a group {'15 donor' if t == 'n-type' else '13 acceptor'}: {t}.")
@tpl(10)
def t_minority(r):
    ni, ND = 1.0e10, r.choice([1e14, 1e15, 1e16, 1e17]); p = ni ** 2 / ND
    return num(f"Silicon (nᵢ = 1.0×10¹⁰ cm⁻³) is doped with {sig(ND)} donors/cm³. Hole concentration (cm⁻³):", p, [ND, ni, ni / ND * 1e10], None, f"\\(p=n_i^2/N_D=\\){A(p)} cm⁻³.")
@tpl(10)
def t_class(r):
    Eg, cls = r.choice([(0, "conductor"), (0.67, "semiconductor"), (1.42, "semiconductor"), (9, "insulator"), (5.5, "insulator")])
    return ("mcq", f"A material with a band gap of {Eg} eV is classified as a", [cls] + [c for c in ["conductor", "semiconductor", "insulator", "superconductor"] if c != cls], f"Band gap {Eg} eV → {cls}.")
@tpl(10)
def t_ewaste(r):
    part, metal = r.choice([("tin-lead solder", "lead"), ("fluorescent backlight lamps", "mercury"), ("NiCd batteries", "cadmium"), ("connector pins plating", "gold"), ("PCB traces", "copper")])
    pool = ["lead", "mercury", "cadmium", "gold", "copper"]; w = [p for p in pool if p != metal]; r.shuffle(w)
    return ("mcq", f"Which metal is mainly associated with {part} in e-waste?", [metal] + w[:3], f"{part.capitalize()}: {metal}.")


if __name__ == "__main__":
    from chem_lessons import L as LESSONS
    for n, h in LESSONS.items(): M[n]["lesson"] = h
    from common import add_figs
    add_figs("chem", M, T)
    assemble("chem", "CHEM 015", "Chemistry for Engineers", "Brown, LeMay & Bursten; Brady & Senese; Callister", M, C, T, seed=15, prefix="CH",
             blurb="atoms and bonding, stoichiometry and gases, thermochemistry and fuels, electrochemistry, nuclear chemistry, engineering materials, nanomaterials, environmental and semiconductor chemistry")

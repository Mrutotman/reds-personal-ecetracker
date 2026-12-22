r"""Build content/matsci/course.js — Materials Science and Engineering (ENSC 027).
  python3 tools/courses/matsci.py
Per module: quiz = 6 concept + 14 computed items. Finals A/B/C = 100 items each (per module 4 concept not used
in the quiz + 16 computed with fresh values). Every computed answer is calculated here; distractors are the usual mistakes.
Lessons: matsci_lessons.py (statement → equation → "where"). Formula sheet: S below — every entry is explained in the lesson.
References: Callister & Rethwisch, Materials Science and Engineering: An Introduction; Askeland & Wright, The Science and Engineering of Materials.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from common import fgrid, assemble, sig

NA, kB, Rg, e, mu0, eps0, muB = 6.022e23, 8.62e-5, 8.314, 1.602e-19, 4 * math.pi * 1e-7, 8.85e-12, 9.27e-24
M, C, T = {}, {}, {n: [] for n in range(1, 6)}
def tpl(n):
    def d(f): T[n].append(f); return f
    return d
def num(q, right, wrong, sol): return ("num", q, right, wrong, None, sol)
A = lambda v, n=4: f"<span class='ans'>{sig(v, n)}</span>"
def sci(x, n=3):
    """\\(3.25\\times10^{-9}\\) style for very large or small numbers (inside math)."""
    if x == 0: return "0"
    k = int(math.floor(math.log10(abs(x))))
    if -3 <= k <= 4: return sig(x, n)
    return f"{sig(x / 10 ** k, n)}\\times10^{{{k}}}"

# Metals: name: (structure, R nm, A g/mol, rho g/cm3)
MET = {"copper": ("FCC", 0.128, 63.55, 8.94), "aluminum": ("FCC", 0.143, 26.98, 2.71), "nickel": ("FCC", 0.125, 58.69, 8.90),
       "silver": ("FCC", 0.144, 107.87, 10.49), "lead": ("FCC", 0.175, 207.2, 11.35), "gold": ("FCC", 0.144, 196.97, 19.32),
       "iron (α)": ("BCC", 0.124, 55.85, 7.87), "chromium": ("BCC", 0.125, 52.00, 7.19), "molybdenum": ("BCC", 0.136, 95.95, 10.22),
       "tungsten": ("BCC", 0.137, 183.84, 19.3), "tantalum": ("BCC", 0.143, 180.95, 16.6)}
NCELL = {"SC": 1, "BCC": 2, "FCC": 4}
def a_of(st, R): return {"SC": 2 * R, "BCC": 4 * R / math.sqrt(3), "FCC": 2 * math.sqrt(2) * R}[st]
A_EQ = {"SC": "a=2R", "BCC": "a=4R/\\sqrt3", "FCC": "a=2R\\sqrt2"}

S = {}

# ═══════════════════════ M1 ═══════════════════════
M[1] = dict(title="Atomic structure, bonding and crystal structures", short="Bonding, crystals", ref="Callister Ch. 2–3",
  goals=["Relate bonding type to the bonding-energy curve and to properties.", "Compute lattice parameter, APF and theoretical density of SC, BCC and FCC metals.",
         "Write Miller indices; compute linear and planar densities.", "Use Bragg's law to index X-ray diffraction peaks."])
S[1] = [("Bonding energy", r"E_N = -\frac{A}{r} + \frac{B}{r^n}"), ("Force", r"F = -\frac{dE}{dr},\quad F = 0 \text{ at } r_0"),
        ("Equilibrium spacing", r"r_0 = \left(\frac{nB}{A}\right)^{1/(n-1)}"), ("Percent ionic character", r"\%IC = \left[1 - e^{-0.25(X_A - X_B)^2}\right]\times100"),
        ("Cube edge", r"\text{SC } a = 2R,\quad \text{BCC } a = \frac{4R}{\sqrt3},\quad \text{FCC } a = 2R\sqrt2"),
        ("Atoms per cell", r"n = N_i + \frac{N_f}{2} + \frac{N_c}{8}:\ \text{SC }1,\ \text{BCC }2,\ \text{FCC }4"),
        ("APF", r"\mathrm{APF} = \frac{n\cdot\frac43\pi R^3}{a^3}:\ 0.52,\ 0.68,\ 0.74"), ("Theoretical density", r"\rho = \frac{nA}{V_CN_A}"),
        ("Linear density", r"LD = \frac{\text{atoms centred on the line}}{\text{line length}}"), ("Planar density", r"PD = \frac{\text{atoms centred on the plane}}{\text{plane area}}"),
        ("Interplanar spacing (cubic)", r"d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}"), ("Bragg's law", r"n\lambda = 2d_{hkl}\sin\theta")]
C[1] = [
 (r"The bond that forms by sharing electrons between neighbouring atoms is", ["covalent", "ionic", "metallic", "van der Waals"], r"Shared pairs, directional."),
 (r"Metallic bonding is best described as", ["positive ion cores in a sea of free valence electrons", "transfer of electrons from one atom to another", "shared electron pairs between two atoms", "attraction between permanent dipoles"], r"The free electrons give conduction and ductility."),
 (r"The bonding energy curve has its minimum at", ["the equilibrium spacing r₀, where the net force is zero", "the point where the force is greatest", "r = 0", "infinite separation"], r"\(F = -dE/dr = 0\) at the minimum."),
 (r"A deeper bonding-energy well (larger E₀) usually means", ["a higher melting temperature", "a lower melting temperature", "a larger coefficient of thermal expansion", "a lower elastic modulus"], r"More energy needed to separate atoms."),
 (r"Hydrogen bonding and van der Waals bonding are", ["secondary bonds, much weaker than primary bonds", "primary bonds stronger than covalent bonds", "types of metallic bonding", "found only in ceramics"], r"0.1–10 % of primary bond energies."),
 (r"The coordination number of the FCC structure is", ["12", "8", "6", "4"], r"Each atom touches 12 neighbours."),
 (r"The coordination number of the BCC structure is", ["8", "12", "6", "4"], r"The corner atoms around the body centre."),
 (r"The atomic packing factor of FCC and HCP is", ["0.74", "0.68", "0.52", "1.00"], r"Both are close-packed."),
 (r"In the BCC unit cell the atoms touch along the", ["body diagonal", "face diagonal", "cube edge", "they do not touch"], r"\(4R = a\sqrt3\)."),
 (r"In the FCC unit cell the atoms touch along the", ["face diagonal", "body diagonal", "cube edge", "they do not touch"], r"\(4R = a\sqrt2\)."),
 (r"FCC and HCP differ in", ["the stacking sequence of close-packed planes (ABCABC vs ABAB)", "their packing factor", "their coordination number", "the size of their atoms"], r"Same APF and CN, different stacking."),
 (r"The ability of a material to exist in more than one crystal structure is called", ["polymorphism (allotropy)", "anisotropy", "isotropy", "amorphism"], r"Iron: BCC → FCC → BCC."),
 (r"A material whose properties depend on direction is", ["anisotropic", "isotropic", "amorphous", "polymorphic"], r"Single crystals usually are."),
 (r"A polycrystalline metal with randomly oriented grains is usually", ["isotropic in its bulk properties", "strongly anisotropic", "amorphous", "a single crystal"], r"Directional effects average out."),
 (r"Glass is an example of a(n)", ["noncrystalline (amorphous) solid", "single crystal", "FCC metal", "polycrystal"], r"No long-range order."),
 (r"Miller indices of a plane are the", ["reciprocals of its intercepts, cleared of fractions", "intercepts themselves", "coordinates of a point on the plane", "angles the plane makes with the axes"], r"Take reciprocals, clear fractions."),
 (r"A plane parallel to the y- and z-axes that cuts x at a is the", ["(100) plane", "(111) plane", "(010) plane", "(110) plane"], r"Intercepts 1, ∞, ∞ → reciprocals 1, 0, 0."),
 (r"In cubic crystals the direction [hkl] is", ["perpendicular to the plane (hkl)", "parallel to the plane (hkl)", "at 45° to the plane (hkl)", "unrelated to the plane (hkl)"], r"Only in cubic systems."),
 (r"The close-packed planes of FCC belong to the family", ["{111}", "{100}", "{110}", "{210}"], r"Highest planar density."),
 (r"X-ray diffraction peaks occur when", ["waves scattered by parallel planes are in phase (Bragg's law)", "the X-rays are absorbed", "the specimen melts", "electrons are emitted"], r"Path difference = nλ."),
 (r"Ionic bonding is favoured between atoms with", ["a large difference in electronegativity", "equal electronegativities", "the same number of valence electrons", "only metallic character"], r"Electron transfer."),
]
@tpl(1)
def t_a(r):
    name = r.choice(list(MET)); st, R, Am, _ = MET[name]; a = a_of(st, R)
    w = [a_of(x, R) for x in ("SC", "BCC", "FCC") if x != st] + [R * math.sqrt(2)]
    return num(f"{name.capitalize()} has the {st} structure and an atomic radius of {R} nm. Its lattice parameter (nm) is", a, w,
               f"For {st}, \\({A_EQ[st]}\\), so \\(a=\\){A(a)} nm.")
@tpl(1)
def t_rho(r):
    name = r.choice(list(MET)); st, R, Am, _ = MET[name]; a = a_of(st, R); n = NCELL[st]
    rho = n * Am / ((a * 1e-7) ** 3 * NA); other = 2 if n == 4 else 4
    return num(f"Compute the theoretical density (g/cm³) of {name}: {st}, R = {R} nm, A = {Am} g/mol.", rho, [other * Am / ((a * 1e-7) ** 3 * NA), Am / ((a * 1e-7) ** 3 * NA), n * Am / ((2 * R * 1e-7) ** 3 * NA)],
               f"\\({A_EQ[st]}={sig(a)}\\ \\mathrm{{nm}}={sci(a * 1e-7, 4)}\\ \\mathrm{{cm}}\\); \\(V_C=a^3\\), \\(n={n}\\). \\(\\rho=\\dfrac{{nA}}{{V_CN_A}}=\\dfrac{{{n}({Am})}}{{({sci(a * 1e-7, 4)})^3(6.022\\times10^{{23}})}}=\\){A(rho)} g/cm³.")
@tpl(1)
def t_R_from_rho(r):
    name = r.choice([k for k in MET if MET[k][0] in ("FCC", "BCC")]); st, R0, Am, rho = MET[name]; n = NCELL[st]
    a = (n * Am / (rho * NA)) ** (1 / 3) * 1e7; R = {"BCC": a * math.sqrt(3) / 4, "FCC": a / (2 * math.sqrt(2))}[st]
    w = [a / 2, (a * math.sqrt(3) / 4 if st == "FCC" else a / (2 * math.sqrt(2))), a]
    return num(f"{name.capitalize()} ({st}) has a density of {rho} g/cm³ and A = {Am} g/mol. Its atomic radius (nm) is", R, w,
               f"\\(a^3=\\dfrac{{nA}}{{\\rho N_A}}\\Rightarrow a={sig(a)}\\ \\mathrm{{nm}}\\); then from \\({A_EQ[st]}\\), \\(R=\\){A(R)} nm.")
@tpl(1)
def t_apf(r):
    st = r.choice(["SC", "BCC", "FCC"]); v = {"SC": 0.524, "BCC": 0.680, "FCC": 0.740}[st]
    pool = ["0.52", "0.68", "0.74", "1.00"]; right = sig(v, 2)
    return ("mcq", f"The atomic packing factor of the {st} structure (hard spheres) is", [right] + [x for x in pool if x != right],
            f"\\(\\mathrm{{APF}}=n\\tfrac43\\pi R^3/a^3\\) with \\(n={NCELL[st]}\\) and \\({A_EQ[st]}\\): {A(v, 2)}.")
@tpl(1)
def t_ncell(r):
    st, n, why = r.choice([("BCC", 2, "8 corners × 1/8 + 1 centre"), ("FCC", 4, "8 corners × 1/8 + 6 faces × 1/2"), ("SC", 1, "8 corners × 1/8"), ("HCP", 6, "12 corners × 1/6 + 2 faces × 1/2 + 3 inside")])
    pool = ["1", "2", "4", "6", "8"]
    return ("mcq", f"How many atoms belong to one {st} unit cell?", [str(n)] + [x for x in pool if x != str(n)][:3], f"{why} = {A(n)}.")
@tpl(1)
def t_d(r):
    name = r.choice(list(MET)); st, R, Am, _ = MET[name]; a = a_of(st, R)
    h, k, l = r.choice([(1, 1, 0), (1, 1, 1), (2, 0, 0), (2, 1, 1), (2, 2, 0), (3, 1, 0), (3, 1, 1)]); s = h * h + k * k + l * l; d = a / math.sqrt(s)
    return num(f"{name.capitalize()} is {st} with a = {sig(a)} nm. The interplanar spacing d₍{h}{k}{l}₎ (nm) is", d, [a / s, a / (h + k + l), a * math.sqrt(s)],
               f"\\(d_{{hkl}}=\\dfrac{{a}}{{\\sqrt{{h^2+k^2+l^2}}}}=\\dfrac{{{sig(a)}}}{{\\sqrt{{{s}}}}}=\\){A(d)} nm.")
@tpl(1)
def t_bragg(r):
    name = r.choice(list(MET)); st, R, Am, _ = MET[name]; a = a_of(st, R); lam = 0.1542
    h, k, l = r.choice([(1, 1, 0), (2, 0, 0), (2, 1, 1)] if st == "BCC" else [(1, 1, 1), (2, 0, 0), (2, 2, 0), (3, 1, 1)])
    d = a / math.sqrt(h * h + k * k + l * l); th = math.degrees(math.asin(lam / (2 * d)))
    return num(f"Monochromatic X-rays (λ = 0.1542 nm) strike {name} ({st}, a = {sig(a)} nm). The first-order diffraction angle 2θ (degrees) for the ({h}{k}{l}) planes is",
               2 * th, [th, math.degrees(math.asin(min(lam / d, 0.999))), 2 * math.degrees(math.asin(lam / (4 * d)))],
               f"\\(d_{{{h}{k}{l}}}=a/\\sqrt{{{h*h+k*k+l*l}}}={sig(d)}\\ \\mathrm{{nm}}\\). \\(\\sin\\theta=\\dfrac{{n\\lambda}}{{2d}}=\\dfrac{{0.1542}}{{2({sig(d)})}}\\Rightarrow\\theta={sig(th)}^\\circ\\), so \\(2\\theta=\\){A(2 * th)}°.")
@tpl(1)
def t_bragg_a(r):
    name = r.choice(list(MET)); st, R, Am, _ = MET[name]; a = a_of(st, R); lam = 0.1542
    h, k, l = (1, 1, 0) if st == "BCC" else (1, 1, 1); s = h * h + k * k + l * l; d = a / math.sqrt(s); tt = 2 * math.degrees(math.asin(lam / (2 * d)))
    tt = round(tt, 2); d2 = lam / (2 * math.sin(math.radians(tt / 2))); a2 = d2 * math.sqrt(s)
    return num(f"A {st} metal gives its ({h}{k}{l}) first-order peak at 2θ = {tt}° with λ = 0.1542 nm. Its lattice parameter (nm) is", a2, [d2, lam / (2 * math.sin(math.radians(tt))) * math.sqrt(s), d2 * s],
               f"\\(d=\\dfrac{{\\lambda}}{{2\\sin\\theta}}=\\dfrac{{0.1542}}{{2\\sin{sig(tt / 2)}^\\circ}}={sig(d2)}\\ \\mathrm{{nm}}\\); \\(a=d\\sqrt{{h^2+k^2+l^2}}=\\){A(a2)} nm.")
@tpl(1)
def t_miller(r):
    icpt, ans, w = r.choice([("1, ∞, ∞", "(100)", ["(111)", "(011)", "(010)"]), ("1, 1, ∞", "(110)", ["(001)", "(111)", "(101)"]), ("1, 1, 1", "(111)", ["(100)", "(110)", "(333)"]),
                             ("½, 1, ∞", "(210)", ["(120)", "(112)", "(201)"]), ("1, ½, ⅓", "(123)", ["(321)", "(132)", "(111)"]), ("½, ∞, 1", "(201)", ["(102)", "(210)", "(120)"]),
                             ("∞, ½, ∞", "(020)", ["(200)", "(002)", "(120)"])])
    return ("mcq", f"A plane cuts the x, y and z axes at {icpt} (in units of a). Its Miller indices are", [ans] + w, f"Take reciprocals of the intercepts and clear fractions: {ans}.")
@tpl(1)
def t_ld(r):
    st, dirn, f, txt = r.choice([("FCC", "[110]", lambda R: 1 / (2 * R), "2 atoms on 4R"), ("FCC", "[100]", lambda R: 1 / (2 * math.sqrt(2) * R), "1 atom on a = 2R√2"),
                                 ("BCC", "[111]", lambda R: 1 / (2 * R), "2 atoms on 4R"), ("BCC", "[100]", lambda R: math.sqrt(3) / (4 * R), "1 atom on a = 4R/√3")])
    name = r.choice([k for k in MET if MET[k][0] == st]); R = MET[name][1]; LD = f(R)
    return num(f"Linear density (atoms/nm) along {dirn} in {name} ({st}, R = {R} nm):", LD, [1 / R, 1 / (4 * R), LD * 2],
               f"{txt}: \\(LD=\\){A(LD)} nm⁻¹.")
@tpl(1)
def t_pd(r):
    st, pl, f, txt = r.choice([("FCC", "(100)", lambda R: 1 / (4 * R * R), "2 atoms on a² = 8R²"), ("FCC", "(110)", lambda R: 1 / (4 * math.sqrt(2) * R * R), "2 atoms on a·a√2 = 8√2R²"),
                               ("BCC", "(110)", lambda R: 3 / (8 * math.sqrt(2) * R * R), "2 atoms on a·a√2 = 16√2R²/3"), ("BCC", "(100)", lambda R: 3 / (16 * R * R), "1 atom on a² = 16R²/3")])
    name = r.choice([k for k in MET if MET[k][0] == st]); R = MET[name][1]; PD = f(R)
    return num(f"Planar density (atoms/nm²) of the {pl} plane in {name} ({st}, R = {R} nm):", PD, [PD * 2, PD / 2, 1 / (math.pi * R * R)],
               f"{txt}: \\(PD=\\){A(PD)} nm⁻².")
@tpl(1)
def t_r0(r):
    A_, B, n = r.choice([(1.436, 5.86e-6, 9), (1.436, 7.32e-6, 8), (2.0, 1.0e-5, 10), (1.6, 5.0e-6, 9)])
    r0 = (n * B / A_) ** (1 / (n - 1)); E0 = -A_ / r0 + B / r0 ** n
    if r.random() < 0.5:
        return num(f"For an ion pair, \\(E_N=-A/r+B/r^n\\) with A = {A_} eV·nm, B = \\({sci(B)}\\) eV·nm\\(^{{{n}}}\\), n = {n}. The equilibrium spacing r₀ (nm) is", r0,
                   [(B / A_) ** (1 / (n - 1)), (n * B / A_) ** (1 / n), (n * B / A_) ** (1 / (n + 1))], f"Set \\(dE/dr=0\\): \\(r_0=(nB/A)^{{1/(n-1)}}=({sig(n * B / A_)})^{{1/{n - 1}}}=\\){A(r0)} nm.")
    return num(f"For an ion pair, \\(E_N=-A/r+B/r^n\\) with A = {A_} eV·nm, B = \\({sci(B)}\\) eV·nm\\(^{{{n}}}\\), n = {n}. The bonding energy E₀ (eV) is", E0,
               [-A_ / r0, -E0, -A_ / r0 - B / r0 ** n], f"\\(r_0=(nB/A)^{{1/(n-1)}}={sig(r0)}\\) nm; \\(E_0=-A/r_0+B/r_0^n=\\){A(E0)} eV.")
@tpl(1)
def t_ic(r):
    a, xa, b, xb = r.choice([("Na", 0.9, "Cl", 3.0), ("Mg", 1.2, "O", 3.5), ("Si", 1.8, "O", 3.5), ("Ga", 1.6, "As", 2.0), ("Ca", 1.0, "F", 4.0), ("Al", 1.5, "O", 3.5), ("Zn", 1.6, "S", 2.5)])
    ic = (1 - math.exp(-0.25 * (xa - xb) ** 2)) * 100
    return num(f"Electronegativities: {a} = {xa}, {b} = {xb}. Percent ionic character of the {a}–{b} bond:", ic, [math.exp(-0.25 * (xa - xb) ** 2) * 100, (1 - math.exp(-0.25 * abs(xa - xb))) * 100, (1 - math.exp(-(xa - xb) ** 2)) * 100],
               f"\\(\\%IC=[1-e^{{-0.25({xa}-{xb})^2}}]\\times100=\\){A(ic)} %.")

# ═══════════════════════ M2 ═══════════════════════
M[2] = dict(title="Imperfections and diffusion", short="Defects, diffusion", ref="Callister Ch. 4–5",
  goals=["Compute equilibrium vacancy concentrations and convert wt% ↔ at%.", "Describe dislocations, grain boundaries and the ASTM grain-size number.",
         "Apply Fick's first law to steady-state diffusion.", "Solve carburizing problems with the error function and the Arrhenius diffusion coefficient."])
S[2] = [("Atoms per volume", r"N = \frac{N_A\rho}{A}"), ("Equilibrium vacancies", r"N_v = N\exp\!\left(-\frac{Q_v}{kT}\right)"),
        ("wt% → at%", r"C_1' = \frac{C_1A_2}{C_1A_2 + C_2A_1}\times100"), ("at% → wt%", r"C_1 = \frac{C_1'A_1}{C_1'A_1 + C_2'A_2}\times100"),
        ("Size rule (Hume-Rothery)", r"\Delta r = \frac{|r_1 - r_2|}{r_1}\times100 \lt 15\%"), ("ASTM grain size", r"n = 2^{N-1}\ \text{grains/in}^2\text{ at }100\times"),
        ("Other magnification", r"n_M\left(\frac{M}{100}\right)^2 = 2^{N-1}"), ("Fick's first law", r"J = -D\frac{dC}{dx}"),
        ("Fick's second law", r"\frac{\partial C}{\partial t} = D\frac{\partial^2C}{\partial x^2}"),
        ("Carburizing solution", r"\frac{C_x - C_0}{C_s - C_0} = 1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)"), ("Same profile", r"Dt = \text{constant}"),
        ("Diffusion coefficient", r"D = D_0\exp\!\left(-\frac{Q_d}{RT}\right)"), ("Activation energy from two points", r"Q_d = -R\,\frac{\ln D_1 - \ln D_2}{1/T_1 - 1/T_2}")]
C[2] = [
 (r"A vacancy is", ["a normally occupied lattice site from which an atom is missing", "an extra atom squeezed between lattice sites", "a foreign atom on a lattice site", "a line defect"], r"Point defect."),
 (r"A self-interstitial is", ["a host atom crowded into an interstitial site", "a missing atom", "an impurity atom on a lattice site", "a grain boundary"], r"Large distortion, rare in metals."),
 (r"The number of vacancies in a metal", ["increases exponentially with temperature", "decreases with temperature", "is independent of temperature", "is zero above room temperature"], r"\(N_v = N e^{-Q_v/kT}\)."),
 (r"Carbon dissolved in iron occupies", ["interstitial sites", "substitutional sites", "vacancies only", "grain boundaries only"], r"Small atom."),
 (r"Copper and nickel are completely soluble in each other because they satisfy", ["the Hume-Rothery rules (similar size, structure, electronegativity, valence)", "the lever rule", "Fick's first law", "Bragg's law"], r"Isomorphous system."),
 (r"In an edge dislocation the Burgers vector is", ["perpendicular to the dislocation line", "parallel to the dislocation line", "zero", "along the grain boundary"], r"Screw: parallel."),
 (r"In a screw dislocation the Burgers vector is", ["parallel to the dislocation line", "perpendicular to the dislocation line", "zero", "normal to the slip plane"], r"Spiral ramp."),
 (r"A grain boundary is a(n)", ["interfacial (planar) defect", "point defect", "line defect", "volume defect"], r"Separates grains of different orientation."),
 (r"A larger ASTM grain-size number N means", ["smaller grains", "larger grains", "fewer grains per unit area", "a single crystal"], r"\(n = 2^{N-1}\) grows with N."),
 (r"A twin boundary is a boundary across which", ["the atoms are mirror images", "the composition changes", "atoms are missing", "there is no crystal structure"], r"Special grain boundary."),
 (r"Diffusion of an atom by jumping into an adjacent empty site is", ["vacancy diffusion", "interstitial diffusion", "self-interstitial diffusion", "grain growth"], r"Needs vacancies."),
 (r"Interstitial diffusion is usually faster than vacancy diffusion because", ["interstitial atoms are small and empty interstitial sites are plentiful", "interstitial atoms are larger", "vacancies are more common", "it needs more energy"], r"No vacancy needed."),
 (r"Steady-state diffusion means the", ["concentration profile does not change with time", "flux is zero", "diffusion coefficient is zero", "concentration is uniform"], r"Fick's first law applies."),
 (r"In Fick's first law the minus sign shows that atoms diffuse", ["down the concentration gradient", "up the concentration gradient", "only along grain boundaries", "only at high pressure"], r"High → low concentration."),
 (r"The diffusion coefficient increases with temperature because", ["more atoms have enough energy to jump the activation barrier", "the lattice contracts", "vacancies disappear", "the activation energy rises"], r"Arrhenius behaviour."),
 (r"A plot of ln D versus 1/T is a straight line whose slope is", ["−Q_d/R", "Q_d/R", "D₀", "−R/Q_d"], r"\(\ln D = \ln D_0 - (Q_d/R)(1/T)\)."),
 (r"Carburizing hardens the surface of a steel by", ["diffusing carbon into the surface at high temperature", "removing carbon from the surface", "adding nickel to the bulk", "cold working the surface"], r"Case hardening."),
 (r"Doping a silicon wafer with phosphorus is done by", ["diffusion (or ion implantation) at high temperature", "casting", "rolling", "electroplating"], r"Predeposition and drive-in."),
 (r"For the same carburized depth profile, raising the temperature", ["shortens the required time, since Dt is constant", "lengthens the required time", "does not change the time", "makes Dt larger"], r"Larger D → smaller t."),
 (r"Atoms diffuse fastest along", ["surfaces and grain boundaries", "the bulk lattice of a single crystal", "dislocation-free regions", "close-packed planes only"], r"Open structure, lower activation energy."),
]
METV = {"copper": (8.4, 63.5, 0.90), "aluminum": (2.62, 26.98, 0.75), "nickel": (8.7, 58.69, 1.45), "silver": (10.3, 107.87, 1.10), "gold": (18.6, 196.97, 0.98)}
@tpl(2)
def t_vac(r):
    name = r.choice(list(METV)); rho, Am, Qv = METV[name]; T = r.choice([600, 800, 900, 1000]) if name != "aluminum" else r.choice([400, 500, 600])
    TK = T + 273; N = NA * rho / Am * 1e6; Nv = N * math.exp(-Qv / (kB * TK))
    return ("fmt", f"Compute the equilibrium number of vacancies per cubic metre in {name} at {T} °C (Q_v = {Qv} eV/atom, ρ = {rho} g/cm³ at that temperature, A = {Am} g/mol).",
            Nv, [N * math.exp(-Qv / (kB * T)), Nv * 1e-6, N * math.exp(-Qv / (2 * kB * TK))],
            lambda v: f"\\({sci(v)}\\ \\mathrm{{m^{{-3}}}}\\)",
            f"\\(N=\\dfrac{{N_A\\rho}}{{A}}=\\dfrac{{(6.022\\times10^{{23}})({rho}\\times10^6)}}{{{Am}}}={sci(N)}\\ \\mathrm{{m^{{-3}}}}\\). "
            f"\\(N_v=N\\exp(-Q_v/kT)={sci(N)}\\exp\\!\\left[-\\dfrac{{{Qv}}}{{(8.62\\times10^{{-5}})({TK})}}\\right]={sci(Nv)}\\ \\mathrm{{m^{{-3}}}}\\).")
@tpl(2)
def t_vacfrac(r):
    Qv = r.choice([0.8, 0.9, 1.0, 1.1, 1.2]); T = r.choice([500, 700, 900, 1100]); TK = T + 273; f = math.exp(-Qv / (kB * TK))
    return ("fmt", f"A metal has a vacancy formation energy of {Qv} eV/atom. The fraction of lattice sites that are vacant at {T} °C is", f,
            [math.exp(-Qv / (kB * T)), math.exp(-Qv / (2 * kB * TK)), math.exp(-kB * TK / Qv)], lambda v: f"\\({sci(v)}\\)",
            f"\\(\\dfrac{{N_v}}{{N}}=\\exp\\!\\left(-\\dfrac{{Q_v}}{{kT}}\\right)=\\exp\\!\\left[-\\dfrac{{{Qv}}}{{(8.62\\times10^{{-5}})({TK})}}\\right]={sci(f)}\\). Use kelvin: {T} °C = {TK} K.")
ALL = {"Cu": 63.55, "Ni": 58.69, "Al": 26.98, "Fe": 55.85, "C": 12.01, "Zn": 65.38, "Sn": 118.71, "Si": 28.09, "Mg": 24.31, "Ag": 107.87}
@tpl(2)
def t_wt_at(r):
    a, b, Ca = r.choice([("Cu", "Zn", 70), ("Al", "Cu", 95.5), ("Fe", "C", 99.2), ("Cu", "Sn", 90), ("Al", "Mg", 97), ("Ag", "Cu", 92.5), ("Al", "Si", 88)])
    Cb = round(100 - Ca, 2); Aa, Ab = ALL[a], ALL[b]; Cbp = Cb * Aa / (Cb * Aa + Ca * Ab) * 100
    return num(f"An alloy is {Ca} wt% {a} and {Cb} wt% {b}. Its composition in atom percent {b} is", Cbp, [Cb, Cb * Ab / (Cb * Ab + Ca * Aa) * 100, Ca * Ab / (Ca * Ab + Cb * Aa) * 100],
               f"\\(C_{{{b}}}'=\\dfrac{{C_{{{b}}}A_{{{a}}}}}{{C_{{{b}}}A_{{{a}}}+C_{{{a}}}A_{{{b}}}}}\\times100=\\dfrac{{{Cb}({Aa})}}{{{Cb}({Aa})+{Ca}({Ab})}}\\times100=\\){A(Cbp)} at%.")
@tpl(2)
def t_at_wt(r):
    a, b, Cap = r.choice([("Cu", "Ni", 60), ("Fe", "C", 95), ("Al", "Cu", 98), ("Cu", "Zn", 65), ("Ag", "Cu", 85)])
    Cbp = 100 - Cap; Aa, Ab = ALL[a], ALL[b]; Cb = Cbp * Ab / (Cbp * Ab + Cap * Aa) * 100
    return num(f"An alloy is {Cap} at% {a} and {Cbp} at% {b}. Its composition in weight percent {b} is", Cb, [Cbp, Cbp * Aa / (Cbp * Aa + Cap * Ab) * 100, 100 - Cb],
               f"\\(C_{{{b}}}=\\dfrac{{C_{{{b}}}'A_{{{b}}}}}{{C_{{{b}}}'A_{{{b}}}+C_{{{a}}}'A_{{{a}}}}}\\times100=\\dfrac{{{Cbp}({Ab})}}{{{Cbp}({Ab})+{Cap}({Aa})}}\\times100=\\){A(Cb)} wt%.")
@tpl(2)
def t_size(r):
    a, ra, b, rb = r.choice([("Cu", 0.128, "Ni", 0.125), ("Cu", 0.128, "Zn", 0.133), ("Cu", 0.128, "Ag", 0.144), ("Al", 0.143, "Cu", 0.128), ("Fe", 0.124, "Cr", 0.125), ("Cu", 0.128, "Pb", 0.175)])
    d = abs(ra - rb) / ra * 100
    return num(f"Atomic radii: {a} = {ra} nm (host), {b} = {rb} nm. The percent difference in atomic size (Hume-Rothery size rule) is", d, [abs(ra - rb) / rb * 100, abs(ra - rb) * 100, d / 2],
               f"\\(\\Delta r=\\dfrac{{|r_{{{a}}}-r_{{{b}}}|}}{{r_{{{a}}}}}\\times100=\\dfrac{{{sig(abs(ra - rb))}}}{{{ra}}}\\times100=\\){A(d)} % — {'within' if d < 15 else 'beyond'} the 15 % limit.")
@tpl(2)
def t_astm(r):
    N = r.choice([4, 5, 6, 7, 8, 9]); Mg = r.choice([100, 50, 200, 400])
    if Mg == 100:
        n = 2 ** (N - 1)
        return num(f"A metal has an ASTM grain-size number of {N}. Number of grains per square inch at 100×:", n, [2 ** N, 2 ** (N - 2), N * 2],
                   f"\\(n=2^{{N-1}}=2^{{{N - 1}}}=\\){A(n)} grains/in².")
    nM = 2 ** (N - 1) / (Mg / 100) ** 2
    return num(f"At {Mg}× a micrograph shows {sig(nM)} grains per square inch. The ASTM grain-size number N is", N, [N + 2 * math.log2(Mg / 100), 1 + math.log2(nM), N + 1],
               f"\\(2^{{N-1}}=n_M(M/100)^2={sig(nM)}({sig(Mg / 100)})^2={sig(2 ** (N - 1))}\\); \\(N=1+\\log_2{sig(2 ** (N - 1))}=\\){A(N)}.")
@tpl(2)
def t_flux(r):
    D = r.choice([3e-11, 5e-11, 1.2e-10, 8e-12]); C1, C2 = r.choice([(1.2, 0.8), (1.5, 0.6), (2.0, 0.5), (0.9, 0.3)]); x1, x2 = r.choice([(5, 10), (2, 6), (1, 4)])
    J = -D * (C2 - C1) / ((x2 - x1) * 1e-3)
    return ("fmt", f"Carbon diffuses through a steel plate at steady state, D = \\({sci(D)}\\ \\mathrm{{m^2/s}}\\). The carbon concentration is {C1} kg/m³ at {x1} mm and {C2} kg/m³ at {x2} mm below the surface. The diffusion flux is",
            J, [J * 1000, J / 1000, D * (C1 - C2) / (x2 - x1)], lambda v: f"\\({sci(v)}\\ \\mathrm{{kg/m^2\\cdot s}}\\)",
            f"\\(J=-D\\dfrac{{C_B-C_A}}{{x_B-x_A}}=-({sci(D)})\\dfrac{{{C2}-{C1}}}{{({x2}-{x1})\\times10^{{-3}}}}={sci(J)}\\ \\mathrm{{kg/m^2\\cdot s}}\\).")
DIF = {"C in α-Fe": (1.1e-6, 87.4), "C in γ-Fe": (2.3e-5, 148), "Fe in α-Fe": (2.8e-4, 251), "Cu in Cu": (7.8e-5, 211), "Zn in Cu": (2.4e-5, 189), "Al in Al": (2.3e-4, 144), "Cu in Al": (6.5e-5, 136)}
@tpl(2)
def t_D(r):
    sp_ = r.choice(list(DIF)); D0, Q = DIF[sp_]; T = r.choice([500, 600, 700, 900, 1000] if "Fe" in sp_ or "Cu in Cu" == sp_ else [400, 450, 500])
    TK = T + 273; D = D0 * math.exp(-Q * 1000 / (Rg * TK))
    return ("fmt", f"For {sp_}, D₀ = \\({sci(D0)}\\ \\mathrm{{m^2/s}}\\) and Q_d = {Q} kJ/mol. The diffusion coefficient at {T} °C is", D,
            [D0 * math.exp(-Q * 1000 / (Rg * T)), D0 * math.exp(-Q / (Rg * TK)), D0 * math.exp(-Q * 1000 / (kB * TK * 1e5))], lambda v: f"\\({sci(v)}\\ \\mathrm{{m^2/s}}\\)",
            f"\\(D=D_0\\exp\\!\\left(-\\dfrac{{Q_d}}{{RT}}\\right)=({sci(D0)})\\exp\\!\\left[-\\dfrac{{{Q}\\times10^3}}{{(8.314)({TK})}}\\right]={sci(D)}\\ \\mathrm{{m^2/s}}\\).")
@tpl(2)
def t_Q(r):
    sp_ = r.choice(list(DIF)); D0, Q = DIF[sp_]; T1, T2 = r.choice([(500, 700), (600, 900), (400, 550)]); K1, K2 = T1 + 273, T2 + 273
    D1, D2 = D0 * math.exp(-Q * 1000 / (Rg * K1)), D0 * math.exp(-Q * 1000 / (Rg * K2))
    D1r, D2r = float(f"{D1:.3g}"), float(f"{D2:.3g}"); Qc = -Rg * (math.log(D1r) - math.log(D2r)) / (1 / K1 - 1 / K2) / 1000
    return num(f"The diffusion coefficient of a species is \\({sci(D1r)}\\ \\mathrm{{m^2/s}}\\) at {T1} °C and \\({sci(D2r)}\\ \\mathrm{{m^2/s}}\\) at {T2} °C. The activation energy (kJ/mol) is", Qc,
               [-Rg * (math.log(D1r) - math.log(D2r)) / (1 / T1 - 1 / T2) / 1000, Qc / Rg, -(math.log10(D1r) - math.log10(D2r)) * Rg / (1 / K1 - 1 / K2) / 1000],
               f"\\(Q_d=-R\\dfrac{{\\ln D_1-\\ln D_2}}{{1/T_1-1/T_2}}=-8.314\\dfrac{{\\ln({sci(D1r)})-\\ln({sci(D2r)})}}{{1/{K1}-1/{K2}}}\\) J/mol \\(=\\){A(Qc)} kJ/mol.")
def erfinv(y):
    lo, hi = 0.0, 4.0
    for _ in range(80):
        m = (lo + hi) / 2
        if math.erf(m) < y: lo = m
        else: hi = m
    return (lo + hi) / 2
@tpl(2)
def t_carb_C(r):
    C0, Cs = r.choice([(0.20, 1.00), (0.25, 1.20), (0.10, 0.90), (0.18, 1.10)]); D = r.choice([1.6e-11, 2.5e-11, 5e-11]); t_h = r.choice([5, 8, 10, 15]); x = r.choice([0.5, 0.75, 1.0])
    z = x * 1e-3 / (2 * math.sqrt(D * t_h * 3600)); Cx = C0 + (Cs - C0) * (1 - math.erf(z))
    return num(f"A steel with {C0} wt% C is carburized with a surface concentration of {Cs} wt% C. With D = \\({sci(D)}\\ \\mathrm{{m^2/s}}\\), the carbon content (wt%) {x} mm below the surface after {t_h} h is",
               Cx, [C0 + (Cs - C0) * math.erf(z), Cs - (Cs - C0) * (1 - math.erf(z)), C0 + (Cs - C0) * (1 - math.erf(z * 2))],
               f"\\(z=\\dfrac{{x}}{{2\\sqrt{{Dt}}}}=\\dfrac{{{x}\\times10^{{-3}}}}{{2\\sqrt{{({sci(D)})({t_h * 3600})}}}}={sig(z)}\\), \\(\\operatorname{{erf}}z={sig(math.erf(z))}\\). "
               f"\\(C_x=C_0+(C_s-C_0)(1-\\operatorname{{erf}}z)={C0}+{sig(Cs - C0)}(1-{sig(math.erf(z))})=\\){A(Cx)} wt%.")
@tpl(2)
def t_carb_t(r):
    C0, Cs, Cx = r.choice([(0.25, 1.20, 0.80), (0.20, 1.00, 0.60), (0.10, 1.10, 0.45), (0.18, 1.00, 0.50)]); D = r.choice([1.6e-11, 2.5e-11, 4e-11]); x = r.choice([0.5, 0.75, 1.0])
    y = 1 - (Cx - C0) / (Cs - C0); z = erfinv(y); t = (x * 1e-3) ** 2 / (4 * D * z * z) / 3600
    return num(f"A {C0} wt% C steel is carburized at a surface concentration of {Cs} wt% C. With D = \\({sci(D)}\\ \\mathrm{{m^2/s}}\\), how many hours until the carbon content {x} mm below the surface reaches {Cx} wt%?",
               t, [t * 3600 / 60 / 60 / 2, (x * 1e-3) ** 2 / (D * z * z) / 3600, (x * 1e-3) ** 2 / (4 * D * z) / 3600],
               f"\\(\\dfrac{{C_x-C_0}}{{C_s-C_0}}=\\dfrac{{{Cx}-{C0}}}{{{Cs}-{C0}}}={sig((Cx - C0) / (Cs - C0))}=1-\\operatorname{{erf}}z\\Rightarrow\\operatorname{{erf}}z={sig(y)}\\Rightarrow z={sig(z)}\\). "
               f"\\(t=\\dfrac{{x^2}}{{4Dz^2}}=\\dfrac{{({x}\\times10^{{-3}})^2}}{{4({sci(D)})({sig(z)})^2}}={sig(t * 3600)}\\) s \\(=\\){A(t)} h.")
@tpl(2)
def t_Dt(r):
    sp_ = "C in γ-Fe"; D0, Q = DIF[sp_]; T1, T2 = r.choice([(900, 1000), (950, 1050), (1000, 900)]); t1 = r.choice([10, 12, 15, 20])
    D1, D2 = (D0 * math.exp(-Q * 1000 / (Rg * (T + 273))) for T in (T1, T2)); t2 = D1 * t1 / D2
    return num(f"A carburizing treatment gives the required case depth in {t1} h at {T1} °C. For carbon in γ-iron D₀ = \\(2.3\\times10^{{-5}}\\ \\mathrm{{m^2/s}}\\), Q_d = 148 kJ/mol. How long (h) is needed at {T2} °C for the same profile?",
               t2, [D2 * t1 / D1, t1 * T1 / T2, t1], f"Same profile ⇒ \\(D_1t_1=D_2t_2\\). \\(D_{{{T1}}}={sci(D1)}\\), \\(D_{{{T2}}}={sci(D2)}\\) m²/s; \\(t_2=\\dfrac{{D_1t_1}}{{D_2}}=\\){A(t2)} h.")

# ═══════════════════════ M3 ═══════════════════════
M[3] = dict(title="Mechanical properties; metal alloys and processing", short="Mechanical, alloys", ref="Callister Ch. 6–11",
  goals=["Compute engineering and true stress and strain, elastic deformation, Poisson contraction and resilience.", "Read yield strength, tensile strength and ductility from a tensile test.",
         "Explain strengthening by grain refinement, solid solution and cold work; compute %CW and Hall–Petch strength.", "Use phase diagrams: tie lines, the lever rule and Fe–Fe₃C microconstituents.",
         "Estimate fracture stress and design loads with a safety factor; name common alloys, heat treatments and forming methods."])
S[3] = [("Engineering stress and strain", r"\sigma = \frac{F}{A_0},\qquad \varepsilon = \frac{l_i - l_0}{l_0} = \frac{\Delta l}{l_0}"), ("Hooke's law", r"\sigma = E\varepsilon,\qquad \tau = G\gamma"),
        ("Elastic elongation", r"\Delta l = \frac{Fl_0}{A_0E}"), ("Poisson's ratio", r"\nu = -\frac{\varepsilon_x}{\varepsilon_z}"), ("Moduli", r"E = 2G(1 + \nu)"),
        ("Ductility", r"\%EL = \frac{l_f - l_0}{l_0}\times100,\qquad \%RA = \frac{A_0 - A_f}{A_0}\times100"), ("Modulus of resilience", r"U_r = \frac{\sigma_y^2}{2E}"),
        ("True stress and strain", r"\sigma_T = \sigma(1 + \varepsilon),\qquad \varepsilon_T = \ln(1 + \varepsilon)"), ("Strain hardening", r"\sigma_T = K\varepsilon_T^{\,n}"),
        ("Hardness → strength (steels)", r"TS\,(\mathrm{MPa}) = 3.45\times HB"), ("Safety factor", r"\sigma_w = \frac{\sigma_y}{N}"),
        ("Hall–Petch", r"\sigma_y = \sigma_0 + k_yd^{-1/2}"), ("Cold work", r"\%CW = \frac{A_0 - A_d}{A_0}\times100"),
        ("Lever rule", r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L},\qquad W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}"),
        ("Hypoeutectoid steel", r"W_{\alpha'} = \frac{0.76 - C_0}{0.76 - 0.022},\qquad W_P = \frac{C_0 - 0.022}{0.76 - 0.022},\qquad W_\alpha = \frac{6.70 - C_0}{6.70 - 0.022}"),
        ("Fracture toughness", r"K_{Ic} = Y\sigma_c\sqrt{\pi a}")]
C[3] = [
 (r"Elastic deformation is", ["recoverable: atoms return to their positions when the load is removed", "permanent", "caused by dislocation motion", "only found in polymers"], r"Bond stretching."),
 (r"The modulus of elasticity is mainly a measure of", ["the stiffness of the interatomic bonds", "the material's grain size", "the amount of cold work", "the material's toughness"], r"Slope of the bonding force curve at r₀."),
 (r"Yield strength is usually defined by the", ["0.2 % offset method", "maximum load on the curve", "load at fracture", "slope of the elastic region"], r"Parallel line from ε = 0.002."),
 (r"The tensile strength is the stress at the", ["maximum of the engineering stress–strain curve", "proportional limit", "fracture point", "0.2 % offset"], r"Necking begins there."),
 (r"Necking begins at the", ["tensile strength", "yield point", "proportional limit", "fracture point"], r"Deformation localizes."),
 (r"Toughness is measured by the", ["area under the whole stress–strain curve", "slope of the elastic region", "yield strength alone", "hardness"], r"Energy absorbed to fracture."),
 (r"Resilience is the energy absorbed", ["while deforming elastically", "up to fracture", "during plastic deformation only", "during creep"], r"Area under the elastic part."),
 (r"Plastic deformation in metals occurs mainly by", ["the motion of dislocations (slip)", "breaking all the bonds on a plane at once", "diffusion of vacancies", "twinning only"], r"Slip on close-packed planes."),
 (r"Reducing the grain size of a metal", ["increases both strength and toughness", "lowers its strength", "has no effect on strength", "makes it amorphous"], r"Grain boundaries block slip."),
 (r"Strain hardening (cold work) strengthens a metal because", ["dislocation density rises and dislocations obstruct each other", "grains grow larger", "vacancies are removed", "the modulus increases"], r"Dislocation–dislocation interaction."),
 (r"The correct order of processes during annealing of a cold-worked metal is", ["recovery, recrystallization, grain growth", "grain growth, recovery, recrystallization", "recrystallization, recovery, grain growth", "recovery, grain growth, recrystallization"], r"Stored energy is released stepwise."),
 (r"The eutectoid reaction in the Fe–C system at 727 °C is", ["γ (0.76 % C) → α + Fe₃C", "L → γ + Fe₃C", "L + δ → γ", "α → γ + Fe₃C"], r"Pearlite forms."),
 (r"Pearlite consists of", ["alternating layers of ferrite and cementite", "pure austenite", "martensite and ferrite", "graphite flakes in ferrite"], r"Lamellar microconstituent."),
 (r"Martensite forms when austenite is", ["quenched rapidly, without diffusion", "cooled slowly in the furnace", "held at 727 °C", "cold worked"], r"Diffusionless, BCT, very hard."),
 (r"Tempering martensite", ["increases ductility and toughness at some loss of hardness", "increases hardness further", "turns it back into austenite", "has no effect"], r"Tempered martensite."),
 (r"Cast irons contain more than about", ["2.14 wt% carbon", "0.76 wt% carbon", "0.022 wt% carbon", "6.70 wt% carbon"], r"Steels have less."),
 (r"Stainless steels resist corrosion because they contain at least about", ["11 wt% chromium", "1 wt% nickel", "4 wt% copper", "0.8 wt% carbon"], r"Passive Cr₂O₃ film."),
 (r"Hot working is done", ["above the recrystallization temperature, so no strain hardening builds up", "below room temperature", "only on ceramics", "to increase the dislocation density"], r"Large deformations possible."),
 (r"A fatigue failure is caused by", ["repeated (cyclic) stresses, often below the yield strength", "a single overload", "slow deformation under constant load at high temperature", "corrosion only"], r"Most common failure of moving parts."),
 (r"Creep is time-dependent permanent deformation under", ["constant load at elevated temperature", "cyclic load at room temperature", "impact loading", "zero load"], r"Important above ~0.4 T_m."),
 (r"Ductile metals become brittle at low temperature mainly in", ["BCC metals such as ferritic steels", "FCC metals such as copper", "all metals equally", "HCP metals only above room temperature"], r"Ductile-to-brittle transition."),
]
STEEL = [("1040 steel", 207, 0.30, 350, 520), ("aluminum alloy", 69, 0.33, 250, 310), ("brass", 97, 0.34, 345, 420), ("titanium alloy", 107, 0.34, 830, 900), ("copper", 110, 0.34, 70, 220), ("nickel alloy", 207, 0.31, 300, 450)]
@tpl(3)
def t_stress(r):
    F = r.choice([5000, 12000, 25000, 44500, 60000]); d = r.choice([6, 8, 10, 12.8, 15]); A0 = math.pi * (d * 1e-3) ** 2 / 4; s = F / A0 / 1e6
    return num(f"A {d} mm diameter rod carries a tensile load of {F} N. The engineering stress (MPa) is", s, [F / (math.pi * (d * 1e-3) ** 2) / 1e6, F / (d * 1e-3) ** 2 / 1e6, s * 4],
               f"\\(A_0=\\dfrac{{\\pi d_0^2}}{{4}}={sci(A0)}\\ \\mathrm{{m^2}}\\); \\(\\sigma=\\dfrac{{F}}{{A_0}}=\\){A(s)} MPa.")
@tpl(3)
def t_elong(r):
    mat, E, nu, sy, ts = r.choice(STEEL); l0 = r.choice([200, 305, 400, 500]); d = r.choice([10, 12, 15]); A0 = math.pi * (d * 1e-3) ** 2 / 4
    F = round(0.6 * sy * 1e6 * A0, -2); dl = F * l0 / (A0 * E * 1e9)
    return num(f"A {l0} mm long {mat} rod (E = {E} GPa, d = {d} mm) carries {F:.0f} N, below its yield strength. Its elongation (mm) is", dl, [dl * 1000, F * l0 / ((d * 1e-3) ** 2 * E * 1e9), dl / 2],
               f"Elastic, so \\(\\Delta l=\\dfrac{{Fl_0}}{{A_0E}}=\\dfrac{{({F:.0f})({l0})}}{{({sci(A0)})({E}\\times10^9)}}=\\){A(dl)} mm.")
@tpl(3)
def t_E(r):
    s, e = r.choice([(150, 0.00072), (210, 0.0030), (90, 0.00087), (300, 0.0029), (55, 0.0008)]); E = s / e / 1000
    return num(f"In the elastic region a specimen shows a stress of {s} MPa at a strain of {e}. The modulus of elasticity (GPa) is", E, [e * s, E * 1000, s / e / 1e6],
               f"\\(E=\\dfrac{{\\sigma}}{{\\varepsilon}}=\\dfrac{{{s}}}{{{e}}}\\) MPa \\(=\\){A(E)} GPa.")
@tpl(3)
def t_poisson(r):
    mat, E, nu, sy, ts = r.choice(STEEL); d = r.choice([10, 12, 20]); s = round(0.5 * sy); ez = s / (E * 1000); dd = -nu * ez * d
    return num(f"A {d} mm diameter {mat} rod (E = {E} GPa, ν = {nu}) is stressed elastically to {s} MPa in tension. Its change in diameter (mm) is", dd, [nu * ez * d, -ez * d, -nu * ez * d * 1000],
               f"\\(\\varepsilon_z=\\sigma/E={sci(ez)}\\); \\(\\varepsilon_x=-\\nu\\varepsilon_z\\); \\(\\Delta d=\\varepsilon_xd_0=-({nu})({sci(ez)})({d})=\\){A(dd)} mm (the rod gets thinner).")
@tpl(3)
def t_G(r):
    mat, E, nu, sy, ts = r.choice(STEEL); G = E / (2 * (1 + nu))
    return num(f"For {mat}, E = {E} GPa and ν = {nu}. The shear modulus G (GPa) is", G, [E / (1 + nu), E * 2 * (1 + nu), E / (2 * (1 - nu))],
               f"\\(G=\\dfrac{{E}}{{2(1+\\nu)}}=\\dfrac{{{E}}}{{2(1+{nu})}}=\\){A(G)} GPa.")
@tpl(3)
def t_EL(r):
    l0 = r.choice([50, 50.8, 60, 100]); lf = round(l0 * r.choice([1.12, 1.25, 1.31, 1.45]), 1); EL = (lf - l0) / l0 * 100
    return num(f"A tensile specimen with a {l0} mm gauge length measures {lf} mm after fracture. The percent elongation is", EL, [(lf - l0) / lf * 100, lf / l0 * 100, EL / 100],
               f"\\(\\%EL=\\dfrac{{l_f-l_0}}{{l_0}}\\times100=\\dfrac{{{lf}-{l0}}}{{{l0}}}\\times100=\\){A(EL)} %.")
@tpl(3)
def t_RA(r):
    d0 = r.choice([12.8, 10, 15]); df = round(d0 * r.choice([0.55, 0.62, 0.7, 0.78]), 2); RA = (d0 ** 2 - df ** 2) / d0 ** 2 * 100
    return num(f"A {d0} mm diameter specimen necks to {df} mm at fracture. The percent reduction in area is", RA, [(d0 - df) / d0 * 100, (d0 ** 2 - df ** 2) / df ** 2 * 100, df ** 2 / d0 ** 2 * 100],
               f"\\(\\%RA=\\dfrac{{A_0-A_f}}{{A_0}}\\times100=\\dfrac{{d_0^2-d_f^2}}{{d_0^2}}\\times100=\\dfrac{{{d0}^2-{df}^2}}{{{d0}^2}}\\times100=\\){A(RA)} %.")
@tpl(3)
def t_Ur(r):
    mat, E, nu, sy, ts = r.choice(STEEL); U = (sy * 1e6) ** 2 / (2 * E * 1e9)
    return ("fmt", f"Modulus of resilience of {mat} (σ_y = {sy} MPa, E = {E} GPa):", U, [(sy * 1e6) ** 2 / (E * 1e9), sy * 1e6 / (2 * E * 1e9), (sy * 1e6) ** 2 / (2 * E * 1e6)],
            lambda v: f"\\({sci(v)}\\ \\mathrm{{J/m^3}}\\)", f"\\(U_r=\\dfrac{{\\sigma_y^2}}{{2E}}=\\dfrac{{({sy}\\times10^6)^2}}{{2({E}\\times10^9)}}={sci(U)}\\ \\mathrm{{J/m^3}}\\).")
@tpl(3)
def t_true(r):
    s, e = r.choice([(400, 0.12), (520, 0.20), (310, 0.08), (650, 0.15)])
    if r.random() < 0.5:
        sT = s * (1 + e)
        return num(f"At an engineering strain of {e} (before necking) the engineering stress is {s} MPa. The true stress (MPa) is", sT, [s / (1 + e), s * math.log(1 + e), s],
                   f"Volume is constant, so \\(\\sigma_T=\\sigma(1+\\varepsilon)={s}(1+{e})=\\){A(sT)} MPa.")
    eT = math.log(1 + e)
    return num(f"The true strain corresponding to an engineering strain of {e} is", eT, [e, math.log10(1 + e), math.exp(e) - 1], f"\\(\\varepsilon_T=\\ln(1+\\varepsilon)=\\ln(1+{e})=\\){A(eT)}.")
@tpl(3)
def t_holl(r):
    K, n, eT = r.choice([(1275, 0.45, 0.10), (530, 0.26, 0.15), (690, 0.21, 0.20), (1320, 0.15, 0.08)]); sT = K * eT ** n
    return num(f"A metal follows \\(\\sigma_T=K\\varepsilon_T^n\\) with K = {K} MPa and n = {n}. The true stress (MPa) at a true strain of {eT} is", sT, [K * eT * n, K * n ** eT, K * eT],
               f"\\(\\sigma_T=K\\varepsilon_T^n={K}({eT})^{{{n}}}=\\){A(sT)} MPa.")
@tpl(3)
def t_HB(r):
    HB = r.choice([150, 200, 250, 300, 350]); TS = 3.45 * HB
    return num(f"A steel has a Brinell hardness of {HB} HB. Its approximate tensile strength (MPa) is", TS, [HB / 3.45, 500 * HB / 1000, HB * 6.89], f"\\(TS=3.45\\times HB=3.45({HB})=\\){A(TS)} MPa.")
@tpl(3)
def t_safe(r):
    mat, E, nu, sy, ts = r.choice(STEEL); N = r.choice([2, 2.5, 3]); F = r.choice([20000, 50000, 120000])
    sw = sy / N; d = math.sqrt(4 * F / (math.pi * sw * 1e6)) * 1000
    return num(f"A {mat} rod (σ_y = {sy} MPa) must carry {F} N with a safety factor of {N}. The minimum diameter (mm) is", d, [math.sqrt(4 * F / (math.pi * sy * 1e6)) * 1000, math.sqrt(F / (math.pi * sw * 1e6)) * 1000, d * N],
               f"\\(\\sigma_w=\\sigma_y/N={sig(sw)}\\) MPa. \\(d=\\sqrt{{\\dfrac{{4F}}{{\\pi\\sigma_w}}}}=\\sqrt{{\\dfrac{{4({F})}}{{\\pi({sig(sw)}\\times10^6)}}}}=\\){A(d)} mm.")
@tpl(3)
def t_hp(r):
    s0, ky = r.choice([(70, 0.74), (25, 0.12), (150, 0.70), (50, 0.40)]); d = r.choice([0.005, 0.01, 0.02, 0.05]); sy = s0 + ky / math.sqrt(d * 1e-3)
    return num(f"A metal obeys Hall–Petch with σ₀ = {s0} MPa and k_y = {ky} MPa·m^½. Its yield strength (MPa) at a grain diameter of {d} mm is", sy, [s0 + ky / math.sqrt(d), s0 + ky * math.sqrt(d * 1e-3), s0 + ky / (d * 1e-3)],
               f"\\(\\sigma_y=\\sigma_0+k_yd^{{-1/2}}={s0}+{ky}({d}\\times10^{{-3}})^{{-1/2}}=\\){A(sy)} MPa.")
@tpl(3)
def t_cw(r):
    d0 = r.choice([10, 12.2, 15, 20]); dd = round(d0 * r.choice([0.7, 0.8, 0.85, 0.9]), 2); cw = (d0 ** 2 - dd ** 2) / d0 ** 2 * 100
    return num(f"A {d0} mm diameter rod is cold drawn to {dd} mm. The percent cold work is", cw, [(d0 - dd) / d0 * 100, (d0 ** 2 - dd ** 2) / dd ** 2 * 100, dd ** 2 / d0 ** 2 * 100],
               f"\\(\\%CW=\\dfrac{{A_0-A_d}}{{A_0}}\\times100=\\dfrac{{{d0}^2-{dd}^2}}{{{d0}^2}}\\times100=\\){A(cw)} %.")
@tpl(3)
def t_lever(r):
    C0, CL, Ca, T = r.choice([(35, 31.5, 42.5, 1250), (40, 32, 43, 1250), (30, 26, 37, 1270), (45, 38, 50, 1230)])
    if r.random() < 0.5:
        WL = (Ca - C0) / (Ca - CL)
        return num(f"A Cu–Ni alloy of {C0} wt% Ni is held at {T} °C, where the tie line gives C_L = {CL} wt% Ni and C_α = {Ca} wt% Ni. The mass fraction of liquid is", WL, [(C0 - CL) / (Ca - CL), C0 / 100, CL / Ca],
                   f"Lever rule — the liquid fraction uses the arm on the far (α) side: \\(W_L=\\dfrac{{C_\\alpha-C_0}}{{C_\\alpha-C_L}}=\\dfrac{{{Ca}-{C0}}}{{{Ca}-{CL}}}=\\){A(WL)}.")
    Wa = (C0 - CL) / (Ca - CL)
    return num(f"A Cu–Ni alloy of {C0} wt% Ni is held at {T} °C, where the tie line gives C_L = {CL} wt% Ni and C_α = {Ca} wt% Ni. The mass fraction of α is", Wa, [(Ca - C0) / (Ca - CL), Ca / 100, C0 / Ca],
               f"Lever rule: \\(W_\\alpha=\\dfrac{{C_0-C_L}}{{C_\\alpha-C_L}}=\\dfrac{{{C0}-{CL}}}{{{Ca}-{CL}}}=\\){A(Wa)}.")
@tpl(3)
def t_steel(r):
    C0 = r.choice([0.20, 0.35, 0.40, 0.45, 0.60]); k = r.choice([0, 1, 2])
    if k == 0:
        W = (0.76 - C0) / (0.76 - 0.022); q = "proeutectoid ferrite"; f = "W_{\\alpha'}=\\dfrac{0.76-C_0}{0.76-0.022}"; w = [(C0 - 0.022) / (0.76 - 0.022), (6.70 - C0) / (6.70 - 0.022), C0 / 0.76]
    elif k == 1:
        W = (C0 - 0.022) / (0.76 - 0.022); q = "pearlite"; f = "W_P=\\dfrac{C_0-0.022}{0.76-0.022}"; w = [(0.76 - C0) / (0.76 - 0.022), C0 / 6.70, (6.70 - C0) / (6.70 - 0.022)]
    else:
        W = (6.70 - C0) / (6.70 - 0.022); q = "total ferrite (proeutectoid + eutectoid)"; f = "W_\\alpha=\\dfrac{6.70-C_0}{6.70-0.022}"; w = [(0.76 - C0) / (0.76 - 0.022), (C0 - 0.022) / (6.70 - 0.022), 1 - C0 / 0.76]
    return num(f"A {C0} wt% C plain-carbon steel is cooled slowly to just below 727 °C. The mass fraction of {q} is", W, w,
               f"\\({f}=\\dfrac{{{'0.76-' + str(C0) if k == 0 else (str(C0) + '-0.022' if k == 1 else '6.70-' + str(C0))}}}{{{'0.738' if k < 2 else '6.678'}}}=\\){A(W)}.")
@tpl(3)
def t_frac(r):
    K, Y, a = r.choice([(50, 1.0, 2.0), (26, 1.1, 1.0), (75, 1.0, 4.0), (4.5, 1.2, 0.5), (24, 1.0, 1.5)])
    if r.random() < 0.6:
        sc = K / (Y * math.sqrt(math.pi * a * 1e-3))
        return num(f"A plate with fracture toughness K_Ic = {K} MPa·√m contains an edge crack {a} mm long (Y = {Y}). The stress (MPa) at which it fractures is", sc,
                   [K / (Y * math.sqrt(math.pi * a)), K / (Y * math.sqrt(a * 1e-3)), K / (Y * math.pi * a * 1e-3)],
                   f"\\(\\sigma_c=\\dfrac{{K_{{Ic}}}}{{Y\\sqrt{{\\pi a}}}}=\\dfrac{{{K}}}{{{Y}\\sqrt{{\\pi({a}\\times10^{{-3}})}}}}=\\){A(sc)} MPa.")
    s = r.choice([200, 300, 400]) if K > 10 else r.choice([40, 60]); ac = (K / (Y * s)) ** 2 / math.pi * 1000
    return num(f"A component with K_Ic = {K} MPa·√m (Y = {Y}) is stressed to {s} MPa. The largest crack length (mm) it can tolerate is", ac, [(K / (Y * s)) ** 2 * 1000, K / (Y * s) / math.pi * 1000, ac * 2],
               f"\\(a_c=\\dfrac{{1}}{{\\pi}}\\left(\\dfrac{{K_{{Ic}}}}{{Y\\sigma}}\\right)^2=\\dfrac1\\pi\\left(\\dfrac{{{K}}}{{{Y}({s})}}\\right)^2\\) m \\(=\\){A(ac)} mm.")

# ═══════════════════════ M4 ═══════════════════════
M[4] = dict(title="Ceramics, polymers and composites", short="Ceramics, polymers, composites", ref="Callister Ch. 12–16",
  goals=["Predict ceramic coordination from the radius ratio and compute ceramic density.", "Compute flexural strength and the effect of porosity on ceramic modulus.",
         "Compute degree of polymerization, molecular-weight averages and percent crystallinity of polymers.", "Apply the rule of mixtures, load sharing and critical fiber length to composites."])
S[4] = [("Radius ratio → CN", r"\frac{r_C}{r_A}:\ 0.155\text{–}0.225 \to 3,\quad 0.225\text{–}0.414 \to 4,\quad 0.414\text{–}0.732 \to 6,\quad 0.732\text{–}1.0 \to 8"),
        ("Ceramic density", r"\rho = \frac{n'\left(\sum A_C + \sum A_A\right)}{V_CN_A}"), ("Rock-salt edge", r"a = 2(r_C + r_A)"),
        ("Flexural strength, rectangle", r"\sigma_{fs} = \frac{3F_fL}{2bd^2}"), ("Flexural strength, circle", r"\sigma_{fs} = \frac{F_fL}{\pi R^3}"),
        ("Porosity and modulus", r"E = E_0\left(1 - 1.9P + 0.9P^2\right)"), ("Degree of polymerization", r"DP = \frac{\bar M_n}{m}"),
        ("Molecular-weight averages", r"\bar M_n = \sum x_iM_i,\qquad \bar M_w = \sum w_iM_i"),
        ("Percent crystallinity", r"\%\text{cryst} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}\times100"),
        ("Rule of mixtures (isostrain)", r"E_{cl} = E_mV_m + E_fV_f"), ("Transverse (isostress)", r"E_{ct} = \frac{E_mE_f}{V_mE_f + V_fE_m}"),
        ("Load sharing", r"\frac{F_f}{F_m} = \frac{E_fV_f}{E_mV_m}"), ("Critical fiber length", r"l_c = \frac{\sigma_f^*d}{2\tau_c}"), ("Composite density", r"\rho_c = \rho_mV_m + \rho_fV_f")]
C[4] = [
 (r"Ceramics are usually brittle because", ["their ionic/covalent bonds resist dislocation motion and they contain flaws", "they have metallic bonding", "they are amorphous", "their density is low"], r"Little slip."),
 (r"In a stable ceramic structure each cation", ["touches as many anions as possible while still touching them all", "is surrounded only by cations", "has a coordination number of 12", "is larger than the anions"], r"Radius-ratio rule."),
 (r"Sodium chloride has the", ["rock-salt structure with CN = 6", "CsCl structure with CN = 8", "zinc blende structure with CN = 4", "fluorite structure"], r"Two interpenetrating FCC lattices."),
 (r"The basic unit of silicate ceramics is the", ["SiO₄⁴⁻ tetrahedron", "SiO₂ octahedron", "Si cube", "SiC layer"], r"Corner-sharing tetrahedra."),
 (r"Ceramic strength is measured by a bend (flexure) test rather than a tensile test because", ["ceramics are hard to grip and break at the grips in tension", "they are too ductile", "their modulus is too low", "they melt in tension"], r"Three- or four-point bending."),
 (r"Porosity in a ceramic", ["lowers both its elastic modulus and its strength", "raises its strength", "raises its modulus", "has no effect"], r"Pores concentrate stress."),
 (r"Sintering is", ["densification of a powder compact by diffusion below the melting point", "melting and casting a ceramic", "cold working a ceramic", "glazing"], r"Necks grow between particles."),
 (r"Glass softens gradually rather than melting at one temperature because it is", ["amorphous", "crystalline", "a metal", "a composite"], r"No sharp melting point."),
 (r"A thermoplastic polymer", ["softens on heating and hardens on cooling, repeatably", "sets permanently when heated once", "has a 3-D network of strong covalent crosslinks", "cannot be recycled by melting"], r"Linear or branched chains."),
 (r"A thermosetting polymer", ["forms a crosslinked network that does not soften on reheating", "can be remelted many times", "has only linear chains", "is always a rubber"], r"Epoxy, phenolics."),
 (r"The repeat unit of polyethylene is", ["—CH₂—CH₂—", "—CF₂—CF₂—", "—CH₂—CHCl—", "—CH₂—CH(CH₃)—"], r"From ethylene, C₂H₄."),
 (r"Vulcanization of rubber", ["forms sulfur crosslinks between chains", "removes all crosslinks", "crystallizes the rubber", "melts the rubber"], r"Raises stiffness, prevents flow."),
 (r"Above its glass transition temperature an amorphous polymer is", ["rubbery or leathery", "glassy and brittle", "a liquid in every case", "crystalline"], r"Segments can move."),
 (r"Polymer crystallinity increases when chains are", ["linear and stereoregular (isotactic or syndiotactic)", "heavily branched", "atactic with bulky side groups", "crosslinked into a network"], r"Chains pack neatly."),
 (r"Higher crystallinity in a polymer generally gives", ["higher density, stiffness and strength", "lower density", "lower melting point", "transparency in every case"], r"Tighter packing."),
 (r"Plasticizers added to a polymer", ["increase flexibility and lower T_g", "increase hardness", "act as crosslinks", "make it conduct electricity"], r"Small molecules between chains."),
 (r"In a fiber-reinforced composite the matrix", ["binds the fibers and transfers load to them", "carries most of the load", "must be stronger than the fibers", "is always a metal"], r"Fibers carry the load."),
 (r"For continuous aligned fibers loaded along the fibers, the composite modulus follows", ["the isostrain rule of mixtures (upper bound)", "the isostress (lower bound) expression", "Hall–Petch", "the lever rule"], r"Both phases strain equally."),
 (r"Fibers much shorter than the critical length", ["do not carry their full strength, so reinforcement is poor", "give the best reinforcement", "are equivalent to continuous fibers", "have no effect on the matrix"], r"Load is not fully transferred."),
 (r"Concrete is an example of a", ["large-particle composite", "fiber composite", "laminar composite", "single-phase ceramic"], r"Aggregate in cement."),
 (r"Plywood is an example of a", ["laminar (structural) composite", "particle composite", "dispersion-strengthened composite", "polymer blend"], r"Alternating grain directions."),
]
ION = {"Na⁺": (0.102, 22.99), "Cl⁻": (0.181, 35.45), "Mg²⁺": (0.072, 24.31), "O²⁻": (0.140, 16.00), "Cs⁺": (0.170, 132.91), "K⁺": (0.138, 39.10), "Ca²⁺": (0.100, 40.08),
       "F⁻": (0.133, 19.00), "Zn²⁺": (0.074, 65.38), "S²⁻": (0.184, 32.06), "Si⁴⁺": (0.040, 28.09), "Fe²⁺": (0.077, 55.85), "Ni²⁺": (0.069, 58.69), "Br⁻": (0.196, 79.90)}
def cn_of(x): return 2 if x < 0.155 else 3 if x < 0.225 else 4 if x < 0.414 else 6 if x < 0.732 else 8
@tpl(4)
def t_rr(r):
    c, a = r.choice([("Na⁺", "Cl⁻"), ("Cs⁺", "Cl⁻"), ("Zn²⁺", "S²⁻"), ("Mg²⁺", "O²⁻"), ("Ca²⁺", "F⁻"), ("Si⁴⁺", "O²⁻"), ("Fe²⁺", "O²⁻"), ("K⁺", "Br⁻")])
    x = ION[c][0] / ION[a][0]; cn = cn_of(x)
    return ("mcq", f"The ionic radii are {c} = {ION[c][0]} nm and {a} = {ION[a][0]} nm. The predicted cation coordination number is", [str(cn)] + [str(v) for v in (3, 4, 6, 8, 12) if v != cn][:3],
            f"\\(r_C/r_A={ION[c][0]}/{ION[a][0]}={sig(x, 3)}\\) → CN = {A(cn)}.")
@tpl(4)
def t_cdens(r):
    c, a, st, nm = r.choice([("Na⁺", "Cl⁻", "rs", "NaCl"), ("Mg²⁺", "O²⁻", "rs", "MgO"), ("Ni²⁺", "O²⁻", "rs", "NiO"), ("K⁺", "Br⁻", "rs", "KBr"), ("Cs⁺", "Cl⁻", "cscl", "CsCl")])
    rc, Ac = ION[c]; ra, Aa = ION[a]
    if st == "rs":
        a_ = 2 * (rc + ra); n = 4; ae = "a=2(r_C+r_A)"; w0 = 1 * (Ac + Aa) / ((a_ * 1e-7) ** 3 * NA)
    else:
        a_ = 2 * (rc + ra) / math.sqrt(3); n = 1; ae = "a=2(r_C+r_A)/\\sqrt3"; w0 = 4 * (Ac + Aa) / ((a_ * 1e-7) ** 3 * NA)
    rho = n * (Ac + Aa) / ((a_ * 1e-7) ** 3 * NA); name = "rock-salt" if st == "rs" else "CsCl"
    return num(f"Compute the theoretical density (g/cm³) of {nm} ({name} structure; r = {rc} nm for {c} and {ra} nm for {a}; A = {Ac} and {Aa} g/mol).", rho,
               [w0, n * (Ac + Aa) / ((2 * (rc + ra) * 1e-7) ** 3 * NA) if st != "rs" else n * (Ac + Aa) / (((rc + ra) * 1e-7) ** 3 * NA), n * Ac / ((a_ * 1e-7) ** 3 * NA)],
               f"\\({ae}={sig(a_)}\\ \\mathrm{{nm}}\\), \\(n'={n}\\) formula units per cell. \\(\\rho=\\dfrac{{n'(A_C+A_A)}}{{V_CN_A}}=\\dfrac{{{n}({Ac}+{Aa})}}{{({sci(a_ * 1e-7, 4)})^3(6.022\\times10^{{23}})}}=\\){A(rho)} g/cm³.")
@tpl(4)
def t_flex(r):
    if r.random() < 0.5:
        F, L, b, d = r.choice([(300, 40, 10, 5), (400, 45, 12, 6), (150, 30, 8, 4), (520, 50, 15, 5)]); s = 3 * F * L / (2 * b * d * d)
        return num(f"A rectangular ceramic bar (b = {b} mm, d = {d} mm) on supports {L} mm apart breaks in three-point bending at {F} N. The flexural strength (MPa) is", s, [F * L / (b * d * d), 3 * F * L / (2 * b * b * d), 3 * F * L / (2 * b * d)],
                   f"\\(\\sigma_{{fs}}=\\dfrac{{3F_fL}}{{2bd^2}}=\\dfrac{{3({F})({L})}}{{2({b})({d})^2}}\\) N/mm² \\(=\\){A(s)} MPa.")
    F, L, R = r.choice([(250, 45, 2.5), (460, 50, 3.0), (150, 30, 2.0)]); s = F * L / (math.pi * R ** 3)
    return num(f"A circular ceramic rod of radius {R} mm on supports {L} mm apart fails in three-point bending at {F} N. The flexural strength (MPa) is", s, [F * L / (math.pi * R ** 2), 3 * F * L / (2 * math.pi * R ** 3), F * L / (math.pi * (2 * R) ** 3)],
               f"\\(\\sigma_{{fs}}=\\dfrac{{F_fL}}{{\\pi R^3}}=\\dfrac{{({F})({L})}}{{\\pi({R})^3}}=\\){A(s)} MPa.")
@tpl(4)
def t_por(r):
    E0, P = r.choice([(393, 0.05), (393, 0.10), (380, 0.15), (240, 0.08), (310, 0.20)]); E = E0 * (1 - 1.9 * P + 0.9 * P * P)
    return num(f"Fully dense alumina-type ceramic has E₀ = {E0} GPa. Its modulus (GPa) at {P * 100:.0f} vol% porosity is", E, [E0 * (1 - P), E0 * (1 - 1.9 * P), E0 * (1 + 1.9 * P - 0.9 * P * P)],
               f"\\(E=E_0(1-1.9P+0.9P^2)={E0}[1-1.9({P})+0.9({P})^2]=\\){A(E)} GPa.")
MER = {"polyethylene": ("C₂H₄", 28.05), "poly(vinyl chloride)": ("C₂H₃Cl", 62.50), "polypropylene": ("C₃H₆", 42.08), "polystyrene": ("C₈H₈", 104.14), "PTFE (Teflon)": ("C₂F₄", 100.02), "PMMA": ("C₅H₈O₂", 100.12)}
@tpl(4)
def t_DP(r):
    p = r.choice(list(MER)); f, m = MER[p]; Mn = r.choice([100000, 150000, 250000, 500000, 1000000]); DP = Mn / m
    return num(f"{p.capitalize()} (repeat unit {f}, m = {m} g/mol) has a number-average molecular weight of {Mn} g/mol. Its degree of polymerization is", DP, [Mn * m, m / Mn * 1e6, DP / 2],
               f"\\(DP=\\dfrac{{\\bar M_n}}{{m}}=\\dfrac{{{Mn}}}{{{m}}}=\\){A(DP)}.")
@tpl(4)
def t_Mn(r):
    Mi = [15000, 25000, 35000, 45000]; x = r.choice([[0.10, 0.40, 0.35, 0.15], [0.20, 0.30, 0.30, 0.20], [0.05, 0.25, 0.45, 0.25], [0.15, 0.35, 0.30, 0.20]])
    Mn = sum(a * b for a, b in zip(x, Mi)); w = [a * b / Mn for a, b in zip(x, Mi)]; Mw = sum(a * b for a, b in zip(w, Mi))
    tab = ", ".join(f"{Mi[i] // 1000}k g/mol: {x[i]}" for i in range(4))
    if r.random() < 0.5:
        return num(f"A polymer's chains fall into four size classes with mean molecular weights and number fractions xᵢ — {tab}. The number-average molecular weight (g/mol) is", Mn, [Mw, sum(Mi) / 4, Mn / 2],
                   f"\\(\\bar M_n=\\sum x_iM_i=\\){A(Mn)} g/mol.")
    return num(f"A polymer's chains fall into four size classes with mean molecular weights and number fractions xᵢ — {tab}. The weight-average molecular weight (g/mol) is", Mw, [Mn, sum(Mi) / 4, Mw * 1.25],
               f"\\(\\bar M_n=\\sum x_iM_i={sig(Mn)}\\); \\(w_i=x_iM_i/\\bar M_n\\); \\(\\bar M_w=\\sum w_iM_i=\\){A(Mw)} g/mol.")
@tpl(4)
def t_cryst(r):
    p, rc, ra = r.choice([("polyethylene", 0.998, 0.870), ("polypropylene", 0.946, 0.855), ("nylon 6,6", 1.24, 1.07), ("PET", 1.455, 1.333)])
    rs = round(ra + (rc - ra) * r.choice([0.4, 0.55, 0.65, 0.8]), 3); X = rc * (rs - ra) / (rs * (rc - ra)) * 100
    return num(f"Crystalline {p} has ρ_c = {rc} g/cm³ and amorphous {p} ρ_a = {ra} g/cm³. A specimen of density {rs} g/cm³ has a percent crystallinity of", X, [(rs - ra) / (rc - ra) * 100, rs * (rc - ra) / (rc * (rs - ra)) * 100 if rs != ra else 50, (rc - rs) / (rc - ra) * 100],
               f"\\(\\%\\text{{cryst}}=\\dfrac{{\\rho_c(\\rho_s-\\rho_a)}}{{\\rho_s(\\rho_c-\\rho_a)}}\\times100=\\dfrac{{{rc}({rs}-{ra})}}{{{rs}({rc}-{ra})}}\\times100=\\){A(X)} %.")
COMP = [("glass fibers in polyester", 72.5, 2.4, 2.58, 1.20), ("carbon fibers in epoxy", 230, 2.4, 1.80, 1.20), ("aramid fibers in epoxy", 131, 2.4, 1.44, 1.20), ("glass fibers in epoxy", 72.5, 3.1, 2.58, 1.25)]
@tpl(4)
def t_rom(r):
    nm, Ef, Em, rf, rm = r.choice(COMP); Vf = r.choice([0.3, 0.4, 0.5, 0.6]); Vm = 1 - Vf
    if r.random() < 0.5:
        E = Em * Vm + Ef * Vf
        return num(f"A continuous, aligned composite of {nm} (E_f = {Ef} GPa, E_m = {Em} GPa) has V_f = {Vf}. Its modulus along the fibers (GPa) is", E, [Em * Ef / (Vm * Ef + Vf * Em), Ef * Vf, (Ef + Em) / 2],
                   f"Isostrain: \\(E_{{cl}}=E_mV_m+E_fV_f={Em}({sig(Vm)})+{Ef}({Vf})=\\){A(E)} GPa.")
    E = Em * Ef / (Vm * Ef + Vf * Em)
    return num(f"A continuous, aligned composite of {nm} (E_f = {Ef} GPa, E_m = {Em} GPa) has V_f = {Vf}. Its modulus transverse to the fibers (GPa) is", E, [Em * Vm + Ef * Vf, Em, Em * Ef / (Vf * Ef + Vm * Em)],
               f"Isostress: \\(E_{{ct}}=\\dfrac{{E_mE_f}}{{V_mE_f+V_fE_m}}=\\dfrac{{{Em}({Ef})}}{{{sig(Vm)}({Ef})+{Vf}({Em})}}=\\){A(E)} GPa.")
@tpl(4)
def t_load(r):
    nm, Ef, Em, rf, rm = r.choice(COMP); Vf = r.choice([0.3, 0.4, 0.5]); Vm = 1 - Vf; ratio = Ef * Vf / (Em * Vm); frac = ratio / (1 + ratio)
    return num(f"In an aligned composite of {nm} (E_f = {Ef} GPa, E_m = {Em} GPa, V_f = {Vf}) loaded along the fibers, the fraction of the load carried by the fibers is", frac, [ratio, Vf, Ef / (Ef + Em) * Vf],
               f"\\(\\dfrac{{F_f}}{{F_m}}=\\dfrac{{E_fV_f}}{{E_mV_m}}=\\dfrac{{{Ef}({Vf})}}{{{Em}({sig(Vm)})}}={sig(ratio)}\\); fibers carry \\(\\dfrac{{F_f}}{{F_f+F_m}}=\\dfrac{{{sig(ratio)}}}{{1+{sig(ratio)}}}=\\){A(frac)}.")
@tpl(4)
def t_lc(r):
    sf, d, tc = r.choice([(3500, 10, 12), (2500, 7, 18), (3400, 12, 10), (4000, 8, 20)]); lc = sf * d / (2 * tc) / 1000
    return num(f"Fibers of strength σ_f* = {sf} MPa and diameter {d} µm sit in a matrix whose fiber–matrix bond strength is τ_c = {tc} MPa. The critical fiber length (mm) is", lc, [sf * d / tc / 1000, sf * d / (2 * tc), tc * d / (2 * sf)],
               f"\\(l_c=\\dfrac{{\\sigma_f^*d}}{{2\\tau_c}}=\\dfrac{{({sf})({d}\\times10^{{-3}})}}{{2({tc})}}\\) mm \\(=\\){A(lc)} mm.")
@tpl(4)
def t_rhoc(r):
    nm, Ef, Em, rf, rm = r.choice(COMP); Vf = r.choice([0.3, 0.45, 0.6]); rho = rm * (1 - Vf) + rf * Vf
    return num(f"A composite of {nm} has fiber density {rf} g/cm³, matrix density {rm} g/cm³ and V_f = {Vf}. Its density (g/cm³) is", rho, [(rf + rm) / 2, rf * Vf, rm * Vf + rf * (1 - Vf)],
               f"\\(\\rho_c=\\rho_mV_m+\\rho_fV_f={rm}({sig(1 - Vf)})+{rf}({Vf})=\\){A(rho)} g/cm³.")

# ═══════════════════════ M5 ═══════════════════════
M[5] = dict(title="Electrical, dielectric, magnetic, optical and thermal properties", short="Functional properties", ref="Callister Ch. 18–21",
  goals=["Compute resistance, conductivity, carrier concentration and Hall voltage; explain band structures.", "Compute intrinsic and extrinsic semiconductor conductivity.",
         "Compute capacitance and polarization with a dielectric.", "Relate H, B, M, μ and χ; compute saturation magnetization; classify magnetic materials.",
         "Compute reflectivity and transmission; relate band gap to colour.", "Compute thermal expansion, thermal stress and heat flux."])
S[5] = [("Resistance", r"R = \frac{\rho l}{A},\qquad \sigma = \frac1\rho"), ("Current density", r"J = \sigma\mathcal E"), ("Conductivity", r"\sigma = n|e|\mu_e"),
        ("Intrinsic semiconductor", r"\sigma = n_i|e|(\mu_e + \mu_h)"), ("Extrinsic n-type", r"\sigma \approx N_d|e|\mu_e,\qquad p\text{-type } \sigma \approx N_a|e|\mu_h"),
        ("Matthiessen's rule", r"\rho_{total} = \rho_t + \rho_i + \rho_d,\qquad \rho_t = \rho_0 + aT"), ("Hall effect", r"R_H = \frac{1}{n|e|},\qquad V_H = \frac{R_HI_xB_z}{d}"),
        ("Capacitance", r"C = \frac{\varepsilon_r\varepsilon_0A}{l}"), ("Polarization", r"P = \varepsilon_0(\varepsilon_r - 1)\mathcal E,\qquad D = \varepsilon_0\mathcal E + P"),
        ("Field in a coil", r"H = \frac{NI}{l}"), ("Flux density", r"B = \mu H = \mu_0(H + M),\qquad \mu_r = \frac{\mu}{\mu_0}"), ("Susceptibility", r"M = \chi_mH,\qquad \chi_m = \mu_r - 1"),
        ("Saturation magnetization", r"M_s = n_B\mu_BN,\qquad N = \frac{\rho N_A}{A}"), ("Photon energy", r"E = h\nu = \frac{hc}{\lambda},\qquad \lambda(\mathrm{nm}) = \frac{1240}{E(\mathrm{eV})}"),
        ("Reflectivity", r"R = \left(\frac{n - 1}{n + 1}\right)^2"), ("Transmission", r"I_T = I_0(1 - R)^2e^{-\beta l}"),
        ("Thermal expansion", r"\frac{\Delta l}{l_0} = \alpha_l\Delta T,\qquad \alpha_v \approx 3\alpha_l"), ("Thermal stress", r"\sigma = E\alpha_l(T_0 - T_f)"),
        ("Heat flux (Fourier)", r"q = -k\frac{dT}{dx}")]
C[5] = [
 (r"In a metal, the highest occupied energy band is", ["only partly filled, so electrons are easily excited", "completely full with a wide gap above it", "empty", "separated by a 5 eV gap"], r"Conduction without a gap."),
 (r"An insulator differs from a semiconductor mainly in having a", ["much wider band gap", "partly filled valence band", "higher electron mobility", "smaller band gap"], r"Over ~2 eV."),
 (r"The electrical resistivity of a metal increases with temperature because", ["lattice vibrations scatter electrons more", "the number of free electrons falls", "the band gap widens", "dislocations disappear"], r"Thermal scattering."),
 (r"The conductivity of an intrinsic semiconductor increases with temperature because", ["more electrons are excited across the band gap", "mobility increases", "lattice vibrations decrease", "impurities are added"], r"\(n_i\) grows exponentially."),
 (r"Adding phosphorus to silicon produces", ["an n-type semiconductor with donor levels just below the conduction band", "a p-type semiconductor", "an insulator", "an intrinsic semiconductor"], r"5 valence electrons."),
 (r"Adding boron to silicon produces", ["a p-type semiconductor with acceptor levels just above the valence band", "an n-type semiconductor", "a metal", "an intrinsic semiconductor"], r"3 valence electrons."),
 (r"A negative Hall coefficient shows that the majority carriers are", ["electrons", "holes", "ions", "photons"], r"Sign of the carrier."),
 (r"In a p–n junction under forward bias", ["holes and electrons flow toward the junction and recombine; current is large", "the depletion region widens", "almost no current flows", "the junction becomes an insulator"], r"Rectification."),
 (r"A dielectric material placed between capacitor plates", ["increases the capacitance by the factor ε_r", "decreases the capacitance", "short-circuits the capacitor", "has no effect"], r"Polarization."),
 (r"Piezoelectric materials", ["produce a voltage when stressed, and strain when a voltage is applied", "become magnetic when heated", "conduct only in one direction", "emit light when heated"], r"Quartz, PZT, BaTiO₃."),
 (r"Ferroelectric materials", ["show spontaneous polarization that can be reversed by a field", "have no polarization", "are always metals", "are magnetic"], r"BaTiO₃ below its Curie point."),
 (r"Diamagnetism is", ["a very weak, negative response present in all materials", "a strong permanent magnetism", "found only in iron", "the cause of permanent magnets"], r"χ_m ≈ −10⁻⁵."),
 (r"Above its Curie temperature a ferromagnet becomes", ["paramagnetic", "diamagnetic", "more strongly magnetic", "superconducting"], r"Thermal agitation destroys alignment."),
 (r"Ferromagnetism arises from", ["parallel alignment of net atomic moments within domains", "induced orbital currents", "random spin directions", "superconductivity"], r"Fe, Co, Ni."),
 (r"Ferrimagnetic ceramics (ferrites) have", ["antiparallel sublattice moments that do not cancel completely", "all moments parallel", "no magnetic moments", "only diamagnetic ions"], r"Fe₃O₄."),
 (r"A soft magnetic material for a transformer core should have", ["a narrow hysteresis loop (low coercivity) and high permeability", "a wide hysteresis loop", "high coercivity", "low saturation magnetization"], r"Low energy loss."),
 (r"A permanent (hard) magnet should have", ["high remanence and high coercivity", "low coercivity", "a narrow loop", "zero remanence"], r"Large energy product."),
 (r"A material is transparent to visible light if its band gap is", ["greater than about 3.1 eV", "less than 1.8 eV", "zero", "exactly 1 eV"], r"Visible photons 1.8–3.1 eV cannot excite electrons."),
 (r"Metals are opaque because", ["empty states just above the Fermi level absorb all visible photons", "they have a wide band gap", "they are amorphous", "they have low density"], r"Absorbed within ~0.1 µm."),
 (r"Optical fibers keep light inside the core by", ["total internal reflection, since the core index is higher than the cladding", "absorption in the cladding", "metal coatings", "diffraction"], r"Graded or step index."),
 (r"Materials with high thermal conductivity, such as copper, conduct heat mainly by", ["free electrons", "phonons only", "radiation", "convection"], r"Wiedemann–Franz."),
 (r"Thermal shock is most likely in a material with", ["high thermal expansion, low thermal conductivity and low fracture strength", "low expansion and high conductivity", "high ductility", "zero expansion"], r"Glass vs fused silica."),
]
@tpl(5)
def t_R(r):
    mat, rho = r.choice([("copper", 1.68e-8), ("aluminum", 2.65e-8), ("silver", 1.59e-8), ("nichrome", 1.0e-6), ("tungsten", 5.6e-8)]); l = r.choice([2, 5, 10, 50]); d = r.choice([0.5, 1.0, 2.0])
    Ar = math.pi * (d * 1e-3) ** 2 / 4; R = rho * l / Ar
    return ("fmt", f"Resistance of a {l} m long {mat} wire (ρ = \\({sci(rho)}\\ \\Omega\\cdot\\mathrm m\\)) of diameter {d} mm:", R, [rho * l / (math.pi * (d * 1e-3) ** 2), rho * l / (d * 1e-3) ** 2, rho * Ar / l * 1e12],
            lambda v: f"\\({sig(v)}\\ \\Omega\\)" if v >= 1e-3 else f"\\({sci(v)}\\ \\Omega\\)",
            f"\\(A=\\pi d^2/4={sci(Ar)}\\ \\mathrm{{m^2}}\\); \\(R=\\dfrac{{\\rho l}}{{A}}=\\dfrac{{({sci(rho)})({l})}}{{{sci(Ar)}}}={sig(R)}\\ \\Omega\\).")
@tpl(5)
def t_n(r):
    mat, sg, mu = r.choice([("copper", 6.0e7, 0.0030), ("silver", 6.8e7, 0.0057), ("aluminum", 3.8e7, 0.0012), ("gold", 4.3e7, 0.0043)]); n = sg / (e * mu)
    return ("fmt", f"{mat.capitalize()} has σ = \\({sci(sg)}\\ (\\Omega\\cdot\\mathrm m)^{{-1}}\\) and an electron mobility of {mu} m²/V·s. Its free-electron concentration is", n,
            [sg * e * mu * 1e50, sg / mu, n / 1e6], lambda v: f"\\({sci(v)}\\ \\mathrm{{m^{{-3}}}}\\)", f"\\(n=\\dfrac{{\\sigma}}{{|e|\\mu_e}}=\\dfrac{{{sci(sg)}}}{{(1.602\\times10^{{-19}})({mu})}}={sci(n)}\\ \\mathrm{{m^{{-3}}}}\\).")
@tpl(5)
def t_intr(r):
    mat, ni, me, mh = r.choice([("silicon", 1e16, 0.14, 0.05), ("germanium", 2.5e19, 0.38, 0.18), ("GaAs", 2.1e12, 0.85, 0.04)]); s = ni * e * (me + mh)
    return ("fmt", f"Intrinsic {mat} at room temperature has nᵢ = \\({sci(ni)}\\ \\mathrm{{m^{{-3}}}}\\), μ_e = {me} and μ_h = {mh} m²/V·s. Its conductivity is", s, [ni * e * me, ni * e * mh, 2 * ni * e * (me + mh)],
            lambda v: f"\\({sci(v)}\\ (\\Omega\\cdot\\mathrm m)^{{-1}}\\)", f"Electrons and holes both conduct: \\(\\sigma=n_i|e|(\\mu_e+\\mu_h)=({sci(ni)})(1.602\\times10^{{-19}})({me}+{mh})={sci(s)}\\ (\\Omega\\cdot\\mathrm m)^{{-1}}\\).")
@tpl(5)
def t_extr(r):
    N = r.choice([1e21, 5e21, 1e22, 1e23]); typ = r.choice(["phosphorus", "boron"]); mu = 0.14 if typ == "phosphorus" else 0.05; s = N * e * mu
    car = "electrons" if typ == "phosphorus" else "holes"
    return ("fmt", f"Silicon is doped with \\({sci(N)}\\ \\mathrm{{m^{{-3}}}}\\) {typ} atoms (all ionized). With μ_e = 0.14 and μ_h = 0.05 m²/V·s, its conductivity is", s,
            [N * e * (0.19), N * e * (0.05 if mu == 0.14 else 0.14), N * e * mu * 1e-6], lambda v: f"\\({sci(v)}\\ (\\Omega\\cdot\\mathrm m)^{{-1}}\\)",
            f"{typ.capitalize()} is a {'donor' if mu == 0.14 else 'acceptor'}; majority carriers are {car}: \\(\\sigma\\approx N|e|\\mu=({sci(N)})(1.602\\times10^{{-19}})({mu})={sci(s)}\\ (\\Omega\\cdot\\mathrm m)^{{-1}}\\).")
@tpl(5)
def t_matt(r):
    T = r.choice([50, 100, 150, 200]); ri = r.choice([0, 0.5e-8, 1.2e-8]); rho = 1.6e-8 + 6.8e-11 * T + ri
    extra = f", and the alloying addition contributes \\(\\rho_i={sci(ri)}\\ \\Omega\\cdot\\mathrm m\\)" if ri else ""
    return ("fmt", f"For copper \\(\\rho_t=\\rho_0+aT\\) with \\(\\rho_0=1.6\\times10^{{-8}}\\ \\Omega\\cdot\\mathrm m\\) and \\(a=6.8\\times10^{{-11}}\\ \\Omega\\cdot\\mathrm m/^\\circ\\mathrm C\\){extra}. The total resistivity at {T} °C is",
            rho, [1.6e-8 + 6.8e-11 * (T + 273) + ri, 1.6e-8 + ri, 6.8e-11 * T], lambda v: f"\\({sci(v)}\\ \\Omega\\cdot\\mathrm m\\)",
            f"Matthiessen: \\(\\rho=\\rho_0+aT+\\rho_i=1.6\\times10^{{-8}}+(6.8\\times10^{{-11}})({T})+{sci(ri) if ri else 0}={sci(rho)}\\ \\Omega\\cdot\\mathrm m\\).")
@tpl(5)
def t_hall(r):
    n = r.choice([8.5e28, 5.9e28, 1.8e29]); I = r.choice([10, 25, 50]); B = r.choice([0.5, 1.0, 1.5]); d = r.choice([0.1, 0.2, 0.5]); RH = 1 / (n * e); VH = RH * I * B / (d * 1e-3)
    return ("fmt", f"A metal strip {d} mm thick with \\(n={sci(n)}\\ \\mathrm{{m^{{-3}}}}\\) free electrons carries {I} A in a {B} T field perpendicular to it. The Hall voltage magnitude is", VH,
            [RH * I * B / d, RH * I * B, n * e * I * B / (d * 1e-3) * 1e-50], lambda v: f"\\({sci(v)}\\ \\mathrm V\\)",
            f"\\(R_H=\\dfrac{{1}}{{n|e|}}={sci(RH)}\\ \\mathrm{{m^3/C}}\\); \\(V_H=\\dfrac{{R_HI_xB_z}}{{d}}=\\dfrac{{({sci(RH)})({I})({B})}}{{{d}\\times10^{{-3}}}}={sci(VH)}\\ \\mathrm V\\).")
@tpl(5)
def t_cap(r):
    er = r.choice([2.3, 4.0, 6.0, 9.0, 1200]); Ar = r.choice([1e-4, 6.45e-4, 2e-3]); l = r.choice([0.1, 0.5, 2.0]); Cc = er * eps0 * Ar / (l * 1e-3)
    return ("fmt", f"A parallel-plate capacitor has plates of area \\({sci(Ar)}\\ \\mathrm{{m^2}}\\), {l} mm apart, filled with a dielectric of ε_r = {er}. Its capacitance is", Cc,
            [eps0 * Ar / (l * 1e-3), er * eps0 * Ar / l, er * Ar / (l * 1e-3) * 1e-12], lambda v: f"\\({sci(v)}\\ \\mathrm F\\)",
            f"\\(C=\\dfrac{{\\varepsilon_r\\varepsilon_0A}}{{l}}=\\dfrac{{({er})(8.85\\times10^{{-12}})({sci(Ar)})}}{{{l}\\times10^{{-3}}}}={sci(Cc)}\\ \\mathrm F\\).")
@tpl(5)
def t_pol(r):
    er = r.choice([3.0, 5.0, 6.0, 10]); V = r.choice([10, 50, 100]); l = r.choice([0.5, 1.0, 2.0]); E_ = V / (l * 1e-3); P = eps0 * (er - 1) * E_
    return ("fmt", f"A dielectric with ε_r = {er} fills a {l} mm gap across which {V} V is applied. The polarization P is", P, [eps0 * er * E_, eps0 * (er - 1) * V / l, eps0 * (er + 1) * E_],
            lambda v: f"\\({sci(v)}\\ \\mathrm{{C/m^2}}\\)", f"\\(\\mathcal E=V/l={sci(E_)}\\ \\mathrm{{V/m}}\\); \\(P=\\varepsilon_0(\\varepsilon_r-1)\\mathcal E=(8.85\\times10^{{-12}})({sig(er - 1)})({sci(E_)})={sci(P)}\\ \\mathrm{{C/m^2}}\\).")
@tpl(5)
def t_H(r):
    N = r.choice([200, 500, 1000]); I = r.choice([0.5, 1, 2, 3]); l = r.choice([0.1, 0.2, 0.25, 0.5]); H = N * I / l; mur = r.choice([1, 100, 5000])
    if mur == 1:
        return num(f"A {l} m long coil has {N} turns and carries {I} A. The magnetic field strength H (A/m) inside it is", H, [N * I * l, I / (N * l), N / (I * l)],
                   f"\\(H=\\dfrac{{NI}}{{l}}=\\dfrac{{{N}({I})}}{{{l}}}=\\){A(H)} A/m.")
    B = mur * mu0 * H
    return num(f"A {l} m long coil of {N} turns carries {I} A around a core with μ_r = {mur}. The flux density B (T) in the core is", B, [mu0 * H, mur * H * 1e-7, B * 1000],
               f"\\(H=NI/l={sig(H)}\\) A/m; \\(B=\\mu_r\\mu_0H=({mur})(4\\pi\\times10^{{-7}})({sig(H)})=\\){A(B)} T.")
@tpl(5)
def t_M(r):
    chi = r.choice([2.07e-5, 1.0e-3, 5000, -1.67e-5]); H = r.choice([1000, 5000, 2e4]); Mv = chi * H; B = mu0 * (H + Mv)
    if r.random() < 0.5 or chi < 1:
        return ("fmt", f"A material with magnetic susceptibility χ_m = \\({sci(chi)}\\) is placed in a field H = {H} A/m. Its magnetization M is", Mv, [chi * H * 2, H / chi if chi else 1, -Mv],
                lambda v: f"\\({sci(v)}\\ \\mathrm{{A/m}}\\)", f"\\(M=\\chi_mH=({sci(chi)})({H})={sci(Mv)}\\ \\mathrm{{A/m}}\\).")
    return num(f"A ferromagnetic material with χ_m = {chi} is placed in H = {H} A/m. The flux density B (T) is", B, [mu0 * H, mu0 * Mv / 2, B * 10],
               f"\\(M=\\chi_mH={sci(Mv)}\\) A/m; \\(B=\\mu_0(H+M)=(4\\pi\\times10^{{-7}})({sci(H + Mv)})=\\){A(B)} T.")
@tpl(5)
def t_Ms(r):
    met, nb, rho, Am = r.choice([("nickel", 0.60, 8.90, 58.69), ("iron", 2.22, 7.87, 55.85), ("cobalt", 1.72, 8.90, 58.93)]); N = rho * 1e6 * NA / Am; Ms = nb * muB * N
    return ("fmt", f"Each {met} atom carries {nb} Bohr magnetons (μ_B = \\(9.27\\times10^{{-24}}\\ \\mathrm{{A\\cdot m^2}}\\)); ρ = {rho} g/cm³, A = {Am} g/mol. The saturation magnetization is", Ms,
            [muB * N, nb * muB * N / 1e6, nb * muB * rho * NA / Am], lambda v: f"\\({sci(v)}\\ \\mathrm{{A/m}}\\)",
            f"\\(N=\\dfrac{{\\rho N_A}}{{A}}=\\dfrac{{({rho}\\times10^6)(6.022\\times10^{{23}})}}{{{Am}}}={sci(N)}\\ \\mathrm{{m^{{-3}}}}\\). \\(M_s=n_B\\mu_BN=({nb})(9.27\\times10^{{-24}})({sci(N)})={sci(Ms)}\\ \\mathrm{{A/m}}\\).")
@tpl(5)
def t_refl(r):
    mat, n = r.choice([("soda-lime glass", 1.51), ("fused silica", 1.458), ("sapphire (Al₂O₃)", 1.76), ("diamond", 2.42), ("polystyrene", 1.60), ("rutile (TiO₂)", 2.68)]); R = ((n - 1) / (n + 1)) ** 2
    return num(f"Light passes from air into {mat} (n = {n}) at normal incidence. The fraction reflected at the surface is", R, [(n - 1) / (n + 1), ((n - 1) / n) ** 2, 1 - R],
               f"\\(R=\\left(\\dfrac{{n-1}}{{n+1}}\\right)^2=\\left(\\dfrac{{{n}-1}}{{{n}+1}}\\right)^2=\\){A(R)}.")
@tpl(5)
def t_trans(r):
    n, beta, l = r.choice([(1.5, 0.08, 10), (1.51, 0.15, 5), (1.76, 0.03, 20), (1.6, 0.5, 2)]); R = ((n - 1) / (n + 1)) ** 2; f = (1 - R) ** 2 * math.exp(-beta * l)
    return num(f"A plate {l} mm thick (n = {n}, absorption coefficient β = {beta} mm⁻¹) is in air. The fraction of normally incident light transmitted through it is", f, [(1 - R) * math.exp(-beta * l), math.exp(-beta * l), (1 - R) ** 2],
               f"\\(R=\\left(\\dfrac{{n-1}}{{n+1}}\\right)^2={sig(R)}\\); \\(\\dfrac{{I_T}}{{I_0}}=(1-R)^2e^{{-\\beta l}}=(1-{sig(R)})^2e^{{-{beta}({l})}}=\\){A(f)}.")
@tpl(5)
def t_gap(r):
    mat, Eg = r.choice([("Si", 1.11), ("GaAs", 1.42), ("CdS", 2.42), ("ZnS", 3.6), ("GaP", 2.26), ("diamond", 5.5), ("ZnSe", 2.58)]); lam = 1240 / Eg
    return num(f"{mat} has a band gap of {Eg} eV. The longest wavelength (nm) it can absorb by exciting electrons across the gap is", lam, [Eg * 1240 / 1000, 1240 / Eg / 2, 1240 * Eg],
               f"\\(\\lambda=\\dfrac{{hc}}{{E_g}}=\\dfrac{{1240}}{{{Eg}}}=\\){A(lam)} nm — {'it absorbs all visible light (opaque)' if lam > 700 else ('it transmits the longer visible wavelengths (coloured)' if lam > 400 else 'visible light passes (transparent)')}.")
@tpl(5)
def t_exp(r):
    mat, al = r.choice([("aluminum", 23.6e-6), ("copper", 17.0e-6), ("steel", 12.0e-6), ("brass", 20.0e-6), ("soda-lime glass", 9.0e-6), ("fused silica", 0.4e-6)])
    l0 = r.choice([0.5, 1, 5, 15]); dT = r.choice([40, 80, 150, 300]); dl = al * l0 * dT * 1000
    return num(f"A {l0} m {mat} bar (α_l = \\({sci(al)}\\ (^\\circ\\mathrm C)^{{-1}}\\)) is heated by {dT} °C. Its increase in length (mm) is", dl, [dl / 1000, al * dT * 1000, 3 * dl],
               f"\\(\\Delta l=\\alpha_ll_0\\Delta T=({sci(al)})({l0})({dT})\\) m \\(=\\){A(dl)} mm.")
@tpl(5)
def t_tstress(r):
    mat, E, al = r.choice([("brass", 100e3, 20e-6), ("steel", 207e3, 12e-6), ("aluminum", 69e3, 23.6e-6), ("copper", 110e3, 17e-6)]); T0, Tf = r.choice([(20, 100), (25, 80), (100, 20), (60, 15)])
    s = E * al * (T0 - Tf)
    return num(f"A {mat} rod (E = {E / 1000:.0f} GPa, α_l = \\({sci(al)}\\ (^\\circ\\mathrm C)^{{-1}}\\)) is held between rigid supports and taken from {T0} °C to {Tf} °C. The thermal stress (MPa; negative = compressive) is",
               s, [-s, E * al * (T0 - Tf) / 1000, E * al * Tf], f"\\(\\sigma=E\\alpha_l(T_0-T_f)=({E:.0f})({sci(al)})({T0}-{Tf})=\\){A(s)} MPa — {'compressive (heated, cannot expand)' if s < 0 else 'tensile (cooled, cannot contract)'}.")
@tpl(5)
def t_q(r):
    mat, k = r.choice([("steel", 51.9), ("copper", 398), ("aluminum", 247), ("soda-lime glass", 1.7), ("brick", 0.72)]); dT = r.choice([20, 50, 100]); dx = r.choice([5, 10, 25])
    q = k * dT / (dx * 1e-3)
    return ("fmt", f"A {dx} mm thick {mat} wall (k = {k} W/m·K) has its faces at a temperature difference of {dT} °C. The steady heat flux through it is", q, [k * dT / dx, k / (dT * dx * 1e-3), k * dx * 1e-3 / dT * 1e6],
            lambda v: f"\\({sci(v)}\\ \\mathrm{{W/m^2}}\\)", f"\\(q=k\\dfrac{{\\Delta T}}{{\\Delta x}}=({k})\\dfrac{{{dT}}}{{{dx}\\times10^{{-3}}}}={sci(q)}\\ \\mathrm{{W/m^2}}\\).")


def build():
    from matsci_lessons import L as LESSONS
    for n in M:
        M[n]["lesson"] = LESSONS[n]
        M[n]["formulas"] = fgrid([(k, t.replace("<", r"\lt ").replace(">", r"\gt ")) for k, t in S[n]])
    from common import add_figs
    add_figs("matsci", M, T)
    assemble("matsci", "ENSC 027", "Materials Science and Engineering", "Callister & Rethwisch; Askeland & Wright", M, C, T, seed=27, prefix="MS",
             n_concept=6, n_comp=14, fin_concept=4, fin_comp=16, unique=True,
             blurb="bonding and crystal structures, defects and diffusion, mechanical properties and alloys, ceramics, polymers and composites, and electrical, magnetic, optical and thermal properties")


if __name__ == "__main__":
    build()

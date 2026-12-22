r"""Materials Science and Engineering (ENSC 027) — full lesson text, one entry per module.
Style (tools/courses/STYLE.md): a statement in prose, then the equation on its own line, then what its symbols mean.
Every formula on the module's formula sheet (matsci.S) is explained here, in the same notation."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

def F(name, cap="", w=520):
    return (f'<div class="fig"><img src="content/matsci/fig/{name}.svg" alt="{name.replace("_", " ")}" style="max-width:{w}px">'
            + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")

L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Every property an engineer cares about — strength, stiffness, conductivity, melting point — traces back to two things: how the atoms are bonded "
  r"and how they are arranged. This module covers bonding, the crystal structures of metals, how to name directions and planes, and how X-ray "
  r"diffraction measures them. The four classes of engineering material — <b>metals</b>, <b>ceramics</b>, <b>polymers</b> and <b>composites</b> — "
  r"differ mainly in these two things."),
sec("1. Bonding forces and energies",
  p(r"Two atoms attract each other at long range and repel when their electron clouds overlap. The net potential energy of the pair is the sum of an "
    r"attractive and a repulsive term:"),
  eq(r"E_N = -\frac{A}{r} + \frac{B}{r^n}"),
  where(("r", "separation of the two atom (ion) centres"), ("A, B", "constants of the pair"), ("n", "repulsion exponent, about 8–10 for ions")),
  p(r"The force is the negative slope of the energy curve. The atoms settle where the force is zero, at the bottom of the energy well:"),
  eq(r"F = -\frac{dE}{dr},\quad F = 0 \text{ at } r_0"),
  p(r"Setting \(dE_N/dr = A/r^2 - nB/r^{n+1} = 0\) gives the equilibrium spacing:"),
  eq(r"r_0 = \left(\frac{nB}{A}\right)^{1/(n-1)}"),
  p(r"The depth of the well, \(E_0 = E_N(r_0)\), is the bonding energy. A deep well means a high melting temperature; a steep, narrow well means a high "
    r"elastic modulus (stiff bonds) and a small thermal expansion."),
  F("bond_energy", "Net energy is the sum of attraction and repulsion; the minimum sits at r₀.", 420)),
ex("ion-pair spacing", r"\(A = 1.436\) eV·nm, \(B = 5.86\times10^{-6}\) eV·nm⁹, \(n = 9\).",
   [r"r_0 &= \left(\frac{9(5.86\times10^{-6})}{1.436}\right)^{1/8} = 0.279\ \mathrm{nm}", r"E_0 &= -\frac{1.436}{0.279} + \frac{5.86\times10^{-6}}{0.279^9} = -4.57\ \mathrm{eV}"],
   r"\(r_0 = 0.279\) nm, \(E_0 = -4.57\) eV."),
sec("2. Primary and secondary bonds",
  tbl(["Bond", "How", "Energy", "Typical materials and properties"],
      ["Ionic", "electron transfer; Coulomb attraction, non-directional", "large", "NaCl, MgO: hard, brittle, insulating, high melting point"],
      ["Covalent", "shared electron pairs, directional", "variable, often very large", "diamond, Si, SiC; polymers along the chain"],
      ["Metallic", "ion cores in a sea of free valence electrons", "variable", "metals: conductive, ductile, opaque"],
      ["Secondary (van der Waals, hydrogen)", "dipole attraction", "small (≈ 0.1–10 % of primary)", "between polymer chains, water, noble gases"]),
  p(r"Most real bonds are mixed. The ionic share of a bond between elements A and B grows with their electronegativity difference:"),
  eq(r"\%IC = \left[1 - e^{-0.25(X_A - X_B)^2}\right]\times100"),
  where((r"X_A, X_B", "electronegativities of the two elements")),
  p(r"For NaCl (\(X = 0.9\) and 3.0) this gives about 67 % ionic; for Si–O about 51 %, so silica is half ionic and half covalent.")),
sec("3. Unit cells of metals",
  p(r"A crystal is a pattern of atoms repeated in three dimensions. The smallest repeating box is the <b>unit cell</b>; for cubic cells its edge is the "
    r"lattice parameter \(a\). Metals usually take one of three structures. Treating atoms as hard spheres of radius \(R\), the edge follows from "
    r"which atoms touch: along the edge in simple cubic, along the body diagonal (\(4R = a\sqrt3\)) in BCC, and along the face diagonal "
    r"(\(4R = a\sqrt2\)) in FCC:"),
  eq(r"\text{SC } a = 2R,\quad \text{BCC } a = \frac{4R}{\sqrt3},\quad \text{FCC } a = 2R\sqrt2"),
  p(r"Atoms on the cell surface are shared with neighbouring cells: an interior atom counts 1, a face atom ½, a corner atom ⅛. So the number of atoms per cell is"),
  eq(r"n = N_i + \frac{N_f}{2} + \frac{N_c}{8}:\ \text{SC }1,\ \text{BCC }2,\ \text{FCC }4"),
  p(r"The <b>atomic packing factor</b> is the fraction of the cell volume filled by atoms:"),
  eq(r"\mathrm{APF} = \frac{n\cdot\frac43\pi R^3}{a^3}:\ 0.52,\ 0.68,\ 0.74"),
  p(r"FCC and HCP are both <b>close-packed</b> (APF 0.74, coordination number 12); they differ only in how close-packed layers stack — ABCABC for FCC, "
    r"ABAB for HCP (6 atoms per cell). BCC has CN 8. Examples: FCC — Cu, Al, Ni, Ag, Au, Pb, γ-Fe; BCC — α-Fe, Cr, Mo, W; HCP — Ti, Zn, Mg, Co."),
  F("unit_cells", "Simple cubic, body-centred cubic and face-centred cubic unit cells.", 560)),
sec("4. Theoretical density",
  p(r"Knowing the structure gives the density without measuring it: the mass of the atoms in one cell divided by the cell's volume:"),
  eq(r"\rho = \frac{nA}{V_CN_A}"),
  where(("n", "atoms per unit cell"), ("A", "atomic weight (g/mol)"), (r"V_C", r"cell volume, \(a^3\) for cubic (cm³)"), (r"N_A", r"Avogadro's number, \(6.022\times10^{23}\) atoms/mol"))),
ex("density of copper", r"Copper is FCC with \(R = 0.128\) nm and \(A = 63.55\) g/mol.",
   [r"a &= 2R\sqrt2 = 2(0.128)\sqrt2 = 0.3620\ \mathrm{nm} = 3.620\times10^{-8}\ \mathrm{cm}", r"\rho &= \frac{4(63.55)}{(3.620\times10^{-8})^3(6.022\times10^{23})} = 8.90\ \mathrm{g/cm^3}"],
   r"8.90 g/cm³ (measured: 8.94)."),
sec("5. Polymorphism, crystal systems and anisotropy",
  p(r"Some materials change structure with temperature (<b>polymorphism</b> or allotropy): iron is BCC up to 912 °C, FCC to 1394 °C, then BCC again; carbon is "
    r"graphite or diamond. All crystals fall into seven <b>crystal systems</b> (cubic, tetragonal, orthorhombic, hexagonal, rhombohedral, monoclinic, triclinic) "
    r"according to their cell edges and angles."),
  p(r"A <b>single crystal</b> has one orientation throughout; most metals are <b>polycrystalline</b> — many small crystals (grains) with different "
    r"orientations. Single crystals are often <b>anisotropic</b> (properties depend on direction); a fine-grained polycrystal averages this out and behaves "
    r"<b>isotropically</b>. <b>Noncrystalline</b> (amorphous) solids such as glass have no long-range order.")),
sec("6. Directions and planes",
  p(r"A <b>direction</b> [uvw] is written from the coordinates of a vector from the origin, reduced to the smallest integers; a bar marks a negative "
    r"index, \([\bar110]\). A family of equivalent directions is ⟨uvw⟩."),
  p(r"A <b>plane</b> (hkl) — its <b>Miller indices</b> — is found in four steps:"),
  ol(r"Choose an origin not on the plane (shift it if the plane passes through the origin).", r"Read the intercepts on x, y, z in units of a, b, c (∞ if parallel).",
     "Take reciprocals.", "Clear fractions to the smallest integers and write them in parentheses, with no commas."),
  p(r"For example, intercepts ½, 1, ∞ give reciprocals 2, 1, 0: the (210) plane. A family of equivalent planes is {hkl}. In cubic crystals the direction "
    r"[hkl] is perpendicular to the plane (hkl)."),
  F("miller", "The (100), (110) and (111) planes of a cubic cell.", 520),
  p(r"How closely atoms pack along a direction or in a plane controls slip and surface behaviour. <b>Linear density</b> counts only atoms whose centres "
    r"lie on the line:"),
  eq(r"LD = \frac{\text{atoms centred on the line}}{\text{line length}}"),
  p(r"and <b>planar density</b> counts atoms whose centres lie in the plane:"),
  eq(r"PD = \frac{\text{atoms centred on the plane}}{\text{plane area}}"),
  p(r"In FCC the [110] direction holds 2 atoms in a length \(4R\), so \(LD = 1/2R\); the (100) face holds 2 atoms in \(a^2 = 8R^2\), so \(PD = 1/4R^2\). "
    r"The densest planes and directions — {111}⟨110⟩ in FCC, {110}⟨111⟩ in BCC — are where slip happens.")),
sec("7. X-ray diffraction",
  p(r"Parallel planes of the same family are a fixed distance apart. For a cubic crystal:"),
  eq(r"d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}"),
  p(r"X-rays reflected from successive planes travel an extra distance \(2d\sin\theta\). They reinforce only when this equals a whole number of wavelengths — <b>Bragg's law</b>:"),
  eq(r"n\lambda = 2d_{hkl}\sin\theta"),
  where(("n", "order of reflection (1 unless stated)"), (r"\lambda", "X-ray wavelength (Cu Kα: 0.1542 nm)"), (r"\theta", r"angle between the beam and the planes; diffractometers report \(2\theta\)")),
  p(r"Not every (hkl) reflects: in BCC only planes with \(h + k + l\) even appear (110, 200, 211 …); in FCC only those with h, k, l all odd or all even "
    r"(111, 200, 220, 311 …). Measuring the peak angles identifies the structure and gives \(a\)."),
  F("xrd", "Bragg condition: the extra path 2d sin θ must be a whole number of wavelengths.", 380)),
ex("diffraction from iron", r"α-Fe (BCC, \(a = 0.2866\) nm), Cu Kα radiation, (110) planes.",
   [r"d_{110} &= \frac{0.2866}{\sqrt2} = 0.2027\ \mathrm{nm}", r"\sin\theta &= \frac{0.1542}{2(0.2027)} = 0.3804 \Rightarrow \theta = 22.36^\circ"], r"\(2\theta = 44.7^\circ\)."),
tip("Key ideas", r"\(F = -dE/dr\); \(r_0\) at the energy minimum.", r"SC/BCC/FCC: \(n = 1, 2, 4\); APF 0.52, 0.68, 0.74.", r"\(\rho = nA/V_CN_A\).",
    "Miller indices: reciprocals of the intercepts.", r"\(d = a/\sqrt{h^2 + k^2 + l^2}\); \(n\lambda = 2d\sin\theta\)."),
trap("Using a = 4R for BCC or FCC — atoms touch along a diagonal, not the edge.", r"Forgetting to convert nm to cm in the density formula.",
     r"Reporting θ when the question asks for 2θ.", "Counting a corner atom as 1 instead of ⅛."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"No real crystal is perfect, and the defects matter more than the perfect lattice: dislocations let metals bend, impurities make alloys and "
  r"semiconductors, and grain boundaries control strength. Many defects are made or removed by <b>diffusion</b>, the movement of atoms through a solid."),
sec("1. Point defects",
  p(r"A <b>vacancy</b> is an empty lattice site; a <b>self-interstitial</b> is a host atom squeezed between sites. Vacancies are always present because they "
    r"raise the entropy. Their number grows exponentially with temperature. First find the number of atomic sites per unit volume:"),
  eq(r"N = \frac{N_A\rho}{A}"),
  where(("N", "atomic sites per m³"), (r"\rho", "density (convert g/cm³ to g/m³ by ×10⁶)"), ("A", "atomic weight (g/mol)")),
  p(r"then the equilibrium number of vacancies:"),
  eq(r"N_v = N\exp\!\left(-\frac{Q_v}{kT}\right)"),
  where((r"Q_v", "energy to form one vacancy (eV/atom)"), ("k", r"Boltzmann's constant, \(8.62\times10^{-5}\) eV/atom·K"), ("T", "absolute temperature (K)")),
  p(r"Near the melting point about 1 site in 10 000 is vacant.")),
ex("vacancies in copper", r"Copper at 1000 °C: \(Q_v = 0.9\) eV/atom, \(\rho = 8.4\) g/cm³, \(A = 63.5\) g/mol.",
   [r"N &= \frac{(6.022\times10^{23})(8.4\times10^6)}{63.5} = 7.97\times10^{28}\ \mathrm{m^{-3}}", r"N_v &= 7.97\times10^{28}\exp\!\left[-\frac{0.9}{(8.62\times10^{-5})(1273)}\right] = 2.2\times10^{25}\ \mathrm{m^{-3}}"],
   r"\(2.2\times10^{25}\) vacancies per m³."),
sec("2. Impurities and solid solutions",
  p(r"Impurity atoms dissolve either on lattice sites (<b>substitutional</b>, Ni in Cu) or between them (<b>interstitial</b>, C in Fe). Extensive "
    r"substitutional solubility follows the <b>Hume-Rothery rules</b>: similar crystal structure, similar electronegativity, similar valence, and similar "
    r"atomic size:"),
  eq(r"\Delta r = \frac{|r_1 - r_2|}{r_1}\times100 \lt 15\%"),
  p(r"Cu (0.128 nm) and Ni (0.125 nm) differ by 2 % and are completely soluble; Pb (0.175 nm) differs from Cu by 37 % and barely dissolves."),
  p(r"Compositions are given in weight percent or atom percent. To convert weight percent (\(C_1, C_2\)) to atom percent of element 1:"),
  eq(r"C_1' = \frac{C_1A_2}{C_1A_2 + C_2A_1}\times100"),
  p(r"and atom percent back to weight percent:"),
  eq(r"C_1 = \frac{C_1'A_1}{C_1'A_1 + C_2'A_2}\times100"),
  where((r"A_1, A_2", "atomic weights of the two elements"))),
ex("wt% to at%", r"Duralumin-type alloy: 95.5 wt% Al, 4.5 wt% Cu.",
   [r"C_{Cu}' &= \frac{4.5(26.98)}{4.5(26.98) + 95.5(63.55)}\times100 = 1.96\ \mathrm{at\%}"], r"1.96 at% Cu — the heavy copper atoms are fewer than the weight share suggests."),
sec("3. Dislocations",
  p(r"A <b>dislocation</b> is a line defect. In an <b>edge dislocation</b> an extra half-plane of atoms ends inside the crystal; in a <b>screw dislocation</b> "
    r"the planes spiral around the line. The <b>Burgers vector</b> b measures the lattice distortion: it is perpendicular to an edge dislocation line and "
    r"parallel to a screw dislocation line; most real dislocations are mixed. Plastic deformation of metals happens by dislocations gliding on slip "
    r"planes (Module 3), so anything that blocks them strengthens the metal."),
  F("dislocation", "Edge dislocation: an extra half-plane ends at the dislocation line ⊥; b is perpendicular to the line.", 360)),
sec("4. Interfacial defects and grain size",
  p(r"<b>Grain boundaries</b> separate crystals of different orientation; atoms there are less regularly bonded, so boundaries are higher in energy, more "
    r"reactive and faster paths for diffusion. A <b>twin boundary</b> is a special boundary across which the atoms are mirror images. External surfaces and "
    r"phase boundaries are other interfacial defects; pores, cracks and inclusions are volume defects."),
  p(r"Grain size is reported as the <b>ASTM grain-size number</b> N, defined from the number of grains per square inch seen at 100× magnification:"),
  eq(r"n = 2^{N-1}\ \text{grains/in}^2\text{ at }100\times"),
  p(r"A larger N means more, smaller grains. At another magnification M, scale the count to 100×:"),
  eq(r"n_M\left(\frac{M}{100}\right)^2 = 2^{N-1}"),
  p(r"Grains are revealed by polishing and etching, and examined with optical microscopes, SEM, TEM or scanning-probe microscopes.")),
sec("5. Diffusion mechanisms",
  p(r"In <b>vacancy diffusion</b> an atom jumps into a neighbouring vacancy; it is how host and substitutional atoms move. In <b>interstitial diffusion</b> "
    r"a small atom (H, C, N, O) hops between interstitial sites. Interstitial diffusion is much faster: the atoms are small and empty interstitial sites "
    r"are everywhere. Diffusion is fastest along surfaces, then grain boundaries, then through the bulk.")),
sec("6. Steady-state diffusion",
  p(r"The <b>diffusion flux</b> J is the mass (or number of atoms) crossing unit area per unit time. When the concentration profile does not change with "
    r"time, the flux is proportional to the concentration gradient — <b>Fick's first law</b>:"),
  eq(r"J = -D\frac{dC}{dx}"),
  where(("J", "flux (kg/m²·s or atoms/m²·s)"), ("D", "diffusion coefficient (m²/s)"), (r"\dfrac{dC}{dx}", "concentration gradient; the minus sign means atoms move from high to low concentration")),
  p(r"Across a plate with concentrations \(C_A\) and \(C_B\) at depths \(x_A\) and \(x_B\), \(J = -D(C_B - C_A)/(x_B - x_A)\). Hydrogen purification "
    r"through a thin palladium sheet is a steady-state process.")),
ex("carbon through a steel plate", r"\(D = 3\times10^{-11}\) m²/s; \(C = 1.2\) kg/m³ at 5 mm and 0.8 kg/m³ at 10 mm.",
   [r"J &= -(3\times10^{-11})\frac{0.8 - 1.2}{(10 - 5)\times10^{-3}} = 2.4\times10^{-9}\ \mathrm{kg/m^2\cdot s}"], r"\(2.4\times10^{-9}\) kg/m²·s."),
sec("7. Non-steady diffusion",
  p(r"When concentrations change with time, the rate of change at a point depends on the curvature of the profile — <b>Fick's second law</b>:"),
  eq(r"\frac{\partial C}{\partial t} = D\frac{\partial^2C}{\partial x^2}"),
  p(r"For a thick solid with initial concentration \(C_0\) whose surface is held at \(C_s\) — carburizing a steel, or doping silicon — the solution is"),
  eq(r"\frac{C_x - C_0}{C_s - C_0} = 1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)"),
  where((r"C_x", r"concentration at depth \(x\) after time \(t\)"), (r"\operatorname{erf}", r"the error function (from a table: erf 0.5 = 0.5205, erf 1.0 = 0.8427)")),
  p(r"Because \(x\) and \(t\) appear only as \(x/\sqrt{Dt}\), a given concentration is reached at a depth proportional to \(\sqrt{Dt}\). To get the same "
    r"profile at a different temperature:"),
  eq(r"Dt = \text{constant}"),
  F("diffusion_profile", "Carbon profiles during carburizing: the curve moves inward as √(Dt) grows.", 420)),
ex("carburizing time", r"A 0.25 wt% C steel, surface held at 1.20 wt% C, \(D = 1.6\times10^{-11}\) m²/s. Time for 0.80 wt% C at 0.5 mm?",
   [r"\frac{0.80 - 0.25}{1.20 - 0.25} &= 0.5789 = 1 - \operatorname{erf}z \Rightarrow \operatorname{erf}z = 0.4211 \Rightarrow z = 0.392",
    r"t &= \frac{x^2}{4Dz^2} = \frac{(5\times10^{-4})^2}{4(1.6\times10^{-11})(0.392)^2} = 2.54\times10^4\ \mathrm s"], r"about 7.0 h."),
sec("8. Temperature and the diffusion coefficient",
  p(r"An atom must jump an energy barrier, so D follows an Arrhenius law:"),
  eq(r"D = D_0\exp\!\left(-\frac{Q_d}{RT}\right)"),
  where((r"D_0", "pre-exponential factor (m²/s)"), (r"Q_d", "activation energy for diffusion (J/mol)"), ("R", "gas constant, 8.314 J/mol·K"), ("T", "absolute temperature (K)")),
  p(r"Taking logs, \(\ln D = \ln D_0 - (Q_d/R)(1/T)\): a plot of \(\ln D\) against \(1/T\) is a straight line of slope \(-Q_d/R\). Two measurements give the activation energy:"),
  eq(r"Q_d = -R\,\frac{\ln D_1 - \ln D_2}{1/T_1 - 1/T_2}"),
  F("arrhenius", "ln D versus 1/T: steeper lines mean larger activation energies.", 400),
  tbl(["Diffusing species", "Host", r"\(D_0\) (m²/s)", r"\(Q_d\) (kJ/mol)"], ["C", "α-Fe (BCC)", r"\(1.1\times10^{-6}\)", "87.4"], ["C", "γ-Fe (FCC)", r"\(2.3\times10^{-5}\)", "148"],
      ["Fe", "α-Fe", r"\(2.8\times10^{-4}\)", "251"], ["Cu", "Cu", r"\(7.8\times10^{-5}\)", "211"], ["Zn", "Cu", r"\(2.4\times10^{-5}\)", "189"], ["Al", "Al", r"\(2.3\times10^{-4}\)", "144"])),
ex("D for carbon in γ-iron", r"\(T = 1000\) °C.", [r"D &= (2.3\times10^{-5})\exp\!\left[-\frac{148\,000}{(8.314)(1273)}\right] = 1.94\times10^{-11}\ \mathrm{m^2/s}"], r"\(1.94\times10^{-11}\) m²/s."),
tip("Key ideas", r"\(N_v = Ne^{-Q_v/kT}\) — use K and eV with k.", "Hume-Rothery: size within 15 %, same structure, similar EN and valence.", r"\(J = -D\,dC/dx\) for steady state.",
    r"Carburizing: \(1 - \operatorname{erf}(x/2\sqrt{Dt})\); same profile ⇔ same \(Dt\).", r"\(D = D_0e^{-Q_d/RT}\) — use J/mol and K with R."),
trap(r"Using °C instead of K in an exponential.", r"Mixing k (eV/atom·K) with R (J/mol·K).", r"Forgetting \(\rho\times10^6\) when \(N\) is wanted per m³.", "Swapping the wt% and at% formulas."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"This module answers the designer's questions: how much does a part stretch, when does it bend permanently, when does it break, and how can a metal be "
  r"made stronger? It then uses phase diagrams to explain the microstructures of alloys — above all steel — and how they are processed."),
sec("1. Stress and strain",
  p(r"Loads are normalized so that results do not depend on part size. <b>Engineering stress</b> is load over original area, and <b>engineering strain</b> "
    r"is change in length over original length:"),
  eq(r"\sigma = \frac{F}{A_0},\qquad \varepsilon = \frac{l_i - l_0}{l_0} = \frac{\Delta l}{l_0}"),
  where(("F", "load perpendicular to the cross-section (N)"), (r"A_0", "original area (m²); 1 MPa = 1 N/mm²"), (r"l_0, l_i", "original and instantaneous lengths"))),
sec("2. Elastic deformation",
  p(r"At small strains deformation is <b>elastic</b> — bonds stretch and spring back — and stress is proportional to strain (<b>Hooke's law</b>). Shear "
    r"stress \(\tau = F/A_0\) (load parallel to the area) and shear strain \(\gamma\) obey the same law:"),
  eq(r"\sigma = E\varepsilon,\qquad \tau = G\gamma"),
  where(("E", "modulus of elasticity (steel 207 GPa, Al 69 GPa, Cu 110 GPa)"), ("G", "shear modulus")),
  p(r"Combining the two definitions gives the elastic elongation of a bar directly:"),
  eq(r"\Delta l = \frac{Fl_0}{A_0E}"),
  p(r"A bar stretched along z also gets thinner. <b>Poisson's ratio</b> is the ratio of the lateral to the axial strain (the minus sign makes it positive):"),
  eq(r"\nu = -\frac{\varepsilon_x}{\varepsilon_z}"),
  p(r"Most metals have \(\nu\) between 0.26 and 0.35. For isotropic materials the moduli are linked:"),
  eq(r"E = 2G(1 + \nu)"),
  p(r"so \(G \approx 0.4E\).")),
ex("elastic stretch", r"A 305 mm, 10 mm diameter steel rod (\(E = 207\) GPa) carries 15 000 N.",
   [r"A_0 &= \frac{\pi(0.010)^2}{4} = 7.85\times10^{-5}\ \mathrm{m^2}", r"\Delta l &= \frac{(15\,000)(305)}{(7.85\times10^{-5})(207\times10^9)} = 0.28\ \mathrm{mm}"], r"0.28 mm."),
sec("3. The tensile test",
  p(r"Past the <b>proportional limit</b> the curve bends and deformation becomes <b>plastic</b> (permanent). The <b>yield strength</b> \(\sigma_y\) is "
    r"read where a line parallel to the elastic part, starting at a strain of 0.002, cuts the curve (the 0.2 % offset). Stress rises to the "
    r"<b>tensile strength</b> TS, the curve's maximum; there the specimen starts to neck, and it finally fractures."),
  F("stress_strain", "Engineering stress–strain curve: 0.2 % offset yield, tensile strength, necking and fracture.", 440),
  p(r"<b>Ductility</b> is the plastic deformation at fracture, as percent elongation or percent reduction in area:"),
  eq(r"\%EL = \frac{l_f - l_0}{l_0}\times100,\qquad \%RA = \frac{A_0 - A_f}{A_0}\times100"),
  p(r"A material with less than about 5 % elongation is called brittle. <b>Resilience</b> is the energy stored elastically per unit volume, the area under "
    r"the elastic part of the curve:"),
  eq(r"U_r = \frac{\sigma_y^2}{2E}"),
  p(r"<b>Toughness</b> is the area under the whole curve — the energy absorbed up to fracture; it needs both strength and ductility.")),
sec("4. True stress and strain",
  p(r"Engineering stress uses the original area, but the specimen narrows as it stretches. <b>True stress</b> uses the actual area and <b>true strain</b> "
    r"adds up the small increments of strain. If the volume stays constant (valid up to necking):"),
  eq(r"\sigma_T = \sigma(1 + \varepsilon),\qquad \varepsilon_T = \ln(1 + \varepsilon)"),
  p(r"Between yielding and necking, many metals follow a power law:"),
  eq(r"\sigma_T = K\varepsilon_T^{\,n}"),
  where(("K", "strength coefficient (MPa)"), ("n", "strain-hardening exponent (0.1–0.5); larger n means more hardening"))),
ex("tensile-test numbers", r"A 12.8 mm diameter steel bar under 44 500 N; at a strain of 0.12 its engineering stress is 400 MPa.",
   [r"\sigma &= \frac{44\,500}{\pi(12.8)^2/4} = 346\ \mathrm{MPa}", r"\sigma_T &= 400(1 + 0.12) = 448\ \mathrm{MPa},\qquad \varepsilon_T = \ln1.12 = 0.113"], r"346 MPa; true values 448 MPa and 0.113."),
sec("5. Hardness and design",
  p(r"Hardness is resistance to local indentation (Brinell HB, Rockwell, Vickers, Knoop). It is quick and nondestructive, and for steels it predicts the tensile strength:"),
  eq(r"TS\,(\mathrm{MPa}) = 3.45\times HB"),
  p(r"Real properties scatter, so designs work at a stress safely below yield. The working stress divides the yield strength by a <b>safety factor</b> N (1.2–4):"),
  eq(r"\sigma_w = \frac{\sigma_y}{N}")),
ex("sizing a rod", r"A rod of 1040 steel (\(\sigma_y = 350\) MPa) carries 50 000 N with N = 2.",
   [r"\sigma_w &= \frac{350}{2} = 175\ \mathrm{MPa}", r"d &= \sqrt{\frac{4F}{\pi\sigma_w}} = \sqrt{\frac{4(50\,000)}{\pi(175\times10^6)}} = 19.1\ \mathrm{mm}"], r"at least 19.1 mm."),
sec("6. Dislocations and strengthening",
  p(r"Metals yield at stresses far below the strength of perfect bonds because <b>dislocations</b> glide one row of bonds at a time. Slip happens on the "
    r"densest planes in the densest directions (the slip system): FCC has 12 good slip systems and is ductile even when cold; BCC needs more thermal "
    r"help; HCP has few and is less ductile. To strengthen a metal, make dislocations harder to move:"),
  p(r"<b>Grain-size reduction.</b> Grain boundaries stop slip, so finer grains mean higher yield strength — the <b>Hall–Petch</b> relation:"),
  eq(r"\sigma_y = \sigma_0 + k_yd^{-1/2}"),
  where(("d", "average grain diameter (m)"), (r"\sigma_0, k_y", "material constants")),
  p(r"Refining grains is the only strengthening method that also improves toughness. <b>Solid-solution strengthening:</b> impurity atoms strain the "
    r"lattice and pin dislocations (brass is stronger than copper). <b>Strain hardening</b> (cold work): plastic deformation multiplies dislocations until "
    r"they obstruct each other. The amount of cold work is measured by the reduction in area:"),
  eq(r"\%CW = \frac{A_0 - A_d}{A_0}\times100"),
  p(r"Cold work raises yield and tensile strength but lowers ductility. Annealing reverses it in three stages: <b>recovery</b> (stresses relax), "
    r"<b>recrystallization</b> (new strain-free grains form, typically at 0.3–0.5 of the absolute melting point) and <b>grain growth</b>. Working above the "
    r"recrystallization temperature is <b>hot working</b>.")),
ex("Hall–Petch and cold work", r"\(\sigma_0 = 70\) MPa, \(k_y = 0.74\) MPa·m^½, \(d = 0.010\) mm; separately, a 15.2 mm rod drawn to 12.2 mm.",
   [r"\sigma_y &= 70 + 0.74(1.0\times10^{-5})^{-1/2} = 304\ \mathrm{MPa}", r"\%CW &= \frac{15.2^2 - 12.2^2}{15.2^2}\times100 = 35.6\%"], r"304 MPa; 35.6 % cold work."),
sec("7. Phase diagrams and the lever rule",
  p(r"A <b>phase</b> is a region of uniform structure and composition. A binary phase diagram maps which phases are stable at each temperature and "
    r"composition. Cu–Ni is <b>isomorphous</b>: completely soluble as liquid and solid, with a two-phase L + α region between the liquidus and solidus."),
  p(r"In a two-phase region, draw the horizontal <b>tie line</b> at the temperature. Its ends give the compositions \(C_L\) and \(C_\alpha\) of the two "
    r"phases. The amounts follow from a mass balance — the <b>lever rule</b>: each phase's fraction is the length of the <i>opposite</i> arm over the whole line:"),
  eq(r"W_L = \frac{C_\alpha - C_0}{C_\alpha - C_L},\qquad W_\alpha = \frac{C_0 - C_L}{C_\alpha - C_L}"),
  where((r"C_0", "overall alloy composition"), (r"W_L + W_\alpha", "= 1")),
  F("cuni", "Cu–Ni diagram: the tie line at 1250 °C for a 35 wt% Ni alloy.", 400),
  p(r"Other diagrams have a <b>eutectic</b> (L → α + β on cooling, at the lowest melting composition — Pb–Sn solder), a <b>eutectoid</b> (one solid → two "
    r"solids), and a <b>peritectic</b> (L + one solid → another solid).")),
ex("lever rule", r"35 wt% Ni alloy at 1250 °C: \(C_L = 31.5\), \(C_\alpha = 42.5\) wt% Ni.",
   [r"W_L &= \frac{42.5 - 35}{42.5 - 31.5} = 0.68,\qquad W_\alpha = \frac{35 - 31.5}{42.5 - 31.5} = 0.32"], r"68 % liquid, 32 % α."),
sec("8. The iron–carbon system and steels",
  p(r"Iron has three solid phases: <b>ferrite</b> α (BCC, max 0.022 wt% C), <b>austenite</b> γ (FCC, max 2.14 wt% C) and <b>cementite</b> Fe₃C (6.70 wt% C, "
    r"hard and brittle). At 727 °C the <b>eutectoid</b> reaction turns austenite of 0.76 wt% C into <b>pearlite</b>, fine alternating layers of ferrite and cementite:"),
  eq(r"\gamma\ (0.76\ \%\,\mathrm C) \to \alpha\ (0.022\ \%) + \mathrm{Fe_3C}\ (6.70\ \%)"),
  F("fec", "The steel part of the Fe–Fe₃C diagram around the eutectoid point.", 420),
  p(r"A <b>hypoeutectoid</b> steel (\(C_0 \lt 0.76\)) first forms proeutectoid ferrite, and the remaining austenite becomes pearlite at 727 °C. The lever rule "
    r"on the line from 0.022 to 0.76 gives the fraction of pearlite \(W_P\) and of proeutectoid ferrite \(W_{\alpha'}\):"),
  eq(r"W_{\alpha'} = \frac{0.76 - C_0}{0.76 - 0.022},\qquad W_P = \frac{C_0 - 0.022}{0.76 - 0.022}"),
  p(r"The <b>total</b> ferrite, including the ferrite inside the pearlite, uses the whole line from 0.022 to 6.70 wt% C:"),
  eq(r"W_\alpha = \frac{6.70 - C_0}{6.70 - 0.022}"),
  p(r"A hypereutectoid steel (\(C_0 \gt 0.76\)) forms proeutectoid cementite instead.")),
ex("a 0.40 wt% C steel", r"Slowly cooled to just below 727 °C.",
   [r"W_{\alpha'} &= \frac{0.76 - 0.40}{0.738} = 0.49,\qquad W_P = \frac{0.40 - 0.022}{0.738} = 0.51", r"W_\alpha &= \frac{6.70 - 0.40}{6.678} = 0.94"], r"49 % proeutectoid ferrite, 51 % pearlite; 94 % of the steel is ferrite in total."),
sec("9. Heat treatment and microstructure",
  p(r"Cooling rate decides what austenite becomes. Slow cooling gives coarse pearlite (soft); faster, fine pearlite; just above about 540 °C, bainite. "
    r"<b>Quenching</b> gives <b>martensite</b> — a diffusionless, body-centred tetragonal phase, very hard and brittle. <b>Tempering</b> (reheating to "
    r"250–650 °C) turns it into tempered martensite, trading some hardness for toughness. Other treatments: <b>full annealing</b> (soften), <b>normalizing</b> "
    r"(refine grains), <b>process annealing</b> (undo cold work). <b>Hardenability</b> — how deep martensite forms — is raised by alloying elements (Cr, Ni, Mo). "
    r"Some Al and Cu alloys are strengthened instead by <b>precipitation hardening</b>: solution-treat, quench, then age.")),
sec("10. Metal alloys and processing",
  tbl(["Alloy", "Key facts"], ["Plain-carbon steels", "low (< 0.25 % C, weldable), medium, high carbon (tools)"], ["Stainless steels", "≥ 11 % Cr forms a passive oxide; austenitic types add Ni"],
      ["Cast irons", "> 2.14 % C; gray (graphite flakes), ductile (nodules), white (cementite), malleable"], ["Aluminium alloys", "light, corrosion resistant, precipitation hardened"],
      ["Copper alloys", "brass (Cu–Zn), bronze (Cu–Sn), high conductivity"], ["Titanium, nickel alloys", "high strength-to-weight; high-temperature superalloys"]),
  p(r"<b>Forming</b>: forging, rolling, extrusion and drawing — hot or cold. <b>Casting</b>: sand, die, investment and continuous casting. Others: powder "
    r"metallurgy, welding (the heat-affected zone changes the microstructure), and additive manufacturing.")),
sec("11. Failure",
  p(r"<b>Ductile fracture</b> shows necking and a cup-and-cone surface; <b>brittle fracture</b> is fast with little deformation. Cracks concentrate stress. "
    r"<b>Fracture toughness</b> \(K_{Ic}\) is a material's resistance to a crack growing; a crack of length \(a\) runs at the critical stress"),
  eq(r"K_{Ic} = Y\sigma_c\sqrt{\pi a}"),
  where(("Y", "geometry factor (≈ 1)"), ("a", "edge-crack length, or half an internal crack (m)"), (r"K_{Ic}", "MPa·√m: steel 50–150, glass 0.7–0.8")),
  p(r"BCC metals such as ferritic steel have a <b>ductile-to-brittle transition</b> at low temperature, measured by Charpy impact tests. <b>Fatigue</b> is failure "
    r"under cyclic stress below the yield strength (S–N curve; steels have an endurance limit). <b>Creep</b> is slow deformation under constant load at high "
    r"temperature (above about 0.4 of the melting point).")),
ex("critical stress", r"\(K_{Ic} = 50\) MPa·√m, edge crack \(a = 2\) mm, \(Y = 1\).", [r"\sigma_c &= \frac{50}{\sqrt{\pi(0.002)}} = 631\ \mathrm{MPa}"], r"631 MPa."),
tip("Key ideas", r"\(\sigma = F/A_0\), \(\varepsilon = \Delta l/l_0\), \(\sigma = E\varepsilon\).", "Yield by the 0.2 % offset; TS at the maximum.", r"\(U_r = \sigma_y^2/2E\); toughness = total area.",
    "Strengthen by smaller grains, solid solution, cold work.", "Lever rule: opposite arm over the whole tie line.", "Eutectoid: 0.76 % C, 727 °C → pearlite."),
trap(r"Using \(\pi d^2\) instead of \(\pi d^2/4\) for the area.", "Using the near arm in the lever rule.", r"%CW and %RA use areas — square the diameters.", "Forgetting mm → m in the crack length."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Ceramics, polymers and composites fill the gaps metals leave: heat and wear resistance, insulation, light weight and low cost, and tailored stiffness. "
  r"Their properties again follow from bonding and structure."),
sec("1. Ceramic crystal structures",
  p(r"Ceramics are compounds of metals and nonmetals with ionic and covalent bonding. In an ionic crystal each cation surrounds itself with as many anions "
    r"as can touch it. That depends on the ratio of the ionic radii:"),
  eq(r"\frac{r_C}{r_A}:\ 0.155\text{–}0.225 \to 3,\quad 0.225\text{–}0.414 \to 4,\quad 0.414\text{–}0.732 \to 6,\quad 0.732\text{–}1.0 \to 8"),
  p(r"The numbers on the right are the coordination numbers (triangular, tetrahedral, octahedral, cubic)."),
  F("radius_ratio", "Coordination numbers 3, 4, 6 and 8 and their radius-ratio ranges.", 520),
  tbl(["Structure", "Example", "CN", r"Formula units per cell \(n'\)"], ["Rock salt", "NaCl, MgO, FeO", "6", "4"], ["Cesium chloride", "CsCl", "8", "1"],
      ["Zinc blende", "ZnS, SiC", "4", "4"], ["Fluorite", "CaF₂, UO₂", "8", "4"], ["Perovskite", "BaTiO₃", "12 (Ba), 6 (Ti)", "1"]),
  p(r"Density works as for metals, with formula units instead of atoms:"),
  eq(r"\rho = \frac{n'\left(\sum A_C + \sum A_A\right)}{V_CN_A}"),
  where((r"n'", "formula units per cell"), (r"\sum A_C, \sum A_A", "atomic weights of all cations and anions in one formula unit")),
  p(r"In rock salt the ions touch along the cube edge:"),
  eq(r"a = 2(r_C + r_A)")),
ex("density of NaCl", r"\(r_{Na^+} = 0.102\) nm, \(r_{Cl^-} = 0.181\) nm.",
   [r"\frac{r_C}{r_A} &= 0.564 \Rightarrow CN = 6\ (\text{rock salt})", r"a &= 2(0.102 + 0.181) = 0.566\ \mathrm{nm}",
    r"\rho &= \frac{4(22.99 + 35.45)}{(5.66\times10^{-8})^3(6.022\times10^{23})} = 2.14\ \mathrm{g/cm^3}"], r"2.14 g/cm³ (measured 2.16)."),
sec("2. Silicates, glass and carbon",
  p(r"Silicates are built from SiO₄⁴⁻ tetrahedra sharing corners: crystalline silica (quartz), chains, sheets (clays, mica) and noncrystalline silica glass. "
    r"Adding network modifiers (Na₂O, CaO) breaks the network and lowers the softening temperature — soda-lime glass. Glass has no melting point; it softens "
    r"gradually through its glass transition. Carbon forms diamond (covalent, hardest), graphite (layered, lubricating, conductive), fullerenes, nanotubes and graphene.")),
sec("3. Mechanical behaviour of ceramics",
  p(r"Ceramics are strong in compression but brittle in tension: few slip systems, and tiny flaws act as cracks. Because they are hard to grip and pull, "
    r"their strength is measured in bending. In three-point bending the <b>flexural strength</b> of a rectangular bar is"),
  eq(r"\sigma_{fs} = \frac{3F_fL}{2bd^2}"),
  where((r"F_f", "load at fracture"), ("L", "distance between supports"), ("b, d", "width and depth of the bar")),
  p(r"and of a round rod of radius R:"),
  eq(r"\sigma_{fs} = \frac{F_fL}{\pi R^3}"),
  p(r"Pores lower both strength and stiffness. The modulus falls with the volume fraction of porosity P:"),
  eq(r"E = E_0\left(1 - 1.9P + 0.9P^2\right)"),
  where((r"E_0", "modulus of the fully dense material"))),
ex("bend test and porosity", r"A bar 10 × 5 mm on supports 40 mm apart breaks at 300 N; separately, alumina (\(E_0 = 393\) GPa) with 5 % porosity.",
   [r"\sigma_{fs} &= \frac{3(300)(40)}{2(10)(5)^2} = 72\ \mathrm{MPa}", r"E &= 393[1 - 1.9(0.05) + 0.9(0.05)^2] = 357\ \mathrm{GPa}"], r"72 MPa; 357 GPa."),
sec("4. Ceramic applications and processing",
  p(r"Uses include glasses, clay products (brick, whiteware), refractories, abrasives, cements and advanced ceramics (substrates, capacitors, piezoelectrics, "
    r"bearings). Processing: glass forming (pressing, blowing, drawing, float glass) and annealing or tempering; powder routes — slip casting, pressing, "
    r"extrusion — followed by drying, firing and <b>sintering</b>, in which diffusion grows necks between particles and the part densifies.")),
sec("5. Polymer molecules",
  p(r"A polymer is a long chain of repeat units (mers) joined by covalent bonds; the chains are held to each other by weaker secondary bonds. The "
    r"<b>degree of polymerization</b> is the average number of repeat units per chain:"),
  eq(r"DP = \frac{\bar M_n}{m}"),
  where((r"m", "molar mass of the repeat unit (polyethylene C₂H₄: 28.05 g/mol)")),
  p(r"Chains come in many lengths, so molecular weight is an average. Weighting each size class by its <b>number fraction</b> \(x_i\) or its <b>weight fraction</b> \(w_i\):"),
  eq(r"\bar M_n = \sum x_iM_i,\qquad \bar M_w = \sum w_iM_i"),
  p(r"\(\bar M_w \ge \bar M_n\); longer chains raise melting point, strength and viscosity."),
  F("chains", "Linear, branched, crosslinked and network polymers.", 520),
  p(r"Molecular structure: <b>linear</b>, <b>branched</b>, <b>crosslinked</b> or <b>network</b>. Side groups can be arranged regularly (isotactic, "
    r"syndiotactic) or at random (atactic); regular chains can crystallize.")),
ex("polyethylene chains", r"\(\bar M_n = 250\,000\) g/mol.", [r"DP &= \frac{250\,000}{28.05} = 8910"], r"about 8910 repeat units per chain."),
sec("6. Crystallinity and thermal behaviour",
  p(r"Polymers are partly crystalline at best: ordered regions of folded chains in an amorphous matrix. Since crystalline regions are denser, the "
    r"crystallinity follows from the specimen density:"),
  eq(r"\%\text{cryst} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)}\times100"),
  where((r"\rho_s", "density of the specimen"), (r"\rho_c, \rho_a", "densities of fully crystalline and fully amorphous polymer")),
  p(r"Higher crystallinity means higher density, stiffness, strength and heat resistance. Amorphous regions change from glassy to rubbery at the "
    r"<b>glass transition temperature</b> \(T_g\); crystals melt at \(T_m\) (\(T_g \approx 0.5\)–\(0.8\,T_m\))."),
  p(r"<b>Thermoplastics</b> (PE, PP, PVC, PS, nylon) soften when heated and can be remelted. <b>Thermosets</b> (epoxy, phenolics) crosslink into a network "
    r"that does not soften. <b>Elastomers</b> are lightly crosslinked (vulcanized with sulfur) and stretch elastically to several hundred percent. Additives: "
    r"fillers, plasticizers (lower \(T_g\)), stabilizers, colorants, flame retardants.")),
ex("crystallinity", r"Polyethylene: \(\rho_c = 0.998\), \(\rho_a = 0.870\), specimen 0.925 g/cm³.", [r"\%\text{cryst} &= \frac{0.998(0.925 - 0.870)}{0.925(0.998 - 0.870)}\times100 = 46.4\%"], r"46.4 %."),
sec("7. Polymer processing",
  p(r"Thermoplastics are shaped by injection molding, extrusion, blow molding, thermoforming and film blowing; thermosets by compression and transfer "
    r"molding. Fibers are spun; foams use blowing agents.")),
sec("8. Composites",
  p(r"A composite combines two or more phases — a continuous <b>matrix</b> and a dispersed reinforcement — to get properties neither has alone. Types: "
    r"<b>particle-reinforced</b> (concrete, cermets, carbon black in rubber), <b>fiber-reinforced</b> (glass, carbon or aramid fibers in polymer) and "
    r"<b>structural</b> (laminates, plywood, sandwich panels). The matrix binds and protects the fibers and transfers load to them."),
  p(r"For continuous aligned fibers loaded along their length, both phases stretch equally (isostrain), and the modulus is the volume-weighted average — "
    r"the <b>rule of mixtures</b>:"),
  eq(r"E_{cl} = E_mV_m + E_fV_f"),
  p(r"Loaded across the fibers, both phases carry the same stress (isostress), and the modulus is much lower:"),
  eq(r"E_{ct} = \frac{E_mE_f}{V_mE_f + V_fE_m}"),
  p(r"Under isostrain each phase carries load in proportion to its stiffness times its volume fraction:"),
  eq(r"\frac{F_f}{F_m} = \frac{E_fV_f}{E_mV_m}"),
  F("composite", "Isostrain (load along the fibers) gives an upper bound; isostress (across the fibers) a lower bound.", 420),
  p(r"Load passes from the matrix to a fiber by shear along its surface. A fiber must be long enough to reach its full strength — longer than the "
    r"<b>critical length</b>:"),
  eq(r"l_c = \frac{\sigma_f^*d}{2\tau_c}"),
  where((r"\sigma_f^*", "fiber tensile strength"), ("d", "fiber diameter"), (r"\tau_c", "fiber–matrix bond (or matrix shear yield) strength")),
  p(r"Fibers longer than about \(15l_c\) behave as continuous. Composites are light; their density is also a rule of mixtures:"),
  eq(r"\rho_c = \rho_mV_m + \rho_fV_f")),
ex("glass–polyester composite", r"\(E_f = 72.5\) GPa, \(E_m = 2.4\) GPa, \(V_f = 0.40\).",
   [r"E_{cl} &= 2.4(0.6) + 72.5(0.4) = 30.4\ \mathrm{GPa}", r"E_{ct} &= \frac{(2.4)(72.5)}{0.6(72.5) + 0.4(2.4)} = 3.91\ \mathrm{GPa}", r"\frac{F_f}{F_m} &= \frac{72.5(0.4)}{2.4(0.6)} = 20.1"],
   r"30.4 GPa along, 3.9 GPa across; the fibers carry 95 % of the load."),
tip("Key ideas", r"Radius ratio sets the CN; rock salt \(a = 2(r_C + r_A)\).", "Ceramics are tested in bending; porosity lowers E and strength.", r"\(DP = \bar M_n/m\).",
    "Thermoplastic softens; thermoset doesn't.", r"Rule of mixtures along fibers; isostress across.", r"Fibers longer than \(l_c\) reinforce fully."),
trap(r"Forgetting \(n' = 4\) formula units in rock salt.", "Using the isostrain formula for transverse loading.", r"Mixing µm and mm in \(l_c\).", r"Swapping \(\rho_s\) and \(\rho_c\) in the crystallinity formula."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"For an electronics engineer, the functional properties are the point: conductors, semiconductors and insulators; dielectrics for capacitors; magnetic "
  r"cores and permanent magnets; optical fibers, LEDs and lasers; and the heat that every circuit must get rid of."),
sec("1. Electrical conduction",
  p(r"A material's resistance depends on its shape; its <b>resistivity</b> ρ (Ω·m) does not. The reciprocal of resistivity is the <b>conductivity</b> σ:"),
  eq(r"R = \frac{\rho l}{A},\qquad \sigma = \frac1\rho"),
  where(("l", "length"), ("A", "cross-sectional area")),
  p(r"In terms of fields, Ohm's law says the current density is proportional to the electric field \(\mathcal E\):"),
  eq(r"J = \sigma\mathcal E"),
  p(r"Conductivity spans more than 27 orders of magnitude: metals about \(10^7\), semiconductors \(10^{-6}\)–\(10^4\), insulators \(10^{-10}\)–\(10^{-20}\) (Ω·m)⁻¹. "
    r"Microscopically, it is the number of carriers times their charge times how easily they move:"),
  eq(r"\sigma = n|e|\mu_e"),
  where(("n", "free electrons per m³"), ("|e|", r"\(1.602\times10^{-19}\) C"), (r"\mu_e", "electron mobility (m²/V·s): drift velocity per unit field"))),
sec("2. Energy bands",
  p(r"In a solid the electron energy levels merge into bands. Only electrons that can move into empty states just above the highest filled level (the "
    r"Fermi energy) conduct. In <b>metals</b> the top band is partly filled or overlaps an empty one, so conduction is easy. In <b>semiconductors</b> and "
    r"<b>insulators</b> a filled valence band is separated from an empty conduction band by a gap \(E_g\): under about 2 eV a semiconductor (Si 1.11 eV), "
    r"over that an insulator."),
  F("bands", "Band structures of a metal, a semiconductor and an insulator.", 520)),
sec("3. Metals",
  p(r"Resistivity in a metal comes from anything that scatters electrons: thermal vibrations, impurities and deformation. The contributions add — "
    r"<b>Matthiessen's rule</b> — and the thermal part rises linearly with temperature:"),
  eq(r"\rho_{total} = \rho_t + \rho_i + \rho_d,\qquad \rho_t = \rho_0 + aT"),
  p(r"So alloying and cold work raise resistivity; high-conductivity wire is pure, annealed copper. Nichrome is chosen for heaters because its resistivity is high.")),
ex("copper wire", r"A 10 m copper wire (\(\rho = 1.68\times10^{-8}\) Ω·m) of 1.0 mm diameter.",
   [r"A &= \frac{\pi(1.0\times10^{-3})^2}{4} = 7.85\times10^{-7}\ \mathrm{m^2}", r"R &= \frac{(1.68\times10^{-8})(10)}{7.85\times10^{-7}} = 0.214\ \Omega"], r"0.214 Ω."),
sec("4. Semiconductors",
  p(r"In an <b>intrinsic</b> (pure) semiconductor every electron excited into the conduction band leaves a hole behind, so \(n = p = n_i\), and both carry current:"),
  eq(r"\sigma = n_i|e|(\mu_e + \mu_h)"),
  p(r"\(n_i\) rises steeply with temperature, so a semiconductor's conductivity rises as it warms — the opposite of a metal. <b>Extrinsic</b> semiconductors are "
    r"doped. A donor (P, As in Si) adds a level just below the conduction band and gives up its electron: n-type. An acceptor (B, Al) adds a level just above "
    r"the valence band and creates holes: p-type. When the dopant concentration far exceeds \(n_i\), the majority carriers dominate:"),
  eq(r"\sigma \approx N_d|e|\mu_e,\qquad p\text{-type } \sigma \approx N_a|e|\mu_h"),
  p(r"Over a wide temperature range (the extrinsic region) the carrier concentration stays near the dopant level, which is what makes devices stable."),
  p(r"The <b>Hall effect</b> measures the carriers directly. A current \(I_x\) in a magnetic field \(B_z\) pushes carriers sideways, building a voltage across "
    r"the specimen of thickness d. The Hall coefficient's sign gives the carrier type and its size the concentration:"),
  eq(r"R_H = \frac{1}{n|e|},\qquad V_H = \frac{R_HI_xB_z}{d}"),
  p(r"Devices: the p–n junction conducts in forward bias and blocks in reverse (rectifier); the BJT and MOSFET amplify and switch; integrated circuits put "
    r"billions of them on one chip.")),
ex("silicon conductivity", r"Intrinsic Si: \(n_i = 1\times10^{16}\) m⁻³, \(\mu_e = 0.14\), \(\mu_h = 0.05\) m²/V·s; then doped with \(10^{22}\) m⁻³ phosphorus.",
   [r"\sigma_{int} &= (10^{16})(1.602\times10^{-19})(0.19) = 3.0\times10^{-4}\ (\Omega\cdot\mathrm m)^{-1}", r"\sigma_{ext} &\approx (10^{22})(1.602\times10^{-19})(0.14) = 224\ (\Omega\cdot\mathrm m)^{-1}"],
   r"doping at 1 part in 5 million raises σ by a factor of about 750 000."),
sec("5. Dielectrics",
  p(r"A <b>dielectric</b> is an insulator that polarizes in a field. Placed between capacitor plates, it raises the capacitance by its relative permittivity (dielectric constant):"),
  eq(r"C = \frac{\varepsilon_r\varepsilon_0A}{l}"),
  where((r"\varepsilon_0", r"\(8.85\times10^{-12}\) F/m"), (r"\varepsilon_r", "relative permittivity (air 1, polymers 2–4, glass 5–10, BaTiO₃ ≈ 1000s)"), ("A, l", "plate area and separation")),
  p(r"The field shifts charges inside the dielectric — electronic, ionic and orientation polarization. The dipole moment per unit volume is the <b>polarization</b>:"),
  eq(r"P = \varepsilon_0(\varepsilon_r - 1)\mathcal E,\qquad D = \varepsilon_0\mathcal E + P"),
  where(("D", "dielectric displacement (C/m²)"), (r"\mathcal E", "field, V/l")),
  p(r"<b>Ferroelectrics</b> (BaTiO₃) have spontaneous polarization below their Curie temperature. <b>Piezoelectrics</b> (quartz, PZT) convert stress to voltage and "
    r"back — sensors, buzzers, crystal oscillators.")),
sec("6. Magnetism",
  p(r"A coil of N turns and length l carrying current I produces a <b>magnetic field strength</b>:"),
  eq(r"H = \frac{NI}{l}"),
  p(r"The resulting <b>flux density</b> depends on the material's permeability, or equivalently on the magnetization M it adds to the field:"),
  eq(r"B = \mu H = \mu_0(H + M),\qquad \mu_r = \frac{\mu}{\mu_0}"),
  where((r"\mu_0", r"\(4\pi\times10^{-7}\) H/m"), ("M", "magnetic moment per unit volume (A/m)")),
  p(r"The magnetization is proportional to the field through the <b>susceptibility</b>:"),
  eq(r"M = \chi_mH,\qquad \chi_m = \mu_r - 1"),
  tbl(["Type", r"\(\chi_m\)", "Origin", "Examples"], ["Diamagnetic", r"\(\approx -10^{-5}\)", "induced orbital moments oppose H", "Cu, Ag, Au, Al₂O₃"],
      ["Paramagnetic", r"\(10^{-5}\)–\(10^{-2}\)", "permanent moments, randomly oriented, weakly aligned", "Al, Cr, Ti"],
      ["Ferromagnetic", "up to \\(10^6\\)", "moments aligned in domains", "Fe, Co, Ni, Gd"], ["Ferrimagnetic", "large", "antiparallel sublattices that don't cancel", "Fe₃O₄, ferrites"],
      ["Antiferromagnetic", "small", "antiparallel moments that cancel", "MnO"]),
  p(r"When all atomic moments align, the magnetization reaches its <b>saturation</b> value — moments per atom × Bohr magneton × atoms per volume:"),
  eq(r"M_s = n_B\mu_BN,\qquad N = \frac{\rho N_A}{A}"),
  where((r"\mu_B", r"Bohr magneton, \(9.27\times10^{-24}\) A·m²"), (r"n_B", "Bohr magnetons per atom (Fe 2.22, Co 1.72, Ni 0.60)")),
  p(r"Above the <b>Curie temperature</b> (Fe 768 °C) thermal agitation destroys the alignment and the material becomes paramagnetic."),
  F("hysteresis", "Hysteresis loops: a soft magnet (narrow) and a hard magnet (wide). B_r = remanence, H_c = coercivity.", 420),
  p(r"Magnetizing a ferromagnet traces a <b>hysteresis loop</b>. <b>Soft</b> magnets (Fe–Si, ferrites) have narrow loops — low coercivity, low energy loss — for "
    r"transformer and motor cores. <b>Hard</b> magnets (Nd–Fe–B, Sm–Co, alnico) have high remanence and coercivity for permanent magnets. Magnetic storage "
    r"uses fine hard-magnet particles or thin films. Superconductors lose all resistance below a critical temperature and expel magnetic fields.")),
ex("saturation magnetization of nickel", r"\(\rho = 8.90\) g/cm³, \(A = 58.69\) g/mol, 0.60 μ_B per atom.",
   [r"N &= \frac{(8.90\times10^6)(6.022\times10^{23})}{58.69} = 9.13\times10^{28}\ \mathrm{m^{-3}}", r"M_s &= 0.60(9.27\times10^{-24})(9.13\times10^{28}) = 5.1\times10^5\ \mathrm{A/m}"],
   r"\(5.1\times10^5\) A/m."),
sec("7. Optical properties",
  p(r"Light is electromagnetic radiation; its energy comes in photons:"),
  eq(r"E = h\nu = \frac{hc}{\lambda},\qquad \lambda(\mathrm{nm}) = \frac{1240}{E(\mathrm{eV})}"),
  p(r"Visible light runs from 400 nm (3.1 eV) to 700 nm (1.8 eV). A photon is absorbed when it can lift an electron into an empty state. Metals absorb all "
    r"visible light and are opaque (and shiny, because they re-emit it). A semiconductor absorbs photons with \(h\nu \ge E_g\): Si (1.1 eV) is opaque; CdS "
    r"(2.4 eV) absorbs blue and looks yellow-orange; an insulator with \(E_g \gt 3.1\) eV is transparent (diamond, glass)."),
  p(r"Light slows down in a material, by the index of refraction \(n = c/v\approx\sqrt{\varepsilon_r}\). At a surface part of the light is reflected; at normal incidence:"),
  eq(r"R = \left(\frac{n - 1}{n + 1}\right)^2"),
  p(r"Light crossing a plate is reflected at both faces and absorbed inside, so the transmitted intensity is"),
  eq(r"I_T = I_0(1 - R)^2e^{-\beta l}"),
  where((r"\beta", "absorption coefficient (per mm)"), ("l", "thickness")),
  p(r"Applications: <b>luminescence</b> and LEDs (photon energy ≈ band gap), photoconductors and solar cells, <b>lasers</b> (stimulated emission, coherent light), and "
    r"<b>optical fibers</b>, where a core of higher index than its cladding traps light by total internal reflection.")),
ex("reflection and absorption", r"Soda-lime glass, \(n = 1.51\); a 10 mm plate with \(\beta = 0.08\) mm⁻¹ (taking n = 1.5).",
   [r"R &= \left(\frac{0.51}{2.51}\right)^2 = 0.041", r"\frac{I_T}{I_0} &= (1 - 0.04)^2e^{-0.08(10)} = 0.41"], r"4.1 % is reflected at each face; 41 % gets through."),
sec("8. Thermal properties",
  p(r"<b>Heat capacity</b> is the energy to raise a material's temperature by one degree; per unit mass it is the specific heat. Most of it goes into lattice "
    r"vibrations (phonons). Atoms vibrate about asymmetric energy wells, so their mean spacing grows with temperature — <b>thermal expansion</b>:"),
  eq(r"\frac{\Delta l}{l_0} = \alpha_l\Delta T,\qquad \alpha_v \approx 3\alpha_l"),
  where((r"\alpha_l", r"linear coefficient (Al \(23.6\times10^{-6}\), steel \(12\times10^{-6}\), fused silica \(0.4\times10^{-6}\) per °C)")),
  p(r"Strong bonds (deep, symmetric wells) expand little: ceramics less than metals, polymers most. If a part is held so it cannot expand or contract, the "
    r"temperature change produces <b>thermal stress</b>:"),
  eq(r"\sigma = E\alpha_l(T_0 - T_f)"),
  p(r"Heating (\(T_f \gt T_0\)) gives a negative (compressive) stress; cooling gives tension. Heat flows down a temperature gradient — <b>Fourier's law</b>:"),
  eq(r"q = -k\frac{dT}{dx}"),
  where(("q", "heat flux (W/m²)"), ("k", "thermal conductivity (W/m·K): Cu 398, steel 52, glass 1.7, polymers ≈ 0.2")),
  p(r"Metals conduct heat mainly by free electrons, ceramics and polymers by phonons. <b>Thermal shock</b> — cracking from sudden temperature change — threatens "
    r"brittle materials with high expansion and low conductivity; fused silica and Pyrex resist it because they barely expand."),
  F("expansion", "Thermal expansion comes from the asymmetry of the bonding-energy well.", 380)),
ex("constrained brass rod", r"Brass, \(E = 100\) GPa, \(\alpha_l = 20\times10^{-6}\) /°C, heated from 20 °C to 100 °C between rigid walls.",
   [r"\sigma &= (100\times10^3)(20\times10^{-6})(20 - 100) = -160\ \mathrm{MPa}"], r"160 MPa compressive."),
tip("Key ideas", r"\(\sigma = n|e|\mu\); intrinsic adds holes: \(n_i|e|(\mu_e + \mu_h)\).", "Metals: ρ rises with T; semiconductors: σ rises with T.", r"\(C = \varepsilon_r\varepsilon_0A/l\).",
    r"\(B = \mu_0(H + M)\), \(M = \chi_mH\); soft vs hard magnets.", r"Transparent if \(E_g \gt 3.1\) eV; \(R = [(n - 1)/(n + 1)]^2\).", r"\(\sigma = E\alpha_l(T_0 - T_f)\)."),
trap(r"Using the diameter in place of the area in \(R = \rho l/A\).", "Counting only electrons in an intrinsic semiconductor.", r"Mixing \(\chi_m\) and \(\mu_r\) (\(\chi_m = \mu_r - 1\)).",
     "Getting the sign of thermal stress wrong."),
)

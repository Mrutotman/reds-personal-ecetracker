r"""Chemistry for Engineers (CHEM 015) — full lesson text, one entry per module.
Every formula on a module's formula sheet is explained here, in the same notation."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson, FIGS

L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Chemistry describes what materials are made of and how they change. For an engineer this is the basis of materials selection, "
  r"corrosion, batteries, fuels and semiconductor processing. This module sets up the vocabulary: matter and its changes, the structure "
  r"of the atom, and the periodic table that organises the elements."),
sec("1. Matter and its changes",
  p(r"<b>Matter</b> is anything with mass that occupies space. A <b>pure substance</b> has a fixed composition — an <b>element</b> (one kind of atom, Cu) "
    r"or a <b>compound</b> (elements combined in a fixed ratio, H₂O). A <b>mixture</b> has variable composition: <b>homogeneous</b> (a solution, air, brass) "
    r"or <b>heterogeneous</b> (sand in water, concrete)."),
  p(r"A <b>physical change</b> alters form but not identity (melting, dissolving, cutting). A <b>chemical change</b> produces new substances "
    r"(rusting, burning). <b>Intensive</b> properties do not depend on the amount (density, melting point, colour); <b>extensive</b> ones do (mass, volume). "
    r"Density is the most-used intensive property:"),
  eq(r"\rho = \frac mV"),
  where((r"\rho", "density (g/cm³ or kg/m³; 1 g/cm³ = 1000 kg/m³)"), ("m", "mass"), ("V", "volume"))),
sec("2. Atomic structure",
  p(r"An atom has a tiny nucleus of protons (charge +1) and neutrons (no charge), surrounded by electrons (charge −1). The <b>atomic number</b> \(Z\) "
    r"is the number of protons and identifies the element. The <b>mass number</b> counts protons plus neutrons:"),
  eq(r"A = Z + N"),
  where(("A", "mass number (written as a superscript, ¹²C)"), ("Z", "number of protons"), ("N", "number of neutrons")),
  p(r"A neutral atom has \(Z\) electrons; an ion with charge \(+q\) has \(Z - q\) electrons. <b>Isotopes</b> have the same \(Z\) but different \(N\). "
    r"The atomic mass on the periodic table is the abundance-weighted average of the isotopes:"),
  eq(r"\bar m = \sum f_i\,m_i"),
  where(("f_i", "fractional abundance of isotope \\(i\\) (percent ÷ 100; the \\(f_i\\) add to 1)"), ("m_i", "mass of isotope \\(i\\) (u)"))),
FIGS,
sec("3. Electron configuration",
  p(r"Electrons occupy shells \(n = 1, 2, 3, \dots\), each split into subshells s, p, d, f holding 2, 6, 10 and 14 electrons. A shell can hold at most"),
  eq(r"2n^2 \text{ electrons}:\quad 2,\ 8,\ 18,\ 32,\ \dots"),
  p(r"Subshells fill in order of increasing energy (the Aufbau order): 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p. Hund's rule spreads electrons "
    r"singly across equal-energy orbitals before pairing; the Pauli principle allows two electrons per orbital with opposite spins. "
    r"Example: Fe (\(Z = 26\)) is \(1s^22s^22p^63s^23p^64s^23d^6\), or [Ar] \(4s^23d^6\).")),
sec("4. Periodic trends",
  tbl(["Property", "Across a period (→)", "Down a group (↓)"],
      ["Atomic radius", "decreases (more protons pull harder)", "increases (more shells)"],
      ["Ionization energy", "increases", "decreases"],
      ["Electronegativity", "increases (F is highest, 4.0)", "decreases"],
      ["Metallic character", "decreases", "increases"]),
  p(r"Group 1 metals lose one electron easily; group 17 halogens gain one. The valence electrons (outer shell) decide bonding.")),
tip("Key ideas", "\\(A = Z + N\\); \\(Z\\) identifies the element.", "Average mass is abundance-weighted.", "Shell capacity \\(2n^2\\); fill by the Aufbau order."),
trap("Using percent abundances without dividing by 100.", "Filling 3d before 4s — 4s fills first (and empties first in ions)."),
ex("average atomic mass", r"Chlorine is 75.77% ³⁵Cl (34.969 u) and 24.23% ³⁷Cl (36.966 u). Find its atomic mass.",
   [r"\bar m &= 0.7577(34.969) + 0.2423(36.966)", r"&= 26.496 + 8.957 = 35.45\ \mathrm u"], r"35.45 u."),
ex("particles in an ion", r"How many protons, neutrons and electrons are in \(^{56}\mathrm{Fe}^{3+}\)?",
   [r"Z = 26,\quad N &= A - Z = 56 - 26 = 30", r"e^- &= 26 - 3 = 23"], r"26 protons, 30 neutrons, 23 electrons."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"Atoms bond to reach a more stable electron arrangement. Which kind of bond forms — and how molecules then attract each other — "
  r"explains melting points, conductivity, solubility and hardness."),
sec("1. Types of bonds",
  p(r"<b>Electronegativity</b> (EN) is an atom's pull on shared electrons. The difference \(\Delta EN\) between two bonded atoms classifies the bond:"),
  tbl(["\\(\\Delta EN\\)", "Bond", "Example"],
      [r"\(0\) to \(0.4\)", "nonpolar covalent", "H–H, C–H"],
      [r"\(0.4\) to \(1.7\)", "polar covalent", "O–H (1.4)"],
      [r"\(> 1.7\)", "ionic", "Na–Cl (2.1)"]),
  eq(r"\Delta EN > 1.7 \;\Rightarrow\; \text{ionic}"),
  p(r"<b>Ionic</b> solids are hard, brittle, high-melting and conduct only when molten or dissolved. <b>Covalent</b> molecules share electron pairs. "
    r"<b>Metallic</b> bonding is a lattice of cations in a 'sea' of mobile electrons — hence conductivity, ductility and lustre.")),
sec("2. Lewis structures and formal charge",
  p(r"Draw the skeleton, count valence electrons, place bonding pairs, complete octets (duet for H). When several structures are possible, "
    r"the best one keeps formal charges near zero:"),
  eq(r"FC = V - N - \tfrac B2"),
  where(("V", "valence electrons of the free atom"), ("N", "nonbonding (lone-pair) electrons on the atom"), ("B", "bonding electrons shared by the atom")),
  p(r"The formal charges in a molecule add to its overall charge. A negative formal charge belongs on the more electronegative atom.")),
FIGS,
sec("3. Molecular shape and polarity",
  p(r"VSEPR: electron domains (bonds and lone pairs) around the central atom spread out as far as possible."),
  tbl(["Domains", "Lone pairs", "Shape", "Angle", "Example"],
      ["2", "0", "linear", "180°", "CO₂"], ["3", "0", "trigonal planar", "120°", "BF₃"], ["4", "0", "tetrahedral", "109.5°", "CH₄"],
      ["4", "1", "trigonal pyramidal", "≈107°", "NH₃"], ["4", "2", "bent", "≈104.5°", "H₂O"]),
  p(r"A molecule is polar when its bond dipoles do not cancel. The size of a dipole is"),
  eq(r"\mu = qd"),
  where((r"\mu", "dipole moment (C·m; 1 debye = 3.336 × 10⁻³⁰ C·m)"), ("q", "separated charge"), ("d", "separation distance")),
  p(r"CO₂ has polar bonds but is nonpolar (linear, dipoles cancel); H₂O is bent and polar.")),
sec("4. Bond order",
  p(r"Molecular-orbital theory counts electrons in bonding and antibonding orbitals:"),
  eq(r"\text{bond order} = \tfrac12\left(n_b - n_a\right)"),
  p(r"Higher bond order means a shorter, stronger bond. O₂ has bond order 2, N₂ has 3, and He₂ has 0 (it does not exist).")),
sec("5. Intermolecular forces",
  p(r"From weakest to strongest: London dispersion (all molecules; grows with size), dipole–dipole (polar molecules), hydrogen bonding "
    r"(H bonded to N, O or F). Stronger forces mean higher boiling point and viscosity, lower vapour pressure. Water's high boiling point is "
    r"due to hydrogen bonding.")),
tip("Key ideas", "\\(\\Delta EN > 1.7\\) ionic; 0.4–1.7 polar covalent.", "Best Lewis structure: formal charges closest to zero.",
    "Shape decides polarity; bond order decides strength."),
trap("Calling CO₂ or CCl₄ polar because their bonds are polar.", "Counting a double bond as 2 bonding electrons instead of 4 in \\(B\\)."),
ex("formal charge", r"Find the formal charges in CO₂ (O=C=O).",
   [r"\text{C: } FC &= 4 - 0 - \tfrac82 = 0", r"\text{each O: } FC &= 6 - 4 - \tfrac42 = 0"], r"all zero — the preferred structure."),
ex("bond order", r"N₂ has 10 bonding and 4 antibonding valence electrons. Find its bond order.", [r"\tfrac12(10 - 4) &= 3"], r"3 — a triple bond."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"Stoichiometry is the bookkeeping of chemistry: how much of each substance reacts and is produced. The mole links the mass you can weigh "
  r"to the number of particles that react. Gas laws extend the bookkeeping to gases measured by volume and pressure."),
sec("1. The mole",
  p(r"One mole is \(6.022\times10^{23}\) particles (Avogadro's number \(N_A\)). The molar mass \(M\) (g/mol) is the sum of the atomic masses in the formula. Then"),
  eq(r"n = \frac mM,\qquad \text{particles} = nN_A"),
  where(("n", "amount (mol)"), ("m", "mass (g)"), ("M", "molar mass (g/mol)")),
  p(r"Percent composition by mass: mass of the element in one mole ÷ molar mass × 100. An empirical formula is found by converting percentages to moles "
    r"and dividing by the smallest.")),
sec("2. Reaction stoichiometry",
  ol(r"Balance the equation.", r"Convert given masses to moles.",
     r"Find the <b>limiting reactant</b>: the one that would make the least product.",
     r"Use the mole ratio to get moles of product, then convert to grams."),
  p(r"Percent yield = actual ÷ theoretical × 100.")),
FIGS,
sec("3. Gas laws",
  p(r"An ideal gas obeys"),
  eq(r"PV = nRT"),
  where(("P", "pressure (atm or Pa)"), ("V", "volume (L or m³)"), ("T", "absolute temperature (K)"),
        ("R", "0.08206 L·atm/(mol·K) = 8.314 J/(mol·K)")),
  p(r"At STP (0 °C, 1 atm) one mole occupies 22.4 L. For a fixed amount of gas changing state, \(nR\) cancels and"),
  eq(r"\frac{P_1V_1}{T_1} = \frac{P_2V_2}{T_2}"),
  p(r"which contains Boyle's (\(T\) constant), Charles's (\(P\) constant) and Gay-Lussac's (\(V\) constant) laws. Lighter gases move faster — Graham's law:"),
  eq(r"\frac{r_1}{r_2} = \sqrt{\frac{M_2}{M_1}}")),
sec("4. Solutions",
  p(r"Molarity is moles of solute per litre of solution. Diluting adds solvent but not solute, so the moles stay the same:"),
  eq(r"M = \frac{n}{V},\qquad M_1V_1 = M_2V_2")),
tip("Key ideas", "Everything goes through moles: \\(n = m/M\\).", "Limiting reactant decides the yield.", "Gas laws need kelvin."),
trap("Using °C in \\(PV = nRT\\).", "Mixing R values: 0.08206 with L and atm, 8.314 with m³ and Pa."),
ex("limiting reactant", r"10.0 g H₂ reacts with 64.0 g O₂ (2H₂ + O₂ → 2H₂O). How much water forms?",
   [r"n_{H_2} &= \frac{10.0}{2.016} = 4.96\ \mathrm{mol},\qquad n_{O_2} = \frac{64.0}{32.0} = 2.00\ \mathrm{mol}",
    r"\text{O}_2 \text{ needs } 4.00 \text{ mol H}_2 &\;\Rightarrow\; \text{O}_2 \text{ limits}", r"m_{H_2O} &= 4.00(18.02) = 72.1\ \mathrm g"], r"72.1 g of water; O₂ is limiting."),
ex("ideal gas", r"What volume do 2.00 mol of N₂ occupy at 27 °C and 1.50 atm?",
   [r"V &= \frac{nRT}{P} = \frac{2.00(0.08206)(300)}{1.50} = 32.8\ \mathrm L"], r"32.8 L."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Every reaction absorbs or releases energy. Thermochemistry measures that energy, which is how fuels, explosives, cooling systems "
  r"and batteries are rated."),
sec("1. Enthalpy",
  p(r"The heat exchanged at constant pressure is the enthalpy change \(\Delta H\). <b>Exothermic</b> reactions release heat (\(\Delta H < 0\)); "
    r"<b>endothermic</b> ones absorb it (\(\Delta H > 0\)). \(\Delta H\) scales with the amount: doubling the equation doubles \(\Delta H\); "
    r"reversing it changes the sign.")),
sec("2. Calorimetry",
  p(r"The heat absorbed or released by a substance changing temperature is"),
  eq(r"q = mc\,\Delta T"),
  where(("c", "specific heat (water: 4.184 J/g·°C)"), (r"\Delta T", "final − initial temperature")),
  p(r"In a <b>coffee-cup calorimeter</b> (constant pressure) the heat of reaction equals minus the heat gained by the water: \(q_{rxn} = -m_wc_w\Delta T\). "
    r"A <b>bomb calorimeter</b> (constant volume) is calibrated as a whole, with heat capacity \(C_{cal}\) in kJ/°C:"),
  eq(r"q = C_{cal}\,\Delta T")),
FIGS,
sec("3. Hess's law and heats of formation",
  p(r"\(\Delta H\) depends only on the start and end states, so equations can be added like algebra and their \(\Delta H\) values added too (Hess's law). "
    r"The standard heat of formation \(\Delta H_f^\circ\) is the enthalpy to form one mole of a compound from its elements; elements in their standard state have \(\Delta H_f^\circ = 0\). Then"),
  eq(r"\Delta H^\circ = \sum\Delta H_f^\circ(\text{products}) - \sum\Delta H_f^\circ(\text{reactants})"),
  p(r"Multiply each \(\Delta H_f^\circ\) by its coefficient in the balanced equation.")),
sec("4. Fuels",
  p(r"A fuel is rated by its <b>heating value</b> \(HV\) — energy released per unit mass. The energy from burning a mass \(m\) is"),
  eq(r"E = m\cdot HV"),
  p(r"The higher heating value (HHV) counts the heat from condensing the water vapour produced; the lower heating value (LHV) does not. "
    r"Typical HHVs: hydrogen 142 MJ/kg, methane 55, gasoline 47, coal 24–35, wood 15–20 MJ/kg.")),
tip("Key ideas", "\\(q = mc\\Delta T\\); bomb: \\(q = C_{cal}\\Delta T\\).", "Products minus reactants, times coefficients.", "Fuel energy = mass × heating value."),
trap("Forgetting that elements have \\(\\Delta H_f^\\circ = 0\\).", "Sign of \\(q_{rxn}\\): if the water warms, the reaction released heat (negative)."),
ex("heat of reaction", r"Find \(\Delta H^\circ\) for CH₄ + 2O₂ → CO₂ + 2H₂O(l). \(\Delta H_f^\circ\): CH₄ −74.8, CO₂ −393.5, H₂O(l) −285.8 kJ/mol.",
   [r"\Delta H^\circ &= [-393.5 + 2(-285.8)] - [-74.8 + 0]", r"&= -965.1 + 74.8 = -890.3\ \mathrm{kJ}"], r"−890 kJ per mole of methane."),
ex("bomb calorimeter", r"Burning 1.00 g of a fuel raises a calorimeter (\(C_{cal} = 10.0\) kJ/°C) by 4.50 °C. Find its heating value.",
   [r"q &= 10.0(4.50) = 45.0\ \mathrm{kJ}\ \text{per gram}"], r"45.0 kJ/g = 45 MJ/kg."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"Electrochemistry links chemical reactions to electric current. It explains how batteries and fuel cells deliver energy, how "
  r"electroplating and refining use it, and why metals corrode."),
sec("1. Oxidation and reduction",
  p(r"<b>Oxidation</b> is loss of electrons (the oxidation number rises); <b>reduction</b> is gain (it falls) — 'OIL RIG'. "
    r"Oxidation numbers: elements 0; monatomic ions equal their charge; O is −2 (−1 in peroxides); H is +1 (−1 in metal hydrides); the sum equals the charge.")),
sec("2. Galvanic cells and cell potential",
  p(r"In a galvanic (voltaic) cell a spontaneous redox reaction drives electrons through an external wire. Oxidation happens at the <b>anode</b> (−), "
    r"reduction at the <b>cathode</b> (+). Using standard reduction potentials from the table,"),
  eq(r"E^\circ_{cell} = E^\circ_{cat} - E^\circ_{an}"),
  p(r"A positive \(E^\circ_{cell}\) means the reaction is spontaneous. Do not multiply \(E^\circ\) by coefficients — it is an intensive property. "
    r"The cell potential is tied to the free-energy change:"),
  eq(r"\Delta G^\circ = -nFE^\circ"),
  where(("n", "moles of electrons transferred"), ("F", "Faraday constant, 96 485 C/mol"))),
FIGS,
sec("3. Concentration: the Nernst equation",
  eq(r"E = E^\circ - \frac{0.0592}{n}\log Q\quad(25^\circ\mathrm C)"),
  p(r"\(Q\) is the reaction quotient (products over reactants, with concentrations). As the cell runs \(Q\) rises and \(E\) falls; at equilibrium \(E = 0\) — a dead battery.")),
sec("4. Electrolysis and Faraday's law",
  p(r"An external source drives a non-spontaneous reaction. The charge passed is \(It\), and each mole of metal needs \(n\) moles of electrons:"),
  eq(r"m = \frac{ItM}{nF}"),
  where(("I", "current (A)"), ("t", "time (s)"), ("M", "molar mass (g/mol)"), ("n", "electrons per ion (Cu²⁺: 2)"))),
sec("5. Batteries and corrosion",
  p(r"Primary cells (alkaline Zn–MnO₂) are not rechargeable; secondary cells (lead–acid 2.0 V per cell, Li-ion ≈3.7 V) are. "
    r"Corrosion is unwanted oxidation: iron rusts where water and oxygen meet. Protection: coatings, galvanizing (zinc corrodes first), "
    r"<b>sacrificial anodes</b> (Mg or Zn bolted to the steel), and <b>impressed-current</b> cathodic protection.")),
tip("Key ideas", "Anode oxidation, cathode reduction.", "\\(E^\\circ_{cell} = E^\\circ_{cat} - E^\\circ_{an}\\); positive ⇒ spontaneous.", "Faraday: mass ∝ charge \\(It\\)."),
trap("Multiplying \\(E^\\circ\\) by stoichiometric coefficients.", "Using minutes or hours for \\(t\\) in Faraday's law."),
ex("cell potential", r"Zn | Zn²⁺ ‖ Cu²⁺ | Cu: \(E^\circ_{Cu} = +0.34\) V, \(E^\circ_{Zn} = -0.76\) V. Find \(E^\circ_{cell}\) and \(\Delta G^\circ\).",
   [r"E^\circ &= 0.34 - (-0.76) = 1.10\ \mathrm V", r"\Delta G^\circ &= -2(96\,485)(1.10) = -212\ \mathrm{kJ}"], r"1.10 V, −212 kJ."),
ex("electroplating", r"How much copper is plated by 5.00 A for 30.0 min?",
   [r"m &= \frac{(5.00)(1800)(63.55)}{2(96\,485)} = 2.96\ \mathrm g"], r"2.96 g."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"Nuclear chemistry deals with changes in the nucleus itself. These involve energies about a million times larger than chemical reactions — "
  r"the basis of nuclear power, medical imaging and radiation hazards."),
sec("1. Types of decay",
  tbl(["Decay", "Particle", "Change in \\(A\\)", "Change in \\(Z\\)"],
      ["alpha", "⁴₂He", "−4", "−2"], ["beta (β⁻)", "⁰₋₁e", "0", "+1"], ["positron (β⁺)", "⁰₊₁e", "0", "−1"],
      ["electron capture", "absorbs ⁰₋₁e", "0", "−1"], ["gamma", "photon", "0", "0"]),
  p(r"Balance a nuclear equation by making the mass numbers and the atomic numbers add up on both sides. Penetrating power: α is stopped by paper, "
    r"β by aluminium, γ needs lead or concrete.")),
sec("2. Rate of decay and half-life",
  p(r"Radioactive decay is first order: the rate is proportional to the number of nuclei left."),
  eq(r"N = N_0e^{-kt},\qquad t_{1/2} = \frac{\ln2}{k} = \frac{0.693}{k}"),
  p(r"After each half-life half of what remains decays, so after time \(t\)"),
  eq(r"\frac{N}{N_0} = \left(\tfrac12\right)^{t/t_{1/2}}"),
  p(r"Activity (decays per second) follows the same law. Carbon-14 dating (\(t_{1/2} = 5730\) yr) solves this for \(t\).")),
FIGS,
sec("3. Mass defect and binding energy",
  p(r"A nucleus weighs less than its separate protons and neutrons. The missing mass \(\Delta m\) is the binding energy, by \(E = mc^2\):"),
  eq(r"E = \Delta m\,(931.5\ \mathrm{MeV/u})"),
  p(r"Proton mass 1.007276 u, neutron 1.008665 u (use 1.007825 u for the H atom when working with atomic masses). Binding energy per nucleon "
    r"peaks near iron-56, so <b>fission</b> of heavy nuclei (U-235) and <b>fusion</b> of light ones (H isotopes) both release energy.")),
tip("Key ideas", "Balance \\(A\\) and \\(Z\\) separately.", "\\(N/N_0 = (1/2)^{t/t_{1/2}}\\).", "1 u of mass defect = 931.5 MeV."),
trap("Treating half-life as linear: after two half-lives a quarter remains, not zero.", "Using kg with 931.5 MeV/u — the factor needs u."),
ex("half-life", r"How much of a 80 mg sample of I-131 (\(t_{1/2} = 8.0\) d) is left after 24 days?",
   [r"\frac{N}{N_0} &= \left(\tfrac12\right)^{24/8} = \tfrac18", r"N &= 80/8 = 10\ \mathrm{mg}"], r"10 mg."),
ex("binding energy", r"He-4 has a mass defect of 0.0304 u. Find its binding energy.", [r"E &= 0.0304(931.5) = 28.3\ \mathrm{MeV}"], r"28.3 MeV (7.1 MeV per nucleon)."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"Engineering materials are metals, polymers, ceramics and composites. Their properties — strength, density, conductivity, corrosion "
  r"resistance — come from how their atoms are arranged and bonded."),
sec("1. Crystal structures of metals",
  p(r"Metal atoms pack in repeating unit cells. Treating atoms as touching spheres of radius \(r\) gives the cube edge \(a\):"),
  tbl(["Structure", "Atoms per cell \\(n\\)", "Edge \\(a\\)", "Packing factor", "Examples"],
      ["simple cubic (SC)", "1", r"\(2r\)", "0.52", "Po"],
      ["body-centred cubic (BCC)", "2", r"\(\dfrac{4r}{\sqrt3}\)", "0.68", "Fe (α), Cr, W"],
      ["face-centred cubic (FCC)", "4", r"\(2\sqrt2\,r\)", "0.74", "Al, Cu, Au, Ni"]),
  p(r"In BCC the atoms touch along the body diagonal (\(\sqrt3a = 4r\)); in FCC along the face diagonal (\(\sqrt2a = 4r\)). "
    r"FCC metals are typically more ductile. The theoretical density follows from the mass of the atoms in one cell divided by its volume:"),
  eq(r"\rho = \frac{nA}{a^3N_A}"),
  where(("n", "atoms per unit cell"), ("A", "atomic mass (g/mol)"), ("a", "edge length (cm, for g/cm³)"), ("N_A", "6.022 × 10²³ /mol"))),
FIGS,
sec("2. Polymers",
  p(r"Polymers are long chains of repeating units (mers). <b>Thermoplastics</b> (PE, PVC, nylon) soften on heating and can be recycled; "
    r"<b>thermosets</b> (epoxy, Bakelite) cross-link and do not; <b>elastomers</b> (rubber) stretch and recover. The chain length is measured by the degree of polymerization:"),
  eq(r"n = \frac{M_p}{M_{mer}}"),
  where(("M_p", "average molar mass of the polymer"), ("M_{mer}", "molar mass of one repeat unit (polyethylene C₂H₄: 28.05 g/mol)"))),
sec("3. Ceramics, alloys and composites",
  p(r"<b>Ceramics</b> (alumina, silicon carbide, glass) are ionic/covalent: hard, heat-resistant, electrically insulating, brittle. "
    r"<b>Alloys</b> mix metals to improve strength or corrosion resistance — steel (Fe + C), stainless (+ Cr, Ni), brass (Cu + Zn), bronze (Cu + Sn), solder. "
    r"<b>Composites</b> combine a matrix and reinforcement — fibreglass, carbon-fibre epoxy, reinforced concrete, and the FR-4 board under every PCB.")),
tip("Key ideas", "BCC: \\(a = 4r/\\sqrt3\\), 2 atoms; FCC: \\(a = 2\\sqrt2 r\\), 4 atoms.", "\\(\\rho = nA/(a^3N_A)\\).", "Degree of polymerization = chain mass ÷ mer mass."),
trap("Leaving \\(a\\) in nm or pm when density is wanted in g/cm³ (1 nm = 10⁻⁷ cm).", "Using 1 atom per cell for BCC or FCC."),
ex("density of copper", r"Copper is FCC with \(r = 0.128\) nm and \(A = 63.55\) g/mol. Find its density.",
   [r"a &= 2\sqrt2(0.128) = 0.362\ \mathrm{nm} = 3.62\times10^{-8}\ \mathrm{cm}",
    r"\rho &= \frac{4(63.55)}{(3.62\times10^{-8})^3(6.022\times10^{23})} = 8.90\ \mathrm{g/cm^3}"], r"8.90 g/cm³ (measured 8.96)."),
ex("polymer chain", r"Polyethylene has \(M_p = 280\,000\) g/mol. Find the degree of polymerization.", [r"n &= \frac{280\,000}{28.05} = 9980"], r"about 10 000 repeat units."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"Nanomaterials have at least one dimension between 1 and 100 nm. At that size a large fraction of the atoms sit on the surface, and "
  r"quantum effects appear, so colour, melting point, strength and reactivity change with size."),
sec("1. Why size matters: surface-to-volume ratio",
  p(r"Surface area grows as length squared but volume as length cubed, so small particles are mostly surface. For a sphere of radius \(r\) and a cube of edge \(L\):"),
  eq(r"\frac SV = \frac{4\pi r^2}{\tfrac43\pi r^3} = \frac3r,\qquad \frac SV = \frac{6L^2}{L^3} = \frac6L"),
  p(r"Halving the size doubles the ratio. That is why nanoparticle catalysts are so active and why gold nanoparticles melt hundreds of degrees below bulk gold.")),
sec("2. Counting particles",
  p(r"When a bulk volume is divided into identical particles, the number is"),
  eq(r"N = \frac{V_{total}}{V_{particle}}"),
  p(r"The total surface area is then \(N\) times the area of one particle — it grows as the particles shrink, even though the total volume is unchanged.")),
FIGS,
sec("3. Quantum and optical effects",
  p(r"In semiconductor <b>quantum dots</b> the band gap widens as the dot shrinks, so smaller dots emit bluer light (used in QLED displays). "
    r"Gold nanoparticles look red, not gold, because their electrons oscillate collectively at visible frequencies (surface plasmons).")),
sec("4. Carbon nanomaterials and electronics",
  ul(r"<b>Graphene</b>: one-atom-thick sheet of carbon; very high electron mobility and strength.",
     r"<b>Carbon nanotubes</b>: rolled graphene; metallic or semiconducting depending on how they are rolled.",
     r"<b>Fullerenes</b> (C₆₀): carbon cages, used in organic solar cells.",
     r"Modern transistors have gate lengths of a few nanometres — chip fabrication is itself nanotechnology."),
  p(r"Fabrication is <b>top-down</b> (lithography, etching) or <b>bottom-up</b> (chemical vapour deposition, self-assembly). "
    r"Hazards: inhaled nanoparticles can reach deep lung tissue, so handling needs containment.")),
tip("Key ideas", "Nano = 1–100 nm.", "Sphere \\(S/V = 3/r\\), cube \\(S/V = 6/L\\).", "More surface ⇒ more reactive, lower melting point."),
trap("Using diameter in \\(3/r\\).", "Mixing nm and m when comparing to a bulk sample."),
ex("surface-to-volume", r"Compare \(S/V\) for spheres of radius 1 cm and 10 nm.",
   [r"\frac{3}{10^{-2}\ \mathrm m} &= 300\ \mathrm m^{-1},\qquad \frac{3}{10^{-8}\ \mathrm m} = 3\times10^{8}\ \mathrm m^{-1}"], r"the nanoparticle's ratio is a million times larger."),
ex("particle count", r"A 1 cm cube is cut into cubes 10 nm on a side. How many, and what is the total area?",
   [r"N &= \frac{(10^{-2})^3}{(10^{-8})^3} = 10^{18}", r"S &= 10^{18}\cdot6(10^{-8})^2 = 600\ \mathrm m^2"], r"10¹⁸ cubes with 600 m² of surface (the original cube had 6 cm²)."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"Environmental chemistry applies acid–base, solution and gas chemistry to water treatment, air quality and soil. Engineers use it "
  r"to meet discharge limits and to design treatment plants."),
sec("1. Acids, bases and pH",
  p(r"Acids donate H⁺; bases accept it (Brønsted–Lowry). Concentrations span many powers of ten, so they are written as logarithms:"),
  eq(r"\mathrm{pH} = -\log[\mathrm H^+],\qquad \mathrm{pOH} = -\log[\mathrm{OH^-}],\qquad \mathrm{pH} + \mathrm{pOH} = 14"),
  p(r"The last relation comes from \([\mathrm H^+][\mathrm{OH^-}] = 10^{-14}\) at 25 °C. pH 7 is neutral; each unit is a factor of 10. "
    r"Strong acids (HCl, HNO₃, H₂SO₄) dissociate completely, so \([\mathrm H^+]\) equals the acid concentration.")),
sec("2. Neutralisation and titration",
  p(r"At the equivalence point the moles of H⁺ equal the moles of OH⁻. For a monoprotic acid and a monobasic base:"),
  eq(r"M_aV_a = M_bV_b"),
  p(r"For H₂SO₄ or Ca(OH)₂, multiply each side by the number of H⁺ or OH⁻ per formula.")),
FIGS,
sec("3. Water quality",
  p(r"Dilute pollutant levels are given in parts per million. In water, whose density is 1 kg/L,"),
  eq(r"1\ \mathrm{ppm} = 1\ \mathrm{mg/L}"),
  p(r"<b>Hardness</b> comes from Ca²⁺ and Mg²⁺ and is reported as the equivalent mass of CaCO₃:"),
  eq(r"\text{hardness (mg/L as CaCO}_3) = \mathrm{mg\,Ca^{2+}/L}\times\frac{100.09}{40.08} + \mathrm{mg\,Mg^{2+}/L}\times\frac{100.09}{24.31}"),
  p(r"Hard water forms scale in boilers and pipes; it is softened by ion exchange or lime-soda treatment. <b>BOD</b> (biochemical oxygen demand) measures "
    r"organic pollution by the oxygen microbes consume; clean rivers have BOD below about 3 mg/L.")),
sec("4. Air and soil",
  ul(r"<b>Acid rain</b>: SO₂ and NOₓ form H₂SO₄ and HNO₃ (pH below 5.6).",
     r"<b>Ozone depletion</b>: CFCs release Cl atoms that destroy stratospheric O₃.",
     r"<b>Greenhouse effect</b>: CO₂, CH₄, N₂O and water vapour absorb outgoing infrared.",
     r"<b>Photochemical smog</b>: NOₓ + hydrocarbons + sunlight → ground-level ozone.",
     r"<b>Soil</b>: pH controls nutrient availability; heavy metals (Pb, Cd, Hg) accumulate and are not degraded.")),
tip("Key ideas", "pH + pOH = 14.", "Titration: moles acid = moles base.", "1 ppm = 1 mg/L in water; hardness as CaCO₃."),
trap("Forgetting the second H⁺ of H₂SO₄ in titrations.", "Using \\(\\log\\) of the pH instead of the concentration."),
ex("pH", r"Find the pH of 0.0050 M NaOH.", [r"\mathrm{pOH} &= -\log(0.0050) = 2.30", r"\mathrm{pH} &= 14 - 2.30 = 11.70"], r"11.70."),
ex("hardness", r"Water contains 60 mg/L of Ca²⁺ (and no Mg²⁺). Express its hardness.", [r"60\times\frac{100.09}{40.08} &= 150\ \mathrm{mg/L\ as\ CaCO_3}"], r"150 mg/L — 'hard' water."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
p(r"The chips, displays and solar cells an ECE engineer designs with are products of chemistry: purified silicon, controlled doping, "
  r"oxides and etches. Their end of life — electronic waste — is a chemistry problem too."),
sec("1. Band gap and light",
  p(r"In a semiconductor a small band gap \(E_g\) separates the filled valence band from the empty conduction band. A photon can lift an electron across "
    r"the gap only if its energy is at least \(E_g\); an LED emits photons of about that energy. With \(hc = 1240\) eV·nm,"),
  eq(r"\lambda = \frac{1240}{E_g\,[\mathrm{eV}]}\ \mathrm{nm}"),
  p(r"Si (1.12 eV) absorbs up to 1110 nm — infrared, which is why silicon solar cells and camera sensors respond to it. GaAs (1.43 eV) emits at 870 nm; "
    r"GaN (3.4 eV) emits ultraviolet-blue.")),
sec("2. Intrinsic and doped silicon",
  p(r"Pure (intrinsic) silicon has equal electron and hole densities \(n_i \approx 1.0\times10^{10}\ \mathrm{cm^{-3}}\) at 300 K. Doping with a group-15 donor "
    r"(P, As) gives n-type material; with nearly every donor ionized,"),
  eq(r"n \approx N_D"),
  p(r"Electrons and holes recombine, so their product is fixed at a given temperature (the mass-action law):"),
  eq(r"np = n_i^2"),
  p(r"Doping with a group-13 acceptor (B) gives p-type material with \(p \approx N_A\). The minority density is then \(n_i^2\) divided by the majority density.")),
FIGS,
sec("3. Wafer processing chemistry",
  ol(r"<b>Purification</b>: quartz (SiO₂) is reduced with carbon to metallurgical Si, converted to SiHCl₃, distilled, and redeposited as electronic-grade Si (99.9999999%).",
     r"<b>Czochralski growth</b>: a seed crystal pulled from molten Si grows a single-crystal ingot, which is sliced into wafers.",
     r"<b>Oxidation</b>: Si + O₂ → SiO₂ at about 1000 °C forms the insulating gate oxide.",
     r"<b>Photolithography and etching</b>: photoresist patterns the surface; HF etches SiO₂, plasmas etch Si.",
     r"<b>Doping</b>: diffusion or ion implantation introduces P, As or B, followed by annealing.")),
sec("4. Electronic waste",
  p(r"E-waste contains hazardous lead (solder, CRT glass), mercury (switches, backlights), cadmium (Ni-Cd cells), brominated flame retardants and "
    r"beryllium — and valuable gold, silver, copper and palladium. Recovery uses hydrometallurgy (acid/cyanide leaching) and pyrometallurgy (smelting). "
    r"Open burning and acid baths in informal recycling release toxic fumes; RoHS rules restrict these substances in new products.")),
tip("Key ideas", "\\(\\lambda\\,[\\mathrm{nm}] = 1240/E_g\\,[\\mathrm{eV}]\\).", "n-type: \\(n \\approx N_D\\); always \\(np = n_i^2\\).", "Czochralski → oxidation → lithography → etching → doping."),
trap("Using \\(n_i\\) as the majority density in doped material.", "Mixing cm⁻³ and m⁻³ (1 cm⁻³ = 10⁶ m⁻³)."),
ex("LED colour", r"What wavelength does a GaP LED (\(E_g = 2.26\) eV) emit?", [r"\lambda &= \frac{1240}{2.26} = 549\ \mathrm{nm}"], r"549 nm — green."),
ex("minority carriers", r"Si is doped with \(N_D = 10^{16}\ \mathrm{cm^{-3}}\). Find \(n\) and \(p\) at 300 K.",
   [r"n &\approx 10^{16}\ \mathrm{cm^{-3}}", r"p &= \frac{n_i^2}{n} = \frac{(10^{10})^2}{10^{16}} = 10^{4}\ \mathrm{cm^{-3}}"], r"\(n = 10^{16}\), \(p = 10^{4}\ \mathrm{cm^{-3}}\)."),
)

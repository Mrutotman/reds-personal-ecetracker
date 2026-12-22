r"""Circuits 1 (ELEN 013) — full lesson text, one entry per module.
Every formula on the module's formula sheet (circuits1_sheets.py) is explained here, in the same notation.
References: Alexander & Sadiku, Fundamentals of Electric Circuits; Hayt, Kemmerly & Durbin."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

F = lambda name, w=360, cap="": (f'<div class="fig"><img src="content/circuits1/fig/{name}.svg" alt="{name} circuit" style="max-width:{w}px">'
                                 + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")
L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Every later topic reuses four quantities: charge, current, voltage and power. This module fixes their definitions, units and sign "
  r"conventions, then adds the one law that relates voltage and current in a resistor."),
sec("1. Charge and current",
  p(r"Electric charge \(q\) is measured in coulombs (C). One electron carries \(1.602\times10^{-19}\) C, so one coulomb is about "
    r"\(6.24\times10^{18}\) electrons. <b>Current</b> is the rate at which charge flows past a point:"),
  eq(r"i = \frac{dq}{dt},\qquad Q = It\ \ \text{(steady current)}"),
  where(("i", "current, in amperes (1 A = 1 C/s)"), ("Q", "charge moved in time \\(t\\)"))),
sec("2. Voltage and the passive sign convention",
  p(r"<b>Voltage</b> is the energy given to or taken from each unit of charge as it moves between two points:"),
  eq(r"v = \frac{dw}{dq}"),
  p(r"It is measured in volts (1 V = 1 J/C) and always <i>between two points</i>. To decide whether an element absorbs or delivers energy, use the "
    r"<b>passive sign convention</b>: if the current enters the element's + terminal, the element absorbs"),
  eq(r"p = +vi\ \ (\text{current into } +)"),
  p(r"and if it enters the − terminal, use \(p = -vi\). A negative absorbed power means the element is really delivering power (it is a source). "
    r"In any circuit the powers balance: \(\sum p = 0\).")),
sec("3. Ohm's law and conductance",
  p(r"In a linear resistor the voltage is proportional to the current:"),
  eq(r"v = iR,\qquad G = \frac1R"),
  where(("R", "resistance, in ohms (Ω)"), ("G", "conductance, in siemens (S)")),
  p(r"An open circuit has \(R = \infty\) (no current); a short circuit has \(R = 0\) (no voltage).")),
sec("4. Resistance of a wire and its change with temperature",
  p(r"A uniform conductor's resistance grows with length and falls with cross-sectional area:"),
  eq(r"R = \rho\frac{L}{A},\qquad A = \frac{\pi d^2}{4}\ \ \text{(round wire)}"),
  where((r"\rho", r"resistivity (Ω·m): copper \(1.72\times10^{-8}\), aluminum \(2.83\times10^{-8}\)"), ("L", "length (m)"), ("d", "diameter (m)")),
  p(r"Doubling the diameter quadruples the area and cuts \(R\) to one quarter. Metals get more resistive when hot:"),
  eq(r"R_2 = R_1\left[1 + \alpha_1(T_2 - T_1)\right]"),
  where((r"\alpha_1", r"temperature coefficient at \(T_1\) (per °C); copper \(\alpha_{20} = 0.00393\)")),
  p(r"For copper the resistance–temperature line extrapolates to zero at \(-234.5^\circ\)C, which gives the handy ratio"),
  eq(r"\frac{R_2}{R_1} = \frac{234.5 + T_2}{234.5 + T_1}")),
sec("5. Power, energy and efficiency",
  p(r"Combining \(p = vi\) with Ohm's law gives three forms of the power in a resistor; pick whichever uses the quantities you know:"),
  eq(r"p = vi = i^2R = \frac{v^2}{R}"),
  p(r"Energy is power times time. Electricity is billed in kilowatt-hours:"),
  eq(r"W = Pt,\qquad W\,[\mathrm{kWh}] = \frac{P\,[\mathrm W]\times t\,[\mathrm h]}{1000}"),
  p(r"The efficiency of a device is the fraction of input power that comes out as useful output; the rest, \(P_{in} - P_{out}\), is lost as heat:"),
  eq(r"\eta = \frac{P_{out}}{P_{in}}")),
tip("Key ideas", r"\(i = dq/dt\); \(v = dw/dq\); \(p = vi\) with the passive sign convention.", r"\(R = \rho L/A\); area goes with \(d^2\).",
    r"\(p = vi = i^2R = v^2/R\).", "kWh = W × h ÷ 1000."),
trap(r"Using the diameter as the radius: \(A = \pi d^2/4\), not \(\pi d^2\).", r"Mixing mm² and m²: \(1\ \mathrm{mm^2} = 10^{-6}\ \mathrm{m^2}\).",
     "Forgetting the 1000 in kWh.", "Reading a negative absorbed power as an error — it means the element delivers power."),
ex("energy cost and resistance", r"A 1.5 kW water heater runs 3 h a day for 30 days at ₱12/kWh on 230 V. Find the energy cost, its resistance and its current.",
   [r"W &= 1.5\ \mathrm{kW}\times(3\times30)\ \mathrm h = 135\ \mathrm{kWh}",
    r"R &= \frac{V^2}{P} = \frac{230^2}{1500} = 35.27\ \Omega,\qquad I = \frac PV = \frac{1500}{230} = 6.52\ \mathrm A"],
   r"the month's energy costs 135 × ₱12 = ₱1,620; the heater is 35.27 Ω and draws 6.52 A."),
ex("wire and temperature", r"Find the resistance of 100 m of copper wire, 1 mm in diameter. A copper winding measures 10 Ω at 25 °C; what is it at 75 °C?",
   [r"A &= \frac{\pi(10^{-3})^2}{4} = 7.854\times10^{-7}\ \mathrm{m^2},\qquad R = \frac{(1.72\times10^{-8})(100)}{7.854\times10^{-7}} = 2.19\ \Omega",
    r"R_{75} &= 10\cdot\frac{234.5 + 75}{234.5 + 25} = 11.93\ \Omega"],
   r"2.19 Ω; 11.93 Ω."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"Kirchhoff's two laws are the foundation of every analysis method. With them and the series–parallel rules you can already solve most "
  r"single-source circuits, often without writing a system of equations at all."),
sec("1. Kirchhoff's current and voltage laws",
  p(r"Charge cannot pile up at a node, so the current flowing in equals the current flowing out (<b>KCL</b>):"),
  eq(r"\sum i_{in} = \sum i_{out}"),
  p(r"Energy is conserved around any closed path, so the voltages around a loop add to zero (<b>KVL</b>). Pick a direction, count a drop "
    r"(+ to −) one way and a rise the other, and stay consistent:"),
  eq(r"\sum_{loop} v = 0")),
F("series", 280, "Series circuit"),
sec("2. Series and parallel resistors",
  p(r"Elements in <b>series</b> carry the same current, so their resistances add. Elements in <b>parallel</b> share the same voltage, so their "
    r"conductances add:"),
  eq(r"R_{eq} = R_1 + R_2 + \cdots\ \ \text{(series)},\qquad \frac1{R_{eq}} = \frac1{R_1} + \frac1{R_2} + \cdots\ \ \text{(parallel)}"),
  p(r"For two in parallel, and for \(n\) equal resistors in parallel:"),
  eq(r"R_1\parallel R_2 = \frac{R_1R_2}{R_1 + R_2},\qquad n \text{ equal } R \text{ in parallel} = \frac Rn"),
  p(r"A parallel combination is always smaller than its smallest branch.")),
sec("3. Voltage and current dividers",
  p(r"In a series string, the source voltage splits in proportion to resistance (<b>voltage divider</b>):"),
  eq(r"v_k = V\frac{R_k}{R_1 + R_2 + \cdots}"),
  p(r"Between two parallel branches, the current splits in <i>inverse</i> proportion — each branch takes the <b>other</b> branch's resistance on top "
    r"(<b>current divider</b>):"),
  eq(r"i_1 = I\frac{R_2}{R_1 + R_2},\qquad i_2 = I\frac{R_1}{R_1 + R_2}"),
  p(r"A divider is valid only if nothing else draws current from the tap; a load on the tap must be included in the parallel combination first.")),
F("deltawye", 420, "Δ network (left) and its equivalent Y (right)"),
sec("4. Delta–wye (Δ–Y) conversion",
  p(r"Some networks (bridges, three-phase loads) are neither series nor parallel. Converting a Δ of three resistors into an equivalent Y, or back, "
    r"unlocks them. With \(R_1\) between a–c, \(R_2\) between c–b and \(R_3\) between a–b, each Y resistor is the product of the two Δ resistors "
    r"touching that node, over the sum of all three:"),
  eq(r"R_a = \frac{R_1R_3}{R_1 + R_2 + R_3},\qquad R_b = \frac{R_2R_3}{R_1 + R_2 + R_3},\qquad R_c = \frac{R_1R_2}{R_1 + R_2 + R_3}"),
  p(r"Going back, each Δ resistor is the sum of the pairwise products of the Y resistors, over the Y resistor <i>opposite</i> it:"),
  eq(r"R_{ab} = \frac{R_aR_b + R_bR_c + R_cR_a}{R_c}"),
  p(r"For a balanced network (all equal) these reduce to"),
  eq(r"R_Y = \frac{R_\Delta}{3}")),
tip("Key ideas", "KCL at nodes, KVL around loops.", "Series: add R. Parallel: add 1/R.", "Current divider: the opposite resistor goes on top.",
    r"Δ→Y: product of the two adjacent over the sum; balanced \(R_Y = R_\Delta/3\)."),
trap("Putting a branch's own resistor on top in the current divider.", "Using a divider when a load draws current from the tap.",
     "Calling two resistors parallel just because they are drawn side by side — they must share both nodes."),
ex("series–parallel", r"12 V feeds \(R_1 = 2\ \Omega\) in series with \(6\ \Omega \parallel 3\ \Omega\). Find the current in the 3 Ω resistor.",
   [r"6\parallel3 &= \frac{6\cdot3}{6 + 3} = 2\ \Omega,\qquad R_{eq} = 2 + 2 = 4\ \Omega", r"I &= \frac{12}{4} = 3\ \mathrm A",
    r"i_3 &= 3\cdot\frac{6}{6 + 3} = 2\ \mathrm A"],
   r"2 A (and 1 A in the 6 Ω resistor — the smaller resistor takes more current)."),
ex("Δ to Y", r"Convert the Δ with \(R_1 = 10\), \(R_2 = 20\), \(R_3 = 30\ \Omega\) to Y.",
   [r"\Sigma &= 10 + 20 + 30 = 60\ \Omega", r"R_a &= \frac{10\cdot30}{60} = 5\ \Omega,\qquad R_b = \frac{20\cdot30}{60} = 10\ \Omega,\qquad R_c = \frac{10\cdot20}{60} = 3.333\ \Omega",
    r"\text{check: } R_{ab} &= \frac{5\cdot10 + 10\cdot3.333 + 3.333\cdot5}{3.333} = 30\ \Omega = R_3\ ✓"],
   r"\(R_a = 5\), \(R_b = 10\), \(R_c = 3.33\ \Omega\)."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"Mesh analysis applies KVL to each window (mesh) of a planar circuit, using one unknown current per mesh. It turns any circuit into a small "
  r"system of linear equations that can be written almost by inspection."),
sec("1. How many meshes",
  p(r"A planar circuit with \(b\) branches and \(n\) nodes has"),
  eq(r"m = b - n + 1"),
  p(r"independent meshes, and therefore that many unknowns.")),
F("mesh2", 380, "Two meshes sharing R₃"),
sec("2. The method",
  ol(r"Assign a clockwise current \(I_1, I_2, \ldots\) to each mesh.", "Write KVL around each mesh.",
     "Solve the equations. Outer branches carry one mesh current; shared branches carry the difference."),
  p(r"A resistor shared by meshes \(j\) and \(k\) carries \(I_j - I_k\) as seen from mesh \(j\), so its voltage in that mesh's KVL is"),
  eq(r"v = R(I_j - I_k)"),
  p(r"For the circuit above (\(V_2\) with + on top):"),
  eq(r"(R_1 + R_3)I_1 - R_3I_2 &= V_1", r"-R_3I_1 + (R_2 + R_3)I_2 &= -V_2"),
  p(r"<b>By inspection</b> (all meshes clockwise, voltage sources only): the diagonal holds each mesh's total resistance, the off-diagonal holds "
    r"<b>minus</b> the shared resistance, and the right side holds the source rises in the direction of the mesh current. The matrix is symmetric — "
    r"if the off-diagonal entries differ, there is a sign error.")),
sec("3. Solving a 2×2 system: Cramer's rule",
  p(r"Write the equations as \(aI_1 + bI_2 = e\) and \(cI_1 + dI_2 = f\). Each unknown is a ratio of determinants: the denominator is the "
    r"coefficient determinant, and the numerator replaces that unknown's column with the right-hand side:"),
  eq(r"I_1 = \frac{\begin{vmatrix}e & b\\ f & d\end{vmatrix}}{ad - bc} = \frac{ed - bf}{ad - bc},\qquad I_2 = \frac{\begin{vmatrix}a & e\\ c & f\end{vmatrix}}{ad - bc} = \frac{af - ec}{ad - bc}"),
  p(r"For 3×3 systems use 3×3 determinants or a calculator's equation mode.")),
sec("4. Current sources and the supermesh",
  p(r"A current source on an outer branch fixes that mesh current directly. A current source <i>shared</i> by two meshes: remove it (and anything in "
    r"series with it), write one KVL around the combined <b>supermesh</b>, and add the constraint"),
  eq(r"I_j - I_k = I_s")),
tip("Key ideas", r"\(m = b - n + 1\) unknowns.", "Shared resistor: use the difference of mesh currents.",
    "Diagonal = own resistance; off-diagonal = −shared resistance.", "Shared current source ⇒ supermesh + constraint."),
trap("Writing a shared resistor's voltage with only one mesh current.", "Sign of a source: a rise in the mesh direction goes on the right side as +.",
     "Writing KVL around a current source — its voltage is unknown; use the supermesh instead."),
ex("two meshes", r"In the figure, \(V_1 = 10\) V, \(V_2 = 5\) V, \(R_1 = 2\), \(R_2 = 4\), \(R_3 = 6\ \Omega\). Find the current in \(R_3\).",
   [r"8I_1 - 6I_2 &= 10,\qquad -6I_1 + 10I_2 = -5", r"\Delta &= (8)(10) - (-6)(-6) = 44",
    r"I_1 &= \frac{(10)(10) - (-6)(-5)}{44} = \frac{70}{44} = 1.591\ \mathrm A",
    r"I_2 &= \frac{(8)(-5) - (10)(-6)}{44} = \frac{20}{44} = 0.4545\ \mathrm A",
    r"I_{R_3} &= I_1 - I_2 = 1.136\ \mathrm A\ \ \text{(downward)}"],
   r"1.136 A down through \(R_3\)."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Nodal analysis uses node voltages as unknowns. It is usually shorter than mesh analysis when a circuit has many parallel branches or "
  r"current sources, and it works for non-planar circuits too."),
sec("1. The method",
  p(r"With \(n\) nodes, choose one as the reference (ground, 0 V) — usually the node with the most connections. That leaves"),
  eq(r"\text{unknowns} = n - 1"),
  p(r"node voltages. At each non-reference node \(j\), write KCL with every resistor current written as <b>leaving</b> the node, and set the sum "
    r"equal to the source current entering:"),
  eq(r"\sum_k \frac{V_j - V_k}{R_{jk}} = I_{in}"),
  where(("V_j - V_k", "voltage across the resistor between nodes \\(j\\) and \\(k\\) (use 0 for ground)"),
        ("I_{in}", "total current from current sources entering node \\(j\\)"))),
F("millman", 380, "One unknown node A"),
sec("2. Millman's theorem: one unknown node",
  p(r"For node A above, KCL (currents leaving) is"),
  eq(r"\frac{V_A - V_1}{R_1} + \frac{V_A}{R_3} + \frac{V_A - V_2}{R_2} = 0"),
  p(r"Solving for \(V_A\) gives a formula you can write directly — each branch adds (source ÷ resistance) on top and (1 ÷ resistance) below; "
    r"a branch with no source adds nothing on top, and a current source feeding the node adds its current on top:"),
  eq(r"V_A = \frac{\sum V_k/R_k + \sum I}{\sum 1/R_k}"),
  p(r"For the circuit shown:"),
  eq(r"V_A = \frac{\dfrac{V_1}{R_1} + \dfrac{V_2}{R_2}}{\dfrac1{R_1} + \dfrac1{R_2} + \dfrac1{R_3}}")),
sec("3. Voltage sources and the supernode",
  p(r"A voltage source from a node to ground simply fixes that node's voltage. A voltage source between two non-reference nodes: enclose both "
    r"nodes in a <b>supernode</b>, write one KCL for the whole region, and add the constraint"),
  eq(r"V_j - V_k = V_s")),
tip("Key ideas", r"\(n - 1\) unknowns after choosing ground.", "Write every resistor current as leaving the node.",
    "One unknown node ⇒ Millman.", "Floating voltage source ⇒ supernode + constraint."),
trap("Mixing 'leaving' and 'entering' conventions in one equation.", "Forgetting a resistor to ground (it adds 1/R below in Millman, 0 on top).",
     "Writing KCL for a node inside a supernode separately."),
ex("Millman", r"\(V_1 = 12\) V, \(R_1 = 4\ \Omega\), \(V_2 = 6\) V, \(R_2 = 2\ \Omega\), \(R_3 = 4\ \Omega\). Find \(V_A\) and the current in \(R_3\).",
   [r"V_A &= \frac{12/4 + 6/2}{1/4 + 1/2 + 1/4} = \frac{6}{1} = 6\ \mathrm V", r"I_{R_3} &= \frac{6}{4} = 1.5\ \mathrm A"],
   r"\(V_A = 6\) V and 1.5 A in \(R_3\). Note \(V_2\) delivers no current, since \(V_A = V_2\)."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"Two tools simplify circuits before any equations are written: swapping a source for its equivalent of the other kind, and taking one source "
  r"at a time. Both rely on the circuit being <b>linear</b>."),
sec("1. Source transformation",
  p(r"A voltage source \(V_s\) in series with \(R\) behaves, at its terminals, exactly like a current source in parallel with the same \(R\):"),
  eq(r"I_s = \frac{V_s}{R}\quad (\text{in parallel with } R)"),
  p(r"and the reverse:"),
  eq(r"V_s = I_sR\quad (\text{in series with } R)"),
  p(r"The current source's arrow points toward the voltage source's + terminal. Use it to merge parallel current sources (add them) or series "
    r"voltage sources (add them) and collapse a circuit step by step. An ideal source with no resistance cannot be transformed.")),
sec("2. Superposition",
  p(r"In a linear circuit, any voltage or current is the sum of its values with each independent source acting alone:"),
  eq(r"x = \sum_k x_k"),
  p(r"To act alone, every other independent source is turned off:"),
  eq(r"V \to \text{short (0 V)},\qquad I \to \text{open (0 A)}"),
  p(r"Dependent sources are never turned off — they stay in every partial circuit."),
  p(r"Superposition does <b>not</b> apply to power, because \(P = I^2R\) is not linear. Add the partial currents first, then compute the power.")),
F("millman", 360, "Same circuit as the nodal example"),
tip("Key ideas", r"\(V_s \leftrightarrow I_s = V_s/R\), same \(R\).", "Superposition: one source at a time, others off.",
    "Voltage source off = short; current source off = open."),
trap("Opening a voltage source (it must be shorted).", "Adding powers from each source.", "Transforming a source that has no series resistor."),
ex("superposition", r"\(V_1 = 12\) V, \(R_1 = 4\ \Omega\), \(V_2 = 6\) V, \(R_2 = 2\ \Omega\), \(R_3 = 4\ \Omega\). Find the current in \(R_3\) by superposition.",
   [r"V_1 \text{ alone: } R_2\parallel R_3 &= 1.333\ \Omega,\qquad V_A' = 12\cdot\frac{1.333}{5.333} = 3\ \mathrm V,\qquad i' = 0.75\ \mathrm A",
    r"V_2 \text{ alone: } R_1\parallel R_3 &= 2\ \Omega,\qquad V_A'' = 6\cdot\frac{2}{4} = 3\ \mathrm V,\qquad i'' = 0.75\ \mathrm A",
    r"i &= i' + i'' = 1.5\ \mathrm A"],
   r"1.5 A, matching the nodal result."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"Any linear two-terminal network, however complicated, behaves at its terminals like one source and one resistor. Finding that equivalent "
  r"once lets you analyze any load connected to it in one line."),
F("thevenin", 380, "Network seen from terminals a–b"),
sec("1. Thevenin and Norton equivalents",
  p(r"The Thevenin equivalent is a voltage source \(V_{Th}\) in series with \(R_{Th}\); the Norton equivalent is a current source \(I_N\) in parallel "
    r"with the same resistance. They are found from the open-circuit voltage and short-circuit current at the terminals:"),
  eq(r"V_{Th} = V_{oc},\qquad R_{Th} = \frac{V_{oc}}{I_{sc}},\qquad I_N = \frac{V_{Th}}{R_{Th}}"),
  p(r"With only independent sources, \(R_{Th}\) is simply the resistance seen from a–b with all sources turned off (voltage sources shorted, current "
    r"sources opened). With dependent sources, use \(V_{oc}/I_{sc}\) or apply a test source."),
  p(r"For the circuit above, no current flows in \(R_3\) when a–b is open, so"),
  eq(r"V_{Th} = V_s\frac{R_2}{R_1 + R_2},\qquad R_{Th} = (R_1\parallel R_2) + R_3")),
sec("2. Load current",
  p(r"The Thevenin source, its resistance and a load \(R_L\) form one loop:"),
  eq(r"I_L = \frac{V_{Th}}{R_{Th} + R_L},\qquad V_L = V_{Th}\frac{R_L}{R_{Th} + R_L}"),
  p(r"This is why Thevenin's theorem is used when the load changes: the rest of the circuit is reduced only once.")),
sec("3. Maximum power transfer",
  p(r"The load power \(P_L = I_L^2R_L\) is largest when the load matches the Thevenin resistance:"),
  eq(r"R_L = R_{Th},\qquad P_{max} = \frac{V_{Th}^2}{4R_{Th}}"),
  p(r"At that point the same power is lost inside \(R_{Th}\), so the efficiency is only"),
  eq(r"\eta = 50\%"),
  p(r"Power systems therefore never operate at maximum power transfer; communication circuits, which care about signal strength, do.")),
tip("Key ideas", r"\(V_{Th}\) = open-circuit voltage; \(R_{Th}\) = resistance with sources off.", r"\(I_N = V_{Th}/R_{Th}\).",
    r"Max power at \(R_L = R_{Th}\): \(P_{max} = V_{Th}^2/(4R_{Th})\), 50% efficiency."),
trap(r"Forgetting \(R_3\) in \(R_{Th}\) — it is in series with the terminals.", r"Using \(V_s\) instead of \(V_{Th}\) in \(P_{max}\).",
     r"\(P_{max} = V^2/(4R)\), not \(V^2/R\)."),
ex("Thevenin and maximum power", r"\(V_s = 24\) V, \(R_1 = 6\), \(R_2 = 12\), \(R_3 = 2\ \Omega\). Find the Thevenin and Norton equivalents and the maximum load power.",
   [r"V_{Th} &= 24\cdot\frac{12}{6 + 12} = 16\ \mathrm V", r"R_{Th} &= \frac{6\cdot12}{18} + 2 = 4 + 2 = 6\ \Omega,\qquad I_N = \frac{16}{6} = 2.667\ \mathrm A",
    r"P_{max} &= \frac{16^2}{4(6)} = 10.67\ \mathrm W\quad\text{at } R_L = 6\ \Omega"],
   r"16 V and 6 Ω (or 2.667 A and 6 Ω); 10.67 W into a 6 Ω load."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"Capacitors and inductors store energy instead of dissipating it — a capacitor in its electric field, an inductor in its magnetic field. "
  r"Their voltage–current relations involve derivatives, which is what makes circuits respond over time (Modules 8 and 9)."),
sec("1. The capacitor",
  p(r"A capacitor stores charge in proportion to its voltage, and its current is the rate of change of that charge:"),
  eq(r"q = Cv,\qquad i = C\frac{dv}{dt}"),
  where(("C", "capacitance, in farads (F)")),
  p(r"A parallel-plate capacitor's capacitance depends only on its geometry and the dielectric between the plates:"),
  eq(r"C = \frac{\varepsilon_0\varepsilon_rA}{d}"),
  where((r"\varepsilon_0", r"\(8.854\times10^{-12}\) F/m"), (r"\varepsilon_r", "relative permittivity of the dielectric"), ("A", "plate area (m²)"), ("d", "plate separation (m)")),
  p(r"Because \(i = C\,dv/dt\), the capacitor voltage cannot jump (that would need infinite current).")),
sec("2. The inductor",
  p(r"An inductor's voltage is proportional to the rate of change of its current:"),
  eq(r"v = L\frac{di}{dt}"),
  where(("L", "inductance, in henries (H)")),
  p(r"So the inductor <i>current</i> cannot jump. The energy stored in each element is"),
  eq(r"w_C = \tfrac12Cv^2,\qquad w_L = \tfrac12Li^2")),
sec("3. DC steady state",
  p(r"After a DC circuit has settled, nothing changes, so \(dv/dt = 0\) and \(di/dt = 0\):"),
  eq(r"C \to \text{open circuit},\qquad L \to \text{short circuit}")),
sec("4. Series and parallel combinations",
  p(r"Inductors combine like resistors. Capacitors combine the <i>opposite</i> way — like conductances:"),
  eq(r"L_s = L_1 + L_2 + \cdots,\qquad \frac1{L_p} = \frac1{L_1} + \frac1{L_2} + \cdots"),
  eq(r"C_p = C_1 + C_2 + \cdots,\qquad \frac1{C_s} = \frac1{C_1} + \frac1{C_2} + \cdots"),
  p(r"For two capacitors in series, \(C_s = \dfrac{C_1C_2}{C_1 + C_2}\). Series capacitors carry the same charge, so the <b>smaller</b> capacitor takes "
    r"the <b>larger</b> voltage: \(v_1 = V\dfrac{C_2}{C_1 + C_2}\).")),
tbl(["", "Capacitor", "Inductor"],
    ["Relation", r"\(i = C\,dv/dt\)", r"\(v = L\,di/dt\)"],
    ["Cannot change instantly", "voltage", "current"],
    ["Energy", r"\(\tfrac12Cv^2\)", r"\(\tfrac12Li^2\)"],
    ["DC steady state", "open", "short"],
    ["Series", "reciprocals add", "add"],
    ["Parallel", "add", "reciprocals add"]),
tip("Key ideas", r"\(i = C\,dv/dt\), \(v = L\,di/dt\).", "C: voltage continuous, open at DC. L: current continuous, short at DC.",
    "Capacitors combine like conductances, inductors like resistors."),
trap("Adding series capacitors.", r"Using the source voltage in \(\tfrac12Cv^2\) when the capacitor sees a different voltage.",
     r"Forgetting \(\mu\) (\(10^{-6}\)) or \(n\) (\(10^{-9}\)) in capacitance."),
ex("series capacitors", r"A 10 µF and a 40 µF capacitor are in series across 100 V. Find \(C_s\), each voltage and the total energy.",
   [r"C_s &= \frac{10\cdot40}{10 + 40} = 8\ \mu\mathrm F,\qquad Q = C_sV = 800\ \mu\mathrm C",
    r"v_{10} &= \frac{800\ \mu\mathrm C}{10\ \mu\mathrm F} = 80\ \mathrm V,\qquad v_{40} = \frac{800\ \mu\mathrm C}{40\ \mu\mathrm F} = 20\ \mathrm V",
    r"w &= \tfrac12(8\times10^{-6})(100)^2 = 40\ \mathrm{mJ}"],
   r"8 µF; 80 V and 20 V; 40 mJ."),
ex("capacitor current", r"A ramp \(v = 500t\) V is applied across 2 µF. Find the current.",
   [r"i &= C\frac{dv}{dt} = (2\times10^{-6})(500) = 1\ \mathrm{mA}"], r"1 mA, constant while the ramp lasts."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"When a switch opens or closes in a circuit with one capacitor or one inductor, the voltages and currents do not jump to their new values — "
  r"they move there exponentially. Every such <b>first-order</b> circuit follows the same formula, so the work is finding three numbers."),
F("rc", 340, "RC circuit switched on at t = 0"),
sec("1. The time constant",
  p(r"How fast the circuit moves is set by its time constant, using the Thevenin resistance seen by the capacitor or inductor (sources off):"),
  eq(r"\tau = R_{Th}C\qquad\text{or}\qquad \tau = \frac{L}{R_{Th}}"),
  where((r"\tau", "time constant, in seconds"))),
sec("2. The general first-order response",
  p(r"Any voltage or current \(x\) in the circuit goes from its initial value \(x_0\) (just after switching) toward its final value \(x_\infty\) (the DC "
    r"steady state):"),
  eq(r"x(t) = x_\infty + (x_0 - x_\infty)e^{-t/\tau}"),
  p(r"So the method is: find \(x_0\) (capacitor voltage and inductor current are continuous), find \(x_\infty\) (C open, L short), find \(\tau\), substitute."),
  p(r"Two special cases come up constantly. A capacitor charging from zero toward \(V_s\), and one discharging from \(V_0\):"),
  eq(r"v_C = V_s\left(1 - e^{-t/\tau}\right)\ \ \text{(charging)},\qquad v_C = V_0e^{-t/\tau}\ \ \text{(discharging)}"),
  p(r"The charging current starts at \(V_s/R\) (the capacitor acts as a short at \(t = 0^+\)) and decays: \(i = \dfrac{V_s}{R}e^{-t/\tau}\)."),
  p(r"An inductor energized through \(R\) has the same shape for its current, while its voltage starts at \(V_s\) and decays:"),
  eq(r"i_L = \frac{V_s}{R}\left(1 - e^{-t/\tau}\right),\qquad v_L = V_se^{-t/\tau}")),
sec("3. Milestones and time to reach a level",
  p(r"After one time constant a charging quantity has covered 63.2% of its change; after five it is 99.3% done and treated as settled:"),
  eq(r"1\tau: 63.2\%,\qquad 5\tau: 99.3\%"),
  p(r"To find when \(x\) reaches a level, solve the general formula for \(t\):"),
  eq(r"t = \tau\ln\frac{x_0 - x_\infty}{x - x_\infty}")),
tip("Key ideas", r"\(\tau = R_{Th}C\) or \(L/R_{Th}\), with \(R_{Th}\) seen by the C or L.", r"\(x(t) = x_\infty + (x_0 - x_\infty)e^{-t/\tau}\).",
    "Capacitor voltage and inductor current never jump."),
trap(r"Using the source resistor alone instead of \(R_{Th}\) seen by the C or L.", "Assuming a capacitor's current is continuous (only its voltage is).",
     r"Flipping the log: \(t = \tau\ln\frac{x_0 - x_\infty}{x - x_\infty}\), not its reciprocal."),
ex("RC charging", r"\(V_s = 20\) V, \(R = 10\) kΩ, \(C = 47\ \mu\)F, capacitor initially uncharged. Find \(v_C\) at 1 s and the time to reach 15 V.",
   [r"\tau &= (10\times10^3)(47\times10^{-6}) = 0.47\ \mathrm s", r"v_C(1) &= 20\left(1 - e^{-1/0.47}\right) = 17.62\ \mathrm V",
    r"t &= 0.47\ln\frac{0 - 20}{15 - 20} = 0.47\ln4 = 0.6516\ \mathrm s"],
   r"17.62 V at 1 s; 15 V is reached at 0.652 s."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"A circuit with both an inductor and a capacitor is described by a second-order differential equation. Depending on how much resistance it "
  r"has, its response after a switch either creeps to the final value or overshoots and rings. Three numbers decide which."),
F("rlc", 340, "Series RLC circuit"),
sec("1. The characteristic equation",
  p(r"For both series and parallel RLC the natural response satisfies"),
  eq(r"s^2 + 2\alpha s + \omega_0^2 = 0"),
  p(r"whose roots are"),
  eq(r"s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}"),
  p(r"The <b>neper frequency</b> \(\alpha\) (damping) depends on the connection; the <b>resonant frequency</b> \(\omega_0\) does not:"),
  eq(r"\alpha = \frac{R}{2L}\ \ \text{(series)},\qquad \alpha = \frac{1}{2RC}\ \ \text{(parallel)},\qquad \omega_0 = \frac1{\sqrt{LC}}"),
  p(r"Their ratio is the <b>damping ratio</b>:"),
  eq(r"\zeta = \frac{\alpha}{\omega_0}")),
sec("2. Three kinds of response",
  tbl(["Condition", "Roots", "Response"],
      [r"\(\alpha > \omega_0\) (\(\zeta > 1\))", "two real, distinct", "overdamped: no oscillation, slow"],
      [r"\(\alpha = \omega_0\) (\(\zeta = 1\))", r"repeated, \(-\alpha\)", "critically damped: fastest without overshoot"],
      [r"\(\alpha < \omega_0\) (\(\zeta < 1\))", r"complex, \(-\alpha \pm j\omega_d\)", "underdamped: decaying oscillation"]),
  p(r"In the underdamped case the circuit rings at the <b>damped frequency</b>:"),
  eq(r"\omega_d = \sqrt{\omega_0^2 - \alpha^2}"),
  p(r"and the response has the form \(e^{-\alpha t}(A_1\cos\omega_dt + A_2\sin\omega_dt)\)."),
  p(r"Setting \(\alpha = \omega_0\) gives the resistance for critical damping. For the series circuit"),
  eq(r"R_c = 2\sqrt{\frac LC}"),
  p(r"and a larger R is overdamped. (For a parallel RLC, \(R_c = \tfrac12\sqrt{L/C}\), and a <i>smaller</i> R is overdamped.)")),
tip("Key ideas", r"\(\omega_0 = 1/\sqrt{LC}\) for both; \(\alpha = R/2L\) series, \(1/2RC\) parallel.", r"\(\zeta = \alpha/\omega_0\): >1 over, =1 critical, <1 under.",
    r"\(\omega_d = \sqrt{\omega_0^2 - \alpha^2}\)."),
trap(r"Using the series \(\alpha\) for a parallel circuit.", r"Mixing rad/s and Hz: \(\omega_0\) is in rad/s.", "Assuming more resistance always means more damping (not in parallel RLC)."),
ex("series RLC", r"\(R = 40\ \Omega\), \(L = 0.1\) H, \(C = 10\ \mu\)F in series. Classify the response and find \(\omega_d\) and the critical resistance.",
   [r"\alpha &= \frac{40}{2(0.1)} = 200\ \mathrm{s^{-1}},\qquad \omega_0 = \frac{1}{\sqrt{(0.1)(10^{-5})}} = 1000\ \mathrm{rad/s}",
    r"\zeta &= \frac{200}{1000} = 0.2 < 1\quad\Rightarrow\quad\text{underdamped}",
    r"\omega_d &= \sqrt{1000^2 - 200^2} = 979.8\ \mathrm{rad/s},\qquad R_c = 2\sqrt{\frac{0.1}{10^{-5}}} = 200\ \Omega"],
   r"underdamped, ringing at 979.8 rad/s; it becomes critically damped at 200 Ω."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
p(r"Board-style DC problems mix the earlier modules. This module covers the classic instrument and source problems — the Wheatstone bridge, "
  r"meter shunts and multipliers, real batteries — and a checklist for choosing the fastest method."),
F("bridge", 300, "Wheatstone bridge"),
sec("1. The Wheatstone bridge",
  p(r"The galvanometer G reads zero when nodes c and d are at the same voltage. That happens when the ratios on the two sides match, "
    r"\(R_1/R_3 = R_2/R_x\), which gives the unknown resistance:"),
  eq(r"R_x = \frac{R_2R_3}{R_1}"),
  p(r"When the bridge is not balanced, the open-circuit voltage between c and d is the difference of two voltage dividers:"),
  eq(r"V_{cd} = V\left(\frac{R_3}{R_1 + R_3} - \frac{R_x}{R_2 + R_x}\right)")),
sec("2. Ammeters and voltmeters",
  p(r"A meter movement reads full scale at a current \(I_m\) and has resistance \(R_m\). To extend it into an <b>ammeter</b> for a larger current \(I\), "
    r"a small <b>shunt</b> in parallel carries the excess \(I - I_m\) at the same voltage \(I_mR_m\):"),
  eq(r"R_{sh} = \frac{I_mR_m}{I - I_m}"),
  p(r"To make a <b>voltmeter</b> that reads \(V\) full scale, a <b>multiplier</b> resistor goes in series so the total resistance is \(V/I_m\):"),
  eq(r"R_s = \frac{V}{I_m} - R_m"),
  p(r"The voltmeter's sensitivity is \(1/I_m\) ohms per volt.")),
sec("3. Real sources",
  p(r"A battery has an emf \(E\) and an internal resistance \(r\). Under load its terminal voltage drops by the voltage across \(r\):"),
  eq(r"V = E - Ir,\qquad I = \frac{E}{r + R_L}"),
  p(r"Cells combine like sources with series resistances. For \(n\) identical cells:"),
  eq(r"\text{series: } nE,\ nr;\qquad \text{parallel: } E,\ \frac rn"),
  p(r"Maximum power to the load is \(E^2/(4r)\) at \(R_L = r\) (Module 6).")),
tip("Method checklist", "One branch current in a ladder: Thevenin or a current divider.", "Many parallel branches, one or two unknown nodes: nodal / Millman.",
    "Few windows, many series elements: mesh.", "Several independent sources, one response: superposition."),
trap("Putting the shunt in series or the multiplier in parallel.", r"Forgetting to subtract \(R_m\) in the multiplier.",
     "Ignoring internal resistance when the question gives it."),
ex("meter design", r"A 1 mA, 100 Ω movement is to read 1 A full scale as an ammeter, and 50 V full scale as a voltmeter.",
   [r"R_{sh} &= \frac{(10^{-3})(100)}{1 - 10^{-3}} = 0.1001\ \Omega", r"R_s &= \frac{50}{10^{-3}} - 100 = 49\,900\ \Omega"],
   r"a 0.1001 Ω shunt; a 49.9 kΩ multiplier (sensitivity 1000 Ω/V)."),
ex("bridge and battery", r"A bridge balances with \(R_1 = 100\), \(R_2 = 200\), \(R_3 = 150\ \Omega\). Separately, a 12 V battery with \(r = 0.5\ \Omega\) feeds 5.5 Ω.",
   [r"R_x &= \frac{(200)(150)}{100} = 300\ \Omega", r"I &= \frac{12}{0.5 + 5.5} = 2\ \mathrm A,\qquad V = 12 - 2(0.5) = 11\ \mathrm V"],
   r"\(R_x = 300\ \Omega\); the battery delivers 2 A at 11 V."),
)

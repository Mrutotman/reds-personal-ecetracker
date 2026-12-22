r"""Circuits 1 (ELEN 013) lesson text.
References: Alexander & Sadiku, Fundamentals of Electric Circuits; Hayt, Kemmerly & Durbin, Engineering Circuit Analysis.
"""
from common import box, fgrid

F = lambda name, w=360: f'<div class="fig"><img src="content/circuits1/fig/{name}.svg" alt="{name} circuit" style="max-width:{w}px"></div>'

M = {}

# ─────────────────────────── M1 ───────────────────────────
M[1] = dict(
    title="Circuit elements, Ohm's law, power and energy", short="Elements, Ohm's law, power",
    ref="Alexander & Sadiku Ch. 1–2",
    goals=["Use the passive sign convention to decide if an element absorbs or delivers power.",
           "Apply \\(V=IR\\), \\(P=VI=I^2R=V^2/R\\) and \\(W=Pt\\) with correct units.",
           "Compute wire resistance from \\(R=\\rho L/A\\) and its change with temperature.",
           "Convert energy to kWh and electricity cost."],
    lesson=r"""
<p class="lead">Every later topic reuses these four quantities: charge, current, voltage and power. Get the signs and units right here and the rest is algebra.</p>
<h3>1. Charge, current, voltage</h3>
<p><b>Current</b> is the rate of charge flow, \(i=\dfrac{dq}{dt}\), in amperes (1 A = 1 C/s). For a steady current, \(Q=It\). One electron carries \(1.602\times10^{-19}\,\mathrm{C}\), so 1 C is about \(6.24\times10^{18}\) electrons.</p>
<p><b>Voltage</b> is energy per unit charge, \(v=\dfrac{dw}{dq}\), in volts (1 V = 1 J/C). It is always measured <i>between two points</i>.</p>
""" + box("tip", "Passive sign convention", r"""
<p>If current enters the <b>+</b> terminal of an element, the element <b>absorbs</b> power \(p=+vi\). If current enters the − terminal, use \(p=-vi\). A negative absorbed power means the element is actually <b>delivering</b> power (a source).</p>
<p>In any circuit, \(\sum p = 0\): power delivered by sources equals power absorbed by the rest.</p>""") + r"""
<h3>2. Ohm's law and resistance</h3>
<p>A linear resistor obeys \(v=iR\). Conductance is \(G=1/R\) in siemens (S). An open circuit has \(R=\infty\) (\(i=0\)); a short circuit has \(R=0\) (\(v=0\)).</p>
<p>A uniform conductor of length \(L\) and cross-section area \(A\) has</p>
\[R=\rho\frac{L}{A},\qquad A=\frac{\pi d^2}{4}\ \text{(round wire)}\]
<p>with resistivity \(\rho\) (copper \(\approx1.72\times10^{-8}\,\Omega\cdot\mathrm{m}\), aluminum \(\approx2.83\times10^{-8}\,\Omega\cdot\mathrm{m}\)). Doubling the diameter cuts \(R\) to one quarter.</p>
<p>Resistance changes with temperature: \(R_2=R_1\left[1+\alpha_1(T_2-T_1)\right]\). For copper, \(\alpha_{20}\approx0.00393\,/^\circ\mathrm{C}\) and the inferred absolute zero is \(-234.5^\circ\mathrm{C}\), so \(\dfrac{R_2}{R_1}=\dfrac{234.5+T_2}{234.5+T_1}\).</p>
""" + box("trap", "Common traps", r"""
<ul><li>Using the diameter as the radius: \(A=\pi r^2=\pi d^2/4\), not \(\pi d^2\).</li>
<li>Mixing mm² and m²: \(1\,\mathrm{mm^2}=10^{-6}\,\mathrm{m^2}\).</li>
<li>Forgetting the 1000 in kWh: \(W[\mathrm{kWh}]=P[\mathrm W]\times t[\mathrm h]/1000\).</li></ul>""") + r"""
<h3>3. Power and energy</h3>
\[p=vi=i^2R=\frac{v^2}{R},\qquad w=\int p\,dt = Pt\ \text{(constant }P)\]
<p>Efficiency is \(\eta=P_\text{out}/P_\text{in}\). Losses are \(P_\text{in}-P_\text{out}\).</p>
""" + box("example", "Worked example", r"""
<p>A 1.5 kW water heater runs 3 h a day for 30 days at ₱12/kWh. Find the cost.</p>
<p>\(W = 1.5\,\mathrm{kW}\times(3\times30)\,\mathrm h = 135\,\mathrm{kWh}\). Cost \(=135\times12=\)<span class="ans">₱1,620</span>.</p>
<p>Its resistance at 230 V: \(R=V^2/P=230^2/1500=\)<span class="ans">35.27 Ω</span>; current \(I=P/V=\)<span class="ans">6.52 A</span>.</p>"""),
    formulas=fgrid([("Current", r"i=\frac{dq}{dt},\quad Q=It"), ("Ohm's law", r"v=iR,\quad G=\tfrac1R"),
                    ("Power", r"p=vi=i^2R=\frac{v^2}{R}"), ("Energy", r"W=Pt,\ \ \mathrm{kWh}=\frac{P[\mathrm W]\,t[\mathrm h]}{1000}"),
                    ("Wire resistance", r"R=\rho\frac{L}{A},\ A=\frac{\pi d^2}{4}"), ("Temperature", r"R_2=R_1[1+\alpha_1(T_2-T_1)]"),
                    ("Copper", r"\frac{R_2}{R_1}=\frac{234.5+T_2}{234.5+T_1}"), ("Efficiency", r"\eta=\frac{P_{out}}{P_{in}}")]))

# ─────────────────────────── M2 ───────────────────────────
M[2] = dict(
    title="Kirchhoff's laws, series-parallel, dividers, delta-wye", short="KVL/KCL, series-parallel, Δ-Y",
    ref="Alexander & Sadiku Ch. 2",
    goals=["Write KCL at a node and KVL around a loop with consistent signs.",
           "Reduce series-parallel networks to one equivalent resistance.",
           "Use voltage and current dividers without solving the whole circuit.",
           "Convert between delta (Δ) and wye (Y) networks."],
    lesson=r"""
<h3>1. Kirchhoff's laws</h3>
<p><b>KCL</b>: the algebraic sum of currents at a node is zero (\(\sum i_\text{in}=\sum i_\text{out}\)). It follows from conservation of charge.</p>
<p><b>KVL</b>: the algebraic sum of voltages around any closed loop is zero (\(\sum v=0\)). Pick a direction; count a drop (+ to −) one way and a rise the other, then stay consistent.</p>
<h3>2. Series and parallel</h3>
<p>Elements in <b>series</b> carry the same current: \(R_{eq}=R_1+R_2+\cdots\). Elements in <b>parallel</b> share the same voltage:</p>
\[\frac1{R_{eq}}=\frac1{R_1}+\frac1{R_2}+\cdots,\qquad R_1\parallel R_2=\frac{R_1R_2}{R_1+R_2}\]
<p>\(n\) equal resistors \(R\) in parallel give \(R/n\). The parallel equivalent is always smaller than the smallest branch.</p>
""" + F("series", 300) + r"""
<h3>3. Dividers</h3>
<p><b>Voltage divider</b> (series string): \(v_k=V_s\dfrac{R_k}{R_1+R_2+\cdots}\). <b>Current divider</b> (two branches): the current takes the <i>other</i> branch's resistance on top,</p>
\[i_1 = I_s\frac{R_2}{R_1+R_2},\qquad i_2 = I_s\frac{R_1}{R_1+R_2}\]
""" + box("trap", "Divider traps", r"""<ul><li>Current divider: the numerator is the <b>opposite</b> resistor. Larger resistor, smaller current.</li>
<li>A divider is only valid if no load draws current from the tap (or the load is included in the parallel combination).</li></ul>""") + r"""
<h3>4. Delta-wye conversion</h3>
""" + F("deltawye", 420) + r"""
<p>With \(R_1\) between a–c, \(R_2\) between c–b and \(R_3\) between a–b, and \(\Sigma=R_1+R_2+R_3\):</p>
\[R_a=\frac{R_1R_3}{\Sigma},\quad R_b=\frac{R_2R_3}{\Sigma},\quad R_c=\frac{R_1R_2}{\Sigma}\]
<p>Each Y resistor = product of the two Δ resistors touching that node, over the sum. Going back (Y→Δ): each Δ resistor = (sum of pairwise products of Y) ÷ (the Y resistor <i>opposite</i> it). Balanced case: \(R_Y=R_\Delta/3\).</p>
""" + box("example", "Worked example", r"""
<p>\(12\,\mathrm V\) feeds \(R_1=2\,\Omega\) in series with \(6\,\Omega\parallel3\,\Omega\). Find the current in the 3 Ω resistor.</p>
<p>\(6\parallel3=2\,\Omega\); \(R_{eq}=4\,\Omega\); \(I=3\,\mathrm A\). Current divider: \(i_3=3\cdot\frac{6}{6+3}=\)<span class="ans">2 A</span>.</p>"""),
    formulas=fgrid([("KCL", r"\sum i_{in}=\sum i_{out}"), ("KVL", r"\sum_{loop} v=0"), ("Series", r"R_{eq}=\sum R_k"),
                    ("Parallel", r"\frac1{R_{eq}}=\sum\frac1{R_k}"), ("Voltage divider", r"v_k=V\frac{R_k}{\sum R}"),
                    ("Current divider", r"i_1=I\frac{R_2}{R_1+R_2}"), ("Δ→Y", r"R_a=\frac{R_1R_3}{R_1+R_2+R_3}"),
                    ("Y→Δ", r"R_{ab}=\frac{R_aR_b+R_bR_c+R_cR_a}{R_c}"), ("Balanced", r"R_Y=\tfrac{R_\Delta}{3}")]))

# ─────────────────────────── M3 ───────────────────────────
M[3] = dict(
    title="Mesh analysis", short="Mesh analysis", ref="Alexander & Sadiku Ch. 3",
    goals=["Write mesh equations by inspection for circuits with voltage sources.",
           "Handle current sources with a supermesh.", "Solve 2×2 and 3×3 systems quickly (Cramer's rule / calculator)."],
    lesson=r"""
<p class="lead">Mesh analysis applies KVL to each window (mesh) of a planar circuit, using mesh currents as unknowns. A circuit with \(b\) branches and \(n\) nodes has \(b-n+1\) meshes.</p>
<h3>1. Steps</h3>
<ol><li>Assign a clockwise current \(I_1, I_2,\ldots\) to each mesh.</li>
<li>KVL in each mesh: a resistor shared by meshes \(j\) and \(k\) carries \(I_j-I_k\) (seen from mesh \(j\)).</li>
<li>Solve. Branch currents are mesh currents (outer branches) or differences (shared branches).</li></ol>
""" + F("mesh2", 380) + r"""
<p>For the circuit shown (\(V_2\) with + on top):</p>
\[\begin{aligned}(R_1+R_3)I_1 - R_3I_2 &= V_1\\ -R_3I_1 + (R_2+R_3)I_2 &= -V_2\end{aligned}\]
""" + box("tip", "Matrix by inspection", r"""<p>With all-clockwise meshes and only voltage sources: diagonal = sum of resistances in the mesh; off-diagonal = <b>minus</b> the shared resistance; right side = sum of source rises in the direction of the mesh current.</p>""") + r"""
<h3>2. Current sources and the supermesh</h3>
<p>A current source in an outer branch fixes that mesh current directly. A current source shared by two meshes: remove it (and anything in series), write one KVL around the combined <b>supermesh</b>, and add the constraint \(I_j-I_k=I_s\).</p>
<h3>3. Solving 2×2 systems: Cramer's rule</h3>
<p>Write the mesh equations as \(aI_1+bI_2=e\), \(cI_1+dI_2=f\). Each unknown is a ratio of determinants: the denominator is the coefficient determinant, and the numerator replaces that unknown's column with the right-hand side:</p>
\[I_1=\frac{\begin{vmatrix}e&b\\f&d\end{vmatrix}}{ad-bc}=\frac{ed-bf}{ad-bc},\qquad I_2=\frac{\begin{vmatrix}a&e\\c&f\end{vmatrix}}{ad-bc}=\frac{af-ec}{ad-bc}\]
<p>For 3×3 systems use the same rule with 3×3 determinants, or a calculator's equation mode. Because mesh matrices are symmetric (\(b=c\)), a mismatch between the off-diagonal entries means a sign error.</p>
""" + box("example", "Worked example", r"""
<p>\(V_1=10\,\mathrm V\), \(V_2=5\,\mathrm V\), \(R_1=2\,\Omega\), \(R_2=4\,\Omega\), \(R_3=6\,\Omega\).</p>
<p>\(8I_1-6I_2=10\), \(-6I_1+10I_2=-5\). Determinant \(=80-36=44\).</p>
<p>\(I_1=\dfrac{10\cdot10-(-6)(-5)}{44}=\dfrac{70}{44}=1.591\,\mathrm A\), \(I_2=\dfrac{8(-5)-(-6)(10)}{44}=\dfrac{20}{44}=0.4545\,\mathrm A\).</p>
<p>Current down through \(R_3\): \(I_1-I_2=\)<span class="ans">1.136 A</span>.</p>"""),
    formulas=fgrid([("Number of meshes", r"m=b-n+1"), ("Shared resistor", r"v=R(I_j-I_k)"),
                    ("2×2 Cramer", r"x=\frac{\begin{vmatrix}e&b\\f&d\end{vmatrix}}{ad-bc}"), ("Supermesh", r"I_j-I_k=I_s")]))

# ─────────────────────────── M4 ───────────────────────────
M[4] = dict(
    title="Nodal analysis", short="Nodal analysis", ref="Alexander & Sadiku Ch. 3",
    goals=["Choose a reference node and write KCL at each non-reference node.",
           "Use Millman's theorem for one-node circuits.", "Handle voltage sources with a supernode."],
    lesson=r"""
<p class="lead">Nodal analysis uses node voltages as unknowns. With \(n\) nodes, pick one as reference (ground) and write \(n-1\) KCL equations. It is usually shorter than mesh analysis when the circuit has many parallel branches or current sources.</p>
<h3>1. Steps</h3>
<ol><li>Choose ground (often the node with the most connections).</li>
<li>At each node, sum the currents <b>leaving</b> through resistors: \(\dfrac{V_k-V_j}{R}\), and set equal to source currents entering.</li>
<li>Solve for the node voltages.</li></ol>
""" + F("millman", 380) + r"""
<h3>2. One-node shortcut: Millman's theorem</h3>
<p>For node A above: \(\dfrac{V_A-V_1}{R_1}+\dfrac{V_A}{R_3}+\dfrac{V_A-V_2}{R_2}=0\), so</p>
\[V_A=\frac{\dfrac{V_1}{R_1}+\dfrac{V_2}{R_2}}{\dfrac1{R_1}+\dfrac1{R_2}+\dfrac1{R_3}}\]
<p>Each branch contributes (source ÷ resistance) on top and (1 ÷ resistance) below; a branch with no source contributes 0 on top.</p>
""" + box("tip", "Supernode", r"""<p>A voltage source between two non-reference nodes: enclose both nodes in a supernode, write one KCL for the whole region, and add \(V_j-V_k=V_s\). A voltage source from a node to ground simply fixes that node voltage.</p>""") + box("example", "Worked example", r"""
<p>\(V_1=12\,\mathrm V\), \(R_1=4\,\Omega\), \(V_2=6\,\mathrm V\), \(R_2=2\,\Omega\), \(R_3=4\,\Omega\).</p>
<p>\(V_A=\dfrac{12/4+6/2}{1/4+1/2+1/4}=\dfrac{6}{1}=\)<span class="ans">6 V</span>. Current down \(R_3\): \(6/4=1.5\,\mathrm A\). Note \(V_2\) delivers nothing: \(V_A=V_2\).</p>"""),
    formulas=fgrid([("KCL (leaving)", r"\sum\frac{V_k-V_j}{R}=I_{in}"), ("Millman", r"V_A=\frac{\sum V_k/R_k+\sum I}{\sum 1/R_k}"),
                    ("Unknowns", r"n-1"), ("Supernode", r"V_j-V_k=V_s")]))

# ─────────────────────────── M5 ───────────────────────────
M[5] = dict(
    title="Source transformation and superposition", short="Source transformation, superposition", ref="Alexander & Sadiku Ch. 4",
    goals=["Swap a voltage source with series R for a current source with parallel R, and back.",
           "Find a response by superposition: one independent source at a time.",
           "Know what superposition cannot do (power)."],
    lesson=r"""
<h3>1. Source transformation</h3>
<p>A voltage source \(V_s\) in series with \(R\) is equivalent, at its terminals, to a current source \(I_s=V_s/R\) in parallel with the same \(R\). The arrow of \(I_s\) points toward the + terminal of \(V_s\).</p>
<p>Use it to merge parallel sources (add currents) or series sources (add voltages) and collapse a circuit step by step. An ideal source (no R) cannot be transformed.</p>
<h3>2. Superposition</h3>
<p>In a <b>linear</b> circuit, any voltage or current is the sum of the responses to each independent source acting alone. To turn a source off:</p>
<ul><li>voltage source → <b>short circuit</b> (0 V),</li><li>current source → <b>open circuit</b> (0 A).</li></ul>
<p>Dependent sources are never turned off.</p>
""" + box("trap", "Superposition does not apply to power", r"""<p>\(P=I^2R\) is not linear. Find the total current by superposition first, then compute power. Adding the powers from each source gives the wrong answer unless one of the partial currents is zero.</p>""") + F("millman", 360) + box("example", "Worked example (same circuit as nodal)", r"""
<p>\(V_1=12\,\mathrm V,R_1=4,V_2=6\,\mathrm V,R_2=2,R_3=4\,\Omega\). Current down \(R_3\)?</p>
<p>\(V_1\) alone (\(V_2\) shorted): \(R_2\parallel R_3=1.333\,\Omega\); \(V_A'=12\cdot\frac{1.333}{5.333}=3\,\mathrm V\); \(i'=0.75\,\mathrm A\).</p>
<p>\(V_2\) alone: \(R_1\parallel R_3=2\,\Omega\); \(V_A''=6\cdot\frac{2}{4}=3\,\mathrm V\); \(i''=0.75\,\mathrm A\). Total <span class="ans">1.5 A</span> (matches nodal).</p>"""),
    formulas=fgrid([("V → I", r"I_s=\frac{V_s}{R}\ (\parallel R)"), ("I → V", r"V_s=I_sR\ (\text{series }R)"),
                    ("Superposition", r"x=\sum_k x_k"), ("Turn off", r"V\to\text{short},\ I\to\text{open}")]))

# ─────────────────────────── M6 ───────────────────────────
M[6] = dict(
    title="Thevenin, Norton, maximum power transfer", short="Thevenin, Norton, max power", ref="Alexander & Sadiku Ch. 4",
    goals=["Find \\(V_{Th}\\), \\(R_{Th}\\) and \\(I_N\\) of a two-terminal network.",
           "Use the equivalent to find load current for any \\(R_L\\).",
           "Apply maximum power transfer and find \\(P_{max}\\)."],
    lesson=r"""
<p class="lead">Any linear two-terminal network can be replaced by a voltage source \(V_{Th}\) in series with \(R_{Th}\) (Thevenin), or a current source \(I_N\) in parallel with \(R_N=R_{Th}\) (Norton).</p>
""" + F("thevenin", 380) + r"""
<h3>1. Finding the equivalent</h3>
<ul><li>\(V_{Th}\) = open-circuit voltage at a–b (remove the load).</li>
<li>\(R_{Th}\) = resistance seen from a–b with independent sources turned off. (With dependent sources: \(R_{Th}=V_{oc}/I_{sc}\) or apply a test source.)</li>
<li>\(I_N=I_{sc}=V_{Th}/R_{Th}\).</li></ul>
<p>For the circuit above: \(V_{Th}=V_s\dfrac{R_2}{R_1+R_2}\) (no current flows in \(R_3\) when a–b is open), and \(R_{Th}=(R_1\parallel R_2)+R_3\).</p>
<h3>2. Maximum power transfer</h3>
<p>Once \(V_{Th}\) and \(R_{Th}\) are known, any load \(R_L\) is solved with one line — the Thevenin source, its resistance and the load form a single loop:</p>
\[I_L=\frac{V_{Th}}{R_{Th}+R_L},\qquad V_L=V_{Th}\frac{R_L}{R_{Th}+R_L}\]
<p>This is why Thevenin's theorem is used when the load changes: the rest of the circuit is reduced only once.</p>
<p>A load receives maximum power when \(R_L=R_{Th}\):</p>
\[P_{max}=\frac{V_{Th}^2}{4R_{Th}}\]
<p>At that point efficiency is only 50% (the same power is lost in \(R_{Th}\)).</p>
""" + box("trap", "Common traps", r"""<ul><li>Forgetting \(R_3\) in \(R_{Th}\): it is in series with the terminals.</li>
<li>Using \(V_s\) instead of \(V_{Th}\) in \(P_{max}\).</li><li>\(P_{max}=V^2/(4R)\), not \(V^2/R\) or \(V^2/(2R)\).</li></ul>""") + box("example", "Worked example", r"""
<p>\(V_s=24\,\mathrm V,R_1=6,R_2=12,R_3=2\,\Omega\).</p>
<p>\(V_{Th}=24\cdot\frac{12}{18}=16\,\mathrm V\); \(R_{Th}=4+2=6\,\Omega\); \(I_N=2.667\,\mathrm A\).</p>
<p>\(P_{max}=\dfrac{16^2}{4\cdot6}=\)<span class="ans">10.67 W</span> at \(R_L=6\,\Omega\).</p>"""),
    formulas=fgrid([("Thevenin", r"V_{Th}=V_{oc},\ R_{Th}=\frac{V_{oc}}{I_{sc}}"), ("Norton", r"I_N=\frac{V_{Th}}{R_{Th}}"),
                    ("Load current", r"I_L=\frac{V_{Th}}{R_{Th}+R_L}"), ("Max power", r"R_L=R_{Th},\ P_{max}=\frac{V_{Th}^2}{4R_{Th}}"),
                    ("Efficiency at max", r"\eta=50\%")]))

# ─────────────────────────── M7 ───────────────────────────
M[7] = dict(
    title="Capacitors and inductors", short="Capacitors and inductors", ref="Alexander & Sadiku Ch. 6",
    goals=["Use \\(i=C\\,dv/dt\\) and \\(v=L\\,di/dt\\).", "Combine capacitors and inductors in series and parallel.",
           "Compute stored energy and parallel-plate capacitance.", "Know the DC steady-state behavior (C open, L short)."],
    lesson=r"""
<h3>1. Capacitor</h3>
<p>\(q=Cv\), \(i=C\dfrac{dv}{dt}\), energy \(w=\tfrac12Cv^2\). A parallel-plate capacitor has \(C=\dfrac{\varepsilon_0\varepsilon_rA}{d}\) with \(\varepsilon_0=8.854\times10^{-12}\,\mathrm{F/m}\).</p>
<p>Capacitor voltage cannot change instantly (that would need infinite current). At DC steady state, a capacitor acts as an <b>open circuit</b>.</p>
<h3>2. Inductor</h3>
<p>\(v=L\dfrac{di}{dt}\), energy \(w=\tfrac12Li^2\). Inductor current cannot change instantly. At DC steady state, an inductor acts as a <b>short circuit</b>.</p>
<h3>3. Combinations</h3>
<p>Capacitors combine like conductances: <b>parallel add</b> (\(C_{eq}=C_1+C_2\)), series use the reciprocal rule. Inductors combine like resistors: series add, parallel use the reciprocal rule.</p>
\[C_s=\frac{C_1C_2}{C_1+C_2},\qquad L_p=\frac{L_1L_2}{L_1+L_2}\]
<p>Capacitors in series carry the same charge; the smaller capacitor takes the larger voltage: \(v_1=V\dfrac{C_2}{C_1+C_2}\).</p>
""" + box("trap", "Capacitors are backwards", r"""<p>Series capacitors use the product-over-sum rule (like parallel resistors). Also, \(\tfrac12CV^2\) uses the capacitor voltage, not the source voltage, unless they are the same.</p>""") + box("example", "Worked example", r"""
<p>A \(10\,\mu\mathrm F\) and a \(40\,\mu\mathrm F\) capacitor in series across 100 V.</p>
<p>\(C_s=8\,\mu\mathrm F\); \(Q=800\,\mu\mathrm C\); \(v_{10}=80\,\mathrm V\), \(v_{40}=20\,\mathrm V\). Total energy \(=\tfrac12(8\,\mu)(100^2)=\)<span class="ans">40 mJ</span>.</p>
<p>A ramp \(v=500t\) V across \(2\,\mu\mathrm F\) gives \(i=C\,dv/dt=\)<span class="ans">1 mA</span>.</p>"""),
    formulas=fgrid([("Capacitor", r"q=Cv,\ i=C\frac{dv}{dt}"), ("Inductor", r"v=L\frac{di}{dt}"), ("Energy", r"w_C=\tfrac12Cv^2,\ w_L=\tfrac12Li^2"),
                    ("Parallel plate", r"C=\frac{\varepsilon_0\varepsilon_rA}{d}"), ("C series", r"\frac1{C_s}=\sum\frac1{C_k}"),
                    ("C parallel", r"C_p=\sum C_k"), ("L series", r"L_s=\sum L_k"), ("L parallel", r"\frac1{L_p}=\sum\frac1{L_k}"),
                    ("DC steady state", r"C\to\text{open},\ L\to\text{short}")]))

# ─────────────────────────── M8 ───────────────────────────
M[8] = dict(
    title="First-order RC and RL transients", short="RC / RL transients", ref="Alexander & Sadiku Ch. 7",
    goals=["Find the time constant \\(\\tau=RC\\) or \\(L/R\\) using the Thevenin resistance seen by C or L.",
           "Write \\(x(t)=x(\\infty)+[x(0)-x(\\infty)]e^{-t/\\tau}\\) for any first-order circuit.",
           "Find the time to reach a given level."],
    lesson=r"""
""" + F("rc", 360) + r"""
<h3>1. The one formula</h3>
<p>Every first-order (one C or one L) circuit with DC sources follows</p>
\[x(t)=x(\infty)+\left[x(0^+)-x(\infty)\right]e^{-t/\tau}\]
<p>where \(\tau=R_{Th}C\) or \(\tau=L/R_{Th}\), and \(R_{Th}\) is the resistance seen by the C or L with sources off.</p>
<ul><li><b>Charging</b> from 0: \(v_C(t)=V_s(1-e^{-t/\tau})\). After \(1\tau\): 63.2%; \(5\tau\): 99.3% (treated as fully charged).</li>
<li><b>Discharging</b> from \(V_0\): \(v_C(t)=V_0e^{-t/\tau}\). After \(1\tau\): 36.8% remains.</li>
<li>Charging current: \(i(t)=\dfrac{V_s}{R}e^{-t/\tau}\) (starts at \(V_s/R\), the capacitor acts as a short at \(t=0^+\)).</li></ul>
<h3>2. Time to reach a level</h3>
<p>From \(V_s(1-e^{-t/\tau})=v\): \(t=-\tau\ln\left(1-\dfrac{v}{V_s}\right)\). From \(V_0e^{-t/\tau}=v\): \(t=\tau\ln\dfrac{V_0}{v}\).</p>
""" + box("tip", "RL circuits", r"""<p>Same shape: \(i_L(t)=\dfrac{V_s}{R}(1-e^{-tR/L})\). The inductor acts as an open at \(t=0^+\) (current is 0) and a short at steady state. The inductor voltage \(v_L=V_se^{-t/\tau}\) starts at \(V_s\) and decays.</p>""") + box("example", "Worked example", r"""
<p>\(V_s=20\,\mathrm V\), \(R=10\,\mathrm{k\Omega}\), \(C=47\,\mu\mathrm F\), capacitor initially uncharged.</p>
<p>\(\tau=0.47\,\mathrm s\). At \(t=1\,\mathrm s\): \(v_C=20(1-e^{-1/0.47})=\)<span class="ans">17.62 V</span>. Time to reach 15 V: \(t=-0.47\ln(1-0.75)=\)<span class="ans">0.6516 s</span>.</p>"""),
    formulas=fgrid([("Time constant", r"\tau=R_{Th}C,\ \ \tau=\frac{L}{R_{Th}}"), ("General", r"x(t)=x_\infty+(x_0-x_\infty)e^{-t/\tau}"),
                    ("Charging", r"v_C=V_s(1-e^{-t/\tau})"), ("Discharging", r"v_C=V_0e^{-t/\tau}"),
                    ("Time to level", r"t=\tau\ln\frac{x_0-x_\infty}{x-x_\infty}"), ("RL current", r"i_L=\frac{V_s}{R}(1-e^{-t/\tau})"),
                    ("Milestones", r"1\tau:63.2\%,\ 5\tau:99.3\%")]))

# ─────────────────────────── M9 ───────────────────────────
M[9] = dict(
    title="Second-order RLC transients", short="RLC transients", ref="Alexander & Sadiku Ch. 8",
    goals=["Compute \\(\\alpha\\), \\(\\omega_0\\), \\(\\zeta\\) for series and parallel RLC.",
           "Classify the response: overdamped, critically damped, underdamped.",
           "Find the damped frequency and the roots \\(s_{1,2}\\)."],
    lesson=r"""
""" + F("rlc", 360) + r"""
<h3>1. Characteristic equation</h3>
<p>A circuit with one L and one C gives \(s^2+2\alpha s+\omega_0^2=0\) with roots \(s_{1,2}=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}\).</p>
\[\text{Series: }\alpha=\frac{R}{2L},\qquad \text{Parallel: }\alpha=\frac{1}{2RC},\qquad \omega_0=\frac{1}{\sqrt{LC}}\ \text{(both)}\]
<h3>2. Three cases</h3>
<ul><li>\(\alpha>\omega_0\): <b>overdamped</b>, two real roots, no oscillation.</li>
<li>\(\alpha=\omega_0\): <b>critically damped</b>, repeated root \(-\alpha\), fastest return without overshoot.</li>
<li>\(\alpha<\omega_0\): <b>underdamped</b>, roots \(-\alpha\pm j\omega_d\), with \(\omega_d=\sqrt{\omega_0^2-\alpha^2}\). Response \(e^{-\alpha t}(A_1\cos\omega_dt+A_2\sin\omega_dt)\).</li></ul>
<p>Damping ratio \(\zeta=\alpha/\omega_0\): \(\zeta>1\) over, \(=1\) critical, \(<1\) under.</p>
""" + box("tip", "Critical resistance", r"""<p>Series RLC is critically damped at \(R=2\sqrt{L/C}\); larger R means overdamped. Parallel RLC is critically damped at \(R=\tfrac12\sqrt{L/C}\); <b>smaller</b> R means overdamped (parallel R damps more when it is small).</p>""") + box("example", "Worked example", r"""
<p>Series RLC: \(R=40\,\Omega\), \(L=0.1\,\mathrm H\), \(C=10\,\mu\mathrm F\).</p>
<p>\(\alpha=200\,\mathrm{s^{-1}}\), \(\omega_0=1000\,\mathrm{rad/s}\), \(\zeta=0.2\): underdamped. \(\omega_d=\sqrt{10^6-4\times10^4}=\)<span class="ans">979.8 rad/s</span>. Critical \(R=2\sqrt{0.1/10^{-5}}=200\,\Omega\).</p>"""),
    formulas=fgrid([("Char. equation", r"s^2+2\alpha s+\omega_0^2=0"), ("Roots", r"s=-\alpha\pm\sqrt{\alpha^2-\omega_0^2}"),
                    ("Series α", r"\alpha=\frac{R}{2L}"), ("Parallel α", r"\alpha=\frac{1}{2RC}"), ("Resonant", r"\omega_0=\frac1{\sqrt{LC}}"),
                    ("Damped", r"\omega_d=\sqrt{\omega_0^2-\alpha^2}"), ("Damping ratio", r"\zeta=\frac{\alpha}{\omega_0}"),
                    ("Critical R (series)", r"R_c=2\sqrt{L/C}")]))

# ─────────────────────────── M10 ───────────────────────────
M[10] = dict(
    title="Mixed DC network problems (board drill)", short="DC problems drill", ref="Board-style problems",
    goals=["Use the Wheatstone bridge balance condition and find unbalanced output.",
           "Size ammeter shunts and voltmeter multipliers.", "Handle sources with internal resistance and batteries in series/parallel.",
           "Pick the fastest method for a given circuit."],
    lesson=r"""
<p class="lead">Board problems mix the earlier modules. This module covers the classic instrument and source problems and a method-picking checklist.</p>
<h3>1. Wheatstone bridge</h3>
""" + F("bridge", 320) + r"""
<p>Balanced (galvanometer reads zero) when \(\dfrac{R_1}{R_3}=\dfrac{R_2}{R_x}\), so \(R_x=\dfrac{R_2R_3}{R_1}\). Unbalanced, the open-circuit voltage between c and d is \(V\left(\dfrac{R_3}{R_1+R_3}-\dfrac{R_x}{R_2+R_x}\right)\).</p>
<h3>2. Meters</h3>
<p>A meter movement has full-scale current \(I_m\) and resistance \(R_m\).</p>
<ul><li><b>Ammeter shunt</b> (parallel) to read \(I\) full scale: \(R_{sh}=\dfrac{I_mR_m}{I-I_m}\).</li>
<li><b>Voltmeter multiplier</b> (series) to read \(V\) full scale: \(R_s=\dfrac{V}{I_m}-R_m\). Sensitivity \(=1/I_m\) in Ω/V.</li></ul>
<h3>3. Real sources</h3>
<p>A battery with emf \(E\) and internal resistance \(r\) gives terminal voltage \(V=E-Ir\) under load, \(I=\dfrac{E}{r+R_L}\). Maximum power to the load is \(E^2/(4r)\) at \(R_L=r\). \(n\) identical cells in series: \(nE\), \(nr\); in parallel: \(E\), \(r/n\).</p>
""" + box("tip", "Method checklist", r"""<ul><li>Need one branch current in a ladder? Thevenin or current divider.</li>
<li>Many parallel branches, one or two unknown nodes? Nodal / Millman.</li>
<li>Few windows, many series elements? Mesh.</li><li>Several independent sources and one response? Superposition.</li></ul>""") + box("example", "Worked example", r"""
<p>A 1 mA, 100 Ω movement. Shunt for 1 A: \(R_{sh}=\dfrac{10^{-3}\cdot100}{0.999}=\)<span class="ans">0.1001 Ω</span>. Multiplier for 50 V: \(R_s=50/10^{-3}-100=\)<span class="ans">49.9 kΩ</span>.</p>"""),
    formulas=fgrid([("Bridge balance", r"R_x=\frac{R_2R_3}{R_1}"), ("Bridge output", r"V_{cd}=V\Big(\frac{R_3}{R_1+R_3}-\frac{R_x}{R_2+R_x}\Big)"),
                    ("Ammeter shunt", r"R_{sh}=\frac{I_mR_m}{I-I_m}"), ("Voltmeter", r"R_s=\frac{V}{I_m}-R_m"),
                    ("Terminal voltage", r"V=E-Ir"), ("Cells", r"\text{series: }nE,nr;\ \text{parallel: }E,\tfrac rn")]))

r"""Circuits 2 (ELEN 014) lesson text. Board scope: PRC TOS ELEX-2.x (AC circuits), ELEX-3.3 (coupled circuits).
References: Alexander & Sadiku, Fundamentals of Electric Circuits; Hayt, Kemmerly & Durbin; Boylestad, Introductory Circuit Analysis.
"""
from common import box, fgrid

F = lambda name, w=360: f'<div class="fig"><img src="content/circuits2/fig/{name}.svg" alt="{name}" style="max-width:{w}px"></div>'
M = {}

M[1] = dict(title="Sinusoids and phasors", short="Sinusoids, phasors", ref="Alexander & Sadiku Ch. 9",
  goals=["Read amplitude, frequency, period and phase from \\(v=V_m\\sin(\\omega t+\\phi)\\).",
         "Find rms, average, form factor and peak factor.", "Convert between time functions and phasors; add sinusoids with phasors."],
  lesson=r"""
<h3>1. The sinusoid</h3>
<p>\(v(t)=V_m\sin(\omega t+\phi)\): amplitude \(V_m\), angular frequency \(\omega=2\pi f\) (rad/s), period \(T=1/f\), phase \(\phi\). A cosine leads the sine of the same argument by 90°: \(\cos x=\sin(x+90^\circ)\).</p>
<p>Phase difference: \(v_1\) <b>leads</b> \(v_2\) if \(\phi_1>\phi_2\) (same function, same frequency). Convert both to sin (or both to cos) and make amplitudes positive first (\(-\sin x=\sin(x\pm180^\circ)\)).</p>
<h3>2. Effective (rms) and average values</h3>
<p>For a sinusoid: \(V_{rms}=V_m/\sqrt2=0.7071V_m\); half-cycle average \(V_{avg}=2V_m/\pi=0.6366V_m\) (full-cycle average is 0). Form factor \(=V_{rms}/V_{avg}=1.111\); peak (crest) factor \(=V_m/V_{rms}=1.414\). Wall outlets are rated in rms: 230 V rms has a 325.3 V peak.</p>
""" + box("tip", "Other waveforms", r"""<ul><li>Square wave \(\pm V_m\): \(V_{rms}=V_m\).</li><li>Triangle / sawtooth: \(V_{rms}=V_m/\sqrt3\).</li><li>Half-wave rectified sine: \(V_{rms}=V_m/2\), \(V_{dc}=V_m/\pi\). Full-wave: \(V_{rms}=V_m/\sqrt2\), \(V_{dc}=2V_m/\pi\).</li></ul>""") + r"""
<h3>3. Phasors</h3>
<p>A phasor carries magnitude and phase of a sinusoid at a known frequency: \(V_m\sin(\omega t+\phi)\leftrightarrow \mathbf V=V\angle\phi\). Use either amplitude or rms magnitudes, but stay consistent. Polar \(A\angle\theta\) ↔ rectangular \(A\cos\theta+jA\sin\theta\). Multiply/divide in polar, add/subtract in rectangular.</p>
<p>Derivative ↔ multiply by \(j\omega\); integral ↔ divide by \(j\omega\).</p>
""" + box("example", "Worked example", r"""
<p>Add \(v_1=10\sin(\omega t+30^\circ)\) and \(v_2=20\sin(\omega t-45^\circ)\).</p>
<p>\(10\angle30^\circ=8.660+j5\); \(20\angle-45^\circ=14.142-j14.142\). Sum \(=22.802-j9.142=24.57\angle-21.85^\circ\).</p>
<p>So \(v=\)<span class="ans">\(24.57\sin(\omega t-21.85^\circ)\)</span>. (Amplitudes do not simply add: 10 + 20 = 30 is wrong.)</p>"""),
  formulas=fgrid([("Angular frequency", r"\omega=2\pi f=\frac{2\pi}{T}"), ("rms (sine)", r"V_{rms}=\frac{V_m}{\sqrt2}"), ("Average (half cycle)", r"V_{avg}=\frac{2V_m}{\pi}"),
                  ("Form / peak factor", r"1.111,\ 1.414"), ("Polar ↔ rect", r"A\angle\theta=A\cos\theta+jA\sin\theta"), ("Calculus", r"\frac{d}{dt}\to j\omega")]))

M[2] = dict(title="Impedance and admittance", short="Impedance, admittance", ref="Alexander & Sadiku Ch. 9",
  goals=["Write \\(Z_R, Z_L, Z_C\\) and combine them in series and parallel.", "Find \\(|Z|\\), phase angle and power factor; tell leading from lagging.",
         "Convert between impedance and admittance."],
  lesson=r"""
<h3>1. Element impedances</h3>
\[Z_R=R,\qquad Z_L=j\omega L=jX_L,\qquad Z_C=\frac{1}{j\omega C}=-jX_C\]
<p>with \(X_L=2\pi fL\) (grows with \(f\)) and \(X_C=\dfrac1{2\pi fC}\) (falls with \(f\)). Voltage leads current by 90° in an inductor (ELI) and lags it by 90° in a capacitor (ICE).</p>
""" + F("series_rlc", 330) + r"""
<h3>2. Series and parallel</h3>
<p>Impedances combine like resistances. Series RLC: \(Z=R+j(X_L-X_C)\), \(|Z|=\sqrt{R^2+(X_L-X_C)^2}\), \(\theta=\tan^{-1}\dfrac{X_L-X_C}{R}\). Positive \(\theta\): inductive, current lags. Negative: capacitive, current leads. Power factor \(=\cos\theta\).</p>
<h3>3. Admittance</h3>
<p>\(Y=1/Z=G+jB\) (siemens): conductance \(G\), susceptance \(B\). Parallel admittances add. For \(Z=R+jX\): \(G=\dfrac{R}{R^2+X^2}\), \(B=\dfrac{-X}{R^2+X^2}\). Note \(G\ne1/R\) unless \(X=0\).</p>
""" + box("trap", "Traps", r"""<ul><li>Using degrees vs radians in \(\omega\): \(\omega=2\pi f\) rad/s.</li><li>\(X_C\) uses \(1/(2\pi fC)\); forgetting \(\mu\) (\(10^{-6}\)) is the most common slip.</li><li>In a parallel circuit, the branch with the <i>smaller</i> reactance dominates.</li></ul>""") + box("example", "Worked example", r"""
<p>\(R=30\,\Omega\), \(L=0.1\,\mathrm H\), \(C=100\,\mu\mathrm F\) in series at 60 Hz, 120 V.</p>
<p>\(X_L=37.70\), \(X_C=26.53\,\Omega\); \(Z=30+j11.17=32.01\angle20.43^\circ\,\Omega\) (inductive). \(I=120/32.01=\)<span class="ans">3.749 A</span>, lagging by 20.43°; pf \(=0.937\) lagging.</p>
<p>\(Y=1/Z=0.03124\angle-20.43^\circ=0.02927-j0.01090\,\mathrm S\).</p>"""),
  formulas=fgrid([("Inductor", r"Z_L=j2\pi fL"), ("Capacitor", r"Z_C=\frac{-j}{2\pi fC}"), ("Series RLC", r"Z=R+j(X_L-X_C)"),
                  ("Angle", r"\theta=\tan^{-1}\frac{X}{R}"), ("Admittance", r"Y=\frac1Z=G+jB"), ("Parallel", r"Y_{eq}=\sum Y_k")]))

M[3] = dict(title="AC mesh and nodal analysis", short="AC mesh and nodal", ref="Alexander & Sadiku Ch. 10",
  goals=["Write mesh and node equations with complex impedances.", "Solve 2×2 complex systems with a calculator.", "Use phasor KVL/KCL."],
  lesson=r"""
<p class="lead">Every DC method carries over to AC once resistances become impedances and sources become phasors. KVL and KCL hold for phasors.</p>
""" + F("ac_mesh", 360) + r"""
<h3>1. Mesh</h3>
\[\begin{aligned}(Z_1+Z_3)I_1-Z_3I_2&=V_1\\-Z_3I_1+(Z_2+Z_3)I_2&=-V_2\end{aligned}\]
<p>Solve with Cramer's rule in complex arithmetic, or a calculator's complex equation mode. Cramer's rule is the same as in DC, with complex numbers: \(x=\dfrac{\Delta_x}{\Delta}\), where \(\Delta\) is the determinant of the impedance matrix and \(\Delta_x\) is that determinant with the unknown's column replaced by the source column. The current down \(Z_3\) is \(I_1-I_2\).</p>
<h3>2. Nodal / Millman</h3>
<p>Same as DC with admittances: \(V_A=\dfrac{\sum V_k/Z_k}{\sum 1/Z_k}\).</p>
""" + box("tip", "Calculator workflow", r"""<p>Keep everything in rectangular form while adding; switch to polar only to multiply/divide or to report. Set the calculator to degrees. Store intermediate results in memory to avoid rounding.</p>""") + box("example", "Worked example", r"""
<p>Divider: \(10\angle0^\circ\,\mathrm V\) through \(Z_1=2\,\Omega\) to node A, \(Z_3=-j2\,\Omega\) from A to ground.</p>
<p>\(V_A=10\dfrac{-j2}{2-j2}=5-j5=\)<span class="ans">\(7.071\angle-45^\circ\,\mathrm V\)</span>.</p>"""),
  formulas=fgrid([("Phasor KVL", r"\sum \mathbf V=0"), ("Phasor KCL", r"\sum\mathbf I=0"), ("Millman", r"V_A=\frac{\sum V_k/Z_k}{\sum1/Z_k}"),
                  ("Cramer", r"x=\frac{\Delta_x}{\Delta}")]))

M[4] = dict(title="AC network theorems", short="AC theorems", ref="Alexander & Sadiku Ch. 10",
  goals=["Find Thevenin/Norton equivalents with impedances.", "Apply superposition to sources of different frequency.",
         "Use maximum average power transfer: \\(Z_L=Z_{Th}^*\\)."],
  lesson=r"""
""" + F("ac_thev", 330) + r"""
<h3>1. Thevenin and Norton</h3>
<p>Exactly as in DC: \(V_{Th}=V_{oc}\), \(Z_{Th}\) = impedance at a–b with sources off, \(I_N=V_{Th}/Z_{Th}\). For the circuit above, \(V_{Th}=V_s\dfrac{Z_2}{Z_1+Z_2}\) and \(Z_{Th}=Z_1\parallel Z_2\).</p>
<h3>2. Superposition with different frequencies</h3>
<p>Sources at different frequencies <b>must</b> be handled by superposition: each has its own impedances (\(X_L\), \(X_C\) change). Add the results in the <b>time domain</b>, never as phasors. A DC source: \(\omega=0\), so L is a short and C an open.</p>
<h3>3. Maximum average power transfer</h3>
<p>With \(Z_{Th}=R_{Th}+jX_{Th}\), the load gets maximum power when \(Z_L=Z_{Th}^*=R_{Th}-jX_{Th}\):</p>
\[P_{max}=\frac{|V_{Th}|^2}{4R_{Th}}\ \ (V_{Th}\text{ rms})\]
<p>If the load must be purely resistive: \(R_L=|Z_{Th}|\).</p>
""" + box("example", "Worked example", r"""
<p>\(V_s=20\angle0^\circ\,\mathrm V\) rms, \(Z_1=3+j4\,\Omega\), \(Z_2=-j10\,\Omega\).</p>
<p>\(V_{Th}=20\dfrac{-j10}{3-j6}=26.67-j13.33=29.81\angle-26.57^\circ\,\mathrm V\). \(Z_{Th}=\dfrac{(3+j4)(-j10)}{3-j6}=6.667+j3.333\,\Omega\).</p>
<p>Best load \(Z_L=6.667-j3.333\,\Omega\); \(P_{max}=\dfrac{29.81^2}{4(6.667)}=\)<span class="ans">33.33 W</span>.</p>"""),
  formulas=fgrid([("Thevenin", r"V_{Th}=V_{oc},\ Z_{Th}"), ("Norton", r"I_N=\frac{V_{Th}}{Z_{Th}}"), ("Max power", r"Z_L=Z_{Th}^*"),
                  ("P max", r"P=\frac{|V_{Th}|^2}{4R_{Th}}"), ("Resistive load only", r"R_L=|Z_{Th}|")]))

M[5] = dict(title="AC power and power factor correction", short="AC power, pf correction", ref="Alexander & Sadiku Ch. 11",
  goals=["Compute P, Q, S and pf; draw the power triangle.", "Use complex power \\(S=VI^*\\).", "Size a capacitor for power factor correction."],
  lesson=r"""
<h3>1. Power triangle</h3>
<p>With rms \(V\), \(I\) and angle \(\theta=\theta_v-\theta_i\):</p>
\[P=VI\cos\theta\ (\mathrm W),\quad Q=VI\sin\theta\ (\mathrm{var}),\quad |S|=VI\ (\mathrm{VA}),\quad S=P+jQ=\mathbf V\mathbf I^*\]
<p>\(Q>0\): inductive (lagging pf). \(Q<0\): capacitive (leading). Only resistors consume average power: \(P=I^2R\); reactances store and return energy: \(Q=I^2X\).</p>
<h3>2. Power factor correction</h3>
<p>A capacitor in parallel supplies \(Q_C\), reducing the line current without changing \(P\):</p>
\[Q_C=P(\tan\theta_1-\tan\theta_2),\qquad C=\frac{Q_C}{\omega V^2}\]
""" + box("tip", "Why correct pf", r"""<p>Lower current for the same real power: smaller cables, lower \(I^2R\) losses, less voltage drop, and no utility penalty. The kW stay the same; kVA and kvar go down.</p>""") + box("trap", "Traps", r"""<ul><li>\(S=VI^*\) uses the conjugate of current.</li><li>Loads in parallel: add P's and Q's, not kVA's (unless same pf).</li><li>\(C=Q_C/(\omega V^2)\) uses the voltage across the capacitor.</li></ul>""") + box("example", "Worked example", r"""
<p>A 10 kW load at 0.8 pf lagging on 230 V, 60 Hz is corrected to 0.95 lagging.</p>
<p>\(Q_1=10\tan(36.87^\circ)=7.5\,\mathrm{kvar}\); \(Q_2=10\tan(18.19^\circ)=3.287\,\mathrm{kvar}\); \(Q_C=4.213\,\mathrm{kvar}\).</p>
<p>\(C=\dfrac{4213}{(2\pi60)(230^2)}=\)<span class="ans">211.3 µF</span>. Line current drops from 54.35 A to 45.77 A.</p>"""),
  formulas=fgrid([("Real power", r"P=VI\cos\theta=I^2R"), ("Reactive", r"Q=VI\sin\theta=I^2X"), ("Apparent", r"|S|=VI=\sqrt{P^2+Q^2}"),
                  ("Complex", r"S=\mathbf V\mathbf I^*"), ("pf", r"\cos\theta=\frac PS"), ("Correction", r"Q_C=P(\tan\theta_1-\tan\theta_2)"),
                  ("Capacitor", r"C=\frac{Q_C}{\omega V^2}")]))

M[6] = dict(title="Series and parallel resonance", short="Resonance, Q, bandwidth", ref="Alexander & Sadiku Ch. 14",
  goals=["Find the resonant frequency of series and parallel LC circuits.", "Compute Q, bandwidth and half-power frequencies.",
         "Know circuit behavior at, below and above resonance."],
  lesson=r"""
<h3>1. Series resonance</h3>
<p>At \(\omega_0=1/\sqrt{LC}\), \(X_L=X_C\): \(Z=R\) (minimum), current is maximum and in phase with the source.</p>
\[Q_s=\frac{\omega_0L}{R}=\frac{1}{R}\sqrt{\frac LC},\qquad BW=\frac{f_0}{Q}=\frac{R}{2\pi L}\]
<p>At resonance \(V_L=V_C=QV_s\): the reactive voltages can far exceed the source (voltage magnification). Half-power frequencies: \(f_{1,2}\approx f_0\mp BW/2\) for high Q; exactly \(f_0=\sqrt{f_1f_2}\).</p>
""" + F("parallel_rlc", 330) + r"""
<h3>2. Parallel resonance</h3>
<p>Ideal parallel RLC: same \(\omega_0\); \(Z=R\) is <b>maximum</b>, line current minimum. \(Q_p=\dfrac{R}{\omega_0L}=R\sqrt{\dfrac CL}\), \(BW=\dfrac{1}{2\pi RC}\). Branch currents are \(Q\) times the line current (current magnification).</p>
""" + box("tip", "Below and above resonance", r"""<p>Series RLC: below \(f_0\) capacitive, above \(f_0\) inductive. Parallel RLC: the opposite (below inductive, above capacitive).</p>""") + box("example", "Worked example", r"""
<p>Series: \(R=10\,\Omega\), \(L=10\,\mathrm{mH}\), \(C=0.1\,\mu\mathrm F\).</p>
<p>\(\omega_0=31\,623\,\mathrm{rad/s}\), \(f_0=\)<span class="ans">5033 Hz</span>; \(Q=31.62\); \(BW=159.2\,\mathrm{Hz}\). With 1 V applied, \(V_C=31.6\,\mathrm V\).</p>"""),
  formulas=fgrid([("Resonance", r"f_0=\frac{1}{2\pi\sqrt{LC}}"), ("Series Q", r"Q=\frac{\omega_0L}{R}=\frac1R\sqrt{\frac LC}"), ("Parallel Q", r"Q=R\sqrt{\frac CL}"),
                  ("Bandwidth", r"BW=\frac{f_0}{Q}"), ("Series BW", r"BW=\frac{R}{2\pi L}"), ("Half-power", r"f_0=\sqrt{f_1f_2}")]))

M[7] = dict(title="Three-phase systems", short="Three-phase", ref="Alexander & Sadiku Ch. 12",
  goals=["Relate line and phase quantities in Y and Δ.", "Compute three-phase P, Q, S for balanced loads.", "Use the two-wattmeter method."],
  lesson=r"""
<h3>1. Balanced Y and Δ</h3>
<p>Phase sequence abc: phases 120° apart. <b>Wye</b>: \(V_L=\sqrt3V_p\) (line voltage leads its phase voltage by 30°), \(I_L=I_p\). <b>Delta</b>: \(V_L=V_p\), \(I_L=\sqrt3I_p\) (lags by 30°).</p>
""" + F("wye", 220) + r"""
\[P=3V_pI_p\cos\theta=\sqrt3V_LI_L\cos\theta,\quad Q=\sqrt3V_LI_L\sin\theta,\quad |S|=\sqrt3V_LI_L\]
<p>\(\theta\) is the angle of the per-phase load impedance. A balanced Δ load \(Z_\Delta\) equals a Y load \(Z_Y=Z_\Delta/3\). Solve on a per-phase Y basis.</p>
<h3>2. Two-wattmeter method</h3>
<p>Total power \(P=W_1+W_2\) (any 3-wire load). For balanced loads, \(\tan\theta=\sqrt3\dfrac{W_2-W_1}{W_1+W_2}\). At pf 0.5 one meter reads zero; below 0.5 one reads negative.</p>
""" + box("example", "Worked example", r"""
<p>400 V (line) supplies a balanced Y load of \(8+j6\,\Omega\) per phase.</p>
<p>\(V_p=230.9\,\mathrm V\); \(|Z|=10\,\Omega\); \(I_L=23.09\,\mathrm A\); pf \(=0.8\). \(P=3(23.09^2)(8)=\)<span class="ans">12.80 kW</span>; \(|S|=16.0\,\mathrm{kVA}\).</p>"""),
  formulas=fgrid([("Wye", r"V_L=\sqrt3V_p,\ I_L=I_p"), ("Delta", r"V_L=V_p,\ I_L=\sqrt3I_p"), ("Power", r"P=\sqrt3V_LI_L\cos\theta"),
                  ("Δ→Y", r"Z_Y=Z_\Delta/3"), ("Two wattmeters", r"P=W_1+W_2"), ("pf from wattmeters", r"\tan\theta=\sqrt3\frac{W_2-W_1}{W_1+W_2}")]))

M[8] = dict(title="Magnetically coupled circuits and transformers", short="Coupled circuits, transformers", ref="Alexander & Sadiku Ch. 13",
  goals=["Use mutual inductance and the dot convention.", "Combine coupled inductors (aiding/opposing).", "Apply ideal transformer ratios and reflected impedance."],
  lesson=r"""
<h3>1. Mutual inductance</h3>
<p>\(M=k\sqrt{L_1L_2}\), \(0\le k\le1\). Dot convention: current entering a dotted terminal produces a voltage positive at the dotted terminal of the other coil (\(+M\,di/dt\)).</p>
<p>Coupled coils in series: aiding \(L=L_1+L_2+2M\), opposing \(L=L_1+L_2-2M\). So \(M=\dfrac{L_{aid}-L_{opp}}{4}\). Stored energy \(w=\tfrac12L_1i_1^2+\tfrac12L_2i_2^2\pm Mi_1i_2\).</p>
<h3>2. Ideal transformer</h3>
\[\frac{V_2}{V_1}=\frac{N_2}{N_1},\qquad \frac{I_2}{I_1}=\frac{N_1}{N_2},\qquad Z_{in}=Z_L\left(\frac{N_1}{N_2}\right)^2\]
<p>Power in = power out; VA rating is the same on both sides. A step-down transformer makes a small load look large to the source: used for impedance matching.</p>
""" + box("tip", "Matching with a transformer", r"""<p>To make \(R_L\) look like \(R_s\): \(\dfrac{N_1}{N_2}=\sqrt{\dfrac{R_s}{R_L}}\). Example: 8 Ω speaker on an 800 Ω amplifier needs 10:1.</p>""") + box("example", "Worked example", r"""
<p>A 10:1 transformer has 240 V on the primary and 8 Ω on the secondary.</p>
<p>\(V_2=24\,\mathrm V\); \(I_2=3\,\mathrm A\); \(I_1=0.3\,\mathrm A\); \(Z_{in}=8(10)^2=\)<span class="ans">800 Ω</span>. Power: 72 W on both sides.</p>"""),
  formulas=fgrid([("Mutual", r"M=k\sqrt{L_1L_2}"), ("Series aiding", r"L_1+L_2+2M"), ("Series opposing", r"L_1+L_2-2M"),
                  ("Voltage ratio", r"\frac{V_2}{V_1}=\frac{N_2}{N_1}"), ("Current ratio", r"\frac{I_2}{I_1}=\frac{N_1}{N_2}"), ("Reflected", r"Z_{in}=Z_L\left(\tfrac{N_1}{N_2}\right)^2")]))

M[9] = dict(title="Frequency response and transfer functions", short="Frequency response", ref="Alexander & Sadiku Ch. 14",
  goals=["Write \\(H(j\\omega)\\) for RC and RL filters.", "Find cutoff frequency, gain in dB and phase.", "Sketch Bode plots from poles and zeros."],
  lesson=r"""
""" + F("lowpass", 300) + r"""
<h3>1. First-order filters</h3>
<p>RC lowpass: \(H(j\omega)=\dfrac{1}{1+j\omega RC}\), cutoff \(f_c=\dfrac1{2\pi RC}\). Magnitude \(|H|=\dfrac{1}{\sqrt{1+(f/f_c)^2}}\), phase \(-\tan^{-1}(f/f_c)\). At \(f_c\): \(|H|=0.7071\) (−3 dB), −45°.</p>
<p>RC highpass (output across R): \(H=\dfrac{j\omega RC}{1+j\omega RC}\), same \(f_c\). RL lowpass (output across R): \(f_c=\dfrac{R}{2\pi L}\).</p>
<h3>2. Decibels and Bode plots</h3>
<p>\(H_{dB}=20\log_{10}|H|\) (voltage ratio), \(10\log_{10}\) for power ratio. Each pole adds a slope of −20 dB/decade (−6 dB/octave) beyond its corner and −90° total phase; each zero adds +20 dB/decade and +90°.</p>
""" + box("trap", "Traps", r"""<ul><li>Voltage ratio uses 20 log, power ratio 10 log.</li><li>The −3 dB point is where power halves, i.e. voltage is 0.707.</li></ul>""") + box("example", "Worked example", r"""
<p>RC lowpass, \(R=1\,\mathrm{k\Omega}\), \(C=0.1\,\mu\mathrm F\), at 5 kHz.</p>
<p>\(f_c=1592\,\mathrm{Hz}\); \(f/f_c=3.142\); \(|H|=0.3033=\)<span class="ans">−10.36 dB</span>, phase −72.34°.</p>"""),
  formulas=fgrid([("RC cutoff", r"f_c=\frac{1}{2\pi RC}"), ("RL cutoff", r"f_c=\frac{R}{2\pi L}"), ("Lowpass gain", r"|H|=\frac{1}{\sqrt{1+(f/f_c)^2}}"),
                  ("Phase", r"\phi=-\tan^{-1}\frac{f}{f_c}"), ("Decibels", r"20\log_{10}\frac{V_2}{V_1}"), ("Slope", r"\pm20\,\mathrm{dB/decade}")]))

M[10] = dict(title="Two-port networks", short="Two-port networks", ref="Alexander & Sadiku Ch. 19",
  goals=["Find z, y, h and ABCD parameters of simple networks.", "Convert between parameter sets.", "Recognize reciprocal and symmetric two-ports."],
  lesson=r"""
<p class="lead">A two-port is described by two equations linking \(V_1,I_1,V_2,I_2\) (both currents defined <i>into</i> the ports).</p>
<h3>1. The four sets</h3>
<ul><li><b>z</b> (open-circuit impedance): \(V_1=z_{11}I_1+z_{12}I_2\), \(V_2=z_{21}I_1+z_{22}I_2\). Find each with the other port open.</li>
<li><b>y</b> (short-circuit admittance): \(I_1=y_{11}V_1+y_{12}V_2\), \(I_2=y_{21}V_1+y_{22}V_2\). \([y]=[z]^{-1}\).</li>
<li><b>h</b> (hybrid): \(V_1=h_{11}I_1+h_{12}V_2\), \(I_2=h_{21}I_1+h_{22}V_2\). Used for transistors: \(h_{ie}\) (Ω), \(h_{fe}\) (current gain).</li>
<li><b>ABCD</b> (transmission): \(V_1=AV_2-BI_2\), \(I_1=CV_2-DI_2\). Cascaded two-ports multiply their ABCD matrices.</li></ul>
<h3>2. T network</h3>
<p>Series arms \(Z_a\) (port 1 side), \(Z_b\) (port 2 side), shunt \(Z_c\): \(z_{11}=Z_a+Z_c\), \(z_{22}=Z_b+Z_c\), \(z_{12}=z_{21}=Z_c\).</p>
<p>Reciprocal: \(z_{12}=z_{21}\), \(y_{12}=y_{21}\), \(h_{12}=-h_{21}\), \(AD-BC=1\). Symmetric: also \(z_{11}=z_{22}\) (\(A=D\)).</p>
""" + box("tip", "Conversions from z", r"""<p>\(\Delta_z=z_{11}z_{22}-z_{12}z_{21}\). \(y_{11}=z_{22}/\Delta_z\), \(y_{12}=-z_{12}/\Delta_z\), \(y_{22}=z_{11}/\Delta_z\). \(A=z_{11}/z_{21}\), \(B=\Delta_z/z_{21}\), \(C=1/z_{21}\), \(D=z_{22}/z_{21}\). \(h_{11}=\Delta_z/z_{22}\), \(h_{21}=-z_{21}/z_{22}\).</p>""") + box("example", "Worked example", r"""
<p>T network: \(Z_a=2\), \(Z_b=4\), \(Z_c=6\,\Omega\). \(z_{11}=8\), \(z_{22}=10\), \(z_{12}=z_{21}=6\); \(\Delta_z=44\).</p>
<p>\(y_{11}=10/44=\)<span class="ans">0.2273 S</span>, \(y_{12}=-0.1364\,\mathrm S\). \(A=1.333\), \(B=7.333\,\Omega\), \(C=0.1667\,\mathrm S\), \(D=1.667\); \(AD-BC=1\) ✓.</p>"""),
  formulas=fgrid([("z", r"V_1=z_{11}I_1+z_{12}I_2"), ("y", r"[y]=[z]^{-1}"), ("h", r"V_1=h_{11}I_1+h_{12}V_2"), ("ABCD", r"V_1=AV_2-BI_2"),
                  ("T network", r"z_{11}=Z_a+Z_c,\ z_{12}=Z_c"), ("Reciprocal", r"AD-BC=1"), ("Cascade", r"[T]=[T_1][T_2]")]))

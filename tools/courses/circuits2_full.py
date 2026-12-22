r"""Circuits 2 (ELEN 014) — full lesson text, one entry per module (modules 1–5).
Every formula on the module's formula sheet (circuits2_sheets.py) is explained here, in the same notation.
References: Alexander & Sadiku, Fundamentals of Electric Circuits; Hayt, Kemmerly & Durbin; Boylestad."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

F = lambda name, w=360, cap="": (f'<div class="fig"><img src="content/circuits2/fig/{name}.svg" alt="{name.replace("_", " ")}" style="max-width:{w}px">'
                                 + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")
L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Circuits 1 dealt with constant (DC) sources. Power systems, audio, radio and almost every signal you will meet in ECE are "
  r"<b>alternating</b>: they rise and fall periodically. The simplest and most important periodic signal is the sinusoid, because "
  r"any other periodic waveform can be built from sinusoids (Fourier), and a linear circuit driven by a sinusoid responds with a "
  r"sinusoid of the <i>same frequency</i> — only the amplitude and phase change. Phasors are the bookkeeping tool that tracks just "
  r"those two numbers."),
sec("1. The sinusoid and its parts",
  p(r"A sinusoidal voltage is written"),
  eq(r"v(t) = V_m\sin(\omega t + \phi)"),
  where(("V_m", "amplitude (peak value), in volts"), (r"\omega", "angular frequency, in rad/s"),
        (r"\phi", "phase angle, in degrees or radians"), ("t", "time, in seconds")),
  p(r"The angular frequency, the ordinary frequency \(f\) (in hertz, cycles per second) and the period \(T\) (seconds per cycle) are tied together by"),
  eq(r"\omega = 2\pi f = \frac{2\pi}{T},\qquad T = \frac1f"),
  p(r"For example \(v = 170\sin(377t + 30^\circ)\) has \(V_m = 170\) V, \(\omega = 377\) rad/s, so \(f = 377/2\pi = 60\) Hz and \(T = 16.67\) ms."),
  p(r"Sine and cosine are the same curve shifted by a quarter cycle. The identities you will use most are"),
  eq(r"\cos x = \sin(x + 90^\circ),\qquad -\sin x = \sin(x \pm 180^\circ),\qquad -\cos x = \cos(x \pm 180^\circ)")),
sec("2. Leading and lagging",
  p(r"Two sinusoids of the same frequency can be compared by phase. Write both as the same function (both \(\sin\) or both \(\cos\)) "
    r"with positive amplitudes, then compare angles: the one with the larger phase angle <b>leads</b> — it reaches its peak first."),
  eq(r"v_1 = V_1\sin(\omega t + \phi_1),\quad v_2 = V_2\sin(\omega t + \phi_2):\qquad \phi_1 > \phi_2 \;\Rightarrow\; v_1 \text{ leads } v_2 \text{ by } \phi_1 - \phi_2"),
  p(r"For example, \(i = 5\cos(\omega t - 10^\circ) = 5\sin(\omega t + 80^\circ)\) leads \(v = 8\sin(\omega t + 20^\circ)\) by \(60^\circ\).")),
sec("3. Effective (rms) and average values",
  p(r"A resistor heated by an AC current gets as hot as it would with some steady DC current. That equivalent DC value is the "
    r"<b>effective</b> or <b>root-mean-square</b> (rms) value — the square root of the mean of the square over one period:"),
  eq(r"V_{rms} = \sqrt{\frac1T\int_0^T v^2\,dt}"),
  p(r"For a sinusoid this gives"),
  eq(r"V_{rms} = \frac{V_m}{\sqrt2} = 0.7071\,V_m"),
  p(r"The average over a full cycle is zero (the positive and negative halves cancel), so the useful average is over a half cycle:"),
  eq(r"V_{avg} = \frac{2V_m}{\pi} = 0.6366\,V_m"),
  p(r"Two ratios describe a waveform's shape:"),
  eq(r"\text{form factor} = \frac{V_{rms}}{V_{avg}} = 1.111,\qquad \text{peak (crest) factor} = \frac{V_m}{V_{rms}} = 1.414"),
  p(r"AC meters and nameplates give rms values: a 230 V outlet has a peak of \(230\sqrt2 = 325.3\) V."),
  tbl(["Waveform (peak \\(V_m\\))", "rms", "average (dc value)"],
      ["sine", r"\(V_m/\sqrt2\)", r"\(2V_m/\pi\) (half cycle)"],
      ["square \\(\\pm V_m\\)", r"\(V_m\)", r"\(V_m\) (half cycle)"],
      ["triangle / sawtooth", r"\(V_m/\sqrt3\)", r"\(V_m/2\) (half cycle)"],
      ["half-wave rectified sine", r"\(V_m/2\)", r"\(V_m/\pi\)"],
      ["full-wave rectified sine", r"\(V_m/\sqrt2\)", r"\(2V_m/\pi\)"])),
sec("4. Complex numbers, the tool behind phasors",
  p(r"A complex number can be written in rectangular form (real and imaginary parts) or polar form (magnitude and angle). "
    r"Engineers write \(j = \sqrt{-1}\) because \(i\) is taken by current."),
  eq(r"z = x + jy = r\angle\theta = re^{j\theta}"),
  eq(r"r = \sqrt{x^2 + y^2},\quad \theta = \tan^{-1}\frac yx,\qquad x = r\cos\theta,\quad y = r\sin\theta"),
  p(r"Add and subtract in rectangular form; multiply and divide in polar form:"),
  eq(r"r_1\angle\theta_1 \cdot r_2\angle\theta_2 = r_1r_2\angle(\theta_1 + \theta_2),\qquad \frac{r_1\angle\theta_1}{r_2\angle\theta_2} = \frac{r_1}{r_2}\angle(\theta_1 - \theta_2)"),
  p(r"The complex conjugate flips the sign of the angle: \((x + jy)^* = x - jy = r\angle{-\theta}\). Also \(1/j = -j\) and \(j^2 = -1\). "
    r"When \(x < 0\), add \(180^\circ\) to the calculator's \(\tan^{-1}\) result — check the quadrant.")),
sec("5. Phasors",
  p(r"Because every voltage and current in a linear AC circuit has the same \(\omega\), only the magnitude and phase need tracking. "
    r"The <b>phasor</b> of a sinusoid is the complex number holding those two:"),
  eq(r"v(t) = V_m\cos(\omega t + \phi) \;\longleftrightarrow\; \mathbf V = V_m\angle\phi"),
  p(r"This course uses the <b>cosine</b> as the reference (Alexander & Sadiku); some books use sine. Either works if you convert every "
    r"signal to the same function first. You may also use rms magnitudes (\(\mathbf V = V_{rms}\angle\phi\)) — power formulas in Module 5 "
    r"assume rms — but never mix the two in one problem."),
  p(r"Calculus becomes algebra. Differentiating multiplies the phasor by \(j\omega\); integrating divides by \(j\omega\):"),
  eq(r"\frac{dv}{dt} \;\longleftrightarrow\; j\omega\mathbf V,\qquad \int v\,dt \;\longleftrightarrow\; \frac{\mathbf V}{j\omega}"),
  p(r"To add sinusoids of the same frequency, add their phasors in rectangular form, then convert back.")),
tip("Key ideas", r"\(\omega = 2\pi f\); \(T = 1/f\).", r"rms of a sine \(= V_m/\sqrt2\); half-cycle average \(= 2V_m/\pi\).",
    "Compare phases only after both signals are the same function with positive amplitude.",
    "Phasor = magnitude ∠ phase; add in rectangular, multiply in polar."),
trap(r"Calculator in radians while the angles are in degrees.", r"Adding amplitudes of out-of-phase sinusoids: \(10 + 20 \ne |{\mathbf V_1} + {\mathbf V_2}|\).",
     r"Reading \(\tan^{-1}\) in the wrong quadrant when the real part is negative.", "Mixing peak and rms phasors in the same problem."),
ex("adding sinusoids", r"Find \(v = v_1 + v_2\) for \(v_1 = 10\sin(\omega t + 30^\circ)\) and \(v_2 = 20\sin(\omega t - 45^\circ)\).",
   [r"\mathbf V_1 &= 10\angle30^\circ = 8.660 + j5.000", r"\mathbf V_2 &= 20\angle{-45^\circ} = 14.142 - j14.142",
    r"\mathbf V &= 22.802 - j9.142 = 24.57\angle{-21.85^\circ}"],
   r"\(v = 24.57\sin(\omega t - 21.85^\circ)\). Note \(24.57 \ne 10 + 20\)."),
ex("reading a sinusoid", r"For \(v = 170\sin(377t + 30^\circ)\) V, find \(f\), \(T\), \(V_{rms}\) and \(V_{avg}\).",
   [r"f &= \frac{377}{2\pi} = 60\ \mathrm{Hz},\qquad T = \frac1{60} = 16.67\ \mathrm{ms}",
    r"V_{rms} &= \frac{170}{\sqrt2} = 120.2\ \mathrm V,\qquad V_{avg} = \frac{2(170)}{\pi} = 108.2\ \mathrm V"],
   r"60 Hz, 16.67 ms, 120.2 V rms, 108.2 V average."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"With phasors, each element's voltage–current relation becomes \(\mathbf V = Z\mathbf I\) — Ohm's law with a complex "
  r"<b>impedance</b> \(Z\). Everything you know about combining resistors then works for any mix of R, L and C."),
sec("1. Impedance of R, L and C",
  p(r"Put \(v = Ri\), \(v = L\,di/dt\) and \(i = C\,dv/dt\) into phasor form (derivative → \(j\omega\)) to get"),
  eq(r"Z_R = R,\qquad Z_L = j\omega L = jX_L,\qquad Z_C = \frac{1}{j\omega C} = -jX_C"),
  where(("X_L = \\omega L = 2\\pi fL", "inductive reactance (Ω), grows with frequency"),
        ("X_C = \\dfrac1{\\omega C} = \\dfrac1{2\\pi fC}", "capacitive reactance (Ω), falls with frequency")),
  p(r"The \(j\) in \(Z_L\) means the inductor's voltage <b>leads</b> its current by \(90^\circ\); the \(-j\) in \(Z_C\) means the capacitor's "
    r"voltage <b>lags</b> by \(90^\circ\). The memory aid is <b>ELI the ICE man</b>: E before I in L, I before E in C. "
    r"At DC (\(\omega = 0\)) an inductor is a short and a capacitor is an open; at very high frequency the reverse is true."),
  p(r"In general an impedance has a real part, the <b>resistance</b> \(R\), and an imaginary part, the <b>reactance</b> \(X\):"),
  eq(r"Z = R + jX = |Z|\angle\theta,\qquad |Z| = \sqrt{R^2 + X^2},\qquad \theta = \tan^{-1}\frac XR")),
F("series_rlc", 320, "Series RLC circuit"),
sec("2. Series and parallel combinations",
  p(r"Impedances in series add; impedances in parallel combine by reciprocals, exactly like resistors:"),
  eq(r"Z_{eq} = Z_1 + Z_2 + \cdots + Z_n\ \ \text{(series)},\qquad \frac1{Z_{eq}} = \frac1{Z_1} + \cdots + \frac1{Z_n}\ \ \text{(parallel)}"),
  p(r"For two in parallel, \(Z_{eq} = \dfrac{Z_1Z_2}{Z_1 + Z_2}\). A series RLC circuit therefore has"),
  eq(r"Z = R + j(X_L - X_C)"),
  p(r"The sign of the angle tells you the character of the circuit:"),
  tbl(["Angle \\(\\theta\\) of \\(Z\\)", "Reactance", "Circuit is", "Current"],
      [r"\(\theta > 0\)", r"\(X_L > X_C\)", "inductive", "lags the voltage"],
      [r"\(\theta = 0\)", r"\(X_L = X_C\)", "resistive (resonance)", "in phase"],
      [r"\(\theta < 0\)", r"\(X_L < X_C\)", "capacitive", "leads the voltage"]),
  p(r"The <b>power factor</b> is \(\cos\theta\); it is called lagging for inductive loads and leading for capacitive ones (Module 5)."),
  p(r"Voltage and current dividers also carry over: \(\mathbf V_1 = \mathbf V_s\dfrac{Z_1}{Z_1 + Z_2}\) and \(\mathbf I_1 = \mathbf I_s\dfrac{Z_2}{Z_1 + Z_2}\).")),
F("parallel_rlc", 320, "Parallel RLC circuit"),
sec("3. Admittance",
  p(r"For parallel circuits it is easier to work with the reciprocal of impedance, the <b>admittance</b>, in siemens (S):"),
  eq(r"Y = \frac1Z = G + jB"),
  where(("G", "conductance (S)"), ("B", "susceptance (S): \\(B_C = \\omega C\\) is positive, \\(B_L = -1/(\\omega L)\\) is negative")),
  p(r"Parallel admittances simply add: \(Y_{eq} = Y_1 + Y_2 + \cdots\). Converting \(Z = R + jX\) to admittance:"),
  eq(r"Y = \frac{1}{R + jX} = \frac{R}{R^2 + X^2} - j\frac{X}{R^2 + X^2}\quad\Rightarrow\quad G = \frac{R}{R^2 + X^2},\ \ B = \frac{-X}{R^2 + X^2}"),
  p(r"So \(G = 1/R\) only when \(X = 0\). In polar form it is quicker: \(Y = \dfrac{1}{|Z|}\angle{-\theta}\).")),
tip("Key ideas", r"\(Z_L = j\omega L\), \(Z_C = -j/(\omega C)\); reactances change with frequency, resistance does not.",
    "Positive angle: inductive, current lags. Negative angle: capacitive, current leads.",
    "Series: add Z. Parallel: add Y."),
trap(r"Forgetting \(\mu\) or \(n\) in capacitance — \(X_C\) comes out a million times off.", r"Writing \(Z_C = +j/(\omega C)\): the \(-j\) matters.",
     r"Taking \(G = 1/R\) for a branch that also has reactance.", "In a parallel circuit, the branch with the smaller reactance carries more current and decides the character."),
ex("series RLC", r"\(R = 30\ \Omega\), \(L = 0.1\) H and \(C = 100\ \mu\)F in series across 120 V, 60 Hz. Find \(Z\), \(I\) and the power factor.",
   [r"X_L &= 2\pi(60)(0.1) = 37.70\ \Omega,\qquad X_C = \frac{1}{2\pi(60)(100\times10^{-6})} = 26.53\ \Omega",
    r"Z &= 30 + j(37.70 - 26.53) = 30 + j11.17 = 32.01\angle20.43^\circ\ \Omega",
    r"I &= \frac{120}{32.01} = 3.748\ \mathrm A,\qquad \text{pf} = \cos20.43^\circ = 0.937\ \text{lagging}"],
   r"\(Z = 32.01\angle20.43^\circ\ \Omega\) (inductive), \(I = 3.748\) A lagging by \(20.43^\circ\), pf 0.937 lagging."),
ex("parallel branches", r"A \(20\ \Omega\) resistor is in parallel with a capacitor of \(X_C = 10\ \Omega\). Find \(Y\) and \(Z\).",
   [r"Y &= \frac1{20} + \frac1{-j10} = 0.05 + j0.1\ \mathrm S", r"Z &= \frac1Y = 4 - j8 = 8.944\angle{-63.43^\circ}\ \Omega"],
   r"\(Y = 0.05 + j0.1\) S; \(Z = 4 - j8\ \Omega\) — capacitive, as expected."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"Every DC analysis method — KVL, KCL, mesh, nodal, superposition, source transformation — works unchanged for AC once "
  r"sources become phasors and elements become impedances. The only new skill is doing the arithmetic with complex numbers."),
sec("1. The three steps of AC analysis",
  ol(r"Transform the circuit to the phasor (frequency) domain: sources to phasors, R, L, C to \(R\), \(j\omega L\), \(1/(j\omega C)\).",
     r"Solve with any DC technique, using complex arithmetic.",
     r"Transform the answer back to the time domain if asked: \(\mathbf I = I_m\angle\phi \to i(t) = I_m\cos(\omega t + \phi)\)."),
  p(r"KVL and KCL hold for phasors: \(\sum \mathbf V = 0\) around any loop and \(\sum \mathbf I = 0\) at any node.")),
F("ac_mesh", 360, "Two-mesh AC circuit"),
sec("2. Mesh analysis",
  p(r"Assign a clockwise mesh current to each window and write KVL around each. For the two-mesh circuit above, with \(Z_3\) shared:"),
  eq(r"(Z_1 + Z_3)\mathbf I_1 - Z_3\mathbf I_2 &= \mathbf V_1", r"-Z_3\mathbf I_1 + (Z_2 + Z_3)\mathbf I_2 &= -\mathbf V_2"),
  p(r"The pattern is the same as in DC: the diagonal holds each mesh's total (self) impedance, the off-diagonal holds the negative of the "
    r"shared impedance, and the right side holds the source voltages that push current in the mesh direction. The current through a "
    r"shared branch is the difference of the two mesh currents, here \(\mathbf I_1 - \mathbf I_2\) down through \(Z_3\)."),
  p(r"Solve the \(2\times2\) system with <b>Cramer's rule</b>, now with complex numbers:"),
  eq(r"\Delta = \begin{vmatrix} Z_{11} & Z_{12} \\ Z_{21} & Z_{22} \end{vmatrix} = Z_{11}Z_{22} - Z_{12}Z_{21},\qquad \mathbf I_1 = \frac{\Delta_1}{\Delta},\quad \mathbf I_2 = \frac{\Delta_2}{\Delta}"),
  where((r"\Delta_k", r"\(\Delta\) with column \(k\) replaced by the source column"))),
sec("3. Nodal analysis and Millman's theorem",
  p(r"Pick a reference node, label the unknown node voltages and write KCL (currents leaving = 0) at each, using admittances. "
    r"For a single node A joined to several branches, each a source \(\mathbf V_k\) in series with \(Z_k\), KCL gives Millman's formula:"),
  eq(r"\mathbf V_A = \frac{\displaystyle\sum_k \mathbf V_k/Z_k}{\displaystyle\sum_k 1/Z_k}"),
  p(r"A branch with no source counts with \(\mathbf V_k = 0\) (it only adds to the denominator). The simplest case is the voltage divider: "
    r"\(\mathbf V_A = \mathbf V_s\dfrac{Z_3}{Z_1 + Z_3}\)."),
  p(r"Use nodal when the circuit has fewer nodes than meshes, or has current sources; use mesh when it has fewer meshes or voltage sources.")),
sec("4. Superposition with different frequencies",
  p(r"If sources have <b>different</b> frequencies, you cannot add their phasors — impedances differ at each frequency. Find each "
    r"source's response separately (its own \(\omega\), others turned off), convert each to the time domain, then add in time.")),
tip("Calculator workflow", "Set the calculator to degrees and complex mode.", "Keep values in rectangular form while adding; switch to polar to multiply, divide or report.",
    "Store intermediate results in memory instead of retyping rounded values.", "Check: a result should satisfy one of the original equations."),
trap(r"Sign errors on shared impedances: the off-diagonal term is \(-Z_{shared}\).", "Adding phasors of different frequencies.",
     "Forgetting that the current in a shared branch is the difference of mesh currents."),
ex("two-mesh circuit", r"In the figure, \(\mathbf V_1 = 10\angle0^\circ\) V, \(\mathbf V_2 = 5\angle0^\circ\) V, \(Z_1 = 2\ \Omega\), \(Z_2 = j4\ \Omega\), \(Z_3 = -j2\ \Omega\). Find \(\mathbf I_1\), \(\mathbf I_2\) and the current in \(Z_3\).",
   [r"(2 - j2)\mathbf I_1 + j2\,\mathbf I_2 &= 10,\qquad j2\,\mathbf I_1 + j2\,\mathbf I_2 = -5",
    r"\Delta &= (2 - j2)(j2) - (j2)^2 = 8 + j4",
    r"\mathbf I_1 &= \frac{\begin{vmatrix}10 & j2\\ -5 & j2\end{vmatrix}}{\Delta} = \frac{j30}{8 + j4} = 1.5 + j3 = 3.354\angle63.43^\circ\ \mathrm A",
    r"\mathbf I_2 &= \frac{\begin{vmatrix}2 - j2 & 10\\ j2 & -5\end{vmatrix}}{\Delta} = \frac{-10 - j10}{8 + j4} = -1.5 - j0.5\ \mathrm A",
    r"\mathbf I_{Z_3} &= \mathbf I_1 - \mathbf I_2 = 3 + j3.5 = 4.61\angle49.4^\circ\ \mathrm A"],
   r"\(\mathbf I_1 = 3.354\angle63.43^\circ\) A, \(\mathbf I_2 = 1.581\angle{-161.6^\circ}\) A, \(\mathbf I_{Z_3} = 4.61\angle49.4^\circ\) A."),
ex("divider", r"\(10\angle0^\circ\) V drives \(Z_1 = 2\ \Omega\) in series with \(Z_3 = -j2\ \Omega\) to ground. Find the voltage across \(Z_3\).",
   [r"\mathbf V_A &= 10\,\frac{-j2}{2 - j2} = 10\,\frac{2\angle{-90^\circ}}{2.828\angle{-45^\circ}} = 7.071\angle{-45^\circ}\ \mathrm V"],
   r"\(\mathbf V_A = 7.071\angle{-45^\circ}\) V \(= 5 - j5\) V."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"The network theorems of Circuits 1 hold in the phasor domain as long as the circuit is linear and every source has the same "
  r"frequency. They let you replace a complicated network by something tiny, and they lead to the AC version of maximum power transfer, "
  r"which is different from the DC one in an important way."),
sec("1. Thevenin and Norton equivalents",
  p(r"Any linear two-terminal AC network can be replaced, at terminals a–b, by a voltage source \(\mathbf V_{Th}\) in series with an "
    r"impedance \(Z_{Th}\), or by a current source \(\mathbf I_N\) in parallel with \(Z_N = Z_{Th}\):"),
  eq(r"\mathbf V_{Th} = \mathbf V_{oc},\qquad \mathbf I_N = \mathbf I_{sc},\qquad Z_{Th} = \frac{\mathbf V_{oc}}{\mathbf I_{sc}} = \frac{\mathbf V_{Th}}{\mathbf I_N}"),
  where((r"\mathbf V_{oc}", "open-circuit voltage at a–b"), (r"\mathbf I_{sc}", "short-circuit current from a to b")),
  p(r"With only independent sources, \(Z_{Th}\) is the impedance seen into a–b with the sources turned off (voltage sources shorted, "
    r"current sources opened). With dependent sources, keep them and use \(\mathbf V_{oc}/\mathbf I_{sc}\), or apply a test source and take "
    r"\(Z_{Th} = \mathbf V_{test}/\mathbf I_{test}\)."),
  p(r"For the common circuit below — source \(\mathbf V_s\), series \(Z_1\), shunt \(Z_2\) across a–b:"),
  eq(r"\mathbf V_{Th} = \mathbf V_s\frac{Z_2}{Z_1 + Z_2},\qquad Z_{Th} = Z_1 \parallel Z_2 = \frac{Z_1Z_2}{Z_1 + Z_2},\qquad \mathbf I_N = \frac{\mathbf V_s}{Z_1}")),
F("ac_thev", 340, "Source with series Z1 and shunt Z2 at terminals a–b"),
sec("2. Source transformation and superposition",
  p(r"A voltage source \(\mathbf V_s\) in series with \(Z\) is equivalent to a current source \(\mathbf I_s = \mathbf V_s/Z\) in parallel with "
    r"the same \(Z\). Superposition works exactly as in DC for same-frequency sources: find each source's contribution as a phasor and add "
    r"the phasors.")),
sec("3. Maximum average power transfer",
  p(r"Connect a load \(Z_L = R_L + jX_L\) to a Thevenin equivalent. The load's average power is largest when its reactance cancels the "
    r"Thevenin reactance and its resistance matches the Thevenin resistance — that is, when the load is the <b>complex conjugate</b>:"),
  eq(r"Z_L = Z_{Th}^* = R_{Th} - jX_{Th}"),
  p(r"The maximum power is then"),
  eq(r"P_{max} = \frac{|\mathbf V_{Th}|^2}{8R_{Th}}\ \ (\text{peak phasor}),\qquad P_{max} = \frac{V_{Th,rms}^2}{4R_{Th}}\ \ (\text{rms})"),
  p(r"If the load must be purely resistive, the best you can do is"),
  eq(r"R_L = |Z_{Th}| = \sqrt{R_{Th}^2 + X_{Th}^2}"),
  p(r"which delivers less than \(P_{max}\). At conjugate match the source efficiency is only 50%, so power systems never run this way — "
    r"it is used in communication circuits, where getting the most signal power matters more than efficiency.")),
tip("Key ideas", r"\(Z_{Th}\) = impedance seen at the terminals with independent sources off.", r"\(\mathbf I_N = \mathbf V_{Th}/Z_{Th}\).",
    r"Maximum power: \(Z_L = Z_{Th}^*\) (conjugate), not \(Z_L = Z_{Th}\).", r"Resistive load only: \(R_L = |Z_{Th}|\)."),
trap(r"Setting \(Z_L = Z_{Th}\): the reactances then add instead of cancelling.", r"Using \(|\mathbf V_{Th}|^2/(4R_{Th})\) with a peak phasor — that formula needs rms.",
     "Turning off dependent sources when finding \\(Z_{Th}\\)."),
ex("Thevenin and maximum power", r"\(\mathbf V_s = 20\angle0^\circ\) V rms, \(Z_1 = 4\ \Omega\), \(Z_2 = -j4\ \Omega\). Find the Thevenin equivalent, the load for maximum power and that power.",
   [r"\mathbf V_{Th} &= 20\,\frac{-j4}{4 - j4} = 10 - j10 = 14.14\angle{-45^\circ}\ \mathrm V",
    r"Z_{Th} &= \frac{4(-j4)}{4 - j4} = 2 - j2\ \Omega", r"Z_L &= Z_{Th}^* = 2 + j2\ \Omega",
    r"P_{max} &= \frac{14.14^2}{4(2)} = 25\ \mathrm W"],
   r"\(\mathbf V_{Th} = 14.14\angle{-45^\circ}\) V, \(Z_{Th} = 2 - j2\ \Omega\); \(Z_L = 2 + j2\ \Omega\) receives 25 W. "
   r"A purely resistive load would be \(R_L = |Z_{Th}| = 2.828\ \Omega\)."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"In an AC circuit the instantaneous power \(p = vi\) swings up and down at twice the line frequency. What matters for heating, "
  r"billing and sizing equipment are a few steady numbers: real power, reactive power, apparent power and the power factor. "
  r"All of them use <b>rms</b> values."),
sec("1. Average (real) power",
  p(r"For \(v = V_m\cos(\omega t + \theta_v)\) and \(i = I_m\cos(\omega t + \theta_i)\), averaging \(p = vi\) over a period gives"),
  eq(r"P = \tfrac12V_mI_m\cos(\theta_v - \theta_i) = V_{rms}I_{rms}\cos\theta"),
  where((r"\theta = \theta_v - \theta_i", "the impedance angle (power-factor angle)"), ("P", "real (average) power, in watts (W)")),
  p(r"Only resistance absorbs average power; ideal inductors and capacitors store and return energy each cycle. So for a branch with "
    r"impedance \(R + jX\):"),
  eq(r"P = I_{rms}^2R = \frac{V_{R,rms}^2}{R}")),
sec("2. Reactive, apparent and complex power",
  p(r"The energy sloshing in and out of inductors and capacitors is measured by the <b>reactive power</b> \(Q\), in volt-ampere reactive (var). "
    r"The product of rms voltage and current is the <b>apparent power</b> \(S\), in volt-amperes (VA) — this is what sizes cables and transformers."),
  eq(r"Q = V_{rms}I_{rms}\sin\theta = I_{rms}^2X,\qquad |S| = V_{rms}I_{rms} = \sqrt{P^2 + Q^2}"),
  p(r"All three combine into the <b>complex power</b>, computed from rms phasors with the conjugate of the current:"),
  eq(r"\mathbf S = \mathbf V\mathbf I^* = P + jQ = |S|\angle\theta = I_{rms}^2Z = \frac{V_{rms}^2}{Z^*}"),
  p(r"\(Q > 0\) for inductive loads (they absorb vars); \(Q < 0\) for capacitive loads (they supply vars). Drawn as a right triangle "
    r"— \(P\) horizontal, \(Q\) vertical, \(|S|\) the hypotenuse — this is the <b>power triangle</b>."),
  p(r"Complex power is conserved: in any circuit the total \(\mathbf S\) delivered by sources equals the sum of \(\mathbf S\) of all loads, so "
    r"for loads in parallel you add the \(P\)'s and add the \(Q\)'s (never the power factors)."),
  tbl(["Quantity", "Symbol", "Unit", "Formula"],
      ["Real power", "\\(P\\)", "W", r"\(VI\cos\theta = I^2R\)"],
      ["Reactive power", "\\(Q\\)", "var", r"\(VI\sin\theta = I^2X\)"],
      ["Apparent power", "\\(|S|\\)", "VA", r"\(VI = \sqrt{P^2 + Q^2}\)"],
      ["Power factor", "pf", "—", r"\(\cos\theta = P/|S|\)"])),
sec("3. Power factor and its correction",
  p(r"The power factor tells how much of the apparent power does useful work:"),
  eq(r"\text{pf} = \cos\theta = \frac{P}{|S|}"),
  p(r"It is <b>lagging</b> when current lags voltage (inductive, \(Q > 0\)) and <b>leading</b> when current leads (capacitive). Most industrial "
    r"loads are motors, so they are lagging. A low pf means more current for the same real power — bigger losses and bigger equipment — "
    r"so utilities penalize it."),
  p(r"Correction adds a capacitor in <b>parallel</b> with the load. The real power is unchanged; the capacitor supplies part of the reactive power:"),
  eq(r"Q_C = P(\tan\theta_1 - \tan\theta_2),\qquad C = \frac{Q_C}{\omega V_{rms}^2} = \frac{Q_C}{2\pi fV_{rms}^2}"),
  where((r"\theta_1", "original pf angle, \\(\\cos^{-1}(\\text{pf}_1)\\)"), (r"\theta_2", "target pf angle, \\(\\cos^{-1}(\\text{pf}_2)\\)"))),
tip("Key ideas", r"\(P = VI\cos\theta\), \(Q = VI\sin\theta\), \(|S| = VI\), all rms.", r"\(\mathbf S = \mathbf V\mathbf I^*\) — conjugate the current.",
    "Add P's and Q's of parallel loads; then pf = P/|S|.", "Correction capacitor goes in parallel and leaves P unchanged."),
trap(r"Using peak values in \(P = VI\cos\theta\) (that gives twice the power).", r"\(\mathbf S = \mathbf V\mathbf I\) without the conjugate — Q's sign flips.",
     "Averaging power factors of several loads.", r"Using \(\theta_v\) or \(\theta_i\) alone instead of their difference."),
ex("complex power", r"230 V rms is applied to \(Z = 8 + j6\ \Omega\). Find \(\mathbf I\), \(\mathbf S\), \(P\), \(Q\) and the pf.",
   [r"\mathbf I &= \frac{230\angle0^\circ}{10\angle36.87^\circ} = 23\angle{-36.87^\circ}\ \mathrm A",
    r"\mathbf S &= \mathbf V\mathbf I^* = (230)(23)\angle36.87^\circ = 5290\angle36.87^\circ = 4232 + j3174\ \mathrm{VA}",
    r"\text{check: } I^2R &= 23^2(8) = 4232\ \mathrm W,\qquad I^2X = 23^2(6) = 3174\ \mathrm{var}"],
   r"\(P = 4.232\) kW, \(Q = 3.174\) kvar, \(|S| = 5.29\) kVA, pf \(= 0.8\) lagging."),
ex("power factor correction", r"A 10 kW load at 0.7 pf lagging is on 230 V, 60 Hz. Find the capacitor that raises the pf to 0.95 lagging, and the line current before and after.",
   [r"Q_1 &= 10\tan(\cos^{-1}0.7) = 10.20\ \mathrm{kvar},\qquad Q_2 = 10\tan(\cos^{-1}0.95) = 3.287\ \mathrm{kvar}",
    r"Q_C &= 10.20 - 3.287 = 6.915\ \mathrm{kvar}", r"C &= \frac{6915}{2\pi(60)(230)^2} = 346.8\ \mu\mathrm F",
    r"I_1 &= \frac{10\,000}{0.7(230)} = 62.1\ \mathrm A,\qquad I_2 = \frac{10\,000}{0.95(230)} = 45.8\ \mathrm A"],
   r"\(C \approx 347\ \mu\)F; the line current drops from 62.1 A to 45.8 A for the same 10 kW."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"Because \(X_L\) rises and \(X_C\) falls with frequency, every circuit with both an inductor and a capacitor has one frequency where "
  r"the two reactances are equal and cancel. At that <b>resonant</b> frequency the circuit is purely resistive, and its current or voltage "
  r"peaks sharply. Radio tuners, filters and oscillators are all built on this effect."),
sec("1. Series resonance",
  p(r"A series RLC circuit has \(Z = R + j(\omega L - 1/\omega C)\). Resonance is the frequency where the imaginary part vanishes:"),
  eq(r"\omega_0L = \frac1{\omega_0C}\quad\Rightarrow\quad \omega_0 = \frac{1}{\sqrt{LC}},\qquad f_0 = \frac{1}{2\pi\sqrt{LC}}"),
  p(r"At \(f_0\) the impedance is at its <b>minimum</b>, \(Z = R\), so the current is at its <b>maximum</b>, \(I = V_s/R\), and in phase with the source. "
    r"Below \(f_0\) the circuit is capacitive; above it, inductive."),
  p(r"The <b>quality factor</b> \(Q\) measures how sharp the peak is. For the series circuit it is the ratio of either reactance at resonance to \(R\):"),
  eq(r"Q_s = \frac{\omega_0L}{R} = \frac{1}{\omega_0CR} = \frac1R\sqrt{\frac LC}"),
  p(r"At resonance the inductor and capacitor voltages are equal, opposite, and each \(Q\) times the source voltage — a series circuit "
    r"magnifies voltage:"),
  eq(r"V_L = V_C = Q_sV_s")),
F("series_rlc", 300, "Series RLC: minimum impedance at resonance"),
sec("2. Bandwidth and half-power frequencies",
  p(r"Away from resonance the current falls. The <b>half-power frequencies</b> \(f_1\) and \(f_2\) are where the power is half its peak, i.e. "
    r"the current is \(1/\sqrt2\) of its peak (down 3 dB). The <b>bandwidth</b> is the distance between them:"),
  eq(r"BW = f_2 - f_1 = \frac{R}{2\pi L} = \frac{f_0}{Q}\qquad\Big(\text{in rad/s: } B = \frac RL = \frac{\omega_0}Q\Big)"),
  p(r"The exact half-power frequencies are"),
  eq(r"f_{1,2} = \mp\frac{R}{4\pi L} + \sqrt{\left(\frac{R}{4\pi L}\right)^2 + f_0^2},\qquad f_0 = \sqrt{f_1f_2}"),
  p(r"so \(f_0\) is the <b>geometric</b> mean of \(f_1\) and \(f_2\). For a high-Q circuit (\(Q \ge 10\)) the curve is nearly symmetric and"),
  eq(r"f_1 \approx f_0 - \frac{BW}2,\qquad f_2 \approx f_0 + \frac{BW}2"),
  p(r"Higher \(Q\) means a narrower bandwidth: a more selective circuit.")),
sec("3. Parallel resonance",
  p(r"For \(R\), \(L\) and \(C\) in parallel, the susceptances cancel at the same \(\omega_0 = 1/\sqrt{LC}\). Now the admittance is at its "
    r"<b>minimum</b>, so the impedance is at its <b>maximum</b> (\(Z = R\)) and the line current is minimum. Inside the tank, a large current "
    r"circulates between L and C — \(Q\) times the line current. The parallel circuit's quality factor is the inverse form:"),
  eq(r"Q_p = \frac{R}{\omega_0L} = \omega_0CR = R\sqrt{\frac CL},\qquad BW = \frac{1}{2\pi RC} = \frac{f_0}{Q_p}")),
F("parallel_rlc", 300, "Parallel RLC: maximum impedance at resonance"),
tbl(["", "Series RLC", "Parallel RLC"],
    ["At \\(f_0\\)", "\\(Z\\) minimum \\(= R\\)", "\\(Z\\) maximum \\(= R\\)"],
    ["Line current at \\(f_0\\)", "maximum", "minimum"],
    ["Quality factor", r"\(\dfrac1R\sqrt{\dfrac LC}\)", r"\(R\sqrt{\dfrac CL}\)"],
    ["Bandwidth", r"\(\dfrac{R}{2\pi L}\)", r"\(\dfrac{1}{2\pi RC}\)"],
    ["Magnifies", "voltage across L and C", "current in L and C"],
    ["Below \\(f_0\\) behaves", "capacitive", "inductive"]),
tip("Key ideas", r"\(f_0 = 1/(2\pi\sqrt{LC})\) for both series and parallel.", r"\(BW = f_0/Q\); higher Q, narrower band.",
    r"Series: \(Q = \frac1R\sqrt{L/C}\). Parallel: \(Q = R\sqrt{C/L}\) — the formulas are inverted.", r"\(f_0 = \sqrt{f_1f_2}\), exactly."),
trap(r"Using the series Q formula for a parallel tank.", r"Forgetting the \(2\pi\): \(1/\sqrt{LC}\) is \(\omega_0\) in rad/s, not \(f_0\).",
     r"Taking \(f_0\) as the arithmetic mean of \(f_1\) and \(f_2\) for a low-Q circuit."),
ex("series resonance", r"Series RLC: \(R = 10\ \Omega\), \(L = 10\) mH, \(C = 1\ \mu\)F, \(V_s = 1\) V. Find \(f_0\), \(Q\), \(BW\), \(f_1\), \(f_2\) and \(V_C\) at resonance.",
   [r"f_0 &= \frac{1}{2\pi\sqrt{(0.01)(10^{-6})}} = 1591.5\ \mathrm{Hz}",
    r"Q &= \frac1{10}\sqrt{\frac{0.01}{10^{-6}}} = 10,\qquad BW = \frac{1591.5}{10} = 159.2\ \mathrm{Hz}",
    r"\frac{R}{4\pi L} &= 79.58\ \mathrm{Hz}\ \Rightarrow\ f_1 = 1514.0\ \mathrm{Hz},\quad f_2 = 1673.1\ \mathrm{Hz}",
    r"V_C &= QV_s = 10\ \mathrm V"],
   r"\(f_0 = 1.59\) kHz, \(Q = 10\), \(BW = 159\) Hz (1514–1673 Hz). The capacitor sees 10 V from a 1 V source."),
ex("parallel tank", r"\(R = 10\) kΩ, \(L = 1\) mH, \(C = 10\) nF in parallel. Find \(f_0\), \(Q_p\) and \(BW\).",
   [r"f_0 &= \frac{1}{2\pi\sqrt{(10^{-3})(10\times10^{-9})}} = 50.33\ \mathrm{kHz}",
    r"Q_p &= 10^4\sqrt{\frac{10\times10^{-9}}{10^{-3}}} = 31.62,\qquad BW = \frac{50.33\ \mathrm{kHz}}{31.62} = 1.592\ \mathrm{kHz}"],
   r"\(f_0 = 50.3\) kHz, \(Q_p = 31.6\), \(BW = 1.59\) kHz."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"Electric power is generated, transmitted and used mostly as <b>three-phase</b> AC: three sinusoids of equal amplitude, \(120^\circ\) apart. "
  r"Three-phase delivers constant total instantaneous power (smooth motor torque), needs less conductor for the same power, and "
  r"produces rotating magnetic fields for motors."),
sec("1. Balanced phase voltages",
  p(r"In the positive (abc) sequence the phase voltages are"),
  eq(r"\mathbf V_{an} = V_p\angle0^\circ,\qquad \mathbf V_{bn} = V_p\angle{-120^\circ},\qquad \mathbf V_{cn} = V_p\angle{+120^\circ}"),
  p(r"They add to zero: \(\mathbf V_{an} + \mathbf V_{bn} + \mathbf V_{cn} = 0\). A <b>balanced</b> load has the same impedance in every phase, "
    r"so the three currents are also equal in size and \(120^\circ\) apart, and the neutral carries no current.")),
F("wye", 280, "Y (star) connection"),
sec("2. Wye (Y) and delta (Δ) connections",
  p(r"In a <b>Y</b> connection each phase sits between a line and the neutral. The line-to-line voltage is the difference of two phase voltages, "
    r"which is \(\sqrt3\) times larger and leads by \(30^\circ\); the line current is the phase current:"),
  eq(r"V_L = \sqrt3\,V_p,\qquad \mathbf V_{ab} = \sqrt3\,V_p\angle(\theta + 30^\circ),\qquad I_L = I_p\qquad (\text{Y})"),
  p(r"In a <b>Δ</b> connection each phase sits between two lines, so phase voltage equals line voltage, and each line current is the difference "
    r"of two phase currents — \(\sqrt3\) times larger and lagging by \(30^\circ\):"),
  eq(r"V_L = V_p,\qquad I_L = \sqrt3\,I_p,\qquad \mathbf I_a = \sqrt3\,I_p\angle(\theta - 30^\circ)\qquad (\Delta)"),
  p(r"A balanced Δ load can be replaced by an equivalent Y load (and back), which lets you solve any balanced system as a single Y phase:"),
  eq(r"Z_Y = \frac{Z_\Delta}{3},\qquad Z_\Delta = 3Z_Y"),
  tbl(["", "Y (star)", "Δ (delta)"],
      ["Voltage", r"\(V_L = \sqrt3V_p\)", r"\(V_L = V_p\)"],
      ["Current", r"\(I_L = I_p\)", r"\(I_L = \sqrt3I_p\)"],
      ["Phase current", r"\(I_p = \dfrac{V_L/\sqrt3}{|Z_Y|}\)", r"\(I_p = \dfrac{V_L}{|Z_\Delta|}\)"]),
  p(r"<b>Per-phase method:</b> convert everything to Y, solve one phase (line-to-neutral voltage \(V_L/\sqrt3\) across \(Z_Y\)), then get the "
    r"other two phases by shifting \(\mp120^\circ\).")),
sec("3. Three-phase power",
  p(r"Total power is three times the per-phase power. In terms of line quantities, the same formula holds for both Y and Δ:"),
  eq(r"P = 3V_pI_p\cos\theta = \sqrt3\,V_LI_L\cos\theta"),
  eq(r"Q = \sqrt3\,V_LI_L\sin\theta,\qquad |S| = \sqrt3\,V_LI_L"),
  where((r"\theta", "the angle of the per-phase impedance (not the 30° line–phase shift)")),
  p(r"The <b>two-wattmeter method</b> measures total power in a three-wire system with two meters: the total power is the sum of the two readings, "
    r"and for a balanced load their difference gives the power-factor angle:"),
  eq(r"P = W_1 + W_2,\qquad \tan\theta = \sqrt3\,\frac{W_2 - W_1}{W_1 + W_2}"),
  p(r"If the readings are equal the pf is 1; if one is zero the pf is 0.5; a negative reading means pf below 0.5.")),
tip("Key ideas", r"Y: \(V_L = \sqrt3V_p\), \(I_L = I_p\). Δ: \(V_L = V_p\), \(I_L = \sqrt3I_p\).", r"\(P = \sqrt3V_LI_L\cos\theta\) for any balanced load.",
    r"\(Z_Y = Z_\Delta/3\).", "Solve one phase; the others follow by ±120°."),
trap(r"Putting the line voltage across a Y phase (it gets \(V_L/\sqrt3\)).", r"Writing \(P = 3V_LI_L\cos\theta\) — the 3 goes with phase values, \(\sqrt3\) with line values.",
     r"Using \(30^\circ\) as the pf angle."),
ex("balanced Y load", r"A balanced Y load of \(8 + j6\ \Omega\) per phase is fed at 400 V line-to-line. Find the line current and total power.",
   [r"V_p &= \frac{400}{\sqrt3} = 230.9\ \mathrm V,\qquad |Z| = 10\ \Omega", r"I_L &= I_p = \frac{230.9}{10} = 23.09\ \mathrm A",
    r"P &= 3I_p^2R = 3(23.09)^2(8) = 12.8\ \mathrm{kW}", r"\text{check: } &\sqrt3(400)(23.09)(0.8) = 12.8\ \mathrm{kW}"],
   r"\(I_L = 23.1\) A, \(P = 12.8\) kW at pf 0.8 lagging. Two wattmeters would read 3.63 kW and 9.17 kW: \(\tan\theta = \sqrt3(5.54/12.8) = 0.75\) ✓."),
ex("balanced Δ load", r"The same \(8 + j6\ \Omega\) impedances are reconnected in Δ on the 400 V line. Find phase current, line current and power.",
   [r"I_p &= \frac{400}{10} = 40\ \mathrm A,\qquad I_L = \sqrt3(40) = 69.28\ \mathrm A", r"P &= 3(40)^2(8) = 38.4\ \mathrm{kW}"],
   r"\(I_L = 69.3\) A and \(P = 38.4\) kW — three times the Y power, because each phase now sees \(\sqrt3\) times the voltage."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"When the magnetic flux of one coil links a second coil, a changing current in the first induces a voltage in the second even though "
  r"they share no wire. This <b>mutual inductance</b> is how transformers move energy between circuits, change voltage levels and match impedances."),
sec("1. Mutual inductance and the coupling coefficient",
  p(r"The voltage induced in coil 2 by the current in coil 1 is"),
  eq(r"v_2 = M\frac{di_1}{dt}\qquad\longleftrightarrow\qquad \mathbf V_2 = j\omega M\,\mathbf I_1"),
  p(r"How strongly the coils are linked is measured by the <b>coupling coefficient</b> \(k\), between 0 (no coupling) and 1 (perfect coupling):"),
  eq(r"M = k\sqrt{L_1L_2},\qquad 0 \le k \le 1"),
  p(r"Air-core coils have small \(k\); iron-core transformers approach \(k = 1\).")),
F("coupled", 380, "Magnetically coupled coils (dots mark the polarity)"),
sec("2. The dot convention",
  p(r"Dots tell the polarity of the mutual voltage. If a current <b>enters</b> the dotted end of one coil, the mutual voltage it induces is "
    r"<b>positive at the dotted end</b> of the other coil. In equations: currents both entering (or both leaving) dots give \(+M\) terms; "
    r"one entering and one leaving gives \(-M\). For the circuit above, with both currents defined into the dots:"),
  eq(r"\mathbf V_1 &= j\omega L_1\mathbf I_1 + j\omega M\mathbf I_2", r"\mathbf V_2 &= j\omega M\mathbf I_1 + j\omega L_2\mathbf I_2")),
sec("3. Series coupled coils and stored energy",
  p(r"Two coupled coils in series have a total inductance that depends on whether their fluxes add (<b>aiding</b>, current enters both dots) "
    r"or oppose (<b>opposing</b>):"),
  eq(r"L_{aid} = L_1 + L_2 + 2M,\qquad L_{opp} = L_1 + L_2 - 2M"),
  p(r"Measuring both and subtracting gives \(M\) directly:"),
  eq(r"M = \frac{L_{aid} - L_{opp}}{4}"),
  p(r"The energy stored in two coupled coils carrying \(i_1\) and \(i_2\) is"),
  eq(r"w = \tfrac12L_1i_1^2 + \tfrac12L_2i_2^2 \pm Mi_1i_2"),
  p(r"with \(+\) when both currents enter (or leave) the dotted ends.")),
sec("4. The ideal transformer",
  p(r"An ideal transformer has perfect coupling (\(k = 1\)), no losses and infinite inductances. With turns \(N_1\) and \(N_2\) and the turns ratio"),
  eq(r"a = \frac{N_1}{N_2}"),
  p(r"voltage scales with turns and current scales inversely, so power in equals power out:"),
  eq(r"\frac{\mathbf V_2}{\mathbf V_1} = \frac{N_2}{N_1} = \frac1a,\qquad \frac{\mathbf I_2}{\mathbf I_1} = \frac{N_1}{N_2} = a,\qquad \mathbf V_1\mathbf I_1^* = \mathbf V_2\mathbf I_2^*"),
  p(r"Step-down: \(a > 1\). Step-up: \(a < 1\). A load \(Z_L\) on the secondary looks, from the primary side, like a <b>reflected</b> impedance:"),
  eq(r"Z_{in} = \frac{\mathbf V_1}{\mathbf I_1} = a^2Z_L = \left(\frac{N_1}{N_2}\right)^2Z_L"),
  p(r"This is how a transformer matches a load to a source for maximum power: choose \(a\) so that \(a^2R_L = R_s\):"),
  eq(r"a = \frac{N_1}{N_2} = \sqrt{\frac{R_s}{R_L}}")),
tip("Key ideas", r"\(M = k\sqrt{L_1L_2}\).", "Current into a dot ⇒ mutual voltage + at the other dot.",
    r"\(L_{aid} - L_{opp} = 4M\).", r"Ideal transformer: \(V\) scales with \(N\), \(I\) scales with \(1/N\), \(Z\) scales with \(N^2\)."),
trap(r"Reflecting impedance by \(a\) instead of \(a^2\).", "Getting the sign of the M term wrong — check the dots for every coil.",
     r"Inverting the ratio: a 10:1 step-down transformer has \(V_2 = V_1/10\) but \(I_2 = 10I_1\)."),
ex("coupled coils", r"\(L_1 = 0.2\) H and \(L_2 = 0.8\) H with \(k = 0.5\). Find \(M\), the series-aiding and series-opposing inductances.",
   [r"M &= 0.5\sqrt{(0.2)(0.8)} = 0.2\ \mathrm H", r"L_{aid} &= 0.2 + 0.8 + 2(0.2) = 1.4\ \mathrm H,\qquad L_{opp} = 0.2 + 0.8 - 2(0.2) = 0.6\ \mathrm H"],
   r"\(M = 0.2\) H; 1.4 H aiding, 0.6 H opposing (and \((1.4 - 0.6)/4 = 0.2\) ✓)."),
ex("ideal transformer", r"A 10:1 transformer has 240 V on the primary and an 8 Ω load. Find \(V_2\), \(I_2\), \(I_1\) and the input impedance.",
   [r"V_2 &= \frac{240}{10} = 24\ \mathrm V,\qquad I_2 = \frac{24}{8} = 3\ \mathrm A", r"I_1 &= \frac{3}{10} = 0.3\ \mathrm A,\qquad Z_{in} = 10^2(8) = 800\ \Omega"],
   r"24 V, 3 A, 0.3 A, 800 Ω (check \(240/0.3 = 800\) ✓). So an 8 Ω speaker matches an 800 Ω amplifier with a 10:1 transformer."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"So far the frequency was fixed. <b>Frequency response</b> asks how a circuit's output changes as the frequency sweeps. It is the "
  r"basis of filters, amplifiers' bandwidth, and the Bode plots you will use in electronics and control."),
sec("1. Transfer function",
  p(r"The transfer function is the ratio of an output phasor to an input phasor, as a function of frequency:"),
  eq(r"H(\omega) = \frac{\mathbf V_o(\omega)}{\mathbf V_i(\omega)} = |H(\omega)|\angle\phi(\omega)"),
  p(r"\(|H|\) is the gain and \(\phi\) the phase shift at each frequency. Replacing \(j\omega\) by \(s\) gives \(H(s)\); the roots of its numerator "
    r"are <b>zeros</b> and the roots of its denominator are <b>poles</b>.")),
F("lowpass", 300, "RC lowpass filter"),
sec("2. First-order RC and RL filters",
  p(r"In the RC circuit above, the output is taken across \(C\). By the voltage divider,"),
  eq(r"H(\omega) = \frac{1/(j\omega C)}{R + 1/(j\omega C)} = \frac{1}{1 + j\omega RC} = \frac{1}{1 + j\,f/f_c}"),
  p(r"At low frequency \(H \to 1\) (the capacitor is open); at high frequency \(H \to 0\) (it shorts the output): a <b>lowpass</b> filter. "
    r"The <b>cutoff</b> (corner, half-power, −3 dB) frequency is where \(|H| = 1/\sqrt2\):"),
  eq(r"f_c = \frac{1}{2\pi RC}\qquad\Big(\text{RL lowpass, output across } R:\ f_c = \frac{R}{2\pi L}\Big)"),
  p(r"The magnitude and phase of the lowpass response are"),
  eq(r"|H| = \frac{1}{\sqrt{1 + (f/f_c)^2}},\qquad \phi = -\tan^{-1}\frac{f}{f_c}"),
  p(r"Swapping R and C (output across R) gives a <b>highpass</b> filter with the same \(f_c\):"),
  eq(r"H = \frac{j\,f/f_c}{1 + j\,f/f_c},\qquad |H| = \frac{f/f_c}{\sqrt{1 + (f/f_c)^2}},\qquad \phi = 90^\circ - \tan^{-1}\frac{f}{f_c}"),
  p(r"A series RLC with output across R is a <b>bandpass</b> filter centred on \(f_0\) with bandwidth \(BW = R/(2\pi L)\) (Module 6); output across "
    r"L and C together gives a <b>bandstop</b> (notch).")),
sec("3. Decibels and Bode plots",
  p(r"Gains are usually expressed in decibels, which turn products into sums:"),
  eq(r"G_{dB} = 20\log_{10}\left|\frac{V_o}{V_i}\right| = 10\log_{10}\frac{P_o}{P_i}"),
  p(r"Useful values: a factor of 2 in voltage is \(\pm6\) dB, \(\sqrt2\) is \(\pm3\) dB, 10 is \(\pm20\) dB. At the cutoff frequency the gain is \(-3\) dB "
    r"and the phase of a first-order filter is \(\pm45^\circ\)."),
  p(r"A <b>Bode plot</b> draws \(G_{dB}\) and \(\phi\) against \(\log f\). Each pole bends the magnitude asymptote down by 20 dB per decade "
    r"(6 dB per octave) past its corner; each zero bends it up by 20 dB/decade:"),
  eq(r"\text{slope} = -20n\ \mathrm{dB/decade}\quad\text{for } n \text{ poles at the same corner}"),
  p(r"A decade is a factor of 10 in frequency; an octave is a factor of 2.")),
tip("Key ideas", r"\(f_c = 1/(2\pi RC)\) or \(R/(2\pi L)\); at \(f_c\): \(|H| = 0.707\), −3 dB, phase \(\pm45^\circ\).",
    r"Voltage dB use \(20\log\); power dB use \(10\log\).", "Each pole: −20 dB/decade. Each zero: +20 dB/decade."),
trap(r"Using \(1/(RC)\) for the cutoff in Hz — that is \(\omega_c\) in rad/s.", r"Applying \(10\log\) to a voltage ratio.",
     "Reading the asymptote value at the corner as the true gain (the true value is 3 dB lower)."),
ex("lowpass gain and phase", r"RC lowpass, \(R = 1\) kΩ, \(C = 100\) nF. Find \(f_c\), and the gain (dB) and phase at 5 kHz.",
   [r"f_c &= \frac{1}{2\pi(10^3)(100\times10^{-9})} = 1591.5\ \mathrm{Hz}", r"\frac f{f_c} &= \frac{5000}{1591.5} = 3.142",
    r"|H| &= \frac{1}{\sqrt{1 + 3.142^2}} = 0.3033 \;\Rightarrow\; 20\log0.3033 = -10.36\ \mathrm{dB}", r"\phi &= -\tan^{-1}3.142 = -72.3^\circ"],
   r"\(f_c = 1.59\) kHz; at 5 kHz the output is \(-10.4\) dB, lagging by \(72.3^\circ\)."),
ex("decibels", r"An amplifier turns 20 mV into 2 V. Express the gain in dB.",
   [r"G &= 20\log_{10}\frac{2}{0.02} = 20\log_{10}100 = 40\ \mathrm{dB}"], r"40 dB."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
p(r"Many circuits — amplifiers, filters, transmission lines, transformers — have an input pair of terminals and an output pair. "
  r"Treating such a circuit as a <b>two-port</b> lets you describe it completely with four numbers, without caring what is inside, "
  r"and then connect it to sources, loads and other two-ports."),
F("twoport", 360, "Two-port: both currents are defined flowing into the ports"),
sec("1. The idea",
  p(r"A two-port has four port variables: \(\mathbf V_1, \mathbf I_1\) at port 1 and \(\mathbf V_2, \mathbf I_2\) at port 2, with <b>both currents defined "
    r"flowing into the network</b>. A linear two-port is described by two equations: choose any two variables as inputs and the other two as "
    r"outputs. The four common choices give the z, y, h and ABCD (transmission) parameters.")),
sec("2. Impedance (z) parameters",
  p(r"Express the voltages in terms of the currents:"),
  eq(r"\mathbf V_1 &= z_{11}\mathbf I_1 + z_{12}\mathbf I_2", r"\mathbf V_2 &= z_{21}\mathbf I_1 + z_{22}\mathbf I_2"),
  p(r"Each parameter is found by <b>opening</b> one port (setting its current to zero), so these are the <b>open-circuit impedance</b> parameters:"),
  eq(r"z_{11} = \frac{\mathbf V_1}{\mathbf I_1}\Big|_{\mathbf I_2 = 0},\quad z_{21} = \frac{\mathbf V_2}{\mathbf I_1}\Big|_{\mathbf I_2 = 0},\quad z_{12} = \frac{\mathbf V_1}{\mathbf I_2}\Big|_{\mathbf I_1 = 0},\quad z_{22} = \frac{\mathbf V_2}{\mathbf I_2}\Big|_{\mathbf I_1 = 0}"),
  p(r"For the T network below, opening port 2 leaves \(Z_a\) and \(Z_c\) in series at port 1, and \(\mathbf V_2\) is just the voltage on \(Z_c\):"),
  eq(r"z_{11} = Z_a + Z_c,\qquad z_{22} = Z_b + Z_c,\qquad z_{12} = z_{21} = Z_c")),
F("tnet", 320, "T network"),
sec("3. Admittance (y) parameters",
  p(r"Express the currents in terms of the voltages:"),
  eq(r"\mathbf I_1 &= y_{11}\mathbf V_1 + y_{12}\mathbf V_2", r"\mathbf I_2 &= y_{21}\mathbf V_1 + y_{22}\mathbf V_2"),
  p(r"Each is found by <b>shorting</b> one port (voltage zero) — the <b>short-circuit admittance</b> parameters:"),
  eq(r"y_{11} = \frac{\mathbf I_1}{\mathbf V_1}\Big|_{\mathbf V_2 = 0},\quad y_{21} = \frac{\mathbf I_2}{\mathbf V_1}\Big|_{\mathbf V_2 = 0},\quad y_{12} = \frac{\mathbf I_1}{\mathbf V_2}\Big|_{\mathbf V_1 = 0},\quad y_{22} = \frac{\mathbf I_2}{\mathbf V_2}\Big|_{\mathbf V_1 = 0}"),
  p(r"The y matrix is the inverse of the z matrix, \([y] = [z]^{-1}\). For the Π network (\(Y_k = 1/Z_k\)) they come straight from the admittances:"),
  eq(r"y_{11} = Y_1 + Y_2,\qquad y_{22} = Y_3 + Y_2,\qquad y_{12} = y_{21} = -Y_2")),
F("pinet", 320, "Π network"),
sec("4. Hybrid (h) and transmission (ABCD) parameters",
  p(r"The <b>hybrid</b> parameters mix the variables — port-1 voltage and port-2 current as outputs:"),
  eq(r"\mathbf V_1 &= h_{11}\mathbf I_1 + h_{12}\mathbf V_2", r"\mathbf I_2 &= h_{21}\mathbf I_1 + h_{22}\mathbf V_2"),
  where(("h_{11}", "input impedance with port 2 shorted (Ω)"), ("h_{12}", "reverse voltage gain with port 1 open (no unit)"),
        ("h_{21}", "forward current gain with port 2 shorted (no unit)"), ("h_{22}", "output admittance with port 1 open (S)")),
  p(r"They suit transistors, whose small-signal model is written \(h_{ie}, h_{re}, h_{fe}, h_{oe}\)."),
  p(r"The <b>transmission</b> (ABCD) parameters relate the input port to the output port, with the output current taken <i>out</i> of the network (\(-\mathbf I_2\)):"),
  eq(r"\mathbf V_1 &= A\mathbf V_2 - B\mathbf I_2", r"\mathbf I_1 &= C\mathbf V_2 - D\mathbf I_2"),
  p(r"\(A\) and \(D\) have no unit, \(B\) is in ohms and \(C\) in siemens. They are made for chains: for two-ports in <b>cascade</b> the overall "
    r"matrix is the product, in order:"),
  eq(r"\begin{bmatrix}A & B\\ C & D\end{bmatrix} = \begin{bmatrix}A_1 & B_1\\ C_1 & D_1\end{bmatrix}\begin{bmatrix}A_2 & B_2\\ C_2 & D_2\end{bmatrix}")),
sec("5. Converting from z parameters",
  p(r"All conversions use the determinant of the z matrix:"),
  eq(r"\Delta_z = z_{11}z_{22} - z_{12}z_{21}"),
  p(r"Then"),
  tbl(["To", "Parameters in terms of z"],
      ["y", r"\(y_{11} = \dfrac{z_{22}}{\Delta_z},\quad y_{12} = \dfrac{-z_{12}}{\Delta_z},\quad y_{21} = \dfrac{-z_{21}}{\Delta_z},\quad y_{22} = \dfrac{z_{11}}{\Delta_z}\)"],
      ["h", r"\(h_{11} = \dfrac{\Delta_z}{z_{22}},\quad h_{12} = \dfrac{z_{12}}{z_{22}},\quad h_{21} = \dfrac{-z_{21}}{z_{22}},\quad h_{22} = \dfrac{1}{z_{22}}\)"],
      ["ABCD", r"\(A = \dfrac{z_{11}}{z_{21}},\quad B = \dfrac{\Delta_z}{z_{21}},\quad C = \dfrac{1}{z_{21}},\quad D = \dfrac{z_{22}}{z_{21}}\)"]),
  p(r"Note \(y_{11} \ne 1/z_{11}\) in general — the two are measured under different port conditions.")),
sec("6. Reciprocal and symmetric two-ports; connections",
  p(r"A network of passive R, L, C (and transformers) is <b>reciprocal</b>: swapping source and meter between the ports gives the same reading. "
    r"In each parameter set this shows up as"),
  eq(r"z_{12} = z_{21},\qquad y_{12} = y_{21},\qquad h_{12} = -h_{21},\qquad AD - BC = 1"),
  p(r"A <b>symmetric</b> two-port looks the same from either side; in addition \(z_{11} = z_{22}\) (equivalently \(A = D\)). Two-ports connected in "
    r"<b>series</b> (both ports) add their z matrices; in <b>parallel</b> they add their y matrices; in <b>cascade</b> they multiply ABCD matrices.")),
sec("7. A terminated two-port",
  p(r"With a load \(Z_L\) on port 2 (\(\mathbf V_2 = -Z_L\mathbf I_2\)), the z equations give the input impedance and voltage gain:"),
  eq(r"Z_{in} = \frac{\mathbf V_1}{\mathbf I_1} = z_{11} - \frac{z_{12}z_{21}}{z_{22} + Z_L},\qquad \frac{\mathbf V_2}{\mathbf V_1} = \frac{z_{21}Z_L}{z_{11}(z_{22} + Z_L) - z_{12}z_{21}}"),
  p(r"With port 2 open (\(Z_L \to \infty\)) these reduce to \(Z_{in} = z_{11}\) and \(\mathbf V_2/\mathbf V_1 = z_{21}/z_{11}\).")),
tip("Key ideas", "Both currents flow into the ports.", "z: open the other port. y: short the other port.",
    r"T network: \(z_{11} = Z_a + Z_c\), \(z_{12} = Z_c\). Π network: \(y_{11} = Y_1 + Y_2\), \(y_{12} = -Y_2\).",
    "Reciprocal: \\(z_{12} = z_{21}\\), \\(AD - BC = 1\\). Cascade: multiply ABCD."),
trap(r"Taking \(y_{11} = 1/z_{11}\).", r"Forgetting the minus sign on \(y_{12}\) and \(y_{21}\).", r"Multiplying ABCD matrices in the wrong order (order matters).",
     r"Using \(+\mathbf I_2\) in the ABCD equations — they use \(-\mathbf I_2\)."),
ex("T network, all parameters", r"A T network has \(Z_a = 2\ \Omega\), \(Z_b = 4\ \Omega\), \(Z_c = 6\ \Omega\). Find its z, y, h and ABCD parameters.",
   [r"z_{11} &= 2 + 6 = 8\ \Omega,\qquad z_{22} = 4 + 6 = 10\ \Omega,\qquad z_{12} = z_{21} = 6\ \Omega",
    r"\Delta_z &= (8)(10) - (6)(6) = 44",
    r"y_{11} &= \frac{10}{44} = 0.2273\ \mathrm S,\qquad y_{12} = y_{21} = \frac{-6}{44} = -0.1364\ \mathrm S,\qquad y_{22} = \frac{8}{44} = 0.1818\ \mathrm S",
    r"h_{11} &= \frac{44}{10} = 4.4\ \Omega,\qquad h_{12} = 0.6,\qquad h_{21} = -0.6,\qquad h_{22} = 0.1\ \mathrm S",
    r"A &= \frac86 = 1.333,\qquad B = \frac{44}6 = 7.333\ \Omega,\qquad C = \frac16 = 0.1667\ \mathrm S,\qquad D = \frac{10}6 = 1.667"],
   r"Check reciprocity: \(AD - BC = 2.222 - 1.222 = 1\) ✓, and \(h_{12} = -h_{21}\) ✓."),
ex("terminated two-port", r"The same network drives a \(10\ \Omega\) load. Find \(Z_{in}\) and \(\mathbf V_2/\mathbf V_1\).",
   [r"Z_{in} &= 8 - \frac{(6)(6)}{10 + 10} = 8 - 1.8 = 6.2\ \Omega",
    r"\frac{\mathbf V_2}{\mathbf V_1} &= \frac{(6)(10)}{8(10 + 10) - 36} = \frac{60}{124} = 0.4839"],
   r"\(Z_{in} = 6.2\ \Omega\); the output is 0.484 of the input."),
)

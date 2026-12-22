r"""Electronics 2 (ECEN 204) — full lesson text (Boylestad's notation) and the course formula sheet.
L: module → lesson HTML; S: module → [(name, LaTeX)] written to content/elec2/formulas.js by patch_orig.py.
Every sheet formula is explained in its lesson. Original circuit figures via OF()."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

OF = lambda name, cap="", w=480: (f'<div class="fig"><img data-orig="{name}" alt="{cap or "figure"}" style="max-width:{w}px">'
                                  + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")
L, S = {}, {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"The midband gain from Electronics 1 assumed every capacitor was either a short (coupling and bypass capacitors) or an open (the transistor's "
  r"internal and wiring capacitances). That is only true in the middle of the band. This module finds where the gain starts to fall at each end."),
sec("1. Why gain changes with frequency",
  p(r"At <b>low</b> frequencies the large coupling capacitors \(C_s\), \(C_C\) and the bypass capacitor \(C_E\) (\(C_S\) in a FET) stop acting as shorts; each "
    r"forms a high-pass RC network and sets a low cutoff \(f_L\). At <b>high</b> frequencies the small junction capacitances (\(C_{be}, C_{bc}, C_{ce}\) or "
    r"\(C_{gs}, C_{gd}, C_{ds}\)), wiring capacitance and the Miller effect stop acting as opens and set a high cutoff \(f_H\). The bandwidth is"),
  eq(r"BW = f_H - f_L"),
  p(r"At either cutoff the gain is \(0.707A_{v_{mid}}\) — 3 dB down — and the output power is half the midband power.")),
sec("2. Decibels, octaves and decades",
  p(r"Gains are expressed in decibels; power ratios use 10 log, voltage ratios 20 log:"),
  eq(r"G_{dB} = 10\log_{10}\frac{P_2}{P_1},\qquad G_{dB} = 20\log_{10}\frac{V_2}{V_1}"),
  p(r"Cascaded gains multiply, so their decibels add: \(G_T = G_1 + G_2 + \cdots\). A factor of 2 in voltage is about 6 dB, 10 is 20 dB, 0.707 is −3 dB, 0.5 "
    r"is −6 dB. One RC network rolls off at 6 dB per <b>octave</b> (frequency doubles), which is 20 dB per <b>decade</b> (frequency ×10). dBm uses 1 mW as reference, "
    r"dBW uses 1 W, and 0 dBW = 30 dBm.")),
OF("m1_2", "Voltage-divider CE amplifier: Cs, CC and CE each set a low cutoff"),
sec("3. Low-frequency response",
  p(r"Treat one capacitor at a time with the others shorted. Each sees a Thevenin resistance \(R\) and gives a cutoff"),
  eq(r"f = \frac{1}{2\pi RC}"),
  p(r"For the BJT voltage-divider amplifier the input capacitor sees the source plus the amplifier's input resistance \(R_i = R_1\parallel R_2\parallel\beta r_e\):"),
  eq(r"f_{L_s} = \frac{1}{2\pi(R_s + R_i)C_s}"),
  p(r"the output capacitor sees the output resistance \(R_o = R_C\parallel r_o\) plus the load:"),
  eq(r"f_{L_C} = \frac{1}{2\pi(R_o + R_L)C_C}"),
  p(r"and the bypass capacitor sees the small resistance looking into the emitter, where the source resistance \(R_s' = R_s\parallel R_1\parallel R_2\) is divided by β:"),
  eq(r"f_{L_E} = \frac{1}{2\pi R_eC_E},\qquad R_e = R_E\parallel\left(\frac{R_s'}{\beta} + r_e\right)"),
  p(r"The overall low cutoff is set mainly by the <b>highest</b> of the three — usually \(f_{L_E}\), because \(R_e\) is small. For a FET amplifier, "
    r"\(f_{L_G} = 1/[2\pi(R_{sig} + R_G)C_G]\), \(f_{L_C} = 1/[2\pi(R_D\parallel r_d + R_L)C_C]\), and the source bypass gives"),
  eq(r"f_{L_S} = \frac{1}{2\pi R_{eq}C_S},\qquad R_{eq} = R_S\parallel\frac{1}{g_m}")),
OF("m1_3", "JFET common-source amplifier with source bypass CS"),
OF("m1_4", "Miller effect: a feedback capacitance looks (1 − Av) times larger at the input"),
sec("4. High-frequency response and the Miller effect",
  p(r"A capacitance \(C_f\) from input to output of an inverting amplifier with gain \(A_v\) appears at the input multiplied by \(1 - A_v\), and at the output "
    r"almost unchanged:"),
  eq(r"C_{M_i} = (1 - A_v)C_f,\qquad C_{M_o} = \left(1 - \frac{1}{A_v}\right)C_f \approx C_f"),
  p(r"In a CE stage \(C_f = C_{bc}\); with \(A_v = -100\) a 4 pF \(C_{bc}\) looks like 404 pF, which is why the input network usually sets \(f_H\). The two high cutoffs are"),
  eq(r"f_{H_i} = \frac{1}{2\pi R_{Th_i}C_i},\qquad R_{Th_i} = R_s\parallel R_1\parallel R_2\parallel R_i,\qquad C_i = C_{W_i} + C_{be} + C_{M_i}"),
  eq(r"f_{H_o} = \frac{1}{2\pi R_{Th_o}C_o},\qquad R_{Th_o} = R_C\parallel R_L\parallel r_o,\qquad C_o = C_{W_o} + C_{ce} + C_{M_o}"),
  p(r"The overall high cutoff is set mainly by the <b>lowest</b> of these. The transistor itself has a limit: \(h_{fe}\) falls 3 dB at"),
  eq(r"f_\beta = \frac{1}{2\pi\beta_{mid}r_e(C_{be} + C_{bc})}"),
  p(r"and β reaches 1 at the unity-gain frequency, which is also the gain–bandwidth product; the common-base α holds up to about \((1 + \beta)f_\beta\), so CB "
    r"has the better high-frequency response:"),
  eq(r"f_T = \beta_{mid}f_\beta")),
OF("m1_5", "High-frequency input network"),
sec("5. Multistage effects",
  p(r"With \(n\) identical non-interacting stages every stage adds its roll-off, so the band shrinks:"),
  eq(r"f_H' = \left(\sqrt{2^{1/n} - 1}\right)f_H,\qquad f_L' = \frac{f_L}{\sqrt{2^{1/n} - 1}}"),
  p(r"\(\sqrt{2^{1/n} - 1} = 0.64,\ 0.51,\ 0.43,\ 0.39\) for \(n = 2, 3, 4, 5\). Two stages roll off at 12 dB/octave (40 dB/decade).")),
sec("6. Square-wave testing",
  p(r"A square wave tests both ends at once. A <b>tilt</b> (sag) of the flat top from \(V\) to \(V'\) shows a poor low-frequency response:"),
  eq(r"P = \frac{V - V'}{V},\qquad f_{L_o} = \frac{P}{\pi}f_s"),
  p(r"and the 10–90% <b>rise time</b> shows the high-frequency limit:"),
  eq(r"BW \approx f_{H_i} = \frac{0.35}{t_r}")),
OF("m1_9", "Tilt measures the low-frequency limit"), OF("m1_10", "Rise time measures the high-frequency limit"),
tip("Key ideas", "Low cutoff: take the highest fL. High cutoff: take the lowest fH.", r"Miller: \(C_{M_i} = (1 - A_v)C_f\).", r"\(f_T = \beta f_\beta\).",
    "At a single-RC cutoff the phase is 45°: leading at low frequency, lagging at high."),
trap(r"Using 10 log for a voltage ratio.", r"Dropping the minus sign: \(A_v = -80\) gives \(81C_f\), not \(79C_f\).", r"Forgetting that \(R_s'\) is divided by β in \(R_e\)."),
ex("input coupling cutoff", r"\(R_s = 1\) kΩ, \(R_1\parallel R_2\parallel\beta r_e = 1.32\) kΩ, \(C_s = 10\ \mu\)F.",
   [r"f_{L_s} &= \frac{1}{2\pi(1\ \mathrm k + 1.32\ \mathrm k)(10\ \mu\mathrm F)} = 6.86\ \mathrm{Hz}"], r"6.86 Hz."),
ex("Miller capacitance", r"A CE stage with \(A_v = -100\) and \(C_{bc} = 4\) pF.", [r"C_{M_i} &= (1 - (-100))(4\ \mathrm{pF}) = 404\ \mathrm{pF}"], r"404 pF at the input."),
)
S[1] = [("Power gain in dB", r"G_{dB} = 10\log_{10}\frac{P_2}{P_1}"), ("Voltage gain in dB", r"G_{dB} = 20\log_{10}\frac{V_2}{V_1}"), ("Bandwidth", r"BW = f_H - f_L"),
        ("RC cutoff", r"f = \frac{1}{2\pi RC}"), ("Input coupling (BJT)", r"f_{L_s} = \frac{1}{2\pi(R_s + R_i)C_s}"), ("Output coupling", r"f_{L_C} = \frac{1}{2\pi(R_o + R_L)C_C}"),
        ("Emitter bypass", r"f_{L_E} = \frac{1}{2\pi R_eC_E},\quad R_e = R_E\parallel\left(\frac{R_s'}{\beta} + r_e\right)"),
        ("FET source bypass", r"f_{L_S} = \frac{1}{2\pi R_{eq}C_S},\quad R_{eq} = R_S\parallel\frac{1}{g_m}"),
        ("Miller capacitances", r"C_{M_i} = (1 - A_v)C_f,\quad C_{M_o} = \left(1 - \frac{1}{A_v}\right)C_f"),
        ("High cutoffs", r"f_{H_i} = \frac{1}{2\pi R_{Th_i}C_i},\quad f_{H_o} = \frac{1}{2\pi R_{Th_o}C_o}"),
        ("Beta cutoff", r"f_\beta = \frac{1}{2\pi\beta_{mid}r_e(C_{be} + C_{bc})}"), ("Unity-gain frequency", r"f_T = \beta_{mid}f_\beta"),
        ("n identical stages", r"f_H' = \left(\sqrt{2^{1/n} - 1}\right)f_H,\quad f_L' = \frac{f_L}{\sqrt{2^{1/n} - 1}}"),
        ("Square-wave tilt", r"P = \frac{V - V'}{V},\quad f_{L_o} = \frac{P}{\pi}f_s"), ("Rise time", r"BW \approx f_{H_i} = \frac{0.35}{t_r}")]

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"Large systems are built from blocks. This module treats each amplifier as a <b>two-port</b> described by three numbers, chains them, and then looks at "
  r"the compound transistor connections that appear inside every IC: the Darlington, the feedback pair, the cascode and the current mirror."),
OF("m2_1", "Two-port model with source and load"),
sec("1. The two-port systems approach",
  p(r"Any amplifier is summarized by its no-load gain \(A_{v_{NL}}\), input impedance \(Z_i\) and output impedance \(Z_o\). Loading is then just voltage division. "
    r"The loaded gain, the gain from the source, and the current gain are"),
  eq(r"A_v = \frac{V_o}{V_i} = A_{v_{NL}}\frac{R_L}{R_L + R_o},\qquad A_{v_s} = \frac{V_o}{V_s} = \frac{R_i}{R_i + R_s}A_v,\qquad A_i = -A_v\frac{Z_i}{R_L}"),
  p(r"The loaded gain is always less than the no-load gain, and source resistance cuts it again. A small \(Z_o\) and a large \(Z_i\) make a stage easy to load and easy to drive.")),
OF("m2_2", "Two cascaded stages: Zi2 loads stage 1"),
sec("2. Cascaded systems",
  p(r"The output of one stage drives the next, so the input impedance of stage 2 is the load of stage 1. With each \(A_{v_k}\) the <b>loaded</b> gain of that stage:"),
  eq(r"A_{v_T} = A_{v_1}A_{v_2}\cdots A_{v_n},\qquad A_{i_T} = -A_{v_T}\frac{Z_{i_1}}{R_L}"),
  p(r"<b>RC coupling</b> blocks dc between stages (independent bias, poor low-frequency response); <b>direct coupling</b> works down to dc but couples the "
    r"biases; <b>transformer coupling</b> isolates dc and matches impedances but is bulky. Two CE stages give 0° overall; a CE followed by an emitter follower "
    r"lowers \(Z_o\) so the chain can drive a small load.")),
OF("m2_3", "Darlington emitter follower"),
sec("3. The Darlington connection",
  p(r"Two transistors, the emitter of the first driving the base of the second, act as one 'super-beta' transistor with about two junction drops:"),
  eq(r"\beta_D = \beta_1\beta_2,\qquad V_{BE_D} \approx 1.6\ \mathrm V"),
  p(r"As an emitter follower biased through \(R_B\):"),
  eq(r"I_B = \frac{V_{CC} - V_{BE_D}}{R_B + \beta_DR_E},\qquad I_E \approx \beta_DI_B"),
  eq(r"Z_i \approx R_B\parallel\beta_DR_E,\qquad A_v \approx 1,\qquad Z_o \approx \frac{r_{e_1}}{\beta_2} + r_{e_2}"),
  p(r"Its strength is current gain and input impedance, not voltage gain. Packaged Darlingtons have \(\beta_D\) of several thousand. A <b>feedback pair</b> "
    r"(pnp driving npn) gives the same \(\beta_1\beta_2\) with only one base–emitter drop and is used in quasi-complementary class B outputs.")),
OF("m2_4", "BJT cascode: CE stage under a CB stage"),
sec("4. The cascode",
  p(r"A CE (or CS) stage drives a CB (or CG) stage stacked on it. The CE stage sees the very low input resistance of the CB stage, so its gain is about −1 "
    r"and its Miller capacitance only about \(2C_{bc}\); the CB stage provides the voltage gain. The result is high gain with a wide bandwidth — used in RF amplifiers.")),
sec("5. Current sources and current mirrors",
  p(r"An ideal current source has infinite output resistance: its current does not depend on the load. A BJT with a fixed base voltage is one. With a "
    r"voltage divider or a Zener setting the base:"),
  eq(r"I_E = \frac{V_B - V_{BE}}{R_E},\qquad I_E = \frac{V_Z - V_{BE}}{R_E}"),
  p(r"the Zener version being stable against supply changes. In a <b>current mirror</b>, a diode-connected \(Q_1\) sets \(V_{BE}\) for a matched \(Q_2\), so \(Q_2\) "
    r"copies the reference current:"),
  eq(r"I \approx I_X = \frac{V_{CC} - V_{BE}}{R_X}"),
  p(r"It needs matched transistors, so it lives inside ICs, biasing differential pairs and op-amps; one reference can feed several mirrors.")),
OF("m2_5", "Basic current mirror"), OF("m2_6", "Zener-stabilized BJT current source"),
tip("Key ideas", r"Loaded gain \(= A_{v_{NL}}R_L/(R_L + R_o)\).", "Cascade: multiply loaded gains.", r"Darlington: \(\beta_D = \beta_1\beta_2\), \(V_{BE} \approx 1.6\) V, \(A_v \approx 1\).",
    "Cascode: wide bandwidth. Mirror: copies a reference current."),
trap("Multiplying no-load gains of cascaded stages.", "Using 0.7 V for a Darlington's VBE.", "Expecting voltage gain from a Darlington follower."),
ex("Darlington follower", r"\(V_{CC} = 18\) V, \(R_B = 3.3\) MΩ, \(R_E = 390\ \Omega\), \(\beta_D = 8000\).",
   [r"I_B &= \frac{18 - 1.6}{3.3\ \mathrm M + 8000(390)} = \frac{16.4}{6.42\ \mathrm M} = 2.55\ \mu\mathrm A", r"I_E &\approx 8000(2.55\ \mu\mathrm A) = 20.4\ \mathrm{mA}",
    r"Z_i &\approx 3.3\ \mathrm M\parallel3.12\ \mathrm M = 1.6\ \mathrm{M\Omega}"], r"20.4 mA with a 1.6 MΩ input impedance."),
)
S[2] = [("Loaded gain", r"A_v = A_{v_{NL}}\frac{R_L}{R_L + R_o}"), ("Including source", r"A_{v_s} = \frac{R_i}{R_i + R_s}A_v"), ("Current gain", r"A_i = -A_v\frac{Z_i}{R_L}"),
        ("Cascade", r"A_{v_T} = A_{v_1}A_{v_2}\cdots,\quad A_{i_T} = -A_{v_T}\frac{Z_{i_1}}{R_L}"), ("Darlington beta", r"\beta_D = \beta_1\beta_2,\quad V_{BE_D} \approx 1.6\ \mathrm V"),
        ("Darlington base current", r"I_B = \frac{V_{CC} - V_{BE_D}}{R_B + \beta_DR_E},\quad I_E \approx \beta_DI_B"),
        ("Darlington impedances", r"Z_i \approx R_B\parallel\beta_DR_E,\quad Z_o \approx \frac{r_{e_1}}{\beta_2} + r_{e_2}"),
        ("Current sources", r"I_E = \frac{V_B - V_{BE}}{R_E},\quad I_E = \frac{V_Z - V_{BE}}{R_E}"), ("Current mirror", r"I \approx I_X = \frac{V_{CC} - V_{BE}}{R_X}")]

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"A <b>power amplifier</b> (large-signal amplifier) is judged not by gain but by how efficiently it turns dc supply power into ac load power, how much "
  r"power it can handle, and how much it distorts:"),
eq(r"\eta = \frac{P_o(\mathrm{ac})}{P_i(\mathrm{dc})}\times100\%"),
sec("1. Classes of operation",
  tbl(["Class", "Output conducts for", "Maximum efficiency", "Notes"],
      ["A", "360°", "25% series-fed, 50% transformer-coupled", "lowest distortion, wasteful"], ["AB", "between 180° and 360°", "between A and B", "small bias removes crossover distortion"],
      ["B", "180° (each transistor)", "78.5%", "push-pull pair, crossover distortion"], ["C", "less than 180°", "high", "tuned (RF) circuits only"],
      ["D", "switching (PWM)", "over 90%", "transistors fully on or off"])),
OF("m3_1", "Series-fed class A amplifier"),
sec("2. Series-fed class A",
  p(r"The quiescent current flows all the time, so the supply delivers"),
  eq(r"P_i(\mathrm{dc}) = V_{CC}I_{CQ}"),
  p(r"while the load receives only the signal power (peak values):"),
  eq(r"P_o(\mathrm{ac}) = \frac{V_{CE}(p)I_C(p)}{2} = \frac{I_C^2(p)R_C}{2} = \frac{V_{CE}^2(p)}{2R_C}"),
  p(r"Most of the input heats \(R_C\) and the transistor; the maximum efficiency is 25%.")),
OF("m3_2", "Transformer-coupled class A amplifier"),
sec("3. Transformer-coupled class A",
  p(r"A transformer with turns ratio \(a = N_1/N_2\) reflects the load and transforms voltage and current:"),
  eq(r"R_L' = a^2R_L,\qquad V_2 = \frac{V_1}{a},\qquad I_2 = aI_1"),
  p(r"The dc load line is nearly vertical (only winding resistance), so the collector swings up to about \(2V_{CC}\). From the swings read off the characteristic:"),
  eq(r"P_o(\mathrm{ac}) = \frac{(V_{CE_{max}} - V_{CE_{min}})(I_{C_{max}} - I_{C_{min}})}{8},\qquad \eta_{max} = 50\%")),
OF("m3_3", "Complementary-symmetry class B push-pull stage"),
sec("4. Class B push-pull",
  p(r"Two transistors each conduct for one half-cycle: complementary symmetry (npn + pnp), quasi-complementary (feedback pair + Darlington) or transformer "
    r"push-pull. With output peak \(V_L(p)\) and \(I_L(p) = V_L(p)/R_L\), the supply current is a full-wave rectified wave whose average is \((2/\pi)I(p)\):"),
  eq(r"P_i(\mathrm{dc}) = V_{CC}\left(\frac{2}{\pi}I(p)\right),\qquad P_o(\mathrm{ac}) = \frac{V_L^2(p)}{2R_L}"),
  eq(r"\eta = \frac{\pi}{4}\frac{V_L(p)}{V_{CC}}\times100\%,\qquad P_{2Q} = P_i - P_o"),
  p(r"At full swing (\(V_L(p) = V_{CC}\)) the efficiency peaks at 78.5%:"),
  eq(r"P_o(\mathrm{max}) = \frac{V_{CC}^2}{2R_L}"),
  p(r"but the transistors dissipate most at about 63.6% of full swing, not at full output:"),
  eq(r"P_{2Q}(\mathrm{max}) = \frac{2V_{CC}^2}{\pi^2R_L}\quad\text{at } V_L(p) = \frac{2V_{CC}}{\pi}"),
  p(r"Each transistor dissipates half of \(P_{2Q}\). <b>Crossover distortion</b> appears near zero, where neither transistor is on (each needs about 0.7 V); a small "
    r"forward bias (diodes or a \(V_{BE}\) multiplier) gives class AB and removes it. Push-pull also cancels even harmonics.")),
sec("5. Distortion",
  p(r"Nonlinearity adds harmonics. With fundamental amplitude \(A_1\) and \(n\)th harmonic \(A_n\):"),
  eq(r"\%D_n = \frac{|A_n|}{|A_1|}\times100\%,\qquad \%THD = \sqrt{D_2^2 + D_3^2 + D_4^2 + \cdots}\times100\%"),
  p(r"From a characteristic, the <b>three-point method</b> estimates the second harmonic:"),
  eq(r"\%D_2 = \frac{\left|\tfrac12(V_{CE_{max}} + V_{CE_{min}}) - V_{CE_Q}\right|}{V_{CE_{max}} - V_{CE_{min}}}\times100\%")),
OF("m3_7", "Thermal path from junction to air"),
sec("6. Heat sinking",
  p(r"Heat flows from junction to case to sink to air like current through series resistances (°C/W):"),
  eq(r"P_D = \frac{T_J - T_A}{\theta_{JC} + \theta_{CS} + \theta_{SA}}"),
  p(r"Above 25 °C case temperature the allowed dissipation is derated:"),
  eq(r"P_D(T) = P_D(25^\circ\mathrm C) - (\text{derating factor})(T - 25^\circ\mathrm C)")),
tip("Key ideas", "A 25/50%, B 78.5%, D > 90%.", r"Class B: \(P_i = V_{CC}(2/\pi)I(p)\), \(\eta = (\pi/4)V_L(p)/V_{CC}\).", "Maximum dissipation at 63.6% swing.", "Thermal resistances add in series."),
trap(r"Using \(V_p^2/R\) for power — it is \(V_p^2/(2R)\) or \(V_{rms}^2/R\).", r"Reflecting a load by \(a\) instead of \(a^2\).", "Assuming class B dissipates most at full output."),
ex("class B", r"\(V_{CC} = 25\) V, \(R_L = 8\ \Omega\), \(V_L(p) = 20\) V.",
   [r"I_L(p) &= \frac{20}{8} = 2.5\ \mathrm A,\qquad P_i = 25\left(\frac2\pi\right)(2.5) = 39.8\ \mathrm W", r"P_o &= \frac{20^2}{2(8)} = 25\ \mathrm W,\qquad \eta = \frac{25}{39.8} = 62.8\%",
    r"P_{2Q} &= 39.8 - 25 = 14.8\ \mathrm W\ \ (7.4\ \mathrm W\ \text{each})"], r"25 W out at 62.8% efficiency."),
)
S[3] = [("Efficiency", r"\eta = \frac{P_o(\mathrm{ac})}{P_i(\mathrm{dc})}\times100\%"), ("Class A input", r"P_i(\mathrm{dc}) = V_{CC}I_{CQ}"),
        ("Class A output", r"P_o(\mathrm{ac}) = \frac{V_{CE}(p)I_C(p)}{2} = \frac{V_{CE}^2(p)}{2R_C}"), ("Reflected load", r"R_L' = a^2R_L,\quad a = \frac{N_1}{N_2}"),
        ("Transformer class A output", r"P_o(\mathrm{ac}) = \frac{(V_{CE_{max}} - V_{CE_{min}})(I_{C_{max}} - I_{C_{min}})}{8}"),
        ("Class B input", r"P_i(\mathrm{dc}) = V_{CC}\left(\frac2\pi I(p)\right)"), ("Class B output", r"P_o(\mathrm{ac}) = \frac{V_L^2(p)}{2R_L}"),
        ("Class B efficiency", r"\eta = \frac\pi4\frac{V_L(p)}{V_{CC}}\times100\%"), ("Class B max output", r"P_o(\mathrm{max}) = \frac{V_{CC}^2}{2R_L}"),
        ("Class B max dissipation (both)", r"P_{2Q}(\mathrm{max}) = \frac{2V_{CC}^2}{\pi^2R_L}"), ("Harmonic distortion", r"\%D_n = \frac{|A_n|}{|A_1|}\times100\%"),
        ("THD", r"\%THD = \sqrt{D_2^2 + D_3^2 + \cdots}\times100\%"), ("Thermal", r"P_D = \frac{T_J - T_A}{\theta_{JC} + \theta_{CS} + \theta_{SA}}")]

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"The differential amplifier is the input stage of every op-amp. Understanding it explains the op-amp's two inputs, its rejection of common noise, "
  r"and its dc and speed limits."),
OF("m4_1", "BJT differential amplifier"),
sec("1. The differential amplifier: dc bias",
  p(r"Two matched transistors share one emitter resistor \(R_E\) returned to \(-V_{EE}\). With both bases at 0 V the emitters sit at −0.7 V and"),
  eq(r"I_E = \frac{V_{EE} - 0.7\ \mathrm V}{R_E},\qquad I_{C_1} = I_{C_2} = \frac{I_E}{2},\qquad V_C = V_{CC} - I_CR_C"),
  p(r"The ac resistance uses the current in each transistor, \(r_e = 26\ \mathrm{mV}/I_C\).")),
sec("2. AC operation",
  p(r"With one input driven and the output at one collector (single-ended), and for a differential input \(V_d = V_{i_1} - V_{i_2}\):"),
  eq(r"|A_v| = \frac{R_C}{2r_e},\qquad V_o = \frac{R_C}{2r_e}V_d"),
  p(r"Opposite inputs of equal size double the single-ended output, and taking the output between the collectors doubles it again. The same signal on both "
    r"inputs (common mode) is barely amplified:"),
  eq(r"A_c = \frac{\beta R_C}{r_i + 2(\beta + 1)R_E} \approx \frac{R_C}{2R_E}"),
  p(r"A constant-current source in place of \(R_E\) makes \(A_c\) smaller still. BiFET, BiMOS and CMOS versions use FETs for very high input impedance.")),
sec("3. Common-mode rejection",
  p(r"Any pair of inputs splits into a difference and an average:"),
  eq(r"V_d = V_{i_1} - V_{i_2},\qquad V_c = \tfrac12(V_{i_1} + V_{i_2})"),
  p(r"and the output responds to each with its own gain:"),
  eq(r"V_o = A_dV_d + A_cV_c = A_dV_d\left(1 + \frac{1}{CMRR}\frac{V_c}{V_d}\right)"),
  p(r"The <b>common-mode rejection ratio</b> measures how well noise picked up equally on both inputs is rejected:"),
  eq(r"CMRR = \frac{A_d}{A_c},\qquad CMRR(\mathrm{dB}) = 20\log_{10}\frac{A_d}{A_c}")),
OF("m4_2", "Inverting amplifier"), OF("m4_3", "Non-inverting amplifier"),
sec("4. The ideal op-amp",
  p(r"An ideal op-amp has infinite open-loop gain and input impedance, zero output impedance and infinite bandwidth. With negative feedback its inputs sit "
    r"at the same voltage (a <b>virtual ground</b> when + is grounded) and draw no current. The basic stages are"),
  eq(r"\frac{V_o}{V_1} = -\frac{R_f}{R_1}\ \ \text{(inverting)},\qquad \frac{V_o}{V_1} = 1 + \frac{R_f}{R_1}\ \ \text{(non-inverting)},\qquad V_o = V_1\ \ \text{(follower)}"),
  p(r"The inverting stage's input impedance is \(R_1\); the non-inverting stage's is very high.")),
sec("5. DC offset",
  p(r"A real op-amp has an <b>input offset voltage</b> \(V_{IO}\), which appears at the output multiplied by the non-inverting gain (even in an inverting circuit):"),
  eq(r"V_o(\text{offset due to } V_{IO}) = V_{IO}\frac{R_1 + R_f}{R_1}"),
  p(r"and input bias currents, whose average and difference are"),
  eq(r"I_{IB} = \frac{I_{IB}^+ + I_{IB}^-}{2},\qquad I_{IO} = \left|I_{IB}^+ - I_{IB}^-\right|"),
  p(r"With a compensating resistor \(R_C = R_1\parallel R_f\) at the + input only the offset current matters:"),
  eq(r"V_o(\text{offset due to } I_{IO}) = I_{IO}R_f"),
  p(r"The total output offset is the sum of the two contributions.")),
sec("6. Frequency and speed limits",
  p(r"The open-loop gain \(A_{VD}\) rolls off from a low corner \(f_C\). Its product with \(f_C\) is constant — the unity-gain bandwidth — so closing the loop "
    r"for a gain \(A_{CL}\) gives a proportionally wider bandwidth:"),
  eq(r"f_1 = A_{VD}f_C,\qquad f_{CL} = \frac{f_1}{A_{CL}}"),
  p(r"The output also cannot change faster than the <b>slew rate</b>. A sine of output peak \(K\) is undistorted only if \(\omega K \le SR\):"),
  eq(r"SR = \frac{\Delta V_o}{\Delta t},\qquad f_{max} = \frac{SR}{2\pi K}")),
OF("m4_4", "Open-loop op-amp (no feedback) for comparison"),
tip("Key ideas", r"Diff amp: \(|A_v| = R_C/2r_e\), \(A_c \approx R_C/2R_E\).", r"CMRR = \(A_d/A_c\).", r"Inverting \(-R_f/R_1\); non-inverting \(1 + R_f/R_1\).", r"\(f_{max} = SR/(2\pi K)\)."),
trap(r"Using the tail current in \(r_e\) (it is \(I_E/2\) per transistor).", r"Mixing \(V_c\) (average) and \(V_d\) (difference).", "Using the input peak in the slew-rate check — multiply by the gain first."),
ex("diff-amp bias and gain", r"\(V_{CC} = V_{EE} = 9\) V, \(R_E = 43\) kΩ, \(R_C = 47\) kΩ.",
   [r"I_E &= \frac{9 - 0.7}{43\ \mathrm k} = 193\ \mu\mathrm A,\qquad I_C = 96.5\ \mu\mathrm A", r"V_C &= 9 - (96.5\ \mu\mathrm A)(47\ \mathrm k) = 4.46\ \mathrm V,\qquad r_e = \frac{26\ \mathrm{mV}}{96.5\ \mu\mathrm A} = 269\ \Omega",
    r"|A_v| &= \frac{47\ \mathrm k}{2(269)} = 87"], r"\(V_C = 4.46\) V; single-ended gain 87."),
ex("slew rate", r"An op-amp with \(SR = 0.5\) V/µs must deliver a 10 V peak sine.", [r"f_{max} &= \frac{0.5\times10^6}{2\pi(10)} = 7.96\ \mathrm{kHz}"], r"about 8 kHz before slew distortion."),
)
S[4] = [("Diff amp tail current", r"I_E = \frac{V_{EE} - 0.7}{R_E},\quad I_C = \frac{I_E}{2}"), ("Single-ended gain", r"|A_v| = \frac{R_C}{2r_e}"),
        ("Common-mode gain", r"A_c \approx \frac{R_C}{2R_E}"), ("Difference and common signals", r"V_d = V_{i_1} - V_{i_2},\quad V_c = \tfrac12(V_{i_1} + V_{i_2})"),
        ("Output", r"V_o = A_dV_d + A_cV_c"), ("CMRR", r"CMRR = \frac{A_d}{A_c},\quad CMRR(\mathrm{dB}) = 20\log\frac{A_d}{A_c}"),
        ("Inverting", r"\frac{V_o}{V_1} = -\frac{R_f}{R_1}"), ("Non-inverting", r"\frac{V_o}{V_1} = 1 + \frac{R_f}{R_1}"),
        ("Offset from VIO", r"V_o = V_{IO}\frac{R_1 + R_f}{R_1}"), ("Offset from IIO", r"V_o = I_{IO}R_f"),
        ("Bias currents", r"I_{IB} = \frac{I_{IB}^+ + I_{IB}^-}{2},\quad I_{IO} = |I_{IB}^+ - I_{IB}^-|"), ("Gain-bandwidth", r"f_1 = A_{VD}f_C,\quad f_{CL} = \frac{f_1}{A_{CL}}"),
        ("Slew rate", r"SR = \frac{\Delta V_o}{\Delta t},\quad f_{max} = \frac{SR}{2\pi K}")]

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"With the ideal op-amp rules (no input current, inputs at the same voltage) almost any linear function can be built from resistors and capacitors. "
  r"In a chain of op-amp stages the gains simply multiply, \(A = A_1A_2A_3\), because each output has near-zero impedance and does not load the next."),
OF("m5_1", "Three-input summing amplifier"),
sec("1. Summing amplifier",
  p(r"Each input current flows independently into the virtual ground and all of them through \(R_f\):"),
  eq(r"V_o = -\left(\frac{R_f}{R_1}V_1 + \frac{R_f}{R_2}V_2 + \frac{R_f}{R_3}V_3\right)"),
  p(r"Equal resistors add; \(R_1 = R_2 = R_3 = 3R_f\) averages; weighted inputs make a simple DAC or audio mixer.")),
OF("m5_2", "Difference amplifier"),
sec("2. Subtractor and instrumentation amplifier",
  p(r"With \(R_1\) on both inputs and \(R_2\) in the feedback and to ground, the circuit amplifies only the difference:"),
  eq(r"V_o = \frac{R_2}{R_1}(V_2 - V_1)"),
  p(r"The three-op-amp <b>instrumentation amplifier</b> buffers both inputs and sets its gain with one resistor \(R_P\), giving very high input impedance and CMRR:"),
  eq(r"V_o = \left(1 + \frac{2R}{R_P}\right)(V_1 - V_2)")),
OF("m5_3", "Three-op-amp instrumentation amplifier"),
sec("3. Buffers and controlled sources",
  tbl(["Source", "Op-amp circuit result"], ["Voltage-controlled voltage source", r"\(V_o = kV_1\) (inverting or non-inverting amplifier)"],
      ["Voltage-controlled current source", r"\(I_L = V_1/R_1\), independent of \(R_L\) (load in the feedback path)"],
      ["Current-controlled voltage source", r"\(V_o = -I_1R_L\) (transresistance)"], ["Current-controlled current source", r"\(I_o = (1 + R_1/R_2)I_1\)"]),
  p(r"In formula form:"),
  eq(r"I_L = \frac{V_1}{R_1},\qquad V_o = -I_1R_L,\qquad I_o = \left(1 + \frac{R_1}{R_2}\right)I_1"),
  p(r"A unity follower isolates a high-impedance source from a load; several buffers can drive separate loads from one signal.")),
OF("m5_4", "Voltage-controlled current source"), OF("m5_5", "Current-controlled current source"),
OF("m5_6", "Op-amp integrator"),
sec("4. Integrator",
  p(r"With \(R\) in and \(C\) in the feedback, the capacitor current \(v_i/R\) integrates:"),
  eq(r"v_o(t) = -\frac{1}{RC}\int v_i(t)\,dt"),
  p(r"A dc input \(V\) gives a ramp, changing at \(V/RC\) volts per second until the output saturates:"),
  eq(r"v_o = -\frac{V}{RC}t"),
  p(r"A square wave of peak \(\pm V_p\) at frequency \(f\) becomes a triangle of peak-to-peak"),
  eq(r"\Delta V_o = \frac{V_p}{2fRC}"),
  p(r"A sine \(V_p\sin\omega t\) becomes a cosine of peak \(V_p/(\omega RC)\) — a −20 dB/decade low-pass slope. Practical integrators put a large resistor across \(C\) to limit dc gain.")),
OF("m5_7", "Op-amp differentiator"),
sec("5. Differentiator",
  p(r"With \(C\) in and \(R\) in the feedback:"),
  eq(r"v_o(t) = -RC\frac{dv_i(t)}{dt}"),
  p(r"A ramp of slope \(m\) gives a constant \(-RCm\); a triangle becomes a square; a square becomes spikes at each edge; a sine becomes a cosine of peak "
    r"\(\omega RCV_p\). The gain rises with frequency, so it amplifies noise — a small series resistor with \(C\) limits it.")),
tip("Key ideas", "Summing: each input weighted by Rf/Rk, inverted.", r"Instrumentation: \(1 + 2R/R_P\).", r"Integrator slope \(V/RC\); differentiator \(-RC\,dv/dt\)."),
trap("Dropping the minus sign of a summing amplifier.", r"Using \(1 + R/R_P\) for the instrumentation amp.", "Unit slips with µF and kΩ in RC."),
ex("integrator", r"\(R = 100\) kΩ, \(C = 0.1\ \mu\)F, 2 V dc input. Find the output after 25 ms.",
   [r"\frac{V}{RC} &= \frac{2}{(100\ \mathrm k)(0.1\ \mu)} = 200\ \mathrm{V/s}", r"v_o &= -200(0.025) = -5\ \mathrm V"], r"−5 V."),
)
S[5] = [("Summing amplifier", r"V_o = -\left(\frac{R_f}{R_1}V_1 + \frac{R_f}{R_2}V_2 + \frac{R_f}{R_3}V_3\right)"), ("Difference amplifier", r"V_o = \frac{R_2}{R_1}(V_2 - V_1)"),
        ("Instrumentation amplifier", r"V_o = \left(1 + \frac{2R}{R_P}\right)(V_1 - V_2)"), ("VCCS", r"I_L = \frac{V_1}{R_1}"), ("CCVS", r"V_o = -I_1R_L"),
        ("CCCS", r"I_o = \left(1 + \frac{R_1}{R_2}\right)I_1"), ("Integrator", r"v_o(t) = -\frac{1}{RC}\int v_i(t)\,dt"), ("Integrator, dc input", r"v_o = -\frac{V}{RC}t"),
        ("Integrator, square input", r"\Delta V_o = \frac{V_p}{2fRC}"), ("Differentiator", r"v_o(t) = -RC\frac{dv_i(t)}{dt}")]

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"Negative feedback trades gain for almost everything else: stable gain, wider bandwidth, less distortion and noise, and better impedances. "
  r"This module quantifies the trade and classifies the four ways to apply it."),
sec("1. The feedback equation",
  p(r"A fraction β of the output is returned and subtracted from the input. With open-loop gain \(A\):"),
  eq(r"A_f = \frac{A}{1 + \beta A}"),
  p(r"\(\beta A\) is the <b>loop gain</b> and \(D = 1 + \beta A\) the desensitivity (amount of feedback, often quoted as \(20\log D\)). When the loop gain is large:"),
  eq(r"A_f \approx \frac{1}{\beta}\qquad(\beta A \gg 1)"),
  p(r"— the gain depends only on the feedback network.")),
sec("2. What negative feedback improves",
  p(r"Gain changes are reduced by the factor \(D\):"),
  eq(r"\frac{dA_f}{A_f} = \frac{1}{1 + \beta A}\frac{dA}{A}"),
  p(r"The bandwidth widens by the same factor at both ends (gain × bandwidth stays constant):"),
  eq(r"f_{H_f} = f_H(1 + \beta A),\qquad f_{L_f} = \frac{f_L}{1 + \beta A}"),
  p(r"and distortion and noise generated inside the amplifier fall by \(1 + \beta A\).")),
sec("3. The four connections",
  p(r"The name says what is sampled at the output (voltage or current) and how it is mixed at the input (series or shunt). Series mixing multiplies the input "
    r"impedance by \(D\); shunt mixing divides it. Voltage sampling divides the output impedance; current sampling multiplies it:"),
  eq(r"Z_{if} = Z_i(1 + \beta A)\ \text{(series)},\qquad Z_{if} = \frac{Z_i}{1 + \beta A}\ \text{(shunt)}"),
  eq(r"Z_{of} = \frac{Z_o}{1 + \beta A}\ \text{(voltage sampling)},\qquad Z_{of} = Z_o(1 + \beta A)\ \text{(current sampling)}"),
  tbl(["Connection", "Also called", "Stabilizes", r"\(Z_{if}\)", r"\(Z_{of}\)"],
      ["Voltage-series", "series-shunt", r"voltage gain \(V_o/V_s\)", "↑", "↓"], ["Voltage-shunt", "shunt-shunt", r"transresistance \(V_o/I_s\)", "↓", "↓"],
      ["Current-series", "series-series", r"transconductance \(I_o/V_s\)", "↑", "↑"], ["Current-shunt", "shunt-series", r"current gain \(I_o/I_s\)", "↓", "↑"])),
OF("m6_1", "Unbypassed RS: current-series feedback"),
sec("4. Practical examples",
  p(r"An <b>unbypassed source resistor</b> is current-series feedback; for a FET"),
  eq(r"A_f = \frac{-g_mR_D}{1 + g_mR_S}"),
  p(r"The op-amp <b>non-inverting</b> amplifier is voltage-series with \(\beta = R_1/(R_1 + R_f)\), so \(A_f \approx 1 + R_f/R_1\). A collector-to-base resistor and the op-amp "
    r"inverting amplifier are voltage-shunt. The emitter follower is voltage-series with β = 1.")),
sec("5. Stability",
  p(r"At high frequency the phase of βA grows. If it reaches 180° while \(|\beta A| \ge 1\), the feedback turns positive and the amplifier oscillates (Nyquist: the "
    r"plot of βA must not enclose −1). The margins measure how far away that is:"),
  eq(r"GM = -20\log|\beta A|\ \text{at } \angle\beta A = 180^\circ,\qquad PM = 180^\circ - |\angle\beta A|\ \text{at } |\beta A| = 1"),
  p(r"The gain margin must be positive; designs aim for at least 45° of phase margin.")),
tip("Key ideas", r"\(A_f = A/(1 + \beta A) \approx 1/\beta\).", "Everything improves by 1 + βA; gain drops by it.", "Series raises Zi; voltage sampling lowers Zo."),
trap("Thinking positive feedback is 'more' feedback — it causes oscillation.", "Expecting bandwidth to shrink — it widens.", "Deciding Zo before checking what is sampled."),
ex("gain stability", r"\(A\) changes by 20% with \(\beta A = 99\).", [r"\frac{dA_f}{A_f} &= \frac{1}{1 + 99}(20\%) = 0.2\%"], r"only 0.2%."),
ex("feedback numbers", r"\(A = 1000\), \(\beta = 0.099\).",
   [r"1 + \beta A &= 1 + 99 = 100,\qquad A_f = \frac{1000}{100} = 10 \approx \frac{1}{0.099} = 10.1"], r"a closed-loop gain of 10, with 40 dB of feedback."),
)
S[6] = [("Closed-loop gain", r"A_f = \frac{A}{1 + \beta A}"), ("Large loop gain", r"A_f \approx \frac1\beta"), ("Gain sensitivity", r"\frac{dA_f}{A_f} = \frac{1}{1 + \beta A}\frac{dA}{A}"),
        ("Series mixing", r"Z_{if} = Z_i(1 + \beta A)"), ("Shunt mixing", r"Z_{if} = \frac{Z_i}{1 + \beta A}"), ("Voltage sampling", r"Z_{of} = \frac{Z_o}{1 + \beta A}"),
        ("Current sampling", r"Z_{of} = Z_o(1 + \beta A)"), ("Bandwidth", r"f_{H_f} = f_H(1 + \beta A),\quad f_{L_f} = \frac{f_L}{1 + \beta A}"),
        ("FET current-series", r"A_f = \frac{-g_mR_D}{1 + g_mR_S}"), ("Gain and phase margin", r"GM = -20\log|\beta A|,\quad PM = 180^\circ - |\angle\beta A|")]

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"An oscillator is an amplifier with positive feedback and no input. Noise at power-up contains every frequency; the frequency-selective network passes "
  r"one frequency back in phase, and it grows."),
sec("1. The Barkhausen criterion",
  p(r"Steady oscillation needs a loop gain of exactly one with zero net phase shift around the loop:"),
  eq(r"|\beta A| = 1,\qquad \angle\beta A = 0^\circ\ (360^\circ)"),
  p(r"To start, the loop gain is made slightly greater than 1; the amplitude grows until amplifier nonlinearity (or an AGC element — lamp, diodes, JFET) brings "
    r"it back to 1. If \(\beta A < 1\) the oscillation dies. An inverting amplifier gives 180°, so its network must add another 180°; a non-inverting amplifier "
    r"needs a network with 0° at the oscillation frequency.")),
OF("m7_3", "Op-amp RC phase-shift oscillator"),
sec("2. RC phase-shift oscillator",
  p(r"Three identical RC sections give 180° at one frequency, where the network attenuates by 29:"),
  eq(r"f = \frac{1}{2\pi RC\sqrt6},\qquad \beta = \frac{1}{29},\qquad |A| \ge 29"),
  p(r"In the op-amp version the inverting amplifier needs \(R_f \ge 29R\) (the last R of the network is the op-amp's input resistor); a FET version needs "
    r"\(|A| = g_mR_L \ge 29\) with \(R_L = R_D\parallel r_d\).")),
OF("m7_5", "Wien bridge oscillator"),
sec("3. Wien bridge oscillator",
  p(r"A series \(R_1C_1\) and a parallel \(R_2C_2\) form a lead–lag network with 0° shift at"),
  eq(r"f_o = \frac{1}{2\pi\sqrt{R_1C_1R_2C_2}},\qquad \frac{R_3}{R_4} = \frac{R_1}{R_2} + \frac{C_2}{C_1}"),
  p(r"With \(R_1 = R_2 = R\) and \(C_1 = C_2 = C\), the network gives β = 1/3, so the non-inverting gain must be 3:"),
  eq(r"f_o = \frac{1}{2\pi RC},\qquad R_3 = 2R_4"),
  p(r"It is the standard low-distortion audio oscillator, tuned with a ganged capacitor or potentiometer.")),
sec("4. LC tuned oscillators",
  p(r"At RF, where RC networks need impractically small parts, an LC tank sets the frequency. <b>Colpitts</b> splits the capacitance; the two capacitors combine "
    r"like series capacitors:"),
  eq(r"f_o = \frac{1}{2\pi\sqrt{LC_{eq}}},\qquad C_{eq} = \frac{C_1C_2}{C_1 + C_2}"),
  p(r"<b>Hartley</b> splits the inductance (with mutual inductance \(M\)):"),
  eq(r"f_o = \frac{1}{2\pi\sqrt{L_{eq}C}},\qquad L_{eq} = L_1 + L_2 + 2M"),
  p(r"<b>Clapp</b> adds a small \(C_3\) in series with \(L\) in a Colpitts; \(C_3\) dominates, so the frequency is more stable.")),
OF("m7_8", "Colpitts tank"), OF("m7_9", "Hartley tank"),
sec("5. Crystal and relaxation oscillators",
  p(r"A <b>quartz crystal</b> is piezoelectric; its equivalent circuit is a series RLC (very large L, tiny C) shunted by the holder capacitance \(C_M\). It has a "
    r"series-resonant frequency (lowest impedance) and a slightly higher parallel-resonant frequency (highest impedance), and its very high Q gives excellent stability."),
  p(r"In a <b>UJT relaxation oscillator</b>, \(C_T\) charges through \(R_T\) until the emitter reaches \(V_P \approx \eta V_{BB} + V_D\); the UJT fires and discharges it. "
    r"The emitter gives a sawtooth, the bases give pulses, at"),
  eq(r"f_o \approx \frac{1}{R_TC_T\ln[1/(1 - \eta)]}"),
  where((r"\eta", "intrinsic stand-off ratio, typically 0.5–0.8"))),
OF("m7_10", "UJT relaxation oscillator"),
tip("Key ideas", "Barkhausen: |βA| = 1, 0° around the loop.", r"Phase shift: \(\sqrt6\), gain 29. Wien: gain 3.", "Colpitts: C's in series. Hartley: L's add (+2M)."),
trap(r"Using gain 3 for the phase-shift oscillator (it is 29).", "Adding Colpitts capacitors in parallel."),
ex("phase-shift and Wien", r"\(R = 10\) kΩ with \(C = 1\) nF (phase shift), and \(C = 10\) nF (Wien, equal parts).",
   [r"f &= \frac{1}{2\pi(10\ \mathrm k)(1\ \mathrm n)\sqrt6} = 6.50\ \mathrm{kHz},\qquad R_f \ge 29(10\ \mathrm k) = 290\ \mathrm{k\Omega}", r"f_o &= \frac{1}{2\pi(10\ \mathrm k)(10\ \mathrm n)} = 1.59\ \mathrm{kHz}"],
   r"6.50 kHz with \(R_f \ge 290\) kΩ; 1.59 kHz with \(R_3 = 2R_4\)."),
ex("Colpitts and UJT", r"Colpitts: \(C_1 = C_2 = 0.01\ \mu\)F, \(L = 100\ \mu\)H. UJT: \(R_T = 10\) kΩ, \(C_T = 0.1\ \mu\)F, η = 0.6.",
   [r"C_{eq} &= 5\ \mathrm{nF},\qquad f_o = \frac{1}{2\pi\sqrt{(100\ \mu)(5\ \mathrm n)}} = 225\ \mathrm{kHz}", r"f_o &\approx \frac{1}{(10\ \mathrm k)(0.1\ \mu)\ln2.5} = 1.09\ \mathrm{kHz}"],
   r"225 kHz; 1.09 kHz."),
)
S[7] = [("Barkhausen", r"|\beta A| = 1,\quad \angle\beta A = 0^\circ"), ("RC phase shift", r"f = \frac{1}{2\pi RC\sqrt6},\quad |A| \ge 29"),
        ("Wien bridge", r"f_o = \frac{1}{2\pi\sqrt{R_1C_1R_2C_2}}"), ("Wien gain condition", r"\frac{R_3}{R_4} = \frac{R_1}{R_2} + \frac{C_2}{C_1}\quad(R_3 = 2R_4 \text{ for equal parts})"),
        ("Colpitts", r"f_o = \frac{1}{2\pi\sqrt{LC_{eq}}},\quad C_{eq} = \frac{C_1C_2}{C_1 + C_2}"), ("Hartley", r"f_o = \frac{1}{2\pi\sqrt{L_{eq}C}},\quad L_{eq} = L_1 + L_2 + 2M"),
        ("UJT oscillator", r"f_o \approx \frac{1}{R_TC_T\ln[1/(1 - \eta)]}")]

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
sec("1. What a filter does",
  ul(r"<b>Low-pass</b> — passes dc up to \(f_{OH}\), attenuates above.", r"<b>High-pass</b> — attenuates below \(f_{OL}\), passes above.",
     r"<b>Band-pass</b> — passes \(f_{OL}\) to \(f_{OH}\). <b>Band-stop</b> (notch) — rejects a band, e.g. 60 Hz hum.", r"<b>All-pass</b> — flat gain, changes only the phase."),
  p(r"Active filters use op-amps with R and C: no inductors, they can have gain, high input and low output impedance, and stages cascade without loading. "
    r"They need a supply, and the op-amp's bandwidth caps the highest frequency.")),
sec("2. Order and roll-off",
  p(r"Each RC pole adds 20 dB/decade (6 dB/octave), so an \(n\)th-order filter rolls off at \(20n\) dB/decade, and far beyond cutoff the attenuation is about"),
  eq(r"20n\log\frac{f}{f_c}\ \mathrm{dB}"),
  p(r"'Order' counts the reactive elements (poles), not the op-amps.")),
OF("m8_3", "First-order low-pass active filter"),
sec("3. First- and second-order op-amp filters",
  p(r"In Boylestad's circuits a non-inverting op-amp with \(R_G\), \(R_F\) sets the passband gain, and \(R_1C_1\) sets the cutoff:"),
  eq(r"A_v = 1 + \frac{R_F}{R_G},\qquad f_{OH} = \frac{1}{2\pi R_1C_1}\ \text{(low-pass)},\qquad f_{OL} = \frac{1}{2\pi R_1C_1}\ \text{(high-pass)}"),
  p(r"The passband gain does not move the cutoff. A first-order low-pass has"),
  eq(r"|H(f)| = \frac{A_v}{\sqrt{1 + (f/f_c)^2}},\qquad \phi = -\tan^{-1}\frac{f}{f_c}"),
  p(r"— −3 dB and −45° at \(f_c\). A second-order section rolls off at 40 dB/decade; with \(R_1 = R_2\), \(C_1 = C_2\) it has the same cutoff, and in general")
  , eq(r"f_c = \frac{1}{2\pi\sqrt{R_1R_2C_1C_2}}")),
OF("m8_4", "Second-order high-pass (Sallen–Key) filter"),
sec("4. Band-pass from two sections",
  p(r"A high-pass section at \(f_{OL}\) followed by a low-pass section at \(f_{OH} > f_{OL}\) gives a band-pass whose centre is the <b>geometric</b> mean:"),
  eq(r"BW = f_{OH} - f_{OL},\qquad f_o = \sqrt{f_{OL}f_{OH}},\qquad Q = \frac{f_o}{BW}"),
  p(r"\(Q < 10\) is wideband (cascaded sections work well); \(Q > 10\) is narrowband (use a single multiple-feedback or state-variable stage).")),
OF("m8_6", "Band-pass filter from a high-pass and a low-pass section"), OF("m8_7", "Band-pass response"),
sec("5. Response types",
  tbl(["Type", "Passband", "Roll-off near fc", "Phase"], ["Butterworth", "maximally flat (no ripple)", "moderate", "moderate"],
      ["Chebyshev", "ripple", "steepest", "poor"], ["Bessel", "flat-ish", "slowest", "linear (best for pulses)"]),
  p(r"An equal-component second-order Sallen–Key Butterworth needs a gain of 1.586 (\(R_F = 0.586R_G\)). Higher orders cascade second-order sections (and one first-order).")),
tip("Key ideas", r"\(f = 1/(2\pi RC)\); gain \(1 + R_F/R_G\) does not move it.", "20n dB/decade.", r"Band-pass centre \(= \sqrt{f_{OL}f_{OH}}\)."),
trap("Taking the centre as the arithmetic average.", "Counting op-amps as the order."),
ex("band-pass", r"\(R_1 = R_2 = 10\) kΩ, \(C_1 = 0.1\ \mu\)F (high-pass), \(C_2 = 0.002\ \mu\)F (low-pass).",
   [r"f_{OL} &= \frac{1}{2\pi(10\ \mathrm k)(0.1\ \mu)} = 159\ \mathrm{Hz},\qquad f_{OH} = \frac{1}{2\pi(10\ \mathrm k)(0.002\ \mu)} = 7.96\ \mathrm{kHz}",
    r"f_o &= \sqrt{159(7960)} = 1.13\ \mathrm{kHz},\qquad BW = 7.80\ \mathrm{kHz}"], r"a wideband filter from 159 Hz to 7.96 kHz (Boylestad Ex. 11.14)."),
)
S[8] = [("Cutoff", r"f_{OH} = f_{OL} = \frac{1}{2\pi R_1C_1}"), ("Second-order (general)", r"f_c = \frac{1}{2\pi\sqrt{R_1R_2C_1C_2}}"), ("Passband gain", r"A_v = 1 + \frac{R_F}{R_G}"),
        ("Roll-off", r"20n\ \mathrm{dB/decade}"), ("First-order low-pass magnitude", r"|H(f)| = \frac{A_v}{\sqrt{1 + (f/f_c)^2}},\quad \phi = -\tan^{-1}\frac{f}{f_c}"),
        ("Band-pass", r"BW = f_{OH} - f_{OL},\quad f_o = \sqrt{f_{OL}f_{OH}},\quad Q = \frac{f_o}{BW}")]

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"Linear-digital ICs sit between the analog and digital worlds: comparators make analog levels into logic, converters translate codes and voltages, "
  r"and timers, VCOs and PLLs generate and track frequencies."),
OF("m9_1", "Zero-crossing comparator"),
sec("1. Comparators",
  p(r"A comparator is an op-amp used open-loop: if \(V_+ > V_-\) the output goes to the positive limit, otherwise the negative. A <b>zero-crossing detector</b> grounds "
    r"one input and turns a sine into a square; a <b>level detector</b> uses a reference from a divider or Zener; a <b>window comparator</b> uses two. Dedicated "
    r"comparators (311, 339) are faster and have open-collector outputs (with a pull-up) that can drive logic at another supply. Positive feedback (a Schmitt "
    r"trigger) adds hysteresis so noise near the threshold does not cause chatter.")),
OF("m9_2", "Four-stage R-2R ladder"),
sec("2. Digital-to-analog conversion",
  p(r"An R-2R ladder (or a weighted summing amplifier) converts an \(n\)-bit code \(D\) into a voltage, in steps of the resolution:"),
  eq(r"V_o = \frac{D}{2^n}V_{ref},\qquad \text{resolution} = \frac{V_{ref}}{2^n}"),
  p(r"The ladder needs only two resistor values, which is why IC DACs use it.")),
sec("3. Analog-to-digital conversion",
  ul(r"<b>Dual-slope</b> — integrate the input for a fixed time, then a reference back to zero while counting; slow, very accurate, rejects noise (multimeters).",
     r"<b>Counter (ramp)</b> — a counter drives a DAC until it passes \(V_{in}\); slow for large values.",
     r"<b>Successive approximation</b> — tests one bit per clock from the MSB: \(n\) clocks for \(n\) bits; the general-purpose type.",
     r"<b>Flash</b> — \(2^n - 1\) comparators at once; fastest, most hardware."),
  p(r"A 12-bit converter with a 10 V reference resolves \(10/4096 \approx 2.4\) mV.")),
OF("m9_3", "555 astable multivibrator"),
sec("4. The 555 timer",
  p(r"Two comparators (thresholds at \(\tfrac23V_{CC}\) and \(\tfrac13V_{CC}\), from three 5 kΩ resistors), an SR flip-flop, a discharge transistor and an output stage. "
    r"As an <b>astable</b> with \(R_A\), \(R_B\), \(C\) the capacitor charges through both resistors and discharges through \(R_B\):"),
  eq(r"T_{high} \approx 0.7(R_A + R_B)C,\qquad T_{low} \approx 0.7R_BC,\qquad f \approx \frac{1.44}{(R_A + 2R_B)C}"),
  p(r"so the duty cycle \((R_A + R_B)/(R_A + 2R_B)\) is always above 50% in the basic circuit. As a <b>monostable</b> (one-shot), a falling trigger below \(\tfrac13V_{CC}\) gives one pulse of"),
  eq(r"T_{high} = 1.1R_AC")),
OF("m9_4", "555 monostable (one-shot)"), OF("m9_5", "566 VCO connections"),
sec("5. Voltage-controlled oscillator (566)",
  p(r"The 566 gives square and triangular outputs at a frequency set by \(R_1\), \(C_1\) and the control voltage \(V_C\); lowering \(V_C\) raises the frequency:"),
  eq(r"f_o = \frac{2}{R_1C_1}\left(\frac{V^+ - V_C}{V^+}\right)"),
  p(r"Practical limits: \(2\ \mathrm{k\Omega} \le R_1 \le 20\ \mathrm{k\Omega}\), \(\tfrac34V^+ \le V_C \le V^+\), \(f_o < 1\) MHz.")),
OF("m9_7", "Phase-locked loop"),
sec("6. Phase-locked loop (565)",
  p(r"A phase detector, low-pass filter and VCO in a loop. When locked the VCO runs at the input frequency and the filtered error voltage follows it, so a PLL "
    r"demodulates FM and FSK, synthesizes frequencies (with a divider in the loop) and tracks signals. For the 565, with total supply \(V = V^+ - V^-\):"),
  eq(r"f_o = \frac{0.3}{R_1C_1},\qquad f_L = \pm\frac{8f_o}{V},\qquad f_C = \pm\frac{1}{2\pi}\sqrt{\frac{2\pi f_L}{(3.6\times10^3)C_2}}"),
  p(r"The lock range (how far it follows once locked) is wider than the capture range (how far it can acquire lock). Line drivers and receivers (RS-232, RS-422) "
    r"and open-collector or tri-state outputs handle interfacing to cables and buses.")),
tip("Key ideas", r"DAC: \(V_o = DV_{ref}/2^n\).", r"555: \(f = 1.44/[(R_A + 2R_B)C]\); one-shot \(1.1R_AC\).", "Lock range ≥ capture range."),
trap(r"Using \(R_A + R_B\) for the astable period (it is \(R_A + 2R_B\)).", "Using 0.7 for the monostable (it is 1.1).", r"Dividing by \(n\) instead of \(2^n\) for resolution."),
ex("555", r"Astable \(R_A = R_B = 7.5\) kΩ, \(C = 0.1\ \mu\)F; monostable with the same \(R_A\), \(C\).",
   [r"T_{high} &= 0.7(15\ \mathrm k)(0.1\ \mu) = 1.05\ \mathrm{ms},\qquad T_{low} = 0.525\ \mathrm{ms}", r"f &= \frac{1.44}{(22.5\ \mathrm k)(0.1\ \mu)} = 640\ \mathrm{Hz},\qquad \text{duty} = 66.7\%",
    r"T &= 1.1(7.5\ \mathrm k)(0.1\ \mu) = 0.825\ \mathrm{ms}"], r"640 Hz at 66.7% duty; a 0.825 ms pulse."),
ex("565 PLL and 566 VCO", r"565: \(R_1 = 10\) kΩ, \(C_1 = 0.01\ \mu\)F, \(C_2 = 10\ \mu\)F, ±6 V. 566: \(R_1 = 10\) kΩ, \(C_1 = 220\) pF, \(V^+ = 12\) V, \(V_C = 10.5\) V.",
   [r"f_o &= \frac{0.3}{(10\ \mathrm k)(0.01\ \mu)} = 3\ \mathrm{kHz},\qquad f_L = \pm\frac{8(3000)}{12} = \pm2\ \mathrm{kHz}",
    r"f_C &= \pm\frac{1}{2\pi}\sqrt{\frac{2\pi(2000)}{(3.6\times10^3)(10\ \mu)}} = \pm94\ \mathrm{Hz}",
    r"f_{566} &= \frac{2}{(10\ \mathrm k)(220\ \mathrm p)}\left(\frac{12 - 10.5}{12}\right) = 113.6\ \mathrm{kHz}"],
   r"3 kHz centre, ±2 kHz lock, ±94 Hz capture; the VCO runs at 113.6 kHz."),
)
S[9] = [("DAC output", r"V_o = \frac{D}{2^n}V_{ref}"), ("Resolution", r"\frac{V_{ref}}{2^n}"), ("555 astable times", r"T_{high} \approx 0.7(R_A + R_B)C,\quad T_{low} \approx 0.7R_BC"),
        ("555 astable frequency", r"f \approx \frac{1.44}{(R_A + 2R_B)C}"), ("555 monostable", r"T_{high} = 1.1R_AC"), ("566 VCO", r"f_o = \frac{2}{R_1C_1}\left(\frac{V^+ - V_C}{V^+}\right)"),
        ("565 PLL free-running", r"f_o = \frac{0.3}{R_1C_1}"), ("Lock range", r"f_L = \pm\frac{8f_o}{V}"), ("Capture range", r"f_C = \pm\frac{1}{2\pi}\sqrt{\frac{2\pi f_L}{(3.6\times10^3)C_2}}")]

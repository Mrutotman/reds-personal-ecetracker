r"""Electronics 1 (ECEN 201, EDCT) — full lesson text in the statement → equation → "where" style.
L: module → lesson HTML for reviewers/edct/data/lessons.json (KaTeX renders in the page, figures by data-fig name).
The formula sheet stays content/edct/formulas.js; every formula on it is explained here."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

def FIG(name, cap=""):
    return (f'<div class="fig"><img data-fig="{name}" alt="{cap or "figure"}"/>'
            + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")

def NOTE(title, text):
    return f'<div class="box box-tip"><div class="box-title">{title}</div><div class="box-body"><p>{text}</p></div></div>'

L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
p(r"Every device in this course — diode, BJT, FET — is built from a semiconductor whose conductivity has been set on purpose. This module explains "
  r"what makes a material a semiconductor, how doping creates the two carrier types, and what happens when p- and n-type material meet."),
sec("1. Conductors, semiconductors and insulators",
  p(r"Materials are grouped by how easily electrons move from atom to atom. A <b>conductor</b> (Cu, Ag, Au, Al) releases its valence electrons freely; "
    r"an <b>insulator</b> (glass, rubber, porcelain, mica) holds them tightly; a <b>semiconductor</b> (Si, Ge, GaAs) sits in between and conducts once it "
    r"receives energy from heat, light or an applied voltage. How well a material conducts is its conductivity, the reciprocal of its resistivity:"),
  eq(r"\sigma = \frac{1}{\rho}"),
  where((r"\sigma", "conductivity, in siemens per metre (S/m)"), (r"\rho", "resistivity, in ohm-metres (Ω·m)")),
  p(r"Typical resistivities: copper about \(10^{-6}\ \Omega\cdot\mathrm{cm}\), intrinsic silicon about \(50\times10^{3}\ \Omega\cdot\mathrm{cm}\), mica about \(10^{12}\ \Omega\cdot\mathrm{cm}\).")),
FIG("bands", "Energy-band view. Electrons must cross the forbidden gap to reach the conduction band."),
sec("2. The energy-band picture",
  p(r"An electron can only carry current once it reaches the <b>conduction band</b>. Between the valence band and the conduction band is a "
    r"<b>forbidden gap</b> of width \(E_g\), measured in electron-volts (1 eV = \(1.6\times10^{-19}\) J):"),
  eq(r"E_g:\ \mathrm{Si}\ 1.1\ \mathrm{eV},\quad \mathrm{Ge}\ 0.67\ \mathrm{eV},\quad \mathrm{GaAs}\ 1.43\ \mathrm{eV},\quad \text{insulator} > 5\ \mathrm{eV}"),
  p(r"In a conductor the bands overlap, so there is no gap at all. At absolute zero a semiconductor behaves like an insulator; as it warms, heat lifts "
    r"some electrons across the gap and each one leaves a <b>hole</b> behind. That is why a semiconductor's resistance <b>falls</b> with temperature "
    r"(negative temperature coefficient) while a conductor's rises (positive coefficient)."),
  tbl(["Property", "Conductor", "Semiconductor", "Insulator"],
      ["Resistance", "very low", "between the two", "very high"],
      ["Valence electrons", "1–3, released easily", "4, held in covalent bonds", "5–8, held tightly"],
      ["Energy band", "bands overlap, no gap", r"small gap (Si 1.1, Ge 0.67, GaAs 1.43 eV)", r"large gap, \(> 5\) eV"],
      ["Temperature effect", "R rises with heat", "R falls with heat", "—"],
      ["Examples", "Cu, Ag, Au, Al, brass", "Si, Ge, GaAs, GaP, CdS", "glass, rubber, plastic, mica, porcelain"]),
  p(r"The valence-electron count summarizes the three classes:"),
  eq(r"\text{conductor } 1\text{–}3,\quad \text{semiconductor } 4,\quad \text{insulator } 5\text{–}8")),
sec("3. Intrinsic and extrinsic material",
  p(r"An <b>intrinsic</b> semiconductor is a pure crystal. Each Si or Ge atom shares its four valence electrons with four neighbours in <b>covalent bonds</b>, "
    r"so at room temperature only a few bonds break and the material barely conducts. An <b>extrinsic</b> semiconductor has been <b>doped</b>: a tiny "
    r"amount of impurity (about 1 part in 10 million) changes its conductivity enormously."),
  p(r"Adding a <b>pentavalent donor</b> (five valence electrons) makes <b>n-type</b> material. Four electrons bond; the fifth is free to move:"),
  eq(r"\mathrm{P,\ As,\ Sb}:\ \text{majority} = \text{electrons}"),
  p(r"Adding a <b>trivalent acceptor</b> (three valence electrons) makes <b>p-type</b> material. One bond is left short of an electron, which is a hole "
    r"that neighbouring electrons can move into:"),
  eq(r"\mathrm{B,\ Ga,\ In,\ Al}:\ \text{majority} = \text{holes}"),
  p(r"In each type the other carrier is the <b>minority carrier</b> (holes in n-type, electrons in p-type), produced by heat. Both materials stay "
    r"electrically neutral: every free carrier is balanced by the charge of the impurity ion it came from.")),
FIG("lattice", "Covalent bonding. A donor contributes one free electron; an acceptor leaves one hole."),
sec("4. The p–n junction",
  p(r"Joining p- and n-type material forms a diode. Near the junction, electrons from the n side diffuse across and recombine with holes on the p side. "
    r"They leave behind fixed ions (positive on the n side, negative on the p side), and this carrier-free zone is the <b>depletion region</b>. Its "
    r"electric field opposes further diffusion, so a barrier must be overcome before the diode conducts:"),
  eq(r"\approx 0.7\ \mathrm V\ (\mathrm{Si}),\qquad 0.3\ \mathrm V\ (\mathrm{Ge})"),
  p(r"The p side is the <b>anode</b> (A) and the n side the <b>cathode</b> (K). With no bias the net current is zero.")),
FIG("pn", "p–n junction at zero bias."),
sec("5. Forward and reverse bias",
  p(r"<b>Forward bias</b> (+ on the p side) pushes carriers toward the junction, narrows the depletion region and lets a large current flow once the "
    r"applied voltage exceeds the barrier. <b>Reverse bias</b> (+ on the n side) pulls carriers away, widens the depletion region, and only the tiny "
    r"<b>reverse saturation current</b> \(I_s\) of minority carriers flows. Because \(I_s\) is made by heat, it is very sensitive to temperature:"),
  eq(r"I_s \text{ roughly doubles every } 10^\circ\mathrm C"),
  p(r"Silicon's \(I_s\) is far smaller than germanium's (nA versus µA), which, together with its higher temperature limit and low cost, is why silicon dominates.")),
tip("Key ideas", "Conductivity is set by the band gap: Si 1.1 eV, Ge 0.67 eV, GaAs 1.43 eV.", "Donor (P, As, Sb) → n-type, electrons majority. Acceptor (B, Ga, In, Al) → p-type, holes majority.",
    "Depletion region barrier: 0.7 V Si, 0.3 V Ge.", "Forward bias narrows the depletion region; reverse bias widens it."),
trap("Calling doped material charged — n-type and p-type are both neutral.", "Mixing up donors (5 valence electrons) and acceptors (3).",
     "Saying a semiconductor's resistance rises with temperature — it falls."),
ex("temperature and reverse current", r"A silicon diode has \(I_s = 10\) nA at 25 °C. Estimate \(I_s\) at 55 °C.",
   [r"\Delta T &= 55 - 25 = 30^\circ\mathrm C = 3 \text{ doublings}", r"I_s &= 10\ \mathrm{nA}\times2^3 = 80\ \mathrm{nA}"], r"about 80 nA."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
p(r"A diode lets current flow in one direction only, from anode to cathode in the direction of its arrow. It is used as a rectifier, a switch in logic "
  r"gates, a clipper, a voltage regulator, a temperature sensor and a demodulator. This module turns the junction physics into models you can solve circuits with."),
sec("1. The characteristic curve",
  p(r"Current stays near zero until the forward voltage reaches the <b>knee</b> (threshold) voltage \(V_K\), then rises steeply. In reverse, only "
    r"\(I_s\) flows until the reverse voltage reaches breakdown \(V_{BV}\)."),
  FIG("ivfwd", "Forward region, drawn to scale."), FIG("ivfull", "Full characteristic: quadrant I forward, quadrant III reverse and breakdown."),
  p(r"The whole curve (except breakdown) follows the <b>Shockley diode equation</b>:"),
  eq(r"I_D = I_s\left(e^{V_D/nV_T} - 1\right)"),
  where((r"I_D", "diode current"), (r"I_s", "reverse saturation current"), (r"V_D", "voltage across the diode (+ at the anode)"),
        (r"n", "ideality factor, 1 to 2"), (r"V_T", "thermal voltage")),
  p(r"The thermal voltage grows with absolute temperature:"),
  eq(r"V_T = \frac{kT}{q} \approx 26\ \mathrm{mV}\ \text{at}\ 27^\circ\mathrm C"),
  where((r"k", r"Boltzmann's constant, \(1.38\times10^{-23}\) J/K"), (r"T", "temperature in kelvin (27 °C = 300 K)"), (r"q", r"electron charge, \(1.6\times10^{-19}\) C")),
  p(r"For a negative \(V_D\) of more than a few tenths of a volt the exponential vanishes and \(I_D = -I_s\). For practical work the curve is summarized by its knee:"),
  eq(r"V_K:\ \mathrm{Si}\ 0.7,\quad \mathrm{Ge}\ 0.3,\quad \mathrm{GaAs}\ 1.2\ \mathrm V"),
  p(r"To plot the curve in the lab, vary the supply, measure \(V_D\) and \(I_D\) at each step in forward and reverse bias, tabulate, then graph \(V\) on "
    r"the x-axis and \(I\) on the y-axis. Raising the temperature shifts the forward curve left (about −2.5 mV/°C) and raises \(I_s\).")),
sec("2. Diode models",
  FIG("models", "Ideal, constant-voltage and piecewise-linear models."),
  p(r"Choose the simplest model that is accurate enough. The <b>ideal</b> model is a short when forward-biased and an open when reverse-biased. The "
    r"<b>constant-voltage</b> (simplified) model adds a fixed drop \(V_K\) when on. The <b>piecewise-linear</b> model also adds an average resistance:"),
  eq(r"V_D = V_K + I_Dr_{av},\qquad r_{av} = \frac{\Delta V_d}{\Delta I_d}"),
  where((r"r_{av}", "average ac resistance: the slope of a straight line drawn between two points of the forward curve")),
  p(r"If the applied voltage is much larger than \(V_K\), the ideal model is usually fine.")),
sec("3. Resistance levels",
  p(r"A diode has no single resistance; it depends on where and how you measure it. The <b>dc (static)</b> resistance is the ratio at the operating point:"),
  eq(r"R_D = \frac{V_D}{I_D}"),
  p(r"The <b>ac (dynamic)</b> resistance is the inverse slope of the curve at the Q-point. Differentiating Shockley's equation gives a simple result:"),
  eq(r"r_d = \frac{\Delta V_d}{\Delta I_d} = \frac{26\ \mathrm{mV}}{I_D}"),
  where((r"I_D", "dc current at the Q-point")),
  p(r"Both fall as the current rises. In reverse bias the resistance is very large — practically an open circuit.")),
FIG("rd", "ac resistance comes from the tangent at Q, so it shrinks as I_D grows."),
sec("4. Analysing diode circuits",
  ol(r"Replace the diode with a resistor for a moment and find the direction of conventional current.",
     r"If current would flow anode → cathode and the voltage exceeds \(V_K\), the diode is <b>on</b>: replace it with \(V_K\) (or a short if ideal).",
     r"Otherwise it is <b>off</b>: replace it with an open circuit.",
     r"Solve with KVL and KCL, then check the assumption (on: \(I_D > 0\); off: \(V_D < V_K\))."),
  p(r"For a single diode in series with a source \(E\) and resistor \(R\), KVL gives"),
  eq(r"I_D = \frac{E - V_D}{R},\qquad V_R = I_DR")),
ex("series circuit, Si diode", r"\(E = 10\) V, \(R = 1\) kΩ, Si diode forward-biased.",
   [r"V_D &= 0.7\ \mathrm V", r"I_D &= \frac{10 - 0.7}{1\ \mathrm{k\Omega}} = 9.3\ \mathrm{mA}", r"V_R &= (9.3\ \mathrm{mA})(1\ \mathrm{k\Omega}) = 9.3\ \mathrm V"],
   r"\(I_D = 9.3\) mA. The ideal model would give 10 mA — a 7% error, which is why the 0.7 V drop matters at low supply voltages."),
FIG("ex_series"),
ex("piecewise-linear model, diodes in series", r"A 20 V battery drives 5 Si diodes in series, each with \(V_K = 0.5\) V and \(r_F = 20\ \Omega\). Find the current and the voltage across three diodes.",
   [r"20 &= 5(0.5) + I(5\times20)", r"I &= \frac{20 - 2.5}{100\ \Omega} = 175\ \mathrm{mA}", r"V_{\text{one diode}} &= 0.5 + (0.175)(20) = 4.0\ \mathrm V",
    r"V_{\text{three}} &= 3(4.0) = 12\ \mathrm V"], r"175 mA; 12 V across three diodes (check: five drop 20 V)."),
FIG("ex_pwl"),
ex("parallel diodes", r"12 V through 1 kΩ into two diodes in parallel: (a) both Si; (b) one Si, one Ge.",
   [r"\text{(a) } I_T &= \frac{12 - 0.7}{1\ \mathrm{k\Omega}} = 11.3\ \mathrm{mA},\quad 5.65\ \mathrm{mA}\ \text{each}",
    r"\text{(b) } I_T &= I_{Ge} = \frac{12 - 0.3}{1\ \mathrm{k\Omega}} = 11.7\ \mathrm{mA},\quad I_{Si} = 0"],
   r"(a) 11.3 mA shared equally. (b) Ge turns on first and holds the node at 0.3 V, so the Si diode never reaches 0.7 V."),
FIG("ex_par"),
sec("5. The diode family",
  FIG("symbols", "Symbols of the diodes covered in Lessons 2 and 4. Anode (A) left, cathode (K) right."),
  tbl(["Diode", "Bias used", "Key property", "Typical use"],
      ["Rectifier (Si/Ge)", "forward", "one-way conduction, VK 0.7/0.3 V", "power supplies, logic"],
      ["Zener", "reverse (breakdown)", "heavily doped, constant VZ", "voltage regulator, clipper"],
      ["LED / OLED", "forward", "recombination releases photons; colour set by band gap", "indicators, displays, lighting"],
      ["Laser diode", "forward", "stimulated emission, coherent light (AlGaAs)", "fibre links, barcode, CD/DVD"],
      ["Photodiode", "reverse", "light creates electron–hole pairs → current", "remote receivers, smoke detectors"],
      ["Schottky", "forward", "metal–semiconductor junction, about 0.2–0.3 V, very fast", "high-frequency rectifiers"],
      ["Varactor", "reverse", r"capacitance falls as \(V_R\) rises", "VCOs, tuning, FM/PM modulators"],
      ["Gunn", "—", "n-type only, negative differential resistance", "microwave oscillators"]),
  p(r"A <b>bridge rectifier</b> uses four diodes: on each half-cycle two of them conduct, so both halves reach the load with the same polarity, and a "
    r"capacitor smooths the pulsating dc. Module 5 covers it in detail.")),
tip("Key ideas", r"\(I_D = I_s(e^{V_D/nV_T} - 1)\), \(V_T \approx 26\) mV.", r"\(r_d = 26\ \mathrm{mV}/I_D\).", "Assume a state, solve, then check it.",
    "In parallel, the diode with the lower knee turns on first and holds the voltage."),
trap(r"Using \(V_D/I_D\) when the question asks for ac resistance.", "Forgetting to check the on/off assumption.", r"Leaving temperature in °C in \(kT/q\)."),
ex("dc and ac resistance", r"A Si diode carries 2 mA at 0.68 V.",
   [r"R_D &= \frac{0.68}{2\ \mathrm{mA}} = 340\ \Omega", r"r_d &= \frac{26\ \mathrm{mV}}{2\ \mathrm{mA}} = 13\ \Omega"], r"340 Ω dc, 13 Ω ac."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
p(r"A wave-shaping circuit changes the shape of a waveform. <b>Linear</b> wave shaping uses R, L and C, whose values do not change with voltage; the "
  r"process is filtering. <b>Nonlinear</b> wave shaping uses diodes and transistors, whose behaviour depends on voltage: clippers, clampers and voltage multipliers."),
sec("1. Filters",
  ul(r"<b>Low-pass</b>: passes frequencies below \(f_c\), rejects those above.", r"<b>High-pass</b>: passes frequencies above \(f_c\), rejects those below.",
     r"<b>Band-pass</b>: passes only the band between \(f_L\) and \(f_H\).", r"<b>Band-stop</b> (notch): rejects the band between \(f_L\) and \(f_H\), passes the rest."),
  p(r"A <b>passive</b> filter uses R, L and C only; an <b>active</b> filter adds op-amps or transistors and is named by its response type (Butterworth, "
    r"Chebyshev, Bessel, Elliptic)."),
  NOTE("Heads-up on the module text", r"The printed module says a high-pass filter rejects frequencies <i>above</i> \(f_c\), and swaps the band-pass and "
       r"band-stop definitions. The definitions above are the correct ones."),
  FIG("filters", "Frequency response. The cutoff (half-power) point is where Vo/Vi = 0.707, i.e. −3 dB."),
  p(r"For an RC filter, the cutoff is where the reactance of \(C\) equals \(R\). At that frequency the output is 70.7% of the input (half power, −3 dB):"),
  eq(r"f_c = \frac{1}{2\pi RC},\qquad \frac{V_o}{V_i} = 0.707\ \text{at}\ f_c"),
  p(r"An RC <b>low-pass</b> (output across C) falls off above \(f_c\):"),
  eq(r"\frac{V_o}{V_i} = \frac{1}{\sqrt{1 + (f/f_c)^2}}"),
  p(r"and an RC <b>high-pass</b> (output across R) falls off below it:"),
  eq(r"\frac{V_o}{V_i} = \frac{f/f_c}{\sqrt{1 + (f/f_c)^2}}"),
  p(r"Well beyond the cutoff each RC section changes the gain by 20 dB per decade.")),
FIG("rcfilt", "RC low-pass and high-pass filters."),
ex("RC cutoff", r"\(R = 1\) kΩ, \(C = 0.1\ \mu\)F, low-pass. Find \(f_c\) and the gain at 5 kHz.",
   [r"f_c &= \frac{1}{2\pi(1\ \mathrm k)(0.1\ \mu)} = 1.59\ \mathrm{kHz}", r"\frac{V_o}{V_i} &= \frac{1}{\sqrt{1 + (5/1.59)^2}} = 0.303"], r"1.59 kHz; 0.303 at 5 kHz."),
sec("2. Clippers",
  p(r"A clipper removes part of the input waveform without distorting the rest. Classify it by which part is removed (positive or negative), where "
    r"the diode sits (series or shunt), and whether a bias battery \(V_B\) shifts the clipping level."),
  p(r"In a <b>series clipper</b> the diode is in series with the load. When it conducts, the load sees the input less the diode drop; when it is off, "
    r"no current flows:"),
  eq(r"\text{on: } v_o = v_i - V_K,\qquad \text{off: } v_o = 0"),
  p(r"In a <b>shunt (parallel) clipper</b> the diode is across the output. When it conducts it holds the output at its drop (plus any bias battery); "
    r"when it is off the output follows the input:"),
  eq(r"\text{on: } v_o = \pm V_K\ \ (\pm V_B + V_K\ \text{if biased}),\qquad \text{off: } v_o = v_i"),
  p(r"The key step is the <b>transition voltage</b>: the input at which the diode changes state. Set the diode current to zero with the diode voltage "
    r"at its knee, solve for \(v_i\), then sketch each region:"),
  eq(r"i_d = 0,\quad v_d = V_K")),
FIG("clipgal", "Clipper and clamper gallery for a 10 V peak sine, Si diode, VB = 4 V."),
ex("biased shunt clipper", r"Shunt clipper, Si diode in series with a 4 V battery, diode conducts on the positive half; 10 V peak sine.",
   [r"\text{transition: } v_i &= V_B + V_K = 4 + 0.7 = 4.7\ \mathrm V", r"v_i > 4.7\ \mathrm V &: v_o = 4.7\ \mathrm V", r"v_i < 4.7\ \mathrm V &: v_o = v_i"],
   r"The output follows the input but is clipped flat at +4.7 V."),
ex("negative series clipper (lab)", r"Sine input \(V_m = 10\) V, Si diode in series, conducting on the positive half.",
   [r"v_{o,max} &= 10 - 0.7 = 9.3\ \mathrm V", r"v_{o,min} &= 0\ \mathrm V"], r"swing 9.3 V (input swing 20 V)."),
FIG("lab_clip"),
sec("3. Clampers (dc restorers)",
  p(r"A clamper uses a capacitor, a diode and a resistor to shift the whole waveform up or down. The shape and the peak-to-peak value stay the same; "
    r"only the dc level changes. The time constant must be much longer than the signal period (\(5RC \gg T/2\)) so C does not discharge noticeably."),
  ol(r"Start with the half-cycle that forward-biases the diode. Assume C charges instantly; \(v_o = \pm V_K\) (0 if ideal).",
     r"Find the capacitor voltage \(V_C\) by KVL around the input loop.", r"Next half-cycle: the diode is off and C holds its charge, so \(v_o = v_i \pm V_C\).",
     "Check: total output swing = total input swing."),
  p(r"For a sine of peak \(V_m\) the capacitor charges to the peak less the diode drop, and the output is the input shifted by that amount:"),
  eq(r"v_o = v_i \pm V_C,\quad V_C = V_m - V_K,\quad \text{p-p swing unchanged}")),
ex("positive clamper", r"±10 V square wave, ideal diode, diode conducting on the negative half.",
   [r"\text{negative half: } v_o &= 0 \Rightarrow V_C = 10\ \mathrm V", r"\text{positive half: } v_o &= v_i + V_C = 10 + 10 = 20\ \mathrm V"],
   r"The output swings 0 to +20 V (20 V p-p, same as the input). With a Si diode it sits from −0.7 V to +19.3 V."),
sec("4. Voltage multipliers",
  p(r"Diodes and capacitors can stack peak voltages. Each stage adds one more \(V_m\), and each diode must block twice the peak:"),
  eq(r"\text{doubler } 2V_m,\ \text{tripler } 3V_m,\ \text{quadrupler } 4V_m,\qquad PIV = 2V_m"),
  p(r"An \(n\)-times multiplier needs \(n\) diodes and \(n\) capacitors. Multipliers supply high voltage at small current (CRT and photocopier supplies, "
    r"ionizers); the output sags quickly under load.")),
FIG("doubler", "Half-wave voltage doubler. D1 charges C1 to Vm; then source and C1 in series charge C2 through D2 to 2Vm."),
tip("Key ideas", r"\(f_c = 1/(2\pi RC)\), gain 0.707 there.", "Clipper: find the transition voltage first.", r"Clamper: shifts dc, keeps p-p. \(V_C = V_m - V_K\).", r"Multiplier diodes: PIV \(= 2V_m\)."),
trap("Swapping band-pass and band-stop (as the printed module does).", "Drawing a clamper output with a changed peak-to-peak value.", "Ignoring the battery polarity in biased clippers."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
p(r"Special-purpose diodes are ordinary p–n junctions whose doping, materials or geometry are altered so the device does one job very well: regulate "
  r"voltage, emit or detect light, switch fast, or act as a voltage-controlled capacitor."),
sec("1. The Zener diode",
  p(r"Heavy doping gives a thin junction and a low, sharp reverse breakdown, \(V_Z\) from about 3 V to 300 V. The Zener is designed to work in "
    r"breakdown (quadrant III); forward-biased it acts like an ordinary 0.7 V diode. In the <b>Zener effect</b> the strong field pulls electrons "
    r"straight out of their bonds, so reverse current rises suddenly while the voltage stays near \(V_Z\). (Above about 5 V, avalanche multiplication "
    r"dominates instead, with the same useful result.) Zener current flows against the arrow, cathode to anode."),
  FIG("zener_iv", "Zener characteristic: regulation works between the knee current IZK and the maximum IZM."),
  p(r"The Zener regulates only between the knee current \(I_{ZK}\) and the maximum current set by its power rating:"),
  eq(r"P_Z = V_ZI_Z \le P_{ZM},\qquad I_{ZM} = \frac{P_{ZM}}{V_Z}")),
FIG("zener_reg", "Basic Zener regulator with the values used in the example."),
sec("2. The Zener regulator",
  p(r"<b>Step 1 — is it on?</b> Remove the Zener and find the open-circuit voltage across the load. It conducts only if that voltage reaches \(V_Z\):"),
  eq(r"V = \frac{V_iR_L}{R_s + R_L} \ge V_Z"),
  p(r"<b>Step 2 — currents.</b> If on, the load voltage is fixed at \(V_Z\). The series resistor carries the input minus \(V_Z\), the load takes its "
    r"share, and the Zener takes the rest (KCL at the Zener node):"),
  eq(r"V_L = V_Z,\quad I_R = \frac{V_i - V_Z}{R_s},\quad I_L = \frac{V_Z}{R_L},\quad I_Z = I_R - I_L"),
  p(r"(The module writes \(I_R\) as \(I_T\).) <b>Step 3 — check the power</b> against \(P_{ZM}\). Finally, the load cannot be too small: below this "
    r"value it steals so much current that the Zener turns off:"),
  eq(r"R_{L\min} = \frac{R_sV_Z}{V_i - V_Z}")),
ex("Zener regulator", r"\(V_i = 16\) V, \(R_s = 1\) kΩ, \(V_Z = 10\) V, \(R_L = 3\) kΩ, \(P_{ZM} = 30\) mW.",
   [r"V &= \frac{16(3\ \mathrm k)}{1\ \mathrm k + 3\ \mathrm k} = 12\ \mathrm V > 10\ \mathrm V \Rightarrow \text{on}", r"I_R &= \frac{16 - 10}{1\ \mathrm k} = 6\ \mathrm{mA},\quad I_L = \frac{10}{3\ \mathrm k} = 3.33\ \mathrm{mA}",
    r"I_Z &= 6 - 3.33 = 2.67\ \mathrm{mA},\quad P_Z = 10(2.67\ \mathrm{mA}) = 26.7\ \mathrm{mW} < 30\ \mathrm{mW}", r"R_{L\min} &= \frac{(1\ \mathrm k)(10)}{16 - 10} = 1.67\ \mathrm{k\Omega}"],
   r"\(V_L = 10\) V, \(I_Z = 2.67\) mA, safe; regulation is lost if \(R_L < 1.67\) kΩ."),
p(r"<b>Zener as a clipper.</b> A single Zener clips one half at \(V_Z\) and the other at −0.7 V. Two Zeners back to back limit the positive peak to "
  r"\(V_{Z2} + 0.7\) and the negative peak to \(-(V_{Z1} + 0.7)\)."),
sec("3. Light-emitting diodes",
  p(r"Under forward bias, electrons recombine with holes and release energy as photons (<b>electroluminescence</b>). The colour is set by the band gap of "
    r"the compound (GaAs infrared, GaAsP red–yellow, GaP green, SiC and GaInN blue); a larger gap means a shorter wavelength and a larger forward drop: "
    r"red about 1.7–2.0 V, blue about 3.0–3.3 V. White LEDs mix red, green and blue chips or put a phosphor over a blue/UV chip. OLEDs use an organic "
    r"emissive layer for thin, flexible displays; an LED matrix arranges LEDs in rows and columns."),
  FIG("led_iv", "LED forward curves shift right as the band gap increases."),
  p(r"An LED must be current-limited. The series resistor drops the supply voltage not used by the LED at the chosen current:"),
  eq(r"R = \frac{V_S - V_F}{I_F}"),
  where((r"V_S", "supply voltage"), (r"V_F", "LED forward voltage"), (r"I_F", "desired forward current (typically 10–20 mA)")),
  FIG("led_ckt", r"R = (5 − 2)/20 mA = 150 Ω.")),
sec("4. Schottky, varactor, tunnel, PIN, photo and laser diodes",
  FIG("schottky", "Schottky diode."),
  p(r"<b>Schottky</b> (hot-carrier) diode: a metal anode (Au, W, Pt, Cr) on n-type Si. It has no minority-carrier storage, so it switches very fast, "
    r"and its drop is only about 0.2–0.3 V. Placed across a transistor's base–collector junction it keeps the transistor out of deep saturation."),
  FIG("varactor", "Varactor capacitance versus reverse voltage."),
  p(r"<b>Varactor</b> (varicap): the depletion region acts as the dielectric of a capacitor, so a larger reverse voltage widens it and lowers the capacitance:"),
  eq(r"C_T = \frac{C(0)}{\left(1 + |V_R/V_K|\right)^n}"),
  where((r"C(0)", "capacitance at zero bias"), (r"V_R", "reverse voltage"), (r"V_K", "knee voltage (0.7 V for Si)"), (r"n", r"\(\tfrac12\) for alloy junctions, \(\tfrac13\) for diffused")),
  p(r"Varactors tune VCOs, receivers and FM modulators electronically."),
  FIG("tunnel", "Tunnel diode characteristic with its negative-resistance region."),
  p(r"<b>Tunnel</b> (Esaki) diode: very heavy doping makes the depletion region so thin that electrons tunnel through it. Between the peak current "
    r"\(I_P\) and the valley current \(I_V\), current falls as voltage rises — <b>negative resistance</b> — which makes it useful in high-frequency oscillators."),
  FIG("pin", "PIN diode."),
  p(r"<b>PIN</b> diode: an intrinsic layer between heavily doped P and N. Forward-biased it is a current-controlled resistor; reverse-biased it has very "
    r"low capacitance and high isolation. Uses: RF switches and attenuators, high-voltage rectifiers, fast photodetectors."),
  p(r"<b>Photodiode</b>: works in reverse bias. Photons create electron–hole pairs, and the reverse current grows almost linearly with light intensity. "
    r"Materials Si, Ge, GaP, InGaAs, HgCdTe; used in CD players, smoke detectors and IR remote receivers."),
  p(r"<b>Laser diode</b>: doped GaAs or AlGaAs layers, since GaAs releases recombination energy as light and silicon does not. A coherent beam takes "
    r"three processes: <b>absorption</b> lifts an electron to a higher level; <b>spontaneous emission</b> releases a photon at random; "
    r"<b>stimulated emission</b> uses one incoming photon to release a second identical one, so each photon becomes two."),
  FIG("laser", "Absorption, spontaneous emission and stimulated emission.")),
tip("Key ideas", "Zener: remove it, check V ≥ VZ, then IZ = IR − IL.", r"\(P_Z = V_ZI_Z \le P_{ZM}\); \(R_{L\min} = R_sV_Z/(V_i - V_Z)\).", r"LED resistor \(R = (V_S - V_F)/I_F\).",
    "Varactor C falls as reverse voltage rises.", "Reverse-biased: Zener, photodiode, varactor. Forward: LED, laser, Schottky."),
trap(r"Assuming the Zener is on without checking the open-circuit voltage.", r"Using \(I_R\) instead of \(I_Z\) for the Zener's power.", "Driving an LED without a series resistor."),
ex("varactor", r"\(C(0) = 80\) pF, \(V_K = 0.7\) V, \(n = \tfrac12\), \(V_R = 4.2\) V.",
   [r"C_T &= \frac{80\ \mathrm{pF}}{(1 + 4.2/0.7)^{1/2}} = \frac{80}{\sqrt7} = 30.2\ \mathrm{pF}"], r"30.2 pF."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
p(r"Every electronic circuit needs a dc supply. A <b>regulated</b> supply keeps its output constant when the input or the load changes; an "
  r"<b>unregulated</b> one has no regulator, so ripple and load changes reach the output; a <b>switch-mode</b> supply uses a transistor switch, an "
  r"inductor and a capacitor to convert power efficiently."),
FIG("psblock", "Regulated power supply: transformer → rectifier → filter → regulator. Mains in the Philippines: 220 V rms, 60 Hz."),
sec("1. The transformer",
  p(r"The transformer changes the mains voltage to the level needed and isolates the circuit from the mains. Voltage follows the turns ratio, and "
    r"current goes the other way so that power is conserved:"),
  eq(r"\frac{N_p}{N_s} = \frac{V_p}{V_s} = \frac{I_s}{I_p}"),
  p(r"A step-down transformer has \(N_p > N_s\). Mains and transformer voltages are quoted in rms; the rectifier responds to the peak:"),
  eq(r"V_m = \sqrt2\,V_{rms} = \frac{V_{rms}}{0.707}"),
  p(r"So 220 V rms is a 311 V peak.")),
sec("2. Rectifiers",
  p(r"A rectifier turns ac into pulsating dc. Its average (dc) value is the area under one period divided by the period. For a half-wave rectifier "
    r"only one half-cycle passes; a full-wave rectifier passes both, doubling the average:"),
  eq(r"\text{HW: } V_{dc} = 0.318V_m = \frac{V_m}{\pi},\qquad \text{FW: } V_{dc} = 0.636V_m = \frac{2V_m}{\pi}"),
  FIG("hw", "Half-wave"), FIG("ct", "Center-tapped full-wave"), FIG("bridge", "Full-wave bridge: output across the cathode junction (+) and anode junction (−)."),
  p(r"With silicon diodes the output peak is lower by one drop for the half-wave and center-tapped circuits, and by two for the bridge, where two diodes "
    r"conduct in series:"),
  eq(r"\text{HW, CT: } V_m - 0.7,\qquad \text{bridge: } V_m - 1.4"),
  p(r"Each diode must also withstand a <b>peak inverse voltage</b> when it is off. In the center-tapped circuit the off diode sees the whole secondary:"),
  eq(r"\text{PIV: HW } V_m,\quad \text{CT } 2V_m,\quad \text{bridge } V_m"),
  p(r"(For the center-tapped circuit, \(V_m\) is the peak of each half-winding.)"),
  FIG("rectwave", "Rectifier output waveforms (dashed = input, solid = output)."),
  tbl(["Quantity", "Half-wave", "Full-wave center-tap", "Full-wave bridge"], ["Diodes", "1", "2", "4"],
      [r"\(V_{dc}\) (ideal)", r"\(0.318V_m\)", r"\(0.636V_m\)", r"\(0.636V_m\)"], ["Peak output (Si)", r"\(V_m - 0.7\)", r"\(V_m - 0.7\)", r"\(V_m - 1.4\)"],
      ["PIV per diode", r"\(V_m\)", r"\(2V_m\)", r"\(V_m\)"], ["Ripple frequency", "60 Hz", "120 Hz", "120 Hz"], ["Ripple factor (no filter)", "121%", "48%", "48%"])),
ex("half-wave rectifier", r"(a) 20 V p-p sine, ideal diode, \(R_L = 1\) kΩ. (b) Same circuit, 5 V peak square wave, Si diode.",
   [r"\text{(a) } V_m &= 10\ \mathrm V,\quad V_{dc} = \frac{10}{\pi} = 3.18\ \mathrm V",
    r"\text{(b) } V_{dc} &= \frac{5 - 0.7}{2} = 2.15\ \mathrm V,\quad I_{load} = \frac{2.15}{1\ \mathrm k} = 2.15\ \mathrm{mA}"],
   r"3.18 V; 2.15 V and 2.15 mA (a square wave sits at its peak for the whole half-cycle)."),
sec("3. Filtering, ripple and regulation",
  p(r"The leftover ac on the dc output is the <b>ripple</b>. The ripple factor compares it with the dc level:"),
  eq(r"r = \frac{V_{r(rms)}}{V_{dc}}\times100\%"),
  p(r"Unfiltered, a half-wave output has \(r = 121\%\) and a full-wave output 48%. A capacitor across the load charges to the peak and discharges "
    r"slowly between peaks. For a full-wave rectifier at 60 Hz, with \(I_{dc}\) in mA and \(C\) in µF:"),
  eq(r"V_{r(rms)} = \frac{2.4\,I_{dc}}{C},\qquad V_{dc} = V_m - \frac{4.17\,I_{dc}}{C}"),
  p(r"A larger C or a smaller load current means less ripple. The capacitor's charge and discharge follow the RC time constant:"),
  eq(r"\text{charging: } V_C = E\left(1 - e^{-t/RC}\right),\qquad \text{discharging: } V_C = Ee^{-t/RC}"),
  p(r"(63% after one time constant, essentially full after 5RC.) How well the supply holds its output under load is its <b>voltage regulation</b>:"),
  eq(r"\%VR = \frac{V_{NL} - V_{FL}}{V_{FL}}\times100\%"),
  where((r"V_{NL}", "no-load output voltage"), (r"V_{FL}", "full-load output voltage")),
  p(r"An ideal supply has 0% regulation.")),
ex("bridge with capacitor filter", r"220 V rms, 60 Hz; 10:1 step-down; Si bridge; \(C = 100\ \mu\)F; \(I_{dc} = 50\) mA.",
   [r"V_{s(rms)} &= 22\ \mathrm V,\quad V_m = 22(1.414) = 31.1\ \mathrm V,\quad \text{peak} = 31.1 - 1.4 = 29.7\ \mathrm V",
    r"V_{r(rms)} &= \frac{2.4(50)}{100} = 1.2\ \mathrm V", r"V_{dc} &= 29.7 - \frac{4.17(50)}{100} = 27.6\ \mathrm V", r"r &= \frac{1.2}{27.6} = 4.3\%"],
   r"27.6 V dc with 4.3% ripple (18.9 V and 48% without the capacitor)."),
FIG("lab_rect", "Simulated bridge, 22 V rms, C = 100 µF, RL = 560 Ω: Vdc = 28.04 V, Vr(p-p) = 3.48 V, Idc = 50.1 mA."),
sec("4. The regulator stage",
  p(r"A Zener sets the output of a simple regulator. With the Zener alone, \(V_o = V_Z\); with a series pass transistor added (emitter follower), the "
    r"transistor carries the load current and \(V_o = V_Z - V_{BE}\) (or \(V_Z + V_{BE}\) when the Zener is in the emitter path, as in the module's figure). "
    r"IC regulators (78xx positive, 79xx negative, LM317 adjustable) package the whole stage."),
  FIG("regs", "Zener and transistor regulators.")),
sec("5. Switch-mode power supplies",
  p(r"A transistor switch is on for \(t_{on}\) and off for \(t_{off}\). When on, the inductor stores energy in its magnetic field; when off, the field "
    r"collapses, the inductor reverses polarity and the diode conducts to keep current flowing into the capacitor and load. Little power is wasted, so "
    r"efficiency is high (often over 85%). The fraction of each period the switch is on is the <b>duty cycle</b>:"),
  eq(r"D = \frac{t_{on}}{t_{on} + t_{off}}"),
  FIG("pwm", "Duty cycle."),
  p(r"The three basic topologies differ only in how the switch, inductor and diode are connected:"),
  eq(r"\text{buck: } V_o = DV_{in},\qquad \text{boost: } V_o = \frac{V_{in}}{1 - D},\qquad \text{buck-boost: } V_o = \frac{-DV_{in}}{1 - D}"),
  p(r"The buck steps down, the boost steps up, and the buck-boost can do either but inverts the polarity."),
  FIG("smps", "Buck, boost and buck-boost converters.")),
ex("SMPS", r"\(V_{in} = 12\) V, \(D = 0.4\).",
   [r"\text{buck } &= 0.4(12) = 4.8\ \mathrm V", r"\text{boost } &= \frac{12}{1 - 0.4} = 20\ \mathrm V", r"\text{buck-boost } &= \frac{-0.4(12)}{0.6} = -8\ \mathrm V"],
   r"4.8 V, 20 V and −8 V."),
tip("Key ideas", r"\(V_m = \sqrt2V_{rms}\).", r"HW \(V_m/\pi\); FW \(2V_m/\pi\).", r"PIV: HW \(V_m\), CT \(2V_m\), bridge \(V_m\).", r"\(V_{r(rms)} = 2.4I_{dc}/C\) (mA, µF).",
    r"Buck \(DV_{in}\), boost \(V_{in}/(1 - D)\)."),
trap("Using the rms value where the peak is needed.", "Subtracting only one diode drop for a bridge.", r"Putting \(V_{FL}\) on top of the %VR formula.", "Forgetting the minus sign of the buck-boost."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
p(r"A bipolar junction transistor (BJT) is two p–n junctions back to back, npn or pnp. 'Bipolar' means both electrons and holes take part in "
  r"conduction. It amplifies in the active region and acts as a switch between saturation and cutoff."),
FIG("bjtconst", "Construction: heavily doped emitter, very thin lightly doped base, wider collector."),
sec("1. How it works",
  p(r"The <b>emitter</b> is heavily doped, the <b>base</b> very thin and lightly doped, the <b>collector</b> wider. With the base–emitter junction forward-"
    r"biased, the emitter injects carriers into the base. Because the base is thin, almost all of them diffuse across and are swept into the "
    r"collector by the reverse-biased base–collector junction; only a few recombine in the base and form the base current."),
  FIG("bjtsym", "BJT symbols with conventional current directions.")),
sec("2. Current relationships",
  p(r"KCL on the transistor says the emitter current splits into collector and base currents. The collector current is β times the base current, "
    r"and α times the emitter current:"),
  eq(r"I_E = I_C + I_B,\qquad I_C = \beta I_B,\qquad I_C = \alpha I_E"),
  where((r"\beta", r"dc current gain (\(h_{FE}\)), typically 50–400"), (r"\alpha", "common-base current gain, typically 0.95–0.998")),
  p(r"Since β is large, \(I_E = (\beta + 1)I_B \approx I_C\). Substituting one relation into the other connects the two gains:"),
  eq(r"\alpha = \frac{\beta}{\beta+1},\qquad \beta = \frac{\alpha}{1-\alpha}"),
  p(r"A silicon transistor that is on has \(V_{BE} \approx 0.7\) V; a saturated one has \(V_{CE(sat)} \approx 0.2\) V (taken as 0 in analysis).")),
sec("3. Regions of operation and the load line",
  tbl(["Region", "B–E junction", "B–C junction", "Behaviour", "Use"],
      ["Active", "forward", "reverse", r"\(I_C = \beta I_B\)", "amplifier"],
      ["Saturation", "forward", "forward", r"\(V_{CE} \approx 0.2\) V, \(I_C = I_{C(sat)}\)", "closed switch"],
      ["Cutoff", "reverse", "reverse", r"\(I_B = 0\), \(I_C \approx 0\), \(V_{CE} = V_{CC}\)", "open switch"]),
  p(r"KVL around the output loop gives the <b>dc load line</b>:"),
  eq(r"V_{CE} = V_{CC} - I_CR_C"),
  p(r"Setting \(V_{CE} = 0\) gives the saturation end, \(I_C = V_{CC}/R_C\); setting \(I_C = 0\) gives the cutoff end, \(V_{CE} = V_{CC}\). The Q-point is "
    r"where the line crosses the transistor's \(I_B\) curve; for an amplifier it belongs near the middle. With an emitter resistor the saturation current is"),
  eq(r"I_{C(sat)} = \frac{V_{CC}}{R_C + R_E}")),
FIG("lab_bjt", r"Fixed-bias load line: VCC = 12 V, RB = 240 kΩ, RC = 2.2 kΩ, β = 50 → Q ≈ (6.5 V, 2.4 mA), active region."),
sec("4. Amplifier configurations",
  FIG("cfgs", "The three BJT amplifier configurations."),
  tbl(["Characteristic", "Common base", "Common emitter", "Common collector"],
      ["Input impedance", "low", "medium", "high"], ["Output impedance", "very high", "high", "low"], ["Phase shift", "0°", "180°", "0°"],
      ["Voltage gain", "high", "medium–high", "≈ 1"], ["Current gain", "≈ 1 (α)", "high (β)", "high (β + 1)"], ["Power gain", "low–medium", "very high", "medium"])),
sec("5. Biasing",
  p(r"Biasing applies the dc voltages that set the Q-point. For dc analysis every capacitor is an open circuit. Always start from the base–emitter "
    r"loop to find \(I_B\), then \(I_C = \beta I_B\), then the output loop."),
  FIG("biasall", "The four BJT bias circuits."),
  p(r"<b>Fixed bias</b> — KVL through \(R_B\) and the base–emitter junction:"),
  eq(r"I_B = \frac{V_{CC} - V_{BE}}{R_B},\qquad V_{CE} = V_{CC} - I_CR_C"),
  p(r"It is simple but the Q-point moves with β. <b>Emitter-stabilized bias</b> adds \(R_E\); the base loop now sees \(R_E\) multiplied by \(\beta + 1\):"),
  eq(r"I_B = \frac{V_{CC} - V_{BE}}{R_B + (\beta+1)R_E},\qquad V_{CE} = V_{CC} - I_C(R_C + R_E)"),
  p(r"<b>Voltage-divider bias</b> is the most stable. Exactly, replace the divider by its Thevenin equivalent:"),
  eq(r"R_{Th} = R_1\parallel R_2,\quad E_{Th} = \frac{R_2V_{CC}}{R_1+R_2},\quad I_B = \frac{E_{Th}-V_{BE}}{R_{Th} + (\beta+1)R_E}"),
  p(r"If \(\beta R_E \ge 10R_2\), the base current is negligible and the <b>approximate</b> method is accurate:"),
  eq(r"V_B = \frac{R_2V_{CC}}{R_1+R_2},\quad V_E = V_B - V_{BE},\quad I_E = \frac{V_E}{R_E}"),
  p(r"and then \(V_{CE} = V_{CC} - I_C(R_C + R_E)\) with \(I_C \approx I_E\). <b>Collector-feedback bias</b> returns \(R_F\) from collector to base, so a "
    r"rise in \(I_C\) lowers \(V_C\) and the base drive:"),
  eq(r"I_B = \frac{V_{CC} - V_{BE}}{R_F + (\beta+1)(R_C + R_E)},\qquad V_{CE} = V_{CC} - I_C(R_C + R_E)")),
ex("fixed bias", r"\(V_{CC} = 12\) V, \(R_B = 240\) kΩ, \(R_C = 2.2\) kΩ, β = 50.",
   [r"I_B &= \frac{12 - 0.7}{240\ \mathrm k} = 47.08\ \mu\mathrm A,\qquad I_C = 50(47.08\ \mu\mathrm A) = 2.35\ \mathrm{mA}",
    r"V_{CE} &= 12 - (2.35\ \mathrm{mA})(2.2\ \mathrm k) = 6.82\ \mathrm V,\qquad I_{C(sat)} = \frac{12}{2.2\ \mathrm k} = 5.45\ \mathrm{mA}"],
   r"Q = (6.82 V, 2.35 mA), mid-line in the active region."),
FIG("ex_fixed"),
ex("voltage-divider bias", r"\(V_{CC} = 22\) V, \(R_1 = 39\) kΩ, \(R_2 = 3.9\) kΩ, \(R_C = 10\) kΩ, \(R_E = 1.5\) kΩ, β = 100.",
   [r"\beta R_E &= 150\ \mathrm k \ge 10R_2 = 39\ \mathrm k \Rightarrow \text{approximate method OK}", r"V_B &= \frac{3.9(22)}{39 + 3.9} = 2.0\ \mathrm V,\quad V_E = 1.3\ \mathrm V,\quad I_E = \frac{1.3}{1.5\ \mathrm k} = 0.867\ \mathrm{mA}",
    r"V_{CE} &= 22 - 0.867\ \mathrm m(10\ \mathrm k + 1.5\ \mathrm k) = 12.03\ \mathrm V"],
   r"0.867 mA, 12.03 V. The exact method (\(R_{Th} = 3.55\) kΩ, \(I_B = 8.38\ \mu\)A) gives 0.84 mA and 12.36 V — within 3%."),
FIG("ex_vdb"),
ex("collector-feedback bias", r"\(V_{CC} = 10\) V, \(R_F = 250\) kΩ, \(R_C = 4.7\) kΩ, \(R_E = 1.2\) kΩ, β = 90.",
   [r"I_B &= \frac{10 - 0.7}{250\ \mathrm k + 91(5.9\ \mathrm k)} = \frac{9.3}{786.9\ \mathrm k} = 11.82\ \mu\mathrm A", r"I_C &= 90(11.82\ \mu\mathrm A) = 1.06\ \mathrm{mA}",
    r"V_{CE} &= 10 - 1.06\ \mathrm m(5.9\ \mathrm k) = 3.72\ \mathrm V"], r"1.06 mA, 3.72 V (Boylestad uses β instead of β + 1 and gets 1.07 mA, 3.69 V; either is accepted)."),
FIG("ex_fb"),
tip("Key ideas", r"\(I_E = I_C + I_B\), \(I_C = \beta I_B\), \(\alpha = \beta/(\beta + 1)\).", r"Load line ends: \(V_{CC}/R_C\) and \(V_{CC}\).", r"\(R_E\) in the base loop counts as \((\beta + 1)R_E\).",
    r"Approximate divider method only if \(\beta R_E \ge 10R_2\).", r"A healthy amplifier has \(V_{CE}\) between 25% and 75% of \(V_{CC}\)."),
trap(r"Forgetting \(R_E\) in the output loop: \(V_{CE} = V_{CC} - I_C(R_C + R_E)\).", "Using the approximate divider method without checking the condition.",
     "For pnp, keep the method but reverse every current direction and polarity."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
p(r"A small-signal amplifier is a voltage amplifier: a 10 mV input that comes out as 500 mV has a gain of 50. To find the gain, input impedance and "
  r"output impedance, we replace the transistor with a <b>model</b> — circuit elements that imitate the device at its Q-point. This course uses the "
  r"\(r_e\) model and the hybrid (h-parameter) model."),
FIG("ceinv", "Common-emitter input and output: larger and inverted (180°)."),
sec("1. Step 1: the ac equivalent circuit",
  ol(r"Set all dc sources to zero (\(V_{CC}\) → ground).", "Replace coupling and bypass capacitors with short circuits.", r"Remove any element shorted out by a capacitor (e.g. a bypassed \(R_E\)).",
     r"Redraw neatly. \(R_1\) and \(R_2\) now both go to ground, so they are in parallel."),
  FIG("acconv", "From the original circuit to its ac equivalent.")),
sec("2. Step 2: the r_e model",
  p(r"The forward-biased base–emitter junction behaves like a diode with ac resistance set by the dc emitter current from the bias analysis:"),
  eq(r"r_e = \frac{26\ \mathrm{mV}}{I_E}"),
  p(r"Seen from the base of a CE stage, that resistance is multiplied by β, because the base current is β times smaller than the emitter current:"),
  eq(r"Z_b = \beta r_e"),
  p(r"The output is a current source \(\beta I_b\) in parallel with the output resistance \(r_o\) (often taken as infinite). In common base, the input "
    r"looks straight into the emitter, so \(Z_i = r_e\) and \(I_c = \alpha I_e \approx I_e\)."),
  FIG("remodel", "The re models for common emitter and common base.")),
sec("3. The hybrid model",
  p(r"The h-parameters describe any two-port from measurements with the output shorted or the input open:"),
  eq(r"h_i = \left.\frac{V_i}{I_i}\right|_{V_o = 0},\qquad h_r = \left.\frac{V_i}{V_o}\right|_{I_i = 0},\qquad h_f = \left.\frac{I_o}{I_i}\right|_{V_o = 0},\qquad h_o = \left.\frac{I_o}{V_o}\right|_{I_i = 0}"),
  where((r"h_i", "input impedance (Ω)"), (r"h_r", "reverse voltage ratio (no unit, usually ignored)"), (r"h_f", "forward current ratio (no unit)"), (r"h_o", "output admittance (S)")),
  p(r"A second subscript names the configuration: e (common emitter), b (common base), c (common collector). They tie directly to the \(r_e\) model:"),
  eq(r"h_{ie} = \beta r_e,\qquad h_{fe} = \beta,\qquad h_{ib} = r_e,\qquad h_{fb} = -\alpha \approx -1"),
  NOTE("Heads-up on the module text", r"On p. 98 the printed definitions of \(h_o\) and \(h_f\) have typos. Use the definitions above."),
  FIG("hybrid", "Complete and approximate hybrid models.")),
sec("4. Step 3: the amplifier quantities",
  p(r"With the model in place, compute the input impedance, output impedance (signal set to zero) and voltage gain:"),
  eq(r"Z_i = \frac{V_i}{I_i},\qquad Z_o = \left.\frac{V_o}{I_o}\right|_{V_s = 0},\qquad A_v = \frac{V_o}{V_i}"),
  p(r"The current gain follows from the voltage gain and the impedances, and the power gain is their product:"),
  eq(r"A_i = -A_v\frac{Z_i}{R_L},\qquad A_p = A_vA_i"),
  p(r"A source resistance \(R_s\) divides the signal before it reaches the amplifier, so the overall gain is smaller:"),
  eq(r"A_{vs} = A_v\frac{Z_i}{Z_i + R_s}")),
sec("5. The standard configurations",
  p(r"<b>CE fixed bias</b>: the input sees \(R_B\) in parallel with \(\beta r_e\), and the gain is the collector resistance over \(r_e\), inverted:"),
  eq(r"Z_i = R_B\parallel\beta r_e,\quad Z_o\approx R_C,\quad A_v = -\frac{R_C}{r_e}"),
  p(r"(Strictly \(Z_o = R_C\parallel r_o\) and \(A_v = -(R_C\parallel r_o)/r_e\).) <b>CE voltage-divider, bypassed \(R_E\)</b>: same gain, with the divider at the input:"),
  eq(r"Z_i = R_1\parallel R_2\parallel\beta r_e,\quad A_v = -\frac{R_C}{r_e}"),
  p(r"<b>CE with unbypassed \(R_E\)</b>: \(R_E\) appears in series with \(r_e\) at the base, multiplied by β, and the gain becomes almost independent of β:"),
  eq(r"Z_b = \beta(r_e + R_E),\qquad A_v \approx -\frac{R_C}{R_E}"),
  p(r"<b>Emitter follower</b> (common collector): output in phase, gain just under one, very low output impedance — a buffer:"),
  eq(r"A_v = \frac{R_E}{R_E + r_e}\approx1,\qquad Z_o \approx r_e"),
  p(r"<b>Common base</b>: very low input impedance, gain like the CE but not inverted, current gain about one:"),
  eq(r"Z_i = R_E\parallel r_e,\qquad A_v\approx\frac{R_C}{r_e},\qquad A_i\approx-1"),
  tbl(["Configuration", "Zi", "Zo", "Av", "Phase"],
      ["CE fixed bias", r"\(R_B\parallel\beta r_e\)", r"\(R_C\parallel r_o\)", r"\(-(R_C\parallel r_o)/r_e\)", "180°"],
      [r"CE divider, \(R_E\) bypassed", r"\(R_1\parallel R_2\parallel\beta r_e\)", r"\(R_C\parallel r_o\)", r"\(-(R_C\parallel r_o)/r_e\)", "180°"],
      [r"CE, \(R_E\) unbypassed", r"\(R_B\parallel\beta(r_e + R_E)\)", r"\(R_C\)", r"\(\approx -R_C/R_E\)", "180°"],
      ["Emitter follower", r"\(R_B\parallel\beta(r_e + R_E)\)", r"\(R_E\parallel r_e\)", r"\(R_E/(R_E + r_e)\)", "0°"],
      ["Common base", r"\(R_E\parallel r_e\)", r"\(R_C\)", r"\(\approx R_C/r_e\)", "0°"],
      ["Collector feedback", r"\(\beta r_e\parallel(R_F/|A_v|)\)", r"\(R_C\parallel R_F\)", r"\(\approx -R_C/r_e\)", "180°"])),
ex("voltage-divider CE amplifier", r"\(V_{CC} = 22\) V, \(R_1 = 56\) kΩ, \(R_2 = 8.2\) kΩ, \(R_C = 6.8\) kΩ, \(R_E = 1.5\) kΩ (bypassed), β = 90, \(r_o = 50\) kΩ.",
   [r"V_B &= \frac{8.2(22)}{56 + 8.2} = 2.81\ \mathrm V,\quad I_E = \frac{2.81 - 0.7}{1.5\ \mathrm k} = 1.41\ \mathrm{mA}", r"r_e &= \frac{26\ \mathrm{mV}}{1.41\ \mathrm{mA}} = 18.5\ \Omega,\quad \beta r_e = 1.66\ \mathrm{k\Omega}",
    r"Z_i &= (56\ \mathrm k\parallel8.2\ \mathrm k)\parallel1.66\ \mathrm k = 7.15\ \mathrm k\parallel1.66\ \mathrm k = 1.35\ \mathrm{k\Omega}", r"Z_o &= 6.8\ \mathrm k\parallel50\ \mathrm k = 5.99\ \mathrm{k\Omega}",
    r"A_v &= -\frac{5.99\ \mathrm k}{18.5} = -324", r"A_{vs} &= -324\frac{1.35}{1.35 + 1} = -186\quad(R_s = 1\ \mathrm{k\Omega})"],
   r"\(Z_i = 1.35\) kΩ, \(Z_o = 5.99\) kΩ, \(A_v = -324\) (−368 ignoring \(r_o\)), \(A_i \approx 64\)."),
tip("Key ideas", r"ac circuit: supplies to ground, capacitors shorted.", r"\(r_e = 26\ \mathrm{mV}/I_E\); base sees \(\beta r_e\).", r"CE \(-R_C/r_e\); unbypassed \(\approx -R_C/R_E\); follower ≈ 1.",
    r"\(A_{vs} = A_vZ_i/(Z_i + R_s)\)."),
trap(r"Using \(I_B\) or \(I_C\) loosely in \(r_e\) — use the dc \(I_E\).", r"Forgetting that \(R_1\) and \(R_2\) are in parallel in the ac circuit.", "Dropping the minus sign of the CE gain."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
p(r"The field-effect transistor is <b>unipolar</b> (one carrier type: electrons in an n-channel, holes in a p-channel) and <b>voltage-controlled</b>: "
  r"the gate voltage controls the drain current. Its terminals are the <b>source</b> (carriers enter), <b>drain</b> (carriers leave) and <b>gate</b> "
  r"(control). The gate draws almost no current, so the input impedance is very high (JFET over 100 MΩ, MOSFET over \(10^{10}\ \Omega\)). FETs are "
  r"small and dominate IC fabrication."),
tbl(["", "BJT", "FET"], ["Controlled by", r"current (\(I_B\))", r"voltage (\(V_{GS}\))"], ["Carriers", "bipolar", "unipolar"], ["Input impedance", "low–medium", "very high"],
    ["Gain factor", r"\(\beta = I_C/I_B\)", r"\(g_m = \Delta I_D/\Delta V_{GS}\)"], ["Typical voltage gain", "higher", "lower (2–20)"]),
FIG("jfetconst", "n-channel JFET: reverse-biased p gates squeeze the channel."),
sec("1. The JFET",
  p(r"The gate–source junction is always reverse-biased, so \(I_G \approx 0\). Making \(V_{GS}\) more negative widens the depletion regions (wider near "
    r"the drain) and narrows the channel. With \(V_{GS} = 0\) the current levels off at its maximum, \(I_{DSS}\); at \(V_{GS} = V_P\) (pinch-off) the "
    r"channel closes and \(I_D = 0\). The gate arrow points in for n-channel, out for p-channel."),
  FIG("fetsym", "FET symbols."),
  p(r"In saturation the drain current follows <b>Shockley's equation</b>:"),
  eq(r"I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2"),
  where((r"I_{DSS}", r"drain current at \(V_{GS} = 0\)"), (r"V_P", "pinch-off voltage (negative for n-channel)")),
  p(r"Solving it for \(V_{GS}\) gives the inverse form, and four points sketch the curve quickly:"),
  eq(r"V_{GS} = V_P\left(1 - \sqrt{I_D/I_{DSS}}\right)"),
  tbl([r"\(V_{GS}\)", r"\(I_D\)"], ["0", r"\(I_{DSS}\)"], [r"\(0.3V_P\)", r"\(I_{DSS}/2\)"], [r"\(0.5V_P\)", r"\(I_{DSS}/4\)"], [r"\(V_P\)", "0"])),
FIG("jfetcurves", "Drain and transfer characteristics for IDSS = 8 mA, VP = −4 V."),
sec("2. MOSFETs",
  p(r"A MOSFET insulates the gate from the channel with a thin SiO₂ layer. The <b>depletion MOSFET</b> has a built-in channel and obeys the same Shockley "
    r"equation, working with \(V_{GS}\) negative (depletion mode) or positive (enhancement mode, \(I_D > I_{DSS}\)). The <b>enhancement MOSFET</b> has no "
    r"channel until \(V_{GS}\) exceeds the threshold \(V_{GS(Th)}\); then"),
  eq(r"I_D = k\left(V_{GS} - V_{GS(Th)}\right)^2"),
  p(r"for \(V_{GS} > V_{GS(Th)}\) (otherwise \(I_D = 0\)). The constant \(k\) comes from one data-sheet point:"),
  eq(r"k = \frac{I_{D(on)}}{\left(V_{GS(on)} - V_{GS(Th)}\right)^2}"),
  p(r"Handle MOSFETs carefully: static discharge can puncture the oxide.")),
FIG("mostr", "Depletion and enhancement MOSFET transfer curves."),
sec("3. FET biasing",
  p(r"Because Shockley's equation is quadratic, the Q-point is where the device curve meets the bias line. Solve graphically or with the quadratic formula, "
    r"then keep only the root that makes sense (\(V_P < V_{GS} \le 0\) and \(I_D \le I_{DSS}\) for a JFET; \(V_{GS} > V_{GS(Th)}\) for an E-MOSFET)."),
  FIG("fetbias", "The four FET bias circuits."),
  p(r"<b>Fixed bias</b>: no gate current, so the gate supply appears directly:"),
  eq(r"V_{GS} = -V_{GG}"),
  p(r"<b>Self bias</b>: the drain current through \(R_S\) raises the source above the grounded gate:"),
  eq(r"V_{GS} = -I_DR_S"),
  p(r"<b>Voltage-divider bias</b>: the divider sets the gate, and \(R_S\) sets the source:"),
  eq(r"V_G = \frac{R_2V_{DD}}{R_1+R_2},\qquad V_{GS} = V_G - I_DR_S"),
  p(r"<b>E-MOSFET drain-feedback bias</b>: \(R_G\) carries no current, so \(V_{GS} = V_{DS} = V_{DD} - I_DR_D\). In every case the output loop gives"),
  eq(r"V_{DS} = V_{DD} - I_D(R_D + R_S)"),
  p(r"with \(V_S = I_DR_S\) and \(V_D = V_{DD} - I_DR_D\).")),
ex("JFET fixed bias", r"\(V_{DD} = 16\) V, \(V_{GG} = 2\) V, \(R_D = 2\) kΩ, \(I_{DSS} = 10\) mA, \(V_P = -8\) V.",
   [r"V_{GS} &= -2\ \mathrm V", r"I_D &= 10\left(1 - \frac{-2}{-8}\right)^2 = 10(0.75)^2 = 5.625\ \mathrm{mA}", r"V_{DS} &= 16 - (5.625\ \mathrm m)(2\ \mathrm k) = 4.75\ \mathrm V"],
   r"\(I_D = 5.625\) mA, \(V_{DS} = 4.75\) V."),
FIG("ex_ffix"),
ex("JFET self-bias", r"\(V_{DD} = 20\) V, \(R_D = 3.3\) kΩ, \(R_S = 1\) kΩ, \(I_{DSS} = 8\) mA, \(V_P = -6\) V.",
   [r"I_D &= 8\left(1 - \frac{I_D}{6}\right)^2 \quad(I_D\ \text{in mA})", r"0 &= 0.2222I_D^2 - 3.667I_D + 8", r"I_D &= 2.59\ \mathrm{mA}\ \ (13.9\ \mathrm{mA} > I_{DSS}\ \text{rejected})",
    r"V_{GS} &= -2.59\ \mathrm V,\quad V_{DS} = 20 - 2.59\ \mathrm m(4.3\ \mathrm k) = 8.87\ \mathrm V"], r"Q = (−2.59 V, 2.59 mA), \(V_{DS} = 8.87\) V."),
FIG("ex_fself"), FIG("lab_jfet", "Graphical self-bias solution: the bias line meets Shockley's curve at −2.59 V, 2.59 mA."),
ex("E-MOSFET drain feedback", r"\(V_{DD} = 12\) V, \(R_D = 2\) kΩ, \(I_{D(on)} = 6\) mA at \(V_{GS(on)} = 8\) V, \(V_{GS(Th)} = 3\) V.",
   [r"k &= \frac{6}{(8 - 3)^2} = 0.24\ \mathrm{mA/V^2}", r"I_D &= 0.24(12 - 2I_D - 3)^2 \Rightarrow 0.96I_D^2 - 9.64I_D + 19.44 = 0", r"I_D &= 2.79\ \mathrm{mA}\ \ (7.25\ \mathrm{mA}\text{ gives } V_{GS} < V_{GS(Th)}\text{, rejected})",
    r"V_{GS} &= V_{DS} = 12 - 2(2.79) = 6.41\ \mathrm V"], r"2.79 mA at 6.41 V."),
FIG("ex_efb"),
NOTE("Module notation", r"The module's self-bias step writes \(V_{GG} = I_DR_S\); the relation you substitute is \(V_{GS} = -I_DR_S\). The module writes the threshold as \(V_T\); here it is \(V_{GS(Th)}\) to avoid confusion with the thermal voltage."),
tip("Key ideas", r"\(I_D = I_{DSS}(1 - V_{GS}/V_P)^2\).", r"E-MOSFET \(I_D = k(V_{GS} - V_{GS(Th)})^2\).", "Self bias: VGS = −IDRS; solve the quadratic, reject the impossible root.",
    r"\(V_{DS} = V_{DD} - I_D(R_D + R_S)\)."),
trap("Keeping the root with ID > IDSS.", r"Dropping the sign of \(V_P\): \(V_{GS}/V_P\) is positive for an n-channel JFET.", "Applying Shockley's equation to an E-MOSFET."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
p(r"Bias the FET in saturation at a Q-point, then replace it with a small-signal model built from two parameters: the transconductance \(g_m\) and the "
  r"drain resistance \(r_d\). At high frequency the capacitances \(C_{gs}\), \(C_{gd}\) and \(C_{ds}\) are added, but they are ignored at mid-band."),
FIG("gm", "gm is the slope of the transfer curve at Q; it falls linearly from gm0 to 0 at VP."),
sec("1. Transconductance and drain resistance",
  p(r"The transconductance is the slope of the transfer curve at Q — how much drain current changes per volt of gate voltage (siemens):"),
  eq(r"g_m = \frac{\Delta I_D}{\Delta V_{GS}}"),
  p(r"Differentiating Shockley's equation gives it directly. It is largest at \(V_{GS} = 0\) and falls linearly to zero at \(V_P\):"),
  eq(r"g_{m0} = \frac{2I_{DSS}}{|V_P|},\qquad g_m = \frac{2I_{DSS}}{|V_P|}\left(1 - \frac{V_{GS}}{V_P}\right) = g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}"),
  p(r"For an E-MOSFET, differentiating \(k(V_{GS} - V_{GS(Th)})^2\) gives"),
  eq(r"g_m = 2k\left(V_{GS} - V_{GS(Th)}\right)"),
  p(r"The drain resistance is the inverse slope of the drain curves; data sheets list \(g_m\) as \(y_{fs}\) and \(1/r_d\) as \(y_{os}\):"),
  eq(r"r_d = \frac{1}{y_{os}} = \frac{\Delta V_{DS}}{\Delta I_D}")),
FIG("fetmodel", "FET ac model: an open gate, and a current source gm·Vgs in parallel with rd."),
sec("2. The common-source amplifier",
  p(r"With \(R_S\) bypassed, the whole \(V_{gs}\) is the input signal, and the drain current \(g_mV_{gs}\) flows through \(R_D\parallel r_d\):"),
  eq(r"A_v = -g_m\left(R_D\parallel r_d\right)\approx -g_mR_D"),
  p(r"The input impedance is just the gate resistor (\(R_G\), or \(R_1\parallel R_2\) for divider bias), and \(Z_o = R_D\parallel r_d\). With \(R_S\) "
    r"unbypassed, part of the input appears across \(R_S\) and the gain drops, like a BJT with unbypassed \(R_E\):"),
  eq(r"A_v = -\frac{g_mR_D}{1 + g_mR_S}")),
sec("3. Source follower and common gate",
  p(r"The <b>source follower</b> (common drain) takes the output at the source. Its gain is just under one and in phase, and its output impedance is low:"),
  eq(r"A_v = \frac{g_mR_S}{1 + g_mR_S},\qquad Z_o = R_S\parallel\frac{1}{g_m}"),
  p(r"(Including \(r_d\), replace \(R_S\) by \(r_d\parallel R_S\).) The <b>common gate</b> drives the source and grounds the gate: low input impedance, "
    r"in-phase gain, and good isolation between output and input at high frequency:"),
  eq(r"Z_i = R_S\parallel\frac1{g_m},\qquad A_v = g_mR_D"),
  p(r"The module's CG gain \(g_mR_D/(1 + g_mR_s)\) includes a source resistance \(R_s\); with \(R_s = 0\) it reduces to \(g_mR_D\)."),
  FIG("famps", "The three FET amplifier configurations."),
  tbl(["Configuration", "Zi", "Zo", "Av", "Phase"],
      [r"CS, \(R_S\) bypassed", r"\(R_G\)", r"\(R_D\parallel r_d\)", r"\(-g_m(R_D\parallel r_d)\)", "180°"],
      [r"CS, \(R_S\) unbypassed", r"\(R_G\)", r"\(\approx R_D\)", r"\(-g_mR_D/(1 + g_mR_S)\)", "180°"],
      ["CS voltage-divider", r"\(R_1\parallel R_2\)", r"\(R_D\parallel r_d\)", r"\(-g_m(R_D\parallel r_d)\)", "180°"],
      ["Source follower", r"\(R_G\)", r"\(r_d\parallel R_S\parallel1/g_m\)", r"\(g_m(r_d\parallel R_S)/[1 + g_m(r_d\parallel R_S)]\)", "0°"],
      ["Common gate", r"\(R_S\parallel1/g_m\)", r"\(R_D\)", r"\(g_mR_D\)", "0°"])),
ex("CS amplifier", r"Q-point of the self-bias example: \(I_{DSS} = 8\) mA, \(V_P = -6\) V, \(V_{GS} = -2.59\) V; \(R_D = 3.3\) kΩ, \(R_S = 1\) kΩ, \(R_G = 1\) MΩ, \(r_d = 50\) kΩ.",
   [r"g_{m0} &= \frac{2(8\ \mathrm{mA})}{6\ \mathrm V} = 2.67\ \mathrm{mS},\quad g_m = 2.67\left(1 - \frac{2.59}{6}\right) = 1.52\ \mathrm{mS}",
    r"\text{bypassed: } A_v &= -(1.52\ \mathrm m)(3.3\ \mathrm k\parallel50\ \mathrm k) = -(1.52\ \mathrm m)(3.10\ \mathrm k) = -4.69",
    r"\text{unbypassed: } A_v &= -\frac{(1.52\ \mathrm m)(3.3\ \mathrm k)}{1 + (1.52\ \mathrm m)(1\ \mathrm k)} = -1.99"],
   r"−4.69 bypassed, −1.99 unbypassed; \(Z_i = 1\) MΩ, \(Z_o = 3.10\) kΩ."),
ex("source follower and common gate", r"Follower: \(g_m = 2.5\) mS, \(r_d = 40\) kΩ, \(R_S = 2.2\) kΩ. Common gate: \(g_m = 2.5\) mS, \(R_S = 1.1\) kΩ, \(R_D = 3.6\) kΩ.",
   [r"g_m(r_d\parallel R_S) &= (2.5\ \mathrm m)(2.085\ \mathrm k) = 5.21,\quad A_v = \frac{5.21}{6.21} = 0.839", r"Z_o &= 40\ \mathrm k\parallel2.2\ \mathrm k\parallel400\ \Omega = 336\ \Omega",
    r"Z_{i(CG)} &= 1.1\ \mathrm k\parallel400\ \Omega = 293\ \Omega,\quad A_{v(CG)} = (2.5\ \mathrm m)(3.6\ \mathrm k) = 9.0"],
   r"follower 0.839 with 336 Ω output; common gate 9.0 with 293 Ω input."),
tip("Key ideas", r"\(g_{m0} = 2I_{DSS}/|V_P|\); \(g_m = g_{m0}(1 - V_{GS}/V_P)\).", r"CS: \(-g_m(R_D\parallel r_d)\).", r"Unbypassed \(R_S\): divide by \(1 + g_mR_S\).", "Follower ≈ 1; common gate +gmRD."),
trap(r"Using the signed \(V_P\) in \(g_{m0}\) — use \(|V_P|\).", "Forgetting the gate draws no current, so Zi is just the gate resistors.", "Expecting BJT-sized gains from a FET."),
)

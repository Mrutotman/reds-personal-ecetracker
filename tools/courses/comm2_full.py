r"""Communications 2 (ECEN 206) — full lesson text, one entry per module (Tomasi's notation).
Every formula on the formula sheet (content/comm2/formulas.js) is explained here. Original figures via OF()."""
from lessonkit import sec, p, eq, where, ul, ol, tbl, tip, trap, ex, lesson

OF = lambda name, cap="", w=560: (f'<div class="fig"><img data-orig="{name}" alt="{cap or "figure"}" style="max-width:{w}px">'
                                  + (f'<div class="figcap">{cap}</div>' if cap else "") + "</div>")
GOALS = lambda *g: f'<div class="box box-tip"><div class="box-title">Study guide: you must be able to</div><div class="box-body"><ul>{"".join(f"<li>{x}</li>" for x in g)}</ul></div></div>'
L = {}

# ─────────────────────────── M1 ───────────────────────────
L[1] = lesson(
GOALS("Compute the information content of a symbol and the entropy of a source.", r"Find the information rate \(R = rH\).",
      "Apply Hartley's law, the Nyquist capacity and the Shannon limit.", "Build a Huffman code and find its average length and efficiency."),
sec("1. Information and its measure",
  p(r"Information theory (Claude Shannon, 1948) measures how much uncertainty a message removes. A rare symbol tells you more than a likely one, "
    r"so the information in a symbol of probability \(P\) is"),
  eq(r"I = \log_2\frac1P\ \ \text{bits}"),
  p(r"Why a logarithm? Information should add when independent events combine, while their probabilities multiply (\(P_{AB} = P_AP_B\)); only the "
    r"logarithm turns a product into a sum. Base 2 makes the choice between two equally likely outcomes worth exactly 1 bit. Using \(\log_{10}\) gives "
    r"hartleys (1 hartley = 3.32 bits) and \(\ln\) gives nats (1 nat = 1.443 bits). Most calculators lack \(\log_2\), so use"),
  eq(r"\log_2x = 3.32\log_{10}x"),
  tbl(["Probability P", "1", "1/2", "1/4", "1/8", "1/16", "1/1024"], ["Information (bits)", "0", "1", "2", "3", "4", "10"]),
  p(r"A certain event carries no information — which is why a constant carrier tells the receiver nothing; only changes carry data.")),
OF("m1_1", "Binary entropy peaks at 1 bit when p = 0.5"),
sec("2. Entropy and information rate",
  p(r"<b>Entropy</b> is the average information per symbol of a source: weight each symbol's information by how often it occurs."),
  eq(r"H = \sum_i P_i\log_2\frac{1}{P_i}\ \ \text{bits/symbol}"),
  p(r"To compute it: find \(\log_2(1/P_i)\) for each symbol, multiply by \(P_i\), add — after checking the probabilities sum to 1. \(H\) lies between 0 "
    r"(one certain symbol) and \(H_{max} = \log_2M\) (all \(M\) symbols equally likely); \(1 - H/H_{max}\) is the <b>redundancy</b>. A source sending "
    r"\(r\) symbols per second produces information at the rate"),
  eq(r"R = rH\ \ \text{bits/s}")),
sec("3. Channel capacity",
  p(r"<b>Hartley's law</b>: the information that can be sent is proportional to bandwidth times time, \(I \propto Bt\). <b>Nyquist</b> showed that a noiseless "
    r"channel of bandwidth \(B\) can carry at most \(2B\) symbols per second; with \(M\) levels each symbol carries \(\log_2M\) bits:"),
  eq(r"C = 2B\log_2M"),
  p(r"<b>Shannon</b> added noise: levels closer together than the noise cannot be told apart, so capacity is capped by the signal-to-noise ratio "
    r"(as a ratio, not dB):"),
  eq(r"C = B\log_2\!\left(1 + \frac SN\right) = 3.32\,B\log_{10}\!\left(1 + \frac SN\right)"),
  p(r"A practical system must satisfy both limits; the smaller one binds. Shannon's limit assumes ideal coding — modern turbo and LDPC codes come within "
    r"a fraction of a dB of it. With \(N = \log_2M\) bits per symbol (\(M = 2^N\)), bit rate = baud × \(N\).")),
OF("m1_2", "Shannon capacity per hertz: each extra 3 dB adds about 1 bps/Hz"),
sec("4. Source coding",
  p(r"Source coding removes redundancy so the average code length approaches \(H\). With codeword lengths \(l_i\):"),
  eq(r"\bar L = \sum P_i\,l_i,\qquad \eta = \frac{H}{\bar L}"),
  p(r"A <b>prefix</b> (instantaneous) code has no codeword that begins another, so it decodes without separators. <b>Huffman coding</b> gives the shortest "
    r"average length symbol by symbol:"),
  ol("List the symbols in order of decreasing probability.", "Combine the two lowest probabilities into one node; label the branches 0 and 1.",
     "Re-sort and repeat until one node of probability 1 remains.", "Read each codeword from the root down to the symbol."),
  p(r"<b>Shannon–Fano</b> coding instead splits the list into two groups of nearly equal probability, assigns 0 and 1, and repeats. Fixed-length "
    r"character codes ignore probabilities:"),
  tbl(["Code", "Bits", "Characters", "Notes"], ["Baudot (ITA-2)", "5", "32 (×2 with LTRS/FIGS shift)", "telex, teletype"],
      ["ASCII", "7", "128", "most common; often sent with a parity bit"], ["EBCDIC", "8", "256", "IBM mainframes"], ["Bar code (Code 39)", "—", "varies", "optical"])),
OF("m1_3", "Huffman tree for P = 0.4, 0.3, 0.2, 0.1"),
tip("Key ideas", r"\(I = \log_2(1/P)\); \(H = \sum P\log_2(1/P)\); \(R = rH\).", r"Nyquist \(C = 2B\log_2M\); Shannon \(C = B\log_2(1 + S/N)\) — the smaller binds.",
    r"\(\eta = H/\bar L\)."),
trap("Using S/N in dB inside Shannon's formula (30 dB → 1000 first).", r"Using \(\log_{10}\) where \(\log_2\) is meant.", "Confusing baud (symbols/s) with bit rate (bits/s)."),
ex("entropy", r"Probabilities 0.4, 0.3, 0.2, 0.1. Find \(H\) and the redundancy.",
   [r"H &= 0.4\log_2 2.5 + 0.3\log_2 3.33 + 0.2\log_2 5 + 0.1\log_2 10", r"&= 0.529 + 0.521 + 0.464 + 0.332 = 1.846\ \text{bits/symbol}",
    r"\text{redundancy} &= 1 - \frac{1.846}{\log_2 4} = 1 - \frac{1.846}{2} = 7.7\%"], r"1.846 bits/symbol; 7.7% redundant."),
ex("Huffman", r"Code the same source with Huffman: A 0.4, B 0.3, C 0.2, D 0.1.",
   [r"\text{codes: } &A = 0,\ B = 10,\ C = 110,\ D = 111", r"\bar L &= 0.4(1) + 0.3(2) + 0.2(3) + 0.1(3) = 1.9\ \text{bits}",
    r"\eta &= \frac{1.846}{1.9} = 97.2\%\quad(\text{a fixed 2-bit code: } 92.3\%)"], r"97.2% efficient."),
ex("which limit binds", r"A 3 kHz channel with S/N = 30 dB using 16-level signalling.",
   [r"C_{Nyquist} &= 2(3000)\log_2 16 = 24\ \mathrm{kbps}", r"C_{Shannon} &= 3000\log_2 1001 = 29.9\ \mathrm{kbps}"],
   r"Nyquist is lower, so 16 levels limit the system to 24 kbps; more levels could approach, but never pass, 29.9 kbps."),
)

# ─────────────────────────── M2 ───────────────────────────
L[2] = lesson(
GOALS("State the Nyquist sampling theorem and find the minimum sampling rate.", "Compute the alias (foldover) frequency.",
      "Distinguish natural, flat-top, PAM, PWM and PPM.", "Explain the sample-and-hold circuit, aperture time and droop."),
sec("1. Pulse modulation",
  p(r"Pulse modulation varies one property of a pulse train with the analog signal. <b>PAM</b> varies the amplitude (the step inside PCM), <b>PWM</b> "
    r"(PDM, pulse length) the width, <b>PPM</b> the position in time (generated from PWM). These three are still analog in the varied property — only "
    r"discrete in time. <b>PCM</b> also quantizes the sample and sends it as a binary code: the first truly digital method."),
  tbl(["Property", "PAM", "PWM", "PPM"], ["Varied parameter", "amplitude", "width", "position"],
      ["Noise immunity", "poor (noise adds to amplitude)", "better (slicer removes amplitude noise)", "best of the three"],
      ["Transmitter power", "varies", "varies with width", "constant (equal pulses)"], ["Synchronization", "needed", "not critical", "required"],
      ["Main use", "step inside PCM/TDM", "motor control, class-D amps", "optical links, remote control"])),
OF("m2_1", "Sampling and the three analog pulse modulations"),
sec("2. The sampling theorem",
  p(r"Multiplying a signal by a train of sampling pulses is a form of modulation: each harmonic of the pulse train acts as a carrier, so the sampled "
    r"spectrum holds the baseband plus sidebands around every multiple of \(f_s\):"),
  eq(r"nf_s \pm f_a"),
  p(r"The lowest sideband starts at \(f_s - f_a\). To keep it clear of the baseband (which ends at \(f_a\)) we need \(f_s - f_a \ge f_a\):"),
  eq(r"f_{s(min)} = 2f_{a(max)},\qquad T_s = \frac{1}{f_s}"),
  p(r"\(2f_a\) is the <b>Nyquist rate</b>; \(f_s/2\) is the <b>Nyquist (folding) frequency</b>. Use the highest frequency of the signal, not its bandwidth. "
    r"An antialiasing filter limits \(f_a\) before sampling, and a lowpass filter at the receiver keeps only the baseband copy. The minimum bandwidth of "
    r"the PAM signal is about"),
  eq(r"B \approx \frac{f_s}{2}")),
OF("m2_2", "Sampled spectrum: images separate when fs ≥ 2fa and overlap (alias) when fs < 2fa"),
sec("3. Aliasing",
  p(r"If \(f_s < 2f_a\), the images overlap and the output contains <b>alias</b> frequencies that were never in the input. For an input between \(f_s/2\) and \(f_s\):"),
  eq(r"f_{alias} = \left|f_s - f_{in}\right|"),
  p(r"In general list the components \(nf_s \pm f_{in}\); any that falls below \(f_s/2\) is heard at the output."),
  tbl(["Application", "Bandwidth", "Sampling rate", "Ratio to Nyquist"],
      ["Telephone voice", "300–3400 Hz", "8 kHz", "1.18 (1.2 kHz guard band)"], ["Wideband voice (G.722)", "50–7000 Hz", "16 kHz", "1.14"],
      ["CD audio", "20 Hz–20 kHz", "44.1 kHz", "1.10"], ["Professional audio", "20 kHz", "48 / 96 kHz", "1.2 / 2.4"]),
  p(r"The gap between \(2f_a\) and \(f_s\) is the <b>guard band</b>; it lets the antialiasing filter roll off gradually.")),
sec("4. Natural and flat-top sampling; the sample-and-hold",
  p(r"In <b>natural</b> sampling the pulse top follows the waveform — hard to quantize. In <b>flat-top</b> sampling a sample-and-hold keeps the value "
    r"constant — easy to convert, but the held value differs slightly from the true one (<b>aperture error</b>)."),
  p(r"The sample-and-hold uses an input buffer, a FET switch, a hold capacitor and a high-impedance output buffer. During the <b>aperture (acquisition) "
    r"time</b> the FET conducts and the capacitor charges; during the hold time it feeds the ADC and slowly loses charge (<b>droop</b>). A small capacitor "
    r"charges fast but droops quickly; a large one holds well but charges slowly. Low-leakage capacitors and FET-input buffers reduce droop.")),
OF("m2_3", "Sample-and-hold: input buffer, FET switch, hold capacitor, output buffer"),
tip("Key ideas", r"\(f_s \ge 2f_{a(max)}\).", r"Alias \(= |f_s - f_{in}|\) for inputs between \(f_s/2\) and \(f_s\).", "Flat-top causes aperture error; droop happens during hold."),
trap(r"Confusing the Nyquist rate \(2f_a\) with the folding frequency \(f_s/2\).", "Using the bandwidth instead of the highest frequency for baseband sampling."),
ex("alias", r"\(f_s = 8\) kHz. The input contains 5 kHz; then 9 kHz.",
   [r"5\ \mathrm{kHz} > 4\ \mathrm{kHz}: &\quad f_{alias} = 8 - 5 = 3\ \mathrm{kHz}",
    r"9\ \mathrm{kHz}: &\quad |8 - 9| = 1,\ 8 + 9 = 17,\ 16 - 9 = 7\ \mathrm{kHz};\ \text{only 1 kHz is below 4 kHz}"],
   r"3 kHz and 1 kHz aliases."),
ex("minimum rate", r"Voice band-limited to 3.4 kHz.", [r"f_s &\ge 2(3.4) = 6.8\ \mathrm{kHz}"], r"6.8 kHz; the 8 kHz standard leaves a guard band for a practical filter."),
)

# ─────────────────────────── M3 ───────────────────────────
L[3] = lesson(
GOALS("Trace the PCM transmitter and receiver blocks.", r"Find levels, resolution, quantization error, dynamic range and SQR for \(n\) bits.",
      "Find the line speed (bit rate) of a PCM channel.", "Read a folded (sign-magnitude) binary code and find coding efficiency."),
p(r"PCM (Alec Reeves, 1937) samples the signal, rounds each sample to the nearest of a set of levels, and sends the level as a binary code. Because "
  r"the line carries only 1s and 0s, <b>regenerative repeaters</b> can rebuild clean pulses: an analog repeater amplifies noise along with the signal, "
  r"but a regenerator only decides 1 or 0, so noise does not accumulate over distance."),
OF("m3_1", "PCM transmitter"),
sec("1. The PCM transmitter and receiver",
  ul(r"<b>Bandpass / antialiasing filter</b> — limits voice to 300–3400 Hz, below \(f_s/2\).", r"<b>Sample-and-hold</b> — flat-top PAM at \(f_s\).",
     r"<b>ADC</b> — quantizes each sample to an \(n\)-bit parallel code (successive-approximation is most common; flash is fastest; dual-slope slow and accurate).",
     r"<b>Parallel-to-serial converter</b> — sends the bits at the line speed.", r"<b>Line driver/encoder</b> — shapes the bits for the line (AMI on T1)."),
  p(r"The receiver reverses this: regenerator → serial-to-parallel → DAC → hold → lowpass filter, which smooths the staircase back into the analog signal.")),
OF("m3_3", "PCM receiver"),
OF("m3_2", "Midtread quantizer with 1 V steps; the error never exceeds ±q/2"),
sec("2. Quantization",
  p(r"With \(n\) bits there are \(2^n\) codes. The step size (resolution, the voltage of the LSB) for magnitude levels from 0 to \(V_{max}\) is"),
  eq(r"\text{levels} = 2^n,\qquad q = \frac{V_{max}}{2^n - 1}"),
  p(r"Rounding to the nearest level is never more than half a step wrong — the <b>quantization error</b>:"),
  eq(r"Q_e = \frac q2"),
  p(r"The <b>dynamic range</b> is the largest magnitude over the smallest (one step):"),
  eq(r"DR = 2^n - 1,\qquad DR_{dB} = 20\log DR \approx 6.02n"),
  p(r"<b>Midtread</b> quantizers have a level at 0 V; <b>midrise</b> ones have a decision boundary there, so noise near zero toggles between ±q/2 "
    r"(idle-channel noise). An input beyond the largest level is clipped (overload distortion).")),
sec("3. Signal-to-quantization noise ratio",
  p(r"The quantization error is spread uniformly over ±q/2, so its noise power is \(q^2/12\). For a full-scale sine wave this gives"),
  eq(r"SQR_{dB} = 1.76 + 6.02n"),
  p(r"— each extra bit adds about 6 dB. For a signal of rms voltage \(v\), in general,"),
  eq(r"SQR = 10.8 + 20\log\frac vq"),
  p(r"A signal 20 dB below full scale has an SQR 20 dB worse, because the noise stays at \(q^2/12\). Speech spans 40 dB or more between quiet and loud "
    r"talkers, so linear PCM would need 12–13 bits; companding (Module 4) solves this.")),
sec("4. Codes, line speed and efficiency",
  p(r"Telephone PCM uses <b>folded binary</b> (sign-magnitude): the MSB is the sign (1 = positive) and the rest is the magnitude, so +0 and −0 both exist. "
    r"The magnitude bits repeat in mirror order on both sides of zero — hence 'folded'. The bit rate on the line is"),
  eq(r"\text{line speed} = f_s\times n"),
  p(r"and the <b>coding efficiency</b> compares the bits actually needed with the bits used:"),
  eq(r"\eta_{code} = \frac{n_{min}}{n}\times100\%"),
  tbl(["Sign", "Magnitude", "Code", "Level (1 V steps)"], ["1 (+)", "11", "111", "+3 V"], ["", "10", "110", "+2 V"], ["", "01", "101", "+1 V"], ["", "00", "100", "+0 V"],
      ["0 (−)", "00", "000", "−0 V"], ["", "01", "001", "−1 V"], ["", "10", "010", "−2 V"], ["", "11", "011", "−3 V"]),
  p(r"An input of +2.6 V is coded 111 (+3 V); +2.4 V is coded 110 (+2 V). Both are 0.4 V off; the worst case is 0.5 V, half a step.")),
tip("Key ideas", r"\(q = V_{max}/(2^n - 1)\); \(Q_e = q/2\).", r"\(DR = 2^n - 1\) (≈ 6.02n dB); \(SQR = 1.76 + 6.02n\) dB for a full-scale sine.", r"Line speed \(= f_sn\).",
    "Regeneration stops noise accumulating."),
trap("Forgetting the sign bit in the bits per sample.", r"Using \(10\log\) for DR (it is a voltage ratio).", "Applying the 1.76 dB term to anything but a full-scale sine."),
ex("telephone PCM", r"\(f_s = 8\) kHz, \(n = 8\).",
   [r"\text{line speed} &= 8000\times8 = 64\ \mathrm{kbps}\ (\text{DS-0})", r"SQR &= 1.76 + 6.02(8) = 49.9\ \mathrm{dB},\qquad DR = 20\log255 = 48.1\ \mathrm{dB}"],
   r"64 kbps; 49.9 dB; 48.1 dB."),
ex("resolution and efficiency", r"A 5-bit magnitude ADC with \(V_{max} = 3.1\) V. Then: a DR of 1000 coded with 10 bits.",
   [r"q &= \frac{3.1}{2^5 - 1} = 0.1\ \mathrm V,\qquad Q_e = 0.05\ \mathrm V", r"n_{min} &= \log_2(1000 + 1) = 9.97,\qquad \eta_{code} = \frac{9.97}{10} = 99.7\%"],
   r"0.1 V and 0.05 V; 99.7%."),
ex("PCM design", r"Audio up to 4 kHz, SQR ≥ 40 dB, 25% guard band.",
   [r"f_s &= 2(4)(1.25) = 10\ \mathrm{kHz}", r"1.76 + 6.02n &\ge 40 \;\Rightarrow\; n \ge 6.35 \;\Rightarrow\; n = 7",
    r"\text{line speed} &= 10\ \mathrm{kHz}\times7 = 70\ \mathrm{kbps},\qquad DR = 20\log127 = 42\ \mathrm{dB}"],
   r"7 bits at 10 kHz: 70 kbps, 128 levels."),
)

# ─────────────────────────── M4 ───────────────────────────
L[4] = lesson(
GOALS("Explain why companding is used and compute μ-law output.", "Compare μ-law (US/Japan) and A-law (Europe).",
      "Describe delta modulation, slope overload and granular noise; find the step size to avoid overload.", "Describe ADM and DPCM."),
sec("1. Why companding",
  p(r"With uniform steps the quantization noise is the same for loud and quiet signals, so SQR falls 1 dB for every 1 dB drop in signal. "
    r"<b>Companding</b> — compressing at the transmitter, expanding at the receiver — gives small signals finer steps and large ones coarser steps, "
    r"keeping SQR nearly constant (about 38 dB for 8-bit μ-255) over roughly 40 dB of input level. An 8-bit companded code matches the small-signal "
    r"quality of about 13-bit linear PCM. It slightly worsens the largest signals.")),
OF("m4_1", "μ-law compression curves: larger μ compresses more"),
sec("2. μ-law and A-law",
  p(r"North America and Japan use the <b>μ-law</b> (\(\mu = 255\); early systems used 100):"),
  eq(r"V_{out} = V_{max}\,\frac{\ln\left(1 + \mu V_{in}/V_{max}\right)}{\ln(1 + \mu)}"),
  p(r"Steps: normalize the input, compute \(\ln(1 + \mu\cdot\text{input})\), divide by \(\ln(1 + \mu)\) (\(\ln256 = 5.545\); \(\ln101 = 4.615\)), multiply by "
    r"\(V_{max}\). The compression gain is \(20\log(V_{out}/V_{in})\): large for small inputs, 0 dB at full scale."),
  tbl(["V_in/V_max", "1.0", "0.5", "0.25", "0.1", "0.01"], ["V_out/V_max (μ = 255)", "1.000", "0.876", "0.752", "0.591", "0.228"], ["Gain (dB)", "0", "4.9", "9.6", "15.4", "27.2"]),
  p(r"Europe and the ITU use the <b>A-law</b> (\(A = 87.6\)), linear for small inputs and logarithmic above:"),
  eq(r"V_{out} = V_{max}\,\frac{A\,V_{in}/V_{max}}{1 + \ln A}\quad\left(\frac{V_{in}}{V_{max}} \le \frac1A\right)")),
sec("3. Digital companding (the μ-255 code)",
  p(r"Modern codecs encode linearly with 12 magnitude bits plus a sign, then compress to 8 bits: 1 sign bit, a 3-bit segment number and 4 quantization "
    r"bits (the 4 bits after the leading 1). Each higher segment doubles the step size, so the bits marked x are dropped — the compression error, zero in "
    r"segments 0 and 1 and largest in segment 7."),
  tbl(["Segment", "12-bit linear input", "Compressed code", "Bits dropped"],
      ["0", "s0000000ABCD", "s000ABCD", "0"], ["1", "s0000001ABCD", "s001ABCD", "0"], ["2", "s000001ABCDx", "s010ABCD", "1"], ["3", "s00001ABCDxx", "s011ABCD", "2"],
      ["4", "s0001ABCDxxx", "s100ABCD", "3"], ["5", "s001ABCDxxxx", "s101ABCD", "4"], ["6", "s01ABCDxxxxx", "s110ABCD", "5"], ["7", "s1ABCDxxxxxx", "s111ABCD", "6"])),
OF("m4_3", "The 8-segment approximation of the μ-255 curve"),
sec("4. Delta modulation",
  p(r"<b>Delta modulation</b> (DM) sends one bit per sample: 1 if the input is above the last approximation (the staircase steps up by Δ), 0 if below. "
    r"The transmitter is a comparator, an up/down counter and a DAC; the receiver has the same counter and DAC followed by a lowpass filter. It needs a "
    r"sampling rate far above Nyquist, and"),
  eq(r"\text{bit rate} = f_s"),
  p(r"<b>Slope overload</b> happens when the input changes faster than the staircase can climb, \(\Delta\cdot f_s\) volts per second. A sine \(A\sin2\pi f_at\) has "
    r"a maximum slope of \(2\pi f_aA\), so there is no overload when"),
  eq(r"\Delta\cdot f_s \ge 2\pi f_aA"),
  p(r"<b>Granular noise</b> is the staircase hunting ±Δ on a nearly constant input; a smaller Δ reduces it but worsens overload. <b>Adaptive DM</b> (ADM, "
    r"CVSD) enlarges Δ after several same-polarity bits, easing both problems. <b>DPCM</b> encodes the difference between successive samples with several "
    r"bits, using fewer bits than PCM because adjacent voice samples are correlated.")),
OF("m4_2", "DM staircase: slope overload on steep slopes, granular noise on flat parts"),
OF("m4_4", "Delta modulation transmitter"),
tbl(["Method", "Bits/sample", "Voice rate", "Strength", "Weakness"],
    ["Linear PCM", "12–13", "96–104 kbps", "simple, any signal", "wasteful for speech"], ["Companded PCM (G.711)", "8", "64 kbps", "toll quality, standard", "still 64 kbps"],
    ["DPCM / ADPCM (G.726)", "2–5", "16–40 kbps", "uses sample correlation", "more complex"], ["Delta modulation", "1", "16–64 kbps", "very simple hardware", "slope overload, granular noise"],
    ["Adaptive DM (CVSD)", "1", "16–32 kbps", "wide dynamic range", "quality below PCM"]),
tip("Key ideas", "μ-law: US/Japan, μ = 255; A-law: Europe, A = 87.6.", r"DM: 1 bit per sample; no overload when \(\Delta f_s \ge 2\pi f_aA\).", "ADM adapts Δ; DPCM codes differences."),
trap("Thinking companding helps large signals (it helps small ones).", r"Forgetting the \(2\pi\) in the maximum slope."),
ex("μ-law", r"\(\mu = 255\), \(V_{max} = 1\) V, \(V_{in} = 0.25\) V.",
   [r"V_{out} &= \frac{\ln(1 + 255\times0.25)}{\ln256} = \frac{4.170}{5.545} = 0.752\ \mathrm V", r"\text{gain} &= 20\log\frac{0.752}{0.25} = 9.6\ \mathrm{dB}"],
   r"0.752 V, a 9.6 dB boost."),
ex("DM step size", r"A 1 kHz, 1 V peak tone delta-modulated at 64 kHz. Then a system with Δ = 50 mV at 32 kHz and a 0.2 V, 1 kHz tone.",
   [r"\text{max slope} &= 2\pi(1000)(1) = 6283\ \mathrm{V/s},\qquad \Delta \ge \frac{6283}{64\,000} = 98\ \mathrm{mV}",
    r"\Delta f_s &= 0.05(32\,000) = 1600\ \mathrm{V/s},\qquad 2\pi(1000)(0.2) = 1257\ \mathrm{V/s} \le 1600",
    r"A_{max} &= \frac{1600}{2\pi(1000)} = 0.255\ \mathrm V"],
   r"Δ ≥ 98 mV. The second system follows the 0.2 V tone without overload (1257 ≤ 1600 V/s); the largest safe amplitude at 1 kHz is 0.255 V."),
)

# ─────────────────────────── M5 ───────────────────────────
L[5] = lesson(
GOALS("Draw and compare UPNRZ, BPNRZ, UPRZ, BPRZ, AMI and Manchester codes.", "State each code's DC component, minimum bandwidth, clock recovery and error detection.",
      "Explain B8ZS and HDB3 zero substitution.", "Compute T1/E1 frame and line rates; know the North American digital hierarchy."),
sec("1. Line encoding",
  p(r"Line encoding turns binary data into voltage levels suited to the line. Five properties decide the choice:"),
  ul(r"<b>DC component</b> — unipolar codes have an average value that transformers and coupling capacitors block (baseline wander); balanced bipolar codes have none.",
     r"<b>Duty cycle</b> — NRZ pulses fill the bit time; RZ pulses fill half and return to 0 V.",
     r"<b>Bandwidth</b> — NRZ's worst case is alternating 1/0, a square wave at \(f_b/2\); RZ and Manchester can change twice per bit and need \(f_b\).",
     r"<b>Clock recovery</b> — timing comes from transitions; long runs without one lose sync.",
     r"<b>Error detection</b> — only AMI-type codes have a built-in rule that errors break."),
  tbl(["Code", "Min. bandwidth", "DC", "Clock recovery", "Error detection"],
      ["Unipolar NRZ", r"\(f_b/2\)", "yes", "poor", "no"], ["Bipolar NRZ", r"\(f_b/2\)", "yes (unless balanced)", "poor", "no"],
      ["Unipolar RZ", r"\(f_b\)", "yes", "good for 1s", "no"], ["Bipolar RZ", r"\(f_b\)", "no", "best", "no"],
      ["AMI", r"\(f_b/2\)", "no", "good (except long 0s)", "yes — bipolar violations"], ["Manchester", r"\(f_b\)", "no", "excellent", "no"])),
OF("m5_1", "Line codes for the same data"),
sec("2. AMI and zero substitution",
  p(r"AMI sends 0 as 0 V and alternates the polarity of each 1. A noise hit usually creates two same-polarity pulses in a row — a <b>bipolar violation</b> "
    r"the receiver counts as an error. Its weakness: a long string of 0s gives no pulses and the timing is lost. <b>B8ZS</b> replaces 8 consecutive 0s with "
    r"000VB0VB (V = deliberate violation, B = normal bipolar pulse); the receiver recognizes the two-violation pattern and restores the zeros. Europe's "
    r"<b>HDB3</b> allows at most 3 consecutive zeros.")),
OF("m5_3", "B8ZS inserts two deliberate violations into 8 zeros"),
sec("3. Time-division multiplexing and T1",
  p(r"TDM gives each channel a time slot in turn; each frame carries one sample of every channel plus framing. In general"),
  eq(r"\text{line rate} = \left(N\cdot n + \text{framing bits}\right)\times f_s"),
  p(r"A <b>T1 (DS-1)</b> frame has 24 channels of 8 bits plus 1 framing bit = 193 bits, sent 8000 times a second:"),
  eq(r"(24\times8 + 1)\times8000 = 1.544\ \mathrm{Mbps},\qquad \text{frame time} = \frac{1}{8000} = 125\ \mu\mathrm s"),
  p(r"Each channel is 64 kbps (DS-0). The <b>superframe</b> (D4) spans 12 frames whose framing bits form the pattern 100011011100; in frames 6 and 12 the LSB "
    r"of each channel is robbed for the A and B signalling bits. The <b>extended superframe</b> (ESF) spans 24 frames: 6 framing bits for sync, 6 for a CRC-6 "
    r"and 12 for a 4 kbps data link, with A, B, C, D signalling in frames 6, 12, 18, 24."),
  p(r"The European <b>E1</b> has 32 slots (30 voice, slot 0 framing, slot 16 signalling):"),
  eq(r"32\times8\times8000 = 2.048\ \mathrm{Mbps}")),
OF("m5_2", "One T1 (DS-1) frame"),
sec("4. The digital hierarchy",
  tbl(["Level", "Line rate", "Voice channels"], ["DS-0", "64 kbps", "1"], ["DS-1 (T1)", "1.544 Mbps", "24"], ["DS-1C", "3.152 Mbps", "48"],
      ["DS-2 (T2)", "6.312 Mbps", "96"], ["DS-3 (T3)", "44.736 Mbps", "672"], ["DS-4 (T4M)", "274.176 Mbps", "4032"]),
  p(r"Higher levels are slightly more than the sum of their inputs (4 × 1.544 = 6.176, not 6.312 Mbps) because each tributary has its own clock: the "
    r"multiplexer runs faster and inserts <b>stuff bits</b>, with control bits telling the demultiplexer where they are. Europe: E1 2.048 (30), E2 8.448 (120), "
    r"E3 34.368 (480), E4 139.264 Mbps (1920). <b>Statistical TDM</b> assigns slots only to channels with data.")),
OF("m5_4", "North American digital hierarchy"),
tip("Key ideas", "T1: 193 bits × 8000 = 1.544 Mbps; E1: 2.048 Mbps.", "AMI detects errors by bipolar violations; B8ZS inserts them on purpose.", r"NRZ/AMI need \(f_b/2\); RZ/Manchester need \(f_b\)."),
trap("Counting 192 bits per T1 frame (forgetting the framing bit).", "Thinking robbed-bit signalling uses every frame (only every 6th)."),
ex("custom TDM", r"12 channels of 8-bit samples at 8 kHz with 1 framing bit per frame.", [r"\text{line rate} &= (12\times8 + 1)\times8000 = 776\ \mathrm{kbps}"], r"776 kbps."),
ex("B8ZS", r"Data 1 00000000 1, with the preceding 1 sent as +.",
   [r"\text{8 zeros} &\to 0\,0\,0\,{+}\,{-}\,0\,{-}\,{+}\quad(\text{V} = +,\ \text{B} = -,\ \text{V} = -,\ \text{B} = +)", r"\text{line} &: +\ 000{+}{-}0{-}{+}\ -"],
   r"the final 1 is sent negative, alternating with the last pulse."),
ex("line-code bandwidth", r"1 Mbps of data.", [r"B_{AMI} &= \frac{f_b}2 = 500\ \mathrm{kHz},\qquad B_{Manchester} = f_b = 1\ \mathrm{MHz}"], r"500 kHz vs 1 MHz."),
)

# ─────────────────────────── M6 ───────────────────────────
L[6] = lesson(
GOALS("Define bit rate, baud and the minimum Nyquist bandwidth.", "Find ASK/OOK bandwidth and baud.", r"Find the FSK peak deviation, bandwidth and modulation index \(h\).",
      "Explain CP-FSK, MSK and GMSK and the FSK receivers."),
sec("1. Digital modulation basics",
  p(r"Digital modulation varies a carrier's amplitude, frequency, phase, or amplitude and phase with data. The carrier switches between \(M\) distinct "
    r"conditions, each standing for \(N\) bits:"),
  eq(r"M = 2^N,\qquad N = \log_2M"),
  p(r"The <b>bit rate</b> \(f_b\) counts bits per second; the <b>baud</b> counts symbols (signal changes) per second:"),
  eq(r"\text{baud} = \frac{f_b}{N}"),
  p(r"For ASK, PSK and QAM the minimum (Nyquist) bandwidth equals the baud. More bits per symbol lowers the baud and the bandwidth for a given bit "
    r"rate, but packs the conditions closer together, so the same noise causes more errors.")),
OF("m6_1", "The same data as ASK, FSK and BPSK"),
sec("2. Amplitude-shift keying",
  p(r"<b>ASK</b> or <b>OOK</b> (on-off keying) switches the carrier on for 1 and off for 0 — DSBFC AM with a binary signal at \(m = 1\): "
    r"\(v(t) = [1 + v_m(t)](A/2)\cos\omega_ct\) with \(v_m = \pm1\). Binary ASK has baud \(= f_b\) and"),
  eq(r"B = f_b"),
  p(r"It is simple but noise-sensitive; used in low-cost links and in fiber, where light is switched on and off.")),
OF("m6_2", "Power spectra: ASK keeps a carrier line; FSK has two lobes; BPSK has no carrier"),
sec("3. Frequency-shift keying",
  p(r"Binary <b>FSK</b> shifts between a <b>mark</b> frequency \(f_m\) (logic 1) and a <b>space</b> frequency \(f_s\) (logic 0) — FM with a two-level "
    r"signal, so it has a constant envelope. The rest (centre) frequency is midway between them, and the peak deviation is half the shift:"),
  eq(r"\Delta f = \frac{|f_m - f_s|}{2}"),
  p(r"Treating the worst-case input (alternating 1/0, a square wave at \(f_b/2\)) as FM gives a Carson-like bandwidth:"),
  eq(r"B = 2(\Delta f + f_b) = |f_m - f_s| + 2f_b"),
  p(r"The FSK modulation index compares the shift with the bit rate:"),
  eq(r"h = \frac{|f_m - f_s|}{f_b}"),
  p(r"Binary FSK has baud \(= f_b\). <b>Continuous-phase FSK</b> switches at zero crossings, so there are no phase jumps and less splatter. "
    r"<b>MSK</b> is CP-FSK with the smallest shift that keeps the two tones orthogonal:"),
  eq(r"h = 0.5,\qquad |f_m - f_s| = \frac{f_b}{2}"),
  p(r"Each bit then advances the phase by exactly ±90°, giving a compact spectrum and constant envelope. <b>GMSK</b> adds a Gaussian filter (GSM); "
    r"Bluetooth uses GFSK.")),
OF("m6_3", "FSK transmitter (VCO) and PLL demodulator"),
sec("4. FSK transmitters and receivers",
  p(r"The transmitter is usually a VCO driven by the binary signal (two switched oscillators would cause phase jumps). Receivers are <b>noncoherent</b> "
    r"(mark and space bandpass filters, envelope detectors, comparator), <b>coherent</b> (multiply by local mark and space carriers — slightly better, "
    r"but needs carrier recovery, so rarely used), or a <b>PLL</b> (most common): its VCO control voltage jumps between two values that reproduce the data."),
  tbl(["Property", "ASK/OOK", "FSK", "MSK/GMSK"], ["Envelope", "varies (on/off)", "constant", "constant"],
      ["Bandwidth (binary)", r"≈ \(f_b\)", r"\(2(\Delta f + f_b)\)", r"≈ 1.5\(f_b\) main lobe"], ["Noise immunity", "poor", "good", "good"],
      ["Typical use", "fiber, keyless remotes", "low-speed modems, paging, caller ID", "GSM, Bluetooth (GFSK)"])),
tip("Key ideas", r"baud \(= f_b/N\).", r"ASK: \(B = f_b\).", r"FSK: \(\Delta f = |f_m - f_s|/2\), \(B = 2(\Delta f + f_b)\), \(h = |f_m - f_s|/f_b\).", "MSK: h = 0.5."),
trap(r"Doubling \(\Delta f\) twice in the FSK bandwidth.", "Swapping mark (1) and space (0).", "Binary modulation: baud equals bit rate."),
ex("FSK", r"\(f_m = 49\) kHz, \(f_s = 51\) kHz, \(f_b = 2\) kbps.",
   [r"\Delta f &= \frac{|49 - 51|}{2} = 1\ \mathrm{kHz}", r"B &= 2(1 + 2) = 6\ \mathrm{kHz},\qquad h = \frac{2}{2} = 1,\qquad \text{baud} = 2000"], r"1 kHz, 6 kHz, h = 1."),
ex("Bell 202-type FSK", r"Mark 1200 Hz, space 2200 Hz, 1200 bps.",
   [r"f_{centre} &= 1700\ \mathrm{Hz},\qquad \Delta f = \frac{|1200 - 2200|}{2} = 500\ \mathrm{Hz}", r"B &= 2(500 + 1200) = 3.4\ \mathrm{kHz},\qquad h = \frac{1000}{1200} = 0.83"],
   r"3.4 kHz, h = 0.83."),
)

# ─────────────────────────── M7 ───────────────────────────
L[7] = lesson(
GOALS("Describe BPSK, QPSK, 8-PSK and 16-PSK: bits per symbol, phases, baud and minimum bandwidth.", "Read a constellation (Gray code) and the phase separation.",
      "Explain DBPSK/DPSK and offset QPSK.", "Know the balanced modulator / product detector roles."),
sec("1. Binary PSK",
  p(r"<b>BPSK</b> (phase-reversal keying) sends 1 and 0 as carrier phases 180° apart. It is made with a balanced ring modulator: the carrier goes to one "
    r"input and the data (±V) to the other, so the diodes pass the carrier at 0° or 180°. The output is the product of carrier and data — DSBSC, with no "
    r"carrier component. Baud \(= f_b\) and the minimum bandwidth is \(f_b\) (main lobe \(f_c \pm f_b/2\))."),
  p(r"The receiver recovers the carrier and multiplies it with the signal in a <b>product detector</b>:"),
  eq(r"\cos\omega_ct\cdot(\pm\cos\omega_ct) = \pm\tfrac12 \pm \tfrac12\cos2\omega_ct"),
  p(r"A lowpass filter removes the \(2\omega_c\) term, leaving +½ V for a 1 and −½ V for a 0.")),
OF("m7_2", "Balanced ring modulator"),
OF("m7_3", "Coherent BPSK receiver"),
sec("2. M-ary PSK",
  p(r"Grouping \(N\) bits per symbol gives \(M = 2^N\) phases on one circle:"),
  eq(r"N = \log_2M,\qquad \text{phase separation} = \frac{360^\circ}{M}"),
  p(r"Both the baud and the minimum bandwidth fall by \(N\):"),
  eq(r"\text{baud} = \frac{f_b}{N},\qquad B_{min} = \frac{f_b}{N}"),
  p(r"but the points crowd together, so noise causes errors more easily. Points are <b>Gray coded</b>: neighbours differ in one bit, so the usual error "
    r"(to an adjacent point) costs one bit, keeping BER close to the symbol error rate ÷ N."),
  tbl(["Scheme", "Bits/symbol", "Phases", "Separation", "Baud", "Min. bandwidth"],
      ["BPSK", "1", "2", "180°", r"\(f_b\)", r"\(f_b\)"], ["QPSK", "2 (dibits)", "4", "90°", r"\(f_b/2\)", r"\(f_b/2\)"],
      ["8-PSK", "3 (tribits)", "8", "45°", r"\(f_b/3\)", r"\(f_b/3\)"], ["16-PSK", "4 (quadbits)", "16", "22.5°", r"\(f_b/4\)", r"\(f_b/4\)"])),
OF("m7_1", "Constellations: QPSK, 8-PSK, 8-QAM and 16-QAM"),
sec("3. QPSK step by step",
  p(r"A bit splitter sends alternate bits to the I and Q channels, each at \(f_b/2\). The I bit modulates the carrier in one balanced modulator, the Q bit "
    r"modulates the carrier shifted 90° in another, and a summer adds them. Each I–Q pair gives one of four equal-amplitude phases:"),
  tbl(["Q", "I", "Output phase (Tomasi)"], ["0", "0", "−135°"], ["0", "1", "−45°"], ["1", "0", "+135°"], ["1", "1", "+45°"]),
  p(r"The fastest change in either channel is \(f_b/4\), so the bandwidth is \(f_b/2\): QPSK sends BPSK's bit rate in half the bandwidth with the same "
    r"bit-error performance. 8-PSK splits the bits into Q, I and C channels at \(f_b/3\); the C bit sets the I and Q magnitudes (1.307 or 0.541 V) so the "
    r"sum lands on one of 8 phases 45° apart, all about 1.41 V. 16-PSK uses quadbits and 16 phases 22.5° apart.")),
OF("m7_4", "QPSK modulator"),
OF("m7_5", "I and Q BPSK signals add to four-phase QPSK"),
sec("4. Differential and offset forms",
  p(r"<b>DBPSK</b> XNORs each input bit with the previous output bit, so data rides on the <i>change</i> of phase. The receiver multiplies each symbol by the "
    r"previous one — no recovered carrier needed — at a cost of about 3 dB in \(E_b/N_0\). <b>Offset QPSK</b> delays the Q bits by one bit time, so only one "
    r"channel changes at a time and the phase moves at most ±90°: the envelope never passes through zero, which suits nonlinear amplifiers.")),
tip("Key ideas", r"\(N = \log_2M\); baud \(= B_{min} = f_b/N\); separation \(= 360^\circ/M\).", "QPSK: same BER as BPSK, half the bandwidth.", "Gray coding: one bit per symbol error."),
trap(r"Using \(360^\circ/N\) for the phase separation.", "Expecting QPSK to need more Eb/N0 than BPSK."),
ex("QPSK", r"\(f_b = 10\) Mbps on a 70 MHz carrier.",
   [r"\text{baud} &= \frac{10}{2} = 5\ \mathrm{Mbaud},\qquad B_{min} = 5\ \mathrm{MHz}", r"\text{spectrum} &= 70 \pm 2.5\ \mathrm{MHz} = 67.5 \text{ to } 72.5\ \mathrm{MHz}"],
   r"5 Mbaud in 5 MHz."),
ex("8-PSK", r"\(f_b = 9600\) bps.", [r"\text{baud} &= \frac{9600}{3} = 3200,\qquad B = 3.2\ \mathrm{kHz},\qquad \text{separation} = \frac{360^\circ}{8} = 45^\circ"], r"3200 baud, 3.2 kHz, 45° apart."),
)

# ─────────────────────────── M8 ───────────────────────────
L[8] = lesson(
GOALS("Describe 8-QAM and 16-QAM (amplitudes, phases, baud, bandwidth).", "Compute bandwidth efficiency in bps/Hz and rank the schemes.",
      "Explain carrier recovery (squaring loop, Costas loop, remodulator) and clock recovery.", "Know where trellis-coded modulation is used."),
sec("1. Quadrature amplitude modulation",
  p(r"QAM varies both amplitude and phase, spreading the points over the plane instead of one circle. For the same \(M\) its points are farther apart "
    r"than M-PSK's, so it needs less \(E_b/N_0\)."),
  p(r"<b>8-QAM</b> is built like 8-PSK, except the C bit is not inverted for the Q channel: the result is the same four phases (±45°, ±135°) at two "
    r"amplitudes, 0.765 V and 1.848 V. <b>16-QAM</b> splits the input into I, I′, Q, Q′ at \(f_b/4\); each pair drives a 2-to-4-level converter "
    r"(±0.22 or ±0.821 V), giving a 4×4 grid with 3 amplitudes and 12 phases. Their bandwidths follow the bits per symbol:"),
  eq(r"\text{8-QAM: } B = \frac{f_b}{3},\qquad \text{16-QAM: } B = \frac{f_b}{4}"),
  tbl(["Q", "I", "C", "Amplitude", "Phase"], ["0", "0", "0", "0.765 V", "−135°"], ["0", "0", "1", "1.848 V", "−135°"], ["0", "1", "0", "0.765 V", "−45°"],
      ["0", "1", "1", "1.848 V", "−45°"], ["1", "0", "0", "0.765 V", "+135°"], ["1", "0", "1", "1.848 V", "+135°"], ["1", "1", "0", "0.765 V", "+45°"], ["1", "1", "1", "1.848 V", "+45°"]),
  p(r"Higher orders (64-, 256-, 1024-QAM) run cable modems, Wi-Fi and microwave radio.")),
OF("m8_1", "Constellations: QPSK, 8-PSK, 8-QAM and 16-QAM"),
sec("2. Bandwidth efficiency",
  p(r"Bandwidth efficiency is the bit rate per hertz:"),
  eq(r"\eta_B = \frac{f_b}{B}\ \ \mathrm{bps/Hz}"),
  p(r"At the Nyquist minimum it equals the bits per symbol, since"),
  eq(r"B = \frac{f_b}{N}"),
  tbl(["Modulation", "Encoding", "Bandwidth", "Baud", "Efficiency (bps/Hz)"],
      ["FSK", "single bit", r"≥ \(f_b\)", r"\(f_b\)", "≤ 1"], ["BPSK", "single bit", r"\(f_b\)", r"\(f_b\)", "1"], ["QPSK", "dibit", r"\(f_b/2\)", r"\(f_b/2\)", "2"],
      ["8-PSK / 8-QAM", "tribit", r"\(f_b/3\)", r"\(f_b/3\)", "3"], ["16-PSK / 16-QAM", "quadbit", r"\(f_b/4\)", r"\(f_b/4\)", "4"]),
  p(r"Real systems use raised-cosine filters with roll-off α, so the occupied bandwidth is \((1 + \alpha)\times\) baud and the efficiency drops to "
    r"\(N/(1 + \alpha)\): QPSK with α = 0.35 gives about 1.5 bps/Hz instead of 2.")),
OF("m8_2", "Ideal bandwidth efficiency of each scheme"),
sec("3. Carrier and clock recovery",
  p(r"<b>Squaring loop</b>: squaring BPSK removes the modulation, since"),
  eq(r"(\pm\cos\omega_ct)^2 = \tfrac12 + \tfrac12\cos2\omega_ct"),
  p(r"for either data value. A bandpass filter picks out \(2f_c\), a PLL cleans it, and ÷2 gives the carrier (a fourth-power loop does the same for QPSK). "
    r"The <b>Costas loop</b> feeds two product detectors, driven by the VCO and the VCO shifted 90°; the product of their filtered outputs is proportional "
    r"to the phase error and steers the VCO, and when locked the I arm is the demodulated data. The <b>remodulator</b> remodulates the detected data onto "
    r"the delayed input to make a clean carrier. All of these have a phase ambiguity (180° for BPSK, 90° for QPSK) — one reason differential encoding is added."),
  p(r"Bit timing is recovered from transitions in the data, which scrambling and zero substitution guarantee. <b>Trellis-coded modulation</b> "
    r"(Ungerboeck, 1982) doubles the constellation and adds one convolutional-code bit, so only certain sequences are allowed; Viterbi decoding gives 3–6 dB "
    r"of coding gain with no extra bandwidth (V.32/V.34 modems).")),
OF("m8_3", "Squaring loop for BPSK"),
OF("m8_4", "Costas loop"),
tip("Key ideas", r"\(\eta_B = f_b/B\) = bits per symbol at Nyquist.", "8-PSK and 8-QAM have the same bandwidth; QAM has better noise immunity.", "Squaring loop: 2fc first, then ÷2."),
trap("Assuming more bits per symbol is free — it costs Eb/N0.", "Using the ideal efficiency when a roll-off is given."),
ex("16-QAM", r"\(f_b = 20\) Mbps.", [r"\text{baud} &= \frac{20}{4} = 5\ \mathrm{Mbaud},\qquad B_{min} = 5\ \mathrm{MHz},\qquad \eta_B = \frac{20}{5} = 4\ \mathrm{bps/Hz}"], r"5 MHz, 4 bps/Hz."),
ex("cable modem", r"A 6 MHz cable channel carries 256-QAM at 5.36 Mbaud.",
   [r"f_b &= 5.36\times8 = 42.9\ \mathrm{Mbps},\qquad \eta_B = \frac{42.9}{6} \approx 7.1\ \mathrm{bps/Hz}"], r"42.9 Mbps; 7.1 bps/Hz (below 8 because of filter roll-off)."),
)

# ─────────────────────────── M9 ───────────────────────────
L[9] = lesson(
GOALS(r"Convert between C/N and \(E_b/N_0\) (ratio and dB).", r"Compute \(E_b\) and \(N_0\) from carrier power, bit rate, bandwidth and temperature.",
      "Distinguish P(e) (expected) from BER (measured) and find the number of errors.", r"Rank modulation schemes by required \(E_b/N_0\)."),
sec("1. Energy per bit and noise density",
  p(r"C/N alone cannot compare systems: a wideband receiver lets in more noise, and a high bit rate spreads the carrier's energy over more bits. Divide "
    r"out both effects. The energy in one bit and the noise power per hertz are"),
  eq(r"E_b = CT_b = \frac{C}{f_b},\qquad N_0 = \frac NB = KT,\qquad K = 1.38\times10^{-23}\ \mathrm{J/K}"),
  p(r"Their ratio is"),
  eq(r"\frac{E_b}{N_0} = \frac{C/f_b}{N/B} = \frac CN\cdot\frac{B}{f_b},\qquad \frac{E_b}{N_0}(\mathrm{dB}) = \frac CN(\mathrm{dB}) + 10\log\frac{B}{f_b}"),
  p(r"When \(B = f_b\) (BPSK, Nyquist filtering) \(E_b/N_0 = C/N\); for QPSK (\(B = f_b/2\)) it is 3 dB below C/N, for 16-QAM 6 dB below — higher-order schemes "
    r"need a much higher C/N. In dB, \(E_b(\mathrm{dBJ}) = C(\mathrm{dBW}) - 10\log f_b\) and"),
  eq(r"N_0(\mathrm{dBW/Hz}) = 10\log K + 10\log T = -228.6 + 10\log T"),
  p(r"At 290 K, \(N_0 = -204\) dBW/Hz = −174 dBm/Hz. The receiver's equivalent noise temperature is added to the antenna temperature to get the system temperature.")),
sec("2. Probability of error and BER",
  p(r"<b>P(e)</b> is the theoretical prediction; <b>BER</b> is what a tester measures by sending a known pseudorandom pattern and counting mismatches. "
    r"To measure \(10^{-9}\) reliably you must send well over \(10^9\) bits. The expected number of errors is"),
  eq(r"\text{errors} = BER\times\text{bit rate}\times\text{time}"),
  p(r"For coherent BPSK, \(P(e) = \tfrac12\operatorname{erfc}\sqrt{E_b/N_0}\); in practice use reference values:"),
  tbl([r"Scheme", r"\(E_b/N_0\) for \(P(e) = 10^{-6}\)"], ["BPSK, QPSK (coherent)", "10.5 dB"], ["DBPSK", "11.2 dB"], ["Coherent FSK", "13.5 dB"],
      ["8-PSK", "14 dB"], ["Noncoherent FSK", "14.2 dB"], ["16-QAM", "14.5 dB"], ["16-PSK", "18.5 dB"]),
  p(r"Three patterns: coherent beats noncoherent; for the same M, QAM beats PSK; each step up in M costs \(E_b/N_0\) — except BPSK → QPSK, which only halves "
    r"the bandwidth. Error performance depends on the distance between points relative to the noise.")),
OF("m9_1", "Bit error probability against Eb/N0"),
sec("3. Intersymbol interference and the eye diagram",
  p(r"Filtering a pulse to limit bandwidth spreads it in time, so each symbol's tail overlaps the next — <b>intersymbol interference</b>. Nyquist showed ISI "
    r"is zero at the sampling instants if the overall response is a <b>raised cosine</b>. Overlaying many symbol periods gives the <b>eye diagram</b>: the "
    r"vertical opening is the noise margin, the horizontal opening the timing margin; a wide-open eye means a low BER.")),
OF("m9_2", "Raised-cosine pulses and spectra"),
OF("m9_3", "Eye diagrams: open (low noise) and closing (noise and ISI)"),
tip("Key ideas", r"\(E_b = C/f_b\); \(N_0 = KT\).", r"\(E_b/N_0 = (C/N)(B/f_b)\).", "BPSK/QPSK need about 10.5 dB for 10⁻⁶.", "P(e) is calculated; BER is measured."),
trap(r"Using \(f_b/B\) instead of \(B/f_b\).", r"Using total noise \(N\) in place of \(N_0\)."),
ex("Eb/N0 from C/N", r"C/N = 12 dB, \(B = 20\) MHz, \(f_b = 40\) Mbps.", [r"\frac{E_b}{N_0} &= 12 + 10\log\frac{20}{40} = 12 - 3 = 9\ \mathrm{dB}"], r"9 dB."),
ex("full link", r"\(C = 10^{-12}\) W, \(f_b = 60\) kbps, \(N = 1.2\times10^{-14}\) W in \(B = 120\) kHz.",
   [r"E_b &= \frac{10^{-12}}{60\,000} = 1.67\times10^{-17}\ \mathrm J,\qquad N_0 = \frac{1.2\times10^{-14}}{120\,000} = 10^{-19}\ \mathrm{W/Hz}",
    r"\frac{E_b}{N_0} &= 167 = 22.2\ \mathrm{dB}", r"\text{check: } &\frac CN = 83.3 = 19.2\ \mathrm{dB},\quad \frac{B}{f_b} = 2 = 3\ \mathrm{dB},\quad 19.2 + 3 = 22.2\ \mathrm{dB}"],
   r"22.2 dB."),
ex("energy per bit", r"\(C = 10^{-12}\) W at 50 Mbps.", [r"E_b &= \frac{10^{-12}}{5\times10^7} = 2\times10^{-20}\ \mathrm J = -197\ \mathrm{dBJ}"], r"\(2\times10^{-20}\) J."),
)

# ─────────────────────────── M10 ───────────────────────────
L[10] = lesson(
GOALS("Compute parity (VRC/LRC), checksum and a CRC block check sequence.", "Find the Hamming bits needed and the detect/correct ability from Hamming distance.",
      "Distinguish ARQ and FEC.", "Compute DSSS processing gain, PN sequence length and jamming margin; compare DSSS and FHSS."),
sec("1. Error detection",
  p(r"<b>Parity (VRC)</b> adds one bit per character so the number of 1s is even (or odd); it catches any odd number of errors but misses two in one "
    r"character. <b>LRC</b> adds a parity character down each bit column of a block; VRC and LRC together locate — and so correct — a single error. A "
    r"<b>checksum</b> sends the (usually ones'-complement) sum of the data with the block."),
  p(r"A <b>cyclic redundancy check</b> divides the message, shifted left by the degree of the generator \(P(x)\), by \(P(x)\) in mod-2 arithmetic (XOR, no "
    r"carries); the remainder is the <b>block check sequence</b>:"),
  eq(r"\text{BCS bits} = \deg P(x)"),
  ol(r"Write \(P(x)\) in binary (\(x^3 + x + 1 = 1011\)); its degree \(r\) is the number of check bits.", r"Append \(r\) zeros to the message.",
     "Divide by XOR, bringing bits down as in long division.", r"The \(r\)-bit remainder replaces the zeros; the receiver's remainder is zero if no error is detected."),
  p(r"Common generators: CRC-16 \(x^{16} + x^{15} + x^2 + 1\), CRC-CCITT \(x^{16} + x^{12} + x^5 + 1\) (HDLC, X.25), CRC-32 (Ethernet). CRC-16 detects every burst of 16 bits or fewer.")),
OF("m10_2", "CRC generator as a shift register with XOR feedback"),
sec("2. Error correction",
  p(r"<b>ARQ</b> detects errors and asks for a resend (stop-and-wait, go-back-N, selective repeat). <b>FEC</b> adds enough redundancy for the receiver to "
    r"correct errors itself, with no return channel. A <b>Hamming code</b> needs \(n\) check bits for \(m\) data bits such that"),
  eq(r"2^n \ge m + n + 1"),
  p(r"The check bits sit at positions 1, 2, 4, 8, …; each covers the positions whose binary number contains its power of 2 (P1: 1, 3, 5, 7…; P2: 2, 3, 6, 7…; "
    r"P4: 4–7, 12–15…). The receiver recomputes them; the failed checks spell the position of a single bad bit (the syndrome). In general a code with "
    r"minimum Hamming distance \(d\) can"),
  eq(r"\text{detect } d - 1,\qquad \text{correct } \left\lfloor\frac{d - 1}{2}\right\rfloor\ \text{errors},\qquad \text{code rate} = \frac kn"),
  tbl(["", "ARQ", "FEC"], ["Redundancy", "small (detection only)", "large (correction)"], ["Return channel", "required", "not needed"],
      ["Delay", "retransmissions when errors occur", "fixed decoding delay"], ["Best for", "terrestrial links, LANs, TCP", "satellite, deep space, broadcast, CD/DVD"],
      ["Variants", "stop-and-wait, go-back-N, selective repeat", "Hamming, Reed–Solomon, convolutional/Viterbi, turbo, LDPC"])),
OF("m10_3", "Hamming (7,4): which positions each check bit covers"),
sec("3. Spread spectrum",
  p(r"Spread spectrum spreads the signal over a band far wider than the data needs, using a <b>pseudonoise</b> (PN) code. It resists jamming and "
    r"interference, is hard to intercept, and lets users share a band by code (CDMA)."),
  p(r"<b>Direct sequence</b> multiplies each bit by many fast PN chips. The receiver multiplies again by the same synchronized code: the wanted signal "
    r"collapses to its narrow band while a narrowband interferer is spread out. The improvement is the <b>processing gain</b>:"),
  eq(r"G_p = \frac{f_c}{f_b} = \frac{BW_{ss}}{BW_{data}},\qquad G_p(\mathrm{dB}) = 10\log G_p"),
  p(r"A maximal-length PN sequence from an \(n\)-stage shift register repeats every"),
  eq(r"2^n - 1\ \text{chips}"),
  p(r"and how much interference the link can tolerate is the <b>jamming margin</b>, the processing gain less the system losses and the S/N needed at the output:"),
  eq(r"M_j = G_p - \left(L + S/N_{out}\right)"),
  p(r"<b>Frequency hopping</b> moves the carrier among many channels chosen by the PN code; an interferer on one channel spoils only that hop, which "
    r"coding repairs. Fast hopping: several hops per bit; slow: several bits per hop. Bluetooth hops 1600 times a second over 79 channels."),
  tbl(["", "DSSS", "FHSS"], ["Spreading", "PN chips multiply the data", "PN code picks the carrier frequency"], ["Processing gain", "chip rate / bit rate", "number of hop channels"],
      ["Synchronization", "chip-level, demanding", "hop-level, easier"], ["Examples", "CDMA (IS-95), GPS, 802.11b", "Bluetooth, military radios"])),
OF("m10_1", "Direct sequence: each bit is multiplied by several PN chips"),
OF("m10_4", "DSSS transmitter and receiver"),
OF("m10_5", "Frequency hopping"),
OF("m10_6", "Maximal-length PN generator: period 2⁴ − 1 = 15"),
tip("Key ideas", r"Hamming: \(2^n \ge m + n + 1\).", r"Distance \(d\): detect \(d - 1\), correct \(\lfloor(d-1)/2\rfloor\).", r"BCS bits = degree of \(P(x)\).",
    r"\(G_p = f_c/f_b\); PN length \(2^n - 1\); \(M_j = G_p - (L + S/N)\)."),
trap(r"Leaving \(n\) out of \(m + n + 1\).", "CRC remainder length = generator degree (one less than its number of bits).", "Processing gain is a power ratio: 10 log."),
ex("VRC and LRC", r"“T” 1010100 and “O” 1001111 with even parity.",
   [r"\text{T: 3 ones} &\Rightarrow P = 1 \to 1\,1010100,\qquad \text{O: 5 ones} \Rightarrow P = 1 \to 1\,1001111", r"\text{LRC} &= 1\,1010100 \oplus 1\,1001111 = 0\,0011011"],
   r"LRC character 00011011."),
ex("CRC", r"Message 1101, generator 1011 (\(r = 3\)).",
   [r"1101000 &\div 1011:\ 1101 \oplus 1011 = 0110 \to 1100 \oplus 1011 = 0111 \to 1110 \oplus 1011 = 0101 \to 1010 \oplus 1011 = 0001", r"\text{BCS} &= 001"],
   r"transmit 1101001."),
ex("Hamming", r"How many check bits for 12 data bits? Then code 1011 as Hamming (7,4).",
   [r"n = 4: &\ 16 \ge 17?\ \text{no};\qquad n = 5: 32 \ge 18\ \text{yes}",
    r"P_1 &= D_3 \oplus D_5 \oplus D_7 = 0,\quad P_2 = D_3 \oplus D_6 \oplus D_7 = 1,\quad P_4 = D_5 \oplus D_6 \oplus D_7 = 0"],
   r"5 check bits (17-bit code); 1011 → 0110011. If bit 6 flips, P2 and P4 fail: syndrome 110 = 6."),
ex("processing gain", r"Data 10 kbps, chips 10 Mcps; 2 dB losses and 10 dB required S/N.",
   [r"G_p &= \frac{10^7}{10^4} = 1000 = 30\ \mathrm{dB}", r"M_j &= 30 - (2 + 10) = 18\ \mathrm{dB}"], r"18 dB jamming margin."),
)

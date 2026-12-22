// Formula sheet for Communications 2 (ECEN 206): module number → [name, LaTeX].
// Built from the "Formulas to know" boxes in each module's lesson, one formula per card.
(window.FORMULAS = window.FORMULAS || {})["comm2"] = {
  1: [
    ["Information content", String.raw`I = \log_2\frac1P\ \ \text{bits}`],
    ["Entropy and information rate", String.raw`H = \sum P\log_2\frac1P,\qquad R = rH`],
    ["Nyquist capacity (noiseless)", String.raw`C = 2B\log_2M`],
    ["Shannon capacity", String.raw`C = B\log_2\!\left(1 + \frac SN\right) = 3.32\,B\log_{10}\!\left(1 + \frac SN\right)`],
    ["Average code length", String.raw`\bar L = \sum P_i\,l_i`],
    ["Code efficiency", String.raw`\eta = \frac{H}{\bar L}`]
  ],
  2: [
    ["Nyquist sampling rate", String.raw`f_{s(min)} = 2f_{a(max)},\qquad T_s = \frac{1}{f_s}`],
    ["Alias frequency", String.raw`f_{alias} = \left|f_s - f_{in}\right|`],
    ["Spectral images", String.raw`nf_s \pm f_a`],
    ["Minimum PAM bandwidth", String.raw`B \approx \frac{f_s}{2}`]
  ],
  3: [
    ["Quantization levels and step", String.raw`\text{levels} = 2^n,\qquad q = \frac{V_{max}}{2^n - 1}`],
    ["Quantization error", String.raw`Q_e = \frac q2`],
    ["Dynamic range", String.raw`DR = 2^n - 1,\qquad DR_{dB} = 20\log DR \approx 6.02n`],
    ["Signal-to-quantization ratio", String.raw`SQR_{dB} = 1.76 + 6.02n\ \ (\text{full-scale sine}),\qquad SQR = 10.8 + 20\log\frac vq`],
    ["Line speed", String.raw`\text{line speed} = f_s\times n`],
    ["Coding efficiency", String.raw`\frac{n_{min}}{n}\times100\%`]
  ],
  4: [
    ["μ-law compander", String.raw`V_{out} = V_{max}\,\frac{\ln\left(1 + \mu V_{in}/V_{max}\right)}{\ln(1 + \mu)}`],
    ["A-law compander", String.raw`V_{out} = V_{max}\,\frac{A\,V_{in}/V_{max}}{1 + \ln A}\quad\left(\frac{V_{in}}{V_{max}} \le \frac1A\right)`],
    ["No slope overload (DM)", String.raw`\Delta\cdot f_s \ge 2\pi f_aA`],
    ["Delta modulation bit rate", String.raw`\text{bit rate} = f_s`]
  ],
  5: [
    ["T1 line rate", String.raw`(24\times8 + 1)\times8000 = 1.544\ \mathrm{Mbps}`],
    ["Frame time", String.raw`\frac{1}{8000} = 125\ \mu\mathrm s`],
    ["General TDM", String.raw`\text{line rate} = \left(N\cdot n + \text{framing bits}\right)\times f_s`],
    ["E1 line rate", String.raw`32\times8\times8000 = 2.048\ \mathrm{Mbps}`]
  ],
  6: [
    ["Baud", String.raw`\text{baud} = \frac{f_b}{N}`],
    ["ASK bandwidth", String.raw`B = f_b`],
    ["FSK deviation and bandwidth", String.raw`\Delta f = \frac{|f_m - f_s|}{2},\qquad B = 2(\Delta f + f_b)`],
    ["FSK modulation index", String.raw`h = \frac{|f_m - f_s|}{f_b}`],
    ["MSK", String.raw`h = 0.5,\qquad |f_m - f_s| = \frac{f_b}{2}`]
  ],
  7: [
    ["Bits per symbol", String.raw`N = \log_2M`],
    ["Baud and minimum bandwidth", String.raw`\text{baud} = \frac{f_b}{N},\qquad B_{min} = \frac{f_b}{N}`],
    ["Phase separation", String.raw`\frac{360^\circ}{M}`]
  ],
  8: [
    ["Bandwidth efficiency", String.raw`\eta_B = \frac{f_b}{B}`],
    ["QAM bandwidth", String.raw`\text{8-QAM: } B = \frac{f_b}{3},\qquad \text{16-QAM: } B = \frac{f_b}{4}`],
    ["Required bandwidth", String.raw`B = \frac{f_b}{N}`]
  ],
  9: [
    ["Energy per bit", String.raw`E_b = \frac{C}{f_b}`],
    ["Noise density", String.raw`N_0 = \frac NB = KT,\qquad K = 1.38\times10^{-23}\ \mathrm{J/K}`],
    ["Eb/N0", String.raw`\frac{E_b}{N_0} = \frac CN\cdot\frac{B}{f_b},\qquad \frac{E_b}{N_0}(\mathrm{dB}) = \frac CN(\mathrm{dB}) + 10\log\frac{B}{f_b}`],
    ["Number of errors", String.raw`\text{errors} = BER\times\text{bit rate}\times\text{time}`]
  ],
  10: [
    ["Hamming bits", String.raw`2^n \ge m + n + 1`],
    ["Detect / correct with distance d", String.raw`\text{detect } d - 1,\qquad \text{correct } \left\lfloor\frac{d - 1}{2}\right\rfloor`],
    ["CRC and code rate", String.raw`\text{BCS bits} = \deg P(x),\qquad \text{code rate} = \frac kn`],
    ["Processing gain", String.raw`G_p = \frac{f_c}{f_b},\qquad G_p(\mathrm{dB}) = 10\log G_p`],
    ["PN sequence length", String.raw`2^n - 1`],
    ["Jamming margin", String.raw`M_j = G_p - \left(L + S/N_{out}\right)`]
  ]
};

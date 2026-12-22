// Formula sheet for Communications 1 (ECEN 202): module number → [name, LaTeX].
// Built from the "Formulas to know" boxes in each module's lesson, one formula per card.
(window.FORMULAS = window.FORMULAS || {})["comm1"] = {
  1: [
    ["Free-space path loss", String.raw`L_p = 32.4 + 20\log f_{MHz} + 20\log d_{km}\ \ \mathrm{dB}`],
    ["Radio horizon", String.raw`d \approx 4.12\left(\sqrt{h_t} + \sqrt{h_r}\right)\ \mathrm{km}\quad(h\ \text{in m})`],
    ["Inverse-square law", String.raw`\text{power density} \propto \frac{1}{R^2}\quad(\text{double } R \to -6\ \mathrm{dB})`],
    ["Bandwidth", String.raw`BW = f_{USF} - f_{LSF}`],
    ["Sine wave", String.raw`v = V_p\sin(2\pi ft + \theta) = V_p\sin(\omega t + \theta)`],
    ["Frequency and period", String.raw`\omega = 2\pi f,\qquad T = \frac1f,\qquad 360^\circ = 2\pi\ \mathrm{rad}`],
    ["Rms and peak-to-peak", String.raw`V_{rms} = 0.707\,V_p,\qquad V_{p\text{-}p} = 2V_p`],
    ["Wavelength", String.raw`\lambda = \frac cf,\qquad c = 3\times10^8\ \mathrm{m/s}`],
    ["What is varied", String.raw`V_p \to \text{AM / ASK},\quad f \to \text{FM / FSK},\quad \theta \to \text{PM / PSK}`]
  ],
  2: [
    ["Gains", String.raw`A_v = \frac{V_{out}}{V_{in}},\quad A_i = \frac{I_{out}}{I_{in}},\quad A_p = \frac{P_{out}}{P_{in}} = A_vA_i`],
    ["Cascade (ratios)", String.raw`A_T = A_1\times A_2\times A_3\times\cdots`],
    ["Voltage divider (loss)", String.raw`A = \frac{R_2}{R_1 + R_2} < 1`],
    ["Power gain in dB", String.raw`A_p(\mathrm{dB}) = 10\log\frac{P_{out}}{P_{in}}`],
    ["Voltage / current gain in dB", String.raw`A_v(\mathrm{dB}) = 20\log\frac{V_{out}}{V_{in}},\qquad A_i(\mathrm{dB}) = 20\log\frac{I_{out}}{I_{in}}\quad(\text{equal } R)`],
    ["Cascade (dB)", String.raw`A_T(\mathrm{dB}) = A_1 + A_2 + A_3 + \cdots`],
    ["dB back to ratios", String.raw`\frac{P_{out}}{P_{in}} = 10^{\,\mathrm{dB}/10},\qquad \frac{V_{out}}{V_{in}} = 10^{\,\mathrm{dB}/20}`],
    ["dBm and dBW", String.raw`P(\mathrm{dBm}) = 10\log\frac{P}{1\ \mathrm{mW}},\quad P(\mathrm{dBW}) = 10\log\frac{P}{1\ \mathrm W},\quad \mathrm{dBW} = \mathrm{dBm} - 30`],
    ["dBm back to watts", String.raw`P = (1\ \mathrm{mW})\,10^{\,\mathrm{dBm}/10}`],
    ["Signal through a chain", String.raw`P_{out}(\mathrm{dBm}) = P_{in}(\mathrm{dBm}) + \sum A(\mathrm{dB})`],
    ["Adding powers in dBm", String.raw`P_T(\mathrm{dBm}) = 10\log\left(10^{P_1/10} + 10^{P_2/10} + \cdots\right)`]
  ],
  3: [
    ["Hartley's law", String.raw`I \propto B\times t`],
    ["Harmonic distortion", String.raw`\%\,n\text{th harmonic} = \frac{V_n}{V_1}\times100`],
    ["Total harmonic distortion", String.raw`\%THD = \frac{V_{higher}}{V_{fund}}\times100 = \frac{\sqrt{V_2^2 + V_3^2 + \cdots}}{V_1}\times100`],
    ["Intermodulation (cross products)", String.raw`f = mf_1 \pm nf_2\quad(m, n \text{ positive integers})`],
    ["Thermal noise power", String.raw`P_n = kTB,\qquad k = 1.38\times10^{-23}\ \mathrm{J/K},\quad T = {}^\circ\mathrm C + 273`],
    ["Thermal noise voltage / current", String.raw`V_n = \sqrt{4kTBR},\qquad I_n = \sqrt{4kTBG}`],
    ["Noise density", String.raw`N_0 = kT\ \ (\mathrm{W/Hz})`],
    ["Noise power in dBm", String.raw`P_n(\mathrm{dBm}) = 10\log\frac{kTB}{0.001} = -174 + 10\log B\ \ (290\ \mathrm K)`],
    ["RC noise bandwidth", String.raw`B_n = \frac{1}{4RC} = \frac{\pi}{2}f_c,\qquad V_n = \sqrt{\frac{kT}{C}}`],
    ["Shot noise", String.raw`i_n = \sqrt{2qIB},\qquad q = 1.6\times10^{-19}\ \mathrm C`],
    ["Resistors in series / parallel", String.raw`V_n = \sqrt{4kTBR_t},\quad R_t = R_1 + R_2,\quad \frac1{R_t} = \frac1{R_1} + \frac1{R_2}`],
    ["Different temperatures (series)", String.raw`V_n = \sqrt{4kB\left(R_1T_1 + R_2T_2\right)}`],
    ["Equivalent input noise resistance", String.raw`R_{eq} = R_1 + \frac{R_2}{A_1^2} + \frac{R_3}{A_1^2A_2^2}`]
  ],
  4: [
    ["Signal-to-noise ratio", String.raw`\frac SN = \frac{P_s}{P_n},\qquad \frac SN(\mathrm{dB}) = 10\log\frac{P_s}{P_n} = 20\log\frac{V_s}{V_n}`],
    ["Noise factor and figure", String.raw`F = \frac{(S/N)_{in}}{(S/N)_{out}} \ge 1,\qquad NF = 10\log F`],
    ["Noise figure from dB", String.raw`NF(\mathrm{dB}) = (S/N)_{in}(\mathrm{dB}) - (S/N)_{out}(\mathrm{dB})`],
    ["Friis formula", String.raw`F_T = F_1 + \frac{F_2 - 1}{A_1} + \frac{F_3 - 1}{A_1A_2} + \cdots\quad(\text{ratios})`],
    ["Equivalent noise temperature", String.raw`T_e = T(F - 1),\qquad F = 1 + \frac{T_e}{T},\qquad T = 290\ \mathrm K`],
    ["Shannon capacity", String.raw`I = B\log_2\!\left(1 + \frac SN\right),\qquad \log_2x = 3.32\log_{10}x`]
  ],
  5: [
    ["Side frequencies", String.raw`f_{usf} = f_c + f_m,\qquad f_{lsf} = f_c - f_m`],
    ["AM bandwidth", String.raw`B = 2f_{m(max)}`],
    ["Modulation index", String.raw`m = \frac{E_m}{E_c} = \frac{V_{max} - V_{min}}{V_{max} + V_{min}},\qquad M = m\times100\%`],
    ["Carrier and modulating amplitudes", String.raw`E_c = \tfrac12\left(V_{max} + V_{min}\right),\qquad E_m = \tfrac12\left(V_{max} - V_{min}\right)`],
    ["Envelope extremes", String.raw`V_{max} = E_c(1 + m),\qquad V_{min} = E_c(1 - m)`],
    ["Side-frequency amplitude", String.raw`E_{usf} = E_{lsf} = \frac{mE_c}{2} = \tfrac14\left(V_{max} - V_{min}\right)`],
    ["AM wave", String.raw`v_{am} = E_c\left[1 + m\sin\omega_mt\right]\sin\omega_ct`],
    ["AM wave, expanded", String.raw`v_{am} = E_c\sin\omega_ct - \frac{mE_c}{2}\cos(\omega_c + \omega_m)t + \frac{mE_c}{2}\cos(\omega_c - \omega_m)t`]
  ],
  6: [
    ["Carrier power", String.raw`P_c = \frac{E_c^2}{2R}`],
    ["Sideband power", String.raw`P_{usb} = P_{lsb} = \frac{m^2P_c}{4},\qquad P_{sbt} = \frac{m^2P_c}{2}`],
    ["Total power and current", String.raw`P_t = P_c\left(1 + \frac{m^2}{2}\right),\qquad I_t = I_c\sqrt{1 + \frac{m^2}{2}}`],
    ["Index from power or current", String.raw`m = \sqrt{2\left(\frac{P_t}{P_c} - 1\right)} = \sqrt{2\left[\left(\frac{I_t}{I_c}\right)^2 - 1\right]}`],
    ["Percent power in sidebands", String.raw`\frac{m^2}{2 + m^2}\times100`],
    ["Carrier from total", String.raw`P_c = \frac{P_t}{1 + m^2/2},\qquad I_c = \frac{I_t}{\sqrt{1 + m^2/2}}`],
    ["Emitter modulator gain", String.raw`A_q = \frac{R_C}{r_e'},\quad r_e' = \frac{25\ \mathrm{mV}}{I_E},\quad A_v = A_q\left[1 + m\sin(2\pi f_mt)\right]`],
    ["Modulator gain limits", String.raw`A_{max} = A_q(1 + m),\qquad A_{min} = A_q(1 - m),\qquad V_{out} = A_vV_c`]
  ],
  7: [
    ["DSB and SSB bandwidth", String.raw`B_{DSB} = 2f_{m(max)},\qquad B_{SSB} = f_{m(max)}`],
    ["SSB noise improvement", String.raw`10\log\frac{B_{DSB}}{B_{SSB}}`],
    ["Peak envelope power", String.raw`PEP = \frac{V_p^2}{2R}`],
    ["Power saving", String.raw`\text{saving} = \frac{P_{t(DSBFC)} - P_{t(SSB)}}{P_{t(DSBFC)}}\times100\%`],
    ["Product (balanced) modulator", String.raw`(\sin\omega_mt)(\sin\omega_ct) = \tfrac12\cos(\omega_c - \omega_m)t - \tfrac12\cos(\omega_c + \omega_m)t`]
  ],
  8: [
    ["Total modulation index", String.raw`m_t = \sqrt{m_1^2 + m_2^2 + m_3^2 + \cdots} \le 1`],
    ["Total power and current", String.raw`P_t = P_c\left(1 + \frac{m_t^2}{2}\right),\qquad I_t = I_c\sqrt{1 + \frac{m_t^2}{2}}`],
    ["Total sideband power", String.raw`P_{sbt} = \frac{m_t^2P_c}{2} = \frac{m_1^2P_c}{2} + \frac{m_2^2P_c}{2} + \cdots`],
    ["Index from current or power", String.raw`m_t = \sqrt{2\left[\left(\frac{I_t}{I_c}\right)^2 - 1\right]} = \sqrt{2\left(\frac{P_t}{P_c} - 1\right)}`],
    ["Trapezoid pattern", String.raw`m = \frac{L_1 - L_2}{L_1 + L_2},\qquad L_1 = 2V_{max},\ L_2 = 2V_{min}`]
  ],
  9: [
    ["FM wave", String.raw`m(t) = V_c\cos\!\left[\omega_ct + \frac{\Delta f}{f_m}\sin\omega_mt\right]`],
    ["PM wave", String.raw`m(t) = V_c\cos\!\left[\omega_ct + KV_m\cos\omega_mt\right]`],
    ["Deviation and carrier swing", String.raw`f_{inst} = f_c \pm \Delta f,\qquad \text{swing} = 2\Delta f,\qquad m = \frac{\Delta f}{f_m}`],
    ["Percent modulation", String.raw`\%\,\mathrm{mod} = \frac{\Delta f_{actual}}{\Delta f_{max}}\times100`],
    ["Deviation ratio", String.raw`DR = \frac{\Delta f_{max}}{f_{m(max)}}`],
    ["Bessel sidebands", String.raw`V_n = J_n(m)\,V_c\ \text{at}\ f_c \pm nf_m,\qquad \text{significant if } |J_n| \ge 0.01`],
    ["Bandwidth", String.raw`B = 2nf_m\ \ \text{(Bessel)},\qquad B = 2(\Delta f + f_m)\ \ \text{(Carson)}`],
    ["Bandwidth limits", String.raw`m < 1:\ B \approx 2f_m,\qquad m > 10:\ B \approx 2\Delta f`],
    ["FM power", String.raw`P_t = \frac{V_c^2}{2R} = P_0 + 2\left(P_1 + P_2 + \cdots + P_n\right),\qquad P_n = \frac{V_n^2}{2R}`],
    ["Noise in FM", String.raw`\Delta\theta = \frac{V_n}{V_c}\ \mathrm{rad},\qquad \Delta f = \frac{V_n}{V_c}f_n,\qquad \frac SN = \frac{\Delta f_{signal}}{\Delta f_{noise}}`]
  ],
  10: [
    ["Frequency multiplier", String.raw`f_c' = Nf_c,\qquad \Delta f' = N\Delta f,\qquad m' = Nm`],
    ["Mixer", String.raw`f_c' = f_c \pm f_{lo}\quad(\Delta f \text{ unchanged})`],
    ["Crosby transmitter", String.raw`f_c = Nf_t,\qquad \Delta f_{mod} = \frac{\Delta f_{ant}}{N}`],
    ["Indirect (phase) FM", String.raw`m = \theta = \arctan\frac{V_m}{V_c} \approx \frac{V_m}{V_c},\qquad \Delta f = mf_m`],
    ["Tuned circuit", String.raw`f_r = \frac{1}{2\pi\sqrt{LC}},\qquad Q = \frac{X_L}{R} = \frac{f_r}{BW}`],
    ["Image frequency", String.raw`f_o = f_s + f_{IF},\qquad f_i = f_s + 2f_{IF}\quad(\text{high-side LO})`],
    ["Image rejection", String.raw`IFRR = \sqrt{1 + Q^2\rho^2},\qquad \rho = \frac{f_i}{f_s} - \frac{f_s}{f_i}`],
    ["Diagonal clipping limit", String.raw`f_{m(max)} = \frac{\sqrt{1/m^2 - 1}}{2\pi RC}`],
    ["Receiver figures", String.raw`SF = \frac{BW_{(-60\,dB)}}{BW_{(-6\,dB)}},\qquad BI = \frac{BW_{RF}}{BW_{IF}},\qquad NF_{imp} = 10\log BI`],
    ["Dynamic range and loss", String.raw`DR = 10\log\frac{P_{max}}{P_{sen}},\qquad IL(\mathrm{dB}) = 10\log\frac{P_{source}}{P_{load}}`],
    ["Receiver sensitivity", String.raw`(S/N)_{pre} = (S/N)_{in} - NF,\qquad C_{min}(\mathrm{dBm}) = 10\log\frac{kTB}{0.001} + (S/N)_{in}`],
    ["Slope detector", String.raw`v_{out} = K_d\Delta f,\qquad f_{a,b} = f_c \pm 1.33\,\Delta f`],
    ["FM stereo matrix", String.raw`(L + R) + (L - R) = 2L,\qquad (L + R) - (L - R) = 2R`],
    ["BJT bias limits", String.raw`I_{C(sat)} = \frac{V_{CC}}{R_C + R_E},\qquad V_{CE(cutoff)} = V_{CC},\qquad V_{CEQ} \approx \frac{V_{CC}}{2}`]
  ]
};

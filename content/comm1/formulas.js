// Formula sheet for Communications 1 (ECEN 202): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["comm1"] = {
  1: [
    ["Wavelength", String.raw`\lambda = \frac{c}{f},\qquad c = 3\times10^8\ \mathrm{m/s}`],
    ["Hartley's law (information capacity)", String.raw`I \propto B\,t`],
    ["Shannon capacity", String.raw`C = B\log_2\!\left(1 + \frac SN\right)`],
    ["Nyquist rate (noiseless channel)", String.raw`C = 2B\log_2 M`],
    ["Bandwidth", String.raw`B = f_{high} - f_{low}`]
  ],
  2: [
    ["Power gain in dB", String.raw`G_{dB} = 10\log\frac{P_{out}}{P_{in}}`],
    ["Voltage gain in dB", String.raw`A_{dB} = 20\log\frac{V_{out}}{V_{in}}\quad(\text{equal impedances})`],
    ["dBm and dBW", String.raw`P_{dBm} = 10\log\frac{P}{1\ \mathrm{mW}},\qquad P_{dBW} = 10\log\frac{P}{1\ \mathrm W},\qquad \mathrm{dBm} = \mathrm{dBW} + 30`],
    ["Cascaded stages", String.raw`G_{T,dB} = G_{1,dB} + G_{2,dB} + \dots,\qquad G_T = G_1G_2\cdots`],
    ["Neper", String.raw`1\ \mathrm{Np} = 8.686\ \mathrm{dB}`],
    ["Useful values", String.raw`3\ \mathrm{dB}\approx\times2,\quad 10\ \mathrm{dB} = \times10,\quad 6\ \mathrm{dB}\approx\times2\ \text{(voltage)}`]
  ],
  3: [
    ["Thermal noise power", String.raw`P_n = kTB,\qquad k = 1.38\times10^{-23}\ \mathrm{J/K}`],
    ["Thermal noise voltage", String.raw`V_n = \sqrt{4kTBR}`],
    ["Shot noise current", String.raw`I_n = \sqrt{2qI_{dc}B}`],
    ["Noise in series / parallel resistors", String.raw`R_{series} = R_1 + R_2,\qquad V_n^2 = V_{n1}^2 + V_{n2}^2`],
    ["kT at 290 K", String.raw`kT = -174\ \mathrm{dBm/Hz}`]
  ],
  4: [
    ["Signal-to-noise ratio", String.raw`\frac SN = \frac{P_s}{P_n},\qquad \left(\frac SN\right)_{dB} = 10\log\frac{P_s}{P_n}`],
    ["Noise factor and figure", String.raw`F = \frac{(S/N)_{in}}{(S/N)_{out}},\qquad NF = 10\log F`],
    ["Equivalent noise temperature", String.raw`T_e = (F-1)\,T_0,\qquad T_0 = 290\ \mathrm K`],
    ["Friis formula (cascade)", String.raw`F_T = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3-1}{G_1G_2} + \dots`],
    ["Cascaded noise temperature", String.raw`T_T = T_1 + \frac{T_2}{G_1} + \frac{T_3}{G_1G_2} + \dots`]
  ],
  5: [
    ["AM wave", String.raw`v_{AM}(t) = V_c\left[1 + m\sin\omega_mt\right]\sin\omega_ct`],
    ["Modulation index", String.raw`m = \frac{V_m}{V_c} = \frac{V_{max}-V_{min}}{V_{max}+V_{min}}`],
    ["Side frequencies", String.raw`f_{USB} = f_c + f_m,\qquad f_{LSB} = f_c - f_m`],
    ["Bandwidth", String.raw`B = 2f_{m(max)}`],
    ["Sideband amplitude", String.raw`V_{SB} = \frac{mV_c}{2}`]
  ],
  6: [
    ["Total power", String.raw`P_t = P_c\left(1 + \frac{m^2}{2}\right)`],
    ["Sideband power", String.raw`P_{USB} = P_{LSB} = \frac{m^2P_c}{4}`],
    ["Total current", String.raw`I_t = I_c\sqrt{1 + \frac{m^2}{2}}`],
    ["Several tones", String.raw`m_t = \sqrt{m_1^2 + m_2^2 + \dots}`],
    ["Transmission efficiency", String.raw`\eta = \frac{P_{SB}}{P_t} = \frac{m^2}{2 + m^2}`]
  ],
  7: [
    ["DSB-FC (full AM)", String.raw`P_t = P_c\left(1 + \tfrac{m^2}{2}\right)`],
    ["DSB-SC", String.raw`P_t = \frac{m^2P_c}{2}`],
    ["SSB-SC", String.raw`P_t = \frac{m^2P_c}{4},\qquad B = f_m`],
    ["SSB power saving vs DSB-FC", String.raw`\text{saving} = 1 - \frac{m^2/4}{1 + m^2/2}`],
    ["PEP (SSB)", String.raw`PEP = \frac{V_{p}^2}{2R}`]
  ],
  8: [
    ["Trapezoid modulation index", String.raw`m = \frac{L_1 - L_2}{L_1 + L_2}`],
    ["Envelope extremes", String.raw`V_{max} = V_c(1+m),\qquad V_{min} = V_c(1-m)`],
    ["Simultaneous tones", String.raw`m_t = \sqrt{\sum m_i^2},\qquad P_t = P_c\left(1 + \frac{m_t^2}{2}\right)`]
  ],
  9: [
    ["FM wave", String.raw`v_{FM}(t) = V_c\sin\!\left(\omega_ct + m_f\sin\omega_mt\right)`],
    ["Frequency deviation", String.raw`\delta = k_fV_m`],
    ["Modulation index (FM)", String.raw`m_f = \frac{\delta}{f_m}`],
    ["Deviation ratio", String.raw`DR = \frac{\delta_{max}}{f_{m(max)}}`],
    ["Percent modulation", String.raw`\%M = \frac{\delta_{actual}}{\delta_{max}}\times100\%`],
    ["Carson's rule", String.raw`B \approx 2(\delta + f_m)`],
    ["Bessel bandwidth", String.raw`B = 2nf_m\quad(n = \text{significant sideband pairs})`]
  ],
  10: [
    ["Power in an FM wave", String.raw`P_t = P_c = \frac{V_c^2}{2R}\quad(\text{constant})`],
    ["Bessel power check", String.raw`J_0^2 + 2\left(J_1^2 + J_2^2 + \dots\right) = 1`],
    ["Narrowband FM", String.raw`m_f < 1:\quad B\approx 2f_m`],
    ["Phase modulation index", String.raw`m_p = k_pV_m`],
    ["FM noise improvement (triangle)", String.raw`\frac{S}{N}\Big|_{out} \propto 3m_f^2\frac{S}{N}\Big|_{in}`],
    ["Frequency multiplier", String.raw`f_{out} = nf_{in},\qquad \delta_{out} = n\,\delta_{in}`]
  ]
};

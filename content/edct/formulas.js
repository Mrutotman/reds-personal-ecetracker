// Formula sheet for Electronics 1 (ECEN 201): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["edct"] = {
  1: [
    ["Shockley diode equation", String.raw`I_D = I_S\left(e^{V_D/(nV_T)} - 1\right)`],
    ["Thermal voltage", String.raw`V_T = \frac{kT}{q}\approx 26\ \mathrm{mV}\ \text{at}\ 300\ \mathrm K`],
    ["Saturation current vs temperature", String.raw`I_S \text{ doubles every } 10^\circ\mathrm C`],
    ["Knee voltage", String.raw`V_K \approx 0.7\ \mathrm V\ (\mathrm{Si}),\quad 0.3\ \mathrm V\ (\mathrm{Ge})`],
    ["Barrier temperature drift", String.raw`\Delta V_D \approx -2.5\ \mathrm{mV/^\circ C}`]
  ],
  2: [
    ["DC (static) resistance", String.raw`R_D = \frac{V_D}{I_D}`],
    ["AC (dynamic) resistance", String.raw`r_d = \frac{\Delta V_D}{\Delta I_D} \approx \frac{26\ \mathrm{mV}}{I_D}`],
    ["Piecewise-linear model", String.raw`V_D = V_K + I_Dr_{av}`],
    ["Load line", String.raw`I_D = \frac{E - V_D}{R}`],
    ["Diode in series with a source", String.raw`I = \frac{E - V_K}{R}`]
  ],
  3: [
    ["Half-wave rectifier", String.raw`V_{dc} = \frac{V_m}{\pi} = 0.318V_m,\qquad PIV = V_m`],
    ["Full-wave rectifier", String.raw`V_{dc} = \frac{2V_m}{\pi} = 0.636V_m`],
    ["PIV: center-tap / bridge", String.raw`PIV_{CT} = 2V_m,\qquad PIV_{bridge} = V_m`],
    ["Clipper (series diode)", String.raw`v_o = v_i - V_K\ \text{when the diode conducts}`],
    ["Clamper shift", String.raw`v_o = v_i \pm (V_m - V_K)\quad(RC \gg T)`],
    ["Voltage multiplier", String.raw`V_{doubler}\approx 2V_m,\qquad V_{tripler}\approx 3V_m`]
  ],
  4: [
    ["Zener regulator current", String.raw`I_R = \frac{V_i - V_Z}{R},\qquad I_Z = I_R - I_L`],
    ["Zener power", String.raw`P_Z = V_ZI_Z \le P_{ZM}`],
    ["Minimum load resistance", String.raw`R_{L(min)} = \frac{RV_Z}{V_i - V_Z}`],
    ["LED drop", String.raw`V_{LED}\approx 1.8\text{–}3.3\ \mathrm V,\qquad R = \frac{V_s - V_{LED}}{I_{LED}}`],
    ["Varactor capacitance", String.raw`C_T = \frac{C_0}{\left(1 + |V_R|/V_K\right)^n}`],
    ["Photodiode wavelength", String.raw`\lambda = \frac{hc}{E_g}`]
  ],
  5: [
    ["Ripple factor", String.raw`r = \frac{V_{r(rms)}}{V_{dc}}`],
    ["Peak-to-peak ripple (C filter)", String.raw`V_{r(pp)} \approx \frac{I_{dc}}{fC}\ \ (\text{half-wave}),\qquad \frac{I_{dc}}{2fC}\ \ (\text{full-wave})`],
    ["DC output with C filter", String.raw`V_{dc} = V_m - \frac{V_{r(pp)}}{2}`],
    ["Rms ripple (full-wave, C filter)", String.raw`V_{r(rms)} = \frac{I_{dc}}{4\sqrt3\,fC}`],
    ["Line regulation", String.raw`\%LR = \frac{\Delta V_L}{\Delta V_i}\times100\%`],
    ["Load regulation", String.raw`\%VR = \frac{V_{NL} - V_{FL}}{V_{FL}}\times100\%`]
  ],
  6: [
    ["Current relations", String.raw`I_E = I_C + I_B,\qquad I_C = \beta I_B,\qquad I_C = \alpha I_E`],
    ["Alpha and beta", String.raw`\alpha = \frac{\beta}{\beta+1},\qquad \beta = \frac{\alpha}{1-\alpha}`],
    ["Fixed bias", String.raw`I_B = \frac{V_{CC} - V_{BE}}{R_B},\qquad V_{CE} = V_{CC} - I_CR_C`],
    ["Emitter bias", String.raw`I_B = \frac{V_{CC} - V_{BE}}{R_B + (\beta+1)R_E}`],
    ["Voltage-divider bias (exact)", String.raw`R_{Th} = R_1\parallel R_2,\quad E_{Th} = \frac{R_2V_{CC}}{R_1+R_2},\quad I_B = \frac{E_{Th}-V_{BE}}{R_{Th} + (\beta+1)R_E}`],
    ["Approximate divider (βR_E ≥ 10R_2)", String.raw`V_B = \frac{R_2V_{CC}}{R_1+R_2},\quad V_E = V_B - V_{BE},\quad I_E = \frac{V_E}{R_E}`],
    ["Saturation current", String.raw`I_{C(sat)} = \frac{V_{CC}}{R_C + R_E}`]
  ],
  7: [
    ["Dynamic emitter resistance", String.raw`r_e = \frac{26\ \mathrm{mV}}{I_E}`],
    ["CE fixed bias", String.raw`Z_i = R_B\parallel\beta r_e,\quad Z_o\approx R_C,\quad A_v = -\frac{R_C}{r_e}`],
    ["CE voltage-divider", String.raw`Z_i = R_1\parallel R_2\parallel\beta r_e,\quad A_v = -\frac{R_C}{r_e}`],
    ["CE unbypassed R_E", String.raw`Z_b = \beta(r_e + R_E),\qquad A_v \approx -\frac{R_C}{R_E}`],
    ["Emitter follower", String.raw`A_v = \frac{R_E}{R_E + r_e}\approx1,\qquad Z_o \approx r_e`],
    ["Common base", String.raw`Z_i = R_E\parallel r_e,\qquad A_v\approx\frac{R_C}{r_e},\qquad A_i\approx-1`],
    ["Hybrid parameters", String.raw`h_{ie} = \beta r_e,\qquad h_{fe} = \beta`]
  ],
  8: [
    ["Shockley's equation (JFET, D-MOSFET)", String.raw`I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2`],
    ["E-MOSFET", String.raw`I_D = k\left(V_{GS} - V_{GS(Th)}\right)^2`],
    ["Fixed bias", String.raw`V_{GS} = -V_{GG}`],
    ["Self bias", String.raw`V_{GS} = -I_DR_S`],
    ["Voltage-divider bias", String.raw`V_G = \frac{R_2V_{DD}}{R_1+R_2},\qquad V_{GS} = V_G - I_DR_S`],
    ["Drain loop", String.raw`V_{DS} = V_{DD} - I_D(R_D + R_S)`]
  ],
  9: [
    ["Transconductance", String.raw`g_m = \frac{2I_{DSS}}{|V_P|}\left(1 - \frac{V_{GS}}{V_P}\right) = g_{m0}\sqrt{\frac{I_D}{I_{DSS}}}`],
    ["E-MOSFET transconductance", String.raw`g_m = 2k\left(V_{GS} - V_{GS(Th)}\right)`],
    ["Common source (bypassed R_S)", String.raw`A_v = -g_m\left(R_D\parallel r_d\right)\approx -g_mR_D`],
    ["Common source (unbypassed R_S)", String.raw`A_v = -\frac{g_mR_D}{1 + g_mR_S}`],
    ["Source follower", String.raw`A_v = \frac{g_mR_S}{1 + g_mR_S},\qquad Z_o = R_S\parallel\frac{1}{g_m}`],
    ["Common gate", String.raw`Z_i = R_S\parallel\frac1{g_m},\qquad A_v = g_mR_D`]
  ]
};

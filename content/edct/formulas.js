// Formula sheet for Electronics 1 (ECEN 201): module number → [name, LaTeX].
(window.FORMULAS = window.FORMULAS || {})["edct"] = {
  1: [
    ["Conductivity", String.raw`\sigma = \frac{1}{\rho}`],
    ["Band gap", String.raw`E_g:\ \mathrm{Si}\ 1.1\ \mathrm{eV},\quad \mathrm{Ge}\ 0.67\ \mathrm{eV},\quad \mathrm{GaAs}\ 1.43\ \mathrm{eV},\quad \text{insulator} > 5\ \mathrm{eV}`],
    ["Valence electrons", String.raw`\text{conductor } 1\text{–}3,\quad \text{semiconductor } 4,\quad \text{insulator } 5\text{–}8`],
    ["n-type (donor, 5 valence e⁻)", String.raw`\mathrm{P,\ As,\ Sb}:\ \text{majority} = \text{electrons}`],
    ["p-type (acceptor, 3 valence e⁻)", String.raw`\mathrm{B,\ Ga,\ In,\ Al}:\ \text{majority} = \text{holes}`],
    ["Junction barrier", String.raw`\approx 0.7\ \mathrm V\ (\mathrm{Si}),\qquad 0.3\ \mathrm V\ (\mathrm{Ge})`],
    ["Reverse saturation current", String.raw`I_s \text{ roughly doubles every } 10^\circ\mathrm C`]
  ],
  2: [
    ["Shockley diode equation", String.raw`I_D = I_s\left(e^{V_D/nV_T} - 1\right)`],
    ["Thermal voltage", String.raw`V_T = \frac{kT}{q} \approx 26\ \mathrm{mV}\ \text{at}\ 27^\circ\mathrm C,\quad k = 1.38\times10^{-23}\ \mathrm{J/K},\ q = 1.6\times10^{-19}\ \mathrm C`],
    ["Knee voltage", String.raw`V_K:\ \mathrm{Si}\ 0.7,\quad \mathrm{Ge}\ 0.3,\quad \mathrm{GaAs}\ 1.2\ \mathrm V`],
    ["DC (static) resistance", String.raw`R_D = \frac{V_D}{I_D}`],
    ["AC (dynamic) resistance", String.raw`r_d = \frac{\Delta V_d}{\Delta I_d} = \frac{26\ \mathrm{mV}}{I_D}`],
    ["Piecewise-linear model", String.raw`V_D = V_K + I_Dr_{av},\qquad r_{av} = \frac{\Delta V_d}{\Delta I_d}`],
    ["Diode in series with a source", String.raw`I_D = \frac{E - V_D}{R},\qquad V_R = I_DR`]
  ],
  3: [
    ["RC cutoff frequency", String.raw`f_c = \frac{1}{2\pi RC},\qquad \frac{V_o}{V_i} = 0.707\ \text{at}\ f_c`],
    ["Low-pass response", String.raw`\frac{V_o}{V_i} = \frac{1}{\sqrt{1 + (f/f_c)^2}}`],
    ["High-pass response", String.raw`\frac{V_o}{V_i} = \frac{f/f_c}{\sqrt{1 + (f/f_c)^2}}`],
    ["Series clipper", String.raw`\text{on: } v_o = v_i - V_K,\qquad \text{off: } v_o = 0`],
    ["Shunt clipper", String.raw`\text{on: } v_o = \pm V_K\ \ (\pm V_B + V_K\ \text{if biased}),\qquad \text{off: } v_o = v_i`],
    ["Transition voltage", String.raw`i_d = 0,\quad v_d = V_K`],
    ["Clamper", String.raw`v_o = v_i \pm V_C,\quad V_C = V_m - V_K,\quad \text{p-p swing unchanged}`],
    ["Voltage multiplier", String.raw`\text{doubler } 2V_m,\ \text{tripler } 3V_m,\ \text{quadrupler } 4V_m,\qquad PIV = 2V_m`]
  ],
  4: [
    ["Zener on condition", String.raw`V = \frac{V_iR_L}{R_s + R_L} \ge V_Z`],
    ["Zener regulator", String.raw`V_L = V_Z,\quad I_R = \frac{V_i - V_Z}{R_s},\quad I_L = \frac{V_Z}{R_L},\quad I_Z = I_R - I_L`],
    ["Zener power", String.raw`P_Z = V_ZI_Z \le P_{ZM},\qquad I_{ZM} = \frac{P_{ZM}}{V_Z}`],
    ["Minimum load resistance", String.raw`R_{L\min} = \frac{R_sV_Z}{V_i - V_Z}`],
    ["LED series resistor", String.raw`R = \frac{V_S - V_F}{I_F}`],
    ["Varactor capacitance", String.raw`C_T = \frac{C(0)}{\left(1 + |V_R/V_K|\right)^n}`]
  ],
  5: [
    ["Transformer", String.raw`\frac{N_p}{N_s} = \frac{V_p}{V_s} = \frac{I_s}{I_p},\qquad V_m = \sqrt2\,V_{rms}`],
    ["Rectifier dc output", String.raw`\text{HW: } V_{dc} = 0.318V_m = \frac{V_m}{\pi},\qquad \text{FW: } V_{dc} = 0.636V_m = \frac{2V_m}{\pi}`],
    ["Peak output (Si)", String.raw`\text{HW, CT: } V_m - 0.7,\qquad \text{bridge: } V_m - 1.4`],
    ["PIV per diode", String.raw`\text{HW } V_m,\quad \text{CT } 2V_m,\quad \text{bridge } V_m`],
    ["Ripple factor", String.raw`r = \frac{V_{r(rms)}}{V_{dc}}\times100\%,\qquad \text{no filter: HW } 121\%,\ \text{FW } 48\%`],
    ["C filter (full-wave; mA, μF)", String.raw`V_{r(rms)} = \frac{2.4\,I_{dc}}{C},\qquad V_{dc} = V_m - \frac{4.17\,I_{dc}}{C}`],
    ["Voltage regulation", String.raw`\%VR = \frac{V_{NL} - V_{FL}}{V_{FL}}\times100\%`],
    ["SMPS (duty cycle D)", String.raw`D = \frac{t_{on}}{t_{on} + t_{off}},\quad \text{buck } DV_{in},\quad \text{boost } \frac{V_{in}}{1 - D},\quad \text{buck-boost } \frac{-DV_{in}}{1 - D}`]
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

from psu_core import *

c.module(5, "Magnetics and component selection", "Magnetics & parts", "Open course notes on magnetics; core and capacitor data sheets", r"""
Find turns, flux density and air gap of a core
Compute skin depth and wire size
Choose capacitors, MOSFETs and diodes with a margin
Select materials for each frequency
""", r"""
Inductance from the core factor :: L=N^2A_L
Peak flux density of an inductor :: B_{pk}=\frac{L\,I_{pk}}{N\,A_e}
Turns for a transformer :: N_p=\frac{V_{in}D}{f_s\,\Delta B\,A_e}
Air gap :: l_g\approx\frac{\mu_0N^2A_e}{L}
Skin depth of copper :: \delta=\frac{66.1}{\sqrt f}\ \text{mm}
Wire area :: A_{Cu}=\frac{I_{rms}}{J}
Copper loss :: P_{Cu}=I_{rms}^2R
Loss of a capacitor :: P_C=I_{rms}^2\cdot ESR
Life of an electrolytic capacitor :: L=L_0\cdot2^{(T_{max}-T)/10}
Copper resistance :: R=\frac{\rho\,l}{A}
""", r"""
Magnetic parts are the largest parts of most converters, and the ones that you must often design yourself.

# 5.1 The inductor
@Inductance from the core factor
where: A_L = inductance factor of the core with its gap (nH for one turn squared) ; N = turns
@Peak flux density of an inductor
where: A_e = area of the core (m²) ; I_{pk} = peak current
B must stay below the **saturation** value, or the inductance falls and the current jumps.
| Material | B_sat | Use
| Ferrite (MnZn) | about 0.3 T hot, 0.4 T cold | 20 kHz to 1 MHz, transformers
| Powdered iron | 1 to 1.5 T | dc inductors, soft saturation
| Silicon steel | 1.5 to 2 T | 50/60 Hz
| Amorphous, nanocrystalline | 1.2 to 1.5 T | filters, medium frequency
@Air gap
where: \mu_0 = 4π × 10⁻⁷ H/m. This holds when the gap has nearly all of the reluctance.
!gap | A core with an air gap, and what the gap does to the B-H curve. | 560
The gap lowers the inductance but lets the core carry **more dc current** before it saturates.
ex: turns for an inductor
L = 22 μH, I_pk = 6 A, A_e = 40 mm², B = 0.3 T.
$ N&=\frac{(22\times10^{-6})(6)}{0.3(40\times10^{-6})}=11
$ A_L&=\frac{22\times10^{-6}}{11^2}=182\ \mathrm{nH}
ans: 11 turns on a core gapped to about 180 nH

# 5.2 The transformer
@Turns for a transformer
where: \Delta B = change of flux density in one cycle ; D/f_s = time that the switch is on
More turns: less core loss, more copper loss. The best design has about equal core and copper loss.
**Core loss** grows quickly with frequency and flux swing (Steinmetz equation: P = k f^α B^β).

# 5.3 Wire
At high frequency, the current flows only near the surface.
@Skin depth of copper
where: f = frequency in hertz (copper at 20 °C)
Use wire with a diameter below about **2δ**, or many thin insulated strands (**litz wire**), or flat foil. The **proximity effect** makes it worse when there are many layers; interleaving helps.
@Wire area
where: J = current density, 3 to 6 A/mm² is usual
@Copper resistance
@Copper loss

# 5.4 Capacitors
| Type | Good | Bad
| Aluminum electrolytic | large value, cheap | ESR, dries out
| Polymer | very low ESR | leakage, price
| **Ceramic (X7R, X5R)** | tiny ESR | loses capacitance with dc voltage
| Film | safe, stable, X and Y types | large
@Loss of a capacitor
@Life of an electrolytic capacitor
where: L_0 = rated life at T_max ; T = real temperature (°C)

# 5.5 Switches and diodes
| Device | Range
| Silicon MOSFET | to about 200 V very good; to 900 V
| IGBT | above 600 V, high current, below about 50 kHz
| **SiC MOSFET** | 650 V to several kV, fast
| **GaN transistor** | to 650 V, very fast (MHz)
| Schottky diode | low drop, no recovery, to about 200 V
| Fast recovery diode | higher voltage, recovery loss
Choose a voltage rating with **20% or more** in reserve, and check the current at the real case temperature. R_DS(on) of silicon rises to almost twice its value at 125 °C.

tip: Key ideas
- Peak current sets saturation; rms current sets heat.
- Turns up, flux down.
- Skin depth at 100 kHz is about 0.21 mm.
- 10 °C cooler: twice the capacitor life.

trap:
- mm² and m² mixed up in A_e.
- Forgetting the ceramic capacitor's loss of capacitance at dc.
- Thick single wire at high frequency.
- Choosing a 100 V part for a 95 V peak.
""", r"""
What happens when an inductor core saturates? :: The inductance falls and the current rises quickly :: The inductance doubles :: The wire melts at once :: The voltage becomes zero :: It loses its permeability.
Which core material is usual for a 100 kHz transformer? :: Ferrite :: Silicon steel :: Solid iron :: Copper :: Low eddy-current loss.
What does an air gap allow? :: More dc current before saturation :: More inductance with the same turns :: Higher permeability :: Less wire resistance :: It stores the energy.
The skin effect makes the current flow :: near the surface of the wire :: in the center of the wire :: only in the core :: in the insulation :: At high frequency.
What is litz wire? :: Many thin insulated strands :: One thick wire :: A flat resistor :: A steel wire :: It fights the skin effect.
What does ESR of a capacitor cause? :: Heat and extra ripple :: More capacitance :: A higher rating :: Less inductance :: Equivalent series resistance.
Which capacitor loses capacitance when dc voltage is applied? :: Class 2 ceramic (X5R, X7R) :: Film :: Air :: Mica :: Check the dc bias curve.
Which transistor type is best at MHz switching frequency? :: GaN :: IGBT :: Thyristor :: Darlington :: Very small charges.
Which device fits a 1200 V, 200 A motor drive at 8 kHz in silicon? :: IGBT :: Signal BJT :: JFET :: UJT :: High voltage and current.
A transformer design is near its best when the core loss is :: about equal to the copper loss :: zero :: ten times the copper loss :: equal to the output power :: A rule of thumb.
What sets the saturation limit of an inductor? :: Peak current :: Rms current :: Average voltage :: Wire color :: Rms sets the heat.
R_DS(on) of a silicon MOSFET, when hot, :: rises :: falls :: stays constant :: becomes negative :: Almost twice at 125 °C.
Why use a Schottky diode at the output of a 5 V converter? :: Low forward drop and no recovery :: High voltage rating :: It is a capacitor :: It makes isolation :: Less heat.
How does proximity effect get worse? :: With more winding layers :: With a lower frequency :: With thinner wire :: With no current :: Interleaving helps.
More primary turns make the flux swing :: smaller :: larger :: unchanged :: infinite :: ΔB = V D/(f N A).
""")
@c.t(5)
def alq(r):
    A, n = r.choice([63, 100, 160, 180, 250, 315, 400]), r.choice([8, 10, 12, 15, 20, 25, 40]); L = A * n * n / 1e3; k = r.random() < .5; return N(r"A gapped core has \(A_L=‹A›\) nH. Find the inductance of ‹n› turns.", L, [A * n / 1e3 * 2, L / 2, L * 10, A * n / 1e3], r"\mu H", r"\(‹n›^2(‹A›\ \mathrm{nH})=\)‹ANS›.") if k else N(r"A gapped core has \(A_L=‹A›\) nH. How many turns give \(‹L›\ \mathrm{\mu H}\)?", n, [L * 1e3 / A, n * 2, n / 2, n * 1.41], "turns", r"\(\sqrt{\frac{‹L*1e3›}{‹A›}}=\)‹ANS›.")
@c.t(5)
def bpk(r):
    L, i, n, A = r.choice([10, 22, 33, 47, 100, 220]), r.choice([1, 2, 3, 5, 8]), r.choice([10, 12, 15, 20, 30]), r.choice([20, 40, 52, 80, 125]); v = L * i / (n * A)
    if not .08 < v < .6: return bpk(r)
    return N(r"An inductor of ‹L› μH has ‹n› turns on a core of ‹A› mm². The peak current is ‹i› A. Find the peak flux density.", v * 1e3, [v * 2e3, v * 500, L * i / A * 1e3 / 4, v * 1e4], "mT", r"\(\frac{(‹L›\times10^{-6})(‹i›)}{‹n›(‹A›\times10^{-6})}=\)‹ANS›.")
@c.t(5)
def trn(r):
    V, D, f, B, A = r.choice([48, 100, 150, 300, 360]), r.choice([.3, .4, .45]), r.choice([65, 100, 130, 200]), r.choice([.1, .15, .2]), r.choice([40, 52, 80, 100, 125]); return N(r"A forward transformer has ‹V› V on its primary with D = ‹D› at ‹f› kHz. The core has ‹A› mm² and the flux may swing by \(‹B›\) T. Find the primary turns.", V * D / (f * 1e3 * B * A * 1e-6), [V / (f * 1e3 * B * A * 1e-6), V * D / (f * 1e3 * B * A * 1e-6) / 2, V * (1 - D) / (f * 1e3 * B * A * 1e-6), V * D / (f * 1e3 * B * A * 1e-6) * 2], "turns", r"\(\frac{‹V›(‹D›)}{(‹f›\times10^3)(‹B›)(‹A›\times10^{-6})}=\)‹ANS›.")
@c.t(5)
def skd(r):
    f = r.choice([1, 10, 20, 50, 65, 100, 130, 200, 250, 500, 1000]); v = 66.1 / math.sqrt(f * 1e3); return N(r"Find the skin depth of copper at ‹f› kHz.", v, [66.1 / f if f > 1 else 20, v / 2, v * 2, v * 3.16], "mm", r"\(\frac{66.1}{\sqrt{‹f›\times10^3}}=\)‹ANS›.")
@c.t(5)
def gapq(r):
    n, A, L = r.choice([10, 20, 30, 40, 50]), r.choice([40, 52, 80, 100]), r.choice([22, 47, 100, 220, 470]); v = 4e-7 * pi * n * n * A * 1e-6 / (L * 1e-6) * 1e3
    if not .1 < v < 4: return gapq(r)
    return N(r"A ferrite core of ‹A› mm² has ‹n› turns. Find the air gap for ‹L› μH (neglect the core reluctance).", v, [v / n * 5, v * 2, v / 2, v * 10], "mm", r"\(\frac{(4\pi\times10^{-7})(‹n›)^2(‹A›\times10^{-6})}{‹L›\times10^{-6}}=\)‹ANS›.")
@c.t(5)
def wire(r):
    i, J, l = r.choice([1.5, 2, 3, 5, 8, 10]), r.choice([3, 4, 5, 6]), r.choice([.5, 1, 2, 3]); A = i / J; k = r.random() < .5; return N(r"A winding carries \(‹i›\) A rms. Find the copper area for ‹J› A/mm².", A, [i * J, J / i, A * 2, A / 2], r"mm^2", r"\(\frac{‹i›}{‹J›}=\)‹ANS›.") if k else N(r"A winding of \(‹l›\) m copper wire (\(\rho=0.0172\ \mathrm{\Omega\cdot mm^2/m}\)) carries \(‹i›\) A rms at ‹J› A/mm². Find the copper loss.", i * i * .0172 * l / A, [.0172 * l / A * i, i * i * .0172 * l, i * i * .0172 * l / A / 2, i * i * .0172 * l * A * 3], "W", r"\(A=\frac{‹i›}{‹J›}=‹A›\) mm². \(R=\frac{0.0172(‹l›)}{‹A›}=‹.0172*l/A›\ \Omega\). \(‹i›^2R=\)‹ANS›.")
@c.t(5)
def caplife(r):
    L, T, t = r.choice([1000, 2000, 3000, 5000, 10000]), r.choice([85, 105]), r.choice([45, 55, 65, 75]); v = L * 2 ** ((T - t) / 10); return N(r"A capacitor has a rated life of ‹L› h at ‹T› °C. Estimate its life at ‹t› °C (twice for each 10 °C).", v / 1e3, [L * (1 + (T - t) / 10) / 1e3, L * T / t / 1e3, v / 2e3, 2 * v / 1e3], "thousand\\ h", r"\(‹L›\times2^{(‹T›-‹t›)/10}=\)‹ANS›.")
@c.t(5)
def esrq(r):
    i, e, n = r.choice([.5, 1, 1.5, 2, 3]), r.choice([10, 20, 50, 80, 100]), r.choice([1, 2, 3, 4]); v = (i / n) ** 2 * e / 1e3 * 1e3; return N(r"A ripple current of \(‹i›\) A rms flows through ‹'one capacitor' if n==1 else f'{n} equal capacitors in parallel, each'› with an ESR of ‹e› mΩ. Find the heat in ‹'it' if n==1 else 'each'›.", v, [i * e / n if i / n != 1 else e * 2, i * i * e if n > 1 else i * e * 3, v / 2, v * 4], "mW", r"\(\left(\frac{‹i›}{‹n›}\right)^2(‹e›\times10^{-3})=\)‹ANS›." if n > 1 else r"\(‹i›^2(‹e›\times10^{-3})=\)‹ANS›.")
c.cases(5, "Which part fits best: {}?", {"Ferrite core": "a 150 kHz transformer", "Silicon steel core": "a 60 Hz mains transformer", "SiC MOSFET": "an 800 V car charger at 100 kHz", "Schottky diode": "the output of a 5 V flyback", "Film X capacitor": "across the mains lines", "Ceramic capacitor": "right at the pins of a fast converter chip"}, "The best fit is the {k}.")

c.module(6, "Control loops and compensation", "Control & compensation", "Open course notes on converter control; application notes on compensation", r"""
Set the output with a divider and a reference
Find the corner of the LC filter, the ESR zero and the right-half-plane zero
Read gain and phase margin from a Bode plot
Choose a compensator and the crossover frequency
""", r"""
Output divider :: V_o=V_{ref}\left(1+\frac{R_1}{R_2}\right)
LC corner frequency :: f_0=\frac{1}{2\pi\sqrt{LC}}
ESR zero :: f_{ESR}=\frac{1}{2\pi\,ESR\,C}
Gain of the pulse-width modulator :: G_{PWM}=\frac{V_{in}}{V_{ramp}}
Right-half-plane zero of a boost :: f_{RHP}=\frac{R(1-D)^2}{2\pi L}
Phase margin :: PM=180^\circ+\angle T(f_c)
Usual crossover frequency :: f_c\le\frac{f_s}{10}
Zero of a type II compensator :: f_z=\frac{1}{2\pi R_cC_c}
Dip at a load step :: \Delta V\approx\frac{\Delta I}{2\pi f_cC}
Loop gain error :: \text{error}=\frac{1}{1+T_0}
""", r"""
The controller measures the output, compares it with a reference, and changes the duty cycle.

# 6.1 The loop
!loopc | Voltage-mode control of a buck converter. | 600
@Output divider
where: R_1 = from output to the feedback pin ; R_2 = from the feedback pin to ground
@Gain of the pulse-width modulator
where: V_{ramp} = height of the sawtooth
@Loop gain error
where: T_0 = loop gain at dc. An integrator makes T_0 very large, so the dc error is almost zero.

# 6.2 What the power stage does
@LC corner frequency
Above f₀ the gain of a buck falls with −40 dB per decade and the phase goes toward −180°.
@ESR zero
Above this frequency the capacitor looks like a resistor, and the phase comes back by up to 90°.
A boost, buck-boost or flyback in CCM also has a **right-half-plane (RHP) zero**: when D rises, the output first goes **down**, because the inductor needs time to fill.
@Right-half-plane zero of a boost
where: R = load resistance
Keep the crossover below about one third to one fifth of the RHP zero.

# 6.3 Stability
**Crossover** f_c is where the loop gain is 1 (0 dB).
@Phase margin
where: \angle T(f_c) = phase of the loop at the crossover (a negative angle)
@Usual crossover frequency
| Margin | Good value | Meaning
| Phase margin | 45° to 60° or more | how far the phase is from −180° at 0 dB
| Gain margin | 6 to 10 dB or more | how far the gain is below 0 dB at −180°
A small phase margin gives ringing after a load step. A slow loop gives a larger dip.
@Dip at a load step
where: \Delta I = change of the load current. The ESR adds ΔI × ESR.
!bode | Loop gain and phase with crossover and margins. | 500

# 6.4 Compensators
| Type | Poles and zeros | Used for
| **I (integrator)** | one pole at 0 | power factor correction, slow loops
| **II** | integrator + 1 zero + 1 pole | current mode; up to 90° of boost
| **III** | integrator + 2 zeros + 2 poles | voltage mode; up to 180° of boost
@Zero of a type II compensator
where: R_c,\ C_c = resistor and capacitor in series at the error amplifier
ex: a buck in voltage mode
L = 10 μH, C = 100 μF, f_s = 300 kHz.
$ f_0&=\frac{1}{2\pi\sqrt{(10\times10^{-6})(100\times10^{-6})}}=5.03\ \mathrm{kHz}
$ f_c&\le\frac{300}{10}=30\ \mathrm{kHz}
ans: put the two zeros near 5 kHz and cross at about 30 kHz

# 6.5 Voltage mode and current mode
**Current-mode control** has a fast inner loop for the inductor current. The inductor then acts like a current source, so the power stage has only one main pole and is easier to compensate. It limits the current in each cycle. With **D above 0.5** it needs **slope compensation**, or subharmonic oscillation appears.
**Hysteretic** control switches between two limits: very fast, but the frequency changes. **Soft start** raises the reference slowly to avoid inrush and overshoot.

tip: Key ideas
- Phase margin of 45° or more.
- Crossover at f_s/10 or less, and far below the RHP zero.
- Type III for voltage mode, type II for current mode.

trap:
- Changing R₂ and forgetting that it changes V_o only, or R₁ and forgetting that it changes the compensation too.
- Ignoring the RHP zero of a boost.
- Choosing an output capacitor without checking stability.
""", r"""
Which phase margin gives a good, calm response? :: 45° to 60° :: 0° :: 5° :: −30° :: More is slower but safe.
What happens when the phase margin is very small? :: The output rings after a load step :: The output is more exact :: The switch stops :: The ripple is zero :: Near oscillation.
In which converter do you find a right-half-plane zero in CCM? :: Boost :: Buck :: Linear regulator :: LDO :: Also flyback and buck-boost.
Current-mode control needs slope compensation when :: D is above 0.5 :: D is below 0.1 :: the load is zero :: the input is ac :: Against subharmonic oscillation.
Which compensator is usual for a voltage-mode buck? :: Type III :: Type I :: None :: A resistor only :: Two zeros cancel the LC poles.
Which compensator is usual for current-mode control? :: Type II :: Type III :: No feedback :: A Zener diode :: One zero, one pole.
The crossover frequency is where the loop gain is :: 1 (0 dB) :: 0 :: 100 :: infinite :: By definition.
Why is an integrator in the compensator? :: To remove the dc error :: To raise the ripple :: To cool the chip :: To isolate the output :: Very high gain at dc.
What does soft start prevent? :: Inrush current and overshoot :: Skin effect :: Hold-up :: Leakage :: The output rises slowly.
A faster loop (higher crossover) makes the dip after a load step :: smaller :: larger :: unchanged :: negative :: It reacts sooner.
What does the ESR zero do to the phase? :: It adds up to 90° :: It removes 180° :: It does nothing :: It adds a delay :: The capacitor becomes resistive.
In a boost converter, when D rises suddenly, the output first :: falls :: rises :: stays exactly constant :: becomes ac :: The effect of the RHP zero.
Which control method changes its switching frequency with the load? :: Hysteretic control :: Fixed-frequency PWM :: Linear control :: Peak current mode with a clock :: Two limits.
A usual choice for the crossover is :: one tenth of the switching frequency or less :: twice the switching frequency :: equal to the switching frequency :: 1 Hz :: To stay away from the switching noise.
The error amplifier output is compared with a sawtooth to make :: the duty cycle :: the input voltage :: the isolation :: the ESR :: Pulse-width modulation.
""")
@c.t(6)
def divq(r):
    Vr, R2, Vo = r.choice([.6, .8, 1.25, 2.5]), r.choice([1, 2, 4.7, 10]), r.choice([1.8, 3.3, 5, 9, 12]); 
    if Vo < 1.3 * Vr: return divq(r)
    k = r.random() < .6; R1 = R2 * (Vo / Vr - 1); return N(r"A converter has a reference of \(‹Vr›\) V and \(R_2=‹R2›\ \mathrm{k\Omega}\). Which \(R_1\) gives \(‹Vo›\) V?", R1, [R2 * Vo / Vr, R2 * Vr / (Vo - Vr), R2 * (Vo - Vr), R1 * 2], r"k\Omega", r"\(R_1=‹R2›\left(\frac{‹Vo›}{‹Vr›}-1\right)=\)‹ANS›.") if k else N(r"A converter has a reference of \(‹Vr›\) V, \(R_1=‹R1›\ \mathrm{k\Omega}\) and \(R_2=‹R2›\ \mathrm{k\Omega}\). Find the output voltage.", Vo, [Vr * R1 / R2, Vr * (1 + R2 / R1), Vo * 1.5, Vo - 2 * Vr if Vo > 2.5 * Vr else Vo * 2], "V", r"\(‹Vr›\left(1+\frac{‹R1›}{‹R2›}\right)=\)‹ANS›.")
@c.t(6)
def f0q(r):
    L, C_ = r.choice([2.2, 4.7, 10, 15, 22, 47]), r.choice([22, 47, 100, 220, 470]); v = 1 / (2 * pi * math.sqrt(L * C_ * 1e-12)) / 1e3; return N(r"The output filter of a buck converter has \(‹L›\ \mathrm{\mu H}\) and ‹C_› μF. Find its corner frequency.", v, [v * 2 * pi, v / 2, v * 2, v / 10], "kHz", r"\(\frac{1}{2\pi\sqrt{(‹L›\times10^{-6})(‹C_›\times10^{-6})}}=\)‹ANS›.")
@c.t(6)
def esrz(r):
    e, C_ = r.choice([5, 10, 20, 30, 50, 100]), r.choice([47, 100, 220, 470, 1000]); v = 1 / (2 * pi * e * 1e-3 * C_ * 1e-6) / 1e3; return N(r"An output capacitor has ‹C_› μF and an ESR of ‹e› mΩ. Find its ESR zero.", v, [v * 2 * pi, v / 2, v * 2, v / 10], "kHz", r"\(\frac{1}{2\pi(‹e›\times10^{-3})(‹C_›\times10^{-6})}=\)‹ANS›.")
@c.t(6)
def rhp(r):
    R, D, L = r.choice([5, 8, 10, 12, 20, 24]), r.choice([.4, .5, .6, .7]), r.choice([10, 22, 33, 47]); v = R * (1 - D) ** 2 / (2 * pi * L * 1e-6) / 1e3; return N(r"A boost converter in CCM has a load of ‹R› Ω, D = ‹D› and L = ‹L› μH. Find its right-half-plane zero.", v, [R * (1 - D) / (2 * pi * L * 1e-6) / 1e3, R * D * D / (2 * pi * L * 1e-6) / 1e3 if D != .5 else v * 4, R / (2 * pi * L * 1e-6) / 1e3, v * 2 * pi], "kHz", r"\(\frac{‹R›(1-‹D›)^2}{2\pi(‹L›\times10^{-6})}=\)‹ANS›.")
@c.t(6)
def pmq(r):
    p = r.choice([-150, -140, -135, -130, -125, -120, -115, -110, -165, -170]); g = r.choice([-6, -8, -10, -12, -15]); k = r.random() < .6; return N(r"At the crossover frequency, the phase of the loop is ‹p›°. Find the phase margin.", 180 + p, [-p, 360 + p, 90 + p if 90 + p > 0 else (180 + p) / 2, 180 - p], r"^\circ", r"\(180^\circ+(‹p›^\circ)=\)‹ANS›.") if k else N(r"The gain of a loop is ‹g› dB where its phase is −180°. Find the factor by which the gain may rise before the loop oscillates.", 10 ** (-g / 20), [10 ** (-g / 10), -g, 10 ** (g / 20), 2 * 10 ** (-g / 20)], "", r"The gain margin is \(‹-g›\) dB. \(10^{‹-g›/20}=\)‹ANS›.")
@c.t(6)
def dipq(r):
    dI, f, C_ = r.choice([1, 2, 3, 5]), r.choice([5, 10, 20, 30, 50]), r.choice([47, 100, 220, 470]); v = dI / (2 * pi * f * 1e3 * C_ * 1e-6) * 1e3; return N(r"The load of a converter jumps by ‹dI› A. The loop crosses over at ‹f› kHz, and the output capacitor is ‹C_› μF. Estimate the dip.", v, [v * 2 * pi, v / 2, v * 2, v / 5], "mV", r"\(\frac{‹dI›}{2\pi(‹f›\times10^3)(‹C_›\times10^{-6})}=\)‹ANS›.")
@c.t(6)
def czq(r):
    R, f = r.choice([4.7, 10, 15, 22, 33, 47]), r.choice([.5, 1, 2, 3, 5]); v = 1 / (2 * pi * R * 1e3 * f * 1e3) * 1e9; return N(r"A type II compensator has \(R_c=‹R›\ \mathrm{k\Omega}\). Which \(C_c\) puts the zero at \(‹f›\) kHz?", v, [v * 2 * pi, v / 2, v * 2, v * 10], "nF", r"\(\frac{1}{2\pi(‹R›\times10^3)(‹f›\times10^3)}=\)‹ANS›.")
@c.t(6)
def pwmg(r):
    V, h, c_ = r.choice([12, 24, 36, 48]), r.choice([1, 1.5, 2, 2.5, 3]), r.choice([.4, .5, .6, .8]); k = r.random() < .5; return N(r"A voltage-mode buck has \(V_{in}=‹V›\) V and a ramp of \(‹h›\) V. Find the gain of its modulator in dB.", 20 * math.log10(V / h), [10 * math.log10(V / h), V / h, 20 * math.log10(V * h) if h != 1 else 20 * math.log10(V) + 6, 20 * math.log10(V / h) / 4], "dB", r"\(20\log_{10}\frac{‹V›}{‹h›}=\)‹ANS›.") if k else N(r"The ramp of a modulator goes from 0 to \(‹h›\) V. The error voltage is \(‹c_›\) V. Find the duty cycle.", c_ / h, [1 - c_ / h, h / c_ / 10, c_ * h if h != 1 else c_ / 3, c_ / h / 2], "", r"\(\frac{‹c_›}{‹h›}=\)‹ANS›.")
@c.t(6)
def crs(r):
    f, z = r.choice([100, 200, 300, 500, 1000]), r.choice([0, 0, 15, 30, 60, 90]); a, b = f / 10, z / 5; v = min(a, b) if z else a; return N(r"A converter switches at ‹f› kHz‹'' if z==0 else f' and has a right-half-plane zero at {z} kHz'›. Find the highest crossover frequency by the usual rules (\(f_s/10\)‹'' if z==0 else ', and one fifth of the RHP zero'›).", v, [max(a, b) if z and a != b else f / 2, f, v / 5, v * 3], "kHz", r"\(\frac{‹f›}{10}=‹a›\) kHz‹'.' if z==0 else r' and \(\frac{%s}{5}=%s\) kHz. The smaller one counts.' % (z, sci(b))› ‹ANS›.")

c.module(7, "Power factor correction and EMI", "PFC & EMI", "Open course notes on power quality; IEC 61000-3-2 and CISPR 32 overviews", r"""
Compute power factor with displacement and distortion
Explain passive and active power factor correction
Find common-mode and differential-mode noise paths
Choose line filter parts and respect the leakage limit
""", r"""
Power factor :: PF=\frac{P}{V_{rms}I_{rms}}
Power factor with distortion :: PF=\cos\varphi\cdot\frac{1}{\sqrt{1+THD^2}}
Total harmonic distortion :: THD=\frac{\sqrt{I_2^2+I_3^2+\dots}}{I_1}
Correction capacitor :: Q_C=P(\tan\varphi_1-\tan\varphi_2)
Capacitance for a reactive power :: C=\frac{Q_C}{2\pi fV^2}
Duty cycle of a boost PFC :: D(t)=1-\frac{V_m|\sin\omega t|}{V_o}
Storage capacitor ripple of a PFC :: \Delta V_{pp}=\frac{P}{2\pi f\,C\,V_o}
Leakage current of a Y capacitor :: I=2\pi fCV
Filter corner frequency :: f_c=\frac{1}{2\pi\sqrt{LC}}
Attenuation of an LC filter :: A=40\log_{10}\frac{f}{f_c}
""", r"""
A rectifier with a large capacitor takes current only in short, high pulses near the peak of the line. The power is the same, but the rms current is much larger, and the current has many harmonics.

# 7.1 Power factor
@Power factor
where: P = real power ; V_{rms} I_{rms} = apparent power (VA)
@Power factor with distortion
where: \varphi = angle between voltage and first harmonic of the current ; THD = as a fraction, for example 0.8
@Total harmonic distortion
!pfcwave | Line voltage and current without and with correction. | 560
**IEC 61000-3-2** limits the harmonics of devices up to 16 A per phase. Triplen harmonics (3rd, 9th …) add in the **neutral** wire of three-phase systems.

# 7.2 Correction of linear loads
Motors take a lagging, but sine-shaped current. A parallel capacitor corrects it.
@Correction capacitor
where: \varphi_1,\ \varphi_2 = power factor angle before and after
@Capacitance for a reactive power
ex: a motor
10 kW at PF 0.7, to be raised to 0.95, 230 V, 60 Hz.
$ Q_C&=10(\tan45.57^\circ-\tan18.19^\circ)=6.915\ \mathrm{kvar}
$ C&=\frac{6915}{2\pi(60)(230)^2}=346.7\ \mathrm{\mu F}
ans: about 350 μF

# 7.3 Active PFC
A capacitor can't correct a distorted current. A **boost converter** right after the rectifier can: it shapes the input current like the line voltage.
!pfc | Boost power factor corrector. | 560
@Duty cycle of a boost PFC
where: V_m = peak of the line ; V_o = output, usually about **390 V**, always above V_m
| Mode | Used for
| CCM (average current) | above about 300 W
| Critical conduction (CrM) | 75 to 300 W
| Interleaved | high power, small ripple
| Bridgeless (totem-pole) | highest efficiency, GaN or SiC
Power from the line comes in pulses of 120 Hz, so the output capacitor carries this ripple:
@Storage capacitor ripple of a PFC
The voltage loop must be slow (about 10 Hz), or it would distort the current.

# 7.4 Electromagnetic interference
| | Flows | Main cause | Filter part
| **Differential mode** | in one line, back in the other | ripple current | X capacitor, series inductor
| **Common mode** | in both lines together, back through earth | fast dv/dt through stray capacitance | common-mode choke, Y capacitors
Conducted noise is measured from **150 kHz to 30 MHz** with a LISN; radiated noise from 30 MHz up. **CISPR 32** gives limits: class A for industry, class B for homes.
!emi | Line filter with X and Y capacitors and a common-mode choke. | 560
@Filter corner frequency
@Attenuation of an LC filter
where: f = noise frequency, above f_c
**Safety capacitors:** X between the lines, **Y** from line to earth. If a Y capacitor fails with a short, a person could be hurt, so it is specially built and its value is limited by the leakage current.
@Leakage current of a Y capacitor
Usual limits: 0.25 mA for Class II, up to 3.5 mA for fixed Class I equipment, and much less for medical devices.

# 7.5 Good layout
- Make the loops with fast current small; put the input capacitor close to the switch.
- Keep the switch node small and away from the feedback wires.
- Use a ground plane, a snubber, or a slower gate.
- Shield the transformer.

tip: Key ideas
- PF has two parts: angle and shape.
- Capacitors correct angle only; a boost PFC corrects shape.
- X between lines, Y to earth.
- LC filter: 40 dB per decade.

trap:
- THD in percent put into the formula.
- A PFC output below the peak of the line.
- Large Y capacitors: too much leakage.
""", r"""
Why does a rectifier with a capacitor have a poor power factor? :: It takes current in short pulses :: It has a low voltage :: It is inductive :: It has no diode drop :: Many harmonics.
Which converter is usual for active power factor correction? :: Boost :: Buck :: Flyback in CCM :: Linear :: Its input current is smooth.
What output voltage does a universal PFC usually have? :: About 390 V :: 5 V :: 120 V :: 48 V :: Above the peak of 265 V ac.
Which standard limits line harmonics? :: IEC 61000-3-2 :: IEC 60751 :: IEEE 802.3 :: ISO 9001 :: Up to 16 A per phase.
Where is a Y capacitor connected? :: Between line and earth :: Between the two lines :: Across the output :: In series with the fuse :: Limited by leakage current.
Where is an X capacitor connected? :: Between the lines :: Between line and earth :: Across the switch :: In the feedback loop :: For differential noise.
Common-mode noise flows :: in both lines in the same direction :: only in the output :: in one line and back in the other :: only in the core :: It returns through earth.
Which part fights common-mode noise best? :: Common-mode choke :: X capacitor :: Output inductor :: Hold-up capacitor :: Its fluxes add for common-mode current.
Conducted EMI is measured from :: 150 kHz to 30 MHz :: 1 Hz to 100 Hz :: 1 to 10 GHz :: 30 MHz to 1 GHz :: With a LISN.
Which class of CISPR 32 is for homes and is stricter? :: Class B :: Class A :: Class C :: Class I :: Homes are near radio receivers.
Which harmonics add in the neutral of a three-phase system? :: Triplen (3rd, 9th …) :: The 1st :: 5th and 7th :: Only even ones :: They are in phase.
Why must the voltage loop of a PFC be slow? :: So that it does not distort the line current :: To save parts :: To raise the THD :: To heat the core :: About 10 Hz.
The best way to lower EMI on a board is to :: make fast current loops small :: use long wires :: remove the ground plane :: use a large switch node :: Loop area radiates.
A capacitor in parallel with a motor corrects :: the phase angle :: the harmonics :: the speed :: the frequency :: Displacement only.
An LC filter falls by how many decibels per decade above its corner? :: 40 :: 20 :: 60 :: 6 :: Second order.
""")
@c.t(7)
def pf1(r):
    P_, V, i = r.choice([(100, 230, .7), (60, 120, .9), (150, 230, 1.1), (300, 230, 2.1), (200, 120, 2.8), (450, 230, 2.05), (90, 220, .65)]); P_ = P_ * r.choice([1, .9]); return N(r"A supply takes ‹P_› W from ‹V› V with a current of \(‹i›\) A rms. Find its power factor.", P_ / V / i, [V * i / P_ / 2.5, P_ / V, 1 - P_ / V / i, P_ / V / i / 1.41], "", r"\(\frac{‹P_›}{‹V›(‹i›)}=\)‹ANS›.")
@c.t(7)
def pft(r):
    t, a = r.choice([10, 20, 30, 50, 70, 80, 100, 120]), r.choice([0, 0, 10, 15, 20, 30]); v = cosp(a) / math.sqrt(1 + (t / 100) ** 2); return N(r"The current of a supply has a THD of ‹t›% and a displacement angle of ‹a›°. Find the power factor.", v, [1 / (1 + t / 100) * cosp(a), cosp(a) * max(.1, 1 - t / 100) if t < 100 else .5, v / 2, v * v * .8], "", r"\(\frac{\cos‹a›^\circ}{\sqrt{1+‹t/100›^2}}=\)‹ANS›.")
@c.t(7)
def thdq(r):
    a, b, d_, e = r.choice([(10, 6, 3, 1), (5, 4, 2, 1), (8, 3, 2, 1), (2, 1.6, 1, .5), (12, 4, 3, 2), (6, 1.5, 1, .5)]); s = math.sqrt(b * b + d_ * d_ + e * e); return N(r"A line current has a fundamental of ‹a› A and harmonics of \(‹b›\), \(‹d_›\) and \(‹e›\) A. Find the THD.", s / a * 100, [(b + d_ + e) / a * 100, s / math.sqrt(a * a + s * s) * 100, b / a * 60, s * s / a / a * 100], r"\%", r"\(\frac{\sqrt{‹b›^2+‹d_›^2+‹e›^2}}{‹a›}\times100=\)‹ANS›.")
@c.t(7)
def qcq(r):
    P_, p1, p2 = r.choice([2, 5, 10, 15, 20, 50]), r.choice([.6, .65, .7, .75, .8]), r.choice([.9, .95, .98]); a, b = math.degrees(math.acos(p1)), math.degrees(math.acos(p2)); Q = P_ * (math.tan(rad(a)) - math.tan(rad(b))); k = r.random() < .6; return N(r"A ‹P_› kW motor has a power factor of ‹p1› lagging. Which reactive power of capacitors raises it to ‹p2›?", Q, [P_ * math.tan(rad(a)), P_ * (sinp(a) - sinp(b)), P_ * (p2 - p1), P_ * math.tan(rad(b))], "kvar", r"\(‹P_›(\tan‹a›^\circ-\tan‹b›^\circ)=\)‹ANS›.") if k else N(r"Capacitors must give \(‹Q›\) kvar at 230 V and 60 Hz (one phase). Find the capacitance.", Q * 1e3 / (2 * pi * 60 * 230 ** 2) * 1e6, [Q * 1e3 / (60 * 230 ** 2) * 1e6, Q * 1e3 / (2 * pi * 60 * 230) * 1e4, Q * 1e3 / (2 * pi * 60 * 230 ** 2) * 5e5, Q * 1e3 / (2 * pi * 60 * 230 ** 2) * 3e6], r"\mu F", r"\(\frac{‹Q›\times10^3}{2\pi(60)(230)^2}=\)‹ANS›.")
@c.t(7)
def dpfc(r):
    V, o, a = r.choice([100, 120, 220, 230]), r.choice([380, 390, 400]), r.choice([15, 30, 45, 60, 90]); Vm = V * math.sqrt(2); v = 1 - Vm * sinp(a) / o; return N(r"A boost PFC gives ‹o› V from ‹V› V rms. Find its duty cycle at a line angle of ‹a›° (CCM).", v, [Vm * sinp(a) / o, 1 - V * sinp(a) / o, 1 - Vm / o if a != 90 else v * 2, v / 2], "", r"\(V_m=‹V›\sqrt2=‹Vm›\) V. \(1-\frac{‹Vm›\sin‹a›^\circ}{‹o›}=\)‹ANS›.")
@c.t(7)
def dvp(r):
    P_, C_, o = r.choice([75, 150, 300, 600, 1000]), r.choice([68, 100, 220, 330, 470]), 390; v = P_ / (2 * pi * 60 * C_ * 1e-6 * o); return N(r"A PFC stage gives ‹P_› W at 390 V from a 60 Hz line. Its output capacitor is ‹C_› μF. Find the peak-to-peak ripple.", v, [v * 2, v / 2, v * 2 * pi, v / 4], "V", r"\(\frac{‹P_›}{2\pi(60)(‹C_›\times10^{-6})(390)}=\)‹ANS›.")
@c.t(7)
def leak(r):
    C_, V, f = r.choice([1, 2.2, 3.3, 4.7, 10]), r.choice([120, 230, 250]), r.choice([50, 60]); k = r.random() < .6; m = r.choice([.25, .5, 3.5]); return N(r"A \(‹C_›\) nF Y capacitor is between line and earth at ‹V› V, ‹f› Hz. Find its leakage current.", 2 * pi * f * C_ * 1e-9 * V * 1e6, [f * C_ * 1e-9 * V * 1e6, 2 * pi * f * C_ * 1e-9 * V * 2e6, 2 * pi * f * C_ * 1e-9 * V * 5e5, C_ * V / 100], r"\mu A", r"\(2\pi(‹f›)(‹C_›\times10^{-9})(‹V›)=\)‹ANS›.") if k else N(r"The leakage current must stay below \(‹m›\) mA at ‹V› V, ‹f› Hz. Find the largest total Y capacitance to earth.", m * 1e-3 / (2 * pi * f * V) * 1e9, [m * 1e-3 / (f * V) * 1e9, m * 1e-3 / (2 * pi * f * V) * 5e8, m * 1e-3 / (2 * pi * f * V) * 2e9, m * 1e-3 / (2 * pi * f * V) * 1e10], "nF", r"\(\frac{‹m›\times10^{-3}}{2\pi(‹f›)(‹V›)}=\)‹ANS›.")
@c.t(7)
def attq(r):
    f, x = r.choice([150, 200, 300, 500]), r.choice([10, 15, 20, 30, 50]); v = 40 * math.log10(f / x); A = r.choice([20, 40, 50, 60]); k = r.random() < .6; return N(r"An LC filter has its corner at ‹x› kHz. Find its ideal attenuation at ‹f› kHz.", v, [v / 2, f / x, v + 20, v * 1.5], "dB", r"\(40\log_{10}\frac{‹f›}{‹x›}=\)‹ANS›.") if k else N(r"An LC filter must weaken noise at ‹f› kHz by ‹A› dB. Find its corner frequency.", f / 10 ** (A / 40), [f / 10 ** (A / 20), f / A, f / 10 ** (A / 40) / 2, f / 10 ** (A / 40) * 2], "kHz", r"\(\frac{‹f›}{10^{‹A›/40}}=\)‹ANS›.")
c.cases(7, "Which part or method fits: {}?", {"Y capacitor": "common-mode noise must return from the lines to earth", "X capacitor": "noise between the two lines above 150 kHz", "Boost PFC": "a 500 W computer supply must take a sine-shaped current", "Parallel capacitor": "a motor with a lagging sine-shaped current", "Common-mode choke": "both wires of a cable carry the same noise current"}, "The answer is: {k}.")

c.module(8, "Batteries, UPS and protection", "Batteries, UPS, protection", "Open notes on batteries and UPS systems; data sheets of protection parts", r"""
Compare battery chemistries and size a battery bank
Compute charge time, C-rate and runtime
Choose a UPS type and rating
Protect supplies with fuses, MOVs, NTCs and crowbars
""", r"""
Energy of a battery :: E=V\,C
C-rate :: \text{C-rate}=\frac{I}{C}
Battery bank :: V=n_sV_{cell},\quad C=n_pC_{cell}
Runtime :: t=\frac{V\,C\cdot DoD\cdot\eta}{P}
Peukert's law :: t=H\left(\frac{C}{I\,H}\right)^k
Charge time :: t\approx\frac{C\,(1-SoC)}{I_{ch}\,\eta_{ch}}
Internal resistance :: V=E-I\,r
UPS load :: S=\frac{P}{PF}
Fuse rating :: I_{fuse}\approx1.25\,I_{max}\ \text{or more}
Inrush with an NTC :: I_{pk}=\frac{V_m}{R_{NTC}+R_{line}}
Availability :: A=\frac{MTBF}{MTBF+MTTR}
""", r"""
Some loads must never lose power: hospitals, data centers, telephone exchanges. Batteries give the time to start a generator or to shut down safely.

# 8.1 Batteries
@Energy of a battery
where: C = capacity in ampere-hours ; E = watt-hours
@C-rate
A rate of 1C empties the battery in about one hour; 0.2C in five hours.
| Chemistry | Volts per cell | Cycles | Note
| **Lead-acid** | 2.0 | 300 to 800 | cheap, heavy; UPS, cars
| NiMH | 1.2 | 500 to 1000 | tools, toys
| **Li-ion (NMC)** | 3.6 to 3.7 | 500 to 2000 | light; needs protection
| **LiFePO₄** | 3.2 | 2000 to 6000 | safer, long life
@Battery bank
where: n_s = cells in series ; n_p = strings in parallel
@Internal resistance
where: E = voltage with no load ; r = internal resistance, which grows with age
Lead-acid batteries give less energy when they are emptied quickly:
@Peukert's law
where: H = rated discharge time (often 20 h) ; k = 1.1 to 1.3 for lead-acid, about 1.05 for lithium

# 8.2 Charging
!cccv | Constant-current, constant-voltage charge of a lithium cell. | 480
**Li-ion:** constant current to **4.2 V** per cell, then constant voltage until the current is about 0.05C. **Lead-acid:** bulk, absorption (about 2.4 V per cell), float (about 2.27 V per cell).
@Charge time
where: SoC = state of charge at the start ; \eta_{ch} = charge efficiency
A **BMS** (battery management system) watches each cell: over-voltage, under-voltage, over-current, temperature, and **balancing**. Never charge lithium cells below 0 °C, and never use a damaged or swollen cell. **Thermal runaway** is a chain reaction of heat that ends in fire.

# 8.3 Size of a battery
@Runtime
where: DoD = usable depth of discharge: about 50% for lead-acid, 80 to 90% for lithium ; \eta = efficiency of the inverter
ex: backup for 2 hours
300 W, 12 V lead-acid, DoD 50%, inverter 85%.
$ C&=\frac{300(2)}{12(0.5)(0.85)}=117.6\ \mathrm{Ah}
ans: choose 120 Ah or more

# 8.4 UPS types
!ups | The three types of UPS. | 620
| Type | Transfer time | Use
| **Offline (standby)** | 4 to 10 ms | home computers
| **Line-interactive** | 2 to 4 ms; also corrects voltage | small servers
| **Online (double conversion)** | **0 ms** | hospitals, data centers
@UPS load
where: P = real power (W) ; PF = power factor of the load ; S = needed rating (VA)
Add 20 to 25% for growth. **N + 1** redundancy means one unit more than needed.
@Availability
where: MTTR = mean time to repair

# 8.5 Protection
| Danger | Part
| Short circuit | **fuse**, breaker, electronic limit
| Lightning, surges | **MOV**, gas tube, TVS diode
| Inrush | **NTC** thermistor, relay with resistor
| Output too high (OVP) | crowbar (SCR), shutdown
| Output too low (UVP) | shutdown, reset signal
| Too hot (OTP) | thermal switch, sensor
| Wrong polarity | series diode or PMOS
@Fuse rating
where: I_{max} = highest normal current. A slow-blow (T) fuse stands the inrush.
@Inrush with an NTC
where: V_m = peak of the line. The NTC is cold (high resistance) at the start and then heats up.
An MOV wears out with each surge, so a fuse in front of it is needed. The breaking capacity of the fuse must be larger than the possible short-circuit current.

tip: Key ideas
- Series adds volts, parallel adds ampere-hours.
- Online UPS: no transfer time.
- Fuse for current, MOV for voltage, NTC for inrush.

trap:
- Using 100% of a lead-acid battery.
- Watts and volt-amperes mixed up.
- Mixing old and new cells in one bank.
- Replacing a fuse with a larger one.
""", r"""
Which UPS type has no transfer time? :: Online (double conversion) :: Offline :: Line-interactive :: Standby :: The load always runs from the inverter.
Batteries in series add their :: voltages :: ampere-hours :: weights only :: currents :: Parallel adds capacity.
What is the full-charge voltage of a usual Li-ion cell? :: 4.2 V :: 2.4 V :: 1.5 V :: 12 V :: Then constant voltage.
Which lithium type is known for safety and long life? :: LiFePO₄ :: Lithium cobalt oxide :: Lithium metal primary :: Alkaline :: 3.2 V per cell.
What does a BMS in a battery pack do? :: It protects and balances the cells :: It raises the frequency :: It cools the room :: It converts dc to ac :: Battery management system.
Peukert's law says that at high current a lead-acid battery gives :: less capacity :: more capacity :: the same capacity :: ac :: k > 1.
Which part limits the inrush current at switch-on? :: NTC thermistor :: MOV :: TVS diode :: Optocoupler :: Cold means high resistance.
Which part absorbs line surges? :: MOV :: NTC :: Schottky diode :: Inductor core :: Its resistance falls at high voltage.
What does a crowbar circuit do? :: It shorts the output when the voltage is too high :: It opens the door :: It raises the voltage :: It limits the ripple :: An SCR blows the fuse.
Why use a slow-blow fuse at the input of a supply? :: It stands the short inrush current :: It is faster :: It has no resistance :: It works as a switch :: Time-lag type.
Keeping a lead-acid battery full for months is done with :: float charge :: bulk charge :: deep discharge :: reverse charge :: About 2.27 V per cell.
Lithium cells must not be charged :: below 0 °C :: at 20 °C :: with constant current :: with a BMS :: Metallic lithium would form.
N + 1 redundancy means :: one unit more than needed :: no spare unit :: twice the needed units :: one unit in total :: One may fail.
A chain reaction of heat in a lithium cell is called :: thermal runaway :: float :: balancing :: sulfation :: It can end in fire.
A battery with a higher internal resistance gives :: a larger voltage drop under load :: a higher voltage :: more capacity :: less heat :: V = E − I r.
""")
@c.t(8)
def cap_(r):
    P_, t, V, d_, e = r.choice([100, 200, 300, 500, 800]), r.choice([.5, 1, 2, 4, 5]), r.choice([12, 24, 48]), r.choice([50, 80]), r.choice([85, 90]); v = P_ * t / (V * d_ * e / 1e4); return N(r"A backup system must give ‹P_› W for \(‹t›\) h from a ‹V› V battery. The usable depth of discharge is ‹d_›% and the inverter has ‹e›%. Find the capacity.", v, [P_ * t / V, P_ * t / V * d_ * e / 1e4, P_ * t / V / (e / 100), P_ * t / V / (d_ / 100) * .75], "Ah", r"\(\frac{‹P_›(‹t›)}{‹V›(‹d_/100›)(‹e/100›)}=\)‹ANS›.")
@c.t(8)
def rtm(r):
    V, C_, d_, e, P_ = r.choice([12, 24, 48]), r.choice([7, 9, 18, 50, 100, 200]), r.choice([50, 80]), r.choice([85, 90, 95]), r.choice([60, 100, 150, 300, 500]); v = V * C_ * d_ * e / 1e4 / P_ * 60; return N(r"A ‹V› V, ‹C_› Ah battery with ‹d_›% usable capacity feeds a ‹P_› W load through an inverter of ‹e›%. Find the runtime.", v, [V * C_ / P_ * 60, v / 60 * 10, V * C_ * d_ / 100 / P_ * 60 * 1.3, v / 2], "min", r"\(\frac{‹V›(‹C_›)(‹d_/100›)(‹e/100›)}{‹P_›}=‹v/60›\) hours. This is ‹ANS›.")
@c.t(8)
def crt(r):
    C_, x = r.choice([2.5, 3, 5, 10, 20, 50, 100]), r.choice([.1, .2, .5, 1, 2, 3]); k = r.random() < .5; return N(r"A \(‹C_›\) Ah battery is discharged at ‹x›C. Find the current.", C_ * x, [C_ / x if x != 1 else C_ / 3, C_, C_ * x * 10, C_ * x / 2], "A", r"\(‹x›(‹C_›)=\)‹ANS›.") if k else N(r"A \(‹C_›\) Ah battery gives \(‹C_*x›\) A. In how many minutes is it empty (ideal)?", 60 / x, [60 * x if x != 1 else 30, 600 / x, 30 / x, 60 / x * 1.5], "min", r"\(\frac{‹C_›}{‹C_*x›}=‹1/x›\) hours. This is ‹ANS›.")
@c.t(8)
def bnk(r):
    v, q, s, p = r.choice([(3.6, 3), (3.7, 2.6), (3.2, 100), (3.2, 50), (2, 200), (12, 100), (12, 7)]) + (r.choice([3, 4, 6, 10, 13]), r.choice([1, 2, 3, 4])); k = r.choice([0, 1, 2]); return [N(r"A pack has ‹s› cells in series and ‹p› strings in parallel (‹s›S‹p›P). Each cell has \(‹v›\) V and \(‹q›\) Ah. Find the energy.", v * q * s * p, [v * q * s, v * q * p, v * q * (s + p), v * q * s * p / 2], "Wh", r"\(‹v›(‹s›)=‹v*s›\) V and \(‹q›(‹p›)=‹q*p›\) Ah. \(‹v*s›(‹q*p›)=\)‹ANS›."), N(r"Each cell has \(‹v›\) V and \(‹q›\) Ah. Find the voltage of a ‹s›S‹p›P pack.", v * s, [v * p if p != s else v * 2 * s, v * s * p, v * (s + p), v], "V", r"Only the series cells add their voltage: \(‹v›(‹s›)=\)‹ANS›."), N(r"Each cell has \(‹v›\) V and \(‹q›\) Ah. Find the capacity of a ‹s›S‹p›P pack.", q * p, [q * s, q * s * p, q * (s + p), q / 2], "Ah", r"Only the parallel strings add their capacity: \(‹q›(‹p›)=\)‹ANS›.")][k]
@c.t(8)
def peu(r):
    C_, i, k_ = r.choice([7, 18, 50, 100, 200]), r.choice([.2, .3, .5, 1]), r.choice([1.15, 1.2, 1.25, 1.3]); i = C_ * i; v = 20 * (C_ / (i * 20)) ** k_; return N(r"A lead-acid battery has ‹C_› Ah at the 20-hour rate and a Peukert exponent of ‹k_›. Find its runtime at \(‹i›\) A.", v, [C_ / i, 20 * (C_ / (i * 20)) ** (1 / k_), v / 2, C_ / i / k_], "h", r"\(20\left(\frac{‹C_›}{‹i›(20)}\right)^{‹k_›}=\)‹ANS›.")
@c.t(8)
def chg(r):
    C_, s, i, e = r.choice([50, 100, 150, 200]), r.choice([20, 30, 40, 50]), r.choice([10, 15, 20, 30]), r.choice([85, 90, 95]); return N(r"A ‹C_› Ah battery is at ‹s›% charge. The charger gives ‹i› A, and the charge efficiency is ‹e›%. Estimate the time to a full charge.", C_ * (1 - s / 100) / (i * e / 100), [C_ / i, C_ * (s / 100) / (i * e / 100) if s != 50 else C_ / i * 1.5, C_ * (1 - s / 100) * e / 100 / i * .6, C_ / (i * e / 100) * 1.3], "h", r"\(\frac{‹C_›(1-‹s/100›)}{‹i›(‹e/100›)}=\)‹ANS›.")
@c.t(8)
def upsq(r):
    P_, pf, g = r.choice([300, 600, 900, 1200, 2000, 5000]), r.choice([.6, .7, .8, .9]), r.choice([0, 20, 25]); v = P_ / pf * (1 + g / 100); return N(r"A load takes ‹P_› W with a power factor of ‹pf›. Find the needed UPS rating‹'' if g==0 else f' with {g}% in reserve'›.", v, [P_ * pf, P_ * (1 + g / 100) if g else P_, P_ * pf * (1 + g / 100) * .8, v * 1.41], "VA", r"\(\frac{‹P_›}{‹pf›}‹'' if g==0 else '(%s)' % (1+g/100)›=\)‹ANS›.")
@c.t(8)
def inr(r):
    V, R, l = r.choice([120, 220, 230, 240]), r.choice([2.5, 5, 10, 16, 22]), r.choice([.5, 1]); Vm = V * math.sqrt(2); return N(r"A supply is switched on at the peak of a ‹V› V rms line. Its NTC has \(‹R›\ \Omega\) when cold, and the line has \(‹l›\ \Omega\). Find the inrush current.", Vm / (R + l), [V / (R + l), Vm / l, Vm / (R + l) * 2, Vm / (R + l) / 2], "A", r"\(\frac{‹V›\sqrt2}{‹R›+‹l›}=\)‹ANS›.")
@c.t(8)
def irq(r):
    E, i, m = r.choice([12.6, 12.8, 25.2, 3.7, 4.1, 51.2]), r.choice([1, 2, 5, 10, 20]), r.choice([5, 10, 20, 50]); v = E - i * m / 1e3; return N(r"A battery shows \(‹E›\) V with no load and has an internal resistance of ‹m› mΩ. How much voltage is lost inside at ‹i› A?", i * m, [m / i if i != 1 else m * 3, E / i * 10, i * m * 10, i * m / 2], "mV", r"\(‹i›(‹m›\times10^{-3})=\)‹ANS›. The battery then gives \(‹v›\) V.")
@c.t(8)
def avl(r):
    a, b = r.choice([1000, 5000, 10000, 50000, 100000]), r.choice([2, 4, 8, 24, 48]); v = b / (a + b) * 8760; return N(r"A UPS has an MTBF of ‹cm(a)› h and needs ‹b› h for a repair. How many hours of failure are expected in a year (8760 h)?", v, [v * 10, v / 2, 8760 / a, b * 8760 / a * 3], "h", r"\(A=\frac{‹a›}{‹a›+‹b›}\). \((1-A)(8760)=\)‹ANS›.")
c.cases(8, "Which UPS or battery fits: {}?", {"Online UPS": "a hospital server that can't stand any break", "Offline UPS": "a cheap backup for one home computer", "Line-interactive UPS": "a small office server with frequent low voltage", "LiFePO₄ battery": "daily solar storage for ten years", "Lead-acid battery": "the cheapest battery to start a car"}, "The best fit is the {k}.")
c.cases(8, "Which protection part fits: {}?", {"MOV": "surges on the mains line", "NTC thermistor": "the inrush current of the input capacitor", "Fuse": "a short circuit inside the supply", "Crowbar": "an output voltage that gets too high for the load", "Series PMOS": "a battery that is connected the wrong way"}, "Use the {k}.")

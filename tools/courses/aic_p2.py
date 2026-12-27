from aic_core import *
KT = 1.380649e-23 * 300

c.module(5, "Frequency response and noise", "Speed and noise", "Open analog CMOS notes; ngspice manual", r"""
Find the poles of a stage from R and C at each node
Use the Miller effect to explain a low bandwidth
Read gain and phase from an AC plot
Compute thermal, flicker and kT/C noise
""", r"""
Pole of a node :: f_p=\frac{1}{2\pi RC}
Miller capacitance :: C_{in}=C_{gs}+C_{gd}\,(1+|A_v|)
Gain at a frequency :: |A|=\frac{A_0}{\sqrt{1+(f/f_p)^2}}
Gain-bandwidth product :: GBW=A_0f_p
Transit frequency :: f_T=\frac{g_m}{2\pi(C_{gs}+C_{gd})}
Thermal noise of a resistor :: v_n=\sqrt{4kTR\,\Delta f}
Sampled noise :: v_n=\sqrt{\frac{kT}{C}}
Thermal noise of a MOSFET :: \overline{i_n^2}=4kT\gamma g_m\,\Delta f
Flicker noise :: \overline{v_n^2}=\frac{K_f}{C_{ox}WL\,f}\,\Delta f
Signal-to-noise ratio :: SNR=20\log\frac{V_{sig}}{v_n}
""", r"""
# 5.1 Every node has a pole
@Pole of a node
where: R = resistance seen from the node ; C = all capacitance at the node
The node with the **largest RC** gives the lowest pole. It is the **dominant** pole and sets the bandwidth.
@Gain at a frequency
@Gain-bandwidth product

# 5.2 Miller effect
!miller | The gate-drain capacitor looks larger at the input. | 480
@Miller capacitance
ex: the lab circuit
R_S = 10 kΩ, C_gd total = 103 fF, gain 6.13, C_gs = 59 fF.
$ C_{in}&=59+103(1+6.13)=793\ \mathrm{fF}
$ f_p&=\frac{1}{2\pi(10\,\mathrm k)(793\,\mathrm f)}=20.1\ \mathrm{MHz}
ans: 20.1 MHz by hand, 18.4 MHz in the simulator
Ways to fight it: a **cascode**, a smaller source resistance, a smaller gain in the first stage.
@Transit frequency

# 5.3 Read an AC plot
!bode | Gain and phase of a one-pole stage. | 480
- At f_p the gain is **3 dB** lower (factor 0.707) and the phase has changed by **45°**.
- After f_p the gain falls **20 dB for each decade**.
- The gain is 1 (0 dB) at about the GBW.
```
ac dec 50 1k 10g
meas ac av find vm(out) at=1k
let lim = av/sqrt(2)
meas ac f3 when vm(out)=lim fall=1
```

# 5.4 Noise
@Thermal noise of a resistor
A 1 kΩ resistor has about **4 nV/√Hz** at room temperature.
@Sampled noise
A switch and a capacitor always leave this noise. It depends only on **C**. For 1 pF it is 64 µV.
@Thermal noise of a MOSFET
where: \gamma = 2/3 for a long channel
@Flicker noise
where: K_f = a constant of the process
Flicker (1/f) noise is large at low frequency. Make **W·L larger**, or use a PMOS input.
@Signal-to-noise ratio
Noise adds as **powers**: 3 µV and 4 µV give 5 µV.

# 5.5 Input-referred noise
Divide the output noise by the gain. The **first stage** matters most, because its gain makes the noise of the later stages small.

tip: Do it like this
- List each node with its R and C, then find the largest product.
- Half the kT/C noise needs four times the capacitor.
- Print the noise with `print onoise_total`.

trap:
- Adding noise voltages directly.
- 1 + |A| forgotten in the Miller formula.
- fT of the transistor taken as the bandwidth of the circuit.
""", r"""
Which node sets the bandwidth? :: The one with the largest RC :: The one with the smallest RC :: The supply :: The input always :: Dominant pole.
At the −3 dB frequency, the gain is :: 0.707 of the low-frequency gain :: 0.5 of it :: 0.1 of it :: 1 :: 1/√2.
After one pole, the gain falls by :: 20 dB per decade :: 3 dB per decade :: 40 dB per octave :: 6 dB per decade :: Or 6 dB per octave.
Your amplifier is slow, and its source resistance is 10 kΩ. Which part is the usual cause? :: The Miller capacitance at the gate :: The body contact :: The supply wire :: The tail current :: Cgd(1+|A|).
How does a cascode make the stage faster? :: The gain at the first drain is small, so the Miller effect is small :: It doubles VDD :: It removes Cgs :: It lowers gm :: About 1.
You need half the sampled noise. How do you change C? :: Four times larger :: Two times larger :: Half :: The same :: √(kT/C).
In a switch-capacitor circuit you make R ten times larger. The total noise :: stays equal :: is ten times larger :: is √10 times larger :: becomes zero :: Bandwidth falls as the density rises.
Two noise sources give 6 µV and 8 µV. Together they give :: 10 µV :: 14 µV :: 2 µV :: 48 µV :: Root of the sum of squares.
Noise at 10 Hz is too high in your sensor amplifier. What do you do? :: Make W·L of the input pair larger :: Make L shorter :: Lower the gain of stage 1 :: Raise the clock only :: Flicker noise.
Which stage matters most for the noise of a chain? :: The first :: The last :: The middle :: The power supply :: Its gain hides the later stages.
Which analysis gives a Bode plot? :: `.ac` :: `.dc` :: `.tran` :: `.op` :: Frequency sweep.
Which analysis gives the noise? :: `.noise` :: `.dc` :: `.op` :: `.temp` :: Output and input referred.
What does `dec 50` mean in `ac dec 50 1k 10g`? :: 50 points for each decade :: 50 decades :: 50 Hz start :: 50 dB range :: Log sweep.
Your plot shows 40 dB at 1 kHz and −3 dB at 1 MHz. The GBW is about :: 100 MHz :: 1 MHz :: 40 MHz :: 3 MHz :: 100 · 1 MHz.
You read a phase of −45° more than at low frequency. You are at :: the pole :: ten times the pole :: a tenth of the pole :: the unity-gain frequency always :: One pole.
What raises fT of a transistor? :: Shorter L and more overdrive :: Longer L :: Larger W alone :: More load capacitance :: fT ~ µVov/L².
A 4 kΩ resistor has a noise density of about :: 8 nV/√Hz :: 4 nV/√Hz :: 16 nV/√Hz :: 2 nV/√Hz :: Twice that of 1 kΩ.
In the lab, C from 1 pF to 4 pF changed the noise from 64 µV to :: 32 µV :: 16 µV :: 128 µV :: 64 µV :: Half.
Your noise result ends at 1 MHz, and the circuit has 160 MHz of bandwidth. The total noise is :: too small, because the sweep stops too early :: exact :: too large :: zero :: Sweep above the bandwidth.
An amplifier with a gain of 100 has 1 mV of output noise. The input-referred noise is :: 10 µV :: 100 mV :: 1 mV :: 0.1 µV :: Divide by the gain.
How do you see the poles of a node quickly? :: Look into the node, find R to ground, multiply by its C :: Count the transistors :: Read VDD :: Measure the current only :: Time constant.
A PMOS input pair is often chosen because it has :: less flicker noise :: more flicker noise :: no thermal noise :: a larger µ :: In many processes.
You add a 100 fF probe model to a node with 1 MΩ. The new pole is near :: 1.6 MHz :: 1.6 GHz :: 1.6 kHz :: 160 MHz :: 1/(2π·1M·100f).
""")
@c.t(5)
def pole(r): R, C = r.choice([1, 5, 10, 45.5, 50, 100, 200, 500, 1000]), r.choice([50, 100, 200, 500, 1000, 2000]); f = 1 / (2 * pi * R * 1e3 * C * 1e-15); return E_(r"A node has a resistance of ‹eng(R*1e3,'Ω')› and a capacitance of ‹eng(C*1e-15,'F')› to ground. Find its pole.", f, [f * 2 * pi, f / 2 / pi, f * 10], "Hz", r"\(\frac{1}{2\pi(‹R›\times10^3)(‹C›\times10^{-15})}\) Hz. The answer is ‹ANS›.")
@c.t(5)
def mil(r):
    a, cg, cd, R = r.choice([5, 8, 10, 20, 40]), r.choice([40, 50, 80, 90]), r.choice([5, 10, 20, 50]), r.choice([1, 5, 10, 20]); C = cg + cd * (1 + a); k = r.random() < .5; return E_(r"A stage has a gain of −‹a›, \(C_{gs}\) = ‹cg› fF and \(C_{gd}\) = ‹cd› fF. Find its input capacitance.", C * 1e-15, [(cg + cd) * 1e-15, (cg + cd * a * 2) * 1e-15, cd * (1 + a) * .7 * 1e-15], "F", r"\(‹cg›+‹cd›(1+‹a›)\) fF. The answer is ‹ANS›.") if k else E_(r"A stage has a gain of −‹a›, \(C_{gs}\) = ‹cg› fF and \(C_{gd}\) = ‹cd› fF. The source has ‹R› kΩ. Find the input pole.", 1 / (2 * pi * R * 1e3 * C * 1e-15), [1 / (2 * pi * R * 1e3 * (cg + cd) * 1e-15), 1 / (R * 1e3 * C * 1e-15), 1 / (4 * pi * R * 1e3 * C * 1e-15)], "Hz", r"\(C_{in}=‹cg›+‹cd›(1+‹a›)=‹C›\ \mathrm{fF}\). \(\frac{1}{2\pi(‹R›\,\mathrm k)(‹C›\,\mathrm f)}\) Hz. The answer is ‹ANS›.")
@c.t(5)
def ktc(r):
    C, k = r.choice([.1, .25, .5, 1, 2, 4, 5, 10]), r.random() < .6; v = math.sqrt(KT / (C * 1e-12)); T = r.choice([20, 30, 50, 100, 200]); return E_(r"A switch samples a voltage on ‹eng(C*1e-12,'F')› at 300 K. Find the rms noise. Use kT = 4.14×10⁻²¹ J.", v, [v * 2, v / 2, v * 3], "V", r"\(\sqrt{\frac{4.14\times10^{-21}}{‹C›\times10^{-12}}}\) V. The answer is ‹ANS›.") if k else E_(r"The sampled noise must be at most ‹T› µV rms at 300 K. Find the smallest capacitor. Use kT = 4.14×10⁻²¹ J.", KT / (T * 1e-6) ** 2, [KT / (T * 1e-6) ** 2 * 4, KT / (T * 1e-6) ** 2 / 4, KT / (T * 1e-6) ** 2 * 2], "F", r"\(\frac{4.14\times10^{-21}}{(‹T›\times10^{-6})^2}\) F. The answer is ‹ANS›.")
@c.t(5)
def rn(r): R, B = r.choice([.1, 1, 4, 10, 50, 100]), r.choice([1, 10, 100, 1000]); v = math.sqrt(4 * KT * R * 1e3 * B * 1e3); return E_(r"Find the rms thermal noise of ‹eng(R*1e3,'Ω')› in a bandwidth of ‹eng(B*1e3,'Hz')›. Use 4kT = 1.66×10⁻²⁰ J.", v, [v / 2, v * 2, v * math.sqrt(10)], "V", r"\(\sqrt{1.66\times10^{-20}(‹R›\times10^3)(‹B›\times10^3)}\) V. The answer is ‹ANS›.")
@c.t(5)
def rss(r): a, b = r.choice([(3, 4), (6, 8), (5, 12), (10, 10), (20, 5), (30, 40), (8, 15), (12, 9)]); G = r.choice([10, 20, 50, 100]); k = r.random() < .5; v = math.hypot(a, b); return N(r"Two noise sources that are not related give ‹a› µV and ‹b› µV rms at the output. Find the total.", v, [a + b, abs(a - b) or 5, (a + b) / 2], "\\mu V", r"\(\sqrt{‹a›^2+‹b›^2}\) µV. The answer is ‹ANS›.") if k else N(r"Two noise sources that are not related give ‹a› µV and ‹b› µV rms at the output of an amplifier with a gain of ‹G›. Find the total input-referred noise.", v / G, [(a + b) / G, v * G, v], "\\mu V", r"\(\sqrt{‹a›^2+‹b›^2}=‹v›\) µV. \(\frac{‹v›}{‹G›}\) µV. The answer is ‹ANS›.")
@c.t(5)
def bw(r): A, G = r.choice([20, 40, 50, 80, 100, 200]), r.choice([10, 20, 50, 100, 160]); k = r.random() < .5; return E_(r"An OTA has a DC gain of ‹A› and a GBW of ‹G› MHz. Find its −3 dB bandwidth.", G * 1e6 / A, [G * 1e6 * A, G * 1e6 / A / 2 / pi, G * 1e6 / A * 1.414], "Hz", r"\(\frac{‹G›\times10^6}{‹A›}\) Hz. The answer is ‹ANS›.") if k else N(r"An amplifier has a DC gain of ‹A› and one pole at 1 MHz. Find its gain at ‹G› MHz.", A / math.sqrt(1 + G * G), [A / (1 + G) * 2, A * .707, A / math.sqrt(1 + G * G) * 3], "", r"\(\frac{‹A›}{\sqrt{1+(‹G›)^2}}\). The answer is ‹ANS›.")
c.cases(5, "Which noise is this: {}?", {"Thermal noise": "it is flat with frequency and grows with resistance", "Flicker noise": "it is largest at 1 Hz and falls as the frequency rises|it gets smaller when you make W times L larger", "kT/C noise": "it stays on a capacitor after a switch opens", "Shot noise": "it comes from the current across a pn junction, one charge at a time"}, "It is {k}.")
c.cases(5, "What do you change to fix this: {}?", {"Add a cascode": "the input capacitance is large because of the gain from gate to drain", "Raise gm": "the GBW is too low, and the load capacitor cannot change", "Make C larger": "the sampled noise is two times too high", "Make W and L larger": "the noise below 1 kHz is too high", "Lower the node resistance": "a bias node with 1 MΩ makes an extra pole at a low frequency"}, "The fix is: {k}.")

c.module(6, "Operational amplifier design", "Op-amp design", "Open analog CMOS notes", r"""
Explain each part of a two-stage op-amp
Choose the Miller capacitor and the nulling resistor
Read the phase margin and make the loop stable
Go from a specification to transistor sizes
""", r"""
DC gain of two stages :: A_0=g_{m1}R_1\,g_{m6}R_2
Unity-gain frequency :: f_u=\frac{g_{m1}}{2\pi C_C}
Second pole :: f_{p2}\approx\frac{g_{m6}}{2\pi C_L}
Right-half-plane zero :: f_z=\frac{g_{m6}}{2\pi C_C}
Nulling resistor :: R_Z=\frac{1}{g_{m6}}
Phase margin :: PM=180^\circ+\angle A(f_u)
Slew rate :: SR=\frac{I_{tail}}{C_C}
Closed-loop gain :: A_{CL}=\frac{A_0}{1+A_0\beta}
Gain error :: \varepsilon\approx\frac{1}{A_0\beta}
Power :: P=V_{DD}\,I_{total}
""", r"""
# 6.1 Two stages
!opamp | Two-stage op-amp with Miller compensation. | 540
- **Stage 1:** differential pair with a current-mirror load.
- **Stage 2:** common source M6 with a current source M7.
- **C_C and R_Z:** make the loop stable.
@DC gain of two stages
where: R_1 = r_{o2} ∥ r_{o4} ; R_2 = r_{o6} ∥ r_{o7}

# 6.2 Why it can oscillate
In feedback, the amplifier oscillates if the phase has turned by 180° while the gain is still above 1.
@Phase margin
| Phase margin | Step response
| below 45° | much ringing
| 60° | small overshoot, fast (usual goal)
| 90° | no overshoot, slow
!margin | Phase margin on the AC plot. | 480

# 6.3 Compensation
**C_C** moves the first pole down and the second pole up (**pole splitting**).
@Unity-gain frequency
@Second pole
@Right-half-plane zero
This zero is bad: it lifts the gain **and** lowers the phase. A resistor in series with C_C removes it:
@Nulling resistor
A larger R_Z moves the zero to the left half plane, where it **adds** phase.
Rule of thumb: make f_p2 at least **2.2 times** f_u for a margin near 60°.

# 6.4 The lab op-amp
| C_C | R_Z | f_u | Phase margin
| 1 pF | 1 Ω | 77.6 MHz | 20°
| 2 pF | 1 Ω | 52.3 MHz | 36°
| 3 pF | 400 Ω | 37.5 MHz | 61°
| 3 pF | 700 Ω | 38.5 MHz | 72°
You pay for stability with **speed**.

# 6.5 Other specifications
@Slew rate
@Closed-loop gain
where: \beta = feedback factor, 1 for a buffer
@Gain error
ex: a buffer with 0.05% error
$ A_0&\ge\frac{1}{0.0005}=2000
ans: 2000, or 66 dB
@Power

# 6.6 Other op-amps
| Type | Good for
| Five-transistor OTA | simple, low power, gain near 40 dB
| Telescopic cascode | high gain and speed, small swing
| Folded cascode | wide input range
| Two-stage | large output swing, drives more load

tip: Do it like this
- Measure the phase margin in an **open-loop** AC test with a DC feedback path.
- Change C_C first, then R_Z.
- Test the step response in `.tran` too.

trap:
- Phase margin read at the −3 dB frequency. Read it at f_u.
- The load capacitor forgotten in the test.
- An op-amp stable at gain 10 but not as a buffer. The buffer is the hardest case.
""", r"""
At which frequency do you read the phase margin? :: Where the gain is 1 (0 dB) :: At the −3 dB frequency :: At 1 kHz :: At the zero :: Unity-gain frequency.
The simulator shows a phase of −120° where the gain is 0 dB. The phase margin is :: 60° :: 120° :: −60° :: 30° :: 180 − 120.
Your op-amp rings for a long time after a step. What is the likely cause? :: The phase margin is too small :: The gain is too low :: The slew rate is too high :: The noise is too low :: Below 45°.
What do you change first to raise the phase margin? :: A larger CC :: A larger CL :: A smaller gm6 :: A higher VDD :: fu falls.
What is the price of a larger CC? :: Lower speed :: Lower DC gain :: More current :: More noise at DC only :: fu = gm1/2πCC.
What does the resistor in series with CC do? :: Moves the zero :: Sets the tail current :: Loads the output :: Heats the chip :: RZ = 1/gm6 cancels it.
Which closed-loop gain is the hardest for stability? :: 1 (a buffer) :: 10 :: 100 :: 1000 :: The most feedback.
The load capacitor becomes three times larger. The phase margin :: becomes smaller :: becomes larger :: stays equal :: becomes 180° :: fp2 moves down.
Which part gives the first stage a single output? :: The current-mirror load :: CC :: The tail source :: M7 :: Differential to single.
In a two-stage op-amp, what limits the slew rate at the first node? :: Tail current and CC :: gm6 and CL only :: RZ :: VDD :: Itail/CC.
A buffer has an open-loop gain of 1000. Its gain error is about :: 0.1% :: 1% :: 10% :: 0.001% :: 1/A.
Which structure has a wide input range and one stage? :: Folded cascode :: Telescopic :: Two-stage Miller :: Source follower :: Popular OTA.
Which structure gives the largest output swing? :: Two-stage :: Telescopic :: Triple cascode :: Simple diode load :: Only two devices at the output.
In the open-loop test, what does the very large inductor or RC in the feedback do? :: Closes the loop for DC and opens it for AC :: Adds gain :: Makes noise :: Protects the chip :: It fixes the bias.
Your AC test shows a gain of 0.001 at all frequencies. What do you check first? :: The bias point: a device is out of saturation :: CL :: The number of points :: The plot color :: Use `op`.
What happens without any CC? :: Two close poles and a low phase margin :: A perfect amplifier :: No gain :: No current :: Needs compensation.
What does pole splitting mean? :: One pole goes down and the other goes up :: Both poles go to zero :: The poles become zeros :: A pole is cut in two equal parts :: Effect of CC.
Which test shows overshoot directly? :: A step in `.tran` with feedback :: `.op` :: `.dc` of VDD :: `.noise` :: Time domain.
You must halve the power. What is the first thing that gets worse? :: Speed :: Area :: Pin count :: VT :: gm falls with current.
The first pole of the lab op-amp is very low because :: CC is multiplied by the gain of stage 2 :: CL is large :: RZ is small :: the tail is large :: Miller effect used on purpose.
A specification says "PM at least 60° in all corners". What do you simulate? :: Slow, typical and fast models, low and high temperature and supply :: One nominal run :: Only 27 °C :: Only the layout colors :: PVT corners.
Which size do you raise to push the second pole up? :: W/L of M6 (more gm6) :: L of M6 :: CL :: RZ to infinity :: gm6/CL.
An op-amp needs f_u = 40 MHz with CC = 3 pF. gm1 is about :: 750 µS :: 75 µS :: 7.5 mS :: 120 µS :: 2π·40M·3p.
""")
@c.t(6)
def pm(r):
    p, k = r.choice([-160, -152, -144, -135, -130, -119, -112, -108, -100, -95]), r.random() < .5; v = 180 + p; w = "too small, it rings" if v < 45 else "a good value" if v < 80 else "very stable, but slow"; return N(r"The phase is ‹p›° at the frequency where the gain is 0 dB. Find the phase margin.", v, [-p, 90 + p if 90 + p > 0 else 90 - v, v + 45], r"^\circ", r"\(180-‹-p›\) degrees. The answer is ‹ANS›.") if k else Mc(r"The phase is ‹p›° at the frequency where the gain is 0 dB. What do you say about the phase margin?", ["‹v›°: ‹w›", *[f"{a}°: {b}" for a, b in ((v, "too small, it rings"), (v, "a good value"), (v, "very stable, but slow"), (-p, "very stable, but slow")) if b != w][:3]], r"\(PM=180-‹-p›=‹v›\) degrees. Below 45° it rings, and about 60° is the usual goal.")
@c.t(6)
def fu(r): g, C = r.choice([200, 300, 500, 750, 1000]), r.choice([.5, 1, 2, 3, 4, 5]); f = g * 1e-6 / (2 * pi * C * 1e-12); k = r.random() < .5; F_ = r.choice([5, 10, 20, 40, 50]); return E_(r"A two-stage op-amp has \(g_{m1}\) = ‹g› µS and \(C_C\) = ‹C› pF. Find the unity-gain frequency.", f, [f * 2 * pi, f / 2, f * 3], "Hz", r"\(\frac{‹g›\,\mu}{2\pi(‹C›\,\mathrm p)}\) Hz. The answer is ‹ANS›.") if k else E_(r"A two-stage op-amp has \(g_{m1}\) = ‹g› µS. Which \(C_C\) gives a unity-gain frequency of ‹F_› MHz?", g * 1e-6 / (2 * pi * F_ * 1e6), [g * 1e-6 / (F_ * 1e6), g * 1e-6 / (4 * pi * F_ * 1e6), g * 1e-6 / (2 * pi * F_ * 1e6) * 3], "F", r"\(\frac{‹g›\,\mu}{2\pi(‹F_›\times10^6)}\) F. The answer is ‹ANS›.")
@c.t(6)
def rz(r): g, C, k = r.choice([1, 1.25, 2, 2.5, 4, 5]), r.choice([1, 2, 3, 5]), r.random() < .5; return E_(r"M6 of a two-stage op-amp has \(g_{m6}\) = ‹g› mS. Which \(R_Z\) removes the right-half-plane zero?", 1 / (g * 1e-3), [2 / (g * 1e-3), .1 / (g * 1e-3), 1 / (2 * pi * g * 1e-3)], "Ω", r"\(\frac{1}{‹g›\,\mathrm m}\) Ω. The answer is ‹ANS›.") if k else E_(r"A two-stage op-amp has \(g_{m6}\) = ‹g› mS, \(C_C\) = ‹C› pF and no \(R_Z\). Find the frequency of its zero.", g * 1e-3 / (2 * pi * C * 1e-12), [g * 1e-3 / (C * 1e-12), g * 1e-3 / (4 * pi * C * 1e-12), g * 1e-3 / (2 * pi * C * 1e-12) * 4], "Hz", r"\(\frac{‹g›\,\mathrm m}{2\pi(‹C›\,\mathrm p)}\) Hz. The answer is ‹ANS›.")
@c.t(6)
def ag(r): a, b = r.choice([40, 50, 60, 80, 100]), r.choice([20, 30, 40, 50]); return N(r"The first stage of an op-amp has a gain of ‹a› and the second stage ‹b›. Find the total gain in dB.", 20 * math.log10(a * b), [20 * math.log10(a + b), 10 * math.log10(a * b), a * b / 20], "dB", r"\(20\log(‹a›\times‹b›)=20\log(‹a*b›)\) dB. The answer is ‹ANS›.", 3)
@c.t(6)
def ger(r):
    A, b, k = r.choice([500, 1000, 2000, 4000, 5000]), r.choice([1, .5, .2, .1]), r.random() < .5; e = 100 / (1 + A * b); g = r.choice([.05, .1, .2, .5, 1]); return N(r"An op-amp has a DC gain of ‹cm(A)› and a feedback factor of ‹b›. Find the gain error.", e, [100 / A if b != 1 else 200 / A, e * 10, 100 * b / A * 3], r"\%", r"\(\frac{100}{1+‹A›(‹b›)}\). The answer is ‹ANS›.", 3) if k else N(r"A circuit with a feedback factor of ‹b› needs a gain error of at most ‹g›%. Find the smallest open-loop gain.", 100 / g / b, [100 / g * b if b != 1 else 10 / g, 10 / g / b, 200 / g / b], "", r"\(A_0\approx\frac{1}{‹g/100›(‹b›)}\). The answer is ‹ANS›.", 3)
@c.t(6)
def pw(r): a, b, v = r.choice([20, 50, 100, 150]), r.choice([100, 200, 300, 400]), r.choice([1.2, 1.8, 3.3]); return E_(r"An op-amp uses ‹a› µA in the bias branch, ‹a› µA in the tail and ‹b› µA in the output stage from ‹v› V. Find its power.", (2 * a + b) * 1e-6 * v, [(a + b) * 1e-6 * v, b * 1e-6 * v, (2 * a + b) * 1e-6 * v * v], "W", r"\(‹v›(‹a›+‹a›+‹b›)\) µW. The answer is ‹ANS›.")
@c.t(6)
def p2(r): g, C, f = r.choice([1, 2, 3, 4]), r.choice([1, 2, 5, 10]), r.choice([10, 20, 30, 40]); fp = g * 1e-3 / (2 * pi * C * 1e-12) / 1e6; x = fp / f; ok = x >= 2.2; assert abs(x - 2.2) > .15; return Mc(r"An op-amp has \(g_{m6}\) = ‹g› mS, \(C_L\) = ‹C› pF and \(f_u\) = ‹f› MHz. Is the second pole far enough for a margin near 60° (at least 2.2 times \(f_u\))?", ["‹'Yes' if ok else 'No'›, the ratio is ‹f'{x:.3g}'›", "‹'No' if ok else 'Yes'›, the ratio is ‹f'{x:.3g}'›", "‹'No' if ok else 'Yes'›, the ratio is ‹f'{1/x:.3g}'›", "‹'Yes' if ok else 'No'›, the ratio is ‹f'{x*2*pi:.3g}'›"], r"\(f_{p2}=\frac{‹g›\,\mathrm m}{2\pi(‹C›\,\mathrm p)}=‹fp›\) MHz. \(\frac{‹fp›}{‹f›}=‹x›\).")
c.cases(6, "What do you change first in a two-stage op-amp: {}?", {"Raise CC": "the phase margin is 20°, and you have speed to spare", "Add RZ": "the right-half-plane zero lowers the phase near fu", "Raise the tail current": "the slew rate is too low", "Raise W/L of M6": "the second pole is too low for your load capacitor", "Raise L of the first stage": "the DC gain is 6 dB too low"}, "The first change is: {k}.")
c.cases(6, "Which simulation answers this question: {}?", {"AC analysis": "what is the phase margin?|what is the unity-gain frequency?", "Transient analysis": "how much overshoot does a step have?|what is the slew rate?", "Operating point": "are all transistors in saturation?|how much current does it use?", "DC sweep": "over which input range does the buffer follow?|what is the output swing?", "Noise analysis": "what is the input-referred noise?", "Monte Carlo": "how does the offset spread over 200 chips?"}, "Use: {k}.")

c.module(7, "Bandgap references and regulators", "Bandgap, LDO", "Open analog CMOS notes", r"""
Explain how a bandgap cancels temperature
Choose the resistor ratio for a flat curve
Compute temperature coefficient, dropout and regulation
Find startup and stability problems of references and LDOs
""", r"""
Thermal voltage :: V_T=\frac{kT}{q}=25.9\ \text{mV at 300 K}
PTAT voltage :: \Delta V_{BE}=V_T\ln N
Bandgap voltage :: V_{ref}=V_{BE}+\frac{R_2}{R_1}V_T\ln N
Current of the core :: I=\frac{V_T\ln N}{R_1}
Resistor ratio for a flat curve :: \frac{R_2}{R_1}=\frac{|dV_{BE}/dT|}{(k/q)\ln N}
Temperature coefficient (box) :: TC=\frac{V_{max}-V_{min}}{V_{ref}\,(T_{max}-T_{min})}\times10^6
LDO output :: V_{out}=V_{ref}\left(1+\frac{R_1}{R_2}\right)
Dropout :: V_{DO}=I\,R_{on}
LDO efficiency :: \eta=\frac{V_{out}}{V_{in}}\cdot\frac{I_{out}}{I_{out}+I_Q}
Load regulation :: \Delta V_{out}=\Delta I\,R_{out}
""", r"""
# 7.1 The idea
!bg | A falling and a rising voltage add to a flat one. | 480
- The **V_BE** of a bipolar transistor falls about **2 mV/°C** (CTAT).
- The **difference** of two V_BE at different current densities rises with temperature (PTAT).
@Thermal voltage
@PTAT voltage
where: N = ratio of the emitter areas (or of the currents)
@Bandgap voltage
The sum is flat near **1.2 V**, close to the bandgap of silicon at 0 K. That gives the name.
@Resistor ratio for a flat curve

# 7.2 The lab circuit
!bgckt | Bandgap core with an op-amp. | 480
The op-amp makes the two nodes A and B equal. Then R_1 has ΔV_BE across it.
@Current of the core
ex: the lab values
N = 8, R_1 = 5.4 kΩ.
$ \Delta V_{BE}&=25.9\ln8=53.9\ \mathrm{mV}
$ I&=\frac{53.9\,\mathrm m}{5.4\,\mathrm k}=9.97\ \mu\mathrm A
ans: about 10 µA in each branch
| R_2 | V at −40 °C | V at 27 °C | V at 125 °C
| 40 kΩ | 1.111 | 1.096 | 1.068 (falls)
| 48 kΩ | 1.173 | 1.174 | 1.173 (flat)
| 55 kΩ | 1.226 | 1.243 | 1.264 (rises)
**Falls with T? Make R_2 larger. Rises? Make it smaller.**
@Temperature coefficient (box)
The unit is ppm/°C. The box method uses the largest and smallest value in the range.

# 7.3 Startup
The circuit has **two** stable states: the right one and **zero current**. Without a **startup circuit** it may stay at 0 V. Always simulate the supply ramp in `.tran`.

# 7.4 The LDO regulator
!ldo | Low-dropout regulator. | 460
@LDO output
where: R_1 = upper resistor ; R_2 = lower resistor
@Dropout
where: R_{on} = resistance of the pass transistor in triode
@LDO efficiency
where: I_Q = own current of the regulator
@Load regulation
**PSRR** tells how well it removes the noise of the supply. The **output capacitor** and its ESR affect the stability, so read the data sheet.

tip: Do it like this
- Sweep temperature with `dc temp -40 125 1`.
- Trim R_2 (or R_1) to center the curve.
- Test startup, line and load steps.

trap:
- The two inputs of the op-amp exchanged: positive feedback wins.
- V_T of the MOSFET mixed up with kT/q.
- V_in − V_out smaller than the dropout.
""", r"""
VBE of a bipolar transistor changes by about :: −2 mV/°C :: +2 mV/°C :: −20 mV/°C :: 0 :: CTAT.
What does PTAT mean? :: Proportional to absolute temperature :: Power through all transistors :: Positive test at trim :: A type of package :: It rises with T.
A first-order bandgap voltage is near :: 1.2 V :: 0.6 V :: 1.8 V :: 2.5 V :: Bandgap of silicon.
Your Vref falls from −40 °C to 125 °C. What do you do? :: Raise R2/R1 :: Lower R2/R1 :: Lower N :: Raise VDD :: More PTAT.
Your Vref rises over the whole range. What do you do? :: Lower R2/R1 :: Raise R2/R1 :: Raise N :: Add a load :: Less PTAT.
Your Vref stays at 0 V in a transient simulation of the supply. What is missing? :: The startup circuit :: A larger R1 :: A second bandgap :: More noise :: Zero is a stable state.
A well-trimmed curve looks like :: a low arch :: a straight falling line :: a straight rising line :: a sine wave :: Second-order curvature.
Why do designers use N = 8 with a layout of 3 by 3 devices? :: One device sits in the middle of the eight :: It is cheap :: 9 is a round number :: The rule requires it :: Common centroid.
Which command sweeps the temperature in ngspice? :: `dc temp -40 125 1` :: `ac dec 10 1 100` :: `tran 1n 1u` :: `op` :: DC sweep of temp.
At 27 °C, kT/q is about :: 26 mV :: 0.45 V :: 60 mV :: 1.2 V :: Thermal voltage.
Which regulator needs only a small VIN − VOUT? :: LDO :: Zener with a large resistor :: Boost :: Charge pump :: Low dropout.
What is the pass device of many LDOs? :: A PMOS :: A resistor :: A diode :: A crystal :: Low dropout with the gate near ground.
VIN = 3.3 V, VOUT = 1.8 V. The best possible efficiency of an LDO is about :: 55% :: 95% :: 80% :: 30% :: 1.8/3.3.
An LDO oscillates with your new output capacitor. What do you read first? :: The capacitor and ESR range in the data sheet :: The color code :: The package size :: The price :: Stability.
PSRR of 60 dB means that 100 mV of supply ripple becomes :: 0.1 mV :: 1 mV :: 10 mV :: 6 mV :: Divide by 1000.
What does the op-amp in the bandgap core do? :: Makes two nodes equal :: Heats Q2 :: Drives the pad :: Stores the voltage :: So ΔVBE is across R1.
Both op-amp inputs were exchanged in your bandgap. What happens? :: The loop has net positive feedback and goes to a rail :: Nothing :: The TC becomes zero :: The noise falls :: Check the signs.
Which resistor property cancels in Vref? :: The absolute value, because only the ratio counts :: The noise :: The length :: The number of contacts :: R2/R1.
Which test shows the load regulation? :: Vout while the load current changes :: Vout against temperature :: Vout against time at no load :: Input current at 0 V :: ΔV for ΔI.
Which test shows the line regulation? :: Vout while VIN changes :: Vout while the load changes :: Noise at 1 Hz :: Startup time :: ΔVout/ΔVin.
A battery device sleeps most of the time. Which LDO value matters most? :: Quiescent current :: Maximum current :: Package color :: Slew rate of the clock :: IQ.
The reference changes by 3 mV over 165 °C around 1.2 V. This is about :: 15 ppm/°C :: 150 ppm/°C :: 1.5 ppm/°C :: 3000 ppm/°C :: 3m/(1.2·165).
Which parasitic device gives the bipolar transistor in a CMOS process? :: Vertical PNP: p+, n-well, substrate :: Poly diode :: Metal fuse :: NMOS gate :: Collector at ground.
""")
@c.t(7)
def dvb(r): n_, T, k = r.choice([4, 8, 10, 16, 24]), r.choice([233, 273, 300, 350, 398]), r.random() < .5; v = 8.617e-5 * T * math.log(n_) * 1e3; R = r.choice([1, 2.7, 5.4, 10, 27]); return N(r"Two bipolar transistors carry equal currents. Their areas have a ratio of 1:‹n_›. Find \(\Delta V_{BE}\) at ‹T› K. Use k/q = 0.0862 mV/K.", v, [.0862 * T, .0862 * T * n_ / 2, v / 2.303], "mV", r"\(0.0862(‹T›)\ln‹n_›\) mV. The answer is ‹ANS›.", 3) if k else E_(r"A bandgap core has N = ‹n_› and \(R_1\) = ‹R› kΩ. Find the current of one branch at 300 K. Use kT/q = 25.85 mV.", 25.85e-3 * math.log(n_) / (R * 1e3), [25.85e-3 / (R * 1e3), .7 / (R * 1e3), 25.85e-3 * math.log(n_) / (R * 1e3) * 2], "A", r"\(\frac{25.85\ln‹n_›}{‹R›}\) µA. The answer is ‹ANS›.")
@c.t(7)
def rr(r): n_, s = r.choice([8, 10, 16, 24]), r.choice([1.5, 1.6, 1.7, 1.8, 2]); v = s / (.0862 * math.log(n_)); return N(r"\(V_{BE}\) falls by ‹s› mV/°C, and N = ‹n_›. Find the ratio \(R_2/R_1\) for a flat bandgap. Use k/q = 0.0862 mV/K.", v, [s / .0862, v / 2, s * math.log(n_) / .862], "", r"\(\frac{‹s›}{0.0862\ln‹n_›}\). The answer is ‹ANS›.", 3)
@c.t(7)
def vrf(r): vb, k_, n_ = r.choice([.62, .65, .68, .7]), r.choice([8, 9, 9.5, 10]), r.choice([8, 8, 10]); return N(r"A bandgap has \(V_{BE}\) = ‹vb› V, \(R_2/R_1\) = ‹k_› and N = ‹n_› at 300 K (kT/q = 25.85 mV). Find \(V_{ref}\).", vb + k_ * .02585 * math.log(n_), [vb + .02585 * math.log(n_), vb + k_ * .02585, k_ * .02585 * math.log(n_)], "V", r"\(‹vb›+‹k_›(0.02585)\ln‹n_›\) V. The answer is ‹ANS›.")
@c.t(7)
def tc(r): a, d_, (lo, hi) = r.choice([1.2, 1.174, 1.25, .6, 2.5]), r.choice([1, 2, 3, 5, 8, 12]), r.choice([(-40, 125), (0, 70), (-40, 85)]); v = d_ * 1e-3 / (a * (hi - lo)) * 1e6; return N(r"A reference of ‹a› V changes by ‹d_› mV in total from ‹str(lo)› to ‹hi› °C. Find its temperature coefficient in ppm/°C.", v, [d_ * 1e3 / a, d_ * 1e3 / (hi - lo) * a * 2, v * 10], "", r"\(\frac{‹d_›\times10^{-3}}{‹a›(‹hi-lo›)}\times10^6\). The answer is ‹ANS›.", 3)
@c.t(7)
def ldo(r):
    vr, vo = r.choice([1.2, 1.25, .6, .8]), r.choice([1.5, 1.8, 2.5, 3.3]); R2 = r.choice([10, 20, 100]); R1 = round(R2 * (vo / vr - 1), 3); k = r.random() < .5; return N(r"An LDO has \(V_{ref}\) = ‹vr› V, an upper resistor of ‹R1› kΩ and a lower resistor of ‹R2› kΩ. Find its output voltage.", vo, [vr * (1 + R2 / R1), vr * R1 / R2, vo + vr], "V", r"\(‹vr›\left(1+\frac{‹R1›}{‹R2›}\right)\) V. The answer is ‹ANS›.") if k else N(r"An LDO with \(V_{ref}\) = ‹vr› V must give ‹vo› V. The lower resistor is ‹R2› kΩ. Find the upper resistor.", R1, [R2 * vo / vr, R2 / (vo / vr - 1), R2 * vr / vo], "k\\Omega", r"\(‹R2›\left(\frac{‹vo›}{‹vr›}-1\right)\) kΩ. The answer is ‹ANS›.", 3)
@c.t(7)
def drp(r):
    vi, vo, I_, R = r.choice([3.3, 3.6, 5]), r.choice([1.8, 2.5, 3, 3.3]), r.choice([50, 100, 200, 300, 500]), r.choice([.3, .5, 1, 1.5]); assert vi > vo + .2; k = r.randint(0, 2); d_ = I_ * R; return [N(r"The pass transistor of an LDO has an on resistance of ‹R› Ω. Find the dropout voltage at ‹I_› mA.", d_, [d_ / 10, I_ / R if R != 1 else d_ * 3, d_ * 2], "mV", r"\(‹I_›(‹R›)\) mV. The answer is ‹ANS›."), N(r"An LDO makes ‹vo› V from ‹vi› V at ‹I_› mA. Find the heat in the pass transistor.", (vi - vo) * I_, [vi * I_, vo * I_, (vi - vo) * I_ / 2], "mW", r"\((‹vi›-‹vo›)(‹I_›)\) mW. The answer is ‹ANS›."), N(r"An LDO makes ‹vo› V from ‹vi› V. Find its efficiency (neglect its own current).", vo / vi * 100, [(vi - vo) / vi * 100, vi / vo * 50, 90 if vo / vi < .8 else 60], r"\%", r"\(\frac{‹vo›}{‹vi›}\times100\). The answer is ‹ANS›.")][k]
c.cases(7, "The curve of your bandgap looks like this. What do you do: {}?", {"Raise R2/R1": "1.111 V at −40 °C and 1.068 V at 125 °C|it falls all the way", "Lower R2/R1": "1.226 V at −40 °C and 1.264 V at 125 °C|it rises all the way", "Add a startup circuit": "0 V at all temperatures after the supply rises", "Keep it": "a low arch: 1.173 V at both ends and 1.175 V in the middle", "Exchange the op-amp inputs": "the output goes to VDD at once and stays there, although the current is right in the hand calculation"}, "You should do this: {k}.")
c.cases(7, "Which specification of a regulator is this: {}?", {"Dropout voltage": "the smallest VIN − VOUT at which it still regulates", "Load regulation": "the output falls 5 mV when the load goes from 0 to 100 mA", "Line regulation": "the output changes 2 mV when the input goes from 3 to 5 V", "PSRR": "100 mV of ripple at the input becomes 0.1 mV at the output", "Quiescent current": "the chip itself uses 25 µA without load"}, "It is the: {k}.")

c.module(8, "Layout, matching and simulation", "Layout and checks", "Open analog layout notes; KLayout and Magic manuals", r"""
Draw layouts that match
Compute mismatch with the Pelgrom law
Run the checks: DRC, LVS and parasitic extraction
Test a design in corners and Monte Carlo runs
""", r"""
Pelgrom law :: \sigma(\Delta V_T)=\frac{A_{VT}}{\sqrt{WL}}
Area for a wanted offset :: WL=\left(\frac{A_{VT}}{\sigma}\right)^2
Three-sigma offset :: V_{OS}=3\,\sigma(\Delta V_T)
Gradient error :: \Delta P=g\,(x_A-x_B)
Voltage drop of a wire :: V=I\,R_s\frac LW
Width for the current limit :: W=\frac{I}{J_{max}}
Number of vias :: n=\frac{I}{I_{via}}
Corner count :: n=n_{process}\times n_{VDD}\times n_{temp}
""", r"""
# 8.1 Why equal devices are not equal
- **Random** differences: dopant atoms, edges. Larger area helps.
- **Systematic** differences: gradients over the chip, etching, stress. Good layout helps.
@Pelgrom law
where: A_{VT} = matching constant, about 3 to 5 mV·µm in 0.18 µm ; WL = gate area in µm²
@Area for a wanted offset
**Half the offset needs four times the area.**
@Three-sigma offset

# 8.2 Matching rules
!centroid | Common centroid cancels a gradient. | 480
@Gradient error
where: x_A,\ x_B = centers of the devices
| Rule | Reason
| same size, same direction | same process error
| unit devices | ratios by counting
| interdigitate or common centroid | cancels gradients
| dummies at both ends | same etching
| same temperature | keep away from power devices
| symmetric wires | same parasitics
| guard ring | keeps out substrate noise

# 8.3 Wires
@Voltage drop of a wire
@Width for the current limit
where: J_{max} = limit in mA for each µm of width (electromigration)
@Number of vias

# 8.4 The checks
!flow | From schematic to tapeout. | 540
| Check | Question | Free tool
| DRC | Does the layout follow the rules? | Magic, KLayout
| LVS | Is the layout the same circuit as the schematic? | Netgen, KLayout
| PEX | What R and C do the wires add? | Magic
| Post-layout simulation | Does it still meet the specification? | ngspice
Typical LVS errors: a **short** (two nets joined), an **open** (one net in two parts), a wrong size, a missing body contact.

# 8.5 Corners and Monte Carlo
@Corner count
| Corner | NMOS, PMOS
| TT | typical, typical
| SS | slow, slow: low speed
| FF | fast, fast: high power
| SF, FS | one slow, one fast: bias and logic levels
**Corners** show the limits of the process. **Monte Carlo** shows the random spread from chip to chip.

# 8.6 Tapeout
Clean DRC and LVS, corners passed, pads and ESD protection, then write the **GDSII** file. Shared runs such as **Tiny Tapeout** put many small designs on one chip, so a student can get a real chip at a low cost.

tip: Do it like this
- Think about the layout when you choose the sizes.
- Run DRC often, not only at the end.
- Read the first LVS error first. It often causes the others.

trap:
- A A B B: the gradient does not cancel.
- LVS "clean" with a wrong top cell.
- One via for a large current.
""", r"""
You need half the random offset. What do you do with the gate area? :: Make it four times larger :: Make it two times larger :: Make it half :: Keep it :: Pelgrom.
Which order cancels a linear gradient? :: A B B A :: A A B B :: A B A B :: B B A A :: Both centers are in the middle.
What do dummy fingers do? :: Give the end devices the same neighbors :: Carry more current :: Store charge :: Shield light :: Etching.
Which check compares the layout with the schematic? :: LVS :: DRC :: PEX :: ERC only :: Layout versus schematic.
Which check finds that two metal lines are too close? :: DRC :: LVS :: PEX :: Monte Carlo :: Rules.
Which step adds wire capacitance to the netlist? :: PEX :: DRC :: LVS :: GDS export :: Parasitic extraction.
LVS says: schematic has 14 nets, layout has 13. What is likely? :: Two nets are shorted :: A net is open :: A transistor is too wide :: The PDK is missing :: One net fewer.
LVS says: schematic has 14 nets, layout has 15. What is likely? :: One net is open (in two parts) :: Two nets are shorted :: The supply is too high :: A wrong color :: One net more.
Your design passes at TT but fails at SS and 125 °C. What do you do? :: Add margin and design again :: Send it, TT is typical :: Delete the SS model :: Lower the temperature of the simulation :: It must pass all corners.
Which simulation shows the spread of the offset over many chips? :: Monte Carlo :: One corner :: `.op` :: PEX :: Random mismatch.
Why is a power transistor placed far from the input pair? :: Its heat makes a temperature gradient :: It is ugly :: Metal is short there :: The rule for logos :: VT changes with T.
What does a guard ring do? :: Collects noise and stray carriers in the substrate :: Makes the chip round :: Adds gain :: Holds the pads :: Also against latch-up.
A net carries 8 mA and one via allows 0.5 mA. How many vias do you need at least? :: 16 :: 4 :: 8 :: 1 :: 8/0.5.
What is electromigration? :: Metal atoms move because of a high current density :: Electrons leave the gate :: Light in the metal :: A type of DRC :: The wire can open.
The corner SF means :: slow NMOS, fast PMOS :: slow flow :: simulation failed :: small feature :: Skewed corner.
At which corner do you check the highest leakage and power? :: FF, high temperature, high VDD :: SS, low temperature, low VDD :: TT, 27 °C :: SF only :: Fast and hot.
At which corner is a circuit usually the slowest? :: SS, low VDD, high temperature :: FF, high VDD :: TT :: FS, low temperature :: Above threshold.
Which file goes to the foundry? :: GDSII :: The `.op` result :: The schematic picture :: The testbench :: Layout data.
Why do you simulate again after the layout? :: Parasitics can lower speed and stability :: The schematic is lost :: DRC asks for it :: The models expire :: Post-layout.
What is the easiest real chip for a student? :: A shared run such as Tiny Tapeout :: A full mask set in 3 nm :: A printed photo :: None is possible :: Low cost.
You see 200 LVS errors. What is the best start? :: The first error, often a supply short or a missing port :: The last one :: Delete the schematic :: Draw all again :: One cause, many errors.
Which free program opens GDS files? :: KLayout :: Word :: Packet Tracer :: LTspice :: Viewer and editor.
Two input wires of a pair have different lengths. What gets worse? :: Matching at high frequency :: The DC supply :: The DRC count :: The die size only :: Unequal parasitics.
""")
@c.t(8)
def plg(r):
    A, W, L_ = r.choice([3, 3.5, 4, 5]), r.choice([5, 10, 20, 40]), r.choice([.5, 1, 2]); k = r.randint(0, 2); s = A / math.sqrt(W * L_); t = r.choice([.5, 1, 2]); return [N(r"A pair has \(A_{VT}\) = ‹A› mV·µm, W = ‹W› µm and L = ‹L_› µm. Find σ of the \(V_T\) difference.", s, [A / (W * L_), A * math.sqrt(W * L_), 3 * s], "mV", r"\(\frac{‹A›}{\sqrt{‹W›(‹L_›)}}\) mV. The answer is ‹ANS›.", 3), N(r"A pair has \(A_{VT}\) = ‹A› mV·µm, W = ‹W› µm and L = ‹L_› µm. Find the 3σ offset.", 3 * s, [s, 3 * A / (W * L_), 6 * s], "mV", r"\(3\left(\frac{‹A›}{\sqrt{‹W*L_›}}\right)\) mV. The answer is ‹ANS›.", 3), N(r"You want σ = ‹t› mV with \(A_{VT}\) = ‹A› mV·µm. Find the gate area of each transistor.", (A / t) ** 2, [A / t, (A / t) ** 2 / 4, (A * t) ** 2 if t != 1 else 2 * A * A], "\\mu m^2", r"\(\left(\frac{‹A›}{‹t›}\right)^2\) µm². The answer is ‹ANS›.")][k]
@c.t(8)
def cen(r):
    P = r.choice(["ABBA", "AABB", "ABAB", "BAAB", "ABBAABBA", "ABABBABA", "AAABBB", "ABBABAAB"]); g = r.choice([.5, 1, 2]); a = [i for i, x in enumerate(P) if x == "A"]; b = [i for i, x in enumerate(P) if x == "B"]; ca, cb_ = sum(a) / len(a), sum(b) / len(b); d_ = abs(ca - cb_); return Mc(r"Devices sit in the order ‹P›, at positions 0, 1, 2 and so on. \(V_T\) grows by ‹g› mV from one position to the next. What is the \(V_T\) difference between A and B?", ["‹f'{d_*g:g}'› mV", *[f"{x * g:g} mV" for x in (0, 1, 2, .5, 3, 4) if abs(x - d_) > .01][:3]], r"The center of A is ‹f'{ca:g}'›, and the center of B is ‹f'{cb_:g}'›. \(‹g›(‹d_›)=‹g*d_›\) mV.")
@c.t(8)
def wire(r): I_, Rs, L_, W = r.choice([1, 2, 5, 10]), r.choice([.05, .08, .1]), r.choice([100, 200, 500, 1000]), r.choice([1, 2, 5, 10]); return N(r"A supply wire of ‹L_› µm by ‹W› µm has ‹Rs› Ω per square and carries ‹I_› mA. Find its voltage drop.", I_ * Rs * L_ / W, [I_ * Rs * W / L_ * 1000, I_ * Rs * L_, I_ * Rs * L_ / W / 4], "mV", r"\(‹I_›(‹Rs›)\frac{‹L_›}{‹W›}\) mV. The answer is ‹ANS›.")
@c.t(8)
def viaq(r):
    I_, a = r.choice([3, 5, 8, 10, 12, 20]), r.choice([.3, .4, .5, .6]); k = r.random() < .5; J = r.choice([1, 1.5, 2]); return I(r"A net carries ‹I_› mA. One via allows ‹a› mA. How many vias do you need at least?", math.ceil(I_ / a - 1e-9), [math.floor(I_ * a), I_, math.ceil(I_ / a / 2)], "vias", r"\(\frac{‹I_›}{‹a›}=‹I_/a›\), rounded up. The answer is ‹ANS›.") if k else N(r"A metal line carries ‹I_› mA. The rule allows ‹J› mA for each µm of width. Find the smallest width.", I_ / J, [I_ * J if J != 1 else I_ * 2, I_ / J / 2, I_ / J * 3], "\\mu m", r"\(\frac{‹I_›}{‹J›}\) µm. The answer is ‹ANS›.")
@c.t(8)
def cnt(r): a, b, d_ = r.choice([3, 5]), r.choice([2, 3]), r.choice([2, 3, 4]); return I(r"You test ‹a› process corners, ‹b› supply voltages and ‹d_› temperatures, each with each. How many simulations do you run?", a * b * d_, [a + b + d_, a * b, a * d_ + b], "runs", r"\(‹a›(‹b›)(‹d_›)\). The answer is ‹ANS›.")
c.cases(8, "Which check or tool finds this: {}?", {"DRC": "a poly line is 0.10 µm wide, and the rule is 0.15 µm", "LVS": "a gate is connected to the wrong net in the layout|a transistor has W = 5 µm in the layout and 10 µm in the schematic", "Post-layout simulation": "the phase margin fell from 65° to 48° because of the wires", "Monte Carlo": "3% of the chips have an offset above 10 mV", "Corner simulation": "the gain falls below the limit for slow transistors at 125 °C", "Operating point": "the tail transistor is in triode at the nominal bias"}, "Use: {k}.")
c.cases(8, "Which layout rule is broken: {}?", {"Common centroid": "the pair is drawn A A B B, and the offset follows the gradient", "Same direction": "one mirror transistor is rotated by 90°", "Dummies": "the first and last fingers are different from the others", "Unit devices": "a 1:3 mirror uses one transistor of W and one of 3W", "Distance from heat": "the input pair is next to the output power transistor", "Body contact": "a well has no tap near the devices, and latch-up starts"}, "The rule is: {k}.")

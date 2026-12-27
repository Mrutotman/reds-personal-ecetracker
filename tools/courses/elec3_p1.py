from elec3_core import *

c.module(1, "Thyristors: SCR, TRIAC and DIAC", "Thyristors", "Lessons in Electric Circuits, Vol. III, Thyristors", r"""
Explain how an SCR turns on, stays on and turns off
Find average and rms values with phase control
Choose gate resistors, snubbers and heat sinks
Tell SCR, TRIAC, DIAC, GTO and SCS apart
""", r"""
Half-wave SCR, average voltage :: V_{dc}=\frac{V_m}{2\pi}(1+\cos\alpha)
Full-wave SCR, average voltage :: V_{dc}=\frac{V_m}{\pi}(1+\cos\alpha)
Half-wave SCR, rms voltage :: V_{rms}=\frac{V_m}{2}\sqrt{1-\frac{\alpha}{180^\circ}+\frac{\sin2\alpha}{2\pi}}
TRIAC phase control, rms voltage :: V_{rms}=V_s\sqrt{1-\frac{\alpha}{180^\circ}+\frac{\sin2\alpha}{2\pi}}
Conduction angle :: \theta=180^\circ-\alpha
Gate resistor :: R_G=\frac{V_{source}-V_{GT}}{I_{GT}}
Current from a fast voltage rise :: i=C_J\frac{dv}{dt}
Fusing rating :: I^2t\ \text{of the fuse}\lt I^2t\ \text{of the SCR}
Load power :: P=\frac{V_{rms}^2}{R}
""", r"""
**Thyristors** are four-layer (PNPN) switches. A small signal turns them on, and they **latch**: they stay on by themselves. They control large ac power in dimmers, motor drives, battery chargers and welding machines.

# 1.1 The SCR
The **silicon-controlled rectifier (SCR)** has three terminals: anode (A), cathode (K) and gate (G). It works like two transistors, a PNP and an NPN, that feed each other's base.
!scr | Symbol, layers and two-transistor model of an SCR. | 600
**Turning on:** the anode is positive and a gate pulse is given. Each transistor drives the other harder, and both go into saturation. The voltage across the SCR falls to about 1 to 2 V. The gate has no more control.
| Term | Meaning
| Breakover voltage V_BO | forward voltage that turns the SCR on with no gate signal
| Latching current I_L | least anode current to stay on just after turning on
| Holding current I_H | below this current the SCR turns off (a little less than I_L)
| Gate trigger I_GT, V_GT | current and voltage that surely turn it on
**Turning off (commutation):** the anode current must fall below the **holding current**. In ac circuits this happens by itself at each zero crossing (**natural commutation**). In dc circuits a switch or a charged capacitor must do it (**forced commutation**).
!vi | Characteristic curve of an SCR. | 460

# 1.2 Unwanted turn-on
Besides the gate, these can turn on an SCR: too much forward voltage, heat, light (used on purpose in the **LASCR**), and a fast rise of voltage.
@Current from a fast voltage rise
where: C_J = capacitance of the middle junction ; \frac{dv}{dt} = speed of the voltage rise
An RC **snubber** across the SCR slows the rise. A small inductor in series limits **di/dt**.
@Fusing rating

# 1.3 Phase control
In ac, the SCR is fired after a delay, the **firing angle** α. A later pulse gives less power.
@Conduction angle
!phase | Load voltage with a firing angle of 60°. | 520
A single SCR passes only positive half cycles. For a resistive load:
@Half-wave SCR, average voltage
@Half-wave SCR, rms voltage
where: V_m = peak voltage of the source ; \alpha = firing angle
With two or four SCRs in a full-wave rectifier:
@Full-wave SCR, average voltage
ex: a half-wave controlled rectifier
220 V rms source, α = 60°.
$ V_m&=220\sqrt2=311.1\ \mathrm V
$ V_{dc}&=\frac{311.1}{2\pi}(1+\cos60^\circ)=‹220*sqrt(2)/2/pi*1.5›\ \mathrm V
ans: 74.3 V. At α = 0 it would be 99 V.

# 1.4 TRIAC and DIAC
A **TRIAC** works like two SCRs back to back with one gate. It conducts in both directions, so it is used for ac: light dimmers, fans, heaters.
@TRIAC phase control, rms voltage
where: V_s = rms voltage of the source
@Load power
ex: a dimmer
A 220 V, 100 W lamp (484 Ω) with α = 90°.
$ V_{rms}&=220\sqrt{1-0.5+0}=155.6\ \mathrm V
$ P&=\frac{155.6^2}{484}=50\ \mathrm W
ans: 50 W, half of the full power
A **DIAC** has no gate. It turns on at about ±32 V. It gives sharp pulses to the gate of a TRIAC, the same in both half cycles.
!dimmer | A lamp dimmer with DIAC and TRIAC. | 480

# 1.5 The gate circuit
@Gate resistor
where: V_{source} = drive voltage ; V_{GT},\ I_{GT} = gate values from the data sheet
Give 2 to 5 times I_GT for a sure turn-on. A resistor from gate to cathode (about 1 kΩ) keeps noise from firing the SCR.

# 1.6 The family
| Device | Feature
| SCR | one direction, gate turns on only
| TRIAC | both directions
| DIAC | both directions, no gate; trigger
| Shockley diode | one direction, no gate
| SCS | two gates; can be turned off by a gate
| GTO | a negative gate pulse turns it off
| LASCR | light turns it on
| IGBT, MOSFET | not thyristors; they do not latch, and are used at high frequency
**SCR crowbar:** if a power supply goes too high, a Zener diode fires an SCR across the output. The short circuit blows the fuse and saves the load.

tip: Key ideas
- On: forward voltage + gate pulse. Off: current below I_H.
- Larger α, less power.
- SCR for dc outputs, TRIAC for ac loads.
- Average value for dc loads and batteries, rms value for heat.

trap:
- Trying to turn off an SCR with the gate.
- Using V rms in place of V_m.
- Keeping the calculator in the wrong angle mode.
- Forgetting the snubber with an inductive load.
""", r"""
How many semiconductor layers does an SCR have? :: 4 :: 2 :: 3 :: 5 :: PNPN, with three junctions.
Once an SCR is on, the gate :: has no more control :: must stay on :: can turn it off :: carries the load current :: It latches.
An SCR turns off when its current falls below the :: holding current :: gate current :: latching voltage :: breakover voltage :: I_H.
Which device conducts in both directions and has a gate? :: TRIAC :: SCR :: DIAC :: Shockley diode :: It is like two SCRs back to back.
Which device is mostly used to fire a TRIAC? :: DIAC :: LED :: Varactor :: Tunnel diode :: It breaks over at about 32 V.
Turning off an SCR by the zero crossing of the ac is called :: natural commutation :: forced commutation :: phase control :: triggering :: No extra circuit is needed.
What does an RC snubber protect against? :: A fast rise of voltage (dv/dt) :: Low temperature :: A small gate current :: High resistance :: It could turn the device on by mistake.
If the firing angle grows, the power in the load :: falls :: rises :: stays the same :: doubles :: The device conducts for less time.
Which thyristor can be turned off by its gate? :: GTO :: SCR :: TRIAC :: DIAC :: Gate turn-off thyristor, with a negative pulse.
Which thyristor is turned on by light? :: LASCR :: GTO :: SCS :: DIAC :: Light-activated SCR.
A circuit that short-circuits the output of a supply when the voltage is too high is a :: crowbar :: snubber :: chopper :: dimmer :: It blows the fuse.
The SCR can be explained as :: a PNP and an NPN transistor that drive each other :: two diodes in series :: two MOSFETs :: a resistor and a diode :: Positive feedback makes it latch.
The least anode current that keeps the SCR on just after the gate pulse ends is the :: latching current :: holding current :: surge current :: leakage current :: It is a little larger than the holding current.
A thyristor is protected against short circuits by a fast fuse whose I²t is :: lower than that of the thyristor :: higher than that of the thyristor :: zero :: equal to the load current :: The fuse must melt first.
Which load is best controlled by a single TRIAC? :: An ac fan :: A dc motor in both directions :: A battery charger :: A microprocessor :: The TRIAC passes both half cycles.
The voltage across an SCR that is fully on is about :: 1 to 2 V :: 0 V exactly :: 12 V :: the supply voltage :: It causes heat, P = V I.
""")
AL = [30, 45, 60, 75, 90, 105, 120, 135]
@c.t(1)
def hwdc(r):
    V, a, k = r.choice([24, 48, 110, 120, 220, 230]), r.choice(AL), r.choice([1, 2]); Vm = V * math.sqrt(2); v = k * Vm / 2 / pi * (1 + cosp(a)); return N(r"A ‹'half-wave' if k==1 else 'full-wave'› SCR rectifier is fed with ‹V› V rms and fired at ‹a›°. Find the average voltage across a resistive load.", v, [v * 2 if k == 1 else v / 2, k * V / 2 / pi * (1 + cosp(a)), k * Vm / 2 / pi * cosp(a) if a < 85 else k * Vm / 2 / pi, k * Vm / 2 / pi * (1 - cosp(a)) if a != 90 else v * 1.41], "V", r"\(V_m=‹V›\sqrt2=‹Vm›\) V. \(\frac{‹Vm›}{‹'2' if k==1 else ''›\pi}(1+\cos‹a›^\circ)=\)‹ANS›.")
@c.t(1)
def trv(r):
    V, a = r.choice([110, 120, 220, 230]), r.choice(AL); f = phf(a); return N(r"A TRIAC controls a resistive load from ‹V› V rms with a firing angle of ‹a›°. Find the rms load voltage.", V * f, [V * (1 - a / 180), V * f * f, V * cosp(a / 2), V * math.sqrt(2) * f], "V", r"\(‹V›\sqrt{1-\frac{‹a›}{180}+\frac{\sin‹2*a›^\circ}{2\pi}}=‹V›(‹f›)=\)‹ANS›.")
@c.t(1)
def trp(r):
    P_, a = r.choice([60, 100, 500, 1000, 1500]), r.choice(AL); f = phf(a); return N(r"A ‹P_› W heater is controlled by a TRIAC at its rated voltage. Find its power at a firing angle of ‹a›°.", P_ * f * f, [P_ * f, P_ * (1 - a / 180) if a != 90 else P_ * .75, P_ * f * f / 2, P_ * (1 - f * f) if a != 90 else P_ * .3], "W", r"The power goes with \(V_{rms}^2\). \(‹P_›\left(1-\frac{‹a›}{180}+\frac{\sin‹2*a›^\circ}{2\pi}\right)=\)‹ANS›.")
@c.t(1)
def gatr(r):
    V, vg, ig = r.choice([5, 9, 12, 15, 24]), r.choice([.7, .8, 1, 1.5]), r.choice([5, 10, 15, 20, 30, 50]); k = r.choice([1, 2, 3]); return N(r"An SCR has \(V_{GT}=‹vg›\) V and \(I_{GT}=‹ig›\) mA. Find the gate resistor from a ‹V› V supply for ‹'that current' if k==1 else f'{k} times that current'›.", (V - vg) / (k * ig) * 1e3, [V / (k * ig) * 1e3 if vg / V > .05 else (V - vg) / ig * 250, vg / (k * ig) * 1e3, (V - vg) / ig * 1e3 * (k if k > 1 else 2), (V + vg) / (k * ig) * 1500], r"\Omega", r"\(\frac{‹V›-‹vg›}{‹k*ig›\times10^{-3}}=\)‹ANS›.")
@c.t(1)
def dvdt(r):
    C_, s = r.choice([20, 40, 50, 100, 150]), r.choice([50, 100, 200, 500]); return N(r"The junction capacitance of an SCR is ‹C_› pF. The anode voltage rises at ‹s› V/μs. Find the current through this capacitance.", C_ * s / 1e3, [C_ * s, C_ / s, s / C_ * 10, C_ * s / 2e3], "mA", r"\((‹C_›\times10^{-12})(‹s›\times10^6)=\)‹ANS›.")
@c.t(1)
def scrh(r):
    I_, v, th = r.choice([5, 8, 10, 16, 25]), r.choice([1.2, 1.4, 1.5, 1.8]), r.choice([.8, 1.2, 2, 2.5]); P_ = I_ * v; k = r.random() < .5; return N(r"An SCR carries ‹I_› A with \(‹v›\) V across it. Find its heat.", P_, [I_ / v, I_ * v * v, P_ * 2, P_ / 2], "W", r"\(‹v›(‹I_›)=\)‹ANS›.") if k else N(r"An SCR carries ‹I_› A with \(‹v›\) V across it. The thermal resistance from junction to air is \(‹th›\) °C/W, and the air is at 40 °C. Find the junction temperature.", 40 + P_ * th, [P_ * th, 40 + I_ * th, 40 + P_ / th, 25 + P_ * th], r"^\circ C", r"\(P=‹v›(‹I_›)=‹P_›\) W. \(40+‹P_›(‹th›)=\)‹ANS›.")
@c.t(1)
def cond(r):
    a, f = r.choice(AL), r.choice([50, 60]); k = r.random() < .5; return N(r"An SCR is fired at ‹a›° in a ‹f› Hz circuit. How long does it conduct in each cycle (resistive load)?", (180 - a) / 360 / f * 1e3, [a / 360 / f * 1e3 if a != 90 else 1e3 / f, (180 - a) / 180 / f * 1e3, (360 - a) / 360 / f * 1e3, 1e3 / f / 2], "ms", r"\(\theta=180^\circ-‹a›^\circ=‹180-a›^\circ\). \(\frac{‹180-a›}{360}\times\frac{1}{‹f›}=\)‹ANS›.") if k else N(r"How long after the zero crossing must the pulse come for a firing angle of ‹a›° at ‹f› Hz?", a / 360 / f * 1e3, [a / 180 / f * 1e3, (180 - a) / 360 / f * 1e3 if a != 90 else 1e3 / f, a / f, 1e3 / f / 2], "ms", r"\(\frac{‹a›}{360}\times\frac{1}{‹f›}=\)‹ANS›.")
@c.t(1)
def hold(r):
    V, R, h = r.choice([12, 24, 48]), r.choice([100, 470, 1000, 2200, 4700, 10000]), r.choice([5, 10, 20, 30]); i = V / R * 1e3
    if .8 < i / h < 1.25: return hold(r)
    on = i > h; return Mc(r"An SCR with \(I_H=‹h›\) mA is in series with ‹R› Ω on ‹V› V dc. Neglect its voltage drop. After a gate pulse, does it stay on?", ["Yes, the load current is above the holding current" if on else "No, the load current is below the holding current", "No, the load current is below the holding current" if on else "Yes, the load current is above the holding current", "Only while the gate pulse lasts, for any load", "It turns off at the next zero crossing"], r"\(\frac{‹V›}{‹R›}=‹i›\) mA, compared with ‹h› mA.")
c.cases(1, "Which device is this: {}?", {"SCR": "three terminals, conducts in one direction, latches", "TRIAC": "one gate, conducts in both directions, used in dimmers", "DIAC": "two terminals, breaks over at the same voltage in both directions", "GTO": "a negative gate pulse turns it off", "LASCR": "light fires it"}, "It is the {k}.")

# ---------------------------------------------------------------- M2
c.module(2, "UJT, PUT and trigger circuits", "UJT, PUT & triggers", "Lessons in Electric Circuits, Vol. III, Thyristors; UJT and PUT data sheets", r"""
Explain negative resistance in a UJT
Design a UJT or PUT relaxation oscillator
Check the limits of the timing resistor
Use pulses, optocouplers and transformers to fire thyristors
""", r"""
Intrinsic standoff ratio :: \eta=\frac{R_{B1}}{R_{B1}+R_{B2}}
Peak voltage of a UJT :: V_P=\eta V_{BB}+V_D
UJT oscillator period :: T=RC\ln\frac{1}{1-\eta}
Limits of the timing resistor :: \frac{V_{BB}-V_V}{I_V}\lt R\lt\frac{V_{BB}-V_P}{I_P}
PUT standoff ratio :: \eta=\frac{R_1}{R_1+R_2}
PUT oscillator period :: T=RC\ln\left(1+\frac{R_1}{R_2}\right)
Time to reach a voltage :: t=RC\ln\frac{V}{V-V_x}
Phase angle of an RC trigger :: \alpha=\tan^{-1}(2\pi fRC)
""", r"""
A thyristor needs a short, strong pulse at the right moment. This module is about the circuits that make it.

# 2.1 The unijunction transistor
A **UJT** has one PN junction and three terminals: emitter (E), base 1 (B1) and base 2 (B2). Between the bases there is only a bar of silicon of 4 to 10 kΩ, which acts as a voltage divider.
!ujt | Symbol and equivalent circuit of the UJT, and its emitter curve. | 600
@Intrinsic standoff ratio
where: R_{B1},\ R_{B2} = resistances of the two parts of the bar ; \eta = 0.5 to 0.8, from the data sheet
The junction conducts when the emitter goes above the divider voltage by one diode drop.
@Peak voltage of a UJT
where: V_{BB} = voltage between the bases ; V_D = 0.5 to 0.7 V
Then holes fill the lower part, R_B1 falls quickly, and the emitter voltage drops while the current grows. This is the **negative resistance** region, from the **peak point** (V_P, I_P) to the **valley point** (V_V, I_V).
ex: peak voltage
η = 0.63, V_BB = 20 V, V_D = 0.7 V.
$ V_P&=0.63(20)+0.7=13.3\ \mathrm V
ans: 13.3 V

# 2.2 The UJT relaxation oscillator
!relax | A UJT relaxation oscillator with its waveforms. | 600
1. C charges through R toward V_BB.
2. At V_P the UJT fires, and C empties quickly through R1. This gives a **sharp pulse** at B1.
3. At V_V the UJT turns off, and the cycle starts again.
@UJT oscillator period
ex: pulse rate
R = 47 kΩ, C = 0.1 μF, η = 0.65.
$ T&=(47\times10^3)(0.1\times10^{-6})\ln\frac{1}{1-0.65}=4.934\ \mathrm{ms}
$ f&=\frac1T=202.7\ \mathrm{Hz}
ans: about 203 pulses each second
R must be small enough to give I_P, and large enough not to give I_V, or the oscillator stops.
@Limits of the timing resistor
where: I_P = peak-point current (μA) ; V_V,\ I_V = valley-point voltage and current (mA)

# 2.3 The programmable UJT
A **PUT** is a small thyristor with the gate near the anode. It fires when the anode is about 0.7 V above the gate. **Two outside resistors** set the gate voltage, so you choose η yourself.
@PUT standoff ratio
where: R_1 = from the gate to ground ; R_2 = from the gate to the supply
@PUT oscillator period
The PUT works at lower currents and lower voltages than the UJT. It is good for long delays.

# 2.4 Timing with any threshold
A capacitor that charges toward V reaches a level V_x after:
@Time to reach a voltage
This one formula covers the UJT, the PUT and the DIAC.

# 2.5 Trigger circuits for ac
**RC phase control.** The capacitor voltage lags the line. A larger R gives a later firing.
@Phase angle of an RC trigger
where: f = line frequency ; R, C = parts of the trigger network
This simple network gives a control range of less than 90° by itself; a DIAC with its breakover voltage extends the delay.
**Synchronizing.** A UJT that is fed from the rectified line starts from zero in each half cycle, so all pulses come at the same angle.
**Isolation.** The control circuit is protected from the power line by a **pulse transformer** or an **optotriac** (MOC3021 for phase control, MOC3041 with zero-crossing).
| Method | Good for | Drawback
| Phase control | lamps, motors | makes harmonics and radio noise
| **Zero-crossing** (burst) control | heaters | too slow for lamps, which flicker
**Solid-state relays** have an optotriac and a TRIAC inside: no contacts, no arc, but some leakage and heat.

tip: Key ideas
- UJT fires at ηV_BB + 0.7 V.
- PUT: you set η with two resistors.
- T = RC ln(1/(1 − η)); with η = 0.632, T = RC.
- Isolate the logic from the line.

trap:
- Using log₁₀ in place of ln.
- Swapping R1 and R2 in the PUT.
- Choosing R too small: the UJT stays on.
- Using a zero-crossing optotriac for dimming.
""", r"""
How many PN junctions does a UJT have? :: 1 :: 2 :: 3 :: 4 :: Hence the name unijunction.
The main use of a UJT is as a :: trigger and relaxation oscillator :: linear amplifier :: rectifier :: voltage regulator :: It gives sharp pulses.
Between the peak point and the valley point, a UJT shows :: negative resistance :: infinite resistance :: constant current :: linear gain :: The voltage falls while the current rises.
What sets the standoff ratio of a PUT? :: Two outside resistors :: The factory only :: The load :: The temperature :: This is why it is "programmable".
In structure, a PUT is a :: thyristor (PNPN) :: bipolar transistor :: MOSFET :: Zener diode :: With an anode gate.
In a UJT oscillator, the sharp positive pulse is taken from :: base 1 :: the emitter :: base 2 :: the supply :: Across the small resistor R1.
The waveform at the emitter of a UJT oscillator is like a :: sawtooth :: sine wave :: square wave :: triangle with equal sides :: Slow charge, quick discharge.
If the timing resistor of a UJT oscillator is too small, the UJT :: stays on :: never fires :: burns the capacitor :: works faster without limit :: The current stays above the valley current.
Why is a pulse transformer used in a gate circuit? :: To isolate the control circuit from the line :: To raise the frequency :: To store energy :: To rectify the pulse :: An optotriac does the same job.
Zero-crossing control is best for :: heaters :: lamp dimmers :: phase meters :: audio amplifiers :: It makes little radio noise.
A disadvantage of phase control is :: harmonics and radio noise :: slow response :: no control of power :: it works only on dc :: The current is cut at each half cycle.
What is inside a solid-state relay for ac? :: An optotriac and a TRIAC :: A coil and contacts :: A motor :: A UJT only :: No moving parts.
With η = 0.632, the period of a UJT oscillator is nearly :: RC :: 2RC :: RC/2 :: 0.632 RC :: ln(1/0.368) = 1.
A PUT fires when its anode voltage is :: about 0.7 V above its gate :: equal to zero :: below its cathode :: twice the supply :: The gate voltage is set by the divider.
The point where a UJT leaves the negative resistance region is the :: valley point :: peak point :: Q point :: breakover point :: After it, the resistance is positive again.
""")
RCs = [(10, .1), (22, .1), (47, .1), (100, .1), (33, .22), (47, .47), (100, .47), (220, 1), (15, .01), (68, .047)]
@c.t(2)
def vpq(r):
    e, V = r.choice([.51, .56, .6, .63, .65, .68, .75]), r.choice([10, 12, 15, 18, 20, 24, 30]); return N(r"A UJT has \(\eta=‹e›\) and \(V_{BB}=‹V›\) V. Take \(V_D=0.7\) V. Find its peak voltage.", e * V + .7, [e * V - .7, (1 - e) * V + .7, e * V + 7, V - .7], "V", r"\(‹e›(‹V›)+0.7=\)‹ANS›.")
@c.t(2)
def etaq(r):
    a, b = r.choice([4, 4.5, 5, 5.6, 6, 6.2]), r.choice([2, 2.4, 3, 3.3, 3.8]); return N(r"A UJT has \(R_{B1}=‹a›\ \mathrm{k\Omega}\) and \(R_{B2}=‹b›\ \mathrm{k\Omega}\). Find its intrinsic standoff ratio.", a / (a + b), [b / (a + b), a / b, b / a, (a - b) / (a + b)], "", r"\(\frac{‹a›}{‹a›+‹b›}=\)‹ANS›.")
@c.t(2)
def ujto(r):
    (R, C_), e, k = r.choice(RCs), r.choice([.5, .55, .6, .65, .7, .75]), r.random() < .5; T = R * C_ * math.log(1 / (1 - e)); return N(r"A UJT oscillator has \(R=‹R›\ \mathrm{k\Omega}\), \(C=‹C_›\ \mathrm{\mu F}\) and \(\eta=‹e›\). Find its ‹'period' if k else 'frequency'›.", T if k else 1e3 / T, [R * C_ * x for x in (1, math.log10(1 / (1 - e)), math.log(1 / e))] + [T * 2] if k else [1e3 / R / C_, 1e3 / R / C_ / math.log10(1 / (1 - e)), 500 / T, 1e3 / R / C_ / math.log(1 / e)], "ms" if k else "Hz", r"\(T=(‹R›\times10^3)(‹C_›\times10^{-6})\ln\frac{1}{1-‹e›}=‹T›\) ms. The answer is ‹ANS›.")
@c.t(2)
def ujtr(r):
    C_, e, f = r.choice([.01, .047, .1, .22, .47, 1]), r.choice([.55, .6, .65, .7]), r.choice([50, 100, 120, 500, 1000]); v = 1e3 / (f * C_ * math.log(1 / (1 - e))); return N(r"Find the timing resistor of a UJT oscillator for ‹f› Hz with \(C=‹C_›\ \mathrm{\mu F}\) and \(\eta=‹e›\).", v, [1e3 / f / C_, v * 2.303, v / 2, v * 2], r"k\Omega", r"\(R=\frac{1}{fC\ln\frac{1}{1-‹e›}}=\)‹ANS›.")
@c.t(2)
def putq(r):
    a, b = r.choice([(10, 10), (15, 10), (20, 10), (27, 16), (22, 33), (10, 5.1), (16, 27), (30, 20)]); V = r.choice([10, 12, 15, 20]); k = r.random() < .4; e = a / (a + b); R, C_ = r.choice(RCs); T = R * C_ * math.log(1 + a / b)
    return N(r"A PUT has \(R_1=‹a›\ \mathrm{k\Omega}\) from gate to ground and \(R_2=‹b›\ \mathrm{k\Omega}\) from gate to a ‹V› V supply. At what anode voltage does it fire (add 0.7 V)?", e * V + .7, [b / (a + b) * V + .7 if a != b else V / 4, e * V - .7, V - .7, a / b * V + .7 if a != b else V + .7], "V", r"\(\eta=\frac{‹a›}{‹a›+‹b›}=‹e›\). \(‹e›(‹V›)+0.7=\)‹ANS›.") if k else N(r"A PUT oscillator has \(R_1=‹a›\ \mathrm{k\Omega}\) (gate to ground), \(R_2=‹b›\ \mathrm{k\Omega}\), \(R=‹R›\ \mathrm{k\Omega}\) and \(C=‹C_›\ \mathrm{\mu F}\). Find its period.", T, [R * C_ * math.log(1 + b / a) if a != b else R * C_, R * C_, R * C_ * math.log10(1 + a / b), 2 * T], "ms", r"\(T=(‹R›\times10^3)(‹C_›\times10^{-6})\ln\left(1+\frac{‹a›}{‹b›}\right)=\)‹ANS›.")
@c.t(2)
def rlim(r):
    V, vp, ip, vv, iv = r.choice([(20, 13, 5, 2, 4), (12, 8.2, 5, 1.5, 4), (15, 10.4, 2, 1.5, 6), (30, 19.6, 10, 3, 8), (24, 15.8, 5, 2, 5)]); k = r.random() < .5; hi, lo = (V - vp) / ip * 1e3, (V - vv) / iv
    return N(r"A UJT circuit has \(V_{BB}=‹V›\) V, \(V_P=‹vp›\) V, \(I_P=‹ip›\ \mathrm{\mu A}\), \(V_V=‹vv›\) V and \(I_V=‹iv›\) mA. Find the ‹'largest' if k else 'smallest'› timing resistor.", hi if k else lo, [V / ip * 1e3, vp / ip * 1e3, hi / 2, lo] if k else [V / iv * 1.5, vv / iv, hi, lo * 2], r"k\Omega", r"\(\frac{‹V›-‹vp if k else vv›}{‹ip if k else iv›\times10^{-‹6 if k else 3›}}=\)‹ANS›.")
@c.t(2)
def tvx(r):
    (R, C_), (V, x) = r.choice(RCs), r.choice([(12, 6), (12, 8), (15, 10), (20, 12), (24, 9), (100, 32), (160, 32), (300, 32)]); t = R * C_ * math.log(V / (V - x)); return N(r"A \(‹C_›\ \mathrm{\mu F}\) capacitor charges from 0 through \(‹R›\ \mathrm{k\Omega}\) toward ‹V› V dc. When does it reach ‹x› V?", t, [R * C_ * x / V if x / V > .3 else R * C_, R * C_ * math.log(V / x), R * C_ * math.log10(V / (V - x)), 2 * t], "ms", r"\((‹R›\times10^3)(‹C_›\times10^{-6})\ln\frac{‹V›}{‹V›-‹x›}=\)‹ANS›.")
@c.t(2)
def rcph(r):
    R, C_, f = r.choice([10, 15, 22, 33, 47, 68, 100]), r.choice([.047, .1, .22]), r.choice([50, 60]); x = 2 * pi * f * R * 1e3 * C_ * 1e-6; v = math.degrees(math.atan(x)); return N(r"An RC trigger network has \(R=‹R›\ \mathrm{k\Omega}\) and \(C=‹C_›\ \mathrm{\mu F}\) at ‹f› Hz. By what angle does the capacitor voltage lag the source?", v, [90 - v, v / 2, math.degrees(math.atan(x / 2 / pi)), min(179, 2 * v)], r"^\circ", r"\(2\pi fRC=‹x›\). \(\tan^{-1}‹x›=\)‹ANS›.")
c.cases(2, "Which part fits best: {}?", {"Optotriac with zero-crossing": "switching a heater from a microcontroller with little radio noise", "Random-phase optotriac": "dimming a lamp from a microcontroller", "PUT": "a very long delay with a chosen standoff ratio", "DIAC": "firing the TRIAC of a simple dimmer with no supply", "UJT": "a simple pulse oscillator with a fixed standoff ratio"}, "The best fit is the {k}.")

# ---------------------------------------------------------------- M3
c.module(3, "Optoelectronic devices", "Optoelectronics", "Device data sheets; open course notes on optoelectronics", r"""
Relate wavelength, energy and color
Compare light sources and detectors
Design LED and optocoupler circuits
Find the power, fill factor and efficiency of a solar cell
""", r"""
Photon energy :: E(\mathrm{eV})=\frac{1240}{\lambda(\mathrm{nm})}
Photodiode current :: I_p=\mathcal R\,P
Quantum efficiency :: \eta=\frac{1240\,\mathcal R}{\lambda(\mathrm{nm})}
LED series resistor :: R=\frac{V_S-n\,V_F}{I_F}
Current transfer ratio :: CTR=\frac{I_C}{I_F}\times100\%
Largest collector resistor of an optocoupler :: R_C\ge\frac{V_{CC}-V_{CE(sat)}}{CTR\cdot I_F}
Light-dependent resistor :: R=R_{10}\left(\frac{E}{10}\right)^{-\gamma}
Fill factor of a solar cell :: FF=\frac{V_{mp}I_{mp}}{V_{oc}I_{sc}}
Efficiency of a solar cell :: \eta=\frac{V_{mp}I_{mp}}{G\,A}
Illuminance from a point source :: E=\frac{I_v}{d^2}
Efficacy of a lamp :: K=\frac{\Phi_v}{P}
""".replace("Largest collector resistor of an optocoupler","Collector resistor for saturation"), r"""
Optoelectronic devices change electricity to light, or light to electricity.

# 3.1 Light
@Photon energy
where: \lambda = wavelength
| Color | Wavelength (nm) | LED material | V_F
| Infrared | 850 to 950 | GaAs | 1.2 to 1.5 V
| Red | 620 to 700 | AlGaInP | 1.8 to 2.1 V
| Green | 500 to 570 | InGaN or GaP | 2.1 to 3.3 V
| Blue | 450 to 495 | InGaN | 3.0 to 3.4 V
| White | blue LED + yellow phosphor | InGaN | 3.0 to 3.4 V
A shorter wave has more energy, so it needs a higher forward voltage. **Silicon** makes heat, not light, because it has an indirect band gap.

# 3.2 LED circuits
An LED is a diode that shines when it is forward biased. Its light follows the **current**, so the current must be set.
@LED series resistor
where: V_S = supply ; n = number of LEDs in series ; V_F = forward voltage of one
ex: a string of LEDs
12 V, three white LEDs of 3.2 V, 20 mA.
$ R&=\frac{12-3(3.2)}{0.02}=120\ \Omega
ans: 120 Ω. Never put LEDs in parallel on one resistor; the one with the lowest V_F takes most of the current.
**Laser diodes** give narrow, coherent light. They need a constant-current driver and **eye protection**.
**Displays:** LED (seven-segment, matrix), LCD (does not make light; needs a backlight), OLED (each pixel makes its own light).

# 3.3 Detectors
| Device | Works as | Speed | Use
| **LDR** (CdS) | resistance falls with light | slow (tens of ms) | street lights
| **Photodiode** | reverse current follows light | fast (ns) | fiber, light meters
| **PIN photodiode** | wide depletion region | faster | fiber links
| **Avalanche photodiode** | gain inside | fast | weak signals
| **Phototransistor** | photodiode with transistor gain | μs | object sensors
| **Photodarlington** | very high gain | slow | weak light
| **Solar cell** | makes voltage and current | slow | power
| **Photomultiplier** | vacuum tube, huge gain | fast | science
@Photodiode current
where: \mathcal R = responsivity (A/W) ; P = light power on the diode
@Quantum efficiency
A photodiode is used in **reverse bias** (photoconductive mode, fast) or with **no bias** (photovoltaic mode, low noise). An op-amp changes the current to voltage: V = I R_f.
@Light-dependent resistor
where: R_{10} = resistance at 10 lux ; E = illuminance (lux) ; \gamma = 0.5 to 0.9

# 3.4 Optocouplers
An LED and a detector in one closed package. Only **light** joins the two sides, so they are isolated for thousands of volts.
!opto | An optocoupler between a logic output and another circuit. | 500
@Current transfer ratio
To use the output as a switch, make the collector resistor large enough:
@Collector resistor for saturation
ex: an optocoupler as a switch
CTR = 50%, I_F = 10 mA, V_CC = 5 V, V_CE(sat) = 0.2 V.
$ I_C&=0.5(10)=5\ \mathrm{mA}
$ R_C&=\frac{5-0.2}{5\ \mathrm{mA}}=960\ \Omega
ans: 960 Ω or more; 2.2 kΩ is a safe choice, because the LED gets weaker with age
Slotted sensors (interrupters) and reflective sensors use the same pair in an open package.

# 3.5 Solar cells
A solar cell is a large PN junction. A silicon cell gives about 0.6 V; its current follows the light.
!solar | I-V curve of a solar cell with its maximum power point. | 460
@Fill factor of a solar cell
@Efficiency of a solar cell
where: V_{oc} = open-circuit voltage ; I_{sc} = short-circuit current ; V_{mp},\ I_{mp} = values at the maximum power point ; G = irradiance, 1000 W/m² in the standard test ; A = area
ex: a solar cell
V_oc = 0.62 V, I_sc = 9 A, V_mp = 0.52 V, I_mp = 8.5 A, area 0.0243 m².
$ FF&=\frac{0.52(8.5)}{0.62(9)}=0.792
$ \eta&=\frac{4.42}{1000(0.0243)}=18.2\%
ans: fill factor 0.79, efficiency 18.2%

# 3.6 Measuring light
| Quantity | Unit | Meaning
| Luminous flux | lumen (lm) | all visible light from a source
| Luminous intensity | candela (cd) | light in one direction
| Illuminance | lux (lm/m²) | light that falls on a surface
| Luminance | cd/m² (nit) | brightness of a screen
@Illuminance from a point source
where: I_v = intensity (cd) ; d = distance (m)
@Efficacy of a lamp

tip: Key ideas
- E = 1240/λ.
- LEDs need a current limit.
- Photodiode: fast. Phototransistor: gain. LDR: slow and simple.
- An optocoupler isolates; CTR gives its gain.

trap:
- Using λ in micrometres with 1240.
- Taking CTR in percent as a plain number.
- Leaving out the efficiency of the optics.
- Confusing lumen, candela and lux.
""", r"""
Which light has the highest photon energy? :: Blue :: Red :: Infrared :: Green :: Its wavelength is the shortest of these.
Why is silicon not used for LEDs? :: It has an indirect band gap :: It is too expensive :: It is not a semiconductor :: Its band gap is zero :: It gives heat in place of light.
How is most white light made in an LED? :: Blue LED with yellow phosphor :: Red LED with a filter :: Three lasers :: Heated filament :: Or red, green and blue LEDs together.
What limits the current in a simple LED circuit? :: A series resistor :: A parallel capacitor :: The switch :: The LED itself :: Without it, the current rises quickly.
A photodiode for fast signals is used in :: reverse bias :: forward bias :: breakdown :: series with a lamp :: The depletion region is wide and its capacitance small.
Which detector is the slowest? :: LDR :: PIN photodiode :: Avalanche photodiode :: Phototransistor :: Tens of milliseconds.
Which detector has gain inside through avalanche? :: APD :: LDR :: Solar cell :: PIN photodiode :: Avalanche photodiode.
The main purpose of an optocoupler is :: isolation between two circuits :: voltage gain :: rectification :: storing energy :: Only light joins the two sides.
CTR of an optocoupler is :: output current ÷ LED current :: LED voltage ÷ output voltage :: output power ÷ input power :: LED current ÷ output current :: Current transfer ratio.
A solar cell gives its highest power :: at the maximum power point :: at open circuit :: at short circuit :: at any point of the curve :: At the two ends the power is zero.
The current of a solar cell depends mostly on :: the light :: the wind :: the load color :: the polarity :: It follows the irradiance.
Which display makes its own light? :: OLED :: LCD :: E-paper :: Reflective LCD :: LCDs need a backlight.
The unit of illuminance is the :: lux :: lumen :: candela :: watt :: One lumen per square metre.
The resistance of an LDR, when the light gets stronger, :: falls :: rises :: does not change :: becomes negative :: More free carriers.
Which source gives coherent light? :: Laser diode :: LED :: Neon lamp :: Incandescent lamp :: It also has a narrow spectrum.
A photodarlington has higher gain than a phototransistor, but it is :: slower :: faster :: smaller in current :: not sensitive to light :: Two transistors in cascade.
A slotted optical switch detects :: an object that cuts the light beam :: temperature :: magnetic field :: sound :: Used in printers and encoders.
""")
@c.t(3)
def phe(r):
    l, k = r.choice([365, 405, 450, 470, 525, 570, 590, 630, 660, 850, 940]), r.random() < .6; e = 1240 / l; return N(r"Find the photon energy of light with a wavelength of ‹l› nm.", e, [l / 1240, e * 1.6, e / 2, 1240 / l * 10], "eV", r"\(\frac{1240}{‹l›}=\)‹ANS›.") if k else N(r"A semiconductor has a band gap of \(‹round(e,2)›\) eV. About what wavelength does an LED made from it give?", 1240 / round(e, 2), [1240 * round(e, 2), 620 / round(e, 2), 1240 / round(e, 2) / 1.6, 300 * round(e, 2)], "nm", r"\(\frac{1240}{‹round(e,2)›}=\)‹ANS›.")
@c.t(3)
def ledn(r):
    V, n, f, i = r.choice([(12, 3, 3.2), (12, 1, 2), (24, 6, 3.1), (9, 2, 2.1), (24, 1, 2), (12, 5, 2), (24, 7, 3), (5, 1, 3.1), (12, 4, 2.1)]) + (r.choice([5, 10, 15, 20]),); return N(r"‹n› LED‹'' if n==1 else 's in series'› of \(‹f›\) V run at ‹i› mA from ‹V› V. Find the series resistor.", (V - n * f) / i * 1e3, [V / i * 1e3, (V - f) / i * 1e3 if n > 1 else (V + f) / i * 1e3, n * f / i * 1e3, (V - n * f) / i * 500], r"\Omega", r"\(\frac{‹V›-‹n›(‹f›)}{‹i›\times10^{-3}}=\)‹ANS›.")
@c.t(3)
def pdi(r):
    R, P_, Rf = r.choice([.35, .4, .45, .55, .6]), r.choice([1, 2, 5, 10, 20, 50]), r.choice([10, 47, 100, 220]); k = r.random() < .5; i = R * P_; return N(r"A photodiode has a responsivity of \(‹R›\) A/W. Find its current for ‹P_› μW of light.", i, [P_ / R, i * 10, i / 2, R / P_], r"\mu A", r"\(‹R›(‹P_›)=\)‹ANS›.") if k else N(r"A photodiode of \(‹R›\) A/W gets ‹P_› μW. Its current goes to an op-amp with \(R_f=‹Rf›\ \mathrm{k\Omega}\). Find the size of the output voltage.", i * Rf / 1e3, [P_ * Rf / 1e3, i / Rf, i * Rf / 1e2, i * Rf / 2e3], "V", r"\(I=‹R›(‹P_›)=‹i›\ \mathrm{\mu A}\). \((‹i›\times10^{-6})(‹Rf›\times10^3)=\)‹ANS›.")
@c.t(3)
def qe(r):
    R, l = r.choice([(.3, 550), (.45, 650), (.5, 780), (.58, 850), (.62, 900), (.85, 1310), (.95, 1550)]); return N(r"A photodiode gives \(‹R›\) A/W at ‹l› nm. Find its quantum efficiency.", 1240 * R / l * 100, [R * 100, l * R / 12.4, l / 1240 * 100, 1240 * R / l * 50], r"\%", r"\(\frac{1240(‹R›)}{‹l›}\times100=\)‹ANS›.")
@c.t(3)
def ctrq(r):
    i, o = r.choice([5, 8, 10, 16, 20]), r.choice([1.5, 2, 4, 5, 6, 8, 12]); k = r.random() < .5; t = r.choice([20, 40, 50, 80, 100, 200]); return N(r"An optocoupler gives \(‹o›\) mA at the output for ‹i› mA in its LED. Find its CTR.", o / i * 100, [i / o * 100, o * i, o / (o + i) * 100, o / i * 50], r"\%", r"\(\frac{‹o›}{‹i›}\times100=\)‹ANS›.") if k else N(r"An optocoupler with a CTR of ‹t›% has ‹i› mA in its LED and a 5 V supply on the output. Find the smallest collector resistor for saturation (\(V_{CE(sat)}=0.2\) V).", 4.8 / (t / 100 * i) * 1e3, [4.8 / i * 1e3 if t != 100 else 9600 / i, 5 / (t / 100 * i) * 2e3, .2 / (t / 100 * i) * 1e3, 4.8 / (t / 100 * i) * 500], r"\Omega", r"\(I_C=‹t/100›(‹i›)=‹t/100*i›\) mA. \(\frac{5-0.2}{‹t/100*i›\times10^{-3}}=\)‹ANS›.")
@c.t(3)
def solr(r):
    voc, isc, vm, im, A = r.choice([(.62, 9, .52, 8.5, .0243), (.6, 6, .5, 5.6, .0156), (21.6, 6.1, 17.4, 5.75, .66), (37.8, 8.9, 30.6, 8.17, 1.64), (45.6, 9.2, 37.8, 8.73, 1.94)]); k = r.random() < .5; p = vm * im
    return N(r"A solar ‹'cell' if voc<1 else 'module'› has \(V_{oc}=‹voc›\) V, \(I_{sc}=‹isc›\) A, \(V_{mp}=‹vm›\) V and \(I_{mp}=‹im›\) A. Find its fill factor.", p / voc / isc, [vm / voc, voc * isc / p, im / isc, p / voc / isc / 2], "", r"\(\frac{‹vm›(‹im›)}{‹voc›(‹isc›)}=\)‹ANS›.") if k else N(r"A solar ‹'cell' if voc<1 else 'module'› gives \(‹vm›\) V and \(‹im›\) A at its maximum power point, with 1000 W/m² on \(‹A›\ \mathrm{m^2}\). Find its efficiency.", p / A / 10, [p / A / 5, p / 1000 * 100 if voc > 1 else p, p * A, p / A / 20], r"\%", r"\(\frac{‹vm›(‹im›)}{1000(‹A›)}\times100=\)‹ANS›.")
@c.t(3)
def luxq(r):
    I_, d, k = r.choice([100, 200, 400, 800, 1500]), r.choice([1.5, 2, 2.5, 3, 4, 5]), r.random() < .6; return N(r"A lamp has an intensity of ‹I_› cd toward a table \(‹d›\) m below it. Find the illuminance on the table.", I_ / d / d, [I_ / d, I_ * d, I_ / d / d / 2, I_ / (4 * pi * d * d)], "lux", r"\(\frac{‹I_›}{‹d›^2}=\)‹ANS›.") if k else N(r"The illuminance is ‹I_› lux at 1 m from a small lamp. Find it at \(‹d›\) m.", I_ / d / d, [I_ / d, I_ * d * d, I_ / 2 / d, I_ / d ** 3], "lux", r"\(‹I_›\left(\frac{1}{‹d›}\right)^2=\)‹ANS›.")
@c.t(3)
def ldrq(r):
    R0, g, E = r.choice([10, 20, 50]), r.choice([.6, .7, .8]), r.choice([1, 50, 100, 200, 500, 1000]); return N(r"An LDR has \(‹R0›\ \mathrm{k\Omega}\) at 10 lux and \(\gamma=‹g›\). Find its resistance at ‹E› lux.", R0 * (E / 10) ** -g, [R0 * (E / 10) ** g, R0 * 10 / E, R0 * E ** -g, R0 * (E / 10) ** -g * 2], r"k\Omega", r"\(‹R0›\left(\frac{‹E›}{10}\right)^{-‹g›}=\)‹ANS›.")
@c.t(3)
def effc(r):
    p, f = r.choice([(9, 806), (12, 1100), (18, 2000), (60, 800), (100, 13000), (36, 3350)]); k = r.random() < .5; return N(r"A lamp uses ‹p› W and gives ‹f› lm. Find its efficacy.", f / p, [p / f * 1e3, f * p / 1e3, f / p / 2, f / (p + 20)], "lm/W", r"\(\frac{‹f›}{‹p›}=\)‹ANS›.")
c.cases(3, "Which device fits best: {}?", {"LDR": "a cheap street-light control that may be slow", "PIN photodiode": "a receiver for a fast fiber link", "Phototransistor": "a sensor that counts bottles on a belt, with some gain", "Solar cell": "making power from sunlight", "Optocoupler": "passing a signal from a mains circuit to a microcontroller safely"}, "The best fit is the {k}.")

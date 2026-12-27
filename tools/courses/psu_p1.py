from psu_core import *

c.module(1, "Power supply fundamentals and specifications", "Fundamentals", "Open course notes on power electronics; IEC terms for power supplies", r"""
Name the blocks of linear and switching supplies
Compute regulation, ripple, efficiency and hold-up time
Read a power supply data sheet
Derate a supply for temperature and altitude
""", r"""
Efficiency :: \eta=\frac{P_{out}}{P_{in}}\times100
Heat inside the supply :: P_{loss}=P_{out}\left(\frac1\eta-1\right)
Load regulation :: LR=\frac{V_{NL}-V_{FL}}{V_{FL}}\times100
Line regulation :: SR=\frac{\Delta V_{out}}{\Delta V_{in}}\times100
Output resistance :: R_o=\frac{V_{NL}-V_{FL}}{I_{FL}}
Ripple factor :: r=\frac{V_{r(rms)}}{V_{dc}}
Ripple of a full-wave capacitor filter :: V_{r(pp)}\approx\frac{I_L}{2fC}
Hold-up time :: t=\frac{C\,(V_1^2-V_2^2)}{2P_{in}}
Power supply rejection ratio :: PSRR=20\log_{10}\frac{V_{r,in}}{V_{r,out}}
Mean time between failures :: MTBF=\frac{1}{\sum\lambda_i}
""", r"""
Almost every circuit needs a steady dc voltage. A power supply takes energy from the line, a battery or a solar panel and changes its voltage, current and form.

# 1.1 Two families
!blocks | A linear supply and a switching supply. | 620
| | Linear | Switching (SMPS)
| How | a transistor drops the extra voltage | a transistor switches fully on and off
| Efficiency | 30 to 60% | 75 to 97%
| Size and weight | large 60 Hz transformer | small high-frequency transformer
| Noise | very low | switching noise, needs filters
| Can raise the voltage | no | yes
| Use | audio, precise measurements | computers, chargers, lighting
Why is the switching supply small? A transformer needs less iron when the frequency is higher, and capacitors have less time to discharge.

# 1.2 Efficiency
@Efficiency
@Heat inside the supply
ex: compare the heat
100 W output with 50% and with 90%.
$ P_{50}&=100\left(\frac{1}{0.5}-1\right)=100\ \mathrm W
$ P_{90}&=100\left(\frac{1}{0.9}-1\right)=11.1\ \mathrm W
ans: nine times less heat with the switching supply

# 1.3 Regulation
The output should stay the same when the load or the line changes.
@Load regulation
where: V_{NL} = output with no load ; V_{FL} = output with full load
@Line regulation
where: \Delta V_{out},\ \Delta V_{in} = changes of output and input voltage
@Output resistance
A good supply has a low percentage and a very small output resistance.

# 1.4 Ripple and noise
@Ripple of a full-wave capacitor filter
where: I_L = load current ; f = line frequency (60 Hz, so the ripple is at 120 Hz) ; C = filter capacitor
@Ripple factor
For a triangle-shaped ripple, V_rms = V_pp/(2√3).
@Power supply rejection ratio
A regulator with a PSRR of 60 dB makes the ripple 1000 times smaller. Measure ripple with a short ground spring at the probe and a bandwidth of 20 MHz.

# 1.5 Hold-up time
When the line fails for a moment, the big input capacitor feeds the converter.
@Hold-up time
where: V_1 = capacitor voltage at the start ; V_2 = lowest voltage at which the converter still works ; P_{in} = input power of the converter
A usual need is **one line cycle, 16.7 ms** or more.

# 1.6 Reading a data sheet
| Term | Meaning
| Transient response | dip and recovery time after a load step
| Inrush current | large current at switch-on that charges the capacitor
| Overshoot | output above its value at start
| Cross regulation | one output changes when another is loaded
| Isolation voltage | test voltage between input and output
| Remote sense | two extra wires that measure the voltage at the load
| **Derating** | less output power above a given temperature
| Class I, Class II | with earth wire; double insulated, no earth wire
Failure rates add up, so more parts mean a lower MTBF:
@Mean time between failures
where: \lambda_i = failure rate of each part (failures per hour)
Electrolytic capacitors wear out first. Their life about **doubles for each 10 °C** that they are cooler.

tip: Key ideas
- Linear: simple and quiet. Switching: small and efficient.
- Regulation is a change in percent; smaller is better.
- Heat is the main enemy of life.

trap:
- Dividing by V_NL in place of V_FL.
- Using 60 Hz in place of 120 Hz for full-wave ripple.
- Treating P_loss = P_out(1 − η); the loss is counted from the input.
""", r"""
Why is a switching supply smaller than a linear one? :: Its transformer works at high frequency :: It has no transistor :: It needs no filter :: It uses more iron :: Less core material is needed.
Which supply has the lowest output noise? :: Linear :: Flyback :: Buck :: Push-pull :: No switching.
A supply that keeps its voltage when the load current changes has good :: load regulation :: line regulation :: isolation :: power factor :: ΔV with load.
A supply that keeps its output when the mains voltage changes has good :: line regulation :: load regulation :: cross regulation :: inrush :: ΔV with input.
What is hold-up time? :: The time the output stays good after the input fails :: The time to start :: The life of the supply :: The time to warm up :: Often at least one line cycle.
What are remote sense wires for? :: To correct the voltage drop of the output cables :: To measure temperature :: To switch the fan :: To isolate the output :: They measure at the load.
What limits the life of most power supplies? :: Electrolytic capacitors :: Resistors :: The case :: The fuse :: They dry out.
If an electrolytic capacitor runs 10 °C cooler, its life is about :: twice as long :: the same :: half as long :: ten times as long :: Rule of thumb.
Derating means :: using less power than the maximum at high temperature :: raising the voltage :: adding filters :: measuring the ripple :: To keep the parts cool.
The large current at switch-on is called :: inrush current :: ripple current :: leakage current :: holding current :: It charges the input capacitor.
A Class II power supply has :: double insulation and no earth wire :: an earth wire :: two outputs :: two transformers :: The symbol is a square in a square.
The ripple frequency of a full-wave rectifier on 60 Hz is :: 120 Hz :: 60 Hz :: 30 Hz :: 240 Hz :: Two peaks each cycle.
How do failure rates of the parts combine? :: They add :: They multiply :: The largest one counts only :: They cancel :: So MTBF falls with more parts.
Which supply can give an output higher than its dc input? :: Switching :: Linear :: Zener regulator :: Emitter follower :: Such as a boost converter.
A PSRR of 40 dB makes the input ripple :: 100 times smaller :: 40 times smaller :: 10 times smaller :: 1000 times smaller :: 20 log(100) = 40.
""")
@c.t(1)
def effl(r):
    P_, e = r.choice([10, 24, 50, 65, 100, 150, 300, 500]), r.choice([45, 55, 60, 80, 85, 88, 90, 92, 94]); return N(r"A power supply gives ‹P_› W with an efficiency of ‹e›%. Find its heat.", P_ * (100 / e - 1), [P_ * (1 - e / 100), P_ * 100 / e, P_ * e / 100, P_ * (100 / e - 1) * 2], "W", r"\(‹P_›\left(\frac{1}{‹e/100›}-1\right)=\)‹ANS›.")
@c.t(1)
def lreg(r):
    V = r.choice([3.3, 5, 9, 12, 15, 24, 48]); d_ = V * r.choice([.004, .01, .02, .03, .05]); nl = V + d_; k = r.random() < .6; i = r.choice([1, 2, 5, 10, 20]); return N(r"A supply gives \(‹nl›\) V with no load and \(‹V›\) V with full load. Find its load regulation.", d_ / V * 100, [d_ * 100, d_ / V, d_ / V * 200, d_ * 1e3 / 3], r"\%", r"\(\frac{‹nl›-‹V›}{‹V›}\times100=\)‹ANS›.") if k else N(r"A supply gives \(‹nl›\) V with no load and \(‹V›\) V at ‹i› A. Find its output resistance.", d_ / i * 1e3, [V / i * 1e3, d_ * i * 1e3 if i > 1 else d_ * 500, d_ / i * 100, nl / i * 100], r"m\Omega", r"\(\frac{‹nl›-‹V›}{‹i›}=\)‹ANS›.", )
@c.t(1)
def liner(r):
    a, b, d_ = r.choice([(100, 120, 5), (200, 240, 10), (18, 36, 4), (90, 264, 20), (10, 14, 2), (36, 72, 9)]); d_ = d_ * r.choice([1, 2, 3]); return N(r"The input of a supply changes from ‹a› V to ‹b› V, and its output changes by ‹d_› mV. Find the line regulation.", d_ / (b - a), [d_ / b, d_ / a, d_ / (b - a) * 100, d_ * (b - a) / 100], "mV/V", r"\(\frac{‹d_›\ \mathrm{mV}}{‹b›-‹a›}=\)‹ANS›.")
@c.t(1)
def ripc(r):
    i, C_ = r.choice([.1, .25, .5, 1, 1.5, 2, 3]), r.choice([470, 1000, 2200, 3300, 4700, 10000]); f = 60; v = i / (2 * f * C_ * 1e-6)
    if v > 9: return ripc(r)
    return N(r"A full-wave rectifier (60 Hz line) with a ‹C_› μF filter feeds \(‹i›\) A. Find the peak-to-peak ripple.", v, [2 * v, v / 2, v / 2 / math.sqrt(3), v * 6], "V", r"\(\frac{‹i›}{2(60)(‹C_›\times10^{-6})}=\)‹ANS›.")
@c.t(1)
def ripC(r):
    i, V = r.choice([.2, .5, 1, 2, 3, 5]), r.choice([.5, 1, 1.5, 2, 3]); v = i / (120 * V) * 1e6; return N(r"Which filter capacitor keeps the ripple of a 60 Hz full-wave rectifier at \(‹V›\) V peak to peak with a load of \(‹i›\) A?", v, [2 * v, v / 2, v / 4, v / 3.46], r"\mu F", r"\(\frac{‹i›}{2(60)(‹V›)}=\)‹ANS›.")
@c.t(1)
def hold(r):
    C_, V1, V2, P_ = r.choice([47, 100, 150, 220, 330, 470]), r.choice([300, 310, 325, 390]), r.choice([200, 250, 280]), r.choice([60, 100, 150, 250, 300]); v = C_ * 1e-6 * (V1 ** 2 - V2 ** 2) / 2 / P_ * 1e3; k = r.random() < .6; t = r.choice([10, 16.7, 20]); return N(r"A ‹C_› μF input capacitor is at ‹V1› V when the line fails. The converter takes ‹P_› W and works down to ‹V2› V. Find the hold-up time.", v, [2 * v, C_ * 1e-6 * V1 ** 2 / 2 / P_ * 1e3, C_ * 1e-6 * (V1 - V2) ** 2 / 2 / P_ * 1e3, v / 2], "ms", r"\(\frac{‹C_›\times10^{-6}(‹V1›^2-‹V2›^2)}{2(‹P_›)}=\)‹ANS›.") if k else N(r"A converter takes ‹P_› W. Its input capacitor is at ‹V1› V, and it works down to ‹V2› V. Which capacitor gives a hold-up time of \(‹t›\) ms?", 2 * P_ * t * 1e-3 / (V1 ** 2 - V2 ** 2) * 1e6, [P_ * t * 1e-3 / (V1 ** 2 - V2 ** 2) * 1e6, 2 * P_ * t * 1e-3 / V1 ** 2 * 1e6, 2 * P_ * t * 1e-3 / (V1 - V2) ** 2 * 1e6, 4 * P_ * t * 1e-3 / (V1 ** 2 - V2 ** 2) * 1e6], r"\mu F", r"\(C=\frac{2(‹P_›)(‹t›\times10^{-3})}{‹V1›^2-‹V2›^2}=\)‹ANS›.")
@c.t(1)
def psr(r):
    v, d_ = r.choice([50, 100, 200, 500, 1000]), r.choice([40, 50, 60, 70, 80]); return N(r"A regulator has a PSRR of ‹d_› dB. Its input ripple is ‹v› mV. Find the output ripple.", v / 10 ** (d_ / 20) * 1e3, [v / 10 ** (d_ / 10) * 1e3, v / d_ * 1e3, v / 10 ** (d_ / 20) * 1e4, v / 10 ** (d_ / 20) * 2e3], r"\mu V", r"\(\frac{‹v›\ \mathrm{mV}}{10^{‹d_›/20}}=\)‹ANS›.")
@c.t(1)
def rfq(r):
    V, p = r.choice([5, 12, 15, 24]), r.choice([.1, .2, .5, 1]); rm = p / 2 / math.sqrt(3); return N(r"A supply of ‹V› V has a triangle-shaped ripple of \(‹p›\) V peak to peak. Find the ripple factor in percent.", rm / V * 100, [p / V * 100, p / 2 / V * 100, p / 2 / math.sqrt(2) / V * 100, rm / V * 200], r"\%", r"\(V_{rms}=\frac{‹p›}{2\sqrt3}=‹rm›\) V. \(\frac{‹rm›}{‹V›}\times100=\)‹ANS›.")
@c.t(1)
def mtb(r):
    a, b, d_ = r.choice([200, 500, 800]), r.choice([100, 300, 400, 900]), r.choice([50, 200, 700]); s = a + b + d_; return N(r"The three groups of parts of a supply have failure rates of ‹a›, ‹b› and ‹d_› failures in \(10^9\) hours. Find the MTBF.", 1e9 / s / 1e3, [1e9 / a / 1e3, 1e9 / s / 3e3, (1e9 / a + 1e9 / b + 1e9 / d_) / 1e3, 1e9 / s / 2e3], "thousand\\ h", r"\(\frac{10^9}{‹a›+‹b›+‹d_›}=\)‹ANS›.")

c.module(2, "Linear regulators and LDOs", "Linear & LDO", "Application notes on linear regulators; open electronics notes", r"""
Design with the adjustable three-terminal regulator
Compute dropout, heat, junction temperature and heat sinks
Compare NPN and PMOS pass elements
Explain current limit, foldback and thermal shutdown
""", r"""
Heat of a linear regulator :: P_D=(V_{in}-V_{out})I_o+V_{in}I_q
Efficiency of a linear regulator :: \eta\approx\frac{V_{out}}{V_{in}}\times100
Adjustable regulator output :: V_o=1.25\left(1+\frac{R_2}{R_1}\right)+I_{ADJ}R_2
Current source with a regulator :: I=\frac{1.25}{R}
Smallest input voltage :: V_{in,min}=V_{out}+V_{dropout}
Dropout of a MOSFET LDO :: V_{dropout}=I_oR_{DS(on)}
Junction temperature :: T_J=T_A+P_D(\theta_{JC}+\theta_{CS}+\theta_{SA})
Heat sink needed :: \theta_{SA}=\frac{T_{J,max}-T_A}{P_D}-\theta_{JC}-\theta_{CS}
Series pass transistor with Zener :: V_o=V_Z-V_{BE}
Current limit resistor :: I_{max}=\frac{0.7}{R_{SC}}
""", r"""
A **linear regulator** works like a resistor that changes its value all the time, so the output stays the same.

# 2.1 How it works
!linear | Blocks of a linear regulator. | 520
1. A reference gives a fixed voltage (1.25 V or another value).
2. A divider takes a part of the output.
3. The error amplifier compares the two and drives the **pass transistor**.
The simplest type is an emitter follower with a Zener diode:
@Series pass transistor with Zener

# 2.2 Heat and efficiency
The load current flows through the pass transistor.
@Heat of a linear regulator
where: I_q = quiescent (own) current of the regulator, often very small
@Efficiency of a linear regulator
So a linear regulator is good only when V_in is a little above V_out.
ex: 12 V to 5 V
I_o = 0.5 A, I_q ≈ 0.
$ P_D&=(12-5)(0.5)=3.5\ \mathrm W
$ \eta&\approx\frac{5}{12}=41.7\%
ans: 3.5 W of heat for 2.5 W of output

# 2.3 Dropout and LDOs
@Smallest input voltage
| Pass element | Dropout | Note
| NPN Darlington (78xx) | about 2 V | stable, cheap
| NPN with PNP driver | about 1.2 V | "quasi-LDO"
| PNP | 0.2 to 0.6 V | larger ground current
| **PMOS** | I × R_DS(on), tens of mV | very low ground current
@Dropout of a MOSFET LDO
An **LDO** (low-dropout regulator) needs the right output capacitor: some types oscillate if its series resistance (**ESR**) is too small or too large. Read the data sheet.

# 2.4 The adjustable regulator
The LM317 keeps **1.25 V** between its output and its ADJ pin.
!lm317 | Adjustable three-terminal regulator. | 460
@Adjustable regulator output
where: R_1 = from output to ADJ (120 to 240 Ω) ; R_2 = from ADJ to ground ; I_{ADJ} = about 50 μA, often neglected
@Current source with a regulator
where: R = resistor between output and ADJ, with the load after it

# 2.5 Cooling
Heat flows through thermal resistances like current through resistors.
!thermal | Thermal circuit from the junction to the air. | 480
@Junction temperature
where: T_A = air temperature ; \theta_{JC} = junction to case ; \theta_{CS} = case to sink (paste, pad) ; \theta_{SA} = sink to air, all in °C/W
@Heat sink needed
ex: choose a heat sink
P_D = 10 W, T_J max = 125 °C, T_A = 45 °C, θ_JC = 3, θ_CS = 0.5 °C/W.
$ \theta_{SA}&=\frac{125-45}{10}-3-0.5=4.5\ ^\circ\mathrm{C/W}
ans: 4.5 °C/W or **less**

# 2.6 Built-in protection
@Current limit resistor
- **Constant current limit:** the current can't pass I_max, but in a short circuit the heat is very large.
- **Foldback limit:** the current gets smaller as the output voltage falls, so a short makes less heat. It can fail to start some loads.
- **Thermal shutdown** at about 150 to 175 °C.
- **Reverse diode** from output to input: needed if the output capacitor could push current back.

tip: Key ideas
- Heat = voltage drop × current.
- LM317: 1.25 V across R1.
- A smaller θ_SA means a larger, better heat sink.
- LDO after a switching converter: clean and efficient.

trap:
- Forgetting the dropout at the bottom of the ripple.
- Choosing a heat sink with a larger θ than computed.
- Forgetting that both load current and quiescent current flow.
- Using any capacitor at the output of an LDO.
""", r"""
In a linear regulator, the pass transistor works :: in its linear region :: as a fast switch :: only in cutoff :: as a diode :: It drops the extra voltage.
What voltage does an LM317 keep between OUT and ADJ? :: 1.25 V :: 0.7 V :: 2.5 V :: 5 V :: Its reference.
LDO means :: low-dropout regulator :: low-duty oscillator :: linear diode output :: load-driven output :: Small V_in − V_out.
Which pass element gives the lowest dropout? :: PMOS transistor :: NPN Darlington :: NPN with PNP driver :: Zener diode :: Only I × R_DS(on).
If the input voltage of a linear regulator doubles, its efficiency :: falls to about half :: doubles :: stays the same :: becomes 100% :: η ≈ V_out/V_in.
Foldback current limiting is used to :: reduce the heat in a short circuit :: raise the output voltage :: lower the noise :: remove the ripple :: The short-circuit current is smaller than the maximum.
A heat sink with a smaller thermal resistance :: cools better :: cools worse :: is always lighter :: raises the voltage :: Fewer °C per watt.
What can make an LDO oscillate? :: An output capacitor with the wrong ESR :: A cold heat sink :: A low load voltage :: A long input fuse :: See the data sheet.
What does thermal paste reduce? :: θ from case to sink :: θ from junction to case :: The air temperature :: The load current :: It fills air gaps.
The current that a regulator uses for itself is the :: quiescent current :: inrush current :: foldback current :: ripple current :: Important for battery devices.
Where is an LDO often placed for low noise? :: After a switching converter :: Before the rectifier :: On the ac side :: In parallel with the load :: It removes the switching ripple.
The error amplifier compares a part of the output with :: a reference voltage :: the input voltage :: the load current :: ground only :: And corrects the pass transistor.
An LM317 with one resistor between OUT and ADJ works as :: a constant-current source :: a voltage doubler :: an oscillator :: a crowbar :: I = 1.25/R.
A regulator that turns itself off at about 160 °C has :: thermal shutdown :: foldback :: soft start :: remote sense :: Protection of the chip.
Which regulator is best to change 48 V to 5 V at 5 A? :: A switching converter :: A 7805 :: An LDO :: A Zener diode :: The linear type would make 215 W of heat.
""")
@c.t(2)
def pdq(r):
    a, b, i = r.choice([(12, 5), (9, 5), (24, 12), (15, 12), (5, 3.3), (18, 15), (7.5, 5), (28, 24), (12, 3.3)]) + (r.choice([.1, .25, .5, .8, 1, 1.5]),); return N(r"A linear regulator changes ‹a› V to ‹b› V at \(‹i›\) A. Find its heat (neglect its own current).", (a - b) * i, [a * i, b * i, (a - b) / i if i != 1 else a + b, (a - b) * i / 2], "W", r"\((‹a›-‹b›)(‹i›)=\)‹ANS›.")
@c.t(2)
def ldef(r):
    a, b, i, q = r.choice([(5, 3.3), (4.2, 3.3), (3.7, 3), (3.3, 1.8), (5, 1.8), (12, 9), (6, 5)]) + (r.choice([50, 100, 200, 500]), r.choice([.1, 1, 2, 5])); return N(r"An LDO changes \(‹a›\) V to \(‹b›\) V at ‹i› mA. Its own current is \(‹q›\) mA. Find the efficiency.", b * i / (a * (i + q)) * 100, [(a - b) / a * 100, b * i / (a * (i + q)) * 60, a / b * 60, b * i / ((a + b) * (i + q)) * 100], r"\%", r"\(\frac{‹b›(‹i›)}{‹a›(‹i›+‹q›)}\times100=\)‹ANS›.")
@c.t(2)
def l317(r):
    R1, R2 = r.choice([120, 220, 240]), r.choice([330, 470, 680, 1000, 1500, 2200, 3300]); k = r.random() < .55; V = r.choice([3.3, 5, 9, 12, 15, 24]); return N(r"An LM317 has \(R_1=‹R1›\ \Omega\) and \(R_2=‹R2›\ \Omega\). Neglect the ADJ current. Find the output voltage.", 1.25 * (1 + R2 / R1), [1.25 * R2 / R1, 1.25 * (1 + R1 / R2), 1.25 * (1 + R2 / R1) * 2, 2.5 * (1 + R2 / R1) * .7], "V", r"\(1.25\left(1+\frac{‹R2›}{‹R1›}\right)=\)‹ANS›.") if k else N(r"An LM317 has \(R_1=‹R1›\ \Omega\). Which \(R_2\) gives \(‹V›\) V (neglect the ADJ current)?", R1 * (V / 1.25 - 1), [R1 * V / 1.25, R1 / (V / 1.25 - 1) if abs(V - 2.5) > .5 else R1 * 3, R1 * (V / 1.25 + 1), R1 * (V - 1.25)], r"\Omega", r"\(R_2=‹R1›\left(\frac{‹V›}{1.25}-1\right)=\)‹ANS›.")
@c.t(2)
def cs317(r):
    i = r.choice([20, 50, 100, 150, 350, 500, 700, 1000]); return N(r"An LM317 works as a constant-current source of ‹i› mA. Find its resistor.", 1250 / i, [700 / i, 1250 / i * 2, i / 1250 * 10, 1250 / i / 4], r"\Omega", r"\(\frac{1.25}{‹i›\times10^{-3}}=\)‹ANS›.")
@c.t(2)
def tjq(r):
    P_, ta, a, b, s = r.choice([2, 3.5, 5, 8, 10, 15]), r.choice([25, 35, 40, 50]), r.choice([1.5, 3, 5]), r.choice([.2, .5, 1]), r.choice([2, 4, 6, 8]); return N(r"A regulator makes \(‹P_›\) W of heat in air at ‹ta› °C. \(\theta_{JC}=‹a›\), \(\theta_{CS}=‹b›\) and \(\theta_{SA}=‹s›\) °C/W. Find the junction temperature.", ta + P_ * (a + b + s), [P_ * (a + b + s), ta + P_ * s, ta + P_ * a, ta + P_ * (a + b + s) * 1.5], r"^\circ C", r"\(‹ta›+‹P_›(‹a›+‹b›+‹s›)=\)‹ANS›.")
@c.t(2)
def hsq(r):
    P_, tj, ta, a, b = r.choice([5, 8, 10, 12, 20]), r.choice([110, 125, 150]), r.choice([25, 40, 50]), r.choice([.8, 1, 1.5, 2]), r.choice([.2, .5]); v = (tj - ta) / P_ - a - b
    if v < .4: return hsq(r)
    return N(r"A transistor makes ‹P_› W. Its junction must stay below ‹tj› °C in air at ‹ta› °C. \(\theta_{JC}=‹a›\) and \(\theta_{CS}=‹b›\) °C/W. Find the largest allowed \(\theta_{SA}\).", v, [(tj - ta) / P_, (tj - ta) / P_ + a + b, tj / P_ - a - b, v / 2], r"^\circ C/W", r"\(\frac{‹tj›-‹ta›}{‹P_›}-‹a›-‹b›=\)‹ANS›.")
@c.t(2)
def drp(r):
    Ro, i, V = r.choice([80, 120, 200, 300, 500]), r.choice([100, 250, 300, 500]), r.choice([1.8, 2.5, 3, 3.3]); d_ = Ro * i / 1e6; k = r.random() < .5; return N(r"A PMOS LDO has \(R_{DS(on)}=‹Ro›\ \mathrm{m\Omega}\). Find its dropout voltage at ‹i› mA.", d_ * 1e3, [Ro / i * 100, d_ * 1e4, d_ * 500, i / Ro * 100 if i != Ro else d_ * 3e3], "mV", r"\((‹Ro›\times10^{-3})(‹i›\times10^{-3})=\)‹ANS›.") if k else N(r"A PMOS LDO with \(R_{DS(on)}=‹Ro›\ \mathrm{m\Omega}\) must give \(‹V›\) V at ‹i› mA. Find the lowest input voltage.", V + d_, [V - d_ if d_ > .06 * V else V * 1.3, V + 10 * d_, V + 2, V * 2], "V", r"\(V_{dropout}=(‹Ro/1e3›)(‹i/1e3›)=‹d_›\) V. \(‹V›+‹d_›=\)‹ANS›.", 5)
@c.t(2)
def rsc(r):
    i = r.choice([.2, .5, 1, 1.4, 2, 3.5, 5]); return N(r"A current limit uses a transistor that turns on at 0.7 V. Which sense resistor gives a limit of \(‹i›\) A?", .7 / i, [i / .7, .7 * i if i != 1 else 1.4, 1.25 / i, .35 / i], r"\Omega", r"\(\frac{0.7}{‹i›}=\)‹ANS›.")
@c.t(2)
def serz(r):
    Z, V, i, R = r.choice([(5.6, 12), (6.2, 10), (9.1, 15), (12.7, 20), (15.7, 24)]) + (r.choice([.2, .5, 1]), r.choice([220, 470, 1000])); k = r.random() < .5; return N(r"A series regulator has a \(‹Z›\) V Zener diode at the base of an NPN transistor (\(V_{BE}=0.7\) V). Its input is ‹V› V. Find the output voltage.", Z - .7, [Z + .7 if Z < 8 else Z * 1.1, V - .7, V - Z, Z / 2], "V", r"\(‹Z›-0.7=\)‹ANS›.") if k else N(r"A series regulator has a \(‹Z›\) V Zener diode at the base of an NPN transistor (\(V_{BE}=0.7\) V). The input is ‹V› V and the load takes \(‹i›\) A. Find the heat in the transistor.", (V - Z + .7) * i, [(V - Z) * i * .8, V * i, (Z - .7) * i, (V - Z - .7) * i * 1.6], "W", r"\(V_o=‹Z›-0.7=‹Z-.7›\) V. \((‹V›-‹Z-.7›)(‹i›)=\)‹ANS›.")

c.module(3, "Non-isolated switching converters: buck, boost, buck-boost", "Buck, boost, buck-boost", "Open course notes on power electronics; application notes on dc-dc converters", r"""
Find the duty cycle of the three basic converters
Choose the inductor and the output capacitor
Tell continuous from discontinuous conduction
Estimate the losses of the switch and diode
""", r"""
Buck converter :: V_o=D\,V_{in}
Boost converter :: V_o=\frac{V_{in}}{1-D}
Buck-boost converter :: |V_o|=\frac{D}{1-D}V_{in}
Buck inductor ripple :: \Delta I_L=\frac{V_o(1-D)}{f_sL}
Boost inductor ripple :: \Delta I_L=\frac{V_{in}D}{f_sL}
Buck output ripple :: \Delta V_o=\frac{\Delta I_L}{8f_sC}
Boost output ripple :: \Delta V_o=\frac{I_oD}{f_sC}
Average inductor current of a boost :: I_L=\frac{I_o}{1-D}
Conduction loss of the switch :: P_{cond}=I^2R_{DS(on)}D
Switching loss :: P_{sw}=\tfrac12V_{in}I_o(t_r+t_f)f_s
Gate drive loss :: P_g=Q_gV_gf_s
Edge of continuous conduction (buck) :: I_{o,crit}=\frac{\Delta I_L}{2}
""", r"""
A switching converter stores energy in an **inductor** while the switch is on, and gives it to the output while the switch is off.

# 3.1 The rule behind all converters
In steady state, the average voltage of an inductor is **zero** (volt-second balance), and the average current of a capacitor is zero.
The **duty cycle** is D = t_on/T, with T = 1/f_s.

# 3.2 Buck (step-down)
!buck | Buck converter and its inductor current. | 620
On: the inductor has V_in − V_o. Off: it has −V_o, and the current flows through the diode.
@Buck converter
@Buck inductor ripple
where: f_s = switching frequency ; L = inductance
Choose L so that the ripple is **20 to 40%** of the output current.
@Buck output ripple
where: C = output capacitor; its ESR adds ΔI_L × ESR to the ripple
ex: 12 V to 5 V at 3 A
f_s = 300 kHz, ripple 30% of 3 A = 0.9 A.
$ D&=\frac{5}{12}=0.417
$ L&=\frac{5(1-0.417)}{(300\times10^3)(0.9)}=10.8\ \mathrm{\mu H}
ans: choose 10 μH with a saturation current above 3.5 A

# 3.3 Boost (step-up)
!boost | Boost converter. | 460
@Boost converter
@Boost inductor ripple
@Average inductor current of a boost
where: I_o = output current
@Boost output ripple
Limits: the output can't go below V_in, a short circuit is not blocked by the switch, and D above about 0.85 gives poor efficiency.

# 3.4 Buck-boost (inverting)
!bboost | Inverting buck-boost converter. | 460
@Buck-boost converter
The output is **negative**. With D < 0.5 the size is smaller than V_in; with D > 0.5 it is larger. Converters with a positive output: SEPIC, Zeta, and the four-switch buck-boost.
| Converter | Output | Input current | Output current
| Buck | lower | pulsed | smooth
| Boost | higher | smooth | pulsed
| Buck-boost | lower or higher, negative | pulsed | pulsed
| Ćuk | lower or higher, negative | smooth | smooth
| SEPIC | lower or higher, positive | smooth | pulsed

# 3.5 Continuous and discontinuous conduction
**CCM:** the inductor current never reaches zero. **DCM:** it rests at zero for part of the cycle; this happens at light load. In DCM the output depends on the load, not only on D.
@Edge of continuous conduction (buck)

# 3.6 Losses
@Conduction loss of the switch
where: I = rms current while on, about the output current of a buck
@Switching loss
where: t_r,\ t_f = rise and fall time of the switch
@Gate drive loss
where: Q_g = gate charge ; V_g = drive voltage
A diode loses V_F × I_o × (1 − D). In a **synchronous** converter a second MOSFET takes the place of the diode, which helps most at low output voltage. A dead time prevents both MOSFETs from being on together (**shoot-through**).
**Frequency choice:** a higher frequency makes L and C smaller but raises the switching loss.
**Soft switching** (ZVS, ZCS) turns the switch on or off at zero voltage or zero current.

tip: Key ideas
- Buck: D. Boost: 1/(1 − D). Buck-boost: D/(1 − D).
- The inductor of a boost carries the **input** current.
- Ripple current goes down with f and L.

trap:
- Using I_o for the inductor of a boost.
- Forgetting the saturation current of the inductor.
- Using CCM formulas at very light load.
""", r"""
Which converter gives an output lower than its input only? :: Buck :: Boost :: Buck-boost :: SEPIC :: V_o = D V_in.
Which converter gives an output higher than its input only? :: Boost :: Buck :: Ćuk :: Zeta :: V_in/(1 − D).
The output of a basic buck-boost converter is :: negative :: positive :: always equal to V_in :: ac :: Inverting.
In steady state, the average voltage across the inductor is :: zero :: V_in :: V_o :: D V_in :: Volt-second balance.
What happens in DCM? :: The inductor current reaches zero in each cycle :: The switch stays on :: The output is short-circuited :: The capacitor is removed :: At light load.
What does a synchronous converter use in place of the diode? :: A MOSFET :: A Zener diode :: A resistor :: A relay :: Lower loss.
What prevents shoot-through? :: Dead time :: A larger inductor :: A higher duty cycle :: More gate charge :: Both switches must never be on together.
A higher switching frequency makes the inductor :: smaller, but the switching loss larger :: larger and the loss smaller :: larger and the loss larger :: useless :: A trade-off.
Which converter has a smooth input current? :: Boost :: Buck :: Buck-boost :: Half-wave rectifier :: The inductor is at the input.
Which converter has positive output, lower or higher than its input? :: SEPIC :: Buck :: Boost :: Inverting buck-boost :: One switch, two inductors.
What must the inductor's saturation current exceed? :: The peak inductor current :: The average input voltage :: The ripple voltage :: The gate current :: Otherwise L falls quickly.
The usual inductor ripple of a buck converter is :: 20 to 40% of the output current :: 1% :: 100 to 200% :: exactly zero :: A good compromise.
Why can a boost converter not protect against a short at its output? :: There is a direct path through the inductor and diode :: It has no capacitor :: The switch is in series with the load :: Its duty cycle is zero :: The switch is not in that path.
Zero-voltage switching reduces :: switching loss :: load current :: output voltage :: the number of turns :: The switch changes state at 0 V.
Which loss of a MOSFET grows with the switching frequency? :: Switching and gate loss :: Conduction loss only :: Copper loss of the cable :: Leakage only :: Each switching costs energy.
""")
@c.t(3)
def dq(r):
    t = r.choice(["buck", "boost", "inverting buck-boost"]); a, b = r.choice([(12, 5), (12, 3.3), (24, 12), (48, 12), (5, 1.8), (19, 12)] if t == "buck" else [(5, 12), (12, 24), (3.7, 5), (24, 48), (12, 19)] if t == "boost" else [(12, 5), (12, 15), (5, 12), (24, 12), (9, 12)]); D = b / a if t == "buck" else 1 - a / b if t == "boost" else b / (a + b); F_ = {"buck": r"\frac{V_o}{V_{in}}=\frac{‹b›}{‹a›}", "boost": r"1-\frac{V_{in}}{V_o}=1-\frac{‹a›}{‹b›}"}.get(t, r"\frac{|V_o|}{V_{in}+|V_o|}=\frac{‹b›}{‹a›+‹b›}"); s = "−" if t[0] == "i" else ""
    return N(r"‹'An' if t[0]=='i' else 'A'› ‹t› converter changes \(‹a›\) V to ‹s›‹b› V. Find the duty cycle.", D, [1 - D, a / (a + b), min(a, b) / max(a, b), D / 2], "", r"\(D=" + F_ + r"=\)‹ANS›.")
@c.t(3)
def voq(r):
    t = r.choice(["buck", "boost", "inverting buck-boost"]); V, D = r.choice([5, 9, 12, 24, 48]), r.choice([.2, .25, .3, .4, .6, .7, .75]); f = {"buck": D, "boost": 1 / (1 - D)}.get(t, D / (1 - D)); return N(r"‹'An' if t[0]=='i' else 'A'› ‹t› converter in CCM has \(V_{in}=‹V›\) V and D = ‹D›. Find the size of its output voltage.", V * f, [V * x for x in (D, 1 / (1 - D), D / (1 - D), 1 - D)], "V", r"\(" + {"buck": r"‹D›(‹V›)", "boost": r"\frac{‹V›}{1-‹D›}"}.get(t, r"\frac{‹D›}{1-‹D›}(‹V›)") + r"=\)‹ANS›.")
@c.t(3)
def lbuck(r):
    (a, b), f, L = r.choice([(12, 5), (12, 3.3), (24, 12), (24, 5), (5, 1.8), (48, 12)]), r.choice([100, 200, 300, 500, 1000]), r.choice([2.2, 4.7, 10, 22, 47]); D = b / a; k = r.random() < .5; i = r.choice([1, 2, 3, 5, 10]); dI = .3 * i; v = b * (1 - D) / (f * 1e3 * L * 1e-6); return N(r"A buck converter changes ‹a› V to ‹b› V at ‹f› kHz with \(L=‹L›\ \mathrm{\mu H}\). Find the inductor ripple current.", v, [b * D / (f * L * 1e-3) if abs(D - .5) > .03 else v * 3, a * (1 - D) / (f * L * 1e-3), v / 2, 2 * v], "A", r"\(D=\frac{‹b›}{‹a›}=‹D›\). \(\frac{‹b›(1-‹D›)}{(‹f›\times10^3)(‹L›\times10^{-6})}=\)‹ANS›.") if k else N(r"A buck converter changes ‹a› V to ‹b› V at ‹i› A and ‹f› kHz. Which inductor gives a ripple of 30% of the output current?", b * (1 - D) / (f * 1e3 * dI) * 1e6, [b * (1 - D) / (f * 1e3 * i) * 1e6, a * (1 - D) / (f * 1e3 * dI) * 1e6, b * (1 - D) / (f * 1e3 * dI) * 5e5, b * (1 - D) / (f * 1e3 * dI) * 2e6], r"\mu H", r"\(\Delta I_L=0.3(‹i›)=‹dI›\) A. \(\frac{‹b›(1-‹D›)}{(‹f›\times10^3)(‹dI›)}=\)‹ANS›.")
@c.t(3)
def lboost(r):
    (a, b), f, L, i = r.choice([(5, 12), (12, 24), (3.6, 5), (24, 48), (12, 19)]), r.choice([100, 200, 400, 500]), r.choice([4.7, 10, 22, 33]), r.choice([.5, 1, 2, 3]); D = 1 - a / b; k = r.random() < .5; v = a * D / (f * L * 1e-3); return N(r"A boost converter changes \(‹a›\) V to ‹b› V at ‹f› kHz with \(L=‹L›\ \mathrm{\mu H}\). Find the inductor ripple current.", v, [b * D / (f * L * 1e-3), v / 2, 2 * v, a / (f * L * 1e-3)], "A", r"\(D=1-\frac{‹a›}{‹b›}=‹D›\). \(\frac{‹a›(‹D›)}{(‹f›\times10^3)(‹L›\times10^{-6})}=\)‹ANS›.") if k else N(r"A boost converter changes \(‹a›\) V to ‹b› V and gives \(‹i›\) A. Find the average inductor current (no losses).", i / (1 - D), [i, i * (1 - D), i / D, i / (1 - D) * 2], "A", r"\(D=1-\frac{‹a›}{‹b›}=‹D›\). \(\frac{‹i›}{1-‹D›}=\)‹ANS›.")
@c.t(3)
def cbuck(r):
    dI, f, C_ = r.choice([.5, .8, 1, 1.5, 2]), r.choice([100, 200, 300, 500]), r.choice([10, 22, 47, 100]); v = dI / (8 * f * 1e3 * C_ * 1e-6) * 1e3; e = r.choice([5, 10, 20]); k = r.random() < .6; return N(r"A buck converter has a ripple current of \(‹dI›\) A at ‹f› kHz and an ideal output capacitor of ‹C_› μF. Find the output ripple voltage.", v, [8 * v, v / 2, 2 * v, v * 4], "mV", r"\(\frac{‹dI›}{8(‹f›\times10^3)(‹C_›\times10^{-6})}=\)‹ANS›.") if k else N(r"The output capacitor of a buck converter has an ESR of ‹e› mΩ. The ripple current is \(‹dI›\) A. Find the ripple voltage from the ESR.", e * dI, [e / dI if dI != 1 else e * 3, e * dI / 8, e * dI / 2, e * dI * 2], "mV", r"\((‹e›\times10^{-3})(‹dI›)=\)‹ANS›.")
@c.t(3)
def cboost(r):
    i, D, f, V = r.choice([.5, 1, 2, 3]), r.choice([.4, .5, .6, .7]), r.choice([100, 200, 400]), r.choice([20, 50, 100, 200]); v = i * D / (f * 1e3 * V * 1e-3) * 1e6; return N(r"A boost converter gives \(‹i›\) A with D = ‹D› at ‹f› kHz. Which output capacitor keeps the ripple at ‹V› mV (ESR neglected)?", v, [v / 8, i / (f * V) * 1e6 * (1 - D) if D != .5 else 2 * v, i / (f * V) * 1e6, v / 2], r"\mu F", r"\(\frac{‹i›(‹D›)}{(‹f›\times10^3)(‹V›\times10^{-3})}=\)‹ANS›.")
@c.t(3)
def swl(r):
    V, i, t, f = r.choice([12, 24, 48]), r.choice([2, 5, 10, 15]), r.choice([20, 30, 40, 60]), r.choice([100, 200, 300, 500]); v = .5 * V * i * t * 1e-9 * f * 1e3; return N(r"A MOSFET switches ‹V› V and ‹i› A at ‹f› kHz. Its rise and fall time together are ‹t› ns. Find the switching loss.", v, [2 * v, v / 2, v * 10, v / 5], "W", r"\(\tfrac12(‹V›)(‹i›)(‹t›\times10^{-9})(‹f›\times10^3)=\)‹ANS›.")
@c.t(3)
def cndl(r):
    i, R, D, vf = r.choice([3, 5, 8, 10, 15]), r.choice([5, 8, 10, 15, 20]), r.choice([.15, .275, .4, .5]), r.choice([.4, .5, .7]); k = r.random() < .5; v = i * i * R / 1e3 * D; return N(r"The switch of a buck converter has \(R_{DS(on)}=‹R›\ \mathrm{m\Omega}\). It carries ‹i› A with D = ‹D›. Find the conduction loss.", v, [i * i * R / 1e3, i * R / 1e3 * D, i * i * R / 1e3 * (1 - D) if D != .5 else v / 2, v * 4], "W", r"\(‹i›^2(‹R›\times10^{-3})(‹D›)=\)‹ANS›.") if k else N(r"The diode of a buck converter drops \(‹vf›\) V at ‹i› A, and D = ‹D›. Find its loss.", vf * i * (1 - D), [vf * i * D if D != .5 else vf * i * 2, vf * i, vf * i * (1 - D) / 2, vf * i * (1 - D) * 3], "W", r"\(‹vf›(‹i›)(1-‹D›)=\)‹ANS›.")
c.cases(3, "Which converter fits: {}?", {"Buck": "12 V in a car to 5 V for a phone", "Boost": "one 3.7 V cell to 12 V for LEDs", "Inverting buck-boost": "+12 V to −12 V for an amplifier", "SEPIC": "a 9 to 16 V car battery to a steady +12 V with one switch"}, "The {k} converter.")

c.module(4, "Isolated converters: flyback, forward, push-pull", "Isolated converters", "Open course notes on power electronics; application notes on isolated converters", r"""
Explain why isolation is needed
Find duty cycle and turns ratio of each converter
Compute the voltage stress of the switch
Choose a converter for a power level
""", r"""
Flyback converter :: V_o=V_{in}\,n\,\frac{D}{1-D}
Reflected voltage of a flyback :: V_R=\frac{V_o+V_F}{n}
Switch voltage of a flyback :: V_{DS}=V_{in}+V_R+V_{spike}
Energy stored in each cycle :: E=\tfrac12L_pI_{pk}^2
Power of a flyback in DCM :: P=\tfrac12L_pI_{pk}^2f_s
Forward converter :: V_o=n\,D\,V_{in}
Push-pull and full bridge :: V_o=2n\,D\,V_{in}
Half bridge :: V_o=n\,D\,V_{in}
Diode voltage of a flyback :: V_{RRM}=V_o+n\,V_{in}
""", r"""
**Isolation** means that no metal path joins input and output. It protects people from the line voltage, breaks ground loops, and lets the turns ratio do most of the voltage change. In all formulas here, **n = N_s/N_p**.

# 4.1 Flyback
!flyback | Flyback converter. | 520
The transformer is really a **coupled inductor**. Switch on: energy goes into the air gap. Switch off: the energy goes to the output. The dots show opposite winding directions.
@Flyback converter
@Energy stored in each cycle
where: L_p = primary inductance ; I_{pk} = peak primary current
@Power of a flyback in DCM
When the switch turns off, the output voltage appears at the primary:
@Reflected voltage of a flyback
where: V_F = drop of the output diode
@Switch voltage of a flyback
where: V_{spike} = peak from the leakage inductance
An **RCD clamp** or TVS diode limits the spike.
@Diode voltage of a flyback
The flyback has the fewest parts and easily gives **many outputs**. Good up to about 100 to 150 W.
ex: a wall charger
V_in = 300 V, V_o = 12 V, V_F = 0.5 V, n = 0.1.
$ V_R&=\frac{12+0.5}{0.1}=125\ \mathrm V
$ V_{DS}&=300+125+75=500\ \mathrm V
ans: with a spike of 75 V, use a MOSFET of 650 V

# 4.2 Forward
!forward | Forward converter. | 560
Energy goes to the output **while the switch is on**, like a buck converter with a transformer. It needs an output inductor and a **reset** of the core (third winding, or two switches) in each cycle, so D stays below 0.5 with a 1:1 reset winding.
@Forward converter

# 4.3 Two or more switches
The core is used in both directions, so it can be smaller.
@Push-pull and full bridge
where: D = duty cycle of **one** switch, at most 0.5
@Half bridge
| Converter | Switches | Switch voltage | Power
| Flyback | 1 | V_in + V_R + spike | to 150 W
| Forward | 1 or 2 | 2V_in (one switch) | 50 to 500 W
| Push-pull | 2 | 2V_in | 100 W to 1 kW, low input voltage
| Half bridge | 2 | V_in | 200 W to 1 kW
| Full bridge | 4 | V_in | 500 W and more
| LLC resonant | 2 | V_in | 100 W to 1 kW, very efficient
**Flux walking:** in push-pull converters, a small difference between the two halves pushes the core to saturation. Current-mode control or a series capacitor (half bridge) prevents it.

# 4.4 Feedback across the barrier
The output voltage must reach the controller without breaking the isolation.
- **Optocoupler with a TL431:** the most used way.
- **Primary-side regulation:** reads the voltage of an auxiliary winding; no optocoupler.
- Digital isolators with capacitors or tiny transformers.
Safety needs **creepage** (distance along the surface) and **clearance** (distance through air) between the two sides.

tip: Key ideas
- Flyback: stores, then gives. Forward: gives at once.
- Turns ratio sets the working range of D.
- Push-pull stress = 2V_in; bridge stress = V_in.

trap:
- Mixing up n = N_s/N_p and its inverse.
- Forgetting the leakage spike.
- Using a flyback transformer without an air gap.
""", r"""
In which converter does the transformer store the energy first and give it later? :: Flyback :: Forward :: Push-pull :: Full bridge :: It is a coupled inductor.
Why does the core of a flyback have an air gap? :: To store energy without saturation :: To cool the wire :: To raise the frequency :: To cut the output :: Most energy sits in the gap.
What does an RCD clamp do? :: It limits the voltage spike of the leakage inductance :: It sets the frequency :: It regulates the output :: It stores the hold-up energy :: It protects the MOSFET.
Why does a forward converter need a reset winding? :: To bring the flux of the core back in each cycle :: To drive the fan :: To add an output :: To lower the frequency :: Else the core saturates.
Which converter is best for a 10 W charger with few parts? :: Flyback :: Full bridge :: Push-pull :: LLC with four switches :: One switch, one magnetic part.
Which converter fits 2 kW best? :: Full bridge :: Flyback :: Linear regulator :: Buck-boost :: Four switches share the work.
The switch of a push-pull converter must block about :: 2 V_in :: V_in :: V_in/2 :: V_o :: The other half of the primary adds V_in.
Which part usually carries the feedback across the isolation? :: Optocoupler :: Electrolytic capacitor :: Bridge rectifier :: Fuse :: Light crosses the barrier.
Creepage is the distance :: along the surface between two conductors :: through the air :: through the core :: between two boards :: Clearance is through air.
Which problem can saturate the core of a push-pull converter? :: Flux walking :: Ripple :: Hold-up :: Derating :: Unequal halves.
What does isolation NOT do? :: Raise the efficiency by itself :: Protect people :: Break ground loops :: Allow large voltage ratios :: It may even add loss.
What is the largest duty cycle of one switch in a half bridge? :: 0.5 :: 0.9 :: 1 :: 0.25 :: The two switches take turns.
Which converter needs an output inductor? :: Forward :: Flyback :: Half-wave rectifier :: Zener regulator :: It works like a buck.
Which converter easily gives several outputs with one magnetic part? :: Flyback :: Buck :: Boost :: LDO :: One winding for each output.
An LLC converter is efficient because it uses :: soft switching :: hard switching :: a linear regulator :: no transformer :: Zero-voltage switching.
""")
RT = [(300, 12, .1), (300, 5, .05), (48, 12, .5), (24, 5, .25), (325, 24, .15), (150, 12, .1), (48, 5, .2)]
@c.t(4)
def flyd(r):
    V, o, n = r.choice(RT); x = o / (V * n); D = x / (1 + x); k = r.random() < .5; d_ = r.choice([.25, .3, .35, .4, .45]); return N(r"A flyback converter changes ‹V› V to ‹o› V with \(n=N_s/N_p=‹n›\). Find the duty cycle in CCM (diode neglected).", D, [x if x < 1 else x / 3, 1 - D, D / 2, o / V * 3], "", r"\(\frac{D}{1-D}=\frac{‹o›}{‹V›(‹n›)}=‹x›\). \(D=\frac{‹x›}{1+‹x›}=\)‹ANS›.") if k else N(r"A flyback converter has \(V_{in}=‹V›\) V, \(n=N_s/N_p=‹n›\) and D = ‹d_›. Find the output voltage in CCM.", V * n * d_ / (1 - d_), [V * n * d_, V * n / (1 - d_), V / n * d_ / (1 - d_) / 10, 2 * V * n * d_], "V", r"\(‹V›(‹n›)\frac{‹d_›}{1-‹d_›}=\)‹ANS›.")
@c.t(4)
def flyv(r):
    V, o, n = r.choice(RT); f = r.choice([.5, .7, 1]); R = (o + f) / n; s = r.choice([20, 50, 75, 100]); k = r.random() < .4; return N(r"A flyback converter gives ‹o› V through a diode of \(‹f›\) V, with \(n=N_s/N_p=‹n›\). Find the voltage reflected to the primary.", R, [(o + f) * n, o - f, (o + f) / n / 2, (o + f) / n * 1.8], "V", r"\(\frac{‹o›+‹f›}{‹n›}=\)‹ANS›.") if k else N(r"A flyback converter has ‹V› V in, ‹o› V out, a diode of \(‹f›\) V and \(n=N_s/N_p=‹n›\). The leakage spike is ‹s› V. Find the peak voltage of the switch.", V + R + s, [V + R, V + s, V + o + s if o > 20 else V + R * 3 + s, 2 * (V + R + s)], "V", r"\(V_R=\frac{‹o›+‹f›}{‹n›}=‹R›\) V. \(‹V›+‹R›+‹s›=\)‹ANS›.")
@c.t(4)
def flyp(r):
    L, i, f = r.choice([100, 200, 300, 500, 800]), r.choice([.8, 1, 1.5, 2, 3]), r.choice([65, 100, 130]); v = .5 * L * 1e-6 * i * i * f * 1e3; k = r.random() < .6; return N(r"A flyback converter in DCM has \(L_p=‹L›\ \mathrm{\mu H}\), a peak current of \(‹i›\) A and ‹f› kHz. Find the power that it takes from the input.", v, [2 * v, v / i if i != 1 else v / 2, v / 4, v * 4], "W", r"\(\tfrac12(‹L›\times10^{-6})(‹i›)^2(‹f›\times10^3)=\)‹ANS›.") if k else N(r"The primary of a flyback transformer has \(‹L›\ \mathrm{\mu H}\) and a peak current of \(‹i›\) A. Find the energy that is stored in each cycle.", .5 * L * i * i, [L * i * i, L * i / 2 if i != 1 else L * 2, L * i * i / 4, 2 * L * i * i], r"\mu J", r"\(\tfrac12(‹L›\times10^{-6})(‹i›)^2=\)‹ANS›.")
@c.t(4)
def isov(r):
    t, m = r.choice([("forward", 1), ("push-pull", 2), ("full-bridge", 2), ("half-bridge", 1)]); V, n, D = r.choice([(48, .5), (300, .1), (24, 1), (360, .15), (48, .25), (400, .05)]) + (r.choice([.2, .3, .35, .4, .45]),); return N(r"A ‹t› converter has \(V_{in}=‹V›\) V, \(n=N_s/N_p=‹n›\) and D = ‹D› for each switch. Find the output voltage.", m * n * D * V, [(3 - m) * n * D * V, n * V * D / (1 - D) * (1 if m == 1 else 1.7), n * V, m * D * V / 2 if n != .5 else n * V * 4], "V", r"\(V_o=‹'2' if m==2 else ''›nDV_{in}=‹'2' if m==2 else ''›(‹n›)(‹D›)(‹V›)=\)‹ANS›.")
@c.t(4)
def ton_(r):
    t = r.choice(["push-pull", "half-bridge", "full-bridge", "one-switch forward (1:1 reset)"]); V = r.choice([12, 24, 48, 100, 160, 325, 400]); m = 1 if "bridge" in t else 2; return N(r"A ‹t› converter has ‹V› V at its input. What voltage must each switch block (spikes neglected)?", m * V, [(3 - m) * V, V / 2, 4 * V, V * 1.41], "V", r"In this converter, the stress is ‹'' if m==1 else 'twice '›the input voltage: ‹ANS›.")
@c.t(4)
def dioq(r):
    V, o, n = r.choice(RT); V = V * r.choice([1, 1.1, 1.25]); return N(r"A flyback converter gives ‹o› V with a largest input of \(‹V›\) V and \(n=N_s/N_p=‹n›\). Find the reverse voltage of the output diode.", o + n * V, [o + V, n * V, o, o + V * n / 2], "V", r"\(‹o›+‹n›(‹V›)=\)‹ANS›.")
@c.t(4)
def nrat(r):
    V, o, D, f = r.choice([(300, 12, .4), (250, 5, .35), (36, 5, .4), (300, 24, .4), (36, 12, .45), (18, 5, .4)]) + (r.choice([.5, .7]),); return N(r"A forward converter must give ‹o› V plus \(‹f›\) V of diode drop from ‹V› V with D = ‹D›. Find the turns ratio \(N_s/N_p\).", (o + f) / (V * D), [o * D / V, (o + f) * D / V, (o + f) / V, V * D / (o + f)], "", r"\(\frac{‹o›+‹f›}{‹V›(‹D›)}=\)‹ANS›.")
c.cases(4, "Which converter fits best: {}?", {"Flyback": "a 12 W phone charger with two small outputs", "Full bridge": "a 3 kW battery charger|a 2 kW server supply with four switches", "Push-pull": "a 500 W car inverter from 12 V, with two switches to ground", "LLC resonant": "a 250 W supply for a television with very high efficiency and soft switching", "Forward": "a 200 W supply with one switch, an output inductor and a reset winding"}, "The {k} converter.")

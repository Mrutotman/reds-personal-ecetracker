from instr_core import *

c.module(1, "Measurement systems and sensors", "Measurement", "Open instrumentation notes", r"""
Name the parts of a measuring system
Read a data sheet: range, accuracy, resolution, repeatability
Compute errors and combine them
Calibrate a sensor with zero and span
""", r"""
Span :: \text{span}=x_{max}-x_{min}
Sensitivity :: S=\frac{\Delta\,\text{output}}{\Delta\,\text{input}}
Error :: e=x_{measured}-x_{true}
Error in percent of full scale :: e_{FS}=\frac{\text{error}}{\text{span}}\times100
Error in percent of reading :: e_{R}=\frac{\text{error}}{\text{reading}}\times100
Combined random error (root sum square) :: e_T=\sqrt{e_1^2+e_2^2+e_3^2}
First-order sensor :: y(t)=y_\infty\left(1-e^{-t/\tau}\right)
Two-point calibration :: y=\frac{y_2-y_1}{x_2-x_1}\,(x-x_1)+y_1
Loading error :: \frac{V_{meas}}{V_{true}}=\frac{R_{in}}{R_{in}+R_s}
""", r"""
# 1.1 Parts of a measuring system
!chain | From the process to the number on the screen. | 540
| Part | Job | Example
| Sensor | feels the process | Pt100, strain gauge
| Signal conditioning | amplifies, filters, isolates | bridge amplifier
| Transmitter | sends a standard signal | 4 to 20 mA
| ADC and controller | makes a number and acts | PLC analog input
| Display | shows and stores | HMI, historian
On a drawing, each instrument has a **tag**. The first letter is the variable: **T** temperature, **P** pressure, **F** flow, **L** level. The next letters are the job: **T** transmitter, **I** indicator, **C** controller, **V** valve, **S** switch.
So **TT-101** is a temperature transmitter, and **FIC-203** is a flow indicating controller. Instruments of one loop share the number.

# 1.2 Range, span and sensitivity
A transmitter for −50 to 150 °C has the **range** −50 to 150 °C.
@Span
Its span is 200 °C.
@Sensitivity
For 4 to 20 mA over 200 °C, the sensitivity is 0.08 mA/°C.

# 1.3 Words of the data sheet
| Word | Meaning
| Accuracy | how near the reading is to the true value
| Repeatability | how near the readings are to each other
| Resolution | smallest change that you can see
| Hysteresis | different reading going up and going down
| Linearity | distance from a straight line
| Drift | slow change with time or temperature
!target | Accuracy and repeatability are not the same. | 480
A sensor with good repeatability but bad accuracy can be repaired by **calibration**.

# 1.4 Errors
@Error
A data sheet gives the limit in one of two ways.
@Error in percent of full scale
@Error in percent of reading
**% of full scale is the same size everywhere.** At a small reading, it is a large part of the value.
ex: 0 to 10 bar sensor, ±0.5% FS, reading 1 bar
$ \text{error}&=\pm0.005(10)=\pm0.05\ \mathrm{bar}
$ e_R&=\frac{0.05}{1}\times100=5\%
ans: 0.5% of full scale is 5% of this reading. Choose a sensor with a smaller range.
Independent errors do not all go in the same direction. Combine them with:
@Combined random error (root sum square)

# 1.5 Speed
Most sensors answer like a first-order system.
@First-order sensor
where: y_\infty = final value ; \tau = time constant
| Time | Part of the final value
| 1τ | 63.2%
| 2τ | 86.5%
| 3τ | 95.0%
| 5τ | 99.3%
A thermowell protects a sensor, but it makes τ much larger.

# 1.6 Calibration
1. Apply the low point. Adjust **zero** until the output is right.
2. Apply the high point. Adjust **span**.
3. Repeat, because zero and span can influence each other.
4. Check 0, 25, 50, 75, 100% going up, then going down.
5. Write the "as found" and "as left" values in the record.
@Two-point calibration
where: x_1, x_2 = raw readings at the two points ; y_1, y_2 = true values

# 1.7 Loading
A meter with a low input resistance pulls the signal down.
@Loading error
where: R_{in} = input resistance of the meter ; R_s = resistance of the source

tip: Do it like this
- Choose a range so that the normal value is at 50 to 75%.
- Compare % FS and % reading before you buy.
- Calibrate with a reference that is at least 4 times better.

trap:
- 0.1 °C resolution read as 0.1 °C accuracy.
- Calibration with one point only: the span stays wrong.
- Waiting for only 1τ before you write the value.
""", r"""
The tag on a drawing is PT-204. What is it? :: A pressure transmitter :: A pump timer :: A pressure valve :: A temperature probe :: P = pressure, T = transmitter.
The tag on a drawing is LIC-101. What does it do? :: Shows and controls a level :: Switches a lamp :: Transmits a flow :: Records a pressure :: Level, indicating, controller.
Which instruments belong to one loop? :: FT-12, FIC-12 and FV-12 :: FT-12, TT-13 and PT-14 :: FT-12, FT-13 and FT-14 :: FIC-12 and TIC-13 :: The same loop number.
Five readings of a 100.0 °C bath are 97.1, 97.0, 97.1, 97.1, 97.0. The sensor has :: good repeatability, bad accuracy :: good accuracy, bad repeatability :: both good :: both bad :: All near each other, but 3 °C low.
How do you repair such a sensor (always 3 °C low)? :: Calibrate it :: Add an averaging filter :: Buy a better display :: Shorten the cable :: A constant error can be removed.
A display shows 25.37 °C, and the accuracy is ±1 °C. What do you really know? :: The value is between about 24.4 and 26.4 °C :: The value is exactly 25.37 °C :: The value is 25.37 ± 0.01 °C :: Nothing at all :: Resolution is not accuracy.
A 0 to 100 bar sensor with 0.5% FS measures 5 bar. Is it a good choice? :: No, the error is 10% of the reading :: Yes, the error is 0.5% of the reading :: Yes, because 100 > 5 :: No, 5 bar destroys it :: 0.5 bar of 5 bar.
The reading at 50% is 50.2 going up and 49.4 going down. What is it? :: Hysteresis :: Drift :: Noise :: Loading :: Depends on the direction.
A level sensor reads right in the morning and 2% high in the hot afternoon. What is it? :: Temperature drift :: Hysteresis :: Bad resolution :: Quantization :: It changes with the temperature.
At the low point the output is right, and at the high point it is 2% low. What do you adjust? :: Span :: Zero :: The supply :: The filter :: The slope is wrong.
The error is +0.4 mA at all points. What do you adjust? :: Zero :: Span :: The time constant :: The range of the tank :: The line is only shifted.
Why do you write "as found" values? :: They show how far the old readings were wrong :: They make the sensor faster :: The software needs them to start :: They replace the calibration :: Needed for quality records.
How good should your reference be? :: At least 4 times better than the sensor :: The same as the sensor :: 4 times worse :: It does not matter :: The usual 4:1 rule.
You put a thermocouple in a thick thermowell. What changes? :: The answer gets slower :: The accuracy at steady state doubles :: The span gets larger :: The voltage reverses :: A larger time constant.
How long do you wait until a first-order sensor shows 99% of a step? :: About 5 time constants :: 1 time constant :: 2 time constants :: 63 seconds :: 99.3% at 5τ.
A 1 MΩ sensor gives 2 V. A 1 MΩ meter reads 1 V. What is wrong? :: The meter loads the sensor :: The sensor is broken :: The cable is too short :: The meter needs calibration :: Half of the voltage is lost inside.
How do you reduce loading? :: Use a buffer with a high input resistance :: Use a lower meter resistance :: Use a longer cable :: Lower the supply :: Voltage follower.
What is the live zero of 4 to 20 mA good for? :: A broken wire (0 mA) is easy to see :: It makes the signal faster :: It saves cable :: It removes hysteresis :: 0 mA is a fault, not zero.
Which range do you choose for a process that is normally at 6 bar? :: 0 to 10 bar :: 0 to 6 bar :: 0 to 100 bar :: 0 to 400 bar :: Normal value at 50 to 75%.
Which word describes the smallest change that a scale can show? :: Resolution :: Accuracy :: Linearity :: Span :: For example one digit.
Three independent errors are combined by :: the root of the sum of the squares :: adding with signs :: multiplying :: taking the smallest :: They do not all go the same way.
Which list is in the right order? :: Sensor, conditioning, ADC, controller :: ADC, sensor, controller, conditioning :: Controller, ADC, sensor, conditioning :: Conditioning, controller, sensor, ADC :: Signal path.
What does a "5-point check" test better than a 2-point check? :: Linearity :: The color of the wire :: The supply :: The tag number :: Points between zero and span.
""")
@c.t(1)
def fsr(r): R, p, k = r.choice([10, 16, 25, 40, 100, 200, 250]), r.choice([.1, .2, .25, .5, 1]), r.choice([.1, .2, .25, .4, .5, .8]); x = R * k; e = R * p / 100; return N(r"A 0 to ‹R› bar sensor has an accuracy of ±‹p›% of full scale. It reads ‹x› bar. Find the largest error in percent of the reading.", e / x * 100, [p, p * k, e, p * 2 / k], r"\%", r"\[e=‹p/100›(‹R›)=‹e›\ \mathrm{bar}\] \(\frac{‹e›}{‹x›}\times100\). The answer is ‹ANS›.")
@c.t(1)
def rss(r): a, b, d_ = r.choice([(.3, .4, 0), (.5, .2, .1), (1, .5, .5), (.6, .8, 0), (.2, .2, .1), (1.2, .5, .9), (.25, .1, .2), (.4, .4, .2)]); v = math.sqrt(a * a + b * b + d_ * d_); s = f"{a}% and {b}%" if not d_ else f"{a}%, {b}% and {d_}%"; q = f"{a}^2+{b}^2" + (f"+{d_}^2" if d_ else ""); return N(r"The parts of a measuring chain have independent errors of ‹s›. Find the combined error (root sum square).", v, [a + b + d_, max(a, b), v * v, (a + b + d_) / 2], r"\%", r"\(\sqrt{‹q›}\). The answer is ‹ANS›.")
@c.t(1)
def cal2(r):
    x1, x2 = r.choice([(12, 212), (8, 408), (20, 980), (100, 900), (5, 505), (40, 840)]); y1, y2 = r.choice([(0, 100), (0, 50), (0, 10), (20, 120)]); t = r.choice([.2, .3, .45, .6, .75]); x = x1 + (x2 - x1) * t; v = y1 + (y2 - y1) * t; return N(r"A sensor gives the raw value ‹x1› at ‹y1› °C and ‹x2› at ‹y2› °C. It is linear. Now the raw value is ‹x›. Find the temperature.", v, [x / x2 * y2, (y2 - y1) * (x - x1) / x2 + y1, v - y1 if y1 else v * x2 / (x2 - x1) * 1.1, x * (y2 - y1) / (x2 - x1)], r"^\circ C", r"\(\frac{‹y2›-‹y1›}{‹x2›-‹x1›}(‹x›-‹x1›)+‹y1›\) °C. The answer is ‹ANS›.")
@c.t(1)
def fo(r):
    T0, T1, tau = r.choice([(25, 125), (20, 100), (30, 80), (0, 200), (25, 225)]), 0, r.choice([2, 4, 5, 8, 10, 15]); T0, T1 = T0; n_ = r.choice([1, 1.5, 2, 3]); t = tau * n_; v = T0 + (T1 - T0) * (1 - math.exp(-n_)); return N(r"A temperature sensor at ‹T0› °C is put in a bath at ‹T1› °C. Its time constant is ‹tau› s. What does it show after ‹t› s?", v, [T1 * (1 - math.exp(-n_)) if T0 else T1 * math.exp(-n_), T0 + (T1 - T0) * math.exp(-n_), T1, (T0 + T1) / 2], r"^\circ C", r"\(‹T0›+‹T1-T0›\left(1-e^{-‹t›/‹tau›}\right)\) °C. The answer is ‹ANS›.")
@c.t(1)
def ldg(r): V, Rs, Ri = r.choice([1, 2, 5, 10]), r.choice([1, 10, 47, 100]), r.choice([100, 200, 1000, 10000]); v = V * Ri / (Ri + Rs); assert .3 < v / V < .995; return N(r"A sensor gives ‹V› V and has an output resistance of ‹Rs› kΩ. The input resistance of the meter is ‹Ri› kΩ. What does the meter show?", v, [V, V * Rs / (Ri + Rs), V * (1 + Rs / Ri), V / 2], "V", r"\(‹V›\frac{‹Ri›}{‹Ri›+‹Rs›}\) V. The answer is ‹ANS›.")
@c.t(1)
def sen(r): a, b = r.choice([(-50, 150), (0, 400), (0, 250), (-20, 80), (0, 100), (-40, 120)]); S = 16 / (b - a); d_ = r.choice([10, 25, 50]); return N(r"A 4 to 20 mA transmitter has the range ‹str(a).replace('-', '−')› to ‹b› °C. By how much does the current change for ‹d_› °C?", S * d_, [20 / (b - a) * d_, 16 / b * d_ if a else 4 + S * d_, S, S * d_ + 4], "mA", r"\[S=\frac{16}{‹b-a›}=‹S›\ \mathrm{mA/^\circ C}\] \(‹S›(‹d_›)\) mA. The answer is ‹ANS›.")
@c.t(1)
def tag(r):
    A = dict(T="temperature", P="pressure", F="flow", L="level"); B_ = dict(T="transmitter", I="indicator", C="controller", V="valve", IC="indicating controller", R="recorder", SH="high switch"); a, b = r.choice(list(A)), r.choice(list(B_)); n_ = r.randint(101, 399); f = lambda x, y: f"{A[x].capitalize()} {B_[y]}"; o = [x for x in A if x != a]; p = [x for x in B_ if x != b]; r.shuffle(o); r.shuffle(p); return Mc(r"What is the instrument with the tag ‹a›‹b›-‹n_›?", [f(a, b), f(o[0], b), f(a, p[0]), f(o[1], p[1])], r"The first letter ‹a› is the variable: ‹A[a]›. The rest, ‹b›, is the job: ‹B_[b]›.")
c.cases(1, "Which word fits: {}?", {"Hysteresis": "the reading at 40% depends on whether the pressure goes up or down", "Drift": "the zero moves by 0.2% in one year", "Resolution": "the display changes in steps of 0.5 °C", "Repeatability": "ten readings of the same weight stay within ±0.1 g", "Loading": "the voltage falls when you connect the meter", "Linearity": "the middle of the scale is 1% above the straight line"}, "The word is: {k}.")

c.module(2, "Signal conditioning and data acquisition", "Signals and DAQ", "Open instrumentation notes", r"""
Scale a sensor signal to the input of an ADC
Work with 4 to 20 mA loops
Compute resolution, noise and the sampling rate
Read an analog value in a PLC and convert it
""", r"""
Current of a 4 to 20 mA loop :: I=4+16\,\frac{x-x_{min}}{x_{max}-x_{min}}\ \mathrm{mA}
Value from the current :: x=x_{min}+\frac{I-4}{16}\,(x_{max}-x_{min})
Voltage at the receiver :: V=I\,R
Largest loop resistance :: R_{max}=\frac{V_S-V_{min}}{20\ \mathrm{mA}}
Quarter bridge :: V_o\approx\frac{V_{ex}}{4}\,\frac{\Delta R}{R}
Instrumentation amplifier (INA with one resistor) :: G=1+\frac{49.4\ \mathrm{k\Omega}}{R_G}
ADC step :: q=\frac{V_{FS}}{2^n}
Number from the ADC :: D=\text{round}\left(\frac{V}{q}\right)
Sampling theorem :: f_s>2f_{max}
RC filter :: f_c=\frac{1}{2\pi RC}
Common-mode rejection :: V_{err}=\frac{V_{cm}}{10^{CMRR/20}}
""", r"""
# 2.1 The job
Match the small, noisy sensor signal to the input of the ADC: **amplify, filter, isolate, protect**.
!daq | A data acquisition channel. | 540

# 2.2 The 4 to 20 mA loop
!loop | Two-wire transmitter: the same current flows everywhere in the loop. | 480
The current does not change with the length of the cable. That is why industry likes it.
@Current of a 4 to 20 mA loop
@Value from the current
where: x_{min}, x_{max} = range of the transmitter
ex: 0 to 250 °C transmitter, 13.6 mA
$ T&=\frac{13.6-4}{16}(250)=150\ ^\circ\mathrm C
ans: 150 °C
A 250 Ω resistor turns the current into 1 to 5 V:
@Voltage at the receiver
| Current | Meaning
| 0 mA | broken wire or no supply
| below 3.6 mA | fault signal of the transmitter
| 4 mA | 0%
| 12 mA | 50%
| 20 mA | 100%
| above 21 mA | fault signal or short circuit
The transmitter itself needs a minimum voltage, for example 12 V. The rest is for the resistors and the cable.
@Largest loop resistance
where: V_S = supply, usually 24 V ; V_{min} = smallest voltage of the transmitter

# 2.3 Small signals: bridge and instrumentation amplifier
@Quarter bridge
where: V_{ex} = excitation voltage ; \Delta R/R = relative change of the sensor
The bridge gives some millivolts on top of a large common voltage. An **instrumentation amplifier** amplifies only the difference.
@Instrumentation amplifier (INA with one resistor)
This is the formula of the INA128 and AD620 family (check the data sheet: the constant can be 49.4 or 50 kΩ).
@Common-mode rejection

# 2.4 The ADC
@ADC step
@Number from the ADC
ex: 12-bit ADC, 0 to 10 V, input 3.7 V
$ q&=\frac{10}{4096}=2.44\ \mathrm{mV}
$ D&=\frac{3.7}{0.00244}\approx1516
ans: 1516
PLC cards often use their own range. Examples: **0 to 27648** (Siemens S7) or **0 to 4095** (many small PLCs). Look in the manual, then scale with the two-point line of Module 1.

# 2.5 Sampling and filters
@Sampling theorem
A signal above half of the sampling rate comes back as a wrong, slow signal: **aliasing**. A digital filter cannot remove it later. Put an analog low-pass **before** the ADC.
@RC filter
In practice, sample 5 to 10 times faster than the highest frequency.

# 2.6 Noise
- Use twisted pairs with a shield. Ground the shield at **one end** only.
- Keep signal cables away from motor cables. Cross them at 90°.
- Use differential inputs.
- Average over a whole number of mains periods (16.7 ms at 60 Hz).
- Use isolation when the grounds are different (**ground loop**).

tip: Do it like this
- Check the points 4, 12 and 20 mA first.
- Use most of the ADC range.
- Filter before you sample.

trap:
- I/20 used in place of (I − 4)/16.
- A shield grounded at both ends.
- A loop resistor that is too large, so 20 mA is never reached.
""", r"""
A transmitter of 0 to 100% sends 12 mA. What is the value? :: 50% :: 60% :: 12% :: 40% :: (12 − 4)/16.
A PLC reads 0 mA from a 4 to 20 mA transmitter. What do you do? :: Look for a broken wire or a missing supply :: Accept 0% :: Change the span :: Raise the setpoint :: Live zero.
Why does a long cable not change a 4 to 20 mA signal? :: The same current flows in the whole loop :: The cable has no resistance :: The PLC corrects it :: The signal is digital :: Series circuit.
Which resistor makes 1 to 5 V from 4 to 20 mA? :: 250 Ω :: 100 Ω :: 500 Ω :: 1 kΩ :: 5 V/20 mA.
A loop works up to 16 mA and then stays there. What is likely? :: The loop resistance is too high for the supply :: The sensor is too fast :: The ADC has too many bits :: The shield is missing :: Not enough voltage at 20 mA.
How do you connect the shield of a signal cable? :: To ground at one end :: To ground at both ends :: To the signal wire :: To nothing :: Two grounds make a loop.
A thermocouple signal has a strong 60 Hz hum. What helps first? :: Twisted, shielded pair and a differential input :: A longer cable beside the motor cable :: A smaller ADC range in software :: More display digits :: Keep the noise out.
What is a ground loop? :: Current between two grounds of different voltage through the signal cable :: A shield with one ground :: A 4 to 20 mA loop :: A ring network :: Use isolation.
You sample at 100 Hz, and there is a 90 Hz disturbance. What do you see? :: A false signal at 10 Hz :: A signal at 90 Hz :: Nothing :: A signal at 190 Hz :: Aliasing: 100 − 90.
Where must the anti-aliasing filter be? :: Before the ADC, analog :: After the ADC, digital :: In the display :: In the power supply :: Aliasing cannot be removed later.
A strain gauge bridge gives 5 mV, and the ADC has 0 to 5 V. What do you add? :: An instrumentation amplifier with a gain of about 1000 :: A 250 Ω resistor :: A relay :: A lower excitation :: Use the ADC range.
What does a high CMRR do? :: It ignores the voltage that both inputs share :: It makes the ADC faster :: It raises the sampling rate :: It saves power :: Only the difference is amplified.
Which ADC has the smaller step for the same range? :: 16 bits :: 12 bits :: 10 bits :: 8 bits :: More steps.
Your signal uses only 0 to 1 V of a 0 to 10 V, 12-bit input. What do you lose? :: About 3 bits of resolution :: Half a bit :: Nothing :: All bits :: Only 1/10 of the codes.
What does an optocoupler or isolator do? :: It passes the signal without a common ground :: It amplifies by 1000 :: It measures light in the room :: It makes 4 to 20 mA from 24 V :: Breaks ground loops, protects people.
A two-wire transmitter gets its power :: from the loop itself :: from a battery :: from the sensor :: from the shield :: That is why the signal starts at 4 mA.
How many wires does a transmitter with its own supply need, usually? :: 4 :: 2 :: 1 :: 8 :: Two for power, two for the signal.
You average 10 readings at intervals of 1.67 ms. Which noise is removed very well? :: 60 Hz :: 6 Hz :: 1 Hz :: 0.1 Hz :: One period is 16.7 ms.
What does "sinking" mean at a digital output? :: The output connects the load to 0 V :: The output connects the load to +24 V :: The output is under water :: The output is analog :: NPN type.
Which sensor output can drive a sourcing (PNP) circuit? :: One that switches +24 V to the input :: One that switches 0 V :: One with 4 to 20 mA :: One with a relay only :: PNP gives plus.
The PLC card gives 0 to 27648 for 4 to 20 mA. What does 13824 mean? :: 50%, so 12 mA :: 10 mA :: 13.8 mA :: 20 mA :: Half of the range.
Which HART feature uses the same two wires as 4 to 20 mA? :: Digital data on top of the current :: A second supply :: Ethernet frames :: A video signal :: Small tones on the loop.
A signal changes at most with 2 Hz. Which sampling rate is a good practical choice? :: 20 Hz :: 4 Hz :: 2 Hz :: 1 Hz :: 5 to 10 times.
""")
@c.t(2)
def ma1(r): a, b = r.choice([(0, 100), (0, 250), (0, 10), (-50, 150), (0, 400), (-20, 80), (0, 16)]); u = r.choice([r"^\circ C"]) if a < 0 or b > 120 else r.choice(["bar", r"\%"]) if b != 100 else r"\%"; w = {r"^\circ C": "°C", "bar": "bar", r"\%": "%"}[u]; i = r.choice([5.6, 7.2, 8, 9.6, 10.4, 12.8, 13.6, 14.4, 16.8, 18.4]); v = a + (i - 4) / 16 * (b - a); return N(r"A 4 to 20 mA transmitter has the range ‹str(a).replace('-', '−')› to ‹b› ‹w›. The current is ‹i› mA. Find the measured value.", v, [a + i / 20 * (b - a), a + (i - 4) / 20 * (b - a), a + i / 16 * (b - a), (i - 4) / 16 * b if a else v / 2], u, r"\(‹a›+\frac{‹i›-4}{16}(‹b-a›)\). The answer is ‹ANS›.")
@c.t(2)
def ma2(r): a, b = r.choice([(0, 100), (0, 250), (0, 10), (-50, 150), (0, 400), (-20, 80), (0, 6)]); p = r.choice([.1, .2, .3, .35, .4, .6, .7, .85, .9]); x = a + p * (b - a); w = "°C" if a < 0 or b > 120 else "bar" if b < 20 else "%"; return N(r"A 4 to 20 mA transmitter has the range ‹str(a).replace('-', '−')› to ‹b› ‹w›. The value is ‹str(sig(x)).replace('-', '−')› ‹w›. Which current do you expect?", 4 + 16 * p, [20 * p, 16 * p, 4 + 20 * p, 4 + 16 * abs(x) / b], "mA", r"\(4+16\left(\frac{‹x›-(‹a›)}{‹b-a›}\right)\) mA. The answer is ‹ANS›.")
@c.t(2)
def rlp(r): vs, vm, R = r.choice([24, 28, 20]), r.choice([10, 10.5, 12, 14]), r.choice([0, 250]); v = (vs - vm) / .02 - R; assert v > 40; return N(r"A loop has a ‹vs› V supply. The transmitter needs at least ‹vm› V. ‹'The receiver has 250 Ω. How much resistance can the cable have?' if R else 'Find the largest total resistance of the loop.'›", v, [vs / .02 - R, v + 250 if R else v / 2, (vs - vm) / .004 - R, vm / .02 - R], r"\Omega", r"\(\frac{‹vs›-‹vm›}{0.02}‹'-250' if R else ''›\) Ω. The answer is ‹ANS›.")
@c.t(2)
def adc(r): n_, V = r.choice([10, 12, 14, 16]), r.choice([3.3, 5, 10]); p = r.choice([.11, .23, .37, .52, .68, .81]); x = round(V * p, 2); k = r.random() < .5; return E_(r"An ADC has ‹n_› bits and a range of 0 to ‹V› V. Find its step.", V / 2 ** n_, [V / (2 * n_), V / 2 ** (n_ - 1), V / 2 ** (n_ - 2), 2 ** n_ / V * 1e-3], "V", r"\(\frac{‹V›}{2^{‹n_›}}\) V. The answer is ‹ANS›.") if k else I(r"An ADC has ‹n_› bits and a range of 0 to ‹V› V. The input is ‹x› V. Which number does it give, about?", round(x / V * 2 ** n_), [round(x / V * 2 ** (n_ - 1)), round(x * 2 ** n_ / (V + 2)), round((V - x) / V * 2 ** n_)], "", r"\(\frac{‹x›}{‹V›}\,2^{‹n_›}\). The answer is ‹ANS›.")
@c.t(2)
def brg(r): Vx, R, d_ = r.choice([5, 10, 2.5]), r.choice([120, 350, 1000]), r.choice([.12, .24, .35, .5, .7]); v = Vx / 4 * d_ / R * 1e3; return N(r"A quarter bridge has ‹Vx› V excitation and a ‹R› Ω strain gauge. The gauge changes by ‹d_› Ω. Find the output.", v, [v * 4, v * 2, Vx * d_ / R * 1e3 / 8, v / 4], "mV", r"\(\frac{‹Vx›}{4}\left(\frac{‹d_›}{‹R›}\right)=‹v/1e3›\) V. The answer is ‹ANS›.")
@c.t(2)
def ina(r): G = r.choice([10, 20, 50, 100, 200, 500]); R = 49400 / (G - 1); return E_(r"An instrumentation amplifier has \(G=1+\dfrac{49.4\ \mathrm{k\Omega}}{R_G}\). Which resistor gives a gain of ‹G›?", R, [49400 / (G + 1) * .8, 49400 * (G - 1) / 100, R * 2, R / 2], "Ω", r"\(\frac{49400}{‹G›-1}\) Ω. The answer is ‹ANS›.")
@c.t(2)
def als(r): fs = r.choice([50, 100, 200, 250, 500, 1000]); f = round(fs * r.choice([.6, .7, .8, .9, 1.1, 1.2, 1.3])); v = abs(f - fs); return N(r"You sample at ‹fs› Hz. A disturbance of ‹f› Hz reaches the ADC. At which frequency do you see it?", v, [f, fs / 2, f + fs, f / 2], "Hz", r"\(|‹f›-‹fs›|\) Hz. The answer is ‹ANS›.")
@c.t(2)
def plcs(r): N_, i = r.choice([(27648, 0), (4095, 0), (32767, 0), (16383, 0)]); a, b = r.choice([(0, 100), (0, 10), (-50, 150), (0, 250)]); p = r.choice([.25, .3, .4, .6, .75, .8]); D = round(N_ * p); v = a + D / N_ * (b - a); return N(r"A PLC card gives 0 to ‹N_› for 4 to 20 mA. The transmitter has the range ‹str(a).replace('-', '−')› to ‹b›. The card shows ‹D›. Find the value.", v, [a + (D / N_ * 20 - 4) / 16 * (b - a), D / N_ * b if a else v * .8, 4 + 16 * D / N_ if b > 40 else v * 1.25, a + (1 - p) * (b - a)], "", r"\(‹a›+\frac{‹D›}{‹N_›}(‹b-a›)\). The answer is ‹ANS›.")

c.module(3, "Transducers for process variables", "Process sensors", "Open instrumentation notes; sensor data sheets", r"""
Choose a sensor for temperature, pressure, flow and level
Compute temperature from a Pt100 and a thermocouple
Compute flow from differential pressure
Compute level from pressure or from ultrasound
""", r"""
Pt100 (0 to about 200 °C) :: R=100(1+0.00385\,T)
Thermistor (beta formula) :: \frac{1}{T}=\frac{1}{T_0}+\frac{1}{\beta}\ln\frac{R}{R_0}
Thermocouple with a reference junction :: E_{T}=E_{meas}+E_{ref}
Hydrostatic pressure :: p=\rho g h
Flow from differential pressure :: Q=k\sqrt{\Delta p}
Scaled square root :: \frac{Q}{Q_{max}}=\sqrt{\frac{\Delta p}{\Delta p_{max}}}
Flow and speed :: Q=A\,v
Ultrasonic level :: h=H-\frac{v\,t}{2}
Strain gauge :: \frac{\Delta R}{R}=GF\,\varepsilon
Encoder speed :: n=\frac{60\,f}{N}\ \mathrm{rpm}
Capacitive level :: C=C_0+(C_1-C_0)\frac{h}{H}
""", r"""
# 3.1 Temperature
| Sensor | Range | Good | Not so good
| Thermocouple K | −200 to 1260 °C | wide range, cheap, strong | ±2 °C, needs a reference junction
| Pt100 (RTD) | −200 to 600 °C | accurate, stable | slower, needs a current
| Thermistor | −50 to 150 °C | very sensitive | not linear
| Infrared | no contact | moving parts | emissivity errors
@Pt100 (0 to about 200 °C)
A Pt100 at 100 °C has 138.5 Ω. The wire resistance adds an error of about 1 °C for each 0.4 Ω. So use **3 or 4 wires**.
@Thermistor (beta formula)
where: T, T_0 = temperatures in kelvin ; R_0 = resistance at T_0
A **thermocouple** measures the difference between the hot end and the cold end. Add the voltage of the reference junction from the table, then look up the temperature.
@Thermocouple with a reference junction
Near room temperature, type K gives about 41 µV/°C.
ex: type K, 3.28 mV measured, terminals at 25 °C (1.00 mV)
$ E&=3.28+1.00=4.28\ \mathrm{mV}
$ T&\approx\frac{4.28}{0.041}\approx104\ ^\circ\mathrm C
ans: about 104 °C, not 80 °C

# 3.2 Pressure and level
Most pressure sensors have a membrane with strain gauges.
@Strain gauge
where: GF = gauge factor, about 2 for metal ; \varepsilon = strain
**Gauge** pressure is measured against the air, **absolute** pressure against vacuum, **differential** pressure between two points.
!level | Three ways to measure a level. | 540
@Hydrostatic pressure
1 m of water is about 9.81 kPa. In a **closed** tank, use a differential transmitter, because the gas pressure on top must be removed.
@Ultrasonic level
where: H = distance from the sensor to the bottom ; v = speed of sound, 343 m/s at 20 °C ; t = time of the echo
@Capacitive level
where: C_0 = empty tank ; C_1 = full tank ; H = full height

# 3.3 Flow
!orifice | An orifice plate makes a pressure difference. | 480
@Flow from differential pressure
@Scaled square root
**The square root is the most common mistake.** 25% of the pressure difference is 50% of the flow. The root is taken once: in the transmitter **or** in the PLC.
@Flow and speed
| Flow meter | Good for | Not for
| Orifice | steam, gas, clean liquids | small flows (below 30%)
| Magnetic | water, slurry | oil, gas (not conductive)
| Vortex | steam, gas | very small flows
| Coriolis | mass flow, high accuracy | large pipes (price)
| Ultrasonic clamp-on | no cut in the pipe | pipes with bubbles

# 3.4 Position and speed
Digital sensors only say yes or no: **inductive** (metal), **capacitive** (all materials), **photoelectric** (objects, far), **limit switch** (contact).
An encoder gives N pulses for each turn:
@Encoder speed
where: f = pulse frequency ; N = pulses for each turn
Two channels (A and B, 90° apart) also give the direction.

tip: Do it like this
- Ask first: which medium, range, accuracy, and place?
- Remember the square root for orifice plates.
- Use 3-wire Pt100 for long cables.

trap:
- A thermocouple connected with normal copper cable: a new junction.
- A magnetic flow meter in an oil pipe.
- Ultrasonic level with foam on the liquid.
""", r"""
You must measure 1100 °C in a furnace. Which sensor? :: Thermocouple type K :: Pt100 :: Thermistor :: LM35 :: The only one for this range.
You need ±0.1 °C at 80 °C in a laboratory bath. Which sensor? :: Pt100 with 4 wires :: Thermocouple type K :: Bimetal switch :: Infrared gun :: Accurate and stable.
A Pt100 with two long wires reads 3 °C too high. What is the best repair? :: Use 3 or 4 wires :: Use a thicker thermowell :: Use a longer cable :: Raise the current to 100 mA :: Wire resistance is measured too.
Somebody uses normal copper cable to extend a thermocouple in a hot room. What happens? :: A wrong temperature, because new junctions are made :: Nothing :: The sensor gets faster :: The signal is 4 to 20 mA :: Use extension cable of the same type.
A thermocouple is shorted at its terminals. Which temperature does the instrument show? :: About the temperature of the terminals :: 0 °C always :: The furnace temperature :: Its highest value :: No difference: only the reference.
The orifice transmitter shows 25% of its pressure range. What is the flow? :: 50% :: 25% :: 6.25% :: 75% :: Square root.
The flow signal is right at 100% but much too low at small flows. What is the likely mistake? :: The square root is missing :: The cable is too long :: The pipe is too large :: The span is too high by 2% :: 25% of Δp should be 50% flow.
Which flow meter do you choose for dirty waste water? :: Magnetic :: Orifice :: Vortex with a small pipe :: Turbine :: Free pipe, conductive.
Which flow meter does not work for diesel oil? :: Magnetic :: Coriolis :: Positive displacement :: Turbine :: Oil does not conduct.
You need the mass flow of a chemical with ±0.1%. Which one? :: Coriolis :: Orifice :: Magnetic :: Rotameter :: Direct mass flow.
You must not cut the pipe. Which flow meter? :: Ultrasonic clamp-on :: Orifice :: Turbine :: Coriolis :: Sensors outside.
Why does a closed pressure tank need a differential transmitter for the level? :: The gas pressure on top would be measured too :: The liquid is colder :: The tank is round :: The signal is digital :: Two taps: bottom and top.
An ultrasonic level sensor shows wrong values because of foam. What is better? :: Radar or a pressure transmitter :: Another ultrasonic sensor :: A thermistor :: An encoder :: Foam absorbs the sound.
A box of cardboard must be detected from 2 m. Which sensor? :: Photoelectric :: Inductive :: Reed switch :: Thermocouple :: Not metal, far away.
A steel pin must be detected from 3 mm in oil and dirt. Which sensor? :: Inductive :: Photoelectric :: Ultrasonic :: Capacitive for liquids :: Only sees metal.
Water in a plastic tank must be detected through the wall. Which sensor? :: Capacitive :: Inductive :: Limit switch :: Encoder :: Feels the change of capacitance.
Why has an encoder two channels A and B? :: To know the direction :: To double the supply :: To measure torque :: To save wires :: 90° apart.
An emergency gate needs a position switch that you can trust. Which type? :: A safety limit switch with positive opening :: A cheap reed switch :: A photo cell with one output :: An encoder :: The contact is forced open.
What does "gauge pressure" mean? :: Pressure against the air outside :: Pressure against vacuum :: Pressure between two pipes :: Pressure at 0 °C :: Tire gauge.
An absolute pressure sensor stands open on a table at sea level. What does it show, about? :: 101 kPa :: 0 kPa :: 1 kPa :: 1000 kPa :: Air pressure.
Which type of thermistor falls in resistance when it gets hot? :: NTC :: PTC :: Pt100 :: RTD :: Negative temperature coefficient.
What do you need straight pipe before a flow meter for? :: A smooth flow profile :: More pressure :: Less temperature :: A place for the tag :: Often 10 diameters.
A strain gauge changes with temperature too. What is the usual repair? :: A second gauge in the bridge at the same temperature :: A longer cable :: A larger excitation :: A digital display :: Half or full bridge.
""")
@c.t(3)
def pt(r): k = r.random() < .5; T = r.choice([20, 35, 50, 60, 75, 80, 120, 150, 180]); R = 100 * (1 + .00385 * T); return N(r"A Pt100 has ‹round(R, 2)› Ω. Find the temperature, with \(\alpha\) = 0.00385/°C.", T, [R / .385, R - 100, T / 2, (R - 100) / .00385 / 1000], r"^\circ C", r"\(\frac{‹round(R,2)›/100-1}{0.00385}\) °C. The answer is ‹ANS›.") if k else N(r"Find the resistance of a Pt100 at ‹T› °C, with \(\alpha\) = 0.00385/°C.", R, [100 + T, 100 * .385 + T, 100 * (1 + .0385 * T / 5), 100 * (1 - .00385 * T)], r"\Omega", r"\(100(1+0.00385(‹T›))\) Ω. The answer is ‹ANS›.")
@c.t(3)
def tck(r): ref, d_ = r.choice([20, 25, 30, 35]), r.choice([50, 80, 100, 150, 200, 250]); Em = .041 * d_; return N(r"A type K thermocouple (41 µV/°C) gives ‹Em› mV. The terminals are at ‹ref› °C. Find the temperature of the hot end.", ref + d_, [d_, d_ - ref, d_ / 41 * 10 + ref, ref + d_ * 2], r"^\circ C", r"\[\frac{‹Em›}{0.041}=‹d_›\ \mathrm{^\circ C}\] Add the terminal temperature: \(‹d_›+‹ref›\) °C. The answer is ‹ANS›.")
@c.t(3)
def orf(r): Q, p = r.choice([40, 100, 120, 200, 500]), r.choice([4, 9, 16, 25, 36, 49, 64, 81]); k = r.random() < .5; return N(r"An orifice meter gives ‹Q› m³/h at 100% differential pressure. Now the pressure signal is ‹p›%. Find the flow.", Q * math.sqrt(p / 100), [Q * p / 100, Q * (p / 100) ** 2, Q * (1 - p / 100), Q * math.sqrt(p) / 100], "m^3/h", r"\(‹Q›\sqrt{‹p/100›}\) m³/h. The answer is ‹ANS›.") if k else N(r"An orifice transmitter has a linear 4 to 20 mA output for differential pressure. The full flow is ‹Q› m³/h. The current is ‹4+.16*p› mA. Find the flow.", Q * math.sqrt(p / 100), [Q * p / 100, Q * math.sqrt((4 + .16 * p) / 20), Q * (4 + .16 * p) / 20, Q * (p / 100) ** 2], "m^3/h", r"\[\frac{‹4+.16*p›-4}{16}=‹p/100›\] \(‹Q›\sqrt{‹p/100›}\) m³/h. The answer is ‹ANS›.")
@c.t(3)
def hyd(r): h, rho = r.choice([1.5, 2, 2.4, 3, 4, 5, 6]), r.choice([1000, 1000, 850, 1200, 790]); k = r.random() < .5; p = rho * 9.81 * h / 1000; return N(r"An open tank holds a liquid of ‹rho› kg/m³. The pressure at the bottom is ‹p› kPa. Find the level. Use g = 9.81 m/s².", h, [p / 1000 * 9.81 * 10, p / 9.81 if rho != 1000 else p / 10 / 2, h * 9.81, h / 2], "m", r"\(\frac{‹p*1000›}{‹rho›(9.81)}\) m. The answer is ‹ANS›.") if k else N(r"An open tank holds ‹h› m of a liquid of ‹rho› kg/m³. Find the gauge pressure at the bottom. Use g = 9.81 m/s².", p, [p + 101.3, p / 9.81, h * 9.81 if rho != 1000 else p * 2, p / 10], "kPa", r"\(‹rho›(9.81)(‹h›)=‹p*1000›\) Pa. The answer is ‹ANS›.")
@c.t(3)
def usl(r): H, h = r.choice([(3, 1.2), (4, 2.5), (5, 3.2), (2, .8), (6, 4.5), (8, 5)]); t = 2 * (H - h) / 343 * 1e3; return N(r"An ultrasonic sensor hangs ‹H› m above the bottom of a tank. The echo comes back after ‹t› ms. The speed of sound is 343 m/s. Find the level.", h, [H - h, H - 2 * (H - h) if H > 2 * (H - h) else H, 2 * (H - h), 343 * t / 1000], "m", r"\[d=\frac{343(‹t/1000›)}{2}=‹H-h›\ \mathrm m\] \(‹H›-‹H-h›\) m. The answer is ‹ANS›.")
@c.t(3)
def enc(r): N_, n_ = r.choice([100, 200, 360, 500, 600, 1000, 1024]), r.choice([60, 120, 300, 450, 600, 900, 1500, 1800]); f = N_ * n_ / 60; return N(r"An encoder with ‹N_› pulses for each turn gives ‹f› Hz on one channel. Find the speed.", n_, [n_ / 60, f / N_ * 6.283, n_ / 4, f * N_ / 60 / 1000], "rpm", r"\(\frac{60(‹f›)}{‹N_›}\) rpm. The answer is ‹ANS›.")
@c.t(3)
def ntc(r): B, R0, T = r.choice([3435, 3950, 3380, 4100]), r.choice([10, 47, 100]), r.choice([0, 10, 40, 50, 60, 80]); R = R0 * math.exp(B * (1 / (T + 273.15) - 1 / 298.15)); return N(r"An NTC has ‹R0› kΩ at 25 °C and β = ‹B›. Find its resistance at ‹T› °C.", R, [R0 * math.exp(-B * (1 / (T + 273.15) - 1 / 298.15)), R0 * 25 / (T or 5), R0 * (1 - .01 * (T - 25)), R * 1.4], r"k\Omega", r"\[\beta\left(\frac{1}{‹T+273.15›}-\frac{1}{298.15}\right)=‹B*(1/(T+273.15)-1/298.15)›\] \(‹R0›\,e^{‹B*(1/(T+273.15)-1/298.15)›}\) kΩ. The answer is ‹ANS›.")
c.cases(3, "Which sensor do you choose: {}?", {"Thermocouple": "the exhaust gas of an engine at 700 °C", "Pt100": "the temperature of a vaccine storage room, accurate to 0.2 °C", "Magnetic flow meter": "the flow of drinking water in a 200 mm pipe", "Radar level sensor": "the level in a silo with dust and steam", "Load cell": "the weight of a hopper", "Encoder": "the exact angle and direction of a motor shaft"}, "Use: {k}.")

c.module(4, "Control system components", "Components", "Open process control notes; ISA-5.1", r"""
Draw a control loop and name each part
Choose the size and the failure position of a valve
Choose motors, drives, relays and contactors
Find the direction of the controller action
""", r"""
Error of the loop :: e=SP-PV
Liquid flow in a valve :: Q=K_v\sqrt{\frac{\Delta p}{SG}}
Kv and Cv :: C_v=1.156\,K_v
Force of a cylinder :: F=p\,A
Equal-percentage valve :: K_v(x)=K_{vs}\,R^{\,x-1}
Synchronous speed :: n_s=\frac{120f}{P}
Speed with a VFD :: \frac{n_2}{n_1}=\frac{f_2}{f_1}
Pump power with speed :: \frac{P_2}{P_1}=\left(\frac{n_2}{n_1}\right)^3
On-off control :: T:The output turns on below SP − h/2 and off above SP + h/2, where h is the hysteresis.
Motor current (three phases) :: I=\frac{P}{\sqrt3\,V\,\eta\,\cos\varphi}
""", r"""
# 4.1 The loop
!cloop | A closed loop for a heated tank. | 540
@Error of the loop
where: SP = setpoint, the wanted value ; PV = process variable, the measured value
**CO** or **MV** is the output of the controller: it moves the valve, the heater or the drive.
**Open loop** means no measurement goes back: a toaster with a timer.

# 4.2 Direct or reverse
| Action | When PV rises, the output | Example
| **Reverse** | falls | heating
| **Direct** | rises | cooling
A wrong choice makes the loop run to one end. Check it **before** you tune.

# 4.3 Control valves
!valve | Pneumatic valve with a positioner. | 420
@Liquid flow in a valve
where: Q = flow in m³/h ; \Delta p = pressure drop in bar ; SG = density compared with water
@Kv and Cv
where: C_v = the same idea in US units
Air pushes on a membrane or a piston:
@Force of a cylinder
**Failure position:** what must happen without air or power?
| Type | Without air | Use
| Fail closed (air to open) | closes | fuel, steam for heating
| Fail open (air to close) | opens | cooling water
The **characteristic** tells how the flow grows with the position.
| Characteristic | Use
| Linear | constant pressure drop, level control
| Equal percentage | most loops, when the pressure drop changes
| Quick opening | on-off
@Equal-percentage valve
where: x = position from 0 to 1 ; R = rangeability, often 50 ; K_{vs} = value of the open valve

# 4.4 Motors and drives
@Synchronous speed
where: P = number of poles
@Speed with a VFD
For a pump or a fan, a **VFD** saves much energy compared with a closed valve:
@Pump power with speed
ex: pump at 80% speed
$ \frac{P_2}{P_1}&=0.8^3=0.512
ans: it needs only 51% of the power
@Motor current (three phases)
where: P = shaft power ; \eta = efficiency ; \cos\varphi = power factor

# 4.5 Switching parts
| Part | Job
| Relay | small signals, separates two circuits
| Contactor | switches motors
| Overload relay | protects the motor from long overcurrent
| Breaker or fuse | protects the cable from a short circuit
| Solid-state relay | switches a heater very often
| Solenoid valve | switches air or water
A coil makes a high voltage when it is switched off. Add a **flyback diode** (DC) or an RC snubber (AC).

# 4.6 On-off control
@On-off control
A larger hysteresis gives fewer switchings, but a larger swing of the temperature.

tip: Do it like this
- Ask for the safe position first, then choose the valve.
- Choose Kv so that the valve works at 40 to 80% open.
- Write the action (direct or reverse) in the loop sheet.

trap:
- A valve that is much too large: it works only at 5% open and hunts.
- A PLC output that drives a contactor coil without a diode.
- A fuse used as motor overload protection.
""", r"""
The heater output rises when the temperature rises. What is wrong? :: The controller action must be reverse :: The setpoint is too high :: The sensor is too slow :: The valve is too small :: Heating needs reverse action.
A controller for cooling water must open the valve when the temperature rises. Which action (CO = valve opening)? :: Direct :: Reverse :: On-off only :: No action :: PV up, output up.
The steam valve of a heater loses its air. Which position is safe? :: Closed :: Open :: Half open :: The last position :: No more heat.
The cooling water valve of a reactor loses its air. Which position is safe? :: Open :: Closed :: Half open :: It does not matter :: Keep cooling.
"Air to open" means: without air, the valve :: closes :: opens :: stays :: vibrates :: The spring closes it.
What does a positioner do? :: Makes the real valve position equal to the signal :: Measures the flow :: Changes the setpoint :: Cools the valve :: It beats friction.
A valve is always 3 to 6% open, and the flow swings. What is likely? :: The valve is too large :: The valve is too small :: The pipe is too long :: The PLC is too fast :: Bad control near the seat.
A valve is always 100% open, and the flow is too low. What is likely? :: The valve is too small :: The valve is too large :: The action is wrong :: The positioner is too fast :: No reserve.
Which characteristic do you choose when the pressure drop of the valve changes much with the flow? :: Equal percentage :: Quick opening :: On-off :: No characteristic :: It makes the loop more linear.
Which part protects a motor from a long, small overload? :: Overload relay :: Fuse only :: Flyback diode :: Emergency stop :: Thermal model.
Which part protects the cable from a short circuit? :: Circuit breaker :: Overload relay :: Contactor :: Soft starter :: Fast trip.
A heater must be switched every 2 seconds. Which part? :: Solid-state relay :: Contactor :: Manual switch :: Limit switch :: No contacts that wear.
A PLC transistor output dies often. It drives a 24 V DC relay coil. What is missing? :: A flyback diode :: A larger fuse :: A Pt100 :: A shield :: The coil makes a voltage spike.
Why is a VFD better than a throttle valve for a pump? :: Power falls with the cube of the speed :: The pump gets louder :: The motor needs no power :: The flow gets larger than 100% :: Affinity laws.
Which part starts a motor without speed control but with a small starting current? :: Soft starter :: Contactor direct on line :: Encoder :: Solenoid valve :: It ramps the voltage.
A thermostat switches 40 times each hour, and the contactor wears out. What do you change? :: Make the hysteresis larger :: Make the hysteresis smaller :: Raise the setpoint :: Use a faster sensor :: Fewer switchings.
What is the MV of a tank level loop with a valve at the inlet? :: The position of the inlet valve :: The level :: The setpoint :: The size of the tank :: What the controller moves.
What is the PV of this loop? :: The measured level :: The inlet valve :: The wanted level :: The outflow :: Process variable.
Which of these is an open loop? :: A washing machine that runs 40 minutes :: A thermostat :: Cruise control :: An autopilot :: No measurement goes back.
How do you reverse a three-phase motor? :: Exchange two phases :: Exchange all three in a circle :: Reverse the frequency sign on the plate :: Lower the voltage :: The field turns the other way.
Two contactors reverse a motor. What must never happen? :: Both are on at the same time :: Both are off :: One is on for an hour :: The motor is cold :: Short circuit between phases: use an interlock.
A double-acting cylinder needs which valve? :: 5/2 valve :: 2/2 valve :: 3/2 valve :: A check valve :: Five ports, two positions.
You read "24 V DC, 0.5 A" on a PLC output. The solenoid needs 1.2 A. What do you do? :: Use an interposing relay :: Connect it directly :: Use two inputs :: Lower the setpoint :: Do not overload the output.
""")
@c.t(4)
def kv(r):
    K, dp, s = r.choice([4, 6.3, 10, 16, 25, 40]), r.choice([.25, .5, 1, 1.5, 2, 4]), r.choice([1, 1, .8, 1.2]); Q = K * math.sqrt(dp / s); k = r.random() < .5; return N(r"A valve has \(K_v\) = ‹K›. The pressure drop is ‹dp› bar, and SG = ‹s›. Find the flow.", Q, [K * dp / s, K / math.sqrt(dp / s) if dp != s else K * 2, K * math.sqrt(dp) * 1.156, K * dp ** 2], "m^3/h", r"\(‹K›\sqrt{\frac{‹dp›}{‹s›}}\) m³/h. The answer is ‹ANS›.") if k else N(r"A valve must pass ‹round(Q, 1)› m³/h with a pressure drop of ‹dp› bar, and SG = ‹s›. Find the needed \(K_v\).", round(Q, 1) / math.sqrt(dp / s), [round(Q, 1) * math.sqrt(dp / s) if dp != s else Q * 2, round(Q, 1) / dp * s * .7, Q * 1.156, Q * .5], "", r"\(\frac{‹round(Q,1)›}{\sqrt{‹dp›/‹s›}}\). The answer is ‹ANS›.")
@c.t(4)
def cyl(r): p, d_ = r.choice([3, 4, 5, 6, 7]), r.choice([25, 32, 40, 50, 63, 80, 100]); A = math.pi / 4 * (d_ / 1000) ** 2; F_ = p * 1e5 * A; return N(r"An air cylinder has a piston of ‹d_› mm. The pressure is ‹p› bar. Find the force when it pushes out.", F_, [F_ * 4, p * 1e5 * math.pi * d_ / 1000 / 10, F_ / 2, F_ * 4 / math.pi], "N", r"\[A=\frac{\pi}{4}(‹d_/1000›)^2=‹A›\ \mathrm{m^2}\] \(‹p›\times10^5(‹A›)\) N. The answer is ‹ANS›.")
@c.t(4)
def cube(r): P, s = r.choice([5.5, 7.5, 11, 15, 22, 30, 55]), r.choice([50, 60, 70, 75, 80, 90]); return N(r"A fan needs ‹P› kW at 60 Hz. The drive runs it at ‹.6*s› Hz. Find the new power.", P * (s / 100) ** 3, [P * s / 100, P * (s / 100) ** 2, P * (1 - s / 100), P * math.sqrt(s / 100)], "kW", r"\(‹P›\left(\frac{‹.6*s›}{60}\right)^3\) kW. The answer is ‹ANS›.")
@c.t(4)
def syn(r): p, f = r.choice([2, 4, 6, 8]), r.choice([60, 60, 50, 45, 30]); return N(r"Find the synchronous speed of a ‹p›-pole motor at ‹f› Hz.", 120 * f / p, [60 * f / p, 120 * p / f * 100, 120 * f / (p * 2) if p > 2 else 120 * f / 4 * 3, 240 * f / p], "rpm", r"\(\frac{120(‹f›)}{‹p›}\) rpm. The answer is ‹ANS›.")
@c.t(4)
def onf(r): s, h = r.choice([40, 60, 75, 80, 120]), r.choice([2, 4, 6, 8, 10]); return Mc(r"An on-off heater control has a setpoint of ‹s› °C and a hysteresis of ‹h› °C (±‹h/2›). At which temperatures does it switch?", [f"On at {s - h / 2:g} °C, off at {s + h / 2:g} °C", f"On at {s + h / 2:g} °C, off at {s - h / 2:g} °C", f"On at {s - h:g} °C, off at {s + h:g} °C", f"On and off at {s} °C"], r"The heater turns on at \(‹s›-‹h/2›\) and off at \(‹s›+‹h/2›\) °C.")
@c.t(4)
def mcur(r): P, V, e, pf = r.choice([1.5, 2.2, 4, 5.5, 7.5, 11, 15, 22]), r.choice([230, 380, 400, 460]), r.choice([.85, .88, .9, .92]), r.choice([.8, .82, .85, .88]); i = P * 1e3 / (math.sqrt(3) * V * e * pf); return N(r"A three-phase motor gives ‹P› kW at ‹V› V. Its efficiency is ‹round(e*100)›%, and the power factor is ‹pf›. Find the line current.", i, [i * math.sqrt(3), P * 1e3 / (math.sqrt(3) * V), i * e * pf * .8, P * 1e3 * e * pf / (V)], "A", r"\(\frac{‹P*1000›}{\sqrt3(‹V›)(‹e›)(‹pf›)}\) A. The answer is ‹ANS›.")
@c.t(4)
def eqp(r): Ks, R, x = r.choice([10, 16, 25, 40, 63]), r.choice([30, 50]), r.choice([.2, .4, .5, .6, .8]); return N(r"An equal-percentage valve has \(K_{vs}\) = ‹Ks› and R = ‹R›. Find \(K_v\) at ‹round(x*100)›% open.", Ks * R ** (x - 1), [Ks * x, Ks * R ** (-x) if x != .5 else Ks * .25, Ks * x * x, Ks / R], "", r"\(‹Ks›(‹R›)^{‹x›-1}\). The answer is ‹ANS›.")
c.cases(4, "Which part do you need: {}?", {"Contactor": "switch a 7.5 kW motor on and off from a push button", "Variable-frequency drive": "change the speed of a conveyor from 10 to 100%", "Solenoid valve": "let the PLC move an air cylinder", "Solid-state relay": "switch an oven heater every second without noise", "Overload relay": "stop a motor that is a little too hot for ten minutes", "Positioner": "make a sticky control valve follow a 4 to 20 mA signal exactly"}, "Use: {k}.")

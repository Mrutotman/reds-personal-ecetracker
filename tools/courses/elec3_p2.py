from elec3_core import *

c.module(4, "Sensors and transducers", "Sensors & transducers", "Open course notes on instrumentation; IEC 60751 values for Pt100; sensor data sheets", r"""
Describe a sensor by its static and dynamic properties
Compute with RTDs, thermistors, thermocouples and strain gauges
Use bridges and pick the number of active arms
Choose a sensor for a quantity and a place
""", r"""
Sensitivity :: S=\frac{\Delta\text{output}}{\Delta\text{input}}
Error in percent of full scale :: \%FS=\frac{|\text{reading}-\text{true}|}{\text{span}}\times100
First-order response :: y(t)=y_{final}\left(1-e^{-t/\tau}\right)
RTD resistance :: R_T=R_0(1+\alpha T)
Thermistor (NTC) resistance :: R=R_0\,e^{B\left(\frac1T-\frac1{T_0}\right)}
Thermocouple voltage :: V\approx S\,(T_{hot}-T_{cold})
Gauge factor :: GF=\frac{\Delta R/R}{\varepsilon}
Wheatstone bridge output :: V_o\approx V_{ex}\,\frac{GF\,\varepsilon}{4}\,N
Capacitive sensor :: C=\frac{\varepsilon_0\varepsilon_rA}{d}
Hall voltage :: V_H=\frac{I\,B}{n\,q\,t}
Pressure of a liquid column :: p=\rho\,g\,h
Speed from an encoder :: rpm=\frac{60\,f}{PPR}
Distance by ultrasound :: d=\frac{v\,t}{2}
Flow through an orifice :: Q=K\sqrt{\Delta p}
""", r"""
A **sensor** reacts to a physical quantity. A **transducer** changes one form of energy to another. An **actuator** does the opposite job of a sensor: it changes an electric signal to motion, heat or sound.
- **Active** (self-generating) sensors make their own voltage: thermocouple, piezoelectric, photovoltaic.
- **Passive** sensors need a supply: RTD, thermistor, strain gauge, LVDT, capacitive.

# 4.1 How good is a sensor?
@Sensitivity
@Error in percent of full scale
where: \text{span} = upper limit minus lower limit
| Property | Meaning
| Accuracy | how close the reading is to the true value
| Precision | how close repeated readings are to each other
| Resolution | smallest change that can be seen
| Hysteresis | different readings going up and going down
| Linearity | how close the curve is to a straight line
| Drift | slow change with time or temperature
Many sensors follow a sudden change slowly:
@First-order response
where: \tau = time constant: 63.2% of the change ; 5\tau = nearly complete (99.3%)

# 4.2 Temperature
@RTD resistance
where: R_0 = resistance at 0 °C (100 Ω for a Pt100) ; \alpha = 0.00385 per °C for platinum ; T = temperature in °C
The leads add resistance, so good RTD circuits use **three or four wires**.
@Thermistor (NTC) resistance
where: T,\ T_0 = temperatures in **kelvin** ; R_0 = resistance at T_0 (usually 25 °C = 298.15 K) ; B = 3000 to 4500 K
@Thermocouple voltage
where: S = Seebeck coefficient: about 41 μV/°C for type K, 52 μV/°C for type J
A thermocouple measures a **difference**, so the cold end must be measured too (**cold-junction compensation**).
| Sensor | Range | Good | Bad
| Pt100 RTD | −200 to 600 °C | accurate, stable, linear | price, slow
| Thermistor | −50 to 150 °C | very sensitive, cheap | not linear
| Thermocouple | to 1200 °C and more | wide range, tough | small signal, needs a reference
| IC sensor (LM35) | −55 to 150 °C | 10 mV/°C, easy | small range
ex: a Pt100
Find R at 150 °C.
$ R&=100(1+0.00385(150))=157.75\ \Omega
ans: 157.75 Ω (the exact platinum curve gives 157.3 Ω)

# 4.3 Force and strain
A **strain gauge** is a thin zigzag wire that is glued on a part. When the part stretches, its resistance grows a little.
@Gauge factor
where: \varepsilon = strain, change of length over length ; GF = about 2 for metal, 100 or more for silicon
The change is tiny, so a **Wheatstone bridge** is used.
!bridge | A bridge with strain gauges, followed by an instrumentation amplifier. | 540
@Wheatstone bridge output
where: V_{ex} = excitation voltage ; N = number of active arms: 1 (quarter), 2 (half), 4 (full bridge)
ex: one active gauge
V_ex = 5 V, GF = 2, strain = 1000 με.
$ V_o&=5\left(\frac{2(1000\times10^{-6})}{4}\right)=2.5\ \mathrm{mV}
ans: 2.5 mV; a full bridge gives 10 mV and cancels the effect of temperature
A **load cell** is a metal block with four gauges. A **piezoelectric** crystal makes charge when it is pressed. It is good for vibration and shock, but it can't measure a force that stays still.

# 4.4 Position, speed and distance
!lvdt | An LVDT: one primary, two secondaries in series opposition. | 520
An **LVDT** has a moving core. In the center the two secondary voltages cancel. The **size** of the output gives the distance and its **phase** gives the direction. It has no friction and a very fine resolution.
@Capacitive sensor
where: d = distance between the plates ; A = area
@Speed from an encoder
where: f = pulses per second ; PPR = pulses in one turn
An **incremental** encoder gives pulses; two channels A and B, 90° apart, show the direction. An **absolute** encoder gives a code (often Gray code) for each angle, even after a power failure.
@Distance by ultrasound
where: v = about 343 m/s in air at 20 °C ; t = time for the way there and back
@Hall voltage
where: B = flux density ; n = number of carriers per m³ ; q = 1.602 × 10⁻¹⁹ C ; t = thickness of the plate
| Proximity sensor | Sees | Typical range
| Inductive | metal only | 1 to 40 mm
| Capacitive | nearly all materials, also liquids | 1 to 25 mm
| Photoelectric | things that block or reflect light | to many metres
| Magnetic (reed, Hall) | a magnet | to some cm

# 4.5 Level, pressure and flow
@Pressure of a liquid column
where: \rho = density, 1000 kg/m³ for water ; h = height of the liquid
@Flow through an orifice
where: \Delta p = pressure drop ; K = constant of the meter
Because of the square root, half of the flow gives only a **quarter** of the pressure drop. Other flow meters are the turbine (pulses), magnetic (liquids that conduct), ultrasonic and Coriolis (mass flow) types. Pressure is measured with a diaphragm and strain gauges, or a Bourdon tube.

tip: Key ideas
- RTD: accurate. Thermistor: sensitive. Thermocouple: hot places.
- Kelvin for thermistors, °C for RTDs.
- Full bridge = four times the output of a quarter bridge.
- Ultrasound travels the distance twice.

trap:
- Forgetting the cold junction.
- Forgetting the factor 1/2 in an echo.
- Mixing accuracy and precision.
- Using an inductive sensor for plastic.
""", r"""
Which sensor makes its own voltage? :: Thermocouple :: RTD :: Strain gauge :: LVDT :: The Seebeck effect.
Which temperature sensor is best for 1000 °C? :: Type K thermocouple :: LM35 :: NTC thermistor :: Pt100 in plastic :: The others can't stand it.
The resistance of an NTC thermistor, when it gets hotter, :: falls :: rises :: stays the same :: becomes negative :: Negative temperature coefficient.
Why does an RTD have three or four wires? :: To cancel the resistance of the leads :: To carry more power :: To cool it :: To measure humidity :: Lead resistance looks like a temperature change.
The output of an LVDT with its core at the center is :: about zero :: maximum :: equal to the supply :: a dc voltage :: The two secondary voltages cancel.
Which property tells how close repeated readings are to each other? :: Precision :: Accuracy :: Span :: Sensitivity :: They can still all be wrong.
A sensor that reads differently going up and going down has :: hysteresis :: drift :: aliasing :: resolution :: The path matters.
Which bridge gives the largest output? :: Full bridge :: Half bridge :: Quarter bridge :: They are all equal :: Four active arms.
A piezoelectric sensor is not good for :: a steady force :: vibration :: shock :: sound :: Its charge leaks away.
An inductive proximity sensor finds :: metals :: plastic :: water :: wood :: By eddy currents.
Two channels that are 90° apart on an encoder tell the :: direction :: temperature :: absolute angle :: torque :: This is quadrature.
Why is Gray code used in absolute encoders? :: Only one bit changes from step to step :: It needs fewer bits :: It is decimal :: It is faster to print :: This prevents big errors between steps.
A load cell is usually made with :: strain gauges :: thermistors :: LDRs :: reed switches :: Four in a full bridge.
A magnetic flow meter needs a liquid that :: conducts electricity :: is transparent :: is hot :: contains gas :: Faraday's law makes the voltage.
After one time constant, a first-order sensor shows about :: 63% of the change :: 37% of the change :: 50% of the change :: 99% of the change :: 1 − 1/e.
Cold-junction compensation is needed because a thermocouple measures :: a temperature difference :: an absolute temperature :: a resistance :: a current :: The other end must be known.
Which device changes an electric signal into motion? :: Actuator :: Sensor :: Filter :: Amplifier :: Such as a motor or a solenoid.
""")
@c.t(4)
def rtd(r):
    R0, T = r.choice([100, 100, 1000]), r.choice([-40, 20, 25, 37, 50, 75, 80, 100, 120, 150, 200, 250]); k = r.random() < .5; R = R0 * (1 + .00385 * T); return N(r"Find the resistance of a Pt‹R0› at ‹T› °C (\(\alpha=0.00385\) per °C).", R, [R0 * .00385 * abs(T), R0 * (1 + .0385 * abs(T)), R0 * (1 + .00385 * (T + 273)), R0 * (1 - .00385 * T)], r"\Omega", r"\(‹R0›(1+0.00385(‹T›))=\)‹ANS›.", 5) if k else N(r"A Pt‹R0› (\(\alpha=0.00385\) per °C) measures \(‹R›\ \Omega\). Find the temperature.", T, [T + 273, abs(T) / 2 + 3, (R - R0) / .385 * (1 if R0 != 100 else 1.5), T * 1.2], r"^\circ C", r"\(\frac{‹R›/‹R0›-1}{0.00385}=\)‹ANS›.") if T > 0 else rtd(r)
@c.t(4)
def ntc(r):
    R0, B, T = r.choice([5, 10, 10, 47, 100]), r.choice([3435, 3950, 4000, 3380]), r.choice([0, 10, 40, 50, 60, 75, 80, 100]); TK = T + 273.15; f = math.exp(B * (1 / TK - 1 / 298.15)); return N(r"An NTC thermistor has ‹R0› kΩ at 25 °C (298.15 K) and B = ‹B› K. Find its resistance at ‹T› °C.", R0 * f, [R0 / f, R0 * 298.15 / TK, R0 * f * 2, R0 * f / 2], r"k\Omega", r"\(‹R0›e^{‹B›\left(\frac{1}{‹TK›}-\frac{1}{298.15}\right)}=\)‹ANS›.")
@c.t(4)
def tc(r):
    (t, S), h, cc = r.choice([("K", 41), ("J", 52), ("T", 43), ("E", 68)]), r.choice([100, 150, 200, 300, 400, 500]), r.choice([0, 20, 25, 30]); k = r.random() < .5; v = S * (h - cc) / 1e3
    return N(r"A type ‹t› thermocouple has about ‹S› μV/°C. The hot end is at ‹h› °C and the cold end at ‹cc› °C. Find the voltage.", v, [S * (h + cc) / 1e3 if cc else v * 2, S * h / 1e3 if cc else v / 2, v * 10, v / 1.8], "mV", r"\((‹S›\times10^{-6})(‹h›-‹cc›)=\)‹ANS›.") if k else N(r"A type ‹t› thermocouple (about ‹S› μV/°C) gives \(‹v›\) mV. The cold end is at ‹cc› °C. Find the temperature of the hot end.", h, [h - cc if cc else h / 2, abs(h - 2 * cc) if cc else h * 2, h * 1.5, h + 273], r"^\circ C", r"\(\frac{‹v›\times10^{-3}}{‹S›\times10^{-6}}=‹h-cc›\) °C above the cold end. \(‹h-cc›+‹cc›=\)‹ANS›.")
@c.t(4)
def sg(r):
    R, G, e = r.choice([120, 350, 1000]), r.choice([2, 2.05, 2.1]), r.choice([100, 200, 500, 800, 1000, 1500, 2000]); return N(r"A ‹R› Ω strain gauge has a gauge factor of ‹G›. Find its change of resistance for a strain of ‹e› με.", R * G * e * 1e-6, [R * e * 1e-6, G * e * 1e-6 * 100, R * e * 1e-6 / G, 2 * R * G * e * 1e-6], r"\Omega", r"\(\Delta R=‹R›(‹G›)(‹e›\times10^{-6})=\)‹ANS›.")
@c.t(4)
def brg(r):
    V, G, e, (nm, k) = r.choice([3.3, 5, 10]), r.choice([2, 2.1]), r.choice([200, 500, 800, 1000, 1500]), r.choice([("quarter", 1), ("half", 2), ("full", 4)]); v = V * G * e * 1e-6 * k / 4 * 1e3; return N(r"A ‹nm› bridge with strain gauges (GF = ‹G›) has an excitation of \(‹V›\) V. The strain is ‹e› με. Find the output voltage.", v, [v * 4, v / 2, v * 2, v / 4], "mV", r"\(‹V›\times\frac{‹G›(‹e›\times10^{-6})}{4}\times‹k›=\)‹ANS›.")
@c.t(4)
def encq(r):
    P_, n_ = r.choice([20, 60, 100, 360, 500, 1024]), r.choice([60, 120, 300, 600, 900, 1500, 1800]); f = P_ * n_ / 60; k = r.random() < .6; return N(r"An encoder with ‹P_› pulses per turn gives ‹f› pulses each second. Find the speed.", n_, [n_ / 60, f / 60 if P_ != 60 else n_ * 2, n_ / 4, n_ * 2 * pi], "rpm", r"\(\frac{60(‹f›)}{‹P_›}=\)‹ANS›.") if k else N(r"A shaft turns at ‹n_› rpm with an encoder of ‹P_› pulses per turn. Find the pulse frequency.", f, [f * 60, f * 4, f / 2, n_ / P_ * 60 if P_ != 60 else f * 3], "Hz", r"\(\frac{‹P_›(‹n_›)}{60}=\)‹ANS›.")
@c.t(4)
def echo(r):
    t = r.choice([2, 4, 5, 6, 8.75, 10, 12, 15, 20]); v = 343 * t / 2e3; k = r.random() < .5; return N(r"An ultrasonic sensor hears its echo after ‹t› ms. The speed of sound is 343 m/s. How far is the object?", v, [2 * v, v / 2, v * 10, 343 / t / 1e2], "m", r"\(\frac{343(‹t›\times10^{-3})}{2}=\)‹ANS›.") if k else N(r"An ultrasonic sensor sits \(3\) m above the bottom of a tank. The echo returns after ‹t› ms (343 m/s). Find the level of the liquid.", 3 - v, [v, 3 - 2 * v if v < 1.4 else 3 + v, (3 - v) / 2, 3 + v], "m", r"\(d=\frac{343(‹t›\times10^{-3})}{2}=‹v›\) m. \(3-‹v›=\)‹ANS›.") if v < 2.8 else echo(r)
@c.t(4)
def lvl(r):
    h, (nm, d_) = r.choice([.5, 1.2, 2, 3.5, 5, 8, 10]), r.choice([("water", 1000), ("water", 1000), ("sea water", 1025), ("diesel", 840), ("oil", 900)]); p = d_ * 9.81 * h / 1e3; k = r.random() < .5; return N(r"Find the pressure at the bottom of a tank with \(‹h›\) m of ‹nm› (‹d_› kg/m³).", p, [d_ * h / 1e3 if h != 1 else p * 3, p * 2, p / 2, p * 10], "kPa", r"\(‹d_›(9.81)(‹h›)=\)‹ANS›.") if k else N(r"A pressure sensor at the bottom of a tank of ‹nm› (‹d_› kg/m³) reads \(‹p›\) kPa above the air pressure. Find the level.", h, [h * 9.81, h / 2, h * 2, h / 9.81], "m", r"\(\frac{‹p›\times10^3}{‹d_›(9.81)}=\)‹ANS›.")
@c.t(4)
def orif(r):
    Q, k = r.choice([20, 40, 50, 80, 100, 120]), r.choice([.25, .5, .75, .8, .6]); return N(r"An orifice meter shows full pressure drop at ‹Q› m³/h. What is the flow when the pressure drop is ‹int(k*100)›% of full scale?", Q * math.sqrt(k), [Q * k, Q * k * k, Q * (1 - k) if k != .5 else Q * .9, Q / math.sqrt(k)], "m³/h", r"\(‹Q›\sqrt{‹k›}=\)‹ANS›.")
@c.t(4)
def fos(r):
    a, b, tau, t = r.choice([(20, 100, 5, 5), (25, 85, 4, 8), (20, 120, 10, 5), (30, 90, 2, 6), (0, 100, 8, 4), (25, 225, 3, 3)]); v = a + (b - a) * (1 - math.exp(-t / tau)); return N(r"A temperature sensor with \(\tau=‹tau›\) s goes from ‹a› °C into a liquid at ‹b› °C. What does it read after ‹t› s?", v, [b - (v - a) if abs(b + a - 2 * v) > 3 else b, a + (b - a) * math.exp(-t / tau) if abs(2 * math.exp(-t / tau) - 1) > .05 else a + 1, (b - a) * (1 - math.exp(-t / tau)) if a else v / 2, a + (b - a) * min(.95, t / tau * .5)], r"^\circ C", r"\(‹a›+(‹b›-‹a›)\left(1-e^{-‹t›/‹tau›}\right)=\)‹ANS›.")
@c.t(4)
def fse(r):
    lo, hi = r.choice([(0, 100), (0, 200), (-50, 150), (0, 10), (0, 400)]); s = hi - lo; tr = lo + s * r.choice([.3, .5, .6, .8]) + (s / 8 if lo else 0); e = s * r.choice([.005, .01, .02, .025]) * r.choice([1, -1]); rd = tr + e; return N(r"A transmitter has the range ‹lo› to ‹hi› °C. It reads \(‹rd›\) °C when the true value is ‹tr› °C. Find the error in percent of the span.", abs(e) / s * 100, [abs(e / tr) * 100, abs(e), abs(e) / s * 200, abs(e) / s * 1e3], r"\%", r"\(\frac{|‹rd›-‹tr›|}{‹s›}\times100=\)‹ANS›.")
c.cases(4, "Which sensor fits best: {}?", {"Type K thermocouple": "the inside of an 1100 °C furnace|exhaust gas of an engine at 800 °C", "Pt100 RTD": "a stable and exact measurement at 0 to 300 °C", "NTC thermistor": "a cheap and very sensitive body thermometer", "Load cell": "the weight of a truck|a kitchen scale", "LVDT": "a movement of a few micrometres without friction", "Capacitive proximity": "the level of plastic grains through the wall of a bin", "Inductive proximity": "steel bottle caps on a conveyor", "Piezoelectric accelerometer": "the vibration of a motor bearing"}, "The best fit is the {k}.")

# ---------------------------------------------------------------- M5
c.module(5, "Data acquisition and interfacing", "DAQ & interfacing", "Open course notes on instrumentation and data acquisition; amplifier and converter data sheets", r"""
Draw the chain from the sensor to the computer
Design an instrumentation amplifier and a 4–20 mA loop
Choose sampling rate, filter and number of bits
Pick wiring, grounding and isolation against noise
""", r"""
Instrumentation amplifier gain :: G=1+\frac{2R}{R_G}
Gain to fill the converter range :: G=\frac{V_{FS}}{V_{sensor,max}}
Common-mode rejection :: V_{error}=\frac{V_{cm}}{10^{CMRR/20}}
Current of a 4–20 mA loop :: I=4+16\,\frac{x-x_{min}}{x_{max}-x_{min}}
Value from a loop current :: x=x_{min}+\frac{I-4}{16}(x_{max}-x_{min})
Loop resistance limit :: R_{max}=\frac{V_S-V_{min}}{20\ \text{mA}}
Smallest sampling rate :: f_s\gt2f_{max}
Rate of a scanned system :: f_{channel}=\frac{f_{total}}{n}
Resolution of the converter :: q=\frac{V_{FS}}{2^N}
Best SNR of an N-bit converter :: SNR=6.02N+1.76\ \text{dB}
Data rate :: R=n\,f_s\,b
First-order low-pass filter :: f_c=\frac{1}{2\pi RC}
""", r"""
A **data acquisition (DAQ)** system measures signals of the real world and stores or uses them in a computer.
!daq | The chain of a data acquisition system. | 620
| Stage | Job
| Sensor | quantity to small electric signal
| Signal conditioning | amplify, filter, isolate, excite, make linear
| Multiplexer | connect many channels to one converter
| Sample and hold | freeze the value during the conversion
| ADC | voltage to number
| Computer | store, show, calculate, control

# 5.1 The instrumentation amplifier
A bridge gives a few millivolts between two wires that both sit at a few volts. An **instrumentation amplifier** amplifies only the **difference**. Its inputs take almost no current, and one resistor sets the gain.
!inamp | Instrumentation amplifier with three op-amps. | 520
@Instrumentation amplifier gain
where: R = the two equal feedback resistors ; R_G = the gain resistor
@Gain to fill the converter range
ex: a bridge to a converter
10 mV at full load, converter range 5 V, R = 25 kΩ.
$ G&=\frac{5}{0.010}=500
$ R_G&=\frac{2(25\,000)}{500-1}=100.2\ \Omega
ans: gain 500 with R_G ≈ 100 Ω
The voltage that is the same on both wires is the **common-mode** voltage. Part of it gets through:
@Common-mode rejection
where: V_{error} = error as seen at the input ; CMRR = common-mode rejection ratio in dB

# 5.2 The 4–20 mA loop
In plants a sensor signal travels far as a **current**. The wire resistance does not matter, and noise has little effect.
@Current of a 4–20 mA loop
@Value from a loop current
where: x = measured quantity ; x_{min},\ x_{max} = its range
**Live zero:** the lowest value is 4 mA, so 0 mA means a broken wire. In a two-wire loop the 4 mA also feed the transmitter. A **250 Ω** resistor changes 4–20 mA into **1–5 V**.
!loop | Two-wire 4–20 mA transmitter and its load. | 520
@Loop resistance limit
where: V_{min} = least voltage that the transmitter needs
ex: read a level
Range 0 to 5 m. The current is 13.6 mA.
$ x&=0+\frac{13.6-4}{16}(5)=3\ \mathrm m
ans: 3 m

# 5.3 Sampling
@Smallest sampling rate
where: f_{max} = highest frequency in the signal
Below this limit, false low frequencies appear (**aliasing**). A low-pass **anti-aliasing filter** goes **before** the converter. In practice, sample 5 to 10 times faster than f_max.
@First-order low-pass filter
With one converter and a multiplexer, the channels share the rate:
@Rate of a scanned system
where: n = number of channels
@Data rate
where: b = bits (or bytes) for each sample

# 5.4 Number of bits
@Resolution of the converter
@Best SNR of an N-bit converter
A 12-bit converter reaches 74 dB at best. Its last bits are useless if the noise is larger than one step.
| Converter | Bits | Speed | Use
| Flash | 6 to 8 | GS/s | oscilloscopes
| SAR | 10 to 18 | kS/s to MS/s | DAQ cards, microcontrollers
| Sigma-delta | 16 to 24 | to some 100 kS/s | weighing, audio
| Dual slope | 12 to 20 | a few per second | multimeters

# 5.5 Wiring and noise
| Problem | Remedy
| Electric field pickup | shield, grounded at **one end**
| Magnetic field pickup | **twisted pair**, distance from power cables
| Ground loop | one ground point, differential input, isolation
| High voltage | isolation amplifier or optocoupler
| 60 Hz hum | filter, averaging over full line cycles
A **single-ended** input measures against a common ground: more channels, more noise. A **differential** input measures between two wires, and is better for small signals and long wires.

# 5.6 Interfaces
| Interface | Feature
| RS-232 | one device, about 15 m
| **RS-485** | differential, 32 loads or more, to 1200 m
| Modbus | simple protocol: master asks, slave answers
| HART | digital signal on top of 4–20 mA
| USB, Ethernet | to computers and networks
| GPIB (IEEE 488) | older laboratory instruments
**Outputs** need drivers: a transistor or relay for loads, a solid-state relay for ac, an H-bridge for dc motors in both directions. A **flyback diode** protects the switch from the voltage peak of a coil.

tip: Key ideas
- Amplify near the sensor, then filter, then convert.
- 4 mA = 0%, 12 mA = 50%, 20 mA = 100%.
- Sample faster than twice f_max.
- One more bit gives 6 dB more.

trap:
- Using I/20 in place of (I − 4)/16.
- Grounding a shield at both ends.
- Filtering after the converter to stop aliasing.
- Giving the whole sampling rate to every channel.
""", r"""
What does signal conditioning do? :: It prepares the sensor signal for the converter :: It stores the data :: It prints the results :: It drives the motor :: Amplify, filter, isolate, make linear.
Which amplifier is best for the output of a bridge? :: Instrumentation amplifier :: Class C amplifier :: Common-emitter stage :: Buffer with gain 1 :: It takes only the difference.
How is the gain of a three-op-amp instrumentation amplifier set? :: With one resistor :: With the supply voltage :: With a capacitor :: It is always 1 :: R_G.
In a 4–20 mA loop, 0 mA means :: a broken wire or a failure :: a value of 0% :: a value of 100% :: normal rest :: This is the live zero.
Which resistor changes 4–20 mA into 1–5 V? :: 250 Ω :: 100 Ω :: 500 Ω :: 1 kΩ :: 20 mA × 250 Ω = 5 V.
Why is current used for long signal lines? :: The wire resistance does not change it :: It needs no wires :: It is digital :: It is faster than light :: The same current flows in the whole loop.
Where must the anti-aliasing filter be? :: Before the converter :: After the converter :: In the display :: After the DAC only :: Aliases can't be removed later.
What is the job of a multiplexer in a DAQ system? :: To share one converter among many channels :: To raise the resolution :: To isolate the ground :: To store samples :: It switches the channels.
A shield should be grounded at :: one end :: both ends :: no end :: every metre :: Two grounds make a loop.
Which wiring fights magnetic pickup? :: Twisted pair :: Flat parallel wires :: One long loop :: Thin wire :: The voltages of neighboring turns cancel.
Which interface is differential and reaches 1200 m? :: RS-485 :: RS-232 :: USB :: GPIB :: Up to 32 unit loads.
Which protocol puts digital data on top of a 4–20 mA signal? :: HART :: SPI :: GPIB :: USB :: Frequency-shift keying.
What protects a transistor that switches a relay coil? :: Flyback diode :: LED :: Pull-up resistor :: Anti-aliasing filter :: The coil makes a voltage peak at turn-off.
Why is a sample-and-hold needed? :: To keep the voltage still during the conversion :: To raise the gain :: To isolate the sensor :: To print the data :: Important for fast signals.
Each extra bit of a converter raises the best SNR by about :: 6 dB :: 3 dB :: 1.76 dB :: 20 dB :: 6.02 dB for each bit.
Which circuit drives a dc motor in both directions? :: H-bridge :: Voltage follower :: Snubber :: Peak detector :: Four switches.
""")
@c.t(5)
def ing(r):
    R, g = r.choice([10, 24.7, 25, 50]), r.choice([10, 50, 100, 200, 500, 1000]); RG = 2 * R * 1e3 / (g - 1); k = r.random() < .5; Rg = r.choice([100, 200, 220, 470, 1000, 2200]); return N(r"An instrumentation amplifier has two feedback resistors of \(R=‹R›\ \mathrm{k\Omega}\). Which \(R_G\) gives a gain of ‹g›?", RG, [R * 1e3 / (g - 1), 2 * R * 1e3 / (g + 1) if g < 50 else RG * 4, RG * 10, RG / 4], r"\Omega", r"\(R_G=\frac{2R}{G-1}=\frac{2(‹R›\times10^3)}{‹g›-1}=\)‹ANS›.") if k else N(r"An instrumentation amplifier has \(R=‹R›\ \mathrm{k\Omega}\) and \(R_G=‹Rg›\ \Omega\). Find its gain.", 1 + 2 * R * 1e3 / Rg, [1 + R * 1e3 / Rg, Rg / R, 1 + 4 * R * 1e3 / Rg, 20 * math.log10(1 + 2 * R * 1e3 / Rg)], "", r"\(1+\frac{2(‹R›\times10^3)}{‹Rg›}=\)‹ANS›.")
RNG = [(0, 100, "°C"), (0, 10, "bar"), (0, 5, "m"), (-50, 150, "°C"), (0, 250, "°C"), (0, 40, "m³/h"), (20, 120, "°C"), (0, 6, "bar")]
@c.t(5)
def loopx(r):
    a, b, u = r.choice(RNG); I = r.choice([5.6, 6.4, 8, 9.6, 10, 12, 13.6, 14.4, 16, 18]); v = a + (I - 4) / 16 * (b - a); U = {"°C": r"^\circ C"}.get(u, u)
    if v <= 0: return loopx(r)
    return N(r"A 4–20 mA transmitter has the range ‹a› to ‹b› ‹u›. The current is \(‹I›\) mA. Find the measured value.", v, [a + I / 20 * (b - a), a + (I - 4) / 20 * (b - a), abs((I - 4) / 16 * (b - a) - 2 * a) if a else v / 2, a + I / 16 * (b - a)], U, r"\(‹a›+\frac{‹I›-4}{16}(‹b›-‹par(a)›)=\)‹ANS›.")
@c.t(5)
def loopi(r):
    a, b, u = r.choice(RNG); p = r.choice([.1, .2, .25, .4, .5, .6, .75, .8, .9]); x = a + p * (b - a); v = 4 + 16 * p; return N(r"A 4–20 mA transmitter has the range ‹a› to ‹b› ‹u›. Find its current at ‹x› ‹u›.", v, [20 * p, 16 * p, 4 + 20 * p, 20 - 16 * p if p != .5 else 14], "mA", r"\(4+16\left(\frac{‹x›-‹par(a)›}{‹b-a›}\right)=\)‹ANS›.")
@c.t(5)
def looprmax(r):
    V, m = r.choice([(24, 12), (24, 10), (24, 10.5), (28, 12), (30, 12), (36, 12)]); v = (V - m) / .02; return N(r"A loop has a ‹V› V supply. The transmitter needs at least ‹m› V. Find the largest total resistance of the loop at 20 mA.", v, [V / .02, (V - m) / .004 / 2, m / .02 if m * 2 != V else v / 2, (V + m) / .02], r"\Omega", r"\(\frac{‹V›-‹m›}{0.02}=\)‹ANS›.")
@c.t(5)
def cmr(r):
    V, d_ = r.choice([1, 2.5, 5, 10]), r.choice([60, 80, 90, 100, 120]); v = V / 10 ** (d_ / 20) * 1e6; return N(r"An amplifier has a CMRR of ‹d_› dB, and the common-mode voltage is \(‹V›\) V. Find the error as seen at the input.", v, [V / 10 ** (d_ / 10) * 1e6, v * 10, v / d_ * 20, V / d_ * 1e6], r"\mu V", r"\(\frac{‹V›}{10^{‹d_›/20}}=\)‹ANS›.")
@c.t(5)
def scan(r):
    F_, n_ = r.choice([100, 200, 250, 500, 1000]), r.choice([4, 8, 16, 32]); k = r.random() < .5; v = F_ / n_; return N(r"A DAQ card samples at ‹F_› kS/s in total and scans ‹n_› channels. Find the rate for each channel.", v, [F_ * n_, v / 2, F_, v * 2], "kS/s", r"\(\frac{‹F_›}{‹n_›}=\)‹ANS›.") if k else N(r"A DAQ card samples at ‹F_› kS/s in total and scans ‹n_› channels. Find the highest signal frequency without aliasing.", v / 2, [v, F_ / 2, v / 4, 2 * v], "kHz", r"Each channel gets \(\frac{‹F_›}{‹n_›}=‹v›\) kS/s. Half of this is ‹ANS›.")
@c.t(5)
def dat(r):
    n_, f, b, h = r.choice([4, 8, 16]), r.choice([100, 500, 1000, 5000]), r.choice([2, 2, 3]), r.choice([1, 8, 24]); v = n_ * f * b * h * 3600 / 1e6; return N(r"‹n_› channels are sampled at ‹f› S/s, with ‹b› bytes for each sample. How much data is stored in ‹h› ‹'hour' if h==1 else 'hours'›?", v, [v / n_, v * 8, v / b, v / 60], "MB", r"\(‹n_›(‹f›)(‹b›)(‹h*3600›\ \mathrm s)=\)‹ANS›.")
@c.t(5)
def snrb(r):
    B = r.choice([8, 10, 12, 14, 16, 18, 24]); k = r.random() < .5; v = 6.02 * B + 1.76; d_ = r.choice([50, 60, 70, 85, 96, 110]); bb = math.ceil((d_ - 1.76) / 6.02); return N(r"Find the best possible signal-to-noise ratio of a ‹B›-bit converter.", v, [6.02 * B - 1.76, 3.01 * B + 1.76, 20 * B, 6.02 * (B - 1) + 1.76], "dB", r"\(6.02(‹B›)+1.76=\)‹ANS›.") if k else I(r"How many bits are needed for a signal-to-noise ratio of at least ‹d_› dB?", bb, [bb - 1, bb + 1, bb + 3], "bits", r"\(\frac{‹d_›-1.76}{6.02}=‹(d_-1.76)/6.02›\), rounded up: ‹ANS›.")
@c.t(5)
def resq(r):
    V, B, (s, u) = r.choice([2.5, 5, 10]), r.choice([10, 12, 16]), r.choice([(10, r"^\circ C"), (50, "bar"), (20, "kg")]); q = V / 2 ** B * 1e3; g = r.choice([5, 10, 100]); return N(r"A sensor gives ‹s› mV for each \(\mathrm{‹u›}\). It is amplified ‹g› times and read by a ‹B›-bit converter with a range of ‹V› V. What is the smallest step that can be seen?", q / s / g, [q / s * (g if g > 1 else 3), q / g if s != 1 else q * 2, V * 1e3 / s / g / 2 ** (B - 1), q / s / g * 4], u, r"One step is \(\frac{‹V›}{2^{‹B›}}=‹q›\) mV. \(\frac{‹q›}{‹s›(‹g›)}=\)‹ANS›.")
@c.t(5)
def lpf(r):
    f, C_ = r.choice([10, 50, 100, 500, 1000, 5000]), r.choice([.01, .1, .47, 1]); v = 1 / (2 * pi * f * C_ * 1e-6); return N(r"A first-order anti-aliasing filter must have a cutoff of ‹f› Hz with \(C=‹C_›\ \mathrm{\mu F}\). Find R.", v / 1e3, [2 * pi * v / 1e3, v / 1e3 / 2, 2 * v / 1e3, v / 1e3 / pi], r"k\Omega", r"\(\frac{1}{2\pi(‹f›)(‹C_›\times10^{-6})}=\)‹ANS›.")
c.cases(5, "What is the best remedy: {}?", {"Twisted pair": "a power cable near the signal wires makes a magnetic field", "Shield grounded at one end": "a strong electric field from a fluorescent lamp", "Isolation or a differential input": "two devices are grounded at different places, and a current flows in the shield", "Anti-aliasing filter": "a false slow wave appears in the samples", "4–20 mA transmitter": "a sensor is 500 m from the control room"}, "The best remedy: {k}.")

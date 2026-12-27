from elec3_core import *

c.module(6, "Programmable logic controllers", "PLCs", "IEC 61131-3 languages; open course notes on PLCs", r"""
Describe the parts and the scan cycle of a PLC
Read and write ladder logic with contacts, coils and seal-in
Use timers, counters and analog scaling
Choose sinking or sourcing wiring and safe stop circuits
""", r"""
Scan time :: T_{scan}=T_{in}+T_{program}+T_{out}+T_{overhead}
Program execution time :: T_{program}=\text{size (K)}\times\text{time per K}
Worst response time :: T_{max}=T_{in\,filter}+2T_{scan}+T_{output}
Largest input frequency :: f\lt\frac{1}{2\,T_{scan}}
Analog input scaling :: x=x_{min}+\frac{N-N_{min}}{N_{max}-N_{min}}(x_{max}-x_{min})
Timer value :: t=\text{preset}\times\text{time base}
Seal-in circuit :: M=(Start+M)\cdot\overline{Stop}
""", r"""
A **programmable logic controller (PLC)** is a tough computer for machines and plants. It took the place of cabinets full of relays: to change the logic, you change the program, not the wires.

# 6.1 Parts
!plc | A PLC with its inputs and outputs. | 580
| Part | Job
| Power supply | 24 V dc for the CPU and modules
| CPU | runs the program again and again
| Input modules | read buttons, limit switches, sensors; isolated by optocouplers
| Output modules | switch lamps, valves, contactors
| Communication | HMI, SCADA, other PLCs (Modbus, Profinet, EtherNet/IP)
There are three kinds of outputs:
| Output type | Loads | Note
| Relay | ac and dc | slow, wears out
| Transistor | dc only | fast, for pulses
| Triac | ac only | silent, some leakage
**Sinking and sourcing.** A **PNP** sensor sources current: it connects the input to +24 V. An **NPN** sensor sinks current: it connects the input to 0 V. The sensor and the input must match.

# 6.2 The scan cycle
!scan | The scan cycle of a PLC. | 460
1. Read all inputs into a memory table (the **input image**).
2. Run the program from top to bottom, left to right.
3. Write the results to the outputs.
4. Do checks and communication, then start again.
@Scan time
@Program execution time
where: \text{K} = 1000 instructions or 1024 words, as the maker says
An input that changes just after it was read must wait for the next scan:
@Worst response time
A pulse shorter than one scan can be missed. **High-speed counters** and interrupts solve this.
@Largest input frequency
A **watchdog** timer stops the CPU if a scan takes too long.
ex: response of a small PLC
Program 5 K at 0.4 ms per K, inputs 1 ms, outputs 1 ms, overhead 1 ms.
$ T_{scan}&=1+5(0.4)+1+1=5\ \mathrm{ms}
$ f&\lt\frac{1}{2(0.005)}=100\ \mathrm{Hz}
ans: 5 ms; inputs up to 100 Hz

# 6.3 Languages (IEC 61131-3)
| Language | Looks like
| **Ladder diagram (LD)** | relay circuits
| Function block diagram (FBD) | blocks with wires
| Structured text (ST) | Pascal
| Instruction list (IL) | assembly; now dropped from the standard
| Sequential function chart (SFC) | steps and transitions

# 6.4 Ladder logic
Power flows from the left rail to the right rail. Contacts in **series** are AND; in **parallel** they are OR.
| Symbol | Name | True when
| ─┤ ├─ | normally open contact | the bit is 1
| ─┤/├─ | normally closed contact | the bit is 0
| ─( )─ | coil | writes the result of the rung
The most used rung is start/stop with **seal-in** (latching):
!ladder | Start/stop rung with seal-in contact. | 480
@Seal-in circuit
Start is pressed for a moment. M goes on, and its own contact keeps it on until Stop is pressed.
**Safe wiring:** a stop button is wired **normally closed**, so a broken wire stops the machine. In the program its contact is then drawn normally open, because the input is 1 while nobody presses it. The **emergency stop** must cut the power by hardware (safety relay), not only by the program.
**Interlock:** a normally closed contact of the reverse coil in the forward rung, and the other way around, so both can never be on together.

# 6.5 Timers and counters
@Timer value
| Block | Output
| **TON** (on delay) | on after the input was on for the preset time
| **TOF** (off delay) | stays on for the preset time after the input goes off
| **TP** (pulse) | on for exactly the preset time
| RTO (retentive) | adds up the time, keeps it when the input goes off
| **CTU** | counts up; output on when count ≥ preset
| **CTD** | counts down; output on when count ≤ 0
A counter counts **rising edges**, so one long press counts once.
!ton | Timing of TON, TOF and TP blocks with the same preset. | 520

# 6.6 Analog inputs
A converter changes 4–20 mA or 0–10 V to a whole number, for example 0 to 27,648 (Siemens) or 0 to 32,767 (many others).
@Analog input scaling
where: N = number from the module ; x = value in engineering units
ex: a pressure
4–20 mA gives 0 to 27,648 for 0 to 10 bar. The number is 17,280.
$ x&=0+\frac{17\,280}{27\,648}(10)=6.25\ \mathrm{bar}
ans: 6.25 bar

tip: Key ideas
- Read inputs, run program, write outputs.
- Series = AND, parallel = OR.
- NC stop buttons, hardware emergency stop.
- TON waits; TOF holds.

trap:
- Writing the same coil in two rungs: the last one wins.
- Drawing the NC stop button as an NC contact.
- Expecting an output to change in the middle of a scan.
- Using relay outputs for fast pulses.
""", r"""
What is the first step of a PLC scan? :: Read the inputs :: Write the outputs :: Run the program :: Reset the timers :: Into the input image table.
Contacts in series in a ladder rung work as :: AND :: OR :: NOT :: XOR :: All must be closed.
Contacts in parallel in a ladder rung work as :: OR :: AND :: NAND :: NOT :: One is enough.
What does a seal-in contact do? :: It keeps the coil on after Start is released :: It stops the motor :: It protects against heat :: It counts pulses :: It is a contact of the coil itself.
Why is a stop button wired normally closed? :: A broken wire then stops the machine :: It costs less :: It uses less current :: It is faster :: This is fail-safe.
Which PLC language looks like relay circuits? :: Ladder diagram :: Structured text :: Instruction list :: Sequential function chart :: It was made for electricians.
Which standard describes the PLC languages? :: IEC 61131-3 :: IEEE 802.11 :: ISO 9001 :: IEC 60751 :: Five languages.
Which output module can switch only dc but is fast? :: Transistor :: Relay :: Triac :: Contactor :: No moving parts.
Which timer turns on after its input has been on for the preset time? :: TON :: TOF :: TP :: CTU :: On-delay timer.
A fan must run 60 s more after the heater turns off. Which block? :: TOF :: TON :: CTU :: CTD :: Off-delay timer.
What does a watchdog timer check? :: That the scan does not take too long :: The temperature :: The number of parts :: The supply voltage :: It stops the CPU if it hangs.
A PNP proximity sensor connects the PLC input to :: +24 V :: 0 V :: earth :: the output :: It sources current.
An emergency stop must work through :: hardware that cuts the power :: the program only :: the HMI :: the SCADA server :: A program can fail.
What prevents forward and reverse contactors from being on together? :: Interlock :: Seal-in :: Scaling :: Debounce :: Each one blocks the other.
A counter block increases its count at :: each rising edge of the input :: each scan while the input is on :: each second :: each falling supply :: One press counts once.
What isolates a PLC input from the field wiring? :: Optocoupler :: Capacitor :: Fuse only :: Triac :: Noise and high voltage stay outside.
If one coil is written in two rungs, the output follows :: the last rung :: the first rung :: both, by OR :: neither :: The outputs are written at the end of the scan.
""")
@c.t(6)
def scn(r):
    k, t, a, b, o = r.choice([2, 4, 5, 8, 10, 12, 20]), r.choice([.2, .3, .4, .5, .8]), r.choice([.5, 1, 1.5]), r.choice([.5, 1, 1.5]), r.choice([.5, 1, 2]); v = k * t + a + b + o; return N(r"A PLC program has ‹k› K and needs \(‹t›\) ms per K. Reading the inputs takes \(‹a›\) ms, writing the outputs \(‹b›\) ms, and the overhead is \(‹o›\) ms. Find the scan time.", v, [k * t, k * t + a + b, v * 2, k + a + b + o], "ms", r"\(‹k›(‹t›)+‹a›+‹b›+‹o›=\)‹ANS›.")
@c.t(6)
def rspt(r):
    f, s, o = r.choice([1, 3, 5, 10]), r.choice([4, 5, 8, 10, 15, 20]), r.choice([.5, 8, 10]); v = f + 2 * s + o; return N(r"A PLC has an input filter of ‹f› ms, a scan time of ‹s› ms and an output delay of \(‹o›\) ms. Find the worst response time.", v, [f + s + o, 2 * s, 2 * (f + s + o), f + s / 2 + o], "ms", r"\(‹f›+2(‹s›)+‹o›=\)‹ANS›.")
@c.t(6)
def fin_(r):
    s = r.choice([2, 4, 5, 8, 10, 12.5, 20, 25]); v = 1e3 / 2 / s; return N(r"A PLC has a scan time of ‹s› ms. What is the highest input frequency that a normal input can count?", v, [2 * v, v / 2, s * 10 if abs(s * 10 - v) > 5 else s * 7, 4 * v], "Hz", r"\(\frac{1}{2(‹s›\times10^{-3})}=\)‹ANS›.")
@c.t(6)
def scal(r):
    M = r.choice([27648, 32767, 4095]); a, b, u = r.choice([(0, 10, "bar"), (0, 100, r"^\circ C"), (-50, 150, r"^\circ C"), (0, 5, "m"), (0, 250, r"^\circ C"), (0, 60, "m³/h")]); p = r.choice([.125, .25, .3, .4, .5, .6, .625, .75, .9]); k = round(p * M); x = a + k / M * (b - a)
    if abs(x) < 1e-3: return scal(r)
    return N(r"An analog input gives 0 to ‹f'{M:,}'› for a sensor range of ‹a› to ‹b› \(\mathrm{‹u›}\). The number is ‹f'{k:,}'›. Find the value.", x, [k / M * (b - a) if a else x * 1.25, a + (1 - k / M) * (b - a) if p != .5 else x * 1.25, a + (k / M - .2) / .8 * (b - a) if p > .25 else abs(x) * 2 + 3, a + k / 65535 * (b - a)], u, r"\(‹a›+\frac{‹k›}{‹M›}(‹b›-‹par(a)›)=\)‹ANS›.")
@c.t(6)
def scan2(r):
    M = r.choice([27648, 32767, 4095]); a, b, u = r.choice([(0, 10, "bar"), (0, 100, "°C"), (0, 5, "m"), (0, 200, "°C")]); p = r.choice([.1, .2, .25, .3, .4, .6, .7, .75, .8]); x = p * b; v = round(p * M); return I(r"An analog output takes 0 to ‹f'{M:,}'› for 0 to ‹b› ‹u›. Which number gives ‹x› ‹u› (nearest)?", v, [round((1 - p) * M), round(p * M / 2), round(p * 65535)], "", r"\(\frac{‹x›}{‹b›}(‹M›)\approx\)‹ANS›.")
@c.t(6)
def pre(r):
    tb, t = r.choice([.01, .1, .001]), r.choice([.5, 1.5, 2.5, 5, 12, 30, 45, 90]); v = round(t / tb); return I(r"A timer has a time base of ‹tb› s. Which preset gives ‹t› s?", v, [v * 10, v // 10, v * 2], "", r"\(\frac{‹t›}{‹tb›}=\)‹ANS›.")
@c.t(6)
def ladq(r):
    import itertools
    S, P_, M = r.choice([0, 1]), r.choice([0, 1]), r.choice([0, 1]); on = (S or M) and P_; w = ["not pressed", "pressed"]; return Mc(r"A seal-in rung is M = (Start + M)·StopOK. The stop button is wired normally closed, so StopOK = 1 while it is not pressed. Start is ‹w[S]›, the stop button is ‹w[1-P_]›, and M was ‹'on' if M else 'off'›. What is M after the scan?", ["On" if on else "Off", "Off" if on else "On", "It changes in each scan", "On for one scan only"], r"M = (‹S› + ‹M›) · ‹P_› = ‹1 if on else 0›.")
@c.t(6)
def tmr(r):
    T, a, L = r.choice([2, 3, 5, 10]), r.choice([1, 4, 6, 8, 12]), r.choice(["TON", "TOF", "TP"]); 
    if L == "TON" and a <= T: a = T + r.choice([1, 2, 5])
    on = {"TON": a - T, "TOF": a + T, "TP": T}[L]; return I(r"The input of a ‹L› block with a preset of ‹T› s is on for ‹a› s. For how long is the output on?", on, [x for x in (a, a + T, abs(a - T), T) if x], "s", {"TON": r"It turns on ‹T› s late and turns off with the input: ‹a› − ‹T› = ‹ANS›.", "TOF": r"It turns on with the input and stays ‹T› s longer: ‹a› + ‹T› = ‹ANS›.", "TP": r"The pulse has always the preset length: ‹ANS›."}[L])
@c.t(6)
def cnt(r):
    b, n_ = r.choice([6, 12, 24, 30]), r.choice([50, 100, 130, 200, 250, 500]); v = n_ // b; k = r.random() < .5; return I(r"A CTU counter with a preset of ‹b› closes a box and resets itself. ‹n_› bottles pass. How many full boxes are made?", v, [v + 1, n_ - b, n_ % b], "", r"‹n_› ÷ ‹b› = ‹n_/b›, so ‹ANS› full boxes.") if k else I(r"A CTU counter with a preset of ‹b› closes a box and resets itself. ‹n_› bottles pass. What does the counter show at the end?", n_ % b, [v, b - n_ % b, n_ % b + 1], "", r"‹v› full boxes take ‹v*b› bottles. ‹n_› − ‹v*b› = ‹ANS›.")
@c.t(6)
def bitsn(r):
    d_, m = r.choice([18, 25, 40, 50, 70, 100, 130]), r.choice([8, 16, 32]); v = math.ceil(d_ / m); return I(r"A machine has ‹d_› digital inputs. How many ‹m›-point input modules are needed?", v, [v + 1, max(1, v - 1), v + 3], "modules", r"‹d_› ÷ ‹m› = ‹d_/m›, rounded up: ‹ANS›.")
c.cases(6, "Which block fits: {}?", {"TON": "start the second motor 5 s after the first one|ignore a level signal that is shorter than 2 s", "TOF": "keep the fan on for 1 min after the lamp turns off", "TP": "open a valve for exactly 3 s at each press", "CTU": "stop the conveyor after 24 boxes", "Seal-in contact": "keep the motor on after the start button is released", "Interlock contact": "forward and reverse must never be on together"}, "Use a {k}.")

# ---------------------------------------------------------------- M7
c.module(7, "BMS, HVAC and SCADA", "BMS, HVAC & SCADA", "Open course notes on building automation; HVAC and SCADA handbooks; BACnet overview", r"""
Compute cooling load, COP, EER and the effect of fan speed
Explain on-off and PID control of a room or tank
Describe the levels of a building management system
Describe RTUs, polling, alarms and security in SCADA
""", r"""
Sensible heat in air :: Q=1.2\,q\,\Delta T
Heat carried by water :: Q=4.19\,q\,\Delta T
Ton of refrigeration :: 1\ \text{TR}=3.517\ \text{kW}=12\,000\ \text{Btu/h}
Coefficient of performance :: COP=\frac{Q_{cool}}{P_{in}}
Energy efficiency ratio :: EER=\frac{\text{Btu/h}}{\text{W}}=3.412\,COP
Fan law for flow :: \frac{q_2}{q_1}=\frac{n_2}{n_1}
Fan law for pressure :: \frac{p_2}{p_1}=\left(\frac{n_2}{n_1}\right)^2
Fan law for power :: \frac{P_2}{P_1}=\left(\frac{n_2}{n_1}\right)^3
PID controller :: u=K_p e+K_i\int e\,dt+K_d\frac{de}{dt}
Power usage effectiveness :: PUE=\frac{\text{total power of the building}}{\text{power of the IT equipment}}
Polling cycle :: T=n\left(\frac{\text{bits}}{\text{bit rate}}+t_{turn}\right)
""", r"""
A **building management system (BMS)** watches and controls the systems of a building from one place: air conditioning, lighting, power, pumps, lifts, fire and security. The goals are comfort, safety and **less energy**.

# 7.1 Levels of a BMS
!bms | Three levels of a building management system. | 580
| Level | Devices
| Management | servers, operator screens, reports
| Automation | **DDC** (direct digital controllers)
| Field | sensors, valves, dampers, fans, meters
Each signal is a **point**. There are four types:
| Point type | Example
| DI (digital input) | fan running, filter dirty
| DO (digital output) | start the pump
| AI (analog input) | room temperature
| AO (analog output) | valve at 40%
The devices talk with open protocols:
| Protocol | Where
| **BACnet** | made for buildings (ISO 16484-5); over IP or MS/TP on RS-485
| **Modbus** | meters, chillers, drives
| **KNX** | lighting, blinds, homes
| LonWorks, DALI | building networks; dimming of lamps

# 7.2 HVAC
**HVAC** = heating, ventilation and air conditioning. The **refrigeration cycle** has four steps: compressor, condenser, expansion valve, evaporator.
!hvac | Refrigeration cycle. | 480
Heat that changes the temperature of air is **sensible** heat; heat that removes water vapor is **latent** heat.
@Sensible heat in air
where: Q = watts ; q = air flow in L/s ; \Delta T = temperature change ; 1.2 = density × specific heat of air
@Heat carried by water
where: Q = kilowatts ; q = water flow in L/s
@Ton of refrigeration
@Coefficient of performance
@Energy efficiency ratio
ex: a chilled-water plant
12 L/s of water comes back at 12 °C and leaves at 7 °C. The chiller takes 50 kW.
$ Q&=4.19(12)(5)=251.4\ \mathrm{kW}=71.5\ \text{TR}
$ COP&=\frac{251.4}{50}=5.03
ans: 71.5 TR, COP 5.0

**Saving with speed.** For a fan or centrifugal pump:
@Fan law for flow
@Fan law for pressure
@Fan law for power
where: n = speed
At 80% of the speed, the power is 0.8³ = **51%**. So a variable-frequency drive (VFD) saves much more than a damper.
| Part | Job
| AHU (air handling unit) | filters, cools and moves the air
| FCU (fan coil unit) | small unit in a room
| VAV box | changes the air flow to a zone
| Cooling tower | gives the heat to the outside air
| Damper, valve | control air, control water

# 7.3 Control loops
**On-off** control switches at two limits. The gap (**dead band** or hysteresis) prevents fast switching. **PID** control changes the output smoothly.
@PID controller
where: e = set point minus measured value ; K_p,\ K_i,\ K_d = gains
| Part | Effect
| P | quick answer, but leaves an offset
| I | removes the offset, can overshoot
| D | damps, but makes noise larger
Good strategies: time schedules, occupancy sensors, night setback, free cooling with cool outside air, demand control by **CO₂** level, load shedding at peak hours.
@Power usage effectiveness
A data center with PUE 1.2 uses 20% extra for cooling and losses. The ideal is 1.

# 7.4 SCADA
**Supervisory control and data acquisition** controls plants that are far apart: power grids, water, pipelines, railways.
!scada | Main parts of a SCADA system. | 560
| Part | Job
| **MTU** (master) | asks for data, sends commands
| **RTU** | field unit with inputs and outputs, works alone if the link fails
| PLC, IED | local control; smart relay or meter
| Communication | fiber, radio, cellular, satellite
| **HMI** | screens with a drawing of the plant
| Historian | database of all values
With **polling**, the master asks each RTU in turn. With **report by exception**, an RTU speaks only when something changes, which saves the channel.
@Polling cycle
where: n = number of RTUs ; \text{bits} = question and answer ; t_{turn} = waiting time for each RTU
Common protocols: **DNP3** and IEC 60870-5-104 (power and water, with time stamps), IEC 61850 (substations), Modbus, OPC UA (between makers).
**Alarms** need a priority and an acknowledgment; too many alarms at once hide the real problem.
**Security:** separate the control network from the office network (firewall, DMZ), use strong logins, update devices, and allow no direct internet access. Older protocols have no encryption.
A **distributed control system (DCS)** is a close relative:
| DCS | SCADA
| one plant, fast closed loops | wide area, supervision
| fast local network | slow long links

tip: Key ideas
- BMS: one building. SCADA: a wide area.
- 1 TR = 3.517 kW.
- Power of a fan goes with the cube of the speed.
- Integral action removes the offset.

trap:
- Mixing kW of cooling with kW of electric power.
- Using the square for the fan power.
- Forgetting the turnaround time in polling.
- Connecting a control system directly to the internet.
""", r"""
Which protocol was made for building automation? :: BACnet :: DNP3 :: HART :: CAN :: ISO 16484-5.
What does a VAV box change? :: The air flow to a zone :: The water pressure :: The light level :: The line voltage :: Variable air volume.
Which part of the refrigeration cycle takes heat from the room? :: Evaporator :: Condenser :: Compressor :: Expansion valve :: The liquid boils there.
Which part of the refrigeration cycle gives heat to the outside? :: Condenser :: Evaporator :: Expansion valve :: Thermostat :: The gas becomes liquid.
A room temperature sensor is which type of point? :: Analog input :: Digital input :: Digital output :: Analog output :: A value that changes smoothly.
What does the integral part of a PID controller do? :: It removes the steady offset :: It predicts the error :: It filters noise :: It limits the current :: It adds the error over time.
Why does an on-off controller have a dead band? :: To avoid switching too often :: To save sensors :: To raise the accuracy :: To remove humidity :: A compressor must not start every few seconds.
What does an RTU do? :: It reads and controls field equipment at a distant place :: It draws screens :: It stores years of data :: It prints bills :: Remote terminal unit.
Which part of SCADA shows the plant to the operator? :: HMI :: RTU :: Modem :: Transducer :: Human-machine interface.
In report by exception, an RTU sends data when :: something changes :: the master sleeps :: every bit time :: never :: It saves channel time.
Which protocol is common in electric power and water SCADA? :: DNP3 :: KNX :: DALI :: I²C :: It has time stamps and events.
How does a DCS differ from SCADA? :: It controls one plant with fast local loops :: It covers whole countries :: It has no operators :: It uses only radio :: SCADA is for wide areas.
A low PUE means :: little power is lost outside the IT equipment :: the servers are idle :: much cooling is needed :: a low voltage :: The ideal is 1.
Which method of fan control saves the most energy at part load? :: Variable-frequency drive :: Closing a damper :: Longer ducts :: A bigger motor :: Power goes with the cube of the speed.
What is used to control fresh air by the number of people? :: CO₂ sensor :: Smoke detector :: Lux meter :: Flow switch :: Demand-controlled ventilation.
Between the control network and the office network there should be :: a firewall and a DMZ :: a plain cable :: a repeater :: nothing :: To keep attackers out.
Heat that removes water vapor from the air is :: latent heat :: sensible heat :: radiant heat :: waste heat :: No change of temperature.
""")
@c.t(7)
def sens(r):
    q, d_ = r.choice([200, 300, 500, 800, 1000, 1500, 2000]), r.choice([8, 10, 12, 15]); v = 1.2 * q * d_ / 1e3; return N(r"An air handler moves ‹q› L/s of air and cools it by ‹d_› °C. Find the sensible cooling.", v, [q * d_ / 1e3 * 4.19, v / 1.2, 1.2 * q / d_ / 10, v * 3.517], "kW", r"\(1.2(‹q›)(‹d_›)=\)‹ANS›.")
@c.t(7)
def chw(r):
    q, a, b, P_ = r.choice([5, 8, 10, 12, 15, 20, 30]), r.choice([12, 12, 13, 14]), r.choice([6, 7]), 0; Q = 4.19 * q * (a - b); P_ = r.choice([round(Q / x) for x in (3, 4, 5)]); k = r.choice([0, 1, 2])
    if k == 0: return N(r"A chiller cools ‹q› L/s of water from ‹a› °C to ‹b› °C. Find the cooling in kilowatts.", Q, [Q / 3.517, q * (a - b), 4.19 * q * a, 1.2 * q * (a - b)], "kW", r"\(4.19(‹q›)(‹a›-‹b›)=\)‹ANS›.")
    if k == 1: return N(r"A chiller cools ‹q› L/s of water from ‹a› °C to ‹b› °C. Find its load in tons of refrigeration.", Q / 3.517, [Q, Q * 3.517, Q / 12, q * (a - b) / 3.517 / 2], "TR", r"\(Q=4.19(‹q›)(‹a-b›)=‹Q›\) kW. \(\frac{‹Q›}{3.517}=\)‹ANS›.")
    return N(r"A chiller cools ‹q› L/s of water from ‹a› °C to ‹b› °C and takes ‹P_› kW. Find its COP.", Q / P_, [P_ / Q, Q / P_ * 3.412, Q / P_ / 3.517, Q / P_ + 1], "", r"\(Q=4.19(‹q›)(‹a-b›)=‹Q›\) kW. \(\frac{‹Q›}{‹P_›}=\)‹ANS›.")
@c.t(7)
def eer(r):
    B, W = r.choice([(9000, 800), (12000, 1000), (12000, 1100), (18000, 1600), (24000, 2100), (9000, 750), (18000, 1500)]); k = r.random() < .5; return N(r"An air conditioner gives ‹f'{B:,}'› Btu/h and takes ‹f'{W:,}'› W. Find its EER.", B / W, [B / W / 3.412, B / W * 3.412, B / W / 2, B / W * 1.5], "", r"\(\frac{‹B›}{‹W›}=\)‹ANS›.") if k else N(r"An air conditioner gives ‹f'{B:,}'› Btu/h and takes ‹f'{W:,}'› W. Find its COP.", B / W / 3.412, [B / W, W / B * 10, B / W / 2, B / W / 3.412 * 2], "", r"\(EER=\frac{‹B›}{‹W›}=‹B/W›\). \(\frac{‹B/W›}{3.412}=\)‹ANS›.")
@c.t(7)
def fanl(r):
    P_, s = r.choice([5.5, 7.5, 11, 15, 22, 30, 37]), r.choice([.5, .6, .7, .75, .8, .9]); k = r.random() < .7; v = P_ * s ** 3; h = r.choice([2000, 3000, 4000]); return N(r"A fan takes \(‹P_›\) kW at full speed. Find its power at ‹int(s*100+.5)›% of the speed.", v, [P_ * s, P_ * s * s, P_ * (1 - s), P_ * s ** 4], "kW", r"\(‹P_›(‹s›)^3=\)‹ANS›.") if k else N(r"A fan takes \(‹P_›\) kW at full speed. A drive lowers the speed to ‹int(s*100+.5)›% for ‹h› hours a year. Find the energy that is saved.", (P_ - v) * h / 1e3, [P_ * (1 - s) * h / 1e3, v * h / 1e3 if abs(2 * v - P_) > .1 * P_ else P_ * h / 1e3, P_ * h / 1e3 * 1.1, P_ * (1 - s * s) * h / 1e3], "MWh", r"\(‹P_›(‹s›)^3=‹v›\) kW. \((‹P_›-‹v›)(‹h›)=\)‹ANS›.")
@c.t(7)
def pueq(r):
    I_, x = r.choice([100, 200, 400, 500, 800]), r.choice([1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2.2]); T = I_ * x; k = r.random() < .5; return N(r"A data center takes \(‹T›\) kW in total, and its IT equipment takes ‹I_› kW. Find the PUE.", x, [1 / x, x - 1, x + 1, 2 * x], "", r"\(\frac{‹T›}{‹I_›}=\)‹ANS›.") if k else N(r"A data center has ‹I_› kW of IT equipment and a PUE of ‹x›. How much power goes to cooling and losses?", I_ * (x - 1), [T, I_ / x, I_, I_ * (x - 1) / x], "kW", r"Total: \(‹I_›(‹x›)=‹T›\) kW. \(‹T›-‹I_›=\)‹ANS›.")
@c.t(7)
def pollq(r):
    n_, b, R, t = r.choice([10, 20, 30, 50, 80, 100]), r.choice([800, 1200, 2000, 2400]), r.choice([1200, 2400, 9600, 19200]), r.choice([50, 100, 200, 250]); v = n_ * (b / R + t / 1e3); return N(r"A SCADA master polls ‹n_› RTUs over a ‹R› bps radio link. Each question and answer has ‹b› bits, and the turnaround is ‹t› ms. Find the time for one full cycle.", v, [n_ * b / R, n_ * t / 1e3, v / n_, n_ * b / R + t / 1e3], "s", r"\(‹n_›\left(\frac{‹b›}{‹R›}+‹t/1e3›\right)=\)‹ANS›.")
@c.t(7)
def pout(r):
    s, m, K, b = r.choice([(24, 26, 10, 50), (24, 27, 8, 40), (22, 25, 12, 50), (24, 25.5, 20, 30), (23, 24, 15, 50), (24, 28, 10, 40)]); v = b + K * (m - s); return N(r"A proportional controller for cooling has a gain of ‹K›% per °C and a bias of ‹b›%. The set point is ‹s› °C and the room is at \(‹m›\) °C. Find the valve opening.", v, [K * (m - s), b - K * (m - s), b + K, b + K * (m - s) / 2], r"\%", r"The error for cooling is \(‹m›-‹s›=‹m-s›\) °C. \(‹b›+‹K›(‹m-s›)=\)‹ANS›.")
@c.t(7)
def pids(r):
    kp, ki, e, t = r.choice([2, 4, 5, 8]), r.choice([.1, .2, .5, 1]), r.choice([1, 2, 3, 5]), r.choice([5, 10, 20]); v = kp * e + ki * e * t; return N(r"A PI controller has \(K_p=‹kp›\) and \(K_i=‹ki›\) per second. The error stays at ‹e› for ‹t› s, starting from zero. Find the output.", v, [kp * e, ki * e * t, kp * e + ki * t if e > 1 else v * 2, (kp + ki) * e], "", r"\(‹kp›(‹e›)+‹ki›(‹e›)(‹t›)=\)‹ANS›.")
@c.t(7)
def ptsq(r):
    n_, a, b, c_, d_ = r.choice([5, 8, 10, 12, 20]), r.randint(2, 5), r.randint(1, 3), r.randint(2, 6), r.randint(1, 3); v = n_ * (a + b + c_ + d_); s = r.choice([15, 20, 25]); k = r.random() < .5; w = math.ceil(v * (1 + s / 100)); return I(r"Each of ‹n_› air handlers needs ‹a› DI, ‹b› DO, ‹c_› AI and ‹d_› AO points. How many points are needed with ‹s›% spare?", w, [v, round(v * (1 - s / 100)), a + b + c_ + d_], "points", r"‹n_› × ‹a+b+c_+d_› = ‹v›. With the spare points: ‹v› × ‹1+s/100› = ‹v*(1+s/100)›, so ‹ANS›.")
c.cases(7, "What is this part: {}?", {"RTU": "a field unit of a SCADA system in a distant pump station", "Historian": "the database that keeps the values of many years", "HMI": "screens with a drawing of the plant", "DDC": "a digital controller for one air handling unit", "VFD": "it changes the speed of a pump motor", "AHU": "it filters, cools and moves the air for a floor"}, "It is the {k}.")

# ---------------------------------------------------------------- M8
c.module(8, "Security, AV, lighting, fire and life safety", "Safety & AV systems", "NFPA 72 practice for fire alarm; open course notes on CCTV, sound and lighting design", r"""
Plan cameras: lens, pixel density, bandwidth and storage
Explain access control and intrusion alarms
Design simple sound and lighting systems
Place detectors, choose circuits and size batteries for fire alarm
""", r"""
Width of the scene :: W=\frac{w\,D}{f}
Pixel density :: PPM=\frac{\text{horizontal pixels}}{W}
Video storage :: S=\frac{R\,t\,n}{8}
Voltage drop in a two-wire cable :: V_d=\frac{2\,\rho\,L\,I}{A}
Sound level at a distance :: L=S+10\log_{10}P-20\log_{10}d
Load on a constant-voltage line :: Z=\frac{V^2}{P_{total}}
Number of lamps, lumen method :: N=\frac{E\,A}{\Phi\cdot UF\cdot MF}
Detector count :: n=\left\lceil\frac{L}{s}\right\rceil\left\lceil\frac{W}{s}\right\rceil
Fire alarm battery :: C=1.2\,(24\,I_{standby}+t_{alarm}I_{alarm})
""", r"""
These systems use the same ideas: sensors, a control panel, and outputs that warn or act.

# 8.1 Video surveillance (CCTV)
@Width of the scene
where: w = width of the image sensor ; D = distance ; f = focal length
A longer focal length shows a **smaller** area with more detail.
@Pixel density
| Purpose | Usual need
| Detect a person | 25 px/m
| Observe | 62 px/m
| Recognize | 125 px/m
| Identify | 250 px/m
@Video storage
where: R = bit rate of one camera (bits per second) ; t = seconds of recording ; n = number of cameras ; S = bytes
ex: storage for 30 days
8 cameras, 4 Mbps each, 24 hours a day.
$ S&=\frac{(4\times10^6)(30\times86\,400)(8)}{8}
$ &=1.037\times10^{13}\ \text{bytes}
ans: about 10.4 TB
**H.265** needs about half of the bit rate of H.264. **IP cameras** get data and power on one cable with **PoE**: 802.3af gives 15.4 W, 802.3at 30 W, 802.3bt up to 90 W at the switch. Recorders: DVR for analog cameras, NVR for IP cameras.
@Voltage drop in a two-wire cable
where: \rho = 0.0172 Ω·mm²/m for copper at 20 °C ; L = length one way (m) ; A = area of the wire (mm²)

# 8.2 Access control and intrusion
A reader checks a person; the controller decides; an electric lock opens the door.
| Factor | Examples
| Something you **have** | card, phone
| Something you **know** | PIN, password
| Something you **are** | fingerprint, face, iris
Two different factors together are much safer (**two-factor**). For biometrics, **FAR** is the rate of wrong people accepted and **FRR** the rate of right people rejected.
- **Magnetic lock:** holds with power, opens when power fails (**fail-safe**), so people can get out.
- **Fail-secure** strike: stays locked without power; there must still be a free way out from inside.
| Intrusion sensor | Finds
| Magnetic contact | an open door
| **PIR** | warm bodies that move across its zones
| Microwave | movement by the Doppler effect, also through thin walls
| Glass-break | the sound of breaking glass
| Dual technology | PIR and microwave must agree: fewer false alarms

# 8.3 Sound systems
@Sound level at a distance
where: S = sensitivity in dB at 1 W and 1 m ; P = power (W) ; d = distance (m)
Twice the power gives +3 dB; twice the distance gives −6 dB outdoors.
**Constant-voltage lines** (70 V or 100 V) feed many ceiling speakers in parallel. Each speaker has a transformer with power taps. High voltage means low current and thin wires. The **sum of the taps** must stay below the power of the amplifier (keep 20% free).
@Load on a constant-voltage line
**Feedback** (howling) comes when a loudspeaker is heard by the microphone: move them apart, use a directional microphone, or cut the frequency.

# 8.4 Lighting
@Number of lamps, lumen method
where: E = wanted illuminance (lux) ; A = floor area (m²) ; \Phi = lumens of one luminaire ; UF = utilization factor ; MF = maintenance factor
| Place | Usual level
| Corridor | 100 lux
| Office, classroom | 300 to 500 lux
| Drawing, inspection | 750 lux or more
ex: a classroom
9 m × 7 m, 400 lux, luminaires of 4000 lm, UF 0.6, MF 0.8.
$ N&=\frac{400(63)}{4000(0.6)(0.8)}=13.1
ans: 14 luminaires; 15 in 3 rows of 5 looks even
**Control:** 0–10 V, **DALI** (64 addresses on one line), DMX512 for stages (512 channels), occupancy and daylight sensors.

# 8.5 Fire detection and alarm
!fire | A fire alarm system. | 580
| Detector | Good for | Bad for
| Ionization smoke | flaming fires, small particles | dust, steam
| **Photoelectric smoke** | smoldering fires | steam
| Heat, fixed temperature | kitchens, garages | slow
| Rate-of-rise heat | fast fires | near ovens
| Flame (UV/IR) | fuel stores | blocked view
| Beam | high, wide halls | moving objects
**Spot smoke detectors** on a smooth ceiling are placed about **9.1 m (30 ft)** apart, and at most half of this from a wall.
@Detector count
where: L,\ W = sides of the room ; s = spacing ; \lceil\ \rceil = round up
**Conventional** panels know only the zone; an **end-of-line resistor** lets the panel see a broken wire. **Addressable** panels know each device. **Class A** wiring returns to the panel, so one break does not stop it; **Class B** ends at the last device.
**Audible signals** should be about 15 dB above the usual noise. **Strobes** warn people who can't hear.
@Fire alarm battery
where: 24 = hours of standby ; t_{alarm} = hours of alarm: 5 min = 0.0833 h (15 min for voice systems) ; 1.2 = margin for aging
ex: battery of a panel
Standby 0.5 A, alarm 3 A.
$ C&=1.2(24(0.5)+0.0833(3))=14.7\ \mathrm{Ah}
ans: choose 18 Ah
In an alarm, the panel also starts smoke fans, brings lifts to the exit floor, unlocks doors and calls the fire station (**cause and effect** table).
| Fire class (US and Philippine use) | Burns | Use
| A | wood, paper | water, foam
| B | liquids | foam, CO₂, dry chemical
| C | live electric equipment | CO₂, clean agent
| D | metals | special powder
| K | cooking oil | wet chemical
Rules for a real building come from the **Fire Code of the Philippines** (RA 9514), the Philippine Electronics Code and the local fire office. Always check the current text.

tip: Key ideas
- Longer lens: smaller scene, more pixels per metre.
- Storage = bit rate × time × cameras ÷ 8.
- −6 dB for each doubling of distance.
- Fire battery: 24 h standby + 5 min alarm + 20%.
- People must always be able to get out.

trap:
- Bits and bytes mixed up in storage.
- Forgetting the return wire in the voltage drop.
- Smoke detectors in kitchens and bathrooms.
- Water on electric or oil fires.
""", r"""
Which camera lens shows the smallest area with the most detail? :: Longest focal length :: Shortest focal length :: Fisheye :: Lens with the smallest diameter :: W = wD/f.
Which technology gives a camera data and power on one cable? :: PoE :: HDMI :: RS-232 :: DALI :: Power over Ethernet.
What happens to a fail-safe lock when the power fails? :: It opens :: It stays locked :: It sounds an alarm only :: It burns :: So people can get out.
A PIN is which kind of factor? :: Something you know :: Something you have :: Something you are :: Somewhere you are :: Knowledge factor.
The rate at which a biometric reader accepts wrong people is the :: FAR :: FRR :: EER of an air conditioner :: SNR :: False acceptance rate.
A PIR sensor reacts to :: moving warm bodies :: sound :: magnetic fields :: smoke :: Infrared from the body.
Doubling the power of a loudspeaker raises the sound level by :: 3 dB :: 6 dB :: 10 dB :: 2 dB :: 10 log 2.
Doubling the distance from a small loudspeaker outdoors changes the level by :: −6 dB :: −3 dB :: −10 dB :: 0 dB :: 20 log 2.
Why are 70 V lines used for many ceiling speakers? :: Low current and thin wires :: Better microphones :: No transformers are needed :: They need no amplifier :: Each speaker has a tap.
Which detector is best for a smoldering fire? :: Photoelectric smoke detector :: Fixed-temperature heat detector :: Flame detector :: Gas flow switch :: Large smoke particles scatter light.
Which detector fits a kitchen? :: Heat detector :: Ionization smoke detector :: Photoelectric smoke detector :: Beam detector :: Smoke detectors would give false alarms.
What is the purpose of an end-of-line resistor? :: The panel can see a broken wire :: It limits the sirens :: It heats the detector :: It saves the battery :: A small current always flows.
In an addressable fire alarm system, the panel knows :: which device is in alarm :: only the floor :: only that there is a fire :: the cause of the fire :: Each device has an address.
Which wiring still works after one break? :: Class A :: Class B :: Any two-wire branch :: Single-ended :: It returns to the panel.
Which extinguisher is right for live electric equipment? :: CO₂ :: Water :: Foam :: Wet chemical only :: It does not conduct.
Which law is the Fire Code of the Philippines? :: RA 9514 :: RA 9292 :: RA 10173 :: RA 7925 :: Of 2008.
Which lighting control has 64 addresses on one line? :: DALI :: DMX512 :: 0–10 V :: BACnet :: Digital addressable lighting interface.
What does H.265 give, compared with H.264? :: About half of the bit rate for the same quality :: Twice the storage :: No compression :: Sound only :: Less storage.
""")
@c.t(8)
def scene(r):
    w, f, D = r.choice([4.8, 5.4, 6.4]), r.choice([2.8, 4, 6, 8, 12, 25, 50]), r.choice([5, 8, 10, 15, 20, 30]); W = w * D / f; px = r.choice([1920, 2560, 3840]); k = r.random() < .5; return N(r"A camera has an image sensor that is \(‹w›\) mm wide and a \(‹f›\) mm lens. How wide is the scene at ‹D› m?", W, [f * D / w, w * D / f / 2, D * f / w / 2, W * 2], "m", r"\(\frac{‹w›(‹D›)}{‹f›}=\)‹ANS›.") if k else N(r"A camera with ‹px› horizontal pixels has a \(‹w›\) mm wide sensor and a \(‹f›\) mm lens. Find the pixel density at ‹D› m.", px / W, [px * W / 100, px / D, px / W / 2, px / W * 2], "px/m", r"\(W=\frac{‹w›(‹D›)}{‹f›}=‹W›\) m. \(\frac{‹px›}{‹W›}=\)‹ANS›.")
@c.t(8)
def stor(r):
    R, n_, d_, h = r.choice([2, 3, 4, 6, 8]), r.choice([4, 8, 12, 16, 32]), r.choice([7, 14, 15, 30, 60]), r.choice([24, 24, 12, 8]); v = R * 1e6 * n_ * d_ * h * 3600 / 8 / 1e12; return N(r"‹n_› cameras record ‹h› hours a day at ‹R› Mbps each. How much storage is needed for ‹d_› days?", v, [v * 8, v / n_ * 2, v / 2, v * 24 / h if h != 24 else v / 8], "TB", r"\(\frac{(‹R›\times10^6)(‹h*3600›)(‹d_›)(‹n_›)}{8}=\)‹ANS›.")
@c.t(8)
def vdp(r):
    L, I_, A, V = r.choice([20, 30, 50, 80, 100]), r.choice([.3, .5, 1, 1.5]), r.choice([.5, .75, 1, 1.5, 2.5]), r.choice([12, 24]); v = 2 * .0172 * L * I_ / A
    if v > V * .5: return vdp(r)
    k = r.random() < .5; return N(r"A camera takes \(‹I_›\) A through ‹L› m of two-wire copper cable of \(‹A›\) mm² (\(\rho=0.0172\ \mathrm{\Omega\cdot mm^2/m}\)). Find the voltage drop.", v, [v / 2, v * A if A != 1 else v * 3, v * 2, v / I_ if I_ != 1 else v / 3], "V", r"\(\frac{2(0.0172)(‹L›)(‹I_›)}{‹A›}=\)‹ANS›.") if k else N(r"A ‹V› V supply feeds a device that takes \(‹I_›\) A through ‹L› m of two-wire copper cable of \(‹A›\) mm² (\(\rho=0.0172\ \mathrm{\Omega\cdot mm^2/m}\)). Find the voltage at the device.", V - v, [v, V + v, V / 2, V - 6 * v if V - 6 * v > 1 else V * 1.4], "V", r"\(V_d=\frac{2(0.0172)(‹L›)(‹I_›)}{‹A›}=‹v›\) V. \(‹V›-‹v›=\)‹ANS›.")
@c.t(8)
def splq(r):
    S, P_, d_ = r.choice([86, 88, 90, 92, 95, 98]), r.choice([1, 5, 6, 10, 20, 50, 100]), r.choice([2, 3, 4, 5, 8, 10, 16, 20]); a, b = 10 * math.log10(P_), 20 * math.log10(d_); return N(r"A loudspeaker has a sensitivity of ‹S› dB (1 W, 1 m). Find the sound level at ‹d_› m outdoors with ‹P_› W.", S + a - b, [S + a + b, S - 2 * b if S - 2 * b > 0 else S, S + 2 * a - b if P_ > 1 else S - b / 4, S * .5], "dB", r"\(‹S›+10\log‹P_›-20\log‹d_›=\)‹ANS›.")
@c.t(8)
def cvl(r):
    V, n_, P_ = r.choice([70.7, 100]), r.choice([10, 12, 16, 20, 24, 30]), r.choice([3, 5, 6, 10]); T = n_ * P_; k = r.random() < .5; return N(r"‹n_› ceiling speakers with ‹P_› W taps are on a ‹V› V line. Find the impedance of the line.", V * V / T, [V * V / P_, V / T * 10, V * V / T / 2, V * V * n_ / P_ / 10], r"\Omega", r"Total: \(‹n_›(‹P_›)=‹T›\) W. \(\frac{‹V›^2}{‹T›}=\)‹ANS›.") if k else N(r"‹n_› ceiling speakers with ‹P_› W taps are on a ‹V› V line. Find the amplifier power if 20% must stay free.", T / .8, [T * 1.0, T * .8, T / .8 * 2, T / .8 / 2], "W", r"\(\frac{‹n_›(‹P_›)}{0.8}=\)‹ANS›.")
@c.t(8)
def lum(r):
    a, b, E, F_, u, m = r.choice([6, 8, 9, 10, 12, 15, 20]), r.choice([5, 6, 7, 8, 10]), r.choice([100, 200, 300, 400, 500]), r.choice([3000, 3200, 4000, 5000]), r.choice([.5, .6, .65]), r.choice([.7, .8]); x = E * a * b / (F_ * u * m); v = math.ceil(x - 1e-9); q = lambda y: math.ceil(y - 1e-9); return I(r"A room of ‹a› m × ‹b› m needs ‹E› lux. Each luminaire gives ‹F_› lm, UF = ‹u› and MF = ‹m›. How many luminaires are needed?", v, [q(x * u * m), q(x * u), v + 3], "", r"\(\frac{‹E›(‹a*b›)}{‹F_›(‹u›)(‹m›)}=‹x›\), rounded up: ‹ANS›.")
@c.t(8)
def detc(r):
    L, W = r.choice([15, 18, 20, 25, 30, 36, 40, 50]), r.choice([8, 10, 12, 15, 20, 25]); s = 9.1; a, b = math.ceil(L / s), math.ceil(W / s); return I(r"How many spot smoke detectors does a hall of ‹L› m × ‹W› m with a smooth ceiling need at a spacing of 9.1 m?", a * b, [(a + 1) * (b + 1), max(1, a * b - b), max(1, a - 1) * b + a, a * b + 1], "", r"‹L› ÷ 9.1 → ‹a› and ‹W› ÷ 9.1 → ‹b›, both rounded up. ‹a› × ‹b› = ‹ANS›.")
@c.t(8)
def bat(r):
    s, a, m = r.choice([.2, .3, .5, .8, 1, 1.2]), r.choice([1.5, 2, 3, 4, 5]), r.choice([5, 5, 15]); v = 1.2 * (24 * s + a * m / 60); return N(r"A fire alarm panel takes \(‹s›\) A in standby and \(‹a›\) A in alarm. It must work for 24 h in standby and then ‹m› min in alarm, with a 20% margin. Find the battery capacity.", v, [24 * s * 2.2, 1.2 * (24 * s + a * m), 24 * s * .8, 1.2 * (24 * s + a)], "Ah", r"\(1.2\left(24(‹s›)+\frac{‹m›}{60}(‹a›)\right)=\)‹ANS›.")
@c.t(8)
def eolq(r):
    V, R, w = r.choice([24, 24, 12]), r.choice([2.2, 3.3, 4.7, 5.6, 10]), r.choice([0, 1, 2]); v = V / R; st = ["normal", "open wire (trouble)", "alarm or short circuit"]; i = [v, 0, r.choice([20, 30, 40])][w]; return Mc(r"A conventional zone has ‹V› V and an end-of-line resistor of \(‹R›\ \mathrm{k\Omega}\). The panel measures \(‹i›\) mA. What is the state of the zone?", [st[w], *[x for x in st if x != st[w]], "low battery"], r"Normal current: \(\frac{‹V›}{‹R›\times10^3}=‹v›\) mA. No current means an open wire; a much larger current means an alarm (or a short circuit).")
c.cases(8, "Which device fits best: {}?", {"Heat detector": "a hotel kitchen", "Photoelectric smoke detector": "a bedroom, where a mattress may smolder", "Beam smoke detector": "a warehouse with a ceiling 12 m high", "Flame detector": "an outdoor fuel loading station", "Dual-technology motion sensor": "an intrusion alarm that must give few false alarms", "Magnetic contact": "to know if a door is open"}, "The best fit is the {k}.")
c.cases(8, "Which fire class is this: {}?", {"Class A": "burning paper and wood|a burning mattress", "Class B": "burning gasoline|a burning paint thinner", "Class C": "a burning switchboard under voltage|a server that burns while it is powered", "Class D": "burning magnesium", "Class K": "burning cooking oil in a restaurant"}, "It is {k}.")

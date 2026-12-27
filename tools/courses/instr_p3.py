from instr_core import *

c.module(7, "SCADA and DCS", "SCADA and DCS", "Open notes on SCADA; ISA-18.2 and ISA-101 overviews", r"""
Draw the levels of an automation system
Choose between a PLC with SCADA and a DCS
Design good alarms and good screens
Compute data size, polling time and availability
""", r"""
Polling time :: t_{poll}=\sum\left(t_{request}+t_{turn}+t_{response}\right)
Data in the historian :: \text{size}=n_{tags}\times\frac{t_{total}}{t_{sample}}\times\text{bytes}
Availability :: A=\frac{MTBF}{MTBF+MTTR}
Availability of a chain :: A=A_1A_2A_3
Two parts in parallel :: A=1-(1-A_1)(1-A_2)
Downtime for one year :: t_{down}=(1-A)\times8760\ \mathrm h
Alarm with dead band :: T:The high alarm comes at the limit and goes at the limit minus the dead band.
Exception report :: T:A value is stored only when it changes by more than the dead band.
""", r"""
# 7.1 The levels
!pyramid | The automation pyramid. | 480
| Level | What | Speed
| 0 | sensors, valves, motors | µs to ms
| 1 | PLC, controller, RTU | ms
| 2 | HMI, SCADA | s
| 3 | MES: production, quality | min to hours
| 4 | ERP: orders, money | days
These names appear on every project:
| Name | Meaning
| **HMI** | screen for one machine
| **SCADA** | supervises many controllers, often far away
| **RTU** | small, strong controller for far places, low power
| **DCS** | one system with controllers, screens and database for a whole plant
| **Historian** | database for time and value

# 7.2 PLC with SCADA, or DCS?
| Question | PLC and SCADA | DCS
| Typical plant | machines, water, power lines | refinery, chemistry, power plant
| Signals | mostly digital, fast | many analog loops
| Database | tags made two times (PLC and SCADA) | one database
| Redundancy | extra | built in
| Price for a small system | low | high

# 7.3 Alarms
An alarm must need an **action** of the operator. If there is nothing to do, it is a message, not an alarm.
@Alarm with dead band
Without a dead band, a noisy signal at the limit gives hundreds of alarms (**chattering**). Two tools help: the dead band and an **on-delay**.
| Priority | Share of all alarms | Example
| High | about 5% | reactor pressure high high
| Medium | about 15% | tank level high
| Low | about 80% | filter dirty
**LL, L, H, HH**: the outer limits usually also trip the plant. An operator can handle about **one alarm in 10 minutes**. More than 10 in 10 minutes is a **flood**.

# 7.4 Good screens
- Grey background. Strong colors only for abnormal states.
- Show a value with its limits and its trend, not only a number.
- Four levels: overview, unit, detail, diagnosis.
- A command needs a feedback: "open" is shown only when the limit switch says it.

# 7.5 Data
@Polling time
The master asks one station after the other. With 50 stations, one value can be many seconds old. Every value needs a **time stamp** and a **quality** (good, bad, uncertain).
@Data in the historian
ex: 500 tags each second, 16 bytes, one day
$ \text{size}&=500(86400)(16)=691\ \mathrm{MB}
ans: 0.69 GB a day
@Exception report

# 7.6 Availability
@Availability
where: MTBF = mean time between failures ; MTTR = mean time to repair
@Availability of a chain
@Two parts in parallel
@Downtime for one year
ex: two servers with 99% each
$ A&=1-(0.01)(0.01)=0.9999
ans: 53 minutes down in a year, in place of 88 hours

# 7.7 Security
A SCADA network must not hang on the office network. Use zones, a firewall and a **DMZ**. Change default passwords, make backups of the PLC programs, and give remote access only through a VPN with a second factor.

tip: Do it like this
- For each alarm, write: cause, action, time.
- The PLC must hold the plant safe when SCADA is off.
- Test the backup by restoring it.

trap:
- Control loops that run in the SCADA computer.
- Alarms for normal events.
- A value without quality: the last good number looks alive.
""", r"""
Where must the interlock of a pump be? :: In the PLC :: In the SCADA screen :: In the historian :: In the office computer :: It must work without SCADA.
The SCADA server stops. What must happen in the plant? :: The PLCs go on working safely :: All motors stop :: All valves open :: The PLCs lose their program :: Local control.
Which system do you choose for a refinery with 800 analog loops? :: DCS :: One small PLC :: An HMI only :: A data logger :: One database, redundancy.
Which system do you choose for 60 water pumping stations in a province? :: SCADA with RTUs :: DCS with one controller :: One HMI :: MES :: Far places, few signals.
An alarm comes 300 times in one hour, because the level swings around the limit. What do you do? :: Add a dead band or a delay :: Delete the sensor :: Make the horn louder :: Raise the priority :: Chattering.
Which one is a good alarm? :: "Cooling water flow low: start pump B" :: "Pump started" :: "Shift changed" :: "Value updated" :: It needs an action.
How many alarms can one operator handle well? :: About one in 10 minutes :: 10 each minute :: 100 each minute :: One each second :: ISA-18.2 guide value.
After a power dip, 150 alarms come in one minute. What is it? :: An alarm flood :: A chattering alarm :: A stale alarm :: A good test :: Use grouping and suppression.
How should a normal running pump look on a modern screen? :: Grey, calm :: Bright red, blinking :: Rainbow :: Not at all :: Color only for abnormal states.
The screen shows the valve "open", but it did not move. What is missing? :: Feedback from the limit switch :: A larger icon :: More color :: A faster server :: Command is not state.
A tank level shows exactly 54.2% for six hours. What do you suspect? :: The communication or the sensor is dead :: A perfect controller :: A leak :: A full tank :: Look at quality and time stamp.
What does the historian store? :: Values with time and quality :: Ladder programs :: Operator passwords :: Only alarms :: Time series.
What does a dead band in the historian save? :: Storage space :: Electric power :: Alarm priority :: Scan time of the sensor :: Small changes are not stored.
What is an RTU? :: A rugged controller for far sites :: A screen :: A database :: A valve :: Remote terminal unit.
Which level of the pyramid plans the production orders? :: Level 4 (ERP) :: Level 0 :: Level 1 :: Level 2 :: Business.
What does OPC UA do? :: Lets systems of different makers exchange data :: Tunes PID loops :: Switches motors :: Prints labels :: A standard interface.
Two servers run, and one takes over when the other fails. What is this? :: Redundancy (hot standby) :: Polling :: A flood :: A firewall :: Higher availability.
Where do you put a data server that the office and the plant must both reach? :: In a DMZ between two firewalls :: In the control network :: On the internet :: In the PLC :: No direct path.
A supplier wants remote access to a PLC. What is the right way? :: VPN with a second factor, opened only when needed :: Port forwarding to the PLC :: A shared password by email :: A modem that is always on :: Controlled access.
How do you know that a backup is good? :: You restore it on a test system :: The file is large :: The date is new :: The program says "OK" :: Test the restore.
What is MTTR? :: Mean time to repair :: Mean time to restart the shift :: Maximum time to report :: Mean tag to read :: Repair time.
Which change raises the availability most when MTBF stays the same? :: A shorter repair time (spare parts on site) :: A new screen design :: More alarms :: A longer polling time :: MTTR.
Why should an operator confirm (acknowledge) an alarm? :: The system knows that somebody has seen it :: It repairs the fault :: It deletes the history :: It resets the PLC :: Seen, not solved.
""")
@c.t(7)
def avl(r): F_, R = r.choice([500, 1000, 2000, 4000, 8000, 10000]), r.choice([2, 4, 8, 12, 24, 48]); A = F_ / (F_ + R); k = r.random() < .5; return N(r"A server has MTBF = ‹cm(F_)› h and MTTR = ‹R› h. Find its availability.", A * 100, [R / (F_ + R) * 100, (1 - R / F_ * 10) * 100 if R / F_ < .1 else 50, 100 * F_ / (F_ + 20 * R), 90], r"\%", r"\(\frac{‹F_›}{‹F_›+‹R›}\times100\). The answer is ‹ANS›.") if k and A < .97 else N(r"A server has MTBF = ‹cm(F_)› h and MTTR = ‹R› h. How many hours is it down in one year (8760 h)?", (1 - A) * 8760, [A * 8760, R, 8760 / R, (1 - A) * 365], "h", r"\[A=\frac{‹F_›}{‹F_›+‹R›}=‹sig(A,6)›\] \((1-‹sig(A,6)›)(8760)\) h. The answer is ‹ANS›.")
@c.t(7)
def ser(r): L_ = r.sample([.9, .95, .98, .99, .995, .97], r.choice([2, 3])); s = ", ".join(f"{x * 100:g}%" for x in L_[:-1]) + f" and {L_[-1] * 100:g}%"; v = math.prod(L_) * 100; e = "".join(f"({x})" for x in L_); return N(r"A signal passes parts with the availabilities ‹s›, one after the other. Find the total availability.", v, [min(L_) * 100, sum(L_) / len(L_) * 100, (1 - math.prod(1 - x for x in L_)) * 100, v - 10, v - 5], r"\%", r"\(‹e›\times100\). The answer is ‹ANS›.", 4)
@c.t(7)
def parl(r): a = r.choice([.9, .95, .98, .99, .85, .8]); k = r.choice([2, 2, 3]); u = (1 - a) ** k; return N(r"‹'Two' if k == 2 else 'Three'› equal controllers work in parallel. Each one has an availability of ‹round(a*100)›%, and one is enough. How many hours is the system down in one year (8760 h)?", u * 8760, [(1 - a) * 8760, (1 - a) / k * 8760, (1 - a ** k) * 8760, u * 365], "h", r"\((1-‹a›)^{‹k›}(8760)\) h. The answer is ‹ANS›.")
@c.t(7)
def his(r): n_, ts, b, d_ = r.choice([200, 500, 1000, 2000, 5000]), r.choice([1, 2, 5, 10]), r.choice([8, 12, 16]), r.choice([1, 7, 30]); v = n_ * 86400 * d_ / ts * b / 1e9; return N(r"A historian stores ‹cm(n_)› tags every ‹ts› s, with ‹b› bytes for each value. Find the data size for ‹d_› ‹'day' if d_ == 1 else 'days'›.", v, [v * ts if ts > 1 else v * 8, v / 24, v / b, v * 8], "GB", r"\(\frac{‹n_›(‹86400*d_›)(‹b›)}{‹ts›}=‹v*1e9›\) bytes. The answer is ‹ANS›.")
@c.t(7)
def poll(r): n_, a, b, d_ = r.choice([10, 20, 30, 50, 60]), r.choice([8, 10, 20]), r.choice([20, 50, 100]), r.choice([30, 40, 60, 100]); v = n_ * (a + b + d_) / 1000; return N(r"A master polls ‹n_› stations, one after the other. For each station, the request needs ‹a› ms, the station waits ‹b› ms, and the answer needs ‹d_› ms. How old can a value get?", v, [n_ * (a + d_) / 1000, (a + b + d_) / 1000 * 10, n_ * d_ / 1000, v * 2], "s", r"\(‹n_›(‹a›+‹b›+‹d_›)\) ms. The answer is ‹ANS›.")
@c.t(7)
def dbd(r):
    H, d_ = r.choice([80, 85, 90]), r.choice([2, 3, 5]); S_ = [H - 4, H + 1, H - 1, H + .5, H - d_ - 1, H + 2]; r.shuffle(S_); a, n_, n0, old = 0, 0, 0, 0
    for x in S_:
        if not a and x >= H: a = 1; n_ += 1
        elif a and x < H - d_: a = 0
        if x >= H and not old: n0 += 1
        old = x >= H
    t = ", ".join(f"{x:g}" for x in S_); return I(r"A high alarm has the limit ‹H›% and a dead band of ‹d_›%. The values are ‹t›. How many times does the alarm come?", n_, [n0, sum(x >= H for x in S_), n_ + 1, n_ + 2, 0], "", r"The alarm comes at ‹H›% and goes only below ‹H-d_›%. Go through the list. The answer is ‹ANS›.")
c.cases(7, "Which system or part is this: {}?", {"HMI": "a touch screen on one packing machine", "SCADA": "a control room that supervises 40 water wells over radio", "DCS": "one system with redundant controllers and one database for a chemical plant", "Historian": "you want the temperature of last March, second by second", "MES": "software that follows each batch, its quality and its operator", "RTU": "a solar-powered controller at a pipeline valve"}, "This is: {k}.")
c.cases(7, "What do you improve: {}?", {"Add a dead band": "one alarm comes and goes 20 times in a minute", "Remove the alarm": "the message 'Pump 3 is running' makes a horn sound", "Add a feedback signal": "the screen says 'valve open' as soon as the button is clicked", "Move the logic to the PLC": "an interlock stops working when the SCADA computer restarts", "Show the data quality": "a dead sensor shows its last value as if it were new"}, "Best step: {k}.")

c.module(8, "Industrial networks and safety", "Networks and safety", "Modbus specification; overviews of IEC 61508, IEC 61511 and ISO 13849", r"""
Read and build a Modbus frame
Choose a fieldbus and wire RS-485
Find the needed safety level and check it
Plan emergency stop, guards and lockout
""", r"""
Time of one character :: t_{char}=\frac{\text{bits for each character}}{\text{baud rate}}
Modbus RTU answer (function 3) :: \text{bytes}=5+2N
Value from two registers :: D=65536\,R_{high}+R_{low}
Scaled register :: x=\frac{R}{\text{scale}}
Risk reduction factor :: RRF=\frac{1}{PFD}
PFD of one channel :: PFD\approx\frac{\lambda_{DU}\,T_I}{2}
PFD of a safety loop :: PFD=PFD_{sensor}+PFD_{logic}+PFD_{valve}
Safety distance of a light curtain :: S=K\,T+C
Risk :: \text{risk}=\text{severity}\times\text{probability}
""", r"""
# 8.1 RS-485
!rs485 | RS-485 line with termination at both ends. | 520
- One line from device to device, **no star**.
- **120 Ω** at both ends, and only there.
- Up to 1200 m at a low speed, 32 standard devices.
- All devices need the same baud rate, parity and stop bits, and a **different address**.

# 8.2 Modbus RTU
| Bytes of a request | Example | Meaning
| 1 | `11` | station address (17)
| 1 | `03` | function: read holding registers
| 2 | `00 6B` | first register, counted from 0
| 2 | `00 03` | number of registers
| 2 | `CRC` | check of the frame, low byte first
The common functions are in this table:
| Function | Job
| 1 | read coils (bits)
| 2 | read discrete inputs
| 3 | read holding registers (16 bits)
| 4 | read input registers
| 5, 6 | write one coil, one register
| 15, 16 | write several coils, registers
**The "off by one" trap:** the manual says register **40108**, but the frame has the address **107** (hex 6B).
@Modbus RTU answer (function 3)
where: N = number of registers
@Time of one character
A frame ends with a pause of 3.5 characters.
@Scaled register
@Value from two registers
If the value makes no sense, the word order is exchanged. Try low word first.
An answer with the function code + 128 is an **exception**, for example 83 02: illegal address.

# 8.3 Other networks
| Network | Typical use
| Modbus TCP (port 502) | simple data over Ethernet
| PROFINET, EtherNet/IP | PLC to drives and I/O
| EtherCAT | fast motion control
| CAN, CANopen | vehicles, small machines
| HART | setup of 4 to 20 mA transmitters
| IO-Link | smart sensors, point to point
| OPC UA, MQTT | from the machine to IT and cloud

# 8.4 Risk and safety level
@Risk
Reduce the risk in this order: **safe design, then guards, then warning signs and training**.
A safety function gets a **SIL** (IEC 61508, IEC 61511) or a **PL** (ISO 13849, machines).
| SIL | PFD | Risk reduction
| 1 | 0.1 to 0.01 | 10 to 100
| 2 | 0.01 to 0.001 | 100 to 1000
| 3 | 0.001 to 0.0001 | 1000 to 10 000
@Risk reduction factor
where: PFD = probability of failure on demand
@PFD of one channel
where: \lambda_{DU} = rate of dangerous failures that nobody detects ; T_I = time between two proof tests
@PFD of a safety loop
ex: valve with 2 × 10⁻⁶ failures an hour, tested once a year
$ PFD&=\frac{2\times10^{-6}(8760)}{2}=0.00876
ans: this is in the range of SIL 2. A shorter test interval makes it better.
**Voting:** 1oo2 (one of two trips) is safer. 2oo2 has fewer false trips. **2oo3** has both.

# 8.5 Machine safety
- **Emergency stop:** red button on yellow, normally closed contacts, two channels, safety relay, manual reset. Reset must not start the machine.
- **Two-hand control, light curtain, guard switch:** keep the hands away.
@Safety distance of a light curtain
where: K = speed of the hand, 1600 or 2000 mm/s ; T = total stopping time ; C = extra distance from the standard
- **Lockout, tagout (LOTO):** switch off, lock with your own lock, tag, release the stored energy, **try to start**, then work.

# 8.6 Dangerous areas
Gas and dust can explode. Zone 0, 1, 2 (gas) and 20, 21, 22 (dust) say how often. **Intrinsic safety (Ex i)** limits the energy, so that a spark cannot ignite the gas. The barrier sits in the safe area.
**IP code:** the first digit is for dust and touch, the second for water. IP65 is dust-tight and safe against water jets.

tip: Do it like this
- Check address, baud rate, parity, A and B, termination: in this order.
- Compute the loop PFD: the valve is usually the largest part.
- Test every emergency stop on a fixed date.

trap:
- Register 40001 sent as address 1.
- A safety function in a normal PLC.
- A reset button that starts the machine.
""", r"""
The manual says holding register 40001. Which address goes into the Modbus frame? :: 0 :: 1 :: 40001 :: 4 :: Counted from 0.
A Modbus slave answers with function code 83 (hex). What does it mean? :: An error (exception) for function 3 :: 131 registers :: Function 83 is ready :: A CRC :: 03 + 80 hex.
No Modbus slave answers. The lamps for TX and RX blink. What do you check first? :: Address, baud rate and parity :: The color of the cable :: The size of the registers :: The SCADA screen :: Settings must match.
Two devices on the RS-485 line have the same address. What happens? :: Their answers collide :: The line gets faster :: The first one wins always :: Nothing :: Every address must be different.
Where do the 120 Ω resistors of RS-485 go? :: At the two ends of the line :: At each device :: Only at the master :: In the middle :: No reflections.
You read 16,968 and 0 from two registers, but expect the 32-bit value 16,968. What do you do? :: Exchange the word order :: Change the baud rate :: Add 120 Ω :: Change the parity :: 16968 · 65536 is wrong here.
Which port does Modbus TCP use? :: 502 :: 80 :: 22 :: 1883 :: Well-known port.
Which network do you choose for 40 servo axes in 1 ms? :: EtherCAT :: Modbus RTU :: HART :: RS-232 :: Fast motion.
Which protocol sends machine data to a cloud with a broker? :: MQTT :: HART :: CANopen :: Modbus RTU :: Publish and subscribe.
Which one comes first in risk reduction? :: Change the design so that the danger is gone :: Hang a sign :: Train the people :: Give gloves :: Safe design first.
Which level needs a risk reduction of 500? :: SIL 2 :: SIL 1 :: SIL 3 :: SIL 4 :: 100 to 1000.
A tested valve is the weakest part of your safety loop. What improves the PFD without a new valve? :: Test it more often :: Paint it red :: Test it less often :: Lower the setpoint of the control loop :: PFD ~ test interval.
Which voting gives high safety and few false trips? :: 2oo3 :: 1oo1 :: 1oo2 :: 2oo2 :: Two of three.
Which voting trips when one of two sensors says "danger"? :: 1oo2 :: 2oo2 :: 2oo3 :: 1oo1 :: Safer, but more false trips.
You pull out the emergency stop button again. What may happen? :: Nothing, until somebody resets and starts :: The machine starts at once :: The machine runs backward :: The fuse blows :: Reset is not start.
What is the last step of lockout before you begin to work? :: Try to start the machine :: Hang the tag :: Tell a friend :: Write the report :: Prove that the energy is gone.
Your colleague has locked a switch and went to lunch. You need the machine. What do you do? :: Wait or call him. Only he removes his lock :: Cut the lock :: Use a second key :: Go around the switch :: One person, one lock.
After switching off, a press still has air pressure in the cylinder. What is it called? :: Stored energy :: Residual voltage :: Backup :: Redundancy :: Release it before work.
What does intrinsic safety do? :: Limits the energy so that no spark can ignite the gas :: Puts the device in a strong steel box :: Fills the box with sand :: Keeps the gas away with a fan :: Ex i barrier.
Which IP code is right for a sensor that is washed with a water jet? :: IP65 :: IP20 :: IP40 :: IP54 without gasket :: 5 = water jets.
Which zone has explosive gas all the time or for long periods? :: Zone 0 :: Zone 1 :: Zone 2 :: Zone 22 :: The highest danger.
Which color does an emergency stop button have? :: Red on yellow :: Green on white :: Blue on red :: Black on yellow :: Standard color.
Why does a safety relay use two channels? :: One fault must not remove the safety function :: To double the speed :: To save cable :: To have two colors :: It compares both.
""")
def crc(b):
    x = 0xFFFF
    for v in b:
        x ^= v
        for _ in range(8): x = (x >> 1) ^ 0xA001 if x & 1 else x >> 1
    return x
hx = lambda L: " ".join(f"{v:02X}" for v in L)
@c.t(8)
def mbreq(r):
    a, reg, n_ = r.randint(1, 40), r.randint(2, 250), r.randint(1, 12); F_ = lambda a, f, g, n: "<code>" + hx([a, f, g >> 8, g & 255, n >> 8, n & 255]) + "</code>"; return Mc(r"You want to read ‹n_› ‹'register' if n_ == 1 else 'registers'› from station ‹a›, beginning at holding register ‹str(40001+reg)›. Which frame is right (hex, without CRC)?", [F_(a, 3, reg, n_), F_(a, 3, reg + 1, n_), F_(a, 1, reg, n_), F_(a, 3, n_, reg)], r"The address in the frame is \(‹40001+reg›-40001=‹reg›\), which is ‹f'{reg:02X}'› in hex. Function 3 reads holding registers.")
@c.t(8)
def mbans(r):
    v = r.choice([235, 1204, 2550, 417, 873, 1500, 3021]); s = r.choice([10, 100]); a = r.randint(1, 30); t = hx([a, 3, 2, v >> 8, v & 255]); return N(r"A Modbus slave answers <code>‹t›</code> and the CRC. The manual says: value = register / ‹s›. Find the value.", v / s, [v, v / (1000 / s * 10) if s == 100 else v / 100, ((v & 255) * 256 + (v >> 8)) / s, (v & 255) / s], "", r"The data bytes are ‹f'{v>>8:02X}'› and ‹f'{v&255:02X}'›: \(‹v>>8›(256)+‹v&255›=‹v›\). Divide by ‹s›. The answer is ‹ANS›.")
@c.t(8)
def mbt(r): n_, b, bit = r.choice([1, 4, 10, 20, 50]), r.choice([9600, 19200, 38400]), r.choice([10, 11]); B_ = 5 + 2 * n_; v = B_ * bit / b * 1000; return N(r"A Modbus RTU slave answers with ‹n_› ‹'register' if n_ == 1 else 'registers'› at ‹b› baud. One character has ‹bit› bits. How long is the answer on the line?", v, [2 * n_ * bit / b * 1000, B_ * 8 / b * 1000, B_ * bit / b * 10000, v / 2], "ms", r"\[5+2(‹n_›)=‹B_›\ \text{bytes}\] \(\frac{‹B_›(‹bit›)}{‹b›}\) s. The answer is ‹ANS›.")
@c.t(8)
def r32(r): h, l = r.randint(1, 9), r.randint(100, 60000); return I(r"A 32-bit counter is in two registers: high word ‹h›, low word ‹l›. Find its value.", h * 65536 + l, [l * 65536 + h, h + l, h * 32768 + l, h * 10000 + l], "", r"\(65536(‹h›)+‹l›\). The answer is ‹ANS›.")
@c.t(8)
def pfd(r): l, T = r.choice([.5, 1, 2, 3, 5, 8]), r.choice([.5, 1, 2, 3]); v = l * 1e-6 * 8760 * T / 2; return N(r"A shutdown valve has ‹l› × 10⁻⁶ dangerous undetected failures an hour. It is tested every ‹'6 months' if T == .5 else '12 months' if T == 1 else str(T)+' years'›. Find its PFD.", v, [v * 2, v / 8760 * 365, l * 1e-6 * 8760 * T * 2, v / 4], "", r"\(\frac{‹l›\times10^{-6}(‹8760*T›)}{2}\). The answer is ‹ANS›.")
@c.t(8)
def sil(r):
    a, b, d_ = r.choice([.0005, .001, .002, .004]), r.choice([.0001, .0002]), r.choice([.003, .006, .015, .03, .0002]); p = a + b + d_; s = 1 if .01 < p <= .1 else 2 if .001 < p <= .01 else 3 if p > .0001 else 0; assert s and min(abs(p / x - 1) for x in (.1, .01, .001)) > .05; return Mc(r"A safety loop has the PFD values ‹f'{a:g}'› (sensor), ‹f'{b:g}'› (logic) and ‹f'{d_:g}'› (valve). Which level does it reach by its PFD?", [f"SIL {s}", *[f"SIL {x}" for x in (1, 2, 3, 4) if x != s]], r"\[PFD=‹a›+‹b›+‹d_›=‹p›\] The risk reduction is \(\frac{1}{‹p›}=‹1/p›\), so it is SIL ‹str(s)›.")
@c.t(8)
def lcd(r): T, C, K = r.choice([80, 100, 150, 200, 250, 300]), r.choice([48, 88, 128, 850]), r.choice([1600, 2000]); return N(r"A press stops ‹T› ms after a light curtain is broken. K = ‹K› mm/s and C = ‹C› mm. Find the smallest safety distance.", K * T / 1000 + C, [K * T / 1000, K * T / 1000 - C if K * T / 1000 > C else C, K * T / 1000 + 2 * C, K / T * 10 + C], "mm", r"\(‹K›(‹T/1000›)+‹C›\) mm. The answer is ‹ANS›.")
c.cases(8, "What is the most likely fault: {}?", {"Wrong parity or baud rate": "all stations on the line are silent after you changed the converter", "Two equal addresses": "two new meters give no clear answer together, but each one works alone", "Missing termination": "short lines work, but on the 800 m line many frames have CRC errors", "Address off by one": "you get the value of the next register in the manual's list", "Word order exchanged": "the energy counter jumps by millions when it should grow by one"}, "The fault is: {k}.")

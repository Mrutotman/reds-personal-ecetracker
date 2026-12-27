from ancil_core import *

c.module(1, "Ancillary systems and building codes", "Systems and codes", "RA 9292, RA 9514 and its rules, PD 1096; Philippine Electronics Code; open vendor guides", r"""
Name the electronic systems of a building
Find the law or code that belongs to a system
Compute voltage drop and backup batteries
Read an IP code and choose equipment
""", r"""
Voltage drop of a DC pair :: V_d=\frac{2\,\rho\,L\,I}{A},\qquad \rho=0.0172\ \Omega\,\mathrm{mm^2/m}
Voltage at the device :: V_{dev}=V_s-V_d
Longest cable :: L_{max}=\frac{V_{d,max}\,A}{2\,\rho\,I}
Battery with two states :: C=(I_{st}t_{st}+I_{al}t_{al})\times1.2
Backup time of a UPS :: t=\frac{n\,V\,C\,\eta\,DoD}{P}
Size of a UPS :: S=\frac{P}{pf}\times1.25
Heat of equipment :: Q=3.412\,P\ \mathrm{BTU/h}
IP code :: T:First digit: dust (0 to 6). Second digit: water (0 to 9). Example: IP66 = dust-tight, strong water jets.
Mean number of failures :: n=\frac{N\,t}{MTBF}
""", r"""
# 1.1 What is an ancillary system?
!systems | Electronic systems of one building. | 520
**Ancillary** means "helping". These systems help the building to be safe, useful and cheap to run.
| System | Short name | Task
| Fire detection and alarm | **FDAS** | warn people, call for help
| Video | **CCTV** | see and record
| Access control, intercom | **ACS** | who may enter?
| Public address | **PA** | announcements, music, evacuation
| Structured cabling | **SCS** | one network for all
| Building automation | **BMS** | air, light, energy
| Others | – | nurse call, clock, queue, parking, cable TV
They all run on **low voltage** (12, 24 or 48 V DC), and most of them need a **backup**.

# 1.2 Laws and codes in the Philippines
| Text | What it covers
| **RA 9292** | Electronics engineers. A PECE signs and seals electronic plans
| **RA 9514** | Fire Code of 2008. Its rules (IRR) refer to NFPA 72 for alarms
| **PD 1096** | National Building Code: building permit
| **Philippine Electronics Code** | Book 1: telecom facilities, Book 2: fire detection and alarm
| Philippine **Electrical** Code | power wiring, 230 V
| RA 10173 | Data privacy: cameras, access logs
| BP 344 | access for persons with disability
Codes change. Before a real project, get the **present** text and ask the local fire office (BFP) and the building official. The numbers in this course are for learning.

# 1.3 Power over long cables
@Voltage drop of a DC pair
where: L = length of the cable in one direction in m ; I = current in A ; A = copper area in mm²
@Voltage at the device
@Longest cable
| AWG | mm²
| 22 | 0.33
| 18 | 0.82
| 16 | 1.31
| 14 | 2.08
| 12 | 3.31
ex: 0.5 A, 100 m, 18 AWG, 24 V
$ V_d&=\frac{2(0.0172)(100)(0.5)}{0.82}=2.1\ \mathrm V
$ V_{dev}&=24-2.1=21.9\ \mathrm V
ans: good for a 24 V device. A 12 V device would get only 9.9 V

# 1.4 Backup
@Battery with two states
where: I_{st}, t_{st} = current and time in standby ; I_{al}, t_{al} = current and time in alarm ; 1.2 = reserve for aging
@Backup time of a UPS
where: n = number of batteries ; \eta = efficiency ; DoD = usable part
@Size of a UPS
@Heat of equipment
All power that goes into a rack becomes heat. A room with 2 kW needs 6800 BTU/h of cooling, day and night.

# 1.5 Where may it hang?
@IP code
Typical choices:
| Place | At least
| Office | IP20
| Roofed walkway | IP54
| Rain | IP65 or IP66
| Under water for a short time | IP67
Vandals: **IK10**. Sea air: stainless steel 316 or plastic.

# 1.6 How a design starts
1. Get the architect's floor plans. Walk through the building.
2. Talk with the owner: what must be protected, who uses it, what may it cost?
3. Write the list of systems and the interfaces between them.
4. Design, estimate, permits, installation, **test**, training, maintenance.
@Mean number of failures
where: N = number of devices ; t = time in the same unit as MTBF
Many devices mean regular failures: 500 devices with 200,000 h fail about 22 times in a year. Plan spare parts.

tip: Do it like this
- Make a matrix: which event in system A starts which action in system B?
- Compute the voltage at the **last** device.
- Ask for the as-built plans of the old systems.

trap:
- Length used only once in the voltage drop.
- An electrician's plan signed for an electronic system.
- Batteries without a date on them.
""", r"""
Who signs and seals the plan of a CCTV and fire alarm system in the Philippines? :: A professional electronics engineer (PECE) :: The architect only :: The electrician :: The seller of the cameras :: RA 9292.
Which law is the Fire Code of the Philippines? :: RA 9514 :: RA 9292 :: RA 7925 :: RA 10173 :: 2008.
Which standard for alarms do the rules of the Fire Code refer to? :: NFPA 72 :: IEEE 802.3 :: ITU-R P.525 :: ISO 9001 :: National Fire Alarm and Signaling Code.
You find a table with detector distances in an old book. What do you do before you use it for a real permit? :: Check it against the present code and ask the fire office :: Use it :: Divide it by two :: Ask the painter :: Codes change.
A 12 V camera at the end of a 90 m cable restarts each night when its infrared light goes on. What is the reason? :: Voltage drop: the light needs more current :: The dark :: The IP code :: The lens :: Use thicker wire, 24 V or PoE.
What is the best way to feed devices 80 m away? :: 24 or 48 V in place of 12 V :: 5 V :: A thinner wire :: Two times longer cable :: Less current, less drop.
Two times the current flows in the same cable. What happens to the voltage drop? :: It doubles :: It stays :: It gets four times larger :: It halves :: V = I·R.
Which IP code do you choose for a camera in heavy rain? :: IP66 :: IP20 :: IP44 :: IP30 :: Dust-tight, strong jets.
What does the first digit of IP54 mean? :: Protection against dust and touch :: Protection against water :: The voltage :: The year :: 5 = dust-protected.
A server room has 3 kW of equipment. How much heat must the air conditioner take away? :: About 10,200 BTU/h :: 3000 BTU/h :: 300 BTU/h :: 100,000 BTU/h :: 3000 · 3.412.
The air conditioner of the server room is on the same timer as the offices. What happens? :: The room gets hot at night and on Sunday :: Nothing :: The servers save energy :: The UPS charges faster :: 24 h cooling.
Why does the battery formula have a factor of 1.2? :: Batteries lose capacity with age :: For the color :: For the tax :: Because of 12 V :: Reserve.
Which voltage is normal for a fire alarm panel? :: 24 V DC :: 230 V AC at the detectors :: 5 V :: 400 V :: Low voltage.
What does a cause-and-effect matrix show? :: Which event starts which action :: The price of the systems :: The colors of the cables :: The names of the users :: For example fire → doors open.
What does the fire alarm system usually do with the access control system? :: It releases the doors on the way out :: It locks all doors :: Nothing :: It deletes the cards :: Free exit.
Which document do you need first for a design? :: Floor plans of the architect :: The invoice :: The guarantee :: The user manual :: Scale and use of rooms.
500 devices are installed. Is it strange that some fail each year? :: No, plan spare parts and maintenance :: Yes, all must live for ever :: Yes, call the police :: No, all fail in the same month :: N·t/MTBF.
Which law protects the people that your cameras record? :: RA 10173 (Data Privacy Act) :: RA 9514 :: BP 344 :: PD 1096 :: Signs, access, storage time.
What does BP 344 ask for? :: Access for persons with disability :: Backup batteries :: Fiber cables :: Free Wi-Fi :: For example reachable buttons.
Which one is **not** an ancillary system? :: The concrete columns :: The public address system :: The nurse call :: The access control :: Structure.
Where do you measure the voltage when a device at the end of a line does not work? :: At the device, with all devices switched on :: Only at the power supply :: At the socket in the office :: Nowhere :: Under load.
A UPS shows 4 h of backup with half of the load. How long is it with the full load, about? :: A little less than 2 h :: 8 h :: 4 h :: 3.5 h :: And lead batteries give less at a high current.
You change something during the installation. What do you do with the plan? :: Mark it, and draw the as-built plan :: Nothing :: Throw it away :: Tell nobody :: For the next engineer.
""")
AW = [(22, .33), (18, .82), (16, 1.31), (14, 2.08), (12, 3.31)]
@c.t(1)
def vdr(r): w, L_, I_, V = r.choice(AW), r.choice([20, 30, 50, 80, 100, 150]), r.choice([.1, .2, .3, .5, .8, 1, 1.5]), r.choice([12, 24, 48]); d_ = vd(L_, I_, w[1]); assert .1 < d_ < V * .5; k = r.random() < .5; return N(r"A device takes ‹I_› A over ‹L_› m of ‹w[0]› AWG cable (‹w[1]› mm²). Find the voltage drop. Use ρ = 0.0172 Ω·mm²/m.", d_, [d_ / 2, d_ * 2, d_ * w[1] if abs(w[1] - 1) > .1 else d_ * 3, V - d_], "V", r"\(\frac{2(0.0172)(‹L_›)(‹I_›)}{‹w[1]›}\) V. The answer is ‹ANS›.") if k else N(r"A ‹V› V supply feeds a device with ‹I_› A over ‹L_› m of ‹w[0]› AWG cable (‹w[1]› mm²). Find the voltage at the device. Use ρ = 0.0172 Ω·mm²/m.", V - d_, [V - d_ / 2, V, V + d_, d_], "V", r"\[V_d=\frac{2(0.0172)(‹L_›)(‹I_›)}{‹w[1]›}=‹d_›\ \mathrm V\] \(‹V›-‹d_›\) V. The answer is ‹ANS›.")
@c.t(1)
def lmx(r): w, I_, V, p = r.choice(AW), r.choice([.2, .3, .5, .8, 1]), r.choice([12, 24]), r.choice([5, 10]); v = V * p / 100 * w[1] / (2 * .0172 * I_); return N(r"A ‹V› V device takes ‹I_› A. The voltage drop may be ‹p›%. How long may a cable with ‹w[1]› mm² be? Use ρ = 0.0172 Ω·mm²/m.", v, [v * 2, v / 2, v * I_ if abs(I_ - 1) > .1 else v * 3, v / p * 2], "m", r"\[V_{d,max}=‹V›(‹p/100›)=‹V*p/100›\ \mathrm V\] \(\frac{‹V*p/100›(‹w[1]›)}{2(0.0172)(‹I_›)}\) m. The answer is ‹ANS›.")
@c.t(1)
def awgp(r):
    L_, I_, V, p = r.choice([30, 40, 60, 80, 100, 120]), r.choice([.3, .5, .8, 1, 1.5, 2]), r.choice([12, 24]), 10; n_ = 2 * .0172 * L_ * I_ / (V * .1); g = [w for w in AW if w[1] >= n_]; assert g and n_ > .25 and all(abs(w[1] / n_ - 1) > .04 for w in AW); return Mc(r"A ‹V› V device takes ‹I_› A at a distance of ‹L_› m. The drop may be 10%. Which is the thinnest wire that works? 22 AWG = 0.33, 18 AWG = 0.82, 16 AWG = 1.31, 14 AWG = 2.08, 12 AWG = 3.31 mm².", [f"{g[0][0]} AWG", *[f"{w[0]} AWG" for w in AW if w != g[0]][:4]], r"\(\frac{2(0.0172)(‹L_›)(‹I_›)}{‹V*.1›}=‹n_›\ \mathrm{mm^2}\). ‹g[0][0]› AWG is the first one that is large enough.")
@c.t(1)
def upsq(r): P, n_, C_ = r.choice([200, 300, 500, 800, 1200]), r.choice([1, 2, 4, 8]), r.choice([7, 9, 18, 40, 100]); v = n_ * 12 * C_ * .9 * .8 / P * 60; assert 3 < v < 900; return N(r"A UPS has ‹n_› ‹'battery' if n_ == 1 else 'batteries'› of 12 V and ‹C_› Ah. The efficiency is 90%, and 80% of the charge may be used. The load is ‹P› W. Find the backup time.", v, [v / .72, v / 60 * 10 if n_ != 6 else v * 3, v / n_ if n_ > 1 else v * 2, v * .8], "min", r"\(\frac{‹n_›(12)(‹C_›)(0.9)(0.8)}{‹P›}=‹v/60›\) h. Times 60. The answer is ‹ANS›.")
@c.t(1)
def upsz(r): P, pf = r.choice([300, 450, 600, 900, 1200, 2000]), r.choice([.6, .7, .8, .9]); k = r.random() < .5; return N(r"A rack takes ‹P› W with a power factor of ‹pf›. Find the size of the UPS with a reserve of 25%.", P / pf * 1.25, [P * 1.25, P / pf, P * pf * 1.25, P / pf * 1.5], "VA", r"\(\frac{‹P›}{‹pf›}(1.25)\) VA. The answer is ‹ANS›.") if k else N(r"A rack takes ‹P› W all day. How much heat must the cooling take away?", P * 3.412, [P, P / 3.412, P * 3.412 * .8, P * 12], "BTU/h", r"\(3.412(‹P›)\) BTU/h. The answer is ‹ANS›.")
@c.t(1)
def btt(r): a, b, h, m = r.choice([.08, .12, .15, .2, .3]), r.choice([.6, .9, 1.2, 1.8, 2.5]), r.choice([24, 24, 60]), r.choice([5, 15, 30]); v = (a * h + b * m / 60) * 1.2; return N(r"A panel takes ‹a› A in standby and ‹b› A in alarm. It must run ‹h› h in standby and then ‹m› min in alarm without mains. Find the battery with a factor of 1.2.", v, [(a * h + b * m / 60), (a * h + b * m) * 1.2, a * h * 1.2, (a + b) * h * 1.2], "Ah", r"\(\left(‹a›(‹h›)+‹b›\left(\frac{‹m›}{60}\right)\right)(1.2)\) Ah. The answer is ‹ANS›.")
@c.t(1)
def ipq(r): A = [("dust-tight and strong water jets", "IP66"), ("dust-tight and a short time under water", "IP67"), ("no protection against water, finger-safe", "IP20"), ("protected against dust and splashing water", "IP54"), ("dust-tight and water jets", "IP65")]; g = r.choice(A); return Mc(r"Which IP code means: ‹g[0]›?", [g[1], *[x[1] for x in A if x != g]], r"First digit: dust. Second digit: water. ‹g[1]› is right.")
@c.t(1)
def mtb(r): n_, m, y = r.choice([50, 100, 200, 400, 800]), r.choice([100, 200, 300, 500]), r.choice([1, 2, 5]); v = n_ * 8760 * y / (m * 1000); return N(r"A building has ‹n_› devices with an MTBF of ‹m›,000 h each. How many failures do you expect in ‹y› ‹'year' if y == 1 else 'years'›?", v, [v / n_ * 10, v * 2, n_ / m * 3, v / 12], "", r"\(\frac{‹n_›(8760)(‹y›)}{‹m›\times10^3}\). The answer is ‹ANS›.")
c.cases(1, "Which law, code or office belongs to this question: {}?", {"RA 9514": "how many detectors and exits must a school have", "RA 10173": "how long may you store camera pictures of people", "RA 9292": "who may sign the plans of the sound system", "PD 1096": "which permit does a new building need", "BP 344": "how can a wheelchair user reach the intercom", "Philippine Electrical Code": "how is the 230 V feeder of the UPS protected"}, "The answer is: {k}.")

c.module(2, "Fire detection and alarm systems", "Fire alarm", "NFPA 72; RA 9514 rules; Philippine Electronics Code Book 2", r"""
Choose the right detector
Place detectors and call stations on a plan
Check batteries, voltage and sound
Test and maintain the system
""", r"""
Spacing of smoke detectors :: S=9.1\ \mathrm m,\qquad \text{wall}\le\frac S2
Every point of the ceiling :: r\le0.7\,S=6.4\ \mathrm m
Number of detectors in a room :: n=\left\lceil\frac LS\right\rceil\left\lceil\frac WS\right\rceil
Battery of the panel :: C=(I_{st}\cdot24+I_{al}\cdot\tfrac{5}{60})\times1.2
Voltage at the last horn :: V=20.4-\frac{2\rho LI}{A}\ge16\ \mathrm V
Sound level at a distance :: L_d=L_{3m}-20\log_{10}\frac{d}{3}
Needed sound level :: L\ge\text{noise}+15\ \mathrm{dB}
End-of-line current :: I=\frac{V}{R_{EOL}}
Detectors for high rooms :: T:Smoke cools and spreads before it reaches a high ceiling. Use beam or aspirating detectors.
""", r"""
# 2.1 The parts
!fdas | Detectors, panel, warning devices and interfaces. | 540
| Part | Task
| **Panel** (FACP) | thinks, shows the place, feeds everything
| Initiating devices | smoke, heat, call station, water flow switch
| Notification devices | horn, bell, strobe light, voice
| Interfaces | lifts go down, doors open, fans stop, call to the fire brigade
| Annunciator | small display at the entrance

# 2.2 Which detector?
| Detector | Sees | Good for | Not for
| **Photoelectric smoke** | large smoke particles | bedrooms, offices, halls | kitchen, dust, steam
| Fixed heat, 57 °C | temperature | kitchen, garage | early warning
| Rate-of-rise heat | fast rise (about 8 °C in a minute) | store, garage | kitchen, near ovens
| Beam | smoke over 5 to 100 m | halls, churches, gyms | rooms with cranes in the beam
| Aspirating | very little smoke | data center, high rooms | cheap projects
| Flame (UV, IR) | light of a flame | fuel, gas | dirty windows
@Detectors for high rooms

# 2.3 Where do they go?
!spacing | Smoke detectors on a flat ceiling. | 520
@Spacing of smoke detectors
@Every point of the ceiling
@Number of detectors in a room
where: L, W = length and width in m
- At least 0.9 m away from the air outlet of an air conditioner.
- High ceilings, beams deeper than 10% of the height and sloped roofs need more. Read the code.
- **Heat detectors:** use the listed spacing, and reduce it for ceilings above 3 m.
**Call stations:** at each exit, not more than 1.5 m from the door, 1.07 to 1.22 m high, and never more than 61 m to walk.
ex: hall 26 m × 14 m, flat ceiling 3 m
$ n&=\left\lceil\frac{26}{9.1}\right\rceil\left\lceil\frac{14}{9.1}\right\rceil=3(2)=6
ans: 3 rows of 2 detectors, 8.67 m and 7 m apart

# 2.4 Conventional or addressable?
| Point | Conventional | Addressable
| The panel shows | the zone (a floor) | the device and the room
| Wires | one pair for each zone | one loop for 100 to 250 devices
| Use | small shop | school, office, hospital
@End-of-line current
A **conventional** zone has a resistor at the end. The panel measures a small current: normal. No current: wire broken (**trouble**). Much current: detector in alarm.
**Class B:** one path. **Class A:** the wire comes back to the panel, so one break does not stop it.

# 2.5 Battery, voltage, sound
@Battery of the panel
where: 24 = hours in standby ; 5/60 = 5 minutes of alarm. Voice systems need 15 minutes
@Voltage at the last horn
where: 20.4 = worst voltage of a 24 V panel on battery ; 16 = lowest voltage of the horn
@Sound level at a distance
@Needed sound level
Bedrooms need at least 75 dBA at the pillow. A closed door takes 20 to 30 dB. Above 110 dBA is too loud.
For deaf people and loud places: **strobe lights**.

# 2.6 Test
1. Before the test: tell the fire brigade, the people and the monitoring company.
2. Test **each** device with test smoke or heat, each horn, each interface.
3. Pull off the mains: the battery must run the system.
4. Open one wire: the panel must show "trouble".
5. Write everything down. Repeat the test each year.

tip: Do it like this
- Name each device by its room: "2F Room 204 smoke".
- Put the panel where the fire brigade comes in.
- Red cable, own conduit.

trap:
- Smoke detector in the kitchen: false alarms, and then somebody switches it off.
- T-taps in a conventional zone: the end-of-line resistor cannot see the branch.
- Battery computed without the alarm current of all horns.
""", r"""
Which detector do you put into a kitchen? :: Fixed heat detector :: Photoelectric smoke detector :: Beam detector :: None :: Steam and smoke are normal there.
Which detector do you put into an office? :: Photoelectric smoke detector :: Fixed heat detector :: Flame detector :: Water flow switch :: Early warning.
A church has a ceiling of 14 m. Which detector fits? :: Beam detector :: Heat detector at the ceiling :: Call station only :: Kitchen detector :: Smoke spreads in high rooms.
A data center wants the earliest warning. What do you choose? :: Aspirating detector :: Heat detector 57 °C :: Bell :: Rate-of-rise detector :: Air is taken in and checked.
A smoke detector in a hotel gives false alarms each morning. It hangs 0.5 m from the bathroom door. What do you do? :: Move it away from the steam :: Switch off the loop :: Cover it with tape :: Take a louder horn :: Location.
A detector hangs 30 cm from the outlet of the air conditioner. What is wrong? :: The air blows the smoke away :: The air is too loud :: The wire is too short :: Nothing :: At least 0.9 m.
A room has 8 m × 8 m. How many smoke detectors does it need (flat ceiling)? :: 1 :: 2 :: 4 :: 8 :: 8 < 9.1.
A corridor has 27 m × 2 m. How many smoke detectors, at least by the 0.7S rule? :: 3 :: 1 :: 6 :: 9 :: Each covers up to about 12.6 m along the corridor.
The panel shows "trouble zone 3". What does it mean? :: A wire is broken or a device is missing :: Fire in zone 3 :: A test :: The battery is full :: Not an alarm.
What does the resistor at the end of a conventional zone do? :: It lets the panel see a broken wire :: It heats the detector :: It makes the horn louder :: It saves energy :: Supervision.
Someone adds a detector with a T-tap to a conventional zone. Why is this bad? :: A break in the branch is not seen :: The detector gets too hot :: The zone gets louder :: The panel needs fiber :: Wire in series.
What is the advantage of an addressable panel? :: It shows the exact device and room :: It needs no battery :: It needs no cable :: It is always cheaper :: Faster search.
What is the advantage of a class A loop? :: It works with one broken wire :: It needs half of the cable :: It is wireless :: It needs no panel :: Feed from both ends.
How long must the battery run a normal alarm panel in standby? :: 24 h, then 5 min of alarm :: 1 h :: 5 min only :: 1 week :: NFPA 72.
Which height is right for a manual call station? :: About 1.1 to 1.2 m :: 2.5 m :: 0.3 m :: 1.8 m :: Also for wheelchair users.
Where do call stations go? :: At the exits :: In the middle of the rooms :: On the roof :: Behind the panel :: On the way out.
A factory hall has 88 dBA of noise. How loud must the alarm be? :: 103 dBA, plus strobe lights :: 88 dBA :: 75 dBA :: 60 dBA :: +15 dB.
A horn gives 90 dBA at 3 m. How much is it at 12 m? :: 78 dBA :: 84 dBA :: 45 dBA :: 22 dBA :: Two times the distance: −6 dB.
What do lifts do in a fire alarm? :: Go to a safe floor and stay there with open doors :: Work faster :: Stay between floors :: Bring people up :: Recall.
Why do you use strobe lights? :: For deaf people and for loud places :: To see the smoke :: For the camera :: To save the battery :: Visible signal.
What do you do before a yearly test? :: Inform the people and the fire brigade :: Switch off the panel :: Remove the detectors :: Nothing :: No false response.
A detector passes the button test, but is full of dust. Is it good? :: No, clean it and test it with smoke :: Yes :: Yes, dust helps :: Yes, for ten years :: Real function.
A shop owner wants to turn off the alarm system because of false alarms. What do you say? :: Find and remove the reason. The system must stay on :: Yes, it is his shop :: Remove the battery :: Turn it on only at night :: Life safety.
""")
def nsd(L_, W_): return math.ceil(L_ / 9.1 - 1e-9) * math.ceil(W_ / 9.1 - 1e-9)
@c.t(2)
def ndet(r): a, b = r.choice([8, 10, 14, 16, 20, 25, 30, 40, 50]), r.choice([6, 8, 10, 12, 15, 20, 25]); v = nsd(a, b); assert v > 1 and a >= b; return I(r"A room has ‹a› m × ‹b› m and a flat ceiling. How many smoke detectors with a spacing of 9.1 m does it need?", v, [math.ceil(a * b / 9.1), max(1, int(a / 9.1)) * max(1, int(b / 9.1)) if max(1, int(a / 9.1)) * max(1, int(b / 9.1)) != v else v + 3, v + 1, v * 2], "", r"\(\left\lceil\frac{‹a›}{9.1}\right\rceil\left\lceil\frac{‹b›}{9.1}\right\rceil=‹math.ceil(a/9.1-1e-9)›(‹math.ceil(b/9.1-1e-9)›)\). The answer is ‹ANS›.")
@c.t(2)
def fbat(r): n_, a, h, i_ = r.choice([40, 60, 100, 150]), r.choice([.3, .4, .5]), r.choice([10, 20, 30, 40]), r.choice([60, 80, 100, 120]); p = r.choice([120, 180, 250]); st = (p + n_ * a) / 1000; al = st + h * i_ / 1000; v = (st * 24 + al * 5 / 60) * 1.2; return N(r"A panel takes ‹p› mA. There are ‹n_› detectors with ‹a› mA each and ‹h› horns with ‹i_› mA each (only in alarm). Find the battery for 24 h of standby and 5 min of alarm with a factor of 1.2.", v, [v / 1.2, (al * 24 + al * 5 / 60) * 1.2, p / 1000 * 24, (st * 24 + al * 5) * 1.2], "Ah", r"\[I_{st}=‹p›+‹n_›(‹a›)=‹st*1000›\ \mathrm{mA}\] \[I_{al}=‹st*1000›+‹h›(‹i_›)=‹al*1000›\ \mathrm{mA}\] \(\left(‹st›(24)+‹al›\left(\frac{5}{60}\right)\right)(1.2)\) Ah. The answer is ‹ANS›.")
@c.t(2)
def nac(r): I_, L_, w = r.choice([.6, .9, 1.2, 1.5, 2]), r.choice([40, 60, 80, 100, 120]), r.choice([(18, .82), (16, 1.31), (14, 2.08), (12, 3.31)]); d_ = vd(L_, I_, w[1]); v = 20.4 - d_; assert 9 < v and abs(v - 16) > .15; ok = v >= 16; s, t = sig(v, 3), sig(24 - d_, 3); u = sig(20.4 - d_ / 2, 3); return Mc(r"A horn circuit takes ‹I_› A at the end of ‹L_› m of ‹w[0]› AWG (‹w[1]› mm²). The panel gives 20.4 V on battery, and a horn needs 16 V. Does it work? Use ρ = 0.0172 Ω·mm²/m.", [f"{'Yes' if ok else 'No'}, the horn gets {s} V", f"{'No' if ok else 'Yes'}, the horn gets {s} V", f"{'No' if ok else 'Yes'}, the horn gets {u} V", f"Yes, the horn gets 20.4 V"], r"\[V_d=\frac{2(0.0172)(‹L_›)(‹I_›)}{‹w[1]›}=‹d_›\ \mathrm V\] \(20.4-‹d_›=‹v›\ \mathrm V\). This is ‹'more' if ok else 'less'› than 16 V.")
@c.t(2)
def hrn(r): L0, d_ = r.choice([85, 90, 95, 100]), r.choice([6, 9, 12, 15, 24, 30]); v = L0 - 20 * math.log10(d_ / 3); k = r.random() < .5; dr = r.choice([20, 25]); return N(r"A horn gives ‹L0› dBA at 3 m. How loud is it at ‹d_› m‹'?' if k else f' behind a closed door that takes {dr} dB?'›", v if k else v - dr, [L0 - 10 * math.log10(d_ / 3) if k else v, L0 - 20 * math.log10(d_) if k else v - dr + 6, L0 * 3 / d_, L0 - d_ if L0 - d_ != v else v + 5], "dBA", r"\(‹L0›-20\log_{10}\frac{‹d_›}{3}‹'' if k else f'-{dr}'›\) dBA. The answer is ‹ANS›.")
@c.t(2)
def eol(r): V, R_ = r.choice([20, 24]), r.choice([2.2, 3.9, 4.7, 5.6, 10]); v = V / R_; k = r.randint(0, 2); return [N(r"A conventional zone has ‹V› V and an end-of-line resistor of ‹R_› kΩ. Find the current in the normal state.", v, [V * R_ / 10, v * 10, R_ / V, v / 2], "mA", r"\(\frac{‹V›}{‹R_›\times10^3}\) A. The answer is ‹ANS›."), Mc(r"A conventional zone normally has ‹sig(v, 3)› mA. The panel now measures 0 mA. What does it show?", ["Trouble: the wire is broken", "Alarm: a detector is on", "Normal", "Battery low", "Test mode"], r"No current means an open wire."), Mc(r"A conventional zone normally has ‹sig(v, 3)› mA. The panel now measures ‹sig(v * 8, 3)› mA. What does it show?", ["Alarm: a detector is on", "Trouble: the wire is broken", "Normal", "Ground cable missing", "Day mode"], r"A detector in alarm draws much more current than the resistor.")][k]
@c.t(2)
def lvl(r): n_, L0 = r.choice([45, 55, 65, 75, 85]), r.choice([90, 95, 100, 105]); v = 3 * 10 ** ((L0 - n_ - 15) / 20); assert 3 < v < 200; return N(r"The noise in a room is ‹n_› dBA. A horn gives ‹L0› dBA at 3 m. Up to which distance is the alarm 15 dB above the noise?", v, [3 * 10 ** ((L0 - n_) / 20), 3 * 10 ** ((L0 - n_ - 15) / 10) if L0 - n_ > 15 else v * 3, v / 3, v * 2], "m", r"\[L\ge‹n_›+15=‹n_+15›\ \mathrm{dBA}\] \(3\left(10^{(‹L0›-‹n_+15›)/20}\right)\) m. The answer is ‹ANS›.")
@c.t(2)
def corr(r): a = r.choice([9, 15, 18, 24, 30, 36, 45, 60]); v = math.ceil(a / 9.1 - 1e-9); s = a / v; assert v > 1; return N(r"A corridor is ‹a› m long and narrow. You use ‹v› smoke detectors in one line with equal spacing, and half of the spacing to each end wall. Find the distance from the wall to the first detector.", s / 2, [s, 4.55, a / (v + 1), s / 4], "m", r"\[S=\frac{‹a›}{‹v›}=‹s›\ \mathrm m\] \(\frac{‹s›}{2}\) m. The answer is ‹ANS›.")
@c.t(2)
def adr(r): f, e, l = r.choice([4, 6, 8, 12]), r.choice([28, 35, 42, 60]), r.choice([127, 159, 250]); n_ = f * e; v = math.ceil(n_ * 1.2 / l); return I(r"A building has ‹f› floors with ‹e› addressable devices each. One loop can have ‹l› devices, and you keep 20% spare. How many loops does the panel need?", v, [math.floor(n_ / l) if math.floor(n_ / l) not in (0, v) else v + 2, v + 1, f if f != v else f + 3, v * 2 + 1], "", r"\(\frac{‹f›(‹e›)(1.2)}{‹l›}=‹n_*1.2/l›\), rounded up. The answer is ‹ANS›.")
c.cases(2, "Which device do you choose: {}?", {"Photoelectric smoke detector": "a hotel bedroom", "Fixed heat detector": "the kitchen of a canteen", "Beam detector": "a gym with a ceiling of 11 m", "Aspirating detector": "a server room that needs the earliest warning", "Manual call station": "the exit door of a school", "Strobe light": "a workshop where people wear ear protection", "Flame detector": "an outdoor fuel station"}, "Choose: {k}.")

c.module(3, "CCTV and security systems", "CCTV", "IEC 62676-4 overviews; open vendor guides", r"""
Choose lens and camera for a task
Compute storage and network load
Plan PoE and the place of each camera
Combine alarm sensors with cameras
""", r"""
Width of the picture :: W=\frac{w_s\,d}{f}
Angle of view :: \theta=2\tan^{-1}\frac{w_s}{2f}
Pixel density :: PD=\frac{N_x}{W}\ \mathrm{px/m}
Largest distance for a task :: d=\frac{N_x\,f}{PD\,w_s}
Storage :: S=\frac{R\cdot3600\cdot h\cdot D\cdot n}{8\times10^{6}}\ \mathrm{TB}
Network load :: R_{tot}=n\,R
PoE budget :: P\ge1.2\sum P_i
RAID 5 space :: S=(n-1)\,S_{disk}
Smallest exposure blur :: b=v\,t
""", r"""
# 3.1 Ask first: what must the picture show?
| Task | Pixels for each meter | Example
| **Detect** a person | 25 | fence, field
| Observe | 62.5 | lobby
| **Recognize** a known person | 125 | corridor
| **Identify** a stranger | 250 | entrance, cashier
These are the values of the international standard for video systems (IEC 62676-4). Write the task for **each** camera into the plan.

# 3.2 The lens
!lens | The lens decides the width of the scene. | 520
@Width of the picture
where: w_s = width of the sensor in mm (1/2.8 inch: 5.4 mm) ; d = distance in m ; f = focal length in mm
@Pixel density
where: N_x = horizontal pixels: 1920 (2 MP), 2560 (4 MP), 3840 (8 MP)
@Largest distance for a task
@Angle of view
| f | Angle (1/2.8 inch) | Use
| 2.8 mm | 88° | room, corner
| 4 mm | 68° | corridor, yard
| 6 mm | 48° | gate
| 12 mm | 25° | number plate, far door
ex: 4 MP, 4 mm, entrance at 5 m
$ W&=\frac{5.4(5)}{4}=6.75\ \mathrm m
$ PD&=\frac{2560}{6.75}=379\ \mathrm{px/m}
ans: enough to identify (250 px/m)

# 3.3 The place
- 2.5 to 3 m high for faces. From 5 m high, you see only hats.
- Not against the sun or a glass door. If you must: **WDR** 120 dB.
- Light at night: infrared of the camera reaches 20 to 40 m. Check for a wall that reflects.
- Movement: exposure time.
@Smallest exposure blur
where: v = speed in m/s ; t = exposure time in s
A car with 40 km/h (11 m/s) and 1/50 s is blurred by 22 cm. Use 1/500 s for number plates.

# 3.4 Storage and network
@Storage
where: R = bit rate of one camera in Mbit/s ; h = hours in a day ; D = days ; n = cameras
| Camera, 15 pictures/s | H.264 | H.265
| 2 MP | 3 Mbit/s | 1.5 to 2 Mbit/s
| 4 MP | 6 Mbit/s | 3 to 4 Mbit/s
| 8 MP | 12 Mbit/s | 6 to 8 Mbit/s
@Network load
@RAID 5 space
A disk failure must not delete the evidence: RAID 5 or 6. RAID is **not** a backup.
ex: 16 cameras, 4 Mbit/s, 24 h, 30 days
$ S&=\frac{4(3600)(24)(30)(16)}{8\times10^6}=20.7\ \mathrm{TB}
ans: 4 disks of 8 TB in RAID 5 give 24 TB

# 3.5 Power over Ethernet
| Standard | At the switch | At the device
| 802.3af | 15.4 W | 12.95 W
| 802.3at (PoE+) | 30 W | 25.5 W
| 802.3bt | 60 or 90 W | 51 or 71.3 W
@PoE budget
where: 1.2 = 20% reserve
A switch with 24 PoE ports does not have 24 × 30 W. Read the **PoE budget**.

# 3.6 Alarm sensors
| Sensor | Sees | False alarms from
| PIR | warm bodies that move across | sun, hot air
| Magnetic contact | open door | bad mounting
| Glass break | sound | dropped keys
| Beam | crossing a line | birds, leaves
| Dual (PIR + microwave) | both together | few
Alarm → camera turns → picture to the guard. This is **video verification**.

# 3.7 Privacy and security
Signs at the entrance, no cameras in toilets and changing rooms, short storage, few people with access. Change all standard passwords, and put cameras into an own **VLAN** without internet.

tip: Do it like this
- Walk through the scene with a test camera at night.
- Mark the field of view on the plan.
- Synchronize all clocks (NTP). Evidence needs the right time.

trap:
- "4K sees everything": with a wide lens at 30 m, a face has 12 pixels.
- Storage computed with MB and Mbit mixed.
- The infrared light shines on a roof beam: the picture is white.
""", r"""
A guard must recognize known employees in a corridor. How many pixels for each meter do you need? :: 125 :: 25 :: 10 :: 1000 :: Recognize.
You need to identify strangers at the cashier. How many pixels for each meter? :: 250 :: 25 :: 62.5 :: 125 :: Identify.
You change the lens from 4 mm to 8 mm. What happens? :: The scene gets half as wide, and faces get two times larger :: The scene gets wider :: Nothing :: The storage halves always :: W = w·d/f.
A camera looks at a glass door against the sun. Faces are black. What helps? :: A camera with WDR or another position :: More storage :: A longer cable :: A larger disk :: Backlight.
At night, the picture of a camera under a roof is white in one corner. Why? :: Its infrared light is reflected by the beam near it :: The disk is full :: The IP address is wrong :: Too many pixels :: Move the camera.
Number plates of moving cars are blurred. What do you change? :: A shorter exposure time and more light :: More days of storage :: A wider lens :: A lower camera voltage :: v · t.
A camera hangs 6 m above the entrance and looks straight down. What is the problem? :: You see hats, not faces :: You see too many faces :: The angle is perfect :: The PoE is too strong :: 2.5 to 3 m.
How do you halve the storage without fewer days or pixels? :: Use H.265 in place of H.264 :: Use longer cables :: Use RAID 5 :: Use IP66 :: Better compression.
What does RAID 5 protect from? :: One broken disk :: Fire :: Thieves :: A deleted file :: Not a backup.
The switch has 24 PoE ports and a PoE budget of 190 W. You connect 20 cameras with 12 W. What happens? :: Some cameras stay off: 240 W are needed :: All work :: The switch gets faster :: The cameras need 24 V :: Budget.
Which PoE standard do you need for a camera with 22 W? :: 802.3at (PoE+) :: 802.3af :: None :: USB :: 25.5 W at the device.
Two pictures of the same event show times that differ by 7 minutes. What was forgotten? :: Time synchronization (NTP) :: The lens :: RAID :: IP code :: Evidence.
Where may no camera hang? :: In toilets and changing rooms :: At the gate :: In the parking area :: In the server room :: Privacy.
A PIR sensor gives alarms each afternoon at 4 pm. What is likely? :: The sun shines on it or heats the floor :: A thief comes at 4 pm :: The battery is full :: The wire is too short :: Move or shade it.
How should people cross the field of a PIR sensor so that it sees them best? :: Across the zones, not straight to it :: Straight to it :: Very slowly :: With an umbrella :: Zones change.
What is a dual technology sensor? :: PIR and microwave, both must see something :: Two PIR in two rooms :: A camera with two lenses :: A sensor for two voltages :: Fewer false alarms.
Why do cameras get their own VLAN? :: So that a hacked camera cannot reach the office network :: For better colors :: For more PoE :: Because the law of optics wants it :: Security.
What do you do first with a new camera? :: Change the standard password and update it :: Put it on the internet :: Paint it :: Delete NTP :: Security.
A customer wants 90 days of storage. What do you ask? :: Is it needed, and is it allowed (privacy)? It needs three times the disks of 30 days :: Nothing :: Which color? :: Can we use fewer pixels in the lens cap? :: Cost and law.
What does a wide-angle lens (2.8 mm) do well? :: Shows a whole room :: Reads a number plate at 40 m :: Identifies a face at 25 m :: Works without light :: About 88°.
What is video verification? :: A guard looks at the picture before he calls the police :: A test of the cable :: A password :: A backup :: Fewer false calls.
A camera has 8 MP. Is it always better than one with 2 MP at night? :: No, smaller pixels get less light :: Yes, always :: Yes, four times :: No, it has no lens :: Low light.
Which number do you write for each camera in the plan? :: Task, lens, height, direction and pixels for each meter :: Only the price :: Only the color :: Only the model :: So that it can be tested.
""")
@c.t(3)
def wid(r): f, d_, s = r.choice([2.8, 4, 6, 8, 12]), r.choice([3, 5, 8, 10, 15, 20, 30]), r.choice([5.4, 5.4, 4.8]); v = s * d_ / f; return N(r"A camera has a sensor width of ‹s› mm and a lens of ‹f› mm. How wide is the scene at ‹d_› m?", v, [s * f / d_, d_ * f / s, v / 2, d_ / f], "m", r"\(\frac{‹s›(‹d_›)}{‹f›}\) m. The answer is ‹ANS›.")
NX = [(1920, "2 MP"), (2560, "4 MP"), (3840, "8 MP")]
@c.t(3)
def pxm(r): f, d_, n_ = r.choice([2.8, 4, 6, 8, 12]), r.choice([4, 6, 8, 10, 15, 20, 30]), r.choice(NX); w = 5.4 * d_ / f; v = n_[0] / w; return N(r"‹'An' if n_[0] == 3840 else 'A'› ‹n_[1]› camera (‹n_[0]› pixels wide) has a sensor of 5.4 mm and a lens of ‹f› mm. Find the pixel density at ‹d_› m.", v, [n_[0] / d_, v * 2, v / 2, w * 100 if abs(w * 100 / v - 1) > .1 else v * 3], "px/m", r"\[W=\frac{5.4(‹d_›)}{‹f›}=‹w›\ \mathrm m\] \(\frac{‹n_[0]›}{‹w›}\) px/m. The answer is ‹ANS›.")
@c.t(3)
def dmax(r): f, n_, t = r.choice([2.8, 4, 6, 8, 12]), r.choice(NX), r.choice([("identify a stranger", 250), ("recognize a known person", 125), ("observe", 62.5), ("detect a person", 25)]); v = n_[0] * f / (t[1] * 5.4); return N(r"‹'An' if n_[0] == 3840 else 'A'› ‹n_[1]› camera (‹n_[0]› pixels wide, sensor 5.4 mm) has a lens of ‹f› mm. Up to which distance can you ‹t[0]› (‹t[1]› px/m)?", v, [v * 2, v / 2, n_[0] / t[1], v * 5.4 / 4 * 1.5], "m", r"\(\frac{‹n_[0]›(‹f›)}{‹t[1]›(5.4)}\) m. The answer is ‹ANS›.")
@c.t(3)
def lensq(r):
    F_ = [2.8, 4, 6, 8, 12]; n_, t, d_ = r.choice(NX[:2]), r.choice([("identify", 250), ("recognize", 125)]), r.choice([4, 5, 6, 8, 10, 12, 15]); x = t[1] * 5.4 * d_ / n_[0]; g = [f for f in F_ if f >= x]; assert g and x > 1.5 and all(abs(f / x - 1) > .03 for f in F_); return Mc(r"You must ‹t[0]› people (‹t[1]› px/m) at ‹d_› m with a ‹n_[1]› camera (‹n_[0]› pixels wide, sensor 5.4 mm). Which is the widest lens that works?", [f"{g[0]} mm", *[f"{f} mm" for f in F_ if f != g[0]]], r"\(f\ge\frac{‹t[1]›(5.4)(‹d_›)}{‹n_[0]›}=‹x›\) mm. Take the next larger lens: ‹g[0]› mm.")
@c.t(3)
def sto(r): n_, R_, h, D = r.choice([4, 8, 16, 32, 64]), r.choice([1.5, 2, 3, 4, 6, 8]), r.choice([10, 12, 24, 24]), r.choice([7, 14, 30, 60]); v = R_ * 3600 * h * D * n_ / 8e6; return N(r"‹n_› cameras record with ‹R_› Mbit/s each, ‹h› h a day, for ‹D› days. Find the storage.", v, [v * 8, v / n_, v / 2, v * 1.8], "TB", r"\(\frac{‹R_›(3600)(‹h›)(‹D›)(‹n_›)}{8\times10^6}\) TB. The answer is ‹ANS›.")
@c.t(3)
def raid(r): d_, s = r.choice([4, 6, 8, 10, 12, 16]), r.choice([10, 14, 20, 26, 30, 45]); m = math.ceil(s / d_ - 1e-9); v = m + 1; assert m > 1; return I(r"You need ‹s› TB in RAID 5. One disk has ‹d_› TB. How many disks do you buy (without a spare)?", v, [m, m + 2, 2 * m, m - 1], "", r"\(\left\lceil\frac{‹s›}{‹d_›}\right\rceil=‹m›\) disks for the data, plus one for the parity. The answer is ‹ANS›.")
@c.t(3)
def poe(r): n_, p, m, q = r.choice([4, 8, 12, 16, 20]), r.choice([5, 6, 7, 9, 12]), r.choice([0, 2, 4]), 20; s = n_ * p + m * q; v = 1.2 * s; return N(r"A switch feeds ‹n_› cameras with ‹p› W ‹f'and {m} moving cameras with {q} W' if m else 'each'›. Find the PoE budget with a reserve of 20%.", v, [s, n_ * p * 1.2 if m else s * 1.5, (n_ + m) * 15.4, s * .8], "W", r"\(1.2(‹n_›(‹p›)+‹m›(‹q›))\) W. The answer is ‹ANS›." if m else r"\(1.2(‹n_›)(‹p›)\) W. The answer is ‹ANS›.")
@c.t(3)
def blr(r): v0, t = r.choice([5, 10, 20, 30, 40, 60]), r.choice([25, 50, 100, 250, 500, 1000]); v = v0 / 3.6 / t * 100; return N(r"A car moves with ‹v0› km/h across the picture. The exposure time is 1/‹t› s. How far does it move during the exposure?", v, [v0 / t * 100, v * 3.6 / 10, v / 2, v * 2], "cm", r"\(\frac{‹v0›}{3.6(‹t›)}\times100\) cm. The answer is ‹ANS›.")
c.cases(3, "What is the reason or the repair: {}?", {"WDR camera": "faces at the glass entrance are dark at noon", "Longer lens": "the picture shows the whole yard, but the face at the far gate has 15 pixels", "Shorter exposure": "number plates of moving cars are blurred", "PoE budget": "the last three cameras on the switch restart when the infrared goes on", "NTP": "two cameras show different times for the same event", "Lower position": "you see only hats"}, "The answer is: {k}.")

c.module(4, "Access control and intercom", "Access control", "Open vendor guides; NFPA 101 overviews; OSDP overview", r"""
Choose reader, lock and controller for a door
Keep the way out free at any time
Compute lock power and card codes
Program the rules of a door
""", r"""
Factors :: T:Something you have (card), know (PIN) or are (finger). Two different ones = two-factor.
Cards of a 26-bit format :: N=2^{16}=65\,536\ \text{for each of the 256 site codes}
Battery of a door supply :: C=\frac{\sum I\,t}{0.8}
Errors of a biometric reader :: FAR=\frac{\text{wrong accepted}}{\text{tries of strangers}},\qquad FRR=\frac{\text{wrong rejected}}{\text{tries of owners}}
Chance of a false match with many users :: P=1-(1-FAR)^N
Time to guess a PIN :: t=\frac{10^n}{2}\,t_{try}
Throughput of an entrance :: q=\frac{60}{t}\,n
Force of a magnet lock :: T:600 lb (272 kg) is about 2700 N. Doors for the public: 600 lb. High security: 1200 lb.
Number of permissions :: T:Give rights to groups (Teacher, Guard), not to single people.
""", r"""
# 4.1 One door
!door | Parts of a controlled door. | 520
| Part | Task
| Reader | reads card, PIN, finger or phone
| **Controller** | decides, also without the network
| Lock | magnet, electric strike, motor lock
| Door contact | is the door really closed?
| **REX** (request to exit) | button or sensor inside
| Emergency release | cuts the power of the lock by hand
@Factors

# 4.2 The lock
| Lock | Without power | Use
| **Magnet lock** | open (**fail-safe**) | doors on the way out
| Electric strike, fail-secure | locked from outside, handle inside still opens | offices, server room
| Motor lock | stays | safes, main doors
@Force of a magnet lock
**Life first:** nobody may be locked in. The way out must open with one movement and without a card. The fire alarm must cut the power of all magnet locks **directly** by a relay, not only by software.

# 4.3 Codes and cards
| Card | Security
| 125 kHz proximity | bad: can be copied in seconds
| MIFARE Classic | bad: broken
| **DESFire EV2/EV3**, Seos | good: encrypted
@Cards of a 26-bit format
**Wiegand** between reader and controller sends the number open. **OSDP** (RS-485) is encrypted and sees a broken reader. Choose OSDP for new systems.
The 26 bits: 1 parity bit (even), 8 bits site code, 16 bits card number, 1 parity bit (odd).

# 4.4 Fingers and faces
@Errors of a biometric reader
A strict setting lowers FAR and raises FRR.
@Chance of a false match with many users
With 5000 users, 1:N search and FAR = 10⁻⁶, a stranger has a chance of 0.5%. A card first, then the finger (1:1), is much safer.
@Time to guess a PIN
Lock the reader for a minute after 5 wrong tries.
Biometric data are **sensitive** personal data. Ask for consent, and offer another way.

# 4.5 Rules
- **Groups and times:** teachers from 6 to 20 h, guards always.
@Number of permissions
- **Anti-passback:** a card that went in must go out before it can go in again.
- **Interlock:** door B opens only if door A is closed (bank, clean room).
- **Door held open** and **forced door** give an alarm.
- Delete the card on the last working day.

# 4.6 Power
@Battery of a door supply
where: I = current of each part ; t = time ; 0.8 = reserve
A magnet lock takes 0.25 to 0.5 A at 12 V **all the time**. Put a diode across the lock: the coil gives a high voltage when it is switched off.

# 4.7 How many entrances?
@Throughput of an entrance
where: t = seconds for one person ; n = number of lanes
| Way | Time for one person
| Card and turnstile | 2 to 3 s
| Finger | 4 to 6 s
| Guard with a list | 15 s
**Intercom:** the visitor presses, the resident sees and opens. IP intercoms use SIP, PoE and the normal network.

tip: Do it like this
- Draw each door with its parts and wires.
- Test each door: card, wrong card, button, mains off, fire signal.
- Put the controller on the **safe** side of the door.

trap:
- A fail-secure lock without a handle inside.
- The lock wire reachable from outside.
- One supply for reader and lock without a diode.
""", r"""
The power fails. What does a magnet lock do? :: It opens :: It stays closed :: It beeps for ever :: It breaks :: Fail-safe.
Which signal must open the doors of the way out at once? :: The fire alarm :: The clock :: The network :: The intercom :: By a relay, not only by software.
A server room must stay closed when the power fails, but people inside must get out. What do you choose? :: Fail-secure strike with a mechanical handle inside :: Magnet lock without a button :: No lock :: A chain :: Free exit.
Why is a 125 kHz card not secure? :: It can be copied in seconds :: It is too small :: It needs a battery :: It is too expensive :: No encryption.
Which connection between reader and controller do you choose today? :: OSDP :: Wiegand :: Analog audio :: Coax :: Encrypted and supervised.
Where do you mount the controller? :: Inside the protected area :: Outside beside the reader :: On the street :: In the reader :: Otherwise the wire opens the door.
A card and a PIN together are :: two-factor authentication :: two cards :: one factor :: biometric :: Have + know.
A PIN and a password are :: one kind of factor only :: two-factor :: three-factor :: biometric :: Both are "know".
A finger reader rejects workers with rough hands often. Which value is high? :: FRR :: FAR :: PoE :: MTBF :: False rejection.
You make the finger reader less strict. What happens? :: FRR falls and FAR rises :: Both fall :: FAR falls and FRR rises :: Nothing :: Trade-off.
An employee gives his card back through the fence to a friend. Which rule stops this? :: Anti-passback :: Interlock :: NTP :: REX :: The card is already inside.
The second door of a bank entrance opens only when the first one is closed. What is this? :: Interlock :: Anti-passback :: Fail-safe :: Wiegand :: Mantrap.
The alarm says "door forced". What happened? :: The door opened without a card or button :: The card was wrong :: The door was open too long :: The battery is low :: Contact without release.
The alarm says "door held open". What happened? :: Somebody put a chair in the door :: A card was copied :: The lock is too strong :: The reader is broken :: Too long open.
Why does a magnet lock need a diode? :: The coil gives a high voltage when it is switched off :: To make light :: To rectify the mains :: To hold more :: Protects the relay.
The network is down. What must a good controller do? :: Decide by itself with its own list :: Open all doors :: Close all doors :: Wait :: Offline mode.
An employee leaves the company today. What do you do? :: Delete his card today :: Wait until the next year :: Change all doors :: Nothing :: Rights end.
How do you manage the rights of 800 people? :: With groups and times :: One by one :: Everyone may enter all :: With paper lists :: Roles.
A finger data base was stolen. Why is this worse than stolen PINs? :: You cannot change your finger :: Fingers are longer :: PINs are secret :: It is not worse :: Sensitive data.
A visitor at the gate presses the intercom at night, and nobody hears. What is a good solution? :: Forward the call to the phone of the guard :: Remove the button :: Open always :: A louder doorbell in the street :: SIP.
200 people arrive in 10 minutes. One card lane needs 3 s for each person. Is one lane enough? :: Just: it passes 200 in 10 minutes, so take two :: Yes, easily with 1000 :: No, it passes 20 :: No, it passes 60 :: 60/3 = 20 each minute.
What does "tailgating" mean? :: A second person walks in behind the first one :: A copied card :: A broken lock :: A long cable :: Turnstile or guard.
What do you test last at each door before the handover? :: Mains off and fire signal: is the way out free? :: The color of the card :: The logo :: The length of the cable :: Life safety.
""")
@c.t(4)
def dbat(r): n_, i_, a, h = r.choice([1, 2, 4, 8]), r.choice([.25, .3, .35, .5]), r.choice([.1, .15, .2]), r.choice([2, 4, 8]); s = n_ * (i_ + a); v = s * h / .8; return N(r"A supply feeds ‹n_› ‹'door' if n_ == 1 else 'doors'›. Each one has a magnet lock with ‹i_› A and a reader with ‹a› A. It must run ‹h› h without mains. Find the battery with a reserve factor of 0.8.", v, [s * h, n_ * i_ * h / .8, s * h * .8, s / h / .8], "Ah", r"\(\frac{‹n_›(‹i_›+‹a›)(‹h›)}{0.8}\) Ah. The answer is ‹ANS›.")
@c.t(4)
def farq(r): e, n_ = r.choice([4, 5, 6]), r.choice([100, 200, 500, 1000, 2000, 5000]); p = 1 - (1 - 10.0 ** -e) ** n_; assert .0002 < p < .5; return N(r"A finger reader has FAR = \(10^{-‹e›}\) for one comparison. It searches among ‹cm(n_)› users. Find the chance that a stranger gets in at one try.", p * 100, [10.0 ** -e * 100, (1 - p) * 100, p * 10, p * 50], r"\%", r"\(\left(1-(1-10^{-‹e›})^{‹n_›}\right)\times100\). The answer is ‹ANS›.")
@c.t(4)
def errq(r): a, b, c_, d_ = r.choice([1000, 2000, 5000]), r.choice([1, 2, 3, 5]), r.choice([200, 400, 500, 800]), r.choice([4, 6, 10, 14]); k = r.random() < .5; v = (b / a if k else d_ / c_) * 100; return N(r"A test of a finger reader: strangers tried ‹cm(a)› times and got in ‹b› ‹'time' if b == 1 else 'times'›. Owners tried ‹c_› times and were rejected ‹d_› times. Find the ‹'FAR' if k else 'FRR'›.", v, [(d_ / c_ if k else b / a) * 100, (b + d_) / (a + c_) * 100, 100 - v, v * 5], r"\%", r"\(\frac{‹b if k else d_›}{‹a if k else c_›}\times100\). The answer is ‹ANS›.")
@c.t(4)
def pinq(r): n_, t = r.choice([4, 5, 6]), r.choice([2, 3, 5]); v = 10 ** n_ / 2 * t / 3600; return N(r"A PIN has ‹n_› digits. One try takes ‹t› s, and there is no lock-out. How long does an attacker need on average?", v, [v * 2, v / 60, v / t * 1.5, v * 10], "h", r"\(\frac{10^{‹n_›}}{2}(‹t›)\frac{1}{3600}\) h. The answer is ‹ANS›.")
@c.t(4)
def thr(r): t, p, m = r.choice([2, 2.5, 3, 5, 6]), r.choice([300, 500, 800, 1200, 2000]), r.choice([10, 15, 20, 30]); x = p * t / (m * 60); v = math.ceil(x - 1e-9); assert v > 1 and abs(x - round(x)) > .03; return I(r"‹cm(p)› people must enter in ‹m› minutes. One person needs ‹t› s at a lane. How many lanes do you need?", v, [v - 1, v + 2, math.ceil(p / (m * 60)) + v + 3, 2 * v], "", r"\(\frac{‹p›(‹t›)}{‹m›(60)}=‹x›\), rounded up. The answer is ‹ANS›.")
@c.t(4)
def wieg(r):
    f, n_ = r.randint(1, 255), r.randint(100, 65000); b = f"{f:08b}{n_:016b}"; k = r.random() < .5; g = f"{f:08b}" if k else f"{n_:016b}"; v = f if k else n_; return I(r"A 26-bit card sends ‹'8 bits for the site code' if k else '16 bits for the card number'›: ‹cb(g)› Find the number.", v, [int(g[::-1], 2) if int(g[::-1], 2) != v else v + 1, v + 2, v ^ (4 if k else 64), v // 2 + 1], "", r"Change the binary number to decimal: \(‹'+'.join('2^{'+str(len(g)-1-i)+'}' for i, x in enumerate(g) if x == '1')›\). The answer is ‹ANS›.".replace("‹'+'.join('2^{'+str(len(g)-1-i)+'}' for i, x in enumerate(g) if x == '1')›", "+".join("2^{" + str(len(g) - 1 - i) + "}" for i, x in enumerate(g) if x == "1")))
@c.t(4)
def drule(r):
    T_ = [("a valid card is shown at 9:00, the group may enter from 6 to 20 h, no fire", "Open for 5 s"), ("a valid card is shown at 22:00, the group may enter from 6 to 20 h, no fire", "Stay closed and log it"), ("no card is shown, and the fire alarm is active", "Stay open until the reset"), ("the button inside is pressed at 23:00, no fire", "Open for 5 s"), ("the door contact opens without a card and without the button", "Alarm: forced door"), ("the door is still open 60 s after a valid card", "Alarm: door held open")]; g = r.choice(T_); O = ["Open for 5 s", "Stay closed and log it", "Stay open until the reset", "Alarm: forced door", "Alarm: door held open"]; return Mc(r"What does a good door controller do: ‹g[0]›?", [g[1], *[o for o in O if o != g[1]]], r"The right action is: ‹g[1]›.")
@c.t(4)
def lockq(r): V, i_, n_ = r.choice([12, 24]), r.choice([.25, .3, .5]), r.choice([4, 10, 20, 50]); v = V * i_ * n_ * 8760 / 1000; k = r.random() < .5; return N(r"‹n_› magnet locks take ‹i_› A at ‹V› V all year. Find their energy in one year.", v, [v / 24, v / n_ if n_ > 1 else v * 2, v * 2, v / 365 * 12], "kWh", r"\(\frac{‹V›(‹i_›)(‹n_›)(8760)}{1000}\) kWh. The answer is ‹ANS›.")
c.cases(4, "Which word fits: {}?", {"Fail-safe": "the door opens when the power fails", "Fail-secure": "the door stays locked from outside when the power fails", "Anti-passback": "a card cannot go in two times without going out", "Interlock": "the second door waits until the first one is closed", "REX": "a button or sensor inside opens the door", "OSDP": "an encrypted line between reader and controller", "Tailgating": "a second person slips in behind the first one"}, "The word is: {k}.")

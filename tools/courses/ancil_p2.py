from ancil_core import *

c.module(5, "Public address and sound systems", "Public address", "Open notes on sound systems; NFPA 72 for voice evacuation", r"""
Compute the sound level at a listener
Place ceiling speakers on a plan
Design a 70 or 100 V line and the amplifier
Fight echo and feedback
""", r"""
Level of a speaker :: L=S+10\log_{10}P-20\log_{10}d
Level of n equal sources :: L_n=L_1+10\log_{10}n
Power for a wanted level :: P=10^{(L-S+20\log_{10}d)/10}
Circle of a ceiling speaker :: D=2(h-h_{ear})\tan\frac{\alpha}{2}
Number of ceiling speakers :: n=\left\lceil\frac{L}{s}\right\rceil\left\lceil\frac{W}{s}\right\rceil
Impedance of a speaker tap :: Z=\frac{V^2}{P}
Size of the amplifier :: P_A\ge1.25\sum P_i
Loss on the speaker line :: \text{loss}=20\log_{10}\frac{Z_L+R_w}{Z_L}
Reverberation time (Sabine) :: RT_{60}=\frac{0.161\,V}{A}
Delay between speakers :: t=\frac{d}{343}
""", r"""
# 5.1 The chain
!pachain | From the voice to the ear. | 540
Microphone (some mV) → **mixer** with priority → processor (filter, delay) → **amplifier** → line → speakers. Emergency messages have the highest priority and override all volume controls.

# 5.2 How loud?
@Level of a speaker
where: S = sensitivity: dB at 1 m with 1 W ; P = power in W ; d = distance in m
Two times the power: +3 dB. Two times the distance: −6 dB outside, less inside.
@Level of n equal sources
@Power for a wanted level
| Place | Noise | Wanted level
| Office | 50 dBA | 60 to 65
| Store, lobby | 60 dBA | 70 to 75
| Station, canteen | 75 dBA | 85 to 90
Speech should be 10 to 15 dB above the noise.
ex: 90 dB speaker (1 W, 1 m), 6 W, listener at 2 m
$ L&=90+10\log_{10}6-20\log_{10}2=91.8\ \mathrm{dB}
ans: loud enough for a noisy canteen

# 5.3 Ceiling speakers
!ceiling | Ceiling speakers cover circles at ear height. | 500
@Circle of a ceiling speaker
where: h = ceiling height ; h_{ear} = 1.2 m (sitting) or 1.6 m (standing) ; \alpha = coverage angle, often 90° for speech
@Number of ceiling speakers
where: L, W = size of the room ; s = spacing. For good speech, s = 0.7D. For background music, s = D
Many small speakers near the people are better than a few loud ones far away.
ex: 14 m × 9 m, ceiling 3 m, sitting, 90°
$ D&=2(3-1.2)\tan45^\circ=3.6\ \mathrm m
$ s&=0.7(3.6)=2.52\ \mathrm m
$ n&=6(4)=24
ans: 24 speakers for good speech. With s = D for music only: 4(3) = 12

# 5.4 The 70 V and 100 V line
A long 8 Ω cable loses much power. So the amplifier gives 70 or 100 V, and each speaker has a small transformer with **taps** (1.5, 3, 6, 10 W). All speakers are in **parallel**. You only add the watts.
@Impedance of a speaker tap
@Size of the amplifier
@Loss on the speaker line
where: Z_L = impedance of all speakers together ; R_w = resistance of both wires
Keep the loss below 0.5 dB (10%).

# 5.5 The room
@Reverberation time (Sabine)
where: V = volume in m³ ; A = absorption: area times coefficient, in m²
| Room | Good RT60
| Classroom | 0.6 s
| Hall for speech | 1 s
| Church | 2 s and more: speech is difficult
More power does not help against echo. Add **absorption**, or point the speakers to the people and not to the walls. The number for clear speech is **STI**: at least 0.5.

# 5.6 Feedback and delay
**Feedback** (howling): microphone → speaker → microphone. Repair: microphone near the mouth, speakers in front of the microphone line, fewer open microphones, narrow filters.
@Delay between speakers
Speakers in the back of a hall must wait, so that the first sound comes from the front. Add 10 to 15 ms more (Haas effect).

tip: Do it like this
- Two lines (A and B) in turns: when one fails, the room still hears.
- Label the zones: "2F corridor".
- Measure the finished line with an impedance meter **before** you connect the amplifier.

trap:
- An 8 Ω speaker connected directly to a 100 V line.
- The sum of the taps larger than the amplifier.
- Speakers with mixed polarity: the bass disappears between them.
""", r"""
Why do large buildings use a 100 V line? :: Less current, so less loss in long cables :: More bass :: It is safer to touch :: It needs no amplifier :: P = V·I.
How do you add speakers on a 100 V line? :: Add their tap powers in watts :: Add their ohms :: Multiply their ohms :: Count the cables :: Parallel.
Ten speakers with 6 W taps and one amplifier of 60 W. Is this good? :: No, take 75 W or more :: Yes, exactly :: Yes, 30 W is enough :: No, take 600 W :: 25% reserve.
An 8 Ω speaker without a transformer is connected to a 100 V line. What happens? :: It takes 1250 W and burns :: Nothing :: It is a little louder :: It is quiet :: 100²/8.
You double the power of a speaker. How much louder is it? :: 3 dB :: 6 dB :: 10 dB :: Two times as loud for the ear :: 10 log 2.
What does the ear hear as "two times as loud"? :: About +10 dB :: +1 dB :: +3 dB :: +100 dB :: Ten times the power.
You go from 2 m to 8 m away from a speaker outside. How much does the level fall? :: 12 dB :: 6 dB :: 4 dB :: 24 dB :: Two times 6 dB.
A church has much echo. The priest is not understood. What helps? :: Speakers near the people that point to them, and absorption :: More power :: A louder priest :: A longer cable :: Direct sound.
The system howls when the speaker walks in front of the loudspeakers. What is it? :: Feedback :: Reverberation :: Voltage drop :: Haas effect :: Loop gain above 1.
What is the first repair against feedback? :: Microphone nearer to the mouth and less gain :: More gain :: A second microphone :: A longer room :: More direct voice.
People in the back row hear every word two times. What is missing? :: Delay for the speakers in the back :: More power in front :: A second amplifier :: Another cable color :: d/343.
How long does sound need for 34 m? :: About 100 ms :: 1 ms :: 10 ms :: 1 s :: 34/343.
A fire message and background music come at the same time. What must happen? :: The message has priority, and the music stops :: Both play :: The music is louder :: The message waits :: Priority.
Somebody turned the volume of his office to zero. Must the fire message be heard there? :: Yes, the emergency relay goes around the volume control :: No :: Only on weekdays :: Only by phone :: 24 V relay.
One speaker of a pair is connected with changed wires. What do you hear between both? :: Little bass :: More bass :: Nothing at all :: Howling :: They work against each other.
What does STI measure? :: How well speech is understood :: The power of the amplifier :: The length of the line :: The color of the speaker :: 0 to 1.
How high are the ears of sitting people? :: About 1.2 m :: 0.5 m :: 1.6 m :: 2 m :: For the coverage circle.
A low ceiling of 2.6 m: do you need more or fewer ceiling speakers than at 4 m? :: More, the circles are smaller :: Fewer :: The same :: None :: D = 2(h − 1.2).
Which speaker do you choose for a parking area outside? :: Horn speaker, IP66 :: Ceiling speaker :: Studio monitor :: Headphones :: Loud and weatherproof.
Why do you connect the speakers of a corridor in turns to line A and line B? :: One broken line leaves every second speaker on :: It is louder :: It saves cable :: For stereo :: Safety.
The line measures 50 Ω at 100 V. How much power do the speakers take? :: 200 W :: 50 W :: 2 W :: 5000 W :: 100²/50.
The line should have 100 Ω, but you measure 3 Ω. What do you do? :: Search for the short circuit before you connect the amplifier :: Switch it on :: Add speakers :: Use a larger amplifier :: Protects the amplifier.
Where is absorption in a room? :: Curtains, carpets, acoustic tiles, people :: Glass and tiles :: Concrete :: Steel doors :: Soft things.
""")
@c.t(5)
def splq(r): s, P, d_ = r.choice([86, 88, 90, 92, 95, 105]), r.choice([1.5, 3, 6, 10, 15, 30]), r.choice([2, 3, 4, 5, 8, 10, 20]); v = spl(s, P, d_); return N(r"A speaker has ‹s› dB (1 W, 1 m) and gets ‹P› W. Find the level at ‹d_› m (no echo).", v, [s + 10 * math.log10(P), s + 10 * math.log10(P) - 10 * math.log10(d_), s - 20 * math.log10(d_), s + P - d_ if abs(s + P - d_ - v) > 1 else v + 9], "dB", r"\(‹s›+10\log_{10}‹P›-20\log_{10}‹d_›\) dB. The answer is ‹ANS›.")
@c.t(5)
def pwl(r): s, L_, d_ = r.choice([88, 90, 92, 105]), r.choice([75, 80, 85, 90, 95]), r.choice([3, 5, 8, 10, 15, 20]); v = 10 ** ((L_ - s + 20 * math.log10(d_)) / 10); assert .2 < v < 500; return N(r"A speaker has ‹s› dB (1 W, 1 m). You need ‹L_› dB at ‹d_› m. Find the power.", v, [10 ** ((L_ - s + 10 * math.log10(d_)) / 10), v * 2, v / 2, 10 ** ((L_ - s + 20 * math.log10(d_)) / 20) if abs(v - 1) > .3 else v * 5], "W", r"\[10\log_{10}P=‹L_›-‹s›+20\log_{10}‹d_›=‹10*math.log10(v)›\] \(10^{‹math.log10(v)›}\) W. The answer is ‹ANS›.")
@c.t(5)
def clg(r): h, e, a = r.choice([2.6, 2.8, 3, 3.5, 4, 5]), r.choice([(1.2, "sitting"), (1.6, "standing")]), r.choice([90, 90, 100, 120]); v = 2 * (h - e[0]) * math.tan(math.radians(a / 2)); return N(r"A ceiling speaker hangs at ‹h› m and covers ‹a›°. The people are ‹e[1]› (ear height ‹e[0]› m). Find the diameter of the covered circle.", v, [v / 2, 2 * h * math.tan(math.radians(a / 2)), v * 1.5, h - e[0] if abs(v / 2 - h + e[0]) > .05 else v * .7], "m", r"\(2(‹h›-‹e[0]›)\tan‹a/2›^\circ\) m. The answer is ‹ANS›.")
@c.t(5)
def ncl(r): a, b, D, k = r.choice([8, 10, 12, 15, 20, 24]), r.choice([6, 8, 9, 12, 15]), r.choice([2.8, 3.6, 4, 5]), r.choice([(1, "background music (s = D)"), (.7, "good speech (s = 0.7D)")]); s = D * k[0]; n1, n2 = math.ceil(a / s - 1e-9), math.ceil(b / s - 1e-9); v = n1 * n2; return I(r"A room has ‹a› m × ‹b› m. One ceiling speaker covers a circle of D = ‹D› m. How many speakers do you need for ‹k[1]›?", v, [math.ceil(a * b / (pi * D * D / 4)) if math.ceil(a * b / (pi * D * D / 4)) != v else v + 5, v + n2 + 1, max(1, v - n1), 2 * v], "", r"\[s=‹s›\ \mathrm m\] \(\left\lceil\frac{‹a›}{‹s›}\right\rceil\left\lceil\frac{‹b›}{‹s›}\right\rceil=‹n1›(‹n2›)\). The answer is ‹ANS›.")
@c.t(5)
def lin(r): V, n_, P = r.choice([70, 100]), r.choice([6, 8, 10, 12, 20, 30]), r.choice([1.5, 3, 6, 10]); k = r.randint(0, 2); W_ = n_ * P; return [N(r"A ‹V› V line has ‹n_› speakers with ‹P› W taps. Find the smallest amplifier with a reserve of 25%.", 1.25 * W_, [W_, W_ * 2, P * 1.25, W_ / 1.25], "W", r"\(1.25(‹n_›)(‹P›)\) W. The answer is ‹ANS›."), N(r"A ‹V› V line has ‹n_› speakers with ‹P› W taps. Which impedance do you measure at the start of the line?", V * V / W_, [V * V / P, V / W_, 8 / n_, V * V / W_ * 2], "Ω", r"\(\frac{‹V›^2}{‹n_›(‹P›)}\) Ω. The answer is ‹ANS›."), N(r"A ‹V› V line has ‹n_› speakers with ‹P› W taps. Find the current at full power.", W_ / V, [V / W_ * 10 if abs(V / W_ * 10 - W_ / V) > .02 else 7, W_ / V / 2, P / V, W_ / V * 1.8], "A", r"\(\frac{‹n_›(‹P›)}{‹V›}\) A. The answer is ‹ANS›.")][k]
@c.t(5)
def rt(r): a, b, h, al = r.choice([8, 10, 15, 20]), r.choice([6, 8, 10, 12]), r.choice([3, 4, 6]), r.choice([.05, .1, .2, .3]); V, S_ = a * b * h, 2 * (a * b + a * h + b * h); v = .161 * V / (S_ * al); return N(r"A room has ‹a› m × ‹b› m × ‹h› m. All surfaces together have a mean absorption of ‹al›. Find the reverberation time.", v, [.161 * V / S_, v * 2, .161 * V * al / 10, v / 3], "s", r"\[V=‹V›\ \mathrm{m^3},\quad S=2(‹a›(‹b›)+‹a›(‹h›)+‹b›(‹h›))=‹S_›\ \mathrm{m^2}\] \(\frac{0.161(‹V›)}{‹S_›(‹al›)}\) s. The answer is ‹ANS›.")
@c.t(5)
def dly(r): d_ = r.choice([8, 12, 17, 20, 25, 30, 40, 50]); k = r.random() < .5; v = d_ / 343 * 1e3; return N(r"A second speaker hangs ‹d_› m behind the first one. Which delay ‹'makes both sounds arrive together' if k else 'do you set, if you add 12 ms, so that the sound seems to come from the front'›?", v + (0 if k else 12), [v / 2 + (0 if k else 12), v if not k else v + 40, d_ * 343 / 1e3 + (0 if k else 12), v * 2], "ms", r"\(\frac{‹d_›}{343}\times1000‹'' if k else '+12'›\) ms. The answer is ‹ANS›.")
@c.t(5)
def llos(r): V, W_, L_, w = r.choice([70, 100]), r.choice([60, 100, 120, 200]), r.choice([50, 100, 150, 200]), r.choice([(18, .82), (16, 1.31), (14, 2.08)]); Z, R_ = V * V / W_, 2 * .0172 * L_ / w[1]; v = 20 * math.log10((Z + R_) / Z); return N(r"A ‹V› V line feeds ‹W_› W over ‹L_› m of ‹w[0]› AWG (‹w[1]› mm², ρ = 0.0172 Ω·mm²/m). Find the loss in dB with all speakers at the end.", v, [v / 2, 20 * math.log10((8 + R_) / 8), v * 2, R_], "dB", r"\[Z_L=\frac{‹V›^2}{‹W_›}=‹Z›\ \Omega,\quad R_w=\frac{2(0.0172)(‹L_›)}{‹w[1]›}=‹R_›\ \Omega\] \(20\log_{10}\frac{‹Z›+‹R_›}{‹Z›}\) dB. The answer is ‹ANS›.")
c.cases(5, "What is the reason or the repair: {}?", {"Feedback": "a loud tone grows when the microphone comes near the speaker", "Delay": "the last rows hear each word two times", "Absorption": "the empty hall with tiles sounds like a cave", "Overloaded amplifier": "the sound is distorted since somebody added 15 speakers to the line", "Changed polarity": "the bass disappears in the middle between two speakers"}, "The answer is: {k}.")

c.module(6, "Structured cabling", "Cabling", "TIA-568, TIA-569, TIA-606 overviews; Philippine Electronics Code Book 1", r"""
Know the parts from the socket to the rack
Count sockets, cables, boxes and ports
Size conduits and trays
Test and label a cable
""", r"""
Length limits :: \text{permanent link}\le90\ \mathrm m,\qquad \text{channel}\le100\ \mathrm m
Mean cable length :: \bar L=\frac{L_{min}+L_{max}}{2}\times1.1+\text{slack}
Runs from one box :: k=\left\lfloor\frac{305}{\bar L}\right\rfloor
Boxes of cable :: n=\left\lceil\frac{\text{runs}}{k}\right\rceil
Fill of a conduit :: \text{fill}=\frac{n\,d^2}{D^2}\le0.40
Cables in a conduit :: n=\left\lfloor\frac{0.40\,D^2}{d^2}\right\rfloor
Smallest bend :: r\ge4\,d
Rack units :: 1\,U=44.45\ \mathrm{mm}
Fiber or copper :: T:More than 90 m, between buildings or between floors with much traffic: fiber.
Insertion loss of a link :: IL=\frac{a\,L}{100}+n_c\,L_c
""", r"""
# 6.1 The parts
!scs | From the entrance to the work area. | 540
| Part | What it is
| Entrance facility | the provider comes in
| Equipment room (**MDF**) | main rack: servers, core switch
| Backbone | vertical, mostly fiber
| Telecom room (**IDF**) | rack on each floor
| **Horizontal cable** | from the IDF to the socket, a star
| Work area | socket and patch cable
Rule of thumb: one telecom room for each floor, and one more for each 1000 m² of floor.
@Length limits
Permanent link: only the fixed cable. The other 10 m are for the patch cables.
@Fiber or copper

# 6.2 Which cable?
| Category | Bandwidth | Speed
| Cat 5e | 100 MHz | 1 Gbit/s, 2.5 Gbit/s
| **Cat 6** | 250 MHz | 1 Gbit/s at 100 m, 10 Gbit/s to about 55 m
| **Cat 6A** | 500 MHz | 10 Gbit/s at 100 m
UTP = no shield. F/UTP = foil, for places with interference: earth the shield. The jacket: **LSZH** or CMP/CMR, which does not feed a fire.
**T568A or T568B:** both are good, but use the same one at both ends.
| Pin | T568B
| 1, 2 | white-orange, orange
| 3, 6 | white-green, green
| 4, 5 | blue, white-blue
| 7, 8 | white-brown, brown

# 6.3 Count
Two sockets for each work place (about 5 to 10 m²), one for each access point, camera, printer. Each socket has its **own** cable to the rack.
@Mean cable length
where: 1.1 = 10% for corners ; slack = 3 to 5 m for the rack and the socket
@Runs from one box
where: 305 = meters in one box (1000 ft)
@Boxes of cable
**Do not** divide the total length by 305: the rest of each box is too short for a run.
ex: 60 sockets, shortest run 12 m, longest 62 m, slack 4 m
$ \bar L&=37(1.1)+4=44.7\ \mathrm m
$ k&=\left\lfloor\frac{305}{44.7}\right\rfloor=6
$ n&=\left\lceil\frac{60}{6}\right\rceil=10
ans: 10 boxes

# 6.4 Way of the cable
@Fill of a conduit
where: d = outer diameter of a cable, Cat 6: 6.0 mm, Cat 6A: 7.5 mm ; D = inner diameter of the conduit
@Cables in a conduit
@Smallest bend
- Not more than 30 m between pull boxes, and not more than two 90° bends.
- Pull with less than 110 N (25 lb).
- **Distance to power cables:** 5 cm and more, 30 cm to fluorescent lights and motors. Cross them at 90°.
- Close holes in fire walls with **firestop**.

# 6.5 The rack
@Rack units
Fiber at the top, then patch panels and switches in turns, servers and UPS at the bottom. Leave 30% free. Earth the rack.

# 6.6 Test and label
| Test | Finds
| Wire map | open, short, crossed, **split pair**
| Length | too long
| NEXT | bad crimping, untwisted pairs
| Return loss | crushed cable, sharp bend
@Insertion loss of a link
where: a = loss of the cable in dB for 100 m ; n_c, L_c = number and loss of the connectors
Untwist the pairs less than 13 mm. Label both ends: **2F-A-24** = second floor, panel A, port 24. Give the test report to the owner.

tip: Do it like this
- Put the telecom room in the middle of the floor.
- Pull two cables where you need one.
- Take a photo before you close the ceiling.

trap:
- A cable of 105 m: "it works" today, with errors tomorrow.
- Staple guns and tight cable ties.
- A star of switches under desks in place of cables.
""", r"""
What is the longest fixed horizontal cable? :: 90 m :: 100 m :: 55 m :: 305 m :: 10 m are for patch cables.
A socket is 120 m away from the rack. What do you do? :: Fiber or a second telecom room :: Cat 6A copper with 120 m :: Two cables in parallel :: A thinner cable :: Limit 100 m.
Which cable do you choose for 10 Gbit/s over 90 m? :: Cat 6A :: Cat 5e :: Cat 6 :: Telephone wire :: 500 MHz.
Which topology does horizontal cabling use? :: Star: each socket has its own cable :: Bus :: Ring :: Daisy chain :: To the IDF.
One end of a cable is T568A and the other end T568B. What is it? :: A crossover cable: wrong here :: Correct :: A fiber :: A shielded cable :: Use the same at both ends.
The wire map shows all pins right, but NEXT is terrible. What is likely? :: A split pair :: Too short :: Too thick :: Wrong color of the jacket :: 1-2 and 3-6 must be pairs.
How far may you untwist the pairs at the socket? :: Less than 13 mm :: 5 cm :: 10 cm :: 1 m :: Near-end crosstalk.
How much of a conduit may be filled with many cables? :: 40% :: 100% :: 75% :: 10% :: Heat and pulling.
A data cable runs 20 m beside a 230 V cable in the same tray. What do you do? :: Separate them, at least 5 cm or a metal divider :: Tie them together :: Nothing :: Use a longer cable :: Interference and safety.
How do data and power cables cross? :: At 90° :: In parallel :: In a spiral :: Never :: Small coupling.
A cable goes through a fire wall. What do you do with the hole? :: Close it with firestop material :: Leave it open :: Close it with paper :: Paint it :: Stops smoke and fire.
What connects the telecom rooms of the floors? :: The backbone, mostly fiber :: Horizontal cable :: Patch cables of 200 m :: Wi-Fi only :: MDF to IDF.
Why do two buildings need fiber and not copper? :: Distance, and different earth potentials and lightning :: Color :: Copper is too fast :: Fiber gives PoE :: Isolation.
Where is the best place for the telecom room of a floor? :: In the middle :: In the farthest corner :: In the toilet :: On the roof :: Short runs.
How many U has a rack of 2 m, about? :: 42 :: 20 :: 100 :: 10 :: 42 · 44.45 mm = 1.87 m.
60 runs with 45 m each. Why are 2700/305 = 9 boxes not enough? :: The rest of each box is too short for a run :: The boxes are too light :: Cables grow :: 45 m is not allowed :: 6 runs for each box.
A label says 3F-B-07. What does it mean? :: Third floor, panel B, port 7 :: 3 fibers, 7 m :: Year 2007 :: Three failures :: TIA-606 idea.
Why do you give 30% free space in the rack? :: For growth and air :: For the cat :: For the weight :: It is cheaper :: Later changes.
An office uses a small switch under each desk because there are too few sockets. What is the risk? :: Loops, failures and no overview :: More speed :: Better security :: Less noise :: Plan two sockets.
What does the jacket mark LSZH mean? :: Little smoke and no halogen in a fire :: Longer signal range :: Low speed :: A shield :: Safer in buildings.
Which test proves that a Cat 6 link is really Cat 6? :: Certification with NEXT, return loss and length :: A ping :: A lamp test :: Looking at it :: Field certifier.
A cable tie is so tight that the cable is flat. What gets worse? :: Return loss and NEXT :: The color :: The voltage of the mains :: Nothing :: Geometry of the pairs.
How many sockets do you plan for one work place? :: At least two :: None :: One for ten people :: Ten :: Computer and phone or reserve.
""")
def boxes(n, a, b, s): m = (a + b) / 2 * 1.1 + s; k = int(305 // m); return m, k, math.ceil(n / k)
@c.t(6)
def boxq(r): n_, a, b, s = r.choice([24, 36, 48, 60, 80, 96, 120, 150]), r.choice([6, 8, 10, 12, 15]), r.choice([40, 50, 62, 70, 80]), r.choice([3, 4, 5]); m, k, v = boxes(n_, a, b, s); w = math.ceil(n_ * m / 305); return I(r"A floor has ‹n_› sockets. The shortest run is ‹a› m, the longest ‹b› m. Add 10% for corners and ‹s› m of slack to the mean. How many boxes of 305 m do you buy?", v, [w if w != v else v + 1, v + 2, math.ceil(n_ * b / 305) if math.ceil(n_ * b / 305) != v else v + 3, max(1, v // 2)], "", r"\[\bar L=\frac{‹a›+‹b›}{2}(1.1)+‹s›=‹m›\ \mathrm m,\quad k=\left\lfloor\frac{305}{‹m›}\right\rfloor=‹k›\] \(\left\lceil\frac{‹n_›}{‹k›}\right\rceil\). The answer is ‹ANS›.")
CD = [(21, "20 mm"), (27, "25 mm"), (35, "32 mm"), (41, "40 mm"), (53, "50 mm")]
@c.t(6)
def cond(r): D, d_ = r.choice(CD), r.choice([(6.0, "Cat 6"), (7.5, "Cat 6A"), (5.4, "Cat 5e")]); x = .4 * D[0] ** 2 / d_[0] ** 2; v = int(x); assert v >= 2 and x - v > .02; return I(r"A conduit has an inner diameter of ‹D[0]› mm. How many ‹d_[1]› cables (‹d_[0]› mm) may it hold with a fill of 40%?", v, [int(D[0] ** 2 / d_[0] ** 2), v + 2, max(1, v // 2), int(D[0] / d_[0]) if int(D[0] / d_[0]) not in (v, v + 2, max(1, v // 2)) else v + 5], "", r"\(\left\lfloor\frac{0.40(‹D[0]›)^2}{‹d_[0]›^2}\right\rfloor=\lfloor‹x›\rfloor\). The answer is ‹ANS›.")
@c.t(6)
def fil(r): D, d_, n_ = r.choice(CD), r.choice([(6.0, "Cat 6"), (7.5, "Cat 6A")]), r.choice([3, 4, 6, 8, 10, 14]); v = n_ * d_[0] ** 2 / D[0] ** 2 * 100; assert 8 < v < 95; return N(r"‹n_› ‹d_[1]› cables (‹d_[0]› mm) lie in a conduit with an inner diameter of ‹D[0]› mm. Find the fill.", v, [n_ * d_[0] / D[0] * 100, v / 2, v * pi / 4, 100 - v if abs(100 - 2 * v) > 4 else 12], r"\%", r"\(\frac{‹n_›(‹d_[0]›)^2}{‹D[0]›^2}\times100\). The answer is ‹ANS›.")
@c.t(6)
def ports(r): s, a, cm_, g, p = r.choice([40, 60, 85, 110, 150]), r.choice([4, 6, 8]), r.choice([4, 8, 12]), r.choice([10, 20, 25]), r.choice([24, 48]); t = s + a + cm_; x = t * (1 + g / 100) / p; v = math.ceil(x - 1e-9); assert v > 1; return I(r"A floor has ‹s› sockets, ‹a› access points and ‹cm_› cameras. You keep ‹g›% spare. How many patch panels with ‹p› ports do you need?", v, [v - 1, v + 1, t // 10 if t // 10 not in (v, v - 1, v + 1) else v + 4, v * 2 + 1], "", r"\(\frac{(‹s›+‹a›+‹cm_›)(‹1+g/100›)}{‹p›}=‹x›\), rounded up. The answer is ‹ANS›.")
@c.t(6)
def lnk(r): L_, a, n_, l = r.choice([45, 60, 75, 85, 90]), r.choice([19.8, 21.3, 31.1]), r.choice([2, 3, 4]), r.choice([.2, .3, .4]); v = a * L_ / 100 + n_ * l; return N(r"A cable has ‹a› dB of loss for 100 m at the highest frequency. The link has ‹L_› m and ‹n_› connectors with ‹l› dB. Find the insertion loss.", v, [a + n_ * l, a * L_ / 100, v + 3, v / 2], "dB", r"\(\frac{‹a›(‹L_›)}{100}+‹n_›(‹l›)\) dB. The answer is ‹ANS›.")
@c.t(6)
def lim(r):
    f, p = r.choice([62, 75, 84, 88, 92, 95]), r.choice([3, 5, 8, 10, 14]); ok = f <= 90 and f + p <= 100; w = "both limits are kept" if ok else "the fixed cable is longer than 90 m" if f > 90 else "the channel is longer than 100 m"; O = ["Yes: both limits are kept", "No: the fixed cable is longer than 90 m", "No: the channel is longer than 100 m", "Yes: only the speed counts"]; g = ("Yes: " if ok else "No: ") + w; return Mc(r"A link has ‹f› m of fixed cable and ‹p› m of patch cables in total. Is it allowed?", [g, *[o for o in O if o != g]], r"Fixed cable: ‹f› m (limit 90 m). Channel: \(‹f›+‹p›=‹f+p›\) m (limit 100 m).")
@c.t(6)
def rku(r): p, s, v0, u = r.choice([2, 3, 4, 6]), r.choice([2, 3, 4]), r.choice([1, 2]), r.choice([2, 3, 4]); t = p + s + p + v0 * 2 + u; k = r.random() < .5; return I(r"A rack gets ‹p› patch panels (1U), ‹p› cable managers (1U), ‹s› switches (1U), ‹v0› ‹'server' if v0 == 1 else 'servers'› (2U each) and a UPS with ‹u›U. How many U are used?", t, [t - p, t + 2, t - v0, t * 2], "", r"\(‹p›+‹p›+‹s›+2(‹v0›)+‹u›\). The answer is ‹ANS›.") if k else N(r"A rack has ‹t› U in use. How high is this equipment?", t * 4.445, [t * 4, t * 5, t * 44.45, t * 1.9], "cm", r"\(‹t›(4.445)\) cm. The answer is ‹ANS›.")
@c.t(6)
def wmap(r):
    T_ = [("1-1, 2-2, 3-3, 6-6, 4-4, 5-5, 7 open, 8-8", "Wire 7 is broken or not pressed down"), ("1-3, 2-6, 3-1, 6-2, 4-4, 5-5, 7-7, 8-8", "One end is T568A and the other T568B"), ("1-1, 2-2, 3-3, 6-6, 4-4, 5-5, 7-8, 8-7", "The two wires of the brown pair are changed"), ("all pins right, but pins 3 and 4 use one twisted pair", "Split pair"), ("1-1, 2-2 connected together, others right", "Short circuit between 1 and 2")]; g = r.choice(T_); return Mc(r"A tester shows: ‹cb(g[0])› What is the fault?", [g[1], *[t[1] for t in T_ if t != g]], r"‹g[1]›.")
c.cases(6, "What do you choose: {}?", {"Single-mode fiber": "a link of 300 m between two buildings", "Cat 6A": "10 Gbit/s to a workplace 80 m away", "Cat 6": "normal office sockets with 1 Gbit/s", "Second telecom room": "many sockets are 110 m away from the rack", "Shielded cable": "a socket beside a large welding machine", "Firestop": "a hole with cables in a fire wall"}, "Choose: {k}.")

c.module(7, "Building automation and BMS", "Building automation", "Open notes on BACnet, Modbus, DALI and HVAC control", r"""
Know the levels and languages of a BMS
Make a point list
Program schedules and control logic
Compute saved energy and money
""", r"""
Points of a system :: n=n_{AI}+n_{AO}+n_{DI}+n_{DO}
Cooling power :: Q=4.19\,\dot m\,\Delta T\ \mathrm{kW}
Refrigeration ton :: 1\ \mathrm{TR}=3.517\ \mathrm{kW}=12\,000\ \mathrm{BTU/h}
Efficiency of cooling :: COP=\frac{Q}{P}
Fan with variable speed :: \frac{P_2}{P_1}=\left(\frac{n_2}{n_1}\right)^3
Lamps for a room :: n=\frac{E\,A}{\Phi\,UF\,MF}
Saved energy :: \Delta E=P\,(t_1-t_2)
Payback time :: t=\frac{\text{cost}}{\text{savings each year}}
Hysteresis :: T:On above the set point + h, off below the set point − h. In between: no change.
Demand charge :: \text{cost}=P_{max}\times\text{price for each kW}
""", r"""
# 7.1 Three levels
!bms | Field, automation and management level. | 520
| Level | Devices | Language
| Management | server, screens, reports | BACnet/IP, web
| Automation | controllers (DDC) | **BACnet** MS/TP, IP
| Field | sensors, valves, lamps, meters | **Modbus**, DALI, KNX, 0 to 10 V, 4 to 20 mA
Each controller works alone when the server is off.

# 7.2 The point list
Every signal is a **point**:
| Kind | Example
| AI | room temperature, CO₂, power meter
| AO | valve 0 to 100%, fan speed
| DI | fan runs (status), filter dirty, door open
| DO | fan on/off, light relay
@Points of a system
The list gives the controllers, the cables, the screens and the price. Add 20% spare points. **Command and status are two points:** a DO switches the fan, and a DI proves that it runs.

# 7.3 Air conditioning
In the tropics, cooling takes about half of the energy of an office.
@Cooling power
where: \dot m = water in kg/s ; \Delta T = difference in and out, in K
@Refrigeration ton
@Efficiency of cooling
@Fan with variable speed
80% speed needs only 51% of the power. This is why fans and pumps get a **VFD**.
@Hysteresis
**CO₂ control:** outside air only as needed. Below 1000 ppm is good air.

# 7.4 Light
@Lamps for a room
where: E = wanted light in lux ; A = area ; \Phi = lumens of one lamp ; UF = part that reaches the desk, 0.5 to 0.7 ; MF = 0.8 for dust and age
| Room | Lux
| Corridor | 100
| Classroom, office | 300 to 500
| Drawing, laboratory | 500 to 750
**DALI:** one pair of wires, 64 lamps, each with its own address. Use presence sensors, daylight sensors and schedules.
ex: classroom 9 m × 7 m, 400 lux, lamps with 3600 lm, UF = 0.6, MF = 0.8
$ n&=\frac{400(63)}{3600(0.6)(0.8)}=14.6
ans: 15 lamps, or better 3 rows of 5

# 7.5 Rules that save money
| Rule | Saves
| Off when nobody is there | 20 to 40% of light
| Set point 25 °C and not 22 °C | about 6% of cooling for each °C
| Start at the best time, not at 5 am | 5 to 10%
| Variable speed | up to 50% of fans and pumps
| Limit the peak | demand charge
@Saved energy
@Payback time
@Demand charge
**Limit the peak:** do not start all machines at 8:00. Start them one after the other.

# 7.6 Together with other systems
| Event | Actions
| Fire alarm | air handlers off, smoke fans on, doors open, lifts down
| Last person leaves | light off, air to 28 °C, cameras on motion
| Water in the server room | alarm to the phone, valve closed
Fire functions are wired directly. A BMS may **show** a fire, but it must not be the only way to act.
**Security:** BMS networks were made without passwords. Own VLAN, no direct internet, updates.

tip: Do it like this
- Write the logic in words first: "If … and … then …".
- Trend everything for two weeks. Then change the set points.
- Give people a button for 2 hours more.

trap:
- Heating and cooling at the same time: no dead band.
- A controller that nobody can change after the installer has left.
- "On" on the screen only because the command is on.
""", r"""
The screen shows "fan on", but the room is hot. The belt is broken. What is missing? :: A status input from a current or pressure switch :: A second command :: A larger screen :: More memory :: Command is not proof.
Which kind of point is a room temperature sensor? :: AI :: AO :: DI :: DO :: Analog value in.
Which kind of point is a valve from 0 to 100%? :: AO :: AI :: DI :: DO :: Analog value out.
Which kind of point is the contact "filter dirty"? :: DI :: AI :: AO :: DO :: On or off, in.
Which language do building controllers of different makers use? :: BACnet :: HDMI :: USB :: Wiegand :: ISO 16484-5.
Which system gives each lamp its own address? :: DALI :: Modbus TCP :: PoE :: PIR :: 64 for each line.
How many lamps can one DALI line have? :: 64 :: 8 :: 1000 :: 32,768 :: 6-bit address.
A fan runs at 50% speed. How much power does it need, about? :: 12.5% :: 50% :: 25% :: 75% :: Cube.
Why does a room controller need hysteresis? :: Without it, the machine switches on and off all the time :: It saves cable :: For the color :: For BACnet :: Compressors need rest.
The heating valve and the cooling valve are both open. What is wrong? :: No dead band between heating and cooling :: Too many sensors :: The fan is too slow :: The lamp is broken :: Wasted energy.
You raise the set point from 22 °C to 25 °C. How much cooling energy do you save, about? :: 15 to 20% :: 1% :: 90% :: Nothing :: About 6% for each °C.
The server of the BMS fails. What must happen to the air conditioning? :: It continues with the local controllers :: It stops :: It runs at full power :: The doors open :: Distributed control.
Fire alarm: how does the air handler stop? :: Directly by a relay of the fire panel :: Only by an e-mail :: Only by the BMS server :: By a guard with a ladder :: Life safety.
All machines start at 8:00, and the bill has a high demand charge. What do you do? :: Start them one after the other :: Start all at 7:00 :: Buy a larger cable :: Turn off the meter :: Lower the peak.
CO₂ in a classroom is 2200 ppm. What do you do? :: More outside air :: Less outside air :: Colder water :: More light :: People get tired.
What does a presence sensor do in a toilet? :: Switches the light off when nobody is there :: Counts money :: Measures CO₂ :: Opens the window :: Saves energy.
A light sensor hangs directly under a lamp. What happens? :: It sees its own lamp and switches on and off :: It works better :: It saves more :: Nothing :: Wrong place.
What do you do in the first two weeks after the installation? :: Record trends and correct the set points :: Turn it off :: Change all sensors :: Nothing :: Commissioning.
Why must the BMS not be open on the internet? :: Its old languages have no passwords :: It would be too fast :: The lamps would flicker :: It is too heavy :: Use VPN and a VLAN.
LED lamps cost ₱200,000 and save ₱80,000 a year. When are they paid? :: After 2.5 years :: After 10 years :: After 1 year :: Never :: Cost/savings.
What is a refrigeration ton? :: 3.517 kW of cooling :: 1000 kg of ice each hour :: 1 kW of electricity :: 9000 BTU/h :: 12,000 BTU/h.
A machine gives 35 kW of cooling and takes 10 kW. What is its COP? :: 3.5 :: 0.29 :: 25 :: 350 :: Q/P.
A teacher needs the room until 21:00, but the schedule ends at 18:00. What is a good solution? :: A button for 2 more hours :: Turn the schedule off for ever :: Give him the server password :: Nothing :: Then it goes back by itself.
""")
@c.t(7)
def fanq(r): P, s, h = r.choice([5.5, 7.5, 11, 15, 22, 30]), r.choice([50, 60, 70, 80, 90]), r.choice([2000, 3000, 4000, 6000]); x = P * (s / 100) ** 3; k = r.random() < .5; return N(r"A fan takes ‹P› kW at full speed. How much does it take at ‹s›% speed?", x, [P * s / 100, P * (s / 100) ** 2, P - x if abs(P - 2 * x) > .2 else P, x / 2], "kW", r"\(‹P›(‹s/100›)^3\) kW. The answer is ‹ANS›.") if k else N(r"A fan takes ‹P› kW at full speed and runs ‹cm(h)› h a year. A VFD now runs it at ‹s›% speed. How much energy does it save in a year?", (P - x) * h, [x * h, (P - P * s / 100) * h, P * h, (P - x) * h / 2], "kWh", r"\[‹P›(‹s/100›)^3=‹x›\ \mathrm{kW}\] \((‹P›-‹x›)(‹h›)\) kWh. The answer is ‹ANS›.")
@c.t(7)
def clq(r): m, d_ = r.choice([.5, 1, 2, 4, 6, 10]), r.choice([4, 5, 6, 7]); Q_ = 4.19 * m * d_; k = r.random() < .5; return N(r"‹m› kg/s of chilled water comes back ‹d_› K warmer. Find the cooling power.", Q_, [m * d_, Q_ / 3.517, Q_ * 2, 4.19 * m / d_ * 10], "kW", r"\(4.19(‹m›)(‹d_›)\) kW. The answer is ‹ANS›.") if k else N(r"‹m› kg/s of chilled water comes back ‹d_› K warmer. Find the cooling power in refrigeration tons.", Q_ / 3.517, [Q_, Q_ * 3.517, Q_ / 12, Q_ / 3.517 * 2], "TR", r"\[4.19(‹m›)(‹d_›)=‹Q_›\ \mathrm{kW}\] \(\frac{‹Q_›}{3.517}\) TR. The answer is ‹ANS›.")
@c.t(7)
def lux(r): a, b, E, F_ = r.choice([6, 7, 8, 9, 12, 15]), r.choice([5, 6, 7, 8, 10]), r.choice([300, 400, 500]), r.choice([2000, 3000, 3600, 4000, 6000]); u, m = r.choice([.5, .6, .7]), .8; x = E * a * b / (F_ * u * m); v = math.ceil(x - 1e-9); assert v > 2; return I(r"A room has ‹a› m × ‹b› m and needs ‹E› lux. One lamp gives ‹F_› lm. UF = ‹u› and MF = 0.8. How many lamps do you need?", v, [math.ceil(E * a * b / F_) if math.ceil(E * a * b / F_) != v else v + 2, v * 2, max(1, v // 2), v + 1], "", r"\(\frac{‹E›(‹a›)(‹b›)}{‹F_›(‹u›)(0.8)}=‹x›\), rounded up. The answer is ‹ANS›.")
@c.t(7)
def sav(r): P, a, b, d_, c_ = r.choice([5, 8, 12, 20, 40]), r.choice([12, 14, 24]), r.choice([6, 8, 9, 10]), r.choice([220, 260, 300, 365]), r.choice([10, 11, 12, 13]); v = P * (a - b) * d_ * c_; return N(r"A load of ‹P› kW runs ‹a› h a day. A schedule lowers this to ‹b› h on ‹d_› days a year. One kWh costs ₱‹c_›. Find the savings in a year in pesos.", v, [P * a * d_ * c_, P * b * d_ * c_ if a - b != b else v * 2, P * (a - b) * d_, v / 12], "", r"\(‹P›(‹a›-‹b›)(‹d_›)(‹c_›)\). The answer is ‹ANS›.")
@c.t(7)
def pay(r): K_, s, m = r.choice([80, 150, 250, 400, 900]), r.choice([40, 60, 90, 120, 200, 300]), r.choice([0, 5, 10, 15]); v = K_ / (s - m); assert v > .4; return N(r"A control system costs ₱‹K_›,000 and saves ₱‹s›,000 of energy a year‹'.' if not m else f'. Its maintenance costs ₱{m},000 a year.'› Find the payback time.", v, [K_ / s if m else v * 2, K_ / (s + m) if m else v / 2, v * 12, s / K_ if abs(s / K_ - v) > .05 else v + 3], "years", r"\(\frac{‹K_›}{‹s›‹'-'+str(m) if m else ''›}\) years. The answer is ‹ANS›.")
@c.t(7)
def pts(r):
    a = [r.randint(1, 5) for _ in range(4)]; n_ = r.choice([3, 4, 6, 8, 10]); m = r.choice([16, 24, 32]); t = sum(a) * n_; x = t * 1.2 / m; v = math.ceil(x - 1e-9); k = r.random() < .5; assert k or v > 1; return I(r"One air handler has ‹a[0]› AI, ‹a[1]› AO, ‹a[2]› DI and ‹a[3]› DO. A building has ‹n_› of them. How many points is this?", t, [t - n_ * a[0], sum(a) + n_, t + n_, t * 2], "", r"\(‹n_›(‹a[0]›+‹a[1]›+‹a[2]›+‹a[3]›)\). The answer is ‹ANS›.") if k else I(r"A building has ‹t› points. You keep 20% spare. One controller has ‹m› points. How many controllers do you need?", v, [v - 1, v + 1, v * 2 + 1, v + 3], "", r"\(\frac{‹t›(1.2)}{‹m›}=‹x›\), rounded up. The answer is ‹ANS›.")
@c.t(7)
def hys(r):
    s, h, on = r.choice([23, 24, 25, 26]), r.choice([.5, 1]), r.random() < .5; k = r.choice([1.5, .6, -.6, -1.5]); T_ = round(s + k * h, 1); g = "On" if k > 1 else "Off" if k < -1 else ("On" if on else "Off"); w = "Above the upper limit: on." if k > 1 else "Below the lower limit: off." if k < -1 else "Between the limits: no change."; return Mc(r"A cooling controller has a set point of ‹s› °C and h = ‹h› K (on above ‹s+h› °C, off below ‹s-h› °C). The machine is now ‹'on' if on else 'off'›, and the room has ‹T_› °C. What is the machine after this check?", [f"{g}: " + ("the room is above the upper limit" if k > 1 else "the room is below the lower limit" if k < -1 else "no change between the limits"), *[o for o in ["On: the room is above the upper limit", "Off: the room is below the lower limit", "On: no change between the limits", "Off: no change between the limits"] if not (o.startswith(g + ":") and (("no change" in o) == (abs(k) < 1)))]], r"‹w›")
@c.t(7)
def dem(r): a, b, p = r.choice([180, 250, 400, 600]), r.choice([120, 150, 200, 300]), r.choice([300, 350, 400, 450]); assert a > b + 20; v = (a - b) * p * 12; return N(r"A building had a peak of ‹a› kW each month. With a staggered start, the peak is ‹b› kW. The demand charge is ₱‹p› for each kW in a month. Find the savings in a year in pesos.", v, [v / 12, a * p * 12, b * p * 12 if 2 * b != a else v * 2, v * 1.5], "", r"\((‹a›-‹b›)(‹p›)(12)\). The answer is ‹ANS›.")
c.cases(7, "Which kind of point or language is this: {}?", {"AI": "the temperature of the supply air", "AO": "the speed signal 0 to 10 V for a fan", "DI": "the contact that shows that a pump runs", "DO": "the relay that switches the outside light", "DALI": "a two-wire line with 64 lamps, each with an address", "BACnet": "controllers of three makers must talk together"}, "The answer is: {k}.")

c.module(8, "Design, estimate and documentation", "Estimate and documents", "Open guides on quantity take-off; RA 9292", r"""
Read and draw electronic plans
Take off quantities and make a bill of quantities
Compute labor, markup, VAT and life-cycle cost
Run the handover
""", r"""
Length on paper :: L_{real}=L_{paper}\times\text{scale}
Direct cost :: DC=\text{material}+\text{labor}+\text{equipment}
Material with waste :: M=\sum q_i\,p_i\,(1+w)
Labor :: \text{hours}=\sum q_i\,h_i
Working days :: t=\frac{\text{hours}}{8\,n}
Price before tax :: P=DC\,(1+OCM)(1+\text{profit})
Price with VAT :: P_{VAT}=1.12\,P
Life-cycle cost :: LCC=\text{price}+n\,(\text{energy}+\text{maintenance})
Progress payment :: B=P\,g\,(1-d-r)
Margin and markup :: \text{margin}=\frac{\text{profit}}{\text{price}}
""", r"""
# 8.1 The set of drawings
| Sheet | Shows
| EC-0 | list of drawings, symbols, notes
| EC-1 … | floor plans with devices, one sheet for each system
| **Riser diagram** | how the floors are connected
| Details | rack, door, camera pole, mounting height
| Schedules | tables: cameras, doors, sockets
Each sheet has a title block: project, sheet number, scale, date, **revision**, and the sign and seal of the PECE.
!plan | A small part of an electronic floor plan. | 500
@Length on paper
Scale 1:100 means 1 cm = 1 m. A scale bar is safer than a number: prints change their size.

# 8.2 From the plan to the quantities
1. Count each symbol, room by room, and mark it with a color.
2. Measure the cable ways on the plan, and add the **vertical** parts: rack to ceiling, ceiling to socket.
3. Add waste: cable 10%, small parts 5%.
4. Let another person count again.

# 8.3 Bill of quantities
@Material with waste
where: q = quantity ; p = unit price ; w = waste
@Labor
where: h = hours for one unit
@Working days
where: n = number of workers
@Direct cost
| Work | Hours for one unit, about
| Smoke detector with base and wire | 1.5
| IP camera with alignment | 3
| Data socket, pulled and tested | 1.5
| Door with access control | 12
| Ceiling speaker | 1
Use your own numbers after the first project.

# 8.4 From cost to price
@Price before tax
where: OCM = overhead, contingency and other costs, 0.10 to 0.15 ; \text{profit} = 0.08 to 0.15
@Price with VAT
where: 1.12 = 12% VAT in the Philippines
@Margin and markup
ex: direct cost ₱500,000, OCM 12%, profit 10%
$ P&=500\,000(1.12)(1.10)=616\,000
$ P_{VAT}&=1.12(616\,000)=689\,920
ans: ₱689,920. Do not add 12% + 10% + 12% = 34% of the cost
@Progress payment
where: P = price of the contract ; g = finished part of the work ; d = part of the down payment ; r = retention
A usual **retention** is 10%. It is paid after the defects are repaired.
@Life-cycle cost
where: n = years
The cheapest offer is often the most expensive after five years.

# 8.5 The specification
Write **what it must do**, not only a brand: "4 MP, 250 px/m at the door, H.265, IP66, 3 years of guarantee, **or equal**."
Then two offers can be compared.

# 8.6 Handover
!handover | The last steps of a project. | 520
| Document | Why
| **As-built** drawings | the next engineer finds the cables
| Test reports | proof
| Manuals, passwords, licences | the owner is free to change the company
| Training with a list of names | people can use it
| Maintenance plan | cleaning, tests, batteries every 3 to 5 years
| Punch list | small defects with dates

tip: Do it like this
- One table for everything: symbol, quantity, price, source of the price, date.
- Note what is **not** included: ceilings, painting, power.
- Keep the calculation. You will need it for the next offer.

trap:
- Vertical cable forgotten.
- VAT, permits and testing not in the price.
- Percentages added in place of multiplied.
""", r"""
Which drawing shows how the systems of all floors are connected? :: Riser diagram :: Floor plan :: Title block :: Punch list :: Vertical view.
What belongs into the title block? :: Project, sheet, scale, date, revision, sign and seal :: Only a logo :: Only the price :: The passwords :: Identification.
The plan says 1:100, but the print is smaller than the original. How do you measure? :: With the scale bar on the sheet :: With 1:100 :: By eye :: With the page number :: The bar shrinks too.
You counted the cable on the floor plan only. What did you forget? :: The vertical parts to the ceiling and down :: The color :: The VAT number :: The windows :: 3 to 6 m for each run.
An offer has 34% added for OCM 12%, profit 10% and VAT 12%. What is wrong? :: The percentages must be multiplied: 1.12 · 1.10 · 1.12 = 1.38 :: Nothing :: It is too much :: VAT is 5% :: About 38%.
What is retention? :: A part of the money that the owner pays after the defects are repaired :: A tax :: A discount :: The profit :: Security for the owner.
How do you write a camera in a specification? :: By its performance, "or equal" :: Only by the brand :: "Good camera" :: By its color :: Offers can be compared.
What is an as-built drawing? :: It shows what was really installed :: The first sketch :: The advertising :: A photo of the building :: With all changes.
What is a punch list? :: A list of small defects before the acceptance :: A list of tools :: A price list :: A list of workers :: With dates.
Offer A: ₱800,000 and ₱50,000 a year. Offer B: ₱600,000 and ₱110,000 a year. Which one is better for 5 years? :: A, with ₱1,050,000 :: B, with ₱1,150,000 :: Both are equal :: It cannot be compared :: Life-cycle cost.
A markup of 25% on the cost: how large is the margin? :: 20% of the price :: 25% :: 50% :: 5% :: 25/125.
Who gets the administrator passwords at the end? :: The owner, in a closed envelope or a password manager :: Nobody :: Only the installer :: The guard at the gate :: Freedom to change.
The owner wants three cameras more during the work. What do you do? :: Write a change order with price and time, and get it signed :: Install them silently :: Say no for ever :: Take them from the next room :: Change control.
What do you write under "not included"? :: Work that others must do, for example power sockets and painting :: Your profit :: Nothing :: The names of the workers :: No later fight.
A worker needs 1.5 h for a socket. How long do 2 workers need for 64 sockets? :: 6 days :: 3 days :: 12 days :: 48 days :: 96 h/16 h.
Why does a second person count the devices again? :: One forgotten floor costs more than an hour of work :: Two are faster :: It is the law :: To fill the time :: Check.
How often do you change the lead batteries of alarm systems? :: Every 3 to 5 years :: Never :: Every month :: After 20 years :: Write the date on them.
Which risk has a very cheap offer? :: Something is missing or the quality is too low :: None :: It is too fast :: The VAT is too high :: Compare line by line.
What is the first thing on the day of the acceptance? :: The test plan with the requirements :: The party :: The invoice :: The painting :: Measure and sign.
Why does each drawing need a revision number? :: So that nobody builds from an old sheet :: For the archive color :: For the price :: For the VAT :: Rev. A, B, C.
A supplier offers you money to choose his cameras. What do you do? :: Refuse, and tell your office :: Take it :: Take half :: Ask for more :: Professional ethics.
The plan has a camera that looks into the window of the neighbor. What do you do? :: Turn it or mask the area :: Leave it :: Sell the pictures :: Add a microphone :: Privacy.
What do you do with the data of old hard disks when the system is replaced? :: Delete them safely or destroy the disks :: Sell the disks :: Put them on the street :: Give them to the workers :: Personal data.
""")
@c.t(8)
def scl(r): s, x = r.choice([50, 100, 200, 250]), r.choice([4.2, 6.5, 8, 12.4, 15.6, 18]); v_ = r.choice([4, 5, 6]); v = s * x / 100; k = r.random() < .5; return N(r"A cable way has ‹x› cm on a plan with the scale 1:‹s›. ‹'How long is it really?' if k else f'Add {v_} m for the vertical parts and then 10% waste. How much cable do you need?'›", v if k else (v + v_) * 1.1, [v / 10 if k else v * 1.1, v * 2 if k else v + v_, x * 100 / s if k and s != 100 else v * .7, v * 1.4 + 1], "m", r"\(‹'' if k else '('›‹x›\left(\frac{‹s›}{100}\right)‹'' if k else f'+{v_})(1.1)'›\) m. The answer is ‹ANS›.")
@c.t(8)
def prc(r): D, o, p = r.choice([100, 250, 400, 600, 850, 1200]), r.choice([10, 12, 15]), r.choice([8, 10, 12, 15]); k = r.random() < .5; v = D * (1 + o / 100) * (1 + p / 100); return N(r"The direct cost is ₱‹cm(D)›,000. OCM is ‹o›% and profit ‹p›%, each on the sum before it. Find the price ‹'before' if k else 'with 12%'› VAT in thousand pesos.", v if k else v * 1.12, [D * (1 + (o + p) / 100) if k else D * (1 + (o + p + 12) / 100), v * 1.12 if k else v, D * (1 + p / 100), D * 1.12 if o != 12 else D * 1.05], "", r"\(‹D›(‹1+o/100›)(‹1+p/100›)‹'' if k else '(1.12)'›\). The answer is ‹ANS›.")
@c.t(8)
def lab_(r): a, b, d_, n_ = r.choice([20, 40, 60, 100]), r.choice([8, 12, 16, 24]), r.choice([2, 4, 6]), r.choice([2, 3, 4, 6]); h = a * 1.5 + b * 3 + d_ * 12; v = h / (8 * n_); return N(r"A job has ‹a› sockets (1.5 h each), ‹b› cameras (3 h each) and ‹d_› doors (12 h each). ‹n_› workers work 8 h a day. How many days do they need?", v, [h / 8, h / n_ / 24, v * 2, v / 2], "days", r"\[‹a›(1.5)+‹b›(3)+‹d_›(12)=‹h›\ \mathrm h\] \(\frac{‹h›}{8(‹n_›)}\) days. The answer is ‹ANS›.")
@c.t(8)
def mat(r): q, p, m, w = r.choice([10, 24, 40, 60]), r.choice([850, 1200, 2500, 4800]), r.choice([6, 10, 15]), r.choice([6500, 7800, 9500]); v = q * p + m * w * 1.1; return N(r"A list has ‹q› devices for ₱‹cm(p)› and ‹m› boxes of cable for ₱‹cm(w)›. Only the cable gets 10% waste. Find the material cost in pesos.", v, [q * p + m * w, (q * p + m * w) * 1.1, q * p * 1.1 + m * w, m * w * 1.1], "", r"\(‹q›(‹p›)+‹m›(‹w›)(1.1)\). The answer is ‹ANS›.")
@c.t(8)
def lcc(r): a, b, x, y, n_ = r.choice([500, 700, 900]), r.choice([300, 400, 450]), r.choice([30, 40, 60]), r.choice([100, 120, 150]), r.choice([3, 5, 8, 10]); A, B_ = a + n_ * x, b + n_ * y; assert A != B_; g = "A" if A < B_ else "B"; return Mc(r"Offer A costs ₱‹a›,000 and ₱‹x›,000 each year. Offer B costs ₱‹b›,000 and ₱‹y›,000 each year. Which one is cheaper for ‹n_› years?", [f"{g}, with ₱{cm(min(A, B_))},000", f"{'B' if g == 'A' else 'A'}, with ₱{cm(max(A, B_))},000", f"{'B' if g == 'A' else 'A'}, with ₱{cm(min(A, B_) - 50)},000", "Both cost the same"], r"A: \(‹a›+‹n_›(‹x›)=‹A›\). B: \(‹b›+‹n_›(‹y›)=‹B_›\) thousand pesos.")
@c.t(8)
def mrgn(r): m = r.choice([10, 15, 20, 25, 30, 40, 50]); k = r.random() < .5; v = m / (100 + m) * 100; w = m / (100 - m) * 100; return N(r"A company adds ‹m›% to its cost. How large is the margin (profit against price)?", v, [m, w, v / 2, 100 - v], r"\%", r"\(\frac{‹m›}{100+‹m›}\times100\). The answer is ‹ANS›.") if k else N(r"A company wants a margin of ‹m›% of the price. Which markup on the cost does it need?", w, [m, v, w / 2, w + 15], r"\%", r"\(\frac{‹m›}{100-‹m›}\times100\). The answer is ‹ANS›.")
@c.t(8)
def prg(r): P, d_, g, t = r.choice([500, 800, 1200, 2000]), r.choice([15, 20, 30]), r.choice([30, 40, 50, 60]), 10; w = P * g / 100; v = w * (1 - d_ / 100 - t / 100); return N(r"A contract has ₱‹cm(P)›,000. The down payment was ‹d_›%, and it is taken back in proportion. The first bill is for ‹g›% of the work, with a retention of 10%. Find the payment in thousand pesos.", v, [w, w * .9, w * (1 - d_ / 100), P * (1 - d_ / 100 - .1)], "", r"\[‹P›(‹g/100›)=‹w›\] \(‹w›(1-‹d_/100›-0.1)\). The answer is ‹ANS›.")
@c.t(8)
def sched(r):
    a, b, d_ = r.randint(3, 9), r.randint(4, 12), r.randint(2, 7); p = r.choice([1200, 1500, 1800]); n_ = r.choice([2, 3, 4]); D = a + max(b, d_) + 2; v = D * n_ * p; t = f"Pull cables: {a} days\nInstall    : {b} days, after Pull\nRack       : {d_} days, after Pull\nTest       : 2 days, after Install and Rack"; k = r.random() < .5; assert b != d_; return I(r"A job has this plan: ‹cb(t)› Find the shortest time.", D, [a + b + d_ + 2, a + min(b, d_) + 2, max(b, d_) + 2, D + 2], "days", r"\(‹a›+\max(‹b›, ‹d_›)+2\) days. The answer is ‹ANS›.") if k else N(r"‹n_› workers with ₱‹cm(p)› a day are on a job for its whole time: ‹cb(t)› Find the cost of labor in pesos for the shortest time.", v, [(a + b + d_ + 2) * n_ * p, D * p, (a + min(b, d_) + 2) * n_ * p, v * 1.5], "", r"\[‹a›+\max(‹b›, ‹d_›)+2=‹D›\ \mathrm{days}\] \(‹D›(‹n_›)(‹p›)\). The answer is ‹ANS›.")
c.cases(8, "Which document do you need: {}?", {"Riser diagram": "you want to see how the panels of six floors are connected", "Bill of quantities": "you want to know the number and price of all parts", "Specification": "two companies must offer the same quality", "As-built drawing": "you search for a cable that was moved during the work", "Punch list": "some small defects are open before the acceptance", "Test report": "you must prove that every detector works"}, "The answer is: {k}.")

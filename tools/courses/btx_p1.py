from btx_core import *

c.module(1, "AM and FM transmitters", "AM & FM transmitters", "Open course notes on broadcast transmitters", r"""
Compute carrier, sideband and total power in AM
Find deviation, bandwidth and stereo signals in FM
Follow the blocks of a modern transmitter
Compute efficiency, ERP and operating cost
""", r"""
AM total power :: P_t=P_c\left(1+\frac{m^2}{2}\right)
AM antenna current :: I_t=I_c\sqrt{1+\frac{m^2}{2}}
Modulation index of AM :: m=\frac{V_{max}-V_{min}}{V_{max}+V_{min}}
FM modulation index :: \beta=\frac{\Delta f}{f_m}
Carson's rule :: BW=2(\Delta f+f_m)
Percent modulation of FM :: \%=\frac{\Delta f}{75\ \mathrm{kHz}}\times100
Overall efficiency :: \eta=\frac{P_{RF}}{P_{ac}}
Effective radiated power :: ERP=P_{TPO}\,\eta_{line}\,G
Reflected power :: P_r=P_f\,|\Gamma|^2
Pre-emphasis corner :: f=\frac{1}{2\pi\tau}
""", r"""
A transmitter makes the carrier, puts the program on it, and gives the needed power with little noise and few harmonics.

# 1.1 AM transmitters
@Modulation index of AM
@AM total power
where: P_c = carrier power ; m = modulation index, 0 to 1
At 100% modulation, the total is **1.5 P_c**; each sideband has one sixth of the total.
@AM antenna current
AM stations in the Philippines work from 535 to about 1705 kHz in 9 kHz steps, mostly with 1 to 50 kW.
| Modulator | How | Efficiency
| High-level plate (old tube type) | audio amplifier in the plate supply | 50 to 60%
| Pulse-duration (PDM) | switching audio amplifier | 70 to 80%
| **Digital solid-state** | many RF modules are switched on and off | 85 to 90%
**Overmodulation** below −100% cuts the carrier and makes **splatter** in other channels.
ex: a 10 kW station
100% tone modulation, transmitter efficiency 85%.
$ P_t&=10\left(1+\frac12\right)=15\ \mathrm{kW}
$ P_{ac}&=\frac{15}{0.85}=17.6\ \mathrm{kW}
ans: 15 kW of RF, 17.6 kW from the line

# 1.2 FM transmitters
@FM modulation index
@Percent modulation of FM
where: \Delta f = peak deviation; 75 kHz is 100%
@Carson's rule
where: f_m = highest frequency of the modulating signal
For mono sound of 15 kHz the bandwidth is 180 kHz; the channel is 200 kHz.
!fmtx | Blocks of an FM transmitter. | 620
The **exciter** makes the complete FM signal (today by direct digital synthesis). The **intermediate** and **final power amplifiers** make it stronger. Final stages work in **class C** or as switching amplifiers, because FM has a constant amplitude.
@Overall efficiency

# 1.3 Stereo and data
!mpx | The FM multiplex signal before the modulator. | 560
| Part | Frequency | Share of deviation
| L + R (mono) | 30 Hz to 15 kHz | up to 90% together with L − R
| **Pilot** | **19 kHz** | 8 to 10%
| L − R (DSB, no carrier) | 23 to 53 kHz around 38 kHz | see above
| **RDS** | 57 kHz | 2 to 7%
A mono radio hears only L + R, so stereo is compatible. RDS sends the station name, song and traffic data.
@Pre-emphasis corner
where: \tau = 75 μs in the Philippines and the Americas, 50 μs in Europe. High notes are raised before sending and lowered in the receiver, so the noise falls.

# 1.4 To the antenna
@Effective radiated power
where: P_{TPO} = transmitter power output ; \eta_{line} = part that passes the line ; G = antenna gain over a dipole, as a number
@Reflected power
where: \Gamma = reflection coefficient. Transmitters lower their power (**foldback**) when the VSWR goes above about 1.5.
Harmonic filters, a **directional coupler** for measuring, and a **combiner** (several stations on one antenna) come before the feed line. An **RF switch** sends the power to a **dummy load** for tests.

tip: Key ideas
- AM: 1.5 times the carrier power at full modulation.
- FM: power does not change with modulation.
- 19, 38, 57 kHz: pilot and its multiples.
- ERP = power × line × gain.

trap:
- Percent used as m.
- dBd and dBi mixed up (2.15 dB).
- Power gain in dB used as a plain number.
""", r"""
At 100% modulation, the total power of an AM transmitter is :: 1.5 times the carrier power :: 2 times the carrier power :: equal to the carrier power :: half of the carrier power :: 1 + m²/2.
What is 100% modulation in FM broadcasting? :: 75 kHz deviation :: 25 kHz deviation :: 15 kHz deviation :: 200 kHz deviation :: By definition.
What is the frequency of the stereo pilot? :: 19 kHz :: 38 kHz :: 57 kHz :: 15 kHz :: Half of 38 kHz.
Where is RDS placed in the FM multiplex? :: 57 kHz :: 19 kHz :: 100 kHz :: 9 kHz :: Three times the pilot.
Which part of the FM signal does a mono radio use? :: L + R :: L − R :: RDS :: The pilot :: This keeps stereo compatible.
Why can an FM final stage work in class C? :: FM has a constant amplitude :: FM has no carrier :: The audio is digital :: The power is low :: No information in the amplitude.
What does overmodulation in AM cause? :: Splatter in other channels :: Lower noise :: Longer range :: Stereo sound :: Distortion makes extra sidebands.
What is the dummy load for? :: Tests at full power without radiation :: Storing energy :: Cooling the tubes :: Raising the gain :: A 50 Ω resistor with cooling.
What does pre-emphasis raise? :: High audio frequencies :: Low audio frequencies :: The carrier power :: The pilot only :: To beat the noise of FM.
Which time constant is used for FM in the Philippines? :: 75 μs :: 50 μs :: 25 ms :: 1 ms :: As in the Americas.
What does a directional coupler measure? :: Forward and reflected power :: Audio level :: Frequency :: Temperature :: For VSWR and protection.
Several FM stations share one antenna with a :: combiner :: limiter :: dummy load :: rectifier :: Filters that join the signals.
The total power of an FM transmitter with modulation :: stays the same :: grows by 50% :: doubles :: falls to zero :: Only the spectrum changes.
Which AM transmitter type is the most efficient? :: Digital solid-state :: High-level plate :: Class A linear :: Low-level with class A :: Up to about 90%.
ERP is found from transmitter power, line efficiency and :: antenna gain :: tower paint :: audio level :: studio size :: Gain over a dipole.
""")
@c.t(1)
def amp(r):
    P_, m = r.choice([1, 5, 10, 25, 50]), r.choice([.3, .4, .5, .6, .7, .8, .9, 1]); k = r.random() < .5; T = P_ * (1 + m * m / 2); return N(r"An AM transmitter has a carrier power of ‹P_› kW and a modulation of ‹int(m*100+.5)›%. Find the total power.", T, [P_ * (1 + m / 2) if m < 1 else P_ * 2, P_ * (1 + m * m), P_ * m * m / 2, P_], "kW", r"\(‹P_›\left(1+\frac{‹m›^2}{2}\right)=\)‹ANS›.") if k else N(r"An AM transmitter has a carrier power of ‹P_› kW and a modulation of ‹int(m*100+.5)›%. Find the power in one sideband.", P_ * m * m / 4, [P_ * m * m / 2, P_ * m / 4 if m < 1 else P_ / 2, T, P_ * m * m], "kW", r"\(\frac{m^2P_c}{4}=\frac{‹m›^2(‹P_›)}{4}=\)‹ANS›.")
@c.t(1)
def ami(r):
    I_, m = r.choice([5, 8, 10, 14, 20]), r.choice([.4, .5, .6, .7, .8, 1]); T = I_ * math.sqrt(1 + m * m / 2); k = r.random() < .5; return N(r"The antenna current of an AM station is ‹I_› A without modulation. Find it at ‹int(m*100+.5)›% modulation.", T, [I_ * (1 + m * m / 2), I_ * math.sqrt(1 + m * m), I_ * (1 + m), I_ * .8], "A", r"\(‹I_›\sqrt{1+\frac{‹m›^2}{2}}=\)‹ANS›.") if k else N(r"The antenna current of an AM station rises from ‹I_› A to \(‹round(T,3)›\) A with modulation. Find the modulation in percent.", m * 100, [m * 50, (T / I_ - 1) * 100, m * m * 100 if m < 1 else 75, m * 70], r"\%", r"\(m=\sqrt{2\left[\left(\frac{‹round(T,3)›}{‹I_›}\right)^2-1\right]}\approx\)‹ANS›.")
@c.t(1)
def ami2(r):
    a, b = r.choice([(150, 50), (180, 20), (160, 40), (140, 60), (175, 25), (190, 10), (130, 70)]); s = r.choice([1, 2, .5]); a, b = a * s, b * s; return N(r"On an oscilloscope, an AM signal has \(V_{max}=‹a›\) V and \(V_{min}=‹b›\) V. Find the modulation in percent.", (a - b) / (a + b) * 100, [b / a * 100, (a - b) / a * 100, (a + b) / 2 / a * 100, (a - b) / (a + b) * 50], r"\%", r"\(\frac{‹a›-‹b›}{‹a›+‹b›}\times100=\)‹ANS›.")
@c.t(1)
def fmb(r):
    d_, f = r.choice([25, 40, 50, 60, 75]), r.choice([1, 5, 10, 15, 53]); k = r.choice([0, 1, 2]); return [N(r"An FM signal has a deviation of ‹d_› kHz and a tone of ‹f› kHz. Find its modulation index.", d_ / f, [f / d_, d_ / f / 2, d_ * f / 10, 2 * d_ / f], "", r"\(\frac{‹d_›}{‹f›}=\)‹ANS›."), N(r"An FM signal has a deviation of ‹d_› kHz and a highest modulating frequency of ‹f› kHz. Find its bandwidth with Carson's rule.", 2 * (d_ + f), [d_ + f, 2 * d_ if f > 4 else 3 * d_, 2 * f, 4 * (d_ + f)], "kHz", r"\(2(‹d_›+‹f›)=\)‹ANS›."), N(r"An FM broadcast signal has a deviation of ‹d_› kHz. Find its modulation in percent.", d_ / .75, [d_, d_ / 1.5, d_ / 2, d_ * 2], r"\%", r"\(\frac{‹d_›}{75}\times100=\)‹ANS›.")][k]
@c.t(1)
def erpq(r):
    P_, l, g = r.choice([1, 2.5, 5, 10, 20, 25]), r.choice([.5, .8, 1, 1.5, 2]), r.choice([3, 4.5, 6, 7, 9, 10]); v = P_ * 10 ** ((g - l) / 10); return N(r"An FM transmitter gives \(‹P_›\) kW. The line loses \(‹l›\) dB, and the antenna has \(‹g›\) dBd. Find the ERP.", v, [P_ * 10 ** (g / 10) if l > .9 else P_ * g, P_ * 10 ** ((g + l) / 10) * 1.2, P_ * (g - l) if abs(P_ * (g - l) - v) > .05 * v else P_ * 1.5, v / 2], "kW", r"\(‹P_›\times10^{(‹g›-‹l›)/10}=\)‹ANS›.")
@c.t(1)
def tpo(r):
    E, l, g = r.choice([10, 20, 30, 50, 60]), r.choice([.5, 1, 1.5, 2]), r.choice([4, 6, 7, 8, 10]); return N(r"A station may have an ERP of ‹E› kW. The line loses \(‹l›\) dB, and the antenna has ‹g› dBd. Find the needed transmitter power.", E / 10 ** ((g - l) / 10), [E / 10 ** (g / 10) if l >= 1 else E / g, E * 10 ** ((g - l) / 10) / 10, E / (g - l) * 1.4, E / 10 ** ((g + l) / 10) * .9], "kW", r"\(\frac{‹E›}{10^{(‹g›-‹l›)/10}}=\)‹ANS›.")
@c.t(1)
def efc(r):
    P_, e, t = r.choice([5, 10, 20, 25, 50]), r.choice([60, 65, 70, 72, 75, 85]), r.choice([10, 11, 12]); k = r.random() < .5; return N(r"A ‹P_› kW transmitter has an overall efficiency of ‹e›%. Find its heat.", P_ * (100 / e - 1), [P_ * (1 - e / 100), P_ * 100 / e, P_ * e / 100, P_ * (100 / e - 1) * 2], "kW", r"\(‹P_›\left(\frac{1}{‹e/100›}-1\right)=\)‹ANS›.") if k else N(r"A ‹P_› kW transmitter with an overall efficiency of ‹e›% works 24 h a day. Find the energy cost of 30 days at ₱‹t› per kWh, in thousand pesos.", P_ / (e / 100) * 720 * t / 1e3, [P_ * 720 * t / 1e3, P_ * e / 100 * 720 * t / 1e3, P_ / (e / 100) * 24 * t / 1e3, P_ / (e / 100) * 360 * t / 1e3], "thousand\\ pesos", r"\(\frac{‹P_›}{‹e/100›}(720)(‹t›)=\)‹ANS›.")
@c.t(1)
def refl(r):
    P_, s = r.choice([1, 5, 10, 20]), r.choice([1.1, 1.2, 1.3, 1.5, 2, 3]); g = (s - 1) / (s + 1); return N(r"A transmitter sends ‹P_› kW into a line with a VSWR of ‹s›. Find the reflected power.", P_ * 1e3 * g * g, [P_ * 1e3 * g, P_ * 1e3 * (1 - g * g), P_ * 1e3 / s, P_ * 1e3 * g * g * 2], "W", r"\(|\Gamma|=\frac{‹s›-1}{‹s›+1}=‹g›\). \(‹P_*1e3›(‹g›)^2=\)‹ANS›.")
c.cases(1, "Which part of the FM signal is this: {}?", {"Pilot": "a steady tone at 19 kHz", "L − R": "a double-sideband signal around 38 kHz", "RDS": "data at 57 kHz with the station name", "L + R": "sound from 30 Hz to 15 kHz for mono radios"}, "It is: {k}.")

c.module(2, "TV transmission: analog to ISDB-T", "TV & ISDB-T", "ITU-R and ARIB overviews of ISDB-T; open course notes on OFDM", r"""
Place the carriers of an NTSC channel
Explain OFDM, segments and hierarchical layers
Compute symbol time, guard interval and bit rate of ISDB-T
Use MER and thresholds; plan the analog switch-off
""", r"""
Picture carrier of an analog channel :: f_v=f_{low}+1.25\ \mathrm{MHz}
Sound carrier of an analog channel :: f_a=f_v+4.5\ \mathrm{MHz}
Center of an ISDB-T channel :: f_c=473+\tfrac17+6(n-14)\ \mathrm{MHz}
Width of a segment :: B_s=\frac{6000}{14}=428.57\ \mathrm{kHz}
Carrier spacing of OFDM :: \Delta f=\frac{1}{T_u}
Symbol time with guard :: T_s=T_u(1+GI)
Net bit rate of ISDB-T :: R=\frac{N_s\,N_d\,b\,r}{T_s}\cdot\frac{188}{204}
Largest echo delay as distance :: d=c\,T_g
Modulation error ratio :: MER=10\log_{10}\frac{\overline{|S|^2}}{\overline{|e|^2}}
Packets of the transport stream :: n=\frac{R}{188\times8}
""", r"""
# 2.1 The analog channel
An NTSC channel is 6 MHz wide. The picture is sent with **vestigial sideband AM**, the sound with FM.
!ntsc | Carriers in an analog 6 MHz channel. | 560
@Picture carrier of an analog channel
@Sound carrier of an analog channel
The **color subcarrier** is 3.58 MHz above the picture carrier. The sound had 10 to 20% of the picture power.
Digital TV uses the same 6 MHz for one or two HD programs plus several SD programs, without snow or ghosts. But near its limit it stops suddenly: the **cliff effect**.

# 2.2 OFDM
A fast stream is split over **thousands of slow carriers**. Each symbol is long, so echoes do little harm. A **guard interval** repeats the end of the symbol and takes up the echoes.
@Carrier spacing of OFDM
@Symbol time with guard
where: T_u = useful symbol time ; GI = 1/4, 1/8, 1/16 or 1/32
@Largest echo delay as distance
where: T_g = T_u × GI ; c = 3 × 10⁸ m/s

# 2.3 ISDB-T
The channel has **13 segments**. Each segment can have its own modulation.
@Width of a segment
@Center of an ISDB-T channel
where: n = UHF channel, 14 or higher
!segments | The 13 segments with a mobile layer and an HD layer. | 600
| Mode | T_u | Carriers in all | Data carriers in one segment
| 1 (2k) | 252 μs | 1405 | 96
| 2 (4k) | 504 μs | 2809 | 192
| **3 (8k)** | **1008 μs** | 5617 | 384
Each layer can choose:
| Choice | Values
| Modulation | DQPSK, QPSK, 16-QAM, **64-QAM** (b = 2, 2, 4, 6 bits)
| Inner code rate r | 1/2, 2/3, 3/4, 5/6, 7/8
| Outer code | Reed-Solomon 204/188
| Time interleaving | up to about 0.4 s in mode 3, against short breaks
@Net bit rate of ISDB-T
where: N_s = segments used ; N_d = data carriers in one segment ; b = bits per symbol ; r = code rate
ex: 12 segments for HD
Mode 3, 64-QAM, r = 3/4, GI = 1/8.
$ T_s&=1008(1.125)=1134\ \mathrm{\mu s}
$ R&=\frac{12(384)(6)(0.75)}{1134\times10^{-6}}\left(\frac{188}{204}\right)=16.85\ \mathrm{Mbps}
ans: 16.85 Mbps for HD and SD programs; the 13th segment serves phones
**Layers:** the center segment often has QPSK for **1seg** phones; the other 12 have 64-QAM for home TV. The strong layer still works when the other one fails.

# 2.4 From programs to the channel
!tschain | From encoders to the ISDB-T transmitter. | 620
Programs are coded (**H.264** in the ISDB-T version of Brazil and the Philippines), cut into **transport stream** packets of **188 bytes** and joined by the **multiplexer**. Tables (**PSI/SI**) tell the receiver what is inside.
@Packets of the transport stream
**EWBS** wakes receivers with a special bit in the control signal (TMCC).

# 2.5 Quality
@Modulation error ratio
where: S = ideal points ; e = error vectors
| Measure | Good value
| **MER** at the transmitter | above 32 to 35 dB
| MER at a home | above about 22 dB for 64-QAM 3/4
| **BER** before Reed-Solomon | below 2 × 10⁻⁴
**Shoulders** beside the channel show nonlinearity; **pre-correction** in the exciter and a mask filter lower them. Because OFDM has high peaks, amplifiers work with **back-off**; **Doherty** stages raise the efficiency to 35 to 45%.

# 2.6 Networks
**SFN** (single-frequency network): several transmitters send the same signal on the same channel at the same time, locked to **GPS**. Echoes from other sites must arrive inside the guard interval. **MFN**: each site has its own channel.

# 2.7 The switch-off
For some time, stations send both signals (**simulcast**). In November 2026 the NTC set the end of analog TV in Mega Manila for **15 January 2027**; other areas follow later. Viewers need a TV with an ISDB-T tuner or a **set-top box**. The freed spectrum (**digital dividend**) can go to mobile services.

tip: Key ideas
- Picture carrier +1.25 MHz, sound +4.5 MHz above it.
- 13 segments of 428.57 kHz.
- Longer guard interval: larger SFN, lower bit rate.
- Digital: perfect or nothing.

trap:
- Forgetting 188/204.
- Useful time used without the guard.
- 6 bits for 16-QAM; it has 4.
- The 1/7 MHz offset of digital channels.
""", r"""
How many segments does an ISDB-T channel have? :: 13 :: 12 :: 14 :: 6 :: 14 slots, one is left for guard bands.
Which segment usually serves mobile phones? :: The center segment :: All 13 :: The last one only :: None :: 1seg with QPSK.
What does the guard interval protect against? :: Echoes :: Lightning :: Theft of programs :: Low voltage :: It repeats the end of the symbol.
How large is a transport stream packet? :: 188 bytes :: 204 bits :: 1500 bytes :: 53 bytes :: Reed-Solomon adds 16 bytes.
Which modulation carries 6 bits for each symbol? :: 64-QAM :: 16-QAM :: QPSK :: 256-QAM :: 2⁶ = 64.
The sudden loss of digital TV at the edge is called :: cliff effect :: ghosting :: snow :: sky wave :: No slow decrease.
What does SFN mean? :: Many transmitters on the same channel, in time :: Separate feeds for news :: Slow fading noise :: One transmitter for each program :: Single-frequency network.
How are SFN transmitters kept in time? :: With GPS :: With the telephone :: By hand :: They are not :: Same symbol at the same moment.
The sound carrier of analog NTSC is above the picture carrier by :: 4.5 MHz :: 1.25 MHz :: 3.58 MHz :: 6 MHz :: FM sound.
What did analog TV use for the picture? :: Vestigial sideband AM :: FM :: QPSK :: OFDM :: To save bandwidth.
What do the shoulders beside an OFDM channel show? :: Nonlinearity of the amplifier :: Good MER :: The guard interval :: Low temperature :: Intermodulation.
Which circuit raises the efficiency of OFDM amplifiers? :: Doherty :: Class A single-ended :: Emitter follower :: Darlington :: 35 to 45%.
What is simulcast? :: Analog and digital sent at the same time :: Two studios :: Two languages :: A film :: During the change.
What does a longer guard interval cost? :: Bit rate :: Tower height :: Color :: Sound :: The symbol gets longer.
What does EWBS in ISDB-T do? :: It wakes receivers for emergency warnings :: It scrambles programs :: It saves the logo :: It measures MER :: Control bit in TMCC.
What do people with an old analog TV need after the switch-off? :: A set-top box :: A taller antenna only :: A UPS :: A satellite phone :: With ISDB-T tuner.
""")
@c.t(2)
def ntq(r):
    L_, n_ = r.choice([(54, 2), (60, 3), (66, 4), (76, 5), (82, 6), (174, 7), (180, 8), (186, 9), (198, 11), (210, 13)]); k = r.choice([0, 1, 2]); o = [1.25, 5.75, 4.83][k]; return N(r"Analog channel ‹n_› starts at ‹L_› MHz. Find its ‹['picture carrier', 'sound carrier', 'color subcarrier'][k]›.", L_ + o, [L_ + 4.5 + (6 if k == 1 else 3), L_ + 9 + o, L_ - 6 + o, L_ + 14], "MHz", ["", r"The sound is 4.5 MHz above the picture carrier. ", r"The color subcarrier is 3.58 MHz above the picture carrier. "][k] + r"\(‹L_›+1.25‹['','+4.5','+3.58'][k]›=\)‹ANS›.", 5) if L_ < 150 else ntq2(r, L_, n_, k, o)
def ntq2(r, L_, n_, k, o): return I(r"Analog channel ‹n_› starts at ‹L_› MHz. What is the number of the channel that starts 12 MHz higher?", n_ + 2, [n_ + 1, n_ + 6, n_ + 12], "", r"Each channel is 6 MHz wide, so 12 MHz is two channels: ‹n_› + 2 = ‹ANS›.") if n_ < 12 else ntq(r)
@c.t(2)
def segq(r):
    n_ = r.randint(14, 51); v = 473 + 1 / 7 + 6 * (n_ - 14); return Mc(r"Find the center frequency of ISDB-T channel ‹n_›.", [f"{v:.3f} MHz", f"{v - 1/7:.3f} MHz", f"{v + 6:.3f} MHz", f"{v - 3:.3f} MHz"], r"\(473+\tfrac17+6(‹n_›-14)=‹f'{v:.3f}'›\ \mathrm{MHz}\).")
@c.t(2)
def rate(r):
    ns, (mn, b), (rn, rr), (gn, g) = r.choice([12, 12, 13, 1, 9, 8]), r.choice([("QPSK", 2), ("16-QAM", 4), ("64-QAM", 6), ("64-QAM", 6)]), r.choice([("1/2", .5), ("2/3", 2 / 3), ("3/4", .75), ("5/6", 5 / 6), ("7/8", .875)]), r.choice([("1/4", .25), ("1/8", .125), ("1/16", .0625), ("1/32", .03125)]); v = isdb(b, rr, g, ns); return N(r"ISDB-T in mode 3 uses ‹ns› ‹'segment' if ns==1 else 'segments'› with ‹mn›, code rate ‹rn› and a guard interval of ‹gn›. Find the net bit rate (384 data carriers in a segment, \(T_u=1008\ \mathrm{\mu s}\)).", v, [v / rr, v * (1 + g) * 204 / 188, v / b * (2 if b != 2 else 6), v / 2], "Mbps", r"\(T_s=1008(1+‹g›)=‹1008*(1+g)›\ \mathrm{\mu s}\). \(\frac{‹ns›(384)(‹b›)(‹rr›)}{‹1008*(1+g)›\times10^{-6}}\left(\frac{188}{204}\right)=\)‹ANS›.")
@c.t(2)
def gid(r):
    (m, T), (gn, g) = r.choice([(1, 252), (2, 504), (3, 1008), (3, 1008)]), r.choice([("1/4", .25), ("1/8", .125), ("1/16", .0625), ("1/32", .03125)]); v = T * g * .3; return N(r"ISDB-T works in mode ‹m› (\(T_u=‹T›\ \mathrm{\mu s}\)) with a guard interval of ‹gn›. Find the largest path difference of an echo inside the guard interval.", v, [T * .3, v / 2, T * (1 + g) * .3, v * 3], "km", r"\(T_g=‹T›(‹g›)=‹T*g›\ \mathrm{\mu s}\). \((3\times10^8)(‹T*g›\times10^{-6})=\)‹ANS›.")
@c.t(2)
def spc(r):
    T = r.choice([252, 504, 1008, 224, 896]); k = r.random() < .5; n_ = r.choice([432, 1405, 2809, 5617]); return N(r"An OFDM signal has a useful symbol time of ‹T› μs. Find the spacing of its carriers.", 1e3 / T, [T / 1e3, 2e3 / T, 1e3 / T / 2, 1e3 / T / 1.25], "kHz", r"\(\frac{1}{‹T›\times10^{-6}}=\)‹ANS›.") if k else N(r"An OFDM signal has ‹cm(n_)› carriers with a useful symbol time of ‹T› μs. Find its bandwidth.", n_ / T, [n_ * T / 1e6, n_ / T / 2, 6 if abs(n_ / T - 6) > .5 else 8, n_ / T * 1.25], "MHz", r"\(\Delta f=\frac{1}{‹T›\times10^{-6}}=‹1e3/T›\ \mathrm{kHz}\). \(‹n_›(‹1e3/T›)=\)‹ANS›.")
@c.t(2)
def merq(r):
    s, k = r.choice([1, 2, 5, 10]), r.random() < .5; p = r.choice([1, 2, 3, 5, 8, 10]); v = -db20(p / 100); return N(r"The rms error of a digital TV signal is ‹p›% of the rms of the ideal points. Find the MER.", v, [v / 2, v + 6, 100 / p, v * 1.4], "dB", r"\(-20\log\frac{‹p›}{100}=\)‹ANS›.") if k else N(r"A signal has a mean ideal power of ‹s› and a mean error power of \(‹s*p*p/1e4›\). Find the MER.", v, [2 * v, v / 2, v + 10, v - 6], "dB", r"\(10\log\frac{‹s›}{‹s*p*p/1e4›}=\)‹ANS›.")
@c.t(2)
def pkt(r):
    R = r.choice([2, 4, 6, 8, 14.04, 16.85, 18.25, 23.23]); k = r.random() < .5; v = R * 1e6 / 1504; return N(r"A transport stream has \(‹R›\) Mbps. How many packets of 188 bytes pass each second?", v, [R * 1e6 / 188, R * 1e6 / 204 / 8 * .8, v * 2, v / 2], "", r"\(\frac{‹R›\times10^6}{188(8)}=\)‹ANS›.") if k else N(r"A transport stream has \(‹R›\) Mbps before the Reed-Solomon coder (188 to 204 bytes). Find the bit rate after it.", R * 204 / 188, [R * 188 / 204, R + 1.6 * 3, R * 1.5, R * 2], "Mbps", r"\(‹R›\left(\frac{204}{188}\right)=\)‹ANS›.")
@c.t(2)
def prgs(r):
    T, h, a, b = r.choice([14.04, 16.85, 18.25, 19.39]), r.choice([1, 2]), r.choice([5, 6, 7, 8]), r.choice([.3, .5, .8]); v = T - h * a - b; s = r.choice([1.5, 2, 2.5])
    if v < s: return prgs(r)
    n_ = int(v / s + 1e-9); return I(r"A channel of \(‹T›\) Mbps carries ‹h› HD ‹'program' if h==1 else 'programs'› of ‹a› Mbps and \(‹b›\) Mbps of data. How many SD programs of \(‹s›\) Mbps fit in the rest?", n_, [n_ + 1, int(T / s), max(0, n_ - 1)], "programs", r"\(‹T›-‹h›(‹a›)-‹b›=‹v›\ \mathrm{Mbps}\). ‹round(v,2)› ÷ ‹s› = ‹v/s›, rounded down: ‹ANS›.")
c.cases(2, "Which term fits: {}?", {"Guard interval": "the end of each symbol is sent again at its start", "Hierarchical layers": "the center segment has QPSK and the others 64-QAM", "Single-frequency network": "three towers send the same channel, locked to GPS", "Cliff effect": "the picture is perfect and then disappears at once", "Multiplexer": "it joins four programs and data in one transport stream"}, "It is the {k}.")

c.module(3, "Broadcast antennas and towers", "Antennas & towers", "Open course notes on broadcast antennas; tower standards (overview)", r"""
Choose antennas for AM, FM and TV
Compute gain of stacked bays, beam tilt and line loss
Find the height of AM towers and ground systems
Plan tower loads, guys, lighting and grounding
""", r"""
Height of a quarter-wave tower :: h=0.95\,\frac{75}{f(\mathrm{MHz})}\ \mathrm m
Radiated power of an AM tower :: P=I^2R_{rad}
Efficiency of an AM antenna :: \eta=\frac{R_{rad}}{R_{rad}+R_{loss}}
Gain of stacked bays :: G\approx10\log_{10}n+G_1
Gain in dBi and dBd :: G_{dBi}=G_{dBd}+2.15
Beam tilt to the horizon :: \theta=0.0277\sqrt{h}\ \text{degrees}
Phase step for a beam tilt :: \Delta\phi=\frac{360\,d}{\lambda}\sin\theta
Line loss :: L=\frac{a\,l}{100}
Return loss :: RL=20\log_{10}\frac{VSWR+1}{VSWR-1}
Wind force :: F=0.613\,v^2\,C_d\,A
Guy tension :: T=\frac{F_h}{\cos\alpha}
""", r"""
# 3.1 AM antennas
At 1 MHz the wave is 300 m long, so the **whole tower is the antenna**. It stands on an insulator or is fed by folded wires.
@Height of a quarter-wave tower
where: 0.95 = correction for the thickness
@Radiated power of an AM tower
where: R_{rad} = about 36 Ω for a quarter-wave tower over good ground
@Efficiency of an AM antenna
where: R_{loss} = mostly loss in the ground
The ground is the other half of the antenna: usually **120 copper radials**, each a quarter wave long, are buried around the tower. Wet or salty soil is best. An **antenna tuning unit (ATU)** matches the tower to 50 Ω. Two or more towers make a **directional pattern** to protect other stations.

# 3.2 FM and TV antennas
!bays | An FM antenna with four bays and its narrow vertical beam. | 480
Several **bays** are stacked on the tower. The beam gets narrow in the vertical plane, but it still covers all directions.
@Gain of stacked bays
where: n = number of bays, about one wavelength apart ; G_1 = gain of one bay: about 0 dBd for horizontal, −3 dBd when the power is split into two polarizations
@Gain in dBi and dBd
| Antenna | Use
| **Ring, dipole bays** (circular polarization) | FM; good for cars and portable radios
| **Panel array** | FM and TV with several stations, wide band
| **Slot antenna** | UHF TV; slots in a pipe
| Superturnstile (batwing) | old VHF TV
| Yagi, log-periodic | reception at home
**Beam tilt:** from a high tower, a beam to the horizon would pass over near towns, so it is tilted down.
@Beam tilt to the horizon
where: h = height of the antenna above the area (m)
@Phase step for a beam tilt
where: d = distance of the bays ; \Delta\phi = phase delay from one bay to the next lower one. **Null fill** covers the dark rings near the tower.

# 3.3 Feed lines
@Line loss
where: a = loss in dB for 100 m ; l = length in m
| Line | Loss at 100 MHz | Note
| 7/8 inch foam coax | about 1.2 dB/100 m | small FM
| 1 5/8 inch air coax | about 0.65 dB/100 m | needs dry air or nitrogen
| 3 1/8 inch rigid line | about 0.3 dB/100 m | high power
| Waveguide | very low at UHF | large
**Dry air or nitrogen** under pressure keeps water out. A falling pressure shows a leak.
@Return loss
A return loss of 26 dB is a VSWR of 1.1. A **TDR** or network analyzer finds the place of a fault.

# 3.4 Towers
| Type | Good | Bad
| **Self-supporting** | little land | heavy, more steel
| **Guyed mast** | cheap for great height | needs land for the guy anchors
| Monopole, rooftop | small | low height
@Wind force
where: v = wind speed in m/s ; C_d = drag factor, 1.2 for round and 2 for flat parts ; A = area (m²)
Force grows with the square of the wind: a typhoon of 70 m/s pushes 4 times more than 35 m/s.
@Guy tension
where: F_h = horizontal pull ; \alpha = angle between the guy and the ground
ex: wind on an antenna
Flat panel of 4 m², 60 m/s.
$ F&=0.613(60)^2(2)(4)=17\,654\ \mathrm N
ans: 17.7 kN, the weight of 1.8 tonnes, pushing sideways
- **Lights and paint** (orange and white) for aircraft; **CAAP** sets the rules.
- **Lightning rod**, down conductors, and a ground ring below 5 to 10 Ω.
- Inspect bolts, rust, guy tension and lights at least once a year and after each strong typhoon.

tip: Key ideas
- AM: the tower radiates; the ground matters.
- FM/TV: the antenna is on top; height matters.
- Twice the bays: +3 dB.
- Twice the wind: four times the force.

trap:
- An AM tower that is touched or climbed while on air.
- dBi and dBd mixed up.
- Water in the coax.
- New antennas on an old tower without a load study.
""", r"""
In AM broadcasting, what is the radiator? :: The tower itself :: A dish on the roof :: A small dipole :: The guy wires only :: The wave is hundreds of metres long.
How many ground radials does a classic AM antenna have? :: 120 :: 4 :: 12 :: 1000 :: Each a quarter wave long.
What happens to the gain when the number of FM bays doubles? :: It rises by 3 dB :: It rises by 6 dB :: It falls by 3 dB :: Nothing :: 10 log 2.
Which polarization is best for car and portable FM radios? :: Circular :: Horizontal only :: None :: Radial :: It serves antennas in any position.
Why is the beam of a high TV antenna tilted down? :: So that it does not pass over the towns :: To save power supplies :: To warm the ground :: To reach satellites :: Beam tilt.
What keeps water out of air-filled coax? :: Dry air or nitrogen under pressure :: Paint :: Salt :: Grease only :: A leak shows as lost pressure.
Which tower needs the most land? :: Guyed mast :: Self-supporting tower :: Monopole :: Rooftop pole :: The guys reach far.
If the wind speed doubles, the force on a tower becomes :: 4 times larger :: 2 times larger :: 8 times larger :: equal :: v².
Who sets the rules for tower lights and paint in the Philippines? :: CAAP :: MTRCB :: DTI :: COMELEC :: Civil aviation.
Which antenna is common for UHF TV transmitters? :: Slot antenna :: Ferrite rod :: Long wire :: Beverage :: Slots in a metal pipe.
What does an ATU do? :: It matches the AM tower to the line :: It lights the tower :: It records the log :: It cools the tubes :: Antenna tuning unit.
What does null fill do? :: It covers the weak zones near the tower :: It fills the coax :: It repairs the ground :: It adds stations :: Zeros of the vertical pattern.
Which instrument finds the place of a fault in a feed line? :: TDR or network analyzer :: Voltmeter :: Lux meter :: VU meter :: Time of the reflection.
Two or more AM towers are used to :: shape the pattern :: save copper :: carry TV :: hold a flag :: Protect other stations.
An antenna of 6 dBd has how many dBi? :: 8.15 :: 3.85 :: 6 :: 12 :: +2.15 dB.
""")
@c.t(3)
def qwt(r):
    f = r.choice([.567, .594, .666, .702, .81, .882, .918, 1.026, 1.134, 1.188, 1.314, 1.494]); return N(r"Find the height of a quarter-wave AM tower for ‹round(f*1e3)› kHz (factor 0.95).", .95 * 75 / f, [.95 * 150 / f, .95 * 300 / f, .95 * 75 * f, 75 / f * .5], "m", r"\(0.95\left(\frac{75}{‹f›}\right)=\)‹ANS›.")
@c.t(3)
def ame(r):
    R, l = r.choice([10, 20, 30, 36, 50]), r.choice([1, 2, 3, 4, 5, 10]); P_ = r.choice([1, 5, 10, 25, 50]); k = r.random() < .5; i = math.sqrt(P_ * 1e3 / (R + l)); return N(r"An AM tower has a radiation resistance of ‹R› Ω and a loss resistance of ‹l› Ω. Find its efficiency.", R / (R + l) * 100, [l / (R + l) * 100, (R - l) / R * 60, l / R * 100, R / (R + l) * 60], r"\%", r"\(\frac{‹R›}{‹R›+‹l›}\times100=\)‹ANS›.") if k else N(r"‹P_› kW go into an AM tower with a radiation resistance of ‹R› Ω and a loss resistance of ‹l› Ω. Find the current at its base.", i, [math.sqrt(P_ * 1e3 / R) if l / R > .1 else i * 2, P_ * 1e3 / (R + l) / 10, i / 2, i * math.sqrt(2)], "A", r"\(\sqrt{\frac{‹P_*1e3›}{‹R›+‹l›}}=\)‹ANS›.")
@c.t(3)
def bay(r):
    n_, g = r.choice([2, 4, 6, 8, 10, 12, 16]), r.choice([0, -3, 2, 7]); v = db(n_) + g; return N(r"An antenna has ‹n_› equal bays, and one bay has ‹g› dBd. Estimate its gain.", v, [2 * db(n_) + g, n_ + g + 4, db(n_) - g if g else db(n_) + 3, v + 2.15], "dBd", r"\(10\log‹n_›‹'+' if g>=0 else '-'›‹abs(g)›=\)‹ANS›.") if abs(v) > .8 else bay(r)
@c.t(3)
def lll(r):
    a, l, P_ = r.choice([.3, .65, .9, 1.2, 1.8]), r.choice([50, 80, 100, 120, 150, 200]), r.choice([1, 5, 10, 20]); L_ = a * l / 100; v = P_ * 10 ** (-L_ / 10); return N(r"‹P_› kW go into ‹l› m of coax with a loss of \(‹a›\) dB for 100 m. Find the power at the antenna.", v, [P_ - L_ if P_ > 2 * L_ and abs(P_ - L_ - v) > .04 * v else P_ * .4, P_ * 10 ** (-L_ / 20) if L_ > .4 else P_ * 1.2, P_ * (1 - 10 ** (-L_ / 10)), v / 2], "kW", r"\(L=\frac{‹a›(‹l›)}{100}=‹L_›\ \mathrm{dB}\). \(‹P_›\times10^{-‹L_›/10}=\)‹ANS›.")
@c.t(3)
def rlq(r):
    s = r.choice([1.05, 1.1, 1.15, 1.2, 1.3, 1.5, 2]); v = db20((s + 1) / (s - 1)); return N(r"An antenna has a VSWR of ‹s›. Find its return loss.", v, [v / 2, db20(s) * 10, v + 6, v * 1.4], "dB", r"\(20\log\frac{‹s›+1}{‹s›-1}=\)‹ANS›.")
@c.t(3)
def wnd(r):
    v, A, (n_, C_) = r.choice([35, 40, 50, 55, 60, 70]), r.choice([.5, 1, 2, 3, 5]), r.choice([("flat", 2), ("round", 1.2)]); F_ = .613 * v * v * C_ * A; k = r.random() < .7; h = r.choice([30, 50, 80, 100]); return N(r"An antenna with ‹n_› parts (\(C_d=‹C_›\)) has an area of \(‹A›\ \mathrm{m^2}\). Find the wind force at ‹v› m/s.", F_ / 1e3, [.613 * v * C_ * A / 10, .613 * v * v * A / 1e3, F_ / 2e3, F_ / 500], "kN", r"\(0.613(‹v›)^2(‹C_›)(‹A›)=\)‹ANS›.") if k else N(r"The wind pushes with \(‹F_/1e3›\) kN on an antenna at a height of ‹h› m of a self-supporting tower. Find the bending moment at the base.", F_ * h / 1e3, [F_ * h / 2e3, F_ / h, F_ * h / 1e4, F_ * h / 500], r"kN\cdot m", r"\(‹F_/1e3›(‹h›)=\)‹ANS›.")
@c.t(3)
def guy(r):
    F_, a = r.choice([5, 8, 10, 15, 20]), r.choice([40, 45, 50, 55, 60]); k = r.random() < .5; h = r.choice([30, 50, 60, 90]); return N(r"A guy wire makes ‹a›° with the ground and must hold a horizontal pull of ‹F_› kN. Find its tension.", F_ / cosp(a), [F_ * cosp(a), F_ / sinp(a) if a != 45 else F_, F_ * math.tan(rad(a)) if a != 45 else F_ * 2, F_ * 2.4], "kN", r"\(\frac{‹F_›}{\cos‹a›^\circ}=\)‹ANS›.") if k else N(r"A guy is fixed at ‹h› m of a mast and makes ‹a›° with the ground. How far from the base is its anchor?", h / math.tan(rad(a)), [h * math.tan(rad(a)) if a != 45 else h * 2, h / sinp(a), h * cosp(a), h / math.tan(rad(a)) / 2], "m", r"\(\frac{‹h›}{\tan‹a›^\circ}=\)‹ANS›.")
@c.t(3)
def tilt(r):
    h = r.choice([100, 200, 300, 400, 500, 800, 1000]); f, d_ = r.choice([98, 575, 605, 650]), r.choice([.9, 1]); t = r.choice([.5, .75, 1, 1.5, 2]); k = r.random() < .5; return N(r"An antenna stands ‹h› m above the area. Find the beam tilt that points at the radio horizon.", .0277 * math.sqrt(h), [.0277 * h / 10, .0277 * math.sqrt(h) * 2, math.sqrt(h) / 10, .0277 * math.sqrt(h) / 2], r"^\circ", r"\(0.0277\sqrt{‹h›}=\)‹ANS›.") if k else N(r"The bays of an antenna are ‹d_› wavelengths apart. Which phase step between them gives a beam tilt of ‹t›°?", 360 * d_ * sinp(t), [360 * d_ * t / 100, t, 180 * d_ * sinp(t), 360 * d_ * sinp(t) * 1.6], r"^\circ", r"\(360(‹d_›)\sin‹t›^\circ=\)‹ANS›.")
c.cases(3, "Which antenna or tower fits: {}?", {"Quarter-wave tower with radials": "an AM station at 702 kHz", "Circularly polarized bays": "an FM station for cars and phones", "Slot antenna": "a digital TV transmitter on channel 27", "Guyed mast": "a cheap 150 m tower on a wide field", "Self-supporting tower": "a 60 m tower on a small city lot"}, "The best fit: {k}.")

c.module(4, "Coverage and field-strength calculations", "Coverage", "Open course notes on propagation; ITU-R overviews", r"""
Compute field strength in free space and over ground
Find the radio horizon and the service radius
Use desired-to-undesired ratios and contours
Plan gap fillers and single-frequency networks
""", r"""
Field in free space from ERP :: E=\frac{222\sqrt{ERP(\mathrm{kW})}}{d(\mathrm{km})}\ \mathrm{mV/m}
Field in dB :: E_{dB\mu}=106.9+10\log_{10}ERP_{kW}-20\log_{10}d_{km}
Radio horizon :: d=4.12\left(\sqrt{h_t}+\sqrt{h_r}\right)
Field with a ground reflection :: E\approx E_0\,\frac{4\pi h_th_r}{\lambda\,d}
Power from field strength :: P_{dBm}=E_{dB\mu}+G_i-20\log_{10}f_{MHz}-77.2
AM field over good ground :: E=\frac{300\sqrt{P(\mathrm{kW})}}{d(\mathrm{km})}\ \mathrm{mV/m}
Desired to undesired ratio :: D/U=E_D-E_U
Area served :: A=\pi r^2
People served :: N=A\,\rho
Allowed path difference in an SFN :: \Delta d=c\,T_g
""", r"""
A license gives power, height and place. The question is: how strong is the signal in each town?

# 4.1 Field strength
Broadcasters use the field strength **E** in mV/m or in **dBμV/m** (0 dB is 1 μV/m).
@Field in free space from ERP
@Field in dB
where: ERP_{kW} = effective radiated power over a dipole ; d_{km} = distance
Twice the distance: −6 dB. Ten times the power: +10 dB, so the field is only 3.16 times larger.

# 4.2 VHF and UHF
These waves go almost straight. The atmosphere bends them a little, as if the earth were 4/3 larger.
@Radio horizon
where: h_t,\ h_r = antenna heights in m ; d = km
!horizon | Line of sight between a hill and a home. | 560
Near the ground, the direct and the reflected wave partly cancel:
@Field with a ground reflection
where: E_0 = field in free space ; h_t,\ h_r = heights ; \lambda = wavelength ; d = distance, all in metres. Use it when the fraction is well below 1.
Now twice the distance gives −12 dB, and **twice the height gives +6 dB**. So height is worth more than power.
**HAAT** (height above average terrain) is the height over the mean ground from 3 to 16 km around. Real planning uses ITU-R P.1546 curves or terrain software, since hills and buildings make **shadows**.
@Power from field strength
where: G_i = receive antenna gain in dBi ; f_{MHz} = frequency

# 4.3 AM
AM uses the **ground wave**, which follows the earth. It reaches farther with low frequency, high soil conductivity and over **sea water**.
@AM field over good ground
where: P = power into a quarter-wave tower. Ground loss lowers the value at a distance.
At night the **sky wave** comes back from the ionosphere and makes **fading** and interference far away.

# 4.4 How much is enough?
| Service | Field for good service (about)
| AM in a city | 80 dBμ (10 mV/m)
| AM in the country | 54 to 66 dBμ (0.5 to 2 mV/m)
| FM stereo in a city | 66 to 74 dBμ
| FM stereo in the country | **54 dBμ** (0.5 mV/m)
| ISDB-T with a roof antenna | about **51 dBμ**
| ISDB-T indoors or mobile | 65 to 80 dBμ
A **contour** joins places with the same field.
ex: field of an FM station
25 kW ERP, 40 km, free space.
$ E&=106.9+10\log25-20\log40=88.8\ \mathrm{dB\mu V/m}
ans: 88.8 dBμ, about 28 mV/m. Real ground gives much less; 40 km may be near the horizon.

# 4.5 Interference
@Desired to undesired ratio
where: E_D,\ E_U = fields in dBμ
| Case (FM stereo) | Needed D/U
| Same channel | 37 to 45 dB
| 200 kHz away | about 6 to 7 dB
| 400 kHz away | −20 dB or so
Digital TV in the same channel needs only about 20 dB (64-QAM 3/4), so channels can be used again more closely.

# 4.6 People and networks
@Area served
@People served
where: \rho = people in one km²
**Gap fillers** (small transmitters) cover valleys and tunnels. In an SFN all sites share one channel:
@Allowed path difference in an SFN
where: T_g = guard interval. Echoes with a longer way disturb.
Check the plan with a **drive test**: a car with a calibrated antenna, a receiver and GPS.

tip: Key ideas
- Field: 20 log of distance, 10 log of power.
- Height beats power.
- 54 dBμ = 0.5 mV/m.
- Digital: a threshold, not a slow decrease.

trap:
- Free-space values used for real ground.
- ERP and EIRP mixed up (factor 1.64).
- Kilometres and metres in one formula.
- Median values taken as sure values.
""", r"""
A field of 0 dBμV/m is :: 1 μV/m :: 1 mV/m :: 0 V/m :: 1 V/m :: The reference.
If the ERP becomes 100 times larger, the field in free space becomes :: 10 times larger :: 100 times larger :: 2 times larger :: 20 times larger :: E follows the square root of P.
Twice the distance in free space changes the field by :: −6 dB :: −3 dB :: −12 dB :: −20 dB :: 20 log 2.
For VHF near the ground, doubling the antenna height gives about :: +6 dB :: +3 dB :: +1 dB :: no change :: Field follows h.
HAAT means :: height above average terrain :: high altitude antenna tower :: half amplitude at a town :: hours after air time :: Ground from 3 to 16 km.
Which wave carries AM broadcasting by day? :: Ground wave :: Sky wave :: Space wave to satellites :: Surface acoustic wave :: It follows the earth.
Over which surface does an AM ground wave lose the least? :: Sea water :: Dry rock :: City :: Dry sand :: High conductivity.
Why do distant AM stations appear at night? :: The ionosphere returns the sky wave :: They raise their power :: The towers grow :: The ground cools :: The D layer is gone.
Which effect lowers VHF fields behind a hill? :: Shadowing :: Modulation :: Pre-emphasis :: Aliasing :: Use a gap filler.
What joins all places with the same field strength? :: A contour :: A radial :: A guy :: A null :: On the map.
Which ratio compares the wanted with the unwanted station? :: D/U :: S/N of audio :: VSWR :: MER only :: Desired to undesired.
What is a gap filler? :: A small transmitter for a shadow area :: A part of the tower :: A filter :: A filler program :: For valleys and tunnels.
How is a coverage plan checked in the field? :: Drive test :: Paint test :: Load test of the tower :: Listening in the studio :: Measured fields with GPS.
The 4/3 earth radius takes care of :: bending of waves in the atmosphere :: mountains :: the tide :: the moon :: Standard refraction.
In an SFN, a signal that arrives later than the guard interval is :: interference :: useful :: stronger :: filtered by the antenna :: It disturbs the next symbol.
""")
@c.t(4)
def fdq(r):
    P_, d_ = r.choice([1, 2, 5, 10, 20, 25, 50, 60, 100]), r.choice([5, 8, 10, 15, 20, 30, 40, 50, 60]); k = r.random() < .5; v = 106.9 + db(P_) - db20(d_); E = 222 * math.sqrt(P_) / d_; return N(r"A station has an ERP of ‹P_› kW. Find the free-space field at ‹d_› km in dBμV/m.", v, [106.9 + db20(P_) - db20(d_) if P_ > 1 else v + 6, 106.9 + db(P_) - db(d_), 106.9 + db(P_) + db20(d_), v - 10], "dB\\mu V/m", r"\(106.9+10\log‹P_›-20\log‹d_›=\)‹ANS›.") if k else N(r"A station has an ERP of ‹P_› kW. Find the free-space field at ‹d_› km in mV/m.", E, [222 * P_ / d_ if P_ != 1 else E * 2, 222 * math.sqrt(P_) / d_ ** 2 * 5, E / 2, E * 1.64], "mV/m", r"\(\frac{222\sqrt{‹P_›}}{‹d_›}=\)‹ANS›.")
@c.t(4)
def hrz(r):
    a, b = r.choice([50, 80, 100, 150, 200, 300, 500, 800]), r.choice([1.5, 4, 9, 10, 16]); return N(r"The transmit antenna is ‹a› m high and the receive antenna ‹b› m. Find the radio horizon.", 4.12 * (math.sqrt(a) + math.sqrt(b)), [4.12 * math.sqrt(a + b) if b > 3 else 4.12 * math.sqrt(a) * .7, 3.57 * (math.sqrt(a) + math.sqrt(b)), 4.12 * (a + b) / 10, 2 * 4.12 * math.sqrt(a)], "km", r"\(4.12(\sqrt{‹a›}+\sqrt{‹b›})=\)‹ANS›.")
@c.t(4)
def ref2(r):
    P_, h, hr, f, d_ = r.choice([10, 25, 50, 100]), r.choice([100, 150, 200, 300]), r.choice([9, 10]), r.choice([90, 100, 105]), r.choice([20, 30, 40, 50]); lam = 300 / f; E0 = 222 * math.sqrt(P_) / d_; dphi = 4 * pi * h * hr / (lam * d_ * 1e3); v = E0 * dphi
    if dphi > .55: return ref2(r)
    return N(r"An FM station (‹f› MHz) has ‹P_› kW ERP at ‹h› m. The receiver at ‹d_› km has an antenna at ‹hr› m. In free space the field would be \(‹E0›\) mV/m. The ground reflection multiplies it by \(\frac{4\pi h_th_r}{\lambda d}\). Find the field.", v, [E0, E0 * dphi / 2, E0 * dphi * 3, E0 * (1 - dphi)], "mV/m", r"\(\lambda=\frac{300}{‹f›}=‹lam›\ \mathrm m\). \(\frac{4\pi(‹h›)(‹hr›)}{‹lam›(‹d_*1000›)}=‹dphi›\). \(‹E0›(‹dphi›)=\)‹ANS›.")
@c.t(4)
def amf(r):
    P_, d_ = r.choice([1, 5, 10, 25, 50]), r.choice([1, 5, 10, 20, 30, 50]); k = r.random() < .5; E = 300 * math.sqrt(P_) / d_; g = r.choice([2, 5, 10]); return N(r"An AM station sends ‹P_› kW from a quarter-wave tower. Find the field at ‹d_› km without ground loss.", E, [300 * P_ / d_ if P_ > 1 else E * 2, E / 2, 222 * math.sqrt(P_) / d_, E / d_ if d_ > 1 else E / 3], "mV/m", r"\(\frac{300\sqrt{‹P_›}}{‹d_›}=\)‹ANS›.") if k else N(r"An AM station sends ‹P_› kW from a quarter-wave tower. At which distance is the field ‹g› mV/m, without ground loss?", 300 * math.sqrt(P_) / g, [300 * P_ / g if P_ > 1 else 300 / g * 2, 300 * math.sqrt(P_) / g / 2, 222 * math.sqrt(P_) / g, 300 * math.sqrt(P_) / g ** 2 * 1.3], "km", r"\(\frac{300\sqrt{‹P_›}}{‹g›}=\)‹ANS›.")
@c.t(4)
def duq(r):
    a, b, m = r.choice([54, 60, 66, 70, 74]), r.choice([14, 20, 25, 30, 40, 48]), r.choice([("FM stereo in the same channel", 37), ("digital TV in the same channel", 20), ("FM 200 kHz away", 6)]); v = a - b; ok = v >= m[1]
    if v == m[1]: return duq(r)
    return Mc(r"The wanted station gives ‹a› dBμV/m, the unwanted one ‹b› dBμV/m. ‹m[0][0].upper()+m[0][1:]› needs a D/U of ‹m[1]› dB. Is the reception protected?", [f"{'Yes' if ok else 'No'}, D/U is {v} dB", f"{'No' if ok else 'Yes'}, D/U is {v} dB", f"Yes, D/U is {a + b} dB", f"No, D/U is {b - a} dB"], r"‹a› − ‹b› = ‹v› dB, compared with ‹m[1]› dB.")
@c.t(4)
def popq(r):
    a, d_ = r.choice([15, 20, 25, 30, 40, 50]), r.choice([100, 200, 300, 500, 1000]); s = r.choice([60, 70, 80, 90, 100]); v = pi * a * a * d_ * s / 100 / 1e3; return N(r"A station serves a circle of ‹a› km radius with ‹d_› people in one km². Terrain leaves ‹s›% of the area with a good signal. How many people are served, in thousands?", v, [pi * a * a * d_ / 1e3 if s < 100 else v / 2, 2 * pi * a * d_ * s / 100 / 1e3, 4 * v, v / 4], "thousand", r"\(\pi(‹a›)^2=‹pi*a*a›\ \mathrm{km^2}\). \(‹pi*a*a›(‹d_›)(‹s/100›)=\)‹ANS›.")
@c.t(4)
def p2e(r):
    E, f, g = r.choice([48, 51, 55, 60, 70, 80]), r.choice([98, 479, 527, 575, 605, 677]), r.choice([0, 2, 6, 8, 10, 12]); v = E + g - db20(f) - 77.2; return N(r"The field is ‹E› dBμV/m at ‹f› MHz. Find the power from an antenna with ‹g› dBi (no cable loss).", v, [v + 77.2 - 107 + 20, E - db20(f) - 77.2 - g - 3, v + 30, v / 2], "dBm", r"\(‹E›+‹g›-20\log‹f›-77.2=\)‹ANS›.")
@c.t(4)
def sfnd(r):
    a, b, (gn, g) = r.choice([10, 20, 30, 40, 60]), r.choice([15, 35, 50, 70, 90, 110]), r.choice([("1/8", 126), ("1/16", 63), ("1/4", 252)]); d_ = abs(b - a); t = d_ / .3; ok = t <= g
    if d_ == 0 or abs(t - g) < 6: return sfnd(r)
    return Mc(r"A home is ‹a› km from one transmitter of an SFN and ‹b› km from another. ISDB-T mode 3 has a guard interval of ‹gn› (‹g› μs). Do the two signals disturb each other?", [f"{'No' if ok else 'Yes'}, the delay is {sig(t, 4)} μs", f"{'Yes' if ok else 'No'}, the delay is {sig(t, 4)} μs", f"{'Yes' if ok else 'No'}, the delay is {sig(b / .3, 4)} μs" if sig(b / .3, 4) != sig(t, 4) else "Yes, always", "It depends only on the power"], r"The path difference is ‹d_› km. \(\frac{‹d_›\times10^3}{3\times10^8}=‹t›\ \mathrm{\mu s}\), compared with ‹g› μs.")
@c.t(4)
def ctr(r):
    P_, E = r.choice([1, 5, 10, 25, 50]), r.choice([80, 85, 90, 94, 100]); v = 10 ** ((106.9 + db(P_) - E) / 20); return N(r"At which distance does a station with ‹P_› kW ERP give ‹E› dBμV/m in free space?", v, [10 ** ((106.9 + db(P_) - E) / 10), v / 2, v * 2, 10 ** ((106.9 - E) / 20) if P_ > 1 else v * 3], "km", r"\(20\log d=106.9+10\log‹P_›-‹E›=‹106.9+db(P_)-E›\). \(d=\)‹ANS›.")
c.cases(4, "What is the best remedy: {}?", {"Gap filler": "a small valley has no signal, but all other places are good", "Higher antenna": "the whole edge of the VHF area is too weak near the horizon", "Directional pattern": "an AM station disturbs a station in the north at night", "Shorter path difference or longer guard interval": "echoes from a far SFN site break the picture", "Beam tilt": "the town at the foot of the hill has a weak signal"}, "The best remedy: {k}.")

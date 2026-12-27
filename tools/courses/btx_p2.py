from btx_core import *

c.module(5, "STL, microwave and satellite distribution", "STL, microwave, satellite", "Open course notes on microwave and satellite links", r"""
Choose a studio-transmitter link
Compute path loss, received level, fade margin and Fresnel clearance
Compute dish gain and satellite link quality
Use fiber and IP links with backup
""", r"""
Free-space path loss :: L=92.45+20\log_{10}f_{GHz}+20\log_{10}d_{km}
Received level :: P_r=P_t+G_t+G_r-L-L_{misc}
Fade margin :: FM=P_r-P_{threshold}
Dish gain :: G=10\log_{10}\left[\eta\left(\frac{\pi D}{\lambda}\right)^2\right]
Beam width of a dish :: \theta_{3dB}\approx\frac{70\lambda}{D}
First Fresnel zone :: F_1=17.3\sqrt{\frac{d_1d_2}{f_{GHz}\,d}}
Bulge of the earth :: h=\frac{d_1d_2}{12.75\,k}
Carrier to noise density :: \frac{C}{N_0}=EIRP-L+\frac{G}{T}+228.6
Carrier to noise ratio :: \frac CN=\frac{C}{N_0}-10\log_{10}B
Symbol rate of a transponder :: R_s=\frac{B}{1+\alpha}
Bit rate of DVB-S2 :: R\approx R_s\,\eta_{spec}
Delay of a satellite hop :: t=\frac{2(35\,786)}{300\,000}\approx0.24\ \mathrm s\ \text{or more}
""", r"""
# 5.1 From the studio to the hill
The transmitter often stands on a mountain, far from the studio. The **STL** (studio-transmitter link) brings the program there; a **TSL** brings back measurements and pictures.
| Link | Good | Bad
| **Microwave** (6, 7, 11, 13 GHz …) | own network, low delay | needs line of sight, rain fades above 10 GHz
| **Fiber** | very high rate, no fading | digging, cuts
| **IP over internet or VPN** | cheap | packet loss, delay; needs FEC or SRT
| **Satellite** | whole country at once | 0.25 s delay, rent, rain
| 950 MHz analog STL | simple for radio | old
Use **two different ways** (microwave and fiber) so one failure does not stop the station.

# 5.2 Microwave links
@Free-space path loss
@Received level
where: P_t = dBm ; G = antenna gains in dBi ; L_{misc} = lines and connectors
@Dish gain
where: D = diameter ; \eta = efficiency, 0.55 to 0.7
@Beam width of a dish
where: \theta_{3dB} = degrees; D and λ in the same unit
@Fade margin
A margin of 30 to 40 dB is usual for a very reliable link.
!link | A microwave link with its Fresnel zone and the earth bulge. | 600
@First Fresnel zone
where: F_1 = radius in m ; d_1,\ d_2 = distances to both ends in km ; d = whole distance in km
Keep at least **60%** of F₁ free.
@Bulge of the earth
where: h = metres ; d_1, d_2 = km ; k = 4/3
ex: a 40 km link at 7 GHz
30 dBm, two dishes of 38 dBi, 4 dB of other losses, threshold −75 dBm.
$ L&=92.45+20\log7+20\log40=141.4\ \mathrm{dB}
$ P_r&=30+38+38-141.4-4=-39.4\ \mathrm{dBm}
$ FM&=-39.4+75=35.6\ \mathrm{dB}
ans: 35.6 dB of margin
**Diversity** (two antennas or two frequencies) helps against multipath fading over water.

# 5.3 Satellite distribution
A **geostationary** satellite stands 35,786 km above the equator. One uplink reaches all relay stations and cable systems.
| Band | Up / down | Note
| **C** | 6 / 4 GHz | little rain fade, dishes of 2.4 m and more; good for the tropics
| **Ku** | 14 / 12 GHz | small dishes (DTH), rain fade
| Ka | 30 / 20 GHz | very high rate, strong rain fade
!sat | Uplink, transponder and downlinks to relay stations. | 560
@Carrier to noise density
where: EIRP = dBW ; L = path loss, about 196 dB in C band down and 205 dB in Ku band down ; G/T = quality of the receiver (dB/K) ; 228.6 = Boltzmann constant in dB
@Carrier to noise ratio
where: B = bandwidth in Hz
@Symbol rate of a transponder
where: \alpha = roll-off, 0.05 to 0.35
@Bit rate of DVB-S2
where: \eta_{spec} = bits per symbol: QPSK 3/4: 1.49; 8PSK 3/4: 2.23; 16APSK 3/4: 2.97
@Delay of a satellite hop
**SNG** and **DSNG** trucks send live news over satellite. **Cellular bonding** packs join several 4G/5G modems and are now common.
**Sun outage:** in days around the equinoxes, the sun stands behind the satellite for some minutes and its noise covers the signal.

# 5.4 IP links
- **FEC** and retransmission (**SRT, RIST**) repair lost packets.
- A **jitter buffer** makes the flow even but adds delay.
- Encrypt the link and separate it from the office network.
- MPEG transport stream over UDP/RTP: 7 packets of 188 bytes in one IP packet.

tip: Key ideas
- Path loss: 92.45 + 20 log f + 20 log d.
- 60% of the first Fresnel zone must be free.
- C band for rain, Ku band for small dishes.
- Two different routes.

trap:
- dBm and dBW mixed up (30 dB).
- Trees that grow into the Fresnel zone.
- Forgetting satellite delay in live talks.
- One power supply for both links.
""", r"""
What does an STL connect? :: The studio and the transmitter :: Two cameras :: The tower and the ground :: The viewer and the station :: Studio-transmitter link.
How much of the first Fresnel zone should be free? :: At least 60% :: 10% :: 0% :: Exactly 100% :: Else diffraction loss.
Which satellite band suffers least from rain? :: C band :: Ku band :: Ka band :: V band :: 4 GHz down.
How high is a geostationary satellite? :: 35,786 km :: 20,200 km :: 800 km :: 384,000 km :: Above the equator.
What does fade margin mean? :: How far the received level is above the threshold :: The loss in the cable :: The gain of the dish :: The rain rate :: In dB.
Twice the diameter of a dish raises its gain by :: 6 dB :: 3 dB :: 2 dB :: 12 dB :: D².
What is a sun outage? :: The sun's noise covers the satellite signal for minutes :: A solar panel fails :: Night at the satellite :: A storm on earth :: Near the equinoxes.
Why use two different routes for the STL? :: One failure does not stop the station :: It doubles the sound level :: It saves power :: Rules ask for stereo :: Redundancy.
What does cellular bonding do? :: It joins several mobile modems for one live signal :: It glues antennas :: It builds towers :: It locks phones :: For live news.
What repairs lost packets on an IP link? :: FEC and retransmission :: A larger dish :: Pre-emphasis :: A dummy load :: SRT, RIST.
A small beam width means that the dish :: must be pointed very well :: covers a whole country :: has low gain :: works without line of sight :: High gain.
Why does the earth bulge matter on long links? :: The ground can block the path in the middle :: The dish becomes heavier :: The air is thinner :: Rain is stronger :: Raise the antennas.
What is DTH? :: Satellite TV sent directly to homes :: A type of fiber :: Digital tower height :: Double tuned hub :: Mostly Ku band.
The delay of one satellite hop is about :: 0.25 s :: 2 ms :: 5 s :: 25 μs :: Long for a conversation.
What is G/T of an earth station? :: A measure of how well it receives :: Its weight :: Its price :: The gain of the transmitter :: Gain over noise temperature.
""")
@c.t(5)
def fsl(r):
    f, d_ = r.choice([2, 4, 6, 7, 11, 13, 18, 23]), r.choice([5, 10, 15, 20, 30, 40, 50]); v = 92.45 + db20(f) + db20(d_); return N(r"Find the free-space path loss of a ‹d_› km link at ‹f› GHz.", v, [32.45 + db20(f) + db20(d_), v - db20(d_), 92.45 + db(f) + db(d_), v + 20], "dB", r"\(92.45+20\log‹f›+20\log‹d_›=\)‹ANS›.")
@c.t(5)
def rsl(r):
    P_, a, b, f, d_, m, t = r.choice([20, 27, 30, 33]), r.choice([32, 35, 38, 41]), r.choice([32, 35, 38, 41]), r.choice([6, 7, 11, 13]), r.choice([10, 20, 30, 40, 50]), r.choice([2, 3, 4, 6]), r.choice([-70, -75, -78, -80]); L_ = 92.45 + db20(f) + db20(d_); v = P_ + a + b - L_ - m; k = r.random() < .5; return N(r"A ‹f› GHz link of ‹d_› km has \(P_t=‹P_›\) dBm, dishes of ‹a› and ‹b› dBi and ‹m› dB of other losses. The path loss is \(‹L_›\) dB. Find the received level.", v, [P_ + a + b - L_ + m - 12, P_ + a - L_ - m, v + 25, v / 2], "dBm", r"\(‹P_›+‹a›+‹b›-‹L_›-‹m›=\)‹ANS›.") if k else N(r"A link has a received level of \(‹v›\) dBm, and the receiver needs ‹t› dBm. Find the fade margin.", v - t, [-v - t, t - v, (v - t) / 2, -t], "dB", r"\(‹v›-(‹t›)=\)‹ANS›.")
@c.t(5)
def dsh(r):
    D, f, e = r.choice([.6, .9, 1.2, 1.8, 2.4, 3, 3.7, 4.5]), r.choice([4, 6, 7, 11, 12, 14]), r.choice([.55, .6, .65]); lam = .3 / f; g = db(e * (pi * D / lam) ** 2); k = r.random() < .65; return N(r"Find the gain of a \(‹D›\) m dish at ‹f› GHz with an efficiency of ‹e›.", g, [db((pi * D / lam) ** 2) + 4, g / 2, g - 9, g + 6], "dBi", r"\(\lambda=\frac{0.3}{‹f›}=‹lam›\ \mathrm m\). \(10\log\left[‹e›\left(\frac{\pi(‹D›)}{‹lam›}\right)^2\right]=\)‹ANS›.") if k else N(r"Find the beam width of a \(‹D›\) m dish at ‹f› GHz.", 70 * lam / D, [70 * D / lam / 1e3, 35 * lam / D, 140 * lam / D, 70 * lam / D * 3], r"^\circ", r"\(\lambda=‹lam›\ \mathrm m\). \(\frac{70(‹lam›)}{‹D›}=\)‹ANS›.")
@c.t(5)
def frs(r):
    f, d_, p = r.choice([6, 7, 11, 13]), r.choice([10, 20, 30, 40, 50]), r.choice([.5, .5, .3, .2]); a = d_ * p; b = d_ - a; F1 = 17.3 * math.sqrt(a * b / f / d_); k = r.choice([0, 1, 2]); h = a * b / 12.75 / (4 / 3); return [N(r"A ‹f› GHz link is ‹d_› km long. Find the radius of the first Fresnel zone at ‹a› km from one end.", F1, [F1 * .6, F1 / 2, F1 * 1.41, F1 * 2], "m", r"\(17.3\sqrt{\frac{‹a›(‹b›)}{‹f›(‹d_›)}}=\)‹ANS›."), N(r"A ‹f› GHz link is ‹d_› km long. How much clearance is needed at ‹a› km from one end for 60% of the first Fresnel zone?", .6 * F1, [F1, .3 * F1, .6 * F1 * 2, F1 * 1.6 * 1.6], "m", r"\(F_1=17.3\sqrt{\frac{‹a›(‹b›)}{‹f›(‹d_›)}}=‹F1›\ \mathrm m\). \(0.6(‹F1›)=\)‹ANS›."), N(r"A link is ‹d_› km long. Find the bulge of the earth at ‹a› km from one end (k = 4/3).", h, [a * b / 12.75, h / 2, h * 2, d_ * d_ / 12.75 / 1.333 if p != 1 else 1], "m", r"\(\frac{‹a›(‹b›)}{12.75(4/3)}=\)‹ANS›.")][k]
@c.t(5)
def cn0(r):
    E, (L_, bn), g, B = r.choice([36, 38, 40, 48, 50, 52]), r.choice([(196, "C"), (205.5, "Ku")]), r.choice([12, 15, 18, 20, 22, 25]), r.choice([4.5, 9, 18, 27, 36]); x = E - L_ + g + 228.6; v = x - db(B * 1e6); k = r.random() < .5; return N(r"A ‹bn›-band satellite has an EIRP of ‹E› dBW toward a station with G/T = ‹g› dB/K. The path loss is ‹L_› dB. Find \(C/N_0\).", x, [x - 30, E - L_ + g + 200, x - 2 * g, x + 12], "dBHz", r"\(‹E›-‹L_›+‹g›+228.6=\)‹ANS›.") if k else N(r"A satellite link has \(C/N_0=‹x›\) dBHz in a bandwidth of ‹B› MHz. Find the carrier-to-noise ratio.", v, [x - db(B), v / 2, v + 6 if v > 0 else v - 6, x / 4], "dB", r"\(‹x›-10\log(‹B›\times10^6)=\)‹ANS›.") if v > 1.5 else cn0(r)
@c.t(5)
def trr(r):
    B, a, (m, e) = r.choice([9, 18, 27, 36, 54]), r.choice([.05, .1, .2, .25, .35]), r.choice([("QPSK 3/4", 1.49), ("8PSK 3/4", 2.23), ("16APSK 3/4", 2.97), ("8PSK 5/6", 2.48)]); return N(r"A carrier uses ‹B› MHz of a transponder with a roll-off of ‹a› and DVB-S2 ‹m› (‹e› bits per symbol). Find the bit rate.", B / (1 + a) * e, [B * e if a > .05 else B * e * 1.3, B / (1 + a), B * (1 + a) * e if a > .05 else B * e / 2, B / (1 + a) * e / 2], "Mbps", r"\(\frac{‹B›}{1+‹a›}=‹B/(1+a)›\ \mathrm{Mbaud}\). \(‹B/(1+a)›(‹e›)=\)‹ANS›.")
@c.t(5)
def stlb(r):
    n_, a, m, p = r.choice([1, 2, 3]), r.choice([8, 10, 15, 20, 25]), r.choice([1, 2, 5]), r.choice([10, 15, 20]); v = (n_ * a + m) * (1 + p / 100); return N(r"An STL carries ‹n_› ‹'program' if n_==1 else 'programs'› of ‹a› Mbps and ‹m› Mbps of data. FEC and headers add ‹p›%. Find the needed rate.", v, [n_ * a + m, (n_ * a + m) * p / 100, n_ * a * (1 + p / 100) - 1.5, v * 1.5], "Mbps", r"\((‹n_›(‹a›)+‹m›)(‹1+p/100›)=\)‹ANS›.")
@c.t(5)
def udp(r):
    R = r.choice([2, 4, 6, 8, 10, 15, 16.85]); k = r.random() < .5; pps = R * 1e6 / (7 * 188 * 8); return N(r"A transport stream of \(‹R›\) Mbps goes over IP with 7 packets of 188 bytes in each IP packet. How many IP packets are sent each second?", pps, [R * 1e6 / 1504, pps / 2, R * 1e6 / 1500, pps * 2], "", r"\(\frac{‹R›\times10^6}{7(188)(8)}=\)‹ANS›.") if k else N(r"A transport stream of \(‹R›\) Mbps goes over IP with 7 × 188 bytes in each packet. RTP, UDP, IP and Ethernet add 40 + 38 bytes. Find the rate on the line.", R * (1316 + 78) / 1316, [R * 1316 / 1394, R * 1.4, R * 78 / 1316, R * 2], "Mbps", r"\(‹R›\left(\frac{1316+78}{1316}\right)=\)‹ANS›.")
c.cases(5, "Which link fits best: {}?", {"Fiber": "a studio and a transmitter in the same city with ducts in the street", "Microwave": "a studio in town and a transmitter on a hill in line of sight", "Satellite (C band)": "one network feed for 60 relay stations on many rainy islands", "Cellular bonding": "a reporter needs to go live in two minutes from a street"}, "The best fit: {k}.")

c.module(6, "Cable TV and IPTV", "Cable TV & IPTV", "Open course notes on cable television and IP networks", r"""
Compute levels in dBmV along a cable plant
Find noise and distortion of an amplifier cascade
Explain HFC, QAM and channel bonding
Plan IPTV with multicast and quality of service
""", r"""
Level in dBmV :: L=20\log_{10}\frac{V}{1\ \mathrm{mV}}
Power and voltage level :: P_{dBm}=L_{dBmV}-48.75\quad(75\ \Omega)
Cable loss at another frequency :: a_2=a_1\sqrt{\frac{f_2}{f_1}}
Level at a home :: L=L_{out}-L_{cable}-L_{tap}-L_{split}
Noise ratio of one amplifier :: \frac CN=L_{in}+59.2-NF
Noise ratio of a cascade :: \left(\frac CN\right)_n=\frac CN-10\log_{10}n
CTB of a cascade :: CTB_n=CTB-20\log_{10}n
Bit rate of a QAM channel :: R=R_s\log_2M\cdot r
IPTV rate with unicast :: R=N_{viewers}\,b
IPTV rate with multicast :: R=N_{channels}\,b
Homes for one node :: R_{home}=\frac{R_{node}}{N_{active}}
""", r"""
# 6.1 A cable system
!catv | From the headend to the homes. | 620
| Part | Job
| **Headend** | receives satellite and local channels, codes and joins them
| **Trunk / fiber** | carries signals to each area
| **Optical node** | light to RF
| Amplifiers | make up for the cable loss
| **Tap** | takes a small part for some homes
| Drop cable, splitter, **set-top box** | in the home
Old systems were all coax ("tree and branch"). **HFC** (hybrid fiber-coax) uses fiber to a node for 100 to 1000 homes, so only a few amplifiers remain. **FTTH** brings the fiber into the home.
The Philippines uses 6 MHz channels, as in the USA. Cable needs a franchise or permit and rules of the NTC; programs need rights.

# 6.2 Levels
@Level in dBmV
where: V = voltage across 75 Ω. 0 dBmV = 1 mV.
@Power and voltage level
@Cable loss at another frequency
High channels lose more, so amplifiers **tilt** the level: more gain at the top (equalizer).
@Level at a home
| Place | Usual level
| Amplifier output | +35 to +50 dBmV
| Home, analog channel | **0 to +10 dBmV**
| Home, 256-QAM channel | −10 to +10 dBmV
Splitters lose level at each output:
| Splitter | Loss for each output
| 2-way | 3.5 dB
| 4-way | 7 dB
| 8-way | 10.5 to 11 dB
ex: level at a TV set
Tap output of +14 dBmV, 30 m drop with 5 dB, 2-way splitter.
$ L&=14-5-3.5=5.5\ \mathrm{dBmV}
ans: +5.5 dBmV, good

# 6.3 Noise and distortion
@Noise ratio of one amplifier
where: L_{in} = input level in dBmV ; NF = noise figure in dB ; 59.2 = noise in 4 MHz: −59.2 dBmV
@Noise ratio of a cascade
where: n = number of equal amplifiers
@CTB of a cascade
where: CTB = composite triple beat of one amplifier (dB)
Higher levels give less noise but more distortion, so the level must be in the middle. Twice the cascade: noise 3 dB worse, CTB 6 dB worse.

# 6.4 Digital cable
@Bit rate of a QAM channel
where: R_s = symbol rate: 5.36 Mbaud for 256-QAM in 6 MHz ; r = code efficiency, about 0.905
One 6 MHz channel with 256-QAM carries **38.8 Mbps**: 2 to 10 HD programs, depending on the codec. **DOCSIS** brings internet over the same cable; **bonding** joins many channels. **Ingress** (noise that leaks in through bad connectors) hurts the return path at 5 to 42 MHz.
@Homes for one node
where: N_{active} = users who load at the same time

# 6.5 IPTV
**IPTV** sends TV over a **managed** IP network (the operator controls the quality). **OTT** streaming uses the open internet.
@IPTV rate with unicast
@IPTV rate with multicast
where: b = bit rate of one program
!mcast | Unicast sends one copy for each viewer; multicast one copy for each channel. | 560
- Live TV: **multicast** with **IGMP** (the box asks to join a channel group).
- Video on demand: unicast.
- **QoS** gives video priority. Good values: loss below 10⁻⁶ after repair, jitter below 50 ms.
- **Middleware** makes the program guide; **DRM** and **conditional access** protect paid programs.
- Channel change ("zap") takes about 1 s: join, wait for an I frame, fill the buffer.

tip: Key ideas
- 0 dBmV = 1 mV in 75 Ω = −48.75 dBm.
- Splitters: 3.5 dB for each division by two.
- Noise adds with 10 log n, CTB with 20 log n.
- Multicast: rate goes with channels, not viewers.

trap:
- 50 Ω parts in a 75 Ω system.
- Too many splitters before the TV.
- Open ends without a 75 Ω terminator.
- Unicast used for a live event with thousands of viewers.
""", r"""
Which impedance does cable TV use? :: 75 Ω :: 50 Ω :: 300 Ω :: 600 Ω :: Low loss.
0 dBmV is :: 1 mV across 75 Ω :: 1 mW :: 1 V across 50 Ω :: 1 μV :: The reference.
Where does a cable operator receive and join all channels? :: Headend :: Tap :: Node :: Drop :: The start of the network.
What does an optical node do? :: It changes light to RF for the coax :: It makes programs :: It bills users :: It cools the amplifier :: HFC.
What is the loss of a 2-way splitter? :: About 3.5 dB :: 0 dB :: 10 dB :: 20 dB :: Half the power plus a little.
Why do cable amplifiers have a tilt? :: High frequencies lose more in the cable :: The poles lean :: Low channels are digital :: To save power :: Equalization.
When the number of equal amplifiers doubles, the C/N falls by :: 3 dB :: 6 dB :: 1 dB :: 10 dB :: 10 log 2.
Which protocol joins a multicast group for a TV channel? :: IGMP :: DHCP :: SMTP :: FTP :: Internet Group Management Protocol.
For live TV over IP, the network load with multicast depends on :: the number of channels :: the number of viewers :: the screen size :: the number of remotes :: One copy of each channel.
What is OTT? :: Video over the open internet :: A tower type :: A tap with one output :: An optical tester :: No managed network.
What does DOCSIS bring? :: Internet over cable TV networks :: Radio data :: Satellite TV :: Subtitles :: Data over cable.
How much does a 6 MHz channel with 256-QAM carry? :: About 38.8 Mbps :: About 6 Mbps :: About 200 Mbps :: About 1 Mbps :: 5.36 Mbaud × 8 × 0.905.
What is ingress? :: Outside noise that leaks into the cable :: A viewer who enters :: A new channel :: Loss in the tap :: Through bad connectors.
What does conditional access do? :: It lets only paying users see a program :: It opens the headend :: It lowers noise :: It adds captions :: Scrambling and keys.
Why does a channel change take about a second in IPTV? :: Join, wait for an I frame, fill the buffer :: The remote is slow :: The TV must cool down :: DNS search :: GOP length matters.
""")
@c.t(6)
def dbm(r):
    k = r.choice([0, 1, 2]); v = r.choice([.5, 2, 3, 5, 10, 20, 50, 100]); L_ = r.choice([-10, -6, 6, 10, 15, 20, 30, 40]); return [N(r"Find the level of \(‹v›\) mV in dBmV.", db20(v), [db(v), db20(v) + 60, db20(v) + 9, -db20(v)], "dBmV", r"\(20\log‹v›=\)‹ANS›."), N(r"Change ‹L_› dBmV to millivolts.", 10 ** (L_ / 20), [10 ** (L_ / 10), 10 ** (L_ / 20) * 2, 10 ** (-L_ / 20), 10 ** (L_ / 20) / 2], "mV", r"\(10^{‹L_›/20}=\)‹ANS›."), N(r"Change ‹L_› dBmV in a 75 Ω system to dBm.", L_ - 48.75, [L_ + 48.75, L_ - 60, L_ - 30, L_ - 107], "dBm", r"\(‹L_›-48.75=\)‹ANS›.")][k]
@c.t(6)
def hom(r):
    L_, a, l, (n_, s) = r.choice([10, 12, 14, 16, 20]), r.choice([16, 18, 20, 23]), r.choice([15, 20, 25, 30, 40]), r.choice([(2, 3.5), (3, 5.5), (4, 7)]); v = L_ - a * l / 100 - s; return N(r"A tap gives ‹L_› dBmV. The drop cable is ‹l› m long and loses ‹a› dB for 100 m, and a ‹n_›-way splitter loses ‹s› dB. Find the level at the TV set.", v, [L_ - a * l / 100, L_ + a * l / 100 + s, L_ - a - s, L_ - s - a * l / 50 - 2], "dBmV", r"\(‹L_›-\frac{‹a›(‹l›)}{100}-‹s›=\)‹ANS›.") if abs(v) > .4 else hom(r)
@c.t(6)
def cfr(r):
    a, f, g = r.choice([5, 7, 9, 12, 16]), r.choice([55, 100, 211, 400]), r.choice([300, 550, 750, 860, 1000]); 
    if g <= f: return cfr(r)
    return N(r"A coax loses ‹a› dB for 100 m at ‹f› MHz. Estimate its loss at ‹g› MHz.", a * math.sqrt(g / f), [a * g / f, a * (g / f) ** 2 if g / f < 3 else a * g / f * 1.5, a * math.sqrt(f / g), a + db(g / f) * .3], "dB", r"\(‹a›\sqrt{\frac{‹g›}{‹f›}}=\)‹ANS›.")
@c.t(6)
def cnc(r):
    L_, n_, NF = r.choice([8, 10, 12, 15, 18]), r.choice([2, 3, 4, 5, 8, 10, 16, 20]), r.choice([5, 6, 7, 8, 9]); a = L_ + 59.2 - NF; k = r.random() < .5; ct = r.choice([75, 80, 85, 90]); return N(r"‹n_› equal amplifiers have an input level of ‹L_› dBmV and a noise figure of ‹NF› dB. Find the C/N at the end (noise floor −59.2 dBmV).", a - db(n_), [a, a - db20(n_), L_ + 59.2 + NF - db(n_), a - n_], "dB", r"One amplifier: \(‹L_›+59.2-‹NF›=‹a›\ \mathrm{dB}\). \(‹a›-10\log‹n_›=\)‹ANS›.") if k else N(r"One cable amplifier has a CTB of ‹ct› dB. Find the CTB of ‹n_› equal amplifiers in cascade.", ct - db20(n_), [ct - db(n_), ct, ct / n_, ct + db20(n_)], "dB", r"\(‹ct›-20\log‹n_›=\)‹ANS›.")
@c.t(6)
def ampn(r):
    a, d_, g = r.choice([3, 3.5, 4, 5]), r.choice([2, 3, 5, 8, 10]), r.choice([20, 22, 25, 28]); v = math.ceil(a * d_ * 10 / g - 1e-9); return I(r"A trunk of ‹d_› km loses ‹a› dB for 100 m. Each amplifier has a gain of ‹g› dB. How many amplifiers make up for the loss?", v, [v + 1, max(1, v - 1), v + 4], "amplifiers", r"\(‹a›(‹d_*10›)=‹a*d_*10›\ \mathrm{dB}\). ‹a*d_*10› ÷ ‹g› = ‹a*d_*10/g›, rounded up: ‹ANS›.")
@c.t(6)
def qam(r):
    (M, b), s, e = r.choice([(64, 6), (256, 8), (1024, 10), (4096, 12)]), r.choice([5.06, 5.36, 6.95]), r.choice([.9, .905, .92]); k = r.random() < .6; v = s * b * e; n_ = r.choice([4, 8, 16, 24, 32]); return N(r"A cable channel has \(‹s›\) Mbaud with ‹M›-QAM and a code efficiency of ‹e›. Find the net bit rate.", v, [s * b, s * M / 10 * e if M < 300 else v * 2, s * e, v / 2], "Mbps", r"\(\log_2‹M›=‹b›\). \(‹s›(‹b›)(‹e›)=\)‹ANS›.") if k else N(r"A cable modem bonds ‹n_› channels of 38.8 Mbps. ‹n_*10› active homes share them. Find the average rate of a home.", 3.88, [38.8, 38.8 * n_ / 100, .388, 7.76], "Mbps", r"\(\frac{‹n_›(38.8)}{‹n_*10›}=\)‹ANS›.")
@c.t(6)
def ipt(r):
    V, C_, b = r.choice([200, 500, 1000, 2000, 5000]), r.choice([20, 40, 50, 80, 100]), r.choice([2, 4, 5, 8]); k = r.random() < .5; return N(r"‹cm(V)› viewers watch ‹C_› different live channels of ‹b› Mbps. Find the load at the source with multicast.", C_ * b, [V * b, C_ * b / 2, V * b / C_ if V / C_ != C_ else C_ * b * 3, C_ + b], "Mbps", r"One copy of each channel: \(‹C_›(‹b›)=\)‹ANS›.") if k else N(r"‹cm(V)› viewers watch ‹C_› different live channels of ‹b› Mbps. Find the load at the source with unicast.", V * b / 1e3, [C_ * b / 1e3, V * b / 8e3, V * b / C_ / 1e3 * 3, V * b / 2e3], "Gbps", r"One copy for each viewer: \(‹V›(‹b›)=\)‹ANS›.")
@c.t(6)
def zap(r):
    a, g, f, b = r.choice([50, 100, 150]), r.choice([12, 15, 24, 30, 60]), 30, r.choice([200, 300, 500, 800]); v = a + g / f * 500 + b; return N(r"An IPTV box needs ‹a› ms to join a channel, waits on average half a GOP of ‹g› frames (30 frames per second) for an I frame, and fills a buffer of ‹b› ms. Find the average channel change time.", v, [a + g / f * 1e3 + b, a + b, v / 2, v * 1.8], "ms", r"Half a GOP: \(\frac{‹g›}{2(30)}=‹g/f*500›\ \mathrm{ms}\). \(‹a›+‹g/f*500›+‹b›=\)‹ANS›.")
c.cases(6, "Which part of a cable system is this: {}?", {"Headend": "large dishes receive the satellite channels here", "Tap": "it gives a small part of the signal to four homes", "Optical node": "the fiber ends and the coax starts", "Set-top box": "it decodes the paid channels for the TV set", "Terminator": "a 75 Ω resistor at the open end of the cable"}, "It is the {k}.")

c.module(7, "Digital radio and streaming", "Digital radio & streaming", "Overviews of DAB, HD Radio and DRM; open notes on streaming", r"""
Compare DAB+, HD Radio and DRM
Compute streaming bandwidth, data and storage
Explain adaptive streaming, CDN and latency
Plan a stream with backup and music rights
""", r"""
Server bandwidth :: R=N\,b
Data of one listener :: S=\frac{b\,t}{8}
Data of all listeners in a month :: S=\frac{N_{avg}\,b\,t}{8}
Size of a video segment :: S=\frac{b\,t_{seg}}{8}
Latency of segmented streaming :: t\approx t_{enc}+n\,t_{seg}+t_{net}
Capacity of a DAB multiplex :: n=\left\lfloor\frac{C}{b}\right\rfloor
Power of HD Radio sidebands :: P_d=P_a\,10^{-x/10}
Buffer time :: t=\frac{8\,S_{buf}}{b}
Share of the origin :: R_{origin}=R(1-h)
Cost of data :: K=S\,k
""", r"""
# 7.1 Digital radio standards
| Standard | Band | How | Used in
| **DAB / DAB+** | VHF III, 174 to 240 MHz | OFDM, many programs in 1.536 MHz | Europe, Australia
| **HD Radio (IBOC)** | same FM or AM channel | digital sidebands beside the analog signal | USA; on air in the Philippines (FM)
| **DRM / DRM+** | AM and VHF bands | OFDM in 9 to 20 kHz or 96 kHz | India, shortwave
| ISDB-Tsb | VHF, UHF | 1 or 3 segments | Japan
| Satellite radio | S band | two or more satellites | USA
@Capacity of a DAB multiplex
where: C = capacity, about 1152 kbps at normal protection ; b = rate of one program, 48 to 128 kbps with HE-AAC
**HD Radio** adds HD2 and HD3 programs and data next to the analog signal. The receiver changes smoothly to analog (**blend**) when the digital part is lost.
@Power of HD Radio sidebands
where: P_a = analog power ; x = 20 dB (1%) up to 10 dB (10%) below the analog power
!iboc | Spectrum of an FM station with digital sidebands. | 520

# 7.2 Streaming
!stream | From the studio encoder to the listener. | 620
**Unicast:** each listener gets an own copy, so the cost grows with the audience. Broadcasting has the same cost for one or for a million listeners.
@Server bandwidth
where: N = listeners at the same time ; b = bit rate
@Data of one listener
@Data of all listeners in a month
where: N_{avg} = average number of listeners ; t = seconds in the month
ex: a radio stream
2000 listeners at 128 kbps, on average for 30 days.
$ R&=2000(128\times10^3)=256\ \mathrm{Mbps}
$ S&=\frac{256\times10^6(2\,592\,000)}{8}=82.9\ \mathrm{TB}
ans: 256 Mbps and 83 TB a month

# 7.3 Adaptive streaming
**HLS** and **MPEG-DASH** cut the program into **segments** of 2 to 10 s and offer several qualities (the **ladder**). The player picks the quality that fits the network.
@Size of a video segment
| Step of a ladder | Rate (H.264)
| 240p | 0.4 Mbps
| 480p | 1.2 Mbps
| 720p | 3 Mbps
| 1080p | 5 to 6 Mbps
@Buffer time
where: S_{buf} = bytes in the buffer
@Latency of segmented streaming
where: n = segments that the player holds, often 3 ; t_{seg} = length of a segment
| Way | Latency
| Broadcast TV or radio | 1 to 8 s
| Normal HLS, DASH | 15 to 45 s
| **Low-latency** HLS, DASH | 2 to 6 s
| **WebRTC** | below 0.5 s

# 7.4 CDN
A **content delivery network** has servers near the users. Most requests end at an **edge** server.
@Share of the origin
where: h = cache hit ratio, 0.9 to 0.99
@Cost of data
where: k = price for each GB

# 7.5 Run it like a station
- Two encoders, two internet lines, a UPS, and an alarm for silence.
- Same loudness as on air; add **metadata** (title, artist).
- **Rights:** a broadcast license does not always cover the internet. Ask the collecting societies and record companies.
- **Privacy:** listener data falls under RA 10173.
- **Hybrid radio** joins FM with internet pictures and data. **Podcasts** are files for later listening.
- In a disaster, mobile networks fail early: FM and AM with a generator stay on.

tip: Key ideas
- Broadcast: fixed cost. Streaming: cost for each listener.
- Longer segments: safer, but later.
- A CDN takes the load from the origin.

trap:
- kbps and kB/s mixed up.
- Peak audience forgotten; plan for the peak.
- Streaming music without a license.
- Only one internet line.
""", r"""
Which digital radio system puts digital sidebands beside the FM signal? :: HD Radio :: DAB+ :: ISDB-T :: DVB-S2 :: In-band on-channel.
Which system carries many radio programs in one block of 1.536 MHz? :: DAB+ :: DRM30 :: HD Radio :: RDS :: Band III.
How does the cost of unicast streaming change with the audience? :: It grows with each listener :: It is fixed :: It falls :: It is zero :: One copy for each.
What does adaptive streaming change? :: The quality, to fit the network :: The program :: The tower height :: The price of the phone :: HLS, DASH.
What does a CDN do? :: It serves users from servers near them :: It writes programs :: It gives the station a frequency :: It codes the audio only :: Content delivery network.
Why does normal HLS have a delay of many seconds? :: The player holds several segments :: Light is slow :: The tower is far :: Audio is compressed :: 3 segments of 6 s.
Which way has the lowest latency? :: WebRTC :: Normal HLS :: Podcast :: DASH with 10 s segments :: Below half a second.
What does blend mean in HD Radio? :: A smooth change between digital and analog :: Two songs at once :: A mix of two stations :: Loudness control :: When the digital part is lost.
Which law protects listener data? :: RA 10173 :: RA 9513 :: RA 8370 :: Act 3846 :: Data Privacy Act.
Which service works best when mobile networks fail in a disaster? :: FM and AM radio :: Video on demand :: Podcasts :: OTT TV :: With a generator.
What is a podcast? :: An audio file for later listening :: A live FM show :: A type of tower :: A digital sideband :: On demand.
A cache hit ratio of 95% means that the origin serves :: 5% of the traffic :: 95% of the traffic :: nothing :: all :: 1 − h.
Which codec is common in DAB+? :: HE-AAC :: MP2 only :: FLAC :: PCM :: Good sound at 48 to 96 kbps.
What should a stream have against failure? :: Two encoders and two internet lines :: One long cable :: A larger logo :: A louder signal :: Redundancy.
Does a broadcast license always cover internet music? :: No, extra rights may be needed :: Yes, always :: Only for jazz :: Only at night :: Ask the rights holders.
""")
@c.t(7)
def srv(r):
    N_, b = r.choice([100, 250, 500, 1000, 2000, 5000, 10000]), r.choice([48, 64, 96, 128, 192, 256]); k = r.random() < .5; h = r.choice([90, 95, 98]); v = N_ * b / 1e3; return N(r"‹cm(N_)› people listen at the same time to a ‹b› kbps stream. Find the needed bandwidth.", v, [v / 8, v * 8, b / N_ * 1e3, v / 2], "Mbps", r"\(‹N_›(‹b›)=\)‹ANS›.") if k else N(r"‹cm(N_)› people listen to a ‹b› kbps stream through a CDN with a hit ratio of ‹h›%. Find the load of the origin server.", v * (1 - h / 100), [v * h / 100, v, v * (1 - h / 100) / 8, v * (1 - h / 100) * 2], "Mbps", r"\(‹N_›(‹b›)=‹v›\ \mathrm{Mbps}\). \(‹v›(1-‹h/100›)=\)‹ANS›.")
@c.t(7)
def dat(r):
    b, h = r.choice([64, 96, 128, 192, 256, 320]), r.choice([1, 2, 3, 5, 10, 24]); k = r.random() < .5; v = b * 1e3 * h * 3600 / 8 / 1e6; N_ = r.choice([200, 500, 1000, 2000, 3000]); w = N_ * b * 1e3 * 30 * 86400 / 8 / 1e12; return N(r"How much data does a ‹b› kbps stream use in ‹h› ‹'hour' if h==1 else 'hours'›?", v, [v * 8, v / 8, b * h * 60 / 1e3, v / 2], "MB", r"\(\frac{‹b›\times10^3(‹h*3600›)}{8}=\)‹ANS›.") if k else N(r"A ‹b› kbps stream has ‹cm(N_)› listeners on average. Find the data of 30 days.", w, [w * 8, w / 30, w / 8, w * 2], "TB", r"\(\frac{‹N_›(‹b›\times10^3)(2\,592\,000)}{8}=\)‹ANS›.")
@c.t(7)
def seg(r):
    b, t = r.choice([.4, 1.2, 2, 3, 5, 6, 8]), r.choice([2, 4, 6, 10]); k = r.random() < .5; n_ = r.choice([2, 3, 4]); e, w = r.choice([1, 2, 3]), r.choice([.5, 1]); return N(r"A stream of \(‹b›\) Mbps is cut into segments of ‹t› s. Find the size of one segment.", b * t / 8, [b * t, b / t, b * t / 16, b * t / 2], "MB", r"\(\frac{‹b›(‹t›)}{8}=\)‹ANS›.") if k else N(r"An encoder takes ‹e› s, the network \(‹w›\) s, and the player holds ‹n_› segments of ‹t› s. Estimate the latency of the stream.", e + w + n_ * t, [e + w + t, n_ * t, e + w + n_ + t, (e + w + n_ * t) * 2], "s", r"\(‹e›+‹n_›(‹t›)+‹w›=\)‹ANS›.")
@c.t(7)
def dabq(r):
    C_, b, d_ = r.choice([1152, 1152, 864, 1184]), r.choice([48, 64, 72, 80, 96, 128]), r.choice([0, 32, 64]); v = (C_ - d_) // b; return I(r"A DAB+ multiplex carries ‹cm(C_)› kbps‹'' if d_==0 else f', and {d_} kbps are kept for data'›. How many programs of ‹b› kbps fit?", v, [v + 1, v - 2, C_ // 32 // 1], "programs", r"‹C_-d_› ÷ ‹b› = ‹(C_-d_)/b›, rounded down: ‹ANS›.")
@c.t(7)
def hdr(r):
    P_, x = r.choice([1, 5, 10, 20, 25]), r.choice([10, 14, 20]); return N(r"An FM station has an analog power of ‹P_› kW. Its HD Radio sidebands are ‹x› dB lower. Find the digital power.", P_ * 1e3 / 10 ** (x / 10), [P_ * 1e3 / 10 ** (x / 20), P_ * 1e3 / x, P_ * 1e3 / 10 ** (x / 10) * 2, P_ * 1e3 / 10 ** (x / 10) / 2], "W", r"\(\frac{‹P_*1e3›}{10^{‹x›/10}}=\)‹ANS›.")
@c.t(7)
def ldr(r):
    b = r.choice([.8, 1.5, 2, 3.5, 4.5, 7, 10, 15]); L_ = [("240p", .4), ("480p", 1.2), ("720p", 3), ("1080p", 5.5)]; ok = [n_ for n_, x in L_ if x <= .8 * b][-1]; return Mc(r"A player measures ‹b› Mbps and uses at most 80% of it. The ladder is 240p (0.4 Mbps), 480p (1.2), 720p (3) and 1080p (5.5). Which quality does it pick?", [ok, *[n_ for n_, x in L_ if n_ != ok]], r"\(0.8(‹b›)=‹.8*b›\ \mathrm{Mbps}\). The largest step that fits is ‹ok›.")
@c.t(7)
def cst(r):
    T, k_ = r.choice([5, 10, 20, 50, 80]), r.choice([.5, 1, 1.5, 2]); k = r.random() < .5; N_, b = r.choice([500, 1000, 2000]), r.choice([64, 96, 128]); return N(r"A station streams ‹T› TB in a month. The CDN costs ₱\(‹k_›\) for each GB. Find the cost, in thousand pesos.", T * k_, [T * k_ * 8, T * k_ / 2, T / k_ if k_ != 1 else T * 3, T * k_ * 12], "thousand\\ pesos", r"\(‹T*1e3›(‹k_›)=\)‹ANS›.") if k else I(r"The internet line of a station has 100 Mbps for upload, and 70% may be used. How many listeners of ‹b› kbps can it serve directly?", 70000 // b, [100000 // b, 70000 // b // 8, 30000 // b], "listeners", r"70% of 100,000 kbps is 70,000 kbps. 70,000 ÷ ‹b› = ‹70000/b›, rounded down: ‹ANS›.")
@c.t(7)
def buf(r):
    b, t, x = r.choice([3, 5, 6, 8]), r.choice([10, 15, 20, 30]), r.choice([.5, .6, .75, .8]); return N(r"A player has ‹t› s of video in its buffer. The video needs ‹b› Mbps, but the network falls to \(‹round(b*x,2)›\) Mbps. After how long does the picture stop?", t / (1 - x), [t, t / x, t * (1 - x) * 2.2, t / (1 - x) * 2], "s", r"Each second, \(1-\frac{‹round(b*x,2)›}{‹b›}=‹1-x›\) s of buffer is lost. \(\frac{‹t›}{‹1-x›}=\)‹ANS›.")
c.cases(7, "Which system or service fits: {}?", {"WebRTC": "a live auction needs a delay below half a second", "HLS with a CDN": "a concert for 50,000 viewers on phones and TVs", "HD Radio": "an FM station adds a second program without a new channel", "DAB+": "one city transmitter carries 14 radio programs", "Podcast": "listeners want last week's talk show on the bus"}, "The best fit: {k}.")

c.module(8, "Transmitter sites, maintenance and safety", "Sites, upkeep, safety", "ICNIRP guidelines; open notes on station engineering and safety practice", r"""
Choose a site and size power, generator and cooling
Compute RF exposure and safe distance
Plan maintenance, spares and logs
Work safely with high voltage, RF and height
""", r"""
Power density from ERP :: S=\frac{1.64\,ERP}{4\pi R^2}
Safe distance :: R=\sqrt{\frac{1.64\,ERP}{4\pi\,S_{limit}}}
Field and power density :: S=\frac{E^2}{377}
Generator size :: S_{gen}=\frac{1.25\,P}{PF}
Fuel for a time :: V=q\,t
Cooling air :: q=\frac{P_{heat}}{1.2\,\Delta T}
Resistance of a ground rod :: R=\frac{\rho}{2\pi L}\left(\ln\frac{4L}{a}-1\right)
Availability :: A=\frac{MTBF}{MTBF+MTTR}
Energy in a capacitor :: E=\tfrac12CV^2
Discharge time :: t=5RC
Current through a person :: I=\frac{V}{R_{body}}
""", r"""
# 8.1 The site
| For FM and TV | For AM
| high hill with a view of the city | flat, wet land with room for radials
| road that stays open in the rain | far from tall steel buildings
| power line, second route for the program | room for the tower and guys
| away from homes, away from air routes | fence around the tower base
Check land title, NTC and CAAP clearances, soil, lightning, and typhoon wind.

# 8.2 Power, fuel, cooling
!site | Power and signal flow of a transmitter site. | 600
@Generator size
where: P = site load in kW ; PF = 0.8 usually ; 1.25 = reserve for motors and growth
@Fuel for a time
where: q = litres per hour, about 0.27 L for each kWh of load
@Cooling air
where: P_{heat} = heat in W ; q = L/s
An **automatic transfer switch** starts the generator; a **UPS** holds the exciter and remote control. **Surge arresters** protect the mains entry.

# 8.3 Grounding and lightning
@Resistance of a ground rod
where: \rho = soil resistivity (Ω·m) ; L = length of the rod ; a = its radius, all in metres
Bond the tower, building, coax shields and mains to **one ring**. Wide copper strap has less inductance than round wire. Goal: 5 Ω or less for a transmitter site.

# 8.4 RF exposure
RF at high level heats the body. Limits of **ICNIRP** for 10 to 400 MHz:
| Who | Power density
| Public | **2 W/m²** (28 V/m)
| Workers | **10 W/m²** (61 V/m)
@Power density from ERP
where: R = distance in m in the main beam ; 1.64 = gain of a dipole. With ground reflection, it can be up to about 2.6 to 4 times higher.
@Safe distance
@Field and power density
where: 377 = impedance of free space (Ω)
ex: an FM antenna
ERP 25 kW, worker limit 10 W/m².
$ R&=\sqrt{\frac{1.64(25\,000)}{4\pi(10)}}=18.1\ \mathrm m
ans: stay at least 18 m away in the main beam, or lower the power
Measure with a **broadband field meter**, put up signs, and carry a personal RF monitor on the tower.

# 8.5 High voltage
Tube transmitters have 5 to 10 kV or more. Capacitors stay charged after switch-off.
@Energy in a capacitor
@Discharge time
where: R = bleeder resistor. More than about 10 J can kill.
@Current through a person
where: R_{body} = about 1000 Ω when wet. 30 mA can stop breathing; 50 to 100 mA can make the heart fail.
**Lockout-tagout:** switch off, lock, put a tag, **test for zero voltage**, ground with a **grounding stick**, then work.
- Never defeat door **interlocks**.
- Work in **pairs**, with one hand where possible, and know first aid and CPR.
- **Climbing:** only trained people, full harness with two lanyards, no climbing in wind or lightning, transmitter off or at low power.
- Old equipment can have PCB oil; tubes can have beryllium oxide. Don't break them.

# 8.6 Maintenance
| When | What
| **Daily** | meters, off-air sound and picture, log
| Weekly | generator test, air filters, tower lights
| Monthly | VSWR, line pressure, battery, spare exciter
| Yearly | harmonics, proof of performance, tower and ground check
@Availability
**Preventive** work follows a calendar, **predictive** work follows trends (reflected power, temperature), **corrective** work comes after a failure. Keep spares: exciter, power supply, fans, fuses, RF modules. Remote control shows power, VSWR, temperature and door alarms.
The **station log** records power, frequency, faults and tests; the NTC can ask for it.

tip: Key ideas
- Safe distance grows with the square root of ERP.
- Lock, tag, test, ground.
- 1.25 × load for the generator.
- Watch trends: reflected power tells much.

trap:
- Trusting a bleeder resistor without a test.
- Climbing while a neighbor station is on air.
- A generator with old fuel.
- One person alone at the site.
""", r"""
Which step comes after switching off and locking a high-voltage supply? :: Test for zero voltage :: Start working at once :: Remove the tag :: Open the window :: Then ground it.
What does an interlock do? :: It cuts the high voltage when a door opens :: It locks the frequency :: It joins two lines :: It starts the program :: Never defeat it.
The ICNIRP limit for the public from 10 to 400 MHz is :: 2 W/m² :: 10 W/m² :: 100 W/m² :: 50 mW/m² :: 28 V/m.
Why is a charged capacitor dangerous after switch-off? :: It keeps its energy :: It makes RF :: It cools down :: It becomes a battery charger :: Discharge and ground it.
What starts the generator in a power failure? :: Automatic transfer switch :: Dummy load :: Combiner :: Exciter :: ATS.
Which trend can warn of a failing antenna? :: Rising reflected power :: Falling audio level :: A new song :: Lower fuel :: VSWR.
Who may climb a broadcast tower? :: Trained people with a full harness :: Any member of the staff :: Visitors :: Only the manager :: And with RF off or low.
What does proof of performance check? :: That the transmitter meets its technical limits :: That ads were aired :: The payroll :: The title of the land :: Power, noise, harmonics.
Which site is best for an AM station? :: Flat, wet ground :: Dry mountain top :: Roof in the city center :: Tunnel :: For the ground system.
Wide copper strap is used for lightning ground because it has :: low inductance :: high resistance :: a nice color :: high voltage :: Lightning is a fast pulse.
Maintenance that follows measured trends is :: predictive :: corrective :: accidental :: cosmetic :: Before the failure.
Twice the ERP makes the safe distance :: 1.41 times larger :: 2 times larger :: 4 times larger :: equal :: Square root.
How should two people work at high voltage? :: One works, one watches and can switch off :: Both touch the circuit :: In different rooms :: One sleeps :: The buddy rule.
What does the UPS at a transmitter site feed? :: The exciter and control :: The tower lights only :: The whole final stage for days :: The water pump :: Until the generator runs.
The station log is important because :: it proves how the station worked :: it raises the power :: it replaces the license :: it records songs only :: NTC can ask for it.
""")
@c.t(8)
def sfd(r):
    P_, L_ = r.choice([1, 2, 5, 10, 20, 25, 50, 60]), r.choice([("public", 2), ("workers", 10)]); v = math.sqrt(1.64 * P_ * 1e3 / 4 / pi / L_[1]); return N(r"An antenna has an ERP of ‹P_› kW. The limit for ‹'the public' if L_[1]==2 else 'workers'› is ‹L_[1]› W/m². Find the safe distance in the main beam (free space).", v, [math.sqrt(P_ * 1e3 / 4 / pi / L_[1]) * .7, 1.64 * P_ * 1e3 / 4 / pi / L_[1] / 10, v / 2, v * 2], "m", r"\(\sqrt{\frac{1.64(‹P_*1e3›)}{4\pi(‹L_[1]›)}}=\)‹ANS›.")
@c.t(8)
def pdn(r):
    P_, R = r.choice([1, 5, 10, 25, 50]), r.choice([10, 20, 30, 50, 80, 100]); S = 1.64 * P_ * 1e3 / 4 / pi / R / R; k = r.random() < .6; return N(r"Find the power density at ‹R› m in the main beam of an antenna with ‹P_› kW ERP (free space).", S, [S / 1.64 * .8, S * 4, S * R / 10 if R != 10 else S * 3, S / 2], r"W/m^2", r"\(\frac{1.64(‹P_*1e3›)}{4\pi(‹R›)^2}=\)‹ANS›.") if k else N(r"A field meter shows \(‹round(math.sqrt(S*377),1)›\) V/m. Find the power density.", round(math.sqrt(S * 377), 1) ** 2 / 377, [round(math.sqrt(S * 377), 1) / 377 * 10, round(math.sqrt(S * 377), 1) ** 2 / 377 * 2, round(math.sqrt(S * 377), 1) ** 2 / 377 / 2, S * 5], r"W/m^2", r"\(\frac{‹round(math.sqrt(S*377),1)›^2}{377}=\)‹ANS›.")
@c.t(8)
def gen(r):
    P_, pf, t = r.choice([12, 20, 30, 40, 50, 80]), .8, r.choice([24, 48, 72]); k = r.random() < .5; return N(r"A site takes ‹P_› kW. Find the generator rating with 25% reserve and a power factor of 0.8.", 1.25 * P_ / pf, [P_ / pf, 1.25 * P_, P_ * pf, 1.25 * P_ / pf * 1.4], "kVA", r"\(\frac{1.25(‹P_›)}{0.8}=\)‹ANS›.") if k else N(r"A generator feeds ‹P_› kW and burns 0.27 L for each kWh. How much fuel is needed for ‹t› h?", P_ * .27 * t, [P_ * t, P_ * .27 * 24 if t != 24 else P_ * .27 * 12, P_ * t / .27 / 10, P_ * .27 * t * 1.5], "L", r"\(‹P_›(0.27)(‹t›)=\)‹ANS›.")
@c.t(8)
def cooq(r):
    P_, e, d_ = r.choice([5, 10, 20, 25]), r.choice([60, 65, 70, 75]), r.choice([8, 10, 12, 15]); H = P_ * (100 / e - 1); return N(r"A ‹P_› kW transmitter has an efficiency of ‹e›%. The cooling air may get ‹d_› °C warmer. Find the air flow.", H * 1e3 / 1.2 / d_, [P_ * 1e3 / 1.2 / d_, H * 1e3 / d_, H * 1e3 / 1.2 / d_ / 2, H * 1e3 * 1.2 / d_ * 1.3], "L/s", r"Heat: \(‹P_›\left(\frac{1}{‹e/100›}-1\right)=‹H›\ \mathrm{kW}\). \(\frac{‹H*1e3›}{1.2(‹d_›)}=\)‹ANS›.")
@c.t(8)
def rod(r):
    p, L_, a, n_ = r.choice([30, 50, 100, 200, 300]), r.choice([2.4, 3, 4.5, 6]), r.choice([.008, .01]), r.choice([1, 1, 4, 6, 8]); R = p / 2 / pi / L_ * (math.log(4 * L_ / a) - 1); k = n_ == 1; return N(r"A ground rod is \(‹L_›\) m long with a radius of ‹a*1e3› mm in soil of ‹p› Ω·m. Find its resistance.", R, [p / 2 / pi / L_, p / L_, R / 2, R * 2], r"\Omega", r"\(\frac{‹p›}{2\pi(‹L_›)}\left(\ln\frac{4(‹L_›)}{‹a›}-1\right)=\)‹ANS›.") if k else N(r"One ground rod has \(‹R›\ \Omega\). ‹n_› rods stand far apart in parallel. Estimate their resistance (without the mutual effect).", R / n_, [R * n_, R / math.sqrt(n_), R, R / n_ / 2], r"\Omega", r"\(\frac{‹R›}{‹n_›}=\)‹ANS›. The real value is a little higher.")
@c.t(8)
def cpe(r):
    C_, V, R = r.choice([2, 4, 10, 20, 50]), r.choice([2, 5, 8, 10]), r.choice([.1, .5, 1, 2]); k = r.random() < .55; return N(r"A filter capacitor of ‹C_› μF is charged to ‹V› kV. Find its energy.", .5 * C_ * V * V, [C_ * V * V, .5 * C_ * V if V != 2 else C_ * 4, .25 * C_ * V * V, 5 * C_ * V * V], "J", r"\(\tfrac12(‹C_›\times10^{-6})(‹V*1e3›)^2=\)‹ANS›.") if k else N(r"A ‹C_› μF filter capacitor has a bleeder resistor of \(‹R›\ \mathrm{M\Omega}\). How long does it take to be nearly empty (5 time constants)?", 5 * R * C_, [R * C_, 5 * R * C_ / 60, 2.2 * R * C_, 10 * R * C_], "s", r"\(5(‹R›\times10^6)(‹C_›\times10^{-6})=\)‹ANS›. Test with a meter and use a grounding stick anyway.")
@c.t(8)
def avy(r):
    a, b = r.choice([2000, 4000, 8000, 20000]), r.choice([1, 2, 4, 6, 12, 24]); v = b / (a + b) * 8760; k = r.random() < .5; return N(r"A transmitter fails once in ‹cm(a)› h and needs ‹b› h for a repair. How many hours a year is it off?", v, [8760 / a, v * 2, v / 2, b * 24 if b * 24 > 1.2 * v else v * 5], "h", r"\(\frac{‹b›}{‹a›+‹b›}(8760)=\)‹ANS›.") if k else N(r"A transmitter fails once in ‹cm(a)› h and needs ‹b› h for a repair. Find its availability in percent.", a / (a + b) * 100, [b / (a + b) * 100, 100 - 2000 / a - 5, 90, 50], r"\%", r"\(\frac{‹a›}{‹a›+‹b›}\times100=\)‹ANS›.", 5)
@c.t(8)
def bdy(r):
    V, R = r.choice([115, 230, 400, 5000]), r.choice([1000, 1500, 2000, 5000]); i = V / R * 1e3; return N(r"A person with a body resistance of ‹cm(R)› Ω touches ‹cm(V)› V. Find the current through the body.", i, [i / 10, R / V if abs(R / V - i) > 1 else i * 3, i * 2, i / 2], "mA", r"\(\frac{‹V›}{‹R›}=\)‹ANS›. ‹'This can kill.' if i > 50 else 'This is painful and can already be deadly.'›")
c.cases(8, "What must be done first: {}?", {"Lock, tag and test for zero voltage": "a technician wants to replace a high-voltage capacitor", "Lower the power or switch off": "a rigger must climb past an FM antenna", "Cut the power and call for help": "a colleague is stuck to a live part", "Wait until the storm is over": "tower work is planned, and thunder is heard", "Use the grounding stick": "the supply is off and locked, but the capacitor may hold a charge"}, "First: {k}.")

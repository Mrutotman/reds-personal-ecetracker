from acom_core import *

c.module(5, "Microwave and satellite link design", "Microwave and satellite", "ITU-R P.530, P.838, P.618; open notes on satellite links", r"""
Design a microwave hop for a wanted availability
Compute rain fading
Design a satellite link with C/N and G/T
Point a dish and compute delays
""", r"""
Outage from multipath (Vigants–Barnett) :: P=6\times10^{-7}\,c\,f\,d^3\,10^{-M/10}
Rain attenuation :: A=k\,R^{\alpha}\,d_{eff}
Effective rain length :: d_{eff}=\frac{d}{1+d/d_0},\qquad d_0=35\,e^{-0.015R}
Availability from outage :: \text{availability}=(1-P)\times100
Orbit radius and height :: r=42\,164\ \mathrm{km},\qquad h=35\,786\ \mathrm{km}
Distance to the satellite :: d=\sqrt{r^2+R_E^2-2rR_E\cos\gamma}
Angle at the earth center :: \cos\gamma=\cos\varphi\,\cos\Delta\lambda
Elevation :: \tan E=\frac{\cos\gamma-0.1513}{\sin\gamma}
Noise temperature and noise figure :: T_e=290(F-1)
Quality of a receiver :: \frac GT=G-10\log_{10}T_{sys}
Carrier to noise density :: \frac{C}{N_0}=EIRP+\frac GT-L+228.6
Carrier to noise :: \frac CN=\frac{C}{N_0}-10\log_{10}B
Uplink and downlink together :: \left(\frac CN\right)^{-1}=\left(\frac CN\right)_{up}^{-1}+\left(\frac CN\right)_{down}^{-1}
Round trip over a satellite :: t=\frac{4d}{c}
""", r"""
# 5.1 A microwave hop, step by step
1. Terrain profile: line of sight and 60% of the Fresnel zone (Module 2).
2. Choose the band. Below 10 GHz: long hops, multipath decides. Above 10 GHz: short hops, **rain** decides.
3. Budget: level and fade margin.
4. Outage from multipath and rain. Enough? Otherwise larger dishes, a shorter hop, diversity or a lower modulation.
5. Frequency plan and licence.
| Band | Typical hop | Channel
| 6 to 8 GHz | 25 to 60 km | 28 to 60 MHz
| 11 to 13 GHz | 10 to 30 km | 28 to 56 MHz
| 18 to 23 GHz | 4 to 12 km | up to 112 MHz
| 70 to 80 GHz | 1 to 3 km | up to 2 GHz

# 5.2 Multipath and rain
@Outage from multipath (Vigants–Barnett)
where: P = part of the worst month ; c = 1 normal, 4 over water and hot, humid coast, 0.25 in dry mountains ; f = frequency in GHz ; d = distance in km ; M = fade margin in dB
@Availability from outage
ex: 30 km, 7 GHz, c = 4, margin 35 dB
$ P&=6\times10^{-7}(4)(7)(30)^3\,10^{-3.5}
$ &=1.43\times10^{-4}
ans: 99.986%, about 6 minutes in the worst month
@Rain attenuation
where: R = rain rate in mm/h for 0.01% of the year ; d_{eff} = effective length, because heavy rain covers only some km ; k, \alpha = from ITU-R P.838
| Frequency | k (vertical) | α
| 11 GHz | 0.0178 | 1.21
| 18 GHz | 0.077 | 1.00
| 23 GHz | 0.129 | 0.96
| 38 GHz | 0.384 | 0.88
@Effective rain length
The tropics have 100 mm/h and more. **Vertical** polarization suffers less than horizontal, because large drops are flat.
**Protection:** 1+1 hot standby (a second radio), space diversity (second dish 10 m lower), frequency diversity, a ring of links.

# 5.3 Satellite orbits
| Orbit | Height | Round trip | Example
| **GEO** | 35 786 km | about 500 ms and more | TV, VSAT
| MEO | 8000 to 20 000 km | 130 ms | navigation, O3b
| **LEO** | 500 to 1200 km | 20 to 50 ms | Starlink, OneWeb
@Orbit radius and height
@Round trip over a satellite

# 5.4 Pointing
!geo | Station, satellite and the center of the earth. | 480
@Angle at the earth center
where: \varphi = latitude of the station ; \Delta\lambda = difference of the longitudes
@Elevation
@Distance to the satellite
where: R_E = 6378 km
Below 10° of elevation, the way through the air is long and buildings are in the way. The **magnetic** compass has a deviation: correct it.

# 5.5 The satellite budget
!satlink | Uplink and downlink. | 480
@Noise temperature and noise figure
@Quality of a receiver
@Carrier to noise density
where: L = free-space loss and all other losses in dB ; 228.6 = Boltzmann constant in dB
@Carrier to noise
@Uplink and downlink together
where: C/N = as ratios, not in dB
The weaker link decides. Example: 20 dB and 12 dB give 11.4 dB.
Above 10 GHz, rain costs twice: it weakens the signal, and it adds noise.

tip: Do it like this
- Below 10 GHz fear multipath, above 10 GHz fear rain.
- Compute the outage in minutes: a customer understands it.
- Take the levels at saturation and the back-off from the operator.

trap:
- Fade margin in dB put directly into the outage formula.
- C/N values added in dB.
- A dish aligned on a side lobe or on the wrong satellite.
""", r"""
A 23 GHz link of 20 km in the tropics is planned. What do you say? :: Too long: rain will stop it often :: Very good :: Rain does not matter at 23 GHz :: Use horizontal polarization, then it is fine :: Use 7 GHz or two hops.
A 7 GHz link of 45 km over the sea fails for seconds on calm evenings. What helps? :: Space diversity :: A higher rain margin :: Vertical polarization only :: A longer cable :: Multipath, layers.
Why is vertical polarization better in rain? :: Large drops are flat, so they take more of the horizontal wave :: It is faster :: It has more gain :: Drops are round :: Shape of the drops.
What does "1+1 hot standby" mean? :: A second radio is on and takes over at once :: Two dishes on one radio :: Two customers :: One spare in the store :: Equipment protection.
You raise the fade margin by 10 dB. What happens to the multipath outage? :: It gets 10 times smaller :: It falls by 10% :: It halves :: It stays :: 10^(−M/10).
You double the hop length. What happens to the multipath outage with the same margin? :: It gets 8 times larger :: Two times larger :: Four times larger :: It stays :: d³.
A VSAT works, but goes down in each heavy storm. Which band is it likely? :: Ku or Ka band :: C band :: VHF :: Fiber :: Above 10 GHz.
Why do many tropical banks and broadcasters use C band? :: Less rain fading :: Smaller dishes :: More bandwidth :: Lower delay :: 4 and 6 GHz.
Why is a video call over GEO difficult? :: The signal needs about half a second for the round trip :: The picture is black and white :: The satellite sleeps at night :: The dish is too small :: 4 · 36,000 km.
What is G/T? :: Antenna gain against the system noise temperature :: Gain times transmit power :: Gain for each ton :: Time to gain :: Quality of a receiving station.
Uplink C/N is 25 dB, and downlink C/N is 12 dB. Which one do you improve first? :: The downlink :: The uplink :: Both the same :: None :: The weaker one decides.
How do you improve the downlink C/N at your station? :: A larger dish or a better low-noise block :: More transmit power of your station :: A longer cable :: A lower tower :: G/T.
You turn a dish and find a strong signal, but the receiver finds no channel. What is likely? :: It is the wrong satellite :: The dish is too good :: The cable is too short :: The latitude is 0 :: Check the transponder list.
Twice a year, a GEO link fails for some minutes at noon for a few days. What is it? :: The sun stands behind the satellite :: Rain season :: A software update :: The moon :: Sun outage.
What does back-off mean at a satellite amplifier? :: It works below saturation to stay linear :: The satellite moves back :: The dish turns away :: A pause in sending :: Less intermodulation.
Why does a LEO terminal need a steerable antenna? :: The satellites move quickly across the sky :: The earth is flat :: The users move :: For the rain :: Handover every few minutes.
What is the lowest elevation that you accept in a normal design? :: About 10° :: 0° :: 45° :: 90° :: Air and obstacles.
Which one is **not** a protection against rain? :: Frequency diversity by 200 MHz in the same band :: A shorter hop :: Adaptive modulation :: A second path 20 km away :: Rain hits both channels.
A dish moved a little in a typhoon. The level fell by 8 dB. What do you do? :: Align it again, and check the mount :: Raise the frequency :: Change the IP address :: Turn the polarization by 90° :: Main lobe.
A high dish on a tower: which load is the largest? :: Wind :: Its own weight always :: The cable :: The birds :: Area of the dish.
What does ACM do on a microwave link in the rain? :: Lowers the modulation and keeps the link :: Turns off the radio :: Changes the dish :: Raises the tower :: Adaptive coding and modulation.
Two hops of 15 km or one hop of 30 km at 7 GHz: which one has less multipath outage? :: Two short hops :: One long hop :: Both the same :: It depends on the color :: 2 · 15³ < 30³.
What do you need before a microwave link may go on air? :: A frequency licence and a check for interference :: Only a tower :: Only a map :: A SIM card :: Regulator.
""")
@c.t(5)
def vig(r): cc, f, d_, M = r.choice([.25, 1, 4]), r.choice([6, 7, 8, 11]), r.choice([20, 25, 30, 40, 50]), r.choice([20, 25, 30, 35, 40]); P = 6e-7 * cc * f * d_ ** 3 * 10 ** (-M / 10); assert 1e-7 < P < .05; k = r.random() < .5; v = P * 30 * 1440; return N(r"A ‹f› GHz link has ‹d_› km, a fade margin of ‹M› dB and c = ‹cc›. Find the outage ‹'as a part of the worst month' if k else 'in minutes for the worst month (30 days)'›. Use \(P=6\times10^{-7}\,c\,f\,d^3\,10^{-M/10}\).", P if k else v, [(P if k else v) * 10, (P if k else v) / d_, (P if k else v) * 4, (P if k else v) / 8], "" if k else "min", r"\[P=6\times10^{-7}(‹cc›)(‹f›)(‹d_›)^3\,10^{-‹M/10›}=‹P›\] ‹'' if k else r'\('+sci(P)+r'(43200)\) min.'› The answer is ‹ANS›.")
@c.t(5)
def rain(r): f, k_, a = r.choice([(11, .0178, 1.21), (18, .077, 1.0), (23, .129, .96), (38, .384, .88)]); R, d_ = r.choice([50, 80, 100, 120]), r.choice([2, 3, 4, 5, 6]); g = k_ * R ** a; return N(r"The rain rate is ‹R› mm/h. At ‹f› GHz, k = ‹k_› and α = ‹a›. The effective length is ‹d_› km. Find the rain attenuation.", g * d_, [g, k_ * R * d_ if a != 1 else g * d_ / 2, g * d_ * 2, k_ * d_ ** a * R / 10], "dB", r"\[‹k_›(‹R›)^{‹a›}=‹g›\ \mathrm{dB/km}\] \(‹g›(‹d_›)\) dB. The answer is ‹ANS›.")
@c.t(5)
def cn0(r): E, G, L_, B = r.choice([36, 40, 45, 50, 54]), r.choice([5, 10, 15, 20, 25]), r.choice([196, 200, 205, 206]), r.choice([1, 5, 10, 27, 36]); a = E + G - L_ + 228.6; k = r.random() < .5; return N(r"A satellite has an EIRP of ‹E› dBW. The station has G/T = ‹G› dB/K. All losses are ‹L_› dB. Find \(C/N_0\).", a, [E + G - L_, E - G - L_ + 228.6, a - 60, a + 10], "dBHz", r"\(‹E›+‹G›-‹L_›+228.6\) dBHz. The answer is ‹ANS›.") if k else N(r"A satellite has an EIRP of ‹E› dBW. The station has G/T = ‹G› dB/K. All losses are ‹L_› dB. Find C/N in ‹B› MHz.", a - db(B * 1e6), [a, a - db(B), a - 20 * math.log10(B * 1e6) if a - 20 * math.log10(B * 1e6) != 0 else 5, a - db(B * 1e6) + 6], "dB", r"\[\frac{C}{N_0}=‹E›+‹G›-‹L_›+228.6=‹a›\ \mathrm{dBHz}\] \(‹a›-10\log_{10}(‹B›\times10^6)\) dB. The answer is ‹ANS›.")
@c.t(5)
def cud(r): a, b = r.sample([8, 10, 12, 15, 18, 20, 25], 2); x = 1 / (10 ** (-a / 10) + 10 ** (-b / 10)); return N(r"The uplink has C/N = ‹a› dB, and the downlink has ‹b› dB. Find the total C/N.", db(x), [min(a, b), (a + b) / 2, a + b, min(a, b) - 3], "dB", r"\[\frac{1}{10^{-‹a/10›}+10^{-‹b/10›}}=‹x›\] \(10\log_{10}‹x›\) dB. The answer is ‹ANS›.")
@c.t(5)
def gt(r): G, F_, Ta = r.choice([30, 35, 40, 44, 50]), r.choice([.6, .8, 1, 1.5, 2]), r.choice([30, 40, 60, 100]); Te = 290 * (10 ** (F_ / 10) - 1); T_ = Te + Ta; k = r.random() < .4; return N(r"A low-noise amplifier has a noise figure of ‹F_› dB. Find its noise temperature.", Te, [290 * 10 ** (F_ / 10), 290 * F_, 290 * (10 ** (F_ / 20) - 1)], "K", r"\(290(10^{‹F_/10›}-1)\) K. The answer is ‹ANS›.") if k else N(r"A dish has ‹G› dBi. The antenna noise is ‹Ta› K, and the amplifier has a noise figure of ‹F_› dB. Find G/T.", G - db(T_), [G - db(Te), G - T_ / 10, G + db(T_), G - db(290)], "dB/K", r"\[T_{sys}=‹Ta›+290(10^{‹F_/10›}-1)=‹T_›\ \mathrm K\] \(‹G›-10\log_{10}‹T_›\) dB/K. The answer is ‹ANS›.")
@c.t(5)
def elev(r): la, dl = r.choice([5, 10, 14.6, 20, 30, 45, 52]), r.choice([0, 10, 20, 30, 40]); cg = cosp(la) * cosp(dl); g = math.acos(cg); E = math.degrees(math.atan((cg - .1513) / math.sin(g))); assert E > 8; return N(r"A station has a latitude of ‹la›°. The longitude of a GEO satellite differs by ‹dl›°. Find the elevation of the dish.", E, [90 - la, 90 - math.degrees(g), 90 - E if abs(90 - 2 * E) > 5 else E + 12, math.degrees(math.asin(cg)) - 20], r"^\circ", r"\[\cos\gamma=\cos(‹la›^\circ)\cos(‹dl›^\circ)=‹cg›,\quad\gamma=‹math.degrees(g)›^\circ\] \[\tan E=\frac{‹cg›-0.1513}{‹math.sin(g)›}\] The answer is ‹ANS›.")
@c.t(5)
def dlys(r): h, n_ = r.choice([(35786, "GEO"), (550, "LEO"), (1200, "LEO"), (8062, "MEO")]); v = 4 * h / 3e5 * 1e3; return N(r"A ‹n_› satellite is ‹cm(h)› km high and stands above both stations. Find the round-trip time of a ping over the satellite (without equipment).", v, [v / 2, v / 4, v * 2], "ms", r"The signal goes up and down two times: \(\frac{4(‹h›)}{3\times10^5}\) s. The answer is ‹ANS›.")
@c.t(5)
def diam(r): f, G = r.choice([4, 6, 11, 12, 14, 20]), r.choice([35, 38, 40, 42, 45]); D = 10 ** ((G - 17.8 - 20 * math.log10(f)) / 20); return N(r"A station needs ‹G› dBi at ‹f› GHz. Find the diameter of the dish. Use \(G=17.8+20\log_{10}D+20\log_{10}f\).", D, [10 ** ((G - 17.8 - 20 * math.log10(f)) / 10), D * 2, D / 2, G / f / 2], "m", r"\[20\log_{10}D=‹G›-17.8-20\log_{10}‹f›=‹20*math.log10(D)›\] \(10^{‹math.log10(D)›}\) m. The answer is ‹ANS›.")
c.cases(5, "What decides the design, or what helps: {}?", {"Rain": "a 23 GHz link of 8 km in the tropics", "Multipath": "a 7 GHz link of 50 km over a warm bay", "Space diversity": "deep and short fades at 6 GHz", "Hot standby": "the radio of a hospital link may never be out for hours", "Larger dish": "the downlink C/N of a VSAT is 3 dB too low", "LEO satellites": "an island clinic needs low delay for video calls"}, "The answer is: {k}.")

c.module(6, "Optical fiber system design", "Fiber design", "ITU-T G.652, G.655, G.694; open notes on optical systems", r"""
Choose fiber, wavelength and transceiver
Make a power budget and a rise-time budget
Design a PON and a WDM link
Read an OTDR trace
""", r"""
Power budget :: P_{rx}=P_{tx}-\alpha L-n_c L_c-n_s L_s-M
Longest span from the power :: L=\frac{P_{tx}-S-n_cL_c-n_sL_s-M}{\alpha}
Chromatic dispersion :: \Delta t=D\,L\,\Delta\lambda
Rise-time budget :: t_{sys}=\sqrt{t_{tx}^2+t_f^2+t_{rx}^2}\le\frac{0.7}{B}
Bit rate limit of a laser :: B\le\frac{1}{4\,D\,L\,\Delta\lambda}
Splitter loss :: L_{split}=10\log_{10}N+\text{extra}
OSNR after N amplifiers :: OSNR=58+P_{ch}-NF-L_{span}-10\log_{10}N
WDM channels :: n=\frac{\text{band}}{\text{spacing}}
OTDR distance :: d=\frac{c\,t}{2n}
Numerical aperture :: NA=\sqrt{n_1^2-n_2^2}
""", r"""
# 6.1 The parts
| Fiber | Core | Loss | Use
| Multimode OM3, OM4 | 50 µm | 3 dB/km at 850 nm | data center, up to 400 m
| **Single mode G.652** | 9 µm | 0.35 dB/km at 1310 nm, 0.20 dB/km at 1550 nm | everything longer
| G.655 | 9 µm | 0.20 dB/km | long links with WDM
| G.657 | 9 µm | 0.20 dB/km | small bends, in the house
The source decides how much the pulses spread:
| Source | Width | Use
| LED | 40 nm | old, short
| VCSEL, 850 nm | 0.5 nm | multimode
| **DFB laser** | below 0.1 nm | long links
@Numerical aperture

# 6.2 Power budget
!fbudget | Power along a fiber link. | 540
@Power budget
where: \alpha = loss of the fiber in dB/km ; n_c, L_c = number and loss of the connectors ; n_s, L_s = number and loss of the splices ; M = margin, 3 to 6 dB
| Part | Loss, about
| Connector pair | 0.3 to 0.5 dB
| Fusion splice | 0.05 to 0.1 dB
| Mechanical splice | 0.2 to 0.3 dB
@Longest span from the power
ex: 0 dBm, −24 dBm, 1550 nm (0.22 dB/km with splices), 2 connectors of 0.5 dB, margin 4 dB
$ L&=\frac{0+24-1-4}{0.22}=86\ \mathrm{km}
ans: power allows 86 km. Now check the dispersion
**Also the other end:** on a short link, a long-range laser can blind the receiver. Then add an **attenuator**.

# 6.3 Dispersion
@Chromatic dispersion
where: D = 17 ps/(nm·km) for G.652 at 1550 nm, about 0 at 1310 nm ; \Delta\lambda = width of the source
@Rise-time budget
where: B = bit rate, for NRZ
@Bit rate limit of a laser
For 10 Gbit/s NRZ with a good laser, the signal itself has a width, and the limit is about 60 to 80 km. Then use a dispersion compensating fiber. **Coherent** receivers (100 Gbit/s and more) correct it by computing.

# 6.4 Many colors: WDM
| Kind | Spacing | Channels
| CWDM | 20 nm | up to 18, no amplifier
| **DWDM** | 0.8 nm (100 GHz) or 0.4 nm | 40 to 96, with amplifiers
@WDM channels
An **EDFA** amplifies all colors of 1530 to 1565 nm together. It adds noise.
@OSNR after N amplifiers
where: P_{ch} = power of one channel in dBm ; L_{span} = loss of one span in dB

# 6.5 Fiber to the home: PON
One fiber goes to a **passive splitter** and then to 32 or 64 homes.
@Splitter loss
| Splitter | Loss, about
| 1:2 | 3.7 dB
| 1:8 | 10.5 dB
| 1:32 | 17.5 dB
| 1:64 | 21 dB
GPON gives 2.5 Gbit/s down and 1.25 Gbit/s up, **shared** by all homes. The class B+ allows 28 dB between the ends.

# 6.6 Test and repair
!otdr | OTDR trace: splice, connector, break. | 520
@OTDR distance
where: n = 1.468, refractive index of the group
- **Straight line:** fiber. **Small step:** splice or bend. **Peak with a step:** connector. **Peak, then noise:** the end.
- A step at 1550 nm but not at 1310 nm is a **bend**.
- Clean every connector, then look at it with a microscope. Dirt is the most common fault.
- **Never look into a fiber.** The light is invisible and can hurt your eye.

tip: Do it like this
- Make both budgets: power and dispersion.
- Leave a loop of spare cable at every joint.
- Measure in both directions, and store the traces.

trap:
- Multimode patch cable in a single-mode link.
- APC (green) connected to PC (blue).
- The splitter loss forgotten.
""", r"""
A new single-mode link of 2 km with an 80 km transceiver has many errors. Why? :: The receiver gets too much light: use an attenuator :: The fiber is too long :: The dispersion is too large :: The cable is too cold :: Overload.
An OTDR shows a step of 1.2 dB at 1550 nm and only 0.1 dB at 1310 nm. What is it? :: A bend :: A good splice :: The end :: A dirty laser :: Bends hurt long waves more.
A green connector is plugged into a blue adapter. What happens? :: High loss and reflection :: Nothing :: Better reflection values :: More light :: APC and PC do not fit.
Which fiber do you choose for 15 km at 10 Gbit/s? :: Single mode G.652 :: Multimode OM3 :: Plastic fiber :: Multimode OM4 :: Long distance.
Which fiber do you choose inside an old house with narrow corners? :: G.657 :: G.655 :: OM3 :: A thick armored sea cable :: Bend-insensitive.
At which wavelength has standard single-mode fiber the lowest loss? :: 1550 nm :: 850 nm :: 1310 nm :: 650 nm :: 0.2 dB/km.
At which wavelength has G.652 almost no chromatic dispersion? :: 1310 nm :: 1550 nm :: 850 nm :: 1625 nm :: Zero dispersion.
The power budget is fine, but a 10 Gbit/s link of 120 km at 1550 nm has errors. What is likely? :: Chromatic dispersion :: Dirt :: Too much power :: The color code :: 120 · 17 = 2040 ps/nm.
What does an EDFA do? :: Amplifies light without changing it to an electric signal :: Corrects dispersion :: Splits the light :: Measures faults :: 1530 to 1565 nm.
How many homes can share one GPON port, usually? :: 32 or 64 :: 2 :: 1000 :: 4096 :: Splitter 1:32, 1:64.
A GPON port has 32 homes. All download at the same time. How much does each home get, about? :: 75 Mbit/s :: 2.5 Gbit/s :: 1 Gbit/s :: 10 Mbit/s :: 2400/32.
What is the first thing you do with a bad fiber link? :: Clean and look at the connectors :: Buy a new cable :: Change the laser :: Dig a new way :: Dirt.
Why must you never look into a fiber? :: Invisible laser light can damage your eye :: It breaks the fiber :: It is too dark :: The light is green :: Infrared.
What does DWDM do? :: Sends many colors over one fiber :: Sends one color over many fibers :: Encrypts :: Splits the power to homes :: 40 to 96 channels.
A digger cuts the cable. How do you find the place? :: With an OTDR from one end :: With a multimeter :: By walking only :: With a camera in the fiber :: Time of the reflection.
Which source do you use for 80 km? :: DFB laser :: LED :: VCSEL at 850 nm :: A lamp :: Narrow line.
Why do you keep a margin of 3 to 6 dB? :: Aging, repairs and temperature :: For the color :: The law of light :: To make the laser warm :: Later splices.
A ring of fiber connects four towns. One cable is cut. What happens? :: Traffic goes the other way round :: All towns are off :: Two towns are off :: The light stops :: Protection.
How long is the spare loop at a joint? :: Some meters, so that you can work on it at a table :: 1 cm :: 5 km :: None :: Repairs.
What does the splitter of a PON need? :: No power :: 230 V :: A battery :: A fan :: Passive.
What limits a multimode link of 500 m at 10 Gbit/s? :: Modal dispersion :: Rain :: The splitter :: Boltzmann noise only :: Many paths.
Which loss does one good fusion splice have? :: 0.05 to 0.1 dB :: 1 dB :: 3 dB :: 0.5 to 1 dB :: Very small.
What does coherent detection make possible? :: 100 Gbit/s and more, with computed dispersion correction :: Light without a laser :: Fiber without glass :: Longer copper cables :: Phase and amplitude.
""")
@c.t(6)
def pwb(r): P, a, L_, nc, m = r.choice([-3, 0, 2, 5]), r.choice([.2, .22, .25, .35]), r.choice([10, 20, 40, 60, 80]), r.choice([2, 4]), r.choice([3, 4, 5]); ns = r.choice([4, 10, 12, 20]); v = P - a * L_ - nc * .5 - ns * .1 - m; return N(r"A laser gives ‹str(P).replace('-','−')› dBm. The link has ‹L_› km of fiber with ‹a› dB/km, ‹nc› connectors of 0.5 dB and ‹ns› splices of 0.1 dB. The margin is ‹m› dB. Find the received power after the margin.", v, [v + m, P - a * L_, v + nc * .5 + ns * .1, -v], "dBm", r"\(‹P›-‹a›(‹L_›)-‹nc›(0.5)-‹ns›(0.1)-‹m›\) dBm. The answer is ‹ANS›.")
@c.t(6)
def lmax(r): P, S_, a, m = r.choice([-3, 0, 2, 4]), r.choice([-20, -23, -24, -28, -32]), r.choice([.2, .22, .25, .35, .4]), r.choice([3, 4, 6]); v = (P - S_ - 1 - m) / a; return N(r"A laser gives ‹str(P).replace('-','−')› dBm, and the receiver needs −‹-S_› dBm. Two connectors cost 0.5 dB each, and the margin is ‹m› dB. The fiber has ‹a› dB/km (with splices). Find the longest distance.", v, [(P - S_) / a, (P - S_ - m) / a, (-S_ - P - 1 - m) / a if P else v / 2, v * a], "km", r"\(\frac{‹P›-(‹S_›)-1-‹m›}{‹a›}\) km. The answer is ‹ANS›.")
@c.t(6)
def dsp(r): D, L_, w = r.choice([17, 17, 4, 3.5]), r.choice([10, 20, 40, 80, 100]), r.choice([.05, .1, .2, .5, 1, 2]); v = D * L_ * w; k = r.random() < .5; return N(r"A fiber has D = ‹D› ps/(nm·km). The length is ‹L_› km, and the source has a width of ‹w› nm. Find the spreading of a pulse.", v, [D * L_ if w != 1 else v / 2, v / 10, v * 2, L_ * w], "ps", r"\(‹D›(‹L_›)(‹w›)\) ps. The answer is ‹ANS›.") if k else E_(r"A fiber has D = ‹D› ps/(nm·km). The length is ‹L_› km, and the source has a width of ‹w› nm. Find the highest bit rate from \(B\le\dfrac{1}{4DL\Delta\lambda}\).", 1 / (4 * v * 1e-12), [1 / (v * 1e-12), .44 / (4 * v * 1e-12), 1 / (4 * v * 1e-12) * 10], "bit/s", r"\[DL\Delta\lambda=‹v›\ \mathrm{ps}\] \(\frac{1}{4(‹v›\times10^{-12})}\) bit/s. The answer is ‹ANS›.")
@c.t(6)
def rise(r): a, b, d_, B = r.choice([30, 50, 100, 200]), r.choice([40, 60, 100, 200]), r.choice([20, 50, 100, 150, 300]), r.choice([.622, 1, 2.5, 10]); t = math.sqrt(a * a + b * b + d_ * d_); lim = 700 / B; ok = t <= lim; assert abs(t / lim - 1) > .05; return Mc(r"The transmitter has a rise time of ‹a› ps, the fiber ‹d_› ps and the receiver ‹b› ps. Is the link fast enough for ‹B› Gbit/s NRZ (limit 0.7/B)?", [f"{'Yes' if ok else 'No'}, {sig(t, 3)} ps against {sig(lim, 3)} ps", f"{'No' if ok else 'Yes'}, {sig(t, 3)} ps against {sig(lim, 3)} ps", f"{'Yes' if a + b + d_ <= lim else 'No'}, {a + b + d_} ps against {sig(lim, 3)} ps", f"{'Yes' if t <= lim / 7 * 3.5 else 'No'}, {sig(t, 3)} ps against {sig(lim / 2, 3)} ps"], r"\(\sqrt{‹a›^2+‹d_›^2+‹b›^2}=‹t›\) ps. The limit is \(\frac{0.7}{‹B›\times10^9}=‹lim›\) ps.")
@c.t(6)
def pon(r): n_, l = r.choice([(8, 10.5), (16, 14), (32, 17.5), (64, 21)]); L_, P, S_ = r.choice([3, 5, 8, 10, 15, 20]), r.choice([1.5, 2, 3, 4]), -27; v = P - l - .35 * L_ - 2; k = r.random() < .6; return N(r"A PON sends ‹P› dBm. The 1:‹n_› splitter costs ‹l› dB, the fiber has ‹L_› km with 0.35 dB/km, and connectors and splices cost 2 dB. Find the power at the home.", v, [v + l, P - l, v - 3, v + .35 * L_ + 1], "dBm", r"\(‹P›-‹l›-0.35(‹L_›)-2\) dBm. The answer is ‹ANS›.") if k else N(r"A PON gives 2.4 Gbit/s downstream to ‹n_› homes. How much does each home get when all are active?", 2400 / n_, [2400 / n_ / 2, 2400, 2400 / n_ * 4, 1200], "Mbit/s", r"\(\frac{2400}{‹n_›}\) Mbit/s. The answer is ‹ANS›.")
@c.t(6)
def otdr(r): t = r.choice([10, 24.5, 49, 98, 150, 196, 300, 400]); v = 3e8 * t * 1e-6 / (2 * 1.468) / 1e3; return N(r"An OTDR shows a break after ‹t› µs. The group index is 1.468. How far away is it?", v, [v * 2, 3e8 * t * 1e-6 / 2 / 1e3, v / 2, v * 1.468 ** 2 * 1.2], "km", r"\(\frac{3\times10^8(‹t›\times10^{-6})}{2(1.468)}\) m. The answer is ‹ANS›.")
@c.t(6)
def osn(r): P, F_, L_, n_ = r.choice([-2, 0, 1, 3]), r.choice([4.5, 5, 6]), r.choice([16, 18, 20, 22, 25]), r.choice([1, 2, 4, 5, 8, 10]); v = 58 + P - F_ - L_ - db(n_); return N(r"A DWDM link has ‹n_› equal ‹'span' if n_ == 1 else 'spans'› of ‹L_› dB. Each amplifier has a noise figure of ‹F_› dB. One channel has ‹str(P).replace('-','−')› dBm. Find the OSNR.", v, [58 + P - F_ - L_ - n_ if n_ > 1 else v + 3, 58 + P - F_ - L_ + db(n_) if n_ > 1 else v - 4, 58 + P - L_ - db(n_), v - 10], "dB", r"\(58+(‹P›)-‹F_›-‹L_›-10\log_{10}‹n_›\) dB. The answer is ‹ANS›.")
@c.t(6)
def wdm(r): b, s = r.choice([(35, .8), (35, .4), (32, .8), (30, 1.6)]); g = r.choice([10, 40, 100, 200]); n_ = int(b / s + 1e-9); k = r.random() < .5; return I(r"A band has ‹b› nm, and the channel spacing is ‹s› nm. How many WDM channels fit?", n_, [int(b * s), n_ // 2, n_ * 2, int(b)], "", r"\(\frac{‹b›}{‹s›}=‹b/s›\), rounded down. The answer is ‹ANS›.") if k else N(r"A DWDM fiber has ‹n_› channels with ‹g› Gbit/s each. Find the total capacity.", n_ * g / 1000, [n_ * g / 8000, g / n_, n_ * g / 100, n_ * g / 2000], "Tbit/s", r"\(‹n_›(‹g›)\) Gbit/s. The answer is ‹ANS›.")
c.cases(6, "What is the fault on the fiber link: {}?", {"Bend": "a step appears at 1550 nm, but almost none at 1310 nm", "Dirty connector": "a high reflection at the patch panel and 2 dB of loss, better after cleaning", "Cable cut": "the OTDR trace has a peak at 7.4 km and then only noise", "Too much light": "the 80 km module has errors on a 1 km link, and an attenuator repairs it", "Wrong fiber type": "somebody used an orange multimode patch cable in a yellow single-mode system"}, "The fault is: {k}.")

c.module(7, "Network planning and traffic", "Planning and traffic", "ITU-T E.501, E.800; open notes on teletraffic", r"""
Forecast users and traffic
Dimension trunks, servers and links
Choose a topology and protect it
Compare costs with net present value
""", r"""
Growth :: U_n=U_0(1+g)^n
Offered traffic :: A=\lambda\,h
Erlang C (waiting) :: C(n,A)=\frac{\frac{A^n}{n!}\frac{n}{n-A}}{\sum_{k=0}^{n-1}\frac{A^k}{k!}+\frac{A^n}{n!}\frac{n}{n-A}}
Mean waiting time :: W=C(n,A)\,\frac{h}{n-A}
Little's law :: N=\lambda\,T
Busy-hour rate from monthly data :: R=\frac{\text{GB}\times8\times1000}{30\times3600}\times\text{busy-hour share}
Link load after a failure :: U_2=\frac{A_1+A_2}{C}
Availability with a backup :: A=1-(1-A_1)(1-A_2)
Shortest total cable (star) :: L=\sum d_i
Net present value of a cost :: NPV=\sum\frac{C_t}{(1+i)^t}
""", r"""
# 7.1 How much traffic?
@Growth
@Offered traffic
where: \lambda = calls in an hour ; h = mean time in hours
For data, start with the volume for each month:
@Busy-hour rate from monthly data
where: \text{busy-hour share} = part of a day's traffic in the busiest hour, about 0.08 to 0.10
ex: a home uses 300 GB in a month, share 0.09
$ R&=\frac{300(8)(1000)}{30(3600)}(0.09)=2\ \mathrm{Mbit/s}
ans: 1000 homes need 2 Gbit/s in the busy hour, although each has a 100 Mbit/s contract
This is why sharing works. The ratio of sold rate to real rate is called **oversubscription**.

# 7.2 Loss or waiting
| System | Model | Example
| No free line: the call is lost | **Erlang B** | trunks, channels
| No free agent: the call waits | **Erlang C** | call center, server
| Packets in a router | M/M/1 (Module 8 of Networking) | links
@Erlang C (waiting)
@Mean waiting time
where: A = must be smaller than n, or the queue grows for ever
@Little's law
where: N = mean number in the system ; \lambda = arrivals each second ; T = mean time in the system
**Keep links below 60 to 70%** in the busy hour. Near 100%, the delay explodes.

# 7.3 Topology
!topo | Star, ring and mesh. | 520
| Shape | Cable | When one line fails
| Star, tree | short | one place is off
| **Ring** | medium | nobody is off
| Full mesh | long | nobody is off
@Shortest total cable (star)
In a ring, the traffic of the broken side goes over the other side. So plan the links for the **failure case**:
@Link load after a failure
@Availability with a backup
A backup in the same duct is no backup.

# 7.4 Where do you put the sites?
1. Draw the demand on a map (users for each km²).
2. List possible sites: road, power, owner, height.
3. Choose the site that covers the most new demand. Repeat. (**Greedy** method.)
4. Check the backhaul for each site.
5. Correct the plan with measurements.

# 7.5 Money
- **CAPEX:** paid once (tower, cable, radio).
- **OPEX:** paid every year (power, rent, licence, people).
@Net present value of a cost
where: i = interest rate ; t = year
A diesel site can be cheap to build and expensive to run. Compare over 10 years.

# 7.6 The plan on paper
Demand, assumptions, coverage map, link table, addresses, frequency plan, cost, steps, risks. **Write every assumption:** in two years, somebody will ask.

tip: Do it like this
- Plan for 3 to 5 years, and build in steps.
- Compute the failure case, not only the normal case.
- Use measured data as soon as you have it.

trap:
- The mean of 24 hours used in place of the busy hour.
- Erlang C with more traffic than agents.
- The sum of all contracts as link size: far too expensive.
""", r"""
1000 homes have 100 Mbit/s contracts. Must the backbone have 100 Gbit/s? :: No, a few Gbit/s are enough: not all use it at once :: Yes, always :: Yes, by law of physics :: No, 100 Mbit/s is enough :: Oversubscription.
A link has 85% load in the busy hour. What do you do? :: Plan an upgrade now :: Nothing until 100% :: Remove users :: Lower the MTU :: Delay grows quickly.
A call center has 10 Erl of traffic and 9 agents. What happens? :: The queue grows without end :: Everybody waits 9 s :: 10% of the calls are lost, no waiting :: Nothing :: A must be below n.
Which model do you use for telephone lines without waiting? :: Erlang B :: Erlang C :: Little's law :: Hata :: Blocking.
Which model do you use for a hotline with waiting music? :: Erlang C :: Erlang B :: Shannon :: Friis :: Waiting system.
Two links of 10 Gbit/s share the traffic, each with 6 Gbit/s. One fails. What happens? :: The other one is overloaded with 12 Gbit/s :: Nothing :: It runs at 60% :: It runs at 6 Gbit/s :: Plan below 50% each.
Your backup fiber lies in the same trench as the main fiber. What is it worth? :: Little: one digger cuts both :: Full protection :: Twice the speed always :: More than a ring :: Use another way.
Which topology keeps all towns connected when one cable is cut, with not too much cable? :: Ring :: Star :: Bus :: Tree :: Two ways.
What is the difference between CAPEX and OPEX? :: Paid once, and paid every year :: Two currencies :: Income and tax :: Cable and radio :: Investment and operation.
Site A costs 2 million and 100,000 a year. Site B costs 1.2 million and 300,000 a year. Which one is cheaper over 10 years (no interest)? :: A :: B :: Both the same :: It cannot be known :: 3.0 against 4.2 million.
A server gets 50 requests in a second, and each one stays 0.2 s. How many are inside on average? :: 10 :: 250 :: 50 :: 2.5 :: Little: 50 · 0.2.
Which first step belongs to a coverage plan? :: A map of the demand :: Buying the radios :: Painting the tower :: Writing the bill :: Where are the users?
The forecast says 20% growth in a year. How long until the traffic doubles? :: About 4 years :: 5 years exactly :: 10 years :: 2 years :: 1.2⁴ = 2.07.
What do you do with assumptions such as "30% of people are active"? :: Write them down, and check them later with measurements :: Hide them :: Forget them :: Change them every day :: Traceable.
Why do networks plan for the busy hour? :: Then the users feel it when it is too small :: It is cheaper to measure :: The night is dark :: Traffic is equal all day :: Peak.
A site on a hill is perfect for radio, but has no road and no power. What do you do? :: Add these costs, and compare with another site :: Build it without power :: Ignore it :: Take it always :: Total cost.
What is the advantage of a greedy choice of sites? :: Simple and usually near the best :: Always the best :: Needs no map :: Uses no numbers :: Good start.
What does the grade of service "B.02" mean? :: 2% of the calls are blocked :: 2 s of waiting :: 0.2% are lost :: 2 lines are free :: Erlang B.
A link carries 300 Mbit/s on average and 900 Mbit/s for some seconds. Which value do you need for the choice? :: Busy-hour value with the peaks, not the daily mean :: Only 300 :: The mean of the year :: None :: Peaks make queues.
What does an acceptance test at the end of the project compare? :: Measured values with the requirements :: Two photos :: The price with last year :: The names :: Module 1.
You add 2 agents to 10, with 9 Erl of traffic. What happens to the waiting time? :: It falls very much :: It falls by 20% exactly :: It stays :: It grows :: Not linear.
Why do you build a large network in steps? :: You learn from the first part, and pay later for later demand :: It is always slower :: The law wants it :: To use old radios :: Less risk.
Where does the traffic of a normal internet user go today, mostly? :: To video and large content servers :: To his neighbor :: To his printer :: To the tower only :: Caches near the users help.
""")
def erc(n, a): b = erlb(n, a); return b / (1 - a / n * (1 - b))
@c.t(7)
def grw(r): U, g, n_ = r.choice([500, 1000, 2000, 5000, 12000]), r.choice([5, 10, 15, 20, 30]), r.choice([3, 4, 5, 8]); v = U * (1 + g / 100) ** n_; return N(r"A network has ‹cm(U)› users and grows by ‹g›% each year. How many users does it have after ‹n_› years?", v, [U * (1 + g * n_ / 100), U * g / 100 * n_, U * (1 + g / 100), v * 1.3], "", r"\(‹U›(1+‹g/100›)^{‹n_›}\). The answer is ‹ANS›.")
@c.t(7)
def bhr(r): G, s, h = r.choice([100, 150, 200, 300, 400, 500]), r.choice([.08, .09, .1]), r.choice([200, 500, 1000, 3000]); v = G * 8000 / (30 * 3600) * s * h; return N(r"Each home uses ‹G› GB in a month (30 days). ‹round(s*100)›% of a day's traffic is in the busy hour. How much do ‹cm(h)› homes need in the busy hour?", v / 1000, [v / 8000, v / 1000 / s * .5, G * 8000 * h / (30 * 86400) / 1000, v / 100], "Gbit/s", r"One home needs \(\frac{‹G›(8)(1000)}{30(3600)}(‹s›)=‹v/h›\) Mbit/s. Times ‹h› homes. The answer is ‹ANS›.")
@c.t(7)
def lit(r): l, T_ = r.choice([10, 20, 50, 100, 200, 400]), r.choice([.05, .1, .2, .5, 2]); k = r.random() < .5; return N(r"‹l› requests arrive each second, and each one stays ‹T_› s in the system. How many are in the system on average?", l * T_, [l / T_, l + T_, l * T_ * 2], "", r"\(‹l›(‹T_›)\). The answer is ‹ANS›.") if k else N(r"On average, ‹l*T_› requests are in a system, and ‹l› arrive each second. How long does a request stay?", T_, [1 / T_ if T_ != 1 else 3, T_ * 10, T_ / 2], "s", r"\(\frac{‹l*T_›}{‹l›}\) s. The answer is ‹ANS›.")
@c.t(7)
def ercq(r): n_, A, h = r.choice([(2, 1), (3, 2), (4, 3), (5, 4), (4, 2), (6, 5), (5, 3)]), 0, r.choice([120, 180, 240, 300]); n_, A = n_; Cw = erc(n_, A); k = r.random() < .5; return N(r"A hotline has ‹n_› agents and ‹A› Erl of traffic. The Erlang C value is ‹sig(Cw,4)›, and a call lasts ‹h› s on average. Find the mean waiting time.", Cw * h / (n_ - A), [Cw * h, h / (n_ - A) if Cw < .9 else h * 2, Cw * h / n_, Cw * h / (n_ - A) * 2], "s", r"\(‹Cw›\left(\frac{‹h›}{‹n_›-‹A›}\right)\) s. The answer is ‹ANS›.")
@c.t(7)
def fail(r): C_, a, b = r.choice([1, 10, 40, 100]), r.choice([.2, .3, .35, .45]), r.choice([.25, .3, .4, .5]); v = (a + b) * 100; return N(r"Two equal links of ‹C_› Gbit/s carry ‹sig(a*C_)› and ‹sig(b*C_)› Gbit/s. One link fails, and all traffic goes over the other one. Find its load.", v, [max(a, b) * 100, v / 2, a * b * 400, 100 - v if abs(100 - 2 * v) > 4 else 20], r"\%", r"\(\frac{‹sig(a*C_)›+‹sig(b*C_)›}{‹C_›}\times100\). The answer is ‹ANS›.")
@c.t(7)
def npv(r): I0, o, i_, n_ = r.choice([1, 1.5, 2, 3]), r.choice([.1, .2, .3, .5]), r.choice([6, 8, 10]), r.choice([5, 10]); f = (1 - (1 + i_ / 100) ** -n_) / (i_ / 100); v = I0 + o * f; return N(r"A site costs ₱‹I0› million now and ₱‹o› million at the end of each year for ‹n_› years. The interest rate is ‹i_›%. Find the present value of all costs in million pesos.", v, [I0 + o * n_, o * f, I0 + o / (1 + i_ / 100) ** n_, (I0 + o * n_) / (1 + i_ / 100) ** n_], "", r"The factor for ‹n_› equal years is \(\frac{1-‹1+i_/100›^{-‹n_›}}{‹i_/100›}=‹f›\). \(‹I0›+‹o›(‹f›)\). The answer is ‹ANS›.")
@c.t(7)
def trkn(r):
    A = r.choice([2, 3, 4, 5, 6]); g = r.choice([.01, .02, .05]); n_ = next(n for n in range(1, 40) if erlb(n, A) <= g); t = "\n".join(f"{n} lines: blocking {erlb(n, A) * 100:.2f}%" for n in range(n_ - 2, n_ + 2)); return I(r"‹A› Erl of traffic are offered to a group of lines. ‹cb(t)› How many lines do you need for a blocking of at most ‹round(g*100)›%?", n_, [n_ - 1, n_ + 1, n_ - 2, A], "", r"Take the first number of lines with a blocking of ‹round(g*100)›% or less. The answer is ‹ANS›.")
c.cases(7, "What do you use or change: {}?", {"Erlang B": "how many lines does a company need, if busy callers hang up", "Erlang C": "how many agents does a help desk need, if callers wait", "Little's law": "you know the arrivals and the time inside, and want the number inside", "Ring in place of star": "one cut cable must not disconnect a town", "Second provider on another route": "two lines failed together, because they were in the same duct"}, "The answer is: {k}.")

c.module(8, "Standards, regulation and project design", "Rules and projects", "ITU Radio Regulations; ICNIRP 2020 guidelines; NTC circulars; Act 3846, RA 7925, RA 9292", r"""
Name the organizations and what they decide
Plan frequencies without interference
Compute safe distances from antennas
Run a project from the offer to the acceptance
""", r"""
Safe distance from an antenna :: r=\sqrt{\frac{EIRP}{4\pi S}}
Interference limit :: \frac CI=C-I\ \mathrm{dB}
Noise rise from interference :: \Delta N=10\log_{10}\left(1+10^{(I-N)/10}\right)
Guard distance of co-channel stations :: \frac{d_I}{d_C}=10^{\frac{C/I}{10\,n}}
Antenna discrimination :: I=EIRP-L+G(\theta)
Solar panel for a site :: P_{pv}=\frac{E_{day}}{h_{sun}\,\eta}
Battery for a site :: C=\frac{E_{day}\,n_{days}}{V\,DoD}
Critical path :: T:The longest chain of dependent tasks. A delay on it delays the project.
Contingency :: \text{budget}=\text{cost}\times(1+c)
""", r"""
# 8.1 Who decides what?
| Organization | Decides
| **ITU** (UN) | worldwide use of the spectrum, satellite orbits, recommendations
| **3GPP** | 4G, 5G
| **IEEE** | 802.3 Ethernet, 802.11 Wi-Fi
| **IETF** | internet protocols (RFC)
| **ETSI, TIA, ISO/IEC** | equipment, cabling
| **NTC** (Philippines) | frequencies, licences, permits, type approval
The base laws in the Philippines: **Act 3846** (Radio Control Law), **EO 546** (created the NTC), **RA 7925** (Public Telecommunications Policy Act) and **RA 9292** (Electronics Engineering Law of 2004). Under RA 9292, plans for electronic systems need the signature and seal of a **professional electronics engineer (PECE)**.
Rules change: before a real project, read the newest NTC circulars.

# 8.2 Spectrum
- **Licensed:** you pay, and nobody else may use it. Mobile, microwave links.
- **Licence-exempt (ISM, Wi-Fi):** small power, no protection from others.
Even without a user licence, the **equipment** needs type approval, and the power limits count.
1. Search for a free channel in the register and with a spectrum analyzer.
2. Compute the interference to and from the neighbors.
3. Ask for the licence. Wait. Then build.
@Interference limit
@Antenna discrimination
where: G(\theta) = gain in the direction of the other station
@Noise rise from interference
Interference 6 dB below the noise raises the noise by 1 dB. This is a usual limit.
@Guard distance of co-channel stations
where: n = path loss exponent

# 8.3 Safe for people
@Safe distance from an antenna
where: EIRP = in W ; S = allowed power density in W/m²
ICNIRP 2020 for the public: 10 W/m² from 2 to 300 GHz, and f/200 W/m² (f in MHz) from 400 to 2000 MHz.
ex: 900 MHz, EIRP 1000 W
$ S&=\frac{900}{200}=4.5\ \mathrm{W/m^2}
$ r&=\sqrt{\frac{1000}{4\pi(4.5)}}=4.2\ \mathrm m
ans: keep people 4.2 m away in front of the antenna. Workers switch it off first
On the tower: harness, helmet, two people, weather check, lockout of the transmitter.

# 8.4 Power for a remote site
@Solar panel for a site
where: h_{sun} = hours of full sun, 4 to 5 in the Philippines ; \eta = losses, about 0.7
@Battery for a site
where: n_{days} = days without sun ; DoD = usable part, 0.5 lead, 0.8 lithium
Every site also needs earthing (below 5 to 10 Ω) and surge protection.

# 8.5 The project
!gantt | A small project plan with the critical path. | 520
| Phase | Result
| Survey | profile, photos, power, owner
| Design | budget, drawings, bill of materials
| Permits | frequency, tower, building, height (aviation)
| Build | installation, alignment
| **Acceptance** | test report against the requirements
| Handover | drawings "as built", passwords, training, spare parts
@Critical path
@Contingency
where: c = 0.05 to 0.15 for unknown things

# 8.6 Good engineering
- Tell the customer early when something will not work.
- Never sign what you have not checked.
- Respect privacy: a network shows much about people (Data Privacy Act, RA 10173).

tip: Do it like this
- Ask for permits in the first week. They need the longest time.
- Keep one table: requirement, test, result, date.
- Take photos of everything before you close it.

trap:
- "2.4 GHz is free, so I may use any power."
- Building before the licence.
- No spare radio on an island.
""", r"""
Which organization gives microwave licences in the Philippines? :: NTC :: ITU :: IEEE :: 3GPP :: National regulator.
Which organization coordinates satellite orbits worldwide? :: ITU :: NTC :: IEEE :: IETF :: UN organization.
Which organization writes the 5G standard? :: 3GPP :: IETF :: ISO :: NTC :: Mobile systems.
Which organization writes the Wi-Fi standard 802.11? :: IEEE :: ITU :: 3GPP :: ETSI only :: 802 family.
Wi-Fi bands need no user licence. May you use a 10 W amplifier? :: No, the power is limited, and the equipment must be approved :: Yes, it is free :: Yes, at night :: Yes, in villages :: Rules for licence-exempt use.
Your licence-exempt link is disturbed by a neighbor's legal Wi-Fi. What are your rights? :: You have no protection. Change the channel or use a licensed band :: The neighbor must stop :: The NTC pays you :: You may use more power :: No protection.
Who may sign and seal the electronic plans of a building in the Philippines? :: A professional electronics engineer (PECE) :: Any student :: The owner :: The painter :: RA 9292.
What is the first law about radio in the Philippines, still used today? :: Act 3846 (Radio Control Law) :: RA 9292 :: RA 10173 :: RA 9514 :: From 1931.
What does RA 7925 regulate? :: Public telecommunications :: Fire safety :: Data privacy :: Building height :: Policy act.
What does RA 10173 protect? :: Personal data :: Towers :: Frequencies :: Copyright only :: Data Privacy Act.
You must repair an antenna on a roof with other operators' sectors. What do you do first? :: Ask for the transmitters to be switched off, or keep the safe distance :: Work quickly :: Wear sunglasses :: Turn your phone off :: RF safety.
An interfering signal is 6 dB below your noise. What does it do? :: It raises the noise by about 1 dB :: Nothing at all :: It doubles the noise :: It raises it by 6 dB :: 10 log(1.25).
Which task do you start first in a tower project? :: The permits :: The painting :: The opening party :: The invoice for next year :: Longest waiting time.
The tower is ready, but the licence is not. May you test at full power? :: No, wait or ask for a temporary permit :: Yes, only a week :: Yes, at night :: Yes, nobody measures :: Legal.
What is the critical path? :: The chain of tasks that decides the end date :: The most dangerous road :: The cable route :: The cheapest tasks :: No slack.
A task with 5 days of slack is 3 days late. What happens to the project end? :: Nothing :: 3 days later :: 5 days later :: 2 days earlier :: Slack is left.
What belongs to the handover? :: As-built drawings, passwords, test report and training :: Only the invoice :: Only the keys :: A photo of the team :: The customer must run it.
A site must work three days without sun. What do you make larger? :: The battery (and the panel to fill it again) :: The antenna :: The tower :: The cable :: Autonomy.
Lightning destroys the radio every year. What was forgotten? :: Earthing and surge protection :: A higher tower :: A faster radio :: A longer cable :: Protection.
The customer wants a change after the design is finished. What do you do? :: Write the change with cost and time, and let him sign it :: Do it for free silently :: Refuse always :: Forget it :: Change control.
You find an error in your own signed design. What do you do? :: Tell the customer and correct it :: Hide it :: Blame the installer :: Wait until it fails :: Ethics.
Why do you store one spare radio on an island? :: The repair time is days without it :: Radios are cheap there :: To double the speed :: The law of spectrum :: MTTR.
What is type approval? :: The regulator accepted this equipment model :: The customer likes it :: The seller tested it at home :: The color is right :: NTC approval.
""")
@c.t(8)
def emf(r): f, S_ = r.choice([(700, 3.5), (900, 4.5), (1800, 9), (2100, 10), (3500, 10), (26000, 10)]); E = r.choice([100, 200, 500, 1000, 2000, 5000]); v = math.sqrt(E / (4 * pi * S_)); return N(r"An antenna at ‹f› MHz has an EIRP of ‹E› W. The limit for the public is ‹S_› W/m². Find the safe distance in front of the antenna.", v, [E / (4 * pi * S_) if abs(v - 1) > .1 else 3, math.sqrt(E / S_), v / 2, math.sqrt(E / (4 * pi))], "m", r"\(\sqrt{\frac{‹E›}{4\pi(‹S_›)}}\) m. The answer is ‹ANS›.")
@c.t(8)
def nri(r): d_ = r.choice([-10, -6, -3, 0, 3, 6]); v = db(1 + 10 ** (d_ / 10)); s = "as strong as" if d_ == 0 else f"{abs(d_)} dB {'below' if d_ < 0 else 'above'}"; return N(r"An interfering signal is ‹s› the noise of a receiver. By how much does the noise floor rise?", v, [abs(d_) if d_ else 6, v * 2, v / 3, v + 3], "dB", r"\(10\log_{10}(1+10^{‹d_/10›})\) dB. The answer is ‹ANS›.")
@c.t(8)
def pvq(r): P, h, e = r.choice([20, 40, 60, 100, 150]), r.choice([4, 4.5, 5]), r.choice([.65, .7, .75]); E = P * 24; v = E / (h * e); return N(r"A radio site needs ‹P› W all day. The sun gives ‹h› h of full sun, and the losses leave ‹round(e*100)›%. Find the needed solar power.", v, [E / h, P / e, E * e / h, P * 24 / e / 24 * 3], "W", r"\[E=‹P›(24)=‹E›\ \mathrm{Wh}\] \(\frac{‹E›}{‹h›(‹e›)}\) W. The answer is ‹ANS›.")
@c.t(8)
def btq(r): P, n_, V, d_ = r.choice([20, 40, 60, 100]), r.choice([1, 2, 3]), r.choice([12, 24, 48]), r.choice([.5, .8]); v = P * 24 * n_ / (V * d_); return N(r"A site needs ‹P› W all day and must run ‹n_› ‹'day' if n_ == 1 else 'days'› without sun. The battery has ‹V› V, and ‹round(d_*100)›% of it may be used. Find its capacity.", v, [v * d_, P * 24 * n_ / V / 24, v / n_ if n_ > 1 else v * 3, v * 2], "Ah", r"\(\frac{‹P›(24)(‹n_›)}{‹V›(‹d_›)}\) Ah. The answer is ‹ANS›.")
@c.t(8)
def ciq(r): C_, I_, n_ = r.choice([-60, -65, -70, -75]), r.choice([-85, -90, -95, -100]), r.choice([15, 20, 25, 30]); v = C_ - I_; ok = v >= n_; assert v != n_; return Mc(r"A station receives its own signal with −‹-C_› dBm and an interfering signal with −‹-I_› dBm. The modulation needs C/I = ‹n_› dB. Is this good enough?", [f"{'Yes' if ok else 'No'}, C/I is {v} dB", f"{'No' if ok else 'Yes'}, C/I is {v} dB", f"{'Yes' if ok else 'No'}, C/I is {v + 10} dB" if ok else f"Yes, C/I is {v + 20} dB", f"No, C/I is {v - 20} dB" if ok else f"No, C/I is {v - 10} dB"], r"\(‹C_›-(‹I_›)=‹v›\) dB. This is ‹'more' if ok else 'less'› than ‹n_› dB.")
@c.t(8)
def crp(r):
    a, b, d_, e, f = (r.randint(2, 9) for _ in range(5)); x, y = a + b + f, a + d_ + e + f; assert x != y; t = f"Survey: {a} days\nPermit: {b} days, after Survey\nDesign: {d_} days, after Survey\nBuild : {e} days, after Design\nTest  : {f} days, after Permit and Build"; return I(r"A project has these tasks: ‹cb(t)› Find the shortest project time.", max(x, y), [min(x, y), a + b + d_ + e + f, max(x, y) - f, max(b, d_, e) + a], "days", r"The two chains need \(‹a›+‹b›+‹f›=‹x›\) and \(‹a›+‹d_›+‹e›+‹f›=‹y›\) days. The longer one decides. The answer is ‹ANS›.")
@c.t(8)
def cont(r): a, b, d_, k = r.choice([1.2, 2, 3.5]), r.choice([.4, .8, 1.1]), r.choice([.2, .3, .5]), r.choice([5, 8, 10, 12, 15]); s = a + b + d_; return N(r"A project costs ₱‹a› million for equipment, ₱‹b› million for work and ₱‹d_› million for permits. The contingency is ‹k›%. Find the budget in million pesos.", s * (1 + k / 100), [s, a * (1 + k / 100) + b + d_, s * k / 100, s / (1 - k / 100) * 1.1], "", r"\((‹a›+‹b›+‹d_›)(1+‹k/100›)\). The answer is ‹ANS›.")
@c.t(8)
def cdis(r): q, n_ = r.choice([10, 15, 20, 25, 30]), r.choice([2, 3, 3.5, 4]); v = 10 ** (q / (10 * n_)); d_ = r.choice([2, 5, 10]); return N(r"A receiver at the border of a cell is ‹d_› km from its station. It needs C/I = ‹q› dB. The path loss exponent is ‹n_›, and all stations are equal. How far away must the next station on the same channel be from the receiver?", d_ * v, [d_ * 10 ** (q / 20) if n_ != 2 else d_ * v / 2, d_ * q / n_, d_ * v / 3, d_ * v * 2], "km", r"\(‹d_›\left(10^{‹q›/(10\times‹n_›)}\right)=‹d_›(‹v›)\) km. The answer is ‹ANS›.")
c.cases(8, "Who or what do you ask or read: {}?", {"NTC": "you want a licence for a 7 GHz link in Laguna", "ITU": "you need the worldwide band plan for satellites", "3GPP": "you need the exact frame of a 5G signal", "IETF": "you need the definition of the protocol OSPF", "ICNIRP": "you need the limits for people near antennas", "PECE": "the plans of an electronic system need a signature and seal"}, "The answer is: {k}.")

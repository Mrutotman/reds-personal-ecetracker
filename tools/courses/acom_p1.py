from acom_core import *

c.module(1, "Communication system design overview", "Design process", "Open notes on communication systems", r"""
Turn the wishes of a user into numbers
Compute data rate, bandwidth and capacity
Choose the medium: copper, fiber, radio or satellite
Make a noise and gain budget of a receiver
""", r"""
Shannon capacity :: C=B\log_2(1+SNR)
Decibels of a power ratio :: G_{dB}=10\log_{10}\frac{P_2}{P_1}
Occupied bandwidth :: B=R_s(1+\alpha)
Symbol rate :: R_s=\frac{R_b}{r\,\log_2M}
Data rate of a source :: R=f_s\,n\,k
Thermal noise :: N=-174+10\log_{10}B+NF\ \mathrm{dBm}
Noise factor of a chain :: F=F_1+\frac{F_2-1}{G_1}+\frac{F_3-1}{G_1G_2}
Receiver sensitivity :: S=N+SNR_{min}
Dynamic range :: DR=P_{max}-S
Availability of a system :: A=A_1A_2\cdots A_n
""", r"""
# 1.1 From the wish to the numbers
!flow | Steps of a system design. | 540
A customer says: "We need good internet on the island." The engineer asks:
| Question | Number in the specification
| How many users, what do they do? | data rate, for example 200 Mbit/s
| How far, what is between? | distance, terrain profile
| How often may it fail? | availability, for example 99.95%
| How long may a packet need? | delay, for example 50 ms
| Where is power and a road? | power, access, cost
| Which rules? | frequency, licence, tower permit
Write **must**, **should** and **nice to have**. Every requirement needs a **test**.

# 1.2 Data rate
@Data rate of a source
where: f_s = samples each second ; n = bits for each sample ; k = number of channels
| Source | Typical rate
| Voice (G.711) | 64 kbit/s
| HD video, compressed | 5 Mbit/s
| Sensor with 20 bytes each minute | 3 bit/s
Add overhead for headers and error correction (10 to 30%), and room for growth.

# 1.3 Bandwidth and capacity
@Symbol rate
where: r = code rate ; M = number of symbols
@Occupied bandwidth
where: \alpha = roll-off of the filter, 0.1 to 0.35
@Shannon capacity
where: SNR = ratio, **not** in dB
This is the limit for every system. Real systems reach it within 1 to 3 dB.
ex: 100 Mbit/s with 16-QAM, code rate 0.8, roll-off 0.25
$ R_s&=\frac{100}{0.8(4)}=31.25\ \mathrm{MBd}
$ B&=31.25(1.25)=39.1\ \mathrm{MHz}
ans: choose a 40 MHz channel

# 1.4 Which medium?
| Medium | Rate | Distance | Good | Not so good
| Copper pair, Cat 6 | 1 to 10 Gbit/s | 100 m | cheap | short
| **Fiber** | more than 100 Gbit/s | 100 km | best quality | digging, permits
| **Microwave** | 0.1 to 10 Gbit/s | 5 to 60 km | fast to build | line of sight, rain
| Cellular | 10 to 1000 Mbit/s | cell | mobile | shared, monthly fee
| Satellite | 10 to 300 Mbit/s | everywhere | no towers | delay, price
| LoRa and similar | 0.3 to 50 kbit/s | 2 to 15 km | battery for years | very slow

# 1.5 The receiver
@Thermal noise
where: B = bandwidth in Hz ; NF = noise figure in dB
@Receiver sensitivity
@Noise factor of a chain
where: F, G = as ratios, not in dB
The **first** amplifier decides. Put the low-noise amplifier directly at the antenna, before the cable.
@Dynamic range
ex: 20 MHz, noise figure 6 dB, needed SNR 15 dB
$ N&=-174+73+6=-95\ \mathrm{dBm}
$ S&=-95+15=-80\ \mathrm{dBm}
ans: the signal must be at least −80 dBm

# 1.6 Calculate with decibels
@Decibels of a power ratio
Remember: 3 dB = 2 times, 10 dB = 10 times, 0 dBm = 1 mW, 30 dBm = 1 W. Gains are added, losses are subtracted. **dBm + dBm is never right.**
@Availability of a system

tip: Do it like this
- One page of requirements, signed by the customer, before the design.
- Make a budget table: rate, power, delay, cost.
- Keep a margin, and write why.

trap:
- SNR in dB put into the Shannon formula.
- Mbit/s and MB/s mixed.
- A system without a test for "good internet".
""", r"""
A customer wants "fast internet". What is your first step? :: Turn it into numbers: users, rate, delay, availability :: Buy a dish :: Choose 5G :: Draw the tower :: Requirements first.
Which requirement can be tested? :: "At least 200 Mbit/s at the school, 99.9% of the month" :: "Very fast" :: "Modern technology" :: "Good for all" :: Numbers and place.
A link needs 300 Mbit/s in a 20 MHz channel with an SNR of 10 dB. Is it possible? :: No, Shannon allows only about 69 Mbit/s :: Yes, with a good antenna cable :: Yes, with BPSK :: Yes, if the packets are short :: 20 · log₂ 11.
What raises the capacity more at a low SNR: two times the bandwidth or 1 dB more power? :: Two times the bandwidth :: 1 dB more power :: Both the same :: None :: B is in front of the logarithm.
Where do you put the low-noise amplifier? :: Directly at the antenna, before the long cable :: After the long cable :: In the office :: After the mixer :: The first stage decides.
A 6 dB cable is between the antenna and the first amplifier. What happens to the noise figure? :: It grows by 6 dB :: Nothing :: It falls by 6 dB :: It doubles only :: Loss before gain.
You read "20 dBm + 20 dBm = 40 dBm". What is right? :: Two equal powers give 23 dBm :: 40 dBm :: 20 dBm :: 400 dBm :: Two times the power is 3 dB.
Which medium do you choose for two buildings of a campus, 600 m apart, with an own duct? :: Fiber :: Satellite :: LoRa :: Cat 6 :: Rate and safety.
Which medium do you choose for 500 water meters with one message a day? :: LoRa or a similar network :: Fiber :: Microwave link :: Satellite TV :: Low rate, battery.
A bank needs a link between two hills, 18 km apart, in two weeks. What is the best choice? :: Microwave link :: New fiber :: Cat 6 :: Bluetooth :: Fast to build, line of sight.
A ship in the middle of the ocean needs internet. What is left? :: Satellite :: Fiber :: Microwave to the coast :: Cat 6 :: No towers.
What does a roll-off of 0.25 do? :: The signal needs 25% more bandwidth than the symbol rate :: The power falls by 25% :: The bit rate falls by 25% :: The delay grows :: B = Rs(1 + α).
What does a higher modulation (64-QAM in place of QPSK) need? :: More SNR :: More bandwidth for the same rate :: Less SNR :: A longer antenna :: Points are nearer.
A customer wants 100% availability. What do you answer? :: It is not possible. Which cost has one hour of failure? :: Yes, with two cables :: Yes, with fiber :: Yes, with a good contract :: Agree on a number.
What does an engineer do with a requirement that conflicts with another one? :: Asks the customer which one is more important :: Chooses silently :: Deletes both :: Takes the first :: Written decision.
Why do you plan 30% more rate than today's need? :: Growth, overhead and peaks :: For the color of the cable :: To use more power :: It is the law :: Reserve.
What does the noise power depend on? :: Bandwidth, temperature and noise figure :: The color of the antenna :: The transmitter power :: The distance :: kTB.
You halve the bandwidth of a receiver. What happens to the noise? :: It falls by 3 dB :: It grows by 3 dB :: It stays :: It falls by 6 dB :: Half the power.
What is a link budget? :: A list of all gains and losses from transmitter to receiver :: The price of the link :: The monthly fee :: The number of users :: Power balance.
Which document tells how you will prove each requirement? :: Test plan :: Invoice :: Floor plan :: Name tag list :: Acceptance test.
Three parts with 99.9% each are in series. What is the total availability, about? :: 99.7% :: 99.9% :: 99.99% :: 97% :: Multiply.
The strongest signal is −20 dBm and the weakest −95 dBm. What does the receiver need? :: 75 dB dynamic range :: 115 dB :: 20 dB :: 95 dB :: Difference.
What is the first check when a new link has a level that is 20 dB too low? :: Antenna direction and polarization :: The color code :: The user password :: The delay :: Cross polarization costs 20 dB and more.
""")
@c.t(1)
def shn(r): B, s = r.choice([1.4, 5, 10, 20, 40, 80]), r.choice([3, 5, 10, 15, 20, 25, 30]); q = 10 ** (s / 10); v = B * math.log2(1 + q); return N(r"A channel has ‹B› MHz and an SNR of ‹s› dB. Find the Shannon capacity.", v, [B * math.log2(1 + s), B * math.log10(1 + q), B * s, 2 * B * math.log2(1 + q)], "Mbit/s", r"\[SNR=10^{‹s/10›}=‹q›\] \(‹B›\log_2(1+‹q›)\) Mbit/s. The answer is ‹ANS›.")
@c.t(1)
def bwq(r): R, M_, r_, a = r.choice([10, 34, 50, 100, 155, 200]), r.choice([(2, "QPSK"), (4, "16-QAM"), (6, "64-QAM"), (8, "256-QAM")]), r.choice([.5, .75, .8, .9]), r.choice([.1, .2, .25, .35]); v = R / (r_ * M_[0]) * (1 + a); return N(r"A link needs ‹R› Mbit/s with ‹M_[1]›, a code rate of ‹r_› and a roll-off of ‹a›. Find the bandwidth.", v, [R / (r_ * M_[0]), R * r_ / M_[0] * (1 + a), R / M_[0], R / r_ * (1 + a)], "MHz", r"\[R_s=\frac{‹R›}{‹r_›(‹M_[0]›)}=‹R/(r_*M_[0])›\ \mathrm{MBd}\] \(‹R/(r_*M_[0])›(1+‹a›)\) MHz. The answer is ‹ANS›.")
@c.t(1)
def sens(r): B, NF, s = r.choice([(.2, "200 kHz"), (1, "1 MHz"), (5, "5 MHz"), (10, "10 MHz"), (20, "20 MHz"), (28, "28 MHz"), (40, "40 MHz")]), r.choice([3, 4, 5, 6, 8]), r.choice([5, 10, 14, 18, 22]); n_ = -174 + db(B[0] * 1e6) + NF; v = n_ + s; return N(r"A receiver has a bandwidth of ‹B[1]›, a noise figure of ‹NF› dB, and it needs an SNR of ‹s› dB. Find its sensitivity.", v, [n_, v - NF, n_ - s, v + 30], "dBm", r"\[N=-174+10\log_{10}(‹B[0]›\times10^6)+‹NF›=‹n_›\ \mathrm{dBm}\] \(‹n_›+‹s›\) dBm. The answer is ‹ANS›.")
@c.t(1)
def fri(r): F1, G1, F2 = r.choice([.8, 1, 1.5, 2, 3]), r.choice([15, 20, 25]), r.choice([6, 8, 10, 12]); k = r.random() < .5; f1, g1, f2 = 10 ** (F1 / 10), 10 ** (G1 / 10), 10 ** (F2 / 10); F_ = f1 + (f2 - 1) / g1; v = db(F_); return N(r"An amplifier has a noise figure of ‹F1› dB and a gain of ‹G1› dB. The next stage has a noise figure of ‹F2› dB. Find the noise figure of both together.", v, [F1 + F2, F1 + F2 / G1, (F1 + F2) / 2, db(f2 + (f1 - 1) / g1)], "dB", r"\[F=‹f1›+\frac{‹f2›-1}{‹g1›}=‹F_›\] \(10\log_{10}‹F_›\) dB. The answer is ‹ANS›.")
@c.t(1)
def dbs(r): P, L_ = r.choice([10, 17, 20, 23, 27, 30]), [r.choice([-3, -2, 15, 20, 24]), r.choice([-80, -95, -110, -120]), r.choice([15, 20, 24, 30]), -r.choice([1, 2, 3])]; v = P + sum(L_); s = [f"{'a gain of ' if x > 0 else 'a loss of '}{abs(x)} dB" for x in L_]; return N(r"A transmitter gives ‹P› dBm. The signal then passes ‹s[0]›, ‹s[1]›, ‹s[2]› and ‹s[3]›. Find the received power.", v, [P - sum(abs(x) for x in L_) if L_[0] > 0 else v + 2 * abs(L_[0]), v - P, v + 2 * abs(L_[3]) + 6, -v], "dBm", r"\(‹P›‹''.join(f'{x:+d}' for x in L_)›\) dBm. The answer is ‹ANS›.".replace("‹''.join(f'{x:+d}' for x in L_)›", "".join(f"{x:+d}" for x in L_)))
@c.t(1)
def src(r): k = r.choice([("a stereo sound with 44.1 kHz and 16 bits", 44.1e3 * 16 * 2), ("a camera with 1920 × 1080 pixels, 24 bits and 30 pictures each second, without compression", 1920 * 1080 * 24 * 30), ("8 sensor channels with 1 kHz and 12 bits", 8 * 1e3 * 12), ("a voice signal with 8 kHz and 8 bits", 64e3), ("16 vibration channels with 25.6 kHz and 24 bits", 16 * 25.6e3 * 24)]); v = k[1]; return E_(r"Find the data rate of ‹k[0]›.", v, [v / 8, v / 2, v * 8], "bit/s", r"Samples each second, times bits, times channels: ‹eng(v, 'bit/s', 4)›.", 4)
@c.t(1)
def dbm(r): P = r.choice([(.001, "1 µW"), (.1, "100 µW"), (2, "2 mW"), (5, "5 mW"), (20, "20 mW"), (200, "200 mW"), (1000, "1 W"), (5000, "5 W"), (20000, "20 W")]); v = db(P[0]); return N(r"Convert ‹P[1]› to dBm.", v, [v + 30, 2 * v if v else 10, v - 30, v + 3], "dBm", r"\(10\log_{10}‹P[0]›\) dBm (the power in mW). The answer is ‹ANS›.")
c.cases(1, "Which medium do you choose: {}?", {"Fiber": "a 40 km connection between two cities with 100 Gbit/s", "Microwave link": "a mobile phone tower on a hill, 12 km from the next fiber, 1 Gbit/s", "Satellite": "a research camp in the desert for three months", "LoRaWAN": "300 soil sensors on farms, one value each hour", "Cat 6 copper": "a computer lab with 30 PCs in one room", "Cellular modem": "a bus that sends its position"}, "Choose: {k}.")

c.module(2, "Link budget and propagation", "Link budget", "ITU-R P.525, P.526, P.530; open notes on propagation", r"""
Make a complete link budget
Choose the right path loss model
Check line of sight and the Fresnel zone
Add margins for fading and rain
""", r"""
Free-space loss :: L=92.45+20\log_{10}d_{km}+20\log_{10}f_{GHz}
Received power :: P_r=P_t+G_t+G_r-L_{path}-L_{cable}-L_{other}
Dish gain :: G=17.8+20\log_{10}D_m+20\log_{10}f_{GHz}
Fade margin :: M=P_r-S
Path loss with an exponent :: L(d)=L(d_0)+10\,n\log_{10}\frac{d}{d_0}
First Fresnel zone :: r=17.3\sqrt{\frac{d_1d_2}{f\,d}}
Earth bulge (k = 4/3) :: h=\frac{d_1d_2}{17}
Radio horizon :: d=4.12\left(\sqrt{h_1}+\sqrt{h_2}\right)
Two-ray model, far away :: P_r\propto\frac{h_t^2h_r^2}{d^4}
Margin for shadowing :: M=z\,\sigma
""", r"""
# 2.1 The budget
!budget | Power level from the transmitter to the receiver. | 540
@Received power
@Free-space loss
Twice the distance costs 6 dB. Twice the frequency costs 6 dB too, but dishes of the same size gain 6 dB **each**.
@Dish gain
where: D_m = diameter in m (for 55% efficiency)
@Fade margin
where: S = sensitivity of the receiver
ex: 7 GHz, 30 km, 1.2 m dishes, 30 dBm, cables 4 dB in total
$ L&=92.45+29.5+16.9=138.9\ \mathrm{dB}
$ G&=17.8+1.6+16.9=36.3\ \mathrm{dBi}
$ P_r&=30+2(36.3)-138.9-4
$ &=-40.3\ \mathrm{dBm}
ans: with S = −75 dBm, the margin is 34.7 dB

# 2.2 Not free space
@Path loss with an exponent
where: n = path loss exponent ; d_0 = reference distance, for example 1 m or 100 m
| Place | n
| Free space | 2
| City | 2.7 to 3.5
| City with shadow | 3 to 5
| Inside, line of sight | 1.6 to 1.8
| Inside, through walls | 4 to 6
Measure some points, and fit a line in dB against log d. The slope gives n. For cities, planners use Okumura-Hata or the 3GPP models.
@Two-ray model, far away
Over flat ground, the reflected wave cancels a part: 40 dB for each decade. High antennas help much.

# 2.3 Line of sight
!fresnel | The first Fresnel zone and the bulge of the earth. | 540
@First Fresnel zone
where: r = radius in m ; d_1, d_2, d = distances in km ; f = frequency in GHz
At least **60%** of this radius must be free.
@Earth bulge (k = 4/3)
@Radio horizon
where: h_1, h_2 = heights in m ; d = distance in km
ex: 30 km, 7 GHz, obstacle in the middle
$ r&=17.3\sqrt{\frac{15(15)}{7(30)}}=17.9\ \mathrm m
$ h&=\frac{15(15)}{17}=13.2\ \mathrm m
ans: the ray must be 0.6(17.9) + 13.2 = 24 m above the ground, plus trees

# 2.4 Fading
| Kind | Reason | Protection
| Slow, shadow | hills, buildings | margin z·σ
| Fast, multipath | reflections | two antennas (diversity), OFDM, equalizer
| Rain | above 10 GHz | margin, shorter link, lower modulation
| Ducting, layers | hot, humid coast | space diversity
@Margin for shadowing
where: z = 1.28 for 90%, 1.65 for 95%, 2.33 for 99% ; \sigma = 6 to 10 dB
Multipath with no direct wave is **Rayleigh** fading, with a strong direct wave **Rician** fading.

tip: Do it like this
- Write the budget as a table with one line for each part.
- Walk the path, or use a terrain map plus tree height.
- Compare the measured level with the budget on the first day.

trap:
- The formula with km and GHz used with m or MHz.
- Free-space loss inside a building.
- Line of sight seen by eye, but no Fresnel clearance.
""", r"""
You double the distance of a free-space link. How much does the level fall? :: 6 dB :: 3 dB :: 2 dB :: 12 dB :: 20 log 2.
You see the other tower clearly, but the link is bad. The ray passes 1 m above a roof in the middle. What is wrong? :: The Fresnel zone is blocked :: The color of the roof :: Too much gain :: The polarization of the light :: 60% must be free.
A link over a wide lake is bad only at some hours. What is a likely reason? :: Reflection from the water that changes with the air :: Fish :: The cable color :: The Fresnel zone in the ground :: Use diversity or change the height.
How much of the first Fresnel zone must be free? :: At least 60% :: 10% :: 100% of the third zone :: Nothing :: Then the loss is small.
The path loss exponent in a city is 3.5. What does it cost to double the distance? :: 10.5 dB :: 6 dB :: 3.5 dB :: 7 dB :: 35 log 2.
Which tower change helps most over flat ground at a long distance? :: A higher antenna :: A longer cable :: A lower antenna :: A thicker mast :: Two-ray model.
Your budget says −62 dBm, and you measure −63 dBm. What do you do? :: Accept it, and write it down :: Turn the antenna away :: Change the frequency :: Build a new tower :: Within 2 dB is good.
Your budget says −62 dBm, and you measure −85 dBm. What do you check first? :: Alignment (side lobe) and polarization :: The user passwords :: The IP address :: The humidity in the office :: 20 dB and more.
At which frequency does rain start to matter for links of some km? :: Above about 10 GHz :: Above 100 MHz :: Above 1 GHz :: Never :: Drops near the wavelength.
How do you turn a dish to the best direction? :: Search for the main lobe slowly in both axes, with a level meter :: Point it by eye only :: Use the first maximum that you find :: Turn it once :: Side lobes are 20 dB lower.
What does the k-factor of 4/3 describe? :: The radio wave bends a little with the air :: The gain of the dish :: The number of towers :: The rain :: Larger earth radius.
Which fading has a strong direct wave? :: Rician :: Rayleigh :: Shadow only :: None :: K-factor.
A phone moves 10 cm, and the level changes by 20 dB. What is it? :: Fast fading by multipath :: Rain :: Path loss :: Noise figure :: Half a wavelength.
Two receiving antennas 3 m apart help against :: multipath fading :: rain :: free-space loss :: a wrong polarization :: Space diversity.
What is the fade margin? :: Received level minus sensitivity :: Transmit power minus loss :: Gain minus cable :: The height of the tower :: Reserve in dB.
You need 99% of the places inside a cell with σ = 8 dB. How large is the shadow margin? :: 18.6 dB :: 8 dB :: 13.2 dB :: 2.33 dB :: 2.33 · 8.
Both antennas are vertical, and one is turned by 90° in polarization. What happens? :: A loss of 20 dB or more :: Nothing :: 3 dB more :: The delay doubles :: Cross polarization.
Which trees do you put in the terrain profile? :: Trees with their height in ten years :: No trees :: Only dead trees :: Trees behind the towers :: They grow.
Why do you prefer a low frequency for a wide rural cell? :: Less path loss and better around obstacles :: More bandwidth :: Smaller antennas :: No licence :: Coverage.
Which test tool shows the profile between two places for free? :: A map tool with terrain heights :: A multimeter :: A spectrum analyzer without antenna :: A cable tester :: For example a link planner.
The transmit power grows by 3 dB. How much farther can you go in free space? :: About 41% :: 100% :: 3% :: 10% :: √2.
What is EIRP? :: Transmit power plus antenna gain minus cable loss :: Received power :: Noise power :: Efficiency of the dish :: Radiated power.
Why is the loss of the cable between radio and antenna so bad at 6 GHz? :: 1 dB in 10 m is lost before the antenna: use an outdoor unit :: It is not bad :: It makes the signal faster :: It adds gain :: Radio at the antenna.
""")
@c.t(2)
def fsl(r): d_, f = r.choice([1, 2, 5, 10, 15, 25, 40]), r.choice([.9, 1.8, 2.4, 5.8, 7, 11, 18]); return N(r"Find the free-space loss over ‹d_› km at ‹f› GHz.", fs(d_, f), [92.45 + 10 * math.log10(d_) + 10 * math.log10(f), 32.45 + 20 * math.log10(d_) + 20 * math.log10(f), fs(d_, f) + 20, fs(d_, f) - 6], "dB", r"\(92.45+20\log_{10}‹d_›+20\log_{10}‹f›\) dB. The answer is ‹ANS›.")
@c.t(2)
def lbg(r): Pt, G1, G2, d_, f, c_ = r.choice([17, 20, 23, 27, 30]), r.choice([23, 28, 32, 36]), r.choice([23, 28, 32, 36]), r.choice([5, 10, 15, 20, 30]), r.choice([5.8, 7, 11, 13]), r.choice([1, 2, 3, 4]); L_ = fs(d_, f); v = Pt + G1 + G2 - L_ - c_; return N(r"A link has ‹Pt› dBm, antennas with ‹G1› and ‹G2› dBi, ‹d_› km, ‹f› GHz, and ‹c_› dB of cable loss. Find the received level.", v, [Pt + G1 - L_ - c_, v + 2 * c_ + 4, Pt + G1 + G2 - L_ - c_ - 20, -L_ + G1], "dBm", r"\[L=92.45+20\log_{10}‹d_›+20\log_{10}‹f›=‹L_›\ \mathrm{dB}\] \(‹Pt›+‹G1›+‹G2›-‹L_›-‹c_›\) dBm. The answer is ‹ANS›.")
@c.t(2)
def dsh(r): D, f = r.choice([.3, .6, .9, 1.2, 1.8, 2.4]), r.choice([5.8, 7, 11, 13, 18, 23]); v = 17.8 + 20 * math.log10(D) + 20 * math.log10(f); return N(r"Find the gain of a ‹D› m dish at ‹f› GHz (55% efficiency).", v, [17.8 + 10 * math.log10(D) + 10 * math.log10(f), v + 6, v - 6, 20 * math.log10(D * f)], "dBi", r"\(17.8+20\log_{10}‹D›+20\log_{10}‹f›\) dBi. The answer is ‹ANS›.")
@c.t(2)
def frz(r): d_ = r.choice([4, 6, 10, 16, 20, 30, 40]); p = r.choice([.5, .5, .25]); a, b = d_ * p, d_ * (1 - p); f = r.choice([2.4, 5.8, 7, 11, 18]); v = 17.3 * math.sqrt(a * b / (f * d_)); k = r.random() < .5; return N(r"A ‹f› GHz link has ‹d_› km. ‹'Find the radius of the first Fresnel zone' if k else 'How much height above an obstacle is needed (60% of the first Fresnel zone, without the earth bulge),'› ‹a› km from one end‹'.' if k else '?'›", v if k else .6 * v, [v * .6 if k else v, 17.3 * math.sqrt(d_ / f) * .8, v * 2, 17.3 * a * b / (f * d_)], "m", r"\(‹'' if k else '0.6(17.3)' ›‹'17.3' if k else ''›\sqrt{\frac{‹a›(‹b›)}{‹f›(‹d_›)}}\) m. The answer is ‹ANS›.")
@c.t(2)
def ple(r): n_, L0, d0, d_ = r.choice([2.7, 3, 3.5, 4]), r.choice([(1, 40), (100, 80), (100, 74)]), 0, r.choice([200, 300, 500, 800, 1000, 2000]); d0, L0 = L0; v = L0 + 10 * n_ * math.log10(d_ / d0); return N(r"The path loss is ‹L0› dB at ‹d0› m, and the exponent is ‹n_›. Find the path loss at ‹d_› m.", v, [L0 + 20 * math.log10(d_ / d0), L0 + n_ * math.log10(d_ / d0), 10 * n_ * math.log10(d_ / d0), v + 10], "dB", r"\(‹L0›+10(‹n_›)\log_{10}\frac{‹d_›}{‹d0›}\) dB. The answer is ‹ANS›.")
@c.t(2)
def fitn(r): n_ = r.choice([2.2, 2.8, 3.2, 3.6, 4]); d1, d2 = r.choice([(100, 1000), (50, 500), (200, 800), (100, 400)]); P1 = r.choice([-55, -60, -65]); P2 = round(P1 - 10 * n_ * math.log10(d2 / d1), 1); return N(r"You measure −‹-P1› dBm at ‹d1› m and −‹-P2› dBm at ‹d2› m. Find the path loss exponent.", (P1 - P2) / (10 * math.log10(d2 / d1)), [2, (P1 - P2) / 10 if d2 / d1 != 10 else n_ * 1.5, (P1 - P2) / (20 * math.log10(d2 / d1)), n_ + 1], "", r"\(\frac{‹P1›-(‹P2›)}{10\log_{10}(‹d2›/‹d1›)}\). The answer is ‹ANS›.")
@c.t(2)
def hrz(r): a, b = r.choice([10, 16, 25, 36, 49, 64]), r.choice([4, 9, 16, 25, 36]); v = 4.12 * (math.sqrt(a) + math.sqrt(b)); return N(r"Two antennas are ‹a› m and ‹b› m high over flat land. Find the radio horizon.", v, [4.12 * math.sqrt(a + b), 3.57 * math.sqrt(a), v / 2, 4.12 * math.sqrt(a)], "km", r"\(4.12(\sqrt{‹a›}+\sqrt{‹b›})\) km. The answer is ‹ANS›.")
@c.t(2)
def mrg(r): S_, P = r.choice([-68, -72, -75, -80, -85]), r.choice([-35, -40, -45, -50, -55]); n_ = r.choice([20, 25, 30]); k = r.random() < .5; return N(r"The received level is −‹-P› dBm, and the sensitivity is −‹-S_› dBm. Find the fade margin.", P - S_, [P + S_, S_ - P, (P - S_) / 2], "dB", r"\(‹P›-(‹S_›)\) dB. The answer is ‹ANS›.") if k else N(r"The received level is −‹-P› dBm, and the sensitivity is −‹-S_› dBm. The design needs a fade margin of ‹n_› dB. How much reserve is left after that?", P - S_ - n_, [P - S_, P - S_ + n_, n_], "dB", r"\(‹P›-(‹S_›)-‹n_›\) dB. The answer is ‹ANS›.")
c.cases(2, "What is the most likely reason: {}?", {"Side lobe": "the level is 22 dB below the budget since the first day, and the dish was turned only a little", "Fresnel zone": "the link got worse slowly over five years, and trees stand in the middle", "Rain": "an 18 GHz link fails only in heavy storms", "Multipath": "a 6 GHz link over the sea has deep, short fades on calm, hot evenings", "Wrong polarization": "after a repair, one dish was mounted turned by 90°"}, "The reason is: {k}.")

c.module(3, "Digital modulation and coding design", "Modulation and coding", "Open notes on digital communication", r"""
Choose a modulation from SNR and bandwidth
Compute the bit error rate
Use coding gain and interleaving
Design OFDM and adaptive links
""", r"""
Energy per bit :: \frac{E_b}{N_0}=SNR\,\frac{B}{R_b}
BER of BPSK and QPSK :: P_b=Q\left(\sqrt{\frac{2E_b}{N_0}}\right)
BER of square M-QAM (Gray) :: P_b\approx\frac{4}{\log_2M}\left(1-\frac1{\sqrt M}\right)Q\left(\sqrt{\frac{3\log_2M}{M-1}\,\frac{E_b}{N_0}}\right)
Spectral efficiency :: \eta=\frac{r\log_2M}{1+\alpha}
Bit errors in a time :: n=R_b\,P_b\,t
Packet error rate :: PER=1-(1-P_b)^L
Coding gain :: G_c=\left(\frac{E_b}{N_0}\right)_{\text{no code}}-\left(\frac{E_b}{N_0}\right)_{\text{code}}
Errors that a block code repairs :: t=\left\lfloor\frac{d_{min}-1}{2}\right\rfloor
OFDM carrier spacing :: \Delta f=\frac{f_s}{N}=\frac1{T_u}
OFDM guard interval :: T_g>\tau_{max},\qquad \eta_g=\frac{T_u}{T_u+T_g}
Test time for a bit error rate :: t\approx\frac{3}{P_b\,R_b}
""", r"""
# 3.1 The choice
!qam | More points carry more bits, but are nearer together. | 520
| Modulation | Bits in a symbol | Eb/N0 for BER 10⁻⁶ | SNR for one symbol
| BPSK | 1 | 10.5 dB | 10.5 dB
| QPSK | 2 | 10.5 dB | 13.5 dB
| 16-QAM | 4 | 14.4 dB | 20.4 dB
| 64-QAM | 6 | 18.8 dB | 26.6 dB
| 256-QAM | 8 | 23.5 dB | 32.5 dB
Each step up costs about **6 dB** of SNR and gives 2 more bits.
@Spectral efficiency
@Energy per bit

# 3.2 Bit errors
@BER of BPSK and QPSK
@BER of square M-QAM (Gray)
where: Q(x) = area under the tail of the normal curve ; M = number of points
| x | Q(x)
| 2 | 0.0228
| 3 | 1.35 × 10⁻³
| 4 | 3.17 × 10⁻⁵
| 4.75 | 1.0 × 10⁻⁶
**Gray code:** neighbors differ in only one bit, so one wrong symbol is usually one wrong bit.
@Bit errors in a time
@Packet error rate
ex: BER 10⁻⁵, packet with 12,000 bits
$ PER&=1-(1-10^{-5})^{12000}=0.113
ans: 11% of the packets are lost. A BER of 10⁻⁵ is bad for data.
How long must you test? With no error in this time, the BER is better with 95% certainty:
@Test time for a bit error rate

# 3.3 Error correction
@Errors that a block code repairs
@Coding gain
| Code | Use
| Hamming | memory
| Reed-Solomon | bursts: CD, old DVB
| Convolutional (Viterbi) | old mobile, space
| **LDPC** | Wi-Fi, 5G data, DVB-S2
| **Polar** | 5G control
A good code gives 5 to 10 dB. **Interleaving** spreads a burst over many code words. **ARQ** asks for a repeat. **Hybrid ARQ** combines both.

# 3.4 OFDM
Many slow carriers side by side. A reflection hurts only some of them, and each one is easy to equalize.
@OFDM carrier spacing
@OFDM guard interval
where: T_u = useful symbol time ; \tau_{max} = longest delay of the reflections
Wi-Fi (802.11a): 20 MHz, 64 carriers, spacing 312.5 kHz, T_u = 3.2 µs, guard 0.8 µs.
The price: high peaks (**PAPR**), so the amplifier must work 6 to 10 dB below its limit. It also needs an exact frequency.

# 3.5 Adaptive links
When the rain comes, the radio goes from 256-QAM down to QPSK. The link gets slower, but it does not break (**ACM**). Give voice and control the first place then.

# 3.6 Measure
| Tool | Shows
| Constellation | noise (clouds), phase noise (arcs), compression (corners pulled in)
| Eye diagram | timing and reflections
| **EVM** | error of the points in percent
| BER tester | the truth

tip: Do it like this
- Choose the highest modulation that keeps the margin.
- Check Eb/N0 or SNR: which one does the table use?
- Look at the constellation before you change the code.

trap:
- dB values inside Q(·).
- BER measured with too few bits.
- A high modulation with a saturated amplifier.
""", r"""
You go from QPSK to 16-QAM with the same symbol rate. What do you get and what does it cost? :: Two times the bit rate for about 7 dB more SNR :: Four times the rate for free :: Half the rate for 3 dB less :: The same rate :: 4 bits in place of 2.
The constellation shows round clouds that touch each other. What is the reason? :: Noise: too little SNR :: Phase noise :: Compression :: A wrong clock color :: Gaussian.
The constellation shows points stretched into arcs. What is the reason? :: Phase noise of the oscillator :: Thermal noise :: Compression :: A long cable :: Rotation.
The four corner points of 16-QAM are pulled inward. What is the reason? :: The amplifier is saturated :: Too little power :: Rain :: Phase noise :: Reduce the drive (back-off).
Your radio has an SNR of 21 dB. Which modulation is right for BER 10⁻⁶ without coding? :: 16-QAM :: 64-QAM :: 256-QAM :: 1024-QAM :: Needs 20.4 dB.
Why is Gray coding used? :: A neighbor error gives only one wrong bit :: It saves power :: It makes the signal secret :: It widens the band :: Labels of the points.
A burst destroys 40 bits in a row, and the code repairs 2 errors in each word. What helps? :: Interleaving :: More power only :: Gray coding :: A longer cable :: Spread the burst.
A deep space probe has much bandwidth but very little power. Which choice is right? :: BPSK or QPSK with a strong code :: 1024-QAM without a code :: 64-QAM :: Analog AM :: Low Eb/N0.
A cable TV network has a very good SNR but limited bandwidth. Which choice is right? :: 256-QAM or higher :: BPSK :: FSK :: OOK :: Bits for each Hz.
What does OFDM solve? :: Reflections with different delays :: Thermal noise :: Low battery :: Wrong polarization :: Narrow carriers.
Reflections arrive up to 1.2 µs late. The guard interval is 0.8 µs. What happens? :: Symbols disturb each other: use a longer guard :: Nothing :: More rate :: Less noise :: T_g > τ.
What is the price of a longer guard interval? :: Less data rate :: More noise :: More bandwidth :: Lower frequency :: Time without data.
Why does an OFDM amplifier need back-off? :: The signal has high peaks :: The carriers are too slow :: The guard is empty :: The battery is small :: PAPR.
What does adaptive modulation do in heavy rain? :: It goes to a lower modulation, so that the link stays :: It turns off the link :: It raises the frequency :: It goes to 1024-QAM :: Slower, but alive.
Hybrid ARQ means :: error correction plus repeated sending :: two antennas :: two frequencies :: a code without parity :: Combine.
Which code is used for data in 5G and Wi-Fi 6? :: LDPC :: Hamming :: Parity bit :: Morse :: Near the Shannon limit.
A test of 10 s at 1 Mbit/s shows no error. Can you say that the BER is below 10⁻⁹? :: No, only 10⁷ bits were tested :: Yes :: Yes, with 99% :: Yes, if it was sunny :: At least 3 · 10⁹ bits.
What is the difference between Eb/N0 and SNR? :: Eb/N0 is for one bit and does not depend on the bandwidth :: They are the same :: SNR has no unit, Eb/N0 is in volts :: Eb/N0 is always larger :: SNR·B/R.
QPSK and BPSK have the same BER for the same Eb/N0. What is the advantage of QPSK? :: Two times the bits in the same bandwidth :: Less power :: A simpler receiver :: No phase :: I and Q.
A code with rate 1/2 is added, and the bit rate of the user stays. What happens to the bandwidth? :: It doubles :: It halves :: It stays :: It gets four times larger :: More coded bits.
Which value tells the quality of a transmitter in one number? :: EVM :: IP address :: TTL :: MTU :: Error vector magnitude.
Two Wi-Fi rates: 54 Mbit/s with 64-QAM and 6 Mbit/s with BPSK. Which one reaches farther? :: 6 Mbit/s :: 54 Mbit/s :: Both the same :: None :: Less SNR needed.
The SNR gets 1 dB better at the steep part of the BER curve. What happens to the BER? :: It falls by about a factor of 10 :: It falls by 1% :: It stays :: It doubles :: Waterfall region.
""")
QM = {4: "QPSK", 16: "16-QAM", 64: "64-QAM", 256: "256-QAM"}
def bqam(M, g): k = math.log2(M); return 4 / k * (1 - 1 / math.sqrt(M)) * Q(math.sqrt(3 * k / (M - 1) * g))
@c.t(3)
def ebn(r): s, B, R = r.choice([8, 10, 12, 15, 18, 20]), r.choice([1, 5, 10, 20, 28]), r.choice([2, 5, 10, 20, 40, 100]); v = s + db(B / R); assert abs(B / R - 1) > .2; return N(r"The SNR is ‹s› dB in ‹B› MHz. The bit rate is ‹R› Mbit/s. Find \(E_b/N_0\).", v, [s - db(B / R), s * B / R, s + 20 * math.log10(B / R), s], "dB", r"\(‹s›+10\log_{10}\frac{‹B›}{‹R›}\) dB. The answer is ‹ANS›.")
@c.t(3)
def ber1(r): g = r.choice([4, 5, 6, 7, 8, 9]); x = math.sqrt(2 * 10 ** (g / 10)); v = Q(x); return N(r"Find the bit error rate of QPSK at \(E_b/N_0\) = ‹g› dB. ‹'Q(' + sig(x, 4) + ') = '›\(‹sci(v)›\) and Q(‹sig(math.sqrt(10**(g/10)),4)›) = \(‹sci(Q(math.sqrt(10**(g/10))))›\).", v, [Q(math.sqrt(10 ** (g / 10))), v / 2, Q(math.sqrt(2 * g)), v * 10], "", r"\[\frac{E_b}{N_0}=10^{‹g/10›}=‹10**(g/10)›\] \[\sqrt{2(‹10**(g/10)›)}=‹x›\] The answer is ‹ANS›.")
@c.t(3)
def pick(r):
    T_ = {"QPSK": 13.5, "16-QAM": 20.4, "64-QAM": 26.6, "256-QAM": 32.5}; m = r.choice([0, 3, 5]); g = r.choice(list(T_)); s = round(T_[g] + m + r.uniform(.4, 5), 1); A = list(T_); return Mc(r"A link has an SNR of ‹s› dB. ‹'You need no margin.' if not m else f'Keep a margin of {m} dB.'› For BER 10⁻⁶, QPSK needs 13.5 dB, 16-QAM 20.4 dB, 64-QAM 26.6 dB and 256-QAM 32.5 dB. Which is the best modulation?", [g, *[x for x in A if x != g]], r"\(‹s›-‹m›=‹s-m›\) dB. ‹g› is the highest one that needs less than this.")
@c.t(3)
def speff(r): M_, q, a = r.choice([(2, "QPSK"), (4, "16-QAM"), (6, "64-QAM"), (8, "256-QAM")]), r.choice([.5, .75, .8, .9]), r.choice([.1, .2, .25, .35]); B = r.choice([7, 14, 28, 40, 56]); v = B * q * M_[0] / (1 + a); return N(r"A radio uses ‹M_[1]› with a code rate of ‹q› and a roll-off of ‹a› in a ‹B› MHz channel. Find its data rate.", v, [B * M_[0], B * q * M_[0], B * M_[0] / (1 + a), v / 2], "Mbit/s", r"\(‹B›\frac{‹q›(‹M_[0]›)}{1+‹a›}\) Mbit/s. The answer is ‹ANS›.")
@c.t(3)
def perq(r): p, L_ = r.choice([1e-3, 1e-4, 1e-5, 1e-6]), r.choice([400, 1000, 8000, 12000]); v = 1 - (1 - p) ** L_; assert v < .99 and v > 3e-4; e = int(round(math.log10(p))); return N(r"The bit error rate is \(10^{‹e›}\). A packet has ‹cm(L_)› bits. Find the packet error rate.", v * 100, [p * 100, (1 - v) * 100, v * 10, v * 50], r"\%", r"\(\left(1-(1-10^{‹e›})^{‹L_›}\right)\times100\). The answer is ‹ANS›.")
@c.t(3)
def errs(r): R, e, t = r.choice([2, 10, 34, 100, 155]), r.choice([5, 6, 7, 8]), r.choice([10, 60, 3600]); v = R * 1e6 * 10.0 ** -e * t; k = r.random() < .5; return N(r"A ‹R› Mbit/s link has a bit error rate of \(10^{-‹e›}\). How many wrong bits do you expect in ‹{10:'10 s',60:'one minute',3600:'one hour'}[t]›?", v, [v / 10, v * 8, v / t if t > 10 else v * 60, v * 2], "", r"\(‹R›\times10^6(10^{-‹e›})(‹t›)\). The answer is ‹ANS›.") if k else E_(r"A link has ‹R› Mbit/s. How long must a test run without an error to show a BER below \(10^{-‹e›}\) with 95% certainty?", 3 / (R * 1e6 * 10.0 ** -e), [1 / (R * 1e6 * 10.0 ** -e), 30 / (R * 1e6 * 10.0 ** -e), 3 / (R * 1e7 * 10.0 ** -e)], "s", r"\(\frac{3}{10^{-‹e›}(‹R›\times10^6)}\) s. The answer is ‹ANS›.")
@c.t(3)
def ofd(r): B, N_, g = r.choice([(20, 64), (40, 128), (20, 256), (30.72, 2048), (80, 1024)]), 0, r.choice([4, 8, 16]); B, N_ = B; df = B * 1e6 / N_; Tu = 1 / df; k = r.randint(0, 2); return [E_(r"An OFDM system has a sample rate of ‹B› MHz and ‹N_› carriers. Find the carrier spacing.", df, [df * 2, df / 4, B * 1e6 / (N_ / 8)], "Hz", r"\(\frac{‹B›\times10^6}{‹N_›}\) Hz. The answer is ‹ANS›.", 5), E_(r"An OFDM system has a sample rate of ‹B› MHz and ‹N_› carriers. The guard interval is 1/‹g› of the useful time. Which delay of reflections is allowed?", Tu / g, [Tu, Tu * (1 + 1 / g), Tu / g / 4], "s", r"\[T_u=\frac{‹N_›}{‹B›\times10^6}=‹Tu›\ \mathrm s\] \(\frac{‹Tu›}{‹g›}\) s. The answer is ‹ANS›."), N(r"An OFDM system has a guard interval of 1/‹g› of the useful time. How much of the time carries data?", 100 / (1 + 1 / g), [100 * (1 - 1 / g), 100 / g, 100 - 50 / g], r"\%", r"\(\frac{1}{1+\frac{1}{‹g›}}\times100\). The answer is ‹ANS›.", 5)][k]
@c.t(3)
def blk(r): d_ = r.choice([3, 4, 5, 6, 7, 8, 9]); n_, k_ = r.choice([(7, 4), (15, 11), (31, 26), (255, 239), (255, 223)]); q = r.random() < .5; return I(r"A block code has a minimum distance of ‹d_›. How many wrong bits can it repair in one word?", (d_ - 1) // 2, [d_ - 1, d_, d_ // 2 + 1, 0], "", r"\(\left\lfloor\frac{‹d_›-1}{2}\right\rfloor\). The answer is ‹ANS›.") if q else N(r"A code turns ‹k_› data bits into ‹n_› coded bits. The user rate is 10 Mbit/s. Find the coded rate.", 10 * n_ / k_, [10 * k_ / n_, 10 + (n_ - k_), 20, 10 * (n_ - k_) / k_], "Mbit/s", r"\(10\left(\frac{‹n_›}{‹k_›}\right)\) Mbit/s. The answer is ‹ANS›.")
c.cases(3, "What do you see or choose: {}?", {"Phase noise": "the constellation points are stretched along circles", "Compression": "the outer points of 64-QAM are pulled to the center", "Thermal noise": "round, equal clouds about each point", "Interference": "each point became a small ring", "Interleaving": "a short lightning noise destroys 30 bits in a row", "OFDM": "a city channel with many strong reflections"}, "The answer is: {k}.")

c.module(4, "Multiple access and cellular design", "Cells and access", "Open notes on cellular systems; 3GPP overviews", r"""
Compare FDMA, TDMA, CDMA and OFDMA
Plan a frequency reuse and compute C/I
Compute traffic, channels and the number of cells
Explain handover, MIMO and 5G ideas
""", r"""
Cluster size :: N=i^2+ij+j^2
Reuse distance :: \frac DR=\sqrt{3N}
Signal to interference (6 cells) :: \frac CI=\frac{(D/R)^n}{6}
With three sectors :: \frac CI\approx\frac{(D/R)^n}{2}
Channels in a cell :: k=\frac{B_{total}}{N\,B_{channel}}\times\text{time slots}
Area of a hexagon cell :: A=2.6R^2
Traffic of a user :: a=\lambda\,h
Erlang B :: B(n,A)=\frac{A^n/n!}{\sum_{k=0}^{n}A^k/k!}
Users in a cell :: M=\frac{A}{a}
Number of cells :: n=\max\left(\frac{\text{area}}{A_{cell}},\ \frac{\text{users}}{M}\right)
CDMA processing gain :: G_p=\frac{W}{R_b}
Doppler shift :: f_d=\frac{v}{\lambda}
""", r"""
# 4.1 Sharing the channel
| Method | Users are separated by | Example
| FDMA | frequency | first mobile systems, radio
| TDMA | time | GSM (8 slots)
| CDMA | code | 3G
| **OFDMA** | small blocks of time and frequency | 4G, 5G, Wi-Fi 6
| SDMA, MU-MIMO | direction (beams) | 5G
| CSMA | listen first | Wi-Fi
**FDD** uses two bands, **TDD** one band with changing direction.
@CDMA processing gain

# 4.2 Frequency reuse
!cluster | Cluster of 7 cells: the same letter uses the same channels. | 440
@Cluster size
where: i, j = steps on the hexagon grid ; N = 1, 3, 4, 7, 9 or 12
@Reuse distance
where: D = distance to the next cell with the same channels ; R = cell radius
@Signal to interference (6 cells)
where: n = path loss exponent
@With three sectors
@Channels in a cell
ex: N = 7, n = 4
$ \frac DR&=\sqrt{21}=4.58
$ \frac CI&=\frac{4.58^4}{6}=73.5=18.7\ \mathrm{dB}
ans: enough for analog FM (18 dB). GSM needs only 9 dB, so N = 4 or 3
4G and 5G use **N = 1**: all cells use all channels. The scheduler and coding fight the interference at the border.

# 4.3 Traffic
@Traffic of a user
where: \lambda = calls each second ; h = mean length of a call
@Erlang B
B is the probability that a call finds no free channel (**blocking**). Design value: 1 to 2%.
| Channels | Traffic at 2% blocking
| 7 | 2.9 Erl
| 15 | 9.0 Erl
| 30 | 21.9 Erl
| 60 | 49.6 Erl
Large groups work better: this is **trunking gain**.
@Users in a cell
For data, use the mean rate of a busy user and the mean spectral efficiency of the cell (about 1.5 to 3 bit/s/Hz for 4G).

# 4.4 How many cells?
@Area of a hexagon cell
@Number of cells
Two numbers: one for **coverage**, one for **capacity**. Take the larger. In the country, coverage decides. In the city, capacity decides.
More capacity: more spectrum, more sectors, smaller cells, better MIMO.

# 4.5 On the move
**Handover:** the phone reports the levels of the neighbors. A **hysteresis** of about 3 dB stops the "ping-pong". A missing neighbor in the list gives dropped calls.
@Doppler shift
**Near-far problem:** a near phone drowns a far one. Repair: **power control**.

# 4.6 4G and 5G in short
| Idea | What it brings
| MIMO with n × n antennas | up to n streams with a good, rich channel
| Massive MIMO, beams | energy to one user
| Millimeter waves (24 GHz and more) | very high rate, 100 to 200 m
| Small cells | capacity in halls and streets
| Slicing | own "network" for one service

tip: Do it like this
- Make both calculations: coverage and capacity.
- Use the traffic of the **busy hour**.
- Drive the route with a test phone before you open the network.

trap:
- Radius and area mixed: half the radius means four times the cells.
- Erlang B with the traffic of a whole day.
- An antenna tilted too high: it disturbs far cells.
""", r"""
A rural area has few users and is 2000 km² large. What decides the number of cells? :: Coverage :: Capacity :: The color of the phones :: Handover only :: Low frequency, high towers.
A stadium with 40,000 people has a strong signal, but nothing works. What do you add? :: Capacity: more sectors, small cells, spectrum :: More power :: A higher tower 5 km away :: A lower frequency only :: Shared airtime.
You halve the cell radius. How many cells do you need for the same area? :: Four times as many :: Two times as many :: Half as many :: Eight times as many :: Area ~ R².
A phone at the border changes between two cells every few seconds. What do you change? :: The handover hysteresis or timer :: The frequency of the crystal :: The SIM card :: The tower color :: Ping-pong.
Calls drop always at the same street corner, although both cells are strong. What do you check? :: The neighbor list :: The battery :: The billing :: The noise figure :: Missing handover relation.
What does a smaller cluster size N bring? :: More channels in each cell, but more interference :: Less interference and fewer channels :: Larger cells :: No change :: C/I falls.
Three sectors in place of one circle: what gets better? :: Less interference and more capacity :: More interference :: Fewer antennas :: Lower towers :: Only two cells disturb.
Which cluster sizes are possible? :: 3, 4, 7 :: 2, 5, 6 :: 1, 2, 3 :: 5, 8, 10 :: i² + ij + j².
Which reuse does 4G use? :: N = 1 :: N = 7 :: N = 12 :: N = 4 always :: All cells use the full band.
10 channels alone carry 5.1 Erl at 2%. Two groups of 10 are joined to 20 channels. What do they carry? :: More than 10.2 Erl, about 13.2 :: Exactly 10.2 Erl :: 5.1 Erl :: 20 Erl :: Trunking gain.
Which hour do you use for the traffic calculation? :: The busy hour :: The mean over 24 hours :: 3 in the morning :: Any hour :: Worst case.
A near phone drowns a far one at the base station. What is the repair? :: Power control :: More users :: A higher frequency :: A longer call :: Near-far problem.
What does OFDMA give to each user? :: Small blocks of carriers and time :: One fixed code :: The complete band for one hour :: An own tower :: Scheduler.
In which channel does MIMO with 4 streams work well? :: Many reflections and a good SNR :: Free space with one line of sight and low SNR :: Without any antenna :: In a cable :: Independent paths.
Why do millimeter waves need small cells? :: High path loss and no way through walls :: They are too slow :: They are not legal :: Their antennas are large :: 100 to 200 m.
What does an antenna downtilt do? :: It keeps the power inside the own cell :: It raises the frequency :: It makes the cell larger :: It saves the tower :: Less interference far away.
An operator has 20 MHz and two sites near each other. The speed at the border is low. Why? :: Both cells use the same band: interference :: The phones are too old :: The towers are too low :: No Erlang :: SINR.
What does GSM use to put 8 users on one carrier? :: Time slots :: Codes :: Beams :: Eight frequencies :: TDMA.
What is 0.02 Erl for a user? :: He uses a channel for 72 s in the busy hour :: He calls 2% of the people :: He needs 2 channels :: He waits 2% :: 0.02 · 3600.
What does "blocking 2%" mean? :: 2 of 100 calls find no free channel :: 2 of 100 calls are too loud :: 98% of the land has no signal :: The tower fails for 2% :: Erlang B.
Which duplex method needs only one band? :: TDD :: FDD :: Both :: None :: Time division.
At 300 km/h and 3.5 GHz, the receiver has trouble. What is the reason? :: Doppler shift and fast fading :: Rain :: Blocking :: Downtilt :: About 970 Hz.
A new cell is on air, but nobody uses it. What do you check first? :: Neighbor lists and the antenna direction :: The number of trees :: The price :: The color :: Parameters.
""")
@c.t(4)
def clus(r): i, j = r.choice([(1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1)]); n_ = i * i + i * j + j * j; k = r.randint(0, 1); R = r.choice([.5, 1, 2, 5, 10]); return I(r"A reuse pattern has i = ‹i› and j = ‹j›. Find the cluster size.", n_, [i + j, i * i + j * j, (i + j) ** 2, n_ + 1], "", r"\(‹i›^2+‹i›(‹j›)+‹j›^2\). The answer is ‹ANS›.") if k else N(r"A network has a cluster size of ‹n_› and a cell radius of ‹R› km. Find the distance to the next cell with the same channels.", R * math.sqrt(3 * n_), [R * 3 * n_, R * math.sqrt(n_), R * n_ if n_ != 3 else R * 4, R * math.sqrt(3 * n_) / 2], "km", r"\(‹R›\sqrt{3(‹n_›)}\) km. The answer is ‹ANS›.")
@c.t(4)
def cir(r): n_, e, s = r.choice([1, 3, 4, 7, 12]), r.choice([3, 3.5, 4]), r.choice([6, 6, 2]); q = math.sqrt(3 * n_); x = q ** e / s; return N(r"A cellular network has N = ‹n_›, a path loss exponent of ‹e› and ‹'6 interfering cells' if s == 6 else '3 sectors (2 interfering cells)'›. Find C/I.", db(x), [db(q ** e), db(x) - 3 if s == 6 else db(q ** e / 6), 20 * math.log10(x) if abs(db(x)) > 1 else 5, db(x) + 5], "dB", r"\[\frac DR=\sqrt{3(‹n_›)}=‹q›\] \[\frac CI=\frac{‹q›^{‹e›}}{‹s›}=‹x›\] \(10\log_{10}‹x›\) dB. The answer is ‹ANS›.")
@c.t(4)
def chn(r): B, b, s, n_ = r.choice([(12.4, 200, 8), (5, 200, 8), (10, 200, 8), (25, 200, 8), (7, 25, 1), (12, 25, 4)]), 0, 0, r.choice([3, 4, 7]); B, b, s = B; f = int(B * 1000 / b); v = f // n_ * s; return I(r"An operator has ‹B› MHz. One carrier needs ‹b› kHz and has ‹s› time ‹'slot' if s == 1 else 'slots'›. The cluster size is ‹n_›. How many voice channels has a cell, about (round the carriers down)?", v, [f * s, f // n_ if s > 1 else f, v // 2, v * n_ // 2], "", r"\(\frac{‹B›\times1000}{‹b›}=‹f›\) carriers. \(\lfloor‹f›/‹n_›\rfloor=‹f//n_›\) for each cell, times ‹s›. The answer is ‹ANS›.")
@c.t(4)
def erl(r): c_, m = r.choice([1, 2, 3]), r.choice([60, 90, 120, 180]); u = r.choice([200, 500, 1000, 2500]); a = c_ * m / 3600; k = r.random() < .5; return N(r"In the busy hour, each user makes ‹c_› ‹'call' if c_ == 1 else 'calls'› of ‹m› s. Find the traffic of ‹cm(u)› users.", u * a, [u * a * 60, u * c_ * m / 60 / 100, u * m / 3600 / c_ if c_ > 1 else u * a / 2, u * c_ / 60], "Erl", r"\(‹u›\left(\frac{‹c_›(‹m›)}{3600}\right)\) Erl. The answer is ‹ANS›.")
@c.t(4)
def erb(r): n_, A = r.choice([(2, 1), (3, 1), (3, 2), (4, 2), (4, 3), (5, 3), (2, .5), (5, 2)]); v = erlb(n_, A); s = "+".join(rf"\frac{{{A}^{k}}}{{{math.factorial(k)}}}" for k in range(n_ + 1)); return N(r"‹A› Erl of traffic are offered to ‹n_› channels. Find the blocking probability (Erlang B).", v * 100, [A / n_ * 100, erlb(n_ - 1, A) * 100, erlb(n_ + 1, A) * 100, (1 - v) * 100], r"\%", r"\(\frac{‹A›^{‹n_›}/‹n_›!}{‹s›}=‹v›\). The answer is ‹ANS›.")
@c.t(4)
def ncell(r):
    ar_, R, u, cap = r.choice([50, 100, 200, 400]), r.choice([1, 1.5, 2, 3]), r.choice([5000, 20000, 40000, 80000]), r.choice([800, 1000, 1500, 2000]); a = ar_ / (2.6 * R * R); b = u / cap; v = math.ceil(max(a, b)); assert abs(a / b - 1) > .15 and v > 3; return I(r"A town has ‹ar_› km² and ‹cm(u)› users. A cell has a radius of ‹R› km and can serve ‹cm(cap)› users. How many cells do you need?", v, [math.ceil(min(a, b)), math.ceil(a + b), math.ceil(ar_ / (3.14 * R)) if math.ceil(ar_ / (3.14 * R)) != v else v + 5, v * 2], "", r"Coverage: \(\frac{‹ar_›}{2.6(‹R›)^2}=‹a›\). Capacity: \(\frac{‹u›}{‹cap›}=‹b›\). Take the larger one, rounded up. The answer is ‹ANS›.")
@c.t(4)
def dop(r): v, f = r.choice([30, 60, 100, 120, 300, 350]), r.choice([.7, .9, 1.8, 2.6, 3.5, 28]); x = v / 3.6 * f * 1e9 / 3e8; return N(r"A phone moves at ‹v› km/h. The frequency is ‹f› GHz. Find the largest Doppler shift.", x, [x * 3.6, x / 3.6, x * 2, x / 2], "Hz", r"\[\lambda=\frac{3\times10^8}{‹f›\times10^9}=‹.3/f›\ \mathrm m\] \(\frac{‹v/3.6›}{‹.3/f›}\) Hz. The answer is ‹ANS›.")
@c.t(4)
def cap4(r): B, e, s, u = r.choice([10, 20, 40, 100]), r.choice([1.5, 2, 3, 5]), r.choice([1, 3]), r.choice([1, 2, 3, 5]); v = B * e * s; k = r.random() < .5; return N(r"A site has ‹s› ‹'sector' if s == 1 else 'sectors'› with ‹B› MHz each and a mean spectral efficiency of ‹e› bit/s/Hz. Find its capacity.", v, [B * e if s > 1 else B / e, B * s if e != 1 else 7, v / 8, v * 2], "Mbit/s", r"\(‹s›(‹B›)(‹e›)\) Mbit/s. The answer is ‹ANS›.") if k else I(r"A site has ‹s› ‹'sector' if s == 1 else 'sectors'› with ‹B› MHz each and a mean spectral efficiency of ‹e› bit/s/Hz. An active user needs ‹u› Mbit/s. How many active users can it serve?", int(v // u), [int(B * e // u) if s > 1 else int(v * u) + 3, int(v), int(v // u) * 2, int(v // (u * 2))], "", r"\(\frac{‹s›(‹B›)(‹e›)}{‹u›}\). The answer is ‹ANS›.")
c.cases(4, "What do you do first: {}?", {"Add capacity": "a shopping street has −65 dBm everywhere, but 1 Mbit/s for each user in the evening", "Add coverage": "a valley has −120 dBm", "Correct the neighbor list": "calls drop when cars leave the tunnel, and the next cell is strong", "Raise the hysteresis": "phones change the cell ten times in a minute", "Tilt the antenna down": "a cell disturbs another one 9 km away"}, "First step: {k}.")

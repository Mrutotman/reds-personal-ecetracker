from comm4_core import *

# ---------------------------------------------------------------- M5
c.module(5, "Power density, field strength and path loss", "Power & path loss", "Frenzel Ch. 14; Tomasi: Microwave Radio Communications", r"""
Find power density and field strength at a distance from an antenna
Explain EIRP and ERP, and change between dBi and dBd
Find received power with the Friis equation and effective area
Find path loss in free space, over plane earth and with a path-loss exponent
""", r"""
Power density, isotropic source :: \mathcal P=\frac{P_{rad}}{4\pi R^2}
Power density from an antenna with gain :: \mathcal P=\frac{P_{in}A_t}{4\pi R^2}=\frac{\mathrm{EIRP}}{4\pi R^2}
Impedance of free space :: Z_s=\sqrt{\frac{\mu_0}{\varepsilon_0}}=120\pi\approx377\ \Omega
Field strength and power density :: \mathcal P=\frac{E^2}{377},\qquad H=\frac{E}{377}
Field strength at a distance :: E=\frac{\sqrt{30\,P_{in}A_t}}{R}
Inverse-square law :: \frac{\mathcal P_2}{\mathcal P_1}=\left(\frac{R_1}{R_2}\right)^2,\qquad\text{loss}=20\log_{10}\frac{R_2}{R_1}\ \mathrm{dB}
EIRP and ERP :: \mathrm{EIRP}=P_{in}A_t,\qquad\mathrm{EIRP}=1.64\,\mathrm{ERP}\ (+2.15\ \mathrm{dB})
Effective area :: A_c=\frac{A_r\lambda^2}{4\pi},\qquad P_r=\mathcal P\,A_c
Friis equation :: P_r=\frac{P_tA_tA_r\lambda^2}{(4\pi R)^2}
Free-space path loss :: L_p=\left(\frac{4\pi R}{\lambda}\right)^2
Free-space path loss in decibels :: L_p(\mathrm{dB})=92.4+20\log_{10}f_{\mathrm{GHz}}+20\log_{10}D_{\mathrm{km}}
Free-space path loss, MHz and km :: L_p(\mathrm{dB})=32.4+20\log_{10}f_{\mathrm{MHz}}+20\log_{10}D_{\mathrm{km}}
Plane-earth received power :: P_r=P_tA_tA_r\left(\frac{h_th_r}{R^2}\right)^2
Path-loss exponent model :: L(R)=L(R_0)+10n\log_{10}\frac{R}{R_0}
Absorption :: \text{loss}=\gamma\,D\quad(\gamma\text{ in dB/km})
""", r"""
Radio waves lose strength mainly because they **spread**. Think of a light bulb: the farther you stand, the larger the ball over which the same light is spread.

# 5.1 Power density
An **isotropic radiator** sends equally in all directions. It does not exist, but it is the reference for all antennas.
@Power density, isotropic source
where: P_{rad} = radiated power (W) ; R = distance (m) ; \mathcal P = power density (W/m²)
!sphere | The same power spreads over a sphere that grows with distance. | 480
A real antenna sends more in some directions.
@Power density from an antenna with gain
where: P_{in} = power into the antenna ; A_t = power gain of the antenna, as a ratio
@Inverse-square law
Double the distance and the power density falls to a quarter: **6 dB**. The field strength falls to a half.
ex: power density
10 W go into an antenna with a gain of 5. Find the power density at 2 km.
$ \mathcal P&=\frac{10(5)}{4\pi(2000)^2}=‹50/(4*pi*4e6)›\ \mathrm{W/m^2}
ans: ‹sci(50/(4*pi*4e6)*1e6,3)› μW/m²

# 5.2 Field strength
@Impedance of free space
@Field strength and power density
where: E = rms electric field (V/m) ; H = rms magnetic field (A/m)
@Field strength at a distance
ex: field of a radio station
An AM station has P_inA_t = 50 kW. Find E at 10 km in free space.
$ E&=\frac{\sqrt{30(50\,000)}}{10\,000}=0.1225\ \mathrm{V/m}
ans: 122 mV/m

# 5.3 EIRP and ERP
**EIRP** compares with an isotropic source; **ERP** compares with a half-wave dipole, which has a gain of 1.64 (2.15 dBi).
@EIRP and ERP
So dBi = dBd + 2.15.

# 5.4 What the receiver gets
A receiving antenna catches the power that falls on its **effective** (capture) **area**.
@Effective area
Put the parts together and you have the **Friis equation**.
@Friis equation
ex: received power
P_t = 5 W, A_t = 10, A_r = 2, f = 300 MHz and R = 10 km.
$ \lambda&=1\ \mathrm m
$ P_r&=\frac{5(10)(2)(1)^2}{(4\pi\times10^4)^2}=‹100/(4*pi*1e4)**2›\ \mathrm W
ans: ‹sci(100/(4*pi*1e4)**2*1e9,3)› nW, or ‹sci(db(100/(4*pi*1e4)**2*1e3),4)› dBm

# 5.5 Path loss
@Free-space path loss
where: R = distance (m) ; \lambda = wavelength (m)
In free space nothing is really lost: the power is only spread. The loss rises with frequency because a high-frequency antenna of the same gain has a smaller area.
@Free-space path loss in decibels
@Free-space path loss, MHz and km
ex: a microwave link
f = 6 GHz and D = 50 km.
$ L_p&=92.4+20\log_{10}6+20\log_{10}50=92.4+15.56+33.98=141.9\ \mathrm{dB}
ans: 141.9 dB

# 5.6 Near the ground
Far from the antennas and near the ground, the direct and the reflected waves almost cancel. The power then falls with the **fourth** power of distance (12 dB each time it doubles), and no longer depends on the frequency.
@Plane-earth received power
In towns and buildings a measured **path-loss exponent** n is used.
@Path-loss exponent model
| Place | n
| Free space | 2
| Open country | 2.5 to 3
| City | 3 to 5
| Inside a building, in sight | 1.6 to 1.8
| Inside a building, through walls | 4 to 6
The air also absorbs waves: water vapour near 22 GHz and oxygen near 60 GHz.
@Absorption
where: D = length of the path (km) ; \gamma = absorption or rain loss per kilometre

tip: Key ideas
- Twice the distance: −6 dB in free space, −12 dB over plane earth.
- Twice the frequency: 6 dB more path loss.
- E = √(377𝒫).
- EIRP = ERP × 1.64.

trap:
- Putting a gain in dB into a formula that needs a ratio.
- Mixing GHz with the constant 32.4.
- Forgetting the 4π in the power density.
- Using 10 log for the ratio of distances. It is 20 log.
""", r"""
An antenna that radiates equally in all directions is called :: isotropic :: omnidirectional dipole :: parabolic :: directive :: It is only an ideal reference.
In free space, when the distance doubles, the power density becomes :: one fourth :: one half :: one eighth :: the same :: The inverse-square law.
When the distance doubles in free space, the electric field strength becomes :: one half :: one fourth :: twice :: the same :: E is proportional to 1/R.
The characteristic impedance of free space is about :: 377 Ω :: 50 Ω :: 73 Ω :: 300 Ω :: It is 120π.
EIRP compares an antenna with :: an isotropic radiator :: a half-wave dipole :: a parabolic dish :: a matched load :: ERP uses the dipole.
A gain of 6 dBd equals :: 8.15 dBi :: 3.85 dBi :: 6 dBi :: 12 dBi :: Add 2.15 dB.
Free-space path loss is caused by :: spreading of the wave :: absorption by air :: rain :: heating of the antenna :: The energy is only spread over a larger area.
If the frequency doubles, the free-space path loss :: rises by 6 dB :: falls by 6 dB :: rises by 3 dB :: does not change :: \(20\log_{10}2\).
Over plane earth at long distances, received power falls with the distance to the power of :: 4 :: 2 :: 1 :: 3 :: That is 12 dB for each doubling.
The area over which a receiving antenna collects power is its :: effective area :: physical length :: beamwidth :: footprint :: \(A_c=A_r\lambda^2/4\pi\).
Oxygen in the air absorbs radio waves strongly near :: 60 GHz :: 6 GHz :: 600 MHz :: 2.4 GHz :: Water vapour has its first peak near 22 GHz.
The path-loss exponent in a dense city, compared with free space, is :: higher :: lower :: the same :: zero :: Typical values are 3 to 5.
The unit of field strength is :: V/m :: W/m² :: dBm :: Ω :: Power density is in W/m².
""")

@c.t(5)
def pden(r):
    P, G, R = r.choice([1, 5, 10, 50, 100, 1000]), r.choice([1, 1.64, 5, 10, 100, 1000]), r.choice([.5, 1, 2, 5, 10, 20, 50]); v = P * G / (4 * math.pi * (R * 1e3) ** 2) * 1e6
    return N(r"‹P› W is fed to an antenna with a gain of \(‹G›\) (ratio). Find the power density at \(‹R›\) km.", v, [4 * v, v / 4, P / (4 * math.pi * (R * 1e3) ** 2) * 1e6 if G > 1 else v * 2, v * 3.1416], r"\mu W/m^2", r"\(\mathcal P=\frac{‹P›\times‹G›}{4\pi(‹R*1e3›)^2}=\)‹ANS›.")
@c.t(5)
def efld(r):
    k = r.random() < .5
    if k: P, G, R = r.choice([10, 100, 1000, 5000, 50000]), r.choice([1, 1.64, 3, 10]), r.choice([1, 5, 10, 20, 50]); v = math.sqrt(30 * P * G) / (R * 1e3) * 1e3; return N(r"‹P› W is fed to an antenna with a gain of \(‹G›\) (ratio). Find the field strength at ‹R› km.", v, [math.sqrt(P * G) / R, v / 2, v * 2, 30 * P * G / (R * 1e3) ** 2 * 1e3 if abs(30 * P * G / (R * 1e3) ** 2 * 1e3 - v) > .05 * v else v / 3], "mV/m", r"\(E=\frac{\sqrt{30(‹P›)(‹G›)}}{‹R*1e3›}=\)‹ANS›.")
    p = r.choice([.1, 1, 5, 20, 100, 500]); v = math.sqrt(377 * p * 1e-6) * 1e3; return N(r"The power density is \(‹p›\ \mathrm{\mu W/m^2}\). Find the electric field strength.", v, [377 * p * 1e-3 if abs(377 * p * 1e-3 - v) > .05 * v else v / 2, v / 2, v * 1.41, math.sqrt(p * 1e-6 / 377) * 1e3], "mV/m", r"\(E=\sqrt{377\mathcal P}=\sqrt{377(‹p›\times10^{-6})}=\)‹ANS›.")
@c.t(5)
def invs(r):
    a, b = r.choice([(1, 2), (1, 3), (2, 10), (5, 20), (10, 25), (10, 40), (3, 30), (20, 50)]); k = r.random() < .5; p = r.choice([8, 20, 50, 100, 400]); v = p * (a / b) ** 2 if k else 20 * math.log10(b / a)
    return N((r"The power density is ‹p› μW/m² at ‹a› km. Find it at ‹b› km." if k else r"By how many decibels does the signal fall in free space from ‹a› km to ‹b› km?"), v, [p * a / b, v / 2, p * (b / a) ** 2 if b / a < 6 else v * 3, v * 2] if k else [10 * math.log10(b / a), 40 * math.log10(b / a), b / a if abs(b / a - v) > .5 else v + 3, v + 6.02], r"\mu W/m^2" if k else "dB", r"\(‹p›\left(\frac{‹a›}{‹b›}\right)^2=\)‹ANS›." if k else r"\(20\log_{10}\frac{‹b›}{‹a›}=\)‹ANS›.")
@c.t(5)
def eirp(r):
    P, G = r.choice([1, 5, 10, 20, 50, 100, 250]), r.choice([3, 6, 9, 10, 12, 15, 20]); k = r.choice([0, 1, 2]); g = undb(G); v = [P * g, P * g / 1.64, db(P) + G][k]
    return N([r"A ‹P› W transmitter feeds an antenna with a gain of ‹G› dBi. Find the EIRP.", r"A ‹P› W transmitter feeds an antenna with a gain of ‹G› dBi. Find the ERP (referred to a dipole).", r"A ‹P› W transmitter feeds a ‹G› dBi antenna. Find the EIRP in dBW."][k], v, [[P * G if abs(G - g) > .5 else P * g * 2, P * g * 1.64, P * 10 ** (G / 20), P + G], [P * g, P * g * 1.64, P * G if abs(P * G - v) > .05 * v else v / 3, v / 2], [P + G if abs(P + G - v) > .5 else v + 5, v + 30, db(P) - G, v + 2.15]][k], ["W", "W", "dBW"][k], [r"\(‹G›\) dB is a ratio of \(‹g›\). \(\mathrm{EIRP}=‹P›(‹g›)=\)‹ANS›.", r"\(\mathrm{EIRP}=‹P›(‹g›)=‹P*g›\) W. \(\mathrm{ERP}=\frac{‹P*g›}{1.64}=\)‹ANS›.", r"\(10\log_{10}‹P›+‹G›=\)‹ANS›."][k])
@c.t(5)
def dbdi(r):
    G = r.choice([0, 3, 5, 6, 7.5, 10, 12, 15]); k = r.random() < .5; v = G + 2.15 if k else G + 2.15 - 2.15 if G else 0
    if not k and G == 0: G = 5; v = 5
    return N(r"An antenna has a gain of \(‹G if k else G+2.15›\) ‹'dBd' if k else 'dBi'›. Express it in ‹'dBi' if k else 'dBd'›.", v, [G - 2.15 if k else G + 4.3, G * 1.64 if k and G else G + 2.15 if not k else 1.64, G if k else G / 2, v + 3], "dBi" if k else "dBd", r"\(‹G›+2.15=\)‹ANS›." if k else r"\(‹G+2.15›-2.15=\)‹ANS›.")
@c.t(5)
def aeff(r):
    f, G = r.choice([100, 150, 300, 433, 900, 2400, 6000]), r.choice([1.64, 5, 10, 50, 100, 1000]); l = 300 / f; v = G * l * l / (4 * math.pi)
    return N(r"A receiving antenna has a gain of \(‹G›\) (ratio) at ‹f› MHz. Find its effective area.", v, [G * l * l, G * l / (4 * math.pi) if abs(l - 1) > .05 else v * 2, 4 * v, v / 2], "m^2", r"\(\lambda=‹l›\) m. \(A_c=\frac{‹G›(‹l›)^2}{4\pi}=\)‹ANS›.")
@c.t(5)
def frii(r):
    P, a, b, f, R = r.choice([1, 3, 5, 10, 50]), r.choice([1.64, 5, 10, 20]), r.choice([1.64, 2, 5, 10]), r.choice([150, 300, 450, 900, 1500]), r.choice([5, 10, 20, 30, 50]); l = 300 / f; v = P * a * b * l * l / (4 * math.pi * R * 1e3) ** 2 * 1e9; k = r.random() < .5; w = db(v * 1e-6)
    return N(r"\(P_t=‹P›\) W, \(A_t=‹a›\), \(A_r=‹b›\) (ratios), \(f=‹f›\) MHz and the distance is ‹R› km. Find the received power in free space.", v if k else w, [4 * v, v / l if abs(l - 1) > .05 else v * 2, v * 4 * math.pi, v / 2] if k else [w + 30, w - 30, w / 2, w + 11], "nW" if k else "dBm", r"\(\lambda=‹l›\) m. \(P_r=\frac{‹P›(‹a›)(‹b›)(‹l›)^2}{(4\pi\times‹R*1e3›)^2}=‹v*1e-9›\) W. The answer is ‹ANS›.")
@c.t(5)
def fspl(r):
    k = r.random() < .6
    if k: f, D = r.choice([2, 4, 6, 8, 11, 12, 14, 18, 23, 38]), r.choice([5, 10, 20, 40, 50, 80, 36000]); v = pathl(f, D); return N(r"Find the free-space path loss at ‹f› GHz over ‹D› km.", v, [v - 60, v - 20 * math.log10(f), v / 2, v + 6.02], "dB", r"\(L_p=92.4+20\log_{10}‹f›+20\log_{10}‹D›=\)‹ANS›.")
    f, D = r.choice([98, 150, 433, 900, 1800, 2400]), r.choice([.1, .5, 1, 5, 10, 30]); v = 32.4 + 20 * math.log10(f) + 20 * math.log10(D); return N(r"Find the free-space path loss at ‹f› MHz over \(‹D›\) km.", v, [v + 60, 32.4 + 10 * math.log10(f) + 10 * math.log10(D), v - 32.4, v + 6.02], "dB", r"\(L_p=32.4+20\log_{10}‹f›+20\log_{10}‹D›=\)‹ANS›.")
@c.t(5)
def plan(r):
    P, G, a, b, R = r.choice([10, 20, 50, 100]), r.choice([1, 4, 10, 20]), r.choice([20, 30, 50, 100]), r.choice([1.5, 2, 5, 10]), r.choice([5, 10, 15, 20]); v = P * G * (a * b / (R * 1e3) ** 2) ** 2 * 1e12
    return N(r"\(P_t=‹P›\) W, the product of the antenna gains is \(‹G›\), and the antennas are ‹a› m and \(‹b›\) m high. Find the received power at ‹R› km over plane earth.", v, [math.sqrt(v) if abs(math.sqrt(v) - v) > .05 * v else 3 * v, 4 * v, v / 16, v / 2], "pW", r"\(P_r=‹P›(‹G›)\left[\frac{‹a›(‹b›)}{(‹R*1e3›)^2}\right]^2=\)‹ANS›.")
@c.t(5)
def plex(r):
    L0, n, R = r.choice([32, 40, 60, 80, 100]), r.choice([2, 2.7, 3, 3.5, 4, 5]), r.choice([10, 20, 50, 100]); v = L0 + 10 * n * math.log10(R)
    return N(r"The path loss is ‹L0› dB at the reference distance, and the path-loss exponent is \(‹n›\). Find the loss at ‹R› times that distance.", v, [L0 + 20 * n * math.log10(R), L0 + 20 * math.log10(R) if n != 2 else L0 + 10 * math.log10(R), 10 * n * math.log10(R), L0 * n if abs(L0 * n - v) > 5 else L0 + 5], "dB", r"\(L=‹L0›+10(‹n›)\log_{10}‹R›=\)‹ANS›.")
@c.t(5)
def rain(r):
    g, D, L0 = r.choice([.05, .2, .8, 1.5, 3, 5]), r.choice([2, 5, 8, 10, 20]), r.choice([120, 130, 140, 146]); v = L0 + g * D
    return N(r"A path has a free-space loss of ‹L0› dB, and rain adds \(‹g›\) dB/km over ‹D› km of it. Find the total loss.", v, [L0 - g * D if g * D > 3 else L0 + 20, L0 * 1.25, g * D, v + 30], "dB", r"\(‹L0›+‹g›(‹D›)=\)‹ANS›.")

# ---------------------------------------------------------------- M6
RE, RS = 6378, 42164
def look(lat, dl):
    g = math.acos(math.cos(rad(lat)) * math.cos(rad(dl))); el = math.degrees(math.atan((math.cos(g) - RE / RS) / math.sin(g))); az = math.degrees(math.atan(math.tan(rad(dl)) / math.sin(rad(lat)))); d = RS * math.sqrt(1 + (RE / RS) ** 2 - 2 * RE / RS * math.cos(g)); return el, az, d
c.module(6, "Microwave and satellite link budgets", "Link budgets", "Tomasi: Microwave Radio Communications and System Gain; Satellite Communications", r"""
Find noise power, C/N and noise figure
Work out system gain and fade margin for a terrestrial microwave link
Describe satellite orbits, delay and look angles
Work out EIRP, G/T, C/N₀ and E_b/N₀ for a satellite link
""", r"""
Received carrier power :: P_r=P_t+A_t+A_r-L_p-L_f-L_b\quad(\mathrm{dB})
System gain :: G_s=P_t-C_{min}\ge F_m+L_p+L_f+L_b-A_t-A_r
Fade margin (Barnett-Vigants) :: F_m=30\log_{10}D+10\log_{10}(6ABf)-10\log_{10}(1-R)-70
Thermal noise power :: N=KTB,\qquad N(\mathrm{dBm})=-174+10\log_{10}B
Receiver threshold :: C_{min}=\frac CN+N
Noise figure and equivalent temperature :: \mathrm{NF}=10\log_{10}F,\qquad T_e=T(F-1)
Orbital period :: \alpha=AP^{2/3},\qquad A=42\,241
Orbital velocity :: v=\sqrt{\frac{4\times10^{11}}{d+h}}\quad(\mathrm{m/s},\ d+h\ \mathrm{km})
Round-trip delay :: t=\frac{2d}{c}
Elevation angle :: \tan El=\frac{\cos\gamma-0.1513}{\sin\gamma},\qquad\cos\gamma=\cos L\cos\Delta L
Azimuth angle :: Az=180^\circ\pm\tan^{-1}\frac{\tan\Delta L}{\sin L}
Energy per bit :: E_b=\frac{P_t}{f_b}
EIRP of an earth station :: \mathrm{EIRP}=P_t-L_{bo}-L_{bf}+A_t
Noise density :: N_0=\frac NB=KT_e
Gain-to-temperature ratio :: \frac{G}{T_e}=A_r-10\log_{10}T_e\quad(\mathrm{dB/K})
Carrier-to-noise density ratio :: \frac{C}{N_0}=\mathrm{EIRP}-L_p-L_u+\frac{G}{T_e}+228.6
Energy-to-noise ratio :: \frac{E_b}{N_0}=\frac{C}{N_0}-10\log_{10}f_b=\frac CN+10\log_{10}\frac{B}{f_b}
Overall ratio :: \frac{1}{(C/N_0)_o}=\frac{1}{(C/N_0)_u}+\frac{1}{(C/N_0)_d}
""", r"""
A **link budget** is bookkeeping in decibels: start with the transmitter power, add every gain, subtract every loss, and compare what is left with the noise.

# 6.1 A terrestrial microwave link
Relay stations stand 40 to 50 km apart, in line of sight.
!link | Gains and losses of a microwave link. | 640
@Received carrier power
where: L_p = free-space path loss ; L_f = feeder loss ; L_b = branching loss ; A_t,\ A_r = antenna gains (dB)
@System gain
where: C_{min} = the least carrier power the receiver needs (dBm) ; F_m = fade margin
**Fade margin** is spare power for the bad moments.
@Fade margin (Barnett-Vigants)
where: D = path length (km) ; f = frequency (GHz) ; R = reliability as a decimal ; A = roughness (4 over water, 1 average, 0.25 mountains) ; B = climate (1 worst month, 0.5 hot humid, 0.25 average, 0.125 dry)
ex: fade margin
D = 40 km, f = 1.8 GHz, smooth terrain (A = 4), humid climate (B = 0.5) and R = 0.9999.
$ F_m&=30\log_{10}40+10\log_{10}[6(4)(0.5)(1.8)]-10\log_{10}(0.0001)-70
$ &=48.06+13.34+40-70=31.4\ \mathrm{dB}
ans: 31.4 dB

# 6.2 Noise and threshold
@Thermal noise power
where: K = 1.38×10⁻²³ J/K ; T = temperature (K), 290 K at room temperature ; B = bandwidth (Hz)
@Receiver threshold
@Noise figure and equivalent temperature
ex: threshold
B = 10 MHz and C/N = 24 dB.
$ N&=-174+10\log_{10}(10^7)=-104\ \mathrm{dBm}
$ C_{min}&=24-104=-80\ \mathrm{dBm}
ans: −80 dBm. With a transmitter of +32 dBm the system gain is 112 dB.

# 6.3 Orbits
**Kepler**: (1) orbits are ellipses with the earth at a focus; (2) equal areas in equal times, so a satellite is fastest at **perigee** (nearest) and slowest at **apogee** (farthest); (3) the square of the period goes with the cube of the mean distance.
@Orbital period
where: \alpha = semimajor axis (km), from the **centre** of the earth ; P = period in days
| Orbit | Height | Period | Use
| LEO | 160 to 2000 km | about 1.5 to 2 h | Iridium, Starlink, imaging
| MEO | 2000 to 35 000 km | 2 to 12 h | GPS (20 200 km)
| GEO | 35 786 km | 24 h (23 h 56 min) | TV, weather
A **geosynchronous** satellite above the equator stays over one place. Three of them cover nearly all the earth except the poles.
@Orbital velocity
@Round-trip delay
ex: delay
A geostationary satellite is 35 786 km straight up.
$ t&=\frac{2(35\,786\times10^3)}{3\times10^8}=0.2386\ \mathrm s
ans: about 240 ms up and down, and about 0.5 s for a question and its answer

# 6.4 Look angles
**Elevation** is measured up from the horizon; at least 5° is needed. **Azimuth** is measured clockwise from north.
!look | Elevation angle to a satellite. | 420
@Elevation angle
@Azimuth angle
where: L = latitude of the earth station ; \Delta L = difference in longitude ; 0.1513 = 6378/42 164
In the Northern Hemisphere take + when the satellite is to the west of the station and − when it is to the east.
ex: Manila
Manila (14.6° N, 121° E) looks at a satellite at 134° E. ΔL = 13°.
$ \cos\gamma&=\cos14.6^\circ\cos13^\circ=0.9429,\qquad\gamma=19.46^\circ
$ El&=\tan^{-1}\frac{0.9429-0.1513}{0.3331}=67.2^\circ
$ Az&=180^\circ-\tan^{-1}\frac{0.2309}{0.2521}=137.5^\circ
ans: elevation 67.2°, azimuth 137.5° (southeast)

# 6.5 The satellite link
The uplink uses the higher frequency (6/4 GHz C band, 14/12 GHz Ku band), because the earth station can make more power easily. The **transponder** receives, shifts the frequency and sends back.
@EIRP of an earth station
where: P_t = saturated power of the amplifier (dBW) ; L_{bo} = back-off loss ; L_{bf} = branching and feeder loss
@Energy per bit
@Noise density
@Gain-to-temperature ratio
@Carrier-to-noise density ratio
where: L_u = extra losses of the atmosphere ; 228.6 = −10 log K
@Energy-to-noise ratio
@Overall ratio
The overall value is always a little worse than the worse of the two links.
ex: a downlink
EIRP = 50 dBW, L_p = 205.5 dB, L_u = 0.5 dB, G/T = 20 dB/K and f_b = 30 Mbps.
$ \frac{C}{N_0}&=50-205.5-0.5+20+228.6=92.6\ \mathrm{dBHz}
$ \frac{E_b}{N_0}&=92.6-10\log_{10}(30\times10^6)=17.83\ \mathrm{dB}
ans: 92.6 dBHz and 17.8 dB

tip: Key ideas
- Everything in dB: add gains, subtract losses.
- N = −174 dBm + 10 log B.
- GEO: 35 786 km, 24 h, 240 ms.
- C/N₀ − 10 log f_b = E_b/N₀.

trap:
- Adding the two C/N₀ values in dB. Change to ratios first.
- Mixing dBm and dBW (30 dB apart).
- Using the height in place of the distance from the centre of the earth in Kepler's law.
- Subtracting a negative path loss twice.
""", r"""
Extra power kept in reserve for bad propagation moments is the :: fade margin :: back-off loss :: branching loss :: noise figure :: Rain and multipath can take 30 dB or more.
System gain is the difference between :: transmitter power and minimum receiver power :: the two antenna gains :: signal and noise :: uplink and downlink :: It must cover all net losses.
The thermal noise power in 1 Hz at room temperature is about :: −174 dBm :: −90 dBm :: −204 dBm :: 0 dBm :: \(KT\) at 290 K.
The point of an orbit nearest to the earth is the :: perigee :: apogee :: ascending node :: zenith :: The satellite moves fastest there.
How high is a geostationary satellite above the equator? :: About 35 786 km :: About 42 164 km :: About 20 200 km :: About 800 km :: 42 164 km is its distance from the centre of the earth.
A geosynchronous satellite has a period of about :: 24 h :: 12 h :: 90 min :: 7 days :: So it seems to stand still.
The vertical angle between the horizon and the direction of a satellite is the :: elevation angle :: azimuth :: declination :: beamwidth :: 5° is the usual minimum.
Why is the uplink frequency usually higher than the downlink? :: The earth station can supply the extra power for the higher path loss :: Satellites cannot receive low frequencies :: It gives less path loss :: To avoid the ionosphere :: Power is scarce on a satellite.
The unit in a satellite that receives, shifts frequency and retransmits is the :: transponder :: transmultiplexer :: modem :: diplexer :: It keeps uplink and downlink apart.
Operating an amplifier below saturation to stay linear costs :: back-off loss :: path loss :: fade margin :: noise temperature :: It lowers intermodulation.
A figure of merit for a receiving earth station is :: G/T :: EIRP :: C/N :: SWR :: Antenna gain over noise temperature.
Kepler's second law says that a satellite :: sweeps equal areas in equal times :: has a constant speed :: moves in a circle :: has a period that depends on its mass :: So its speed changes in an ellipse.
GPS satellites are in :: medium earth orbit :: low earth orbit :: geostationary orbit :: a polar orbit at 800 km :: About 20 200 km high, with a 12 h period.
How many geostationary satellites can cover most of the earth? :: 3 :: 1 :: 24 :: 66 :: They are placed 120° apart; the poles are not covered.
""")

@c.t(6)
def rxp(r):
    P, G, H, f, D, l = r.choice([20, 27, 30, 33, 40]), r.choice([28, 34, 38, 43]), r.choice([28, 34, 38, 43]), r.choice([2, 4, 6, 8, 11]), r.choice([20, 30, 40, 50]), r.choice([4, 6, 8.5, 10, 12]); L_ = pathl(f, D); v = P + G + H - L_ - l
    return N(r"A ‹f› GHz link is ‹D› km long. \(P_t=‹P›\) dBm, the antenna gains are ‹G› and ‹H› dB, and feeder and branching losses total \(‹l›\) dB. Find the received power.", v, [v + 2 * l, P + G - L_ - l, v - 30, v + 30], "dBm", r"\(L_p=92.4+20\log_{10}‹f›+20\log_{10}‹D›=‹L_›\) dB. \(P_r=‹P›+‹G›+‹H›-‹L_›-‹l›=\)‹ANS›.")
@c.t(6)
def fmar(r):
    D, f, A, B, R = r.choice([30, 40, 50, 60]), r.choice([1.8, 4, 6, 7.5, 8]), r.choice([(4, "over water"), (1, "average terrain"), (.25, "mountains")]), r.choice([.5, .25, .125]), r.choice([.999, .9999, .99999]); a = A[0]; v = 30 * math.log10(D) + 10 * math.log10(6 * a * B * f) - 10 * math.log10(1 - R) - 70
    if v < 5: return fmar(r)
    return N(r"Find the fade margin for \(D=‹D›\) km, \(f=‹f›\) GHz, \(A=‹a›\) (‹A[1]›), \(B=‹B›\) and a reliability of ‹str(R*100)[:7].rstrip('0').rstrip('.')›%.", v, [v + 70, v - 10, v + 10, 20 * math.log10(D) + 10 * math.log10(6 * a * B * f) - 10 * math.log10(1 - R) - 70], "dB", r"\(30\log_{10}‹D›=‹30*math.log10(D)›\). \(10\log_{10}[6(‹a›)(‹B›)(‹f›)]=‹10*math.log10(6*a*B*f)›\). \(-10\log_{10}(1-R)=‹-10*math.log10(1-R)›\). \(F_m=‹30*math.log10(D)›+(‹10*math.log10(6*a*B*f)›)+‹-10*math.log10(1-R)›-70=\)‹ANS›.")
@c.t(6)
def nois(r):
    B, u, f = r.choice([(200, "kHz", 1e3), (1.25, "MHz", 1e6), (6, "MHz", 1e6), (10, "MHz", 1e6), (20, "MHz", 1e6), (36, "MHz", 1e6), (40, "MHz", 1e6)]); n = -174 + db(B * f); k = r.random() < .5; c0 = r.choice([10, 15, 20, 24, 30]); v = n if k else n + c0
    return N(r"A receiver has a noise bandwidth of \(‹B›\) ‹u›. Find ‹'its thermal noise power' if k else 'the carrier power it needs for C/N = '+str(c0)+' dB'› (room temperature).", v, [v + 30, -174 + 20 * math.log10(B * f) if k else n - c0, v - 30, -174 + (c0 if not k else 30)], "dBm", r"\(N=-174+10\log_{10}(‹B*f›)=‹n›\) dBm. " + ("The answer is ‹ANS›." if k else r"\(C_{min}=‹c0›+(‹n›)=\)‹ANS›."))
@c.t(6)
def nfte(r):
    k = r.random() < .5
    if k: nf = r.choice([.8, 1, 1.5, 2, 3, 4, 6, 6.5]); F = undb(nf); v = 290 * (F - 1); return N(r"A receiver has a noise figure of \(‹nf›\) dB. Find its equivalent noise temperature (\(T=290\) K).", v, [290 * F, 290 * nf if abs(290 * nf - v) > .05 * v else v * 2, v / 2, 290 * (nf - 1) if nf > 1.2 and abs(290 * (nf - 1) - v) > .05 * v else v * 1.5], "K", r"\(F=10^{‹nf/10›}=‹F›\). \(T_e=290(‹F›-1)=\)‹ANS›.")
    T = r.choice([20, 35, 60, 75, 100, 150, 290, 580]); F = 1 + T / 290; v = db(F); return N(r"A low-noise amplifier has an equivalent noise temperature of ‹T› K. Find its noise figure.", v, [F, db(T / 290) if T > 320 else 2 * v, v / 2, v + 1], "dB", r"\(F=1+\frac{‹T›}{290}=‹F›\). \(\mathrm{NF}=10\log_{10}‹F›=\)‹ANS›.")
@c.t(6)
def kep(r):
    P = r.choice([(1.6, "h"), (2, "h"), (6, "h"), (12, "h"), (18, "h")]); d = P[0] / 24; a = 42241 * d ** (2 / 3); k = r.random() < .5; v = a if k else a - 6378
    return N(r"A satellite goes around the earth in \(‹P[0]›\) hours. Find its ‹'mean distance from the centre of the earth' if k else 'height above the earth (radius 6378 km)'›.", v, [a - 6378 if k else a, 42241 * d ** 1.5 if abs(42241 * d ** 1.5 - v) > .05 * v else v * 2, v * 1.4, v / 2], "km", r"\(P=‹d›\) day. \(\alpha=42\,241(‹d›)^{2/3}=‹a›\) km. " + ("The answer is ‹ANS›." if k else r"\(h=‹a›-6378=\)‹ANS›."))
@c.t(6)
def orbv(r):
    h = r.choice([200, 400, 550, 780, 1500, 8000, 20200, 35786]); s = 6378 + h; v = math.sqrt(4e11 / s) / 1e3
    return N(r"Find the speed of a satellite in a circular orbit ‹str(h)› km high (earth radius 6378 km).", v, [math.sqrt(4e11 / h) / 1e3, v / 2, v * 1.41, v * .8], "km/s", r"\(v=\sqrt{\frac{4\times10^{11}}{6378+‹str(h)›}}=\)‹ANS›.")
@c.t(6)
def sdel(r):
    d = r.choice([550, 780, 1400, 20200, 35786, 38000, 40000, 41679]); k = r.random() < .5; v = 2 * d / 300 if k else d / 300
    return N(r"A satellite is ‹str(d)› km from an earth station. Find the ‹'time for a signal to go up and back down' if k else 'one-way delay'›.", v, [v / 2 if k else 2 * v, 4 * d / 300, v * 1.5, v / 3], "ms", r"\(t=\frac{‹2 if k else 1›(‹str(d)›\times10^3)}{3\times10^8}=\)‹ANS›.")
@c.t(6)
def lookq(r):
    n, lat, lon = r.choice([("Manila", 14.6, 121), ("Baguio", 16.4, 120.6), ("Tokyo", 35.7, 139.7), ("Hanoi", 21, 105.8), ("Laoag", 18.2, 120.6), ("Taipei", 25, 121.5)]); s = r.choice([98, 105.5, 110, 134, 144, 150, 156]); dl = abs(s - lon)
    if dl < 4: return lookq(r)
    el, az, d = look(lat, dl); k = r.random() < .6; A = 180 + az if s < lon else 180 - az; v = el if k else A; g = math.degrees(math.acos(math.cos(rad(lat)) * math.cos(rad(dl))))
    return N(r"‹n› is at \(‹lat›^\circ\) N, \(‹lon›^\circ\) E. Find the ‹'elevation' if k else 'azimuth'› angle to a geostationary satellite at \(‹s›^\circ\) E.", v, [90 - el if abs(90 - 2 * el) > 4 else el + 12, g if abs(g - el) > 3 else el - 9, 90 - g, el * .6] if k else [360 - A, az, 180 - dl if s > lon else 180 + dl, A + 90 if A < 270 else A - 90], r"^\circ", r"\(\Delta L=‹dl›^\circ\). " + (r"\(\cos\gamma=\cos‹lat›^\circ\cos‹dl›^\circ\), so \(\gamma=‹g›^\circ\). \(\tan El=\frac{\cos\gamma-0.1513}{\sin\gamma}\), and \(El=\)‹ANS›." if k else r"\(\tan^{-1}\frac{\tan‹dl›^\circ}{\sin‹lat›^\circ}=‹az›^\circ\). The satellite is to the ‹'west' if s<lon else 'east'›, so \(Az=180^\circ‹'+' if s<lon else '-'›‹az›^\circ=\)‹ANS›."))
@c.t(6)
def seir(r):
    P, bo, bf, G = r.choice([100, 200, 500, 1000, 2000, 10000]), r.choice([1, 2, 3, 6]), r.choice([.5, 1, 3, 4]), r.choice([40, 45, 55, 60, 64]); p = db(P); v = p - bo - bf + G
    return N(r"An earth station has a ‹P› W saturated output, ‹bo› dB back-off, \(‹bf›\) dB of branching and feeder loss, and a ‹G› dB antenna. Find its EIRP.", v, [v + 30, p + bo + bf + G, p + G if bo + bf > 2.5 else v + 5, v - G], "dBW", r"\(P_t=10\log_{10}‹P›=‹p›\) dBW. \(\mathrm{EIRP}=‹p›-‹bo›-‹bf›+‹G›=\)‹ANS›.")
@c.t(6)
def ebj(r):
    P, R = r.choice([10, 100, 500, 1000, 2000]), r.choice([1, 10, 50, 60, 90, 120]); v = P / R; k = r.random() < .6
    return N(r"A transmitter puts out ‹P› W at ‹R› Mbps. Find the energy of one bit.", v, [v * 8, v / 2, P * R / 1e3 if abs(P * R / 1e3 - v) > .05 * v else v * 3, v * 1.5], r"\mu J", r"\(E_b=\frac{P_t}{f_b}=\frac{‹P›}{‹R›\times10^6}=\)‹ANS›.")
@c.t(6)
def gtq(r):
    G, T = r.choice([35, 45, 50, 55, 60]), r.choice([80, 100, 120, 160, 250, 400, 800]); v = G - db(T)
    return N(r"A receiving station has an antenna gain of ‹G› dB and an equivalent noise temperature of ‹T› K. Find G/T.", v, [G + db(T), G - 20 * math.log10(T), G / T * 100, v / 2], "dB/K", r"\(10\log_{10}‹T›=‹db(T)›\) dBK. \(\frac GT=‹G›-‹db(T)›=\)‹ANS›.")
@c.t(6)
def cno(r):
    E, L_, u, g, R = r.choice([44, 48, 50, 54, 80, 84]), r.choice([196, 205.5, 206, 207]), r.choice([.4, .5, .6, 2]), r.choice([-5, 5, 20, 30, 37.7]), r.choice([1, 10, 30, 60, 120]); x = E - L_ - u + g + 228.6; k = r.random() < .5; v = x if k else x - db(R * 1e6)
    if v < 2: return cno(r)
    return N(r"\(\mathrm{EIRP}=‹E›\) dBW, \(L_p=‹L_›\) dB, \(L_u=‹u›\) dB and \(G/T_e=‹g›\) dB/K‹'' if k else '. The bit rate is '+str(R)+' Mbps'›. Find ‹'\\(C/N_0\\)' if k else '\\(E_b/N_0\\)'›.", v, [v - 30, v + 2 * L_ - 2 * E if False else v + 10, v - 2 * g if abs(g) > 4 else v + 20, v + 30], "dBHz" if k else "dB", r"\(\frac{C}{N_0}=‹E›-‹L_›-‹u›+(‹g›)+228.6=‹x›\) dBHz. " + ("The answer is ‹ANS›." if k else r"\(\frac{E_b}{N_0}=‹x›-10\log_{10}(‹R*1e6›)=\)‹ANS›."))
@c.t(6)
def cnov(r):
    a, b = r.choice([(100, 90), (96, 96), (100, 94), (98, 88), (92, 90), (105, 95), (90, 87)]); x, y = undb(a), undb(b); v = db(1 / (1 / x + 1 / y))
    return N(r"The uplink has \(C/N_0=‹a›\) dBHz and the downlink ‹b› dBHz. Find the overall value.", v, [a + b, (a + b) / 2 if a != b else a, abs(a - b) + 1, b + 3.2], "dBHz", r"Change to ratios: \(‹x›\) and \(‹y›\). \(\frac{1}{1/‹x›+1/‹y›}=‹1/(1/x+1/y)›\). In decibels this is ‹ANS›.")
@c.t(6)
def ebcn(r):
    cn, B, R = r.choice([8.8, 12, 14, 18.5, 20]), *r.choice([(20, 20), (40, 20), (30, 90), (30, 60), (60, 90), (15, 60)]); x = db(B / R); v = cn + x
    return N(r"A digital receiver has \(C/N=‹cn›\) dB in a bandwidth of ‹B› MHz at ‹R› Mbps. Find \(E_b/N_0\).", v, [cn - x if abs(x) > .5 else cn + 3, cn + 2 * x if abs(x) > .5 else cn - 3, cn + B / R + 2 if abs(B / R + 2 - x) > .6 else cn + 6, v / 2], "dB", r"\(\frac{E_b}{N_0}=\frac CN+10\log_{10}\frac{B}{f_b}=‹cn›+(‹x›)=\)‹ANS›.")

# ---------------------------------------------------------------- M7
c.module(7, "Antenna fundamentals: gain, directivity and beamwidth", "Antenna basics", "Frenzel Ch. 14; Tomasi: Microwave Radio Communications", r"""
Explain how an antenna radiates, and the near and far fields
Find radiation resistance and efficiency
Relate directivity, gain, EIRP and effective area
Read beamwidth, front-to-back ratio and polarization from a pattern
""", r"""
Radiation resistance :: R_{rad}=\frac{P_{rad}}{I^2}
Antenna efficiency :: \eta=\frac{P_{rad}}{P_{rad}+P_d}=\frac{R_{rad}}{R_{rad}+R_e}\times100\%
Directivity :: D=\frac{\mathcal P}{\mathcal P_{ref}}
Power gain :: A_p=\eta D,\qquad A_p(\mathrm{dB})=10\log_{10}(\eta D)
Gain of a half-wave dipole :: D=1.64=2.15\ \mathrm{dBi}
Directivity from beamwidths :: D\approx\frac{41\,253}{\theta_E\,\theta_H}\quad(\text{degrees})
Far-field distance :: R\ge\frac{2D_a^2}{\lambda}
Radiation resistance of a short dipole :: R_{rad}=80\pi^2\left(\frac{\ell}{\lambda}\right)^2
Front-to-back ratio :: \mathrm{FBR}=10\log_{10}\frac{P_{front}}{P_{back}}
Antenna bandwidth and Q :: \mathrm{BW}=\frac{f_r}{Q},\qquad\%\mathrm{BW}=\frac{f_H-f_L}{f_r}\times100
Capture area and gain :: A_c=\frac{\lambda^2A_r}{4\pi}
Polarization mismatch :: L=-20\log_{10}(\cos\psi)
""", r"""
An **antenna** changes the current on a transmission line into a wave in space, and back. It is a **passive reciprocal** device: its pattern, gain and impedance are the same for sending and receiving.

# 7.1 How it radiates
Open the end of a two-wire line and bend each wire by a quarter wavelength: you have a half-wave **dipole**. The current is greatest in the middle and zero at the ends; the voltage is the opposite. Changing current makes a magnetic field and changing voltage an electric field. Together they leave as a wave.
!dipole | A half-wave dipole with its current and voltage. | 460
Close to the antenna is the **near** (induction) **field**, whose energy goes back and forth. The pattern is measured in the **far** (radiation) **field**.
@Far-field distance
where: D_a = largest dimension of the antenna (m)

# 7.2 Radiation resistance and efficiency
Radiated power leaves as if it were used up in a resistor.
@Radiation resistance
where: I = rms current at the feed point
@Antenna efficiency
where: P_d = power lost as heat ; R_e = loss resistance of the antenna and the ground
A half-wave dipole has about **73 Ω**. A short one has very little, so its losses take most of the power.
@Radiation resistance of a short dipole
where: \ell = length of the dipole, much shorter than λ
ex: efficiency
R_rad = 72 Ω, R_e = 8 Ω and I = 2 A.
$ \eta&=\frac{72}{72+8}\times100=90\%
$ P_{rad}&=2^2(72)=288\ \mathrm W
ans: 90% and 288 W

# 7.3 Directivity and gain
**Directivity** compares the power density in the best direction with that of a reference antenna with the same **radiated** power. **Gain** uses the same **input** power, so it also counts the losses.
@Directivity
@Power gain
@Gain of a half-wave dipole
ex: gain
An antenna has η = 95% and D = 16 dB.
$ D&=10^{1.6}=39.81
$ A_p&=0.95(39.81)=37.82=15.78\ \mathrm{dB}
ans: 15.8 dB

# 7.4 The radiation pattern
!pattern | Radiation pattern with its beamwidth and lobes. | 420
- **Major lobe**: the direction of greatest radiation.
- **Side and back lobes**: usually not wanted.
- **Beamwidth**: the angle between the two half-power (−3 dB) points.
- **Null**: a direction with no radiation.
@Front-to-back ratio
A narrow beam means a high gain.
@Directivity from beamwidths
where: \theta_E,\ \theta_H = beamwidths in the two main planes ; 41 253 = square degrees in a sphere
@Capture area and gain

# 7.5 Polarization
It is the direction of the **electric** field. A vertical antenna sends vertical polarization. **Circular** polarization turns as it goes; it is used with satellites, because it does not matter how the antenna is turned.
@Polarization mismatch
where: \psi = angle between the wave and the antenna
At 90° nothing is received in theory (20 dB or more of loss in practice).

# 7.6 Bandwidth and input impedance
@Antenna bandwidth and Q
The impedance at the feed point must match the line. It is lowest at the centre of a dipole and rises toward the ends.

tip: Key ideas
- Same antenna, same pattern, sending or receiving.
- Gain = efficiency × directivity.
- Dipole: 73 Ω, 2.15 dBi.
- Narrow beam = high gain.

trap:
- Thinking that an antenna adds power. It only points it.
- Multiplying a gain in dB by the efficiency. Change to a ratio first.
- Measuring beamwidth at half the field. It is at half the **power** (0.707 of the field).
- Taking polarization from the magnetic field.
""", r"""
An antenna has the same pattern for sending and receiving. This property is :: reciprocity :: directivity :: polarization :: resonance :: It holds for passive antennas.
The radiation resistance of a half-wave dipole in free space is about :: 73 Ω :: 50 Ω :: 300 Ω :: 377 Ω :: It is measured at the centre.
The gain of a half-wave dipole over an isotropic source is :: 2.15 dB :: 0 dB :: 3 dB :: 6 dB :: The ratio is 1.64.
At the ends of a half-wave dipole :: the voltage is greatest and the current is zero :: the current is greatest :: both are zero :: both are greatest :: The current is greatest at the centre.
The polarization of a wave is the direction of its :: electric field :: magnetic field :: travel :: current in the ground :: A vertical antenna gives vertical polarization.
Beamwidth is measured between points where the power is :: half of the greatest :: zero :: one tenth of the greatest :: 0.707 of the greatest :: That is −3 dB, or 0.707 of the field.
Power gain differs from directivity because it includes the :: losses of the antenna :: path loss :: polarization :: receiver noise :: \(A_p=\eta D\).
As the gain of an antenna increases, its beamwidth usually :: decreases :: increases :: stays the same :: becomes 360° :: The power is squeezed into a smaller angle.
Which polarization is often used with satellites so that antenna rotation does not matter? :: Circular :: Vertical :: Horizontal :: Diagonal :: The electric field turns as it travels.
The region near an antenna where energy flows back and forth is the :: near (induction) field :: far field :: Fresnel zone :: skip zone :: Patterns are measured in the far field.
The ratio of front lobe power to back lobe power is the :: front-to-back ratio :: SWR :: efficiency :: directivity :: It is given in dB.
A vertical antenna sends to a horizontal antenna in free space. The received signal is ideally :: zero :: doubled :: half :: unchanged :: They are cross-polarized.
A low loss resistance compared with the radiation resistance gives :: a high efficiency :: a high SWR :: a narrow beam :: circular polarization :: Most of the power is then radiated.
""")

@c.t(7)
def etaq(r):
    R, e = r.choice([2, 10, 25, 36.5, 50, 72, 73, 120]), r.choice([.5, 1, 2, 5, 8, 10]); v = 100 * R / (R + e)
    return N(r"An antenna has a radiation resistance of \(‹R›\ \Omega\) and a loss resistance of \(‹e›\ \Omega\). Find its efficiency.", v, [100 * e / (R + e), 100 * (R - e) / R if R > e and e / R > .04 else 50, v / 2, 100 * (R / (R + e)) ** 2 if v < 96 else 80], r"\%", r"\(\eta=\frac{‹R›}{‹R›+‹e›}\times100=\)‹ANS›.")
@c.t(7)
def rrad(r):
    R, I = r.choice([36.5, 50, 72, 73, 300]), r.choice([.5, 1.5, 2, 3, 4, 5]); k = r.random() < .5; v = I * I * R if k else math.sqrt(100 * I / R); P = 100 * I
    if k: return N(r"The rms current at the feed point of an antenna is \(‹I›\) A, and its radiation resistance is \(‹R›\ \Omega\). Find the radiated power.", v, [I * R, v / 2, 2 * v, I * I / R * 1e2], "W", r"\(P_{rad}=I^2R_{rad}=(‹I›)^2(‹R›)=\)‹ANS›.")
    return N(r"An antenna with \(R_{rad}=‹R›\ \Omega\) must radiate \(‹P›\) W. Find the rms current at its feed point.", v, [P / R, v * 1.414, v / 1.414, v * 2], "A", r"\(I=\sqrt{\frac{‹P›}{‹R›}}=\)‹ANS›.")
@c.t(7)
def gnq(r):
    D, e = r.choice([6, 9, 10, 12, 16, 20, 30, 40]), r.choice([50, 60, 75, 80, 90, 95]); v = D + db(e / 100); k = r.random() < .6; d = undb(D); w = d * e / 100
    return N(r"An antenna has a directivity of ‹D› dB and an efficiency of ‹e›%. Find its power gain‹'' if k else ' as a ratio'›.", v if k else w, [D * e / 100 if abs(D * e / 100 - v) > .2 else v - 3, D, D - db(e / 100), v - 6] if k else [d, d * 100 / e, D * e / 100 if abs(D * e / 100 - w) > .5 else w * 2, w / 2], "dB" if k else "", r"\(D=10^{‹D/10›}=‹d›\). \(A_p=‹e/100›(‹d›)=‹w›\). The answer is ‹ANS›.")
@c.t(7)
def dbmw(r):
    a, b = r.choice([(10, 10), (20, 25), (3, 3), (30, 40), (5, 8), (60, 60), (12, 15), (2, 2)]); d = 41253 / (a * b); k = r.random() < .6; v = db(d) if k else d
    return N(r"An antenna has half-power beamwidths of ‹a›° and ‹b›°. Estimate its directivity‹' in decibels' if k else ' (ratio)'›.", v, [db(41253 / a) if k else 41253 / a, db(41253 / (a + b)) if k else 41253 / (a + b), v / 2, v * 1.5], "dB" if k else "", r"\(D\approx\frac{41\,253}{‹a›(‹b›)}=‹d›\). The answer is ‹ANS›.")
@c.t(7)
def farf(r):
    D, f = r.choice([.3, .6, 1, 1.2, 1.8, 2.4, 3, 5]), r.choice([.9, 2.4, 4, 6, 12, 18]); l = .3 / f; v = 2 * D * D / l
    return N(r"An antenna is \(‹D›\) m across and works at \(‹f›\) GHz. From what distance on is the far field?", v, [v / 2, 2 * D / l, v * 2, D * D / (2 * l)], "m", r"\(\lambda=‹l›\) m. \(R=\frac{2(‹D›)^2}{‹l›}=\)‹ANS›.")
@c.t(7)
def shrt(r):
    x = r.choice([.01, .02, .03, .05, .08, .1]); v = 80 * math.pi ** 2 * x * x; return N(r"Find the radiation resistance of a short dipole that is \(‹x›\lambda\) long.", v, [80 * math.pi * x * x, 80 * math.pi ** 2 * x, v / 2, 2 * v], r"\Omega", r"\(R_{rad}=80\pi^2(‹x›)^2=\)‹ANS›.")
@c.t(7)
def fbr(r):
    a, b = r.choice([(100, 1), (100, 5), (50, 2), (20, .5), (250, 1), (80, 4), (10, .2)]); k = r.random() < .5; v = db(a / b)
    if k: return N(r"The power density in front of an antenna is \(‹a›\) and behind it \(‹b›\ \mathrm{\mu W/m^2}\). Find the front-to-back ratio.", v, [a / b if abs(a / b - v) > 1 else v + 6, 2 * v, v / 2, db(a - b) + 3], "dB", r"\(10\log_{10}\frac{‹a›}{‹b›}=\)‹ANS›.")
    d = r.choice([15, 20, 25, 30]); p = r.choice([10, 50, 200]); w = p / undb(d); return N(r"An antenna has a front-to-back ratio of ‹d› dB. It sends ‹p› mW/m² forward at some distance. What does it send backward at the same distance?", w, [p / d, p / 10 ** (d / 20), w / 2, w * 4], "mW/m^2", r"\(\frac{‹p›}{10^{‹d/10›}}=\)‹ANS›.")
@c.t(7)
def polm(r):
    a = r.choice([10, 20, 30, 45, 60, 70, 80]); v = -20 * math.log10(math.cos(rad(a))); return N(r"A linearly polarized antenna is turned ‹a›° from the polarization of the wave. Find the mismatch loss.", v, [v / 2, -20 * math.log10(math.sin(rad(a))) if a != 45 else 6, 100 * math.sin(rad(a)) ** 2 / 10, v + 3], "dB", r"\(L=-20\log_{10}\cos‹a›^\circ=\)‹ANS›.")
@c.t(7)
def abw(r):
    f, Q = r.choice([14, 27, 98, 146, 435, 900]), r.choice([10, 15, 20, 25, 40, 60]); v = f / Q; k = r.random() < .6; lo, hi = f * .97, f * 1.04; w = (hi - lo) / f * 100
    if k: return N(r"An antenna is resonant at ‹f› MHz with \(Q=‹Q›\). Find its bandwidth.", v, [f * Q / 1e3, v * 2, v / 2, Q / f if abs(Q / f - v) > .05 * v else 3 * v], "MHz", r"\(\mathrm{BW}=\frac{‹f›}{‹Q›}=\)‹ANS›.")
    x = r.choice([2, 3, 5, 8, 10]); w = 100 * x / f; return N(r"An antenna with a centre frequency of ‹f› MHz has a bandwidth of ‹x› MHz. Find its percentage bandwidth.", w, [f / x if abs(f / x - w) > .05 * w else w * 3, w / 2, w * 2, w * 1.5], r"\%", r"\(\frac{‹x›}{‹f›}\times100=\)‹ANS›.")
@c.t(7)
def bwhp(r):
    m = r.choice([10, 20, 50, 80, 100, 200]); k = r.random() < .5; v = .7071 * m if k else m / 2
    return N(r"The greatest ‹'field strength' if k else 'power density'› of a pattern is ‹m› ‹'mV/m' if k else 'μW/m²'›. What is it at the edges of the beamwidth?", v, [m / 2 if k else .7071 * m, m / 4, .9 * m, m / 10], "mV/m" if k else r"\mu W/m^2", "The edges are the half-power points. " + (r"The field there is \(0.707(‹m›)=\)‹ANS›." if k else r"The power density there is \(\frac{‹m›}{2}=\)‹ANS›."))

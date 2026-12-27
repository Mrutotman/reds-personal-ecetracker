from comm4_core import *

# ---------------------------------------------------------------- M8
c.module(8, "Antenna types and arrays", "Types & arrays", "Frenzel Ch. 14, 16", r"""
Find the length of a half-wave dipole and a quarter-wave monopole
Compare Yagi, log-periodic, helical, horn, patch and parabolic antennas
Find gain and beamwidth of a parabolic reflector and a helix
Explain how arrays shape and steer a beam
""", r"""
Half-wave dipole, real length :: \ell=\frac{143}{f_{\mathrm{MHz}}}\ \mathrm m=\frac{468}{f_{\mathrm{MHz}}}\ \mathrm{ft}
Quarter-wave monopole :: \ell=\frac{71.5}{f_{\mathrm{MHz}}}\ \mathrm m=\frac{234}{f_{\mathrm{MHz}}}\ \mathrm{ft},\qquad R_{rad}=36.5\ \Omega
Folded dipole :: Z=73\,n^2\quad(n=2:\ 292\approx300\ \Omega)
Yagi elements :: \text{reflector}\approx1.05\,\ell_{driven},\qquad\text{director}\approx0.95\,\ell_{driven}
Log-periodic ratio :: \tau=\frac{R_1}{R_2}=\frac{L_1}{L_2}=\frac{f_1}{f_2}
Helix gain :: A_p(\mathrm{dB})=10\log_{10}\left[15\left(\frac{\pi D}{\lambda}\right)^2\frac{NS}{\lambda}\right]
Helix beamwidth :: \theta=\frac{52}{\frac{\pi D}{\lambda}\sqrt{\frac{NS}{\lambda}}}\ \text{degrees}
Parabolic reflector gain :: A_p=\eta\left(\frac{\pi D}{\lambda}\right)^2\approx6\left(\frac D\lambda\right)^2\ (\eta\approx0.6)
Parabolic gain in decibels :: A_p(\mathrm{dB})=20\log_{10}f_{\mathrm{GHz}}+20\log_{10}D_{\mathrm m}+17.8\quad(\eta=0.54)
Parabolic beamwidth :: \theta=\frac{70\lambda}{D},\qquad\text{between nulls}=2\theta
Focal length of a dish :: f=\frac{D^2}{16\,h}
Array gain :: G_{array}=G_{element}+10\log_{10}N
Beam steering :: \delta=360^\circ\,\frac d\lambda\sin\theta
""", r"""
Most antennas are a dipole, a dipole with helpers, or an opening that lets out waves like the mouth of a horn.

# 8.1 Dipole and monopole
**Half-wave dipole (Hertz antenna).** It has two λ/4 arms, 73 Ω, and a figure-8 pattern (a doughnut in space). The ends act as small capacitors, so the real length is about 5% shorter than λ/2 in free space.
@Half-wave dipole, real length
**Quarter-wave monopole (Marconi antenna).** One arm over a ground plane; the ground acts as a mirror and gives the image of the other arm. It is omnidirectional, and it is used for AM stations and vehicles.
@Quarter-wave monopole
A short antenna is made resonant with a **loading coil** or a top hat.
**Folded dipole.** Two joined wires, more bandwidth, and four times the impedance: it fits 300 Ω twin lead.
@Folded dipole
where: n = number of equal wires
ex: antenna lengths
Find the length of a dipole and a monopole for 98 MHz.
$ \ell_{dipole}&=\frac{143}{98}=1.459\ \mathrm m
$ \ell_{monopole}&=\frac{71.5}{98}=0.7296\ \mathrm m
ans: 1.46 m and 0.73 m

# 8.2 Antennas with helpers
**Parasitic elements** are not connected to the line; they pick up the wave and send it again.
!yagi | A Yagi-Uda antenna. | 480
**Yagi-Uda**: a driven dipole, one longer **reflector** behind, and shorter **directors** in front. Gain 7 to 15 dBi, narrow band.
@Yagi elements
**Log-periodic**: all elements are driven, with lengths and spacings in a fixed ratio. Lower gain than a Yagi, but a very wide band.
@Log-periodic ratio
| Antenna | Gain | Feature
| Loop | low | small; null along its axis; direction finding
| Yagi-Uda | 7 to 15 dBi | narrow band; TV, links
| Log-periodic | 6 to 9 dBi | wide band
| Rhombic | 10 dBi and more | long wires, HF, not resonant
| Helical (axial mode) | 10 to 20 dBi | circular polarization; space links
| Discone | 2 dBi | wide band, omnidirectional
| Horn | 10 to 25 dBi | microwave; feed for dishes
| Patch (microstrip) | 5 to 8 dBi | flat, cheap; GPS, phones
| Parabolic dish | 20 to 60 dBi | links, satellites, radar
@Helix gain
@Helix beamwidth
where: D = diameter of the helix ; S = pitch (distance between turns) ; N = number of turns

# 8.3 The parabolic reflector
A dish sends all rays from its **focus** out in parallel. The feed (a horn) stands at the focus, or behind the dish with a small second mirror (**Cassegrain feed**).
!dish | Parabolic reflector: the rays from the focus leave in parallel. | 420
@Parabolic reflector gain
@Parabolic gain in decibels
@Parabolic beamwidth
where: D = diameter of the dish ; \eta = aperture efficiency, usually 0.55 to 0.6 ; \lambda = wavelength in the same unit as D
@Focal length of a dish
where: h = depth of the dish
ex: a link antenna
D = 2 m, f = 6 GHz, η = 0.55.
$ \lambda&=\frac{0.3}{6}=0.05\ \mathrm m
$ A_p&=0.55\left(\frac{\pi(2)}{0.05}\right)^2=‹.55*(pi*40)**2›=39.4\ \mathrm{dB}
$ \theta&=\frac{70(0.05)}{2}=1.75^\circ
ans: 39.4 dB and 1.75°. It must be pointed with care.
Twice the diameter, or twice the frequency, gives four times the gain (6 dB) and half the beamwidth.

# 8.4 Arrays
Several antennas fed together make a narrower beam: their waves add in one direction and cancel in others.
- **Broadside array**: elements in phase; the beam is at right angles to the line of elements.
- **End-fire array**: the phase shift equals the spacing; the beam is along the line.
@Array gain
where: N = number of equal elements
A **phased array** turns its beam without moving, by changing the phase of each element.
@Beam steering
where: \delta = phase shift between neighbours ; d = spacing between them ; \theta = angle of the beam from broadside
ex: steering a beam
Elements are λ/2 apart. What phase shift turns the beam 30°?
$ \delta&=360^\circ(0.5)\sin30^\circ=90^\circ
ans: 90° from one element to the next
**MIMO** uses several antennas at both ends to send several streams at once. It gives more bit rate in the same band.

tip: Key ideas
- Dipole 143/f, monopole 71.5/f (metres, MHz).
- Yagi: reflector long, directors short.
- Dish: gain goes with (D/λ)².
- Array: twice the elements, 3 dB more.

trap:
- Using 150/f for the real length. That is λ/2 in free space.
- Forgetting the efficiency of a dish.
- Mixing feet and metres.
- Calling the directors the longer elements.
""", r"""
What is the usual input impedance of a folded dipole? :: About 300 Ω :: 73 Ω :: 36.5 Ω :: 50 Ω :: Four times that of a simple dipole.
In a Yagi antenna, the reflector is :: slightly longer than the driven element :: slightly shorter than the driven element :: connected to the transmitter :: in front of the directors :: Directors are shorter.
Elements that are not connected to the transmission line are called :: parasitic :: driven :: loaded :: resonant :: Reflectors and directors are parasitic.
Which antenna gives circular polarization? :: Helical (axial mode) :: Half-wave dipole :: Yagi-Uda :: Vertical monopole :: It is used for space links.
A quarter-wave vertical antenna needs a :: ground plane :: reflector :: director :: waveguide :: The ground gives the image of the other half.
The feed of a parabolic antenna is placed at the :: focus :: vertex :: edge :: far field :: The rays then leave in parallel.
If the diameter of a dish is doubled, its gain :: rises by 6 dB :: rises by 3 dB :: doubles in dB :: stays the same :: Gain goes with the square of D/λ.
Which antenna has a very wide bandwidth with a constant pattern? :: Log-periodic :: Yagi-Uda :: Half-wave dipole :: Loop :: Its elements follow a fixed ratio.
An antenna array whose beam is at right angles to the line of elements is :: broadside :: end-fire :: parasitic :: log-periodic :: Its elements are fed in phase.
A phased array points its beam by changing the :: phase of each element :: length of each element :: height of the tower :: transmitter frequency only :: Nothing has to move.
A flat antenna printed on a circuit board is a :: patch :: horn :: helix :: rhombic :: It is common in GPS receivers and phones.
Why is a real dipole shorter than λ/2 in free space? :: The end effect adds capacitance :: Copper has resistance :: The ground reflects :: The line is too short :: It is about 5% shorter.
The radiation pattern of a vertical quarter-wave antenna in the horizontal plane is :: omnidirectional :: a figure 8 :: a pencil beam :: a fan beam :: It sends equally all around.
A dish with a small second reflector and its feed at the back uses a :: Cassegrain feed :: gamma match :: delta match :: top hat :: It keeps the feed line short.
""")

@c.t(8)
def dlen(r):
    f = r.choice([3.5, 7.1, 14.2, 27, 50, 88.3, 98, 103.5, 146, 221, 435, 900]); k = r.choice([0, 1, 2]); v = [143 / f, 71.5 / f, 468 / f][k]
    return N([r"Find the practical length of a half-wave dipole for \(‹f›\) MHz.", r"Find the practical height of a quarter-wave vertical antenna for \(‹f›\) MHz.", r"Find the practical length, in feet, of a half-wave dipole for \(‹f›\) MHz."][k], v, [2 * v, v / 2, [150, 75, 492][k] / f * 1.0 if False else v * 1.5, 300 / f if k < 2 else 984 / f], ["m", "m", "ft"][k], [r"\(\ell=\frac{143}{‹f›}=\)‹ANS›.", r"\(\ell=\frac{71.5}{‹f›}=\)‹ANS›.", r"\(\ell=\frac{468}{‹f›}=\)‹ANS›."][k])
@c.t(8)
def yagq(r):
    f = r.choice([50, 98, 146, 177, 221, 435]); l = 143 / f; k = r.random() < .5; v = l * (1.05 if k else .95) * 100
    return N(r"A Yagi for ‹f› MHz has a driven half-wave dipole. Take the ‹'reflector 5% longer' if k else 'director 5% shorter'›. Find its length.", v, [l * 100 * (.9 if k else 1.1), v / 2, l * 100 * (1.2 if k else .8), v * 2], "cm", r"\(\ell_{driven}=\frac{143}{‹f›}=‹l›\) m. \(‹1.05 if k else .95›(‹l›)=\)‹ANS›.")
@c.t(8)
def dish(r):
    D, f, e = r.choice([.6, 1, 1.2, 1.8, 2, 2.4, 3, 4.5, 9]), r.choice([4, 6, 8, 11, 12, 14]), r.choice([.5, .55, .6, .65]); l = .3 / f; g = e * (math.pi * D / l) ** 2; v = db(g)
    return N(r"A \(‹D›\) m parabolic antenna works at ‹f› GHz with an efficiency of ‹e*100›%. Find its gain.", v, [v / 2, db(e * math.pi * D / l), v - 6.02, 20 * math.log10(D / l)], "dB", r"\(\lambda=‹l›\) m. \(A_p=‹e›\left(\frac{\pi(‹D›)}{‹l›}\right)^2=‹g›\). \(10\log_{10}‹g›=\)‹ANS›.")
@c.t(8)
def dbw(r):
    D, f = r.choice([.6, 1, 1.2, 1.8, 2.4, 3, 4.5, 9]), r.choice([2, 4, 6, 8, 11, 12, 14]); l = .3 / f; v = 70 * l / D
    return N(r"Find the −3 dB beamwidth of a \(‹D›\) m dish at ‹f› GHz.", v, [2 * v, v / 2, 70 * D / l / 100 if abs(70 * D / l / 100 - v) > .05 * v else 3 * v, v * .7], r"^\circ", r"\(\lambda=‹l›\) m. \(\theta=\frac{70(‹l›)}{‹D›}=\)‹ANS›.")
@c.t(8)
def dsz(r):
    G, f = r.choice([30, 34, 38, 40, 44]), r.choice([4, 6, 8, 12]); l = .3 / f; v = l / math.pi * math.sqrt(undb(G) / .55)
    return N(r"What diameter must a dish have for a gain of ‹G› dB at ‹f› GHz? Take \(\eta=0.55\).", v, [v * 2, l / math.pi * math.sqrt(undb(G)) * 1.0 if False else v / 2, v * v if abs(v * v - v) > .05 * v else v * 3, v * 1.4], "m", r"\(\frac{\pi D}{\lambda}=\sqrt{\frac{10^{‹G/10›}}{0.55}}=‹math.sqrt(undb(G)/.55)›\). \(D=\frac{‹l›(‹math.sqrt(undb(G)/.55)›)}{\pi}=\)‹ANS›.")
@c.t(8)
def helg(r):
    n, dl, sl = r.choice([5, 6, 8, 10, 12, 20]), r.choice([.3, .32, .35]), r.choice([.2, .22, .25]); a = math.pi * dl; k = r.random() < .5; g = 15 * a * a * n * sl; v = db(g) if k else 52 / (a * math.sqrt(n * sl))
    return N(r"A helical antenna has ‹n› turns, a diameter of \(‹dl›\lambda\) and a pitch of \(‹sl›\lambda\). Find its ‹'gain' if k else 'beamwidth'›.", v, [v / 2, v - 3, db(g / 15), v + 6] if k else [v * 2, v / 2, 52 / (a * n * sl) if abs(n * sl - math.sqrt(n * sl)) > .1 else v * 1.4, 52 / math.sqrt(n * sl) * .7], "dB" if k else r"^\circ", r"\(\frac{\pi D}{\lambda}=‹a›\) and \(\frac{NS}{\lambda}=‹n*sl›\). " + (r"\(A_p=10\log_{10}[15(‹a›)^2(‹n*sl›)]=\)‹ANS›." if k else r"\(\theta=\frac{52}{‹a›\sqrt{‹n*sl›}}=\)‹ANS›."))
@c.t(8)
def arrg(r):
    g, n = r.choice([2.15, 5, 6, 8, 10]), r.choice([2, 4, 8, 16, 32, 64]); v = g + db(n); return N(r"‹n› equal antennas with a gain of \(‹g›\) dBi each are fed as an array. Find the array gain, with no losses.", v, [g * n if g * n < 90 else g + n, g + 20 * math.log10(n), g + n if abs(n - db(n)) > .3 else v + 1.5, db(n) if g > 1 else v + 3], "dBi", r"\(‹g›+10\log_{10}‹n›=\)‹ANS›.")
@c.t(8)
def ster(r):
    d, t = r.choice([.4, .5, .5, .6]), r.choice([10, 15, 20, 30, 45, 60]); v = 360 * d * math.sin(rad(t)); return N(r"The elements of a phased array are \(‹d›\lambda\) apart. What phase shift between neighbours turns the beam ‹t›° from broadside?", v, [360 * d * math.cos(rad(t)), 180 * d * math.sin(rad(t)), t if abs(t - v) > 3 else t / 2, 360 * math.sin(rad(t))], r"^\circ", r"\(\delta=360^\circ(‹d›)\sin‹t›^\circ=\)‹ANS›.")
@c.t(8)
def logp(r):
    L1, t, n = r.choice([.8, 1, 1.2, 1.5, 2]), r.choice([.7, .8, .85, .9]), r.choice([2, 3, 4]); v = L1 * t ** (n - 1) * 100
    return N(r"The longest element of a log-periodic antenna is \(‹L1›\) m and \(\tau=‹t›\). Find the length of element number ‹n› (the longest is number 1).", v, [L1 * t ** n * 100, L1 / t ** (n - 1) * 100, L1 * (1 - (n - 1) * (1 - t)) * 100 if n > 2 else v * .7, v / 2], "cm", r"Each element is \(\tau\) times the one before it. \(‹L1›(‹t›)^{‹n-1›}=\)‹ANS›.")
@c.t(8)
def focl(r):
    D, h = r.choice([(1, .15), (1.2, .2), (1.8, .25), (2.4, .4), (3, .5), (.6, .08)]); v = D * D / (16 * h); return N(r"A dish is \(‹D›\) m across and \(‹h›\) m deep. How far from its centre is the focus?", v, [D * D / (4 * h), D / (16 * h), v / 2, D / 2 if abs(D / 2 - v) > .05 * v else v * 1.5], "m", r"\(f=\frac{D^2}{16h}=\frac{‹D›^2}{16(‹h›)}=\)‹ANS›.")
@c.t(8)
def fold(r):
    n = r.choice([2, 3, 4]); v = 73 * n * n; return N(r"A folded dipole is made of ‹n› equal conductors. Estimate its input impedance.", v, [73 * n, 73, 73 / n, v / 2 * 1.2], r"\Omega", r"\(Z=73n^2=73(‹n›)^2=\)‹ANS›.")
@c.t(8)
def antp(r):
    q, a, w = r.choice([("a fixed satellite TV receiver at 12 GHz", "Parabolic dish", ["Half-wave dipole", "Loop", "Quarter-wave vertical"]), ("a car radio that must receive from every side", "Quarter-wave vertical", ["Parabolic dish", "Horn", "Yagi-Uda"]), ("home reception of one far UHF TV station", "Yagi-Uda", ["Quarter-wave vertical", "Loop", "Discone"]), ("a satellite link that needs circular polarization", "Helical", ["Vertical monopole", "Yagi-Uda", "Horizontal dipole"]), ("direction finding by a sharp null at low frequency", "Loop", ["Parabolic dish", "Discone", "Patch"]), ("one antenna for a band from 200 to 1000 MHz with some gain", "Log-periodic", ["Yagi-Uda", "Folded dipole", "Loop"]), ("a flat GPS antenna inside a phone", "Patch (microstrip)", ["Horn", "Rhombic", "Yagi-Uda"])])
    return Mc("Which antenna fits best: ‹q›?", [a, *w], "The needs (gain, bandwidth, pattern, polarization or size) point to this one: ‹a[0].lower()+a[1:]›.")

# ---------------------------------------------------------------- M9
c.module(9, "Waveguides", "Waveguides", "Frenzel Ch. 16; Hayt Ch. 14", r"""
Explain why waveguides are used and how a wave travels in one
Find cutoff frequency, guide wavelength and wave impedance
Name the modes and the dominant mode of a rectangular guide
Describe couplers, tees, circulators, cavities and other parts
""", r"""
Cutoff frequency, dominant TE₁₀ mode :: f_c=\frac{c}{2a},\qquad\lambda_c=2a
Cutoff frequency of any mode :: f_{c,mn}=\frac c2\sqrt{\left(\frac ma\right)^2+\left(\frac nb\right)^2}
Guide factor :: F=\sqrt{1-\left(\frac{f_c}{f}\right)^2}
Guide wavelength :: \lambda_g=\frac{\lambda_0}{\sqrt{1-(f_c/f)^2}}
Group and phase velocity :: v_g=c\,F,\qquad v_{ph}=\frac cF,\qquad v_gv_{ph}=c^2
Wave impedance :: Z_{TE}=\frac{377}{F},\qquad Z_{TM}=377\,F
Circular guide, TE₁₁ mode :: \lambda_c=1.71\,D,\qquad f_c=\frac{c}{1.71\,D}
Attenuation below cutoff :: A=54.6\,\frac{\ell}{\lambda_c}\sqrt{1-\left(\frac f{f_c}\right)^2}\ \mathrm{dB}
Cavity resonator, TE₁₀₁ :: f_r=\frac c2\sqrt{\left(\frac1a\right)^2+\left(\frac1d\right)^2}
Directional coupler :: C=10\log_{10}\frac{P_1}{P_3},\qquad D=10\log_{10}\frac{P_3}{P_4}
""", r"""
Above about 1 GHz ordinary cable loses too much. A **waveguide** is a hollow metal pipe that leads the wave inside it. It has no centre conductor, so there is little loss, no radiation, and high power is possible. It is large, stiff and costly, and works only **above** a certain frequency.

# 9.1 How the wave travels
The wave bounces from wall to wall. At high frequency the bounces are long and flat. As the frequency falls the path gets steeper, and at the **cutoff frequency** the wave only bounces across and does not move forward.
!guide | A rectangular waveguide and the path of the wave. | 600
So a waveguide is a **high-pass filter**.
@Cutoff frequency, dominant TE₁₀ mode
where: a = **inside** width, the larger dimension (m) ; b = height, usually about a/2
ex: X band guide
WR-90 guide has a = 22.86 mm.
$ f_c&=\frac{3\times10^8}{2(0.02286)}=6.562\ \mathrm{GHz}
ans: 6.56 GHz. It is used from 8.2 to 12.4 GHz.
Guides are used from about 1.25 to 1.9 times the cutoff frequency, where only one mode travels.

# 9.2 Modes
- **TE** (transverse electric): no electric field along the guide.
- **TM** (transverse magnetic): no magnetic field along the guide.
- **TEM**: neither. It exists in coax and in free space, but **not** in a hollow guide.
In \(\mathrm{TE}_{mn}\), **m** is the number of half-waves of the field across the width a, and **n** across the height b.
@Cutoff frequency of any mode
The mode with the lowest cutoff is the **dominant mode**: TE₁₀ in a rectangular guide. The lowest TM mode is TM₁₁.
!te10 | Electric field of the TE₁₀ mode. | 420

# 9.3 Wavelength, speed and impedance
@Guide factor
@Guide wavelength
where: \lambda_0 = c/f, the wavelength in free space
The **group velocity** is the speed of the energy, always below c. The **phase velocity** is above c, but it carries no energy.
@Group and phase velocity
@Wave impedance
ex: inside the guide
f = 10 GHz in WR-90 (f_c = 6.562 GHz).
$ F&=\sqrt{1-(0.6562)^2}=0.7546
$ \lambda_g&=\frac{30}{0.7546}=39.76\ \mathrm{mm}
$ v_g&=0.7546c=2.264\times10^8\ \mathrm{m/s},\qquad v_{ph}=3.976\times10^8\ \mathrm{m/s}
$ Z_{TE}&=\frac{377}{0.7546}=499.6\ \Omega
ans: the wave is longer in the guide than in air
Below cutoff the wave dies away quickly.
@Attenuation below cutoff
where: \ell = length of the guide

# 9.4 Other shapes
A **circular** guide suits rotating joints (radar), but it is larger and its polarization may turn. A **ridged** guide has a lower cutoff for its size. **Flexible** guide takes up movement.
@Circular guide, TE₁₁ mode
where: D = inside diameter

# 9.5 Parts and connections
| Part | Use
| Probe | couples to the **electric** field, at λ_g/4 from the shorted end
| Loop | couples to the **magnetic** field
| Slot or hole | couples both
| Choke flange | joins two sections without leakage
| Bend, twist | changes direction or polarization slowly
| Attenuator | a resistive card in the guide
| Terminator (load) | takes in all the power
| E-plane tee (series) | outputs in opposite phase
| H-plane tee (shunt) | outputs in phase
| Hybrid (magic) tee | separates four ports; duplexer, mixer
| Directional coupler | takes a small sample of the forward wave
| Circulator | passes power only to the next port (ferrite)
| Isolator | passes power one way only
@Directional coupler
where: P_1 = input power ; P_3 = power at the coupled port ; P_4 = power at the isolated port
A **cavity resonator** is a closed piece of guide. It acts as a tuned circuit with a very high Q (thousands).
@Cavity resonator, TE₁₀₁
where: a = width ; d = length of the cavity
ex: a coupler
100 W enters a 20 dB coupler. What comes from the coupled port?
$ P_3&=\frac{100}{10^{20/10}}=1\ \mathrm W
ans: 1 W, and 99 W goes on

tip: Key ideas
- f_c = c/2a. Only the width counts for TE₁₀.
- Above f_c it passes; below it blocks.
- λ_g > λ₀, v_g < c < v_ph.
- TEM cannot exist in a hollow guide.

trap:
- Using the outside dimension.
- Swapping m and n, or a and b.
- Getting λ_g shorter than λ₀.
- Leaving a in millimetres in c/2a.
""", r"""
A waveguide behaves like which filter? :: High-pass :: Low-pass :: Band-stop :: All-pass :: Below the cutoff frequency nothing travels.
The dominant mode of a rectangular waveguide is :: TE₁₀ :: TM₁₁ :: TE₀₁ :: TEM :: It has the lowest cutoff frequency.
Which mode cannot exist in a hollow waveguide? :: TEM :: TE₁₀ :: TM₁₁ :: TE₂₀ :: There is no centre conductor.
The cutoff frequency of the TE₁₀ mode depends on the :: wider inside dimension :: height :: length :: wall thickness :: \(f_c=c/2a\).
In a waveguide, the energy travels at the :: group velocity :: phase velocity :: speed of light always :: cutoff velocity :: It is always lower than c.
The wavelength inside an air-filled guide, compared with free space, is :: longer :: shorter :: the same :: zero :: \(\lambda_g=\lambda_0/\sqrt{1-(f_c/f)^2}\).
A probe in a waveguide couples to the :: electric field :: magnetic field :: wall current only :: phase velocity :: A loop couples to the magnetic field.
In the name TE₁₀, the 1 is the number of half-wave changes of the field :: across the width a :: across the height b :: along the guide :: in time :: The second number is for the height.
A three-port ferrite device that sends power only to the next port is a :: circulator :: directional coupler :: magic tee :: choke flange :: It lets a transmitter and a receiver share one antenna.
A device that samples a small part of the forward power is a :: directional coupler :: terminator :: isolator :: cavity :: Its coupling is given in dB.
A closed piece of waveguide used as a tuned circuit is a :: cavity resonator :: horn :: twist :: tee :: Its Q can be in the thousands.
Why are waveguides not used at 100 MHz? :: They would have to be more than 1.5 m wide :: They would lose too much power :: They would radiate :: The skin depth is too small :: a must be greater than λ/2.
Compared with coaxial cable at microwave frequencies, a waveguide has :: lower loss :: higher loss :: lower power handling :: a cutoff at high frequency :: It has no centre conductor or dielectric.
Which device protects a source by letting power pass in only one direction? :: Isolator :: Attenuator :: E-plane tee :: Loop :: Reflected power is taken in by its load.
""")

GD = [("WR-90", 22.86, 10.16, [8.5, 9, 10, 11, 12]), ("WR-137", 34.85, 15.8, [6, 6.5, 7, 8]), ("WR-187", 47.55, 22.15, [4, 4.5, 5, 5.8]), ("WR-62", 15.8, 7.9, [12.5, 14, 15, 17]), ("WR-284", 72.14, 34.04, [2.7, 3, 3.5]), ("WR-42", 10.67, 4.32, [19, 20, 24, 26])]
@c.t(9)
def fcq(r):
    n, a, b, F_ = r.choice(GD); k = r.random() < .65; v = 150 / a
    if k: return N(r"A rectangular waveguide measures \(‹a›\) mm by \(‹b›\) mm inside. Find its cutoff frequency for the dominant mode.", v, [150 / b, 300 / a, v / 2, v * 1.25], "GHz", r"\(f_c=\frac{c}{2a}=\frac{3\times10^8}{2(‹a›\times10^{-3})}=\)‹ANS›.")
    f = r.choice([2, 3, 4.5, 6, 8, 10, 15]); w = 150 / f; return N(r"What inside width gives a rectangular waveguide a cutoff frequency of \(‹f›\) GHz?", w, [300 / f, w / 2, w * 1.25, 150 * f / 10], "mm", r"\(a=\frac{c}{2f_c}=\frac{3\times10^8}{2(‹f›\times10^9)}=\)‹ANS›.")
@c.t(9)
def fcmn(r):
    n, a, b, F_ = r.choice(GD); m, q, t = r.choice([(2, 0, "TE"), (0, 1, "TE"), (1, 1, "TE"), (1, 1, "TM"), (2, 1, "TE"), (3, 0, "TE")]); v = 150 * math.hypot(m / a, q / b)
    return N(r"Find the cutoff frequency of the \(\mathrm{‹t›}_{‹m›‹q›}\) mode in a \(‹a›\) mm by \(‹b›\) mm waveguide.", v, [150 * math.hypot(q / a, m / b), 150 / a, 2 * v, 150 * (m / a + q / b) if m and q else v / 1.5], "GHz", r"\(f_c=\frac c2\sqrt{\left(\frac{‹m›}{‹a›\times10^{-3}}\right)^2+\left(\frac{‹q›}{‹b›\times10^{-3}}\right)^2}=\)‹ANS›.")
@c.t(9)
def lamg(r):
    n, a, b, F_ = r.choice(GD); f = r.choice(F_); fc = 150 / a; F = math.sqrt(1 - (fc / f) ** 2); l = 300 / f; v = l / F
    return N(r"A waveguide with \(a=‹a›\) mm works at \(‹f›\) GHz (TE₁₀). Find the guide wavelength.", v, [l, l * F, 2 * a if abs(2 * a - v) > .05 * v else v * 2, v / 2], "mm", r"\(f_c=‹fc›\) GHz, \(\lambda_0=‹l›\) mm and \(F=\sqrt{1-\left(\frac{‹fc›}{‹f›}\right)^2}=‹F›\). \(\lambda_g=\frac{‹l›}{‹F›}=\)‹ANS›.")
@c.t(9)
def vgv(r):
    n, a, b, F_ = r.choice(GD); f = r.choice(F_); fc = 150 / a; F = math.sqrt(1 - (fc / f) ** 2); k = r.random() < .5; v = 3 * F if k else 3 / F
    return N(r"Find the ‹'group' if k else 'phase'› velocity at \(‹f›\) GHz in a waveguide whose cutoff frequency is \(‹fc›\) GHz.", v, [3 / F if k else 3 * F, 3, 3 * fc / f if abs(3 * fc / f - v) > .05 * v else v / 2, v / 2], r"\times10^8\ m/s", r"\(F=\sqrt{1-\left(\frac{‹fc›}{‹f›}\right)^2}=‹F›\). " + (r"\(v_g=cF=\)‹ANS›." if k else r"\(v_{ph}=\frac cF=\)‹ANS›."))
@c.t(9)
def zwg(r):
    n, a, b, F_ = r.choice(GD); f = r.choice(F_); fc = 150 / a; F = math.sqrt(1 - (fc / f) ** 2); k = r.random() < .65; v = 377 / F if k else 377 * F
    return N(r"The cutoff frequency of a ‹'TE' if k else 'TM'› mode is \(‹fc›\) GHz. Find its wave impedance at \(‹f›\) GHz (air-filled guide).", v, [377 * F if k else 377 / F, 377, 377 * f / fc if abs(377 * f / fc - v) > .05 * v else v * 1.5, v / 2], r"\Omega", r"\(F=‹F›\). " + (r"\(Z_{TE}=\frac{377}{‹F›}=\)‹ANS›." if k else r"\(Z_{TM}=377(‹F›)=\)‹ANS›."))
@c.t(9)
def cirg(r):
    D = r.choice([15, 20, 24, 30, 40, 50, 60, 80]); v = 300 / (1.71 * D); return N(r"Find the cutoff frequency of the TE₁₁ mode in a circular waveguide with an inside diameter of ‹D› mm.", v, [150 / D, 300 / D, v / 2, v * 2], "GHz", r"\(\lambda_c=1.71(‹D›)=‹1.71*D›\) mm. \(f_c=\frac{3\times10^8}{‹1.71*D›\times10^{-3}}=\)‹ANS›.")
@c.t(9)
def cavq(r):
    n, a, b, F_ = r.choice(GD); d = round(a * r.choice([.9, 1, 1.2, 1.5, 2]), 1); v = 150 * math.hypot(1 / a, 1 / d); return N(r"A cavity is made from guide with \(a=‹a›\) mm, closed to a length of \(‹d›\) mm. Find its TE₁₀₁ resonant frequency.", v, [150 / a, 150 / d if abs(150 / d - 150 / a) > .05 * 150 / a else v * 2, 150 * (1 / a + 1 / d), v / 2], "GHz", r"\(f_r=\frac c2\sqrt{\left(\frac{1}{‹a›\times10^{-3}}\right)^2+\left(\frac{1}{‹d›\times10^{-3}}\right)^2}=\)‹ANS›.")
@c.t(9)
def dcpl(r):
    P, C_, D = r.choice([1, 2, 10, 50, 100, 500]), r.choice([3, 6, 10, 20, 30]), r.choice([20, 25, 30, 35]); k = r.random() < .6; p3 = P / undb(C_); v = p3 * 1e3 if k else p3 / undb(D) * 1e6
    return N(r"‹P› W enters a directional coupler with ‹C_› dB coupling‹'' if k else ' and '+str(D)+' dB directivity'›. Find the power at the ‹'coupled' if k else 'isolated'› port.", v, [P / 10 ** (C_ / 20) * 1e3 if k else P / undb(D) * 1e6, P / C_ * 1e3 if k and abs(P / C_ * 1e3 - v) > .05 * v else v * 2, v / 2, v * 10], "mW" if k else r"\mu W", r"\(P_3=\frac{‹P›}{10^{‹C_/10›}}=‹p3›\) W. " + ("The answer is ‹ANS›." if k else r"\(P_4=\frac{‹p3›}{10^{‹D/10›}}=\)‹ANS›."))
@c.t(9)
def blwc(r):
    a, x, l = r.choice([10, 15.8, 22.86, 34.85]), r.choice([.2, .5, .7, .8]), r.choice([10, 20, 50, 100]); v = 54.6 * l / (2 * a) * math.sqrt(1 - x * x); f = x * 150 / a
    return N(r"A waveguide with \(a=‹a›\) mm is ‹l› mm long and gets a signal at \(‹f›\) GHz, below its cutoff. Find the attenuation.", v, [54.6 * l / (2 * a) if x > .4 else v / 3, 2 * v, v / 2, 8.686 * l / (2 * a) * math.sqrt(1 - x * x)], "dB", r"\(\lambda_c=2a=‹2*a›\) mm and \(\frac{f}{f_c}=‹x›\). \(A=54.6\left(\frac{‹l›}{‹2*a›}\right)\sqrt{1-(‹x›)^2}=\)‹ANS›.")
@c.t(9)
def modp(r):
    n, a, b, F_ = r.choice(GD); fc = 150 / a; f = float(sig(fc * r.choice([.6, .85, 1.3, 1.5, 1.7, 1.85]), 3)); t10 = f > fc
    return Mc(r"Will a \(‹f›\) GHz signal travel through a waveguide with \(a=‹a›\) mm?", ["Yes, it is above the TE₁₀ cutoff frequency" if t10 else "No, it is below the TE₁₀ cutoff frequency", "No, it is below the TE₁₀ cutoff frequency" if t10 else "Yes, it is above the TE₁₀ cutoff frequency", "Yes, in the TEM mode", "No, a waveguide only passes frequencies below cutoff"], r"\(f_c=\frac{150}{‹a›}=‹fc›\) GHz. A guide passes only what is above it.")

# ---------------------------------------------------------------- M10
c.module(10, "Optical fiber", "Fiber optics", "Tomasi: Optical Fiber Transmission Media; Frenzel Ch. 19", r"""
Explain how a fiber guides light, with critical angle and numerical aperture
Compare single-mode, step-index and graded-index fibers
Find loss, dispersion and the highest bit rate
Describe light sources and detectors, and work out a fiber link budget
""", r"""
Wavelength and photon energy :: \lambda=\frac cf,\qquad E_p=hf=\frac{hc}{\lambda}
Refractive index :: n=\frac cv
Snell's law :: n_1\sin\theta_1=n_2\sin\theta_2
Critical angle :: \theta_c=\sin^{-1}\frac{n_2}{n_1}
Numerical aperture :: \mathrm{NA}=\sin\theta_{in(max)}=\sqrt{n_1^2-n_2^2}
Acceptance angle :: \theta_{in(max)}=\sin^{-1}\mathrm{NA},\qquad\text{cone}=2\theta_{in(max)}
Normalized frequency :: V=\frac{\pi d}{\lambda}\,\mathrm{NA}\quad(\text{single mode if }V\lt2.405)
Number of modes, step index :: N\approx\frac{V^2}{2}\quad(\text{graded index: }\tfrac{V^2}{4})
Optical power units :: \mathrm{dBm}=10\log_{10}\frac{P}{1\ \mathrm{mW}},\qquad\mathrm{dB\mu}=10\log_{10}\frac{P}{1\ \mu\mathrm W}
Fiber loss :: P=P_t\,10^{-A\ell/10},\qquad P(\mathrm{dBm})=P_{in}(\mathrm{dBm})-A\ell
Pulse spreading :: \Delta T=\Delta t\times L
Highest bit rate :: f_b=\frac{1}{\Delta t\,L}\ \text{(UPRZ)},\qquad f_b=\frac{1}{2\,\Delta t\,L}\ \text{(UPNRZ)}
Bandwidth-length product :: B=\frac{\mathrm{BLP}}{L}
Chromatic dispersion :: \Delta T=D_c\,\Delta\lambda\,L
Responsivity :: \mathcal R=\frac{I_p}{P}=\frac{\eta\,\lambda_{\mu\mathrm m}}{1.24}\ \mathrm{A/W}
Fiber link budget :: P_r=P_t-(\text{cable}+\text{connector}+\text{splice}+\text{coupling losses})
Longest link :: L=\frac{P_t-P_{r(min)}-\text{fixed losses}-\text{margin}}{A}
""", r"""
An optical fiber is a waveguide for light: a hair of very clear glass. The carrier has a frequency near 2×10¹⁴ Hz, so the bandwidth is enormous.

# 10.1 Why fiber?
| Good | Not so good
| huge bandwidth | needs optical-electrical converters
| very low loss (0.2 dB/km) | breaks if it is pulled or bent too much
| no crosstalk, no interference | special tools and training
| light, thin, does not conduct, no sparks | cannot carry power to repeaters by itself
| hard to tap | harder to join
!system | An optical fiber link. | 620

# 10.2 Light
@Wavelength and photon energy
where: h = 6.625×10⁻³⁴ J·s, Planck's constant
Fiber uses the infrared: 850, 1310 and 1550 nm. The loss is lowest at 1550 nm.
@Refractive index
@Snell's law
Going from a dense to a less dense material, the ray bends **away** from the normal. Beyond the critical angle it is completely reflected.
@Critical angle
where: n_1 = index of the core ; n_2 = index of the cladding, a little smaller
!ray | Total internal reflection and the acceptance cone. | 600
Only light that enters inside the **acceptance cone** stays in the core.
@Numerical aperture
@Acceptance angle
ex: a glass fiber
n₁ = 1.5 and n₂ = 1.46.
$ \theta_c&=\sin^{-1}\frac{1.46}{1.5}=76.7^\circ
$ \mathrm{NA}&=\sqrt{1.5^2-1.46^2}=0.344
$ \theta_{in}&=\sin^{-1}0.344=20.1^\circ
ans: the acceptance cone is 40.2° wide

# 10.3 Types of fiber
!profile | Index profiles and light paths of the three fiber types. | 600
| Type | Core (μm) | Good | Use
| Single-mode step index | 8 to 10 | least dispersion, longest distance | telephone, long haul
| Multimode step index | 50 to 100 and more | easy to couple, cheap | short links
| Multimode graded index | 50, 62.5 | less dispersion than step | LANs
In a **graded-index** core the index is greatest at the centre. Outer rays go farther but faster, so all arrive nearly together.
@Normalized frequency
where: d = core diameter ; \lambda = wavelength, in the same unit
@Number of modes, step index
ex: how many modes?
d = 50 μm, n₁ = 1.6, n₂ = 1.584 and λ = 1300 nm.
$ \mathrm{NA}&=\sqrt{1.6^2-1.584^2}=0.2257
$ V&=\frac{\pi(50)}{1.3}(0.2257)=27.27
$ N&\approx\frac{27.27^2}{2}=372
ans: about 372 modes

# 10.4 Losses and dispersion
- **Absorption**: impurities (OH ions, 1380 nm) turn light into heat.
- **Rayleigh scattering**: tiny irregularities; falls with λ⁴, so long waves are better.
- **Radiation (bending)**: micro and large bends.
- **Coupling**: lateral, gap, angular and surface errors at the joints.
@Optical power units
@Fiber loss
where: A = loss per kilometre (dB/km) ; \ell = length (km)
**Dispersion** spreads the pulses until they run together.
- **Modal**: different paths (only in multimode).
- **Chromatic**: different wavelengths have different speeds; worst with an LED.
@Pulse spreading
where: \Delta t = pulse-spreading constant (ns/km) ; L = length (km)
@Highest bit rate
@Bandwidth-length product
@Chromatic dispersion
where: D_c = dispersion (ps/nm·km) ; \Delta\lambda = spectral width of the source (nm)
ex: the limit of dispersion
Δt = 5 ns/km over 10 km.
$ f_b&=\frac{1}{(5\times10^{-9})(10)}=20\ \mathrm{Mbps\ (RZ)},\qquad f_b=10\ \mathrm{Mbps\ (NRZ)}
ans: 20 Mbps and 10 Mbps

# 10.5 Sources and detectors
| &nbsp; | LED | Laser diode (ILD)
| Light | spontaneous, wide spectrum | stimulated, narrow and coherent
| Power into fiber | low | high
| Speed | to a few hundred Mbps | to tens of Gbps
| Cost, life | cheap, long life | costly, sensitive to temperature
- **PIN diode**: the common detector; needs reverse bias.
- **APD** (avalanche photodiode): multiplies the carriers inside; more sensitive, but noisier and needs high voltage.
@Responsivity
where: I_p = photocurrent ; P = optical power ; \eta = quantum efficiency

# 10.6 The link budget
@Fiber link budget
@Longest link
ex: a 20 km link
Source +10 dBm, cable 0.5 dB/km, three connectors of 2 dB, one splice of 0.5 dB, source-to-fiber 1.9 dB and fiber-to-detector 2.1 dB.
$ \text{losses}&=20(0.5)+3(2)+0.5+1.9+2.1=20.5\ \mathrm{dB}
$ P_r&=10-20.5=-10.5\ \mathrm{dBm}=89\ \mu\mathrm W
ans: −10.5 dBm. It must be above the sensitivity of the receiver, with some margin.
Optical amplifiers (**EDFA**, near 1550 nm) raise the light without changing it to electricity.

tip: Key ideas
- Light stays in because n₁ > n₂ and θ > θ_c.
- NA is the sine of the acceptance angle.
- Single mode: no modal dispersion.
- 1550 nm: least loss. 1310 nm: least chromatic dispersion.

trap:
- Measuring the critical angle from the wall. It is from the normal.
- Turning n₂/n₁ upside down.
- Using the cone (2θ) where the half-angle is asked.
- Forgetting the ½ for NRZ.
""", r"""
Light is kept inside the core of a fiber by :: total internal reflection :: diffraction :: absorption :: polarization :: The core has a higher index than the cladding.
For total internal reflection, the refractive index of the core must be :: greater than that of the cladding :: less than that of the cladding :: equal to that of the cladding :: exactly 1 :: The angle must also exceed the critical angle.
Which fiber has no modal dispersion? :: Single-mode :: Multimode step index :: Multimode graded index :: Plastic step index :: Only one path exists.
At which wavelength does silica fiber have the lowest loss? :: 1550 nm :: 850 nm :: 1310 nm :: 650 nm :: About 0.2 dB/km.
The sine of the greatest acceptance angle is the :: numerical aperture :: critical angle :: refractive index :: V number :: For light that enters from air.
In a graded-index fiber, the refractive index of the core is :: greatest at the centre :: greatest at the edge :: the same everywhere :: less than that of the cladding :: Outer rays travel faster and arrive together with the others.
Spreading of pulses because different rays take different paths is :: modal dispersion :: chromatic dispersion :: Rayleigh scattering :: absorption :: It happens only in multimode fiber.
Scattering of light by tiny irregularities in the glass is :: Rayleigh scattering :: modal dispersion :: microbending :: Fresnel reflection :: It falls quickly as the wavelength grows.
Which light source has the narrowest spectrum? :: Laser diode :: LED :: Incandescent lamp :: Fluorescent lamp :: Its light is coherent.
Which detector has internal gain? :: APD :: PIN diode :: LED :: Photoresistor :: Avalanche multiplication gives the gain.
Compared with copper, optical fiber is :: immune to electromagnetic interference :: easier to splice :: a better conductor of dc power :: heavier :: Glass does not conduct.
A fiber is single-mode if its V number is less than :: 2.405 :: 1.414 :: 3.14 :: 10 :: A small core or a long wavelength gives a small V.
An EDFA is :: an optical amplifier :: a detector :: a type of cladding :: an error code :: It works around 1550 nm.
Chromatic dispersion is caused by :: different speeds for different wavelengths :: different path lengths :: bends in the cable :: dirt on the connectors :: A source with a narrow spectrum reduces it.
The usual wavelengths of optical fiber systems lie in the :: infrared :: ultraviolet :: visible blue :: microwave band :: 850, 1310 and 1550 nm.
""")

IX = [(1.5, 1.46), (1.48, 1.46), (1.6, 1.584), (1.55, 1.52), (1.47, 1.455), (1.46, 1.44), (1.62, 1.58), (1.5, 1.485)]
@c.t(10)
def crit(r):
    a, b = r.choice(IX); v = math.degrees(math.asin(b / a)); return N(r"A fiber has a core index of ‹a› and a cladding index of ‹b›. Find the critical angle.", v, [90 - v, v / 2, math.degrees(math.atan(b / a)), math.degrees(math.asin(math.sqrt(a * a - b * b)))], r"^\circ", r"\(\theta_c=\sin^{-1}\frac{‹b›}{‹a›}=\)‹ANS›.")
@c.t(10)
def naq(r):
    a, b = r.choice(IX); na = math.sqrt(a * a - b * b); k = r.choice([0, 1, 2]); t = math.degrees(math.asin(na)); v = [na, t, 2 * t][k]
    return N(r"A fiber in air has \(n_1=‹a›\) and \(n_2=‹b›\). Find its ‹['numerical aperture','acceptance angle (half of the cone)','whole acceptance cone'][k]›.", v, [[a - b, na * na, a / b, v / 2], [2 * t, 90 - t, t / 2, math.degrees(math.asin(b / a))], [t, 4 * t if t < 40 else t / 2, 90 - t, math.degrees(math.asin(b / a)) if abs(math.degrees(math.asin(b / a)) - 2 * t) > 4 else 80]][k], ["", r"^\circ", r"^\circ"][k], r"\(\mathrm{NA}=\sqrt{‹a›^2-‹b›^2}=‹na›\). " + ["The answer is ‹ANS›.", r"\(\theta_{in}=\sin^{-1}‹na›=\)‹ANS›.", r"\(\theta_{in}=\sin^{-1}‹na›=‹t›^\circ\). The cone is twice that: ‹ANS›."][k])
@c.t(10)
def snel(r):
    (n1, a), (n2, b) = r.sample([(1, "air"), (1.33, "water"), (1.36, "ethyl alcohol"), (1.46, "fused quartz"), (1.5, "glass"), (2.42, "diamond")], 2); t = r.choice([15, 20, 25, 30, 35]); s = n1 * math.sin(rad(t)) / n2
    if s > .95: return snel(r)
    v = math.degrees(math.asin(s)); return N(r"Light goes from ‹a› (\(n=‹n1›\)) into ‹b› (\(n=‹n2›\)) at ‹t›° from the normal. Find the angle of refraction.", v, [math.degrees(math.asin(min(.99, n2 * math.sin(rad(t)) / n1))), t, 90 - v, v / 2], r"^\circ", r"\(\sin\theta_2=\frac{‹n1›\sin‹t›^\circ}{‹n2›}=‹s›\). \(\theta_2=\)‹ANS›.")
@c.t(10)
def phot(r):
    l = r.choice([650, 850, 1300, 1310, 1550]); k = r.random() < .5; f = 3e8 / (l * 1e-9); v = f / 1e14 if k else 6.625e-34 * f / 1e-19
    return N(r"Find the ‹'frequency' if k else 'photon energy'› of light with a wavelength of ‹l› nm.", v, [v / 2, l / 300 if abs(l / 300 - v) > .05 * v else v * 3, v * 2, v * 1.5], r"\times10^{14}\ Hz" if k else r"\times10^{-19}\ J", r"\(f=\frac{3\times10^8}{‹l›\times10^{-9}}=‹f›\) Hz. " + ("The answer is ‹ANS›." if k else r"\(E_p=hf=(6.625\times10^{-34})(‹f›)=\)‹ANS›."))
@c.t(10)
def vnum(r):
    k = r.random() < .5; l = r.choice([.85, 1.3, 1.31, 1.55]); d, na = (r.choice([50, 62.5, 100]), r.choice([.2, .22, .275, .3])) if r.random() < .6 else (r.choice([8, 9, 10]), r.choice([.1, .11, .12])); V = math.pi * d / l * na
    if not k or V < 6: return N(r"A step-index fiber has a \(‹d›\ \mathrm{\mu m}\) core and \(\mathrm{NA}=‹na›\). Find its V number at \(‹l›\ \mathrm{\mu m}\).", V, [2 * V, V / 2, V * V / 2, d / l * na], "", r"\(V=\frac{\pi(‹d›)}{‹l›}(‹na›)=\)‹ANS›. " + ("It is below 2.405, so the fiber is single-mode." if V < 2.405 else "It is above 2.405, so the fiber is multimode."))
    v = V * V / 2; return N(r"A step-index fiber has a \(‹d›\ \mathrm{\mu m}\) core and \(\mathrm{NA}=‹na›\). About how many modes does it carry at \(‹l›\ \mathrm{\mu m}\)?", v, [V, v / 2, 2 * v, v / 4], "", r"\(V=\frac{\pi(‹d›)}{‹l›}(‹na›)=‹V›\). \(N\approx\frac{V^2}{2}=\)‹ANS›.", 3)
@c.t(10)
def flos(r):
    P, A, l = r.choice([.1, .2, .5, 1, 2, 5]), r.choice([.2, .25, .35, .5, 1, 2.5, 3]), r.choice([5, 10, 20, 40, 50, 80, 100]); x = A * l
    if x > 45: return flos(r)
    k = r.random() < .5; v = P * 10 ** (-x / 10) * 1e3 if k else db(P) - x
    return N(r"A \(‹P›\) mW source feeds ‹l› km of fiber with a loss of \(‹A›\) dB/km. Find the output power‹'' if k else ' in dBm'›.", v, [P * 10 ** (-x / 20) * 1e3, P * 1e3 / (1 + x), v / 2, v * 3] if k else [db(P) + x, -x if abs(db(P)) > .5 else v - 3, v + 30, db(P) - A], r"\mu W" if k else "dBm", r"The loss is \(‹A›(‹l›)=‹x›\) dB. " + (r"\(P=‹P›\times10^{-‹x/10›}\) mW \(=\)‹ANS›." if k else r"\(10\log_{10}‹P›-‹x›=\)‹ANS›."))
@c.t(10)
def dspq(r):
    t, L_ = r.choice([1, 2, 5, 8, 10, 20]), r.choice([1, 2, 5, 10, 15, 20]); k = r.random() < .5; v = 1e3 / (t * L_) / (1 if k else 2)
    return N(r"A fiber is ‹L_› km long with a pulse-spreading constant of ‹t› ns/km. Find the highest bit rate with ‹'return-to-zero (UPRZ)' if k else 'nonreturn-to-zero (UPNRZ)'› pulses.", v, [v / 2 if k else 2 * v, 1e3 / t if L_ > 2 else 4 * v, v / 4, t * L_ if abs(t * L_ - v) > .05 * v else 3 * v], "Mbps", r"\(\Delta T=‹t›\times‹L_›=‹t*L_›\) ns. " + (r"\(f_b=\frac{1}{‹t*L_›\times10^{-9}}=\)‹ANS›." if k else r"\(f_b=\frac{1}{2(‹t*L_›\times10^{-9})}=\)‹ANS›."))
@c.t(10)
def blpq(r):
    b, L_ = r.choice([200, 400, 500, 600, 1000, 1500, 2000]), r.choice([.1, .25, .3, .5, 2, 5]); v = b / L_
    return N(r"A fiber has a bandwidth-length product of ‹b› MHz·km. Find the bandwidth of \(‹L_›\) km of it.", v, [b * L_, b, v / 2, v * 1.5], "MHz", r"\(B=\frac{‹b›}{‹L_›}=\)‹ANS›.")
@c.t(10)
def chrd(r):
    D, w, L_ = r.choice([3.5, 17, 18]), r.choice([.1, .2, 1, 2, 4]), r.choice([10, 20, 50, 80, 100]); v = D * w * L_
    return N(r"A single-mode fiber has a dispersion of \(‹D›\) ps/(nm·km). A source with a \(‹w›\) nm spectrum feeds ‹L_› km. Find the pulse spread.", v, [v / 2, D * L_ if w != 1 else v * 3, v / w if w not in (1,) and abs(v / w - D * L_) > 1 else v * 2, D * w * L_ * 4], "ps", r"\(\Delta T=‹D›(‹w›)(‹L_›)=\)‹ANS›.")
@c.t(10)
def resp(r):
    l, e = r.choice([.85, 1.3, 1.31, 1.55]), r.choice([.6, .7, .8, .85, .9]); R = e * l / 1.24; P = r.choice([1, 5, 10, 20, 50]); k = r.random() < .5; v = R if k else R * P
    return N(r"A photodiode has a quantum efficiency of ‹e*100›% at \(‹l›\ \mathrm{\mu m}\). Find ‹'its responsivity' if k else 'its current for '+str(P)+' μW of light'›.", v, [e * 1.24 / l * (1 if k else P) if abs(1.24 / l - l / 1.24) > .08 else v / 3, l / 1.24 * (1 if k else P), v / 2, 2 * v], "A/W" if k else r"\mu A", r"\(\mathcal R=\frac{‹e›(‹l›)}{1.24}=‹R›\) A/W. " + ("The answer is ‹ANS›." if k else r"\(I_p=‹R›(‹P›)=\)‹ANS›."))
@c.t(10)
def fbud(r):
    P, A, L_, nc, lc, ns_, ls = r.choice([-15, -10, -3, 0, 3, 10]), r.choice([.2, .25, .35, .5, 1]), r.choice([10, 20, 30, 40, 50]), r.choice([2, 3, 4]), r.choice([.5, 1, 1.5, 2]), r.choice([2, 4, 5, 10]), r.choice([.1, .2, .5]); T_ = A * L_ + nc * lc + ns_ * ls; v = P - T_
    return N(r"A source gives \(‹P›\) dBm. The link has ‹L_› km of fiber at \(‹A›\) dB/km, ‹nc› connectors of \(‹lc›\) dB and ‹ns_› splices of \(‹ls›\) dB. Find the received power.", v, [P + T_, P - A * L_, P - A * L_ - lc - ls, v - 6], "dBm", r"The losses are \(‹A›(‹L_›)+‹nc›(‹lc›)+‹ns_›(‹ls›)=‹T_›\) dB. \(P_r=‹P›-‹T_›=\)‹ANS›.")
@c.t(10)
def lmax(r):
    P, S, F, M, A = r.choice([-3, 0, 3, 5]), r.choice([-28, -30, -34, -40]), r.choice([3, 4, 5, 6]), r.choice([3, 5, 6]), r.choice([.2, .25, .35, .5, 2.5]); v = (P - S - F - M) / A
    return N(r"A laser gives \(‹P›\) dBm and the receiver needs \(‹S›\) dBm. Connectors and splices take ‹F› dB, and the margin is ‹M› dB. How long can the link be with \(‹A›\) dB/km fiber?", v, [(P - S) / A, (P - S + F + M) / A, v / 2, (P - S - F) / A * 1.1], "km", r"\(L=\frac{‹P›-(‹S›)-‹F›-‹M›}{‹A›}=\)‹ANS›.")

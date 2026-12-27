from comm4_core import *

# ---------------------------------------------------------------- M1
c.module(1, "Transmission line parameters, characteristic impedance and losses", "Line parameters", "Frenzel Ch. 13", r"""
Name the types of lines and tell balanced from unbalanced lines
Find characteristic impedance from the parameters or the dimensions of a line
Find velocity factor, wavelength on the line and time delay
List the losses of a line and find attenuation in decibels
""", r"""
Wavelength in free space :: \lambda=\frac cf=\frac{300}{f_{\mathrm{MHz}}}\ \mathrm m
Characteristic impedance :: Z_0=\sqrt{\frac{R+j\omega L}{G+j\omega C}}\approx\sqrt{\frac LC}
Two-wire line :: Z_0=\frac{276}{\sqrt{\varepsilon_r}}\log_{10}\frac Dr
Coaxial line :: Z_0=\frac{138}{\sqrt{\varepsilon_r}}\log_{10}\frac Dd
Microstrip :: Z_0=\frac{87}{\sqrt{\varepsilon_r+1.41}}\ln\frac{5.98h}{0.8w+t}
Velocity of propagation :: v_p=\frac{1}{\sqrt{LC}}=\frac{c}{\sqrt{\varepsilon_r}}
Velocity factor :: V_f=\frac{v_p}{c}=\frac{1}{\sqrt{\varepsilon_r}}
Wavelength on the line :: \lambda_{line}=V_f\,\frac cf
Time delay :: t_d=\ell\sqrt{LC}=\frac{\ell}{v_p}
Attenuation and output power :: A(\mathrm{dB})=\alpha\ell,\qquad P_{out}=P_{in}\,10^{-A/10}
Skin depth, copper :: \delta=\frac{66.1}{\sqrt f}\ \mathrm{mm}
""", r"""
A pair of wires is only a wire at low frequency. It becomes a **transmission line** when it is longer than about **one tenth of a wavelength**, because the voltage is then not the same all along it.
@Wavelength in free space

# 1.1 Types of lines
!lines | Common transmission lines in cross-section. | 620
| Line | Usual Z₀ | Kind | Notes
| Open-wire | 300 to 600 Ω | balanced | low loss; radiates, picks up noise
| Twin lead | 300 Ω | balanced | old TV antennas
| UTP | 100 Ω | balanced | twisting cancels noise; LANs, telephone
| Coaxial | 50, 75 Ω | unbalanced | shielded; more loss at high frequency
| Microstrip, stripline | 20 to 125 Ω | unbalanced | printed on a circuit board
In a **balanced** line the two wires carry equal and opposite currents, and noise that enters both cancels (**common-mode rejection**). In an **unbalanced** line one conductor is at ground. A **balun** joins one kind to the other.

# 1.2 The four primary constants
Each metre of line has series resistance R and inductance L, and shunt capacitance C and conductance G.
!lumped | Equivalent circuit of a short piece of line. | 520
The **characteristic** (surge) **impedance** is what a wave sees as it travels: the impedance of an endless line. It does **not** depend on the length, and at radio frequencies it does not depend on the frequency.
@Characteristic impedance
where: R,\ G = resistance and conductance per unit length ; L,\ C = inductance and capacitance per unit length
A line that ends in \(Z_0\) takes in all the power. It is called **matched**, flat or nonresonant.
ex: impedance from L and C
A cable has L = 0.35 μH/m and C = 70 pF/m.
$ Z_0&=\sqrt{\frac{0.35\times10^{-6}}{70\times10^{-12}}}=70.71\ \Omega
$ \sqrt{LC}&=‹sqrt(.35e-6*70e-12)›\ \mathrm{s/m}
$ v_p&=\frac{1}{\sqrt{LC}}=‹1/sqrt(.35e-6*70e-12)›\ \mathrm{m/s}
ans: 70.7 Ω and V_f = ‹sci(1/sqrt(.35e-6*70e-12)/3e8,3)›

# 1.3 From the dimensions
@Two-wire line
where: D = distance between the centres of the wires ; r = radius of each wire
@Coaxial line
where: D = **inside** diameter of the shield ; d = diameter of the centre conductor ; \varepsilon_r = dielectric constant between them
@Microstrip
where: w = width of the strip ; t = its thickness ; h = height above the ground plane
ex: coaxial cable
D = 7.2 mm, d = 2 mm and polyethylene (ε_r = 2.26).
$ Z_0&=\frac{138}{\sqrt{2.26}}\log_{10}\frac{7.2}{2}=‹138/sqrt(2.26)*log10(3.6)›\ \Omega
ans: ‹sci(138/sqrt(2.26)*log10(3.6),3)› Ω, close to the common 50 Ω

# 1.4 Speed and delay
Waves on a line travel slower than light, because of the insulation.
@Velocity of propagation
@Velocity factor
| Line | V_f
| Air or open wire | 0.95 to 0.975
| Twin lead | 0.82
| Coax, foam | 0.8
| Coax, solid polyethylene | 0.66
| Coax, Teflon | 0.70
@Wavelength on the line
@Time delay
ex: a quarter-wave piece
How long is λ/4 at 150 MHz in cable with V_f = 0.66?
$ \lambda_{line}&=0.66\left(\frac{300}{150}\right)=1.32\ \mathrm m
$ \frac{\lambda}{4}&=0.33\ \mathrm m
ans: 33 cm

# 1.5 Losses
- **Conductor (I²R) loss**: grows with √f because of the **skin effect**.
- **Dielectric heating loss**: grows with f. Air has almost none.
- **Radiation loss**: from open lines whose spacing is a large part of a wavelength.
- **Coupling loss**: at connectors and splices.
- **Corona**: arcing when the voltage is too high.
@Skin depth, copper
where: f = frequency (Hz)
@Attenuation and output power
where: \alpha = loss per unit length (dB/m or dB/100 m) ; \ell = length of the line
ex: power at the antenna
100 W enters 45 m of cable with 6 dB/100 m.
$ A&=6\left(\frac{45}{100}\right)=2.7\ \mathrm{dB}
$ P_{out}&=100(10^{-0.27})=‹100*10**-.27›\ \mathrm W
ans: ‹sci(100*10**-.27,3)› W. Almost half is lost in the cable.

tip: Key ideas
- Longer than λ/10: treat it as a line.
- Z₀ depends on the size ratio and ε_r, not on length.
- V_f = 1/√ε_r.
- Loss rises with frequency.

trap:
- Using the radius in the coax formula and the diameter in the two-wire formula. It is the other way round.
- Leaving out the velocity factor when you cut a cable.
- Measuring Z₀ with an ohmmeter. It is not a dc resistance.
- Treating dB per 100 m as dB per metre.
""", r"""
A pair of conductors should be treated as a transmission line when its length is more than about :: λ/10 :: 10λ :: λ/1000 :: 1 m :: The voltage then differs along the line.
The characteristic impedance of a line does NOT depend on its :: length :: conductor size :: spacing :: dielectric :: It is the impedance of an endless line.
Coaxial cable is an example of :: an unbalanced line :: a balanced line :: a waveguide :: an antenna :: Its shield is at ground.
A device that joins a balanced line to an unbalanced line is a :: balun :: stub :: circulator :: choke flange :: Balanced-to-unbalanced transformer.
A line that ends in its characteristic impedance has :: no reflection :: total reflection :: infinite SWR :: zero current :: All the power goes into the load.
The velocity factor of a line is always :: less than or equal to 1 :: greater than 1 :: equal to Z₀ :: negative :: Waves cannot go faster than light.
The skin effect makes the resistance of a wire :: rise with frequency :: fall with frequency :: stay the same :: become zero :: The current flows only near the surface.
Twisting the wires of a pair mainly :: cancels noise and crosstalk :: lowers the dc resistance :: raises the velocity :: removes the need for insulation :: Noise enters both wires equally.
Which loss is caused by heating of the insulation? :: Dielectric loss :: Conductor loss :: Radiation loss :: Corona :: It grows in proportion to frequency.
Which line has the greatest tendency to radiate at high frequency? :: Open-wire line :: Coaxial cable :: Stripline :: Shielded pair :: Its field is not enclosed.
If the dielectric constant of a cable rises, its velocity of propagation :: falls :: rises :: stays the same :: doubles :: \(v=c/\sqrt{\varepsilon_r}\).
Arcing between the conductors when the voltage is too high is called :: corona :: skin effect :: crosstalk :: dispersion :: It can destroy the line.
The usual characteristic impedance of cable TV coax is :: 75 Ω :: 50 Ω :: 300 Ω :: 100 Ω :: 50 Ω is usual for transmitters.
Which are the primary constants of a line? :: R, L, G and C :: Z₀, α, β and γ :: V, I, P and Q :: SWR and Γ :: They are given per unit length.
""")

@c.t(1)
def z0lc(r):
    Z, vf = r.choice([50, 52, 75, 93, 100, 300]), r.choice([.66, .69, .8, .82, .95]); v = vf * 3e8; Lu = float(sig(Z / v * 1e6, 3)); Cp = float(sig(1 / (Z * v) * 1e12, 3)); x = math.sqrt(Lu * 1e-6 / (Cp * 1e-12)); k = r.random() < .6
    if k: return N(r"A line has \(L=‹Lu›\ \mathrm{\mu H/m}\) and \(C=‹Cp›\) pF/m. Find its characteristic impedance.", x, [x / 2, 2 * x, x / 10, Lu / Cp * 1e6 if abs(Lu / Cp * 1e6 / x - 1) > .05 else x * 3], r"\Omega", r"\(Z_0=\sqrt{\frac LC}=\sqrt{\frac{‹Lu›\times10^{-6}}{‹Cp›\times10^{-12}}}=\)‹ANS›.", 3)
    y = 1 / math.sqrt(Lu * 1e-6 * Cp * 1e-12) / 1e8; return N(r"A line has \(L=‹Lu›\ \mathrm{\mu H/m}\) and \(C=‹Cp›\) pF/m. Find its velocity of propagation.", y, [3, y / 2, y * 1.5, y / 3], r"\times10^8\ m/s", r"\(v_p=\frac{1}{\sqrt{LC}}=\frac{1}{\sqrt{(‹Lu›\times10^{-6})(‹Cp›\times10^{-12})}}=\)‹ANS›.", 3)
@c.t(1)
def z0c(r):
    d = r.choice([.8, 1, 1.5, 2, 2.6, 3]); D = round(d * r.choice([2.5, 3, 3.6, 4, 4.6, 6]), 2); e = r.choice([1, 2.1, 2.26, 2.3]); v = 138 / math.sqrt(e) * math.log10(D / d)
    return N(r"A coaxial cable has an inner conductor of ‹d› mm diameter, a shield of ‹D› mm inside diameter and \(\varepsilon_r=‹e›\). Find \(Z_0\).", v, [276 / math.sqrt(e) * math.log10(D / d), 138 / e * math.log10(D / d) if e > 1 else v * 1.5, 138 / math.sqrt(e) * math.log(D / d), v / 2], r"\Omega", r"\(Z_0=\frac{138}{\sqrt{‹e›}}\log_{10}\frac{‹D›}{‹d›}=\)‹ANS›.")
@c.t(1)
def z0t(r):
    rr, D = r.choice([.5, .8, 1, 1.5, 2]), r.choice([10, 15, 20, 30, 50, 100, 150]); v = 276 * math.log10(D / rr)
    return N(r"An open-wire line in air has conductors of ‹rr› mm radius, ‹D› mm apart (centre to centre). Find \(Z_0\).", v, [138 * math.log10(D / rr), 276 * math.log10(D / (2 * rr)), 276 * math.log(D / rr), v * 1.5], r"\Omega", r"\(Z_0=276\log_{10}\frac{‹D›}{‹rr›}=\)‹ANS›.")
@c.t(1)
def mstr(r):
    e, h, w, t = r.choice([2.2, 3.6, 4.4, 4.7]), r.choice([.8, 1.5, 1.6]), r.choice([.8, 1.2, 1.5, 2, 2.5, 3]), r.choice([.035, .05]); v = 87 / math.sqrt(e + 1.41) * math.log(5.98 * h / (.8 * w + t))
    return N(r"A microstrip has \(w=‹w›\) mm, \(t=‹t›\) mm, \(h=‹h›\) mm and \(\varepsilon_r=‹e›\). Find \(Z_0\).", v, [87 / math.sqrt(e) * math.log(5.98 * h / (.8 * w + t)) if e < 4 else v * .7, 87 / math.sqrt(e + 1.41) * math.log10(5.98 * h / (.8 * w + t)), v / 2, v * 1.5], r"\Omega", r"\(Z_0=\frac{87}{\sqrt{‹e›+1.41}}\ln\frac{5.98(‹h›)}{0.8(‹w›)+‹t›}=\)‹ANS›.")
@c.t(1)
def vfq(r):
    e = r.choice([1.5, 1.8, 2.1, 2.26, 2.5, 3, 4]); k = r.random() < .5; v = 1 / math.sqrt(e) if k else 3 / math.sqrt(e)
    return N(r"The insulation of a cable has \(\varepsilon_r=‹e›\). Find its ‹'velocity factor' if k else 'velocity of propagation'›.", v, [1 / e if k else 3 / e, math.sqrt(e) if k else 3, v / 2, v * 1.3], "" if k else r"\times10^8\ m/s", r"\(V_f=\frac{1}{\sqrt{‹e›}}=\)‹ANS›." if k else r"\(v_p=\frac{3\times10^8}{\sqrt{‹e›}}=\)‹ANS›.")
@c.t(1)
def lenq(r):
    f, vf = r.choice([27, 50, 98, 144, 150, 220, 433, 460, 900]), r.choice([.66, .7, .8, .82, .95]); w, p = r.choice([("one quarter of a wavelength", 4), ("one half of a wavelength", 2), ("three eighths of a wavelength", 8 / 3)]); v = 300 / f * vf / p * 100
    return N(r"Find the length of cable (\(V_f=‹vf›\)) that is ‹w› long at ‹f› MHz.", v, [v / vf, v * 2, v / 2, 300 / f * vf * 100], "cm", r"\(\lambda_{line}=‹vf›\left(\frac{300}{‹f›}\right)=‹300/f*vf›\) m. The answer is ‹ANS›.")
@c.t(1)
def tenth(r):
    f = r.choice([.001, .06, 1, 10, 27, 100, 450, 900, 2400]); v = 30 / f; u = "m"
    return N(r"From about what length must a pair of wires be treated as a transmission line at \(‹f›\) MHz (use \(\lambda/10\) in air)?", v, [300 / f, 75 / f, 3 / f, 150 / f], u, r"\(\lambda=\frac{300}{‹f›}=‹300/f›\) m. \(\frac{\lambda}{10}=\)‹ANS›.")
@c.t(1)
def attn(r):
    P, a, l = r.choice([10, 25, 50, 100, 250, 1000]), r.choice([2.2, 3.6, 5.3, 6.6, 10]), r.choice([15, 20, 30, 45, 60, 80]); A = a * l / 100; k = r.random() < .6; v = P * 10 ** (-A / 10) if k else A
    return N(r"A \(‹P›\) W transmitter feeds \(‹l›\) m of cable with a loss of \(‹a›\) dB per 100 m. Find ‹'the power at the far end' if k else 'the total loss in decibels'›.", v, [P * 10 ** (-A / 20), P * 10 ** (-a / 10) if l != 100 else v / 2, P - v, P / (1 + A)] if k else [a * l, a, A / 2, a * 100 / l], "W" if k else "dB", r"\(A=‹a›\left(\frac{‹l›}{100}\right)=‹A›\) dB. " + (r"\(P_{out}=‹P›(10^{-‹A/10›})=\)‹ANS›." if k else "The answer is ‹ANS›."))
@c.t(1)
def tdl(r):
    l, vf = r.choice([5, 10, 20, 30, 50, 100]), r.choice([.66, .7, .8, .86]); f = r.choice([1, 2, 2.5, 5]); t = l / (vf * 3e8) * 1e9; k = r.random() < .6; v = t if k else 360 * f * 1e6 * t * 1e-9
    return N(r"A \(‹l›\) m cable has \(V_f=‹vf›\). Find ‹'its time delay' if k else 'the phase shift of a '+sci(f)+' MHz sine wave along it'›.", v, [l / 3e8 * 1e9, v * 2, v / 2, v * vf * vf] if k else [360 * f * 1e6 * l / 3e8, v / 2, v * 2, v / 6.283], "ns" if k else r"^\circ", r"\(t_d=\frac{‹l›}{‹vf›(3\times10^8)}=‹t›\) ns. " + ("The answer is ‹ANS›." if k else r"\(\theta=360^\circ ft_d=\)‹ANS›."))
@c.t(1)
def skn(r):
    f, u = r.choice([(60, "60 Hz"), (1e4, "10 kHz"), (1e6, "1 MHz"), (1e7, "10 MHz"), (1e8, "100 MHz"), (1e9, "1 GHz")]); s = 1 if f < 1e5 else 1e3; v = 66.1 / math.sqrt(f) * s
    return N(r"Find the skin depth of copper at ‹u›.", v, [v * 2, v / 2, v * math.sqrt(2), v / 10], "mm" if s == 1 else r"\mu m", r"\(\delta=\frac{66.1}{\sqrt{‹f›}}\) mm \(=\)‹ANS›.", 3)

# ---------------------------------------------------------------- M2
c.module(2, "Reflections, SWR and impedance matching", "Reflections & SWR", "Frenzel Ch. 13; Hayt Ch. 13", r"""
Find reflection coefficient, SWR, return loss and reflected power
Describe standing waves on open, shorted and mismatched lines
Use λ/4 and λ/2 sections as circuit elements
Match a load with a quarter-wave transformer or a stub
""", r"""
Reflection coefficient :: \Gamma=\frac{V_r}{V_i}=\frac{Z_L-Z_0}{Z_L+Z_0}
Standing-wave ratio :: \mathrm{SWR}=\frac{V_{max}}{V_{min}}=\frac{1+\lvert\Gamma\rvert}{1-\lvert\Gamma\rvert}
SWR of a resistive load :: \mathrm{SWR}=\frac{Z_L}{Z_0}\ \text{or}\ \frac{Z_0}{Z_L}\ \text{(the one above 1)}
Reflection coefficient from SWR :: \lvert\Gamma\rvert=\frac{\mathrm{SWR}-1}{\mathrm{SWR}+1}
Reflected and absorbed power :: P_r=\lvert\Gamma\rvert^2P_i,\qquad P_L=\left(1-\lvert\Gamma\rvert^2\right)P_i
SWR from power :: \mathrm{SWR}=\frac{1+\sqrt{P_r/P_f}}{1-\sqrt{P_r/P_f}}
Return loss :: \mathrm{RL}=-20\log_{10}\lvert\Gamma\rvert\ \mathrm{dB}
Mismatch loss :: \mathrm{ML}=-10\log_{10}\left(1-\lvert\Gamma\rvert^2\right)\ \mathrm{dB}
Input impedance of a lossless line :: Z_{in}=Z_0\,\frac{Z_L+jZ_0\tan\beta\ell}{Z_0+jZ_L\tan\beta\ell},\qquad\beta\ell=360^\circ\frac{\ell}{\lambda}
Shorted and open lines :: Z_{sc}=jZ_0\tan\beta\ell,\qquad Z_{oc}=-jZ_0\cot\beta\ell
Impedance from two tests :: Z_0=\sqrt{Z_{sc}Z_{oc}}
Quarter-wave transformer :: Z_Q=\sqrt{Z_0Z_L}
Distance to a fault (TDR) :: d=\frac{v_p\,t}{2}
""", r"""
When a wave reaches a load that is not equal to \(Z_0\), part of it goes back. The forward and the returning waves add up, and a pattern of high and low voltage stands still on the line: **standing waves**.

# 2.1 How much comes back?
@Reflection coefficient
| Load | Γ | SWR
| matched, Z_L = Z₀ | 0 | 1
| short, Z_L = 0 | −1 | ∞
| open, Z_L = ∞ | +1 | ∞
| pure reactance | size 1 | ∞
@Standing-wave ratio
@SWR of a resistive load
@Reflection coefficient from SWR
!standing | Voltage along the line for a matched, a shorted and a mismatched load. | 560
The voltage highs repeat every **λ/2**, and a high and the next low are **λ/4** apart. At a voltage high the current is low.
@Reflected and absorbed power
@SWR from power
@Return loss
@Mismatch loss
ex: an antenna that does not match
A 75 Ω antenna is on a 50 Ω line. The forward power is 20 W.
$ \Gamma&=\frac{75-50}{75+50}=0.2,\qquad\mathrm{SWR}=\frac{75}{50}=1.5
$ P_r&=0.2^2(20)=0.8\ \mathrm W
$ \mathrm{RL}&=-20\log_{10}0.2=13.98\ \mathrm{dB}
ans: 0.8 W comes back and 19.2 W goes into the antenna
Bad effects of a high SWR: less power in the load, more loss in the cable, voltage highs that may break the insulation, and heat in the transmitter.

# 2.2 Lines as circuit elements
@Input impedance of a lossless line
where: \beta\ell = electrical length (degrees) ; \ell = length of the line ; \lambda = wavelength **on the line**
@Shorted and open lines
| Length | Shorted line looks like | Open line looks like
| less than λ/4 | an inductor | a capacitor
| λ/4 | an open (parallel resonance) | a short (series resonance)
| λ/4 to λ/2 | a capacitor | an inductor
| λ/2 | a short | an open
Two rules to remember: a **λ/2** line repeats the load, and a **λ/4** line inverts it (\(Z_{in}=Z_0^2/Z_L\)).
Two easy measurements give \(Z_0\) of any line.
@Impedance from two tests

# 2.3 Matching
**Quarter-wave transformer (Q section).** It works for a resistive load and at one frequency (and its odd multiples).
@Quarter-wave transformer
where: Z_Q = characteristic impedance of the λ/4 piece ; Z_0 = impedance to be matched ; Z_L = load resistance
**Stub.** A short piece of shorted or open line is put in parallel with the main line. At the right place its reactance cancels that of the load. A shorted stub is preferred, because an open end radiates. Module 3 shows how to find it on the Smith chart.
**Other ways**: L, T and π networks, transformers and baluns.
ex: a Q section
Match a 50 Ω line to a 172 Ω antenna.
$ Z_Q&=\sqrt{50(172)}=92.74\ \Omega
ans: 93 Ω cable (RG-62) will do

# 2.4 Finding faults
A **time-domain reflectometer** (TDR) sends a pulse and times the echo.
@Distance to a fault (TDR)
A positive echo means an open or a high impedance; a negative echo means a short.
ex: a broken cable
The echo returns after 0.4 μs on cable with V_f = 0.66.
$ d&=\frac{0.66(3\times10^8)(0.4\times10^{-6})}{2}=39.6\ \mathrm m
ans: 39.6 m away; the time counts both ways

tip: Key ideas
- Γ = 0 and SWR = 1 mean a perfect match.
- Highs are λ/2 apart; a high and a low λ/4.
- λ/2 repeats, λ/4 inverts.
- Reflected power uses Γ squared.

trap:
- Getting an SWR below 1. Turn the ratio over.
- Using Γ in place of Γ² for power.
- Forgetting the 2 in the TDR formula.
- Using the free-space wavelength for a piece of cable.
""", r"""
What is the SWR of a perfectly matched line? :: 1 :: 0 :: Infinity :: 50 :: There are no standing waves.
What is the reflection coefficient at a short circuit? :: −1 :: +1 :: 0 :: Infinity :: The voltage must be zero there.
The distance between two neighbouring voltage maxima on a line is :: λ/2 :: λ/4 :: λ :: 2λ :: A maximum and the next minimum are λ/4 apart.
A shorted quarter-wave line looks at its input like :: an open circuit :: a short circuit :: a 50 Ω resistor :: a small capacitor :: It acts as a parallel resonant circuit.
A half-wave line has an input impedance equal to :: its load :: its Z₀ always :: zero :: infinity :: It repeats the load.
A shorted line shorter than λ/4 acts as :: an inductor :: a capacitor :: a resistor :: an open :: \(Z_{sc}=jZ_0\tan\beta\ell\) is positive.
At a voltage maximum on a mismatched line the current is :: at its minimum :: at its maximum :: zero always :: equal to the voltage :: The two patterns are λ/4 apart.
Why is a shorted stub preferred to an open one? :: An open end radiates :: A short has less inductance :: It has a higher Z₀ :: It works at all frequencies :: It is also easier to adjust.
A quarter-wave matching section works properly :: at one frequency and its odd multiples :: at all frequencies :: only at dc :: only for a capacitive load :: Its length is λ/4 only there.
Which load gives an infinite SWR? :: A pure reactance :: 75 Ω on a 50 Ω line :: A matched load :: 25 Ω on a 50 Ω line :: It cannot take in any power.
A high return loss in decibels means :: a good match :: a poor match :: a long line :: a high SWR :: Little power returns.
An instrument that finds a cable fault by timing an echo is a :: TDR :: VNA :: wattmeter :: balun :: Time-domain reflectometer.
A high SWR can damage a transmitter because :: reflected power returns to it :: the frequency changes :: the cable gets shorter :: the antenna radiates more :: Voltage highs may also break down the insulation.
In a TDR test, an echo with the opposite polarity shows :: a short or low impedance :: an open end :: a perfect match :: a longer cable :: Γ is negative.
""")

@c.t(2)
def gma(r):
    Z0, ZL = r.choice([50, 75, 100, 300]), r.choice([10, 20, 25, 30, 40, 60, 75, 100, 120, 150, 200, 300, 450])
    if ZL == Z0: return gma(r)
    g = gam(ZL, Z0); k = r.choice([0, 1]); v = [g, swr(g)][k]
    return N(r"A \(‹Z0›\ \Omega\) line ends in a \(‹ZL›\ \Omega\) resistor. Find the ‹['reflection coefficient','SWR'][k]›.", v, [[-g, ZL / Z0 if abs(ZL / Z0 - g) > .05 else 2 * g, g / 2, g * g if abs(g * g - g) > .03 else .9], [1 / v, (1 + g * g) / (1 - g * g), v * 2, v + 1]][k], "", [r"\(\Gamma=\frac{‹ZL›-‹Z0›}{‹ZL›+‹Z0›}=\)‹ANS›.", r"\(\mathrm{SWR}=\frac{‹max(ZL,Z0)›}{‹min(ZL,Z0)›}=\)‹ANS›."][k])
@c.t(2)
def gcx(r):
    Z0, ZL = r.choice([50, 75, 100, 300]), complex(r.choice([20, 25, 40, 50, 60, 80, 100, 150]), r.choice([-100, -60, -40, -25, 25, 30, 50, 75, 100])); g = abs(gam(ZL, Z0)); k = r.random() < .5; v = g if k else swr(g)
    return N(r"A lossless \(‹Z0›\ \Omega\) line ends in \(‹ZL›\ \Omega\). Find ‹chr(92)+'(\\lvert\\Gamma\\rvert'+chr(92)+')' if k else 'the SWR'›.", v, [abs(ZL) / Z0 if abs(abs(ZL) / Z0 - g) > .05 else g / 2, abs(ZL.real - Z0) / (ZL.real + Z0) + .01, g * g, min(.98, g * 1.4)] if k else [max(abs(ZL) / Z0, Z0 / abs(ZL)) + .02, 1 / v, v / 2 if v > 2.2 else v + 2, v * 1.5], "", r"\(\lvert\Gamma\rvert=\left\lvert\frac{‹ZL-Z0›}{‹ZL+Z0›}\right\rvert=‹g›\). " + ("The answer is ‹ANS›." if k else r"\(\mathrm{SWR}=\frac{1+‹g›}{1-‹g›}=\)‹ANS›."))
@c.t(2)
def swv(r):
    a = r.choice([20, 24, 36, 52, 60, 80, 100]); b = r.choice([8, 10, 15, 17, 18]); s = a / b; k = r.random() < .5; v = s if k else (s - 1) / (s + 1)
    return N(r"The voltage along a line has highs of ‹a› V and lows of ‹b› V. Find the ‹'SWR' if k else 'size of the reflection coefficient'›.", v, [b / a if k else s, (a - b) / (a + b) if k else b / a, (a + b) / (a - b), v / 2], "", r"\(\mathrm{SWR}=\frac{‹a›}{‹b›}=‹s›\). " + ("The answer is ‹ANS›." if k else r"\(\lvert\Gamma\rvert=\frac{‹a›-‹b›}{‹a›+‹b›}=\)‹ANS›."))
@c.t(2)
def prf(r):
    s, P = r.choice([1.2, 1.5, 2, 2.5, 3, 4, 5]), r.choice([10, 25, 50, 100, 250]); g = (s - 1) / (s + 1); k = r.random() < .5; v = g * g * P if k else (1 - g * g) * P
    return N(r"The SWR on a line is \(‹s›\) and the forward power is ‹P› W. Find the power ‹'reflected by' if k else 'taken in by'› the load.", v, [(1 - g * g) * P if k else g * g * P, g * P if k else (1 - g) * P, P / s, P], "W", r"\(\lvert\Gamma\rvert=\frac{‹s›-1}{‹s›+1}=‹g›\). " + (r"\(P_r=(‹g›)^2(‹P›)=\)‹ANS›." if k else r"\(P_L=[1-(‹g›)^2](‹P›)=\)‹ANS›."))
@c.t(2)
def spw(r):
    f, q = r.choice([(100, 1), (100, 4), (50, 2), (50, 8), (20, 5), (100, 16), (40, 10), (25, 1)]); g = math.sqrt(q / f); v = swr(g)
    return N(r"A wattmeter on a line reads ‹f› W forward and ‹q› W reflected. Find the SWR.", v, [(1 + q / f) / (1 - q / f), f / q if f / q < 30 else 1 + g, 1 / v, v + 1], "", r"\(\sqrt{\frac{P_r}{P_f}}=\sqrt{\frac{‹q›}{‹f›}}=‹g›\). \(\mathrm{SWR}=\frac{1+‹g›}{1-‹g›}=\)‹ANS›.")
@c.t(2)
def rlq(r):
    k = r.random() < .5
    if k: g = r.choice([.05, .1, .2, .25, .333, .5]); v = -20 * math.log10(g); return N(r"Find the return loss when \(\lvert\Gamma\rvert=‹g›\).", v, [v / 2, -10 * math.log10(1 - g * g), v + 6.02, 100 * g], "dB", r"\(\mathrm{RL}=-20\log_{10}‹g›=\)‹ANS›.")
    d = r.choice([6, 10, 14, 15, 20, 26, 30]); g = 10 ** (-d / 20); v = swr(g); return N(r"An antenna has a return loss of ‹d› dB. Find its SWR.", v, [swr(10 ** (-d / 10)), 1 / g if 1 / g < 40 else 9, v + .5, v * 2], "", r"\(\lvert\Gamma\rvert=10^{-‹d›/20}=‹g›\). \(\mathrm{SWR}=\frac{1+‹g›}{1-‹g›}=\)‹ANS›.")
@c.t(2)
def lam8(r):
    Z0, ZL = r.choice([50, 75, 100]), r.choice([25, 30, 100, 150, 200]); d, t = r.choice([(r"\lambda/8", 45), (r"\lambda/6", 60), (r"\lambda/12", 30), (r"3\lambda/8", 135), (r"\lambda/3", 120)])
    if ZL == Z0: ZL = 2 * Z0
    z = zl(Z0, ZL, t); return Mc(r"A lossless \(‹Z0›\ \Omega\) line is \(‹d›\) long and ends in \(‹ZL›\ \Omega\). Find its input impedance.", [om(z), om(z.conjugate()), om(complex(ZL)), om(complex(Z0 ** 2 / ZL)), om(z * 1.5)], r"\(\beta\ell=‹t›^\circ\) and \(\tan\beta\ell=‹math.tan(rad(t))›\). Put these into \(Z_{in}=Z_0\frac{Z_L+jZ_0\tan\beta\ell}{Z_0+jZ_L\tan\beta\ell}\).")
@c.t(2)
def qwi(r):
    Z0, ZL = r.choice([50, 75, 100, 300]), r.choice([20, 25, 30, 60, 100, 150, 200, 450]); q = r.random() < .65; v = Z0 ** 2 / ZL if q else ZL
    if abs(Z0 - ZL) < 1: return qwi(r)
    return N(r"A ‹'quarter' if q else 'half'›-wave piece of \(‹Z0›\ \Omega\) lossless line ends in \(‹ZL›\ \Omega\). What does it look like at its input?", v, [ZL if q else Z0 ** 2 / ZL, Z0, math.sqrt(Z0 * ZL), (Z0 + ZL) / 2 * 1.3], r"\Omega", r"A λ/4 line inverts the load. \(Z_{in}=\frac{Z_0^2}{Z_L}=\frac{‹Z0›^2}{‹ZL›}=\)‹ANS›." if q else "A λ/2 line repeats the load: ‹ANS›.")
@c.t(2)
def stx(r):
    Z0, l, s = r.choice([50, 75, 100, 300]), r.choice([.05, .08, .1, .125, .15, .2]), r.random() < .6; t = math.tan(rad(360 * l)); v = Z0 * t if s else -Z0 / t
    return N(r"A \(‹Z0›\ \Omega\) lossless stub, \(‹l›\lambda\) long, is ‹'shorted' if s else 'open'› at its far end. Find its input reactance.", v, [-v, Z0 / t if s else -Z0 * t, Z0 * math.sin(rad(360 * l)) * (1 if s else -1), v / 2], r"\Omega", r"\(\beta\ell=360^\circ(‹l›)=‹360*l›^\circ\). " + (r"\(X=Z_0\tan\beta\ell=\)‹ANS›, inductive." if s else r"\(X=-Z_0\cot\beta\ell=\)‹ANS›, capacitive."))
@c.t(2)
def scoc(r):
    a, b = r.choice([(20, 125), (25, 100), (50, 112.5), (60, 93.75), (36, 100), (40, 62.5), (90, 250), (30, 83.33)]); v = math.sqrt(a * b)
    return N(r"The input of a line measures \(j‹a›\ \Omega\) with the far end shorted and \(-j‹b›\ \Omega\) with it open. Find \(Z_0\).", v, [(a + b) / 2, b - a, a * b / (a + b), 2 * v], r"\Omega", r"\(Z_0=\sqrt{Z_{sc}Z_{oc}}=\sqrt{(j‹a›)(-j‹b›)}=\)‹ANS›.")
@c.t(2)
def qsec(r):
    a, b = r.choice([(50, 172), (50, 100), (50, 300), (75, 300), (50, 73), (75, 120), (50, 12.5), (300, 73), (50, 200)]); f, vf = r.choice([100, 150, 220, 460, 900]), r.choice([.66, .8, .86]); k = r.random() < .6; v = math.sqrt(a * b) if k else 300 / f / 4 * vf * 100
    return N(r"A λ/4 section must match a \(‹a›\ \Omega\) line to a \(‹b›\ \Omega\) load at ‹f› MHz. Its cable has \(V_f=‹vf›\). Find its ‹'characteristic impedance' if k else 'length'›.", v, [(a + b) / 2, a * b / (a + b), abs(a - b), 2 * v] if k else [v / vf, 2 * v, v * 4, v / 2], r"\Omega" if k else "cm", r"\(Z_Q=\sqrt{‹a›(‹b›)}=\)‹ANS›." if k else r"\(\ell=\frac{‹vf›}{4}\left(\frac{300}{‹f›}\right)=\)‹ANS›.")
@c.t(2)
def tdr(r):
    vf, t = r.choice([.66, .7, .8, .82, .95]), r.choice([.05, .1, .2, .35, .5, .8, 1.2]); v = vf * 300 * t / 2
    return N(r"A TDR sees an echo \(‹t›\ \mathrm{\mu s}\) after its pulse on cable with \(V_f=‹vf›\). How far away is the fault?", v, [2 * v, v / vf, v / 2, v * vf], "m", r"\(d=\frac{v_pt}{2}=\frac{‹vf›(3\times10^8)(‹t›\times10^{-6})}{2}=\)‹ANS›.")

# ---------------------------------------------------------------- M3
c.module(3, "The Smith chart", "Smith chart", "Frenzel Ch. 13; Hayt Ch. 13", r"""
Normalize an impedance and find it on the chart
Read the reflection coefficient, SWR and admittance from the chart
Move along a line and find its input impedance
Design a single-stub match
""", r"""
Normalized impedance :: z=\frac{Z}{Z_0}=r+jx,\qquad Z=z\,Z_0
Reflection coefficient on the chart :: \Gamma=\frac{z-1}{z+1}=\lvert\Gamma\rvert\angle\theta
Impedance from the reflection coefficient :: z=\frac{1+\Gamma}{1-\Gamma}
Normalized admittance :: y=\frac1z=g+jb,\qquad Y=\frac{y}{Z_0}
Constant-SWR circle :: r_{max}=\mathrm{SWR},\qquad r_{min}=\frac{1}{\mathrm{SWR}}
Resistance and reactance circles :: r:\ \text{centre }\left(\tfrac{r}{r+1},0\right),\ \text{radius }\tfrac{1}{r+1},\qquad x:\ \text{centre }\left(1,\tfrac1x\right),\ \text{radius }\tfrac1{\lvert x\rvert}
Moving along the line :: \theta_{in}=\theta_L-720^\circ\,\frac{\ell}{\lambda}
Distance to the first voltage maximum :: \ell_{max}=\frac{\theta_L}{720^\circ}\lambda\quad(0\le\theta_L\lt360^\circ)
Single-stub condition :: y_{line}=1+jb\ \Rightarrow\ y_{stub}=-jb
Shorted stub length :: b_{stub}=-\cot\beta\ell,\qquad\ell=\frac{\lambda}{360^\circ}\cot^{-1}(-b_{stub})
""", r"""
The **Smith chart** (Phillip Smith, 1939) is a picture of all impedances with a positive resistance, bent into a circle. It turns the long formulas of module 2 into drawing and reading.

# 3.1 What the chart shows
The chart is really a plot of the **reflection coefficient**: the centre is Γ = 0 and the rim is |Γ| = 1.
!smith | The Smith chart with a load, its SWR circle and the direction of movement. | 480
- Circles that touch the right side: constant **resistance** r.
- Arcs that leave from the right side: constant **reactance** x. Upper half inductive (+), lower half capacitive (−).
- Horizontal line: pure resistance. **Left end** = short (0). **Centre** = matched (1). **Right end** = open (∞).
@Resistance and reactance circles

# 3.2 Normalize first
One chart serves every line, because the impedances are divided by \(Z_0\).
@Normalized impedance
ex: placing a load
Z_L = 75 + j50 Ω on a 50 Ω line.
$ z&=\frac{75+j50}{50}=1.5+j1
ans: follow the r = 1.5 circle to where it crosses the x = +1 arc

# 3.3 Read Γ and SWR
Draw a line from the centre to z. Its length (against the radius of the chart) is |Γ|, and its angle is θ.
@Reflection coefficient on the chart
@Impedance from the reflection coefficient
Draw a circle through z around the centre: the **SWR circle**. It cuts the horizontal line on the right at r = SWR.
@Constant-SWR circle
ex: from z to SWR
For z = 1.5 + j1:
$ \Gamma&=\frac{0.5+j1}{2.5+j1}=0.4152\angle41.6^\circ
$ \mathrm{SWR}&=\frac{1.4152}{0.5848}=2.42
ans: |Γ| = 0.415, SWR = 2.42

# 3.4 Admittance
Parallel parts are easier with admittance. On the chart, y is the point **opposite** z, on the same circle through the centre (half a turn, or λ/4).
@Normalized admittance

# 3.5 Moving along the line
Going away from the load does not change |Γ| on a lossless line; only the angle turns. So you go round the SWR circle.
- **Toward the generator**: clockwise.
- **Toward the load**: counterclockwise.
- **One full turn is λ/2**, because the wave goes there and back.
@Moving along the line
The voltage is greatest where the circle crosses the right half of the horizontal line, and least on the left half.
@Distance to the first voltage maximum
ex: input impedance
The load z = 1.5 + j1 is seen through 0.1λ of line. Find z_in.
$ \theta_{in}&=41.6^\circ-720^\circ(0.1)=-30.4^\circ
$ z_{in}&=\frac{1+0.4152\angle-30.4^\circ}{1-0.4152\angle-30.4^\circ}
$ &=1.815-j0.921
ans: Z_in = 50(1.815 − j0.921) = 90.8 − j46 Ω

# 3.6 Single-stub matching
1. Plot z and go to the opposite point, y.
2. Turn clockwise until the circle meets the **g = 1** circle. The angle gives the distance d to the stub.
3. There y = 1 + jb. The stub must give −jb.
4. On the rim, read the length of a shorted stub from the short-circuit point of the admittance chart (right end) to −jb.
@Single-stub condition
@Shorted stub length
!stub | A shorted stub in parallel with the line. | 480
ex: length of the stub
At the chosen place y = 1 + j0.9. Find the shorted stub.
$ b_{stub}&=-0.9\ \Rightarrow\ \cot\beta\ell=0.9
$ \beta\ell&=48.0^\circ\ \Rightarrow\ \ell=\frac{48.0}{360}\lambda=0.133\lambda
ans: a shorted stub 0.133λ long

tip: Key ideas
- Centre = match. Left = short. Right = open.
- Up = inductive, down = capacitive.
- Clockwise = toward the generator.
- Once around = λ/2.

trap:
- Forgetting to normalize, or to multiply by Z₀ at the end.
- Taking one turn as a full wavelength.
- Turning the wrong way.
- Using z in place of y for a parallel stub.
""", r"""
The centre of the Smith chart represents :: a matched load :: a short circuit :: an open circuit :: a pure reactance :: There z = 1 and Γ = 0.
The left end of the horizontal axis of an impedance Smith chart is :: a short circuit :: an open circuit :: a match :: an inductor :: There z = 0 and Γ = −1.
One full turn around the Smith chart equals a movement of :: λ/2 :: λ :: λ/4 :: 2λ :: The wave travels both ways, so the angle doubles.
Moving toward the generator on the Smith chart is :: clockwise :: counterclockwise :: outward :: toward the centre :: Toward the load is counterclockwise.
The upper half of an impedance Smith chart contains :: inductive impedances :: capacitive impedances :: pure resistances :: negative resistances :: The reactance is positive there.
Points at the same distance from the centre of the chart have the same :: SWR :: resistance :: reactance :: phase :: The circle around the centre is the SWR circle.
On the Smith chart, the admittance of a point z is found :: diametrically opposite z :: at the centre :: straight above z :: on the rim :: Half a turn is λ/4, which inverts z.
Before you plot an impedance, you must :: divide it by Z₀ :: multiply it by Z₀ :: change it to decibels :: take its square root :: This is normalization.
The SWR can be read where the SWR circle crosses :: the right side of the horizontal axis :: the top of the chart :: the left end :: the rim :: There r equals the SWR.
A pure reactance lies on :: the rim of the chart :: the centre :: the horizontal axis :: the r = 1 circle :: All its power is reflected: |Γ| = 1.
In single-stub matching, the stub is placed where the normalized admittance is :: 1 + jb :: 0 + jb :: r + j0 :: infinite :: The stub then cancels jb.
The Smith chart is a plot of the :: reflection coefficient :: power :: attenuation :: frequency :: With impedance lines drawn over it.
Along a lossless line, the point on the Smith chart moves on :: a circle around the centre :: a straight line :: a constant-resistance circle :: a spiral outward :: With loss it spirals slowly inward.
""")

def rz(r): return complex(r.choice([.2, .3, .4, .5, .6, .8, 1, 1.2, 1.5, 2, 2.5]), r.choice([-2, -1.5, -1.2, -1, -.8, -.6, -.4, .4, .5, .6, .8, 1, 1.4, 1.6, 2]))
zt = lambda z: L(sci(clean(z)))
@c.t(3)
def norm(r):
    Z0 = r.choice([50, 75, 100, 300]); z = rz(r); Z = z * Z0; k = r.random() < .5
    if k: return Mc(r"Normalize \(‹Z›\ \Omega\) for a \(‹Z0›\ \Omega\) line.", [zt(z), zt(z.conjugate()), zt(1 / z), zt(z * 2), zt(complex(z.imag, z.real))], r"\(z=\frac{‹Z›}{‹Z0›}\), which is ‹zt(z)›.")
    return Mc(r"A point on the Smith chart reads \(z=‹z›\) for a \(‹Z0›\ \Omega\) line. Find the impedance.", [om(Z), om(Z.conjugate()), om(z / Z0 * 1e3), om(Z / 2), om(Z0 / z)], r"\(Z=zZ_0=(‹z›)(‹Z0›)\), which is ‹om(Z)›.")
@c.t(3)
def admt(r):
    z = rz(r); y = 1 / z; return Mc(r"A normalized impedance is \(z=‹z›\). Find the normalized admittance (the opposite point on the chart).", [zt(y), zt(y.conjugate()), zt(-z), zt(complex(1 / z.real, 1 / z.imag)), zt(y / 2)], r"\(y=\frac1z=\frac{‹z.conjugate()›}{‹abs(z)**2›}\), which is ‹zt(y)›.")
@c.t(3)
def gsm(r):
    z = rz(r); g = (z - 1) / (z + 1); k = r.choice([0, 1, 2]); v = [abs(g), dg_(g), swr(g)][k]
    return N(r"The normalized load is \(z=‹z›\). Find the ‹['size of the reflection coefficient','angle of the reflection coefficient','SWR'][k]›.", v, [[abs(z) if abs(abs(z) - v) > .05 else v / 2, v * v, v / 2, min(.97, 1.3 * v)], [-v, math.degrees(cmath.phase(z)) if abs(math.degrees(cmath.phase(z)) - v) > 5 else v / 2, v / 2, 180 - v if abs(180 - 2 * v) > 6 else v / 3], [abs(z) + 1.02 if abs(abs(z) + 1.02 - v) > .1 else v + 1, 1 / v, v / 2 if v > 2.2 else v + 2, v * 1.5]][k], ["", r"^\circ", ""][k], r"\(\Gamma=\frac{z-1}{z+1}=\frac{‹z-1›}{‹z+1›}=‹abs(g)›\angle‹dg_(g)›^\circ\). " + ("The answer is ‹ANS›." if k < 2 else r"\(\mathrm{SWR}=\frac{1+‹abs(g)›}{1-‹abs(g)›}=\)‹ANS›."))
def dg_(z): return math.degrees(cmath.phase(z))
@c.t(3)
def ztog(r):
    m, a = r.choice([.2, .3, .4, .5, .6]), r.choice([-150, -120, -90, -60, -45, 30, 45, 60, 90, 120, 135]); g = cmath.rect(m, rad(a)); z = (1 + g) / (1 - g)
    return Mc(r"Find the normalized impedance at the point where \(\Gamma=‹m›\angle‹a›^\circ\).", [zt(z), zt(z.conjugate()), zt(1 / z), zt(z / 2), zt(z + .5)], r"\(z=\frac{1+\Gamma}{1-\Gamma}=\frac{‹clean(1+g)›}{‹clean(1-g)›}\), which is ‹zt(z)›.")
@c.t(3)
def movz(r):
    z = rz(r); l = r.choice([.05, .1, .125, .15, .2, .3, .35]); w = zl(1, z, 360 * l); u = zl(1, z, -360 * l); g = (z - 1) / (z + 1)
    return Mc(r"The load \(z=‹z›\) is at the end of \(‹l›\lambda\) of lossless line. Use the Smith chart to find \(z_{in}\).", [zt(w), zt(u), zt(w.conjugate()) if abs(w.conjugate() - u) > .05 else zt(w + .4), zt(1 / z), zt(z)], r"\(\Gamma_L=‹abs(g)›\angle‹dg_(g)›^\circ\). Stay on the same circle and turn clockwise by \(720^\circ(‹l›)=‹720*l›^\circ\). There \(z_{in}\) is ‹zt(w)›.")
@c.t(3)
def rot(r):
    l = r.choice([.05, .08, .1, .125, .15, .2, .25, .3, .4]); k = r.random() < .6; v = 720 * l if k else l
    return N((r"How far do you turn on the Smith chart when you move \(‹l›\lambda\) along the line?" if k else r"A turn of \(‹720*l›^\circ\) on the Smith chart is what distance along the line, in wavelengths?"), v, [360 * l, 180 * l, 1440 * l, 90 * l] if k else [2 * l, l / 2, 4 * l, l * 1.5], r"^\circ" if k else "", r"One turn (360°) is λ/2, so 720° is one λ. \(720^\circ(‹l›)=\)‹ANS›." if k else r"\(\frac{‹720*l›^\circ}{720^\circ}=\)‹ANS› wavelength.")
@c.t(3)
def vmx(r):
    z = rz(r); g = (z - 1) / (z + 1); t = dg_(g) % 360; k = r.random() < .5; v = t / 720 if k else ((t - 180) % 360) / 720
    if v < .012: return vmx(r)
    return N(r"The normalized load is \(z=‹z›\). How far from the load, in wavelengths, is the first voltage ‹'maximum' if k else 'minimum'›?", v, [((t - 180) % 360) / 720 if k else t / 720, .5 - v if abs(.5 - 2 * v) > .02 else v / 2, 2 * v, v + .25 if v < .25 else v - .2], "", r"\(\Gamma_L=‹abs(g)›\angle‹t›^\circ\). Turn clockwise to ‹'the right' if k else 'the left'› side of the horizontal axis, \(‹v*720›^\circ\). \(\frac{‹v*720›}{720}=\)‹ANS›.", 3)
@c.t(3)
def rmx(r):
    s, Z0 = r.choice([1.5, 2, 2.4, 3, 4, 5]), r.choice([50, 75, 100, 300]); k = r.random() < .5; v = Z0 * s if k else Z0 / s
    return N(r"The SWR on a \(‹Z0›\ \Omega\) line is \(‹s›\). What is the impedance at a voltage ‹'maximum' if k else 'minimum'›?", v, [Z0 / s if k else Z0 * s, Z0, Z0 * math.sqrt(s), v / 2], r"\Omega", r"The SWR circle crosses the axis at \(r=‹'‹s›' if k else '1/‹s›'›\). ".replace("‹'‹s›' if k else '1/‹s›'›", "‹s if k else 1/s›") + r"\(Z=‹Z0›(‹s if k else 1/s›)=\)‹ANS›.")
@c.t(3)
def stubl(r):
    b = r.choice([-2, -1.5, -1.2, -.9, -.7, -.5, .5, .7, .9, 1.2, 1.5, 2]); t = math.degrees(math.atan2(1, b)) if b > 0 else math.degrees(math.atan2(1, b)); v = t / 360
    return N(r"At the place of the stub the line admittance is \(y=1‹'+' if b>0 else '-'›j‹abs(b)›\). Find the length of the shorted parallel stub, in wavelengths.", v, [abs(.25 - v) if abs(abs(.25 - v) - v) > .01 else v + .1, .5 - v, v / 2, v + .25 if v < .25 else v - .15], "", r"The stub must give \(-j(‹b›)\). \(-\cot\beta\ell=‹-b›\), so \(\beta\ell=‹t›^\circ\). \(\ell=\frac{‹t›}{360}\lambda\), or ‹ANS› wavelength.", 3)
@c.t(3)
def chr_(r):
    q, a, w = r.choice([("z = 1", "The centre of the chart", ["The left end of the axis", "The right end of the axis", "The top of the rim"]), ("z = 0", "The left end of the axis", ["The centre of the chart", "The right end of the axis", "The bottom of the rim"]), ("z = ∞", "The right end of the axis", ["The left end of the axis", "The centre of the chart", "The top of the rim"]), ("z = +j1", "The top of the rim", ["The bottom of the rim", "The centre of the chart", "The right end of the axis"]), ("z = −j1", "The bottom of the rim", ["The top of the rim", "The left end of the axis", "The centre of the chart"])])
    return Mc("Where is ‹q› on an impedance Smith chart?", [a, *w], "Γ = (z − 1)/(z + 1) gives the place: ‹a[0].lower()+a[1:]›.")

# ---------------------------------------------------------------- M4
c.module(4, "Radio wave propagation modes", "Propagation", "Frenzel Ch. 14; Tomasi: Microwave Radio Communications", r"""
Name the frequency bands and the way each one travels
Explain ground waves, sky waves and space waves
Use the critical frequency, MUF, OWF and skip distance
Find the radio horizon and the clearance of a microwave path
""", r"""
Wavelength :: \lambda=\frac{300}{f_{\mathrm{MHz}}}\ \mathrm m
Snell's law :: n_1\sin\theta_1=n_2\sin\theta_2
Refractive index of the ionosphere :: n=\sqrt{1-\frac{81N}{f^2}}
Critical frequency :: f_c=9\sqrt{N_{max}}
Maximum usable frequency (secant law) :: \mathrm{MUF}=\frac{f_c}{\cos\theta_i}=f_c\sec\theta_i
Optimum working frequency :: \mathrm{OWF}=0.85\,\mathrm{MUF}
Skip distance, flat earth :: d_{skip}=2h_v\sqrt{\left(\frac{\mathrm{MUF}}{f_c}\right)^2-1}
Virtual height :: h_v=\frac{c\,t}{2}
Radio horizon, metric :: d=\sqrt{17h_t}+\sqrt{17h_r}\quad(d\ \mathrm{km},\ h\ \mathrm m)
Radio horizon, English units :: d=\sqrt{2h_t}+\sqrt{2h_r}\quad(d\ \mathrm{mi},\ h\ \mathrm{ft})
Fresnel zone radius :: H_n=\sqrt{\frac{n\lambda d_1(d-d_1)}{d}}
Path difference of a reflected wave :: \Delta d\approx\frac{2h_th_r}{d}
Doppler shift :: \Delta f=\frac{v}{\lambda}\cos\theta
""", r"""
A radio wave can go along the ground, bounce back from the upper air, or go straight. The frequency decides which.

# 4.1 Bands
@Wavelength
| Band | Frequency | Main path | Use
| VLF, LF | 3 to 300 kHz | ground | submarines, navigation
| MF | 0.3 to 3 MHz | ground by day, sky by night | AM broadcast
| HF | 3 to 30 MHz | sky | shortwave, amateur, ships
| VHF | 30 to 300 MHz | space (line of sight) | FM, TV, aircraft
| UHF | 0.3 to 3 GHz | space | phones, TV, Wi-Fi
| SHF | 3 to 30 GHz | space | microwave links, satellites
| EHF | 30 to 300 GHz | space, short | radar, 5G
!modes | Ground, sky and space waves. | 620

# 4.2 What can happen to a wave
- **Reflection**: it bounces from a surface that is large against λ.
- **Refraction**: it bends where the speed changes.
- **Diffraction**: it bends around edges, so a **shadow zone** still gets some signal (Huygens).
- **Scattering**: small objects send it in all directions.
@Snell's law

# 4.3 Ground waves
They follow the surface of the earth, best over **salt water** and at **low frequency**. They must be **vertically polarized**, because the earth shorts a horizontal electric field.

# 4.4 Sky waves
Ultraviolet light from the sun makes the **ionosphere**, with free electrons.
| Layer | Height | When | Effect
| D | 50 to 100 km | day only | absorbs MF and low HF
| E | 100 to 140 km | day, weak at night | refracts up to about 20 MHz
| F₁ | 140 to 250 km | day | joins F₂ at night
| F₂ | 250 to 400 km | day and night | the main layer for long distance
@Refractive index of the ionosphere
where: N = free electrons per cubic metre ; f = frequency (Hz)
@Critical frequency
where: f_c = highest frequency that comes back when sent straight **up** (Hz)
A slanted wave comes back at a higher frequency.
@Maximum usable frequency (secant law)
where: \theta_i = angle of incidence, measured from the vertical at the layer
@Optimum working frequency
The **virtual height** is where the wave seems to turn. It is measured with an ionosonde.
@Virtual height
The **skip distance** is the shortest distance at which a sky wave of a given frequency returns. Between the end of the ground wave and this point there is a **quiet (skip) zone**.
@Skip distance, flat earth
where: h_v = virtual height ; \mathrm{MUF} = the frequency in use
ex: a shortwave link
f_c = 8 MHz and the angle of incidence is 60°. Find the MUF, the OWF, and the skip distance for h_v = 300 km.
$ \mathrm{MUF}&=\frac{8}{\cos60^\circ}=16\ \mathrm{MHz},\qquad\mathrm{OWF}=0.85(16)=13.6\ \mathrm{MHz}
$ d_{skip}&=2(300)\sqrt{2^2-1}=1039\ \mathrm{km}
ans: 16 MHz, 13.6 MHz and 1039 km

# 4.5 Space waves
Above about 30 MHz the waves go straight through the ionosphere. The limit is the **horizon**. The air bends the waves down a little, so the **radio horizon** is about 4/3 of the optical horizon.
@Radio horizon, metric
@Radio horizon, English units
where: h_t,\ h_r = heights of the transmitting and receiving antennas
ex: a radio horizon
Antennas 60 m and 10 m high.
$ d&=\sqrt{17(60)}+\sqrt{17(10)}=31.94+13.04=44.98\ \mathrm{km}
ans: 45 km
The space around the straight line must also be free: at least **60% of the first Fresnel zone**.
@Fresnel zone radius
where: n = number of the zone ; d_1 = distance from one end ; d = length of the path (all in metres)
ex: clearance
6 GHz over 40 km. Find the first Fresnel radius at the middle.
$ H_1&=\sqrt{\frac{0.05(20\,000)(20\,000)}{40\,000}}=22.36\ \mathrm m
ans: 22.4 m; keep at least 13.4 m clear

# 4.6 Fading and other effects
A receiver gets the direct wave and a wave reflected from the ground. If they arrive in opposite phase, they cancel: **multipath fading**.
@Path difference of a reflected wave
- **Diversity** is the cure: two antennas (**space**), two frequencies (**frequency**), two polarizations or two paths.
- **Ducting**: a layer of warm air traps the wave and carries it far beyond the horizon.
- **Tropospheric scatter**: a small part returns from the lower air; works over 100 to 600 km with high power.
- **Rain** weakens signals above about 10 GHz.
@Doppler shift
where: v = speed of the vehicle (m/s) ; \theta = angle between the motion and the wave

tip: Key ideas
- Below 3 MHz: ground. 3 to 30 MHz: sky. Above 30 MHz: line of sight.
- D absorbs, F reflects.
- MUF = f_c / cos θ. OWF = 85% of MUF.
- Heights under the root, one root for each antenna.

trap:
- Adding the heights before taking the root.
- Measuring θ from the ground in the secant law. It is from the vertical.
- Mixing the metric and the English horizon formulas.
- Using km in the Fresnel formula without changing to metres.
""", r"""
At which frequencies do ground waves work best? :: Low and medium frequencies :: UHF :: SHF :: EHF :: Loss in the ground rises quickly above about 3 MHz.
Ground waves must be :: vertically polarized :: horizontally polarized :: circularly polarized :: unpolarized :: The earth shorts a horizontal electric field.
Which layer of the ionosphere is the most useful for long-distance HF at night? :: F :: D :: E :: The troposphere :: F₁ and F₂ join into one layer.
Which layer mainly absorbs medium-frequency waves in the daytime? :: D :: F₂ :: F₁ :: E :: It disappears at night, so AM stations are then heard far away.
The highest frequency that returns to earth when sent straight up is the :: critical frequency :: MUF :: OWF :: Doppler frequency :: For a slanted wave the limit is the MUF.
The optimum working frequency is ____ of the MUF. :: 85% :: 50% :: 100% :: 115% :: This leaves room for changes in the ionosphere.
Radio waves above about 30 MHz travel mainly as :: space waves (line of sight) :: ground waves :: sky waves :: surface waves :: They pass through the ionosphere.
The radio horizon is longer than the optical horizon because of :: refraction in the atmosphere :: diffraction by the sun :: reflection from the F layer :: ground conductivity :: The effective earth radius is 4/3 of the real one.
The bending of waves around an obstacle is :: diffraction :: refraction :: reflection :: absorption :: It explains the signal in shadow zones.
The area between the end of the ground wave and the first returning sky wave is the :: skip (quiet) zone :: Fresnel zone :: near field :: footprint :: No signal is heard there.
Sending the same signal over two separated antennas to fight fading is :: space diversity :: frequency diversity :: ducting :: multiplexing :: Both paths seldom fade together.
A layer of air that traps microwaves and carries them beyond the horizon is a :: duct :: skip zone :: Fresnel zone :: D layer :: It comes with a temperature inversion.
How much of the first Fresnel zone should be clear on a microwave path? :: At least 60% :: 10% :: Exactly 100% :: None :: Otherwise diffraction adds loss.
Rain attenuation becomes important above about :: 10 GHz :: 10 MHz :: 100 kHz :: 1 MHz :: The drops are then comparable to the wavelength.
""")

@c.t(4)
def bandq(r):
    B = {"LF": (30, 300, "kHz"), "MF": (300, 3000, "kHz"), "HF": (3, 30, "MHz"), "VHF": (30, 300, "MHz"), "UHF": (300, 3000, "MHz"), "SHF": (3, 30, "GHz")}; k = r.choice(list(B)); a, b, u = B[k]; f = r.choice([1.3, 2, 2.5, 3.5, 5, 7]) * a; o = r.sample([x for x in B if x != k], 3)
    return Mc(r"In which band is \(‹f›\) ‹u›?", [k, *o], "‹k› runs from ‹a› to ‹b› ‹u›.")
@c.t(4)
def fcr(r):
    n = r.choice([1e11, 2.5e11, 4e11, 6e11, 9e11, 1e12, 1.44e12, 2e12]); k = r.random() < .65; v = 9 * math.sqrt(n) / 1e6
    if k: return N(r"The greatest electron density of a layer is \(‹n›\) per m³. Find its critical frequency.", v, [math.sqrt(n) / 1e6, 81 * math.sqrt(n) / 1e6, v / 2, v * 1.41], "MHz", r"\(f_c=9\sqrt{‹n›}=\)‹ANS›.")
    f = float(sig(v, 3)); w = (f * 1e6 / 9) ** 2; return N(r"A layer has a critical frequency of \(‹f›\) MHz. Find its greatest electron density.", w, [w / 9, w * 81, w * 2, w / 2], "m^{-3}", r"\(N=\left(\frac{f_c}{9}\right)^2=\left(\frac{‹f›\times10^6}{9}\right)^2=\)‹ANS›.", 3)
@c.t(4)
def mufq(r):
    f, t = r.choice([4, 5, 6, 7.5, 8, 10, 12]), r.choice([20, 30, 40, 45, 50, 60, 65, 70, 75]); k = r.random() < .6; m = f / math.cos(rad(t)); v = m if k else .85 * m
    return N(r"The critical frequency is \(‹f›\) MHz and the angle of incidence (from the vertical) is ‹t›°. Find the ‹'maximum usable frequency' if k else 'optimum working frequency'›.", v, [f * math.cos(rad(t)) if k else .85 * f, f / math.sin(rad(t)) * (1 if k else .85) if abs(math.sin(rad(t)) - math.cos(rad(t))) > .05 else v * 1.4, f, (.85 if k else 1 / .85) * v], "MHz", r"\(\mathrm{MUF}=\frac{‹f›}{\cos‹t›^\circ}=‹m›\) MHz. " + ("The answer is ‹ANS›." if k else r"\(\mathrm{OWF}=0.85(‹m›)=\)‹ANS›."))
@c.t(4)
def skipq(r):
    h, fc, q = r.choice([100, 110, 250, 300, 350]), r.choice([5, 6, 8, 10]), r.choice([1.2, 1.5, 2, 2.5, 3]); f = fc * q; v = 2 * h * math.sqrt(q * q - 1)
    return N(r"A layer has a virtual height of ‹h› km and a critical frequency of ‹fc› MHz. Find the skip distance at \(‹f›\) MHz (flat earth).", v, [v / 2, 2 * h * q, 2 * h * (q - 1), 2 * h * math.sqrt(q * q + 1)], "km", r"\(d=2(‹h›)\sqrt{\left(\frac{‹f›}{‹fc›}\right)^2-1}=\)‹ANS›.")
@c.t(4)
def virh(r):
    t = r.choice([.7, .8, 1.2, 1.6, 2, 2.4, 2.8]); v = 150 * t; return N(r"An ionosonde sends a pulse straight up and hears the echo after \(‹t›\) ms. Find the virtual height.", v, [2 * v, v / 2, v / 1.5, v * 3], "km", r"\(h_v=\frac{ct}{2}=\frac{(3\times10^8)(‹t›\times10^{-3})}{2}=\)‹ANS›.")
@c.t(4)
def horz(r):
    a, b = r.choice([20, 30, 50, 60, 80, 100, 150, 200]), r.choice([2, 5, 10, 15, 20, 30]); k = r.random() < .6
    if k: v = math.sqrt(17 * a) + math.sqrt(17 * b); return N(r"Antennas are \(‹a›\) m and \(‹b›\) m high over smooth earth. Find the greatest line-of-sight radio distance.", v, [math.sqrt(17 * (a + b)), math.sqrt(17 * a), math.sqrt(2 * a) + math.sqrt(2 * b), v * 1.25], "km", r"\(d=\sqrt{17(‹a›)}+\sqrt{17(‹b›)}=\)‹ANS›.")
    A, B = a * 3, b * 3; v = math.sqrt(2 * A) + math.sqrt(2 * B); return N(r"Antennas are \(‹A›\) ft and \(‹B›\) ft high over smooth earth. Find the radio horizon distance in miles.", v, [math.sqrt(2 * (A + B)), math.sqrt(2 * A), math.sqrt(17 * A) + math.sqrt(17 * B), v / 2], "mi", r"\(d=\sqrt{2(‹A›)}+\sqrt{2(‹B›)}=\)‹ANS›.")
@c.t(4)
def twrh(r):
    d, h = r.choice([30, 35, 40, 50, 60]), r.choice([5, 10, 15]); x = d - math.sqrt(17 * h); v = x * x / 17; 
    if x < 8: return twrh(r)
    return N(r"A receiving antenna is ‹h› m high and ‹d› km away. How high must the transmitting antenna be?", v, [d * d / 17, v / 2, d * d / 17 - h, x], "m", r"\(\sqrt{17h_t}=‹d›-\sqrt{17(‹h›)}=‹x›\). \(h_t=\frac{‹x›^2}{17}=\)‹ANS›.")
@c.t(4)
def fres(r):
    f, d = r.choice([2, 4, 6, 8, 11, 18]), r.choice([10, 20, 30, 40, 50]); m = r.random() < .6; d1 = d / 2 if m else r.choice([.1, .2, .25, .3]) * d; l = .3 / f; v = math.sqrt(l * d1 * 1e3 * (d - d1) * 1e3 / (d * 1e3))
    return N(r"A ‹f› GHz path is ‹d› km long. Find the radius of the first Fresnel zone ‹'at the middle' if m else sci(d1)+' km from one end'›.", v, [.6 * v, 2 * v, v * math.sqrt(2), v / 2], "m", r"\(\lambda=\frac{0.3}{‹f›}=‹l›\) m. \(H_1=\sqrt{\frac{‹l›(‹d1*1e3›)(‹(d-d1)*1e3›)}{‹d*1e3›}}=\)‹ANS›.")
@c.t(4)
def dopp(r):
    v0, f, t = r.choice([40, 60, 80, 100, 120, 250]), r.choice([450, 900, 1800, 2400, 3500]), r.choice([0, 0, 30, 60]); l = 300 / f; v = v0 / 3.6 / l * math.cos(rad(t))
    return N(r"A car moves at ‹v0› km/h‹' straight toward the base station' if t==0 else ', at '+str(t)+'° to the wave'›. Find the Doppler shift at ‹f› MHz.", v, [v0 / l * math.cos(rad(t)), v / 2, 2 * v, v0 / 3.6 / l if t else v * 1.5], "Hz", r"\(\lambda=‹l›\) m and \(v=‹v0/3.6›\) m/s. \(\Delta f=\frac{‹v0/3.6›}{‹l›}" + (r"\cos‹t›^\circ" if t else "") + r"=\)‹ANS›.")
@c.t(4)
def pdif(r):
    a, b, d, f = r.choice([30, 50, 80, 100]), r.choice([2, 5, 10, 20]), r.choice([5, 8, 10, 20]), r.choice([100, 300, 450, 900]); D = 2 * a * b / (d * 1e3); k = r.random() < .5; ph = 360 * D * f / 300; v = D if k else ph
    return N(r"Antennas ‹a› m and ‹b› m high are ‹d› km apart. Find ‹'the extra path of the ground-reflected wave' if k else 'the phase difference this extra path gives at '+str(f)+' MHz (without the change at reflection)'›.", v, [a * b / (d * 1e3) if k else ph / 2, 2 * v, v / 4, v * 3], "m" if k else r"^\circ", r"\(\Delta d=\frac{2(‹a›)(‹b›)}{‹d*1e3›}=‹D›\) m. " + ("The answer is ‹ANS›." if k else r"\(\phi=360^\circ\frac{‹D›}{‹300/f›}=\)‹ANS›."))
@c.t(4)
def modq(r):
    q, a = r.choice([("AM broadcast at 702 kHz, noon", "Ground wave"), ("a shortwave station at 9.5 MHz heard 3000 km away", "Sky wave"), ("FM radio at 97.1 MHz", "Space wave (line of sight)"), ("a 6 GHz microwave relay", "Space wave (line of sight)"), ("a VLF signal to a submarine", "Ground wave"), ("a satellite TV downlink at 12 GHz", "Space wave (line of sight)"), ("an amateur contact with Europe at 14 MHz", "Sky wave")])
    return Mc("What is the main way of travel for ‹q›?", [a] + [x for x in ("Ground wave", "Sky wave", "Space wave (line of sight)", "Waveguide mode in a duct") if x != a], "Below 3 MHz the ground wave leads, from 3 to 30 MHz the sky wave, and above 30 MHz the space wave.")

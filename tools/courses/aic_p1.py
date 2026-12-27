from aic_core import *

c.module(1, "IC fabrication and CMOS process", "CMOS process", "Open CMOS process notes; SKY130 documentation", r"""
Name the layers of a CMOS chip and what each one does
Read a layout and find the W and L of a transistor
Compute resistance and capacitance from squares and area
Explain why design rules exist
""", r"""
Sheet resistance :: R=R_s\,\frac{L}{W}=R_s\times\text{squares}
Oxide capacitance :: C_{ox}=\frac{\varepsilon_{ox}}{t_{ox}}
Capacitor from area and edge :: C=C_a\,A+C_p\,P
Dies on a wafer (estimate) :: N\approx\frac{\pi d^2}{4A}-\frac{\pi d}{\sqrt{2A}}
Yield (Poisson) :: Y=e^{-A D_0}
Aspect ratio :: \frac WL
""", r"""
# 1.1 From sand to chip
A chip is made layer by layer on a silicon wafer. One **mask** gives the shape of each layer.
!steps | The loop of steps that is repeated for each layer. | 540
| Step | What it does
| Oxidation, deposition | grows or adds a layer
| Photolithography | copies the mask pattern to a light-sensitive resist
| Etching | removes the open parts of the layer
| Ion implantation | shoots dopants into the silicon: n+ or p+
| CMP | makes the surface flat before the next metal
The NMOS sits in the p-substrate. The PMOS needs an **n-well**.
!cross | Cross section of a CMOS inverter. | 560

# 1.2 What you see in a layout tool
| Layer | In the layout | Job
| Diffusion (active) | under the gate crossing | source and drain
| Polysilicon | crosses the diffusion | gate
| n-well | large box around PMOS | body of the PMOS
| n+ and p+ select | around the diffusion | type of doping
| Contact | small squares | joins metal 1 to diffusion or poly
| Metal 1, 2, … | wires | connections
| Via | small squares | joins two metals
**Where poly crosses diffusion, there is a transistor.** **L** is the width of the poly strip (from source to drain). **W** is the length of the crossing.
!layout | W and L in the layout of one NMOS. | 420
@Aspect ratio

# 1.3 Resistance: count the squares
@Sheet resistance
where: R_s = sheet resistance in Ω for one square ; L = length of the strip ; W = width of the strip
ex: a poly resistor
R_s = 48 Ω per square, L = 100 µm, W = 2 µm.
$ \text{squares}&=\frac{100}{2}=50
$ R&=48(50)=2400\ \Omega
ans: 2.4 kΩ
Real resistors vary by **±15 to 20%** from chip to chip. Two equal resistors on the same chip match to about 0.1 to 1%. So a good design uses **ratios**, not absolute values.

# 1.4 Capacitance
@Oxide capacitance
where: \varepsilon_{ox} = 3.45×10⁻¹¹ F/m for SiO₂ ; t_{ox} = oxide thickness
@Capacitor from area and edge
where: C_a = capacitance of the area ; C_p = capacitance of the edge (fringe) ; P = perimeter

# 1.5 Design rules
The foundry gives rules for smallest **width**, **spacing**, **enclosure** and **overlap**. The **DRC** (design rule check) tests them. A layout that breaks a rule may have shorts or opens after fabrication.
The **PDK** (process design kit) has the rules, the SPICE models, the layers and the standard parts. SKY130, GF180 and IHP SG13G2 are **open** PDKs, so students can use them for free.

# 1.6 Cost
@Dies on a wafer (estimate)
where: d = wafer diameter ; A = area of one die
@Yield (Poisson)
where: D_0 = defects for each cm^2
A small die is cheaper for two reasons: more dies on a wafer, and more of them work.
**Latch-up** is a short from supply to ground through parasitic PNP and NPN transistors. Put **substrate and well contacts** (taps) close to each transistor to stop it.

tip: Do it like this
- Poly over diffusion = gate.
- Count squares for R, use area for C.
- Put taps near every transistor.

trap:
- W and L exchanged when you read the layout.
- An n-well without a contact to VDD.
- Trust in one absolute resistor value.
""", r"""
In a layout, where is the transistor? :: Where poly crosses diffusion :: Where metal 1 crosses metal 2 :: At each contact :: At the edge of the n-well :: The crossing is the gate.
You measure the poly strip of a gate from source side to drain side. What did you measure? :: L :: W :: The oxide thickness :: The well depth :: Channel length.
What must be drawn around a PMOS in a p-substrate process? :: An n-well :: A p-well only :: A metal guard :: A via :: The body of the PMOS.
To what do you connect the n-well? :: VDD :: Ground :: The gate :: Nothing :: So that its junctions stay reverse biased.
Which layer joins metal 1 to metal 2? :: Via :: Contact :: Poly :: Diffusion :: A contact goes to silicon or poly.
What does the DRC check? :: Geometry against the foundry rules :: The gain of the circuit :: The schematic against the layout :: The price :: Width, spacing, enclosure.
What does a PDK contain? :: Rules, models and layers of one process :: Only the wafer :: The final chip :: The test machine :: Process design kit.
Which one is an open PDK? :: SKY130 :: A secret foundry kit :: Any commercial 5 nm kit :: None exists :: Free for students.
A resistor must be 10 kΩ ± 1% on every chip without trimming. What is the problem? :: The sheet resistance varies about ±15 to 20% :: Poly cannot make resistors :: 10 kΩ is too large :: Metal melts :: Use ratios or trimming.
Two resistors must have a ratio of 1:2. What is the best layout? :: Equal unit resistors, used one and two times :: One short and one long strip :: Two different layers :: One vertical and one horizontal :: Same errors for each unit.
Which step copies the mask pattern to the wafer? :: Photolithography :: Implantation :: CMP :: Oxidation :: With light and resist.
Which step makes the surface flat? :: CMP :: Etching :: Implantation :: Deposition :: Chemical mechanical polishing.
Your DRC says "metal 1 spacing 0.10 < 0.14". What do you do? :: Move the two shapes apart :: Make the metal thinner :: Ignore it :: Add a via :: The rule is a minimum distance.
Your DRC says "n-well has no tap". Which danger grows? :: Latch-up :: Low noise :: Faster clock :: Better matching :: Parasitic thyristor.
What does the crossing of a poly strip 0.5 µm wide over a diffusion 5 µm wide give? :: W = 5 µm, L = 0.5 µm :: W = 0.5 µm, L = 5 µm :: W = L = 5 µm :: No transistor :: Current flows across the strip.
How many squares has a strip of 20 µm by 0.5 µm? :: 40 :: 10 :: 20.5 :: 4 :: L/W.
You make a strip twice as long and twice as wide. Its resistance :: stays the same :: doubles :: is four times as large :: becomes half :: Same number of squares.
Why do foundries set a density rule for metal? :: To keep CMP even over the chip :: To save electricity :: To make the logo :: To lower VDD :: Dummy fill is added.
A die becomes half as large. The number of good dies on a wafer :: more than doubles :: doubles exactly :: stays equal :: becomes half :: More dies and a better yield.
What does a contact to diffusion need around it? :: Enough overlap of diffusion and metal :: A second poly :: An empty well :: Nothing :: Enclosure rule.
Where does an ion implant for the source and drain stop under the gate? :: The poly gate blocks it (self-aligned) :: Metal 1 blocks it :: It does not stop :: The n-well blocks it :: So the channel lines up with the gate.
Which file do you send to the foundry? :: GDSII (layout) :: The SPICE netlist only :: A photo :: The testbench :: Layout data. Some foundries also take OASIS.
Which tool draws transistor layouts in the browser and shows a small simulation? :: SiliWiz :: Packet Tracer :: Multisim Live only for PCB :: Excel :: Good for a first look.
""")
@c.t(1)
def sq(r):
    Rs, L, W = r.choice([48, 120, 7, 2000, 320, .08]), r.choice([20, 50, 60, 100, 150, 200]), r.choice([.5, 1, 2, 4, 5]); m = {48: "poly", 120: "n+ diffusion", 7: "silicided poly", 2000: "high-resistance poly", 320: "p- poly", .08: "metal 1"}[Rs]; k = Rs > .1 and r.random() < .4; R = Rs * L / W; return E_(r"A ‹m› strip is ‹L› µm long and ‹W› µm wide. Its sheet resistance is ‹Rs› Ω per square. Find the resistance.", R, [Rs * W / L, Rs * L, Rs * L * W, R * 2], "Ω", r"The strip has \(\frac{‹L›}{‹W›}=‹L/W›\) squares. \(‹Rs›(‹L/W›)\) Ω. The answer is ‹ANS›.") if not k else N(r"You need ‹eng(R,'Ω')› from ‹m› with ‹Rs› Ω per square. The strip is ‹W› µm wide. How long must it be?", L, [L * 2, W * W / L * 100, L / W, L + W * 5], "\\mu m", r"\(\frac{‹R›}{‹Rs›}=‹R/Rs›\) squares. \(‹R/Rs›(‹W›)\) µm. The answer is ‹ANS›.")
@c.t(1)
def cap(r):
    Ca, a, b = r.choice([1, 2, 5, 8.5]), r.choice([10, 20, 30, 40, 50]), r.choice([10, 20, 25, 30]); Cp = r.choice([.1, .2, .3]); A, P = a * b, 2 * (a + b); return E_(r"A capacitor of ‹a› µm by ‹b› µm has ‹Ca› fF/µm² of area and ‹Cp› fF/µm of edge capacitance. Find its value.", (Ca * A + Cp * P) * 1e-15, [Ca * A * 1e-15 * .85, Cp * P * 1e-15, Ca * P * 1e-15, (Ca * A + Cp * P) * 1.3e-15], "F", r"\(‹Ca›(‹A›)+‹Cp›(‹P›)\) fF. The answer is ‹ANS›.")
@c.t(1)
def die(r):
    d_, a = r.choice([200, 300]), r.choice([25, 50, 64, 100, 144]); n_ = math.pi * d_ ** 2 / 4 / a - math.pi * d_ / math.sqrt(2 * a); return I(r"Estimate the number of whole dies of ‹a› mm² on a wafer of ‹d_› mm (round down).", int(n_), [int(math.pi * d_ ** 2 / 4 / a), int(n_ / 2), int(math.pi * d_ ** 2 / a), int(n_ * .8)], "dies", r"\(\frac{\pi(‹d_›)^2}{4(‹a›)}-\frac{\pi(‹d_›)}{\sqrt{2(‹a›)}}=‹n_›\). The answer is ‹ANS›.")
@c.t(1)
def yld(r):
    a, D = r.choice([.25, .5, 1, 1.5, 2]), r.choice([.1, .2, .3, .5, .8]); return N(r"A die has an area of ‹a› cm². The process has ‹D› defects for each cm². Find the yield (Poisson).", 100 * math.exp(-a * D), [100 * (1 - a * D) * .93, 100 * a * D, 100 * (1 - math.exp(-a * D))], r"\%", r"\(e^{-‹a›(‹D›)}=‹math.exp(-a*D)›\). In percent, this is ‹ANS›.")
@c.t(1)
def cox(r):
    t = r.choice([2.6, 4.1, 5, 7, 10, 12]); k = r.random() < .5; W, L = r.choice([5, 10, 20, 50]), r.choice([.5, 1, 2]); C = 3.45e-11 / (t * 1e-9); return N(r"The gate oxide is ‹t› nm thick. Find \(C_{ox}\). Use \(\varepsilon_{ox}=3.45\times10^{-11}\) F/m.", C * 1e3, [C * 1e2, t * 3.45, C * 1e3 * 2.2], "fF/\\mu m^2", r"\(\frac{3.45\times10^{-11}}{‹t›\times10^{-9}}=‹C›\ \mathrm{F/m^2}\). This is ‹ANS›.") if k else E_(r"The gate oxide is ‹t› nm thick (\(\varepsilon_{ox}=3.45\times10^{-11}\) F/m). Find the oxide capacitance of a gate with W = ‹W› µm and L = ‹L› µm.", C * W * L * 1e-12, [C * W / L * 1e-12, C * W * L * 2 / 3 * 1e-12, C * (W + L) * 1e-12], "F", r"\(C_{ox}=‹C*1e3›\ \mathrm{fF/\mu m^2}\). \(‹C*1e3›(‹W›)(‹L›)\) fF. The answer is ‹ANS›.")
c.cases(1, "Which layer or step is this: {}?", {"Polysilicon": "the strip that makes the gate|the layer that crosses the diffusion to form a transistor", "Diffusion": "the heavily doped region of source and drain", "n-well": "the region that holds the PMOS transistors", "Via": "the small square between metal 2 and metal 3", "Contact": "the small square between metal 1 and the source", "Implantation": "dopant ions are shot into the silicon", "Etching": "acid or plasma removes the open parts of a layer"}, "It is: {k}.")
c.cases(1, "You see this in the layout tool. What is the problem: {}?", {"Spacing error": "two metal lines are closer than the rule allows", "Width error": "a metal line is thinner than the minimum", "Enclosure error": "a contact is not fully covered by metal 1", "Missing tap": "a row of PMOS has no contact from the n-well to VDD", "Swapped W and L": "a transistor with W/L = 10/1 in the schematic is drawn as 1/10", "Density error": "a large empty area has almost no metal"}, "The problem is: {k}.")

c.module(2, "MOSFET models for IC design", "MOSFET models", "Open analog CMOS notes; ngspice manual", r"""
Find the region of a MOSFET from its voltages
Compute the current, gm and ro at a bias point
Read a SPICE model card and extract VT and KP from a curve
Choose the overdrive voltage for a job
""", r"""
Overdrive :: V_{ov}=V_{GS}-V_T
Triode current :: I_D=K_P\frac WL\left(V_{ov}V_{DS}-\frac{V_{DS}^2}{2}\right)
Saturation current :: I_D=\frac12K_P\frac WL V_{ov}^2\,(1+\lambda V_{DS})
Transconductance :: g_m=K_P\frac WLV_{ov}=\sqrt{2K_P\frac WLI_D}=\frac{2I_D}{V_{ov}}
Output resistance :: r_o=\frac{1}{\lambda I_D}
Intrinsic gain :: g_mr_o=\frac{2}{\lambda V_{ov}}
Body effect :: V_T=V_{T0}+\gamma\left(\sqrt{\phi+V_{SB}}-\sqrt{\phi}\right)
Current efficiency :: \frac{g_m}{I_D}=\frac{2}{V_{ov}}
""", r"""
# 2.1 Three regions
@Overdrive
| Region | Condition (NMOS) | Use
| Cutoff | V_GS below V_T | switch off
| Triode | V_DS below V_ov | switch on, resistor
| Saturation | V_DS at least V_ov | amplifier, current source
For a PMOS, use the sizes of the voltages: V_SG, V_SD and |V_T|.
@Triode current
where: K_P = µC_ox of the process, in A/V²
@Saturation current
where: \lambda = channel-length modulation in 1/V. It gets smaller when L gets longer
!curves | Output curves of an NMOS and the edge of saturation. | 480

# 2.2 Small signal
@Transconductance
@Output resistance
@Intrinsic gain
@Current efficiency
**What to choose for V_ov:** 0.1 to 0.2 V for input pairs (high g_m for the current), 0.2 to 0.4 V for current mirrors (good matching).
ex: bias point of the lab transistor
K_P = 300 µA/V², W/L = 10, V_T = 0.45 V, V_GS = 0.70 V, λ = 0.1.
$ V_{ov}&=0.70-0.45=0.25\ \mathrm V
$ I_D&\approx\tfrac12(300)(10)(0.25)^2=93.75\ \mu\mathrm A
$ g_m&=\frac{2(93.75)}{0.25}=750\ \mu\mathrm{A/V}
$ r_o&=\frac{1}{0.1(93.75\,\mu)}=107\ \mathrm{k\Omega}
ans: intrinsic gain = 80

# 2.3 Body effect
@Body effect
where: V_{SB} = source to body voltage ; \gamma = body factor ; \phi = about 0.8 V
A source above ground has a higher V_T. In a PMOS, tie the n-well to the source to avoid it.

# 2.4 Read a model card
```
.model n18 nmos (level=1 vto=0.45 kp=300u lambda=0.1 gamma=0.4 phi=0.8)
M1 d g s b n18 W=10u L=1u
```
The order of the pins is always **drain, gate, source, body**.
Level 1 is good for learning. Real PDKs use **BSIM4** models with hundreds of parameters, so hand results differ by 20 to 40%. Use the hand result to **start**, and the simulator to **finish**.

# 2.5 Get V_T and K_P from a curve
Sweep V_GS in saturation and plot √I_D. The curve is a straight line:
- it crosses zero at **V_T**
- its slope is **√(K_P W / 2L)**

# 2.6 The g_m/I_D method
In small processes, square-law numbers fail. Designers choose g_m/I_D from **simulated charts**: 5 to 10 per volt for speed, 10 to 15 for a balance, 20 or more for low power.

tip: Do it like this
- Check the region first, then compute.
- Vov small: more gain. Vov large: more speed.
- Longer L: larger ro, better mirrors, slower.

trap:
- The body pin left out of the M line.
- The unit: W=10 is 10 metres. Write W=10u.
- V_GS used in place of V_ov.
""", r"""
In the line `M1 out in 0 0 n18 W=10u L=1u`, what is the drain? :: `out` :: `in` :: `0` :: `n18` :: Order: drain, gate, source, body.
You wrote `W=10` in place of `W=10u`. What does the simulator use? :: 10 metres :: 10 micrometres :: 10 nanometres :: An error stops it always :: The current is huge.
An NMOS has VGS = 0.8 V, VT = 0.45 V, VDS = 0.2 V. Which region? :: Triode :: Saturation :: Cutoff :: Breakdown :: VDS is below Vov = 0.35 V.
An NMOS has VGS = 0.6 V, VT = 0.45 V, VDS = 0.9 V. Which region? :: Saturation :: Triode :: Cutoff :: Weak inversion only :: Vov = 0.15 V.
You need a larger ro at the same current. What do you change? :: Make L longer :: Make L shorter :: Make W smaller only :: Lower VDD :: λ falls with L.
You keep ID and make W four times as large. Then gm :: doubles :: is four times as large :: stays equal :: becomes half :: Square root of W/L.
You keep W/L and make ID four times as large. Then Vov :: doubles :: becomes half :: stays equal :: is four times as large :: Square root of the current.
Which change gives more intrinsic gain? :: A smaller overdrive :: A larger overdrive :: A larger VDD :: A shorter L :: gm·ro = 2/(λVov).
Why does your hand result differ by 30% from a BSIM4 simulation? :: The square law is only an approximation :: The simulator is broken :: The netlist has no title :: ngspice cannot do MOSFETs :: Start by hand, finish in the simulator.
In a plot of √ID against VGS, where do you read VT? :: Where the line meets zero current :: At the highest point :: At VGS = VDD :: At the slope :: The x-axis crossing.
A source sits 0.5 V above the body of an NMOS. Its VT is :: higher than VT0 :: lower than VT0 :: zero :: equal to VT0 :: Body effect.
How do you remove the body effect of a PMOS? :: Connect its n-well to its source :: Connect its gate to VDD :: Leave the well open :: Use a longer wire :: VSB = 0.
Which gm/ID do you choose for a low-power input pair? :: 20 per volt :: 2 per volt :: 5 per volt :: 0.5 per volt :: Weak to moderate inversion.
Which model do modern PDKs use? :: BSIM :: Level 1 :: Ebers–Moll :: The ideal switch :: BSIM4 and newer.
Your simulation says ID = 0 for all VGS. What do you check first? :: The pin order and the VDS source :: The color of the plot :: The file size :: The title line :: Often a swapped node.
An NMOS with VGS = 0.3 V and VT = 0.45 V carries a very small current. This is :: subthreshold current :: breakdown :: triode current :: gate current :: It is exponential.
Which quantity tells how fast a transistor is? :: fT = gm/(2πCgs) :: VT :: λ :: tox only :: Unity current gain frequency.
The PMOS has a KP about 4 times lower than the NMOS. For equal current and overdrive, its W/L is :: about 4 times larger :: about 4 times smaller :: equal :: 16 times larger :: Lower hole mobility.
What does `.dc VG 0 1.8 0.01` do? :: Sweeps VG from 0 to 1.8 V in steps of 10 mV :: Runs 1.8 s of time :: Sets VG to 0.01 V :: Sweeps the frequency :: DC sweep.
Which command finds the bias point only? :: `.op` :: `.ac` :: `.tran` :: `.noise` :: Operating point.
A transistor used as an analog switch works in :: triode :: saturation :: cutoff only :: breakdown :: Small VDS.
In saturation, a rise of VDS raises ID a little. Which parameter sets this? :: λ :: γ :: φ :: tox :: Channel-length modulation.
An NMOS has VDS = 0.10 V and Vov = 0.25 V. To use it as a current source you must :: raise VDS above 0.25 V :: lower VDS :: cut the gate :: ground the drain :: Keep it in saturation.
""")
def dev(r): return r.choice([2, 5, 10, 20, 40, 50]), r.choice([.55, .6, .65, .7, .75, .8])
@c.t(2)
def ids(r):
    w, vg = dev(r); vo = round(vg - VT, 3); vd = r.choice([.8, .9, 1, 1.2]); i = .5 * KN * w * vo ** 2; return E_(r"The NMOS of the labs has K_P = 300 µA/V², V_T = 0.45 V and W/L = ‹w›. It has V_GS = ‹vg› V and V_DS = ‹vd› V. Find I_D (neglect λ).".replace("K_P", r"\(K_P\)").replace("V_T", r"\(V_T\)").replace("V_GS", r"\(V_{GS}\)").replace("V_DS", r"\(V_{DS}\)").replace("I_D", r"\(I_D\)"), i, [2 * i, .5 * KN * w * vg ** 2, KN * w * vo, .5 * KN * w * vo], "A", r"\(V_{ov}=‹vg›-0.45=‹vo›\) V, so it is in saturation. \(\frac12(300)(‹w›)(‹vo›)^2\) µA. The answer is ‹ANS›.")
@c.t(2)
def gmq(r):
    i, vo = r.choice([20, 50, 100, 200, 400]), r.choice([.1, .15, .2, .25, .3, .4]); k = r.randint(0, 2); return [E_(r"A MOSFET in saturation carries ‹i› µA with an overdrive of ‹vo› V. Find \(g_m\).", 2 * i * 1e-6 / vo, [i * 1e-6 / vo, 2 * i * 1e-6 * vo, i * 1e-6 / vo ** 2], "S", r"\(\frac{2(‹i›)}{‹vo›}\) µS. The answer is ‹ANS›."), E_(r"A MOSFET in saturation carries ‹i› µA and has λ = 0.1 V⁻¹. Find \(r_o\).", 1 / (.1 * i * 1e-6), [.1 / (i * 1e-6), 1 / (i * 1e-6), 2 / (.1 * i * 1e-6)], "Ω", r"\(\frac{1}{0.1(‹i›\,\mu)}\) Ω. The answer is ‹ANS›."), N(r"A MOSFET has an overdrive of ‹vo› V and λ = 0.1 V⁻¹. Find its intrinsic gain.", 20 / vo, [10 / vo, 2 / vo, 20 * vo], "", r"\(\frac{2}{0.1(‹vo›)}\). The answer is ‹ANS›.")][k]
@c.t(2)
def size(r):
    i, vo, p = r.choice([25, 50, 75, 100, 150, 200]), r.choice([.1, .15, .2, .25, .3]), r.random() < .5; K = 70 if p else 300; w = 2 * i / (K * vo ** 2); return N(r"You want ‹i› µA with an overdrive of ‹vo› V from ‹'a PMOS' if p else 'an NMOS'› with \(K_P=‹K›\) µA/V². Find W/L.", w, [w / 2, w * 2, 2 * i / (K * vo), 2 * i / ((300 if p else 70) * vo ** 2)], "", r"\(\frac{2(‹i›)}{‹K›(‹vo›)^2}\). The answer is ‹ANS›.")
@c.t(2)
def reg(r):
    vg, vd = r.choice([.3, .4, .55, .6, .7, .8, .9, 1.2]), r.choice([.05, .1, .15, .2, .3, .5, .8, 1, 1.5]); vo = round(vg - VT, 2); assert abs(vd - vo) > .03; a = "Cutoff" if vo <= 0 else "Saturation" if vd >= vo else "Triode"; return Mc(r"The operating point shows V(g) = ‹vg› V, V(d) = ‹vd› V, V(s) = 0 V for an NMOS with \(V_T\) = 0.45 V. Which region is it in?", ["‹a›", *[x for x in ("Cutoff", "Saturation", "Triode") if x != a], "Breakdown"], r"\(V_{ov}=‹vg›-0.45=‹vo›\) V. " + ("It is not positive, so there is no channel." if vo <= 0 else r"\(V_{DS}=‹vd›\) V is ‹'above' if vd >= vo else 'below'› it."))
@c.t(2)
def bod(r):
    g, vs = r.choice([.3, .4, .45, .5]), r.choice([.3, .5, .7, .9, 1.2]); v = .45 + g * (math.sqrt(.8 + vs) - math.sqrt(.8)); return N(r"An NMOS has \(V_{T0}\) = 0.45 V, γ = ‹g› √V and φ = 0.8 V. Its source is ‹vs› V above the body. Find \(V_T\).", v, [.45, .45 + g * math.sqrt(vs), .45 + g * vs, .45 - (v - .45)], "V", r"\(0.45+‹g›\left(\sqrt{0.8+‹vs›}-\sqrt{0.8}\right)\) V. The answer is ‹ANS›.")
@c.t(2)
def ext(r):
    a, w = r.choice([.6, .65, .7]), r.choice([5, 10, 20]); vt, K = r.choice([.4, .45, .5]), r.choice([200, 250, 300]); b = round(a + .2, 2); f = lambda v: .5 * K * w * (v - vt) ** 2; i1, i2 = round(f(a), 2), round(f(b), 2); return N(r"In saturation, a transistor carries ‹i1› µA at \(V_{GS}\) = ‹a› V and ‹i2› µA at ‹b› V. Find \(V_T\) from the line of \(\sqrt{I_D}\).", vt, [vt + .1, vt - .1, a - vt + .02 if abs(a - vt + .02 - vt) > .03 else .3], "V", r"\[\begin{gathered}\sqrt{‹i1›}=‹i1**.5›\\[3pt] \sqrt{‹i2›}=‹i2**.5›\end{gathered}\] The slope is \(\frac{‹i2**.5›-‹i1**.5›}{0.2}=‹(i2**.5-i1**.5)/.2›\). \(V_T=‹a›-\frac{‹i1**.5›}{‹(i2**.5-i1**.5)/.2›}\) V. The answer is ‹ANS›.")
@c.t(2)
def net(r):
    w, l, d_ = r.choice([4, 8, 10, 20, 24]), r.choice([.5, 1, 2]), r.choice(["out", "x", "vo"]); p = r.random() < .5; T = f"M1 {d_} in {'vdd vdd p18' if p else '0 0 n18'} W={w}u L={l:g}u"; k = r.random() < .5; return Mc(r"Read this netlist line. ‹cb(T)› What is it?", [f"{'A PMOS' if p else 'An NMOS'} with W/L = {w / l:g}, gate at <b>in</b>", f"{'An NMOS' if p else 'A PMOS'} with W/L = {w / l:g}, gate at <b>in</b>", f"{'A PMOS' if p else 'An NMOS'} with W/L = {l / w:.3g}, gate at <b>in</b>", f"{'A PMOS' if p else 'An NMOS'} with W/L = {w / l:g}, gate at <b>{d_}</b>"], r"The order is drain, gate, source, body, model. \(\frac WL=\frac{‹w›}{‹l›}\).")
c.cases(2, "What is wrong in this simulation: {}?", {"Missing unit suffix": "the current is a million times too large, and the line has `W=10 L=1u`", "Swapped pins": "the line is `M1 in out 0 0 n18`, and the input drives the drain", "Missing body pin": "the line is `M1 out in 0 n18 W=10u L=1u`, and ngspice reports an error", "Wrong model name": "ngspice says it cannot find the model `nmos18`, but the card is called `n18`", "Not in saturation": "the gain is 2 in place of 40, and V(out) is 0.05 V"}, "The problem is: {k}.")

c.module(3, "Current mirrors and active loads", "Current mirrors", "Open analog CMOS notes", r"""
Design a mirror for a current ratio
Compute its error, output resistance and lowest output voltage
Choose between simple, cascode and wide-swing mirrors
Match transistors for a small error
""", r"""
Mirror ratio :: I_{out}=I_{ref}\frac{(W/L)_2}{(W/L)_1}
Error from VDS :: \frac{I_{out}}{I_{ref}}=\frac{1+\lambda V_{DS2}}{1+\lambda V_{DS1}}
Output resistance, simple :: R_{out}=r_o=\frac{1}{\lambda I_{out}}
Output resistance, cascode :: R_{out}\approx g_{m}r_{o}^2
Lowest output voltage, simple :: V_{min}=V_{ov}
Lowest output voltage, cascode :: V_{min}=V_T+2V_{ov}
Lowest output voltage, wide swing :: V_{min}=2V_{ov}
Reference resistor :: R=\frac{V_{DD}-V_{GS}}{I_{ref}}
Current error from mismatch :: \frac{\Delta I}{I}=\frac{2\,\Delta V_T}{V_{ov}}
""", r"""
# 3.1 Simple mirror
M1 is **diode connected** (gate to drain), so it finds the V_GS for the reference current. M2 has the same V_GS, so it carries the same current for the same size.
!mirror | Simple mirror and cascode mirror. | 540
@Mirror ratio
Make the ratio with **equal units in parallel** (`m=4`), not with one wide transistor.
@Reference resistor

# 3.2 Two errors
@Error from VDS
ex: the lab mirror
V_DS1 = 0.70 V, V_out = 1.5 V, λ = 0.1, I_ref = 100 µA.
$ \frac{I_{out}}{I_{ref}}&=\frac{1+0.15}{1+0.07}=1.075
ans: 107.5 µA. The simulator gives 107.5 µA too
@Current error from mismatch
A larger V_ov makes the mirror less sensitive to a V_T difference. Larger W·L makes ΔV_T itself smaller.

# 3.3 Output resistance and compliance
@Output resistance, simple
@Lowest output voltage, simple
The **compliance** is the range of V_out where the mirror still works.

# 3.4 Cascode
A second transistor on top keeps the V_DS of M2 constant.
@Output resistance, cascode
@Lowest output voltage, cascode
It costs voltage. The **wide-swing** (low-voltage) cascode biases the gate just high enough:
@Lowest output voltage, wide swing
| Mirror | R_out | V_min (V_ov = 0.2, V_T = 0.45)
| Simple | r_o | 0.2 V
| Cascode | g_m r_o² | 0.85 V
| Wide swing | g_m r_o² | 0.4 V

# 3.5 Active load
A PMOS mirror as a load gives a **high resistance** without a large voltage drop. That is why IC amplifiers reach high gain with a low V_DD.

# 3.6 Layout of a mirror
- Same L for all transistors, long L (3 to 10 times the minimum).
- Same direction, same surroundings, **dummy** gates at the ends.
- Interdigitate: A B B A.

tip: Do it like this
- Ratio by number of units.
- Check V_DS of both transistors in `.op`.
- Send currents over the chip, not gate voltages.

trap:
- Different L in one mirror.
- A cascode with V_out = 0.5 V: it is out of saturation.
- Long ground wire between M1 and M2. It changes V_GS.
""", r"""
Which connection makes a MOSFET "diode connected"? :: Gate to drain :: Gate to source :: Drain to source :: Gate to body :: It is always in saturation if it conducts.
You need 50 µA and 200 µA from one 50 µA reference. What is the best way? :: One unit for the first, four equal units for the second :: One transistor with four times the L :: A resistor of four times the value :: Two different references :: Units match.
Your 1:1 mirror gives 107 µA in place of 100 µA. The output is at 1.5 V. Why? :: VDS of M2 is larger than VDS of M1 :: The gate leaks :: The body is open :: VT is zero :: Channel-length modulation.
How do you make this error smaller with the same circuit? :: Longer L :: Shorter L :: Smaller W only :: Higher VDD :: Smaller λ.
What does the cascode transistor do? :: Keeps the VDS of the mirror transistor constant :: Doubles the current :: Removes the reference :: Lowers VDD :: So Rout rises.
A cascode mirror needs which output voltage at least? :: VT + 2Vov :: Vov :: VT :: 0 :: Wide swing needs only 2Vov.
Your supply is 1.8 V and the output must go down to 0.45 V. Vov is 0.2 V. Which mirror has high Rout and works? :: Wide-swing cascode :: Standard cascode :: Resistor :: Diode only :: 0.4 V.
Why is it bad to run the mirror gate voltage across the chip? :: Ground drops change VGS far away :: The gate draws current :: Metal cannot carry voltage :: It makes light :: Send currents.
Two mirror transistors have a VT difference of 5 mV. Which overdrive gives the smaller error? :: 0.4 V :: 0.1 V :: 0.05 V :: All the same :: Error is 2ΔVT/Vov.
What do dummy transistors at the ends of a row do? :: Give the outer devices the same surroundings :: Add gain :: Store charge :: Cool the chip :: Etching is equal.
In `M2 out a 0 0 n18 W=10u L=1u m=4`, what does m=4 do? :: Puts four equal transistors in parallel :: Makes L four times longer :: Sets metal 4 :: Runs four simulations :: Multiplier.
Your `.op` shows V(out) = 0.05 V for a mirror output. What does it mean? :: The output transistor is in triode :: The mirror is perfect :: The current is too precise :: VT is negative :: Out of compliance.
Why does an active load give more gain than a resistor? :: High resistance with a small DC drop :: It has no noise :: It needs no bias :: It is a wire :: For the same current.
A resistor load of 100 kΩ at 100 µA needs which voltage? :: 10 V :: 1 V :: 0.1 V :: 100 V :: Not possible at 1.8 V.
Which layout order gives a common centroid for A and B? :: A B B A :: A A B B :: A B A B only in one row with no dummies :: B A A A :: Same center.
A PMOS mirror has its sources at :: VDD :: ground :: the gate :: the output :: The high side.
The reference is a resistor from VDD. When VDD rises by 10%, the current :: rises, so it is not a precise reference :: stays exactly equal :: becomes zero :: falls by half :: Use a bandgap for precision.
The slope of Iout against Vout in the saturation part is :: 1/Rout :: Rout :: gm :: VT :: Flat = high resistance.
In the lab, the cascode mirror changed only 0.04 µA between 1.2 V and 1.6 V. The simple mirror changed about :: 4 µA :: 0.04 µA :: 40 µA :: 0 :: λ·I·ΔV = 0.1·100·0.4.
Which device sets the current of a five-transistor OTA? :: The tail current mirror :: The load capacitor :: The input signal :: The output pad :: It gives the bias.
You see 0 µA in both mirror branches at the start of a self-biased circuit. What is missing? :: A startup circuit :: A second ground :: A larger CL :: A faster clock :: It has two stable states.
A 1:1 mirror has M1 with L = 1 µm and M2 with L = 2 µm, equal W. The output current is about :: half :: double :: equal :: four times :: W/L of M2 is half.
Which plot shows the compliance of a mirror? :: Iout against Vout :: Vout against time :: Gain against frequency :: Noise against frequency :: DC sweep of the output.
""")
@c.t(3)
def rat3(r):
    I0, a, b = r.choice([10, 20, 25, 50, 100]), r.choice([1, 2, 4]), r.choice([1, 3, 5, 6, 8, 10]); assert a != b; k = r.random() < .5; v = I0 * b / a; return E_(r"A mirror has ‹a› ‹'unit' if a == 1 else 'units'› on the reference side and ‹b› ‹'unit' if b == 1 else 'units'› on the output side. The reference is ‹I0› µA. Find the output current.", v * 1e-6, [I0 * a / b * 1e-6, I0 * 1e-6, I0 * (a + b) * 1e-6], "A", r"\(‹I0›\left(\frac{‹b›}{‹a›}\right)\) µA. The answer is ‹ANS›.")
@c.t(3)
def lam(r):
    l, v1, v2, I0 = r.choice([.05, .1, .15, .2]), r.choice([.6, .65, .7, .75]), r.choice([.3, 1, 1.2, 1.5, 1.7]), r.choice([20, 50, 100, 200]); v = I0 * (1 + l * v2) / (1 + l * v1); return N(r"A 1:1 mirror has a reference of ‹I0› µA, λ = ‹l› V⁻¹, \(V_{DS1}\) = ‹v1› V and \(V_{DS2}\) = ‹v2› V. Find the error of the output current.", (v / I0 - 1) * 100, [l * v2 * 100, -(v / I0 - 1) * 100, l * v1 * 100, (v / I0 - 1) * 250], r"\%", r"\(\frac{1+‹l›(‹v2›)}{1+‹l›(‹v1›)}=‹v/I0›\). The error is ‹ANS›.", 3)
@c.t(3)
def rout(r):
    I0, l, g = r.choice([20, 50, 100, 200]), r.choice([.05, .1, .12, .2]), r.choice([.15, .2, .25]); ro = 1 / (l * I0 * 1e-6); gm = 2 * I0 * 1e-6 / g; k = r.random() < .5; return E_(r"A simple mirror gives ‹I0› µA with λ = ‹l› V⁻¹. Find its output resistance.", ro, [ro / 10, 1 / (I0 * 1e-6), ro * 2], "Ω", r"\(\frac{1}{‹l›(‹I0›\,\mu)}\) Ω. The answer is ‹ANS›.") if k else E_(r"A cascode mirror gives ‹I0› µA with λ = ‹l› V⁻¹ and an overdrive of ‹g› V for all transistors. Estimate its output resistance.", gm * ro * ro, [ro, 2 * ro, ro * ro * gm / 10], "Ω", r"\[\begin{gathered}r_o=\frac{1}{‹l›(‹I0›\,\mu)}=‹ro›\ \Omega\\[3pt] g_m=\frac{2(‹I0›\,\mu)}{‹g›}=‹gm›\ \mathrm S\end{gathered}\] \(g_mr_o^2\) gives ‹ANS›.")
@c.t(3)
def comp(r):
    vo, k = r.choice([.1, .15, .2, .25, .3]), r.randint(0, 2); T = ["simple mirror", "standard cascode mirror", "wide-swing cascode mirror"]; V = [vo, VT + 2 * vo, 2 * vo]; return N(r"All transistors of a ‹T[k]› have an overdrive of ‹vo› V and \(V_T\) = 0.45 V. Find the lowest output voltage.", V[k], [x for x in V if x != V[k]] + [VT + vo, VT], "V", [r"\(V_{min}=V_{ov}\). The answer is ‹ANS›.", r"\(0.45+2(‹vo›)\) V. The answer is ‹ANS›.", r"\(2(‹vo›)\) V. The answer is ‹ANS›."][k])
@c.t(3)
def rref(r): I0, vd, vo = r.choice([10, 20, 50, 100]), r.choice([1.8, 2.5, 3.3]), r.choice([.15, .2, .25]); vg = VT + vo; return E_(r"A diode-connected NMOS (\(V_T\) = 0.45 V) needs ‹I0› µA with an overdrive of ‹vo› V. Find the resistor from ‹vd› V.", (vd - vg) / (I0 * 1e-6), [vd / (I0 * 1e-6), vg / (I0 * 1e-6), (vd - vo) / (I0 * 1e-6)], "Ω", r"\(V_{GS}=0.45+‹vo›=‹vg›\) V. \(\frac{‹vd›-‹vg›}{‹I0›\,\mu}\) Ω. The answer is ‹ANS›.")
@c.t(3)
def mis(r): d_, vo = r.choice([1, 2, 3, 5]), r.choice([.1, .15, .2, .3, .4]); return N(r"Two mirror transistors differ by ‹d_› mV in \(V_T\). The overdrive is ‹vo› V. Find the current error.", .2 * d_ / vo, [.1 * d_ / vo, .2 * d_ * vo * 10, d_ / 4.5], r"\%", r"\(\frac{2(‹d_›\times10^{-3})}{‹vo›}\times100\). The answer is ‹ANS›.")
@c.t(3)
def slope(r):
    I1, l = r.choice([50, 100, 200]), r.choice([.05, .1, .2]); a, b = r.choice([(.5, 1.5), (.8, 1.6), (.6, 1.6)]); i1, i2 = round(I1 * (1 + l * a), 2), round(I1 * (1 + l * b), 2); return E_(r"The DC sweep of a mirror shows ‹i1› µA at ‹a› V and ‹i2› µA at ‹b› V. Find its output resistance.", (b - a) / (i2 - i1) * 1e6, [(b - a) / (i2 - i1) * 1e5, b / i2 * 1e6, (i2 - i1) / (b - a) * 1e3], "Ω", r"\(\frac{‹b›-‹a›}{(‹i2›-‹i1›)\,\mu}\) Ω. The answer is ‹ANS›.")
c.cases(3, "Which mirror do you choose: {}?", {"Simple mirror": "the output goes down to 0.25 V, and an error of 5% is fine", "Standard cascode mirror": "the output stays above 1.2 V, and you want a very high output resistance with an easy bias", "Wide-swing cascode mirror": "you want high output resistance, but the output goes down to 0.5 V", "PMOS mirror": "the current must flow out of VDD into the load"}, "Use: {k}.")
c.cases(3, "What is the likely cause of this mirror error: {}?", {"Different VDS": "the current is 7% high when the output is at a high voltage", "Triode operation": "the current falls quickly when the output goes below 0.2 V", "VT mismatch": "the error is random and changes from chip to chip", "Ground wire drop": "the error grows for mirrors far from the reference", "Wrong ratio": "the current is exactly two times too large in each simulation"}, "The cause is: {k}.")

c.module(4, "Single-stage and differential amplifiers", "Amplifiers", "Open analog CMOS notes", r"""
Compute the gain of common-source, source follower and cascode stages
Design a five-transistor OTA for a gain and a bandwidth
Set the common-mode input range
Measure gain in the simulator
""", r"""
Common source, resistor load :: A_v=-g_m\,(R_D\parallel r_o)
Common source, active load :: A_v=-g_{m1}\,(r_{o1}\parallel r_{o2})
Source follower :: A_v=\frac{g_mR_S}{1+g_mR_S}
Source degeneration :: A_v\approx-\frac{g_mR_D}{1+g_mR_S}
Cascode stage :: A_v\approx-g_{m1}\left(g_{m2}r_{o2}r_{o1}\right)
Five-transistor OTA :: A_d=g_{m1}\,(r_{o2}\parallel r_{o4})
Gain-bandwidth of the OTA :: GBW=\frac{g_{m1}}{2\pi C_L}
Slew rate :: SR=\frac{I_{tail}}{C_L}
Lowest common-mode input :: V_{CM,min}=V_{ov5}+V_{GS1}
Gain in decibels :: A_{dB}=20\log|A|
""", r"""
# 4.1 Common source
@Common source, resistor load
@Common source, active load
@Source degeneration
With an active load, both r_o are about 1/(λI), so the gain is about **1/(λV_ov)**. It does not depend on the current.
ex: the lab amplifier
I = 100 µA, W/L = 10, λ_n = 0.1, λ_p = 0.12.
$ g_m&=\sqrt{2(300\,\mu)(10)(100\,\mu)}=775\ \mu\mathrm S
$ r_{o1}\parallel r_{o2}&=100\,\mathrm k\parallel83.3\,\mathrm k=45.5\ \mathrm{k\Omega}
$ A_v&=-775\,\mu(45.5\,\mathrm k)=-35
ans: −35 by hand. The simulator gives −40, because λ also raises the current

# 4.2 Other stages
| Stage | Gain | Use
| Common source | high, inverts | gain
| Source follower | near 1 | drive a load, shift the level
| Common gate | high, does not invert | low input resistance
| Cascode | very high | gain and less Miller effect
@Source follower
@Cascode stage

# 4.3 Differential pair and OTA
A differential pair takes the **difference** of two inputs and rejects what is common: noise of supply and ground.
!ota | Five-transistor OTA. | 460
@Five-transistor OTA
where: r_{o2},\ r_{o4} = output resistances of the two transistors at the output
@Gain-bandwidth of the OTA
@Slew rate
where: I_{tail} = tail current ; C_L = load capacitor
@Lowest common-mode input
Each side carries **half** of the tail current. Use I_tail/2 for g_m and r_o.

# 4.4 Measure it in ngspice
```
VD d 0 DC 0 AC 1
EP ip cm d 0 0.5
EN in cm d 0 -0.5
.control
ac dec 20 10 1g
meas ac av find vm(out) at=100
.endc
```
`AC 1` makes the output number equal to the gain. It is a small-signal analysis, so 1 V does **not** overdrive the circuit.
@Gain in decibels
First check with `op` that **every** transistor is in saturation. A wrong bias gives a wrong gain without any error message.

# 4.5 Design steps for an OTA
1. C_L and GBW give g_m1.
2. Slew rate or power gives I_tail.
3. g_m1 and I give V_ov1 and W/L of the input pair.
4. Common-mode range gives W/L of the tail and the load.
5. Gain gives L.
6. Simulate, then adjust one thing at a time.

tip: Do it like this
- Half the tail current on each side.
- gm for bandwidth, L for gain.
- Look at the bias point before the gain.

trap:
- The full tail current used for g_m1.
- An open-loop high-gain stage without the right DC input: the output sticks at a rail.
- 20 log for voltage gain, not 10 log.
""", r"""
In `VIN in 0 DC 0.7 AC 1`, what is `AC 1` for? :: A small-signal input of 1, so the output equals the gain :: A real 1 V sine wave :: The frequency :: The phase in degrees :: AC analysis is linear.
Your OTA has a tail current of 100 µA. Which current do you use for gm1? :: 50 µA :: 100 µA :: 200 µA :: 25 µA :: Each side has half.
The gain is much too low and V(out) is 1.79 V. What do you do first? :: Fix the DC input so that all devices are in saturation :: Raise the frequency :: Add a capacitor :: Change the plot scale :: The output sticks at a rail.
Which stage drives a low resistance with a gain near 1? :: Source follower :: Common source :: Cascode :: OTA without buffer :: Low output resistance.
Which change gives an OTA more GBW with the same load? :: More gm1 :: Longer L of the load :: A larger CL :: A lower tail current :: gm/2πCL.
Which change gives the OTA more DC gain? :: Longer L :: Shorter L :: A larger CL :: A smaller VDD :: Larger ro.
You double CL. The DC gain :: stays equal, and the GBW becomes half :: doubles :: becomes half, and the GBW stays :: becomes zero :: CL is open at DC.
A common-source stage with active load has twice the current and the same W/L. Its gain :: falls by √2 :: doubles :: stays equal :: rises by √2 :: 1/(λVov), Vov rises.
What does the PMOS mirror of an OTA do? :: Turns the two currents into one output :: Sets the tail current :: Stores charge :: Protects from ESD :: Differential to single-ended.
Which signal should a differential pair reject? :: The common-mode signal :: The differential signal :: The DC supply current :: The output :: CMRR.
A gain of 40 dB is :: 100 :: 40 :: 1000 :: 10 :: 20 log.
A gain of 80 is about :: 38 dB :: 80 dB :: 19 dB :: 8 dB :: 20 log 80.
Source degeneration makes the gain :: smaller but more linear :: larger and less linear :: infinite :: noisy only :: Feedback in the stage.
The input common mode of an NMOS pair is too low. What happens? :: The tail transistor leaves saturation :: The PMOS burns :: The gain doubles :: Nothing :: No room for Vov5 + VGS1.
Your slew rate is too low. What do you raise? :: The tail current :: The gain :: L of the pair :: The input resistance :: Itail/CL.
Which stage has less Miller effect? :: Cascode :: Common source with high gain :: Any stage with a large CGD :: Two common sources :: Small gain at the first drain.
In a DC sweep of an inverting amplifier, where do you read the gain? :: At the steepest slope :: At the flat top :: At VIN = 0 :: At the flat bottom :: dVout/dVin.
Which command gives you the bias currents and voltages? :: `op` :: `ac` :: `tran` :: `plot` :: Then `print @m1[id]`.
A PMOS input pair is a good choice when the input common mode is near :: ground :: VDD :: 10 V :: no limit :: And it has less flicker noise.
Why do you simulate with a load capacitor? :: The next stage is a capacitor, and it sets the bandwidth :: To raise the DC gain :: ngspice needs it to run :: To lower the noise to zero :: Realistic test.
You simulate a gain of 40 and the hand result is 35. What is right? :: This is a normal difference :: The simulator is wrong :: The hand result must be exact :: Use 75 :: Models differ.
What is the first number in the design of an OTA for a given CL and GBW? :: gm1 = 2π·GBW·CL :: W of the tail :: VDD :: L of the load :: Step 1.
The two halves of a pair must match. Which layout is best? :: Common centroid with dummies :: One at each corner of the chip :: Different directions :: One long, one wide :: Same gradients.
""")
@c.t(4)
def csr(r): i, vo, R = r.choice([50, 100, 200, 250]), r.choice([.15, .2, .25, .3]), r.choice([2, 4, 5, 8, 10]); gm = 2 * i * 1e-6 / vo; ro = 1 / (.1 * i * 1e-6); P = 1 / (1 / (R * 1e3) + 1 / ro); assert i * R < 1300; return N(r"A common-source stage has I = ‹i› µA, an overdrive of ‹vo› V, λ = 0.1 V⁻¹ and \(R_D\) = ‹R› kΩ. Find the voltage gain.", -gm * P, [gm * P, -gm * ro, -gm * P / 2], "", r"\[\begin{gathered}g_m=\frac{2(‹i›\,\mu)}{‹vo›}=‹gm›\ \mathrm S\\[3pt] R_D\parallel r_o=‹P›\ \Omega\end{gathered}\] \(-g_m(R_D\parallel r_o)\) gives ‹ANS›.")
@c.t(4)
def csa(r): vo, a, b = r.choice([.1, .15, .2, .25, .3]), r.choice([.05, .08, .1, .15]), r.choice([.06, .1, .12, .2]); return N(r"A common-source stage with a PMOS current-source load has an overdrive of ‹vo› V for the NMOS, \(\lambda_n\) = ‹a› and \(\lambda_p\) = ‹b› V⁻¹. Find the voltage gain.", -2 / (vo * (a + b)), [-2 / (vo * a), -1 / (vo * (a + b)), -2 * (a + b) / vo, 2 / (vo * (a + b))], "", r"\(-g_m(r_{o1}\parallel r_{o2})=-\frac{2}{V_{ov}(\lambda_n+\lambda_p)}=-\frac{2}{‹vo›(‹a›+‹b›)}\). The answer is ‹ANS›.")
@c.t(4)
def otag(r): it, w = r.choice([20, 40, 60, 100, 200]), r.choice([10, 20, 40, 60]); i = it / 2 * 1e-6; gm = math.sqrt(2 * KN * w * i); A = gm / (i * .22); return N(r"A five-transistor OTA has a tail current of ‹it› µA and an input pair with W/L = ‹w› (\(K_P\) = 300 µA/V², \(\lambda_n\) = 0.1, \(\lambda_p\) = 0.12 V⁻¹). Find its DC gain.", A, [math.sqrt(2 * KN * w * 2 * i) / (2 * i * .22), A * 2, gm / (i * .1)], "", r"Each side carries ‹it/2› µA. \[\begin{gathered}g_m=\sqrt{2(300\,\mu)(‹w›)(‹it/2›\,\mu)}=‹gm›\ \mathrm S\\[3pt] r_{o2}\parallel r_{o4}=\frac{1}{0.22(‹it/2›\,\mu)}=‹1/(.22*i)›\ \Omega\end{gathered}\] The product is ‹ANS›.")
@c.t(4)
def gbw(r):
    g, C = r.choice([200, 400, 500, 800, 1000, 1600]), r.choice([.5, 1, 2, 5, 10]); k = r.random() < .5; f = g * 1e-6 / (2 * pi * C * 1e-12); G = r.choice([5, 10, 20, 50, 100]); return E_(r"An OTA has \(g_{m1}\) = ‹g› µS and drives ‹C› pF. Find its gain-bandwidth product.", f, [f * 2 * pi, f / 2, f * 1.6], "Hz", r"\(\frac{‹g›\,\mu}{2\pi(‹C›\,\mathrm p)}\) Hz. The answer is ‹ANS›.") if k else E_(r"You need a GBW of ‹G› MHz with a load of ‹C› pF. Which \(g_{m1}\) do you need?", 2 * pi * G * 1e6 * C * 1e-12, [G * 1e6 * C * 1e-12, 4 * pi * G * 1e6 * C * 1e-12, G * 1e6 * C * 1e-12 * 3], "S", r"\(2\pi(‹G›\times10^6)(‹C›\times10^{-12})\) S. The answer is ‹ANS›.")
@c.t(4)
def slew(r): i, C = r.choice([10, 20, 50, 100, 200]), r.choice([.5, 1, 2, 5, 10]); return N(r"An OTA has a tail current of ‹i› µA and a load of ‹C› pF. Find the slew rate.", i / C, [i / C / 2, i * C, 2 * i / C], "V/\\mu s", r"\(\frac{‹i›\,\mu}{‹C›\,\mathrm p}\). The answer is ‹ANS›.")
@c.t(4)
def sfol(r): g, R = r.choice([.5, 1, 2, 4]), r.choice([1, 2, 5, 10]); return N(r"A source follower has \(g_m\) = ‹g› mS and a load of ‹R› kΩ. Find its voltage gain (no body effect).", g * R / (1 + g * R), [g * R, 1 / (1 + g * R), 1], "", r"\(\frac{‹g*R›}{1+‹g*R›}\). The answer is ‹ANS›.", 3)
@c.t(4)
def cmr(r): a, b = r.choice([.1, .15, .2, .25]), r.choice([.1, .12, .15, .2]); return N(r"An NMOS pair has an overdrive of ‹b› V (\(V_T\) = 0.45 V), and its tail transistor has ‹a› V. Find the lowest common-mode input.", a + b + .45, [a + b, .45 + b, .45 + a - b if a > b else .45 + 2 * b + 2 * a], "V", r"\(‹a›+(0.45+‹b›)\) V. The answer is ‹ANS›.")
@c.t(4)
def dbs(r): A = r.choice([12, 25, 40, 63, 80, 102, 158, 320, 4325]); return N(r"ngspice prints `av = ‹A›` for the measurement of vm(out). Express the gain in dB.".replace("`av = ‹A›`", "<code>av = ‹A›</code>"), 20 * math.log10(A), [10 * math.log10(A), A, 20 * math.log(A)], "dB", r"\(20\log‹A›\) dB. The answer is ‹ANS›.", 4)
c.cases(4, "Which stage do you use: {}?", {"Common source": "you need gain, and an inverted output is fine", "Source follower": "you must drive 1 kΩ with a gain near 1", "Cascode": "you need gain above 60 dB from one branch", "Common gate": "the source of the signal is a current, and you need a low input resistance", "Differential pair": "the signal is the small difference of two noisy wires"}, "Use: {k}.")

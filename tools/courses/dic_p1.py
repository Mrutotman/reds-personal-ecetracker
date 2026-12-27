from dic_core import *

c.module(1, "CMOS inverter and static characteristics", "CMOS inverter", "Open CMOS VLSI notes", r"""
Size an inverter for a switching point in the middle
Read noise margins from a transfer curve
Compute delay and power
Measure all of these in ngspice
""", r"""
Switching point :: V_M=\frac{V_{DD}-|V_{Tp}|+V_{Tn}\sqrt{\beta_n/\beta_p}}{1+\sqrt{\beta_n/\beta_p}}
Strength ratio :: \frac{\beta_n}{\beta_p}=\frac{K_{Pn}(W/L)_n}{K_{Pp}(W/L)_p}
Noise margin low :: NM_L=V_{IL}-V_{OL}
Noise margin high :: NM_H=V_{OH}-V_{IH}
Delay with an RC model :: t_p=0.69\,RC_L
Mean delay :: t_p=\frac{t_{pHL}+t_{pLH}}{2}
Dynamic power :: P=\alpha\,C\,V_{DD}^2\,f
Energy of one full cycle :: E=C\,V_{DD}^2
Leakage power :: P=V_{DD}\,I_{leak}
Ring oscillator :: f=\frac{1}{2N\,t_p}
""", r"""
# 1.1 How it works
!inverter | CMOS inverter and its transfer curve. | 540
- Input 0: the **PMOS** is on, and the output goes to V_DD.
- Input 1: the **NMOS** is on, and the output goes to ground.
- In a stable state, one of them is off, so almost **no current** flows.

# 1.2 Switching point
@Switching point
@Strength ratio
Holes are slower than electrons, so a PMOS of the same size is weaker. For V_M in the middle, make the PMOS **wider** by K_Pn/K_Pp.
ex: size the lab inverter
K_Pn = 300, K_Pp = 70 µA/V², same L, W_n = 1 µm.
$ W_p&=1\left(\frac{300}{70}\right)=4.3\ \mu\mathrm m
ans: 4.3 µm. ngspice gives V_M = 0.902 V with a 1.8 V supply
In real chips, designers often use a ratio of only 2. The gate is smaller and faster on average, and V_M is a little low.

# 1.3 Noise margins
V_IL and V_IH are the points where the slope of the curve is **−1**.
@Noise margin low
@Noise margin high
| Lab inverter | V_IL | V_IH | V_OH | V_OL
| W_p = 1 µm | 0.58 | 0.83 | 1.74 | 0.12
| W_p = 4.3 µm | 0.77 | 1.04 | 1.69 | 0.11

# 1.4 Delay
@Delay with an RC model
@Mean delay
Measure from 50% of the input to 50% of the output.
```
meas tran tphl trig v(in) val=0.9 rise=1 targ v(out) val=0.9 fall=1
```
@Ring oscillator
where: N = odd number of inverters

# 1.5 Power
@Dynamic power
where: \alpha = part of the clock cycles in which the node makes a full charge ; C = switched capacitance ; f = clock frequency
@Energy of one full cycle
@Leakage power
Lower **V_DD** helps most, because it is squared. But the gates get slower.

tip: Do it like this
- Wp/Wn = 2 to 4 for equal strength.
- Plot v(out) and v(in) together: they cross at VM.
- Halve VDD: a quarter of the dynamic energy.

trap:
- Source and body of the PMOS tied to ground.
- Delay measured from 0% in place of 50%.
- α forgotten: a clock has α = 1, data often 0.1.
""", r"""
In a CMOS inverter with input 0, which transistor conducts? :: The PMOS :: The NMOS :: Both :: None :: Output is VDD.
Why is the PMOS usually wider than the NMOS? :: Holes are slower than electrons :: It needs more heat :: The well is large :: It is cheaper :: Lower KP.
Your VM is 0.75 V with VDD = 1.8 V. How do you bring it to 0.9 V? :: Make the PMOS wider :: Make the NMOS wider :: Raise the load :: Lower L of both :: A stronger pull-up.
How do you find VM in the simulator? :: The point where v(out) equals v(in) :: Where v(out) is 0 :: Where the current is zero :: At VDD :: The curves cross.
Where are VIL and VIH on the curve? :: Where the slope is −1 :: Where the slope is 0 :: At VM :: At VDD/2 always :: Unity gain points.
A gate has VOH = 1.7 V and the next one needs VIH = 1.0 V. NMH is :: 0.7 V :: 2.7 V :: 1.0 V :: 1.7 V :: VOH − VIH.
You halve VDD. The dynamic energy becomes :: one quarter :: one half :: equal :: double :: V squared.
You double the clock. The dynamic power :: doubles :: is four times as large :: stays equal :: becomes half :: Linear in f.
A static CMOS gate that does not switch uses :: only leakage power :: full power :: CV²f :: no supply at all :: One path is always off.
You doubled both widths of an inverter with a large external load. The delay is about :: half :: double :: equal :: a quarter :: Half the resistance.
You doubled both widths, but the load is only the gate's own drain capacitance. The delay is about :: equal :: half :: double :: zero :: R falls and C rises.
A ring oscillator needs a number of inverters that is :: odd :: even :: a power of two :: prime :: Net inversion.
What do you measure with a ring oscillator on a chip? :: The speed of the process :: The die size :: The noise margin :: The pin count :: Process monitor.
Where do you connect the body of the PMOS? :: VDD :: Ground :: The output :: The input :: n-well.
Both transistors conduct for a short time during a transition. This current is called :: short-circuit current :: leakage :: bias current :: tail current :: Use sharp input edges.
Your output reaches only 1.35 V for a logic 1. Which error is likely? :: An NMOS is used to pull up :: The load is too small :: VDD is too high :: The PMOS is too wide :: It loses VT.
Which signal has the highest activity factor? :: The clock :: The reset :: A data bit :: An enable :: Two edges for each cycle.
In a slow input ramp, what grows? :: Short-circuit power :: Noise margin :: Yield :: VT :: Both devices are on for longer.
In small processes, more leakage comes from :: a lower VT :: a longer L :: a thicker oxide :: fewer transistors :: Subthreshold current.
A slope of −1 on the curve is the limit, because noise :: is not amplified below VIL and above VIH :: is always amplified :: is zero :: adds to VDD :: Gain below 1.
`.dc VIN 0 1.8 0.001` gives you :: the transfer curve :: the delay :: the energy of one cycle :: the noise :: DC sweep.
Which analysis gives the delay? :: `.tran` :: `.dc` :: `.ac` :: `.op` :: Time.
Which measure gives you the energy of one cycle? :: VDD times the charge from the supply :: The peak of the output :: The delay :: The load only :: Integrate the current.
""")
@c.t(1)
def vm(r):
    v, a, w = r.choice([1.8, 1.2, 3.3]), r.choice([300, 250]), r.choice([1, 1.5, 2, 2.5, 3, 4]); vt = {1.8: .45, 1.2: .35, 3.3: .7}[v]; b = 70; q = math.sqrt(a / (b * w)); return N(r"An inverter has \(V_{DD}\) = ‹v› V, \(V_{Tn}=|V_{Tp}|\) = ‹vt› V, \(K_{Pn}\) = ‹a› and \(K_{Pp}\) = 70 µA/V². The PMOS is ‹w› times as wide as the NMOS. Find \(V_M\).", (v - vt + vt * q) / (1 + q), [v / 2, (v - vt) / (1 + q), (v - vt + vt / q) / (1 + 1 / q)], "V", r"\(\sqrt{\frac{\beta_n}{\beta_p}}=\sqrt{\frac{‹a›}{70(‹w›)}}=‹q›\). \(\frac{‹v›-‹vt›+‹vt›(‹q›)}{1+‹q›}\) V. The answer is ‹ANS›.", 3) if w != 1 or v != 1.8 else vm(r)
@c.t(1)
def nm(r):
    il, ih, oh, ol = r.choice([.55, .6, .7, .75, .77]), r.choice([.95, 1, 1.04, 1.1]), r.choice([1.65, 1.7, 1.75, 1.8]), r.choice([0, .05, .1, .12]); k = r.random() < .5; return N(r"A gate has \(V_{IL}\) = ‹il› V, \(V_{IH}\) = ‹ih› V, \(V_{OH}\) = ‹oh› V and \(V_{OL}\) = ‹ol› V. Find the noise margin ‹'low' if k else 'high'›.", il - ol if k else oh - ih, [oh - ih if k else il - ol, ih - il, oh - il], "V", r"\(‹il›-‹ol›\) V. The answer is ‹ANS›." if k else r"\(‹oh›-‹ih›\) V. The answer is ‹ANS›.")
@c.t(1)
def dly(r): R, C = r.choice([.5, 1, 2, 5, 8, 10]), r.choice([5, 10, 20, 50, 100]); return E_(r"The on resistance of an inverter is ‹R› kΩ, and the load is ‹C› fF. Estimate the delay.", .69 * R * C * 1e-12, [R * C * 1e-12, 2.2 * R * C * 1e-12, .345 * R * C * 1e-12], "s", r"\(0.69(‹R›\times10^3)(‹C›\times10^{-15})\) s. The answer is ‹ANS›.")
@c.t(1)
def pwr(r):
    a, C, V, f = r.choice([.1, .15, .2, .25, 1]), r.choice([10, 50, 100, 200, 500]), r.choice([.8, .9, 1, 1.2, 1.8]), r.choice([50, 100, 200, 500, 1000]); P = a * C * 1e-12 * V * V * f * 1e6; return E_(r"A block switches ‹C› pF in total with an activity of ‹a› at ‹f› MHz and \(V_{DD}\) = ‹V› V. Find the dynamic power.", P, [P / a if a != 1 else P / 2, a * C * 1e-12 * V * f * 1e6 if V != 1 else P * 2, P / 2, P * 3], "W", r"\(‹a›(‹C›\times10^{-12})(‹V›)^2(‹f›\times10^6)\) W. The answer is ‹ANS›.")
@c.t(1)
def ring(r): n_, t = r.choice([5, 7, 11, 15, 21, 31, 101]), r.choice([10, 17, 20, 25, 40, 50]); f = 1 / (2 * n_ * t * 1e-12); k = r.random() < .5; return E_(r"A ring oscillator has ‹n_› inverters with a mean delay of ‹t› ps. Find its frequency.", f, [2 * f, f / 2, f * n_], "Hz", r"\(\frac{1}{2(‹n_›)(‹t›\times10^{-12})}\) Hz. The answer is ‹ANS›.") if k else E_(r"A ring oscillator with ‹n_› inverters runs at ‹eng(f,'Hz')›. Find the delay of one inverter.", t * 1e-12, [2 * t * 1e-12, t * n_ * 1e-12, t * 1e-12 / 2], "s", r"\(\frac{1}{2(‹n_›)(‹f›)}\) s. The answer is ‹ANS›.")
@c.t(1)
def scal(r): a, b = r.choice([(1.8, 1.2), (1.2, .9), (1.2, .6), (1, .8), (3.3, 1.8), (1.8, .9)]); g = r.choice([1, 1, .5, 2]); v = (b / a) ** 2 * g; return N(r"A chip goes from \(V_{DD}\) = ‹a› V to ‹b› V" + (", with the same clock." if g == 1 else r", and the clock becomes ‹'half' if g == .5 else 'two times'› as fast.") + " Find the new dynamic power in percent of the old one.", v * 100, [b / a * g * 100, (1 - v) * 100 if v < .97 else 50, (b / a) ** 3 * g * 100], r"\%", r"\(\left(\frac{‹b›}{‹a›}\right)^2(‹g›)\times100\). The answer is ‹ANS›.")
c.cases(1, "What is the error in this inverter: {}?", {"PMOS and NMOS exchanged": "the output follows the input and never reaches VDD or ground", "PMOS too narrow": "it works, but VM is 0.7 V for a 1.8 V supply, and the rising edge is slow", "Missing PMOS body contact": "LVS reports a floating n-well", "Load too large": "both edges are slow, and VM is correct", "Short to VDD": "the output is 1.8 V for every input, and a large current flows when the input is 1"}, "The error is: {k}.")

c.module(2, "Combinational logic gates and sizing", "Gates, sizing", "Open CMOS VLSI notes", r"""
Draw the transistor network of any CMOS gate
Size series transistors for equal strength
Use logical effort to choose stages and sizes
Compare gates by delay and transistor count
""", r"""
Transistors in a static CMOS gate :: N=2\times\text{inputs}
Series width :: W_{each}=n\,W_{inv}
Gate delay :: d=g\,h+p
Path effort :: F=G\,B\,H
Best stage effort :: \hat f=F^{1/N}
Path delay :: D=N\,F^{1/N}+P
Best number of stages :: \hat N\approx\log_4F
Input capacitance of a stage :: C_{in}=\frac{g\,C_{out}}{\hat f}
""", r"""
# 2.1 Build a gate
Every static CMOS gate has a **pull-down** network (NMOS) and a **pull-up** network (PMOS).
- NMOS in **series** = AND. NMOS in **parallel** = OR. The output is inverted.
- The PMOS network is the **dual**: series becomes parallel.
!nand | NAND2 and NOR2. | 520
@Transistors in a static CMOS gate
| Gate | Function | Transistors
| Inverter | not A | 2
| NAND2, NOR2 | not (AB), not (A+B) | 4
| AOI21 | not (AB + C) | 6
| AND2 | NAND2 + inverter | 6
| XOR2 | A ⊕ B | 8 to 12

# 2.2 Size series transistors
n transistors in series have n times the resistance. Make each one **n times wider**.
@Series width
ex: a NAND3 with the strength of the unit inverter
The unit inverter has W_n = 1 and W_p = 2.
$ W_n&=3\times1=3
$ W_p&=2\ \text{(parallel, one is enough)}
ans: NMOS 3, PMOS 2
A **NOR** has the slow PMOS in series, so it gets large. Designers like **NAND** more.
In the lab, a NAND2 with W_n = 1 µm needed 41 ps to fall. With 2 µm it needed 22 ps, close to the inverter (18 ps).

# 2.3 Logical effort
@Gate delay
where: d = delay in units of τ ; g = logical effort ; h = electrical effort, C_out/C_in ; p = parasitic delay
| Gate | g | p
| Inverter | 1 | 1
| NAND2 | 4/3 | 2
| NAND3 | 5/3 | 3
| NOR2 | 5/3 | 2
| NOR3 | 7/3 | 3
For a path:
@Path effort
where: G = product of all g ; B = branching ; H = C of the load divided by C of the input
@Best stage effort
@Path delay
@Best number of stages
Each stage should have an effort of about **4**. So a large load needs a chain of growing inverters.
@Input capacitance of a stage
Work from the load back to the input.
ex: drive 64 units from 1 unit with inverters
$ \hat N&=\log_464=3
$ \hat f&=64^{1/3}=4
$ D&=3(4)+3(1)=15\,\tau
ans: 3 inverters with sizes 1, 4, 16

# 2.4 Other tips
- The input that arrives **last** goes **closest to the output**.
- Break a gate with more than 4 inputs into two stages.
- **Pass gates** and **transmission gates** save transistors in multiplexers and XOR gates. An NMOS alone passes a weak 1, a PMOS a weak 0.

tip: Do it like this
- Write the function as NOT(...), then series = AND, parallel = OR.
- Stage effort near 4.
- NAND before NOR.

trap:
- An AND gate drawn with 4 transistors. It needs 6.
- The widths of parallel transistors multiplied too.
- Sizes computed from the input to the load.
""", r"""
In a pull-down network, two NMOS in series give :: AND :: OR :: XOR :: NOT :: Both must be on.
The PMOS network of a NAND2 is :: two PMOS in parallel :: two PMOS in series :: one PMOS :: no PMOS :: The dual.
How many transistors has a static CMOS NAND3? :: 6 :: 3 :: 8 :: 4 :: 2 for each input.
How many transistors has an AND2 in static CMOS? :: 6 :: 4 :: 2 :: 8 :: NAND2 + inverter.
Which function has NMOS A and B in series, with C in parallel to both? :: NOT(AB + C) :: NOT((A+B)C) :: AB + C :: NOT(ABC) :: AOI21.
Why do designers prefer NAND to NOR? :: The series transistors are the faster NMOS :: NOR does not work :: NAND has fewer inputs :: NAND has no PMOS :: PMOS in series are slow.
Three NMOS are in series. To match one unit NMOS, each must be :: 3 times wider :: 3 times longer :: equal :: 3 times narrower :: Resistance adds.
In a NAND2, input A arrives last. Where do you connect it? :: To the NMOS next to the output :: To the NMOS next to ground :: To VDD :: It does not matter :: The inner node is already low.
The best effort for each stage is about :: 4 :: 1 :: 10 :: 0.5 :: 3 to 5 is fine.
You must drive a load of 256 times your input. How many inverters are best? :: 4 :: 1 :: 2 :: 8 :: log₄ 256.
What is the logical effort of an inverter? :: 1 :: 4/3 :: 2 :: 0 :: Definition.
What is the logical effort of a NAND2 (PMOS 2, NMOS 1 in the inverter)? :: 4/3 :: 5/3 :: 1 :: 2 :: (2+2)/3.
What is the logical effort of a NOR2 (PMOS 2, NMOS 1 in the inverter)? :: 5/3 :: 4/3 :: 1 :: 7/3 :: (4+1)/3.
What does h mean in d = gh + p? :: Load capacitance divided by input capacitance :: Height of the cell :: Number of inputs :: Hold time :: Electrical effort.
Your 8-input NAND is slow. What do you do? :: Split it into smaller gates in two stages :: Add a ninth input :: Use only PMOS :: Remove the load :: Series stack too long.
A single NMOS pass transistor passes a 1.8 V input as about :: 1.8 V − VT :: 1.8 V :: 0 V :: 0.9 V :: Weak 1.
A transmission gate has :: an NMOS and a PMOS in parallel :: two NMOS in series :: one inverter :: a capacitor :: Passes 0 and 1 well.
In the lab, you doubled the NMOS of the NAND2. Which delay became about half? :: tpHL :: tpLH :: Both :: None :: NMOS pull down.
Which gate is the largest for equal drive strength? :: NOR4 :: NAND4 :: Inverter :: NAND2 :: Four PMOS in series.
A cell library offers INV_X1, X2, X4. What does X4 mean? :: 4 times the drive strength :: 4 inputs :: 4 inverters in series :: 4 V :: Wider transistors.
What gets worse when you use X4 cells everywhere? :: Area, power and the load of the stage before :: The logic function :: The DRC rules :: VT :: Use them where needed.
Which stage sizes do you find first in logical effort? :: The last stage, then go back to the input :: The first :: The middle :: All the same :: Start at the load.
A path has G = 4/3, B = 2, H = 12. F is :: 32 :: 24 :: 16 :: 15.3 :: Product.
""")
@c.t(2)
def lh(r):
    g, p, t = r.choice([(1, 1, "inverter"), (4 / 3, 2, "NAND2"), (5 / 3, 3, "NAND3"), (5 / 3, 2, "NOR2"), (7 / 3, 3, "NOR3")]); h = r.choice([2, 3, 4, 5, 6, 8]); gs = {1: "1", 4 / 3: r"\frac43", 5 / 3: r"\frac53", 7 / 3: r"\frac73"}[g]; return N(r"A ‹t› (g = \(‹gs›\), p = ‹p›) drives ‹h› times its input capacitance. Find its delay in units of τ.", g * h + p, [g * h, g + h + p, h + p if g != 1 else h - 1 or 2], "", r"\(‹gs›(‹h›)+‹p›\). The answer is ‹ANS›.")
@c.t(2)
def chn(r):
    n_, f = r.choice([(2, 4), (3, 4), (4, 4), (3, 3), (2, 5), (3, 5), (2, 3), (4, 3)]); H = f ** n_; k = r.randint(0, 2); return [N(r"A chain of ‹n_› inverters drives a load of ‹H› times the input capacitance. Find the best effort of each stage.", f, [H / n_, H ** .5 if n_ != 2 else H / 4, f + n_], "", r"\(‹H›^{1/‹n_›}\). The answer is ‹ANS›."), N(r"A chain of ‹n_› inverters (p = 1) drives a load of ‹H› times the input capacitance, with the best sizes. Find the delay in units of τ.", n_ * f + n_, [n_ * f, H + n_, f + 1], "", r"\(\hat f=‹H›^{1/‹n_›}=‹f›\). \(‹n_›(‹f›)+‹n_›(1)\). The answer is ‹ANS›."), N(r"A chain of ‹n_› inverters drives ‹H› unit loads from an input of 1 unit. Find the size of the last inverter.", H / f, [f, H / 2, H], "", r"\(\hat f=‹f›\). \(\frac{‹H›}{‹f›}\). The answer is ‹ANS›.")][k]
@c.t(2)
def ser(r):
    t, n_ = r.choice([("NAND", 2), ("NAND", 3), ("NAND", 4), ("NOR", 2), ("NOR", 3), ("NOR", 4)]); wn, wp = r.choice([(1, 2), (.5, 1), (1, 4.3), (2, 4), (.42, .84)]); a, b = (n_ * wn, wp) if t == "NAND" else (wn, n_ * wp); f = lambda x, y: f"NMOS {x:g} µm, PMOS {y:g} µm"; return Mc(r"The reference inverter has W = ‹wn› µm (NMOS) and ‹wp› µm (PMOS). Size a ‹t›‹n_› for the same strength in the worst case.", [f(a, b), f(b if False else (wn if t == 'NAND' else n_ * wn), (n_ * wp if t == 'NAND' else wp)), f(wn, wp), f(n_ * wn, n_ * wp)], r"The ‹'NMOS' if t == 'NAND' else 'PMOS'› are in series, so each one is ‹n_› times wider. The others are in parallel and keep their width.")
@c.t(2)
def cnt2(r): f, n_ = r.choice([("NOT(AB + C)", 6), ("NOT(ABC)", 6), ("NOT((A + B)C)", 6), ("NOT(AB + CD)", 8), ("NOT(A + B + C + D)", 8), ("AB (NAND2 and inverter)", 6), ("A + B (NOR2 and inverter)", 6), ("NOT((A + B)(C + D))", 8), ("NOT(ABCD)", 8), ("ABC (NAND3 and inverter)", 8)]); return I(r"How many transistors does this static CMOS function need: ‹f›?", n_, [n_ // 2, n_ + 2, n_ - 2], "", r"Each input of a gate needs one NMOS and one PMOS, and an inverter needs two. The answer is ‹ANS›.")
@c.t(2)
def logicv(r):
    F_ = r.choice([("AB + C", lambda a, b, d: a & b | d), ("(A + B)C", lambda a, b, d: (a | b) & d), ("ABC", lambda a, b, d: a & b & d), ("A + BC", lambda a, b, d: a | b & d)]); a, b, d_ = [r.randint(0, 1) for _ in range(3)]; v = 1 - F_[1](a, b, d_); return Mc(r"The pull-down network of a static CMOS gate conducts when ‹F_[0]› = 1. The inputs are A = ‹str(a)›, B = ‹str(b)›, C = ‹str(d_)›. What is the output?", [f"{v}, because the pull-{'up' if v else 'down'} network conducts", f"{1 - v}, because the pull-{'down' if v else 'up'} network conducts", "High impedance, because no network conducts", "A short, because both networks conduct"], r"‹F_[0]› = ‹str(1-v)›, so the pull-down network ‹'is off' if v else 'conducts'›.")
@c.t(2)
def path(r):
    G, B, H, n_ = r.choice([(4 / 3, 1, 12, 2), (4 / 3, 2, 24, 3), (20 / 9, 2, 14.4, 3), (16 / 9, 2, 18, 3), (4 / 3, 3, 16, 3), (5 / 3, 2, 4.8, 2)]); F_ = G * B * H; f = F_ ** (1 / n_); gs = {4 / 3: r"\frac43", 20 / 9: r"\frac{20}{9}", 16 / 9: r"\frac{16}{9}", 5 / 3: r"\frac53"}[G]; return N(r"A path of ‹n_› stages has \(G=‹gs›\), B = ‹B› and H = ‹H›. Find the best effort of each stage.", f, [F_ / n_, F_, (B * H) ** (1 / n_)], "", r"\[F=‹gs›(‹B›)(‹H›)=‹F_›\] \(‹F_›^{1/‹n_›}\). The answer is ‹ANS›.", 3)
c.cases(2, "Which gate is this: {}?", {"NAND2": "two NMOS in series to ground, and two PMOS in parallel to VDD", "NOR2": "two NMOS in parallel to ground, and two PMOS in series to VDD", "Inverter": "one NMOS and one PMOS with a common gate", "Transmission gate": "an NMOS and a PMOS side by side between input and output", "AOI21": "A and B NMOS in series, with a C NMOS in parallel to them", "Tri-state inverter": "an inverter with two more transistors that can cut it off from both supplies"}, "It is: {k}.")
c.cases(2, "What do you do to fix this path: {}?", {"Add a chain of growing inverters": "a small gate drives a large output pad", "Split the gate": "a NAND8 has a very slow falling edge", "Move the late input": "the critical signal goes to the NMOS next to ground", "Use a smaller cell": "an X8 cell drives only one short wire and loads the gate before it", "Replace NOR with NAND logic": "a path has three NOR4 gates in a row"}, "The fix is: {k}.")

c.module(3, "Sequential circuits and timing", "Sequential, timing", "Open digital design and VLSI notes", r"""
Write registers and state machines in Verilog
Check setup and hold time of a path
Find the highest clock frequency
Move a signal safely to another clock domain
""", r"""
Setup check :: T\ge t_{cq}+t_{logic}+t_{setup}-t_{skew}
Highest frequency :: f_{max}=\frac{1}{t_{cq}+t_{logic}+t_{setup}}
Setup slack :: S=T-(t_{cq}+t_{logic}+t_{setup})+t_{skew}
Hold check :: t_{cq}+t_{logic,min}\ge t_{hold}+t_{skew}
Hold slack :: S_h=t_{cq}+t_{logic,min}-t_{hold}-t_{skew}
Mean time between failures :: MTBF=\frac{e^{t_r/\tau}}{T_0\,f_{clk}\,f_{data}}
Pipeline throughput :: \frac{\text{results}}{\text{second}}=f_{clk}
State bits :: n=\lceil\log_2(\text{states})\rceil
""", r"""
# 3.1 Latch and flip-flop
- A **latch** is open while the clock is 1.
- A **flip-flop** takes the input only at the clock **edge**. Use flip-flops.
```
always @(posedge clk or negedge rst_n)
  if (!rst_n) q <= 1'b0;
  else        q <= d;
```
In a clocked block, use **`<=`** (nonblocking). In a combinational block `always @(*)`, use **`=`**.

# 3.2 Setup and hold
!timing | Setup and hold time around the clock edge. | 520
@Setup check
where: t_{cq} = clock to output of the first flip-flop ; t_{logic} = longest logic delay ; t_{setup} = setup time of the second flip-flop ; t_{skew} = how much later the clock comes to the second flip-flop
@Highest frequency
@Setup slack
@Hold check
@Hold slack
| Violation | Fix
| Setup | faster logic, pipeline, or a **slower clock**
| Hold | add **buffers** to the short path. A slower clock does **not** help
ex: one path
t_cq = 0.15 ns, logic 1.6 ns, setup 0.1 ns, clock 500 MHz (2 ns).
$ S&=2-(0.15+1.6+0.1)=0.15\ \mathrm{ns}
$ f_{max}&=\frac{1}{1.85\,\mathrm{ns}}=541\ \mathrm{MHz}
ans: the path passes with a slack of 0.15 ns

# 3.3 State machines
Write three parts: the **state register**, the **next state**, and the **output**.
!fsm | States of the pattern detector in Lab 3. | 460
@State bits
- **Binary** code: few flip-flops.
- **One-hot** code: one flip-flop for each state, simple fast logic.
- Give each `case` a **default**, and each signal a value in every branch.

# 3.4 Pipeline
Cut long logic in two with registers. The clock can be nearly twice as fast. The **latency** in cycles grows, the **throughput** rises.
@Pipeline throughput

# 3.5 Two clocks
A signal from another clock can change at the edge. Then the flip-flop may stay between 0 and 1 for a while: **metastability**.
- One bit: **two flip-flops in a row** (synchronizer).
- A bus: a handshake or an asynchronous **FIFO** with Gray-code pointers.
@Mean time between failures
where: t_r = time to settle ; \tau,\ T_0 = constants of the flip-flop

tip: Do it like this
- <= in clocked blocks, = in combinational blocks.
- Hold problems: add delay.
- Synchronize each outside signal, also buttons.

trap:
- A hold violation "fixed" with a slower clock.
- A bus sent through a row of 2-flop synchronizers.
- A reset that is released at the clock edge without a synchronizer.
""", r"""
Which assignment do you use in `always @(posedge clk)`? :: `<=` :: `=` :: `==` :: `assign` :: Nonblocking.
Which assignment do you use in `always @(*)`? :: `=` :: `<=` :: `<<` :: `===` :: Blocking.
A path fails setup by 0.2 ns in a finished chip. What can you still do? :: Run it with a slower clock :: Add a buffer in the chip :: Raise the temperature :: Lower VDD :: Hold cannot be fixed like this.
A path fails hold by 0.05 ns in the design. What do you do? :: Add buffers to the short path :: Slow down the clock :: Add logic to the longest path of another block :: Remove the flip-flop :: More delay.
A finished chip has a hold violation. A slower clock :: does not help :: fixes it :: makes it worse only at night :: doubles the slack :: No T in the hold check.
What makes the setup check harder? :: Longer logic :: A longer clock period :: A shorter tcq :: A smaller setup time :: tlogic.
Where do hold violations usually appear? :: Between flip-flops with little logic, as in shift registers :: In long multipliers :: In the pads :: In the ROM :: Short paths.
How many flip-flops does a one-hot machine with 6 states need? :: 6 :: 3 :: 2 :: 12 :: One for each state.
How many flip-flops does a binary machine with 6 states need? :: 3 :: 6 :: 2 :: 4 :: ⌈log₂ 6⌉.
You push a button that is not synchronous to the clock. What do you need? :: A two-flop synchronizer :: A longer wire :: A latch only :: A larger pull-up :: Also debounce it.
How do you move a 16-bit bus between two clocks? :: With an asynchronous FIFO or a handshake :: With 16 synchronizers side by side :: With a latch :: With a longer clock :: Bits could arrive in different cycles.
What is metastability? :: The flip-flop output stays between 0 and 1 for some time :: The chip is too hot :: The clock stops :: A layout error :: After a setup or hold violation.
You put a register in the middle of a 4 ns path. The clock can now run at about :: 500 MHz :: 250 MHz :: 125 MHz :: 1 GHz :: 2 ns (without overhead).
What does a pipeline make worse? :: Latency in cycles :: Throughput :: fmax :: Yield :: More stages.
In this code, what is q after the edge if a = 1, q was 0: `t <= a; q <= t;` (t was 0)? :: 0 :: 1 :: x :: z :: The old t is used.
With blocking assignments `t = a; q = t;` in a clocked block, q after the edge is (a = 1): :: 1, so only one flip-flop is made :: 0 :: x :: z :: t is updated first.
What does `negedge rst_n` in the sensitivity list make? :: An asynchronous active-low reset :: A synchronous reset :: A second clock domain :: A latch :: rst_n = 0 resets at once.
Which state code changes one bit at a time in a sequence? :: Gray :: Binary :: One-hot :: ASCII :: Used in FIFO pointers.
Positive skew (the second clock comes later) :: helps setup and hurts hold :: hurts setup and helps hold :: helps both :: hurts both :: More time for data, but new data may come too soon.
Slack is −0.1 ns. The design :: is too slow for this clock :: has spare time :: has no clock :: is perfect :: Setup violation.
What is the critical path? :: The path with the smallest slack :: The longest wire :: The path with the most fan-out :: The clock tree :: It sets fmax.
Which tool checks all paths without test vectors? :: Static timing analysis :: A waveform viewer :: DRC :: SPICE of the full chip :: OpenSTA is a free one.
Your FSM hangs in a state that you did not define. What was missing? :: A default branch back to a safe state :: A second clock :: More outputs :: An initial block in the testbench :: Recovery.
""")
def tp(r): return r.choice([.05, .08, .1, .15, .2]), r.choice([.03, .05, .08, .1]), r.choice([.6, .8, 1.2, 1.5, 1.9, 2.5, 3.2, 4])
@c.t(3)
def fmx(r): q, s, l = tp(r); T = q + s + l; return E_(r"A path has \(t_{cq}\) = ‹q› ns, a logic delay of ‹l› ns and a setup time of ‹s› ns. Find the highest clock frequency.", 1e9 / T, [1e9 / l, 1e9 / (T * 2), 1e9 / (q + s) / 4], "Hz", r"\(T=‹q›+‹l›+‹s›=‹T›\) ns. \(\frac{1}{‹T›\times10^{-9}}\) Hz. The answer is ‹ANS›.")
@c.t(3)
def slk(r):
    q, s, l = tp(r); f = r.choice([200, 250, 400, 500, 800, 1000]); T = 1000 / f; k = r.choice([0, 0, .05, .1, -.05]); S_ = T - q - s - l + k; assert .02 < abs(S_) < 2.5; return Mc(r"A path has \(t_{cq}\) = ‹q› ns, logic ‹l› ns and setup ‹s› ns. The clock is ‹f› MHz" + (r", and it reaches the second flip-flop ‹abs(k)› ns ‹'later' if k > 0 else 'earlier'›" if k else "") + ". What is the setup slack?", [f"{S_:.3g} ns, it {'passes' if S_ > 0 else 'fails'}", f"{-S_:.3g} ns, it {'fails' if S_ > 0 else 'passes'}", f"{S_ + s:.3g} ns, it {'passes' if S_ + s > 0 else 'fails'}" if s else "", f"{T - l:.3g} ns, it {'passes' if T - l > 0 else 'fails'}"], r"\(‹T›-(‹q›+‹l›+‹s›)‹'' if not k else ('+' if k > 0 else '-') + str(abs(k))›=‹S_›\) ns.")
@c.t(3)
def hld(r):
    q, l, h, k = r.choice([.05, .08, .1, .12]), r.choice([0, .02, .03, .05, .1]), r.choice([.03, .05, .08]), r.choice([0, .03, .05, .08, .1]); S_ = q + l - h - k; assert abs(S_) > .008; return Mc(r"The shortest path has \(t_{cq}\) = ‹q› ns and logic ‹l› ns. The hold time is ‹h› ns, and the second clock comes ‹k› ns later. What is right?", [f"Hold slack {S_:.3g} ns, it {'passes' if S_ > 0 else 'fails: add delay to the path'}", f"Hold slack {S_:.3g} ns, it {'fails: add delay to the path' if S_ > 0 else 'passes'}", f"Hold slack {-S_:.3g} ns, use a slower clock", f"Hold slack {S_ + 2 * k + .01:.3g} ns, use a slower clock"], r"\(‹q›+‹l›-‹h›-‹k›=‹S_›\) ns. The clock period is not in the formula.")
@c.t(3)
def bits(r): n_ = r.choice([3, 5, 6, 7, 9, 10, 12, 17, 20, 33, 60]); k = r.random() < .5; b = math.ceil(math.log2(n_)); return I(r"A state machine has ‹n_› states in ‹'binary' if k else 'one-hot'› code. How many flip-flops does it need?", b if k else n_, [n_ if k else b, b + 1, b - 1 if k else 2 * n_, 2 ** b], "", r"\(\lceil\log_2‹n_›\rceil\). The answer is ‹ANS›." if k else r"One-hot code has one flip-flop for each state. The answer is ‹ANS›.")
@c.t(3)
def nba(r):
    a, x, y = [r.randint(0, 1) for _ in range(3)]; k = r.random() < .5; op = "<=" if k else "="; code = f"always @(posedge clk) begin\n  x {op} a;\n  y {op} x;\nend"; nx, ny = a, (x if k else a); assert nx != ny or r.random() < .3; return Mc(r"Before the clock edge, a = ‹str(a)›, x = ‹str(x)› and y = ‹str(y)›. ‹cb(code)› What are x and y after the edge?", [f"x = {nx}, y = {ny}", f"x = {nx}, y = {1 - ny}", f"x = {1 - nx}, y = {ny}", f"x = {1 - nx}, y = {1 - ny}"], ("With <code>&lt;=</code>, all right sides use the old values, so y gets the old x." if k else "With <code>=</code>, the lines run one after the other, so y gets the new x."))
@c.t(3)
def pipe(r): l, n_, o = r.choice([4, 6, 8, 10, 12]), r.choice([2, 3, 4, 5]), r.choice([.1, .2, .25]); T = l / n_ + o; k = r.random() < .5; return E_(r"A block has ‹l› ns of logic. You cut it into ‹n_› equal pipeline stages. The register overhead (\(t_{cq}+t_{setup}\)) is ‹o› ns. Find the highest clock.", 1e9 / T, [1e9 / (l + o), 1e9 / (l / n_), 1e9 / (l / n_ + n_ * o)], "Hz", r"\(\frac{‹l›}{‹n_›}+‹o›=‹T›\) ns. The inverse is ‹ANS›.") if k else N(r"A block has ‹l› ns of logic. You cut it into ‹n_› equal pipeline stages. The register overhead is ‹o› ns for each stage. Find the latency of one result.", n_ * T, [T, l, l + o], "ns", r"\(‹n_›\left(\frac{‹l›}{‹n_›}+‹o›\right)\) ns. The answer is ‹ANS›.")
c.cases(3, "What is wrong here: {}?", {"Hold violation": "a shift register loses bits, and a slower clock does not help", "Setup violation": "the multiplier fails at 500 MHz but works at 400 MHz", "Missing synchronizer": "a button press hangs the state machine about once a day", "Blocking assignment in a clocked block": "a two-stage shift register has only one cycle of delay in the simulation", "Missing default": "the machine stops in state 7, although it has only 6 states", "Bus without handshake": "a 16-bit value from another clock is sometimes a mix of the old and the new one"}, "The problem is: {k}.")

c.module(4, "Interconnect and delay", "Wires, delay", "Open CMOS VLSI notes", r"""
Compute the R and C of a wire
Estimate its delay with the Elmore model
Insert repeaters in a long wire
Explain crosstalk, IR drop and electromigration
""", r"""
Wire resistance :: R=R_s\frac LW
Wire capacitance :: C=c\,L
Elmore delay :: t_D=\sum_i R_{i}\,C_{down,i}
Delay of a driven wire :: t=0.69\,R_d(C_w+C_L)+0.38\,R_wC_w+0.69\,R_wC_L
Delay of an open wire :: t\approx0.38\,r\,c\,L^2
Segments with repeaters :: k=L\sqrt{\frac{0.38\,rc}{0.69\,R_0C_0(1+p)}}
Crosstalk noise :: \Delta V=V_{DD}\frac{C_c}{C_c+C_g}
Supply drop :: \Delta V=I\,R+L\frac{di}{dt}
""", r"""
# 4.1 Wires are not ideal
In small processes, the wires are often slower than the gates.
@Wire resistance
@Wire capacitance
where: c = capacitance for each length, about 0.2 fF/µm in many processes
| Metal | Use | Property
| Lower (M1, M2) | short wires in a cell | thin, high R
| Middle | wires in a block | medium
| Upper | clock, power, long wires | thick, low R

# 4.2 Elmore delay
Go from the driver to the end. At each resistor, multiply by **all the capacitance after it**, then add.
@Elmore delay
where: R_i = resistor i ; C_{down,i} = all capacitance after resistor i
!elmore | RC ladder for the Elmore delay. | 500
ex: two parts
R_1 = R_2 = 100 Ω, C_1 = C_2 = 50 fF.
$ t_D&=100(50+50)\,\mathrm f+100(50)\,\mathrm f
$ &=10+5=15\ \mathrm{ps}
ans: 15 ps. The 50% delay is about 0.69 of it: 10 ps
@Delay of a driven wire
where: R_d = resistance of the driver ; C_L = load at the end
@Delay of an open wire
**Twice the length gives four times the delay.**
In the lab, the 50% delay of a 1 kΩ, 200 fF wire was 166 ps.

# 4.3 Repeaters
Cut the wire into k parts with a buffer between them. The delay then grows with L, not with L².
@Segments with repeaters
where: r,\ c = R and C for each length ; R_0,\ C_0 = resistance and input capacitance of the unit inverter

# 4.4 Problems of wires
@Crosstalk noise
where: C_c = coupling to the neighbor ; C_g = capacitance to ground
Two neighbors that switch in **opposite** directions see double the coupling (**Miller factor 2**), so they are slower. Fix: more **spacing**, a **shield** wire, or another layer.
@Supply drop
Many gates that switch together pull a large current. Fix: wide power wires, a **power grid**, and **decoupling capacitors** near the gates.
**Electromigration:** a high current moves the metal atoms until the wire opens. Use wider wires and more vias.

# 4.5 The clock
A **clock tree** (H-tree or buffered tree) brings the edge to all flip-flops at nearly the same time. The difference is the **skew**, and the change from cycle to cycle is the **jitter**.

tip: Do it like this
- Elmore: each R times all C after it.
- Long wire: thick metal, then repeaters.
- Sensitive wire: shield or space.

trap:
- Adding all R, all C, and multiplying. That is twice too large for a long wire.
- Repeaters forgotten in the power budget.
- One wide wire next to an analog input.
""", r"""
A wire gets twice as long, without repeaters. Its own RC delay is :: 4 times as large :: 2 times as large :: equal :: 8 times as large :: L².
A wire gets twice as wide. Its resistance is :: half :: double :: equal :: a quarter :: Fewer squares.
On which layer do you route a long clock wire? :: A thick upper metal :: Poly :: Metal 1 :: Diffusion :: Low resistance.
In the Elmore delay, each resistor is multiplied by :: all capacitance after it :: only its own capacitor :: all capacitance before it :: the total resistance :: Downstream.
What do repeaters change? :: Delay grows with L in place of L² :: Resistance becomes zero :: Power falls :: The wire gets shorter :: Regenerate the edges.
Two parallel wires switch in opposite directions. The victim :: gets slower :: gets faster :: is not changed :: stops :: Double coupling.
A quiet wire next to a fast one shows small pulses. This is :: crosstalk :: electromigration :: latch-up :: metastability :: Coupling capacitance.
How do you protect a sensitive wire? :: Grounded shield wires at both sides :: A thinner wire :: Put it next to the clock :: Remove its driver :: Or more spacing.
Many flip-flops switch at the same edge, and VDD falls for a moment. What helps? :: Decoupling capacitors and a power grid :: Longer power wires :: Fewer vias :: A higher clock :: Local charge.
A power wire opens after three years of use. What is the likely cause? :: Electromigration :: Crosstalk :: Setup time :: Quantization :: Current density too high.
What is clock skew? :: The difference of the arrival time of the clock at two flip-flops :: The change of the period :: The delay of the logic :: The slope of the edge :: Space, not time.
What is clock jitter? :: The change of the clock edge from cycle to cycle :: A constant delay :: The wire length :: The reset time :: It eats the setup margin.
What is the shape of an H-tree for? :: Equal path length to all leaves :: Short wires :: More metal layers :: Better DRC :: Low skew.
A wire has 1 kΩ and 200 fF, and the driver is very strong. The 50% delay is about :: 76 ps :: 200 ps :: 38 ps :: 138 ps :: 0.38·RC.
After layout, one path is 30% slower than in synthesis. The usual reason is :: longer wires than estimated :: a lower VT :: fewer gates :: a wrong testbench :: Placement and routing.
Which file gives the wire R and C to the timing tool? :: SPEF :: GDS :: VCD :: LEF only :: Parasitics.
What does copper do better than aluminum? :: Lower resistance :: Lower capacitance :: It is transparent :: It needs no vias :: Also better against electromigration.
What does a low-k dielectric lower? :: Capacitance between wires :: Resistance :: VT :: Leakage of the gate :: Less delay and crosstalk.
A driver of 5 kΩ drives a short wire of 20 fF. What sets the delay? :: The driver resistance :: The wire resistance :: The repeaters :: The shield :: Rw is tiny.
You make the driver 10 times stronger, but the long wire is still slow. Why? :: The delay of the wire itself is left :: The driver is off :: C became zero :: VDD is too high :: 0.38·RwCw.
Which wire needs the most vias at a layer change? :: The power wire with the largest current :: A reset wire :: A short data wire :: A test pin :: Current for each via.
IR drop makes the far gates :: slower :: faster :: larger :: colder :: Lower VDD.
In `R1 w0 w1 100` and `C1 w1 0 20f`, what is w1? :: A node of the wire model :: A width :: A voltage source :: The length :: Between two parts.
""")
@c.t(4)
def wrc(r): Rs, L_, W, cc = r.choice([.05, .08, .1]), r.choice([500, 1000, 2000, 5000]), r.choice([.2, .4, .5, 1]), r.choice([.15, .2, .25]); k = r.random() < .5; return E_(r"A wire is ‹cm(L_)› µm long and ‹W› µm wide, with ‹Rs› Ω per square. Find its resistance.", Rs * L_ / W, [Rs * L_ * W, Rs * L_, Rs * L_ / W / 2], "Ω", r"\(‹Rs›\left(\frac{‹L_›}{‹W›}\right)\) Ω. The answer is ‹ANS›.") if k else E_(r"A wire is ‹cm(L_)› µm long and has ‹cc› fF/µm. Find its capacitance.", cc * L_ * 1e-15, [L_ / cc * 1e-15, cc * L_ * 1e-14, cc * L_ * .5e-15], "F", r"\(‹cc›(‹L_›)\) fF. The answer is ‹ANS›.")
@c.t(4)
def elm(r):
    n_ = r.choice([2, 2, 3]); R = [r.choice([50, 100, 200, 500]) for _ in range(n_)]; C = [r.choice([10, 20, 50, 100]) for _ in range(n_)]; t = sum(R[i] * sum(C[i:]) for i in range(n_)); e = "+".join(f"{R[i]}({'+'.join(map(str, C[i:]))})" for i in range(n_)); q = ", ".join(f"R{i + 1} = {R[i]} Ω, C{i + 1} = {C[i]} fF" for i in range(n_)); return E_(r"An RC ladder has ‹q›. Find the Elmore delay to the end.", t * 1e-15, [sum(R) * sum(C) * 1e-15, sum(a * b for a, b in zip(R, C)) * 1e-15, t * .69e-15], "s", r"\(‹e›\) fs. The answer is ‹ANS›.")
@c.t(4)
def drv(r): Rd, Rw, Cw, CL = r.choice([.5, 1, 2]), r.choice([.2, .5, 1, 2]), r.choice([100, 200, 400]), r.choice([10, 20, 50]); a, b, d_ = .69 * Rd * (Cw + CL), .38 * Rw * Cw, .69 * Rw * CL; t = a + b + d_; return E_(r"A driver of ‹Rd› kΩ drives a wire of ‹Rw› kΩ and ‹Cw› fF with a load of ‹CL› fF. Estimate the 50% delay.", t * 1e-12, [(Rd + Rw) * (Cw + CL) * 1e-12, a * 1e-12, b * 1e-12], "s", r"\[\begin{gathered}0.69(‹Rd›)(‹Cw+CL›)=‹a›\\[3pt] 0.38(‹Rw›)(‹Cw›)=‹b›\\[3pt] 0.69(‹Rw›)(‹CL›)=‹d_›\end{gathered}\] The sum in ps gives ‹ANS›.")
@c.t(4)
def lsq(r): t, a, m = r.choice([20, 40, 50, 80]), r.choice([1, 2]), r.choice([2, 3, 4, .5]); return N(r"A wire of ‹a› mm has an RC delay of ‹t› ps by itself. Find the delay of the same wire with a length of ‹f'{a*m:g}'› mm (no repeaters).", t * m * m, [t * m, t, t * m ** 3], "ps", r"\(‹t›\left(\frac{‹a*m›}{‹a›}\right)^2\) ps. The answer is ‹ANS›.")
@c.t(4)
def rep(r): t, k_, b = r.choice([400, 600, 800, 1200, 1600]), r.choice([2, 4, 5, 8]), r.choice([20, 30, 40]); v = t / k_ + k_ * b; return N(r"A long wire has a delay of ‹t› ps by itself. You cut it into ‹k_› equal parts. Each buffer adds ‹b› ps (count ‹k_› buffers). Find the new delay.", v, [t / k_, t / k_ ** 2 + b, t / k_ ** 2 + k_ * b, t + k_ * b], "ps", r"Each part has \(\frac{‹t›}{‹k_›^2}=‹t/k_**2›\) ps. \(‹k_›\left(‹t/k_**2›+‹b›\right)\) ps. The answer is ‹ANS›.")
@c.t(4)
def xtk(r): V, a, b = r.choice([1, 1.2, 1.8]), r.choice([20, 30, 40, 50]), r.choice([40, 50, 80, 100]); return N(r"A quiet floating wire has ‹a› fF to its neighbor and ‹b› fF to ground. The neighbor switches by ‹V› V. Find the noise on the quiet wire.", V * a / (a + b), [V * a / b, V * b / (a + b), V / 2], "V", r"\(‹V›\left(\frac{‹a›}{‹a›+‹b›}\right)\) V. The answer is ‹ANS›.")
c.cases(4, "Which wire problem is this: {}?", {"Crosstalk": "a quiet line shows a pulse when its neighbor switches", "IR drop": "gates far from the power pads are slower", "Electromigration": "a thin power wire opens after years of a high current", "Clock skew": "two flip-flops get the same edge 80 ps apart", "RC delay": "the signal at the end of a 5 mm wire rises slowly", "Ground bounce": "many outputs switch at once, and the ground of the chip jumps"}, "The problem is: {k}.")
c.cases(4, "What is the best fix: {}?", {"Insert repeaters": "a 6 mm bus is too slow, although it already uses thick metal", "Shield the wire": "an analog input runs beside a clock", "Widen the wire and add vias": "a power line has too much current for its width", "Add decoupling capacitors": "VDD falls for 200 ps at each clock edge", "Balance the clock tree": "the clock reaches one block 150 ps earlier than the others"}, "The fix is: {k}.")

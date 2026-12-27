from envi_core import *

c.module(3, "Environmental concerns and crises", "Pollution, climate", "Open environmental-science course notes; IPCC AR5 warming potentials", r"""
Name the main air and water pollutants and their sources
Compute BOD, mixing, gas concentration and noise
Explain climate change, ozone loss and acid rain
Estimate solid waste and landfill needs
""", r"""
Gas concentration at 25 °C :: C\ (\mathrm{mg/m^3})=\frac{ppm\times M}{24.45}
BOD used after t days :: BOD_t=L_0\left(1-e^{-kt}\right)
BOD in a diluted sample :: BOD_5=\frac{DO_i-DO_f}{P}
Mixing of a discharge with a river :: C=\frac{Q_rC_r+Q_wC_w}{Q_r+Q_w}
Treatment efficiency :: E=\frac{C_{in}-C_{out}}{C_{in}}\times100
Sum of noise levels :: L=10\log\left(\sum10^{L_i/10}\right)
Noise with distance (point source) :: L_2=L_1-20\log\frac{r_2}{r_1}
CO₂ equivalent :: CO_2e=\sum m_i\,GWP_i
pH of rain :: pH=-\log[H^+]
Landfill volume :: V=\frac{\text{mass}}{\text{density}}+\text{cover}
""", r"""
# 3.1 Pollution
**Pollution** is a substance or energy (heat, noise, light) in the wrong place or amount, so that it does harm.
- **Point source:** one clear outlet, such as a pipe or a stack.
- **Nonpoint source:** spread out, such as runoff from farms and streets.
- **Primary pollutant:** goes directly into the air, such as CO, SO₂ and soot.
- **Secondary pollutant:** forms in the air, such as ground-level ozone and sulfuric acid.

# 3.2 Air pollution
| Pollutant | Main source | Effect
| PM₁₀, PM₂.₅ | engines, dust, burning | goes into the lungs; PM₂.₅ is the more harmful
| Carbon monoxide (CO) | incomplete burning | takes the place of oxygen in the blood
| Sulfur dioxide (SO₂) | coal and oil with sulfur | acid rain, asthma
| Nitrogen oxides (NOₓ) | hot burning in engines | smog, acid rain
| Ground-level ozone (O₃) | NOₓ + VOC + sunlight | hurts lungs and crops
| Lead (Pb) | old fuel and paint, battery recycling | harms the brains of children
**Photochemical smog** is brown and needs sun and cars. **Industrial smog** is gray and comes from coal.
@Gas concentration at 25 °C
where: M = molar mass in g/mol
| Control device | Removes
| Cyclone | large dust, by spinning
| Bag filter (baghouse) | fine dust, by cloth
| Electrostatic precipitator | fine dust, by charge
| Wet scrubber | gases such as SO₂, and dust, by water or lime
| Catalytic converter | CO, NOₓ and unburned fuel of cars
**Acid rain:** clean rain has a pH near 5.6 because of CO₂. Below that, it is acid rain.
@pH of rain
One step of pH is a factor of **10** in acid.

# 3.3 Water pollution
**BOD** (biochemical oxygen demand) is the oxygen that bacteria need to break down the organic waste. High BOD means dirty water and low dissolved oxygen (**DO**).
@BOD used after t days
where: L_0 = ultimate BOD ; k = rate in 1/day (base e)
@BOD in a diluted sample
where: DO_i,\ DO_f = dissolved oxygen at the start and after 5 days ; P = part of the bottle that is wastewater
**COD** uses a chemical in place of bacteria. It takes 2 to 3 hours and is always higher than the BOD.
ex: BOD after 5 days
L₀ = 300 mg/L, k = 0.23 per day.
$ BOD_5&=300\left(1-e^{-0.23(5)}\right)
$ &=300(0.6834)=205\ \mathrm{mg/L}
ans: 205 mg/L
@Mixing of a discharge with a river
where: Q_r,\ C_r = flow and concentration of the river ; Q_w,\ C_w = flow and concentration of the waste
!sag | Dissolved oxygen in a river after a discharge (sag curve). | 520
**Eutrophication:** nitrogen and phosphorus (fertilizer, detergent) → algae bloom → algae die → bacteria use the oxygen → fish kill.
| Step of treatment | What it does
| Preliminary | screens and grit chamber
| Primary | settling of solids
| Secondary | bacteria eat the organic matter (activated sludge)
| Tertiary | removes nutrients, disinfects
@Treatment efficiency
If two steps follow each other, multiply the parts that are **left**.

# 3.4 Noise
@Sum of noise levels
Two equal sources give **3 dB** more, not double.
@Noise with distance (point source)
Twice the distance gives **6 dB** less.

# 3.5 Climate change
**Greenhouse gases** let sunlight in but absorb the infrared heat of the Earth. Without them the Earth would be near −18 °C. The problem is the **extra** gas from fuel, farms and cut forests.
!greenhouse | The greenhouse effect. | 500
| Gas | GWP (100 years, AR5) | Main human source
| CO₂ | 1 | fossil fuel, forest loss, cement
| CH₄ (methane) | 28 | rice fields, cattle, landfills
| N₂O | 265 | fertilizer
| SF₆ | 23,500 | electrical switchgear
@CO₂ equivalent
where: m_i = mass of gas i ; GWP_i = global warming potential
**Mitigation** cuts the cause (less CO₂, more trees). **Adaptation** reduces the harm (sea walls, early warning, new crops).

# 3.6 Ozone loss
**CFCs** (old refrigerants and sprays) break the ozone in the stratosphere: one chlorine atom destroys many ozone molecules. The **Montreal Protocol** (1987) stopped their use. This is **not** the same problem as global warming.

# 3.7 Solid and hazardous waste
| Type | Examples
| Biodegradable | food, leaves
| Recyclable | paper, metal, glass, some plastics
| Residual | sachets, diapers
| Special | batteries, paint, bulbs, **e-waste**
**E-waste** holds lead (solder), mercury (old lamps) and cadmium (batteries), but also gold and copper.
Hazardous waste is **toxic**, **corrosive**, **ignitable** or **reactive**.
A **sanitary landfill** has a liner, a leachate system, gas collection and daily soil cover. An open dump has none. **Leachate** is the dirty liquid that drains from the waste.
@Landfill volume

tip: Key ideas
- High BOD = low DO.
- Two equal noise sources: +3 dB. Double distance: −6 dB.
- Ozone loss and global warming are two different problems.

trap:
- Adding decibels like normal numbers.
- Adding the efficiencies of two treatment steps.
- Calling ground-level ozone good.
""", r"""
Which one is a secondary pollutant? :: Ground-level ozone :: Carbon monoxide :: Soot :: Sulfur dioxide from a stack :: It forms in the air.
Runoff from many farms is a :: nonpoint source :: point source :: primary source :: stack source :: No single outlet.
Which gas takes the place of oxygen in the blood? :: Carbon monoxide :: Carbon dioxide :: Nitrogen :: Ozone :: It binds to hemoglobin.
Which particles go deepest into the lungs? :: PM₂.₅ :: PM₁₀ :: Sand :: Pollen :: The smallest ones.
What does photochemical smog need? :: Sunlight, NOₓ and VOC :: Coal smoke and fog only :: Snow and CO :: Lead and dust :: From traffic.
Which gas is the main cause of acid rain? :: Sulfur dioxide :: Methane :: Argon :: Carbon monoxide :: With NOₓ.
What is the pH of clean rain? :: About 5.6 :: Exactly 7 :: About 8.5 :: About 3 :: CO₂ makes it slightly acid.
Which device removes SO₂ from stack gas? :: Wet scrubber :: Cyclone :: Bag filter :: Gravity chamber :: Lime and water.
Which device takes out dust with an electric charge? :: Electrostatic precipitator :: Cyclone :: Wet scrubber :: Catalytic converter :: Charged plates.
What does BOD measure? :: Oxygen that bacteria need to break down waste :: Bacteria in one litre :: Oxygen in clean water :: Salt in the water :: Biochemical oxygen demand.
When BOD goes up, the dissolved oxygen :: goes down :: goes up :: stays equal :: turns to ozone :: Bacteria use it.
Compared with the BOD, the COD of the same wastewater is :: higher :: lower :: always zero :: exactly equal :: The chemical attacks more.
What starts eutrophication? :: Extra nitrogen and phosphorus :: Too much oxygen :: Heavy metals :: Cold water :: Fertilizer and detergent.
Why do fish die after an algae bloom? :: Bacteria use up the oxygen :: The algae eat the fish :: The water gets too clean :: The water freezes :: Low DO.
Which treatment step uses bacteria? :: Secondary :: Preliminary :: Primary :: Screening :: Activated sludge.
What does primary treatment do? :: Lets solids settle :: Kills bacteria :: Removes phosphorus :: Adds chlorine :: A settling tank.
Two equal machines run together. The noise rises by :: 3 dB :: 6 dB :: 10 dB :: 100% in dB :: 10 log 2.
At twice the distance from a small source, the noise falls by :: 6 dB :: 3 dB :: 2 dB :: half in dB :: 20 log 2.
What do greenhouse gases absorb? :: Infrared heat from the Earth :: Visible light from the sun :: Ultraviolet light only :: Sound :: They send part of it back.
Which gas has the highest GWP? :: SF₆ :: CO₂ :: CH₄ :: N₂O :: 23,500 for 100 years.
Which human activity gives much methane? :: Rice fields and cattle :: Cement making :: Welding :: Glass making :: No oxygen, so methane forms.
A sea wall against higher sea level is :: adaptation :: mitigation :: an offset :: remediation :: It reduces the harm.
More solar power in place of coal is :: mitigation :: adaptation :: restoration :: mitigation of noise only :: It cuts the cause.
Which substances destroy the ozone layer? :: CFCs :: Water vapor :: CO₂ :: Methane :: Chlorine atoms.
Which agreement stopped the use of CFCs? :: Montreal Protocol :: Kyoto Protocol :: Paris Agreement :: Basel Convention :: 1987.
The Paris Agreement is about :: climate change :: hazardous waste trade :: whales :: wetlands :: Keep warming well below 2 °C.
Which convention controls the trade of hazardous waste between countries? :: Basel :: Ramsar :: CITES :: Montreal :: 1989.
What is leachate? :: Dirty liquid from a landfill :: Gas from a landfill :: Dust from a stack :: Oil on the sea :: It needs a liner.
Which metal is in the old lead-tin solder of e-waste? :: Lead :: Mercury :: Cadmium :: Arsenic :: Toxic for the brain.
Which part is NOT in a sanitary landfill? :: Open burning :: A liner :: Daily soil cover :: Leachate collection :: Burning is for illegal dumps.
Sachets and used diapers are :: residual waste :: recyclable waste :: biodegradable waste :: special waste :: They go to the landfill.
""")
@c.t(3)
def ppm(r):
    (g, M), x = r.choice([("SO₂", 64), ("CO", 28), ("NO₂", 46), ("O₃", 48), ("H₂S", 34)]), r.choice([.03, .05, .08, .1, .12, .2, .5, 5, 9]); v = x * M / 24.45 * 1000; k = r.random() < .65; return N(r"The air at 25 °C has ‹x› ppm of ‹g› (M = ‹M› g/mol). Find the concentration in µg/m³.", v, [v / 1000, x * M * 1000, x * 24.45 / M * 1000, x * M / 22.4 * 1300], r"\mu g/m^3", r"\(\frac{‹x›(‹M›)}{24.45}\times1000\) µg/m³. The answer is ‹ANS›.") if k else N(r"The air at 25 °C has ‹float(f'{v:.3g}')› µg/m³ of ‹g› (M = ‹M› g/mol). Find the concentration in ppm.", float(f"{v:.3g}") / 1000 * 24.45 / M, [float(f"{v:.3g}") / 1000 * M / 24.45, v / 1000, v / 1000 / M], "ppm", r"\(\frac{‹float(f'{v:.3g}')/1000›(24.45)}{‹M›}\) ppm. The answer is ‹ANS›.", 3)
@c.t(3)
def bod(r):
    L, k_, t = r.choice([200, 250, 300, 350, 400, 500]), r.choice([.1, .15, .2, .23, .25, .3]), r.choice([3, 5, 7]); y = L * (1 - math.exp(-k_ * t)); k = r.choice([0, 0, 1]); b5 = r.choice([150, 180, 200, 240]); return N(r"Wastewater has an ultimate BOD of ‹L› mg/L and k = ‹k_› per day (base e). Find the BOD after ‹t› days.", y, [L * math.exp(-k_ * t), L * k_ * t, L * (1 - 10 ** (-k_ * t))], "mg/L", r"\(‹L›\left(1-e^{-‹k_›(‹t›)}\right)\) mg/L. The answer is ‹ANS›.") if not k else N(r"The 5-day BOD of a wastewater is ‹b5› mg/L, and k = ‹k_› per day (base e). Find the ultimate BOD.", b5 / (1 - math.exp(-5 * k_)), [b5 / math.exp(-5 * k_), b5 * (1 - math.exp(-5 * k_)), b5 * 1.1 / k_ / 5], "mg/L", r"\(\frac{‹b5›}{1-e^{-‹k_›(5)}}\) mg/L. The answer is ‹ANS›.")
@c.t(3)
def dil(r):
    v_, a, b = r.choice([3, 5, 6, 10, 15]), r.choice([8.2, 8.4, 8.6, 8.8, 9]), r.choice([3.2, 3.6, 4, 4.4, 5]); P = v_ / 300; return N(r"‹v_› mL of wastewater is put in a 300 mL BOD bottle. The dissolved oxygen falls from ‹a› to ‹b› mg/L in 5 days. Find the BOD₅.", (a - b) / P, [(a - b), a / P, (a - b) * v_, (a + b) / P], "mg/L", r"\(P=\frac{‹v_›}{300}=‹P›\). \(\frac{‹a›-‹b›}{‹P›}\) mg/L. The answer is ‹ANS›.")
@c.t(3)
def mix(r):
    Q, C, q, w = r.choice([4, 5, 8, 10, 12, 20]), r.choice([1, 2, 3, 4]), r.choice([.2, .4, .5, .8, 1, 2]), r.choice([50, 80, 100, 120, 200]); v = (Q * C + q * w) / (Q + q); return N(r"A river of ‹Q› m³/s with a BOD of ‹C› mg/L receives ‹q› m³/s of waste with ‹w› mg/L. Find the BOD just after mixing.", v, [(C + w) / 2, C + w, (Q * C + q * w) / Q * 1.25, q * w / (Q + q) * .8], "mg/L", r"\(\frac{‹Q›(‹C›)+‹q›(‹w›)}{‹Q›+‹q›}\) mg/L. The answer is ‹ANS›.")
@c.t(3)
def eff(r):
    a, b = r.choice([30, 35, 40, 50, 60]), r.choice([80, 85, 90, 92, 95]); I_ = r.choice([200, 250, 300, 400]); k = r.random() < .5; t = 1 - (1 - a / 100) * (1 - b / 100); return N(r"Primary treatment removes ‹a›% of the BOD and secondary treatment ‹b›% of the rest. Find the total efficiency.", t * 100, [(a + b) / 2, a * b / 100, (1 - t) * 100], r"\%", r"The part left is \((1-‹a/100›)(1-‹b/100›)=‹1-t›\). The part removed is ‹ANS›.") if k else N(r"Wastewater with ‹I_› mg/L of BOD goes through two steps that remove ‹a›% and then ‹b›% of what comes in. Find the BOD of the effluent.", I_ * (1 - t), [I_ * t, I_ * (1 - a / 100), I_ * (1 - b / 100)], "mg/L", r"\(‹I_›(1-‹a/100›)(1-‹b/100›)\) mg/L. The answer is ‹ANS›.")
@c.t(3)
def noi(r):
    k = r.choice([0, 1, 2]); a = r.choice([70, 75, 80, 85, 90]); b = a - r.choice([2, 3, 4, 5, 6]); n_ = r.choice([3, 4, 5, 8]); r1, m = r.choice([1, 2, 5, 10]), r.choice([3, 4, 5, 8, 10]); r2 = r1 * m
    if k == 0: return N(r"Two machines make ‹a› dB and ‹b› dB at your desk. Find the total level.", 10 * math.log10(10 ** (a / 10) + 10 ** (b / 10)), [a + b, (a + b) / 2, a + 3 + 3], "dB", r"\(10\log\left(10^{‹a/10›}+10^{‹b/10›}\right)\) dB. The answer is ‹ANS›.")
    if k == 1: return N(r"One machine makes ‹a› dB at your desk. Find the level of ‹n_› equal machines.", a + 10 * math.log10(n_), [a * n_, a + 20 * math.log10(n_), a + n_ * 3 + 5], "dB", r"\(‹a›+10\log‹n_›\) dB. The answer is ‹ANS›.")
    return N(r"A generator makes ‹a› dB at ‹r1› m. Find the level at ‹r2› m in the open air.", a - 20 * math.log10(m), [a - 10 * math.log10(m), a / m, a + 20 * math.log10(m)], "dB", r"\(‹a›-20\log\frac{‹r2›}{‹r1›}\) dB. The answer is ‹ANS›.")
@c.t(3)
def co2(r):
    a, b, d_ = r.choice([100, 200, 500, 800]), r.choice([2, 4, 5, 10, 20]), r.choice([.2, .5, 1, 2]); v = a + 28 * b + 265 * d_; return N(r"A farm gives ‹a› t of CO₂, ‹b› t of methane (GWP 28) and ‹d_› t of N₂O (GWP 265) in a year. Find the CO₂ equivalent.", v, [a + b + d_, 28 * b + 265 * d_, a + 265 * b + 28 * d_, a + 28 * b], "t\\ CO_2e", r"\(‹a›+28(‹b›)+265(‹d_›)\) t. The answer is ‹ANS›.")
@c.t(3)
def land(r):
    P, g, d_, y = r.choice([20, 40, 50, 80, 100, 200]) * 1000, r.choice([.4, .5, .6, .7]), r.choice([500, 600, 700, 800]), r.choice([1, 5, 10]); f = r.choice([10, 20, 25]); m = P * g * 365 * y / 1000; v = m * 1000 / d_ * (1 + f / 100); return N(r"A town of ‹cm(P)› people makes ‹g› kg of waste for each person in a day. The landfill packs it to ‹d_› kg/m³, and soil cover adds ‹f›%. Find the volume for ‹y› ‹'year' if y == 1 else 'years'›.", v, [m * 1000 / d_ * f / 100, v / 365, m, v * 1.6], "m^3", r"\(m=‹gr(P)›(‹g›)(365)(‹y›)=‹m*1000›\) kg. \(\frac{‹m*1000›}{‹d_›}(‹1+f/100›)\) m³. The answer is ‹ANS›.")
@c.t(3)
def ph(r):
    a, d_ = r.choice([3.6, 4, 4.2, 4.6, 5]), r.choice([1, 1.6, 2]); b = 5.6; k = r.random() < .5; h = r.choice([2, 4, 5, 8]); e = r.choice([3, 4, 5]); return N(r"Rain has a pH of ‹a›. How many times more acid is it than clean rain with a pH of 5.6?", 10 ** (b - a), [b - a, b / a, 10 ** (b - a) / 2, 10 * (b - a)], "", r"\(10^{5.6-‹a›}\). The answer is ‹ANS›.", 3) if k else N(r"The rain near a plant has [H⁺] = ‹h› × 10⁻‹{3:'³',4:'⁴',5:'⁵'}[e]› mol/L. Find its pH.", e - math.log10(h), [e, e + math.log10(h), 14 - e + math.log10(h)], "", r"\(-\log(‹h›\times10^{-‹e›})\). The answer is ‹ANS›.", 3)
c.cases(3, "Which pollutant is this: {}?", {"Carbon monoxide": "a gas with no smell from a car that runs in a closed garage|it takes the place of oxygen in the blood", "Sulfur dioxide": "a sharp gas from burning coal with sulfur|a volcano such as Taal gives much of this acid gas", "Ground-level ozone": "it forms from NOₓ and VOC in sunlight|a secondary pollutant that hurts lungs on sunny days", "Lead": "a metal from battery recycling that harms the brains of children|a metal in old paint and old gasoline", "Particulate matter": "black smoke of a jeepney with many tiny solids|dust and soot from burning leaves"}, "The pollutant is {k}.")
c.cases(3, "What is the main effect of this event: {}?", {"Eutrophication": "fertilizer from farms flows into a lake and algae cover it|fish pens with too much feed turn a lake green", "Acid rain": "SO₂ from a coal plant mixes with clouds|a statue of marble is eaten away by the rain", "Ozone layer loss": "old refrigerators leak CFCs|more ultraviolet light reaches the ground", "Global warming": "methane from landfills and cattle rises|the CO₂ of power plants traps more heat", "Biomagnification": "mercury from gold mining is highest in large fish|DDT makes the eggs of eagles thin"}, "It leads to: {k}.")
c.cases(3, "Which kind of waste is this: {}?", {"Biodegradable": "banana peels from a kitchen|fallen leaves", "Recyclable": "aluminum cans|clean cardboard boxes|glass bottles", "Residual": "shampoo sachets|used diapers|dirty plastic wrappers", "Special or hazardous": "a broken laptop with its battery|old fluorescent lamps|leftover paint and solvent"}, "It is: {k}.")
c.cases(3, "Which device or step fits: {}?", {"Wet scrubber": "remove SO₂ from the gas of a coal plant", "Bag filter": "catch fine cement dust with cloth", "Cyclone": "remove large wood dust by spinning the air", "Catalytic converter": "clean CO and NOₓ from a car engine", "Activated sludge": "let bacteria eat the organic matter in sewage", "Grit chamber": "take sand out of sewage at the start"}, "Use: {k}.")

c.module(4, "Environmental laws and impact assessment", "Laws and EIA", "PD 1586, RA 6969, RA 8749, RA 9003, RA 9275, DAO 2016-08, DAO 2020-14 (overview)", r"""
Match Philippine environmental laws with their subject
Follow the steps of an environmental impact assessment
Decide which document a project needs
Check a discharge against a limit
""", r"""
Compliance check :: C_{out}\le C_{limit}
Needed efficiency :: E=\frac{C_{in}-C_{limit}}{C_{in}}\times100
Impact score (matrix) :: S=\sum\text{magnitude}\times\text{importance}
Waste diversion rate :: D=\frac{\text{recycled}+\text{composted}}{\text{all waste}}\times100
Pollution load :: W=\frac{Q\,C}{1000}
Precautionary principle :: T:Lack of full proof is no reason to delay action against serious harm
Polluter pays principle :: T:The one who pollutes pays for control and clean-up
""", r"""
# 4.1 The agencies
- **DENR** (Department of Environment and Natural Resources) leads.
- **EMB** (Environmental Management Bureau) handles air, water, waste, chemicals and the ECC.
- **LGUs** collect and manage solid waste.
- **LLDA** manages Laguna de Bay. The **PAB** (Pollution Adjudication Board) decides pollution cases.
The 1987 Constitution, Art. II Sec. 16, protects the right of the people to a **balanced and healthful ecology**. In Oposa v. Factoran (1993), children could sue for the forests, also for future generations.

# 4.2 The main laws
| Law | Subject
| PD 1151 (1977) | Philippine Environmental Policy
| PD 1152 (1977) | Philippine Environment Code
| PD 1586 (1978) | Environmental Impact Statement System
| RA 6969 (1990) | toxic substances, hazardous and nuclear waste
| RA 7586 (1992), RA 11038 (2018) | protected areas: NIPAS and E-NIPAS
| RA 7942 (1995) | Philippine Mining Act
| RA 8749 (1999) | Clean Air Act
| RA 9003 (2000) | Ecological Solid Waste Management Act
| RA 9147 (2001) | wildlife
| RA 9275 (2004) | Clean Water Act
| RA 9512 (2008) | environmental awareness and education
| RA 9729 (2009) | Climate Change Act
| RA 10121 (2010) | disaster risk reduction and management
| RA 11898 (2022) | extended producer responsibility for plastic packaging
This table is an overview. Rules and amounts change, so check the official text before you use them at work.

# 4.3 Three laws in detail
**Clean Air Act (RA 8749):** airsheds, emission tests for vehicles, permits for stacks. It bans **incineration** that gives off toxic fumes.
| Pollutant | Guideline for ambient air
| PM₂.₅ | 35 µg/m³ for 24 hours, 25 µg/m³ for a year (DAO 2020-14)
| PM₁₀ | 150 µg/m³ for 24 hours, 60 µg/m³ for a year
| SO₂ | 180 µg/m³ for 24 hours, 80 µg/m³ for a year
| NO₂ | 150 µg/m³ for 24 hours
**Ecological Solid Waste Management Act (RA 9003):** segregation at the source, a materials recovery facility (**MRF**) in each barangay or group of barangays, no open dumps, and at least **25%** waste diversion.
@Waste diversion rate
**Clean Water Act (RA 9275):** water quality areas, discharge permits, wastewater charge. DAO 2016-08 sets the classes:
| Class | Best use | BOD of the water, mg/L
| AA | drinking water after disinfection only | 1
| A | drinking water after full treatment | 3
| B | swimming | 5
| C | fish, boating, farming | 7
| D | navigation | 15
@Compliance check
@Needed efficiency
@Pollution load
where: W = load in kg/day ; Q = flow in m³/day ; C = concentration in mg/L
ex: a plant on a Class C river
The raw BOD is 800 mg/L. The effluent limit for Class C is 50 mg/L.
$ E&=\frac{800-50}{800}\times100=93.75\%
ans: at least 93.75%

# 4.4 Environmental impact assessment
An **EIA** predicts the effects of a project **before** it is built. Its result is a document. If it is accepted, the project gets an **ECC** (Environmental Compliance Certificate), with conditions.
!eia | Steps of an environmental impact assessment. | 540
| Category (EMB MC 2014-005) | Project | Result
| A | environmentally critical project (ECP) | ECC, central office
| B | not an ECP, but may harm a critical area (ECA) | ECC, regional office
| C | improves the environment | CNC may be given
| D | small, not covered | CNC may be given
**CNC** = Certificate of Non-Coverage. Examples of ECPs: large dams, power plants, steel mills, mines, petrochemical plants. Examples of ECAs: national parks, mangroves, coral reefs, areas with frequent disasters.
| Document | For
| EIS (statement) | the most detailed study, for ECPs
| IEE (initial examination) | smaller projects in ECAs
| EPRMP | a running project that expands or has no ECC
An ECC is **not** a building permit. It does not replace the other permits.
**Scoping** decides which effects to study. **Public participation** starts here. **Monitoring** goes on after the ECC, with a monitoring team (MMT) and a guarantee fund for large projects.

# 4.5 Rating the impacts
In a **matrix** (Leopold), rows are parts of the environment and columns are actions. Each cell has a magnitude (−10 to +10) and an importance (1 to 10).
@Impact score (matrix)
The best way to treat an impact follows the **mitigation hierarchy**: avoid, then reduce, then restore, then offset.

# 4.6 Principles
@Precautionary principle
@Polluter pays principle
Other principles are **prevention**, **intergenerational equity** (fair to people of the future) and **free and prior informed consent** of indigenous peoples (RA 8371).

tip: Key ideas
- PD 1586: EIS. RA 8749: air. RA 9003: solid waste. RA 9275: water. RA 6969: toxic.
- ECC before construction.
- Avoid first, offset last.

trap:
- RA 9003 mixed up with RA 9275.
- ECC thought to be a building permit.
- EIA done after the project is finished.
""", r"""
Which law is the Clean Air Act? :: RA 8749 :: RA 9275 :: RA 9003 :: RA 6969 :: 1999.
Which law is the Clean Water Act? :: RA 9275 :: RA 8749 :: RA 9003 :: RA 7942 :: 2004.
Which law is about solid waste? :: RA 9003 :: RA 9275 :: RA 8749 :: RA 9729 :: Ecological Solid Waste Management Act.
Which law covers toxic substances and hazardous waste? :: RA 6969 :: RA 9147 :: PD 1586 :: RA 9512 :: 1990.
Which decree set up the EIS System? :: PD 1586 :: PD 1152 :: PD 705 :: PD 1067 :: 1978.
Which decree is the Philippine Environment Code? :: PD 1152 :: PD 1586 :: PD 1096 :: PD 1067 :: 1977.
Which law is the Climate Change Act? :: RA 9729 :: RA 10121 :: RA 9275 :: RA 9512 :: 2009.
Which law is about disaster risk reduction? :: RA 10121 :: RA 9729 :: RA 9003 :: RA 11038 :: 2010.
Which law makes producers responsible for plastic packaging? :: RA 11898 :: RA 9003 only :: RA 6969 :: RA 7942 :: Extended producer responsibility, 2022.
Which law protects wildlife? :: RA 9147 :: RA 7942 :: RA 8749 :: RA 6969 :: 2001.
What does ECC mean? :: Environmental Compliance Certificate :: Environmental Clean-up Charge :: Emission Control Code :: Ecology and Climate Council :: Given by the DENR through the EMB.
What does a CNC say? :: The project is not covered by the EIS System :: The project failed the test :: The project may pollute :: The project needs no other permit at all :: Certificate of Non-Coverage.
When must the ECC be ready? :: Before the project starts :: One year after opening :: When the project closes :: Only after a complaint :: The EIA is for planning.
Which bureau processes the ECC? :: EMB :: MGB :: BFAR :: PAGASA :: Environmental Management Bureau.
A large coal power plant is in which category? :: A :: B :: C :: D :: Environmentally critical project.
A project that improves the environment is in category :: C :: A :: B :: E :: Environmental enhancement.
Which document is the most detailed? :: EIS :: IEE checklist :: Project description :: CNC form :: For critical projects.
What is scoping? :: Choosing which effects to study :: Measuring the finished project :: Paying the fines :: Closing the site :: Early step with the public.
Which area is environmentally critical? :: A mangrove forest :: An old city street :: A parking lot :: An industrial estate far from water :: On the list of ECAs.
What comes first in the mitigation hierarchy? :: Avoid :: Offset :: Restore :: Reduce :: The best harm is no harm.
What comes last in the mitigation hierarchy? :: Offset :: Avoid :: Reduce :: Restore :: Only for what is left.
"The factory pays for the clean-up of its spill" is the :: polluter pays principle :: precautionary principle :: tragedy of the commons :: carrying capacity rule :: The cost goes to the source.
"Act now, even if science is not fully sure" is the :: precautionary principle :: polluter pays principle :: ten percent rule :: public trust rule :: For serious harm.
Which case gave children the right to sue for the forests? :: Oposa v. Factoran :: Tañada v. Tuvera :: MMDA v. Bel-Air :: Marbury v. Madison :: 1993.
What does RA 9003 ask of each house? :: Segregation of waste at the source :: Burning in the yard :: Its own landfill :: Payment to the EMB :: Separate bins.
What is an MRF? :: Materials recovery facility :: Main recycling fund :: Municipal river fence :: Mine rehabilitation form :: In the barangay.
What is the best use of Class B water? :: Swimming :: Drinking without treatment :: Navigation only :: Cooling only :: Primary contact recreation.
Which class of fresh water is the cleanest? :: AA :: B :: C :: D :: BOD of 1 mg/L.
Which burning does the Clean Air Act ban? :: Incineration with toxic fumes :: Gas stoves :: Candles :: Diesel engines with a test :: Municipal, biomedical, hazardous waste.
Does an ECC replace a building permit? :: No, other permits are still needed :: Yes, always :: Yes, for category B :: Only for houses :: The ECC covers the environment only.
Intergenerational equity means fairness to :: people of the future :: people of other towns :: companies :: animals only :: They also need the resources.
Who must agree before a mine opens on ancestral land? :: The indigenous people :: The nearest school :: The bank :: The customers :: Free and prior informed consent.
""")
@c.t(4)
def need(r):
    C, (cl, L) = r.choice([300, 400, 600, 800, 1000, 1500, 2000]), r.choice([("Class C", 50), ("Class B", 30), ("Class A", 20), ("Class D", 120)]); return N(r"A factory has wastewater with ‹C› mg/L of BOD. The effluent limit for ‹cl› water is ‹L› mg/L. Find the lowest efficiency of its treatment.", (C - L) / C * 100, [L / C * 100, (C - 2 * L) / C * 100, 50 + L / C * 50, (C - L) / (C + L) * 90], r"\%", r"\(\frac{‹C›-‹L›}{‹C›}\times100\). The answer is ‹ANS›.")
@c.t(4)
def chk(r):
    C, e, (cl, L) = r.choice([300, 400, 500, 600, 800]), r.choice([80, 85, 90, 92, 95]), r.choice([("Class C", 50), ("Class B", 30), ("Class A", 20)]); o = C * (100 - e) / 100; assert abs(o - L) > .5; ok = o < L; return Mc(r"A plant takes in ‹C› mg/L of BOD and removes ‹e›%. The limit for its ‹cl› river is ‹L› mg/L. Does it comply?", ["Yes, the effluent has ‹f'{o:g}'› mg/L" if ok else "No, the effluent has ‹f'{o:g}'› mg/L", "No, the effluent has ‹f'{o:g}'› mg/L" if ok else "Yes, the effluent has ‹f'{o:g}'› mg/L", "Yes, the effluent has ‹f'{C*e/100:g}'› mg/L", "No, the effluent has ‹f'{C*e/100:g}'› mg/L"], r"\(‹C›(1-‹e/100›)=‹o›\ \mathrm{mg/L}\), compared with ‹L› mg/L.")
@c.t(4)
def lod(r):
    Q, C = r.choice([200, 500, 800, 1200, 2500, 5000]), r.choice([30, 50, 80, 150, 250, 400]); return N(r"A factory sends out ‹cm(Q)› m³ of water in a day with ‹C› mg/L of BOD. Find the BOD load.", Q * C / 1000, [Q * C, Q * C / 100, Q / C, Q * C / 86.4 / 10], "kg/day", r"\(\frac{‹gr(Q)›(‹C›)}{1000}\) kg/day. The answer is ‹ANS›.")
@c.t(4)
def div(r):
    T, a, b = r.choice([20, 40, 50, 80, 100, 200]), r.choice([.08, .1, .12, .15, .2]), r.choice([.05, .1, .15, .2, .25]); A, B = round(T * a, 2), round(T * b, 2); v = (A + B) / T * 100; ok = v >= 25 - 1e-9; return Mc(r"A town makes ‹T› t of waste in a day. It recycles ‹f'{A:g}'› t and composts ‹f'{B:g}'› t. Does it reach the 25% diversion of RA 9003?", ["‹'Yes' if ok else 'No'›, it diverts ‹f'{v:.4g}'›%", "‹'No' if ok else 'Yes'›, it diverts ‹f'{v:.4g}'›%", "‹'No' if ok else 'Yes'›, it diverts ‹f'{100-v:.4g}'›%", "‹'Yes' if ok else 'No'›, it diverts ‹f'{v/2:.4g}'›%"], r"\(\frac{‹A›+‹B›}{‹T›}\times100=‹v›\), in percent.")
@c.t(4)
def leo(r):
    M = [(r.choice([-8, -7, -6, -5, -4, -3]), r.randint(3, 9)), (r.choice([-6, -5, -3, -2]), r.randint(2, 7)), (r.choice([3, 4, 5, 6, 7]), r.randint(4, 9))]; v = sum(a * b for a, b in M); assert v; e = "+".join(f"({a})({b})" for a, b in M); return N(r"An impact matrix gives (magnitude, importance): water ‹str(M[0])›, air ‹str(M[1])› and jobs ‹str(M[2])›. Find the total score.", v, [sum(a for a, b in M) or 9, -v, sum(abs(a) * b for a, b in M), sum(a * b for a, b in M[:2])], "", r"\(‹e›\). The answer is ‹ANS›.")
@c.t(4)
def pm(r):
    k = r.choice([("PM₂.₅", 35, "24 hours"), ("PM₂.₅", 25, "a year"), ("PM₁₀", 150, "24 hours"), ("PM₁₀", 60, "a year"), ("SO₂", 180, "24 hours"), ("NO₂", 150, "24 hours")]); f = r.choice([.4, .6, .8, 1.2, 1.4, 1.6, 2]); x = round(k[1] * f); g, L, t = k; ok = x <= L; assert x != L; return Mc(r"The mean level of ‹g› for ‹t› is ‹x› µg/m³. The Philippine guideline for this time is ‹L› µg/m³. What can you say?", ["It is within the guideline, ‹f'{x/L*100:.3g}'›% of it" if ok else "It is above the guideline, ‹f'{x/L*100:.3g}'›% of it", "It is above the guideline, ‹f'{x/L*100:.3g}'›% of it" if ok else "It is within the guideline, ‹f'{x/L*100:.3g}'›% of it", "It is ‹'above' if ok else 'within'› the guideline, ‹f'{L/x*100:.3g}'›% of it", "The guideline does not cover ‹g›"], r"\(\frac{‹x›}{‹L›}\times100=‹x/L*100›\), in percent of the guideline.")
c.cases(4, "Which law covers this case: {}?", {"RA 8749 (Clean Air Act)": "a bus fails the smoke emission test|a factory stack gives off too much SO₂|a hospital burns its waste in an incinerator with toxic fumes", "RA 9003 (Solid Waste Act)": "a town runs an open dump|a house mixes food waste and plastic in one bag|a barangay needs a materials recovery facility", "RA 9275 (Clean Water Act)": "a piggery sends its waste into a river|a mall needs a wastewater discharge permit", "RA 6969 (Toxic Substances Act)": "a company imports drums of a dangerous chemical|a shop must store and report its used lead batteries", "RA 9147 (Wildlife Act)": "a man sells a live Philippine eagle|a trader ships pangolins", "RA 7942 (Mining Act)": "a company applies to mine nickel", "PD 1586 (EIS System)": "a new dam needs an ECC|a builder starts a power plant without an impact study"}, "The law is {k}.")
c.cases(4, "Which principle is this: {}?", {"Polluter pays": "the owner of a ship pays for the clean-up of its oil spill|a factory pays a wastewater charge for its load", "Precautionary principle": "a city stops a new chemical although its harm is not fully proved|a permit is refused because serious harm is possible", "Intergenerational equity": "a forest is kept for children not yet born|the court lets minors sue for future generations", "Prior informed consent": "a tribe is asked before a dam is built on its land", "Prevention": "a double tank is built so that a leak cannot reach the soil"}, "It is: {k}.")
c.cases(4, "Which step of the EIA is this: {}?", {"Screening": "the office checks if the project is covered at all|you find out if it is category A, B, C or D", "Scoping": "the team and the public agree which effects to study|the list of key issues is fixed", "Baseline study": "the team measures the river before the project|animals and plants of the site are counted first", "Impact prediction": "a model shows how much the noise will rise|the team estimates the dust during construction", "Mitigation planning": "the team plans a noise wall and a silt trap", "Monitoring": "a team tests the river each quarter after the plant opens"}, "The step is: {k}.")
c.cases(4, "Which way of mitigation is this: {}?", {"Avoid": "the road is moved so that it does not cross the mangroves|the site near the school is given up", "Reduce": "a smaller hammer and shorter hours cut the noise|a silencer is put on the generator", "Restore": "trees are planted again on the cut slope after the work|the mine pit is refilled and covered with soil", "Offset": "a company protects another forest for the one that it must cut"}, "The step of the hierarchy is: {k}.")

c.module(5, "Sustainable development", "Sustainability", "Brundtland report, UN 2030 Agenda (overview)", r"""
State the meaning and the three pillars of sustainable development
Match the 17 goals with real projects
Compute footprints, savings and payback
Use life-cycle thinking and the waste hierarchy in engineering
""", r"""
Impact equation :: I=P\times A\times T
Carbon footprint of an activity :: CO_2e=\text{activity}\times EF
Energy saved :: E=(P_1-P_2)\,t
Simple payback :: T=\frac{\text{extra cost}}{\text{saving in a year}}
Power usage effectiveness :: PUE=\frac{P_{total}}{P_{IT}}
Recycling rate :: R=\frac{m_{recycled}}{m_{total}}\times100
Trees needed :: n=\frac{CO_2\ \text{in a year}}{CO_2\ \text{of one tree in a year}}
Ecological overshoot :: \text{Earths}=\frac{\text{footprint}}{\text{biocapacity}}
""", r"""
# 5.1 The idea
The Brundtland report ("Our Common Future", 1987) says: development must meet the needs of today and leave future generations able to meet **their** needs.
!pillars | Three pillars of sustainable development. | 440
| Overlap | Name
| Environment + society | bearable
| Society + economy | equitable
| Economy + environment | viable
| All three | **sustainable**
@Impact equation
where: P = population ; A = affluence, what each person uses ; T = technology, impact of each unit

# 5.2 Road of the agreements
| Year | Event | Result
| 1972 | Stockholm | first world conference on the environment
| 1987 | Brundtland report | the definition
| 1992 | Rio Earth Summit | Agenda 21, climate and biodiversity conventions
| 1997 | Kyoto Protocol | limits on greenhouse gases for rich countries
| 2015 | 2030 Agenda | the 17 **SDGs**
| 2015 | Paris Agreement | well below 2 °C, try for 1.5 °C

# 5.3 The 17 goals
| No. | Goal
| 1 | No poverty
| 2 | Zero hunger
| 3 | Good health
| 4 | Quality education
| 5 | Gender equality
| 6 | Clean water, sanitation
| 7 | Clean, cheap energy
| 8 | Decent work, growth
| 9 | Industry, innovation
| 10 | Reduced inequalities
| 11 | Sustainable cities
| 12 | Responsible consumption, production
| 13 | Climate action
| 14 | Life below water
| 15 | Life on land
| 16 | Peace, justice
| 17 | Partnerships
Electronics engineers often work on goals 7, 9, 11, 12 and 13.

# 5.4 Footprints
The **ecological footprint** is the land and sea that a person or country needs. **Biocapacity** is what nature can give.
@Ecological overshoot
A **carbon footprint** counts greenhouse gases:
@Carbon footprint of an activity
where: EF = emission factor, such as 0.7 kg CO₂ for each kWh of a grid with much coal
@Trees needed
| Scope | Emissions
| 1 | direct: own fuel, own vehicles
| 2 | bought electricity
| 3 | all others: suppliers, travel, use of the product
**Net zero** means that the emissions left are taken out of the air again. **Greenwashing** is a false or weak green claim.

# 5.5 Less waste
!hierarchy | Waste hierarchy: best at the top. | 440
A **linear economy** is take, make, throw away. A **circular economy** keeps materials in use: repair, reuse, remake, recycle.
@Recycling rate
**Life-cycle assessment** (LCA, ISO 14040) counts the impact from raw material to the end:
!lca | Life cycle of a product. | 520
"Cradle to grave" is the full life. "Cradle to gate" stops at the factory door. "Cradle to cradle" goes back to a new product.

# 5.6 Green engineering in electronics
- **Lead-free solder** (RoHS limits lead, mercury, cadmium and others).
- Design for repair: screws in place of glue, spare parts, open manuals.
- Low-power modes and efficient supplies.
- **E-waste** goes to a registered treatment facility.
- **ISO 14001** is the standard for environmental management systems (plan, do, check, act).
@Energy saved
@Simple payback
ex: LED in place of old lamps
100 lamps of 40 W are replaced by 18 W LED. They run 3000 h a year. A kWh costs ₱12. The change costs ₱158,400.
$ E&=100(0.040-0.018)(3000)=6600\ \mathrm{kWh}
$ \text{Saving}&=6600(12)=79\,200
$ T&=\frac{158\,400}{79\,200}=2
ans: 2 years
@Power usage effectiveness
where: P_{total} = power of the whole data center ; P_{IT} = power of the servers and network
The ideal PUE is **1**.

tip: Key ideas
- Three pillars: environment, society, economy.
- Reduce is better than recycle.
- Scope 2 is bought electricity.

trap:
- Recycling put first in the hierarchy. It comes after prevention and reuse.
- PUE below 1. It cannot be.
- Counting only the use phase of a phone. Making it often costs more CO₂.
""", r"""
Which report gave the best-known definition of sustainable development? :: Brundtland report :: Kyoto Protocol :: Agenda 21 :: Stern Review :: Our Common Future, 1987.
What are the three pillars? :: Environment, society, economy :: Air, water, land :: Reduce, reuse, recycle :: Past, present, future :: Also: planet, people, profit.
How many Sustainable Development Goals are there? :: 17 :: 8 :: 10 :: 21 :: 2015 to 2030.
By which year should the goals be reached? :: 2030 :: 2025 :: 2050 :: 2100 :: The 2030 Agenda.
Which goal is about clean and cheap energy? :: 7 :: 3 :: 9 :: 13 :: SDG 7.
Which goal is about climate action? :: 13 :: 7 :: 11 :: 15 :: SDG 13.
Which goal is about clean water and sanitation? :: 6 :: 14 :: 2 :: 12 :: SDG 6.
Which goal is about life below water? :: 14 :: 6 :: 15 :: 13 :: SDG 14.
Which goal is about responsible consumption and production? :: 12 :: 8 :: 9 :: 1 :: SDG 12.
Which goal is about industry, innovation and infrastructure? :: 9 :: 8 :: 11 :: 17 :: SDG 9.
What came out of the Rio summit of 1992? :: Agenda 21 :: The 17 goals :: The Montreal Protocol :: The Paris Agreement :: Earth Summit.
What limit does the Paris Agreement try for? :: 1.5 °C :: 0 °C :: 3 °C :: 5 °C :: Well below 2 °C.
In I = P × A × T, what is A? :: What each person uses :: Area of the land :: Age of the people :: Air quality :: Affluence.
What does the ecological footprint measure? :: Land and sea needed for our use :: Length of roads :: Number of species :: Weight of waste only :: Compared with biocapacity.
Overshoot happens when the footprint is :: larger than the biocapacity :: smaller than the biocapacity :: zero :: equal to the population :: More than one Earth.
Which emissions are scope 2? :: From bought electricity :: From own trucks :: From the suppliers :: From the use of the product :: Indirect energy.
Which emissions are scope 1? :: From own fuel :: From bought electricity :: From air travel of the staff :: From the waste of customers :: Direct.
What is greenwashing? :: A false or weak green claim :: Washing with less water :: Planting trees in cities :: Painting a roof green :: Marketing without proof.
What does net zero mean? :: The emissions left are removed again :: No use of energy :: No waste in the bin :: No people in the forest :: Emitted = removed.
Which step is best in the waste hierarchy? :: Prevention :: Recycling :: Energy recovery :: Disposal :: No waste at all.
Which step is worst in the waste hierarchy? :: Disposal :: Reuse :: Recycling :: Energy recovery :: The landfill.
A circular economy wants to :: keep materials in use :: make products cheaper only :: move waste to other towns :: sell more new goods :: Repair, reuse, remake, recycle.
What does an LCA count? :: Impacts over the whole life of a product :: Only the price :: Only the use phase :: Life of the company :: Life-cycle assessment.
"Cradle to gate" ends :: at the factory door :: at the landfill :: at the user :: at the mine :: Without use and disposal.
What does RoHS limit? :: Lead, mercury and other substances in electronics :: Radio noise :: Working hours :: The size of packages :: Restriction of hazardous substances.
Which standard is for environmental management systems? :: ISO 14001 :: ISO 9001 :: ISO 27001 :: ISO 45001 :: Plan, do, check, act.
What is the best possible PUE? :: 1 :: 0 :: 2 :: 10 :: All power goes to the servers.
Which design makes a phone easier to repair? :: Screws and spare parts :: A glued battery :: Parts soldered to the board :: A secret manual :: Design for repair.
Which action saves the most for a device that is always on? :: Lower standby power :: A new color :: A longer cable :: A bigger box :: It runs all hours of the year.
Which pair overlaps to "viable"? :: Economy and environment :: Society and economy :: Environment and society :: Past and future :: Three circles.
Better technology with the same P and A makes the impact :: smaller :: larger :: equal :: endless :: T falls.
""")
@c.t(5)
def led(r):
    n_, (a, b), h, t = r.choice([20, 50, 80, 100, 200]), r.choice([(40, 18), (60, 9), (36, 16), (100, 40), (250, 120)]), r.choice([2000, 2500, 3000, 4000]), r.choice([10, 11, 12, 13]); E = n_ * (a - b) * h / 1000; k = r.choice([0, 1, 2]); X = r.choice([150, 250, 400, 600]) * n_; T = X / (E * t)
    if k == 0: return N(r"‹n_› lamps of ‹a› W are replaced by LED lamps of ‹b› W. They run ‹cm(h)› h a year. Find the energy saved in a year.", E, [n_ * a * h / 1000, n_ * b * h / 1000, E * 10, E / n_ * 2], "kWh", r"\(‹n_›(‹a/1000›-‹b/1000›)(‹gr(h)›)\) kWh. The answer is ‹ANS›.")
    if k == 1: return N(r"‹n_› lamps of ‹a› W are replaced by LED lamps of ‹b› W for ₱‹cm(X)›. They run ‹cm(h)› h a year, and a kWh costs ₱‹t›. Find the payback time.", T, [X / (n_ * b * h / 1000 * t), 1 / T, T * t / 5, T * 2], "years", r"The energy saved is \(‹n_›(‹(a-b)/1000›)(‹gr(h)›)=‹E›\ \mathrm{kWh}\). \(\frac{‹gr(X)›}{‹E›(‹t›)}\) years. The answer is ‹ANS›.")
    return N(r"‹n_› lamps of ‹a› W are replaced by LED lamps of ‹b› W. They run ‹cm(h)› h a year. The grid gives 0.7 kg of CO₂ for each kWh. Find the CO₂ saved in a year.", E * .7 / 1000, [E / 1000, E * .7, E / .7 / 1000, n_ * b * h * .7e-6], "t", r"The energy saved is \(‹n_›(‹(a-b)/1000›)(‹gr(h)›)=‹E›\ \mathrm{kWh}\). \(\frac{‹E›(0.7)}{1000}\) t. The answer is ‹ANS›.")
@c.t(5)
def pue(r):
    I_, p = r.choice([100, 200, 400, 500, 800, 1000]), r.choice([1.2, 1.3, 1.4, 1.5, 1.6, 1.8, 2]); k = r.random() < .5; q = r.choice([1.1, 1.15, 1.2]); q = q if q < p else 1.05; return N(r"A data center uses ‹f'{I_*p:g}'› kW in total. Its servers and network use ‹I_› kW. Find the PUE.", p, [1 / p, p - 1, p * 1.5], "", r"\(\frac{‹I_*p›}{‹I_›}\). The answer is ‹ANS›.") if k else N(r"The servers of a data center use ‹I_› kW. New cooling lowers the PUE from ‹p› to ‹q›. Find the power saved.", I_ * (p - q), [I_ * p, I_ * (p - 1), I_ * (p - q) / p], "kW", r"\(‹I_›(‹p›-‹q›)\) kW. The answer is ‹ANS›.")
@c.t(5)
def foot(r):
    e, w, k_, f = r.choice([150, 200, 250, 300, 400]), .7, r.choice([40, 60, 80, 100, 150]), r.choice([1, 2, 11]); v = e * .7 + k_ * 2.3; return N(r"A home uses ‹e› kWh (0.7 kg CO₂ each) and ‹k_› L of gasoline (2.3 kg CO₂ each) in a month. Find its carbon footprint for the month.", v, [e * .7, (e + k_) * .7, e * 2.3 + k_ * .7, e + k_], "kg", r"\(‹e›(0.7)+‹k_›(2.3)\) kg. The answer is ‹ANS›.")
@c.t(5)
def tre(r):
    e, a = r.choice([1.1, 2.2, 4.4, 6.6, 11, 22]), r.choice([10, 20, 22, 25]); v = math.ceil(e * 1000 / a - 1e-9); return I(r"An office gives ‹e› t of CO₂ in a year. One tree takes in about ‹a› kg in a year. How many trees are needed?", v, [round(e * 100 / a), round(e * a), v // 2 + 7, round(e * 1000)], "trees", r"\(\frac{‹e*1000›}{‹a›}\), rounded up. The answer is ‹ANS›.")
@c.t(5)
def ipat(r):
    a, b, d_ = r.choice([10, 15, 20, 25]), r.choice([20, 30, 40, 50]), r.choice([10, 20, 25, 30, 40]); v = ((1 + a / 100) * (1 + b / 100) * (1 - d_ / 100) - 1) * 100; assert abs(v) > 3 and abs(a + b - d_ - v) > .5; return N(r"The population grows by ‹a›% and the use of each person by ‹b›%. Technology cuts the impact of each unit by ‹d_›%. By how many percent does the total impact change (a minus sign is a fall)?", v, [a + b - d_, a + b, -v, (a + b + d_) / 3], r"\%", r"\(‹1+a/100›(‹1+b/100›)(‹1-d_/100›)=‹1+v/100›\). The change is ‹ANS›.")
@c.t(5)
def over(r):
    f, b = r.choice([1.2, 1.4, 1.8, 2.4, 2.7, 3.2, 4.5]), r.choice([.4, .5, .6, 1.5, 1.6]); return N(r"A person needs ‹f› global hectares. Nature can give ‹b› global hectares for each person. How many times is the footprint larger than the biocapacity?", f / b, [b / f, f - b, f + b, f * b], "", r"\(\frac{‹f›}{‹b›}\). The answer is ‹ANS›.")
@c.t(5)
def rec(r):
    T, p, g = r.choice([5, 8, 12, 20, 50]), r.choice([10, 15, 20, 25, 30, 40]), r.choice([200, 250, 300, 340]); k = r.random() < .5; return N(r"A company makes ‹T› t of e-waste and recycles ‹f'{T*p/100:g}'› t. Find the recycling rate.", p, [100 - p, p / 2, p * T / 10], r"\%", r"\(\frac{‹T*p/100›}{‹T›}\times100\). The answer is ‹ANS›.") if k else N(r"One tonne of old phones holds about ‹g› g of gold. A plant recovers ‹90 if p > 20 else 80›% of it from ‹T› t. Find the mass of gold.", g * T * (90 if p > 20 else 80) / 1e5, [g * T / 1000, g * (90 if p > 20 else 80) / 1e5, g * T / 1e4], "kg", r"\(\frac{‹g›(‹T›)(‹.9 if p > 20 else .8›)}{1000}\) kg. The answer is ‹ANS›.")
@c.t(5)
def stby(r):
    P, n_, t = r.choice([2, 3, 5, 8, 10, 12]), r.choice([10, 20, 50, 100, 300]), r.choice([10, 11, 12, 13]); E = P * n_ * 8760 / 1000; k = r.random() < .5; return N(r"An office has ‹n_› devices that each use ‹P› W all year in standby. Find the energy for one year (8760 h).", E, [P * n_ * 365 / 1000, P * 8760 / 1000 * 2, E / 24, E * 10], "kWh", r"\(\frac{‹n_›(‹P›)(8760)}{1000}\) kWh. The answer is ‹ANS›.") if k else Pm(r"An office has ‹n_› devices that each use ‹P› W all year in standby. A kWh costs ₱‹t›. Find the cost for one year (8760 h).", E * t, [E, E * t / 24, P * 8760 * t / 1000 * 2, E * t * 2], r"The energy is \(\frac{‹n_›(‹P›)(8760)}{1000}=‹E›\ \mathrm{kWh}\). \(‹E›(‹t›)\). The answer is ‹ANS›.")
c.cases(5, "Which Sustainable Development Goal fits best: {}?", {"SDG 6: clean water": "a sensor network finds leaks in a water system|a village gets toilets and a safe well", "SDG 7: clean energy": "a microgrid brings solar power to an island|a school gets a solar roof with batteries", "SDG 13: climate action": "a city cuts its greenhouse gases by half|a country plans for stronger typhoons", "SDG 14: life below water": "a marine sanctuary protects a coral reef|fishers stop the use of dynamite", "SDG 12: responsible consumption": "a phone company makes parts for repair|a factory takes back old laptops", "SDG 4: quality education": "a radio program teaches children in far villages", "SDG 9: industry and innovation": "a region gets fiber links and a research center"}, "The goal is {k}.")
c.cases(5, "Which step of the waste hierarchy is this: {}?", {"Prevention": "a shop stops giving plastic bags|a company sends manuals as files, not paper", "Reuse": "a glass bottle is washed and filled again|an old laptop goes to a school", "Recycling": "copper from old cables becomes new wire|aluminum cans are melted for new cans", "Energy recovery": "waste that cannot be recycled gives heat for a kiln|landfill gas runs a generator", "Disposal": "ash is buried in a sanitary landfill|sachets go to the landfill"}, "The step is: {k}.")
c.cases(5, "Which scope of emissions is this for a telecom company: {}?", {"Scope 1": "diesel for its own generators at cell sites|gasoline for its service vans", "Scope 2": "electricity bought from the grid for its base stations|power bought for its data center", "Scope 3": "phones made by its suppliers|flights of its staff with an airline|energy that customers use to charge phones"}, "It is {k}.", extra=("Not counted at all",))
c.cases(5, "Which stage of the life cycle is this: {}?", {"Raw material": "copper and lithium are mined", "Manufacturing": "the circuit board is made and tested in a factory", "Transport": "a ship brings the phones to Manila", "Use": "the owner charges the phone each night|the router draws 10 W for five years", "End of life": "the phone is taken apart for its gold|the battery goes to a treatment facility"}, "The stage is: {k}.")

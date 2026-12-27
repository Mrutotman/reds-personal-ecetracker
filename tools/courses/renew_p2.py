from renew_core import *

c.module(5, "Hydro, biomass and geothermal", "Hydro, biomass, geothermal", "Open course notes on hydro, bioenergy and geothermal power", r"""
Compute the power of a hydro plant and choose a turbine
Find the energy in biomass and biogas
Explain dry steam, flash and binary geothermal plants
Compare environmental effects
""", r"""
Hydro power :: P=\rho\,g\,Q\,H\,\eta
Flow in a river :: Q=A\,v
Net head :: H=H_{gross}-h_{loss}
Energy stored in a reservoir :: E=\rho\,g\,V\,H\,\eta
Biomass power :: P=\dot m\cdot LHV\cdot\eta
Energy of biogas :: E=V_{gas}\cdot y\cdot35.8\ \mathrm{MJ}
Biogas from waste :: V_{gas}=m_{VS}\cdot B
Carnot limit :: \eta_C=1-\frac{T_c}{T_h}
Heat from a geothermal well :: \dot Q=\dot m\,(h_{in}-h_{out})
Specific speed idea :: T:High head and small flow: Pelton. Medium: Francis. Low head and large flow: Kaplan.
""", r"""
# 5.1 Hydropower
@Hydro power
where: \rho = 1000 kg/m³ ; g = 9.81 m/s² ; Q = flow in m³/s ; H = net head in m ; \eta = 0.7 to 0.92
Short form: P (kW) = 9.81 Q H η.
@Net head
where: h_{loss} = friction in the pipe (**penstock**), often 5 to 10%
@Flow in a river
!hydro | A hydro plant with dam, penstock and powerhouse. | 560
| Type | Meaning
| **Reservoir (impoundment)** | a dam stores water; power on demand
| **Run-of-river** | little or no storage; follows the river
| **Pumped storage** | pumps water up when power is cheap, gives it back later
@Energy stored in a reservoir
where: V = volume of water (m³)
| Turbine | Type | Head
| **Pelton** | impulse (jets) | high, above about 200 m
| Turgo, cross-flow | impulse | medium, small plants
| **Francis** | reaction | 20 to 400 m
| **Kaplan**, bulb | reaction (propeller) | low, below about 40 m
@Specific speed idea
| Size | Capacity
| Pico | below 5 kW
| Micro | 5 to 100 kW
| **Mini** (RA 7156) | 101 kW to 10 MW
| Large | above 10 MW
ex: a mini-hydro plant
Q = 2 m³/s, gross head 60 m, 8% loss, η = 0.82.
$ H&=60(0.92)=55.2\ \mathrm m
$ P&=9.81(2)(55.2)(0.82)=888\ \mathrm{kW}
ans: 888 kW
Effects: fish need ways to pass, land is flooded, sediment fills the dam. An **environmental flow** must stay in the river.

# 5.2 Biomass
Plants store sunlight. The CO₂ of burning goes back into new plants, **if** they are replanted.
| Way | Input | Output
| **Combustion** | rice husk, bagasse, wood | heat, steam, power
| **Gasification** | dry biomass, little air | producer gas (CO, H₂)
| Pyrolysis | biomass, no air | bio-oil, char
| **Anaerobic digestion** | manure, food waste, wastewater | **biogas**, fertilizer
| Fermentation | sugar, starch | ethanol (E10)
| Transesterification | coconut oil and others | biodiesel (coco methyl ester)
@Biomass power
where: \dot m = mass flow (kg/s) ; LHV = lower heating value: rice husk about 13 MJ/kg, dry wood 18, bagasse (wet) 8
@Biogas from waste
where: m_{VS} = mass of volatile solids (kg) ; B = gas yield, 0.2 to 0.5 m³/kg
@Energy of biogas
where: V_{gas} = m³ ; y = part of methane, 0.5 to 0.7 ; 35.8 = MJ in 1 m³ of methane
RA 9367, the **Biofuels Act** of 2006, asks for ethanol and biodiesel in vehicle fuel.
**Safety:** biogas can explode, and its H₂S is poisonous. Keep air out and flames away.

# 5.3 Geothermal
Water in hot rock comes up through **wells** and is sent back through reinjection wells.
| Plant | Needs | How
| **Dry steam** | steam from the ground | steam goes straight to the turbine
| **Flash steam** | hot water above about 180 °C | pressure drops, part becomes steam
| **Binary (ORC)** | 100 to 180 °C | heats a second fluid with a low boiling point; closed loop
!geo | Flash steam geothermal plant. | 560
@Heat from a geothermal well
where: \dot m = flow (kg/s) ; h = enthalpy (kJ/kg)
@Carnot limit
where: T_c,\ T_h = temperatures of the cold and hot side in **kelvin**
Real plants reach about half of the Carnot value, 10 to 20%. Philippine fields: Tiwi, Mak-Ban, Tongonan (Leyte), Palinpinon, Mindanao (Mt. Apo).
Problems: H₂S smell, scale in pipes, possible small earthquakes, and falling pressure without reinjection.

# 5.4 Ocean energy
Tidal range and tidal currents (San Bernardino Strait), waves, and **OTEC**, which uses warm surface water and cold deep water. OTEC has a very low Carnot limit, about 7%.

tip: Key ideas
- kW = 9.81 Q H η.
- High head: Pelton. Low head: Kaplan.
- Biogas: 50 to 70% methane.
- Geothermal: reinject the water.

trap:
- Gross head used as net head.
- Celsius in the Carnot formula.
- Litres per second taken as m³/s.
- Calling biomass clean without replanting.
""", r"""
Which turbine fits a head of 600 m and a small flow? :: Pelton :: Kaplan :: Bulb :: Francis :: Impulse turbine with jets.
Which turbine fits a head of 10 m and a large flow? :: Kaplan :: Pelton :: Turgo :: Steam turbine :: Propeller type.
What is a penstock? :: The pipe that leads water to the turbine :: The wall of the dam :: The gate for fish :: The generator shaft :: Under high pressure.
Which hydro plant has almost no storage? :: Run-of-river :: Pumped storage :: Impoundment :: Tidal lagoon :: It follows the river.
What is the main burnable part of biogas? :: Methane :: Carbon dioxide :: Nitrogen :: Oxygen :: 50 to 70%.
Which process makes biogas? :: Anaerobic digestion :: Combustion :: Electrolysis :: Flashing :: Bacteria without oxygen.
Which geothermal plant uses a second fluid with a low boiling point? :: Binary :: Dry steam :: Single flash :: Double flash :: Organic Rankine cycle.
Why is water reinjected in a geothermal field? :: To keep the pressure and protect the surface :: To cool the turbine hall :: To make steam at once :: To clean pipes :: The field lasts longer.
Which gas from geothermal wells smells of rotten eggs? :: H₂S :: CO₂ :: CH₄ :: N₂ :: It is also poisonous.
Gasification uses :: too little air for full burning :: much extra air :: pure water :: a vacuum :: Producer gas.
Which law is the Biofuels Act? :: RA 9367 :: RA 9513 :: RA 7156 :: RA 11285 :: 2006.
Biodiesel in the Philippines is made mostly from :: coconut oil :: rice straw :: sugarcane :: seaweed :: Coco methyl ester.
What does the environmental flow protect? :: Life in the river below the dam :: The turbine blades :: The transformer :: The road :: Some water must stay in the river.
Why is OTEC efficiency very low? :: The temperature difference is small :: The sea is salty :: The pipes are long only :: It has no turbine :: Carnot limit of about 7%.
Gross head minus friction losses is the :: net head :: specific speed :: flash point :: heat rate :: H in the power formula.
""")
@c.t(5)
def hyd(r):
    Q, H, e = r.choice([.05, .2, .5, 1, 2, 5, 10, 25]), r.choice([5, 12, 20, 40, 60, 100, 200]), r.choice([.7, .75, .8, .85, .9]); v = 9.81 * Q * H * e; k = r.random() < .65; return N(r"A hydro plant has a flow of \(‹Q›\ \mathrm{m^3/s}\), a net head of ‹H› m and an efficiency of ‹e›. Find its power.", v, [9.81 * Q * H, Q * H * e, v / e / e if e < .85 else v * 2, v / 2], "kW", r"\(9.81(‹Q›)(‹H›)(‹e›)=\)‹ANS›.") if k else N(r"A hydro plant must give \(‹v›\) kW from a net head of ‹H› m with an efficiency of ‹e›. Find the flow.", Q, [Q * e, Q * 9.81, Q / 2, Q * 1.5], r"m^3/s", r"\(\frac{‹v›}{9.81(‹H›)(‹e›)}=\)‹ANS›.")
@c.t(5)
def hyn(r):
    Q, H, l, e = r.choice([50, 100, 250, 400, 800]), r.choice([20, 40, 80, 120]), r.choice([5, 8, 10]), r.choice([.75, .8, .85]); v = 9.81 * Q / 1e3 * H * (1 - l / 100) * e; return N(r"A micro-hydro plant takes ‹Q› L/s from a gross head of ‹H› m. The pipe loses ‹l›% of the head, and the efficiency is ‹e›. Find the power.", v, [v * 1e3 / 100, 9.81 * Q / 1e3 * H, v / 2, 9.81 * Q / 1e3 * H * l / 100 * e * 3], "kW", r"\(H=‹H›(1-‹l/100›)=‹H*(1-l/100)›\ \mathrm m\). \(9.81(‹Q/1e3›)(‹H*(1-l/100)›)(‹e›)=\)‹ANS›.")
@c.t(5)
def rese(r):
    V, H, e = r.choice([.1, .5, 1, 2, 5, 10]), r.choice([50, 100, 150, 200, 300]), r.choice([.8, .85, .9]); v = 1000 * 9.81 * V * 1e6 * H * e / 3.6e9; return N(r"A reservoir holds \(‹V›\) million m³ of water with a head of ‹H› m. The plant has an efficiency of ‹e›. Find the stored electric energy.", v, [v / e, v * 3.6, v / 2, v / 3.6], "MWh", r"\(\frac{1000(9.81)(‹V›\times10^6)(‹H›)(‹e›)}{3.6\times10^9}=\)‹ANS›.")
@c.t(5)
def biom(r):
    (n_, h), m, e = r.choice([("rice husk", 13), ("dry wood", 18), ("wet bagasse", 8), ("coconut shell", 18), ("corn cobs", 15)]), r.choice([.5, 1, 2, 5, 10]), r.choice([15, 20, 25, 28]); v = m * 1e3 / 3600 * h * e / 100; return N(r"A plant burns ‹m› ‹'tonne' if m==1 else 'tonnes'› of ‹n_› an hour (‹h› MJ/kg) with an electric efficiency of ‹e›%. Find its power.", v, [v / (e / 100), v * 3.6, v / 2, v * 2], "MW", r"\(\dot m=\frac{‹m*1e3›}{3600}=‹m*1e3/3600›\ \mathrm{kg/s}\). \(‹m*1e3/3600›(‹h›)(‹e/100›)=\)‹ANS›.")
@c.t(5)
def biog(r):
    V, y, e = r.choice([10, 20, 50, 100, 500, 1000]), r.choice([.55, .6, .65]), r.choice([25, 30, 35, 38]); E = V * y * 35.8 / 3.6; k = r.random() < .5; return N(r"A digester makes ‹V› m³ of biogas a day with ‹int(y*100+.5)›% methane (35.8 MJ/m³). Find its energy in one day.", E, [V * 35.8 / 3.6, E * 3.6, E / 2, E * y], "kWh", r"\(‹V›(‹y›)(35.8)=‹V*y*35.8›\ \mathrm{MJ}\). Divided by 3.6, this is ‹ANS›.") if k else N(r"A digester makes ‹V› m³ of biogas a day with ‹int(y*100+.5)›% methane (35.8 MJ/m³). An engine with ‹e›% drives a generator. Find the electric energy of one day.", E * e / 100, [E, E * 3.6 * e / 100, V * 35.8 / 3.6 * e / 100, E * e / 200], "kWh", r"\(\frac{‹V›(‹y›)(35.8)}{3.6}=‹E›\ \mathrm{kWh}\). \(‹E›(‹e/100›)=\)‹ANS›.")
@c.t(5)
def bgv(r):
    n_, m, vs, B = r.choice([10, 50, 100, 500]), r.choice([2, 3, 20, 25]), r.choice([.1, .15, .2]), r.choice([.2, .25, .3, .35]); a = "pigs" if m < 10 else "cows"; v = n_ * m * vs * B; return N(r"‹n_› ‹a› give ‹m› kg of manure each a day. Volatile solids are ‹int(vs*100+.5)›% of it, and each kg of them gives \(‹B›\ \mathrm{m^3}\) of biogas. Find the gas of one day.", v, [n_ * m * B, n_ * m * vs, v * 2, v / 2], r"m^3", r"\(‹n_›(‹m›)(‹vs›)(‹B›)=\)‹ANS›.")
@c.t(5)
def crn(r):
    h, c_ = r.choice([(150, 30), (180, 40), (200, 35), (240, 40), (300, 40), (120, 30), (26, 5), (28, 6)]); v = 1 - (c_ + 273.15) / (h + 273.15); return N(r"‹'An OTEC plant' if h<50 else 'A geothermal plant'› works between ‹h› °C and ‹c_› °C. Find the Carnot limit of its efficiency.", v * 100, [(1 - c_ / h) * 100, v * 50, (h - c_) / 273.15 * 100 * 1.2, v * 200], r"\%", r"\(1-\frac{‹c_+273.15›}{‹h+273.15›}=‹v›\). In percent, this is ‹ANS›.")
@c.t(5)
def geoq(r):
    m, a, b, e = r.choice([30, 50, 80, 100, 200]), r.choice([850, 990, 1085, 1200]), r.choice([170, 250, 420]), r.choice([10, 12, 15]); Q = m * (a - b) / 1e3; return N(r"Geothermal wells give ‹m› kg/s of fluid at ‹cm(a)› kJ/kg, which goes back at ‹b› kJ/kg. The plant has an efficiency of ‹e›%. Find its electric power.", Q * e / 100, [Q, m * a / 1e3 * e / 100 * 1.4, Q * e / 200, Q * e / 100 * 3.6], "MW", r"\(‹m›(‹a›-‹b›)=‹Q*1e3›\ \mathrm{kW}\). \(‹Q›(‹e/100›)=\)‹ANS›.")
@c.t(5)
def riv(r):
    w, d_, v, k_ = r.choice([1, 2, 3, 5, 8]), r.choice([.2, .3, .5, .8, 1]), r.choice([.4, .6, .8, 1.2, 1.5]), r.choice([.8, .85]); q = w * d_ * v * k_; return N(r"A stream is ‹w› m wide and \(‹d_›\) m deep. A float moves at \(‹v›\) m/s at the surface; the mean speed is ‹k_› of this. Find the flow.", q, [w * d_ * v, w * d_ * v / k_ * 1.3, q / 2, w * v * k_ if d_ != 1 else q * 3], r"m^3/s", r"\(‹w›(‹d_›)(‹k_›)(‹v›)=\)‹ANS›.")
c.cases(5, "Which turbine or plant fits: {}?", {"Pelton turbine": "a mountain stream with a head of 500 m", "Kaplan turbine": "a wide river with a head of 8 m", "Francis turbine": "a dam with a head of 120 m and a medium flow", "Binary plant": "geothermal water at 130 °C", "Flash plant": "geothermal water at 260 °C under pressure", "Anaerobic digester": "a pig farm with much wet manure"}, "The best fit: {k}.")

c.module(6, "Energy storage", "Energy storage", "Open course notes on energy storage; battery handbooks", r"""
Compare storage by power, energy, life and cost
Compute efficiency, C-rate, cycles and levelized cost
Size storage for shifting, peak shaving and backup
Explain pumped hydro, batteries, hydrogen and flywheels
""", r"""
Round-trip efficiency :: \eta_{rt}=\frac{E_{out}}{E_{in}}
Usable energy :: E_{use}=E_{rated}\cdot DoD
Discharge time :: t=\frac{E}{P}
Energy of pumped hydro :: E=\frac{\rho gVH\eta}{3.6\times10^9}\ \mathrm{MWh}
Flywheel :: E=\tfrac12I\omega^2
Capacitor :: E=\tfrac12CV^2
Energy over the life :: E_{life}=E_{rated}\cdot DoD\cdot N
Cost of stored energy :: LCOS=\frac{\text{cost}}{E_{life}\cdot\eta}
Hydrogen from electricity :: m_{H_2}=\frac{E}{e_{el}}
Heat in water :: Q=m\,c\,\Delta T
Peak shaving :: P_{bat}=P_{peak}-P_{limit}
""", r"""
Sun and wind do not follow the load. Storage moves energy from a time with too much to a time with too little.

# 6.1 Numbers that describe storage
@Usable energy
@Discharge time
@Round-trip efficiency
A 10 MW / 40 MWh battery can give 10 MW for 4 hours. **Power** (MW) and **energy** (MWh) are two different sizes.
| Technology | Round trip | Life | Discharge
| **Pumped hydro** | 70 to 85% | 50 years and more | 6 to 20 h
| **Lithium-ion** | 85 to 95% | 3000 to 8000 cycles | 1 to 4 h
| Lead-acid | 70 to 85% | 500 to 1500 cycles | hours
| Flow battery (vanadium) | 65 to 80% | more than 10,000 cycles | 4 to 12 h
| Compressed air | 40 to 70% | 30 years | many hours
| Flywheel | 85 to 95% | very many cycles | seconds to minutes
| Supercapacitor | 90 to 98% | a million cycles | seconds
| **Hydrogen** | 25 to 45% | years | days to months

# 6.2 Mechanical storage
@Energy of pumped hydro
where: V = m³ ; H = head in m. Kalayaan in Laguna is a pumped-storage plant.
@Flywheel
where: I = moment of inertia (kg·m²) ; \omega = rad/s
!pumped | Pumped storage: pump at low price, generate at the peak. | 560

# 6.3 Batteries
A cell has an **anode**, a **cathode**, an **electrolyte** and a **separator**. When it discharges, electrons flow outside from the anode to the cathode.
| Lithium type | Good | Weak
| **LFP** (LiFePO₄) | safe, long life, no cobalt | heavier
| **NMC** | light, cars | hotter fire risk
| LTO | very many cycles, fast | price, low energy
| Sodium-ion | cheap materials, new | heavier
Ageing comes from **cycles** and from **time**. Heat, 100% charge for long, and deep discharge make it faster. End of life is often set at 80% of the first capacity; old car batteries can have a **second life** in houses.
A **BESS** (battery energy storage system) has racks, BMS, inverter (PCS), cooling, fire protection and an EMS that decides when to charge.
@Capacitor

# 6.4 Hydrogen
Water is split with electricity (**electrolysis**), and a **fuel cell** makes power again.
@Hydrogen from electricity
where: e_{el} = about 50 to 55 kWh for 1 kg. One kg holds 33.3 kWh (lower heating value).
**Green** hydrogen comes from renewable power, **grey** from natural gas. It is good for long storage, steel, fertilizer and ships, but the round trip loses more than half.

# 6.5 Heat storage
@Heat in water
where: c = 4.19 kJ/(kg·K)
Hot water tanks, ice for air conditioning at night, and molten salt in solar thermal plants are cheap storage.

# 6.6 What storage does
- **Energy shifting (arbitrage):** solar noon to evening peak.
- **Peak shaving:** lower demand charge.
@Peak shaving
- **Frequency support** within milliseconds, **backup**, black start, less diesel on islands.
@Energy over the life
where: N = number of cycles
@Cost of stored energy
ex: a home battery
10 kWh, ₱200,000, DoD 90%, 6000 cycles, 92% round trip.
$ E&=10(0.9)(6000)=54\,000\ \mathrm{kWh}
$ LCOS&=\frac{200\,000}{54\,000(0.92)}=4.03
ans: ₱4.03 for each kWh, plus the price of the energy that charges it

tip: Key ideas
- MW and MWh are both needed.
- Round trip = out over in.
- Seconds: flywheel, supercapacitor. Hours: battery, pumped hydro. Months: hydrogen.

trap:
- Rated energy taken as usable energy.
- Hydrogen for daily storage without counting the losses.
- Battery cost given for kWh of size, not for kWh delivered.
""", r"""
Which storage has the largest installed energy in the world? :: Pumped hydro :: Flywheels :: Supercapacitors :: Lead-acid batteries :: Old and proven.
A 20 MW / 80 MWh battery at full power lasts :: 4 h :: 20 h :: 80 h :: 1.6 h :: 80/20.
Which storage has the lowest round-trip efficiency? :: Hydrogen :: Lithium-ion :: Flywheel :: Pumped hydro :: 25 to 45%.
Which storage is best for a few seconds with very many cycles? :: Supercapacitor :: Pumped hydro :: Hydrogen :: Molten salt :: A million cycles.
Which lithium chemistry is known for safety and long life in houses? :: LFP :: NMC :: NCA :: LCO :: LiFePO₄.
What does a flow battery store its energy in? :: Liquid electrolytes in tanks :: A spinning wheel :: Compressed air :: Ice :: Vanadium type.
Green hydrogen is made :: by electrolysis with renewable power :: from natural gas :: from coal :: from diesel :: No CO₂.
What does peak shaving lower? :: The highest demand from the grid :: The voltage of the battery :: The height of the tower :: The number of panels :: Demand charge.
Which speeds up the ageing of a lithium battery? :: Heat :: Cool storage :: Half charge :: Slow charging :: Also 100% charge for long.
What does a fuel cell do? :: It makes electricity from hydrogen :: It burns coal :: It charges with sunlight :: It pumps water :: Water is the product.
What is second life of a battery? :: Use in a house after its work in a car :: A second charge a day :: A second BMS :: New electrolyte :: It still has about 70 to 80%.
Which is a pumped-storage plant in the Philippines? :: Kalayaan :: Tiwi :: Bangui :: Malampaya :: Laguna.
In a battery during discharge, electrons in the outside wire flow from :: anode to cathode :: cathode to anode :: separator to anode :: nowhere :: Oxidation at the anode.
What does BESS mean? :: Battery energy storage system :: Basic electric solar supply :: Bio energy steam station :: Bus for energy signals :: With BMS and inverter.
Moving solar energy from noon to evening is called :: energy shifting :: flashing :: clipping :: islanding :: Also arbitrage.
""")
@c.t(6)
def rtq(r):
    a, b, E = r.choice([85, 90, 95, 97]), r.choice([85, 88, 90, 95]), r.choice([10, 50, 100, 500]); k = r.random() < .5; v = a * b / 1e4; return N(r"A battery charges with ‹a›% efficiency and discharges with ‹b›%. ‹E› kWh go in. How much comes out?", E * v, [E * a / 100, E * (a + b - 100) / 100 - E * .12, E, E * v / 2], "kWh", r"\(‹E›(‹a/100›)(‹b/100›)=\)‹ANS›.") if k else N(r"A battery has a round-trip efficiency of ‹round(v*100,1)›%. A house needs ‹E› kWh in the evening. How much energy must charge it?", E / v, [E * v, E, E / v * 1.3, E * (2 - v) * .9], "kWh", r"\(\frac{‹E›}{‹round(v,4)›}=\)‹ANS›.")
@c.t(6)
def lcs(r):
    E, P_, D, N_, e = r.choice([5, 10, 15]), r.choice([80, 120, 150, 200, 300]), r.choice([80, 90]), r.choice([1500, 3000, 4000, 6000, 8000]), r.choice([85, 90, 92, 95]); v = P_ * 1e3 / (E * D / 100 * N_ * e / 100); return N(r"A ‹E› kWh battery costs ₱‹P_›,000. It gives ‹cm(N_)› cycles at ‹D›% depth and ‹e›% round trip. Find the cost for each kWh that it delivers.", v, [P_ * 1e3 / E / 1e3, P_ * 1e3 / (E * N_), v * 2, v / 2], "pesos", r"\(\frac{‹P_*1e3›}{‹E›(‹D/100›)(‹N_›)(‹e/100›)}=\)‹ANS›.")
@c.t(6)
def pmp(r):
    V, H, e, P_ = r.choice([.5, 1, 2, 3, 5]), r.choice([100, 200, 287, 300, 400]), r.choice([.8, .85, .9]), r.choice([100, 200, 300, 500]); E = 9.81e3 * V * 1e6 * H * e / 3.6e9; k = r.random() < .5; return N(r"The upper reservoir of a pumped-storage plant holds \(‹V›\) million m³, ‹H› m above the turbines (efficiency ‹e›). Find the energy that it can give.", E, [E / e, E * 3.6, E / 2, E / 9.81], "MWh", r"\(\frac{1000(9.81)(‹V›\times10^6)(‹H›)(‹e›)}{3.6\times10^9}=\)‹ANS›.") if k else N(r"A pumped-storage plant holds \(‹V›\) million m³ at ‹H› m (turbine efficiency ‹e›). For how long can it give ‹P_› MW?", E / P_, [E / e / P_ * 1.2, P_ / E * 10, E / P_ / 2, E / P_ * 2], "h", r"\(E=\frac{1000(9.81)(‹V›\times10^6)(‹H›)(‹e›)}{3.6\times10^9}=‹E›\ \mathrm{MWh}\). \(\frac{‹E›}{‹P_›}=\)‹ANS›.")
@c.t(6)
def flw(r):
    I_, n_ = r.choice([.5, 2, 10, 50, 100]), r.choice([3000, 6000, 10000, 16000]); w = 2 * pi * n_ / 60; E = .5 * I_ * w * w / 3.6e6; return N(r"A flywheel has a moment of inertia of ‹I_› kg·m² and turns at ‹cm(n_)› rpm. Find its energy.", E, [2 * E, E * 3.6, E / 2 / pi, E / 4], "kWh", r"\(\omega=\frac{2\pi(‹n_›)}{60}=‹w›\ \mathrm{rad/s}\). \(\tfrac12(‹I_›)(‹w›)^2=‹E*3.6e6›\ \mathrm J\). Divided by \(3.6\times10^6\), this is ‹ANS›.")
@c.t(6)
def scp(r):
    C_, a, b = r.choice([100, 500, 1000, 3000]), r.choice([2.5, 2.7]), r.choice([0, 0, 1.25, 1.35]); v = .5 * C_ * (a * a - b * b) / 1e3; return N(r"A ‹C_› F supercapacitor is charged to \(‹a›\) V‹'' if b==0 else f' and used down to {b} V'›. Find the energy that it gives.", v, [2 * v, .5 * C_ * (a - b) ** 2 / 1e3 if b else v / 2, .5 * C_ * a / 1e3, v / 4 if b == 0 else .5 * C_ * a * a / 1e3], "kJ", r"\(\tfrac12(‹C_›)(‹a›^2‹'' if b==0 else '-'+str(b)+'^2'›)=\)‹ANS›.")
@c.t(6)
def h2(r):
    E, e, f = r.choice([500, 1000, 5000, 10000]), r.choice([50, 52, 55]), r.choice([50, 55, 60]); m = E / e; k = r.random() < .5; return N(r"An electrolyzer needs ‹e› kWh for 1 kg of hydrogen. How much hydrogen do ‹cm(E)› kWh make?", m, [E / 33.3, E * e / 1e4, m / 2, m * 2], "kg", r"\(\frac{‹E›}{‹e›}=\)‹ANS›.") if k else N(r"‹cm(E)› kWh make hydrogen at ‹e› kWh/kg. A fuel cell with ‹f›% uses it (33.3 kWh/kg). Find the electric energy that comes back.", m * 33.3 * f / 100, [m * 33.3, E * f / 100, m * f / 100 * 10, m * 33.3 * f / 200], "kWh", r"\(\frac{‹E›}{‹e›}=‹m›\ \mathrm{kg}\). \(‹m›(33.3)(‹f/100›)=\)‹ANS›.")
@c.t(6)
def pks(r):
    p, l, t, D = r.choice([200, 300, 500, 800]), r.choice([.6, .7, .75, .8]), r.choice([1, 2, 3]), r.choice([80, 90]); L_ = p * l; v = (p - L_) * t; k = r.random() < .5; c_ = r.choice([250, 300, 400]); return N(r"A factory has a peak of ‹p› kW for ‹t› h a day. The grid may give at most \(‹L_›\) kW. Which battery (‹D›% usable) covers the rest?", v / (D / 100), [v, p * t / (D / 100), v * D / 100, v / (D / 100) * 2], "kWh", r"\((‹p›-‹L_›)(‹t›)=‹v›\ \mathrm{kWh}\). \(\frac{‹v›}{‹D/100›}=\)‹ANS›.") if k else N(r"A battery lowers the monthly peak of a factory from ‹p› kW to \(‹L_›\) kW. The demand charge is ₱‹c_› per kW. Find the saving in a year, in thousand pesos.", (p - L_) * c_ * 12 / 1e3, [(p - L_) * c_ / 1e3, L_ * c_ * 12 / 1e3, p * c_ * 12 / 1e3, (p - L_) * c_ * 6 / 1e3], "thousand\\ pesos", r"\((‹p›-‹L_›)(‹c_›)(12)=\)‹ANS›.")
@c.t(6)
def htw(r):
    m, d_ = r.choice([100, 150, 200, 300, 500, 1000]), r.choice([20, 25, 30, 35, 40]); v = m * 4.19 * d_ / 3600; return N(r"A tank holds ‹m› kg of water. How much energy heats it by ‹d_› °C?", v, [v * 3.6, m * d_ / 3600, v / 2, v * 2], "kWh", r"\(‹m›(4.19)(‹d_›)=‹m*4.19*d_›\ \mathrm{kJ}\). Divided by 3600, this is ‹ANS›.")
@c.t(6)
def dst(r):
    E, P_, D = r.choice([10, 20, 40, 60, 100, 200]), r.choice([5, 10, 20, 50]), r.choice([80, 90, 100]); return N(r"A battery of ‹E› MWh may use ‹D›% of its energy. For how long can it give ‹P_› MW?", E * D / 100 / P_, [E / P_ if D < 100 else E / P_ * 2, P_ / E, E * D / 100 / P_ / 2, E * P_ / 100], "h", r"\(\frac{‹E›(‹D/100›)}{‹P_›}=\)‹ANS›.")
c.cases(6, "Which storage fits best: {}?", {"Supercapacitor": "a tram that brakes and starts each minute", "Lithium-ion battery": "solar energy from noon for the evening of a home", "Pumped hydro": "300 MW for 8 hours in a mountain region", "Hydrogen": "summer energy for the next winter", "Flywheel": "a few seconds of power until the generator runs", "Ice storage": "cooling for an office tower, made at night"}, "The best fit is: {k}.")

c.module(7, "Power electronics and grid integration", "Converters & grid", "Open course notes on power electronics and power systems", r"""
Follow the converters from the source to the grid
Explain MPPT, inverters, PLL and filters
Compute grid quantities: voltage rise, reactive power, ramps
Explain inertia, ride-through and curtailment
""", r"""
Three-phase power :: P=\sqrt3\,V_LI_L\cos\varphi
Boost stage :: V_o=\frac{V_{in}}{1-D}
Peak of the inverter output :: V_{ac,peak}=m\,V_{dc}\quad(\text{full bridge})
Reactive power of an inverter :: Q=\sqrt{S^2-P^2}
Voltage rise on a feeder :: \Delta V\approx\frac{P\,R+Q\,X}{V}
Penetration level :: \%=\frac{P_{RE}}{P_{load}}\times100
Net load :: P_{net}=P_{load}-P_{PV}-P_{wind}
Ramp rate :: r=\frac{\Delta P}{\Delta t}
Speed of a frequency fall :: \frac{df}{dt}=\frac{f_0\,\Delta P}{2\,H\,S}
Droop :: \Delta P=\frac{\Delta f/f_0}{R}P_{rated}
Curtailment :: \%=\frac{E_{lost}}{E_{possible}}\times100
Export credit :: \text{bill}=E_{in}\,p_{retail}-E_{out}\,p_{gen}
""", r"""
# 7.1 From source to grid
!chainre | Power electronics between sources and grid. | 620
| Source | Converters
| **Solar PV** | dc-dc boost with MPPT, then inverter
| **Wind, PMSG** | rectifier, dc link, inverter
| Wind, DFIG | stator straight to the grid, converter on the rotor
| **Battery** | bidirectional dc-dc, bidirectional inverter
| Hydro, geothermal | synchronous generator; no converter needed

# 7.2 MPPT and boost
@Boost stage
**Perturb and observe (P&O):** change the voltage a little. If the power grows, go on in the same direction; if it falls, go back. It moves around the best point. **Incremental conductance** uses dI/dV = −I/V at the maximum.

# 7.3 The inverter
An **H-bridge** with sine **PWM** makes ac from dc; an LCL filter removes the switching noise.
@Peak of the inverter output
where: m = modulation index, up to 1 ; V_{dc} = dc link voltage. For 230 V rms, the peak is 325 V, so the dc link has about 350 to 400 V.
@Three-phase power
where: V_L,\ I_L = line voltage and line current
- A **PLL** (phase-locked loop) follows the phase of the grid.
- **THD** of the current must stay below about 5%.
- **Anti-islanding** stops the inverter when the grid is gone.
- Isolated inverters use a transformer; **transformerless** ones are lighter and need a leakage-current monitor.
@Reactive power of an inverter
where: S = rating in kVA. An inverter can give or take Q and so help the voltage.
**Grid-following** inverters need a grid. **Grid-forming** inverters set voltage and frequency themselves; they are needed for microgrids and for grids with very much solar and wind.

# 7.4 Effects on the feeder
Power flows back when the sun is strong and the load is small.
@Voltage rise on a feeder
where: R,\ X = resistance and reactance of the feeder ; P,\ Q = exported power. Taking reactive power (negative Q) lowers the rise.
ex: a solar farm at the end of a line
P = 2 MW, Q = 0, R = 1.2 Ω, V = 13.2 kV.
$ \Delta V&\approx\frac{(2\times10^6)(1.2)}{13\,200}=181.8\ \mathrm V
ans: 182 V, or 1.4%

# 7.5 Effects on the whole grid
@Penetration level
@Net load
!duck | Net load of a day with much solar power ("duck curve"). | 520
With much solar, the net load falls at noon and rises steeply before sunset (**duck curve**).
@Ramp rate
**Inertia:** heavy rotors of synchronous machines slow every frequency change. Solar and batteries have no natural inertia.
@Speed of a frequency fall
where: H = inertia constant (s) ; S = rating of the running machines ; \Delta P = power that was lost ; f_0 = 60 Hz
@Droop
where: R = droop, usually 0.04 to 0.05
**LVRT** (low-voltage ride-through): plants must stay connected during a short voltage dip. **Curtailment** throws energy away when the grid can't take it.
@Curtailment
Remedies: storage, flexible plants, more lines between islands, demand response, good **forecasts**, and spreading plants over a large area.

# 7.6 Microgrids and net metering
A **microgrid** has its own sources, storage and control, and can leave the main grid (**islanding on purpose**). It helps islands and disaster areas.
@Export credit
where: E_{in},\ E_{out} = energy from and to the grid ; p_{gen} = blended generation cost

tip: Key ideas
- MPPT, dc link, inverter, filter, grid.
- Grid-following needs a grid; grid-forming makes one.
- Less inertia: faster frequency changes.
- Reactive power controls the voltage.

trap:
- Rms and peak of the grid voltage.
- An inverter that is full with P has no room for Q.
- Export valued at the retail price.
""", r"""
What does the PLL of an inverter do? :: It follows the phase of the grid :: It stores energy :: It cools the panels :: It cleans the panels :: Phase-locked loop.
Which inverter can start and hold a microgrid alone? :: Grid-forming :: Grid-following :: Rectifier :: PWM charger :: It sets voltage and frequency.
In perturb and observe, when the power falls after a step, the controller :: goes back the other way :: goes on :: stops for the day :: opens the breaker :: Climbing a hill.
What causes the duck curve? :: Much solar power at noon and none in the evening :: Wind at night :: Broken meters :: Constant load :: Steep evening ramp.
Why does the frequency fall faster in a grid with much solar? :: Less rotating inertia :: Panels are blue :: Lower voltage :: More lines :: Fewer synchronous machines.
What does LVRT mean? :: Staying connected during a short voltage dip :: Low voltage repair time :: Long voltage rise test :: Load value rating table :: Low-voltage ride-through.
What is curtailment? :: Energy that could be made but is not taken :: Night output :: Battery losses :: Theft :: The grid is full.
A solar plant at the end of a weak line can cause :: a voltage rise :: a lower frequency only :: more inertia :: less sunlight :: Power flows back.
Which filter is usual at the output of a grid inverter? :: LCL :: RC only :: Crystal :: Cavity :: It removes the switching ripple.
What does a DFIG wind turbine connect directly to the grid? :: The stator :: The rotor :: The blades :: The dc link :: The rotor goes through a converter.
How can an inverter help lower a high voltage? :: By taking reactive power :: By giving more real power :: By raising the THD :: By turning off the PLL :: Negative Q.
What does THD of the current describe? :: Its harmonics :: Its phase only :: Its dc part :: Its cost :: Below about 5%.
A microgrid is able to :: work without the main grid :: work without any source :: replace all meters :: run only at night :: Islanding on purpose.
Why does spreading wind and solar plants over a large area help? :: Their ups and downs smooth each other :: It makes the wind stronger :: It saves permits :: It lowers the voltage :: Geographic diversity.
The dc link of a 230 V single-phase full-bridge inverter should be above about :: 325 V :: 230 V :: 115 V :: 48 V :: The peak of the sine.
""")
@c.t(7)
def p3(r):
    P_, V, pf = r.choice([10, 20, 50, 100, 500, 1000]), r.choice([230, 400, 480, 13200]), r.choice([1, .95, .9]); v = P_ * 1e3 / math.sqrt(3) / V / pf; return N(r"A ‹P_› kW three-phase inverter feeds a ‹cm(V)› V grid with a power factor of ‹pf›. Find the line current.", v, [P_ * 1e3 / V / pf, P_ * 1e3 / 3 / V / pf, v / 2, v * 3], "A", r"\(\frac{‹P_›\times10^3}{\sqrt3(‹V›)(‹pf›)}=\)‹ANS›.")
@c.t(7)
def qinv(r):
    S, f = r.choice([10, 20, 50, 100, 500]), r.choice([.6, .8, .9, .95, .28]); P_ = S * f; return N(r"A ‹S› kVA inverter gives \(‹P_›\) kW. How much reactive power can it still give?", math.sqrt(S * S - P_ * P_), [S - P_, S + P_ if f < .7 else S * 1.4, P_, math.sqrt(S * S - P_ * P_) / 2], "kvar", r"\(\sqrt{‹S›^2-‹P_›^2}=\)‹ANS›.")
@c.t(7)
def vris(r):
    P_, R, X, Q, V = r.choice([.5, 1, 2, 3, 5]), r.choice([.6, .8, 1.2, 2]), r.choice([.4, .8, 1.5]), r.choice([0, 0, -.3, -.5, -1]), r.choice([13.2, 13.8, 34.5]); v = (P_ * R + Q * X) / V * 1e3
    if v < 15: return vris(r)
    return N(r"A solar plant sends \(‹P_›\) MW ‹'at unity power factor' if Q==0 else f'and takes {-Q} Mvar'› through a feeder of \(R=‹R›\ \Omega\) and \(X=‹X›\ \Omega\) at ‹V› kV. Estimate the voltage rise.", v, [(P_ * X + Q * R) / V * 1e3 if X != R and P_ * X + Q * R > 0 else v * 2, (P_ * R + abs(Q) * X) / V * 1e3 if Q else v / 2, P_ * (R + X) / V * 1e3, v / 3], "V", r"\(\frac{‹P_›(‹R›)‹'' if Q==0 else '-'+str(-Q)+'('+str(X)+')'›}{‹V›}\times10^3=\)‹ANS›.")
@c.t(7)
def rmp(r):
    a, b, t = r.choice([4000, 5000, 6000]), r.choice([9000, 10000, 11000]), r.choice([2, 3, 4]); return N(r"The net load of a grid rises from ‹cm(a)› MW at 3 p.m. to ‹cm(b)› MW at ‹3+t› p.m. Find the average ramp.", (b - a) / t / 60, [(b - a) / t, b / t / 60, (b - a) / 60, (b - a) / t / 30], "MW/min", r"\(\frac{‹b›-‹a›}{‹t›(60)}=\)‹ANS›.")
@c.t(7)
def rocof(r):
    H, S, d_ = r.choice([2, 3, 4, 5, 6]), r.choice([5, 8, 10, 15]), r.choice([150, 300, 600, 900]); v = 60 * d_ / 2 / H / (S * 1e3); return N(r"The running machines of a 60 Hz grid have ‹S› GVA with an inertia constant of ‹H› s. A ‹d_› MW plant fails. How fast does the frequency start to fall?", v, [2 * v, v / 60, v / 2, v * H if H > 2 else v * 5], "Hz/s", r"\(\frac{60(‹d_›)}{2(‹H›)(‹S*1e3›)}=\)‹ANS›.")
@c.t(7)
def drp(r):
    P_, R, d_ = r.choice([50, 100, 200, 300]), r.choice([.03, .04, .05]), r.choice([.1, .2, .3, .5]); v = d_ / 60 / R * P_; return N(r"A ‹P_› MW battery has a droop of ‹R*100›%. The frequency falls by \(‹d_›\) Hz from 60 Hz. How much more power does it give?", v, [d_ / R * P_ / 100, d_ / 60 * P_, v / 2, v * 2], "MW", r"\(\frac{‹d_›/60}{‹R›}(‹P_›)=\)‹ANS›.")
@c.t(7)
def nmb(r):
    a, b, p, g = r.choice([150, 200, 300, 400]), r.choice([80, 120, 150, 200, 250]), r.choice([11, 12, 13]), r.choice([5, 5.5, 6, 6.5, 7]); return N(r"A net-metered home takes ‹a› kWh from the grid at ₱‹p› and sends ‹b› kWh back at ₱\(‹g›\) in one month. Find the energy part of its bill.", a * p - b * g, [(a - b) * p if a != b else a * p, a * p, a * p + b * g, (a * p - b * g) / 2], "pesos", r"\(‹a›(‹p›)-‹b›(‹g›)=\)‹ANS›.") if abs(a * p - b * g) > 150 else nmb(r)
@c.t(7)
def modi(r):
    V, d_ = r.choice([120, 220, 230, 240]), r.choice([350, 380, 390, 400]); k = r.random() < .5; return N(r"A full-bridge inverter makes ‹V› V rms from a dc link of ‹d_› V. Find its modulation index.", V * math.sqrt(2) / d_, [V / d_, V * math.sqrt(2) / d_ / 2, d_ / V / math.sqrt(2) - .25, 1 - V * math.sqrt(2) / d_ + .02], "", r"\(\frac{‹V›\sqrt2}{‹d_›}=\)‹ANS›.") if V * math.sqrt(2) < d_ else modi(r)
@c.t(7)
def bst(r):
    a, d_ = r.choice([150, 200, 240, 250, 300]), r.choice([350, 380, 390, 400]); return N(r"The panels give ‹a› V at their best point. A boost stage makes ‹d_› V for the dc link. Find its duty cycle.", 1 - a / d_, [a / d_, d_ / a - 1 if abs(d_ / a - 1 - (1 - a / d_)) > .05 else .9, (1 - a / d_) / 2, a / (a + d_)], "", r"\(1-\frac{‹a›}{‹d_›}=\)‹ANS›.")
@c.t(7)
def crtl(r):
    P_, cf, x = r.choice([20, 50, 100, 150]), r.choice([18, 20, 30, 35]), r.choice([3, 5, 8, 10, 12]); E = P_ * 8.76 * cf / 100; p = r.choice([4, 5, 6]); return N(r"A ‹P_› MW plant could work with a capacity factor of ‹cf›%. The grid curtails ‹x›% of this energy. Find the lost income of a year at ₱‹p› per kWh, in million pesos.", E * x / 100 * p, [E * p, E * x / 100, E * x / 100 * p / 2, E * x / 100 * p * 2], "million\\ pesos", r"\(E=‹P_›(8760)(‹cf/100›)=‹E*1e3›\ \mathrm{MWh}\). \(‹E*1e6›(‹x/100›)(‹p›)=\)‹ANS›.")
c.cases(7, "What is the best remedy: {}?", {"Battery storage": "too much solar at noon, too little power at 7 p.m.", "Reactive power control": "the voltage at the end of the feeder is too high at noon", "Grid-forming inverter": "an island must run with only solar and batteries", "Anti-islanding protection": "a roof system must not feed a line that is under repair", "Forecasting": "the operator is surprised by clouds"}, "The best remedy: {k}.")

c.module(8, "Economics and the Renewable Energy Act (RA 9513)", "Economics & RA 9513", "RA 9513 (Renewable Energy Act of 2008); open notes on engineering economy", r"""
Compute payback, NPV, LCOE and annual cost
Compare projects with loans and rising prices
Explain the policy tools of RA 9513
List the incentives and the agencies
""", r"""
Simple payback :: t=\frac{\text{investment}}{\text{net saving per year}}
Present worth of a yearly amount :: PV=A\,\frac{(1+i)^n-1}{i(1+i)^n}
Capital recovery factor :: CRF=\frac{i(1+i)^n}{(1+i)^n-1}
Levelized cost of energy :: LCOE=\frac{I\cdot CRF+O\&M+F}{E}
Net present value :: NPV=-I+\sum\frac{A_t}{(1+i)^t}
Energy with ageing panels :: E_t=E_1(1-d)^{t-1}
Price with inflation :: p_t=p_0(1+e)^t
Avoided emissions :: m=E\cdot EF
Government share :: T:1% of the gross income; 1.5% for geothermal; none for small communal projects up to 100 kW
Income tax holiday :: T:The first 7 years of commercial work; then a 10% corporate tax rate
""", r"""
# 8.1 The time value of money
Renewable plants cost much at the start and little later, so the **interest rate** decides much.
@Simple payback
It ignores interest and everything after the payback time. Use it only for a first look.
@Present worth of a yearly amount
@Net present value
where: I = investment ; A_t = net income of year t ; i = discount rate. A project is good when the NPV is above zero. The **IRR** is the rate that makes the NPV zero.
@Capital recovery factor

# 8.2 Levelized cost of energy
@Levelized cost of energy
where: I = investment ; O\&M = running cost a year ; F = fuel a year ; E = energy a year
ex: a solar farm
₱40 million for 1 MWp, 1.4 GWh a year, O&M ₱0.6 million, 25 years at 8%.
$ CRF&=\frac{0.08(1.08)^{25}}{(1.08)^{25}-1}=0.0937
$ LCOE&=\frac{40(0.0937)+0.6}{1.4}=3.11
ans: ₱3.11 per kWh
**Grid parity** means that the LCOE is as low as the price of grid power. LCOE does not show **when** the energy comes, so storage or backup costs must be added for a fair comparison.
@Energy with ageing panels
where: d = loss a year, about 0.4 to 0.7%
@Price with inflation
where: e = price growth a year

# 8.3 RA 9513
The **Renewable Energy Act of 2008** wants faster use of renewable energy, less import of fuel, and less pollution.
!policy | Policy tools of RA 9513. | 600
| Tool | Meaning
| **RPS** (renewable portfolio standard) | suppliers must take a minimum part from renewable sources
| **FiT** (feed-in tariff) | a fixed price for each kWh for a number of years
| **Net metering** | homes and firms up to 100 kW send extra power to the grid
| **Green energy option** | users may choose renewable power
| RE market, **REC** | certificates, one for each MWh, that prove the source
| Priority dispatch | variable renewable plants go first
| Green energy auction (GEAP) | DOE auctions that set prices for new plants
These offices share the work:
| Agency | Job
| **DOE** | policy, service contracts, targets
| **ERC** | tariffs, net-metering rules, licenses
| **NREB** (board) | advises, sets RPS rules with the DOE
| NGCP | runs the transmission grid
| DENR | environmental permits (ECC)
| NCIP | consent of indigenous peoples
| BOI | registration for incentives

# 8.4 Incentives
@Income tax holiday
- **Duty-free import** of equipment for the first 10 years.
- **Zero-rated VAT** on sales of renewable power.
- Loss carry-over for 7 years, faster depreciation, a low realty tax rate on equipment.
- Tax-free sale of **carbon credits**.
@Government share
The state owns natural resources, so developers need a **service contract** (or operating contract) with the DOE. Rules on foreign ownership were opened for solar, wind, hydro and ocean energy in 2022 by a change of the implementing rules. Tax details can change with later laws such as CREATE, so check the current text.

# 8.5 Steps of a project
1. Resource data and site. 2. Feasibility study. 3. DOE contract.
4. Land, ECC, LGU and community consent. 5. Grid impact study.
6. Financing and power contract. 7. Building and tests. 8. ERC license and commercial work.
@Avoided emissions

tip: Key ideas
- LCOE: all costs over all energy, with interest.
- NPV above zero: accept.
- RPS sets a share, FiT sets a price, net metering serves small users.
- 7 years tax holiday, then 10%.

trap:
- Simple payback for long projects.
- Forgetting inverter replacement after 10 to 15 years.
- Export and self-use valued the same.
- Old tax numbers.
""", r"""
Which law is the Renewable Energy Act of 2008? :: RA 9513 :: RA 9136 :: RA 9292 :: RA 11285 :: RA 9136 is EPIRA.
What does a feed-in tariff give? :: A fixed price for each kWh for some years :: Free panels :: A tax on wind :: A loan :: FiT.
What does the renewable portfolio standard ask for? :: A minimum share of renewable energy from suppliers :: Solar on each roof :: A maximum price :: Free electricity :: RPS.
Which agency makes the net-metering rules and tariffs? :: ERC :: DOE :: DENR :: NTC :: Energy Regulatory Commission.
How long is the income tax holiday under RA 9513? :: 7 years :: 3 years :: 15 years :: 25 years :: From commercial work.
What tax rate follows the income tax holiday in RA 9513? :: 10% :: 25% :: 30% :: 5% :: Corporate tax for RE developers.
The government share of the gross income is usually :: 1% :: 5% :: 10% :: 20% :: 1.5% for geothermal.
What does one renewable energy certificate stand for? :: 1 MWh of renewable energy :: 1 kW of panels :: 1 tonne of coal :: 1 year of work :: REC.
A project is worth doing when its NPV is :: above zero :: below zero :: equal to its cost :: negative and rising :: At the chosen rate.
What does LCOE show? :: The average cost of one kWh over the life :: The price of coal :: The peak power :: The tax rate :: With interest.
What is grid parity? :: Own power costs the same as grid power :: Equal voltage :: Equal phase :: Full batteries :: LCOE = grid price.
Which document covers effects on the environment? :: ECC from the DENR :: REC :: FiT certificate :: Station license :: Environmental compliance certificate.
Simple payback does not count :: interest and the later years :: the investment :: the saving :: the first year :: Only a first look.
A higher interest rate makes the LCOE of solar :: higher :: lower :: unchanged :: zero :: Most of the cost is at the start.
The IRR is the rate at which :: the NPV is zero :: the payback is one year :: the energy is highest :: taxes start :: Internal rate of return.
""")
@c.t(8)
def pbk(r):
    k_, c_, e, p, o = r.choice([3, 5, 8, 10]), r.choice([45, 50, 55, 60]), r.choice([1300, 1350, 1400]), r.choice([10, 11, 12]), r.choice([0, 0, 5, 10]); I_ = k_ * c_; S = k_ * e * p / 1e3 - o * k_ / 10; return N(r"A ‹k_› kWp roof system costs ₱‹I_›,000. It makes ‹cm(e)› kWh a year for each kWp, all used at home at ₱‹p› per kWh‹'' if o==0 else f', with ₱{int(o*k_*100):,} of yearly upkeep'›. Find the simple payback.", I_ / S, [S / I_ * 10, I_ / S / 2, I_ / S * 1.5, I_ / (e * p / 1e3) if k_ != 1 else 9], "years", r"Net saving: \(‹k_›(‹e›)(‹p›)‹'' if o==0 else '-'+str(int(o*k_*100))›=‹S*1e3›\) pesos a year. \(\frac{‹I_*1e3›}{‹S*1e3›}=\)‹ANS›.")
@c.t(8)
def crfq(r):
    i, n_, I_ = r.choice([6, 7, 8, 9, 10, 12]), r.choice([10, 15, 20, 25]), r.choice([1, 5, 40, 100, 500]); v = crf(i / 100, n_); k = r.random() < .5; return N(r"Find the capital recovery factor for ‹i›% and ‹n_› years.", v, [1 / n_, i / 100, v / 2, v * 1.5], "", r"\(\frac{‹i/100›(‹1+i/100›)^{‹n_›}}{(‹1+i/100›)^{‹n_›}-1}=\)‹ANS›.") if k else N(r"A plant costs ₱‹I_› million. Find the equal yearly payment for ‹n_› years at ‹i›%, in million pesos.", I_ * v, [I_ / n_, I_ * i / 100, I_ * (1 + i / 100) ** n_ / n_, I_ * v / 2], "million\\ pesos", r"\(CRF=‹v›\). \(‹I_›(‹v›)=\)‹ANS›.")
@c.t(8)
def lcoe(r):
    I_, o, E, i, n_, w = r.choice([(40, .6, 1.4, "1 MWp solar farm"), (45, .7, 1.5, "1 MWp solar farm"), (90, 2, 2.8, "1 MW wind turbine"), (100, 2.5, 3, "1 MW wind turbine"), (150, 3, 4.8, "1 MW mini-hydro plant")])[:3] + (r.choice([6, 7, 8, 10]), r.choice([20, 25])) + ("plant",); f = crf(i / 100, n_); v = (I_ * f + o) / E; return N(r"A plant costs ₱‹I_› million and ₱‹o› million a year to run. It makes \(‹E›\) GWh a year. Find the LCOE for ‹n_› years at ‹i›%.", v, [(I_ / n_ + o) / E, I_ * f / E * .9, (I_ * f + o) / E * 1.5, (I_ * i / 100 + o) / E * .6], "pesos/kWh", r"\(CRF=‹f›\). \(\frac{‹I_›(‹f›)+‹o›}{‹E›}=\)‹ANS›.")
@c.t(8)
def npv(r):
    I_, A, i, n_ = r.choice([(200, 30), (250, 40), (400, 55), (500, 75), (300, 28), (600, 60)]) + (r.choice([6, 8, 10]), r.choice([10, 15, 20])); f = 1 / crf(i / 100, n_); v = A * f - I_
    if abs(v) < 12: return npv(r)
    return N(r"A system costs ₱‹I_›,000 and saves ₱‹A›,000 a year for ‹n_› years. Find its net present value at ‹i›%, in thousand pesos.", v, [A * n_ - I_, A * f, -v, v / 2], "thousand\\ pesos", r"\(\frac{1}{CRF}=‹f›\). \(‹A›(‹f›)-‹I_›=\)‹ANS›.")
@c.t(8)
def deg(r):
    E, d_, t = r.choice([1400, 5000, 7000, 14000]), r.choice([.4, .5, .6, .7]), r.choice([10, 15, 20, 25]); v = E * (1 - d_ / 100) ** (t - 1); return N(r"A solar system makes ‹cm(E)› kWh in its first year and loses ‹d_›% each year. Find its energy in year ‹t›.", v, [E * (1 - d_ / 10), E * d_ * t / 100, E * .5, E * (1 - d_ / 100 * t * 3)], "kWh", r"\(‹E›(1-‹round(d_/100,4)›)^{‹t-1›}=\)‹ANS›.")
@c.t(8)
def infl(r):
    p, e, t = r.choice([10, 11, 12, 13]), r.choice([2, 3, 4, 5]), r.choice([5, 10, 15, 20]); return N(r"Electricity costs ₱‹p› per kWh and rises ‹e›% a year. Find the price after ‹t› years.", p * (1 + e / 100) ** t, [p * (1 + e / 100 * t) * .9, p * (1 + e / 100) ** (2 * t), p, p * (1 + e / 100) ** t * 1.4], "pesos", r"\(‹p›(‹1+e/100›)^{‹t›}=\)‹ANS›.")
@c.t(8)
def govs(r):
    P_, p, (n_, s, cf) = r.choice([10, 20, 50, 100]), r.choice([4, 5, 6]), r.choice([("wind", 1, 30), ("wind", 1, 35), ("solar", 1, 18), ("solar", 1, 20), ("hydro", 1, 45), ("hydro", 1, 50), ("geothermal", 1.5, 75), ("geothermal", 1.5, 85)]); E = P_ * 8.76 * cf / 100; v = E * p * s / 100; return N(r"A ‹P_› MW ‹n_› plant sells \(‹E›\) GWh a year at ₱‹p› per kWh. Find the government share under RA 9513, in million pesos.", v, [E * p / 100 * (1.5 if s == 1 else 1), E * p / 10, v / 2, v * 5], "million\\ pesos", r"Income: \(‹E›(‹p›)=‹E*p›\) million pesos. The share of ‹n_› is ‹s›%: ‹ANS›.")
@c.t(8)
def rps(r):
    E, a, s = r.choice([500, 1000, 2000, 5000]), r.choice([10, 15, 20, 25, 35]), r.choice([.4, .5, .6, .8]); h = round(E * a / 100 * s); v = E * a // 100 - h; return I(r"A supplier sells ‹cm(E)› GWh a year. Suppose its RPS share is ‹a›%, and it already has ‹cm(h)› GWh of renewable energy. How much is missing?", v, [E * a // 100, h, v * 2 if v * 2 != h else v * 3], "GWh", r"‹cm(E)› × ‹a/100› = ‹cm(E*a//100)› GWh. ‹cm(E*a//100)› − ‹cm(h)› = ‹ANS›.")
c.cases(8, "Which tool of RA 9513 is this: {}?", {"Net metering": "a bakery with 40 kWp sends its extra power to the utility|a home gets a peso credit for its export", "Feed-in tariff": "a wind farm gets a fixed price for 20 years", "Renewable portfolio standard": "each utility must buy a minimum share of renewable energy", "Green energy option": "a mall chooses a supplier with only renewable power", "Income tax holiday": "a new plant pays no income tax for its first seven years"}, "It is the {k}.")
c.cases(8, "Which agency is in charge: {}?", {"DOE": "a company wants a wind energy service contract", "ERC": "a utility and a customer disagree on the net-metering price", "DENR": "a hydro project needs an environmental compliance certificate", "NGCP": "a solar farm needs a study of its connection to the transmission grid", "NCIP": "the project lies on ancestral land"}, "It is the {k}.")

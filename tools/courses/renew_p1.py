from renew_core import *

c.module(1, "Energy resources and sustainability", "Energy & sustainability", "Open course notes on energy and environment; DOE overviews", r"""
Convert energy units and compute electricity use
Compare renewable and non-renewable sources
Use capacity factor and emission factors
Explain energy payback and sustainability
""", r"""
Energy and power :: E=P\,t
Unit conversions :: 1\ \mathrm{kWh}=3.6\ \mathrm{MJ},\quad 1\ \mathrm{toe}=41.87\ \mathrm{GJ}
Efficiency of a chain :: \eta=\eta_1\eta_2\eta_3\cdots
Capacity factor :: CF=\frac{E_{year}}{P_{rated}\,8760}
Emissions :: m_{CO_2}=E\times EF
Fuel for a thermal plant :: m=\frac{E}{\eta\,HV}
Growth of demand :: E_n=E_0(1+g)^n
Doubling time :: t_2\approx\frac{70}{g(\%)}
Energy payback time :: EPBT=\frac{E_{embodied}}{E_{year}}
Years left of a reserve :: R/P=\frac{\text{reserves}}{\text{production per year}}
""", r"""
# 1.1 Energy and power
**Energy** is the ability to do work (joule, kWh). **Power** is energy for each second (watt).
@Energy and power
@Unit conversions
where: \mathrm{toe} = tonne of oil equivalent
**Primary energy** is what nature gives (coal, sunlight, wind). **Final energy** is what the user buys. Losses in between multiply:
@Efficiency of a chain

# 1.2 Sources
| Source | Renewable | Gives power
| **Solar** | yes | only by day, changes with clouds (**variable**)
| **Wind** | yes | variable
| **Hydro** | yes | on demand with a dam
| **Geothermal** | yes, if managed well | day and night (**baseload**)
| **Biomass** | yes, if replanted | on demand
| Ocean (tides, waves, OTEC) | yes | tides are predictable
| Coal, oil, natural gas | no | on demand
| Nuclear fission | no (uranium) | baseload, low CO₂
The **Philippines** lies on the Ring of Fire and is among the largest geothermal producers of the world. It also has strong sun (about 4.5 to 5.5 kWh/m² a day), good wind in Ilocos, Rizal, Mindoro and the Visayas, many rivers, and farm waste.
!flow | From primary energy to useful energy. | 620

# 1.3 How much does a plant give?
@Capacity factor
where: E_{year} = energy in one year ; P_{rated} = rated power ; 8760 = hours in a year
| Plant | Usual capacity factor
| Solar PV | 15 to 22%
| Wind on land | 25 to 40%
| Hydro | 30 to 60%
| Geothermal | 70 to 90%
| Coal | 50 to 80%
ex: a solar farm
50 MW with a capacity factor of 18%.
$ E&=50(8760)(0.18)=78\,840\ \mathrm{MWh}
ans: 78.8 GWh a year, enough for about 33,000 homes with 200 kWh a month

# 1.4 Fuel and emissions
@Fuel for a thermal plant
where: \eta = plant efficiency ; HV = heating value of the fuel (coal: about 20 to 27 MJ/kg)
@Emissions
where: EF = emission factor, about 0.9 to 1.0 kg/kWh for coal, 0.4 for a gas plant
Life-cycle emissions (building, running and removing) are about 40 g/kWh for solar, 11 g/kWh for wind, 820 g/kWh for coal.
**Greenhouse gases** (CO₂, CH₄, N₂O) hold heat in the air. **Mitigation** means fewer emissions; **adaptation** means living with the changes, such as stronger typhoons.

# 1.5 Growth and limits
@Growth of demand
@Doubling time
where: g = growth in percent a year
@Years left of a reserve
**Sustainable development** meets the needs of today without harm to the needs of future people. It has three parts: **people, planet, profit** (social, environmental, economic).
@Energy payback time
A solar panel gives back the energy of its production in about 1 to 2 years and works for 25 or more.
**Energy efficiency comes first:** the cheapest kWh is the one that you don't use. RA 11285 is the Energy Efficiency and Conservation Act.

tip: Key ideas
- kW is power, kWh is energy.
- Capacity factor compares real energy with full-time full power.
- Multiply the efficiencies of a chain.

trap:
- Writing kW per hour for energy.
- Rated power taken as average power.
- Calling all low-carbon sources renewable.
""", r"""
Which is a unit of energy? :: kWh :: kW :: W/m² :: volt :: Power × time.
Which source gives steady power day and night? :: Geothermal :: Solar PV :: Wind :: Waves :: Baseload.
Why is the Philippines rich in geothermal energy? :: It lies on the Pacific Ring of Fire :: It has a long coast :: It has much coal :: It is close to the pole :: Volcanoes.
The capacity factor compares real yearly energy with :: full rated power for the whole year :: the peak demand :: the energy of coal :: the battery size :: 8760 hours.
Which source has the lowest usual capacity factor? :: Solar PV :: Geothermal :: Nuclear :: Coal :: No sun at night.
Which is a greenhouse gas? :: Methane :: Oxygen :: Nitrogen :: Argon :: CH₄.
What does energy payback time mean? :: The time to give back the energy used to make it :: The time to pay the loan :: The warranty :: The time to charge a battery :: For PV about 1 to 2 years.
Which source is low in carbon but not renewable? :: Nuclear fission :: Wind :: Hydro :: Biomass :: Uranium is mined.
A demand that grows 7% a year doubles in about :: 10 years :: 7 years :: 70 years :: 14 years :: 70/7.
Sustainable development has three parts: :: social, environmental, economic :: solar, wind, hydro :: past, present, future :: coal, oil, gas :: People, planet, profit.
Lowering emissions is called :: mitigation :: adaptation :: combustion :: metering :: Building sea walls is adaptation.
Variable renewable energy means that the output :: changes with the weather :: is always zero :: can be set at will :: grows each year :: Sun and wind.
What is primary energy? :: Energy as found in nature :: Energy at the socket :: Energy in a lamp :: Energy lost :: Before any change of form.
Which law is about energy efficiency and conservation in the Philippines? :: RA 11285 :: RA 9513 :: RA 9292 :: RA 8370 :: 2019.
The cheapest unit of energy is usually :: the one that is not used :: from diesel :: from batteries :: from hydrogen :: Efficiency first.
""")
@c.t(1)
def enq(r):
    p, h, d_, t = r.choice([10, 60, 100, 500, 800, 1000, 1500]), r.choice([1, 2, 4, 5, 8, 10]), r.choice([30, 30, 365]), r.choice([10, 11, 12, 13]); v = p * h * d_ / 1e3; k = r.random() < .5; return N(r"A ‹p› W appliance works ‹h› h a day. Find its energy in ‹d_› days.", v, [p * h / 1e3 * 7, p * d_ / 1e3, v * 2, v / 2], "kWh", r"\(\frac{‹p›(‹h›)(‹d_›)}{1000}=\)‹ANS›.") if k else N(r"A ‹p› W appliance works ‹h› h a day. Find its cost in ‹d_› days at ₱‹t› per kWh.", v * t, [v, v * t * 2, v * t / 2, p * h * t / 1e3 * 7], "pesos", r"\(\frac{‹p›(‹h›)(‹d_›)}{1000}=‹v›\ \mathrm{kWh}\). \(‹v›(‹t›)=\)‹ANS›.")
@c.t(1)
def cfq(r):
    (n_, a, b), P_ = r.choice([("solar farm", 15, 22), ("wind farm", 25, 40), ("geothermal plant", 70, 90), ("hydro plant", 30, 60), ("coal plant", 50, 80)]), r.choice([2, 5, 10, 20, 50, 100, 150]); cf = r.randint(a, b); E = P_ * 8.76 * cf / 100; k = r.random() < .5; return N(r"A ‹P_› MW ‹n_› has a capacity factor of ‹cf›%. Find its energy in one year.", E, [P_ * 8.76, E / 2, P_ * cf / 100 * 10, E * 1.5], "GWh", r"\(‹P_›(8760)(‹cf/100›)=‹E*1e3›\ \mathrm{MWh}\). This is ‹ANS›.") if k else N(r"A ‹P_› MW ‹n_› gives \(‹E›\) GWh in one year. Find its capacity factor.", cf, [cf / 2, 100 - cf, cf * 1.4, E / P_], r"\%", r"\(\frac{‹E›\times10^3}{‹P_›(8760)}\times100=\)‹ANS›.")
@c.t(1)
def co2(r):
    E, (n_, e) = r.choice([150, 200, 300, 500, 1000, 5000, 20000]), r.choice([("coal", .95), ("coal", .9), ("gas", .4), ("the grid", .7), ("diesel", .75)]); return N(r"A solar system makes ‹cm(E)› kWh, which replaces power from ‹n_› (‹e› kg CO₂ for each kWh). How much CO₂ is saved?", E * e / 1e3, [E / e / 1e3, E * e / 1e2, E * e / 2e3, E / 1e3 * 2], "tonnes", r"\(‹E›(‹e›)=‹E*e›\ \mathrm{kg}\). This is ‹ANS›.")
@c.t(1)
def fuel(r):
    P_, e, h = r.choice([100, 150, 300, 600]), r.choice([33, 35, 38, 40, 42]), r.choice([20, 22, 24, 26]); v = P_ * 86400 / (e / 100) / h / 1e3; return N(r"A ‹P_› MW coal plant with an efficiency of ‹e›% runs for 24 h at full power. The coal gives ‹h› MJ/kg. How much coal does it burn?", v, [v * e / 100, v * (e / 100) ** 2, v / 24 * 10, v * 2], "tonnes", r"\(E=‹P_›(86\,400)=‹P_*86400›\ \mathrm{MJ}\). \(\frac{‹P_*86400›}{‹e/100›(‹h›)}=‹v*1e3›\ \mathrm{kg}\). This is ‹ANS›.")
@c.t(1)
def grw(r):
    E, g, n_ = r.choice([50, 80, 100, 110, 200]), r.choice([2, 3, 4, 5, 6, 7]), r.choice([5, 10, 15, 20]); k = r.random() < .6; return N(r"The demand of a country is ‹E› TWh and grows ‹g›% a year. Find the demand after ‹n_› years.", E * (1 + g / 100) ** n_, [E * (1 + g * n_ / 100) * .93, E * (1 + g / 100) ** (n_ - 1) * .9, E * (1 + g / 100) ** (2 * n_), E + g * n_ / 4], "TWh", r"\(‹E›(‹1+g/100›)^{‹n_›}=\)‹ANS›.") if k else N(r"Demand grows ‹g›% a year. In about how many years does it double (rule of 70)?", 70 / g, [100 / g, 35 / g, 7 * g if abs(7 * g - 70 / g) > 2 else 90, 200 / g], "years", r"\(\frac{70}{‹g›}=\)‹ANS›.")
@c.t(1)
def chn(r):
    a, b, d_ = r.choice([35, 38, 42, 55]), r.choice([88, 90, 92, 95]), r.choice([25, 60, 85, 90]); v = a * b * d_ / 1e4; return N(r"A power plant has an efficiency of ‹a›%, the grid ‹b›% and an appliance ‹d_›%. Find the efficiency from the fuel to the useful energy.", v, [(a + b + d_) / 3, min(a, d_), a * b / 100, v / 2], r"\%", r"\(‹a/100›(‹b/100›)(‹d_/100›)=‹v/100›\). In percent, this is ‹ANS›.")
@c.t(1)
def epb(r):
    P_, e, y = r.choice([1, 3, 5, 10]), r.choice([1500, 1800, 2000, 2500]), r.choice([1200, 1300, 1400, 1500]); k = r.random() < .5; L_ = r.choice([20, 25, 30]); v = e / y; return N(r"It takes ‹e› kWh to make 1 kW of solar panels, and 1 kW gives ‹y› kWh a year. Find the energy payback time.", v, [y / e, v * 2, v / 2, v * 3], "years", r"\(\frac{‹e›}{‹y›}=\)‹ANS›.") if k else N(r"It takes ‹e› kWh to make 1 kW of solar panels, and 1 kW gives ‹y› kWh a year for ‹L_› years. How many times does it return the energy that was used?", y * L_ / e, [e / y, L_ / 2, y * L_ / e / 2, y * L_ / e * 1.6], "times", r"\(\frac{‹y›(‹L_›)}{‹e›}=\)‹ANS›.")
@c.t(1)
def mj(r):
    k = r.choice([0, 1, 2]); a = r.choice([2, 5, 10, 25, 50, 120, 300]); return [N(r"Change ‹a› kWh to megajoules.", 3.6 * a, [a / 3.6, a * 1e3 / 860, 36 * a, .36 * a], "MJ", r"\(‹a›(3.6)=\)‹ANS›."), N(r"Change ‹a› toe to gigajoules (1 toe = 41.87 GJ).", 41.87 * a, [a / 41.87 * 100, 3.6 * a, 4.187 * a, 41.87 * a * 2], "GJ", r"\(‹a›(41.87)=\)‹ANS›."), N(r"Change ‹a› MJ to kilowatt-hours.", a / 3.6, [a * 3.6, a / 36, a / 7.2, a], "kWh", r"\(\frac{‹a›}{3.6}=\)‹ANS›.")][k]
c.cases(1, "Which source fits: {}?", {"Geothermal": "hot steam from the ground near a volcano gives power day and night", "Hydro": "water behind a dam is released at the evening peak", "Biomass": "a sugar mill burns bagasse", "Solar PV": "a school roof makes power during class hours", "Wind": "tall towers on a windy coast in Ilocos"}, "It is {k}.")

c.module(2, "Solar PV cells and modules", "PV cells & modules", "Open course notes on photovoltaics; module data sheets", r"""
Use irradiance, irradiation and peak sun hours
Read the I-V curve and data sheet of a module
Correct voltage and power for temperature
Explain shading, bypass diodes and tilt
""", r"""
Efficiency of a module :: \eta=\frac{P_{mp}}{G\,A}
Fill factor :: FF=\frac{V_{mp}I_{mp}}{V_{oc}I_{sc}}
Peak sun hours :: PSH=\frac{H\ (\mathrm{kWh/m^2})}{1\ \mathrm{kW/m^2}}
Cell temperature :: T_c=T_a+\frac{NOCT-20}{800}G
Power at another temperature :: P=P_{STC}\,\frac{G}{1000}\left[1+\gamma(T_c-25)\right]
Open-circuit voltage at another temperature :: V_{oc}=V_{oc,STC}\left[1+\beta(T_c-25)\right]
Current of a cell :: I=I_L-I_0\left(e^{V/nV_T}-1\right)
Declination :: \delta=23.45^\circ\sin\left(\frac{360}{365}(284+N)\right)
Height of the sun at noon :: \alpha=90^\circ-|\phi-\delta|
Best tilt for the whole year :: \beta_{tilt}\approx\text{latitude}
""", r"""
# 2.1 Sunlight
Outside the atmosphere the sun gives about 1361 W/m². On the ground at clear noon it is about **1000 W/m²**.
- **Irradiance** G is power (W/m²). **Irradiation** H is energy (kWh/m² in a day).
- **Direct** light comes straight from the sun, **diffuse** light from the sky. Panels use both.
@Peak sun hours
A place with 5 kWh/m² a day has 5 **peak sun hours**: the same energy as 5 hours of full sun.
**AM1.5** is the standard spectrum: light that crosses 1.5 times the thickness of the atmosphere.

# 2.2 The cell
Light with enough energy frees electrons in a PN junction (**photovoltaic effect**). A silicon cell gives about 0.6 V when open and 0.5 V at its best point.
@Current of a cell
where: I_L = current made by light ; I_0 = saturation current ; nV_T = about 0.026 to 0.04 V
| Technology | Module efficiency | Note
| **Monocrystalline** | 20 to 24% | black, most used now
| Polycrystalline | 15 to 18% | blue, older
| Thin film (CdTe, CIGS) | 12 to 19% | better in heat, needs more area
| **TOPCon, HJT** | 22 to 25% | newer n-type cells, less loss in heat
| Bifacial | plus 5 to 20% energy | uses light from behind

# 2.3 The I-V curve
!ivt | I-V curves for different light and temperature. | 620
@Fill factor
@Efficiency of a module
where: A = module area (m²) ; G = 1000 W/m² at STC
**STC** (standard test conditions): 1000 W/m², cell at 25 °C, AM1.5. The **watt-peak** (Wp) is the power at STC.
- **Light** changes mostly the **current**.
- **Heat** lowers mostly the **voltage**.

# 2.4 Temperature
@Cell temperature
where: T_a = air temperature ; NOCT = 42 to 47 °C, from the data sheet
@Power at another temperature
where: \gamma = power coefficient, −0.3 to −0.4% per °C (write it as −0.0035)
@Open-circuit voltage at another temperature
where: \beta = voltage coefficient, about −0.27% per °C
**Cold** gives the **highest voltage**: use the coldest morning to check the inverter limit.
ex: a hot roof in Manila
400 Wp, γ = −0.35%/°C, NOCT 45 °C, air 33 °C, G = 900 W/m².
$ T_c&=33+\frac{25}{800}(900)=61.1\ ^\circ\mathrm C
$ P&=400(0.9)[1-0.0035(36.1)]=314.5\ \mathrm W
ans: 314 W of the 400 W on the label

# 2.5 Shade
Cells in series carry the same current, so one shaded cell limits all of them and can get hot (**hot spot**). **Bypass diodes**, usually three in a module, lead the current around the shaded part. **Half-cut cells** lose less.
Even a small shadow from a cable or a bird dropping can cost much power.

# 2.6 The path of the sun
@Declination
where: N = day of the year (1 to 365)
@Height of the sun at noon
where: \phi = latitude (Manila: 14.6° N)
@Best tilt for the whole year
In the Philippines panels face **south** with a tilt of 10 to 15°. At least about 10° lets rain wash them.

tip: Key ideas
- Light → current. Heat → lower voltage.
- STC is a laboratory value; roofs are hotter.
- Peak sun hours = kWh/m² per day.
- Bypass diodes against shade.

trap:
- Using air temperature in place of cell temperature.
- Forgetting the minus sign of γ.
- Percent and fraction mixed up.
- Panels lying flat: dirt and water stay.
""", r"""
Standard test conditions use a cell temperature of :: 25 °C :: 0 °C :: 45 °C :: 60 °C :: And 1000 W/m².
When a solar panel gets hotter, its power :: falls :: rises :: stays the same :: doubles :: The voltage falls.
More light on a panel mostly raises its :: current :: voltage :: resistance :: temperature coefficient :: I_sc follows G.
What does a bypass diode do? :: It leads current around shaded cells :: It charges the battery :: It changes dc to ac :: It cools the cell :: Against hot spots.
A place with 5.2 kWh/m² per day has how many peak sun hours? :: 5.2 :: 24 :: 12 :: 0.52 :: Same number.
Which way should fixed panels face in the Philippines? :: South :: North :: West :: Down :: Northern hemisphere.
A silicon cell has an open-circuit voltage of about :: 0.6 V :: 12 V :: 1.5 V :: 5 V :: So 60 to 144 cells are joined.
Which weather gives the highest module voltage? :: Cold and sunny :: Hot and sunny :: Warm night :: Rain at 35 °C :: Check the inverter limit.
What does NOCT describe? :: The cell temperature in normal outdoor work :: The night output :: The number of cells :: The noise :: 800 W/m², 20 °C air, light wind.
Which module can use light from its rear side? :: Bifacial :: Half-cut :: Thin film only :: Polycrystalline :: Good on white ground.
The part of sunlight that comes from the sky and not straight from the sun is :: diffuse :: direct :: reflected only :: ultraviolet :: Important on cloudy days.
What does Wp mean? :: Watt-peak, the power at STC :: Water pump :: Weekly power :: Watt for each panel :: From the label.
AM1.5 describes :: the spectrum after 1.5 atmospheres :: the time 1:30 :: a radio band :: the panel thickness :: Standard spectrum.
Why should panels have a tilt of at least about 10°? :: Rain can wash them :: They look better :: To face the moon :: To raise the voltage :: Dirt stays on flat panels.
One shaded cell in a series string without bypass diodes :: limits the current of the whole string :: has no effect :: raises the voltage :: charges the others :: Same current in series.
""")
MD = [(400, 41.5, 12.2, 34.2, 11.7, 1.95), (450, 49.3, 11.6, 41.5, 10.85, 2.17), (550, 49.9, 14, 41.9, 13.13, 2.58), (330, 40.8, 10.2, 33.9, 9.74, 1.7), (600, 52.4, 14.5, 44, 13.64, 2.7), (100, 22.5, 5.9, 18.6, 5.38, .55)]
@c.t(2)
def modq(r):
    P_, voc, isc, vm, im, A = r.choice(MD); k = r.random() < .5; G = r.choice([1000, 1000, 800]); return N(r"A module has \(V_{oc}=‹voc›\) V, \(I_{sc}=‹isc›\) A, \(V_{mp}=‹vm›\) V and \(I_{mp}=‹im›\) A. Find its fill factor.", vm * im / voc / isc, [voc * isc / vm / im - .5, vm / voc * .7, im / isc * .6, vm * im / voc / isc / 2], "", r"\(\frac{‹vm›(‹im›)}{‹voc›(‹isc›)}=\)‹ANS›.") if k else N(r"A ‹P_› Wp module has an area of \(‹A›\ \mathrm{m^2}\). Find its efficiency at STC.", P_ / A / 10, [P_ / A / 20, P_ * A / 100, P_ / A / 10 * 1.4, P_ / 1e3 * 100], r"\%", r"\(\frac{‹P_›}{1000(‹A›)}\times100=\)‹ANS›.")
@c.t(2)
def tcell(r):
    ta, no, G = r.choice([25, 28, 30, 32, 35]), r.choice([42, 44, 45, 47]), r.choice([500, 600, 800, 900, 1000]); return N(r"The air is at ‹ta› °C, the irradiance is ‹G› W/m², and the module has a NOCT of ‹no› °C. Find the cell temperature.", ta + (no - 20) / 800 * G, [ta + no, (no - 20) / 800 * G, ta + (no - 20) / 1000 * G * .8, ta + no / 800 * G], r"^\circ C", r"\(‹ta›+\frac{‹no›-20}{800}(‹G›)=\)‹ANS›.")
@c.t(2)
def ptq(r):
    P_, g, T, G = r.choice([330, 400, 450, 550, 600]), r.choice([.3, .34, .35, .38, .4]), r.choice([45, 50, 55, 60, 65]), r.choice([600, 800, 900, 1000]); v = P_ * G / 1e3 * (1 - g / 100 * (T - 25)); return N(r"A ‹P_› Wp module has a power coefficient of −‹g›% per °C. Find its power at ‹G› W/m² with the cell at ‹T› °C.", v, [P_ * G / 1e3, P_ * G / 1e3 * (1 + g / 100 * (T - 25)), P_ * G / 1e3 * (1 - g / 100 * T), v / 2], "W", r"\(‹P_›(‹G/1e3›)[1-‹round(g/100,5)›(‹T›-25)]=\)‹ANS›.")
@c.t(2)
def vocT(r):
    P_, voc, *_ = r.choice(MD); b, T, n_ = r.choice([.25, .27, .28, .3]), r.choice([10, 15, 18, 20, 60, 65, 70]), r.choice([1, 1, 8, 10, 12]); v = n_ * voc * (1 - b / 100 * (T - 25)); return N(r"‹'A module' if n_==1 else f'A string of {n_} modules'› has \(V_{oc}=‹voc›\) V‹'' if n_==1 else ' for each module'› at 25 °C and a voltage coefficient of −‹b›% per °C. Find the open-circuit voltage at ‹T› °C.", v, [n_ * voc, n_ * voc * (1 + b / 100 * (T - 25)), n_ * voc * (1 - b / 100 * T), v * 1.2], "V", r"\(‹'' if n_==1 else str(n_)+'('›‹voc›‹'' if n_==1 else ')'›[1-‹round(b/100,5)›(‹T›-25)]=\)‹ANS›.") if abs(T - 25) * b > 3.05 else vocT(r)
@c.t(2)
def pshq(r):
    P_, h, e, n_ = r.choice([330, 400, 450, 550]), r.choice([4, 4.5, 5, 5.2, 5.5]), r.choice([75, 78, 80, 85]), r.choice([1, 4, 6, 8, 10, 12]); v = P_ * n_ * h * e / 1e5; return N(r"‹n_› ‹'module' if n_==1 else 'modules'› of ‹P_› Wp ‹'is' if n_==1 else 'are'› at a place with \(‹h›\) kWh/m² a day. All losses leave ‹e›%. Find the energy of one day.", v, [P_ * n_ * h / 1e3, P_ * n_ * 24 / 1e3 * e / 100, v / 2, v * 1.6], "kWh", r"\(\frac{‹n_›(‹P_›)}{1000}(‹h›)(‹e/100›)=\)‹ANS›.")
@c.t(2)
def sunh(r):
    p, ph = r.choice([("Manila", 14.6), ("Laoag", 18.2), ("Cebu City", 10.3), ("Davao City", 7.1), ("Baguio", 16.4)]); n_, nm = r.choice([(355, "21 December"), (172, "21 June"), (81, "22 March"), (264, "21 September"), (32, "1 February"), (305, "1 November")]); d_ = 23.45 * math.sin(rad(360 / 365 * (284 + n_))); v = 90 - abs(ph - d_); k = r.random() < .3
    if abs(d_) < 2 and k: k = False
    return N(r"Find the declination of the sun on ‹nm› (day ‹n_›).", d_, [-d_, d_ / 2, 23.45, 90 - d_], r"^\circ", r"\(23.45\sin\left(\frac{360}{365}(284+‹n_›)\right)=\)‹ANS›.") if k else N(r"Find the height of the sun at noon in ‹p› (latitude ‹ph›° N) on ‹nm›, when the declination is \(‹round(d_,2)›^\circ\).", 90 - abs(ph - round(d_, 2)), [90 - ph if abs(d_) > 3 else 60, abs(ph - d_) if abs(ph - d_) > 3 else 45, 90 - abs(ph + d_) - 4, 90 - abs(ph - d_) / 2 - 20], r"^\circ", r"\(90^\circ-|‹ph›-(‹round(d_,2)›)|=\)‹ANS›.")
@c.t(2)
def arr(r):
    P_, voc, isc, vm, im, A = r.choice(MD); s, p = r.choice([2, 5, 8, 10, 12]), r.choice([1, 2, 3, 4]); k = r.choice([0, 1, 2]); return [N(r"An array has ‹p› parallel ‹'string' if p==1 else 'strings'› of ‹s› modules. Each module has \(V_{mp}=‹vm›\) V and \(I_{mp}=‹im›\) A. Find the array voltage at its best point.", s * vm, [s * p * vm if p > 1 else vm, p * vm if p != s else vm / 2, s * voc * 1.1, vm], "V", r"Only the modules in series add: \(‹s›(‹vm›)=\)‹ANS›."), N(r"An array has ‹p› parallel ‹'string' if p==1 else 'strings'› of ‹s› modules. Each module has \(I_{sc}=‹isc›\) A. Find the short-circuit current of the array.", p * isc, [s * isc if s != p else isc / 2, s * p * isc if p > 1 else isc * 3, isc * 1.5 * p, isc / 2], "A", r"Only the parallel strings add: \(‹p›(‹isc›)=\)‹ANS›."), N(r"An array has ‹p› parallel ‹'string' if p==1 else 'strings'› of ‹s› modules with ‹P_› Wp each. Find its peak power.", s * p * P_ / 1e3, [s * P_ / 1e3 if p > 1 else P_ / 1e3, (s + p) * P_ / 1e3, s * p * P_ / 2e3, s * p * P_ / 1e3 * 1.25], "kWp", r"\(‹s›(‹p›)(‹P_›)=\)‹ANS›.")][k]
@c.t(2)
def areaq(r):
    P_, e = r.choice([1, 3, 5, 10, 100]), r.choice([15, 18, 20, 21, 22]); return N(r"Which module area gives ‹P_› kWp with an efficiency of ‹e›%?", P_ / (e / 100), [P_ * e / 100 * 10, P_ / (e / 100) / 2, P_ / (e / 100) * 1.5, P_ * 10 if e != 10 else P_], r"m^2", r"\(\frac{‹P_›\ \mathrm{kW}}{1\ \mathrm{kW/m^2}(‹e/100›)}=\)‹ANS›.")
c.cases(2, "What is the main cause: {}?", {"Shade": "one third of a module gives no power at 3 p.m., when a tree is in front of it", "Heat": "at noon the voltage is 12% below the label", "Dirt": "the output rises by 7% after washing", "Cold": "the string voltage is above the inverter limit on a clear mountain morning", "Clouds": "the current jumps up and down within seconds"}, "The cause is: {k}.")

c.module(3, "PV system design: off-grid and grid-tied", "PV system design", "Open course notes on PV design; Philippine Electrical Code practice; net-metering rules (overview)", r"""
Make a load list and size an off-grid system
Size battery, charge controller and inverter
Match strings to a grid-tied inverter
Choose cables and protection
""", r"""
Daily load :: E=\sum P_i\,t_i
Array size off-grid :: P_{PV}=\frac{E}{PSH\cdot\eta_{sys}}
Battery size :: C=\frac{E\,d}{V\cdot DoD\cdot\eta}
Charge controller current (PWM) :: I=1.25\,I_{sc}\,n_p
Charge controller current (MPPT) :: I=\frac{P_{PV}}{V_{bat}}\times1.25
Largest number of modules in a string :: n_{max}=\left\lfloor\frac{V_{inv,max}}{V_{oc,cold}}\right\rfloor
Smallest number of modules in a string :: n_{min}=\left\lceil\frac{V_{mppt,min}}{V_{mp,hot}}\right\rceil
DC/AC ratio :: r=\frac{P_{PV}}{P_{inverter}}
Performance ratio :: PR=\frac{E_{ac}}{P_{STC}\cdot H}
Cable voltage drop :: \Delta V=\frac{2\rho LI}{A}
Array size for a bill :: P_{PV}=\frac{E_{month}}{30\cdot PSH\cdot PR}
Row spacing :: d=\frac{h}{\tan\alpha}
""", r"""
# 3.1 Types of systems
!types | Off-grid, grid-tied and hybrid systems. | 620
| Type | Works without the grid? | Battery
| **Grid-tied** | no: it stops in a blackout (**anti-islanding**) | none
| **Off-grid** | yes | needed
| **Hybrid** | yes, for chosen loads | yes

# 3.2 Off-grid design
**Step 1: load list.**
@Daily load
where: P_i = power of each load ; t_i = hours a day
**Step 2: panels.**
@Array size off-grid
where: \eta_{sys} = all losses together: about 0.65 to 0.75 ; PSH = of the worst month
**Step 3: battery.**
@Battery size
where: d = days of autonomy (1 to 3) ; DoD = 0.5 for lead-acid, 0.8 to 0.9 for lithium ; \eta = inverter efficiency
**Step 4: charge controller.** A **PWM** type joins the panel directly to the battery. An **MPPT** type finds the best point and changes the voltage, so it gains 10 to 30%.
@Charge controller current (PWM)
where: n_p = parallel strings ; 1.25 = safety factor for bright sun
@Charge controller current (MPPT)
**Step 5: inverter.** Larger than the sum of the loads that run together, and able to start motors, which take 3 to 7 times their power.
ex: a small house
2.4 kWh a day, PSH = 4.5, system 0.7, 24 V lithium battery (DoD 0.8), 2 days, inverter 0.9.
$ P_{PV}&=\frac{2400}{4.5(0.7)}=762\ \mathrm{Wp}
$ C&=\frac{2400(2)}{24(0.8)(0.9)}=278\ \mathrm{Ah}
ans: two 400 Wp modules and a 24 V, 300 Ah battery

# 3.3 Grid-tied design
@Array size for a bill
@Largest number of modules in a string
where: V_{oc,cold} = module voltage on the coldest morning
@Smallest number of modules in a string
where: V_{mp,hot} = module voltage at the hottest hour
@DC/AC ratio
A ratio of 1.1 to 1.3 is usual: the panels seldom reach their label power. Above that, the inverter cuts the noon peak (**clipping**).
@Performance ratio
where: H = irradiation on the panels in kWh/m²
Good systems have a performance ratio of 0.75 to 0.85.
| Inverter type | Good for
| **String inverter** | one roof side without shade
| **Microinverter** | one for each module; shade, many roof sides
| String + optimizers | shade, with one inverter
| Central inverter | solar farms

# 3.4 Cables, protection, mounting
@Cable voltage drop
where: L = length one way ; \rho = 0.0172 Ω·mm²/m for copper. Keep the drop below about 2 to 3%.
- **DC disconnect** and **AC disconnect**, string **fuses** when three or more strings are in parallel.
- **SPD** (surge protection) on the dc and ac side, and **grounding** of all metal frames.
- Dc arcs do not go out by themselves: use parts that are rated for **dc**.
- Mounting for **typhoon wind**; check the roof structure.
@Row spacing
where: h = height of the front row ; \alpha = lowest useful height of the sun
Panels are under voltage whenever there is light. Only trained people should open connectors, never under load.

# 3.5 Net metering
A **bidirectional meter** counts import and export. In the Philippines, systems up to **100 kW** can join. The utility credits the export in **pesos** at its blended generation cost, which is lower than the retail price, so power that you use yourself saves more. Steps: load study, utility application, LGU electrical permit, inspection, ERC certificate, meter.

tip: Key ideas
- Off-grid: design for the worst month.
- Cold sets the maximum number in a string; heat sets the minimum.
- A grid-tied system without a battery stops in a blackout.

trap:
- Wh and Ah mixed up.
- 100% depth of discharge.
- Forgetting the way back in the cable.
- Ac breakers used for dc.
""", r"""
Why does a grid-tied inverter stop in a blackout? :: To protect line workers (anti-islanding) :: It has no sun :: Its fuse blows :: The panels stop working :: It must not feed a dead line.
Which controller finds the best working point of the panel? :: MPPT :: PWM :: SPD :: BMS :: Maximum power point tracking.
What limits the largest number of modules in a string? :: The cold open-circuit voltage :: The hot current :: The color of the frame :: The battery :: V_oc grows in the cold.
Which system works during a blackout? :: Hybrid with battery :: Grid-tied without battery :: Net meter only :: Microinverter without grid :: It forms its own small grid.
Days of autonomy means :: days that the battery can feed the load without sun :: days of guarantee :: days until payback :: days of work :: 1 to 3.
Which inverter fits a roof with many shaded parts? :: Microinverters :: One central inverter :: A square-wave inverter :: A rectifier :: One for each module.
A DC/AC ratio of 1.25 means :: the panels have 25% more rated power than the inverter :: the inverter is 25% too large :: 25% losses :: 25 modules :: Usual and economic.
Net metering in the Philippines is for systems up to :: 100 kW :: 1 MW :: 10 kW :: 500 kW :: RA 9513 and ERC rules.
Why are ac breakers unsafe in dc strings? :: A dc arc does not go out at a zero crossing :: Dc has no current :: They are too large :: They are too slow for sound :: Dc has no zero crossing.
What does an SPD protect against? :: Lightning surges :: Shade :: Dirt :: Low voltage :: Surge protective device.
Good grid-tied systems have a performance ratio of about :: 0.8 :: 0.2 :: 1.5 :: 0.05 :: Real energy over ideal energy.
What is the main advantage of MPPT over PWM? :: More energy from the panels :: Lower price :: No electronics :: It needs no battery :: 10 to 30% more.
In off-grid design, use the peak sun hours of :: the worst month :: the best month :: the yearly best day :: midnight :: Or the battery stays empty.
Power that is made and used at the same time in a net-metered home is worth :: the full retail price :: nothing :: only the generation charge :: twice the retail price :: You don't buy that kWh.
When are string fuses needed? :: With three or more strings in parallel :: With one string :: Only at night :: Never :: Other strings can push current back.
""")
MD_ = MD[:5]
@c.t(3)
def load(r):
    L = [("LED lamps", r.choice([4, 6, 8]), r.choice([8, 10, 12]), r.choice([4, 5, 6])), ("fans", r.choice([1, 2, 3]), r.choice([40, 50, 60]), r.choice([6, 8, 10])), ("TV", 1, r.choice([60, 80, 100]), r.choice([3, 4, 5]))]; a, b, d_ = L; v = sum(n_ * p * t for _, n_, p, t in L); return N(r"A cabin has ‹a[1]› LED lamps of ‹a[2]› W for ‹a[3]› h, ‹b[1]› ‹'fan' if b[1]==1 else 'fans'› of ‹b[2]› W for ‹b[3]› h and a TV of ‹d_[2]› W for ‹d_[3]› h. Find the daily energy.", v, [a[2] * a[3] + b[2] * b[3] + d_[2] * d_[3], (a[1] * a[2] + b[1] * b[2] + d_[2]) * 24 / 2, v / 2, v * 1.5], "Wh", r"\(‹a[1]›(‹a[2]›)(‹a[3]›)+‹b[1]›(‹b[2]›)(‹b[3]›)+‹d_[2]›(‹d_[3]›)=\)‹ANS›.")
@c.t(3)
def pvs(r):
    E, h, e = r.choice([1.2, 2, 2.4, 3, 4.5, 6, 10]), r.choice([4, 4.5, 5]), r.choice([.65, .7, .75]); return N(r"An off-grid house needs \(‹E›\) kWh a day. The worst month has \(‹h›\) peak sun hours, and the system efficiency is ‹e›. Find the array size.", E / h / e, [E / h, E * e / h, E / e, E / 24 / e * 2], "kWp", r"\(\frac{‹E›}{‹h›(‹e›)}=\)‹ANS›.")
@c.t(3)
def bats(r):
    E, d_, V, (n_, D), e = r.choice([1.2, 2, 3, 4.8, 6]), r.choice([1, 2, 3]), r.choice([12, 24, 48]), r.choice([("lead-acid", .5), ("lithium", .8), ("lithium", .9)]), r.choice([.85, .9, .95]); v = E * 1e3 * d_ / V / D / e; return N(r"A house needs \(‹E›\) kWh a day. The ‹V› V ‹n_› battery may use ‹int(D*100)›% of its capacity, and the inverter has ‹int(e*100)›%. Find the capacity for ‹d_› ‹'day' if d_==1 else 'days'› without sun.", v, [E * 1e3 * d_ / V, E * 1e3 * d_ / V * D * e, v / 2, v * 1.7], "Ah", r"\(\frac{‹E*1e3›(‹d_›)}{‹V›(‹D›)(‹e›)}=\)‹ANS›.")
@c.t(3)
def ccq(r):
    k = r.random() < .5; P_, V = r.choice([400, 800, 1200, 1600, 2400]), r.choice([12, 24, 48]); isc, n_ = r.choice([5.9, 9.8, 10.2, 11.6, 12.2, 14]), r.choice([1, 2, 3, 4]); return N(r"An array of ‹P_› Wp charges a ‹V› V battery through an MPPT controller. Find the controller current with a factor of 1.25.", P_ / V * 1.25, [P_ / V, P_ / V / 1.25, P_ / V * 2.5, P_ / V * .5], "A", r"\(\frac{‹P_›}{‹V›}(1.25)=\)‹ANS›.") if k else N(r"‹n_› parallel ‹'string' if n_==1 else 'strings'› with \(I_{sc}=‹isc›\) A ‹'feeds' if n_==1 else 'each feed'› a PWM controller. Find its current with a factor of 1.25.", 1.25 * isc * n_, [isc * n_, isc * n_ / 1.25, 1.25 * isc if n_ > 1 else isc * 2, isc * n_ * 2.2], "A", r"\(1.25(‹isc›)(‹n_›)=\)‹ANS›.")
@c.t(3)
def nmax(r):
    P_, voc, isc, vm, *_ = r.choice(MD_); V, b, T = r.choice([600, 1000, 1100, 1500]), r.choice([.25, .27, .3]), r.choice([10, 15, 18]); vc = voc * (1 + b / 100 * (25 - T)); v = math.floor(V / vc); return I(r"An inverter allows ‹V› V. A module has V_oc = ‹voc› V at 25 °C and a coefficient of −‹b›% per °C. The coldest morning has ‹T› °C. How many modules may a string have?".replace("V_oc", "V<sub>oc</sub>"), v, [v + 1, math.floor(V / vm) if math.floor(V / vm) != v else v + 3, v - 2 if v > 2 else v + 4], "modules", r"\(‹voc›[1+‹round(b/100,5)›(25-‹T›)]=‹vc›\ \mathrm V\). ‹V› ÷ ‹round(vc,2)› = ‹V/vc›, rounded down: ‹ANS›.")
@c.t(3)
def nmin(r):
    P_, voc, isc, vm, *_ = r.choice(MD_); V, g, T = r.choice([120, 160, 200, 250, 300, 450]), r.choice([.3, .34, .38]), r.choice([60, 65, 70]); vh = vm * (1 - g / 100 * (T - 25)); v = math.ceil(V / vh); return I(r"The MPPT range of an inverter starts at ‹V› V. A module has V<sub>mp</sub> = ‹vm› V at 25 °C and loses ‹g›% per °C. The cells reach ‹T› °C. Find the smallest number of modules in a string.", v, [v - 1, math.ceil(V / voc) if math.ceil(V / voc) not in (v, v - 1) else v + 2, v + 3], "modules", r"\(‹vm›[1-‹round(g/100,5)›(‹T›-25)]=‹vh›\ \mathrm V\). ‹V› ÷ ‹round(vh,2)› = ‹V/vh›, rounded up: ‹ANS›.")
@c.t(3)
def prq(r):
    P_, H, pr = r.choice([3, 5, 8, 10, 50, 100]), r.choice([130, 140, 150, 160]), r.choice([.7, .75, .78, .8, .83, .85]); E = P_ * H * pr; k = r.random() < .5; return N(r"A ‹P_› kWp system gave \(‹E›\) kWh in a month with ‹H› kWh/m². Find its performance ratio.", pr, [E / P_ / 720 * 3, 1 - pr, pr / 2, H / E * P_ - .2], "", r"\(\frac{‹E›}{‹P_›(‹H›)}=\)‹ANS›.") if k else N(r"A ‹P_› kWp system gets ‹H› kWh/m² in a month and has a performance ratio of ‹pr›. Find its energy.", E, [P_ * H, P_ * H / pr, E / 2, E * 1.5], "kWh", r"\(‹P_›(‹H›)(‹pr›)=\)‹ANS›.")
@c.t(3)
def bill(r):
    E, h, p = r.choice([200, 300, 350, 400, 500, 800, 1000]), r.choice([4.5, 4.8, 5, 5.2]), r.choice([.75, .78, .8]); return N(r"A home uses ‹E› kWh a month. The place has \(‹h›\) peak sun hours a day, and the performance ratio is ‹p›. Which array makes this energy in 30 days?", E / 30 / h / p, [E / 30 / h, E / 30 * p / h, E / h / 24 / p * 3, E / 30 / h / p / 2], "kWp", r"\(\frac{‹E›}{30(‹h›)(‹p›)}=\)‹ANS›.")
@c.t(3)
def vdr(r):
    L_, i, A, V = r.choice([10, 15, 20, 30, 40]), r.choice([10, 12, 13]), r.choice([4, 6, 10]), r.choice([200, 300, 400, 600]); dv = 2 * .0172 * L_ * i / A; return N(r"A string of ‹V› V carries ‹i› A through ‹L_› m of ‹A› mm² copper cable (one way, \(\rho=0.0172\ \mathrm{\Omega\cdot mm^2/m}\)). Find the voltage drop in percent.", dv / V * 100, [dv / V * 50, dv, dv / V * 200, dv / V * 10], r"\%", r"\(\frac{2(0.0172)(‹L_›)(‹i›)}{‹A›}=‹dv›\ \mathrm V\). \(\frac{‹dv›}{‹V›}\times100=\)‹ANS›.")
@c.t(3)
def rowq(r):
    L_, t, a = r.choice([2, 2.2, 2.4, 4]), r.choice([10, 12, 15, 20]), r.choice([20, 25, 30]); h = L_ * sinp(t); return N(r"Rows of panels are \(‹L_›\) m long with a tilt of ‹t›°. The sun must reach them when it stands at ‹a›°. Find the free space behind each row.", h / math.tan(rad(a)), [h * math.tan(rad(a)), L_ * cosp(t), h, L_ / math.tan(rad(a)) * .6], "m", r"\(h=‹L_›\sin‹t›^\circ=‹h›\ \mathrm m\). \(\frac{‹h›}{\tan‹a›^\circ}=\)‹ANS›.")
c.cases(3, "Which system fits: {}?", {"Off-grid system": "a cell site on an island without power lines", "Grid-tied system": "a city home that wants a lower bill and has no blackouts", "Hybrid system": "a clinic with a grid line that needs its freezer during blackouts", "Microinverters": "a roof with four small sides and a chimney shadow"}, "The best fit: {k}.")

c.module(4, "Wind energy conversion", "Wind energy", "Open course notes on wind energy", r"""
Compute the power in the wind and of a turbine
Use tip speed ratio, the Betz limit and power curves
Correct wind speed for height
Compare turbine and generator types
""", r"""
Power in the wind :: P=\tfrac12\rho A v^3
Swept area :: A=\frac{\pi D^2}{4}
Turbine power :: P_T=\tfrac12\rho A v^3 C_p\,\eta
Betz limit :: C_{p,max}=\frac{16}{27}=0.593
Tip speed ratio :: \lambda=\frac{\omega R}{v}=\frac{\pi D n}{60\,v}
Wind speed at another height :: v_2=v_1\left(\frac{h_2}{h_1}\right)^\alpha
Density of air :: \rho=\frac{p}{287\,T}
Synchronous speed :: n_s=\frac{120f}{p}
Average power of a Rayleigh wind :: \bar P=1.91\cdot\tfrac12\rho A\bar v^3
Yearly energy :: E=P_{rated}\cdot CF\cdot8760
""", r"""
# 4.1 Power in the wind
@Power in the wind
where: \rho = density of air, about 1.225 kg/m³ at sea level and 15 °C ; A = area that the rotor sweeps ; v = wind speed
@Swept area
where: D = rotor diameter
Power goes with the **cube** of the speed: twice the wind gives **8 times** the power. Twice the diameter gives 4 times. So the place matters most.
@Density of air
where: p = pressure in pascals ; T = temperature in kelvin

# 4.2 How much can we take?
If all the energy were taken, the air would stop behind the rotor. The best possible part is:
@Betz limit
@Turbine power
where: C_p = power coefficient, 0.35 to 0.48 for good turbines ; \eta = gearbox and generator
@Tip speed ratio
where: \omega = angular speed ; R = blade length ; n = rpm
Three-blade turbines work best at λ = 6 to 8.
ex: a farm turbine
D = 100 m, v = 9 m/s, C_p = 0.42, η = 0.94.
$ A&=\frac{\pi(100)^2}{4}=7854\ \mathrm{m^2}
$ P&=\tfrac12(1.225)(7854)(9)^3(0.42)(0.94)=1.385\ \mathrm{MW}
ans: about 1.4 MW

# 4.3 Power curve
!curve | Power curve of a wind turbine. | 520
| Point | Usual speed | What happens
| **Cut-in** | 3 to 4 m/s | starts to make power
| **Rated** | 11 to 14 m/s | full power; blades turn (**pitch**) to hold it
| **Cut-out** | about 25 m/s | stops to protect itself

# 4.4 Height and place
Wind is faster higher up, because the ground slows it.
@Wind speed at another height
where: \alpha = 1/7 (0.143) for open land, 0.1 over water, 0.25 or more near houses and trees
@Average power of a Rayleigh wind
where: \bar v = average speed. The factor 1.91 comes from the cube of a changing wind.
Measure the wind for at least a year with an **anemometer** and a wind vane. Keep turbines 5 to 9 diameters apart in the main wind direction, or they stand in each other's **wake**.

# 4.5 Turbine types
| | HAWT (horizontal axis) | VAWT (vertical axis)
| Efficiency | high | lower
| Turns to the wind | needs **yaw** | takes wind from all sides
| Use | wind farms | small, cities; Savonius, Darrieus
!parts | Main parts of a horizontal-axis turbine. | 480
| Generator type | Speed | Note
| Squirrel-cage induction | nearly fixed | simple, old
| **DFIG** (doubly fed) | variable, ±30% | converter for only about 30% of the power
| **PMSG with full converter** | fully variable | can work without a gearbox
@Synchronous speed
where: p = number of poles
**Typhoons:** turbines for the Philippines need a high wind class, strong towers, and backup power to turn away from the wind.
@Yearly energy
Other effects: noise, moving shadows, birds and bats, radar. Offshore wind is stronger and steadier but costs more.

tip: Key ideas
- Cube of the speed.
- Betz: at most 59.3%.
- Taller towers: more wind.
- Pitch holds the rated power; yaw turns to the wind.

trap:
- Diameter used as radius.
- Average wind cubed without the 1.91 factor.
- The Betz limit used as the real C_p.
""", r"""
If the wind speed doubles, the power in the wind becomes :: 8 times larger :: 2 times larger :: 4 times larger :: 16 times larger :: v³.
The Betz limit is :: 59.3% :: 33% :: 75% :: 100% :: 16/27.
What does the pitch system change? :: The angle of the blades :: The height of the tower :: The direction of the nacelle :: The number of poles :: It holds the rated power.
What does the yaw system do? :: It turns the nacelle into the wind :: It brakes the wind :: It cools the generator :: It bends the tower :: For HAWT.
At the cut-out speed, a turbine :: stops for safety :: starts :: reaches rated power :: doubles its speed :: About 25 m/s.
Which turbine takes wind from all directions without yaw? :: Vertical-axis :: Horizontal-axis :: Two-blade upwind :: Offshore :: Savonius, Darrieus.
In a DFIG, the converter handles about :: 30% of the power :: 100% of the power :: 5% of the power :: 300% of the power :: Only the rotor side.
Doubling the rotor diameter makes the swept area :: 4 times larger :: 2 times larger :: 8 times larger :: equal :: D².
Why are towers tall? :: Wind is faster and smoother high up :: To save steel :: To see farther :: To cool the oil :: Wind shear.
Which instrument measures wind speed? :: Anemometer :: Pyranometer :: Barometer :: Hygrometer :: Cups or ultrasonic.
The tip speed ratio compares blade tip speed with :: wind speed :: sound speed :: rotor mass :: tower height :: λ = ωR/v.
Why should turbines stand far apart? :: The wake behind a turbine has slow, rough wind :: For parking :: For cables only :: To lower the sound of birds :: 5 to 9 diameters.
Which generator can work without a gearbox? :: PMSG with many poles :: Two-pole turbo generator :: Dc shunt motor :: Four-pole squirrel cage :: Direct drive.
Between rated and cut-out speed, the output is :: constant at rated power :: zero :: growing with v³ :: falling to half :: Pitch control.
Cold, dense air makes the power in the wind :: larger :: smaller :: zero :: unchanged :: P is proportional to ρ.
""")
@c.t(4)
def pw(r):
    D, v = r.choice([2, 5, 10, 20, 40, 60, 80, 100, 120]), r.choice([5, 6, 7, 8, 9, 10, 12]); A = pi * D * D / 4; P_ = .5 * 1.225 * A * v ** 3 / 1e3; return N(r"Find the power in a wind of ‹v› m/s through a rotor of ‹D› m diameter (\(\rho=1.225\ \mathrm{kg/m^3}\)).", P_, [4 * P_, P_ / v, P_ * 2, P_ * .593], "kW", r"\(A=\frac{\pi(‹D›)^2}{4}=‹A›\ \mathrm{m^2}\). \(\tfrac12(1.225)(‹A›)(‹v›)^3=\)‹ANS›.")
@c.t(4)
def pt(r):
    D, v, cp, e = r.choice([10, 30, 50, 80, 90, 100, 120, 150]), r.choice([6, 7, 8, 9, 10]), r.choice([.35, .38, .4, .42, .45]), r.choice([.9, .92, .95]); A = pi * D * D / 4; P_ = .5 * 1.225 * A * v ** 3 / 1e3; return N(r"A turbine has a diameter of ‹D› m, \(C_p=‹cp›\) and a drive efficiency of ‹e›. Find its power at ‹v› m/s (\(\rho=1.225\ \mathrm{kg/m^3}\)).", P_ * cp * e, [P_, P_ * .593, 4 * P_ * cp * e, P_ * cp * e / 2], "kW", r"\(A=‹A›\ \mathrm{m^2}\). \(\tfrac12(1.225)(‹A›)(‹v›)^3(‹cp›)(‹e›)=\)‹ANS›.")
@c.t(4)
def cube(r):
    P_, a, b = r.choice([50, 100, 200, 500]), *r.choice([(5, 6), (6, 8), (5, 10), (8, 10), (10, 8), (12, 9), (4, 6), (7, 9)]); return N(r"A turbine gives ‹P_› kW at ‹a› m/s. Find its power at ‹b› m/s with the same \(C_p\), below rated power.", P_ * (b / a) ** 3, [P_ * b / a, P_ * (b / a) ** 2, P_ * (a / b) ** 3, P_ * (b / a) ** 4], "kW", r"\(‹P_›\left(\frac{‹b›}{‹a›}\right)^3=\)‹ANS›.")
@c.t(4)
def shr(r):
    v, a, b, al = r.choice([4, 5, 6, 7]), 10, r.choice([30, 50, 80, 100, 120]), r.choice([.1, .143, .2, .25]); w = v * (b / a) ** al; k = r.random() < .65; return N(r"The wind is ‹v› m/s at 10 m. Find the speed at ‹b› m with \(\alpha=‹al›\).", w, [v * (a / b) ** al, v * b / a, v * (b / a) ** (2 * al), v * (1 + al)], "m/s", r"\(‹v›\left(\frac{‹b›}{10}\right)^{‹al›}=\)‹ANS›.") if k else N(r"By what factor does the power in the wind grow from 10 m to ‹b› m with \(\alpha=‹al›\)?", (b / a) ** (3 * al), [(b / a) ** al, (b / a) ** (2 * al), b / a, (b / a) ** (3 * al) * 1.6], "", r"\(\left(\frac{‹b›}{10}\right)^{3(‹al›)}=\)‹ANS›.")
@c.t(4)
def tsr(r):
    D, n_, v = r.choice([(100, 14, 9), (80, 17, 10), (120, 12, 10), (50, 26, 9), (90, 16, 11), (10, 120, 8), (5, 250, 8), (150, 10, 10)]); k = r.random() < .6; w = pi * D * n_ / 60; return N(r"A rotor of ‹D› m turns at ‹n_› rpm in a wind of ‹v› m/s. Find the tip speed ratio.", w / v, [2 * w / v, w / v / 2, w / v / pi, n_ / v], "", r"\(\frac{\pi(‹D›)(‹n_›)}{60(‹v›)}=\)‹ANS›.") if k else N(r"A rotor of ‹D› m turns at ‹n_› rpm. Find the speed of the blade tips.", w * 3.6, [w, w * 7.2, w * 1.8, D * n_ / 60 * 3.6], "km/h", r"\(\frac{\pi(‹D›)(‹n_›)}{60}=‹w›\ \mathrm{m/s}\). Times 3.6, this is ‹ANS›.")
@c.t(4)
def rho(r):
    p, T = r.choice([(101325, 30), (101325, 35), (95000, 25), (90000, 20), (85000, 15), (101325, 0), (80000, 10)]); v = p / 287 / (T + 273.15); return N(r"Find the density of air at ‹p/1e3› kPa and ‹T› °C.", v, [p / 287 / T if T > 0 else 2, v * 1.2, v / 2, 1 / v if abs(v - 1) > .1 else 1.5], r"kg/m^3", r"\(\frac{‹p›}{287(‹T+273.15›)}=\)‹ANS›.")
@c.t(4)
def ray(r):
    D, v = r.choice([10, 20, 50, 80, 100]), r.choice([5, 6, 7, 8]); A = pi * D * D / 4; P_ = .5 * 1.225 * A * v ** 3 / 1e3; return N(r"The average wind speed is ‹v› m/s with a Rayleigh distribution. Find the average power in the wind through a rotor of ‹D› m (\(\rho=1.225\ \mathrm{kg/m^3}\)).", 1.91 * P_, [P_, 1.91 * P_ * .593, 1.91 * P_ * 2, P_ / 1.91], "kW", r"\(1.91\times\tfrac12(1.225)(‹A›)(‹v›)^3=\)‹ANS›.")
@c.t(4)
def wfe(r):
    n_, P_, cf = r.choice([5, 10, 20, 27, 50]), r.choice([1.65, 2, 3, 4.2, 5]), r.choice([25, 28, 30, 33, 35, 40]); return N(r"A wind farm has ‹n_› turbines of \(‹P_›\) MW with a capacity factor of ‹cf›%. Find its yearly energy.", n_ * P_ * 8.76 * cf / 100, [n_ * P_ * 8.76, P_ * 8.76 * cf / 100, n_ * P_ * 8.76 * cf / 200, n_ * P_ * cf / 100 * 24], "GWh", r"\(‹n_›(‹P_›)(8760)(‹cf/100›)=‹n_*P_*8760*cf/100›\ \mathrm{MWh}\). This is ‹ANS›.")
@c.t(4)
def ns(r):
    p, f = r.choice([4, 6, 8, 60, 80, 100, 120]), r.choice([50, 60]); n_ = 120 * f / p; w = r.choice([12, 15, 18, 20]); k = r.random() < .5 or p > 8; return N(r"Find the synchronous speed of a ‹p›-pole generator at ‹f› Hz.", n_, [60 * f / p, 2 * n_, f * p / 120, n_ / 4], "rpm", r"\(\frac{120(‹f›)}{‹p›}=\)‹ANS›.") if k else N(r"A rotor turns at ‹w› rpm. The ‹p›-pole generator needs its synchronous speed at ‹f› Hz. Find the gear ratio.", n_ / w, [w / n_ * 100, n_ / w / 2, n_ / w * 2, n_], "", r"\(n_s=\frac{120(‹f›)}{‹p›}=‹n_›\ \mathrm{rpm}\). \(\frac{‹n_›}{‹w›}=\)‹ANS›.")
c.cases(4, "Which system of the turbine works now: {}?", {"Pitch control": "the wind is 18 m/s, and the output must stay at rated power", "Yaw system": "the wind changes from north to east", "Cut-out": "a storm brings 28 m/s, and the turbine must stop", "Gearbox": "the rotor turns at 15 rpm, but the generator needs 1800 rpm", "Anemometer": "the controller needs the wind speed"}, "It is the {k}.")

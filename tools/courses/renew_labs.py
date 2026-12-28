"""Labs of ECEN 452: SAM, ngspice, XFOIL/QBlade, EPANET, Octave, spreadsheet. Files: tools/labs/renew. Run with PySAM 8.0, ngspice 42, XFOIL 6.99, EPANET 2.2 (wntr) and Octave 8.4."""
from labkit import *
Z = ziplink("renew"); SAM = ("SAM (NREL)", "https://sam.nrel.gov/download.html"); NG = ("Get ngspice", "https://ngspice.sourceforge.io/download.html"); XF = ("XFOIL", "https://web.mit.edu/drela/Public/web/xfoil/"); QB = ("QBlade", "https://qblade.org/"); EP = ("EPANET", "https://www.epa.gov/water-research/epanet"); OC = ("GNU Octave", "https://octave.org/"); LO = ("LibreOffice", "https://www.libreoffice.org/")
SETUP = r"""
Each source of energy has its own tool. All of them are free.

**SAM** (labs 3 and 8), the System Advisor Model, computes the energy and the price of solar plants. The download can ask for a free account. **ngspice** (labs 2 and 7) simulates cells and inverters. **XFOIL** or **QBlade** (lab 4) computes blades. **EPANET** (lab 5) computes pipes. **GNU Octave** (lab 4 and the project) and **LibreOffice or Excel** (labs 1, 5, 6, 8) do the rest.

**The data:** `ilocos.csv` is a year of weather (2019) for Batac, Ilocos Norte, in the format of SAM. Sun and temperature are real: NASA computes them from satellites. The wind is **invented**, because I found no free hourly wind data for this place. `python3 get_weather.py 14.60 120.98 2025 manila.csv` gets a complete real year for your own town (I could not test this download here). `modules.csv` and `turbine_v90.csv` hold data of real products.

**The live view** shows your numbers in a landscape with this weather. Start for example `python3 live/live.py village.m`, and open the address that it prints (http://localhost:8392/). Leave it open, change your file, and save: the picture changes. It needs Python 3 and the program of the lab (ngspice or Octave). For the inverter of Lab 7 there is a live bench: `python3 bench/bench.py inverter.sp`.

XFOIL in Ubuntu (package `xfoil`) stops with "Floating point exception" here. Take the Windows version, or QBlade, which has XFOIL inside.
"""
lab(1, "How much sun and wind is there?", tool="LibreOffice or Excel", time="60 min", tested="Numbers tested with Python", links=[Z, LO],
goal="Turn 8,760 hours of weather data into the numbers that every energy project starts with.",
hand=r"""
Wind blows with 4 m/s for half of the time, and with 8 m/s for the other half. The air has 1.18 kg/m³.
$ \frac{P}{A}=\frac12\rho\,\overline{v^3}
Compute the mean power for each m². Compare it with the power at the mean speed of 6 m/s. Which one is right?""",
steps="""
1. Do the calculation by hand.
2. Open `ilocos.csv`. The first two lines describe the place. GHI is the sun on a flat area in W/m², Wspd the wind at 10 m.
3. Sum of GHI for the year, in kWh/m². Divide by 365: these are the peak sun hours.
4. Make a table with 12 months (SUMIF and the column Month). Which month is the best, which one the worst?
5. Wind: mean speed, and the mean of v³ in a new column.
6. Compute the wind power for each m² with ρ = 1.18.
7. Make a histogram of the wind speed with steps of 1 m/s (COUNTIFS), and draw it. This is the Weibull form.
8. The wind at 40 m: multiply by (40/10)^0.143. How much more power is there?
9. Compare sun and wind over the months. Do they help each other?
10. A real turbine: `turbine_v90.csv` is the power curve of a Vestas V90 with 3 MW, the type that stands in Burgos, Ilocos Norte. Bring the wind to 80 m, read the power for each hour from the curve (round the speed to whole m/s, then VLOOKUP), and add up the year.""",
checks=r"""
num :: Mean power for each m² in the hand example :: 170 :: 1 :: W/m² :: 0.59 · (64 + 512)/2. :: Mean of the cubes.
num :: Sun of the year on a flat area :: 1901 :: 1 :: kWh/m² :: About 5.2 kWh/m² each day. :: Sum of GHI/1000.
num :: The worst month (1 to 12) :: 11 :: 0 ::  :: November: 3.48 kWh/m² each day. :: Divide by the days of the month.
num :: Mean wind speed :: 5.80 :: 1 :: m/s :: AVERAGE. :: Column Wspd.
num :: Wind power for each m² :: 243 :: 1.5 :: W/m² :: 0.59 · 412.5. :: Not from the mean speed.
num :: How many times more power at 40 m? :: 1.81 :: 2 ::  :: 4^(3 · 0.143). :: The power goes with v³.
mc :: Somebody computes the wind power from the mean speed only. What is his result? :: Much too small: strong wind counts more than its time :: Too large :: Right :: Zero :: Mean of v³, not the cube of the mean.
num :: Energy of the Vestas V90 in this year (hub at 80 m) :: 9150 :: 2 :: MWh :: 35% of what it could do with full power all the time. :: Sum of the hourly kW, divided by 1000.
""", fixes="""
The numbers are text :: Import with the comma as separator, and choose English (USA) as the language of the numbers.
""", sol="GHI: 4.82, 5.92, 6.33, 6.44, 5.64, 5.74, 5.51, 4.49, 4.61, 5.55, 3.48, 4.01 kWh/m² each day. Year 1,901 kWh/m².\nWind: mean 5.80 m/s, mean of v³ 412.5, 243 W/m². V90: about 9,150 MWh.", more="Get real data for your town with get_weather.py, or from PVGIS (free, no account), and make the same table.")

lab(2, "Look inside a solar module", tool="ngspice", time="75 min", tested="Tested with ngspice 42", links=[Z, NG],
goal="Fit the model of a solar module to its data sheet (a common type with 60 cells and 270 W, see `modules.csv`). Then put one single cell into the shade, and see why bypass diodes exist.",
hand=r"""
Data sheet: V_oc = 37.6 V, I_sc = 9.20 A, V_mp = 31.0 V, I_mp = 8.65 A, 60 cells.
$ FF&=\frac{V_{mp}I_{mp}}{V_{oc}I_{sc}}
$ I_0&=\frac{I_{sc}}{e^{V_{oc}/(60\,n\,V_T)}}
Compute the fill factor, and I₀ with n·V_T = 26.7 mV.""",
steps="""
1. Do the calculation by hand.
2. Put your I0 into `pv.sp`, and run it. Compare Voc, Pmax and Vmp with the data sheet.
3. The series resistance RS makes the knee flatter. Change it in small steps (0.1 to 0.5 Ω), until the model fits. Note the CODE.
4. Open the live view (`python3 live/live.py pv.sp`), or type `plot i vs v(m3)`. Draw the curve into your notes, with the point of maximum power.
5. **Shade:** set SHADE = 0.8 for one single cell. In the live view, leaves lie on it. How much power is left? Look at the steps in the curve.
6. Now switch the bypass diodes off (BYPASS = 1e-9), with the same shade. Switch the thermal camera on, and move the voltage to a short circuit.
7. Read "heat_cell": the largest heat in the shaded cell. A cell normally has 1 to 2 W of electrical loss. What happens to the module?
8. A tree gives shade to one module of a string with ten modules. What do you tell the customer?""",
checks=r"""
num :: The CODE :: 7260 :: 0 ::  :: The model fits the data sheet. :: Voc, Pmax and Vmp.
num :: Fill factor :: 0.775 :: 1 ::  :: 268.2/345.9. :: Below 0.8 for normal cells.
rng :: Power with one cell shaded by 80%, with bypass diodes :: 168 :: 182 :: W :: About 175 W: one third of the module is gone. :: SHADE = 0.8, BYPASS = 1.
rng :: The same without bypass diodes :: 135 :: 152 :: W :: About 144 W, and the cell gets hot. :: BYPASS = 1e-9.
rng :: Largest heat in the shaded cell without bypass diodes :: 120 :: 140 :: W :: About 130 W on 15 cm × 15 cm: a hot spot. :: "heat_cell".
mc :: The curve of a shaded string has two maxima. What can happen to a simple MPPT? :: It stays at the smaller maximum and loses energy :: It breaks :: It finds always the larger one :: It switches off the sun :: Global search is needed.
mc :: The live view shows the state of the three bypass diodes. When does the diode beside the shaded cell conduct? :: When the module must give more current than the shaded cell can make :: At open circuit :: Only at night :: When the module is cold :: Watch it from open circuit to short circuit.
""", fixes="""
Voc is too low :: I₀ is too large. Voc falls by about 0.06 V for each 4% more.
Voc fits, but the power is too small :: RS is too large.
""", sol="I0 = 6.5e-10, RS = 0.19: Voc 37.49 V, Pmax 269.7 W at 31.1 V.\nSHADE 0.8 with diodes 175 W, without 144 W.", more="Change the temperature to 60 °C (`.temp 60`; I₀ becomes about 100 times larger). How much power do you lose?")

lab(3, "Design a solar roof with SAM", tool="SAM", time="75 min", tested="Numbers tested with PySAM 8.0, the engine of SAM. The window of SAM is not tested", links=[Z, SAM],
goal="Compute the yearly energy of a 5 kW roof with the tool of the NREL. Find the best angle, and see what direction, losses and inverter size do.",
hand=r"""
The roof has 5 kWp. The modules get 5.3 kWh/m² each day.
$ E&=P\cdot H\cdot365\cdot PR
$ CF&=\frac{E}{P\cdot8760}
Compute the yearly energy with PR = 0.75, and the capacity factor.""",
steps="""
1. Do the calculation by hand.
2. SAM: Start a new project, Photovoltaic, PVWatts, No Financial Model.
3. Location and Resource: "Add/remove Weather File Folders", choose the folder with `ilocos.csv`, refresh the library, and select it.
4. System Design: 5 kWdc, standard module, DC to AC ratio 1.2, inverter 96%, fixed roof mount, tilt 10°, azimuth 180°, losses 14.08%, no shading.
5. Simulate. Note the annual energy, the capacity factor and the energy of each month.
6. Tilt: 0, 5, 10, 15, 20, 30, 45, 90 degrees. Draw the energy over the tilt. How much do you lose between 0° and 20°?
7. Azimuth: east, south, west and north, with 15°. Is a roof to the east a bad roof here?
8. DC to AC ratio: 1.0, 1.2, 1.5, 2.0. From where on does the inverter cut off much energy?
9. See it: `python3 live/live.py roof` shows the roof with sun and shadow for each hour. Move tilt, direction and day. Its energy is only an estimate (about 3% below SAM). Why does the best tilt in June point north?
10. Strings: a module has V_oc = 37.6 V at 25 °C, −0.29%/°C, and the coldest morning has 18 °C. How many modules fit on an inverter with 600 V?""",
checks=r"""
num :: Yearly energy by hand :: 7254 :: 1 :: kWh :: 5 · 5.3 · 365 · 0.75. :: Multiply.
num :: Yearly energy in SAM with tilt 10° :: 7416 :: 1.5 :: kWh :: Capacity factor 16.9%. :: Step 5.
num :: Best tilt of the list :: 20 :: 0 :: degrees :: Near the latitude of 18°. :: Compare 15, 20 and 30.
num :: Loss of a wall (90°) against 10° :: 49.6 :: 3 :: % :: 3,739 kWh instead of 7,416. :: 1 − ratio.
rng :: Loss of a roof to the east against south, tilt 15° :: 4.3 :: 6.5 :: % :: 7,085 against 7,482 kWh. Near the equator, the direction is not so important. :: Azimuth 90 and 180.
num :: Largest number of modules in a string with 600 V :: 15 :: 0 ::  :: 37.6 · 1.0203 = 38.4 V for each module. :: 7 °C colder than 25 °C.
mc :: A roof should have at least 10° also when 5° gives the same energy. Why? :: Rain can wash the dust away :: It looks better :: The inverter needs it :: The sun is lower :: Flat modules become dirty.
num :: The same inverter with the real module LONGi LR6-72PH-370M (`modules.csv`): largest number in a string at 18 °C :: 12 :: 0 ::  :: 48.3 + 7 · 0.137 = 49.3 V for each module. :: V_oc and its change with the temperature.
""", fixes="""
Another energy, some percent away :: Compare all inputs: DC to AC ratio, losses, mount. New versions of SAM have other default values.
The weather file does not appear :: Add the **folder**, not the file, and press Refresh library.
""", sol="Tilt 0/5/10/15/20/30/45/90: 7146, 7304, 7416, 7482, 7502, 7409, 6944, 3739 kWh.\nEast 7085, south 7482, west 6967, north 6561 kWh (15°).\nDC to AC 1.0/1.2/1.5/2.0: 7399, 7416, 7387, 6709 kWh.", more="Add a shade: draw the horizon of your own home, and put it into the shading table.")

lab(4, "Design the blade of a wind turbine", tool="XFOIL or QBlade, Octave", time="90 min", tested="Tested with XFOIL 6.99 and Octave 8.4. QBlade is not tested", links=[Z, XF, QB, OC],
goal="Find the best angle of an airfoil with XFOIL, compute width and twist of the blade, and check the rotor with blade element theory.",
hand=r"""
Rotor with R = 2 m, 3 blades, tip speed ratio 6. In the middle of the blade, the local ratio is λ_r = 3.
$ \varphi&=\tfrac23\arctan\frac{1}{\lambda_r}
$ c&=\frac{8\pi r}{B\,C_L}(1-\cos\varphi)
Compute φ in degrees, and the width c at r = 1 m with C_L = 1.25.""",
steps="""
1. Do the calculation by hand.
2. XFOIL, line by line: `NACA 4412`, `PANE`, `OPER`, `VISC 200000`, `ITER 200`, `PACC`, `polar.txt`, empty line, `ASEQ -2 14 0.5`, `PACC`.
3. Open `polar.txt`. Compute CL/CD for each angle. Where is the maximum? (If XFOIL does not run, use `polar_example.txt`.)
4. Do the same for a Reynolds number of 1,000,000. Why are large turbines better?
5. Open `rotor.m`. Write the best angle, CL, the twist and the width along the blade.
6. `octave rotor.m`. The rotor must reach Cp = 0.42 or more at the tip speed ratio 6.
7. Open the live view (`python3 live/live.py rotor.m`): your width and twist become blades. Compare the start values with your design. Then change the twist by +3° everywhere. How much power do you lose?
8. The power at 8 m/s: compute 0.5 ρ A v³ Cp by hand, and compare.
9. QBlade: import the airfoil, build the same blade, and look at the 3D picture and the Cp curve.""",
checks=r"""
num :: The CODE :: 5520 :: 0 ::  :: Cp at the tip speed ratio 6. :: octave rotor.m.
num :: φ in the middle of the blade :: 12.3 :: 1.5 :: degrees :: 2/3 · 18.4°. :: arctan(1/3).
num :: Width in the middle by hand :: 154 :: 2 :: mm :: 25.13/3.75 · 0.0229. :: cos 12.3° = 0.9771.
rng :: Best angle of attack at Re = 200,000 :: 7 :: 8.5 :: degrees :: About 7.5° with CL/CD = 78. :: The maximum of CL/CD.
rng :: Best CL/CD at Re = 1,000,000 :: 125 :: 140 ::  :: About 133. :: Second polar.
num :: Power in the wind at 8 m/s for this rotor :: 3796 :: 1 :: W :: 0.59 · 12.57 · 512. :: Without Cp.
mc :: Your Cp is 0.65. What do you do? :: Search the error: more than 0.593 (Betz) is impossible :: Build it at once :: Take more blades :: Ask for a patent :: A limit of nature.
mc :: Look along your blade in the live view, from the root to the tip. Why is it twisted? :: Outside, the blade moves faster, and the wind comes from another direction :: It makes the blade stiffer :: Rain runs off :: It is easier to paint :: Speed of the blade against speed of the wind.
""", fixes="""
XFOIL says "Convergence failed" :: Smaller steps (0.25°), or more iterations (`ITER 300`).
"Floating point exception" in Ubuntu :: See the setup text. Take the Windows version, or QBlade.
The Cp is very small :: The twist is in degrees, and φ from `atan` in radians.
""", sol="[~, i] = max(cl ./ cd);  alpha = al(i);  CL = cl(i);\nphi = 2 / 3 * atan(1 ./ lr);\ntwist = phi * 180 / pi - alpha;\nchord = 8 * pi * r ./ (B * CL) .* (1 - cos(phi));", more="Print one blade in small with a 3D printer, or carve it from wood after a drawing with ten sections.")

lab(5, "A small water power plant", tool="LibreOffice, EPANET", time="75 min", tested="Tested with the EPANET 2.2 engine (wntr). The window of EPANET is not tested", links=[Z, EP, LO],
goal="Read three years of river flow, choose the flow of the turbine, and find the cheapest pipe that does not waste the water.",
hand=r"""
Flow 85 liters each second, height 45 m, efficiency of turbine and generator together 72%.
$ P=\eta\,\rho\,g\,Q\,H
Compute the power without losses in the pipe. Then with 10% loss of height.""",
steps="""
1. Do the calculation by hand.
2. Open `river.csv` (1,095 days). Sort the flow from large to small. The rank divided by 1,095 is the part of the time with this flow or more: the flow duration curve. Draw it.
3. Read Q90: the flow that is there on 90% of the days.
4. 30 liters each second must always stay in the river for fish and people. On how many percent of the days can the turbine take 85?
5. EPANET: File, Import, Network, `penstock.inp`. Look at the four points and three pipes.
6. Run the analysis with 200 mm. Read the pressure at TURBINE: this is the height that is left.
7. Try 160, 200, 225, 250, 280 and 315 mm (all three pipes). Make a table: height, loss, speed of the water, power.
8. Which is the smallest pipe with at most 10% loss?
9. Open the live view (`python3 live/live.py penstock.inp`): it shows your three pipes on the hill, and the height that is left. With 160 mm, the pressure at BEND1 is negative. What does this mean for the pipe?
10. The valve closes suddenly. Compute the shock: Δp = ρ·a·v with a = 400 m/s for a plastic pipe.""",
checks=r"""
num :: Power without losses :: 27.0 :: 1 :: kW :: 0.72 · 9.81 · 0.085 · 45. :: ρ·g·Q = 0.834 kN/s.
num :: Q90 of the river :: 88 :: 3 :: l/s :: The flow on 90% of the days. :: Sorted list, line 986.
num :: Days on which 85 + 30 l/s are there :: 80 :: 2.5 :: % :: COUNTIF of flow at least 115. :: Divide by 1,095.
num :: Height at the turbine with 200 mm :: 33.4 :: 1.5 :: m :: 11.6 m are lost: 26%. :: Pressure at TURBINE.
num :: Smallest pipe with at most 10% loss :: 250 :: 0 :: mm :: 41.0 m are left. :: 4.5 m may be lost.
num :: Power with this pipe :: 24.6 :: 1.5 :: kW :: 0.72 · 9.81 · 0.085 · 41.0. :: Use the height that is left.
mc :: Which turbine fits 41 m and 85 l/s? :: Crossflow (Banki) or Francis :: Pelton with one nozzle :: Kaplan :: A wind turbine :: Pelton needs more height, Kaplan needs less.
num :: Only the first pipe (P1) gets 250 mm, the others stay at 200 mm. Height at the turbine :: 36.1 :: 2 :: m :: The first pipe has the smallest pressure, but the loss is in all three. :: Change one line of the file, and look at the live view or EPANET.
""", fixes="""
The pressure is in psi :: The file uses LPS and meters. Import it as a network, do not type it again.
The loss does not change :: Change the diameter of all three pipes, and run again.
""", sol="160 mm: 10.8 m, 200: 33.4, 225: 38.4, 250: 41.0, 280: 42.7, 315: 43.7 m.", more="Ask your barangay or the DOE for a real small river, and estimate flow and height yourself.")

lab(6, "Size a battery with 8,760 hours", tool="LibreOffice or Excel", time="75 min", tested="Numbers tested with Python", links=[Z, LO],
goal="Follow the battery of an island village through a whole year, hour by hour, and find the smallest one that is good enough.",
hand=r"""
The village uses 290 kWh each day. One kWp of solar gives 4.0 kWh each day.
$ P&=\frac{E}{4.0\,\eta}
$ C&=\frac{E_{night}}{DoD}
Compute the solar power for η = 0.8. Then the size of the battery for a night with 180 kWh and a depth of discharge of 80%.""",
steps="""
1. Do the calculation by hand.
2. Open `village.csv`: load, output of 1 kWp of solar, output of a wind turbine (for later).
3. At the top, make cells for PV = 100 kWp and C = 200 kWh (usable), and the efficiency 0.95 for one way.
4. Column "net" = PV · solar − load.
5. Column "battery": if net > 0: `=MIN(C, old + net*0.95)`. If not: `=MAX(0, old + net/0.95)`. Start with a full battery.
6. Column "missing": if net < 0 and the battery could not give all: `=MAX(0, -net - old*0.95)`, else 0.
7. Compute the missing energy in % of the load.
8. Try C = 100, 200, 300, 400, 500 kWh. Draw the curve. Why does it become flat?
9. Now PV = 120 kWp, and the same again. What is cheaper: more modules or more battery? Take ₱40,000 for 1 kWp and ₱15,000 for 1 kWh.
10. Find the worst week of the year, and draw it.""",
checks=r"""
num :: Solar power by hand :: 90.6 :: 1 :: kWp :: 290/3.2. :: 4.0 · 0.8.
num :: Battery by hand :: 225 :: 0.5 :: kWh :: 180/0.8. :: The real size, not the usable one.
rng :: Missing energy with 100 kWp and 200 kWh :: 4.6 :: 5.3 :: % :: About 5.0%. :: Sum of missing/sum of load.
rng :: The same with 400 kWh :: 1.9 :: 2.4 :: % :: Twice the battery, but still 40% of the missing energy. :: About 2.1%.
rng :: The same with 120 kWp and 200 kWh :: 3.0 :: 3.6 :: % :: About 3.3%. For the same money, modules help twice as much as a battery here. :: 20 kWp cost ₱800,000, 200 kWh cost ₱3,000,000.
mc :: The missing hours come mostly after three dark days. What is the best answer for a real village? :: A small diesel generator for these few hours :: A ten times larger battery :: No light :: More cables :: See the final project.
""", fixes="""
The battery is never empty :: Check the sign of "net" and the MAX with 0.
The program becomes slow :: Switch off the automatic calculation while you copy the formulas.
""", sol="100 kWp: 100 kWh 29.6%, 200 kWh 5.0%, 300 kWh 3.2%, 400 kWh 2.1%, 500 kWh 1.4%.\n120 kWp: 200 kWh 3.3%, 300 kWh 1.9%.", more="Move the pumping of water (30 kWh each day) from the night to noon. How much smaller can the battery be?")

lab(7, "From DC to a clean 230 V", tool="ngspice", time="75 min", tested="Tested with ngspice 42 and the live bench", links=[Z, NG],
goal="Design modulation and filter of a 3 kW inverter: the right voltage, clean sine, small ripple, and parts that are not too large.",
hand=r"""
400 V DC, 230 V, 60 Hz, 3 kW, 16 kHz. The bridge switches with three levels.
$ M&=\frac{230\sqrt2}{400}
$ \Delta I&=\frac{V_{dc}}{8\,L_1f_s}
Compute M. Then L₁ for a ripple of 4 A.""",
steps="""
1. Do the calculation by hand.
2. Open `inverter.sp`, and draw the circuit: bridge, L1, C with RD, L2, load.
3. Run it with the given values on the live bench (`python3 bench/bench.py inverter.sp`), or type `plot v(o1,b)`. The voltage is not clean, and one part smokes. Follow the current through the bridge in both halves of the sine.
4. M: the filter and the resistances change the voltage a little. Reach 230 V within 1%.
5. L1: the ripple may be 4.6 A at most.
6. C and L2: they take the rest of the switching frequency away. The resonance must be above 600 Hz (ten times 60 Hz) and below 8 kHz: f = 1/(2π√(L_p C)) with L_p = L1·L2/(L1 + L2).
7. C may take at most 5% of the power. The inductors may take at most 5% of the voltage.
8. Note the CODE.
9. Look into a data sheet of a real inverter: which THD does it promise? What does anti-islanding mean, and which persons does it protect?""",
checks=r"""
num :: The CODE :: 3891 :: 0 ::  :: Voltage, THD, ripple, C and L. :: Printed at the end.
num :: M by hand :: 0.813 :: 0.5 ::  :: 325.3/400. :: Peak value by DC voltage.
num :: L₁ for a ripple of 4 A :: 0.78 :: 2 :: mH :: 400/(8 · 4 · 16,000). :: Turn the formula around.
num :: Largest C for 5% of 3 kW :: 7.5 :: 2 :: µF :: 150/(377 · 230²). :: Q = ωCV².
mc :: The grid is switched off for repair, but your inverter goes on. What is the danger? :: The workers on the line get a shock :: The modules break :: The meter runs backwards :: Nothing :: Anti-islanding must stop it.
mc :: Why does the inverter need at least about 340 V DC for 230 V AC? :: The peak of the sine is 325 V, and some reserve is needed :: The modules like it :: 230 + 110 :: Because of the fuse :: M cannot be above 1.
mc :: With the given values, the resistor RD smokes on the live bench. Why? :: The ripple current of L1 is large, and it goes through C and RD :: The load current goes through RD :: The DC voltage lies across RD :: The transistors heat it :: P = RD · I², with the current that the load does not take.
""", fixes="""
The THD stays above 2% :: C or L2 is too small, or the resonance is near a harmonic.
"the inductors are too large" :: L1 + L2 may be about 2.3 mH at most.
""", sol="M = 0.82, L1 = 1.2m, C = 4.7u, L2 = 0.4m, RD = 3: 230.9 V, THD 1.5%, ripple 3.0 A, C takes 3.1%, 3.4% voltage drop.", more="Add the grid as a voltage source, and send 3 kW into it: you need a small angle between both voltages.")

lab(8, "Is it worth the money?", tool="LibreOffice, SAM", time="60 min", tested="Numbers tested with Python and PySAM 8.0", links=[Z, LO, SAM],
goal="Compute payback, net present value, internal rate of return and LCOE of the roof from Lab 3, with net metering.",
hand=r"""
The roof costs ₱300,000 and gives 7,416 kWh in the first year. 60% is used at home (₱12 saved), 40% goes to the grid (₱6 credit).
$ S&=E(0.6\cdot12+0.4\cdot6)
$ T&=\frac{300\,000}{S-4\,500}
Compute the savings of the first year, and the simple payback. The yearly service costs ₱4,500.""",
steps="""
1. Do the calculation by hand.
2. Make a table for 20 years: energy (0.5% less each year), savings, service, cash flow, discount factor for 8%, present value, sum.
3. NPV = sum of the present values − 300,000.
4. IRR: use the function IRR() on the cash flow, with −300,000 in the year 0.
5. LCOE = (300,000 + present value of the service)/(present value of the energy). Compare with ₱12.
6. SAM has the "LCOE Calculator (FCR Method)". Enter capital cost, fixed cost, and the fixed charge rate CRF(8%, 20 years) = 10.19%. It gives almost the same.
7. What if only 30% is used at home? What if the price of electricity rises by 3% each year?
8. Look up the present net metering rules of the ERC: largest size, price of the export, papers. Write the source and the date.
9. RA 9513: list three advantages for a company with a solar plant.""",
checks=r"""
num :: Savings of the first year :: 71194 :: 0.3 :: ₱ :: 7,416 · 9.6. :: 7.2 + 2.4.
num :: Simple payback :: 4.50 :: 1 :: years :: 300,000/66,694. :: Take the service away.
num :: NPV with 8% and 20 years :: 330832 :: 0.7 :: ₱ :: More than zero: do it. :: With 0.5% less energy each year.
num :: IRR :: 21.3 :: 1.5 :: % :: Far above 8%. :: Function IRR().
num :: LCOE :: 4.89 :: 1 :: ₱/kWh :: Less than half of the price from the utility. :: Discount the energy too.
mc :: Two offers have the same payback of 5 years. A lives 20 years, B lives 8 years. Which one is better? :: A: the payback does not see what comes later, the NPV does :: B, because it is smaller :: They are equal :: Nobody can say :: Payback is only a first look.
""", fixes="""
The NPV is too high :: The money of the first year is already divided by 1.08.
IRR() shows an error :: The first cash flow must be negative.
""", sol="Year 1: 7,416 kWh, ₱71,194 savings, ₱66,694 cash flow. NPV ₱330,832, IRR 21.3%, LCOE ₱4.89, discounted payback in the 6th year.", more="Ask three companies for a real offer for a 5 kW roof, and compare them with your table.")

lab(9, "Final project: light for an island", m=8, project=True, tool="Octave, SAM and all others", time="8 to 12 hours", tested="Tested with Octave 8.4 and the live view", links=[Z, OC, SAM],
goal="""An island village runs on a diesel generator: ₱30 and more for each kWh. Design a hybrid plant with sun, wind, battery and a little diesel. Write its control, find the cheapest sizes, and make the documents.

| Rule | Value
| Missing energy | none
| Renewable part | at least 85%
| Price | at most ₱10.50 for each kWh (8% interest)
| Diesel | 35 kW, runs with 30 to 100% of its power, or not at all""",
hand=r"""
Take one hour: load 26 kW, sun 0, wind 4 kW. The battery has 15 kWh left, and the efficiency is 0.95.
$ P_{bat}&=15\cdot0.95
$ P_{diesel}&=26-4-P_{bat}
Compute both. May the diesel run with this power? What happens with the energy that is too much?""",
steps="""
1. Do the hour by hand.
2. Draw the control as a flow chart: too much energy? Battery full? Something missing? Battery empty?
3. Open `village.m`. Write the control in "your work 2". The program checks that no energy comes from nothing.
4. Test it with PV = 100, NW = 0, CAP = 200. The price must be about ₱11.0. Then open the live view (`python3 live/live.py village.m`): the island through one year, with your sizes and your control. Look at the button "darkest week".
5. Change the sizes. Make a table with at least ten designs: price, renewable part, hours of diesel, energy thrown away.
6. Find a design for at most ₱10.50, and note the CODE. Then look around it: is there a still cheaper one?
7. What does the last 5% to 100% renewable cost? Draw the price over the renewable part.
8. Check the solar part with SAM, and make the strings (Lab 3). Choose modules, inverters, battery and turbine from real data sheets.
9. Draw the single-line diagram with protection, and a plan of the place: shade, wind, distance to the houses, typhoon.
10. Grid: longest cable, voltage drop at most 5%, earthing and lightning protection.
11. Money: investment, who pays, price for the families, savings for a new battery after 12 years.
12. Risks and people: who repairs it, spare parts, training, old batteries.
13. Report with ten pages, and a talk with five minutes for the mayor, without technical words.""",
checks=r"""
num :: The CODE :: 9408 :: 0 ::  :: Control and sizes. :: octave village.m.
num :: Battery power of the hand example :: 14.25 :: 0.5 :: kW :: 15 · 0.95 for one hour. :: Losses first.
num :: Diesel power that is needed :: 7.75 :: 1 :: kW :: But 30% of 35 kW is 10.5 kW: the rest charges the battery. :: 26 − 4 − 14.25.
rng :: Price of your best design :: 10.2 :: 10.5 :: ₱/kWh :: We found 10.31. :: The first number of the output.
rng :: Renewable part of your best design :: 85 :: 99 :: % :: We have 95.0%. :: Second number.
mc :: Why does the cheapest design throw energy away? :: More modules are cheaper than a battery for the few dark days :: The control is wrong :: The sun is too weak :: The battery is broken :: Some waste is normal.
mc :: What do you do with the energy that is thrown away? :: Pump water, make ice, charge boats: loads that can wait :: Heat the air :: Nothing is possible :: Sell it to Manila :: Flexible loads make the plant cheaper.
mc :: In the darkest week of the live view, the battery stays almost empty for days. What would a battery with twice the size change in this week? :: Almost nothing: there is no energy to fill it :: It would solve the problem :: The sun would shine more :: The load would fall :: A battery stores energy, it does not make it.
""", fixes="""
"your control makes energy from nothing" :: soc must fall by taken/0.95, and rise by charged · 0.95.
"the diesel runs with 30% to 100%" :: `gen = min(G, max(-net, 0.3 * G))`, only if something is missing.
The price is above ₱20 :: The diesel runs most of the time: the battery never gives its energy.
""", sol="PV = 80, NW = 1, CAP = 175: ₱10.31, 95.0% renewable, 453 hours of diesel.\n\nif net < 0\n  fromBattery = min(-net, soc * e);\n  soc -= fromBattery / e; net += fromBattery;\n  if net < -1e-9\n    gen = min(G, max(-net, 0.3 * G)); net += gen;\n  end\nend\nif net > 0\n  charge = min(net, (CAP - soc) / e);\n  soc += charge * e; net -= charge;\nend", more="Compare your result with HOMER, or with the REopt web tool of the NREL.")
if __name__ == "__main__": write("renew", SETUP)
if __name__ == "__main__":
    import json
    j = json.load(open(ROOT / "tools/labs/psu/bench/boards/inverter.json")); need = {p["model"]["name"] + ".glb" for p in j["parts"]}
    pack("renew", shared={"bench": ("psu/bench", lambda r: "/" not in r or r.startswith("boards/inverter") or r.split("/")[-1] in need)})

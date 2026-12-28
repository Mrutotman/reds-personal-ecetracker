"""Labs of ECEN 352: circuit simulation with ngspice, board design with KiCad. Files: tools/labs/psu, run with ngspice 42."""
from labkit import *
Z = ziplink("psu"); NG = ("Get ngspice", "https://ngspice.sourceforge.io/download.html"); LT = ("LTspice", "https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html"); KC = ("KiCad", "https://www.kicad.org/download/")
L = [Z, NG]; T = "Tested with ngspice 42"
SETUP = r"""
In this course you design power supplies in a circuit simulator, before anything can burn. At the end you make a real board.

**ngspice** (all labs) is free for Windows, macOS and Linux. Ubuntu or WSL: `sudo apt install ngspice`. Each file has a part "your work" with a few part values. Change them with a text editor, and start for example `ngspice buck.sp`. The file measures your circuit, says what is wrong, and prints a **CODE** when all requirements are met.

**The live bench** shows the same file on a real board. Start `python3 bench/bench.py buck.sp`, and open the address that it prints (http://localhost:8391/). Leave it open, change a value in your file, and save. ngspice runs again at once: you see the current on the copper, the waves on an oscilloscope in slow motion, the temperature of each part, and smoke when a part gets too much. It needs Python 3 and ngspice, nothing else. The parts are the detailed models that KiCad users put on their boards.

**Look at the waves:** after the run, type `plot v(out)` or `plot i(L1)` in the ngspice window. `quit` ends it.

**LTspice** (Windows, macOS) is what many engineers use. The circuits work there too, but without the automatic check: delete the part from `.control` to `.endc`. I did not test this.

**KiCad** (project) draws the schematic and the board. The project in the zip is made with KiCad 7, and newer versions open it too.

**Careful with real circuits:** labs 4 and 7 are about mains voltage. Only simulate them. Never build or open them without a teacher.
"""
lab(1, "Test a power supply like a factory", tool="ngspice", time="45 min", tested=T, links=[*L, LT],
goal="A finished 12 V supply is hidden in a box. Find its data by measuring: regulation, ripple and current limit. Then write its data sheet.",
hand=r"""
Another supply gives 12.10 V without load and 11.95 V with 5 A. It takes 68 W from the mains at full load.
$ LR&=\frac{12.10-11.95}{11.95}\times100
$ \eta&=\frac{11.95(5)}{68}\times100
Compute both.""",
steps="""
1. Do the calculation by hand.
2. Open `supply.sp`. You may change only the load `IL`. Do not look into the box (yet).
3. Run it with 0, 1, 2, 3, 4 and 5 A. Write down the mean voltage and the ripple.
4. Compute the load regulation from 0 to 5 A.
5. Look at the ripple on the live bench (`python3 bench/bench.py supply.sp`), or with `plot v(out) xlimit 28m 45m`. Then zoom in. You see two different frequencies. Which one comes from the mains, which one from the switching?
6. Find the current limit: raise the load in steps of 0.1 A above 6 A. At which current does the voltage break down?
7. What does the supply do in a short circuit? Why is this limit good for your circuit?
8. Write the data sheet: output, regulation, ripple, limit, conditions of the test.""",
checks=r"""
num :: Load regulation of the hand example :: 1.26 :: 2 :: % :: 0.15/11.95. :: Divide by the full-load voltage.
num :: Efficiency of the hand example :: 87.9 :: 1 :: % :: 59.75/68. :: Output by input.
num :: Load regulation of the box, 0 to 5 A :: 0.64 :: 5 :: % :: (12.100 − 12.023)/12.023. :: Two runs.
rng :: Ripple of the box, peak to peak :: 45 :: 54 :: mV :: About 50 mV. :: The last line of the output.
num :: Largest current before the voltage breaks down :: 6.2 :: 1.7 :: A :: The limit is 24% above 5 A. :: Steps of 0.1 A.
mc :: Why does the ripple have a slow part with 120 Hz? :: The rectifier charges the first capacitor two times in each period of 60 Hz :: The load has 120 Hz :: The regulator switches with 120 Hz :: The cable is long :: Full-wave rectifier.
num :: Zoom into the fast ripple on the bench. What is the switching frequency of the box? :: 100 :: 8 :: kHz :: One wave takes 10 µs. :: Count the divisions of one wave, and use the time for one division.
""", fixes="""
`plot` does not open a window :: Start without `-b`. On Windows, use `ngspice.exe`, not `ngspice_con.exe`.
The values do not change :: Save the file before you run it again.
""", sol="IL = 0: 12.100 V, IL = 5: 12.023 V, ripple 49.7 mV. Above 6.2 A the voltage falls by 20 V for each ampere.", more="Now open the box, and explain which line of the netlist makes which property.")

lab(2, "Linear regulator from single parts", tool="ngspice", time="60 min", tested=T, links=L,
goal="Choose three resistors, so that a regulator with transistors gives 9 V from 11.5 V to 20 V, and see where the heat comes from.",
hand=r"""
Reference: Zener diode and transistor, together about 5.4 V.
$ V_o&=5.4\left(1+\frac{R_1}{R_2}\right)
$ P&=(V_{in}-V_o)\,I
Choose R₁ and R₂ (E24 series, 1 to 10 kΩ) for 9 V. Then compute the heat with 15 V at the input and 0.6 A.""",
steps="""
1. Do the calculation by hand.
2. Draw the circuit from the netlist: pass transistor Q1 with driver Q2, error amplifier Q3, reference D1.
3. Put your R1 and R2 into the file, and run it. Is the output 9 V within 1%?
4. RB feeds the base of the pass transistor. With a small RB, the input disturbs the reference: the output moves. Try 820 Ω, 2.2 kΩ, 4.7 kΩ.
5. With a very large RB, the regulator gives up at a low input voltage. Try 47 kΩ.
6. Find values that keep all rules, and note the CODE.
7. Open the live bench with `linear.sp`. The input goes from 9 V to 20 V in slow motion. Watch the transistor Q1 on its heat sink, and switch the thermal camera on. At which input voltage does it pass 125 °C?
8. The line "ripple_dB" tells how much of a ripple at the input reaches the output. How many times smaller is it?
9. Compute the heat sink: T_J at most 125 °C, air 40 °C, θ_JC = 3, θ_CS = 0.5 °C/W.""",
checks=r"""
num :: The CODE :: 3472 :: 0 ::  :: Voltage, line regulation and lowest input. :: Printed at the end.
num :: R₁/R₂ for 9 V :: 0.667 :: 2 ::  :: 9/5.4 − 1. For example 1.8 kΩ and 2.7 kΩ. :: Turn the formula around.
num :: Heat in the pass transistor at 15 V :: 3.6 :: 3 :: W :: 6 V · 0.6 A. :: The output has only 5.4 W.
num :: Largest θ of the heat sink :: 20.1 :: 2 :: °C/W :: 85/3.6 − 3.5. :: Take away the two other resistances.
num :: Efficiency at 15 V :: 60 :: 2 :: % :: 9/15. :: Same current in and out.
mc :: The input is 9.5 V. What does the output do? :: It falls below 9 V: the regulator needs about 1.7 V for itself :: It stays at 9 V :: It rises :: It oscillates :: Dropout voltage.
num :: On the bench, Q1 has 23.6 °C/W to the air (25 °C). At which input voltage does it reach 125 °C? :: 16.1 :: 3 :: V :: 100/23.6 = 4.24 W, divided by 0.6 A = 7.1 V, plus 9 V. :: Move the slider "Position" and read the temperature.
""", fixes="""
The output is 8.6 V, not 9 V :: The current into the base of Q3 and the reference are not ideal. Change R1 a little.
"RB is too large" :: The base current is missing at 11.5 V.
""", sol="R1 = 1.8k, R2 = 2.7k, RB = 4.7k: 9.00 V, 124 mV between 13 and 20 V, works down to about 10.7 V.", more="Add a current limit: a resistor of 0.7 Ω and one transistor.")

lab(3, "Design a buck converter", tool="ngspice", time="75 min", tested=T, links=[*L, LT],
goal="Choose duty cycle, inductor and capacitor for 12 V to 5 V, 3 A. The simulation checks ripple, voltage and efficiency.",
hand=r"""
The frequency is 300 kHz. The inductor ripple may be 30% of the load current.
$ D&=\frac{5}{12}
$ L&=\frac{V_o(1-D)}{f_s\,\Delta I}
Compute D and L. Then compute the peak current with L = 12 µH.""",
steps="""
1. Do the calculation by hand.
2. Put your values into `buck.sp`, and run it.
3. The output is a little below 5 V. Where is the voltage lost? Correct D.
4. Open the live bench with `buck.sp`. Follow the current: red while the switch is on, blue while the diode conducts, yellow through the inductor all the time. Mark on-time and off-time on the oscilloscope.
5. Output ripple: compute ΔI · ESR and ΔI/(8 f C). Which part is larger with your capacitor?
6. Change the values until the CODE comes. The rules: 5 V within 1%, inductor ripple 0.55 to 0.95 A, output ripple below 20 mV.
7. Replace the diode by a switch in your mind (synchronous rectifier): how much of the loss disappears? Use the diode voltage of about 0.4 V.
8. Load with 0.3 A (RL = 16.667): what happens to the current of the inductor?""",
checks=r"""
num :: The CODE :: 5086 :: 0 ::  :: All rules. :: Printed at the end.
num :: Duty cycle without losses :: 0.417 :: 1 ::  :: 5/12. :: Output by input.
num :: Inductor for a ripple of 0.9 A :: 10.8 :: 2 :: µH :: 5 · 0.583/(300k · 0.9). :: Take 12 µH.
num :: Peak current with 12 µH :: 3.41 :: 1.5 :: A :: 3 + 0.81/2. :: Half of the ripple goes up.
rng :: Efficiency with your values :: 91 :: 96 :: % :: About 93.7%. :: The line "eff".
mc :: At a small load, the inductor current reaches zero in each period. What is this called? :: Discontinuous mode (DCM): the voltage rises if D stays the same :: Saturation :: Short circuit :: Resonance :: The control must make D smaller.
mc :: Which part is the hottest on the bench, and why? :: The diode D1: it carries the load current for more than half of the time, with 0.4 V across it :: The switch Q1: it has 12 V all the time :: The capacitor C2: it carries 3 A :: The driver chip: it works at 300 kHz :: Compare the watts in the table "Heat".
""", fixes="""
The output is 4.9 V :: Diode and resistances take a part. Raise D a little (about 0.44).
"the inductor is larger than necessary" :: A large inductor is expensive, and slow after a load step.
""", sol="D = 0.443, L = 12u, C = 100u, ESR = 8m: 5.00 V, ripple 0.86 A, efficiency about 93.7%.", more="Change the frequency to 1 MHz, choose new parts, and compare the size.")

lab(4, "Design a flyback charger", tool="ngspice", time="90 min", tested=T, links=L,
goal="Choose transformer, duty cycle and clamp for a 12 V, 2 A adapter. The switch must survive the highest input voltage.",
hand=r"""
A flyback for 12 V, 2 A works in discontinuous mode at 65 kHz with an efficiency of 85%. The lowest input is 120 V DC, and the on-time is 45%.
$ P_{in}&=\frac{24}{0.85}
$ L_p&=\frac{(V_{in}D)^2}{2P_{in}f_s}
Compute L_p, and the peak current V_in·D/(L_p·f_s).""",
steps="""
1. Do the calculation by hand.
2. Open `flyback.sp`, and draw the circuit. `Llk` is the leakage inductance: 1.5% of L_p.
3. Run it on the live bench with the given values. Read the list of problems. One part smokes: why? The transformer on the board has 60 turns, and the number of yellow turns comes from your n.
4. The turns ratio n decides about the switch: V_DS = V_in + n·V_o + spike. And about the output diode: V_in/n + V_o. Compute both for 370 V and n = 9.
5. RSN is the resistor of the clamp. A smaller value gives a smaller spike, but more loss. Try 150 kΩ and 47 kΩ.
6. Find values that keep all rules, and note the CODE.
7. `plot v(d)`: mark on-time, spike, transfer of energy, ringing.
8. Write down which parts of a real adapter keep you safe: distance on the board, optocoupler, Y capacitor, fuse. Never open one that was just plugged in.""",
checks=r"""
num :: The CODE :: 6219 :: 0 ::  :: Voltage, current, switch and diode. :: Printed at the end.
num :: Primary inductance by hand :: 794 :: 2 :: µH :: 54²/(2 · 28.2 · 65k). :: 120 · 0.45 = 54.
num :: Peak primary current by hand :: 1.05 :: 2 :: A :: 54/(794µ · 65k). :: Volt-seconds by inductance.
num :: Voltage of the output diode at 370 V with n = 9 :: 53.1 :: 1.5 :: V :: 370/9 + 12. :: Take a 100 V type.
rng :: Voltage at the switch at 370 V in your design :: 480 :: 600 :: V :: Our design: 569 V. :: The line "vds_370v".
mc :: What happens with a larger turns ratio n? :: The switch sees more voltage, and the output diode sees less :: Both see less :: Both see more :: Nothing :: Reflected voltage n·V_o.
mc :: With the given values, a part smokes on the bench. What kills it? :: The switch gets about 808 V at the highest input, and it is a 700 V type :: The switch gets too hot: 43 °C :: The output diode gets 40 V :: The capacitor has the wrong polarity :: Read the red label.
""", fixes="""
The output is too high :: In discontinuous mode, the power goes with (V_in·D)²/L_p. Make D smaller, or L_p larger.
The simulation needs long :: It simulates 780 periods. Some seconds are normal.
""", sol="Lp = 750u, n = 9, D = 0.40, RSN = 47k: 11.7 V, 1.0 A peak, 569 V at the switch.", more="Add the control: an optocoupler and a TL431. Which part measures the output voltage?")

lab(5, "Wind your own inductor", tool="ngspice", time="75 min", tested=T, links=L,
goal="Choose turns, air gap and wire on a real ferrite core E 25/13/7 (EF25), material N87. The simulation shows what saturation does to the current.",
hand=r"""
Core with A_e = 52 mm², 14 turns, air gap 0.45 mm. The ferrite counts like 0.0285 mm of air.
$ L&=\frac{\mu_0N^2A_e}{g+0.0285\ \text{mm}}
$ B&=\frac{L\,I_{pk}}{N\,A_e}
Compute L (µ₀ = 1.257·10⁻⁶), and B for a peak current of 5.8 A.""",
steps="""
1. Do the calculation by hand.
2. Open `inductor.sp`: your inductor works in a buck converter with 24 V to 12 V, 5 A.
3. Open the live bench with `inductor.sp`: 10 turns, 0.1 mm. The core on the board has the sizes of the catalog, and your turns, your wire and your gap. Look at the current on the oscilloscope. The peaks are the saturation.
4. Make the air gap larger. What happens to B, and what to the ripple?
5. More turns: the ripple becomes smaller. What limits the turns?
6. The wire: at most 5.2 A for each mm², and the copper may fill 40% of the window (60 mm²).
7. Find values that keep all four rules, and note the CODE.
8. The skin depth at 150 kHz is 0.17 mm. Which wire do you take: one thick wire, or many thin ones (litz)?
9. If you have a core and an LC meter: wind it, and compare L.""",
checks=r"""
num :: The CODE :: 7345 :: 0 ::  :: Flux, ripple, wire and window. :: Printed at the end.
num :: L of the hand example :: 26.8 :: 2 :: µH :: 1.257·10⁻⁶ · 196 · 52·10⁻⁶/0.4785·10⁻³. :: Square the turns.
num :: B of the hand example :: 0.213 :: 3 :: T :: 26.8µ · 5.8/(14 · 52·10⁻⁶). :: Below 0.32 T.
num :: Copper in the window: 14 turns with 1 mm² :: 23.3 :: 1 :: % :: 14/60. :: Below 40%.
mc :: Why does a power inductor need an air gap? :: The energy is stored in the gap, and the core saturates later :: The gap cools the core :: It gives more inductance :: It makes less noise :: More gap, less L, more current.
mc :: The core becomes hot at 150 kHz, and B is only 0.2 T. What helps? :: A smaller ripple of B: more turns, or a larger core :: A thinner wire :: No gap :: A lower output voltage only :: Core loss comes from ΔB and f.
rng :: Temperature of your finished inductor on the bench :: 30 :: 48 :: °C :: Our design: 37 °C, with 0.5 W in core and copper together. :: The table "Heat". The core loss uses the numbers of the N87 data sheet.
""", fixes="""
The peak current is 9 A and more :: Saturation. Larger air gap, or more turns with a larger gap.
"more inductance" after a larger gap :: L goes with N². Add two turns.
""", sol="N = 14, gap = 0.45, Acu = 1.0: ripple 1.5 A, B = 0.21 T, 23% of the window. Also 20 turns with 0.8 mm work.", more="Do the design again with a core PQ 20/16: A_e, path and window are in the catalogs of TDK and Ferroxcube. Which of the two cores is smaller on the board?")

lab(6, "Make the control loop stable", tool="ngspice", time="90 min", tested=T, links=L,
goal="Choose five parts of a compensator, so that the buck converter reacts fast and never oscillates.",
hand=r"""
L = 12 µH, C = 100 µF, ESR = 8 mΩ, f_s = 300 kHz.
$ f_0&=\frac{1}{2\pi\sqrt{LC}}
$ f_{ESR}&=\frac{1}{2\pi\,ESR\,C}
Compute both. For the compensator, R₂ and C₁ make the first zero, R₁ and C₃ the second one: both belong near f₀.""",
steps="""
1. Do the calculation by hand.
2. Open the live bench with `loop.sp`. A transistor switches 2 A on after 200 µs. The given values make the converter unstable: the output swings.
3. First zero: choose R2 = 10 kΩ, and C1 so that 1/(2π R₂ C₁) is about half of f₀.
4. Second zero: C3 so that 1/(2π R₁ C₃) is a little above f₀. R3 puts a pole near 200 kHz: 1/(2π R₃ C₃).
5. C2 puts a pole near 300 kHz: 1/(2π R₂ C₂).
6. Run it. Read crossover (fc) and phase margin (pm).
7. More R2 moves the crossover up. Find 25 to 50 kHz with at least 50°.
8. The load step of 2 A may pull the output down by at most 100 mV.
9. Draw gain and phase: `plot vdb(o)` and `plot vp(o)` in the window of the AC analysis (`setplot`).""",
checks=r"""
num :: The CODE :: 1958 :: 0 ::  :: Crossover, phase margin and load step. :: Printed at the end.
num :: Corner of the LC filter :: 4.59 :: 1.5 :: kHz :: 1/(2π√(12µ · 100µ)). :: √ = 3.46·10⁻⁵.
num :: ESR zero :: 199 :: 1.5 :: kHz :: 1/(2π · 8m · 100µ). :: Very high: ceramic capacitors.
rng :: Your phase margin :: 50 :: 80 :: degrees :: Our design: 55°. :: The line "pm".
mc :: The phase margin is 10°. What do you see after a load step? :: Many swings before the output is quiet :: A slow and smooth return :: Nothing :: A higher frequency of the switch :: Little margin, much ringing.
mc :: Why do you not put the crossover at 200 kHz? :: Above about a tenth to a fifth of the switching frequency, delays eat the phase, and the ripple disturbs the control :: The parts are too expensive :: The op amp gets hot :: The output is too small :: Limits of sampling.
rng :: Lowest output voltage after the load step with your compensator :: 4.89 :: 4.96 :: V :: Our design: 4.90 V. :: "vlow" in the output, or the oscilloscope of the bench.
""", fixes="""
pm is negative :: The second zero is missing: C3 is too small, or R3 is too large.
fc is too low :: Raise R2, or C3.
""", sol="R2 = 10k, C1 = 6.8n, C2 = 47p, R3 = 270, C3 = 2.7n: crossover 33 kHz, phase margin 55°, dip 96 mV.", more="Change C to 47 µF. Is your compensator still good? Try other loads too.")

lab(7, "What the supply does to the mains", tool="ngspice", time="75 min", tested=T + ". Only simulate this circuit", links=L,
goal="Measure power factor and harmonics of a rectifier, make them better with a choke, and design a filter against interference.",
hand=r"""
A computer supply takes 60 W at 230 V. The rms current is 0.42 A.
$ PF&=\frac{P}{V_{rms}\,I_{rms}}
$ PF&=\frac{1}{\sqrt{1+THD^2}}
Compute PF, and then the THD (voltage and first harmonic are in phase).""",
steps="""
1. Do the calculation by hand.
2. Open `mains.sp`. Part A is a rectifier with 100 µF and a load of 100 W. The choke is almost zero.
3. Run it. Note PF, THD and rms current. Look at the current on the live bench (`python3 bench/bench.py mains.sp`). Why has it needles? Follow the way through the bridge in both halves of a period.
4. Raise LCH in steps: 5 mH, 10 mH, 20 mH, 30 mH. Make a table. The bench draws the choke in its size: see how it grows.
5. A choke with more than 30 mH would be too heavy. Which PF can you reach?
6. How good is an active PFC (PF = 0.98)? Compute the rms current for 100 W.
7. Part B: the converter pushes noise into the mains. The limit at 150 kHz is 56 dBµV. Choose the common-mode choke LCM and the Y capacitors CY.
8. The Y capacitors let a small current flow to the case. More than 4.7 nF each is not allowed here. Why?
9. Note the CODE.""",
checks=r"""
num :: The CODE :: 8420 :: 0 ::  :: Both parts. :: Printed at the end.
num :: Power factor of the hand example :: 0.621 :: 1 ::  :: 60/96.6. :: 230 · 0.42 = 96.6 VA.
num :: THD of the hand example :: 126 :: 2 :: % :: √(1/0.621² − 1). :: Turn the formula around.
rng :: Power factor without a choke (1 µH) :: 0.44 :: 0.51 ::  :: About 0.48. :: The given values.
num :: Rms current for 100 W with PF = 0.98 :: 0.444 :: 1 :: A :: 100/(230 · 0.98). :: Without PFC it is 0.93 A.
mc :: Why does the utility not like needles of current? :: The rms current and the losses in the lines are larger, and the voltage is bent :: The meter stops :: The frequency changes :: They cost nothing :: Same power, twice the current.
mc :: You touch the metal case of a device without earth, and feel a tingle. Where does it come from? :: From the Y capacitors :: From the fuse :: From the LED :: From the fan :: That is why they are small.
rng :: How long is one needle of current without a choke (1 µH)? :: 1.0 :: 1.6 :: ms :: About 1.3 ms of the 8.3 ms in half a period. :: On the bench: "half a period". Use the time for one division.
""", fixes="""
The noise stays high :: The filter works with the product LCM · CY. First take the largest allowed CY.
"this choke is too large" :: 30 mH is the limit.
""", sol="LCH = 30m, LCM = 22m, CY = 4.7n: PF 0.71, THD 91%, noise 54 dBµV.", more="Simulate a boost converter as PFC with an averaged model, and reach 0.98.")

lab(8, "Charge a lithium cell safely", tool="ngspice", time="60 min", tested=T, links=L,
goal="Set current, end voltage and end of charge of a lithium charger with four resistors. A cell never forgives a wrong end voltage.",
hand=r"""
A cell with 3000 mAh is charged with 0.5C. The end voltage is 4.20 V.
$ I&=0.5\,C
$ V_{end}&=2.5\left(1+\frac{R_A}{R_B}\right)
Compute the current, R_SET = 1200/I, and R_A for R_B = 120 kΩ.""",
steps="""
1. Do the calculation by hand.
2. Open `charger.sp`. One second in the simulation is one minute.
3. Run it with the given values. What would happen to this cell?
4. Put in your values. The charger must stop at 0.05C.
5. Look at current and voltage on the live bench (`python3 bench/bench.py charger.sp`), or with `plot i vb`. Mark constant current and constant voltage.
6. When does the constant voltage begin, and when is the charge finished? How full is the cell at the beginning of the constant voltage?
7. Resistors have a tolerance of 1%. Compute the largest end voltage with 1% resistors. Is it still safe (4.25 V)?
8. A real pack also needs a protection circuit. Write down four protections and their values from the data sheet of a DW01.""",
checks=r"""
num :: The CODE :: 2706 :: 0 ::  :: Current, voltage and end. :: Printed at the end.
num :: R_SET :: 800 :: 1 :: Ω :: 1200/1.5. :: 0.5C = 1.5 A.
num :: R_A for 4.20 V :: 81.6 :: 1 :: kΩ :: 120 · 0.68. Take 82 kΩ. :: 4.2/2.5 − 1.
rng :: Time until the charge ends (from 10%) :: 120 :: 140 :: min :: About 130 min. :: "tend" in the output.
num :: Largest end voltage with 1% resistors (82 kΩ + 1%, 120 kΩ − 1%) :: 4.243 :: 0.15 :: V :: 2.5 · (1 + 82.82/118.8). :: Just below 4.25 V.
mc :: The cell has only 2.4 V. What must a good charger do first? :: Charge with a very small current until about 3 V, and stop if it does not rise :: Start with the full current :: Charge with 5 V :: Nothing :: Pre-charge.
rng :: Highest temperature of the charger chip with your values (linear charger, 5 V input) :: 112 :: 132 :: °C :: About 123 °C: at the start it burns (5 V − 3.5 V) · 1.5 A. :: Bench, table "Heat", at the start of the charge.
mc :: The chip is so hot at 1.5 A. What do small charger boards do? :: They limit the current to 1 A, lower it when the chip gets hot, or use a switching charger :: They charge with 12 V :: They remove the thermal pad :: They use a larger cell :: Heat = (input − cell) · current.
""", fixes="""
DANGER :: The end voltage is too high. Look at R_A and R_B.
The charge never stops :: RTERM: the end current is 1.5 A · 800/R_TERM.
""", sol="RSET = 800, RA = 82k, RB = 120k, RTERM = 8k: 1.5 A, 4.20 V, end after 130 min.", more="Look at a TP4056 board: which resistor sets the current, and which part protects the cell?")

lab(9, "Final project: a DC-DC converter for your bench", m=8, project=True, tool="ngspice, KiCad", time="10 to 15 hours", tested=T + " and KiCad 7 (netlist, copper, design rules). Not tested: the electrical rules check, and building the real board", links=[Z, NG, KC],
goal="""Design a complete buck converter with control and soft start, prove it in the simulation, and make the board.

| Requirement | Value
| Input | 9 to 15 V
| Output | 5 V ± 1.5%, 2 A
| Ripple | below 30 mV
| Peak current of the inductor | below 2.8 A
| Load step 1 A to 2 A | dip below 60 mV
| Start | never above 5.25 V
| Efficiency | 94% or more in the simulation""",
hand=r"""
Take 400 kHz and 15 V at the input.
$ \Delta I&=\frac{V_o(1-D)}{f_s\,L}
$ V_o&=0.8\left(1+\frac{R_A}{R_B}\right)
Compute the ripple for L = 10 µH, the peak current at 2 A, and R_A for R_B = 10 kΩ.""",
steps="""
1. Do the calculation by hand, for 9 V and for 15 V.
2. Open `project.sp`, and draw the block diagram: power stage, divider, error amplifier, ramp, comparator, dead time, soft start.
3. Choose L with real data: value, resistance, saturation current above 3 A. Write down type and price.
4. Choose the capacitors. A ceramic 22 µF loses about half of its value at 5 V: read the curve in the data sheet.
5. Compensator: use your method from Lab 6 with the new L and C.
6. Run it at both inputs until the CODE comes. Look at the start and at the load step.
7. Look at the converter on the live bench: start, load step, and two periods.
8. **KiCad, schematic:** open `board/converter.kicad_pro`. The schematic with the real chip AP63200 (2 A, 500 kHz, 0.8 V at FB) is ready, but three values are wrong. Read the data sheet of the chip, correct them, and run the electrical rules check.
9. **KiCad, board:** open the board editor and press F8 to bring in your values. All parts lie beside the board. Move them in: first C1 close to pins 3 and 4 of the chip, then L1 at pin 5, then R1 and R2 at pin 1, plugs at the edges.
10. Draw areas for VIN, SW and VOUT on the front, and GND on both sides (Add filled zone). Draw thin tracks for FB, EN and BST. Put some vias beside C1. Press B, and look at the board with Alt+3 in 3D.
11. Save both files, and run `python3 check_board.py`. It checks values, connections, distances and the layout rules, tells you what is wrong, and prints a second CODE. Then run the design rules check in KiCad: 0 errors.
12. Make the Gerber files and the list of parts with prices.
13. Order the board, or build it with a finished module, and measure: voltage, ripple with a short ground spring, efficiency at 0.2, 0.5, 1 and 2 A, temperature after 10 minutes.
14. Write a data sheet with two pages: measured curves beside the simulated ones, and an explanation for each difference.""",
checks=r"""
num :: The CODE :: 4613 :: 0 ::  :: All rules at 9 V and at 15 V. :: Printed at the end.
num :: Inductor ripple at 15 V with 10 µH :: 0.833 :: 1.5 :: A :: 5 · 0.667/4. :: D = 1/3.
num :: Peak current :: 2.42 :: 1 :: A :: 2 + 0.417. :: Half of the ripple.
num :: R_A for 5 V :: 52.5 :: 1 :: kΩ :: 10 · (6.25 − 1). Take 52.3 kΩ. :: 5/0.8 = 6.25.
num :: Loss at 2 A with an efficiency of 94% :: 0.638 :: 1.5 :: W :: 10/0.94 − 10. :: Small enough without a heat sink.
mc :: Which loop on the board must be the smallest? :: Input capacitor, upper switch, lower switch or diode: the current jumps there :: Output connector and load :: The feedback divider :: The LED :: Large loop, large noise.
mc :: Your board has 40 mV more ripple than the simulation. What do you check first? :: The long ground wire of your probe :: The color of the board :: The price of the parts :: The mains frequency :: Use the short spring.
num :: The CODE of the board (check_board.py) :: 6350 :: 0 ::  :: Values, connections and layout are right. :: Printed when nothing is wrong.
mc :: Why must the copper of the switch node be small, when a large area would cool better? :: It jumps between 0 V and the input 500000 times per second, and a large area sends this out like an antenna :: Copper is too expensive :: It would make a short circuit to the back :: The inductor needs the place :: Cooling comes from the ground area.
""", fixes="""
The output is 4.56 V :: The divider is wrong for 0.8 V.
The ripple is large only at 15 V :: The loop is near oscillation. Less R2, or more C.
"not completely connected" in check_board.py :: Press B in the board editor before you save. A thin line between two pads in KiCad shows what is missing.
The output overshoots at the start :: Larger CSS: the time is CSS · 0.8 V/5 µA.
""", sol="L = 10u with 40 mΩ, C = 66u with 4 mΩ, CIN = 20u, RA = 52.3k, RB = 10k, R2 = 13k, C1 = 6.8n, C2 = 47p, R3 = 330, C3 = 2.2n, CSS = 10n: 4.98 V, 2.42 A peak, dip 36 mV, no overshoot. A finished board is on GitHub: github.com/Mrutotman/reds-personal-ecetracker, folder tools/labs/psu/solutions/board. Look at it only after your own.", more="Add an input for a solar panel, or a second output with 3.3 V.")
if __name__ == "__main__": write("psu", SETUP); pack("psu")

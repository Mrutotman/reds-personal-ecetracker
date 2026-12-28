"""Labs of ECEN 353 with PLC software (IEC 61131-3), GNU Octave, ngspice and Wireshark. Sources and solutions: tools/labs/instr."""
from labkit import *
D = ROOT / "tools" / "labs" / "instr"; f = lambda *n: {x: (D / x).read_text() for x in n}; so = lambda n: (D / "solutions" / n).read_text()
Z = ziplink("instr"); TP, TO = "Tested in OpenPLC Runtime 3, also with the live plant", "Tested in Octave 8.4"
OP = [Z, ("OpenPLC Runtime", "https://github.com/thiagoralves/OpenPLC_v3"), ("CODESYS", "https://www.codesys.com/")]; OC = [Z, ("Octave Online (browser)", "https://octave-online.net/"), ("Get GNU Octave", "https://octave.org/download")]
CODES = {3: 7258, 4: 3917, 5: 5634, 6: 8103, 7: 2486, 9: 9371}
def live(n, first, file, look): return f"""
{first}. **Now the real machine.** In the folder `live`, type `python3 plant.py {n} build`. This makes `{file}_live.st`: your block with the cables to the plant. Upload it to OpenPLC, and start the PLC.
{first + 1}. Type `python3 plant.py {n}`, and open the page in the browser. {look}
{first + 2}. Press **Test my program**, and watch the plant. At the end comes the second CODE."""
lc = lambda n: f"\nnum :: The CODE of the live plant :: {CODES[n]} :: 0 ::  :: Your program runs the plant. :: Read the first line with FAIL, and watch the plant at this moment."
def fb(n): s = so(n); return s[:s.index("(* ---------------- test program")].strip()
SETUP = r"""
These labs use the tools of a control engineer. You need a computer for most of them.

**PLC labs (3, 4, 6, 7 and the project): Structured Text, IEC 61131-3.** Each file has a function block for you and a test program that plays the plant. It shows three numbers: **DONE** (tests finished), **FAIL** (number of the first failed test, 0 = none) and, at the end, the **CODE** that finishes the lab.
- **OpenPLC Runtime** (free, Linux or Windows): open `http://localhost:8080`, go to Programs, upload the `.st` file, wait for "Compilation finished successfully", then Start PLC. Look at DONE, FAIL and CODE on the page Monitoring.
- **CODESYS** (free, Windows): make a new project with a PLC_PRG, copy each block into its own POU, and start the simulation. The language is the same, but I did not test the files there.
- Real plants use the same language: Siemens calls it SCL, others ST.

**The live plant (labs 3 to 7 and the project).** The zip has the folder `live`: six machines in 3D that run on your own computer. Your program runs in the PLC, and the plant sends its sensor signals to the PLC over **Modbus TCP**, as in a factory. You press the buttons on the panel, cut a wire or jam a box, and see what your program does. You need Python 3 and the OpenPLC Runtime, and no extra packages:
```
cd instr_labs/live
python3 plant.py 6 build
python3 plant.py 6
```
The first command makes `conveyor_live.st` for the PLC. The second one starts the plant, and prints the address of the page. If the PLC runs on another computer: `python3 plant.py 6 --plc=192.168.1.50:502`. If the page says "no PLC", open Settings in OpenPLC, and enable the Modbus Server on port 502.

**Octave labs (1 and 5):** install GNU Octave, or use Octave Online in the browser (upload the file and the data).

**ngspice lab (2):** use ngspice on your computer or EEcircuit in the browser.

**Wireshark lab (8):** free for Windows, macOS and Linux.
"""
lab(1, "Calibrate a pressure transmitter", tool="GNU Octave", tested=TO, links=OC, files=f("calib.m", "calib.csv"),
goal="Work with the record of a real kind of calibration: 6 points up, 5 points down. Find the error, the best line, the non-linearity and the hysteresis.",
hand=r"""
A transmitter has 0 to 10 bar and 4 to 20 mA. At 4 bar it gives 10.549 mA.
$ i_{ideal}&=4+16\,\frac{p}{10}
$ e&=\frac{i-i_{ideal}}{16}\times100
Compute the ideal current and the error in percent of span.""",
steps="""
1. Do the point at 4 bar by hand.
2. Run `calib.m`. Compare the printed error at 4 bar with your number, and look at the plot. Is it a zero error, a span error or a curve?
3. TODO 1: the largest error with `max(abs(err))`.
4. TODO 2: the best line with `c = polyfit(p, i, 1)`.
5. TODO 3: the largest distance of a point from this line.
6. TODO 4: compare "down" with "up" at 0, 2, 4, 6 and 8 bar.
7. TODO 5: solve your line for p with 12.80 mA.
8. Write a calibration certificate of one page: instrument, reference, table, result, date, name. The limit is 0.5% of span: does it pass?""",
checks=r"""
num :: Error at 4 bar :: 0.93 :: 1.5 :: % :: (10.549 − 10.4)/16. :: Percent of span, not of the reading.
num :: Largest error of all points :: 1.02 :: 1.5 :: % :: At 4 bar on the way down. :: Look at both directions.
num :: Gain of the best line :: 1.595 :: 0.3 :: mA/bar :: Ideal: 1.6. :: First number of `polyfit`.
num :: Non-linearity (distance from the best line) :: 0.60 :: 4 :: % :: The points form a curve. :: max |i − line| / 16.
num :: Hysteresis :: 0.13 :: 8 :: % :: 0.02 mA. :: Down minus up.
num :: Pressure at 12.80 mA with your line :: 5.44 :: 0.4 :: bar :: (12.80 − 4.127)/1.5948. :: The ideal formula gives 5.5 bar.
mc :: Zero and span are corrected perfectly. Which error stays? :: The curve (non-linearity) and the hysteresis :: The zero error :: The span error :: None :: A line cannot remove a curve.
""", fixes="""
`calib.csv` is not found :: Octave must be in the folder of the files: `cd` there, or upload the CSV to Octave Online.
The hysteresis is 0 :: Compare the same pressure: `i(!up & p == q) - i(up & p == q)`.
""", sol=so("calib.m"), more="Calibrate a cheap pressure or temperature sensor against a better one, and use the same script.")

lab(2, "Bridge, amplifier and filter", tool="ngspice", tested="Tested with ngspice 42", links=[Z, ("EEcircuit (browser)", "https://eecircuit.com"), ("Get ngspice", "https://ngspice.sourceforge.io/download.html")], files=f("bridge.sp"),
goal="Simulate the input of a data logger: strain gauge bridge, instrumentation amplifier and RC filter. Set the gain for your ADC and the filter for 60 Hz hum.",
hand=r"""
A bridge with 350 Ω has 5 V. One gauge changes by 0.7 Ω.
$ V_{ab}&\approx\frac{V_{ex}}{4}\,\frac{\Delta R}{R}
$ G&=1+\frac{2(50\ \mathrm{k\Omega})}{R_G}
Compute the bridge voltage and the gain with R_G = 1 kΩ. Then compute R_G for a gain of 201, and C for a filter with 10 Hz and 10 kΩ.""",
steps="""
1. Do the calculations by hand.
2. Run `bridge.sp`. Compare `v(a)-v(b)` and `gain` with your values.
3. The gain is a little higher than 101. The reason: R8 is 0.2% too large, and the 2.5 V that both inputs have in common comes through. Set R8 to 10k and run again.
4. Put R8 back. Change `RG` to your value. Note `v(amp)`.
5. Look at `fc` and `a60`. The filter does nearly nothing against 60 Hz.
6. Change `Cf` to your value, and run again.
7. Think: the ADC has 3.3 V. Which gain uses the range best if the gauge can change by 3 Ω?""",
checks=r"""
num :: Bridge voltage :: 2.5 :: 1 :: mV :: 5/4 · 0.7/350. :: The simulation shows 2.4975 mV.
num :: `gain` in the simulation with RG = 1k (R8 = 10.02k) :: 102.04 :: 0.2 ::  :: 101 plus the part of the common-mode voltage. :: Original file.
num :: RG for a gain of 201 :: 500 :: 0.5 :: Ω :: 100 kΩ/200. :: G − 1 = 200.
num :: Corner frequency with the original filter :: 159 :: 1 :: Hz :: 1/(2π · 10 kΩ · 100 nF). :: `fc`.
num :: C for a corner of 10 Hz :: 1.59 :: 2 :: µF :: 1/(2π · 10 kΩ · 10). :: 16 times more than before.
num :: Level of 60 Hz after the filter with this C (`a60`) :: -15.7 :: 2 :: dB :: 10 log(1 + 36). :: Six times above the corner.
mc :: Why not simply make the filter 0.1 Hz? :: The measurement becomes very slow :: The hum gets larger :: The gain changes :: The bridge gets hot :: Time constant 1.6 s, settling 8 s.
""", fixes="""
`gain` is not printed :: Copy the whole file with the `.control` block. In EEcircuit, compute v(amp)/(v(a) − v(b)) from the table.
The output is negative :: The gauge got smaller, or the inputs of the amplifier are exchanged.
""", sol=".param RG=500\n.param Cf=1.59u", more="Look up the data sheet of the INA125 or the HX711, and compare its gain, noise and common-mode rejection with this circuit.")

lab(3, "Scale signals in a PLC", tool="OpenPLC or CODESYS", time="60 min", tested=TP, links=OP, files=f("scale.st"),
goal="Write two function blocks that every plant needs: scale a 4 to 20 mA signal with wire-break detection, and compute and count the flow of an orifice.",
hand=r"""
A level sensor gives 8 mA for the range −50 to 150.
$ PV=LO+\frac{mA-4}{16}(HI-LO)
Compute PV. Then: an orifice has 40 m³/h at 25 kPa. How much flows at 6.25 kPa? How many m³ in one minute?""",
steps="""
1. Do the calculations by hand.
2. Open `scale.st`. Read the test program: which 13 tests come?
3. Upload it as it is, and start the PLC. On the page Monitoring, FAIL shows 1.
4. Write SCALE: the fault below 3.6 mA and above 21.0 mA. During a fault, PV keeps the **last good value**.
5. Write FLOW: square root, zero below 1% of DP_MAX, and never the root of a negative number.
6. Count: TOTAL := TOTAL + Q · TS / 3600, but only when OK is TRUE.
7. Upload again. After 80 s, the CODE appears.
8. Why is 3.8 mA not a fault, although the range starts at 4 mA?""" + live(3, 9, "scale", "Change the speed of the pump, and compare your flow with the reference meter in the pipe. Then cut the wire of the transmitter."),
checks=r"""
num :: The CODE :: 3147 :: 0 ::  :: 13 tests. :: FAIL shows the number of the first wrong test.
num :: PV at 8 mA for −50 to 150 :: 0 :: 0.1 ::  :: −50 + 0.25 · 200. :: 4/16 = 0.25.
num :: Flow at 6.25 kPa :: 20 :: 0.5 :: m³/h :: 40 · √0.25. :: Not 10.
num :: Volume in one minute :: 0.333 :: 1 :: m³ :: 20/60. :: This is test 12.
mc :: Why does PV keep the last value during a fault and not go to 0? :: A jump to 0 could make the controller open a valve fully :: 0 is not a number :: The PLC saves memory :: The wire is then repaired :: The fault bit tells the rest of the program.""" + lc(3), fixes="""
FAIL = 5 :: PV must stay at 25 when the current is 0: write to PV only when there is no fault.
FAIL = 11 or the PLC stops :: SQRT of a negative number. Test DP first.
FAIL = 13 :: TOTAL also counts during the fault. Use the input OK.
"Error compiling program" :: Look for a missing `;`, `END_IF` or `:=`. The page shows the line number.
""", sol=fb("scale.st"), more="Add a filter: PV := PV + (new − PV) · TS / TF. Then add the function to a real analog input.")

lab(4, "On-off control of a heater", tool="OpenPLC or CODESYS", time="60 min", tested=TP, links=OP, files=f("heater.st"),
goal="Write the thermostat of a water tank with hysteresis and a minimum pause for the contactor. The test program simulates the hot water.",
hand=r"""
The set point is 80 °C with ±2 °C. The contactor lives for 500,000 switchings. It switches on every 90 s, day and night.
Compute the two switching points and the life of the contactor in days.""",
steps="""
1. Do the calculation by hand.
2. Open `heater.st`. The first version has no hysteresis. Upload it, and see which test fails.
3. Write ONOFF: off above SP + HYS or without ENABLE. On below SP − HYS. In between, **HEAT keeps its value**.
4. Add the pause: the timer REST runs while HEAT is off. A new start is allowed only when REST.Q is TRUE.
5. Upload and wait for 6 minutes. During this time, draw the temperature that you expect: why does it go above 82 °C?
6. The heater element is hotter than the water. What does this do after the switch-off?""" + live(4, 7, "heater", "Look at the glowing element after the contactor goes off. Open the tap, and find the highest and the lowest temperature in the trend."),
checks=r"""
num :: The CODE :: 4826 :: 0 ::  :: Seven tests. :: It comes after 361 s.
num :: Upper switching point :: 82 :: 0.1 :: °C :: 80 + 2. :: SP + HYS.
num :: Life of the contactor :: 521 :: 1 :: days :: 500,000 · 90/86,400. :: 960 switchings a day.
mc :: You halve the hysteresis. What happens? :: The temperature is more exact, and the contactor switches more often :: Both get better :: Nothing :: The heater gets stronger :: Always a compromise.
mc :: Why does the temperature still rise after the heater is off? :: The hot element still gives heat to the water :: The timer is wrong :: The sensor is broken :: The PLC is slow :: Stored heat.""" + lc(4), fixes="""
FAIL = 1 :: Without ENABLE, HEAT must be FALSE.
FAIL = 2 :: The pause blocks the first start, or `ELSIF` never becomes true. REST must run while HEAT is off.
FAIL = 5 :: The contactor starts again too early: use REST.Q.
FAIL = 6 :: There is no real hysteresis: HEAT is written in every scan.
""", sol=fb("heater.st"), more="Replace the contactor by a solid state relay and time-proportional control: 10 s window, on-time from a PI controller.")

lab(5, "Step test and PID tuning", tool="GNU Octave, OpenPLC", time="2 hours", tested="Tested in Octave 8.4 and OpenPLC Runtime 3 with the live plant", links=[*OC, OP[1]], files=f("pid.m", "step.csv", "pi.st"),
goal="Read gain, time constant and dead time from a recorded step test. Tune a PI controller with them, and prove that it also works when the plant changes.",
hand=r"""
The output goes from 40 to 50%, and the temperature from 52 to 60 °C. The time constant is 90 s and the dead time 20 s. Use the **lambda** rule with λ = L.
$ K&=\frac{\Delta y}{\Delta u}
$ K_p&=\frac{T}{K(\lambda+L)},\quad T_i=T
Compute K and K_p. Then compute K_p with Ziegler–Nichols: 0.9·T/(K·L).""",
steps="""
1. Do the calculation by hand.
2. Run `pid.m`. Part A draws the step test. Read the start and the end value.
3. Find the times when 28.3% and 63.2% of the change are reached. Then T = 1.5(t₆₃ − t₂₈) and L = t₆₃ − 60 − T.
4. Write the lambda settings into part B, and run again. Part C tests your controller with a dead time that is 30% longer and 20% shorter.
5. Try the Ziegler–Nichols values: K_p = 5, T_i = 67. What happens with the longer dead time?
6. Try a very careful controller: K_p = 1.5, T_i = 90. Which requirement fails now?
7. Plot `y` of both cases, and mark overshoot, settling time and the disturbance.
8. **Now the real machine.** The heat exchanger in the folder `live` is faster: K = 0.80 °C/%, T = 24 s, L = 8 s. Compute K_p and T_i with the lambda rule (λ = L).
9. Open `pi.st`. Write the PI controller in Structured Text: error, integral part, limits 0 to 100%, and no windup.""" + live(5, 10, "pi", "Change the set point and the cold water. You see the valve move, but the color of the pipe changes only after the dead time."),
checks=r"""
num :: The CODE with your settings :: 5561 :: 0 ::  :: Good for both dead times. :: Start with the lambda settings.
num :: Gain K from the step test :: 0.794 :: 2 :: °C/% :: 7.94/10. :: End minus start, divided by 10%.
num :: Time constant T :: 88 :: 5 :: s :: 1.5 · (t₆₃ − t₂₈). :: The record has small noise.
num :: Dead time L :: 21 :: 10 :: s :: t₆₃ − 60 − T. :: The step was at 60 s.
rng :: Overshoot with K_p = 5, T_i = 67 and the longer dead time :: 55 :: 68 :: % :: 61%. :: Read the first result line.
mc :: The dead time of the plant doubles, because somebody moved the sensor. What must you do with K_p? :: Lower it :: Raise it :: Leave it :: Set it to 0 :: Dead time limits the gain.
num :: K_p for the live heat exchanger with λ = L :: 1.875 :: 1 :: %/°C :: 24/(0.8 · 16). :: T/(K(λ + L)).""" + lc(5), fixes="""
`nonconformant arguments` or empty plot :: `step.csv` must be in the same folder.
It overshoots with the longer dead time only :: Your gain is right for one plant, but has no reserve. Lower K_p a little.
"back after" is too long :: T_i is too large or K_p too small.
The live valve stays at 0 or 100% for a long time :: Windup: the integral part must stand still while the valve is at a limit.
""", sol=so("pid.m") + "\n\n(* ---------- pi.st ---------- *)\n" + so("pi.st"), more="Install the package `control`, and compute gain margin and phase margin with `margin`. Then add D action with a filter.")

lab(6, "Start a conveyor safely", tool="OpenPLC or CODESYS", time="75 min", tested=TP, links=OP, files=f("conveyor.st"),
goal="Write the logic of a real conveyor: edge, seal-in, warning horn, two stop conditions and a part counter.",
hand=r"""
Draw the ladder logic on paper: START (normally open), STOP (normally closed), THERMAL (normally closed), the memory WANT with its seal-in contact, a timer TON of 3 s, HORN and MOTOR.
The scan time is 100 ms. How many scans does the horn sound?""",
steps="""
1. Draw the ladder diagram first. Mark the seal-in contact.
2. Open `conveyor.st`. The stop button comes as `STOP_OK`: TRUE = not pressed. A broken wire looks like a pressed button.
3. Write the edge of START with `R_TRIG`, so that a button that is held does not start twice.
4. Write WANT: set by the edge, reset by STOP_OK = FALSE or THERMAL_OK = FALSE. The stop condition comes **after** the start in the program.
5. The timer WARN starts with WANT. HORN sounds while WANT and not WARN.Q. MOTOR runs with WANT and WARN.Q.
6. Count parts with an edge of PART while the motor runs. A new start sets the counter to 0.
7. Upload. FAIL tells you which of the 13 tests is wrong. Read this line in the file.
8. If you have OpenPLC Editor or CODESYS: draw the same logic in ladder (LD).""" + live(6, 9, "conveyor", "Press START on the panel, and listen for the horn lamp. Then jam a box until the motor protection trips, and cut the wire of the stop button."),
checks=r"""
num :: The CODE :: 7259 :: 0 ::  :: 13 tests in 68 s. :: Read the comment of the failed test.
num :: Scans of the horn :: 30 :: 4 ::  :: 3 s/0.1 s. :: TON with T#3s.
mc :: Why is the stop button normally closed? :: A broken wire then stops the machine :: It is cheaper :: It needs no power :: The color is red :: Fail-safe.
mc :: The motor protection cools down and closes again. What may the conveyor do? :: Stay off until somebody presses START :: Start at once :: Sound the horn for ever :: Run backwards :: No unexpected start.
mc :: START and STOP are pressed at the same time. Which one wins? :: STOP, because its line comes later in the program :: START :: The faster one :: None :: The last write counts.""" + lc(6), fixes="""
FAIL = 3 :: The motor stops when the button is released: the seal-in is missing.
FAIL = 8 :: A held START starts again after the stop. Use the edge.
FAIL = 11 :: The motor starts by itself when the protection is good again. WANT must be reset, not only the motor.
FAIL = 4 :: You count scans, not parts. Use `EP.Q`.
""", sol=fb("conveyor.st"), more="Put it on real hardware: an ESP32, an Arduino or a Raspberry Pi can run OpenPLC with buttons, a relay and a light barrier.")

lab(7, "One event, one alarm", tool="OpenPLC or CODESYS", time="60 min", tested=TP, links=OP, files=f("alarm.st"),
goal="A noisy level near its limit makes hundreds of alarms. Write an alarm block with delay, dead band and acknowledge, as in a SCADA system.",
hand=r"""
One operator looks after 8 machines. Each machine makes 15 alarms in an hour. A good value for one person is at most 6 alarms in an hour.
Compute how many alarms come in an hour, and by which factor you must lower them.""",
steps="""
1. Do the calculation by hand.
2. Open `alarm.st`, and read the simulated events: a splash of 0.5 s, 70 s near the limit with noise, and a second event.
3. Write the delay with the timer LATE: the value must stay high for DELAY.
4. Write the dead band: ACTIVE ends only below HI_SP − BAND.
5. UNACK comes with the alarm and stays, even when the event is over. Only ACK removes it.
6. Count each new alarm once.
7. Upload, and find the CODE after 140 s.
8. Make a table of the four states: ACTIVE and UNACK on or off. Which color and flashing does each one get on the screen?""" + live(7, 9, "alarm", "Set the water to 47%: the waves cross the limit again and again. Count the crossings and your alarms. Then throw in a load, and press ACK."),
checks=r"""
num :: The CODE :: 9014 :: 0 ::  :: Eight tests. :: FAIL shows the test.
num :: Alarms in an hour in the hand example :: 120 :: 0.5 ::  :: 8 · 15. :: Before the improvement.
num :: Needed reduction :: 20 :: 1 :: times :: 120/6. :: Divide.
mc :: The alarm is over, but nobody confirmed it. What must the screen show? :: It is still in the list until somebody confirms it :: Nothing :: It is deleted :: The machine stops :: Someone must know that it happened.
mc :: Which alarm should you remove completely? :: One that needs no action by the operator :: The loudest one :: The newest one :: Fire :: Every alarm needs an action.""" + lc(7), fixes="""
FAIL = 2 :: The splash makes an alarm: the timer is missing.
FAIL = 3 :: The count is far above 1: ACTIVE ends too early. Use the dead band.
FAIL = 4 :: UNACK went away with the event.
""", sol=fb("alarm.st"), more="Connect a SCADA program such as ScadaBR or Node-RED to OpenPLC over Modbus, and show COUNT and UNACK on a screen.")

lab(8, "Watch Modbus with Wireshark", tool="Wireshark", time="60 min", tested="Tested with tshark 4.2 (Wireshark)", links=[Z, ("Get Wireshark", "https://www.wireshark.org/download.html")],
goal="Somebody recorded the network of a small plant: a SCADA station, a power meter and a motor drive. Find out what they say, and which two requests go wrong.",
hand=r"""
The answer of the meter has these data bytes: 09 00, 00 BB, 01 9C. The manual says: register 0 = voltage in 0.1 V, 1 = current in 0.1 A, 2 = power in 0.01 kW.
Change them to decimal numbers with units. Then compute the apparent power V · I and the power factor.""",
steps="""
1. Do the hand calculation.
2. Unzip the files, and open `modbus.pcap` in Wireshark.
3. Type the filter `modbus`. Click frame 7, and open "Modbus/TCP" and "Modbus" in the middle window. Which registers does the station read?
4. Look at frame 8. Compare the values with your calculation.
5. Which address has the station, the meter, the drive? Which TCP port do they use?
6. Filter `modbus.exception_code`. One request has an error answer. Which register did it ask for?
7. Filter `modbus.func_code == 6`. Who changed what in the drive?
8. One request gets no answer at all. Find it: each request needs a response with the same transaction number.
9. Anyone in this network can do the same write. Write three measures against it.
10. **Now your own traffic.** Start your PLC and the live plant of Lab 6 (`python3 plant.py 6`). In Wireshark, capture on the loopback interface ("lo", or "Adapter for loopback traffic capture" in Windows) with the filter `modbus`.
11. Press START on the panel of the plant. Find the request that carries this button to the PLC: which function code, and which first register? Which bit in the next answer is the horn?""",
checks=r"""
num :: Voltage in frame 8 :: 230.4 :: 0.1 :: V :: 0x0900 = 2304. :: Big-endian: high byte first.
num :: Power factor in the hand example :: 0.956 :: 1 ::  :: 4.12/4.308. :: 230.4 V · 18.7 A.
num :: Frame number of the error answer :: 20 :: 0 ::  :: Exception code 2: illegal data address. :: Filter `modbus.exception_code`.
num :: First register of the request that caused the error :: 400 :: 0 ::  :: Frame 19. :: "Reference Number".
num :: Speed that is written into the drive (register 8193) :: 1200 :: 0 :: rpm :: Function 6 in frame 27. :: "Data" or "Register value".
num :: Unit number of the request without an answer :: 2 :: 0 ::  :: Frame 35: there is no unit 2. :: Look for a query without a response.
mc :: Modbus TCP has no password. What protects the drive? :: A firewall or its own VLAN, and only the station may reach port 502 :: A long cable :: Function 6 :: The transaction number :: Segmentation.
num :: Your capture: function code of the message with the sensor values :: 16 :: 0 ::  :: Write multiple registers. :: Open "Modbus" in the middle window.
num :: Your capture: first register of this message (%MW0) :: 1024 :: 0 ::  :: OpenPLC puts %MW0 at register 1024. :: "Reference Number".""", fixes="""
Wireshark shows only TCP and not Modbus :: Right click, "Decode As", port 502, Modbus/TCP.
The values look too large :: You read two registers as one number. Each register has 16 bits.
The address is one too high or low :: Manuals often count from 40001. In the message, register 40001 is number 0.
""", sol="Station 10.0.10.5, meter 10.0.10.20, drive 10.0.10.30, port 502.\nFrame 8: 230.4 V, 18.7 A, 4.12 kW.\nFrame 19/20: register 400, exception 2 (illegal data address).\nFrame 27: function 6, register 8193 = 1200.\nFrame 35: unit 2, no answer.", more="Read %QW10 of your running PLC with another Modbus client (QModMaster or `mbpoll`), and find this client in your capture.")

lab(9, "Final project: automate a batch tank", tool="OpenPLC or CODESYS", time="6 to 8 hours", tested=TP, links=OP, files=f("batch.st"), project=True, m=6,
goal=r"""
Write the complete control of a batch tank. The test program simulates tank, valves, sensors and four kinds of faults.
| Requirement | Value
| Fill | to 80%, at most 120 s
| Heat | to 60 °C, only with the mixer on and a level above 30%
| Hold | 20 s between 59 and 61 °C, with hysteresis
| Drain | below 5%, then the batch is counted
| Fault | broken wire, emergency stop, filling too slow: everything off
| Reset | only by hand, and only when the cause is gone""",
hand=r"""
Draw the state diagram: 0 idle, 1 fill, 2 heat, 3 hold, 4 drain, 9 fault. Write the condition on each arrow.
The level rises by 1.5% in a second. How long does it take from 3% to 80%? Is 120 s a good limit?""",
steps="""
1. Draw the state diagram, and make an I/O list with name, type, range and safe state.
2. Open `batch.st`. Read the test program: it runs six phases.
3. Write the fault condition first. It must work from every state.
4. Write the change of states with `CASE STATE OF`.
5. Write the outputs at the end, only from the state. So two states can never fight about one output.
6. Add the hysteresis of the heater.
7. Upload. The whole test takes 6 minutes. FAIL shows the first failed test, DONE how far it came.
8. Draw one screen for the operator: tank, values, state, alarms, buttons. Use grey for normal and color for abnormal.
9. Write a page about safety: which functions may **not** be only in the PLC program (emergency stop, dry heater)?
10. Report: state diagram, I/O list, program with comments, test record, screen, safety page.""" + live(9, 11, "batch", "Start a batch, and follow it on the screen of the panel: fill, heat with the mixer, hold, drain. Press the emergency stop, cut the wire, and let the fill valve stick."),
checks=r"""
num :: The CODE :: 6038 :: 0 ::  :: All 12 tests. :: Test 12 fails when an output was wrong in any single scan.
num :: Time to fill :: 51.3 :: 1 :: s :: 77/1.5. :: From 3% to 80%.
mc :: The heater is on, and the level sensor breaks (0 mA). What must happen? :: State 9: everything off at once :: The tank is empty, so fill it :: Nothing :: Only a message :: 0 mA is a broken wire, not 0%.
mc :: Why are the outputs written in one place at the end? :: Each output then has one clear reason, and errors are easy to find :: The PLC is faster :: It uses less memory :: It is the law :: No double coils.
mc :: The valve is stuck, and the tank does not fill. Which part of your program finds it? :: The time limit of the state "fill" :: The level alarm :: The counter :: The hysteresis :: Watchdog for each step.""" + lc(9), fixes="""
FAIL = 3 :: The batch does not end, the temperature is outside 59 to 63 °C, or the holding time is wrong. Look at each state.
FAIL = 5 :: The reset worked although the wire is broken. Test the fault condition after or before the reset, so that it wins.
FAIL = 9 :: A held START starts a new batch after the reset. Use the edge.
FAIL = 12 :: One scan with a forbidden output, for example the heater still on when the mixer is off. Write the outputs after the change of state.
""", sol=fb("batch.st"), more="Add a recipe: level, temperature and time as inputs. Then connect a screen (HMI) over Modbus, and log each batch in a file.")
if __name__ == "__main__": write("instr", SETUP); pack("instr")

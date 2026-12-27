from instr_core import *

c.module(5, "PID control and tuning", "PID", "Open process control notes", r"""
Explain what P, I and D do on a trend
Find gain, dead time and time constant from a step test
Compute PID settings with three methods
Write a PID in code, with limits and anti-windup
""", r"""
PID controller :: u(t)=K_p\left[e+\frac1{T_i}\int e\,dt+T_d\frac{de}{dt}\right]
Parallel gains :: K_i=\frac{K_p}{T_i},\qquad K_d=K_pT_d
Offset of a P controller :: e_{ss}=\frac{r}{1+K_pK}
Process gain :: K=\frac{\Delta PV}{\Delta CO}
Dead time and time constant (28% and 63%) :: T=1.5\,(t_{63}-t_{28}),\qquad L=t_{63}-T
Ziegler–Nichols, step test (PID) :: K_p=\frac{1.2\,T}{K L},\qquad T_i=2L,\qquad T_d=0.5L
Ziegler–Nichols, step test (PI) :: K_p=\frac{0.9\,T}{K L},\qquad T_i=3.33L
Ziegler–Nichols, ultimate gain (PID) :: K_p=0.6K_u,\qquad T_i=\frac{T_u}{2},\qquad T_d=\frac{T_u}{8}
Lambda tuning (PI) :: K_p=\frac{T}{K(\lambda+L)},\qquad T_i=T
Digital integral :: I_k=I_{k-1}+\frac{K_p}{T_i}\,e_k\,\Delta t
Proportional band :: PB=\frac{100}{K_p}
Overshoot :: OS=\frac{PV_{max}-SP}{\Delta SP}\times100
""", r"""
# 5.1 Three actions
@PID controller
where: e = setpoint minus process variable ; T_i = integral time ; T_d = derivative time
| Action | Looks at | Good | Bad
| P | the error now | fast | leaves an **offset**
| I | the error in the past | removes the offset | can swing, can wind up
| D | how fast the PV changes | brakes early | amplifies noise
Most loops in a plant are **PI**. D is mostly for temperature.
@Parallel gains
**Read the manual:** some PLCs want T_i, others K_i. Some want seconds, others minutes. The wrong unit is a factor of 60.
@Offset of a P controller
where: r = size of the setpoint step ; K = process gain
Older controllers show the gain in percent:
@Proportional band

# 5.2 Step test
Put the controller in **manual**. Wait until the PV is quiet. Change the output by 5 to 10%. Record the PV.
!step | Step test: gain, dead time and time constant. | 520
@Process gain
Read the times when the PV has made 28% and 63% of its change.
@Dead time and time constant (28% and 63%)
where: t_{28}, t_{63} = times from the step

# 5.3 Compute the settings
**Fast, with some overshoot:**
@Ziegler–Nichols, step test (PID)
@Ziegler–Nichols, step test (PI)
**From the ultimate gain:** use P only, and raise the gain until the PV swings evenly. This gain is K_u, and the period is T_u. Do not do this on a dangerous process.
@Ziegler–Nichols, ultimate gain (PID)
**Calm, no overshoot:** choose the closed-loop time λ, often 1 to 3 times T.
@Lambda tuning (PI)
ex: K = 2, T = 60 s, L = 10 s, λ = 60 s
$ K_p&=\frac{60}{2(60+10)}=0.429
$ T_i&=60\ \mathrm s
ans: Kp = 0.43 and Ti = 60 s

# 5.4 Tune by hand
!pid | What you see on the trend. | 540
1. Start with a small Kp, no I, no D.
2. Raise Kp until the answer is fast with a small swing.
3. Lower Ti until the offset goes away in good time.
4. Add D only if the signal is not noisy.
| Trend | Change
| Slow, no overshoot | more Kp
| Fast swings that do not stop | less Kp
| Slow swings around the setpoint | larger Ti
| Offset that stays | smaller Ti (more I)
@Overshoot

# 5.5 PID in code
```
e  = sp - pv;
I += Kp / Ti * e * dt;
D  = -Kp * Td * (pv - pvOld) / dt;   // from PV: no kick
u  = Kp * e + I + D;
if (u > 100) { I -= u - 100; u = 100; } // anti-windup
if (u < 0)   { I -= u;       u = 0; }
```
@Digital integral
- Call it with a **fixed** time step.
- **Windup:** the output is at its limit, but the I part goes on growing. Then the PV shoots far over the setpoint.
- **Bumpless transfer:** when you go from manual to automatic, set I so that the output does not jump.

# 5.6 More than one loop
- **Cascade:** a slow outer loop (temperature) gives the setpoint of a fast inner loop (steam flow). Tune the inner loop first.
- **Feedforward:** measure the disturbance and act before the PV moves.
- **Ratio:** keep two flows in a fixed relation.

tip: Do it like this
- Check valve and sensor before you tune.
- Change one number at a time, and write it down.
- Test with a setpoint step and with a load change.

trap:
- Tuning a loop whose valve sticks.
- Minutes entered as seconds.
- D on a noisy flow signal.
""", r"""
A P controller holds 78 °C, and the setpoint is 80 °C. What is missing? :: The I action :: The D action :: A larger valve :: A filter :: Offset.
The PV swings fast and does not calm down. What do you do first? :: Lower Kp :: Raise Kp :: Lower Ti :: Add more D :: The gain is too high.
The PV comes slowly to the setpoint, without overshoot. You want it faster. What do you do? :: Raise Kp :: Lower Kp :: Raise Ti :: Remove I :: More gain.
The PV swings slowly around the setpoint with a long period. What is likely? :: Too much I (Ti too small) :: Too little I :: No D filter :: The setpoint is wrong :: Integral cycling.
After a long start with the valve at 100%, the PV shoots far over the setpoint. What is it? :: Integral windup :: Aliasing :: Derivative kick :: Dead band :: The I part grew too much.
How do you stop windup? :: Stop or correct the I part when the output is at its limit :: Raise Ti to zero :: Use more D :: Use a faster PLC :: Anti-windup.
You change the setpoint, and the output jumps for one moment. What is the reason? :: D acts on the error :: I acts on the PV :: The valve is too large :: The sensor is slow :: Derivative kick: use D on the PV.
Which loops usually do not use D? :: Flow loops with noise :: Slow temperature loops :: Furnace loops :: Reactor temperature :: D amplifies noise.
The controller has Kp = 2 and Ti = 1 minute, but the PLC wants Ti in seconds. What do you enter? :: 60 :: 1 :: 0.0167 :: 120 :: 1 min = 60 s.
What must the controller be during a step test? :: In manual :: In automatic :: In cascade :: Switched off with the valve closed :: Open loop.
In a step test, nothing happens for 8 s, then the PV moves. What are the 8 s? :: Dead time :: Time constant :: Settling time :: Scan time :: L.
Which process is the hardest to control? :: Dead time larger than the time constant :: Large time constant, no dead time :: Small gain :: Linear process :: L/T is large.
In a cascade, which loop do you tune first? :: The inner loop :: The outer loop :: Both at once :: The slowest one :: Fast loop first.
In a cascade of temperature and steam flow, the output of the temperature controller is :: the setpoint of the flow controller :: the valve position :: the PV of the flow controller :: an alarm :: Outer gives the inner setpoint.
A cold inflow disturbs a heater. You measure the inflow and open the steam valve at once. What is this? :: Feedforward :: Feedback :: Cascade :: On-off :: Acts before the PV moves.
What does bumpless transfer mean? :: No jump of the output when you change from manual to automatic :: A soft start of the pump :: A slow setpoint :: No noise on the PV :: I is set to the right value.
A loop swings with a square output and a triangle PV, for every tuning. What is likely? :: The valve sticks :: Kp is a little high :: The PLC is too slow :: The setpoint is noisy :: Stick-slip limit cycle: repair the valve.
Kp = 4. What is the proportional band? :: 25% :: 4% :: 400% :: 40% :: 100/4.
Which method gives a calm loop without overshoot? :: Lambda tuning :: Ziegler–Nichols with 1.2T/(KL) :: Ultimate gain :: P only with high gain :: Choose λ.
You halve Ti. What happens to the I action? :: It gets two times stronger :: It gets two times weaker :: Nothing :: It changes sign :: Ki = Kp/Ti.
The PID block is called in a program with a changing scan time. What is wrong? :: Δt is not constant, so I and D are wrong :: Kp becomes negative :: The PV is lost :: Nothing :: Use a cyclic task.
How large is a good step in a step test? :: 5 to 10% of the output :: 0.1% :: 100% :: 80% :: Clear, but safe.
The new tuning is good for a setpoint step. What else do you test? :: A load disturbance :: The color of the trend :: The tag name :: The battery of the PLC :: Real loops fight disturbances.
""")
@c.t(5)
def pg(r): a, b, d_, K = r.choice([30, 40, 50]), 0, r.choice([5, 8, 10, 20]), r.choice([.5, .8, 1.2, 1.5, 2, 2.5]); p0 = r.choice([40, 60, 75]); p1 = p0 + K * d_; return N(r"In manual, you change the output from ‹a›% to ‹a+d_›%. The temperature goes from ‹p0› °C to ‹p1› °C. Find the process gain in °C for each %.", K, [1 / K, p1 / (a + d_), p1 - p0, d_ / p0 * 10], "", r"\(\frac{‹p1›-‹p0›}{‹a+d_›-‹a›}\). The answer is ‹ANS›.")
@c.t(5)
def fopdt(r): T, L_ = r.choice([20, 30, 40, 60, 90]), r.choice([4, 6, 10, 12, 15]); t28, t63 = L_ + T / 3, L_ + T; k = r.random() < .5; return N(r"In a step test, the PV has made 28% of its change after ‹t28› s and 63% after ‹t63› s. Find the ‹'time constant' if k else 'dead time'›.", T if k else L_, [t63, t63 - t28, t28, T if not k else L_], "s", r"\[T=1.5(‹t63›-‹t28›)=‹T›\ \mathrm s\] ‹'' if k else r'\[L='+sci(t63)+'-'+sci(T)+r'\ \mathrm s\]'› The answer is ‹ANS›.")
@c.t(5)
def znp(r):
    K, T, L_ = r.choice([.5, .8, 1, 1.5, 2, 2.5]), r.choice([20, 30, 40, 60, 100]), r.choice([2, 4, 5, 8, 10]); P = r.random() < .5; k = r.randint(0, 1); a = 1.2 if P else .9; nm = "PID" if P else "PI"; Kp = a * T / (K * L_)
    if k: return N(r"A step test gives K = ‹K›, T = ‹T› s and L = ‹L_› s. Find \(K_p\) for a ‹nm› controller with the Ziegler–Nichols step method.", Kp, [a * L_ / (K * T), a * K * T / L_ if K != 1 else Kp * 2, Kp / a, (2.1 - a) * T / (K * L_)], "", r"\(\frac{‹a›(‹T›)}{‹K›(‹L_›)}\). The answer is ‹ANS›.")
    v = 2 * L_ if P else 3.33 * L_; return N(r"A step test gives T = ‹T› s and L = ‹L_› s. Find \(T_i\) for a ‹nm› controller with the Ziegler–Nichols step method.", v, [.5 * L_, T, L_, 3.33 * L_ if P else 2 * L_], "s", r"\(‹2 if P else 3.33›(‹L_›)\) s. The answer is ‹ANS›.")
@c.t(5)
def znu(r): Ku, Tu, k = r.choice([2, 4, 5, 8, 10, 12]), r.choice([8, 12, 20, 24, 40, 60]), r.randint(0, 2); v = [.6 * Ku, Tu / 2, Tu / 8][k]; nm = ["K_p", "T_i", "T_d"][k]; u = ["", "s", "s"][k]; return N(r"With P only, a loop swings evenly at \(K_u\) = ‹Ku›. The period is ‹Tu› s. Find \(‹nm›\) for a PID controller (Ziegler–Nichols).", v, [[.45 * Ku, .5 * Ku, Ku], [Tu / 1.2, Tu, Tu / 8], [Tu / 2, Tu / 4, Tu]][k], u, [r"\(0.6(‹Ku›)\). The answer is ‹ANS›.", r"\(\frac{‹Tu›}{2}\) s. The answer is ‹ANS›.", r"\(\frac{‹Tu›}{8}\) s. The answer is ‹ANS›."][k])
@c.t(5)
def lmb(r): K, T, L_, m = r.choice([.5, .8, 1.5, 2, 3]), r.choice([20, 40, 60, 100]), r.choice([2, 5, 10, 15]), r.choice([1, 2, 3]); la = m * T; v = T / (K * (la + L_)); return N(r"A process has K = ‹K›, T = ‹T› s and L = ‹L_› s. Choose λ = ‹la› s. Find \(K_p\) with lambda tuning.", v, [T / (K * L_), T / (K * la) * 1.3, K * T / (la + L_), 1 / v], "", r"\(\frac{‹T›}{‹K›(‹la›+‹L_›)}\). The answer is ‹ANS›.")
@c.t(5)
def off(r): K, Kp, st = r.choice([.5, 1, 1.5, 2]), r.choice([2, 3, 4, 5, 8]), r.choice([10, 20, 30]); return N(r"A P controller has \(K_p\) = ‹Kp›, and the process gain is ‹K›. The setpoint makes a step of ‹st› °C. Find the offset that stays.", st / (1 + K * Kp), [st / (K * Kp), st * K * Kp / (1 + K * Kp), st / (1 + Kp) if K != 1 else st / Kp / 2, 0.5 * st], r"^\circ C", r"\(\frac{‹st›}{1+‹Kp›(‹K›)}\) °C. The answer is ‹ANS›.")
@c.t(5)
def pstep(r):
    Kp, Ti, dt, I0, sp, pv = r.choice([1, 2, 2.5, 4]), r.choice([10, 20, 50]), r.choice([.5, 1, 2]), r.choice([10, 20, 35]), r.choice([60, 80]), 0; e = r.choice([2, 4, 5, 8]); pv = sp - e; I1 = I0 + Kp / Ti * e * dt; u = Kp * e + I1; return N(r"A PI controller has \(K_p\) = ‹Kp›, \(T_i\) = ‹Ti› s and Δt = ‹dt› s. The old integral part is ‹I0›%. Now SP = ‹sp› and PV = ‹pv›. Find the new output.", u, [Kp * e + I0, Kp * e + Kp / Ti * e * dt, I1, Kp * e + I0 + e * dt], r"\%", r"\[I=‹I0›+\frac{‹Kp›}{‹Ti›}(‹e›)(‹dt›)=‹I1›\] \(‹Kp›(‹e›)+‹I1›\). The answer is ‹ANS›.")
@c.t(5)
def osh(r): a, s = r.choice([20, 40, 50, 60]), r.choice([10, 20, 25, 40]); p = r.choice([5, 10, 15, 20, 30]); m = a + s + s * p / 100; return N(r"The setpoint goes from ‹a› to ‹a+s› °C. The highest value of the PV is ‹m› °C. Find the overshoot.", p, [(m - a - s) / (a + s) * 100, m - a - s, (m - a) / s * 100, p / 2], r"\%", r"\(\frac{‹m›-‹a+s›}{‹s›}\times100\). The answer is ‹ANS›.")
c.cases(5, "What do you change first: {}?", {"Lower Kp": "the PV swings fast with a constant size", "Raise Kp": "the PV is slow, and there is no overshoot at all", "Lower Ti": "the PV stays 2% below the setpoint for a very long time", "Raise Ti": "the PV swings slowly around the setpoint with a long period", "Repair the valve": "the output moves by 3%, but the flow does not, then it jumps"}, "First step: {k}.")

c.module(6, "PLCs and ladder logic", "PLC and ladder", "IEC 61131-3 overview; PLCopen documents", r"""
Explain the scan cycle and its effects
Read and write rungs with seal-in, timers and counters
Use one-shots, latches and step sequences
Choose inputs and outputs, and wire them safely
""", r"""
Scan time :: t_{scan}=t_{in}+t_{program}+t_{out}
Longest reaction time :: t_{max}\approx t_{filter}+2\,t_{scan}+t_{output}
Seal-in rung :: M=(START+M)\cdot\overline{STOP}
On-delay timer (TON) :: T:The output turns on when the input has been on for the preset time PT.
Off-delay timer (TOF) :: T:The output turns off when the input has been off for the preset time PT.
Counter value for a length :: n=\frac{\text{length}}{\text{length for each pulse}}
Shortest pulse that is seen :: t_{pulse}>t_{scan}
Number of modules :: n=\left\lceil\frac{\text{points}\,(1+\text{reserve})}{\text{points for each module}}\right\rceil
""", r"""
# 6.1 The scan cycle
!scan | The PLC repeats the same cycle all the time. | 460
@Scan time
Inputs are read **once** at the start. They do not change during the program. Outputs are written once at the end.
@Shortest pulse that is seen
For shorter pulses, use a high-speed counter or an interrupt.
@Longest reaction time
where: t_{filter} = filter time of the input card

# 6.2 Contacts and coils
| Symbol | Name | True when
| `--[ X ]--` | normally open contact (XIC) | the bit is 1
| `--[/X ]--` | normally closed contact (XIO) | the bit is 0
| `--( Y )--` | coil | writes the result of the rung
| `--(S)--`, `--(R)--` | set, reset | keep the value
Series is **AND**. Parallel is **OR**.
**Real switch and contact are two things.** A stop button is wired **normally closed**, so its input is 1 when nobody pushes it. In the program, use a normally **open** contact for it. If the wire breaks, the motor stops.

# 6.3 Start and stop with seal-in
```
|--[ START ]--+--[ STOP_OK ]--[ OL_OK ]--( MOTOR )--|
|--[ MOTOR ]--+                                      |
```
@Seal-in rung
Here STOP is 1 when the button is pushed. The motor contact holds the rung after you release START. After a power failure, the motor does not start by itself.

# 6.4 Timers and counters
!timers | TON, TOF and TP with the same input. | 520
@On-delay timer (TON)
@Off-delay timer (TOF)
TP gives one pulse of fixed length. **RTO** (or TONR) keeps its time when the input goes off, for example for running hours.
Counters: **CTU** counts up at each rising edge, **CTD** counts down. Q turns on at the preset value. Do not forget the reset.
@Counter value for a length
ex: conveyor, encoder wheel gives 5 mm for each pulse, cut at 1.2 m
$ n&=\frac{1200}{5}=240
ans: preset 240

# 6.5 Edges
A **one-shot** (R_TRIG) is 1 for one scan when the input goes from 0 to 1.
```
|--[ X ]--[/ X_OLD ]--( PULSE )--|
|--[ X ]--------------( X_OLD )--|
```
Toggle a lamp with one button: `LAMP := LAMP XOR PULSE`.

# 6.6 Sequences
Use one number for the step. Each step has its outputs and **one** condition to go on:
```
CASE step OF
  0: IF start THEN step := 1; END_IF;
  1: fill := TRUE;  IF level_hi THEN step := 2; END_IF;
  2: mix := TRUE;   IF timer.Q  THEN step := 3; END_IF;
  3: drain := TRUE; IF level_lo THEN step := 0; END_IF;
END_CASE;
```
The five languages of **IEC 61131-3**: Ladder (LD), Function Block (FBD), Structured Text (ST), Sequential Function Chart (SFC) and Instruction List (IL, old).

# 6.7 Inputs and outputs
| Card | Use
| Digital input 24 V DC | buttons, switches, sensors
| Transistor output | fast, DC only, small current
| Relay output | AC or DC, slow, wears out
| Analog input | 4 to 20 mA, 0 to 10 V, Pt100
| High-speed counter | encoders
@Number of modules
Plan 20% reserve. An **emergency stop** must cut the power with a **safety relay**, not only with the program.

tip: Do it like this
- One coil for one output, only once in the program.
- Safe wiring: a broken wire must stop the machine.
- Name the bits by their meaning.

trap:
- The same coil in two rungs: the last one wins.
- A timer in a step that is not called any more.
- A short pulse that falls between two scans.
""", r"""
You use the coil MOTOR in rung 3 and in rung 9. What happens? :: Rung 9 decides :: Rung 3 decides :: They are joined by OR :: The PLC stops always :: The last write wins.
A sensor gives a 2 ms pulse, and the scan time is 12 ms. What do you do? :: Use a high-speed input or an interrupt :: Use a TON of 2 ms :: Use two contacts :: Raise the scan time :: The normal scan misses it.
The stop button is wired normally closed. Which contact do you use in the ladder? :: Normally open (true when the input is 1) :: Normally closed :: A coil :: A one-shot :: Input is 1 when the button is not pushed.
Why is a stop button wired normally closed? :: A broken wire stops the machine :: It saves energy :: It is cheaper :: The PLC reads it faster :: Fail-safe.
What does the parallel contact MOTOR around START do? :: It holds the motor after START is released :: It stops the motor :: It protects from overload :: It delays the start :: Seal-in.
After a power failure, a machine with a seal-in rung :: stays off until START is pushed :: starts at once :: starts after 10 s :: runs backward :: The seal is lost.
Which timer do you use to run a fan 60 s longer than the heater? :: TOF :: TON :: CTU :: R_TRIG :: Off-delay.
Which timer do you use to ignore a level switch that flickers? :: TON :: TOF for 1 hour :: CTD :: TP :: The input must stay on for some time.
Which one keeps its time when the input goes off? :: RTO (retentive timer) :: TON :: TOF :: TP :: Running hours.
A counter must count bottles, but it counts 200 for one bottle. What is likely? :: The counter gets the level at each scan and not an edge :: The bottle is too large :: The preset is too low :: The reset is on :: Use a one-shot (own counter code).
A TON has PT = 5 s. The input is on for 4 s, off, and on for 4 s. When does Q turn on? :: Never :: After 5 s :: After 8 s :: At once :: It resets when the input goes off.
What is the order of the scan? :: Read inputs, run program, write outputs :: Run program, read inputs, write outputs :: Write outputs, read inputs, run program :: All at the same time :: The cycle.
Two contactors for forward and reverse need :: an interlock in the program and in the wiring :: only two timers :: the same coil :: a larger fuse :: Both, because a contactor can stick.
Which output card do you choose for a load that switches 5 times a second at 24 V DC? :: Transistor :: Relay :: Triac :: Analog :: No wear.
Which output card switches a 230 V AC lamp and a 24 V DC valve in the same card? :: Relay :: Transistor :: Analog :: High-speed counter :: Free contacts.
An emergency stop is only an input of a normal PLC. What is wrong? :: It must cut the power with safety-rated hardware :: It must be green :: It needs a timer :: Nothing :: A normal PLC can fail.
Which language is best for a sequence with steps and transitions? :: SFC :: IL :: FBD only :: Ladder without memory :: Sequential Function Chart.
Which language looks like Pascal? :: Structured Text :: Ladder :: SFC :: FBD :: ST.
A rung is true, the output LED is on, but the valve does not move. Where do you look? :: Wiring, supply and valve :: The ladder :: The scan time :: The IEC language :: The PLC did its job.
The input LED is off, but the sensor LED is on. Where do you look? :: The wire and the common between sensor and card :: The output card :: The timer :: The HMI :: Often PNP and NPN mixed.
What does "force" do in the PLC software? :: Sets a bit against the program :: Makes the scan faster :: Saves the program :: Clears the timers :: Dangerous on a running machine.
A step sequence stops in step 2 forever. What do you check first? :: The condition to leave step 2 :: The color of the HMI :: The first rung :: The battery :: One transition for each step.
What does a watchdog do? :: Stops the PLC when a scan takes too long :: Counts the bottles :: Guards the door :: Repeats the outputs :: Endless loops.
""")
LAD = [("|--[ A ]--[ B ]--( Y )--|", lambda a, b, d: a & b, "A AND B"), ("|--[ A ]--[/ B ]--( Y )--|", lambda a, b, d: a & (1 - b), "A AND NOT B"), ("|--[ A ]--+--( Y )--|\n|--[ B ]--+         |", lambda a, b, d: a | b, "A OR B"), ("|--[ A ]--+--[ C ]--( Y )--|\n|--[ B ]--+                |", lambda a, b, d: (a | b) & d, "(A OR B) AND C"), ("|--[ A ]--+--[/ C ]--( Y )--|\n|--[ B ]--+                 |", lambda a, b, d: (a | b) & (1 - d), "(A OR B) AND NOT C"), ("|--[ A ]--[ B ]--+--( Y )--|\n|--[/ C ]--------+         |", lambda a, b, d: (a & b) | (1 - d), "(A AND B) OR NOT C"), ("|--[/ A ]--[/ B ]--( Y )--|", lambda a, b, d: (1 - a) & (1 - b), "NOT A AND NOT B"), ("|--[ A ]--[/ B ]--+--( Y )--|\n|--[/ A ]--[ B ]--+         |", lambda a, b, d: a ^ b, "A XOR B")]
@c.t(6)
def ladv(r):
    t, f, e = r.choice(LAD); V = [(a, b, d_) for a in (0, 1) for b in (0, 1) for d_ in (0, 1)]; w = r.randint(0, 1); G = [v for v in V if f(*v) == w]; B_ = [v for v in V if f(*v) != w]; assert len(B_) >= 3; s = lambda v: "A = %d, B = %d, C = %d" % v; return Mc(r"For which inputs is Y = ‹str(w)›? ‹cb(t)›", [s(r.choice(G)), *map(s, r.sample(B_, 3))], r"The rung is Y = ‹e›. Series is AND, parallel is OR, and [/ ] is true when the bit is 0.")
@c.t(6)
def lade(r): t, f, e = r.choice(LAD); W = [x[2] for x in LAD if x[2] != e]; r.shuffle(W); return Mc(r"What does this ladder do? ‹cb(t)›", [f"Y = {e}", *[f"Y = {x}" for x in W[:3]]], r"Series is AND, parallel is OR. So Y = ‹e›.")
@c.t(6)
def cnt(r): d_, L_ = r.choice([2, 2.5, 4, 5, 8, 10]), r.choice([.4, .6, .8, 1, 1.2, 1.5, 2]); v = L_ * 1000 / d_; assert v == int(v); return I(r"A wheel on a conveyor gives one pulse for each ‹d_› mm. A saw must cut after ‹L_› m. Which preset does the counter need?", int(v), [int(L_ * 1000 * d_), int(v / 10) or 1, int(v * 2), int(v) + 1], "", r"\(\frac{‹L_*1000›}{‹d_›}\). The answer is ‹ANS›.")
@c.t(6)
def rtm(r): f, s, o = r.choice([1, 3, 6, 10]), r.choice([4, 8, 10, 15, 20]), r.choice([.5, 1, 8, 10]); return N(r"An input card has a filter of ‹f› ms. The scan time is ‹s› ms, and the output needs ‹o› ms. Find the longest reaction time.", f + 2 * s + o, [f + s + o, s, 2 * (f + s + o), 2 * s], "ms", r"A change can come just after the inputs are read, so count two scans: \(‹f›+2(‹s›)+‹o›\) ms. The answer is ‹ANS›.")
@c.t(6)
def ton(r):
    pt_, on = r.choice([3, 5, 8, 10]), r.randint(2, 14); st = r.choice([10, 20, 30]); assert on != pt_; k = r.random() < .5
    if k: R_ = f"From t = {st + pt_} s to t = {st + on} s" if on > pt_ else "Never"; return Mc(r"A TON has PT = ‹pt_› s. Its input is on from t = ‹st› s to t = ‹st+on› s. When is Q on?", [R_, f"From t = {st} s to t = {st + on} s", f"From t = {st + on} s to t = {st + on + pt_} s", f"From t = {st} s to t = {st + pt_} s", "Never" if on > pt_ else f"From t = {st + pt_} s, for good"], r"The input is on for ‹on› s, and the timer needs ‹pt_› s. ‹'Q turns on at the preset time and off with the input.' if on > pt_ else 'The time is too short, so Q stays off.'›")
    return Mc(r"A TOF has PT = ‹pt_› s. Its input is on from t = ‹st› s to t = ‹st+on› s. When is Q on?", [f"From t = {st} s to t = {st + on + pt_} s", f"From t = {st + pt_} s to t = {st + on} s" if on > pt_ else "Never", f"From t = {st} s to t = {st + on} s", f"From t = {st + on} s to t = {st + on + pt_} s"], r"Q turns on with the input at ‹st› s and stays on for ‹pt_› s after the input goes off.")
@c.t(6)
def modn(r): p, m, q = r.randint(18, 90), r.choice([8, 16, 32]), r.choice([10, 20, 25]); v = math.ceil(p * (1 + q / 100) / m); return I(r"A machine has ‹p› digital inputs. You want ‹q›% reserve. One card has ‹m› inputs. How many cards do you need?", v, [v - 1, v + 1, v + 2, math.ceil(p / m) + 3], "", r"\(\frac{‹p›(‹1+q/100›)}{‹m›}=‹p*(1+q/100)/m›\). Round up. The answer is ‹ANS›.")
@c.t(6)
def seal(r):
    ST = r.choice([[(1, 0), (0, 0), (0, 0)], [(1, 0), (0, 0), (0, 1), (0, 0)], [(0, 0), (1, 0), (1, 1), (1, 0)], [(1, 0), (0, 1), (0, 0), (1, 0)], [(1, 1), (0, 0), (1, 0), (0, 0)]]); m, H = 0, []
    for s, p in ST: m = (s | m) & (1 - p); H.append(m)
    t = "\n".join(f"scan {i + 1}: START = {s}, STOP = {p}" for i, (s, p) in enumerate(ST)); f = lambda h: ", ".join(map(str, h)); W = [[s for s, p in ST], [1 - x for x in H], [s & (1 - p) for s, p in ST], [1] * len(ST), [0] * len(ST), [*H[1:], H[0]]]; W = [w for i, w in enumerate(W) if w != H and w not in W[:i]]; return Mc(r"MOTOR starts at 0. The rung is ‹cb('|--[ START ]--+--[/ STOP ]--( MOTOR )--|\n|--[ MOTOR ]--+                        |')› The inputs are ‹cb(t)› Find MOTOR after each scan.", [f(H), *[f(w) for w in W[:3]]], r"MOTOR = (START OR MOTOR) AND NOT STOP. The old value of MOTOR holds the rung.")
c.cases(6, "Which PLC element do you use: {}?", {"TON": "a pump must run dry for 3 s before the alarm comes", "TOF": "the stairs light must stay on for 60 s after the last movement", "CTU": "a box is full after 24 bottles", "One-shot": "a button must toggle a lamp only once for each push", "RTO": "the maintenance lamp comes after 500 running hours", "Set and reset": "an alarm must stay on until the operator confirms it"}, "Use: {k}.")

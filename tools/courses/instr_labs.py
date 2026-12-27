"""Labs of ECEN 353. All code labs run in the page (assets/labs.js). Numbers were computed with the solutions below."""
from labkit import *
P = "In the page"; T = "Tested in the page"
SETUP = r"""
**You need only this page.** You write small JavaScript functions, and the page runs them against a simulated sensor, tank or machine. The same logic works in a PLC (Structured Text), in Arduino C or in Python.

If JavaScript is new for you: `let x = 0;` makes a variable, `if (a > b) { ... }` is a decision, `return x;` gives the result. `&&` is AND, `||` is OR, `!` is NOT.

**If you also want to use a real PLC tool:** the OpenPLC Editor and CODESYS are free. Labs 4, 6 and 9 can be written there in ladder or Structured Text. I did not test the labs in these tools.
"""
OP = [("OpenPLC (free PLC software)", "https://autonomylogic.com/")]
lab(1, "Calibrate a pressure sensor", tool=P, tested=T,
goal="Turn raw numbers into real pressure with two calibration points, then find the largest error of a five-point check.",
hand=r"""
The raw value is 412 at 0 bar and 3688 at 10 bar:
$ \text{slope}=\frac{10-0}{3688-412}
Compute the pressure for the raw value 2050.""",
steps="""
1. Compute the slope and the pressure for 2050 by hand.
2. Write `calibrate(raw)`. It returns the pressure in bar.
3. Write `worstError(points)`. Each point is `[raw, truePressure]`. Return the largest error in **percent of full scale** (10 bar), always positive.
4. Run the tests.
5. Look at the plot: the error is not the same everywhere. Which data-sheet word describes this shape?""",
code=dict(intro="`points` looks like `[[412, 0], [1231, 2.5], ...]`. `Math.abs(x)` gives the size of a number, `Math.max(a, b)` the larger one.", start='''
function calibrate(raw) {
  // TODO: two points: 412 -> 0 bar, 3688 -> 10 bar
  return raw / 4095 * 10;
}

function worstError(points) {
  let worst = 0;
  for (const [raw, truth] of points) {
    // TODO: error in percent of full scale (10 bar)
  }
  return worst;
}
''', test=r'''
const P = [[412, 0], [1236, 2.5], [2063, 5], [2880, 7.5], [3688, 10]];
test("raw 412 gives 0 bar", near(calibrate(412), 0, 1e-6), "you got " + show(calibrate(412)));
test("raw 3688 gives 10 bar", near(calibrate(3688), 10, 1e-6), "you got " + show(calibrate(3688)));
test("raw 2050 gives 5 bar", near(calibrate(2050), 5, 1e-4), "you got " + show(calibrate(2050)));
test("raw 300 gives a small negative pressure", calibrate(300) < 0 && calibrate(300) > -0.5, "you got " + show(calibrate(300)));
const w = worstError(P);
test("largest error of the check", near(w, 0.39683, 1e-3), "you got " + show(w));
test("a perfect sensor has error 0", near(worstError([[412, 0], [3688, 10]]), 0, 1e-6), "you got " + show(worstError([[412, 0], [3688, 10]])));
plot({ x: P.map(p => p[1]), y: P.map(p => (calibrate(p[0]) - p[1]) / 10 * 100), xl: "true pressure in bar; line: error in % of full scale" });
'''),
checks=r"""
num :: The slope, in mbar for each count :: 3.053 :: 1 :: mbar :: 10 bar / 3276 counts = 0.003053 bar. :: Divide the pressure span by the raw span.
num :: Largest error of the five-point check, in % of full scale :: 0.397 :: 2 :: % :: At 5 bar: raw 2063 gives 5.040 bar. :: The test shows your value.
mc :: The error is zero at both ends and largest in the middle. What is this? :: Non-linearity :: A zero error :: A span error :: Noise :: Two points fix the ends only.
mc :: The data sheet promises ±0.25% of full scale. What do you do? :: The sensor fails: repair it, or use a curve with more points :: Accept it, 0.4 is near 0.25 :: Test it again until it passes :: Turn the zero screw :: 0.40% is above the limit.
""", fixes="""
raw 412 is not 0 :: Subtract 412 before you multiply.
The largest error is negative or 0 :: Use `Math.abs` and keep the larger value: `worst = Math.max(worst, e)`.
Your error is 0.04 and not 0.4 :: Divide by 10 bar **and** multiply by 100.
""", sol='''
function calibrate(raw) {
  return (raw - 412) * 10 / (3688 - 412);
}

function worstError(points) {
  let worst = 0;
  for (const [raw, truth] of points) {
    const e = Math.abs(calibrate(raw) - truth) / 10 * 100;
    worst = Math.max(worst, e);
  }
  return worst;
}
''', more="Use the points to make a table with straight lines between them (interpolation). How large is the error now?")

lab(2, "Read a 4 to 20 mA signal like a PLC", tool=P, tested=T,
goal="Write the block that every plant needs: it scales the current, finds a broken wire, and does not lie about bad values.",
hand=r"""
The transmitter has the range −20 to 120 °C. The PLC card gives 0 to 27648 for 4 to 20 mA.
$ T=-20+\frac{D}{27648}(140)
Compute T for D = 6912, and the current for 50 °C.""",
steps="""
1. Do the two calculations by hand.
2. Write `readTemp(d)`. It returns an object: `{ value: ..., ok: true }`.
3. The card can also give numbers outside the range. Below −691 (3.6 mA) the wire is broken. Above 29376 (21 mA) there is a fault. Then return `ok: false`.
4. Between 3.6 and 4 mA, the value may be a little below −20 °C. That is allowed.
5. Write `filter(old, now)`: the new filtered value is `old + 0.2 * (now - old)`.
6. Run the tests and look at the plot of the filtered signal.""",
code=dict(intro="An object is written like this: `return { value: 25.3, ok: true };`", start='''
function readTemp(d) {
  // TODO: scale 0..27648 to -20..120, and find faults
  return { value: d / 27648 * 120, ok: true };
}

function filter(old, now) {
  // TODO: first-order filter
  return now;
}
''', test=r'''
const s = d => { const r = readTemp(d) || {}; return `value ${show(r.value)}, ok ${r.ok}`; };
for (const [d, v] of [[0, -20], [6912, 15], [13824, 50], [27648, 120]]) test(`card value ${d} gives ${v} °C`, near(readTemp(d).value, v, 1e-6) && readTemp(d).ok === true, s(d));
test("card value -300 (3.8 mA) is still good", readTemp(-300).ok === true && readTemp(-300).value < -20, s(-300));
test("card value -6912 (0 mA) is a broken wire", readTemp(-6912).ok === false, s(-6912));
test("card value 32000 (22.5 mA) is a fault", readTemp(32000).ok === false, s(32000));
test("the filter moves 20% of the way", near(filter(10, 20), 12, 1e-6), "filter(10, 20) gave " + show(filter(10, 20)));
let f = 50; const Y = []; for (let k = 0; k < 80; k++) { const x = (k < 20 ? 50 : 70) + 4 * Math.sin(k * 2.7); f = filter(f, x); Y.push(f); }
test("the filter makes the noise smaller", Math.max(...Y.slice(60)) - Math.min(...Y.slice(60)) < 2, "swing " + show(Math.max(...Y.slice(60)) - Math.min(...Y.slice(60))) + " °C, raw 8 °C");
plot({ x: Y.map((_, k) => k), y: Y, xl: "sample; line: filtered temperature after a step" });
'''),
checks=r"""
num :: Temperature for the card value 6912 :: 15 :: 1 :: °C :: 25% of 140 °C, minus 20. :: 6912/27648 = 0.25.
num :: Current for 50 °C :: 12 :: 1 :: mA :: The middle of the range. :: (50 + 20)/140 = 0.5.
num :: The filter gets 20% of the difference in each sample. After how many samples has it made at least 63% of a step? :: 5 :: 0 :: :: 1 − 0.8⁵ = 0.67, and 1 − 0.8⁴ = 0.59. :: Compute 1 − 0.8ⁿ.
mc :: The wire breaks. What must the program do? :: Mark the value as bad and go to a safe state :: Show −20 °C and go on heating :: Keep the last value forever :: Show 0 °C :: A false low value would turn on the heater.
""", fixes="""
0 gives 0 and not −20 :: Add the start of the range: `-20 + d / 27648 * 140`.
`Cannot read properties of undefined` :: Your function has no `return`, or it returns only a number.
−300 is a fault in your code :: The limit is −691, not 0.
""", sol='''
function readTemp(d) {
  const value = -20 + d / 27648 * 140;
  return { value: value, ok: d >= -691 && d <= 29376 };
}

function filter(old, now) {
  return old + 0.2 * (now - old);
}
''', more="Add a check for a signal that moves too fast: more than 10 °C in one sample is not possible in a tank.")

lab(3, "Compute flow and temperature from raw sensors", tool=P, tested=T,
goal="Write the three formulas that go wrong most often: the square root of an orifice, a thermocouple with its reference, and a tank with a gas pressure on top.",
hand=r"""
An orifice transmitter has a linear output for the pressure difference. 100% is 80 m³/h. Compute the flow for 8 mA:
$ Q=80\sqrt{\frac{8-4}{16}}""",
steps="""
1. Compute the flow for 8 mA. Then compute the wrong result without the square root.
2. Write `flow(mA)` in m³/h. Below 1% of the pressure difference, return 0 (**low flow cut-off**). Noise must not count as flow.
3. Write `hotEnd(mV, tRef)` for type K with 0.041 mV/°C.
4. Write `level(pBottom, pTop, rho)`: pressures in kPa, result in m, g = 9.81.
5. Run the tests.""",
code=dict(intro="`Math.sqrt(x)` is the square root. The square root of a negative number is NaN: take care of currents below 4 mA.", start='''
function flow(mA) {
  // TODO: square root and cut-off
  return (mA - 4) / 16 * 80;
}

function hotEnd(mV, tRef) {
  // TODO: add the reference junction
  return mV / 0.041;
}

function level(pBottom, pTop, rho) {
  // TODO: remove the gas pressure, kPa -> Pa
  return pBottom / (rho * 9.81);
}
''', test=r'''
for (const [i, q] of [[20, 80], [8, 40], [5, 20], [13, 60]]) test(`${i} mA gives ${q} m³/h`, near(flow(i), q, 1e-4), "you got " + show(flow(i)));
test("4.1 mA gives 0 (cut-off)", flow(4.1) === 0, "you got " + show(flow(4.1)));
test("3.95 mA gives 0 and not NaN", flow(3.95) === 0, "you got " + String(flow(3.95)));
test("4.1 mV at a 25 °C terminal gives 125 °C", near(hotEnd(4.1, 25), 125, 1e-4), "you got " + show(hotEnd(4.1, 25)));
test("0 mV gives the terminal temperature", near(hotEnd(0, 31), 31, 1e-6), "you got " + show(hotEnd(0, 31)));
test("closed tank: 150 kPa and 101 kPa, water, gives 4.995 m", near(level(150, 101, 1000), 4.99490, 1e-4), "you got " + show(level(150, 101, 1000)));
test("oil with 850 kg/m³ gives a higher level", near(level(150, 101, 850), 5.87635, 1e-4), "you got " + show(level(150, 101, 850)));
const X = [], Y = []; for (let i = 4; i <= 20; i += .25) { X.push(i); Y.push(flow(i)); } plot({ x: X, y: Y, xl: "mA; line: flow in m³/h" });
'''),
checks=r"""
num :: Flow for 8 mA :: 40 :: 1 :: m³/h :: 25% of the pressure difference is 50% of the flow. :: √0.25 = 0.5.
num :: The same signal without the square root :: 20 :: 1 :: m³/h :: Half of the real flow: a large and quiet mistake. :: 80 · 0.25.
num :: Level error in a closed tank with water, when you forget a gas pressure of 101 kPa :: 10.3 :: 2 :: m :: 101 000/(1000 · 9.81). :: Turn the pressure into meters of water.
mc :: The transmitter already takes the square root. What happens if the PLC takes it too? :: The flow is too high at small signals :: The flow is right :: The flow is always zero :: The flow is negative :: √0.5 = 0.71.
""", fixes="""
3.95 mA gives NaN :: Test for the cut-off **before** you take the square root.
The level is 1000 times too small :: Multiply kPa by 1000.
0 mV gives 0 °C :: Add `tRef`.
""", sol='''
function flow(mA) {
  const dp = (mA - 4) / 16;
  if (dp < 0.01) return 0;
  return 80 * Math.sqrt(dp);
}

function hotEnd(mV, tRef) {
  return mV / 0.041 + tRef;
}

function level(pBottom, pTop, rho) {
  return (pBottom - pTop) * 1000 / (rho * 9.81);
}
''', more="Make a totalizer: add flow · Δt every second, and give the volume of one hour in m³.")

T4 = r"""
if (typeof control !== "function") { test("control() is a function", false); return; }
let T = 25, h = false, n = 0; const X = [], Y = []; let lo = 1e9, hi = -1e9;
for (let k = 0; k < 7200; k++) {
  const u = control(T, h); if (typeof u !== "boolean") { test("control() returns true or false", false, "you returned " + show(u)); return; }
  if (u !== h) n++; h = u; T += (h ? 0.12 : 0) - (T - 25) * 0.001; if (k % 20 === 0) { X.push(k / 60); Y.push(T); } if (k > 2400) { lo = Math.min(lo, T); hi = Math.max(hi, T); }
}
test("returns true or false", true);
test("below 78 °C the heater is on", control(70, false) === true && control(77.9, false) === true);
test("above 82 °C the heater is off", control(85, true) === false && control(82.1, true) === false);
test("between the limits, it keeps the old state", control(80, true) === true && control(80, false) === false);
test("the tank stays between 77 and 83 °C", lo > 77 && hi < 83, `from ${show(lo)} to ${show(hi)} °C`);
test("not more than 120 switchings in 2 hours", n <= 120, n + " switchings");
plot({ x: X, y: Y, xl: "minutes; line: temperature in °C" });
"""
lab(4, "Control a heater with on-off control", tool=P, tested=T, links=OP,
goal="Hold a tank at 80 °C with a simple switch, and see why hysteresis protects the contactor.",
hand=r"""
The heater gives +0.12 °C each second. The loss is 0.001·(T − 25) °C each second. Near 80 °C:
$ \text{heating}=0.12-0.055\qquad \text{cooling}=-0.055
Compute the time from 78 to 82 °C and back.""",
steps="""
1. Compute the two rates near 80 °C, and the time of one full cycle.
2. Run the starter. It holds the temperature very well, but look at the number of switchings.
3. Write `control(T, isOn)`: on below 78 °C, off above 82 °C, and between them **keep the old state**.
4. Run the tests. Look at the plot.
5. Change the limits to 79 and 81 for a moment. How does the number of switchings change?""",
code=dict(intro="`T` is the temperature, and `isOn` is `true` when the heater is on now. Return `true` or `false`.", start='''
function control(T, isOn) {
  // TODO: hysteresis from 78 to 82
  return T < 80;
}
''', test=T4),
checks=r"""
num :: Heating time from 78 to 82 °C with the constant rate of 80 °C :: 61.5 :: 3 :: s :: 4/(0.12 − 0.055) = 61.5 s. :: 4 °C divided by the heating rate.
num :: Cooling time from 82 to 78 °C with the constant rate of 80 °C :: 72.7 :: 3 :: s :: 4/0.055 = 72.7 s. :: The heater is off, only the loss counts.
num :: How many full cycles do you expect in one hour? :: 26.8 :: 5 :: :: 3600/(61.5 + 72.7). Each cycle has two switchings. :: Divide one hour by the cycle time.
mc :: A contactor lives for 1 million switchings. Which change makes it live longer? :: A larger hysteresis :: A smaller hysteresis :: A stronger heater :: A faster PLC :: Fewer cycles.
mc :: The sensor sits far away from the heater. What happens to the temperature swing? :: It gets larger than the hysteresis :: It gets smaller :: It stays the same :: It disappears :: Dead time: the heater switches too late.
""", fixes="""
"it keeps the old state" fails :: The last line must be `return isOn;`.
Too many switchings :: You still compare with one limit only.
`control() returns true or false` fails :: Use `true`, not `"on"` or `1`.
""", sol='''
function control(T, isOn) {
  if (T < 78) return true;
  if (T > 82) return false;
  return isOn;
}
''', more="Write it as ladder logic: two compare blocks, one SET and one RESET coil. Which one must win if the sensor fails?")

T5 = r"""
if (typeof pid !== "function") { test("pid() is a function", false); return; }
const sim = (N, sp, load) => { const s = { I: 0, pvOld: 25, u: 0 }; let T = 25; const D = Array(10).fill(0), Y = [], U = []; for (let k = 0; k < N; k++) { const u = pid(sp(k), T, s); if (typeof u !== "number" || !isFinite(u)) return null; D.push(u); T += (25 + 0.8 * D.shift() - load(k) - T) / 60; Y.push(T); U.push(u); } return { Y, U }; };
const a = sim(900, k => 65, k => 0); if (!a) { test("pid() returns a number", false); return; }
test("the output stays between 0 and 100", Math.min(...a.U) >= 0 && Math.max(...a.U) <= 100, `from ${show(Math.min(...a.U))} to ${show(Math.max(...a.U))}`);
const end = a.Y[899]; test("no offset: the end value is 65 ± 0.5 °C", Math.abs(end - 65) < .5, "end value " + show(end));
const os = (Math.max(...a.Y) - 65) / 40 * 100; test("overshoot below 10%", os < 10, "overshoot " + show(Math.max(0, os)) + "%");
let ts = 900; for (let k = 899; k >= 0 && Math.abs(a.Y[k] - 65) < 2; k--) ts = k; test("within ±2 °C in less than 200 s", ts < 200, "settling time " + ts + " s");
const b = sim(1500, k => 65, k => k > 800 ? 12 : 0); test("a load change is corrected", Math.abs(b.Y[1499] - 65) < .7, "end value " + show(b.Y[1499]));
const w = sim(1400, k => k < 500 ? 120 : 65, k => 0); test("no windup: it leaves 100% quickly", w.U[520] < 100 && w.U[515] < 50, "output 15 s after the setpoint falls: " + show(w.U[515]));
plot({ x: b.Y.map((_, k) => k), y: b.Y, xl: "seconds; line: temperature, load change at 800 s" });
"""
lab(5, "Write and tune a PID controller", tool=P, time="75 min", tested=T,
goal="Write a PI controller with limits and anti-windup, then tune it for a tank with dead time.",
hand=r"""
A step test of this tank gave: K = 0.8 °C for each %, T = 60 s, L = 10 s. Use lambda tuning with λ = 20 s:
$ K_p=\frac{T}{K(\lambda+L)}\qquad T_i=T
Compute the Ziegler–Nichols PI values too.""",
steps="""
1. Compute Kp and Ti with lambda tuning.
2. Run the starter: it is P only. Read the offset at the end.
3. Add the integral part. The state `s.I` keeps its value from call to call. The time step is 1 s.
4. Limit the output to 0 to 100.
5. Add anti-windup: when the output is limited, do not let `s.I` grow.
6. Run the tests, and tune until all are green.
7. Try the Ziegler–Nichols values too. Compare the plots.""",
code=dict(intro="`pid(sp, pv, s)` is called once a second. `s` is an object that keeps its values: `s.I` and `s.pvOld`. Return the output in percent.", start='''
const Kp = 2;       // TODO: tune
const Ti = 60;      // TODO: tune

function pid(sp, pv, s) {
  const e = sp - pv;
  let u = Kp * e;   // TODO: add the I part
  // TODO: limit u to 0..100, anti-windup
  return u;
}
''', test=T5),
checks=r"""
num :: Kp from lambda tuning with λ = 20 s :: 2.5 :: 2 :: %/°C :: 60/(0.8 · 30). :: Use the formula in "Compute first".
num :: Kp from Ziegler–Nichols (PI, step test) :: 6.75 :: 2 :: %/°C :: 0.9 · 60/(0.8 · 10). It is much more aggressive. :: 0.9·T/(K·L).
num :: P only with Kp = 2: the offset for a step of 40 °C :: 15.4 :: 2 :: °C :: 40/(1 + 2 · 0.8). The starter ends at 49.6 °C. :: r/(1 + Kp·K).
mc :: Your loop has no offset, but it overshoots by 25% after a long time at 100%. What is missing? :: Anti-windup :: More I :: A larger setpoint step :: A faster sensor :: The I part grew while the output was limited.
mc :: The dead time becomes 30 s, because somebody moved the sensor. What do you do with Kp? :: Make it smaller :: Make it larger :: Keep it :: Make it negative :: L is in the denominator.
""", fixes="""
The value never reaches 65 :: `s.I = s.I + Kp / Ti * e;` is missing, or you do not add `s.I` to the output.
"no windup" fails :: Update `s.I` only when the output is inside 0 to 100, or subtract the part that is too much.
It swings :: Lower Kp first. Then make Ti larger.
""", sol='''
const Kp = 2.5;
const Ti = 60;

function pid(sp, pv, s) {
  const e = sp - pv;
  const I = s.I + Kp / Ti * e;
  let u = Kp * e + I;
  if (u > 100) { u = 100; }
  else if (u < 0) { u = 0; }
  else { s.I = I; }        // only when the output is not limited
  return u;
}
''', more="Add the D part from the PV: `-Kp * Td * (pv - s.pvOld)`. Then set `s.pvOld = pv`. Is it better with Td = 4 s?")

T6 = r"""
if (typeof scan !== "function") { test("scan() is a function", false); return; }
const go = L => { const M = { motor: false, startOld: false, t: 0, horn: false }; return L.map(i => { scan({ start: false, stopOk: true, overloadOk: true, ...i }, M); return { motor: !!M.motor, horn: !!M.horn }; }); };
const rep = (n, i) => Array.from({ length: n }, () => ({ ...i })), last = L => L[L.length - 1];
let r = go([{}, {}]); test("nothing pushed: motor off, horn off", !last(r).motor && !last(r).horn);
r = go([{ start: true }, ...rep(20, {})]); test("one push: the horn sounds at once", r[0].horn && r[1].horn, "horn " + r.slice(0, 3).map(x => +x.horn).join(""));
test("the motor waits while the horn sounds", !r[0].motor && !r[1].motor && !r[2].motor, "motor in the first 3 scans: " + r.slice(0, 3).map(x => +x.motor).join(""));
const at = r.findIndex(x => x.motor); test("the motor starts after 3 s (30 scans of 0.1 s)", (() => { const q = go([{ start: true }, ...rep(60, {})]), k = q.findIndex(x => x.motor); return k >= 29 && k <= 32; })(), (() => { const q = go([{ start: true }, ...rep(60, {})]); return "it started at scan " + q.findIndex(x => x.motor); })());
r = go([{ start: true }, ...rep(60, {})]); test("the horn stops, and the motor holds itself", last(r).motor && !last(r).horn, `motor ${last(r).motor}, horn ${last(r).horn}`);
r = go([{ start: true }, ...rep(60, {}), { stopOk: false }, ...rep(5, {})]); test("stop button: motor off, and it stays off", !last(r).motor && !last(r).horn);
r = go([{ start: true }, ...rep(60, {}), { overloadOk: false }, ...rep(5, {})]); test("overload: motor off, and it stays off", !last(r).motor);
r = go([{ start: true }, ...rep(10, {}), { stopOk: false }, ...rep(60, {})]); test("stop during the horn cancels the start", !last(r).motor && !last(r).horn);
r = go([...rep(5, { stopOk: false, start: true }), ...rep(40, { start: true })]); test("start held down before stop is released: no start", !last(r).motor, "use the edge of the start button");
"""
lab(6, "Program a conveyor start with a warning horn", tool=P, time="75 min", tested=T, links=OP,
goal="Write the logic of a real conveyor: seal-in, a timer, an edge and two stop conditions. The function is one PLC scan.",
hand=r"""
One scan takes 0.1 s. The horn must sound for 3 s before the motor starts:
$ n=\frac{3}{0.1}
Draw the ladder on paper first: one rung for the start edge, one for the horn, one for the timer, one for the motor.""",
steps="""
1. Draw the rungs on paper.
2. Read the inputs: `I.start`, `I.stopOk` (true when nobody pushes stop), `I.overloadOk`.
3. A push on start (the **edge**) turns on the horn. The horn holds itself.
4. While the horn is on, count `M.t`. After 3 s, the horn goes off and the motor goes on.
5. Stop or overload turns off everything, also during the horn.
6. A start button that is stuck must not start the machine again.
7. Run the tests. Read the message of the first red line only, repair it, and run again.""",
code=dict(intro="`scan(I, M)` runs one time for each PLC scan (0.1 s). `M` is the memory: `M.motor`, `M.horn`, `M.t`, `M.startOld`. Change `M`. You do not return anything.", start='''
function scan(I, M) {
  const edge = I.start && !M.startOld;   // one-shot
  M.startOld = I.start;

  // TODO: horn, timer, motor, stop
  M.motor = (I.start || M.motor) && I.stopOk;
}
''', test=T6),
checks=r"""
num :: Number of scans for the 3 s horn :: 30 :: 0 :: :: 3 s / 0.1 s. :: Divide the time by the scan time.
mc :: `stopOk` is true when nobody pushes the button. How is the button wired? :: Normally closed :: Normally open :: Over the horn :: To an output :: A broken wire also gives false: the machine stops.
mc :: The scan time changes from 0.1 s to 0.02 s. What happens to your timer that counts scans? :: The horn sounds for only 0.6 s :: Nothing :: The horn sounds for 15 s :: The motor never starts :: Use a real timer (TON) in a real PLC.
mc :: Why does the program use the edge of the start button? :: A stuck button must not start the machine again after a stop :: The edge is louder :: It saves one input :: The motor needs a pulse of current :: Safety against a stuck or taped button.
""", fixes="""
"the horn sounds at once" fails :: `if (edge) M.horn = true;` must come before the timer.
The motor starts at scan 1 :: The motor must be set only when `M.t` reaches 30.
"start held down before stop is released" fails :: Use `edge`, not `I.start`, and make the edge only count when stop and overload are ok.
""", sol='''
function scan(I, M) {
  const edge = I.start && !M.startOld;
  M.startOld = I.start;
  const ok = I.stopOk && I.overloadOk;

  if (edge && ok && !M.motor) { M.horn = true; M.t = 0; }
  if (M.horn) {
    M.t = M.t + 1;
    if (M.t >= 30) { M.horn = false; M.motor = true; }
  }
  if (!ok) { M.horn = false; M.motor = false; M.t = 0; }
}
''', more="Write the same logic in the OpenPLC Editor with TON and R_TRIG blocks. Then add a second conveyor that starts 5 s after the first.")

T7 = r"""
if (typeof alarmStep !== "function") { test("alarmStep() is a function", false); return; }
const run = V => { const A = { active: false, t: 0 }; return V.map(v => (alarmStep(v, A), !!A.active)); }, ups = L => L.filter((x, i) => x && !L[i - 1]).length, R = (n, v) => Array(n).fill(v);
test("70% gives no alarm", ups(run(R(20, 70))) === 0);
const a = run(R(20, 92)); test("92% gives an alarm after 5 s, not at once", !a[0] && !a[3] && a[6], "active after sample " + (a.indexOf(true) + 1));
test("a spike of 2 s gives no alarm", ups(run([...R(10, 85), 95, 95, ...R(20, 85)])) === 0);
const b = run([...R(10, 91), ...R(5, 89), ...R(5, 91), ...R(5, 88.5), ...R(5, 90.5)]); test("small swings around 90% give one alarm", ups(b) === 1, ups(b) + " alarms");
const c2 = run([...R(10, 92), ...R(10, 86)]); test("the alarm goes away below 87%", c2[9] && !c2[19]);
let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, V = Array.from({ length: 600 }, (_, k) => 88 + 3 * Math.sin(k / 60) + 2.4 * (rnd() - .5)); let raw = 0; V.forEach((v, i) => { if (v >= 90 && !(V[i - 1] >= 90)) raw++; });
const n = ups(run(V)); test("10 minutes of a noisy level: not more than 2 alarms", n >= 1 && n <= 2, `${n} alarms. Without your logic: ${raw}`);
plot({ x: V.map((_, k) => k), y: V, xl: "seconds; line: noisy level in %, limit 90%" });
"""
lab(7, "Stop an alarm flood", tool=P, tested=T,
goal="A noisy level makes dozens of alarms for one event. Write an alarm block with a dead band and a delay, as in a SCADA system.",
hand=r"""
The alarm limit is 90%, and the dead band is 3%. The alarm goes away at:
$ 90-3=87\%
An operator can handle about one alarm in 10 minutes. How many is that in a shift of 8 hours?""",
steps="""
1. Run the starter. Read how many alarms the noisy level makes without logic.
2. `alarmStep(v, A)` runs once a second. `A.active` is the alarm, and `A.t` is your counter.
3. Add the **on-delay**: the value must be at or above 90% for 5 s before the alarm comes.
4. Add the **dead band**: an active alarm goes away only below 87%.
5. Run the tests, and compare the two numbers in the last line.
6. Write for this alarm: cause, action of the operator, and priority.""",
code=dict(intro="Change `A.active` (true or false) and `A.t` (a number that starts at 0).", start='''
function alarmStep(v, A) {
  // TODO: delay of 5 s and dead band of 3 %
  A.active = v >= 90;
}
''', test=T7),
checks=r"""
rng :: How many alarms does the noisy level make without your logic? :: 15 :: 60 :: :: One slow swing of the level gives a flood. The test prints the exact number in its last line. :: Read the last test line.
num :: Alarms in an 8 h shift at one alarm in 10 minutes :: 48 :: 0 :: :: 8 · 6. :: Six in one hour.
mc :: What is the price of the 5 s delay? :: The operator sees a real alarm 5 s later :: Nothing :: The sensor gets slower for ever :: The limit moves to 95% :: Do not use long delays for fast dangers.
mc :: The tank overflows 20 s after 90%. Is a delay of 60 s good? :: No, the alarm comes after the overflow :: Yes, fewer alarms :: Yes, if the horn is loud :: It does not matter :: The operator needs time to act.
""", fixes="""
The alarm comes at once :: Count first: `A.t = A.t + 1;`, and set the alarm when `A.t >= 5`.
A spike makes an alarm :: Set `A.t = 0` when the value falls below 90 and the alarm is not active.
The alarm never goes away :: When active, test `v < 87`.
""", sol='''
function alarmStep(v, A) {
  if (A.active) {
    if (v < 87) { A.active = false; A.t = 0; }
  } else if (v >= 90) {
    A.t = A.t + 1;
    if (A.t >= 5) A.active = true;
  } else {
    A.t = 0;
  }
}
''', more="Add a second limit of 95% (high high) that trips the pump without any delay by the operator.")

T8 = r"""
const hx = L => Array.isArray(L) ? L.map(v => Number(v).toString(16).toUpperCase().padStart(2, "0")).join(" ") : String(L), eq = (a, b) => Array.isArray(a) && a.length === b.length && a.every((v, i) => v === b[i]);
const C = b => { let c = 0xFFFF; for (const v of b) { c ^= v; for (let i = 0; i < 8; i++) c = c & 1 ? (c >> 1) ^ 0xA001 : c >> 1; } return [...b, c & 255, c >> 8]; };
let q = request(17, 40108, 3); test("read 3 registers from 40108 of station 17", eq(q, [17, 3, 0, 0x6B, 0, 3, 0x76, 0x87]), "you sent " + hx(q) + ", expected 11 03 00 6B 00 03 76 87");
q = request(1, 40001, 1); test("register 40001 is address 0", eq(q, [1, 3, 0, 0, 0, 1, 0x84, 0x0A]), "you sent " + hx(q));
q = request(9, 40601, 10); test("addresses above 255 use the high byte", eq(q, C([9, 3, 2, 0x58, 0, 10])), "you sent " + hx(q));
let a = answer(C([17, 3, 6, 0, 235, 4, 180, 255, 156])); test("an answer with three registers", eq(a, [235, 1204, 65436]), "you got " + show(a));
const bad = C([17, 3, 2, 0, 235]); bad[4] = 234; a = answer(bad); test("a frame with a wrong CRC gives null", a === null, "you got " + show(a));
a = answer(C([17, 0x83, 2])); test("an exception answer (83) gives null", a === null, "you got " + show(a));
"""
lab(8, "Speak Modbus RTU by hand", tool=P, time="60 min", tested=T,
goal="Build a real Modbus request with its CRC, and read the answer of a power meter. This is what you see in a bus analyzer when nothing works.",
hand=r"""
You read 3 registers from 40108 of station 17. On paper, write the first six bytes in hex. Then compute the length of the answer:
$ 5+2N""",
steps="""
1. Write the six bytes by hand: station, function 3, address (2 bytes), number (2 bytes).
2. `crc(bytes)` is given. It returns a number of 16 bits. The **low byte goes first**.
3. Write `request(station, register, n)`. It returns an array of 8 numbers.
4. Write `answer(frame)`. Check the CRC first, then look for an exception, then return the registers as numbers.
5. Run the tests. The messages show your frame in hex.""",
code=dict(intro="`x >> 8` gives the high byte, and `x & 255` the low byte. `0x6B` is a hex number. `frame.slice(0, -2)` is the frame without its last two bytes.", start='''
function crc(bytes) {              // finished, do not change
  let c = 0xFFFF;
  for (const b of bytes) {
    c ^= b;
    for (let i = 0; i < 8; i++) c = c & 1 ? (c >> 1) ^ 0xA001 : c >> 1;
  }
  return c;
}

function request(station, register, n) {
  const f = [station, 3];
  // TODO: address (register - 40001), number, CRC
  return f;
}

function answer(frame) {
  // TODO: check the CRC and the function code
  const regs = [];
  // TODO: frame[2] is the number of data bytes
  return regs;
}
''', test=T8),
checks=r"""
num :: Length of the answer for 3 registers :: 11 :: 0 :: bytes :: 5 + 2 · 3. :: Station, function, count, data, CRC.
num :: Time of this answer at 9600 baud with 11 bits for each character :: 12.6 :: 2 :: ms :: 11 · 11/9600 s. :: Bytes times bits, divided by the baud rate.
num :: The register is 65436 and signed. Which value is it? :: -100 :: 0.1 :: :: 65436 − 65536. :: Above 32767, subtract 65536.
mc :: The meter answers `01 83 02 C0 F1`. What is wrong? :: The register address does not exist :: The baud rate :: The termination :: The station address :: Exception 02 is "illegal data address".
mc :: No answer at all comes. Which one is **not** a possible reason? :: A wrong scale factor :: A wrong station address :: A and B exchanged :: A wrong baud rate :: The scale is applied after the answer.
""", fixes="""
The CRC bytes are exchanged :: Low byte first: `f.push(c & 255, c >> 8)`.
Every value belongs to the next register :: The address is register − 40001.
Register values are too small :: high · 256 + low.
""", sol='''
function crc(bytes) {
  let c = 0xFFFF;
  for (const b of bytes) {
    c ^= b;
    for (let i = 0; i < 8; i++) c = c & 1 ? (c >> 1) ^ 0xA001 : c >> 1;
  }
  return c;
}

function request(station, register, n) {
  const a = register - 40001;
  const f = [station, 3, a >> 8, a & 255, n >> 8, n & 255];
  const c = crc(f);
  f.push(c & 255, c >> 8);
  return f;
}

function answer(frame) {
  const body = frame.slice(0, -2);
  const c = crc(body);
  if (frame[frame.length - 2] !== (c & 255) || frame[frame.length - 1] !== (c >> 8)) return null;
  if (frame[1] & 0x80) return null;
  const regs = [];
  for (let i = 0; i < frame[2]; i += 2) regs.push(frame[3 + i] * 256 + frame[4 + i]);
  return regs;
}
''', more="With an ESP32 and a MAX485 module, send your frame to a real energy meter. Start with one register.")

T9 = r"""
if (typeof plc !== "function") { test("plc() is a function", false); return; }
const sim = (N, ev) => { const M = { step: 0, t: 0, I: 0, startOld: false }; let L = 5, T = 25, mix = 0; const Y = [], St = [], O = []; let maxL = 0, dry = false, both = false, maxT = 0;
  for (let k = 0; k < N; k++) { const I = { start: false, stopOk: true, level: L, temp: T, ...(ev ? ev(k, L, T) : {}) }; const Q = plc(I, M) || {}; const q = { fill: !!Q.fill, drain: !!Q.drain, mixer: !!Q.mixer, heat: Math.max(0, Math.min(100, +Q.heat || 0)) };
    if (q.heat > 0 && L < 30) dry = true; if (q.fill && q.drain) both = true; L = Math.max(0, Math.min(110, L + (q.fill ? 1 : 0) - (q.drain ? 1.5 : 0))); T += q.heat * 0.012 * (L > 5 ? 1 : 3) - (T - 25) * 0.004 - (q.fill ? .15 * (T - 25) / 20 : 0); if (q.mixer) mix++;
    maxL = Math.max(maxL, L); maxT = Math.max(maxT, T); Y.push(T); St.push(M.step); O.push(q); } return { L, T, Y, St, O, maxL, dry, both, maxT, mix }; };
const start = k => ({ start: k === 5 || k === 6 }), a = sim(1200, start);
test("before start, all outputs are off", !a.O[3].fill && !a.O[3].drain && !a.O[3].heat);
test("it fills to 80%, not more than 85%", a.maxL >= 79 && a.maxL <= 85, "highest level " + show(a.maxL) + "%");
const kH = a.O.findIndex(q => q.heat > 0); test("the heater comes only after the tank is full", kH > 50 && !a.dry, "heater on at " + kH + " s");
test("the batch reaches 60 °C, and not more than 64 °C", a.maxT >= 59 && a.maxT <= 64, "highest temperature " + show(a.maxT) + " °C");
const kD = a.O.findIndex(q => q.drain), hold = kD < 0 ? 0 : a.Y.slice(0, kD).filter(t => t >= 58).length; test("it holds 58 °C or more for at least 120 s", hold >= 120, hold + " s");
test("the mixer runs while it heats", a.O.filter(q => q.heat > 0 && !q.mixer).length === 0 && a.mix > 0);
test("it drains to 5% or less and goes back to step 0", kD > 0 && a.L <= 6 && a.St[1199] === 0, `level ${show(a.L)}%, step ${a.St[1199]}`);
test("fill and drain are never open together", !a.both);
const s = sim(500, k => ({ start: k === 5, stopOk: !(k >= 150 && k < 153) })); test("stop turns off all outputs at once", !s.O[150].fill && !s.O[150].heat && !s.O[150].drain && !s.O[150].mixer);
test("after stop, it does not go on by itself", !s.O[400].heat && !s.O[400].fill);
const w = sim(700, k => ({ start: k === 5, ...(k >= 120 ? { temp: -999 } : {}) })); test("a broken temperature sensor turns off the heater", w.O.slice(121).every(q => !q.heat), "a reading of −999 means a fault");
plot({ x: a.Y.map((_, k) => k), y: a.Y, xl: "seconds; line: temperature of the batch" });
"""
lab(9, "Final project: automate a batch tank", tool=P, time="4 to 6 hours", tested=T, links=OP, project=True, m=6,
goal=r"""
Write the complete control program of a small heating tank. The page simulates the tank for 20 minutes and checks your program.
| Requirement | Value
| Start | with the edge of the start button
| Fill | to 80%, never above 85%
| Heat | to 60 °C, never above 64 °C, only with a full tank, mixer on
| Hold | at least 120 s at 58 °C or more
| Drain | to 5%, then back to step 0
| Stop button | all outputs off at once, no restart by itself
| Sensor fault | temperature below −50 °C: heater off""",
hand=r"""
The heater gives 0.012 °C each second for each percent. The loss is 0.004·(T − 25). To **hold** 60 °C:
$ u=\frac{0.004(60-25)}{0.012}
Also compute how long the heating takes at 100%, when you ignore the loss.""",
steps="""
1. Draw the step sequence: 0 wait, 1 fill, 2 heat, 3 hold, 4 drain. Write the condition for each change.
2. Make an I/O list: name, type, meaning, safe state.
3. Write the sequence with `M.step`. Test it before you add the controller.
4. Add the temperature control: PI, or P with a constant part from the hand calculation. Limit it to 0 to 100.
5. Add the hold timer.
6. Add stop and the sensor fault. They must work in **every** step.
7. Run the tests until all are green.
8. Write one page: sequence chart, I/O list, tuning, and a plot.
9. Optional: write it in Structured Text in the OpenPLC Editor. Or build it with an ESP32, a level switch and a lamp as the heater.""",
code=dict(intro="`plc(I, M)` runs once a second. Inputs: `I.start`, `I.stopOk`, `I.level` (%), `I.temp` (°C). Memory: `M.step`, `M.t`, `M.I`, `M.startOld`. Return the outputs: `{ fill, drain, mixer, heat }`. `heat` is 0 to 100.", start='''
function plc(I, M) {
  const Q = { fill: false, drain: false, mixer: false, heat: 0 };
  const edge = I.start && !M.startOld;
  M.startOld = I.start;

  if (M.step === 0 && edge) M.step = 1;
  if (M.step === 1) {
    Q.fill = true;
    if (I.level >= 80) M.step = 2;
  }
  // TODO: step 2 heat, step 3 hold, step 4 drain
  // TODO: stop button and sensor fault
  return Q;
}
''', test=T9),
checks=r"""
num :: Heater output that holds 60 °C :: 11.7 :: 3 :: % :: 0.14/0.012. :: Heating = loss.
num :: Heating time from 25 to 60 °C at 100%, without the loss :: 29.2 :: 3 :: s :: 35/1.2. :: 100% gives 1.2 °C each second.
mc :: The level sensor fails and always shows 0% during filling. What protects the tank? :: A separate high level switch that closes the valve :: The mixer :: The PID :: The start button :: Never trust one sensor for a dangerous limit.
mc :: Why is the stop condition at the end of the program (or the first test)? :: It must win over every step :: It runs faster there :: The language wants it :: To save memory :: The last write wins.
""", fixes="""
The heater runs with an empty tank :: Heat only in steps 2 and 3.
The temperature goes above 64 °C :: Lower the gain, or limit the integral part. Start the PI only near the setpoint.
The hold time is too short :: Start the timer only at 58 °C or more.
After stop, it goes on :: Set `M.step = 0`.
""", sol='''
function plc(I, M) {
  const Q = { fill: false, drain: false, mixer: false, heat: 0 };
  const edge = I.start && !M.startOld;
  M.startOld = I.start;
  const tempOk = I.temp > -50 && I.temp < 150;

  if (M.step === 0 && edge) { M.step = 1; M.t = 0; }
  if (M.step === 1) {
    Q.fill = true;
    if (I.level >= 80) { M.step = 2; Q.fill = false; }
  } else if (M.step === 2 || M.step === 3) {
    Q.mixer = true;
    // P control with the constant part that covers the loss at 60 degrees
    Q.heat = tempOk ? Math.max(0, Math.min(100, 11.7 + 20 * (60 - I.temp))) : 0;
    if (M.step === 2 && tempOk && I.temp >= 58) { M.step = 3; M.t = 0; }
    if (M.step === 3) { M.t = M.t + 1; if (M.t >= 125) { M.step = 4; Q.heat = 0; } }
  } else if (M.step === 4) {
    Q.drain = true;
    if (I.level <= 5) { M.step = 0; Q.drain = false; }
  }

  if (!I.stopOk) { M.step = 0; return { fill: false, drain: false, mixer: false, heat: 0 }; }
  return Q;
}
''', more="Add an alarm list from Lab 7 and a Modbus register map, so that a SCADA system could read your tank.")
if __name__ == "__main__": write("instr", SETUP)

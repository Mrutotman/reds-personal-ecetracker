"""Labs of ECEN 462. Everything runs in the page (assets/labs.js). Numbers were computed with the solutions below."""
from labkit import *
import pathlib
P = "In the page"; T = "Tested in the page"
SETUP = r"""
**You need only this page.** You write short JavaScript functions: they place devices on a floor plan, compute cables and prices, and control a door and an air conditioner. The formulas are the same in Excel or on paper.

**For the drawings:** LibreCAD and draw.io are free. Every lab has a paper task, and for the final project you need a floor plan.

**Important:** the numbers in these labs are for learning. A real building needs the present codes, a permit and the signature of a professional electronics engineer.
"""
DW = [("LibreCAD", "https://librecad.org/"), ("draw.io", "https://www.drawio.com/")]
lab(1, "Power for devices far away", tool=P, tested=T,
goal="Compute the voltage at the last device, choose the wire and size the battery of a small security system.",
hand=r"""
A 24 V supply feeds an electric lock with 0.5 A over 60 m of 18 AWG (0.82 mm²).
$ V_d=\frac{2(0.0172)(60)(0.5)}{0.82}
Compute the voltage at the lock. Then do it again with a 12 V supply and a lock that takes 1 A.""",
steps="""
1. Do both calculations by hand. How many percent are lost?
2. Write `drop(L, I, A)`: the voltage drop of a pair of wires.
3. Write `last(Vs, A, loads)`: several devices hang on one cable. `loads` is a list of `{ at, i }`: distance from the supply in m and current in A, sorted by distance. Each piece of cable carries the current of **all** devices behind it. Return the voltage at the last device.
4. Write `wire(Vs, Vmin, loads)`: the thinnest gauge of the table that keeps the last device at `Vmin` or more. Return the AWG number or `null`.
5. Write `battery(st, tst, al, tal)`: standby current and hours, alarm current and **minutes**, factor 1.2.
6. Run the tests.
7. Draw the cable with four devices on paper, and write the current into each piece.""",
code=dict(intro="The table `AWG` has the gauge and the area in mm², from thin to thick.", start='''
const AWG = [[22, 0.33], [18, 0.82], [16, 1.31], [14, 2.08], [12, 3.31]];

function drop(L, I, A) {
  return 0.0172 * L * I / A;       // TODO: there and back
}

function last(Vs, A, loads) {
  let v = Vs, before = 0;
  for (let k = 0; k < loads.length; k++) {
    // TODO: current of this device and all behind it
  }
  return v;
}

function wire(Vs, Vmin, loads) {
  // TODO
  return 22;
}

function battery(st, tst, al, tal) {
  return st * tst;                 // TODO
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b)), r = .0172;
t("drop of the hand example", drop(60, .5, .82), 2 * r * 60 * .5 / .82, 1e-6);
const A = [{ at: 60, i: .5 }], B = [{ at: 20, i: .3 }, { at: 45, i: .3 }, { at: 70, i: .3 }, { at: 90, i: .6 }], C = [{ at: 100, i: 2 }, { at: 200, i: 2 }];
const lv = (V, a, L) => { let v = V, b = 0; L.forEach((d, k) => { v -= 2 * r * (d.at - b) * L.slice(k).reduce((s, x) => s + x.i, 0) / a; b = d.at; }); return v; };
t("one device: voltage at the lock", last(24, .82, A), lv(24, .82, A), 1e-6); t("four devices on one cable", last(24, 1.31, B), lv(24, 1.31, B), 1e-6);
const W = [[22, .33], [18, .82], [16, 1.31], [14, 2.08], [12, 3.31]], w = (V, m, L) => { for (const [g, a] of W) if (lv(V, a, L) >= m) return g; return null; };
for (const [n, V, m, L] of [["one lock, 24 V", 24, 21.6, A], ["the same lock, 12 V", 12, 10.8, A], ["four devices, at least 20 V", 24, 20, B], ["too much for every wire", 24, 20, C]]) t("wire: " + n, wire(V, m, L), w(V, m, L));
t("battery: 0.2 A for 24 h, 1.5 A for 15 min", battery(.2, 24, 1.5, 15), 6.21, 1e-6); t("battery: 0.35 A for 24 h, 2 A for 5 min", battery(.35, 24, 2, 5), 10.28, 1e-6);
'''),
checks=r"""
num :: Voltage at the lock (24 V, 0.5 A) :: 22.7 :: 0.5 :: V :: 24 − 1.26. :: 2 · 0.0172 · 60 · 0.5/0.82.
num :: Voltage at the lock (12 V, 1 A) :: 9.48 :: 1 :: V :: 12 − 2.52. :: Two times the current.
mc :: The same power at 12 V: how much larger is the loss in percent, compared with 24 V? :: Four times :: Two times :: The same :: Eight times :: 5.2% against 21%.
mc :: Four devices hang on one cable. Which piece carries the most current? :: The first piece at the supply :: The last piece :: All the same :: The middle piece :: It feeds all.
""", fixes="""
All values are half of the expected ones :: The current goes there **and back**: factor 2.
"four devices" is wrong :: The length of a piece is `at` minus the `at` of the device before.
The battery is much too large :: The alarm time is in minutes: divide by 60.
""", sol='''
const AWG = [[22, 0.33], [18, 0.82], [16, 1.31], [14, 2.08], [12, 3.31]];

function drop(L, I, A) {
  return 2 * 0.0172 * L * I / A;
}

function last(Vs, A, loads) {
  let v = Vs, before = 0;
  for (let k = 0; k < loads.length; k++) {
    let I = 0;
    for (let j = k; j < loads.length; j++) I += loads[j].i;
    v -= drop(loads[k].at - before, I, A);
    before = loads[k].at;
  }
  return v;
}

function wire(Vs, Vmin, loads) {
  for (const [g, A] of AWG) if (last(Vs, A, loads) >= Vmin) return g;
  return null;
}

function battery(st, tst, al, tal) {
  return (st * tst + al * tal / 60) * 1.2;
}
''', more="Measure a real cable: load a 20 m pair with a 12 V lamp, and measure the voltage at both ends.")

lab(2, "Place smoke detectors on a plan", tool=P, tested=T,
goal="Let your program place the detectors of a room. The page checks every 0.5 m of the ceiling. Then size the battery and test the horn.",
hand=r"""
A canteen has 24 m × 13 m and a flat ceiling. The spacing is 9.1 m.
$ n=\left\lceil\frac{24}{9.1}\right\rceil\left\lceil\frac{13}{9.1}\right\rceil
Compute n, the distance between the detectors, and the distance to the walls. Draw it on paper.""",
steps="""
1. Do the calculation and the drawing.
2. Write `place(L, W, S)`: a list of `[x, y]`. Divide the room into equal boxes, and put a detector in the middle of each box.
3. Write `covered(p, list, S)`: is the point p not more than 0.7·S away from one detector?
4. Write `battery(panel, n, det, horns, horn)`: currents in mA, 24 h standby, 5 min alarm, factor 1.2, result in Ah.
5. Write `horn(L3, d, door)`: level at d meters. `L3` is the level at 3 m, `door` is the loss of a closed door in dB.
6. Run the tests.
7. Which rooms of your school building need a **heat** detector?""",
code=dict(intro="The corner of the room is (0, 0). Box number i of n along a length L has its middle at (i + 0.5)·L/n.", start='''
function place(L, W, S) {
  const nx = Math.ceil(L / S), ny = 1;      // TODO
  const out = [];
  for (let i = 0; i < nx; i++) out.push([(i + 0.5) * L / nx, W / 2]);
  return out;
}

function covered(p, list, S) {
  // TODO: Math.hypot(dx, dy) gives a distance
  return true;
}

function battery(panel, n, det, horns, horn) {
  return 0;                                 // TODO
}

function horn(L3, d, door) {
  return L3;                                // TODO
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b)), S = 9.1;
for (const [n, L, W] of [["canteen 24 × 13 m", 24, 13], ["classroom 9 × 7 m", 9, 7], ["corridor 40 × 2.4 m", 40, 2.4], ["hall 30 × 20 m", 30, 20]]) { const g = place(L, W, S); let bad = 0, wall = 0; if (!Array.isArray(g) || !g.length) { test(n, false, "you got " + show(g)); continue; }
  for (let x = 0; x <= L; x += .5) for (let y = 0; y <= W; y += .5) if (!g.some(q => Math.hypot(q[0] - x, q[1] - y) <= .7 * S + 1e-9)) bad++;
  const mx = Math.min(...g.map(q => q[0])), my = Math.min(...g.map(q => q[1])), Mx = Math.max(...g.map(q => q[0])), My = Math.max(...g.map(q => q[1])); wall = Math.max(mx, my, L - Mx, W - My); const c = Math.ceil(L / S) * Math.ceil(W / S);
  test(n + ": complete and not too many", !bad && wall <= S / 2 + 1e-9 && g.length <= c, bad ? bad + " points of the ceiling are not covered" : "detectors: " + g.length + ", largest distance to a wall " + show(wall) + " m"); }
t("covered: 6 m away", covered([0, 0], [[6, 0], [20, 0]], S), true); t("covered: 6.5 m away", covered([0, 0], [[6.5, 0]], S), false); t("covered: between four detectors", covered([5, 5], [[0, 0], [10, 0], [0, 10], [10, 10]], S), false);
t("battery: 180 mA, 60 × 0.4 mA, 20 × 100 mA", battery(180, 60, .4, 20, 100), (.204 * 24 + 2.204 / 12) * 1.2, 1e-6); t("horn: 95 dBA at 3 m, 12 m, open", horn(95, 12, 0), 95 - 20 * Math.log10(4), 1e-6); t("horn: 95 dBA at 3 m, 9 m, closed door", horn(95, 9, 25), 70 - 20 * Math.log10(3), 1e-6);
'''),
checks=r"""
num :: Detectors for the canteen :: 6 :: 0.5 ::  :: 3 · 2. :: Round both numbers up.
num :: Distance between two detectors along the 24 m :: 8 :: 1 :: m :: 24/3. :: Equal boxes.
num :: Distance from the first detector to the short wall :: 4 :: 1 :: m :: Half of the spacing. :: 8/2.
num :: A horn has 95 dBA at 3 m. How much arrives in a bedroom 9 m away behind a closed door (25 dB)? :: 60.5 :: 0.6 :: dBA :: 95 − 9.5 − 25. :: 20 log 3 = 9.54.
mc :: A bedroom needs 75 dBA at the pillow. What do you do? :: Put a small sounder into the bedroom :: Leave the door open for ever :: Take a horn with 130 dBA in the corridor :: Nothing :: 60.5 is far below 75.
""", fixes="""
Many points are not covered :: You placed only one row. Compute `ny` in the same way as `nx`.
The distance to the wall is too large :: The first detector is at half a box, not at 0 or at S.
The battery is wrong :: The standby current flows during the alarm too.
""", sol='''
function place(L, W, S) {
  const nx = Math.ceil(L / S), ny = Math.ceil(W / S);
  const out = [];
  for (let i = 0; i < nx; i++)
    for (let j = 0; j < ny; j++)
      out.push([(i + 0.5) * L / nx, (j + 0.5) * W / ny]);
  return out;
}

function covered(p, list, S) {
  return list.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) <= 0.7 * S);
}

function battery(panel, n, det, horns, horn) {
  const st = (panel + n * det) / 1000;
  const al = st + horns * horn / 1000;
  return (st * 24 + al * 5 / 60) * 1.2;
}

function horn(L3, d, door) {
  return L3 - 20 * Math.log10(d / 3) - door;
}
''', more="Take the floor plan of your school, and mark detectors, call stations and horns. Count the devices on each floor.")

lab(3, "Cameras: lens, pixels, disks", tool=P, tested=T,
goal="Choose the lens for a task, and compute the storage, the disks and the PoE switch for a small building.",
hand=r"""
A 4 MP camera (2560 pixels, sensor 5.4 mm) must identify people at a gate 6 m away: 250 px/m.
$ f\ge\frac{250(5.4)(6)}{2560}
Compute f. Choose from 2.8, 4, 6, 8 and 12 mm. How wide is the scene then?""",
steps="""
1. Do the calculation by hand.
2. Write `density(nx, f, d)`: pixels for each meter, with a sensor of 5.4 mm.
3. Write `lens(need, nx, d)`: the widest lens (smallest f) of the list that reaches `need`, or `null`.
4. Write `storage(cams, days)`: `cams` is a list of `{ n, mbps, hours }`. Result in TB.
5. Write `disks(tb, size)`: number of disks for RAID 5, at least 3.
6. Write `sw(ports, watts)`: the cheapest switch of the list `SW` with enough ports and 1.2 times the watts. Return its name or `null`.
7. Run the tests.
8. Go to an entrance with your phone. How many pixels wide is a face at 5 m? A face is about 16 cm wide.""",
code=dict(intro="`SW` is a list of `{ name, ports, poe, price }`. The page gives it to you as the third argument of `sw`.", start='''
const LENS = [2.8, 4, 6, 8, 12];

function density(nx, f, d) {
  return nx / d;                  // TODO: width of the scene
}

function lens(need, nx, d) {
  // TODO
  return LENS[0];
}

function storage(cams, days) {
  let tb = 0;
  for (const c of cams) tb += c.n * c.mbps;   // TODO
  return tb;
}

function disks(tb, size) {
  return Math.ceil(tb / size);    // TODO
}

function sw(ports, watts, SW) {
  return SW[0].name;              // TODO
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b));
t("pixel density: 2560 px, 4 mm, 5 m", density(2560, 4, 5), 2560 * 4 / 27, 1e-6); t("pixel density: 1920 px, 12 mm, 20 m", density(1920, 12, 20), 1920 * 12 / 108, 1e-6);
t("lens: identify at 6 m with 4 MP", lens(250, 2560, 6), 4); t("lens: recognize at 15 m with 2 MP", lens(125, 1920, 15), 6); t("lens: detect at 20 m with 2 MP", lens(25, 1920, 20), 2.8); t("lens: identify at 30 m with 2 MP is impossible", lens(250, 1920, 30), null);
const C = [{ n: 10, mbps: 4, hours: 24 }, { n: 6, mbps: 2, hours: 12 }]; t("storage of 16 cameras for 30 days", storage(C, 30), (40 * 24 + 12 * 12) * 3600 * 30 / 8e6, 1e-6);
t("disks of 6 TB for 14.9 TB", disks(14.9, 6), 4); t("disks of 8 TB for 5 TB: RAID 5 needs three", disks(5, 8), 3);
const Z = [{ name: "8P", ports: 8, poe: 120, price: 6000 }, { name: "16P-low", ports: 16, poe: 150, price: 9500 }, { name: "24P", ports: 24, poe: 370, price: 21000 }, { name: "16P-high", ports: 16, poe: 250, price: 14000 }];
t("switch for 7 cameras with 50 W in total", sw(7, 50, Z.slice()), "8P"); t("switch for 14 cameras with 130 W", sw(14, 130, Z.slice()), "16P-high"); t("switch for 20 cameras with 200 W", sw(20, 200, Z.slice()), "24P"); t("30 ports: none", sw(30, 100, Z.slice()), null);
const X = [2, 3, 4, 5, 6, 8, 10, 12, 15, 20]; plot({ x: X, y: X.map(d => density(2560, 4, d)), xl: "distance in m; line: pixels for each meter (4 MP, 4 mm)" });
'''),
checks=r"""
num :: Smallest f for the gate :: 3.16 :: 1 :: mm :: 8100/2560. :: So 4 mm is the first lens of the list.
num :: Width of the scene at 6 m with 4 mm :: 8.1 :: 1 :: m :: 5.4 · 6/4. :: W = w·d/f.
num :: Storage of the 16 cameras in the test :: 14.9 :: 1 :: TB :: (960 + 144) · 3600 · 30/8 · 10⁶. :: Read the message of the test.
mc :: From the plot: up to which distance can this camera identify people (250 px/m)? :: About 7.6 m :: About 3 m :: About 15 m :: About 30 m :: 2560 · 4/(250 · 5.4).
mc :: The owner wants 90 days. What changes first? :: The number of disks: three times the storage :: The lens :: The PoE budget :: The cable :: 44.7 TB.
""", fixes="""
The lens is one step too long :: Start with the smallest f, and stop at the first one that is good.
The storage is 8 times too large :: Mbit to MB: divide by 8. Then 10⁶ MB = 1 TB.
RAID 5 has too few disks :: Add one for the parity, and take at least 3.
""", sol='''
const LENS = [2.8, 4, 6, 8, 12];

function density(nx, f, d) {
  const W = 5.4 * d / f;
  return nx / W;
}

function lens(need, nx, d) {
  for (const f of LENS) if (density(nx, f, d) >= need) return f;
  return null;
}

function storage(cams, days) {
  let tb = 0;
  for (const c of cams) tb += c.n * c.mbps * 3600 * c.hours * days / 8e6;
  return tb;
}

function disks(tb, size) {
  return Math.max(3, Math.ceil(tb / size) + 1);
}

function sw(ports, watts, SW) {
  const ok = SW.filter(s => s.ports >= ports && s.poe >= 1.2 * watts);
  ok.sort((a, b) => a.price - b.price);
  return ok.length ? ok[0].name : null;
}
''', more="Use the planning tool of a camera maker, and compare its storage with yours for the same bit rate.")

lab(4, "Program a door controller", tool=P, tested=T,
goal="Write the brain of a controlled door: cards with groups and times, exit button, fire signal and two alarms. Nobody may be locked in.",
hand=r"""
A door has a magnet lock with 0.5 A and a reader with 0.15 A at 12 V. It must run 4 h without mains.
$ C=\frac{(0.5+0.15)(4)}{0.8}
Compute the battery. Then write a table: what does the lock do with a valid card, a wrong card, the button, a fire, a power failure?""",
steps="""
1. Do the calculation and the table.
2. Write `allowed(card, t, DB)`. `DB` has for each card `{ from, to, days }` with hours and a list of days (1 = Monday). `from` is allowed, `to` is not. Unknown card: `false`.
3. The function `door(S, M)` runs every 0.1 s. Inputs: `S.t` (seconds), `S.card` (number or `null`), `S.hour`, `S.day`, `S.rex` (button), `S.fire`, `S.open` (door contact), `S.DB`. `M` is your memory.
4. Return `{ lock, alarm }`. `lock: true` means power on the magnet = closed.
5. A valid card or the button opens for 5 s.
6. `S.fire` opens at once, also without a card, and stays open while the signal is there.
7. Alarm `"forced"`: the door is open, but was not released in the last 5 s. Alarm `"held"`: released, but open for more than 30 s. Otherwise `null`. No alarm during a fire.
8. Run the tests. Then compare with your table.""",
code=dict(intro="Remember in `M.until` how long the lock stays open. `M.since` can hold the time when the door was opened, and `M.legal` if this was after a release.", start='''
function allowed(card, hour, day, DB) {
  const p = DB[card];
  return !!p;                       // TODO: hours and days
}

function door(S, M) {
  if (M.until === undefined) { M.until = -1; M.since = null; M.legal = false; }

  if (S.card !== null && allowed(S.card, S.hour, S.day, S.DB)) M.until = S.t + 5;
  // TODO: button, fire

  let alarm = null;
  // TODO: forced, held

  return { lock: S.t >= M.until, alarm };
}
''', test=r'''
const DB = { 101: { from: 6, to: 20, days: [1, 2, 3, 4, 5] }, 202: { from: 0, to: 24, days: [1, 2, 3, 4, 5, 6, 7] } }, t = (n, a, b) => test(n, a === b, "you got " + show(a) + ", expected " + show(b));
t("teacher at 9 h on Tuesday", allowed(101, 9, 2, DB), true); t("teacher at 20 h", allowed(101, 20, 2, DB), false); t("teacher on Sunday", allowed(101, 9, 7, DB), false); t("guard on Sunday at 3 h", allowed(202, 3, 7, DB), true); t("unknown card", allowed(999, 9, 2, DB), false);
const run = (T, ev, o = {}) => { const M = {}, R = []; for (let k = 0; k <= T * 10; k++) { const s = k / 10, S = { t: s, card: null, hour: 9, day: 2, rex: false, fire: false, open: false, DB, ...o }; for (const [a, b, p] of ev) if (s >= a - 1e-9 && s < b - 1e-9) Object.assign(S, p); R.push([s, door({ ...S }, M)]); } return x => R[Math.round(x * 10)][1]; };
let r = run(20, [[2, 2.1, { card: 101 }]]); t("no card: the lock holds", r(1).lock, true); t("valid card: open after 1 s", r(3).lock, false); t("valid card: closed again after 5 s", r(7.5).lock, true);
r = run(10, [[2, 2.1, { card: 101 }]], { hour: 22 }); t("card at 22 h: stays closed", r(3).lock, true);
r = run(10, [[2, 2.2, { rex: true }]], { hour: 23, day: 7 }); t("exit button works on Sunday at 23 h", r(3).lock, false);
r = run(60, [[5, 50, { fire: true }], [10, 48, { open: true }]]); t("fire: open at once", r(5).lock, false); t("fire: still open after 40 s", r(45).lock, false); t("fire: no alarm from the open door", r(44).alarm, null); t("after the fire signal: locked again", r(56).lock, true);
r = run(20, [[8, 12, { open: true }]]); t("door opened without a release: forced", r(9).alarm, "forced");
r = run(70, [[2, 2.1, { card: 202 }], [4, 60, { open: true }]]); t("normal passage: no alarm after 10 s", r(14).alarm, null); t("chair in the door: held after 30 s", r(36).alarm, "held"); t("door closed again: alarm off", r(62).alarm, null);
'''),
checks=r"""
num :: Battery for the door :: 3.25 :: 1 :: Ah :: 0.65 · 4/0.8. :: Reserve factor 0.8.
mc :: Your program hangs, and the lock stays on. A fire starts. What saves the people? :: The fire relay cuts the lock power by hardware :: The next update :: The camera :: The exit button read by the same program :: Never only software.
mc :: Why must the exit button work at every hour? :: The hours are for going in, not for going out :: It saves energy :: The button has a card :: It is cheaper :: Life safety.
mc :: The alarm "forced" appears each time a guard uses the key. What do you do? :: Add a switch in the key lock that tells the controller :: Turn off the alarm :: Take away the key :: Weld the door :: A legal release needs a signal.
""", fixes="""
The lock opens for a card at 20 h :: Use `hour >= from && hour < to`.
"forced" appears during a normal passage :: Decide at the moment when the door opens if the release was active, and keep this in `M.legal`.
"fire: still open" fails :: While `S.fire` is true, set the lock to false in every step.
"held" comes too early :: Count from the opening of the door (`M.since`), not from the card.
""", sol='''
function allowed(card, hour, day, DB) {
  const p = DB[card];
  return !!p && hour >= p.from && hour < p.to && p.days.includes(day);
}

function door(S, M) {
  if (M.until === undefined) { M.until = -1; M.since = null; M.legal = false; }

  if (S.card !== null && allowed(S.card, S.hour, S.day, S.DB)) M.until = S.t + 5;
  if (S.rex) M.until = S.t + 5;
  const free = S.fire || S.t < M.until;

  if (S.open && M.since === null) { M.since = S.t; M.legal = free; }
  if (S.open && S.fire) { M.legal = true; M.since = S.t; }
  if (!S.open) M.since = null;

  let alarm = null;
  if (S.open && !S.fire) {
    if (!M.legal) alarm = "forced";
    else if (S.t - M.since > 30) alarm = "held";
  }
  return { lock: !free, alarm };
}
''', more="Build it: ESP32, RC522 reader, relay, 12 V lock, diode and a button. Put a second relay for the fire signal directly into the lock wire.")

lab(5, "Loudspeakers for a hall", tool=P, tested=T,
goal="Place ceiling speakers, choose the tap and the amplifier, and check the sound on the whole floor.",
hand=r"""
A dining hall has 12 m × 9 m, a ceiling of 3 m, sitting people (1.2 m) and 75 dBA of noise. The speakers have 90 dB (1 W, 1 m) and 90° of coverage.
$ D&=2(3-1.2)\tan45^\circ
$ s&=0.7D
Compute D, s and the number of speakers.""",
steps="""
1. Do the calculation by hand.
2. Write `grid(L, W, h)`: positions `[x, y]` of the speakers with a spacing of at most 0.7·D, each in the middle of its box.
3. Write `level(p, list, P, h)`: the level in dB at the point p at ear height. For each speaker: r² = dx² + dy² + (h − 1.2)² and L = 90 + 10·log P − 20·log r. **Add the powers**, not the dB: 10·log(Σ 10^(L/10)).
4. Write `tap(L, W, h, need)`: the smallest tap of 1.5, 3, 6, 10 W, so that the quietest point has at least `need` dB. Test the floor every 0.5 m.
5. Write `amp(n, P)`: the smallest amplifier of 60, 120, 240, 360, 480 W with 25% reserve, or `null`.
6. Run the tests. How large is the difference between the loudest and the quietest point?
7. Draw the hall with line A and line B in turns.""",
code=dict(intro="This model leaves out the direction of the speakers and the echo. In a real room, the level near the walls is lower at high tones, and the echo makes it higher.", start='''
function grid(L, W, h) {
  const D = 2 * (h - 1.2) * Math.tan(Math.PI / 4), s = 0.7 * D;
  return [[L / 2, W / 2]];          // TODO
}

function level(p, list, P, h) {
  let sum = 0;
  for (const q of list) {
    // TODO
  }
  return 10 * Math.log10(sum);
}

function tap(L, W, h, need) {
  for (const P of [1.5, 3, 6, 10]) {
    // TODO: quietest point of the floor
  }
  return null;
}

function amp(n, P) {
  return 60;                        // TODO
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b));
const G = (L, W, h) => { const s = 1.4 * (h - 1.2), a = Math.ceil(L / s - 1e-9), b = Math.ceil(W / s - 1e-9), o = []; for (let i = 0; i < a; i++) for (let j = 0; j < b; j++) o.push([(i + .5) * L / a, (j + .5) * W / b]); return o; }, V = (p, l, P, h) => 10 * Math.log10(l.reduce((s, q) => s + 1e9 * P / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 + (h - 1.2) ** 2), 0)), mn = (L, W, h, P) => { const l = G(L, W, h); let m = 1e9; for (let x = 0; x <= L; x += .5) for (let y = 0; y <= W; y += .5) m = Math.min(m, V([x, y], l, P, h)); return m; };
for (const [n, L, W, h] of [["dining hall 12 × 9 m, 3 m high", 12, 9, 3], ["lobby 20 × 14 m, 5 m high", 20, 14, 5], ["small office 4 × 3 m", 4, 3, 2.7]]) { const g = grid(L, W, h), w = G(L, W, h), k = a => JSON.stringify(a.map(q => q.map(v => Math.round(v * 1e4) / 1e4)).sort((x, y) => x[0] - y[0] || x[1] - y[1])); test("speakers: " + n, Array.isArray(g) && k(g) === k(w), "you have " + (g && g.length) + ", expected " + w.length); }
t("one speaker, 1 W, directly below at 1 m", level([0, 0], [[0, 0]], 1, 2.2), 90, 1e-6); t("two equal speakers: +3 dB", level([0, 0], [[2, 0], [-2, 0]], 3, 3), V([0, 0], [[2, 0], [-2, 0]], 3, 3), 1e-6);
const tp = (L, W, h, d) => { for (const P of [1.5, 3, 6, 10]) if (mn(L, W, h, P) >= d) return P; return null; };
t("tap for the dining hall, 90 dB", tap(12, 9, 3, 90), tp(12, 9, 3, 90)); t("tap for the lobby, 88 dB", tap(20, 14, 5, 88), tp(20, 14, 5, 88)); t("105 dB is not possible", tap(12, 9, 3, 105), null);
t("amplifier for 20 speakers with 3 W", amp(20, 3), 120); t("amplifier for 48 speakers with 6 W", amp(48, 6), 360); t("amplifier for 60 speakers with 10 W", amp(60, 10), null);
const l = grid(12, 9, 3), X = []; for (let x = 0; x <= 12; x += .5) X.push(x); plot({ x: X, y: X.map(x => level([x, 4.5], l, 3, 3)), xl: "m along the middle of the hall; line: level in dB with 3 W" });
'''),
checks=r"""
num :: Diameter D of one circle :: 3.6 :: 1 :: m :: 2 · 1.8 · 1. :: tan 45° = 1.
num :: Spacing s :: 2.52 :: 1 :: m :: 0.7 · 3.6. :: For good speech.
num :: Speakers for the dining hall :: 20 :: 0.5 ::  :: ⌈12/2.52⌉ · ⌈9/2.52⌉ = 5 · 4. :: Round both up.
mc :: The noise is 75 dBA. Which level do you want for speech? :: 85 to 90 dB :: 75 dB :: 60 dB :: 120 dB :: 10 to 15 dB more.
mc :: You take one strong speaker in the middle in place of 20 small ones. What happens? :: Too loud below it and too quiet at the walls :: The same everywhere :: Better speech :: Less echo :: The level falls with the distance.
""", fixes="""
The sum of two speakers is far too high :: Do not add dB. Add 10^(L/10), and take the logarithm at the end.
"directly below" gives infinity :: The height difference h − 1.2 belongs into r.
The tap is one step too small :: Test the corners too: x from 0 to L and y from 0 to W.
""", sol='''
function grid(L, W, h) {
  const D = 2 * (h - 1.2) * Math.tan(Math.PI / 4), s = 0.7 * D;
  const nx = Math.ceil(L / s - 1e-9), ny = Math.ceil(W / s - 1e-9);
  const out = [];
  for (let i = 0; i < nx; i++)
    for (let j = 0; j < ny; j++)
      out.push([(i + 0.5) * L / nx, (j + 0.5) * W / ny]);
  return out;
}

function level(p, list, P, h) {
  let sum = 0;
  for (const q of list) {
    const r = Math.hypot(q[0] - p[0], q[1] - p[1], h - 1.2);
    const l = 90 + 10 * Math.log10(P) - 20 * Math.log10(r);
    sum += 10 ** (l / 10);
  }
  return 10 * Math.log10(sum);
}

function tap(L, W, h, need) {
  const list = grid(L, W, h);
  for (const P of [1.5, 3, 6, 10]) {
    let low = Infinity;
    for (let x = 0; x <= L; x += 0.5)
      for (let y = 0; y <= W; y += 0.5)
        low = Math.min(low, level([x, y], list, P, h));
    if (low >= need) return P;
  }
  return null;
}

function amp(n, P) {
  for (const A of [60, 120, 240, 360, 480]) if (A >= 1.25 * n * P) return A;
  return null;
}
''', more="Measure a real room with a sound level app: play pink noise, and write the level into a plan every 2 m.")

lab(6, "Cable a floor", tool=P, tested=T,
goal="Find the best place for the rack, compute every run, and cut the boxes so that little cable is wasted.",
hand=r"""
A floor has 48 sockets. The shortest run is 10 m, the longest 58 m, and the slack is 4 m.
$ \bar L=\frac{10+58}{2}(1.1)+4
Compute the mean length, the runs for each box of 305 m, and the boxes.""",
steps="""
1. Do the calculation by hand.
2. Write `run(rack, s)`: the length from the rack to a socket. The cable goes along the walls: |dx| + |dy|, times 1.1, plus 7 m (up at the rack, down at the socket, slack).
3. Write `rack(places, sockets)`: the index of the place with the smallest total length, if **all** its runs are at most 90 m. Return −1 if no place works.
4. Write `boxes(runs)`: the number of boxes. Take the longest run first, and put it into the first box with enough cable left (305 m). This is called *first fit decreasing*.
5. Write `conduit(n)`: the smallest inner diameter of 21, 27, 35, 41, 53 mm for n cables of 6 mm with a fill of at most 40%, or `null`.
6. Run the tests. How many boxes does your method save against the rule with the mean?
7. Make a label list for 48 sockets: floor, panel, port.""",
code=dict(intro="Places and sockets are `[x, y]` in meters.", start='''
function run(rack, s) {
  return Math.hypot(rack[0] - s[0], rack[1] - s[1]);   // TODO
}

function rack(places, sockets) {
  let best = -1, low = Infinity;
  // TODO
  return best;
}

function boxes(runs) {
  const left = [];                  // cable left in each box
  // TODO: longest first
  return Math.ceil(runs.reduce((a, b) => a + b, 0) / 305);
}

function conduit(n) {
  return 21;                        // TODO
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b)), Rn = (r, s) => (Math.abs(r[0] - s[0]) + Math.abs(r[1] - s[1])) * 1.1 + 7;
t("a run over the corner", run([0, 0], [30, 12]), 53.2, 1e-9); t("a run back", run([40, 10], [15, 2]), 43.3, 1e-9);
const S = []; for (let x = 3; x <= 57; x += 6) for (const y of [1, 9, 11, 19]) S.push([x, y]); const Q = [[0, 0], [58, 10], [30, 10], [30, 0]], sum = r => S.reduce((a, s) => a + Rn(r, s), 0), W = Q.map((r, i) => [i, sum(r), Math.max(...S.map(s => Rn(r, s)))]).filter(a => a[2] <= 90).sort((a, b) => a[1] - b[1])[0][0];
t("best place for the rack", rack(Q, S), W); t("a long building: only one place keeps 90 m", rack([[0, 0], [75, 0], [60, 0]], [[0, 0], [150, 0], [62, 0]]), 1); t("no place keeps 90 m", rack([[0, 0], [150, 0]], [[0, 0], [150, 0]]), -1);
const F = l => { const o = []; for (const r of l.slice().sort((a, b) => b - a)) { const i = o.findIndex(v => v >= r - 1e-9); i < 0 ? o.push(305 - r) : o[i] -= r; } return o.length; };
t("boxes: six runs of 60 m", boxes([60, 60, 60, 60, 60, 60]), 2); t("boxes: different runs", boxes([80, 75, 70, 65, 60, 55, 50, 45, 40, 35, 30, 5]), F([80, 75, 70, 65, 60, 55, 50, 45, 40, 35, 30, 5])); const L = S.map(s => Rn(Q[W], s)); t("boxes for the whole floor (40 sockets)", boxes(L.slice()), F(L));
t("conduit for 4 cables", conduit(4), 21); t("conduit for 12 cables", conduit(12), 35); t("conduit for 25 cables", conduit(25), 53); t("60 cables need a tray", conduit(60), null);
const m = (Math.min(...L) + Math.max(...L)) / 2; plot({ x: L.map((_, i) => i + 1), y: L.slice().sort((a, b) => a - b), xl: "socket; line: length of the run in m, sorted" });
'''),
checks=r"""
num :: Mean length of the hand example :: 41.4 :: 1 :: m :: 34 · 1.1 + 4. :: Slack at the end.
num :: Runs from one box :: 7 :: 0.5 ::  :: ⌊305/41.4⌋. :: 7.37, rounded down.
num :: Boxes for 48 sockets :: 7 :: 0.5 ::  :: ⌈48/7⌉. :: 6.86, rounded up.
num :: Boxes for the floor in the test (40 sockets) :: 4 :: 0.5 ::  :: First fit decreasing. :: Read the message of the test.
mc :: The rack in the middle of the floor is in a toilet room. What do you do? :: Take the next best dry room and check the 90 m again :: Put it into the toilet :: Put it on the roof :: Use longer copper :: Water and access.
""", fixes="""
A run is too short :: Use |dx| + |dy|, not the straight line. Cables do not go through rooms.
`boxes` gives 10 where 11 is right :: Do not divide the sum by 305. A run must come from **one** box.
`conduit(12)` gives 27 :: Fill = n·6²/D². For 27 mm this is 59%.
""", sol='''
function run(rack, s) {
  return (Math.abs(rack[0] - s[0]) + Math.abs(rack[1] - s[1])) * 1.1 + 7;
}

function rack(places, sockets) {
  let best = -1, low = Infinity;
  places.forEach((p, i) => {
    const runs = sockets.map(s => run(p, s));
    const sum = runs.reduce((a, b) => a + b, 0);
    if (Math.max(...runs) <= 90 && sum < low) { low = sum; best = i; }
  });
  return best;
}

function boxes(runs) {
  const left = [];
  for (const r of runs.slice().sort((a, b) => b - a)) {
    const i = left.findIndex(v => v >= r - 1e-9);
    if (i < 0) left.push(305 - r); else left[i] -= r;
  }
  return left.length;
}

function conduit(n) {
  for (const D of [21, 27, 35, 41, 53]) if (n * 36 / (D * D) <= 0.4) return D;
  return null;
}
''', more="Do it for one floor of your school with a measuring tape. Then crimp two cables, and test them with a cable tester.")

lab(7, "An air conditioner that thinks", tool=P, tested=T,
goal="Write the control of a classroom: schedule, presence, hysteresis, fresh air and fire. A simulated day shows the comfort and the energy.",
hand=r"""
The machine takes 2 kW. It runs without control from 6 to 22 h, about 60% of the time. With your control it runs from 7:30 to 17 h, about 50% of the time. One kWh costs ₱12.
Compute the energy of both days and the savings in a year with 220 days.""",
steps="""
1. Do the calculation by hand.
2. Write `hvac(S, M)`. It runs once a minute. Inputs: `S.h` (hour, 7.5 = 7:30), `S.T` (room), `S.people` (0 or 1), `S.co2` (ppm), `S.fire`, `S.wd` (working day). `M` is your memory.
3. Outputs: `{ cool, fan, damper }`. `cool`: true or false. `fan`: true or false. `damper`: 0 to 1 (outside air).
4. Set point 25 °C with ±0.5 K of hysteresis on working days from 7:30 to 17 h. Before 8 h, cool also without people (pre-cooling).
5. From 8 h: if nobody was there for 20 minutes, use 28 °C.
6. Outside these hours: off.
7. Damper: 0.1 with the fan on, and 1 when CO₂ is above 1000 ppm. Close it to 0.1 again only below 800 ppm.
8. Fire: everything off, damper 0, at once.
9. Run the tests, and look at the temperature of the day.""",
code=dict(intro="The page simulates the room: heat from outside, from 30 people and from the fresh air. The machine must rest at least 5 minutes between two starts, so the hysteresis is important.", start='''
function hvac(S, M) {
  if (M.cool === undefined) { M.cool = false; M.empty = 0; M.air = false; }

  // TODO: fire

  const active = S.wd && S.h >= 7.5 && S.h < 17;
  let set = 25;
  // TODO: 28 when nobody is there for 20 minutes

  if (!active) M.cool = false;
  else M.cool = S.T > set;             // TODO: hysteresis

  return { cool: M.cool, fan: active, damper: 0.1 };   // TODO: CO2
}
''', test=r'''
const sim = (o = {}) => { const M = {}; let T = 30, C = 450, E = 0, starts = 0, on = false, last = -99, short = 0; const R = []; for (let m = 0; m < 1440; m++) { const h = m / 60, ppl = o.people ? o.people(h) : (h >= 8 && h < 12) || (h >= 13 && h < 16) ? 1 : 0, fire = !!(o.fire && h >= o.fire), out = 28 + 5 * Math.sin((h - 9) / 24 * 2 * Math.PI);
  const u = hvac({ h, T: Math.round(T * 100) / 100, people: ppl, co2: Math.round(C), fire, wd: o.wd !== false }, M), c = !!u.cool && !!u.fan, d = u.fan ? Math.min(1, Math.max(0, +u.damper || 0)) : 0; if (c && !on) { starts++; if (m - last < 5) short++; last = m; } on = c; E += (c ? 2 : 0) / 60 + (u.fan ? .15 : 0) / 60;
  T += ((out - T) * (.25 + .15 * d) + ppl * 2.4 - (c ? 7 : 0)) / 0.55 / 60 * .6; C += (ppl * 180 - (C - 420) * (.012 + .77 * d)) / 10; R.push({ h, T, C, c, u, ppl }); } return { E, starts, short, R }; };
const a = sim(), at = (r, h) => r.R[Math.round(h * 60)], w = a.R.filter(x => x.ppl && x.h > 8.25), hot = w.filter(x => x.T > 26 || x.T < 24).length / w.length;
test("night: everything is off", !at(a, 3).u.cool && !at(a, 3).u.fan && !at(a, 20).u.cool && !at(a, 20).u.fan, "at 3 h: " + show(at(a, 3).u)); test("pre-cooling: below 26 °C at 8:15", at(a, 8.25).T < 26, "you have " + show(at(a, 8.25).T) + " °C"); test("24 to 26 °C while people are there", hot < .03, (hot * 100).toFixed(1) + "% of the time outside");
test("no start within 5 minutes of the last one", a.short === 0 && a.starts > 2, a.starts + " starts, " + a.short + " too early"); const cm = Math.max(...a.R.map(x => x.C)); test("CO₂ below 1200 ppm", cm < 1200, "highest value " + Math.round(cm) + " ppm"); test("the damper is not open all day", a.R.filter(x => x.u.fan && x.u.damper > .5).length < 400, a.R.filter(x => x.u.fan && x.u.damper > .5).length + " minutes open");
const e = sim({ people: h => (h >= 8 && h < 10) ? 1 : 0 }); test("empty from 10 h: it saves energy", e.E < a.E * .65 && at(e, 12).T > 26.5, show(e.E) + " kWh against " + show(a.E) + " kWh"); test("20 minutes of waiting before the change", at(e, 10.2).T < 26, "at 10:12 you have " + show(at(e, 10.2).T) + " °C");
const s = sim({ wd: false }); test("Sunday: no energy", s.E < .01, show(s.E) + " kWh"); const f = sim({ fire: 10 }), u = at(f, 10).u; test("fire: off in the same minute", !u.cool && !u.fan && u.damper === 0 && !at(f, 14).u.cool, "you got " + show(u)); test("one day below 11 kWh", a.E < 11 && a.E > 3, show(a.E) + " kWh");
const X = a.R.filter((_, i) => i % 15 === 0 && i >= 360 && i <= 1140); plot({ x: X.map(r => r.h), y: X.map(r => r.T), xl: "hour of the day; line: room temperature in °C" });
'''),
checks=r"""
num :: Energy of a day without control :: 19.2 :: 1 :: kWh :: 2 · 16 · 0.6. :: 6 to 22 h.
num :: Energy of a day with control :: 9.5 :: 1 :: kWh :: 2 · 9.5 · 0.5. :: 7:30 to 17 h.
num :: Savings in a year :: 25600 :: 1 :: ₱ :: 9.7 · 220 · 12. :: One room.
mc :: Without hysteresis, what does the page show? :: Many starts within 5 minutes :: More comfort :: Less CO₂ :: No fan :: The compressor suffers.
mc :: Why not open the damper fully all day? :: Hot and humid outside air must be cooled :: It is too loud :: CO₂ would be zero :: The law forbids it :: Energy.
""", fixes="""
Many early starts :: On above set + 0.5, off below set − 0.5, and in between keep `M.cool`.
"empty from 10 h" fails :: Count the minutes without people in `M.empty`, and set it to 0 when somebody is there.
Too warm at 8:15 :: The rule for the empty room starts at 8 h. Before that, use 25 °C.
The damper opens and closes all the time :: Keep the state in `M.air`: open above 1000, closed below 800.
""", sol='''
function hvac(S, M) {
  if (M.cool === undefined) { M.cool = false; M.empty = 0; M.air = false; }

  if (S.fire) {
    M.cool = false;
    return { cool: false, fan: false, damper: 0 };
  }

  const active = S.wd && S.h >= 7.5 && S.h < 17;
  if (S.people || S.h < 8) M.empty = 0; else M.empty++;
  const set = M.empty > 20 ? 28 : 25;

  if (!active) M.cool = false;
  else if (S.T > set + 0.5) M.cool = true;
  else if (S.T < set - 0.5) M.cool = false;

  if (S.co2 > 1000) M.air = true;
  if (S.co2 < 800) M.air = false;

  return { cool: M.cool, fan: active, damper: active ? (M.air ? 1 : 0.1) : 0 };
}
''', more="Build it with an ESP32: temperature sensor, PIR, CO₂ sensor and a relay. Send the values with MQTT to a small dashboard.")

lab(8, "From the plan to the price", tool="In the page, spreadsheet", tested="Tested in the page, spreadsheet tested in LibreOffice", time="60 min", files={"boq.csv": pathlib.Path(__file__).with_name("ancil_boq.csv").read_text()},
goal="Make a bill of quantities: material, waste, labor, overhead, profit and VAT. First in code, then in a spreadsheet that you can use for your own offers.",
hand=r"""
The direct cost of a job is ₱320,000. OCM is 12%, profit 10% and VAT 12%.
$ P&=320\,000(1.12)(1.10)
$ P_{VAT}&=1.12\,P
Compute both prices. Then compute the labor time of 30 sockets (1.5 h) and 8 cameras (3 h) for 3 workers.""",
steps="""
1. Do the calculation by hand.
2. Write `count(plan)`: the plan is a list of rooms, and each room has a list of symbols, for example `["S", "S", "D"]`. Return an object with the number of each symbol: `{ S: 5, D: 12 }`.
3. Write `material(items)`: an item is `{ q, price, waste }`, waste 0.1 = 10%.
4. Write `price(material, hours, rate, other)`: direct cost = material + hours·rate + other. Then OCM 12%, profit 10%, VAT 12%. Round to whole pesos.
5. Write `lcc(offers, years)`: an offer is `{ name, price, yearly }`. Return the name of the cheapest one for this time.
6. Run the tests.
7. Download `boq.csv`, and open it in Excel, Google Sheets or LibreOffice. The total must be ₱744,037. In LibreOffice, tick "Evaluate formulas" when you open the file.
8. Change the prices to real ones from two suppliers. Write the date and the source beside each price.""",
code=dict(intro="`out[s] = (out[s] || 0) + 1` counts a symbol in an object.", start='''
function count(plan) {
  const out = {};
  for (const room of plan) {
    // TODO
  }
  return out;
}

function material(items) {
  return items.reduce((a, i) => a + i.q * i.price, 0);   // TODO: waste
}

function price(material, hours, rate, other) {
  const dc = material + hours * rate + other;
  return Math.round(dc * 1.34);     // TODO: this is wrong. Why?
}

function lcc(offers, years) {
  return offers[0].name;            // TODO
}
''', test=r'''
const t = (n, a, b) => test(n, typeof b === "number" ? near(a, b, 1e-9) : JSON.stringify(a) === JSON.stringify(b), "you got " + show(a) + ", expected " + show(b)), so = o => Object.fromEntries(Object.entries(o || {}).sort());
t("count the symbols of three rooms", so(count([["S", "D", "D"], ["S", "S", "C"], ["D", "H"]])), { C: 1, D: 3, H: 1, S: 3 }); t("count an empty plan", count([]), {});
t("material with waste", material([{ q: 40, price: 1850, waste: 0 }, { q: 900, price: 28, waste: .1 }]), 101720); t("price of the spreadsheet example", price(460220, 300, 180, 25000), 744037); t("price of a small job", price(50000, 40, 150, 3000), Math.round(59000 * 1.12 * 1.1 * 1.12));
const O = [{ name: "A", price: 900, yearly: 60 }, { name: "B", price: 600, yearly: 130 }, { name: "C", price: 750, yearly: 85 }]; for (const [y, w] of [[1, "B"], [4, "C"], [10, "A"]]) t("cheapest offer, years of use: " + y, lcc(O.slice(), y), w);
'''),
checks=r"""
num :: Price before VAT :: 394240 :: 0.2 :: ₱ :: 320,000 · 1.232. :: Multiply both.
num :: Price with VAT :: 441549 :: 0.2 :: ₱ :: 394,240 · 1.12. :: Not 34% more, but 38%.
num :: Days for the sockets and cameras with 3 workers :: 2.88 :: 2 :: days :: 69 h/24 h. :: 45 + 24 = 69 h.
num :: Spreadsheet: the cable now costs ₱9,000 for a box. New total? :: 763907 :: 0.3 :: ₱ :: 12 · 1200 = 14,400 more material, times 1.38. :: Change cell D7.
mc :: You forgot the permit fee of ₱15,000. What does it cost you? :: It comes out of your profit :: Nothing :: The owner pays always :: The VAT falls :: Check the list twice.
""", fixes="""
The price is too low by some percent :: Multiply (1.12 · 1.10 · 1.12 = 1.38). Do not add 34%.
`count` gives NaN :: Start with `(out[s] || 0)`.
The spreadsheet shows text like =B2*D2 :: Your program did not calculate the formulas. Look at the import options, or copy the text into a new sheet.
""", sol='''
function count(plan) {
  const out = {};
  for (const room of plan) for (const s of room) out[s] = (out[s] || 0) + 1;
  return out;
}

function material(items) {
  return items.reduce((a, i) => a + i.q * i.price * (1 + i.waste), 0);
}

function price(material, hours, rate, other) {
  const dc = material + hours * rate + other;
  return Math.round(dc * 1.12 * 1.10 * 1.12);
}

function lcc(offers, years) {
  const cost = o => o.price + years * o.yearly;
  return offers.reduce((a, b) => cost(b) < cost(a) ? b : a).name;
}
''', more="Add a second sheet with the labor of each day, and a third one with the payments: 20% down, progress bills and 10% retention.")

lab(9, "Final project: the systems of one building", tool=P, time="8 to 12 hours", tested=T, project=True, m=8, links=DW,
goal=r"""
Design the ancillary systems of one floor: fire detection, sound, cabling and cameras. Your program places the devices, and the page checks the rules. Then you draw the plan and make the documents of a real design.
| Requirement | Value
| Smoke detectors | all rooms except kitchens, spacing 9.1 m, every point within 6.4 m
| Heat detectors | kitchens, spacing 6 m, every point within 4.2 m
| Speakers | all rooms, one for each box of at most 5 m × 5 m
| Data sockets | offices and labs: 2 for each 8 m² (round the places up)
| Cameras | one at each entrance door
| Rack | the allowed place with the shortest total cable, each run at most 90 m
| Cable | runs as in Lab 6, boxes with first fit decreasing""",
hand=r"""
Take the office of 12 m × 7 m.
Compute by hand: the smoke detectors, the speakers, the work places (8 m² each) and the sockets.""",
steps="""
1. Do the office by hand.
2. Write `boxesOf(room, S)`: divide a room `{ x, y, w, h }` into equal boxes of at most S × S, and return their middle points in **building** coordinates.
3. Write `devices(b)`: a list of `{ type, room, x, y }`. Types: `"smoke"`, `"heat"`, `"speaker"`, `"socket"`, `"camera"`. The building has `b.rooms` with `{ name, use, x, y, w, h }` and `b.doors` with `[x, y]`.
4. Uses: `"class"`, `"office"`, `"lab"`, `"kitchen"`, `"corridor"`. Put the sockets of a room along its walls or simply in its middle: the position must be inside the room.
5. Write `design(b)`: returns `{ devices, rack, boxes }`. `rack` is the index in `b.racks`. Sockets **and** cameras get a data cable.
6. Run the tests with three buildings.
7. Draw the plan of a real floor (your school, 6 rooms or more) in LibreCAD or draw.io with symbols, legend, scale bar and title block. Use your program for the numbers.
8. Draw the riser diagram and one door detail.
9. Make the schedules, the bill of quantities (Lab 8), the battery calculations (Labs 1 and 2) and the storage (Lab 3).
10. Write one page of specification and one page with the test plan. Write what is not included.
11. Give the set to a classmate as "owner". He must find three questions. Answer them in revision B.""",
code=dict(intro="Copy `run`, `rack` and `boxes` from Lab 6. The room corner is `(x, y)`, its size is `w` × `h`.", start='''
function boxesOf(r, S) {
  return [[r.w / 2, r.h / 2]];            // TODO: boxes, and add r.x, r.y
}

// TODO: run(), rack(), boxes() from Lab 6

function devices(b) {
  const out = [];
  for (const r of b.rooms) {
    // TODO: smoke or heat, speakers, sockets
  }
  // TODO: cameras
  return out;
}

function design(b) {
  const d = devices(b);
  return { devices: d, rack: 0, boxes: 1 };   // TODO
}
''', test=r'''
const R = (name, use, x, y, w, h) => ({ name, use, x, y, w, h }), B = { "School floor": { rooms: [R("101", "class", 0, 11, 9, 7), R("102", "class", 9, 11, 9, 7), R("Lab", "lab", 18, 11, 18, 7), R("Corridor", "corridor", 0, 8, 36, 3), R("Office", "office", 0, 0, 12, 8), R("Kitchen", "kitchen", 12, 0, 8, 8), R("Canteen", "class", 20, 0, 16, 8)], doors: [[0, 9.5], [36, 9.5]], racks: [[0, 0], [18, 8], [36, 18]] }, "Small clinic": { rooms: [R("Reception", "office", 0, 0, 7, 6), R("Room", "office", 7, 0, 5, 6), R("Pantry", "kitchen", 12, 0, 3, 6)], doors: [[3, 0]], racks: [[14, 1], [1, 5]] }, "Long building": { rooms: [R("Office A", "office", 0, 0, 40, 12), R("Office B", "office", 40, 0, 40, 12), R("Office C", "office", 80, 0, 40, 12)], doors: [[0, 6], [120, 6]], racks: [[0, 0], [60, 6], [119, 11]] } };
const Rn = (r, s) => (Math.abs(r[0] - s.x) + Math.abs(r[1] - s.y)) * 1.1 + 7, F = l => { const o = []; for (const r of l.slice().sort((a, b) => b - a)) { const i = o.findIndex(v => v >= r - 1e-9); i < 0 ? o.push(305 - r) : o[i] -= r; } return o.length; };
for (const [n, b] of Object.entries(B)) { const g = design(JSON.parse(JSON.stringify(b))); if (!g || !Array.isArray(g.devices) || !g.devices.length) { test(n + ": a complete design", false, "you got no devices"); continue; } const D = g.devices, inn = (r, d) => d.x >= r.x - 1e-9 && d.x <= r.x + r.w + 1e-9 && d.y >= r.y - 1e-9 && d.y <= r.y + r.h + 1e-9, of = (r, t) => D.filter(d => d.type === t && d.room === r.name), e = { fire: [], sound: [], data: [] };
  for (const r of b.rooms) { const k = r.use === "kitchen", t = k ? "heat" : "smoke", S = k ? 6 : 9.1, l = of(r, t), c = Math.ceil(r.w / S - 1e-9) * Math.ceil(r.h / S - 1e-9); let bad = 0; for (let x = 0; x <= r.w; x += .5) for (let y = 0; y <= r.h; y += .5) if (!l.some(d => Math.hypot(d.x - r.x - x, d.y - r.y - y) <= .7 * S + 1e-9)) bad++; if (bad) e.fire.push(r.name + ": " + bad + " points without a " + t + " detector"); if (l.length > c) e.fire.push(r.name + ": " + l.length + " detectors, " + c + " are enough"); if (of(r, k ? "smoke" : "heat").length) e.fire.push(r.name + ": wrong kind of detector"); if (!l.every(d => inn(r, d))) e.fire.push(r.name + ": a detector is outside the room");
    const s = of(r, "speaker"), m = Math.ceil(r.w / 5 - 1e-9) * Math.ceil(r.h / 5 - 1e-9); if (s.length !== m || !s.every(d => inn(r, d))) e.sound.push(r.name + ": " + s.length + " speakers inside, expected " + m); const q = of(r, "socket"), z = r.use === "office" || r.use === "lab" ? 2 * Math.ceil(r.w * r.h / 8 - 1e-9) : 0; if (q.length !== z || !q.every(d => inn(r, d))) e.data.push(r.name + ": " + q.length + " sockets, expected " + z); }
  const cam = D.filter(d => d.type === "camera"); if (cam.length !== b.doors.length || !b.doors.every(p => cam.some(d => Math.hypot(d.x - p[0], d.y - p[1]) < 1.01))) e.data.push(cam.length + " cameras at " + b.doors.length + " doors");
  test(n + ": fire detection", !e.fire.length, e.fire[0] || D.filter(d => d.type === "smoke").length + " smoke, " + D.filter(d => d.type === "heat").length + " heat"); test(n + ": speakers", !e.sound.length, e.sound[0] || D.filter(d => d.type === "speaker").length + " speakers"); test(n + ": sockets and cameras", !e.data.length, e.data[0] || D.filter(d => d.type === "socket").length + " sockets, " + cam.length + " cameras");
  const C = D.filter(d => d.type === "socket" || d.type === "camera"), W = b.racks.map((r, i) => [i, C.reduce((a, s) => a + Rn(r, s), 0), Math.max(...C.map(s => Rn(r, s)))]).filter(a => a[2] <= 90).sort((x, y) => x[1] - y[1])[0], ok = W && g.rack === W[0], bx = ok ? F(C.map(s => Rn(b.racks[g.rack], s))) : null; test(n + ": rack and boxes", !!ok && !e.data.length && g.boxes === bx, "rack " + show(g.rack) + ", " + show(g.boxes) + " boxes" + (ok ? ", expected " + bx + " boxes" : ", expected rack " + (W && W[0]))); }
'''),
checks=r"""
num :: Smoke detectors in the office of 12 m × 7 m :: 2 :: 0.5 ::  :: ⌈12/9.1⌉ · ⌈7/9.1⌉. :: 2 · 1.
num :: Speakers in this office :: 6 :: 0.5 ::  :: ⌈12/5⌉ · ⌈7/5⌉. :: 3 · 2.
num :: Data sockets in this office :: 22 :: 0.5 ::  :: 84/8 = 10.5, so 11 places. :: Two for each place.
num :: Boxes of cable for the school floor in the test :: 5 :: 25 ::  :: Depends a little on where you put the sockets. :: Read the message of the test.
mc :: The owner wants a smoke detector in the kitchen "to be safer". What do you say? :: It gives false alarms, and then people ignore the system :: Yes, take two :: Only at night :: It is cheaper :: Heat detector there, smoke detector outside the door.
mc :: Who may sign your plan for a real building? :: A professional electronics engineer (PECE) :: You, as a student :: The owner :: The seller :: RA 9292.
""", fixes="""
"points without a smoke detector" in one room :: Add the corner of the room: x = r.x + (i + 0.5)·r.w/nx.
"a detector is outside" :: The size is `w` × `h`, and `h` belongs to y.
The number of sockets is wrong :: Round the places up first, then multiply by 2.
The rack is wrong for the long building :: Runs above 90 m are not allowed. The cameras are runs too.
""", sol='''
function boxesOf(r, S) {
  const nx = Math.ceil(r.w / S - 1e-9), ny = Math.ceil(r.h / S - 1e-9);
  const out = [];
  for (let i = 0; i < nx; i++)
    for (let j = 0; j < ny; j++)
      out.push([r.x + (i + 0.5) * r.w / nx, r.y + (j + 0.5) * r.h / ny]);
  return out;
}

const run = (p, s) => (Math.abs(p[0] - s.x) + Math.abs(p[1] - s.y)) * 1.1 + 7;

function boxes(runs) {
  const left = [];
  for (const r of runs.slice().sort((a, b) => b - a)) {
    const i = left.findIndex(v => v >= r - 1e-9);
    if (i < 0) left.push(305 - r); else left[i] -= r;
  }
  return left.length;
}

function devices(b) {
  const out = [];
  const add = (type, room, x, y) => out.push({ type, room, x, y });
  for (const r of b.rooms) {
    const kitchen = r.use === "kitchen";
    for (const [x, y] of boxesOf(r, kitchen ? 6 : 9.1)) add(kitchen ? "heat" : "smoke", r.name, x, y);
    for (const [x, y] of boxesOf(r, 5)) add("speaker", r.name, x, y);
    if (r.use === "office" || r.use === "lab") {
      const n = 2 * Math.ceil(r.w * r.h / 8);
      for (let k = 0; k < n; k++)       // along the two long walls
        add("socket", r.name, r.x + (Math.floor(k / 2) + 0.5) * r.w / (n / 2), k % 2 ? r.y : r.y + r.h);
    }
  }
  b.doors.forEach((p, i) => add("camera", "door " + (i + 1), p[0], p[1]));
  return out;
}

function design(b) {
  const d = devices(b);
  const data = d.filter(x => x.type === "socket" || x.type === "camera");
  let rack = -1, low = Infinity;
  b.racks.forEach((p, i) => {
    const runs = data.map(s => run(p, s));
    const sum = runs.reduce((a, c) => a + c, 0);
    if (Math.max(...runs) <= 90 && sum < low) { low = sum; rack = i; }
  });
  return { devices: d, rack, boxes: rack < 0 ? 0 : boxes(data.map(s => run(b.racks[rack], s))) };
}
''', more="Do all floors of a real building, and add access control and automation. Show the set to a practicing electronics engineer, and ask for one hour of comments.")
if __name__ == "__main__": write("ancil", SETUP)

"""Labs of ECEN 453. Everything runs in the page (assets/labs.js). Numbers were computed with the solutions below."""
from labkit import *
P = "In the page"; T = "Tested in the page"
SETUP = r"""
**You need only this page.** You write short JavaScript functions, and the page moves a simulated robot with them. The formulas are the same in Python, C++ and on a real controller.

**Angles:** every lab says if it wants degrees or radians. `Math.cos` and `Math.atan2` work with radians. Two helpers are often given: `rad(d)` and `deg(r)`.

**If you want to go on:** ROS 2 with Gazebo is free and runs on Ubuntu. I did not test the labs there.
"""
R2 = [("ROS 2 documentation", "https://docs.ros.org/")]
lab(1, "Choose a robot for a job", tool=P, tested=T,
goal="Compute the load, the wrist torque and the grip force of a pick-and-place job, then let your program find the cheapest robot that can do it.",
hand=r"""
A 3 kg part is held by a 1.6 kg gripper. The common center is 0.12 m from the flange. The arm accelerates with 10 m/s²:
$ \tau=(3+1.6)(9.81+10)(0.12)
Also compute the force of each finger: μ = 0.3, safety factor 2, two contact faces.""",
steps="""
1. Compute the wrist torque and the finger force by hand.
2. Write `wrist(mPart, mGrip, a, r)`: the torque in N·m, with the acceleration.
3. Write `grip(mPart, a, mu, s)`: the force of one finger.
4. Write `choose(robots, job)`: the name of the cheapest robot that has enough payload, reach and wrist torque. Return `null` if there is none.
5. Use 10% reserve for the reach: the robot must reach `1.1 * job.reach`.
6. Run the tests. Which robot is chosen, and which number excluded the cheaper ones?""",
code=dict(intro="A robot is an object: `{ name, payload, reach, torque, price }`. A job is `{ mPart, mGrip, a, r, reach }`.", start='''
function wrist(mPart, mGrip, a, r) {
  return mPart * 9.81 * r;        // TODO: gripper and acceleration
}

function grip(mPart, a, mu, s) {
  return 0;                       // TODO
}

function choose(robots, job) {
  // TODO: test payload, reach, torque; then the lowest price
  return robots[0].name;
}
''', test=r'''
const R = [{ name: "A5", payload: 5, reach: 0.9, torque: 8, price: 900 }, { name: "B7", payload: 7, reach: 0.7, torque: 16, price: 1100 }, { name: "C7", payload: 7, reach: 1.1, torque: 10, price: 1200 }, { name: "D10", payload: 10, reach: 1.3, torque: 22, price: 1700 }, { name: "E12", payload: 12, reach: 1.4, torque: 30, price: 1600 }];
test("wrist torque of the hand example", near(wrist(3, 1.6, 10, .12), 10.93512, 1e-4), "you got " + show(wrist(3, 1.6, 10, .12)));
test("wrist torque without acceleration", near(wrist(2, 1, 0, .2), 5.886, 1e-4), "you got " + show(wrist(2, 1, 0, .2)));
test("finger force of the hand example", near(grip(3, 10, .3, 2), 198.1, 1e-3), "you got " + show(grip(3, 10, .3, 2)));
const J = (o, w, d) => { const g = choose(R.slice(), { mPart: 1, mGrip: 1, a: 5, r: .1, reach: .6, ...o }); test(d, g === w, "you chose " + show(g) + ", expected " + show(w)); };
J({}, "A5", "a light job: the cheapest robot is enough"); J({ mPart: 3, mGrip: 1.6, a: 10, r: .12, reach: .85 }, "E12", "3 kg part, 0.85 m, 10 m/s²: the torque decides"); J({ mPart: 4.5, mGrip: 1.5, a: 2, r: .1, reach: .95 }, "C7", "4.5 kg part, 0.95 m: payload and reach decide"); J({ reach: .85 }, "C7", "0.85 m needs 0.935 m of reach"); J({ mPart: 15 }, null, "a 15 kg part: no robot can do it");
'''),
checks=r"""
num :: Wrist torque of the hand example :: 10.9 :: 1 :: N·m :: 4.6 · 19.81 · 0.12. :: Part and gripper.
num :: Force of each finger :: 198 :: 1 :: N :: 3 · 19.81 · 2/(0.3 · 2). :: The gripper mass does not count here.
mc :: Robot C7 has enough payload (7 kg) and reach for the 3 kg part. Why is it not chosen? :: Its wrist torque of 10 N·m is too small :: It is too slow :: It is too cheap :: Its gripper is too long :: 10.9 > 10.
mc :: You cannot change the robot. What makes the wrist torque smaller? :: A shorter and lighter gripper :: A larger finger force :: A longer cable :: A smaller reach :: Mass times distance.
""", fixes="""
The torque is too small :: Use `(9.81 + a)` and both masses.
`choose` returns D10 and not E12 :: E12 is cheaper, although it is stronger. Compare the prices, not the order.
No robot gives an error :: Return `null` when the list is empty.
""", sol='''
function wrist(mPart, mGrip, a, r) {
  return (mPart + mGrip) * (9.81 + a) * r;
}

function grip(mPart, a, mu, s) {
  return mPart * (9.81 + a) * s / (mu * 2);
}

function choose(robots, job) {
  const t = wrist(job.mPart, job.mGrip, job.a, job.r);
  const ok = robots.filter(b =>
    b.payload >= job.mPart + job.mGrip &&
    b.reach >= 1.1 * job.reach &&
    b.torque >= t);
  if (ok.length === 0) return null;
  ok.sort((a, b) => a.price - b.price);
  return ok[0].name;
}
''', more="Take the data sheets of three real robots (UR5e, a SCARA, a small 6-axis arm), put them in the list, and choose one for a job at your school.")

lab(2, "Move points between frames", tool=P, tested=T,
goal="Write the small library that every robot program needs: apply, combine and invert a transform. Then move a point from the camera to the robot.",
hand=r"""
A frame in the plane is `[x, y, angle]`. The camera sits at (500, 200) mm and is turned by 90°. It sees a part at (120, 40):
$ x=500+120\cos90^\circ-40\sin90^\circ
Compute x and y.""",
steps="""
1. Do the example by hand.
2. Write `apply(T, p)`: the point p of the frame T, seen from outside.
3. Write `compose(A, B)`: frame B is given in frame A. The result is B seen from outside. The origin of B is a point, and the angles add.
4. Write `invert(T)`: use the formula −Rᵀt, or test with `compose(T, invert(T))`.
5. Run the tests.
6. The last test is a real chain: base, flange, camera, part.""",
code=dict(intro="Angles are in **degrees** in the frames. `rad` and `deg` are given. `const [x, y, a] = T;` takes a list apart.", start='''
const rad = d => d * Math.PI / 180;

function apply(T, p) {
  const [x, y, a] = T;
  return [x + p[0], y + p[1]];       // TODO: rotation
}

function compose(A, B) {
  return [A[0] + B[0], A[1] + B[1], A[2] + B[2]];   // TODO
}

function invert(T) {
  return [-T[0], -T[1], -T[2]];      // TODO
}
''', test=r'''
const ok = (a, b) => Array.isArray(a) && a.length === b.length && b.every((v, i) => i === 2 ? Math.abs((((a[i] - v + 180) % 360) + 360) % 360 - 180) < 1e-6 : Math.abs(a[i] - v) < 1e-6), s = a => Array.isArray(a) ? show(a.map(v => +(+v).toFixed(4))) : show(a);
const t = (n, g, w) => test(n, ok(g, w), "you got " + s(g) + ", expected " + s(w));
t("hand example: camera to robot", apply([500, 200, 90], [120, 40]), [460, 320]); t("no rotation: only a shift", apply([10, 20, 0], [1, 2]), [11, 22]); t("30°: the point (100, 0)", apply([0, 0, 30], [100, 0]), [86.60254037844388, 49.99999999999999]);
t("compose two frames", compose([100, 0, 90], [50, 0, 90]), [100, 50, 180]); t("the order matters", compose([50, 0, 90], [100, 0, 90]), [50, 100, 180]);
t("invert (300, 100, 90°)", invert([300, 100, 90]), [-100, 300, -90]); const T0 = [123, -45, 37]; t("T times its inverse is (0, 0, 0)", compose(T0, invert(T0)), [0, 0, 0]);
t("base, flange (400, 100, 30°), camera (60, 0, −90°), part (25, 80)", apply(compose([400, 100, 30], [60, 0, -90]), [25, 80]), [400 + 140 * Math.cos(Math.PI / 6) + 25 * Math.sin(Math.PI / 6), 100 + 140 * Math.sin(Math.PI / 6) - 25 * Math.cos(Math.PI / 6)]);
'''),
checks=r"""
num :: x of the part for the robot (hand example) :: 460 :: 0.5 :: mm :: 500 + 0 − 40. :: cos 90° = 0, sin 90° = 1.
num :: y of the part for the robot :: 320 :: 0.5 :: mm :: 200 + 120 + 0. :: y = ty + x·sin + y·cos.
mc :: You have the frame of the table in the robot frame. You want a robot point in table coordinates. What do you use? :: `apply(invert(T), p)` :: `apply(T, p)` :: `compose(T, T)` :: `invert(p)` :: From the other side.
mc :: Your camera calibration has an error of 1° only. How large is the error at a part 500 mm from the camera origin? :: About 9 mm :: About 1 mm :: About 0.1 mm :: About 50 mm :: 500 · 0.01745.
""", fixes="""
90° gives strange numbers :: Convert to radians: `Math.cos(rad(a))`.
compose is right without rotation only :: The origin of B is a point in A: use `apply(A, [B[0], B[1]])`.
invert has one wrong sign :: x' = −(x·cos + y·sin), y' = −(−x·sin + y·cos).
""", sol='''
const rad = d => d * Math.PI / 180;

function apply(T, p) {
  const [x, y, a] = T, c = Math.cos(rad(a)), s = Math.sin(rad(a));
  return [x + p[0] * c - p[1] * s, y + p[0] * s + p[1] * c];
}

function compose(A, B) {
  const [x, y] = apply(A, [B[0], B[1]]);
  return [x, y, A[2] + B[2]];
}

function invert(T) {
  const [x, y, a] = T, c = Math.cos(rad(a)), s = Math.sin(rad(a));
  return [-(x * c + y * s), -(-x * s + y * c), -a];
}
''', more="Do the same in 3D with 4 × 4 matrices. In ROS 2, `tf2_echo` shows the same numbers.")

T3 = r"""
if (typeof fk !== "function" || typeof ik !== "function") { test("fk() and ik() are functions", false); return; }
const D = Math.PI / 180, F = (a, b) => [300 * Math.cos(a * D) + 250 * Math.cos((a + b) * D), 300 * Math.sin(a * D) + 250 * Math.sin((a + b) * D)], s = a => Array.isArray(a) ? show(a.map(v => +(+v).toFixed(2))) : show(a), d = (a, b) => Array.isArray(a) ? Math.hypot(a[0] - b[0], a[1] - b[1]) : 1e9;
for (const [a, b] of [[0, 0], [30, 60], [90, -45]]) test(`fk(${a}, ${b})`, d(fk(a, b), F(a, b)) < 1e-6, "you got " + s(fk(a, b)) + ", expected " + s(F(a, b)));
const chk = (p, now, txt) => { const q = ik(p[0], p[1], now); test(txt, Array.isArray(q) && d(F(...q), p) < .01, "angles " + s(q) + (Array.isArray(q) ? ", this reaches " + s(F(...q)) : "")); return q; };
chk([300, 250], [0, 90], "ik(300, 250) reaches the point"); chk([-200, 350], [90, 60], "ik(−200, 350) reaches the point"); const a = chk([300, 250], [10, 80], "near (10°, 80°)"), b = chk([300, 250], [70, -80], "near (70°, −80°)"); test("it takes the elbow that is near the present angles", Array.isArray(a) && Array.isArray(b) && a[1] > 0 && b[1] < 0, `θ2 = ${s([a && a[1], b && b[1]])}`);
test("too far: (600, 0) gives null", ik(600, 0, [0, 0]) === null, "you got " + s(ik(600, 0, [0, 0]))); test("too near: (20, 0) gives null", ik(20, 0, [0, 0]) === null, "you got " + s(ik(20, 0, [0, 0])));
let q = [0, 90], worst = 0, jump = 0; const X = [], Y = []; for (let k = 0; k <= 72; k++) { const p = [300 + 100 * Math.cos(k * 5 * D), 150 + 100 * Math.sin(k * 5 * D)], n = ik(p[0], p[1], q); if (!Array.isArray(n)) { worst = 1e9; break; } const r = F(...n); worst = Math.max(worst, d(r, p)); if (k) jump = Math.max(jump, Math.abs(n[0] - q[0]), Math.abs(n[1] - q[1])); q = n; X.push(r[0]); Y.push(r[1]); }
test("the tool draws a circle (error below 0.01 mm)", worst < .01, "error " + show(worst) + " mm"); test("without a jump of the elbow", worst < 1 && jump < 15, "largest step " + show(jump) + "°"); if (X.length > 2) plot({ x: X, y: Y, xl: "x in mm; line: path of the tool (y in mm)" });
"""
lab(3, "Solve the inverse kinematics of an arm", tool=P, time="75 min", tested=T,
goal="Write the function that turns a point into two joint angles, with the right elbow, and let the arm draw a circle.",
hand=r"""
The arm has \(L_1\) = 300 mm and \(L_2\) = 250 mm. For the point (300, 250):
$ \cos\theta_2=\frac{300^2+250^2-300^2-250^2}{2(300)(250)}=0
Find both solutions (θ₁, θ₂).""",
steps="""
1. Find both solutions for (300, 250) by hand.
2. Write `fk(t1, t2)` in degrees. Test it before you go on.
3. Write `ik(x, y, now)`. First compute cos θ₂. If it is outside of −1 to 1, return `null`.
4. Compute both solutions: θ₂ positive and θ₂ negative. Each one has its own θ₁.
5. Return the solution that is nearer to `now` (the present angles).
6. Run the tests. The arm draws a circle, and the plot shows the real path.
7. Move the circle to the center (450, 200) in your head: which part can the arm not reach?""",
code=dict(intro="All angles are in **degrees**. `Math.atan2(y, x)` gives radians.", start='''
const L1 = 300, L2 = 250;
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

function fk(t1, t2) {
  return [L1 * Math.cos(rad(t1)), L1 * Math.sin(rad(t1))];   // TODO: link 2
}

function ik(x, y, now) {
  const c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2);
  // TODO: reach, two solutions, choose the near one
  return [0, 0];
}
''', test=T3),
checks=r"""
num :: θ₁ of the solution with θ₂ = +90° for the point (300, 250) :: 0 :: 0 :: ° :: Link 1 lies on the x axis, link 2 goes up. :: atan2(250, 300) − atan2(250, 300).
num :: θ₁ of the solution with θ₂ = −90° :: 79.6 :: 1 :: ° :: 39.8 + 39.8. :: atan2(y, x) + atan2(L₂, L₁).
num :: Largest distance that this arm can reach :: 550 :: 0 :: mm :: 300 + 250. :: Stretched arm.
mc :: The circle would pass through a point at 549 mm. What happens to the joint speeds there? :: They get very large: near a singular point :: They get zero :: They stay constant :: They change the sign only :: sin θ₂ is near 0.
mc :: Rounding gives c2 = 1.0000000002 for a point exactly at the border. What is good code? :: Allow a tiny error, then limit c2 to 1 :: Return null always :: Use degrees :: Add 1 mm to y :: Math.min(1, c2).
""", fixes="""
fk(30, 60) is wrong :: The second link has the angle t1 + t2.
θ₁ is wrong for the negative elbow :: Use the sine of the **signed** θ₂ in the second atan2.
The elbow jumps on the circle :: Compare both solutions with `now`: sum of the absolute differences.
""", sol='''
const L1 = 300, L2 = 250;
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

function fk(t1, t2) {
  return [L1 * Math.cos(rad(t1)) + L2 * Math.cos(rad(t1 + t2)),
          L1 * Math.sin(rad(t1)) + L2 * Math.sin(rad(t1 + t2))];
}

function ik(x, y, now) {
  let c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2);
  if (Math.abs(c2) > 1 + 1e-9) return null;
  c2 = Math.max(-1, Math.min(1, c2));
  const sols = [1, -1].map(s => {
    const t2 = s * Math.acos(c2);
    const t1 = Math.atan2(y, x) - Math.atan2(L2 * Math.sin(t2), L1 + L2 * Math.cos(t2));
    let a = deg(t1);
    while (a - now[0] > 180) a -= 360;
    while (a - now[0] < -180) a += 360;
    return [a, deg(t2)];
  });
  const cost = q => Math.abs(q[0] - now[0]) + Math.abs(q[1] - now[1]);
  return cost(sols[0]) <= cost(sols[1]) ? sols[0] : sols[1];
}
''', more="Build the arm from two RC servos and cardboard, and send your angles to an Arduino or ESP32.")

T4 = r"""
if (typeof need !== "function" || typeof select !== "function") { test("need() and select() are functions", false); return; }
const n = need(1.5, .8, .4, 6) || {}; test("holding torque of the arm: 7.456 N·m", near(n.hold, (1.5 * .4 + .8 * .2) * 9.81, 1e-4), "you got " + show(n.hold)); const J = 1.5 * .16 + .8 * .16 / 3; test("inertia of the arm: 0.2827 kg·m²", near(n.J, J, 1e-4), "you got " + show(n.J)); test("peak torque with 6 rad/s²: 9.152 N·m", near(n.peak, n.hold + J * 6, 1e-6) && near(n.peak, 9.1516, 1e-3), "you got " + show(n.peak));
const M = [{ name: "M1", torque: .15, rpm: 4000, price: 20 }, { name: "M2", torque: .3, rpm: 3000, price: 35 }, { name: "M3", torque: .6, rpm: 3000, price: 60 }], G = [{ name: "G20", ratio: 20, eff: .9, price: 25 }, { name: "G50", ratio: 50, eff: .8, price: 40 }, { name: "G100", ratio: 100, eff: .7, price: 70 }];
const s = (t, r, w, d) => { const g = select(M, G, t, r); test(d, show(g) === show(w), "you chose " + show(g) + ", expected " + show(w)); };
s(9.15, 40, ["M2", "G50"], "9.15 N·m at 40 rpm, with 30% reserve"); s(2, 100, ["M1", "G20"], "2 N·m at 100 rpm: the cheapest pair"); s(9, 120, null, "9 N·m at 120 rpm: too much for all pairs"); s(8, 110, ["M3", "G20"], "8 N·m at 110 rpm"); s(20, 25, ["M3", "G100"], "20 N·m at 25 rpm");
"""
lab(4, "Choose a motor and a gear for a joint", tool=P, time="60 min", tested=T,
goal="Compute what a robot joint needs at its worst position, then let your program search the cheapest motor and gear from a small catalog.",
hand=r"""
An arm of 0.4 m has a mass of 0.8 kg (center in the middle) and holds 1.5 kg at its end:
$ \tau_{hold}=9.81\left(1.5(0.4)+0.8(0.2)\right)
$ J=1.5(0.4)^2+\frac{0.8(0.4)^2}{3}
Compute both, and the peak torque for an acceleration of 6 rad/s².""",
steps="""
1. Do the calculation.
2. Write `need(m, mArm, L, alpha)`: it returns `{ hold, J, peak }`.
3. Write `select(motors, gears, torque, rpm)`. Try all pairs. A pair is good when:
4. the torque at the output is at least **1.3 times** the needed torque (motor torque · ratio · efficiency), and
5. the speed at the output (motor rpm / ratio) is at least the needed speed.
6. Return the names of the cheapest pair, for example `["M1", "G20"]`, or `null`.
7. Run the tests. Look at the pair M1 with G100: why is it not good for 9.15 N·m at 40 rpm?""",
code=dict(intro="Two loops go through all pairs: `for (const m of motors) for (const g of gears) { ... }`.", start='''
function need(m, mArm, L, alpha) {
  const hold = m * 9.81 * L;            // TODO: mass of the arm
  const J = 0;                          // TODO
  return { hold, J, peak: hold };       // TODO
}

function select(motors, gears, torque, rpm) {
  // TODO: try all pairs, keep the cheapest good one
  return [motors[0].name, gears[0].name];
}
''', test=T4),
checks=r"""
num :: Holding torque :: 7.46 :: 1 :: N·m :: 9.81 · 0.76. :: Two masses, two distances.
num :: Peak torque with 6 rad/s² :: 9.15 :: 1 :: N·m :: 7.456 + 0.2827 · 6. :: Hold + J·α.
num :: Output torque of M1 (0.15 N·m) with G100 (efficiency 0.7) :: 10.5 :: 1 :: N·m :: It is above 9.15, but below 1.3 · 9.15 = 11.9. :: Torque · ratio · efficiency.
num :: Current of a motor with kt = 0.05 N·m/A that gives 0.24 N·m :: 4.8 :: 1 :: A :: 0.24/0.05. :: I = τ/kt.
mc :: The arm hangs straight down. How large is the holding torque? :: Zero :: 7.46 N·m :: 3.7 N·m :: The peak value :: The horizontal distance is 0.
""", fixes="""
J is too large :: A rod turning about its end has m·L²/3.
The first pair is always chosen :: Test both conditions with `&&`, then compare the price with the best one so far.
No pair gives an error :: Begin with `let best = null`.
""", sol='''
function need(m, mArm, L, alpha) {
  const hold = 9.81 * (m * L + mArm * L / 2);
  const J = m * L * L + mArm * L * L / 3;
  return { hold, J, peak: hold + J * alpha };
}

function select(motors, gears, torque, rpm) {
  let best = null, cost = Infinity;
  for (const m of motors) for (const g of gears) {
    const t = m.torque * g.ratio * g.eff, n = m.rpm / g.ratio;
    if (t >= 1.3 * torque && n >= rpm && m.price + g.price < cost) {
      cost = m.price + g.price;
      best = [m.name, g.name];
    }
  }
  return best;
}
''', more="Add the inertia of the motor and the ratio J_load/(N²·J_motor) as a third test. It should be below 10.")

T5 = r"""
if (typeof find !== "function") { test("find() is a function", false); return; }
const mk = (rects, noise) => { const I = Array.from({ length: 24 }, (_, y) => Array.from({ length: 32 }, (_, x) => 40 + (x * 7 + y * 13) % 9)); for (const [x0, y0, w, h] of rects) for (let y = y0; y < y0 + h; y++) for (let x = x0; x < x0 + w; x++) I[y][x] = 200 + (x + y) % 5; for (const [x, y] of noise || []) I[y][x] = 230; return I; };
const s = a => show(Array.isArray(a) ? a.map(o => o && typeof o === "object" ? { x: +(+o.x).toFixed(2), y: +(+o.y).toFixed(2), area: o.area } : o) : a), eq = (g, w) => Array.isArray(g) && g.length === w.length && w.every(b => g.some(a => a && Math.abs(a.x - b.x) < 1e-6 && Math.abs(a.y - b.y) < 1e-6 && a.area === b.area)), t = (n, g, w) => test(n, eq(g, w), "you got " + s(g) + ", expected " + s(w));
t("one part of 6 x 4 pixels", find(mk([[10, 5, 6, 4]])), [{ x: 12.5, y: 6.5, area: 24 }]); t("an empty table", find(mk([])), []); t("two parts", find(mk([[2, 2, 5, 5], [20, 12, 8, 3]])), [{ x: 4, y: 4, area: 25 }, { x: 23.5, y: 13, area: 24 }]); t("dust (single bright pixels) is ignored", find(mk([[8, 8, 5, 5]], [[1, 1], [30, 20], [25, 3]])), [{ x: 10, y: 10, area: 25 }]); t("a part in the corner", find(mk([[0, 0, 4, 4]])), [{ x: 1.5, y: 1.5, area: 16 }]);
if (typeof toRobot !== "function") { test("toRobot() is a function", false); return; } const r = toRobot(12.5, 6.5); test("pixel (12.5, 6.5) is robot (270, 175) mm", Array.isArray(r) && near(r[0], 270, 1e-6) && near(r[1], 175, 1e-6), "you got " + show(r));
"""
lab(5, "Find parts in a camera image", tool=P, time="75 min", tested=T,
goal="Write a small vision program: threshold, connected areas, center. Then give the robot the position in millimeters.",
hand=r"""
The camera looks straight down. One pixel is 4 mm. The pixel (0, 0) is at the robot position (220, 201) mm. Image x goes along robot x, but image y grows **down**, against robot y:
$ x_r=220+4x\qquad y_r=201-4y
Compute the robot position for the pixel (12.5, 6.5).""",
steps="""
1. Do the calculation.
2. The image is a list of rows: `img[y][x]` is a number from 0 (black) to 255 (white).
3. A pixel belongs to a part when it is brighter than 120.
4. Write `find(img)`: go through all pixels. At a new bright pixel, collect all connected bright pixels (up, down, left, right).
5. For each area, compute the number of pixels and the center. Drop areas below 5 pixels.
6. Write `toRobot(x, y)`.
7. Run the tests.""",
code=dict(intro="Keep a second list `seen` of the same size, so that each pixel is used once. A list works as a to-do list: `todo.push([x, y])` and `todo.pop()`.", start='''
function find(img) {
  const H = img.length, W = img[0].length, parts = [];
  const seen = img.map(row => row.map(() => false));
  // TODO: for each bright pixel that is not seen: collect the area
  // parts.push({ x: centerX, y: centerY, area: n });
  return parts;
}

function toRobot(x, y) {
  // TODO
  return [x, y];
}
''', test=T5),
checks=r"""
num :: Robot x of the pixel (12.5, 6.5) :: 270 :: 0 :: mm :: 220 + 50. :: 4 mm for each pixel.
num :: Robot y of this pixel :: 175 :: 0 :: mm :: 201 − 26. :: The image y grows down.
num :: Field of view of the image in the x direction (32 pixels) :: 128 :: 0 :: mm :: 32 · 4. :: Pixels times scale.
mc :: Two parts touch each other. What does your program find? :: One large area :: Two parts :: Nothing :: An error :: Split them by area, by shape, or shake them apart.
mc :: In the afternoon, the table is brighter than 120. What happens? :: The whole table becomes one part :: Nothing changes :: The parts get smaller :: The robot is faster :: Constant light, or a threshold that adapts.
""", fixes="""
The page stops after 4 s :: Mark a pixel as seen when you put it in the list, not later.
Parts at the border give an error :: Test `x >= 0 && x < W && y >= 0 && y < H` first.
The center is wrong by 0.5 :: The center of the pixels 10 to 15 is 12.5: the mean of the coordinates.
""", sol='''
function find(img) {
  const H = img.length, W = img[0].length, parts = [];
  const seen = img.map(row => row.map(() => false));
  const bright = (x, y) => x >= 0 && x < W && y >= 0 && y < H && !seen[y][x] && img[y][x] > 120;
  for (let y0 = 0; y0 < H; y0++) for (let x0 = 0; x0 < W; x0++) {
    if (!bright(x0, y0)) continue;
    const todo = [[x0, y0]];
    seen[y0][x0] = true;
    let n = 0, sx = 0, sy = 0;
    while (todo.length) {
      const [x, y] = todo.pop();
      n++; sx += x; sy += y;
      for (const [a, b] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]])
        if (bright(a, b)) { seen[b][a] = true; todo.push([a, b]); }
    }
    if (n >= 5) parts.push({ x: sx / n, y: sy / n, area: n });
  }
  return parts;
}

function toRobot(x, y) {
  return [220 + 4 * x, 201 - 4 * y];
}
''', more="Do it with a real camera: `cv2.threshold`, `cv2.connectedComponentsWithStats` and a sheet of white paper with black coins.")

T6 = r"""
if (typeof plan !== "function" || typeof moveTime !== "function") { test("plan() and moveTime() are functions", false); return; }
const G = [["an empty room", ["S....", ".....", "....G"], 6], ["one wall with a gap", ["S.#....", "..#....", "..#..G.", ".......", "..#...."], 9], ["a U-shaped trap", [".........", ".#####...", "S....#..G", ".#####...", "........."], 12], ["a maze", ["S#.....", ".#.###.", ".#.#G#.", ".#.#.#.", "...#..."], 22]];
for (const [d, M, L] of G) { let p; try { p = plan(M.slice()); } catch (e) { test(d, false, e.message); continue; } const f = c => { for (let y = 0; y < M.length; y++) { const x = M[y].indexOf(c); if (x >= 0) return [x, y]; } }, S = f("S"), E = f("G"), ok = Array.isArray(p) && p.length > 1 && show(p[0]) === show(S) && show(p[p.length - 1]) === show(E) && p.every(([x, y], i) => M[y] && M[y][x] && M[y][x] !== "#" && (!i || Math.abs(x - p[i - 1][0]) + Math.abs(y - p[i - 1][1]) === 1)); test(d + ": a free path from S to G", ok, "you returned " + show(p)); test(`  with ${L} steps`, ok && p.length - 1 === L, ok ? p.length - 1 + " steps" : "first find a path"); }
let z; try { z = plan(["S#.", "##.", "..G"]); } catch (e) { z = e.message; } test("no way: the result is null", z === null, "you got " + show(z));
for (const [a, w] of [[[.5, 1, 5], .7], [[.05, 1, 5], .2], [[2, .5, 1], 4.5], [[.1, 1, 10], .2]]) test(`moveTime(${a.join(", ")}) = ${w} s`, near(moveTime(...a), w, 1e-6), "you got " + show(moveTime(...a)));
"""
lab(6, "Plan a path around walls", tool=P, time="75 min", tested=T,
goal="Write the planner of a mobile robot: it finds the shortest way through a room. Then compute how long a move takes with limited speed and acceleration.",
hand=r"""
The robot moves up, down, left and right on this grid:
```
S.#....
..#....
..#..G.
.......
..#....
```
Find the number of steps by hand. Then compute the time of a 0.5 m move with 1 m/s and 5 m/s².""",
steps="""
1. Find the shortest path by hand.
2. Write `plan(grid)`. The grid is a list of texts. Return a list of cells `[x, y]` from S to G, or `null`.
3. Start with a simple method: **breadth-first search**. Keep a list of cells to visit. The first time you reach a cell is the shortest way.
4. For each new cell, remember where you came from. At the end, walk back from G to S.
5. Write `moveTime(d, v, a)` with both cases: trapezoid and triangle.
6. Run the tests.
7. Make it an A*: take the cell with the smallest `steps + distance to G` first. Count how many cells you look at in both versions.""",
code=dict(intro="`grid[y][x]` is one character. `queue.shift()` takes the first item. A key such as `x + \",\" + y` can be the name in an object.", start="""
function plan(grid) {
  let S, G;
  grid.forEach((row, y) => [...row].forEach((c, x) => {
    if (c === "S") S = [x, y];
    if (c === "G") G = [x, y];
  }));
  // TODO: breadth-first search
  return [S, G];
}

function moveTime(d, v, a) {
  return d / v;          // TODO: acceleration, two cases
}
""", test=T6),
checks=r"""
num :: Steps in the hand example :: 9 :: 0 :: :: Down to row 3, through the gap, then up to G. :: The gap is in the fourth row.
num :: Time of the 0.5 m move :: 0.7 :: 0 :: s :: 0.5/1 + 1/5. :: v²/a = 0.2 m is shorter than 0.5 m.
num :: Shortest distance at which this axis (1 m/s, 5 m/s²) reaches its full speed :: 0.2 :: 0 :: m :: v²/a. :: Speed up and slow down.
mc :: The real robot has a radius of 0.3 m, and a cell has 0.1 m. What do you do before planning? :: Make each wall 3 cells thicker on every side :: Use smaller steps :: Nothing :: Make the walls thinner :: Then the robot is a point.
mc :: Why is A* faster than breadth-first search? :: It looks first in the direction of the goal :: It ignores walls :: It uses larger cells :: It finds a longer path :: The heuristic.
""", fixes="""
The path goes through a wall :: Test `grid[ny][nx] !== "#"` before you add a cell.
`Cannot read properties of undefined` :: Test the borders first: `grid[ny] && grid[ny][nx]`.
Endless loop :: Mark each cell when you put it into the queue.
""", sol="""
function plan(grid) {
  let S, G;
  grid.forEach((row, y) => [...row].forEach((c, x) => {
    if (c === "S") S = [x, y];
    if (c === "G") G = [x, y];
  }));
  const key = (x, y) => x + "," + y;
  const from = { [key(...S)]: null }, queue = [S];
  while (queue.length) {
    const [x, y] = queue.shift();
    if (x === G[0] && y === G[1]) {
      const path = [];
      let c = [x, y];
      while (c) { path.unshift(c); c = from[key(...c)]; }
      return path;
    }
    for (const [nx, ny] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]) {
      if (!grid[ny] || !grid[ny][nx] || grid[ny][nx] === "#") continue;
      if (key(nx, ny) in from) continue;
      from[key(nx, ny)] = [x, y];
      queue.push([nx, ny]);
    }
  }
  return null;
}

function moveTime(d, v, a) {
  if (d >= v * v / a) return d / v + v / a;
  return 2 * Math.sqrt(d / a);
}
""", more="Allow diagonal steps with a cost of 1.41, and use A* with the straight distance as the guess.")

T7 = r"""
if (typeof control !== "function") { test("control() is a function", false); return; }
const D = Math.PI / 180, sim = (m, target, N, q0) => { const L = .3, J = m * L * L + .02; let q = q0 * D, w = 0; const Y = [], U = []; for (let k = 0; k < N; k++) { let u = control(target(k) * D, q, w); if (typeof u !== "number" || !isFinite(u)) return null; U.push(u); u = Math.max(-15, Math.min(15, u)); w += (u - m * 9.81 * L * Math.cos(q) - .15 * w) / J * .001; q += w * .001; Y.push(q / D); } return { Y, U }; };
const a = sim(2, () => 45, 2500, -90); if (!a) { test("control() returns a number", false); return; }
test("the torque stays inside of ±15 N·m", Math.max(...a.U.map(Math.abs)) <= 15 + 1e-9, "largest " + show(Math.max(...a.U.map(Math.abs))) + " N·m"); const e = a.Y[2499]; test("it holds 45° with an error below 0.5°", Math.abs(e - 45) < .5, "it stands at " + show(e) + "°"); const os = Math.max(...a.Y) - 45; test("overshoot below 5°", os < 5, "overshoot " + show(Math.max(0, os)) + "°"); let ts = 0; for (let k = 0; k < 2500; k++) if (Math.abs(a.Y[k] - 45) > 1) ts = k + 1; test("within 1° after 0.8 s", ts <= 800, "after " + show(ts / 1000) + " s");
const b = sim(2, k => k < 1500 ? 0 : 90, 3500, 0); test("holds 0° (arm horizontal: the largest load)", Math.abs(b.Y[1499]) < .5, "it stands at " + show(b.Y[1499]) + "°"); test("then goes to 90°", Math.abs(b.Y[3499] - 90) < .5, "it stands at " + show(b.Y[3499]) + "°"); const c = sim(2.3, () => 45, 2500, 0); test("a load that is 15% heavier: error below 2°", Math.abs(c.Y[2499] - 45) < 2, "it stands at " + show(c.Y[2499]) + "°");
plot({ x: a.Y.filter((_, k) => k % 10 === 0).map((_, k) => k * 10), y: a.Y.filter((_, k) => k % 10 === 0), xl: "ms; line: joint angle in degrees" });
"""
lab(7, "Control a robot joint against gravity", tool=P, time="60 min", tested=T,
goal="Write a joint controller with gravity compensation, and tune it for a fast move without a large overshoot.",
hand=r"""
A link has its mass of 2 kg at 0.3 m from the joint. θ is measured from the horizontal line:
$ \tau_g=2(9.81)(0.3)\cos\theta
Compute the torque for 0° and for 45°. The inertia is \(J=2(0.3)^2+0.02\). For Kp = 80, compute the critical damping \(2\sqrt{K_pJ}\).""",
steps="""
1. Compute the two torques, J and Kd.
2. Run the starter: it is only a P controller. The arm swings and stands too low.
3. Add the damping: `- Kd * w`.
4. Add the gravity compensation with the **measured** angle.
5. Limit the torque to ±15 N·m, as the motor does.
6. Run the tests, and tune Kp and Kd.
7. The last test uses a load that is 15% heavier than your model. What would an I part do here?""",
code=dict(intro="`control(target, q, w)` runs 1000 times each second. All values are in radians and rad/s. Return the torque in N·m.", start="""
const Kp = 20;           // TODO: tune
const Kd = 0;            // TODO: tune

function control(target, q, w) {
  let u = Kp * (target - q);
  // TODO: damping, gravity, limit
  return u;
}
""", test=T7),
checks=r"""
num :: Gravity torque at 0° :: 5.89 :: 1 :: N·m :: 2 · 9.81 · 0.3. :: cos 0° = 1.
num :: Gravity torque at 45° :: 4.16 :: 1 :: N·m :: 5.886 · 0.7071. :: cos 45°.
num :: Critical damping for Kp = 80 :: 8 :: 1 :: N·m·s/rad :: J = 0.2, 2·√16. :: 2·√(80 · 0.2).
num :: Static error of a P controller with Kp = 20 without compensation at 0°, about :: 16.9 :: 4 :: ° :: 5.886/20 = 0.294 rad. :: Torque divided by Kp, then to degrees.
mc :: You raise Kp to 5000. The real robot starts to buzz. Why? :: Delay, noise and elastic gears limit the gain :: The gravity is too large :: Kp must be negative :: The angle is in radians :: The model has no such effects.
""", fixes="""
The arm turns in circles :: The sign of the damping must be negative: `- Kd * w`.
It stands too low :: Gravity compensation: `+ 2 * 9.81 * 0.3 * Math.cos(q)`.
It is too slow :: Lower Kd or raise Kp. Look at the settling time in the message.
""", sol="""
const Kp = 80;
const Kd = 7;

function control(target, q, w) {
  let u = Kp * (target - q) - Kd * w + 2 * 9.81 * 0.3 * Math.cos(q);
  return Math.max(-15, Math.min(15, u));
}
""", more="Give the target as a cubic path of 0.6 s, not as a jump, and add the torque J·α as feedforward. How large is the error during the move now?")

T8 = r"""
if (typeof safety !== "function" || typeof distance !== "function") { test("safety() and distance() are functions", false); return; }
const go = L => { const M = { ok: false, resetOld: false }; return L.map(i => { const r = safety({ estopOk: true, doorClosed: true, reset: false, mode: "AUTO", enable: 0, ...i }, M) || {}; return { run: !!r.run, v: r.maxSpeed }; }); }, last = L => L[L.length - 1], s = L => show(L.map(x => x.run ? 1 : 0));
let r = go([{}, {}]); test("after power on: no motion without a reset", !last(r).run, "run = " + s(r)); r = go([{}, { reset: true }, {}, {}]); test("AUTO: the reset button starts the release", !r[0].run && r[1].run && r[3].run, "run = " + s(r));
r = go([{ reset: true }, {}, { doorClosed: false }, {}, {}]); test("the door opens: stop, and closing it does not start again", r[1].run && !r[2].run && !r[3].run && !r[4].run, "run = " + s(r)); r = go([{ reset: true }, { estopOk: false }, {}, { reset: true }, {}]); test("emergency stop: stop, and only a new reset releases it", !r[1].run && !r[2].run && r[3].run && r[4].run, "run = " + s(r));
r = go([{ doorClosed: false, reset: true }, { reset: true }, { reset: true }]); test("a reset button that is held down does not count", !last(r).run, "run = " + s(r)); r = go([{ doorClosed: false, reset: true }, {}, {}]); test("a reset with an open door does nothing", !last(r).run, "run = " + s(r));
r = go([{ reset: true }, {}]); test("AUTO: full speed, 2000 mm/s", last(r).v === 2000, "maxSpeed = " + show(last(r).v)); r = go([{ mode: "T1", doorClosed: false, enable: 0 }, { mode: "T1", doorClosed: false, enable: 1 }, { mode: "T1", doorClosed: false, enable: 2 }]); test("T1: it moves only with the enable switch in the middle position", !r[0].run && r[1].run && !r[2].run, "run = " + s(r)); test("T1: at most 250 mm/s", r[1].v === 250, "maxSpeed = " + show(r[1].v));
r = go([{ mode: "T1", enable: 1 }, { mode: "T1", enable: 1, estopOk: false }]); test("T1: the emergency stop works too", !r[1].run, "run = " + s(r)); r = go([{ reset: true }, { mode: "T1", enable: 1 }, {}, {}]); test("back from T1 to AUTO: a new reset is needed", !r[2].run && !r[3].run, "run = " + s(r)); r = go([{ reset: true }, { enable: 1 }, { mode: "T2", enable: 0 }]); test("an unknown mode stops the robot", !last(r).run, "run = " + s(r));
test("distance(1600, 0.4, 128) = 768 mm", near(distance(1600, .4, 128), 768, 1e-6), "you got " + show(distance(1600, .4, 128)));
"""
lab(8, "Write the safety logic of a robot cell", tool=P, time="60 min", tested=T,
goal="Program the release of a robot cell: emergency stop, door, reset and the two operating modes. Every wrong case must end in a stop.",
hand=r"""
The robot needs 0.4 s to stop. A light curtain has C = 128 mm, and K = 1600 mm/s:
$ S=K\,T+C
Then write a table: for each input, what happens when it is lost in AUTO and in T1?""",
steps="""
1. Compute the distance, and write the table.
2. Write `distance(K, T, C)`.
3. `safety(I, M)` runs in each cycle. Inputs: `I.estopOk`, `I.doorClosed`, `I.reset`, `I.mode` (`"AUTO"` or `"T1"`), `I.enable` (0 = free, 1 = middle, 2 = pressed hard).
4. AUTO: the release `M.ok` is set by the **edge** of the reset button, and only when the emergency stop and the door are fine. If one of them is lost, `M.ok` becomes false.
5. T1: the door may be open. The robot moves only with `enable === 1`, at 250 mm/s at most.
6. Leaving AUTO clears `M.ok`, so that AUTO always needs a new reset.
7. Run the tests. Think of one more dangerous case that the tests do not have.""",
code=dict(intro="Return `{ run: true or false, maxSpeed: mm/s }`. `M` keeps its values: `M.ok` and `M.resetOld`.", start="""
function safety(I, M) {
  // TODO
  return { run: I.estopOk, maxSpeed: 2000 };
}

function distance(K, T, C) {
  return 0;   // TODO
}
""", test=T8),
checks=r"""
num :: Safety distance :: 768 :: 0 :: mm :: 1600 · 0.4 + 128. :: Speed times time, plus C.
num :: The robot gets older and needs 0.5 s to stop. How far must the light curtain stand now? :: 928 :: 0 :: mm :: 1600 · 0.5 + 128. Measure the stopping time each year. :: Only T changes.
mc :: Why must a **new** reset come after the door is closed? :: Somebody may still be inside :: The robot is cold :: The program is lost :: To count the parts :: Look into the cell, then reset.
mc :: Can this program in a normal PLC be the only protection? :: No, it needs safety-rated hardware with two channels :: Yes, it passed the tests :: Yes, if it runs fast :: Yes, in T1 :: PL d, category 3.
mc :: Why does the enable switch stop the robot also when it is pressed hard? :: A frightened hand closes tightly :: The spring is weak :: It saves energy :: To open the door :: Three positions.
""", fixes="""
"a reset button that is held down" fails :: Compute `edge = I.reset && !M.resetOld` first, then store `M.resetOld = I.reset`.
Closing the door starts the robot :: Use the memory `M.ok`, not only the present inputs.
"back from T1" fails :: Set `M.ok = false` whenever the mode is not AUTO.
""", sol="""
function safety(I, M) {
  const edge = I.reset && !M.resetOld;
  M.resetOld = I.reset;

  if (I.mode === "AUTO") {
    const fine = I.estopOk && I.doorClosed;
    if (!fine) M.ok = false;
    else if (edge) M.ok = true;
    return { run: M.ok, maxSpeed: 2000 };
  }
  M.ok = false;
  if (I.mode === "T1") return { run: I.estopOk && I.enable === 1, maxSpeed: 250 };
  return { run: false, maxSpeed: 0 };
}

function distance(K, T, C) {
  return K * T + C;
}
""", more="Add a laser scanner with two zones: slow (500 mm/s) when somebody is in the outer zone, and stop in the inner zone.")

T9 = r"""
if (typeof robot !== "function") { test("robot() is a function", false); return; }
const D = Math.PI / 180, F = q => [300 * Math.cos(q[0] * D) + 250 * Math.cos((q[0] + q[1]) * D), 300 * Math.sin(q[0] * D) + 250 * Math.sin((q[0] + q[1]) * D)], toCam = ([x, y]) => [y + 100, 400 - x];
const PARTS = [[350, 80], [250, -150], [420, -60], [600, 100], [300, 200]];   // robot frame; number 4 cannot be reached
const q = [90, 45], M = {}; let z = 0, hold = false, i = 0, placed = 0, skipped = [], crash = "", bad = "", lost = 0, limit = "", t = 0; const X = [], Y = [], N = 4000, dt = .02, part = () => i < PARTS.length ? toCam(PARTS[i]) : null;
for (t = 0; t < N && !crash && !bad && i < PARTS.length; t++) {
  let o; try { o = robot({ q: q.slice(), z, holding: hold, part: part(), t: t * dt }, M); } catch (e) { bad = e.message; break; } if (!o || !Array.isArray(o.q) || o.q.length !== 2 || o.q.some(v => typeof v !== "number" || !isFinite(v))) { bad = "robot() must return { q: [θ1, θ2], down, grip }, you returned " + show(o); break; }
  if (o.skip && part() && !hold) { skipped.push(i); i++; continue; } let mv = 0; for (let j = 0; j < 2; j++) { const d = Math.max(-2.4, Math.min(2.4, o.q[j] - q[j])); if (Math.abs(d) > 1e-9) { q[j] += d; mv = Math.max(mv, Math.abs(d)); } } if (Math.abs(q[1]) > 155) limit = "θ2 = " + show(q[1]) + "°"; if (mv > .2 && z > .1) crash = `the arm moved ${show(mv)}° while the tool was down (t = ${show(t * dt)} s)`;
  z = Math.max(0, Math.min(1, z + (o.down ? .1 : -.1))); const p = F(q); if (t % 5 === 0) { X.push(p[0]); Y.push(p[1]); } if (o.grip && !hold && z > .95 && part() && Math.hypot(p[0] - PARTS[i][0], p[1] - PARTS[i][1]) < 2) hold = true; if (!o.grip && hold) { hold = false; if (z > .95 && Math.hypot(p[0] + 200, p[1] - 300) < 20) placed++; else lost++; i++; } }
test("robot() returns good values", !bad, bad); if (bad) return; test("no crash: the arm never moves while the tool is down", !crash, crash); test("the elbow stays inside of ±155°", !limit, limit); test("the first part lies in the box", placed >= 1, placed + " parts in the box"); test("no part is dropped beside the box", lost === 0, lost + " parts lost"); test("the part that cannot be reached is skipped", skipped.length === 1 && skipped[0] === 3, "skipped: " + show(skipped.map(k => k + 1))); test("four parts lie in the box", placed === 4, placed + " parts in the box"); test("the job is done in less than 25 s", i >= PARTS.length && t * dt < 25, i >= PARTS.length ? show(t * dt) + " s" : "not finished after " + show(t * dt) + " s");
plot({ x: X, y: Y, xl: "x in mm; line: path of the tool (y in mm)" });
"""
lab(9, "Final project: a pick-and-place robot with a camera", tool=P, time="5 to 8 hours", tested=T, links=R2, project=True, m=7,
goal=r"""
Write the complete program of a small SCARA robot. A camera shows one part after the other. The robot picks each part and puts it into a box.
| Requirement | Value
| Arm | L₁ = 300 mm, L₂ = 250 mm, elbow limit ±155°
| Camera | origin at (400, −100) mm in the robot frame, turned by 90°
| Box | center (−200, 300) mm, radius 20 mm
| Pick | tool down, less than 2 mm from the part, then grip
| Never | move the arm while the tool is down
| Part out of reach | skip it
| Time | five parts in less than 25 s""",
hand=r"""
The camera sees the first part at (180, 50). Turn it into robot coordinates:
$ x=400+180\cos90^\circ-50\sin90^\circ
$ y=-100+180\sin90^\circ+50\cos90^\circ
Then compute the angles θ₁ and θ₂ with your function from Lab 3.""",
steps="""
1. Do the calculation for the first part.
2. Copy your `apply` from Lab 2 and your `fk` and `ik` from Lab 3 into the program.
3. Draw the state machine: LOOK, GO, DOWN, GRIP, UP, CARRY, LOWER, RELEASE, LIFT. Write the condition for each change.
4. `robot(S, M)` runs every 0.02 s. Inputs: `S.q` (present angles), `S.z` (0 = up, 1 = down), `S.holding`, `S.part` (camera position in mm, or `null`), `S.t`. `M` is your memory.
5. Return the target angles and the two switches: `{ q: [t1, t2], down: false, grip: false }`. The arm moves with at most 120° each second.
6. First make one part work. Then add the skip: return `skip: true` when `ik` gives `null`.
7. Run the tests until all are green. Look at the path in the plot.
8. Make it faster: which moves can overlap without danger?
9. Write two pages: state machine, frames, cycle time, and what a real robot would need more (safety, calibration, part lost).""",
code=dict(intro="A joint has arrived when `Math.abs(S.q[0] - target[0]) < 0.01`, and the same for the second joint. Keep the target in `M.target`, so that it does not change while you move.", start="""
const L1 = 300, L2 = 250;
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

// TODO: apply(), ik() from Labs 2 and 3

function robot(S, M) {
  if (!M.state) M.state = "LOOK";
  let target = S.q, down = false, grip = false;

  if (M.state === "LOOK" && S.part) {
    // TODO: camera -> robot -> angles
  }
  // TODO: the other states

  return { q: target, down, grip };
}
""", test=T9),
checks=r"""
num :: Robot x of the first part :: 350 :: 0.5 :: mm :: 400 − 50. :: cos 90° = 0.
num :: Robot y of the first part :: 80 :: 0.5 :: mm :: −100 + 180. :: sin 90° = 1.
num :: Distance of the fourth part (600, 100) from the base :: 608 :: 1 :: mm :: More than 550 mm: not reachable. :: √(x² + y²).
rng :: Time of your final program for all parts :: 5 :: 25 :: s :: The example solution needs about 12 s. :: The last test prints it.
mc :: The gripper closes, but the part slipped away. What does your state GRIP do? :: It waits for `S.holding` with a time limit, then goes up and looks again :: It goes on to the box :: It waits forever :: It opens the box :: Error way for each state.
""", fixes="""
"the arm moved while the tool was down" :: In UP and LIFT, wait until `S.z` is 0 before you change the target.
The robot misses the part by some mm :: Look at the camera transform. Test it with the hand example.
A part is dropped beside the box :: Open the gripper only in the state RELEASE, when `S.z` is 1 and both joints have arrived.
The elbow limit is broken :: Choose the solution with |θ₂| ≤ 155.
""", sol="""
const L1 = 300, L2 = 250;
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
const BOX = [-200, 300], CAM = [400, -100, 90];

function apply(T, p) {
  const [x, y, a] = T, c = Math.cos(rad(a)), s = Math.sin(rad(a));
  return [x + p[0] * c - p[1] * s, y + p[0] * s + p[1] * c];
}

function ik(x, y, now) {
  const c2 = (x * x + y * y - L1 * L1 - L2 * L2) / (2 * L1 * L2);
  if (Math.abs(c2) > 1) return null;
  const sols = [1, -1].map(s => {
    const t2 = s * Math.acos(c2);
    let a = deg(Math.atan2(y, x) - Math.atan2(L2 * Math.sin(t2), L1 + L2 * Math.cos(t2)));
    while (a - now[0] > 180) a -= 360;
    while (a - now[0] < -180) a += 360;
    return [a, deg(t2)];
  }).filter(q => Math.abs(q[1]) <= 155);
  if (!sols.length) return null;
  const cost = q => Math.max(Math.abs(q[0] - now[0]), Math.abs(q[1] - now[1]));
  sols.sort((a, b) => cost(a) - cost(b));
  return sols[0];
}

function robot(S, M) {
  if (!M.state) M.state = "LOOK";
  if (!M.target) M.target = S.q;
  const there = M.target.every((v, i) => Math.abs(v - S.q[i]) < 0.01);
  let down = false, grip = false, skip = false;

  if (M.state === "LOOK") {
    if (S.part) {
      const [x, y] = apply(CAM, S.part);
      const q = ik(x, y, S.q);
      if (q) { M.target = q; M.state = "GO"; } else skip = true;
    }
  } else if (M.state === "GO") {
    if (there) M.state = "DOWN";
  } else if (M.state === "DOWN") {
    down = true;
    if (S.z >= 0.99) M.state = "GRIP";
  } else if (M.state === "GRIP") {
    down = true; grip = true;
    if (S.holding) M.state = "UP";
  } else if (M.state === "UP") {
    grip = true;
    if (S.z <= 0.01) { M.target = ik(BOX[0], BOX[1], S.q); M.state = "CARRY"; }
  } else if (M.state === "CARRY") {
    grip = true;
    if (there) M.state = "LOWER";
  } else if (M.state === "LOWER") {
    grip = true; down = true;
    if (S.z >= 0.99) M.state = "RELEASE";
  } else if (M.state === "RELEASE") {
    down = true;
    M.state = "LIFT";
  } else if (M.state === "LIFT") {
    if (S.z <= 0.01) M.state = "LOOK";
  }
  return { q: M.target, down, grip, skip };
}
""", more="Write it as a ROS 2 node: subscribe to the part position, publish the joint targets, and watch it in RViz. Or build it with three servos and a phone camera.")
if __name__ == "__main__": write("robo", SETUP)

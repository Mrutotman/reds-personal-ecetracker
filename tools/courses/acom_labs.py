"""Labs of ECEN 461. Everything runs in the page (assets/labs.js). Numbers were computed with the solutions below."""
from labkit import *
import pathlib
P = "In the page"; T = "Tested in the page"
SETUP = r"""
**You need only this page.** You write short JavaScript functions, and the page tests them with simulated links, calls and noise. All formulas are the same in Excel, Python, MATLAB and Octave.

**Decibels:** `10 * Math.log10(x)` makes dB, and `10 ** (x / 10)` goes back. Read each task: does it want dB or a ratio?

**If you want to go on:** GNU Octave is free (Windows, macOS, Linux). Lab 3 has an Octave file, and I ran it in Octave 8.4.
"""
OC = [("GNU Octave", "https://octave.org/")]
lab(1, "Plan a receiver: noise figure and sensitivity", tool=P, tested=T,
goal="Compute the noise figure of a chain with cable, filter and amplifiers. Then let your program find the best order of the parts.",
hand=r"""
A cable with 3 dB of loss comes first, then an amplifier with 20 dB of gain and a noise figure of 1 dB. A cable has a gain of −3 dB and a noise figure of 3 dB.
$ F&=F_1+\frac{F_2-1}{G_1}
Compute F in dB. Then turn the order around: amplifier first.""",
steps="""
1. Do both orders by hand. Change dB into ratios first.
2. Write `cascade(parts)`. Each part is `{ g, nf }` in dB. Return `{ g, nf }` of the chain in dB.
3. Write `sensitivity(B, nf, snr)`: B in Hz, result in dBm.
4. Write `best(parts)`: try every order and return the lowest noise figure in dB.
5. Run the tests. Which part is always at the front?
6. Write one sentence for a customer: why does the amplifier belong on the roof and not in the office?""",
code=dict(intro="`parts` is a list. With `for (const p of parts)` you take one part after the other.", start='''
function cascade(parts) {
  let g = 1, F = 1;                 // ratios, not dB
  for (const p of parts) {
    // TODO: F grows by (Fp - 1) / g, then g is multiplied
  }
  return { g: 10 * Math.log10(g), nf: 10 * Math.log10(F) };
}

function sensitivity(B, nf, snr) {
  return -174;                      // TODO
}

function best(parts) {
  return cascade(parts).nf;         // TODO: all orders
}
''', test=r'''
const C = { g: -3, nf: 3 }, A = { g: 20, nf: 1 }, M = { g: -7, nf: 7 }, I = { g: 25, nf: 5 }, V = { g: 12, nf: .6 };
const t = (n, a, b, w) => test(n, near(a, b, w || 1e-4), "you got " + show(a) + ", expected " + show(b));
t("cable, then amplifier: noise figure", cascade([C, A]).nf, 4.0); t("amplifier, then cable: noise figure", cascade([A, C]).nf, 1.0342186, 1e-3); t("the gain of the chain", cascade([A, C, I]).g, 42); t("four parts", cascade([A, C, M, I]).nf, 1.9456, 1e-3);
t("sensitivity: 20 MHz, 6 dB, 15 dB", sensitivity(20e6, 6, 15), -79.98970004); t("sensitivity: 200 kHz, 5 dB, 9 dB", sensitivity(2e5, 5, 9), -106.98970004);
const F = l => { let g = 1, f = 1; for (const p of l) { f += (10 ** (p.nf / 10) - 1) / g; g *= 10 ** (p.g / 10); } return 10 * Math.log10(f); }, P = l => l.length < 2 ? [l] : l.flatMap((x, i) => P([...l.slice(0, i), ...l.slice(i + 1)]).map(r => [x, ...r]));
for (const [n, l] of [["three", [C, A, I]], ["four", [M, C, I, A]], ["five", [C, M, I, V, A]]]) t("best order of " + n + " parts", best(l.slice()), Math.min(...P(l).map(F)));
'''),
checks=r"""
num :: Noise figure with the cable first :: 4 :: 1 :: dB :: Loss before the amplifier adds in dB. :: 1.995 + (1.259 − 1)/0.501 = 2.512.
num :: Noise figure with the amplifier first :: 1.03 :: 2 :: dB :: 1.259 + (1.995 − 1)/100 = 1.269. :: Divide by the gain of 100.
num :: Sensitivity for 20 MHz, NF = 4 dB, SNR = 15 dB :: -82 :: 0.5 :: dBm :: −174 + 73 + 4 + 15. :: 10 log(20 · 10⁶) = 73.
mc :: How much farther can you go in free space when you save these 3 dB of noise? :: About 41% :: 3% :: 100% :: 10% :: √2.
""", fixes="""
The noise figure is much too large :: You used dB in the Friis formula. Change to ratios with `10 ** (x / 10)`.
Only the first test is right :: Divide by the gain **before** the present part, so update `g` after `F`.
`best` misses the lowest value :: Try all orders, not only the one sorted by noise figure.
""", sol='''
function cascade(parts) {
  let g = 1, F = 1;
  for (const p of parts) {
    F += (10 ** (p.nf / 10) - 1) / g;
    g *= 10 ** (p.g / 10);
  }
  return { g: 10 * Math.log10(g), nf: 10 * Math.log10(F) };
}

function sensitivity(B, nf, snr) {
  return -174 + 10 * Math.log10(B) + nf + snr;
}

function best(parts) {
  if (parts.length < 2) return cascade(parts).nf;
  const orders = l => l.length < 2 ? [l] :
    l.flatMap((x, i) => orders([...l.slice(0, i), ...l.slice(i + 1)]).map(r => [x, ...r]));
  return Math.min(...orders(parts).map(o => cascade(o).nf));
}
''', more="Take real parts from a catalog (LNA, band filter, coax, mixer) and find the order that also survives a strong signal of −20 dBm.")

lab(2, "Tower height over real ground", tool=P, tested=T,
goal="Write a small link planner: received level, Fresnel clearance over a terrain profile, and the lowest tower that works.",
hand=r"""
A 5.8 GHz link has 12 km, 23 dBm, two antennas with 23 dBi and 2 dB of cable loss in total.
$ L=92.45+20\log_{10}12+20\log_{10}5.8
Compute the received level. Then compute the radius of the first Fresnel zone and the earth bulge in the middle.""",
steps="""
1. Do the calculation by hand.
2. Write `level(k)` for a link `{ d, f, pt, gt, gr, loss }` in km, GHz and dB.
3. Write `needed(x, d, f)`: how many meters must be free below the ray at x km: 0.6 times the Fresnel radius plus the earth bulge x(d − x)/17.
4. Write `clear(profile, f, hA, hB)`. The profile is a list of `[x, ground + trees]` in km and m. The first and last points are the towers. Return the smallest reserve: height of the ray − ground − needed.
5. Write `tower(profile, f)`: the lowest equal height of both towers in whole meters, so that the reserve is at least 0. Try up to 120 m, and return `null` if nothing works.
6. Run the tests. Look at the plot: where is the critical point?""",
code=dict(intro="The ray is a straight line from `ground_A + hA` to `ground_B + hB`. At the towers, `needed` is 0, so you can skip these two points.", start='''
function level(k) {
  const L = 92.45 + 20 * Math.log10(k.d) + 20 * Math.log10(k.f);
  return k.pt - L;                 // TODO: gains and losses
}

function needed(x, d, f) {
  return 0;                        // TODO: 0.6 r + bulge
}

function clear(profile, f, hA, hB) {
  const d = profile[profile.length - 1][0];
  // TODO: smallest reserve of all points between the towers
  return 0;
}

function tower(profile, f) {
  // TODO: h = 1, 2, 3, ... 120
  return null;
}
''', test=r'''
const t = (n, a, b, w) => test(n, near(a, b, w || 1e-4), "you got " + show(a) + ", expected " + show(b));
t("level of the hand example", level({ d: 12, f: 5.8, pt: 23, gt: 23, gr: 23, loss: 2 }), -62.30218479); t("another level", level({ d: 30, f: 7, pt: 30, gt: 36.3, gr: 36.3, loss: 4 }), 98.6 - (92.45 + 20 * Math.log10(210)));
const nd = (x, d, f) => .6 * 17.3 * Math.sqrt(x * (d - x) / (f * d)) + x * (d - x) / 17;
t("needed height in the middle of 12 km", needed(6, 12, 5.8), nd(6, 12, 5.8)); t("needed height at 3 km of 30 km, 7 GHz", needed(3, 30, 7), nd(3, 30, 7));
const p1 = [[0, 20], [2, 25], [4, 38], [6, 41], [8, 30], [10, 22], [12, 18]], p2 = [[0, 120], [5, 60], [11, 96], [16, 70], [22, 88], [25, 105]], p3 = [[0, 5], [10, 250], [20, 5]];
const cl = (p, f, a, b) => { const d = p.at(-1)[0], A = p[0][1] + a, B = p.at(-1)[1] + b; return Math.min(...p.slice(1, -1).map(([x, g]) => A + (B - A) * x / d - g - nd(x, d, f))); }, tw = (p, f) => { for (let h = 1; h <= 120; h++) if (cl(p, f, h, h) >= 0) return h; return null; };
t("reserve with two towers of 30 m", clear(p1, 5.8, 30, 30), cl(p1, 5.8, 30, 30)); t("reserve with 40 m and 15 m", clear(p2, 7, 40, 15), cl(p2, 7, 40, 15));
for (const [n, p, f] of [["12 km with a low hill", p1, 5.8], ["25 km with two ridges", p2, 7], ["a mountain of 250 m", p3, 7]]) { const g = tower(p, f), w = tw(p, f); test("lowest tower: " + n, g === w, "you got " + show(g) + ", expected " + show(w)); }
const h = tower(p1, 5.8) || 30, A = p1[0][1] + h, B = p1.at(-1)[1] + h; plot({ x: p1.map(q => q[0]), y: p1.map(([x, g]) => A + (B - A) * x / 12 - g - nd(x, 12, 5.8)), xl: "km; line: reserve in m above the needed clearance" });
'''),
checks=r"""
num :: Received level of the hand example :: -62.3 :: 0.5 :: dBm :: 23 + 46 − 2 − 129.3. :: L = 92.45 + 21.58 + 15.27.
num :: Fresnel radius in the middle (12 km, 5.8 GHz) :: 12.4 :: 2 :: m :: 17.3√(36/69.6). :: d₁ = d₂ = 6 km.
num :: Earth bulge in the middle :: 2.12 :: 2 :: m :: 6 · 6/17. :: k = 4/3.
num :: Lowest towers for the 12 km link in the test :: 32 :: 1 :: m :: The hill at 6 km decides. :: Read the message of the test.
mc :: The owner of the hill cuts the trees, and the ground is 8 m lower there. What happens to the towers? :: They can be lower, until another point decides :: They stay always :: They must be higher :: The frequency must change :: The critical point moves.
""", fixes="""
The level is about 60 dB wrong :: f in GHz and d in km belong to 92.45.
The reserve is too large :: Take the smallest value of all points, not the one in the middle.
The tower is 1 m too high or too low :: Start with 1 and stop at the first height with a reserve of 0 or more.
""", sol='''
function level(k) {
  const L = 92.45 + 20 * Math.log10(k.d) + 20 * Math.log10(k.f);
  return k.pt + k.gt + k.gr - L - k.loss;
}

function needed(x, d, f) {
  const r = 17.3 * Math.sqrt(x * (d - x) / (f * d));
  return 0.6 * r + x * (d - x) / 17;
}

function clear(profile, f, hA, hB) {
  const n = profile.length - 1, d = profile[n][0];
  const A = profile[0][1] + hA, B = profile[n][1] + hB;
  let worst = Infinity;
  for (let i = 1; i < n; i++) {
    const [x, g] = profile[i];
    const ray = A + (B - A) * x / d;
    worst = Math.min(worst, ray - g - needed(x, d, f));
  }
  return worst;
}

function tower(profile, f) {
  for (let h = 1; h <= 120; h++) if (clear(profile, f, h, h) >= 0) return h;
  return null;
}
''', more="Read the profile of a real path near your home from a map tool with terrain heights. Add 10 m for trees, and compare your tower with a free link planner.")

lab(3, "Send bits through noise", tool="In the page, Octave", tested="Tested in the page and in Octave 8.4", time="60 min", links=OC, files={"ber.m": pathlib.Path(__file__).with_name("acom_ber.m").read_text()},
goal="Write the modulator and the receiver for QPSK and 16-QAM. Then count the wrong bits, and compare them with the theory.",
hand=r"""
QPSK has an energy of 1 for each symbol. \(E_b/N_0\) is 7 dB. With k bits in a symbol, the noise on one axis has the standard deviation
$ \sigma=\sqrt{\frac{1}{2k\,10^{(E_b/N_0)/10}}}
Compute σ for k = 2. Then compute the BER with \(Q(\sqrt{2E_b/N_0})\) and Q(3.17) = 7.7 × 10⁻⁴.""",
steps="""
1. Compute σ and the BER by hand.
2. Write `axis(bits)`: one bit gives −1 or +1 (0 → −1). Two bits give −3, −1, +1, +3 in **Gray** order: 00, 01, 11, 10. No scale here.
3. Write `slice(v, m)`: the other way. It gets a value with noise and returns `m` bits (1 or 2).
4. Write `sigma(M, dB)` with the formula above.
5. Run the tests. The page sends 200,000 bits for each point.
6. Compare the two curves: how many dB more does 16-QAM need at a BER of 10⁻³?
7. If you have Octave: download `ber.m`, run it, and compare.""",
code=dict(intro="The page scales the values: it divides by √2 for QPSK and by √10 for 16-QAM, adds the noise, and multiplies back before it calls `slice`.", start='''
function axis(bits) {
  if (bits.length === 1) return bits[0] ? 1 : -1;
  // TODO: 00 -> -3, 01 -> -1, 11 -> 1, 10 -> 3
  return 0;
}

function slice(v, m) {
  if (m === 1) return [v > 0 ? 1 : 0];
  // TODO: limits at -2, 0 and 2
  return [0, 0];
}

function sigma(M, dB) {
  const k = Math.log2(M);
  return 0.1;                       // TODO
}
''', test=r'''
let s0 = 12345; const rnd = () => { s0 = (s0 + 0x6D2B79F5) | 0; let t = Math.imul(s0 ^ s0 >>> 15, 1 | s0); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, gs = () => Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd());
const Qf = x => { const z = x / Math.SQRT2, t = 1 / (1 + .5 * z); return .5 * t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (.37409196 + t * (.09678418 + t * (-.18628806 + t * (.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-.82215223 + t * .17087277))))))))); };
const th = (M, g) => { const k = Math.log2(M); return 4 / k * (1 - 1 / Math.sqrt(M)) * Qf(Math.sqrt(3 * k / (M - 1) * 10 ** (g / 10))); };
const J = JSON.stringify; test("one bit: −1 and +1", axis([0]) === -1 && axis([1]) === 1, "you got " + show([axis([0]), axis([1])]));
const G = [[0, 0], [0, 1], [1, 1], [1, 0]]; test("two bits in Gray order: −3, −1, 1, 3", J(G.map(b => axis(b))) === "[-3,-1,1,3]", "you got " + J(G.map(b => axis(b))));
test("slice gives the bits back, also with a little noise", G.every((b, i) => [-.8, 0, .8].every(n => J(slice(-3 + 2 * i + n, 2)) === J(b))), "for 3.8 you got " + J(slice(3.8, 2)));
test("sigma for QPSK at 7 dB", near(sigma(4, 7), .22334, 1e-3), "you got " + show(sigma(4, 7))); test("sigma for 16-QAM at 10 dB", near(sigma(16, 10), .1118034, 1e-3), "you got " + show(sigma(16, 10)));
const run = (M, g) => { const m = Math.log2(M) / 2, c = M === 4 ? Math.SQRT2 : Math.sqrt(10), s = sigma(M, g); let e = 0; const n = 2e5; for (let i = 0; i < n; i += m) { const b = []; for (let j = 0; j < m; j++) b.push(rnd() > .5 ? 1 : 0); const d = slice((axis(b) / c + s * gs()) * c, m); for (let j = 0; j < m; j++) e += d[j] !== b[j]; } return e / n; };
const out = {}; for (const [M, L] of [[4, [2, 4, 6, 7]], [16, [4, 6, 8, 10]]]) for (const g of L) { const r = run(M, g), w = th(M, g); out[M + "_" + g] = r; test((M === 4 ? "QPSK" : "16-QAM") + " at " + g + " dB", Math.abs(r / w - 1) < .2, "measured " + r.toExponential(2) + ", theory " + w.toExponential(2)); }
const X = [4, 5, 6, 7, 8, 9, 10]; plot({ x: X, y: X.map(g => Math.log10(Math.max(run(16, g), 1e-5))), xl: "Eb/N0 in dB; line: exponent of the BER of 16-QAM (−3 means 10⁻³)" });
'''),
checks=r"""
num :: σ for QPSK at 7 dB :: 0.223 :: 2 ::  :: √(1/(4 · 5.012)). :: 10^0.7 = 5.012.
num :: BER of QPSK at 7 dB in units of 10⁻⁴ :: 7.7 :: 6 ::  :: Q(√(2 · 5.012)) = Q(3.17). :: Read the theory value in the test.
rng :: How many dB more does 16-QAM need than QPSK at a BER of 10⁻³? :: 3.4 :: 4.3 :: dB :: QPSK needs 6.8 dB, 16-QAM 10.5 dB. :: Look for the same BER in both rows.
mc :: You send only 1000 bits at 7 dB. What do you see? :: 0, 1 or 2 errors: far too few for a result :: Exactly 7.7 · 10⁻⁴ :: Always 0 :: 77 errors :: Count at least 100 errors.
""", fixes="""
16-QAM has two times too many errors :: The order is not Gray. Neighbors must differ in one bit.
All values are too good or too bad :: Look at `sigma`: k is the number of bits in a **symbol**, and there is a 2 for the two axes.
The second bit is wrong at the edges :: The second bit is 1 when |v| < 2.
""", sol='''
function axis(bits) {
  if (bits.length === 1) return bits[0] ? 1 : -1;
  const [a, b] = bits;
  return (a ? 1 : -1) * (b ? 1 : 3);
}

function slice(v, m) {
  if (m === 1) return [v > 0 ? 1 : 0];
  return [v > 0 ? 1 : 0, Math.abs(v) < 2 ? 1 : 0];
}

function sigma(M, dB) {
  const k = Math.log2(M);
  return Math.sqrt(1 / (2 * k * 10 ** (dB / 10)));
}
''', more="Add 64-QAM in the Octave file. Or send every bit three times and take the majority: is it better at the same energy for each **user** bit?")

lab(4, "Cells for a town", tool=P, tested=T,
goal="Plan a mobile network for a town: reuse, channels, traffic and the number of sites.",
hand=r"""
The system needs C/I = 12 dB, and the path loss exponent is 4. For cluster size N:
$ \frac CI=\frac{(\sqrt{3N})^4}{6}
Compute C/I in dB for N = 3 and N = 4. Which one do you take? Then: 62 carriers with 8 time slots are divided over the cluster. How many channels has one cell?""",
steps="""
1. Do the calculation by hand.
2. Write `cluster(ci, n)`: the smallest size of the list 1, 3, 4, 7, 9, 12 that gives at least `ci` dB. Return `null` if none is enough.
3. Write `erlangB(n, A)`. Use the loop: B = 1, then for k = 1 to n: B = A·B/(k + A·B).
4. Write `traffic(n, b)`: the largest traffic for a blocking of at most b. Cut the interval in half 60 times.
5. Write `sites(town)` for `{ area, radius, users, erl, channels, block }`. Coverage: area/(2.6·radius²). Capacity: users·erl/traffic. Return the larger one, rounded up.
6. Run the tests. For which town does the radius not matter?""",
code=dict(intro="Why the loop and not factorials? 170! is already near the limit of a computer number.", start='''
function cluster(ci, n) {
  for (const N of [1, 3, 4, 7, 9, 12]) {
    // TODO
  }
  return null;
}

function erlangB(n, A) {
  let B = 1;
  // TODO
  return B;
}

function traffic(n, b) {
  let lo = 0, hi = 2 * n;
  // TODO: 60 times: middle, test, keep one half
  return lo;
}

function sites(t) {
  return Math.ceil(t.area / (2.6 * t.radius ** 2));   // TODO: capacity
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b));
t("cluster for 12 dB, exponent 4", cluster(12, 4), 4); t("cluster for 18 dB, exponent 4", cluster(18, 4), 7); t("cluster for 9 dB, exponent 4", cluster(9, 4), 3); t("cluster for 30 dB, exponent 3: impossible", cluster(30, 3), null);
t("Erlang B: 2 Erl, 4 channels", erlangB(4, 2), .0952380952, 1e-5); t("Erlang B: 100 Erl, 120 channels", erlangB(120, 100), .00569366, 2e-2);
t("traffic of 7 channels at 2%", traffic(7, .02), 2.9354, 1e-3); t("traffic of 30 channels at 2%", traffic(30, .02), 21.932, 1e-3);
const eb = (n, A) => { let B = 1; for (let k = 1; k <= n; k++) B = A * B / (k + A * B); return B; }, tr = (n, b) => { let l = 0, h = 2 * n; for (let i = 0; i < 60; i++) { const m = (l + h) / 2; eb(n, m) <= b ? l = m : h = m; } return l; };
for (const [n, o] of [["wide farm land", { area: 900, radius: 6, users: 9000, erl: .02, channels: 120, block: .02 }], ["dense town", { area: 40, radius: 2, users: 90000, erl: .02, channels: 120, block: .02 }], ["festival with small cells", { area: 1, radius: .5, users: 30000, erl: .05, channels: 56, block: .05 }]]) t("sites: " + n, sites(o), Math.ceil(Math.max(o.area / (2.6 * o.radius ** 2), o.users * o.erl / tr(o.channels, o.block))));
const X = [5, 10, 15, 20, 30, 40, 60, 80, 100, 120]; plot({ x: X, y: X.map(n => traffic(n, .02) / n), xl: "channels in the group; line: traffic for each channel at 2% blocking" });
'''),
checks=r"""
num :: C/I for N = 3 :: 11.3 :: 1 :: dB :: 81/6 = 13.5. :: √9 = 3.
num :: C/I for N = 4 :: 13.8 :: 1 :: dB :: 144/6 = 24. :: (√12)⁴ = 144.
num :: Channels in one cell with N = 4 :: 120 :: 0.5 ::  :: ⌊62/4⌋ = 15 carriers with 8 slots. :: Round the carriers down.
num :: Largest traffic of these 120 channels at 2% blocking :: 107.4 :: 1 :: Erl :: Bisection with Erlang B. :: Call `traffic(120, 0.02)`.
mc :: The plot shows more traffic for each channel in a large group. What do you learn? :: One large group is better than many small groups :: Small groups are better :: The size does not matter :: Blocking is always 2% :: Trunking gain.
""", fixes="""
C/I is negative or huge :: Use the ratio first, and make dB at the end.
`traffic` returns 0 or 2n :: When the blocking is small enough, move `lo`. Otherwise move `hi`.
One site too few :: Round up at the very end, and take the larger of the two numbers.
""", sol='''
function cluster(ci, n) {
  for (const N of [1, 3, 4, 7, 9, 12]) {
    const x = Math.sqrt(3 * N) ** n / 6;
    if (10 * Math.log10(x) >= ci) return N;
  }
  return null;
}

function erlangB(n, A) {
  let B = 1;
  for (let k = 1; k <= n; k++) B = A * B / (k + A * B);
  return B;
}

function traffic(n, b) {
  let lo = 0, hi = 2 * n;
  for (let i = 0; i < 60; i++) {
    const m = (lo + hi) / 2;
    if (erlangB(n, m) <= b) lo = m; else hi = m;
  }
  return lo;
}

function sites(t) {
  const cover = t.area / (2.6 * t.radius ** 2);
  const load = t.users * t.erl / traffic(t.channels, t.block);
  return Math.ceil(Math.max(cover, load));
}
''', more="Do it for your own town: area and population from the city page, 30% of the people as customers. Then plan for data: 2 Mbit/s for each active user.")

lab(5, "Satellite station: point, compute, choose", tool=P, tested=T,
goal="Compute where the dish looks, how good the signal is, and which is the smallest dish that still works in the rain.",
hand=r"""
Manila has a latitude of 14.6° and a longitude of 121.0° east. The satellite stands at 134° east.
$ \cos\gamma=\cos14.6^\circ\cos13^\circ
$ \tan E=\frac{\cos\gamma-0.1513}{\sin\gamma}
Compute the elevation E.""",
steps="""
1. Compute E by hand.
2. Write `elevation(lat, dLon)` in degrees.
3. Write `distance(lat, dLon)` in km with r = 42164 and R = 6378.
4. Write `cn(s)` for `{ eirp, gt, d, f, extra, B }`: C/N in dB, with d in km, f in GHz, B in Hz.
5. Write `dish(s)`: the smallest dish of the list 0.6, 0.75, 0.9, 1.2, 1.8, 2.4 m. G/T = 17.8 + 20 log D + 20 log f − 10 log T. The rain takes `s.rain` dB **and** raises the noise temperature by 290(1 − 10^(−rain/10)) K.
6. The C/N in the rain must be at least `s.need`. Return `null` if no dish is enough.
7. Run the tests. How many dB does 6 dB of rain cost in total?""",
code=dict(intro="`rad` and `deg` are given. The object `s` in `dish` has: eirp, d, f, B, T (clear sky), rain, need.", start='''
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

function elevation(lat, dLon) {
  const cg = Math.cos(rad(lat)) * Math.cos(rad(dLon));
  return 45;                        // TODO
}

function distance(lat, dLon) {
  return 35786;                     // TODO: cosine rule
}

function cn(s) {
  const L = 92.45 + 20 * Math.log10(s.d) + 20 * Math.log10(s.f);
  return 0;                         // TODO
}

function dish(s) {
  for (const D of [0.6, 0.75, 0.9, 1.2, 1.8, 2.4]) {
    // TODO: G/T in the rain, then cn() >= s.need
  }
  return null;
}
''', test=r'''
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b)), R = Math.PI / 180;
const el = (a, l) => { const c = Math.cos(a * R) * Math.cos(l * R); return Math.atan2(c - .1513, Math.sqrt(1 - c * c)) / R; }, ds = (a, l) => Math.sqrt(42164 ** 2 + 6378 ** 2 - 2 * 42164 * 6378 * Math.cos(a * R) * Math.cos(l * R)), c_ = s => s.eirp + s.gt - (92.45 + 20 * Math.log10(s.d * s.f)) - s.extra + 228.6 - 10 * Math.log10(s.B);
t("elevation: Manila to 134° east", elevation(14.6, 13), el(14.6, 13), 1e-4); t("elevation: latitude 52°, 23° away", elevation(52, 23), el(52, 23), 1e-4); t("elevation below the horizon is negative", elevation(10, 85), el(10, 85), 1e-4);
t("distance: Manila to 134° east", distance(14.6, 13), ds(14.6, 13), 1e-6); t("distance: straight above", distance(0, 0), 35786, 1e-6);
const S = { eirp: 50, gt: 15, d: 36500, f: 12, extra: 1, B: 36e6 }; t("C/N in 36 MHz", cn(S), c_(S), 1e-5);
const D = s => { for (const D of [.6, .75, .9, 1.2, 1.8, 2.4]) { const T = s.T + 290 * (1 - 10 ** (-s.rain / 10)), gt = 17.8 + 20 * Math.log10(D * s.f) - 10 * Math.log10(T); if (c_({ ...s, gt, extra: s.rain }) >= s.need) return D; } return null; };
const Z = { eirp: 52, d: 36500, f: 12, B: 36e6, T: 130, rain: 0, need: 10 }; for (const [n, o] of [["clear sky", {}], ["6 dB of rain", { rain: 6 }], ["10 dB of rain", { rain: 10 }], ["weak satellite, 10 dB of rain", { eirp: 44, rain: 10 }]]) { const s = { ...Z, ...o }; t("smallest dish: " + n, dish({ ...s }), D(s)); }
const X = [0, 1, 2, 3, 4, 6, 8, 10]; plot({ x: X, y: X.map(r => { const T = 130 + 290 * (1 - 10 ** (-r / 10)); return r + 10 * Math.log10(T / 130); }), xl: "rain fade in dB; line: total loss of C/N with the extra noise in dB" });
'''),
checks=r"""
num :: Elevation from Manila to 134° east :: 67.18 :: 1 :: ° :: cos γ = 0.9429, γ = 19.45°. :: tan E = 0.7916/0.333.
num :: Distance to this satellite :: 36212.5 :: 0.3 :: km :: Cosine rule. :: Longer than 35,786 km.
num :: Total loss of C/N when the rain fade is 6 dB (T = 130 K) :: 10.27 :: 2 :: dB :: The noise grows from 130 K to 347 K. :: 6 + 10 log(347/130).
mc :: Your dish has the right elevation, but there is no signal at all. The compass shows the right azimuth. What do you check? :: Metal near the compass and the magnetic deviation :: The color of the dish :: The rain rate of last year :: The number of users :: Then turn slowly by ±15°.
""", fixes="""
The elevation is 90° too large or strange :: Use `Math.atan2(cg - 0.1513, Math.sin(g))`, and change to degrees at the end.
C/N is about 60 dB wrong :: B is in Hz.
The dish is one step too small :: The rain also adds noise. Use the new temperature.
""", sol='''
const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;

function elevation(lat, dLon) {
  const cg = Math.cos(rad(lat)) * Math.cos(rad(dLon));
  return deg(Math.atan2(cg - 0.1513, Math.sin(Math.acos(cg))));
}

function distance(lat, dLon) {
  const cg = Math.cos(rad(lat)) * Math.cos(rad(dLon));
  return Math.sqrt(42164 ** 2 + 6378 ** 2 - 2 * 42164 * 6378 * cg);
}

function cn(s) {
  const L = 92.45 + 20 * Math.log10(s.d) + 20 * Math.log10(s.f);
  return s.eirp + s.gt - L - s.extra + 228.6 - 10 * Math.log10(s.B);
}

function dish(s) {
  for (const D of [0.6, 0.75, 0.9, 1.2, 1.8, 2.4]) {
    const T = s.T + 290 * (1 - 10 ** (-s.rain / 10));
    const gt = 17.8 + 20 * Math.log10(D) + 20 * Math.log10(s.f) - 10 * Math.log10(T);
    if (cn({ eirp: s.eirp, gt, d: s.d, f: s.f, extra: s.rain, B: s.B }) >= s.need) return D;
  }
  return null;
}
''', more="Find a satellite dish near you, measure its elevation with a phone app, and compute which orbit position fits.")

lab(6, "Choose the optical module", tool=P, tested=T,
goal="Check a fiber link for power, overload and dispersion. Then let your program choose the cheapest module that works.",
hand=r"""
A 40 km link at 1550 nm has 0.2 dB/km, 4 connectors of 0.5 dB and 10 splices of 0.1 dB. The laser gives +1 dBm. The receiver needs −16 dBm, and the margin is 3 dB.
Compute the received power, the reserve after the margin, and the dispersion with D = 17 ps/(nm·km) and a line width of 0.1 nm.""",
steps="""
1. Do the calculation by hand.
2. Write `loss(k, nm)` for a link `{ km, conn, splice }`: 0.35 dB/km at 1310 nm, 0.20 dB/km at 1550 nm, 0.5 dB for each connector, 0.1 dB for each splice.
3. Write `check(k, m)` for a module `{ nm, tx, sens, max, width, gbps }`. Return one of these texts, tested in this order: `"too weak"` (level − 3 dB below `sens`), `"too strong"` (level above `max`), `"dispersion"`, `"ok"`.
4. Dispersion: D = 0 at 1310 nm and 17 at 1550 nm. The spread D·km·width must be at most 0.25 of a bit: 250/gbps in ps.
5. Write `choose(k, list)`: the cheapest module with `"ok"`, or `null`.
6. Run the tests. Why is the 80 km module wrong for a short link?""",
code=dict(intro="A module also has `name` and `price`. For the overload test, use the level **without** the margin.", start='''
function loss(k, nm) {
  const a = nm === 1310 ? 0.35 : 0.20;
  return a * k.km;                  // TODO: connectors, splices
}

function check(k, m) {
  const rx = m.tx - loss(k, m.nm);
  // TODO: "too weak", "too strong", "dispersion"
  return "ok";
}

function choose(k, list) {
  return list[0].name;              // TODO
}
''', test=r'''
const M = [{ name: "SR10", nm: 1310, tx: -5, sens: -14, max: .5, width: .5, gbps: 10, price: 40 }, { name: "ER40", nm: 1550, tx: 1, sens: -16, max: -1, width: .1, gbps: 10, price: 200 }, { name: "ZR80", nm: 1550, tx: 4, sens: -24, max: -7, width: .015, gbps: 10, price: 500 }, { name: "EX40", nm: 1310, tx: 2, sens: -19, max: -3, width: .3, gbps: 10, price: 260 }], L = (km, conn, splice) => ({ km, conn, splice });
const t = (n, a, b, w) => test(n, w ? near(a, b, w) : a === b, "you got " + show(a) + ", expected " + show(b));
t("loss of the hand example", loss(L(40, 4, 10), 1550), 11, 1e-6); t("loss at 1310 nm", loss(L(10, 2, 3), 1310), 4.8, 1e-6);
t("10 km with SR10", check(L(10, 2, 3), M[0]), "ok"); t("25 km with SR10", check(L(25, 2, 6), M[0]), "too weak"); t("2 km with ZR80", check(L(2, 2, 0), M[2]), "too strong"); t("40 km with ER40", check(L(40, 4, 10), M[1]), "dispersion"); t("70 km with ZR80", check(L(70, 4, 15), M[2]), "ok");
for (const [k, w] of [[L(8, 2, 2), "SR10"], [L(14, 2, 4), "ER40"], [L(36, 2, 8), "EX40"], [L(75, 4, 12), "ZR80"], [L(140, 4, 30), null]]) t("module for " + k.km + " km", choose(k, M.slice()), w);
const X = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110]; plot({ x: X, y: X.map(k => M[2].tx - loss(L(k, 2, Math.round(k / 5)), 1550) - 3 - M[2].sens), xl: "km; line: reserve of the ZR80 module after the margin in dB" });
'''),
checks=r"""
num :: Received power of the hand example :: -10 :: 1 :: dBm :: 1 − 8 − 2 − 1. :: Fiber 8 dB, connectors 2 dB, splices 1 dB.
num :: Reserve after the margin of 3 dB :: 3 :: 1 :: dB :: −10 − 3 + 16. :: Level − margin − sensitivity.
num :: Spread of the pulses over 40 km :: 68 :: 1 :: ps :: 17 · 40 · 0.1. :: Limit for 10 Gbit/s: 25 ps.
mc :: You have only ZR80 modules for a 2 km link. What do you do? :: Add an attenuator of 10 dB :: Make the fiber longer in the ground :: Bend the fiber :: Use a dirty connector :: Fixed attenuator at the receiver.
mc :: The 40 km link with ER40 has enough power. Why does it fail? :: The source is too wide: dispersion :: Too many connectors :: Overload :: The splices are too good :: 68 ps against 25 ps.
""", fixes="""
"too weak" never appears :: Subtract the margin before you compare with `sens`.
The order of the texts is wrong :: Test weak, strong, dispersion, ok, and return at once.
14 km gives no module :: At 1310 nm, D is 0, so there is no dispersion limit. At 1550 nm the ER40 has 23.8 ps, just below 25 ps.
""", sol='''
function loss(k, nm) {
  const a = nm === 1310 ? 0.35 : 0.20;
  return a * k.km + 0.5 * k.conn + 0.1 * k.splice;
}

function check(k, m) {
  const rx = m.tx - loss(k, m.nm);
  if (rx - 3 < m.sens) return "too weak";
  if (rx > m.max) return "too strong";
  const D = m.nm === 1310 ? 0 : 17;
  if (D * k.km * m.width > 250 / m.gbps) return "dispersion";
  return "ok";
}

function choose(k, list) {
  const good = list.filter(m => check(k, m) === "ok");
  good.sort((a, b) => a.price - b.price);
  return good.length ? good[0].name : null;
}
''', more="The modules here are invented. Put the data sheets of three real SFP+ modules (LR, ER, ZR) in the list, and test them for your campus.")

lab(7, "Count calls and waiting time", tool=P, tested=T,
goal="Simulate a group of lines and a help desk. Compare your simulation with Erlang B and Erlang C.",
hand=r"""
120 calls arrive in one hour. Each one lasts 150 s on average.
$ A=\frac{120(150)}{3600}
Compute the traffic. Then use the table: with 5 Erl, the blocking is 1.84% for 10 lines, 3.75% for 9 lines and 7.0% for 8 lines. How many lines do you need for 2%?""",
steps="""
1. Do the calculation by hand.
2. Write `lost(calls, n)`. A call is `[start, length]` in seconds, sorted by the start. A call is lost if all n lines are busy. Return the part of lost calls (0 to 1). **Tip:** keep a list with the end time of each line.
3. A line is free when its end time is ≤ the start of the new call.
4. Write `wait(calls, n)`: now nobody is lost. Each call takes the line that is free first, and waits until then. Return the mean waiting time of all calls.
5. Run the tests. The page makes 60,000 random calls.
6. Compare 10 lines with "lost" and with "wait". Which one is better for a hospital, and which one for a radio channel?""",
code=dict(intro="`new Array(n).fill(0)` makes a list of n end times. `Math.min(...list)` finds the earliest one, and `list.indexOf(x)` its place.", start='''
function lost(calls, n) {
  const end = new Array(n).fill(0);
  let bad = 0;
  for (const [t, h] of calls) {
    // TODO: find a free line, or count a lost call
  }
  return bad / calls.length;
}

function wait(calls, n) {
  const end = new Array(n).fill(0);
  let sum = 0;
  for (const [t, h] of calls) {
    // TODO: earliest line, waiting time, new end
  }
  return sum / calls.length;
}
''', test=r'''
const t = (n, a, b, w) => test(n, near(a, b, w || 1e-9), "you got " + show(a) + ", expected " + show(b));
const E = [[0, 10], [2, 10], [5, 10], [10, 5], [13, 4], [14, 9]]; t("small example, 2 lines: lost calls", lost(E, 2), 1 / 3); t("small example, 3 lines: lost calls", lost(E, 3), 1 / 6); t("small example, 1 line: lost calls", lost(E, 1), 4 / 6);
t("small example, 2 lines: mean wait", wait(E, 2), (() => { const e = [0, 0]; let s = 0; for (const [a, h] of E) { const m = Math.min(...e), i = e.indexOf(m), b = Math.max(a, m); s += b - a; e[i] = b + h; } return s / 6; })()); t("small example, 1 line: mean wait", wait(E, 1), 15);
let s0 = 777; const rnd = () => { s0 = (s0 + 0x6D2B79F5) | 0; let t = Math.imul(s0 ^ s0 >>> 15, 1 | s0); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, mk = (A, h, N) => { let x = 0; const L = []; for (let i = 0; i < N; i++) { x += -Math.log(1 - rnd()) * h / A; L.push([x, -Math.log(1 - rnd()) * h]); } return L; };
const eb = (n, A) => { let B = 1; for (let k = 1; k <= n; k++) B = A * B / (k + A * B); return B; }, C = mk(5, 150, 60000);
for (const n of [6, 8, 10]) { const g = lost(C, n), w = eb(n, 5); test("5 Erl, " + n + " lines: near Erlang B", Math.abs(g / w - 1) < .12, "simulated " + (g * 100).toFixed(2) + "%, theory " + (w * 100).toFixed(2) + "%"); }
for (const n of [6, 7, 8]) { const g = wait(C, n), b = eb(n, 5), c = b / (1 - 5 / n * (1 - b)), w = c * 150 / (n - 5); test("5 Erl, " + n + " agents: near Erlang C", Math.abs(g / w - 1) < .25, "simulated " + g.toFixed(1) + " s, theory " + w.toFixed(1) + " s"); }
const X = [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]; plot({ x: X, y: X.map(n => lost(C, n) * 100), xl: "lines; line: lost calls in % for 5 Erl" });
'''),
checks=r"""
num :: Traffic of the hand example :: 5 :: 0.5 :: Erl :: 18,000/3600. :: Calls times length, in hours.
num :: Lines for 2% blocking :: 10 :: 0.5 ::  :: 1.84% is the first value below 2%. :: 9 lines still lose 3.75%.
rng :: Mean waiting time with 6 agents from your simulation :: 70 :: 110 :: s :: Theory: 88 s. :: Read the message of the test.
mc :: With 7 agents in place of 6, the mean wait falls from 88 s to about 24 s. Why so much? :: Near the limit of 5 Erl, the queue reacts very strongly :: The calls are shorter :: Half of the calls are lost :: The formula is wrong :: Load 83% against 71%.
""", fixes="""
The small example is wrong with `lost` :: A line that ends at 10 is free for a call that starts at 10. Use `<=`.
The waiting time is negative :: The start of the service is `Math.max(t, earliest)`.
`wait` is much too large :: Write the new end time to the line that you took, not to line 0.
""", sol='''
function lost(calls, n) {
  const end = new Array(n).fill(0);
  let bad = 0;
  for (const [t, h] of calls) {
    const i = end.findIndex(e => e <= t);
    if (i < 0) bad++; else end[i] = t + h;
  }
  return bad / calls.length;
}

function wait(calls, n) {
  const end = new Array(n).fill(0);
  let sum = 0;
  for (const [t, h] of calls) {
    const first = Math.min(...end), i = end.indexOf(first);
    const start = Math.max(t, first);
    sum += start - t;
    end[i] = start + h;
  }
  return sum / calls.length;
}
''', more="Count the people at a canteen or a bank for 20 minutes: arrivals and service time. Then tell the owner how many counters he needs.")

lab(8, "Safe distance, power and time plan", tool=P, tested=T,
goal="Compute what the authorities and the site need: the safe distance from the antenna, the solar system and the project time.",
hand=r"""
A site has an EIRP of 2000 W at 1800 MHz. It needs 60 W all day, 2 days without sun, a 48 V lithium battery (80% usable), 4.5 h of sun and 70% efficiency.
$ S&=\frac{1800}{200}
$ r&=\sqrt{\frac{EIRP}{4\pi S}}
Compute r, the solar power and the battery.""",
steps="""
1. Do the calculation by hand.
2. Write `limit(f)`: the ICNIRP 2020 value for the public in W/m². f is in MHz: f/200 from 400 to 2000 MHz, and 10 above 2000 MHz.
3. Write `safe(antennas)`: several antennas `{ eirp, f }` stand at one place. Each one uses a part of the limit. With r² in common: r = √(Σ EIRP/(4π·limit)).
4. Write `solar(s)` for `{ p, days, v, dod, sun, eff }`. Return `{ pv, ah }` in W and Ah.
5. Write `project(tasks)`. A task is `{ name, days, after: [names] }`. Return the shortest total time. The list can have any order.
6. Run the tests.
7. Open the page of the NTC, and find the form for a microwave or radio station licence. Write down three things that it asks for.""",
code=dict(intro="For `project`: the end of a task is its own days plus the latest end of the tasks before it. A function that calls itself makes this short.", start='''
function limit(f) {
  return 10;                       // TODO: below 2000 MHz
}

function safe(antennas) {
  // TODO: sum of EIRP / (4 pi limit)
  return 0;
}

function solar(s) {
  const wh = s.p * 24;
  return { pv: 0, ah: 0 };         // TODO
}

function project(tasks) {
  // TODO: end(name) = days + latest end of the tasks before
  return tasks.reduce((a, t) => a + t.days, 0);
}
''', test=r'''
const t = (n, a, b, w) => test(n, near(a, b, w || 1e-6), "you got " + show(a) + ", expected " + show(b));
t("limit at 900 MHz", limit(900), 4.5); t("limit at 1800 MHz", limit(1800), 9); t("limit at 3500 MHz", limit(3500), 10);
t("safe distance of the hand example", safe([{ eirp: 2000, f: 1800 }]), Math.sqrt(2000 / (4 * Math.PI * 9))); t("three antennas at one place", safe([{ eirp: 1000, f: 900 }, { eirp: 2000, f: 1800 }, { eirp: 5000, f: 3500 }]), Math.sqrt((1000 / 4.5 + 2000 / 9 + 500) / (4 * Math.PI)));
const s = solar({ p: 60, days: 2, v: 48, dod: .8, sun: 4.5, eff: .7 }); t("solar power", s.pv, 1440 / 3.15); t("battery", s.ah, 75);
const q = (n, d, ...a) => ({ name: n, days: d, after: a }), A = [q("Survey", 2), q("Permits", 5, "Survey"), q("Design", 3, "Survey"), q("Parts", 4, "Design"), q("Build", 2, "Permits", "Parts"), q("Test", 1, "Build")];
t("project of the lesson", project(A), 12); t("the same list in another order", project(A.slice().reverse()), 12); t("permits need 9 weeks", project(A.map(x => x.name === "Permits" ? { ...x, days: 9 } : x)), 14); t("two chains without a common end", project([q("a", 3), q("b", 4, "a"), q("c", 6), q("d", 2, "c")]), 8);
'''),
checks=r"""
num :: Safe distance of the hand example :: 4.21 :: 1 :: m :: √(2000/(4π · 9)). :: S = 9 W/m².
num :: Solar power :: 457 :: 1 :: W :: 1440 Wh/(4.5 · 0.7). :: 60 W · 24 h = 1440 Wh.
num :: Battery :: 75 :: 1 :: Ah :: 2880 Wh/(48 · 0.8). :: Two days.
mc :: The permits now need 9 weeks in place of 5. The project was planned with 12 weeks. How long is it now? :: 14 weeks :: 16 weeks :: 12 weeks :: 9 weeks :: 2 weeks of slack are used first.
""", fixes="""
The distance for several antennas is wrong :: Add the parts under the root, not the distances.
"in another order" fails :: Do not go through the list once. Compute the end of a task from the ends of the tasks before it.
The battery is 128% too small :: Divide by the usable part (0.8).
""", sol='''
function limit(f) {
  return f < 2000 ? f / 200 : 10;
}

function safe(antennas) {
  let x = 0;
  for (const a of antennas) x += a.eirp / (4 * Math.PI * limit(a.f));
  return Math.sqrt(x);
}

function solar(s) {
  const wh = s.p * 24;
  return { pv: wh / (s.sun * s.eff), ah: wh * s.days / (s.v * s.dod) };
}

function project(tasks) {
  const end = name => {
    const t = tasks.find(x => x.name === name);
    return t.days + Math.max(0, ...t.after.map(end));
  };
  return Math.max(...tasks.map(t => end(t.name)));
}
''', more="Return the critical path too: the names of the tasks that decide the time.")

lab(9, "Final project: a radio link for an island", tool=P, time="6 to 10 hours", tested=T, project=True, m=8,
goal=r"""
An island needs internet by radio from the mainland. Write a program that finds the **cheapest** design that fulfills all requirements, and hand in a design report.
| Requirement | Value
| Data rate | given for each case, in one channel of 56 MHz, roll-off 0.2, code rate 0.9
| Clear path | 60% of the first Fresnel zone + earth bulge, at each point of the profile
| Fade margin | at least 25 dB
| Multipath | outage below 10⁻⁴ of the worst month, c = 4 over the sea
| Rain | margin also above the rain fade k·R^α·d_eff, with d_eff = d/(1 + d/d₀) and d₀ = 35·e^(−0.015R)
| Cost | radio + 2 dishes + 2 towers with ₱25,000 for each meter""",
hand=r"""
First case: 22 km, 7 GHz, 16-QAM. The radio gives 28 dBm and needs −72 dBm for 16-QAM. Take 1.2 m dishes and 2 dB of other losses.
$ G=17.8+20\log_{10}1.2+20\log_{10}7
Compute the level, the margin and the multipath outage. Is it below 10⁻⁴?""",
steps="""
1. Do the first case by hand with the formulas of Modules 2, 3 and 5.
2. Write a function for each rule: `rate(bits)`, `level(...)`, `outage(...)`, `rainFade(...)`, `clear(...)`. Use your code from Labs 2 and 5.
3. Write `design(c, radios, dishes)`. It tries every radio, modulation and dish. The tower is the lowest one for this frequency (5 to 80 m, both equal).
4. Throw away every design that breaks a rule. Keep the cheapest one. Return `{ radio, bits, dish, tower, cost }`, or `null`.
5. Run the tests. The page checks each rule of your design by itself and compares the price with the best one.
6. Change the rain rate from 80 to 120 mm/h. Which cases change, and why?
7. Write the report: requirements with test, path profile, budget table, outage in minutes, tower, power for the site, frequency plan, safe distance, cost, time plan, risks.
8. Give it to a friend. He must find the answer to "Why this dish?" in one minute.""",
code=dict(intro="A radio is `{ name, f, tx, sens: {2: ., 4: ., 6: ., 8: .}, k, a, price }`, where `sens[bits]` is the sensitivity in dBm for 2 to 8 bits in a symbol. A dish is `{ D, price }`. A case is `{ mbps, R, profile }`, with the profile as in Lab 2.", start='''
const CH = 56, ROLL = 0.2, CODE = 0.9, OTHER = 2, TOWER = 25000;

const rate = bits => 0;                       // TODO: Mbit/s in the channel

// TODO: level(), outage(), rainFade(), needed(), clear()

function design(c, radios, dishes) {
  const d = c.profile[c.profile.length - 1][0];
  let best = null;
  for (const r of radios) {
    // TODO: lowest tower for r.f (5 to 80 m), or skip this radio
    for (const bits of [2, 4, 6, 8]) {
      for (const q of dishes) {
        // TODO: test the rules, compute the cost, keep the cheapest
      }
    }
  }
  return best;
}
''', test=r'''
const RA = [{ name: "R7", f: 7, tx: 28, sens: { 2: -80, 4: -72, 6: -66, 8: -60 }, k: .00265, a: 1.312, price: 260000 }, { name: "R11", f: 11, tx: 25, sens: { 2: -80, 4: -72, 6: -66, 8: -60 }, k: .01731, a: 1.1617, price: 210000 }, { name: "R18", f: 18, tx: 22, sens: { 2: -80, 4: -72, 6: -66, 8: -60 }, k: .07708, a: 1.0025, price: 170000 }], DI = [{ D: .6, price: 20000 }, { D: .9, price: 35000 }, { D: 1.2, price: 60000 }, { D: 1.8, price: 140000 }, { D: 2.4, price: 260000 }];
const lg = x => 20 * Math.log10(x), nd = (x, d, f) => .6 * 17.3 * Math.sqrt(x * (d - x) / (f * d)) + x * (d - x) / 17, cl = (p, f, h) => { const d = p.at(-1)[0], A = p[0][1] + h, B = p.at(-1)[1] + h; return Math.min(...p.slice(1, -1).map(([x, g]) => A + (B - A) * x / d - g - nd(x, d, f))); };
const rules = (c, r, b, q, h) => { const d = c.profile.at(-1)[0], M = r.tx + 2 * (17.8 + lg(q.D) + lg(r.f)) - 92.45 - lg(d) - lg(r.f) - 2 - r.sens[b], e = []; if (56 / 1.2 * .9 * b < c.mbps) e.push("rate"); if (M < 25) e.push("fade margin " + M.toFixed(1) + " dB"); if (6e-7 * 4 * r.f * d ** 3 * 10 ** (-M / 10) >= 1e-4) e.push("multipath outage"); const F = r.k * c.R ** r.a * d / (1 + d / (35 * Math.exp(-.015 * c.R))); if (M < F) e.push("rain fade " + F.toFixed(1) + " dB"); if (h < 5) e.push("tower below 5 m"); if (cl(c.profile, r.f, h) < 0) e.push("Fresnel clearance"); return e; };
const cost = (r, q, h) => r.price + 2 * q.price + 2 * h * 25000, opt = c => { let b = null; for (const r of RA) for (let h = 5; h <= 80; h++) { if (cl(c.profile, r.f, h) < 0) continue; for (const n of [2, 4, 6, 8]) for (const q of DI) if (!rules(c, r, n, q, h).length) { const k = cost(r, q, h); if (!b || k < b.cost) b = { cost: k, s: r.name + ", " + n + " bits, " + q.D + " m, " + h + " m" }; } break; } return b; };
const sea = (d, a, b, w) => { const p = [[0, a]]; for (let x = 1; x < d; x++) p.push([x, w && x === w[0] ? w[1] : 0]); p.push([d, b]); return p; };
const K = [["22 km over the sea, 150 Mbit/s", { mbps: 150, R: 80, profile: sea(22, 30, 25) }], ["6 km, 300 Mbit/s", { mbps: 300, R: 80, profile: sea(6, 10, 8) }], ["12 km with a rock of 20 m, 80 Mbit/s", { mbps: 80, R: 80, profile: sea(12, 12, 15, [5, 20]) }], ["40 km from hill to hill, 80 Mbit/s", { mbps: 80, R: 80, profile: sea(40, 150, 120) }], ["9 km, 100 Mbit/s, 120 mm/h", { mbps: 100, R: 120, profile: sea(9, 20, 20) }]];
for (const [n, c] of K) { const g = design(JSON.parse(JSON.stringify(c)), RA, DI), o = opt(c), r = g && RA.find(x => x.name === g.radio), q = g && DI.find(x => x.D === g.dish);
  if (!g || !r || !q || !r.sens[g.bits]) { test(n + ": a complete design", false, "you got " + show(g) + ". Return { radio: name, bits, dish: D, tower, cost }"); continue; }
  const e = rules(c, r, g.bits, q, g.tower); test(n + ": all rules", !e.length, e.length ? "broken: " + e.join(", ") : g.radio + ", " + g.bits + " bits, " + g.dish + " m dishes, " + g.tower + " m towers"); test(n + ": lowest cost", near(g.cost, cost(r, q, g.tower), 1e-9) && !e.length && g.cost <= o.cost + 1, "₱" + Math.round(g.cost / 1000) + "k, best is ₱" + Math.round(o.cost / 1000) + "k"); }
const z = { mbps: 400, R: 80, profile: sea(10, 20, 20) }; test("400 Mbit/s is not possible in 56 MHz: null", design(z, RA, DI) === null, "you got " + show(design(z, RA, DI)));
'''),
checks=r"""
num :: Gain of a 1.2 m dish at 7 GHz :: 36.3 :: 0.5 :: dBi :: 17.8 + 1.58 + 16.9. :: Module 2.
num :: Fade margin of the first case (hand) :: 34.37 :: 1 :: dB :: Level − (−72 dBm). :: 28 + 72.6 − 136.2 − 2 = level.
num :: Multipath outage of the first case, in units of 10⁻⁵ :: 6.539 :: 6 ::  :: 6 · 10⁻⁷ · 4 · 7 · 22³ · 10^(−M/10). :: Put your margin in.
num :: Data rate of 64-QAM (6 bits) in this channel :: 252 :: 1 :: Mbit/s :: 56/1.2 · 0.9 · 6. :: Module 3.
mc :: The program chooses a higher modulation than needed for no reason. Is this a problem? :: Yes: it needs a better level and so a larger dish :: No, faster is always better :: No, it is cheaper :: Yes: the tower gets higher :: Lower modulation, more margin.
""", fixes="""
"rain fade" is broken :: The margin must be larger than the rain fade **and** larger than 25 dB.
The cost is higher than the best :: Take the lowest tower for each frequency, and compare all radios. A higher frequency has a smaller Fresnel zone.
No design for 40 km :: The outage grows with d³. You need large dishes and a low modulation.
The time limit is reached :: Compute the tower once for each radio, not for each dish.
""", sol='''
const CH = 56, ROLL = 0.2, CODE = 0.9, OTHER = 2, TOWER = 25000;

const lg = x => 20 * Math.log10(x);
const rate = bits => CH / (1 + ROLL) * CODE * bits;
const gain = (D, f) => 17.8 + lg(D) + lg(f);
const level = (r, D, d) => r.tx + 2 * gain(D, r.f) - (92.45 + lg(d) + lg(r.f)) - OTHER;
const outage = (f, d, M) => 6e-7 * 4 * f * d ** 3 * 10 ** (-M / 10);
const rainFade = (r, R, d) => r.k * R ** r.a * d / (1 + d / (35 * Math.exp(-0.015 * R)));
const needed = (x, d, f) => 0.6 * 17.3 * Math.sqrt(x * (d - x) / (f * d)) + x * (d - x) / 17;

function clear(p, f, h) {
  const n = p.length - 1, d = p[n][0], A = p[0][1] + h, B = p[n][1] + h;
  let worst = Infinity;
  for (let i = 1; i < n; i++) {
    const x = p[i][0];
    worst = Math.min(worst, A + (B - A) * x / d - p[i][1] - needed(x, d, f));
  }
  return worst;
}

function design(c, radios, dishes) {
  const d = c.profile[c.profile.length - 1][0];
  let best = null;
  for (const r of radios) {
    let h = 5;
    while (h <= 80 && clear(c.profile, r.f, h) < 0) h++;
    if (h > 80) continue;
    for (const bits of [2, 4, 6, 8]) {
      if (rate(bits) < c.mbps) continue;
      for (const q of dishes) {
        const M = level(r, q.D, d) - r.sens[bits];
        if (M < 25 || M < rainFade(r, c.R, d) || outage(r.f, d, M) >= 1e-4) continue;
        const cost = r.price + 2 * q.price + 2 * h * TOWER;
        if (!best || cost < best.cost) best = { radio: r.name, bits, dish: q.D, tower: h, cost };
      }
    }
  }
  return best;
}
''', more="Do it for a real island in Quezon or Palawan: the profile from a map tool, three real radios with data sheets, and a visit to the site.")
if __name__ == "__main__": write("acom", SETUP)

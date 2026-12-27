"""Labs of ECEN 351. Numbers were measured with ngspice 42 on tools/labs/aic/*.sp."""
from labkit import *
D = ROOT / "tools" / "labs" / "aic"; f = lambda n: (D / n).read_text()
NG = [("EEcircuit (browser)", "https://eecircuit.com"), ("Get ngspice", "https://ngspice.sourceforge.io/download.html")]; T = "Tested with ngspice 42"
SETUP = r"""
Most labs use **ngspice**, a free circuit simulator. Choose one way:
- **On your computer (best):** download ngspice, open a terminal in the folder of the file, and type `ngspice mirror.sp`. The results are printed, and a plot opens.
- **In the browser:** EEcircuit runs ngspice without an installation. I did not test these files there. If it does not accept the `.control` block, delete the block, add the analysis as a line such as `.dc VOUT 0 1.8 0.01`, and read the value from the plot.
- **LTspice:** the circuits work, but delete the `.control` block and add the analysis as a dot command.

All files use the same simple transistor models (level 1, 0.18 µm style). They are for learning, not for a real tapeout.
"""
lab(1, "Draw an NMOS in the browser", tool="SiliWiz", time="40 min", tested="Not tested in the tool", links=[("Open SiliWiz", "https://app.siliwiz.com"), ("SiliWiz lessons", "https://tinytapeout.com/siliwiz/")],
goal="See how a layout becomes a transistor. You draw the layers yourself and watch the cross section and the simulation change.",
hand=r"""
A poly strip has \(R_s\) = 48 Ω per square. It is 0.5 µm wide and 30 µm long.
$ R=R_s\frac LW
Compute the resistance before you draw. You need it in question 1.""",
steps="""
1. Open SiliWiz. Look at the list of layers and at the cross section under the drawing.
2. Draw one long strip of polysilicon. Watch how the cross section shows it.
3. Follow the MOSFET lesson of the site: draw n-type diffusion, then a poly strip across it.
4. Add metal 1 and a contact on each side of the poly: these are the source and the drain.
5. Label the nets as the lesson asks, and run the simulation.
6. Make the poly strip narrower (shorter L). Note what happens to the current.
7. Make the diffusion crossing longer (larger W). Note what happens to the current.
8. Save a screenshot of your layout for your notes.""",
checks=r"""
num :: What is the resistance of the poly strip in "Compute first"? :: 2880 :: 2 :: Ω :: 60 squares × 48 Ω. :: Count the squares: L divided by W.
mc :: You made L shorter and kept W. The current of the transistor :: went up :: went down :: did not change :: became zero :: I ~ W/L.
mc :: You removed the poly strip from the drawing. What is left? :: A resistor of n-type silicon :: A PMOS :: A capacitor only :: A faster NMOS :: Without a gate, the diffusion is only a conductor.
mc :: Two contacts must connect the drain to metal 1. Why are two better than one? :: Lower resistance, and it still works if one fails :: They make W larger :: They make L shorter :: DRC never allows one :: Parallel contacts.
mc :: What must you add before you can draw a PMOS here? :: An n-well :: A second poly :: Metal 5 :: A guard ring only :: The PMOS needs an n-type body.
""", fixes="""
No current at all :: The poly must cross the diffusion completely, and both sides need contacts.
The simulation shows a resistor :: The gate is missing or does not cover the full width.
The labels do nothing :: Put the label on metal 1, on the same net.
""", more="Do the inverter lesson of SiliWiz. Then compare your layout with the cross section in Module 1.")

lab(2, "Measure one NMOS: current, gm and VT", tool="ngspice", tested=T, links=NG, files={"nmos_iv.sp": f("nmos_iv.sp")},
goal="Get the current, the transconductance and the threshold of a transistor from its own curve, as you would do with a new process.",
hand=r"""
Use \(K_P\) = 300 µA/V², W/L = 10, \(V_T\) = 0.45 V, λ = 0.1 and \(V_{DS}\) = 1.2 V.
$ I_D=\tfrac12K_P\tfrac WL(V_{GS}-V_T)^2(1+\lambda V_{DS})
Find \(I_D\) at \(V_{GS}\) = 0.80 V. Then find \(g_m=2I_D/V_{ov}\).""",
steps="""
1. Save `nmos_iv.sp` and open it in a text editor. Find the line of M1 and name its four pins.
2. Run it: `ngspice nmos_iv.sp`. Three currents are printed.
3. Compare `id_080` with your hand result.
4. Compute gm from two points: `(id_081 - id_080) / 0.01`.
5. Compute the square roots of `id_060` and `id_080`. Draw the line through them, and find where it reaches zero. This is VT.
6. Change the line `VB b 0 0` to `VB b 0 -0.5` and run again. The body is now 0.5 V below the source.
7. Set VB back to 0. Change L to `2u` and look at the current again.""",
checks=r"""
num :: `id_080`, the current at VGS = 0.80 V :: 205.8 :: 1.5 :: µA :: ½·300·10·0.35²·1.12 = 205.8 µA. :: Did you change W, L or VD?
num :: gm at 0.80 V from the two points :: 1193 :: 3 :: µS :: (217.73 − 205.80) µA / 0.01 V. By hand: 2·205.8/0.35 = 1176 µS. :: Divide the difference of the currents by 0.01 V.
num :: VT from the line of √I :: 0.45 :: 2 :: V :: √37.8 = 6.148 and √205.8 = 14.346. The line reaches zero at 0.45 V. :: Use √I, not I.
num :: `id_080` with the body at −0.5 V :: 106.4 :: 2 :: µA :: The body effect raises VT by about 0.10 V, so the current falls to about half. :: Write `VB b 0 -0.5`.
mc :: With L = 2u and W = 10u, the current at 0.80 V is about :: half :: double :: equal :: four times :: W/L is half.
""", fixes="""
The current is a million times too large :: You wrote `W=10` without the `u`.
`unknown model` :: The model name in the M line must be `n18`.
All currents are zero :: Check the pin order: drain, gate, source, body.
The current is negative :: ngspice counts the current into the + pin of the source. The file already uses `-i(VD)`.
""", more="Replace the model by a real one from an open PDK, such as SKY130, and repeat the lab. The square law will fit less well. That is normal.")

lab(3, "Build a current mirror and find its error", tool="ngspice", tested=T, links=NG, files={"mirror.sp": f("mirror.sp"), "cascode.sp": f("cascode.sp")},
goal="Copy a 100 µA reference, see the error of a simple mirror, and remove it with a cascode.",
hand=r"""
Both transistors have W/L = 10 and λ = 0.1. The gate voltage is near 0.70 V, so \(V_{DS1}\) = 0.70 V.
$ I_{out}=I_{ref}\,\frac{1+\lambda V_{out}}{1+\lambda V_{DS1}}
Find \(I_{out}\) at 1.5 V.""",
steps="""
1. Run `mirror.sp`. It sweeps the output voltage and prints three currents.
2. Look at the plot. Find the voltage below which the current falls quickly. This is the compliance limit.
3. Compute the output resistance from `i_10` and `i_15`: `0.5 V / (i_15 - i_10)`.
4. Make the output four times larger: add `m=4` at the end of the M2 line. Run again.
5. Remove `m=4`. Run `cascode.sp`.
6. Compare `i_12` and `i_16`. How much did the current change over 0.4 V?
7. In the plot of the cascode, find where the current begins to fall. Compare it with VT + 2 Vov.""",
checks=r"""
num :: `i_15` of the simple mirror :: 107.5 :: 1 :: µA :: 100·1.15/1.07 = 107.5 µA. :: Use the original file.
num :: Output resistance of the simple mirror :: 107 :: 4 :: kΩ :: 0.5 V / 4.67 µA. The formula gives 1/(λI) ≈ 100 kΩ. :: Use the difference of the currents, in amperes.
num :: `i_15` with `m=4` on M2 :: 429.9 :: 1.5 :: µA :: Four equal units give four times the current, with the same error in percent. :: Put `m=4` on M2 only.
num :: `i_16` − `i_12` of the cascode mirror :: 0.037 :: 12 :: µA :: The cascode is about 100 times flatter than the simple mirror. :: Subtract the two printed values. Write the result in µA.
mc :: Your supply is 1.8 V, and the output must work down to 0.3 V. Which mirror fits, if Vov is 0.25 V? :: The simple mirror :: The standard cascode :: Both :: None :: The standard cascode needs about 0.95 V.
""", fixes="""
The current is 100 µA at every voltage :: You plotted the reference. Plot `-i(VOUT)`.
ngspice does not know `m` :: Write W=40u in place of m=4. In a layout, use four units.
The cascode current is far too low :: The output voltage is too small, or M3 is not diode connected.
""", more="Build a wide-swing cascode: bias the gates of M3 and M4 from a separate branch at about VT + 2 Vov. The current should stay flat down to about 0.5 V.")

lab(4, "Amplifiers: common source and OTA", tool="ngspice", time="60 min", tested=T, links=NG, files={"cs.sp": f("cs.sp"), "ota.sp": f("ota.sp")},
goal="Measure the gain of a common-source stage and of a five-transistor OTA, then change the design to get more gain.",
hand=r"""
Common source with a current-source load at 100 µA, W/L = 10:
$ g_m=\sqrt{2(300\,\mu)(10)(100\,\mu)}
$ A_v=-g_m\,(r_{o1}\parallel r_{o2})
Use \(\lambda_n\) = 0.1 and \(\lambda_p\) = 0.12.""",
steps="""
1. Run `cs.sp`. The input sweeps, and the file finds the input where the output is 0.9 V.
2. Note `vin_mid` and the gain `gmid` at this point.
3. Look at the plot. Outside a range of a few millivolts, the output sticks at a rail.
4. Run `ota.sp`. Note `av` and `gbw`.
5. Change `CL out 0 1p` to `2p`. Run again and compare both numbers.
6. Set CL back to 1p. Change W of M1 and M2 from `20u` to `80u`. Run again.
7. Explain both changes with the formulas of Module 4 before you go on.""",
checks=r"""
num :: `vin_mid`, the input of the common-source stage for an output of 0.9 V :: 0.700 :: 1 :: V :: It is the VGS for 100 µA. :: Use the original file.
num :: The gain of the common-source stage (with its sign) :: -40 :: 3 :: V/V :: By hand about −35. The simulator includes λ in the current as well. :: It is printed as `gmid`.
num :: `av` of the OTA :: 79.6 :: 2 :: V/V :: About 38 dB. :: Use the original file.
num :: `gbw` of the OTA with CL = 2 pF :: 59.7 :: 4 :: MHz :: It is about half of the 109 MHz with 1 pF. The DC gain did not change. :: Change only CL.
num :: `av` with W = 80 µm for M1 and M2 (CL = 1 pF) :: 158 :: 3 :: V/V :: Four times W/L doubles gm. ro stays, so the gain doubles. :: Change M1 and M2, not M5.
mc :: You want twice the gain without more area for the pair and without more current. What do you change? :: L of the transistors, for a larger ro :: CL :: The common-mode input :: The AC value of the source :: Longer L gives a smaller λ in a real process.
""", fixes="""
The gain is near zero :: Check the bias with `op` and `print all`. A transistor is out of saturation.
`gbw` is not found :: The gain never crosses 1 in the sweep. Raise the last frequency.
The OTA output is at 1.8 V :: The common-mode input is too low, or M3 is not diode connected.
""", more="Add a second source `VCM cm 0 DC 1.0 AC 1` and set `AC 0` on VD. The output now shows the common-mode gain. Compute the CMRR.")

lab(5, "Find what makes an amplifier slow and noisy", tool="ngspice", tested=T, links=NG, files={"miller.sp": f("miller.sp"), "noise.sp": f("noise.sp")},
goal="See the Miller effect in a real AC plot, and measure the noise that a switch leaves on a capacitor.",
hand=r"""
The noise on a sampling capacitor does not depend on the resistance:
$ v_n=\sqrt{\frac{kT}{C}}
Find it for 1 pF at 300 K, with kT = 4.14×10⁻²¹ J.""",
steps="""
1. Run `miller.sp`. Note the gain `av` and the −3 dB frequency `f3`.
2. Delete the line of CF (or write `*` before it). Run again.
3. Put CF back with `200f`. Run again.
4. Make a small table: CF against f3. Is f3 nearly 1/CF?
5. Run `noise.sp`. It prints the total noise.
6. Change C1 to `4p`. Run again.
7. Set C1 back to 1p and change R1 to `10k`. Run again. Does the noise change?""",
checks=r"""
num :: `f3` with CF = 100 fF :: 18.4 :: 3 :: MHz :: Cin is about 0.8 pF, and with 10 kΩ this gives about 20 MHz. The output pole takes a little more. :: Use the original file.
num :: `f3` without CF :: 196 :: 4 :: MHz :: Only the small capacitors of the transistor are left. The amplifier is ten times faster. :: Put `*` before the CF line.
num :: `f3` with CF = 200 fF :: 9.64 :: 4 :: MHz :: Two times the capacitor gives half the bandwidth. :: Write `CF g out 200f`.
num :: Total noise with C1 = 1 pF :: 64.3 :: 2 :: µV :: √(4.14×10⁻²¹/10⁻¹²) = 64.3 µV. :: `onoise_total` is in volts.
num :: Total noise with C1 = 4 pF :: 32.2 :: 2 :: µV :: Four times C gives half the noise. :: Change C1 only.
mc :: What happens to the total noise when R1 is ten times larger? :: Almost nothing :: It is ten times larger :: It is √10 times larger :: It becomes zero :: The density rises by ten, and the bandwidth falls by ten.
""", fixes="""
The noise is too small with a large R or C :: Good to know: the sweep must go far above 1/(2πRC). Here it goes to 100 GHz.
`f3` is not found :: The gain has not fallen by 3 dB inside the sweep.
The gain is not 6.1 :: You changed RD or the DC value of VIN.
""", more="Add a cascode transistor above M1 with its gate at 1.2 V. Keep CF between the gate and the drain of M1. The bandwidth should rise.")

lab(6, "Make a two-stage op-amp stable", tool="ngspice", time="75 min", tested=T, links=NG, files={"opamp.sp": f("opamp.sp")},
goal="The op-amp in the file would ring badly. Change the compensation until the phase margin is at least 60°.",
hand=r"""
The phase margin is
$ PM=180^\circ+\angle A(f_u)
The file prints the phase at the unity-gain frequency as `ph`.""",
steps="""
1. Open `opamp.sp`. Find stage 1, stage 2, CC and RC1 in the netlist. Mark them on the schematic of Module 6.
2. Run it. Note `av`, `fu` and `ph`. Compute the phase margin.
3. Change `CC=1p` to `CC=2p` in the `.param` line. Run again.
4. Try 3p. The margin gets better, and fu gets smaller. Write the values in a table.
5. Now add the nulling resistor: keep `CC=3p` and set `RZ=700`. Run again.
6. Find your own pair of values with a margin above 60° and the highest fu.
7. Compare `av` in all runs. Why does it stay the same?""",
checks=r"""
num :: Phase margin of the original file (CC = 1 pF, RZ = 1 Ω) :: 20.5 :: 6 :: ° :: 180 − 159.5. It rings strongly. :: 180 plus the printed (negative) phase.
num :: `fu` with CC = 3 pF and RZ = 700 Ω :: 38.5 :: 4 :: MHz :: Half of the first value: you paid with speed. :: Change both values in the `.param` line.
num :: Phase margin with CC = 3 pF and RZ = 700 Ω :: 71.9 :: 4 :: ° :: 180 − 108.1. :: The same formula as before.
rng :: Your best design: `fu` with a phase margin of at least 60° :: 38 :: 60 :: MHz :: For example, CC = 2 pF and RZ = 700 Ω gives 53 MHz with 59°, and RZ = 1000 Ω gives 56.6 MHz with 67°. :: Try CC = 2p with a larger RZ.
num :: DC gain `av` in dB :: 72.7 :: 1 :: dB :: 20 log 4325. The capacitors are open at DC. :: Use 20 log.
mc :: The load capacitor becomes 6 pF in place of 2 pF. What happens? :: The phase margin falls :: The phase margin rises :: The DC gain falls :: Nothing :: The second pole moves down.
""", fixes="""
The gain is tiny :: Do not remove LFB and CFB. They set the DC point.
The phase jumps by 360° :: The file uses `cph`, which removes the jumps. Do not use `ph`.
`fu` does not change :: You changed the comment, not the `.param` line.
""", more="Close the loop as a buffer: connect `in` to `out`, put a pulse of 50 mV on `cm`, and run `tran 0.1n 500n`. Compare the ringing of both designs.")

lab(7, "Trim a bandgap reference", tool="ngspice", tested=T, links=NG, files={"bandgap.sp": f("bandgap.sp")},
goal="Choose one resistor so that the reference stays flat from −40 °C to 125 °C.",
hand=r"""
N = 8 and \(R_1\) = 5.4 kΩ. At 300 K:
$ I=\frac{25.85\,\mathrm{mV}\,\ln8}{R_1}
$ \frac{R_2}{R_1}=\frac{|dV_{BE}/dT|}{0.0862\ln8}
At this small current, \(V_{BE}\) falls by about 1.6 mV/°C. Find a first value for \(R_2\).""",
steps="""
1. Run `bandgap.sp`. It sweeps the temperature and prints the output at −40, 27 and 125 °C.
2. Does the output fall or rise with temperature? Decide if R2 must be larger or smaller.
3. Change `R2=40k` in the `.param` line. Try 45k, 50k and 55k, and write the three voltages in a table.
4. Find the value where the voltages at both ends are equal, within 1 mV.
5. Note `vmax` and `vmin` of your best run. Compute the temperature coefficient in ppm/°C.
6. Look at the shape of the curve. It is an arch, not a line.""",
checks=r"""
num :: Output at 27 °C with the original R2 = 40k :: 1.096 :: 0.6 :: V :: It is too low, and it falls with temperature. :: It is printed as `v_room`.
num :: `dvbe` at 27 °C :: 53.8 :: 2 :: mV :: 25.85·ln 8 = 53.8 mV. :: It is printed in volts.
rng :: Your R2 for a flat curve :: 47.3 :: 48.7 :: kΩ :: 48 kΩ gives 1.1726 V, 1.1745 V and 1.1728 V. :: Falls with temperature: more R2. Rises: less R2.
rng :: The flat output voltage at 27 °C :: 1.167 :: 1.182 :: V :: About 1.174 V with these models. :: Use your best R2.
rng :: Temperature coefficient of your best run (box method) :: 5 :: 25 :: ppm/°C :: 2.0 mV / (1.174 V · 165 °C) = 10 ppm/°C at 48 kΩ. :: (vmax − vmin) / (vroom · 165) · 10⁶.
mc :: Without the line `.nodeset` and the 1.2 V offset in B1, a real circuit could stay at 0 V. What does a real chip need? :: A startup circuit :: A larger R1 :: A second supply :: A faster op-amp :: Zero current is also a stable state.
""", fixes="""
The simulation does not converge :: Keep the `.nodeset` line, and do not change B1.
The output is at 1.8 V or higher :: The inputs of the op-amp are exchanged. It must be `v(a)-v(b)`.
The curve is a straight line :: R2 is far from the right value.
""", more="Change both resistors by +20%, as a real process does. Does the output change? Then change only R2 by 1% and compare.")

T8 = r"""
if (typeof place !== "function") { test("place() is a function", false); return; }
const run = (n) => { try { return place(n); } catch (e) { return String(e.message); } };
const parse = s => String(s).replace(/\s/g, "").toUpperCase();
for (const n of [2, 4, 8]) {
  const s = parse(run(n)), a = [...s].filter(x => x === "A").length, b = [...s].filter(x => x === "B").length;
  test(`n = ${n}: ${n} units of A and ${n} units of B`, a === n && b === n && s.replace(/D/g, "").length === 2 * n, "you returned " + s);
  test(`n = ${n}: a dummy D at both ends`, s[0] === "D" && s[s.length - 1] === "D", "you returned " + s);
  const c = q => { let t = 0, k = 0; [...s].forEach((x, i) => { if (x === q) { t += i; k++; } }); return t / k; };
  test(`n = ${n}: A and B have the same center`, Math.abs(c("A") - c("B")) < 1e-9, `centers ${show(c("A"))} and ${show(c("B"))}`);
  let r = 0, m = 0, p = ""; for (const x of s) { r = x === p ? r + 1 : 1; p = x; if (x !== "D") m = Math.max(m, r); }
  test(`n = ${n}: not more than 2 equal neighbors`, m <= 2, "longest group: " + m);
}
"""
lab(8, "Place a matched pair", tool="In the page", time="45 min", tested="Tested in the page",
goal="Write a small function that places the units of two matched transistors A and B, so that a gradient cancels. Then compute the sizes for a wanted offset.",
hand=r"""
The offset of a pair with \(A_{VT}\) = 4 mV·µm:
$ \sigma=\frac{A_{VT}}{\sqrt{WL}}
Find the gate area that gives σ = 0.5 mV.""",
steps="""
1. On paper, place 2 units of A and 2 units of B in one row, so that both have the same center. Add a dummy D at each end.
2. Write the function `place(n)` below. It returns a string such as `DABBAD` for n = 2.
3. Run the tests. They check the number of units, the dummies, the centers and the groups for n = 2, 4 and 8.
4. Answer the questions about size and wires.""",
code=dict(intro="Return one string: `A` and `B` are units, `D` is a dummy. `n` is the number of units of each transistor, and it is always even.", start='''
function place(n) {
  // n = 2 should give something like "DABBAD"
  let row = "";
  for (let i = 0; i < n; i++) {
    row = row + "AB";          // TODO: this pattern does not cancel a gradient
  }
  return row;                  // TODO: add the dummies
}
''', test=T8),
checks=r"""
num :: Gate area for σ = 0.5 mV with 4 mV·µm :: 64 :: 2 :: µm² :: (4/0.5)² = 64 µm². :: Square the ratio.
num :: With L = 1 µm and 4 units, how wide is one unit? :: 16 :: 2 :: µm :: 64 µm² / 1 µm / 4 units. :: Divide the total width by the number of units.
num :: VT grows by 0.2 mV from one position to the next. The order is A A B B. Find the offset from the gradient. :: 0.4 :: 2 :: mV :: The centers are 0.5 and 2.5: 2 positions apart. :: Center of A and center of B.
num :: The tail wire is 100 µm long and 2 µm wide, with 0.08 Ω per square, and carries 1 mA. Find its voltage drop. :: 4 :: 2 :: mV :: 50 squares · 0.08 Ω · 1 mA. :: Count the squares first.
mc :: LVS reports one net less in the layout than in the schematic. What do you look for? :: A short between two nets :: An open wire :: A missing dummy :: A wrong corner :: Two nets became one.
""", fixes="""
"A and B have the same center" fails :: Mirror the row: the right half is the left half read backward.
Groups are too long :: Use the block `ABBA` again and again.
`row is not defined` :: Write `let row = "";` before you use it.
""", sol='''
function place(n) {
  let row = "";
  for (let i = 0; i < n / 2; i++) row += "ABBA";
  return "D" + row + "D";
}
''', more="Install KLayout (free) and draw the row ABBA with one poly gate for each unit, shared sources and drains, and two dummies.")

lab(9, "Final project: an OTA to a specification", tool="ngspice", time="3 to 5 hours", tested=T, links=NG, files={"ota.sp": f("ota.sp")}, project=True, m=8,
goal=r"""
Design a five-transistor OTA that meets **all** lines of this table at the same time. Start from `ota.sp` of Lab 4.
| Specification | Value
| Supply | 1.8 V
| Load | 2 pF
| DC gain | at least 100
| Gain-bandwidth | at least 45 MHz
| Supply current, with the bias branch | at most 100 µA
| Overdrive of the input pair | 0.08 to 0.2 V
| L of all transistors | 1 µm""",
hand=r"""
Start from the bandwidth:
$ g_{m1}=2\pi\,GBW\,C_L
Then choose the tail current from the supply limit, and get the size:
$ \frac WL=\frac{g_{m1}^2}{2K_P\,(I_{tail}/2)}""",
steps="""
1. Set CL to 2 pF. Compute gm1 for 45 MHz, with some margin.
2. Choose the reference and the tail current. The total must stay below 100 µA. Remember that the reference branch counts.
3. Compute W/L of M1 and M2, then of the load and the tail.
4. Write the sizes in the netlist and run `op`. Check that all five transistors are in saturation.
5. Run the AC analysis. Compare gain and GBW with the table.
6. Change one size at a time until all lines are met. Write each run in a table.
7. Check the corners: change VT by ±50 mV and KP by ±15% in the model cards. Which line fails first?
8. Draw the floor plan: common-centroid pair, mirror, dummies, taps.
9. Write one page: specification, hand calculation, final sizes, results, and what you would do next.""",
checks=r"""
rng :: DC gain `av` of your final design :: 100 :: 400 :: V/V :: The example solution gives 102. :: More gain: more W/L of the pair, or less current.
rng :: GBW of your final design :: 45 :: 150 :: MHz :: The example solution gives 47 MHz. :: More GBW: more gm1.
rng :: Total supply current :: 20 :: 100 :: µA :: The example solution uses 99 µA. :: `print -i(VDD)` after `op`.
rng :: Overdrive of M1 :: 0.08 :: 0.2 :: V :: Vov = 2·I/gm. The example has 0.10 V. :: Below 0.08 V, the square law is not valid any more.
mc :: You changed only CL from 1 pF to 2 pF. Which line of the table became worse? :: The bandwidth :: The DC gain :: The supply current :: The overdrive :: GBW = gm/(2πCL).
""", fixes="""
The gain is 60, and nothing helps :: The overdrive is too large. Lower the current or raise W/L.
The GBW is too low at the current limit :: Raise W/L of the pair. gm grows with its square root.
M5 is in triode :: The common mode is too low, or its W is too small.
The GBW falls when W gets very large :: The transistor capacitances load the nodes.
""", sol=f("project.sp"), more="Send the idea to a real process: build the same OTA with SKY130 models in Xschem, and look at the analog projects of Tiny Tapeout.")
if __name__ == "__main__": write("aic", SETUP)

"""Pictures inside the steps of the broadcast transmission labs. GNU Radio, xnec2c, VLC and LibreOffice are the real programs."""
from stepfig import *
import ckt
S = "btx"; ED = "Text editor: "
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def co(n, k, cap, f, a, b, hl, notes={}, part="", com="%", **o): step(n, k, cap, part)(code(S, f"btx/{f}", a, b, hl=hl, notes=notes, com=com, title=ED + os.path.basename(f), **o))
def te(n, k, cap, cmds, part="", mask=(), hl=(), cols=88, pre="", **o): step(n, k, cap, part)(term(S, lambda: run([(f"ln -sfn {LABS}/terra terra; {pre}{a}", b) for a, b in [(c, c) if isinstance(c, str) else c for c in cmds]], "btx", **o), mask=mask, hl=hl, cols=cols))
SP = "cd splat; python3 ../terra/terra.py map >/dev/null 2>&1; "
# 1
sh(1, 2, "The start file: both tones go into Add, then into the FM modulator.", "grc_fm", (0, 110, 1098, 660))
te(1, 3, "The check of the start file: it lists what is missing.", [(f"cp {SHOTS}/../btx_mono.iq fm.iq; python3 check.py fm fm.iq", "python3 check.py fm fm.iq")])
sh(1, 4, "Subtract gets the same two tones as Add: left into in0, right into in1.", "gsfm", (5, 95, 395, 530))
sh(1, 5, "The new Signal Source with 38 kHz, and Multiply behind Subtract.", "gsfm", (290, 370, 650, 625))
sh(1, 6, "The pilot: 19 kHz, amplitude 90m (= 0.09).", "gsfm", (545, 510, 720, 665))
sh(1, 7, "The last Add has three inputs: sum, difference, pilot. Its output goes to the throttle.", "gsfm", (540, 270, 1060, 670))
here(1, "b", 8); sh(1, 8, "The baseband in the running program. The pilot stands alone at 19 kHz.", "r_fm", (0, 10, 900, 430), part="c")
# 2
te(2, 2, "The program writes the recording.", ["python3 make_tv.py"], cols=60)
co(2, 3, "The line of “your work 1”.", "mer.m", "z = x((n - 1)", 4, ["u = z(1:N)"], cols=92); here(2, "b", 5)
co(2, 4, "The line of “your work 2”. hp has a value only at the carriers k(q).", "mer.m", "your work 2", 2, ["H(n, :) = mean"], cols=92)
@step(2, 4, "What interp1 does: the points are the pilots, the line is the channel between them (example).", "w")
def f(k):
    import numpy as np, matplotlib.pyplot as plt; x = np.arange(0, 60); y = 1 + .3 * np.cos(x / 6); q = x[::3]; fig, a = plt.subplots(figsize=(5, 2.4)); a.plot(x, np.interp(x, q, y[::3]), color="#2563eb"); a.plot(q, y[::3], "o", color="#c2410c", ms=5); a.axhline(y.mean(), ls="--", color="#888"); a.text(60, y.mean(), " one mean value\n (start file)", va="center", fontsize=9); a.set_xlabel("carrier"); a.set_ylabel("|H|"); a.set_xlim(0, 60); a.spines[["top", "right"]].set_visible(False); fig.tight_layout(); fig.savefig(f"/tmp/{k}.png", dpi=170, bbox_inches="tight"); plt.close(fig); out(S, k, Image.open(f"/tmp/{k}.png"))
co(2, 5, "The line of “your work 3”.", "mer.m", "your work 3", 2, ["S += 1"], cols=92)
te(2, 6, "The start file.", [("python3 make_tv.py >/dev/null; octave --no-gui mer.m", "octave mer.m")], drop="X11|GUI|^$", cols=60)
# 3
co(3, 2, "The four tubes: x is the third number, the ends in y are the fourth and the seventh.", "yagi.nec", "GW 1", 6, ["GW 1", "GW 2", "GW 3", "GW 4"], {"GW 1": "reflector", "GW 2": "dipole, fed in the middle", "GW 3": "director", "GW 4": "director"}, com="CM")
te(3, 3, "The start file breaks two rules.", [("nec2c -i yagi.nec -o yagi.out; true", "nec2c -i yagi.nec -o yagi.out"), "python3 check.py yagi yagi.out"], pre="nec2c -i yagi.nec -o yagi.out; "); here(3, "b", 3)
sh(3, 3, "xnec2c: View, Radiation Pattern, then the button Gain Pattern. The main lobe points to +x.", "xn_r", (0, 0, 896, 630), part="p")
@step(3, 5, "The first line of the table is the start file.")
def f(k): sheet(S, k, [["changed", "impedance (Ω)", "VSWR", "gain (dBi)", "front to back (dB)"], ["start file", "35.3 + j16.1", "1.67", "8.54", "12.0"], ["tube 1: …", "", "", "", ""], ["…", "", "", "", ""]], widths=[130, 160, 90, 130, 200])
co(3, 9, "The line FR: 21 is the number of frequencies, 88 the first one, 1 the step in MHz.", "yagi.nec", "EX 0", 3, ["FR 0"], {"FR 0": "FR 0 21 0 0 88 1"}, com="CM")
# 4
te(4, 2, "The map is ready.", [(SP + "python3 ../terra/terra.py map | tail -1", "python3 terra.py map")])
co(4, 3, "station.lrp: frequency, polarization, and the power in the last line.", "splat/station.lrp", 1, 9, ["98.000", "1000 ;"], {"1000 ;": "step 7: 10000"}, com=";", cols=60)
te(4, 4, "The important lines of one report (value covered).", [(SP + "splat -t station.qth -r riverside.qth -metric -d . >/dev/null 2>&1; true", "splat -t station.qth -r riverside.qth -metric -d ."), ("cd splat; python3 ../terra/terra.py map >/dev/null 2>&1; splat -t station.qth -r riverside.qth -metric -d . >/dev/null 2>&1; grep -a -E 'Distance to RIV|Field strength at|space path loss' STATION-to-RIVERSIDE.txt", "cat STATION-to-RIVERSIDE.txt")], mask=[r"RIVERSIDE: ([\d.]+) dB", r"loss: ([\d.]+)"])
@step(4, 5, "The table for the towns.")
def f(k): sheet(S, k, [["Town", "1 kW, 30 m", "10 kW, 30 m", "1 kW, 60 m", "good stereo?"], ["RIVERSIDE", "", "", "", ""], ["SANBERNARDINO", "", "", "", ""], ["REDLANDS", "", "", "", ""], ["YUCAIPA", "", "", "", ""], ["CRESTLINE", "", "", "", ""]], widths=[190, 130, 140, 130, 150])
sh(4, 6, "The page of terra.py: the colors show the field, the list at the right waits for your reports.", "terra2", (0, 0, 1440, 880)); here(4, "b", 8)
# 5
sh(5, 2, "The beginning of the sheet, with another satellite as an example. The bar above shows the formula of the distance.", "c_link", (0, 0, 990, 540))
here(5, "b", 6)
@step(5, 8, "A scale for the decision: compare your C/N in the rain with the needed value plus 2 dB.")
def f(k):
    c = ckt.Ckt(U=.5); s = .75; c.line([(0, 0), (16 * s, 0)], lw=2)
    for v in range(0, 17, 2): c.line([(v * s, -.12), (v * s, .12)]); c.txt((v * s, -.45), str(v), fs=9.5)
    for v, t in ((1, "QPSK 1/2"), (6.6, "8PSK 2/3"), (11, "16APSK 3/4"), (13, "16APSK 5/6")): h = 1.9 if t.endswith("5/6") else .9; c.arrow((v * s, h), (v * s, .15)); c.txt((v * s, h + .3), t, fs=10)
    c.txt((16 * s + .8, 0), "dB"); c.save(S, k)
# 6
@step(6, 3, "The numbers of the output streams: st=0 is the first -map, st=1 the second one.")
def f(k): sheet(S, k, [["st", "stream", "program"], ["0", "video 1", "101 Campus News"], ["1", "sound 1", "101 Campus News"], ["2", "video 2", "102 Campus Sport"], ["3", "sound 2", "102 Campus Sport"], ["4", "sound 3", "103 Campus Radio"]], widths=[60, 130, 230])
te(6, 7, "The first line of a finished stream (the number of the stuffing packets is covered).", [(f"python3 check.py ts {SHOTS}/../ac/mux.ts", "python3 check.py ts mux.ts")], mask=[r", (8191)", r"CODE (\d+)", r"(\d+)% stuffing"])
sh(6, 8, "VLC: Playback, Program.", "vl2", (0, 0, 992, 420))
# 7
@step(7, 4, "The cuts of the pieces stand at the same time in all three versions. So the player can change at each line.")
def f(k):
    c = ckt.Ckt(U=.5)
    for i, t in enumerate(("1280 × 720", "640 × 360", "426 × 240")):
        c.txt((-1.5, -i * 1.2 + .4), t)
        for j in range(5): c.box(j * 2.2, -i * 1.2, 2.2, .85, "", fc=("#dbeafe", "#e8f5e9", "#fff1a8")[i], ec="#444", r=0)
    for j in range(6): c.line([(j * 2.2, -2.7), (j * 2.2, 1.2)], ls="--", c="#c2410c"); c.txt((j * 2.2, -3.05), f"{4 * j} s", fs=9.5)
    c.save(S, k)
step(7, 6, "An example of master.m3u8: one line with data for each version, then its file.")(code(S, "", 1, 11, text=lambda: open("/tmp/ac/hls/master.m3u8").read(), title=ED + "master.m3u8", com="//", hl=["v0.m3u8", "v1.m3u8", "v2.m3u8"], cols=92))
step(7, 6, "The beginning of v0.m3u8: the pieces with their length.", "b")(code(S, "", 1, 8, text=lambda: open("/tmp/ac/hls/v0.m3u8").read().replace("#EXTINF:2.0", "#EXTINF:4.0"), title=ED + "v0.m3u8", com="//", hl=[".ts"], cols=60))
sh(7, 8, "VLC: Media, Open Network Stream.", "vl3", (0, 0, 992, 420))
# 8
sh(8, 4, "The new column. The IF keeps the hours without power empty.", "c_log", (0, 0, 990, 440)); here(8, "b", 5)
@step(8, 10, "The form of the work order.")
def f(k): sheet(S, k, [["Work order", ""], ["What is wrong", "…"], ["First repair", "…"], ["Tools and parts", "…"], ["Safety", "transmitter off, lock and tag, harness, weather"], ["Test after the work", "…"]], widths=[220, 480])
# 9
here(9, "b", 2)
@step(9, 3, "The table with 20 numbers.")
def f(k): sheet(S, k, [["dBµV/m", "S1", "S2", "S3", "S4"], ["RIVERSIDE", "", "", "", ""], ["SANBERNARDINO", "", "", "", ""], ["REDLANDS", "", "", "", ""], ["YUCAIPA", "", "", "", ""], ["CRESTLINE", "", "", "", ""]], widths=[190, 100, 100, 100, 100])
@step(9, 10, "The parts of the site, seen from above (an example).")
def f(k):
    c = ckt.Ckt(U=.5); c.line([(0, 0), (12, 0), (12, 7), (0, 7), (0, 0)], ls="--", c="#c2410c"); c.txt((6, 7.35), "fence with warning signs", c="#c2410c")
    for x, y, w, h, t, m in ((.8, .8, 3, 2, "generator\nand UPS", "#fff1a8"), (4.6, .8, 3.4, 2, "transmitter,\nair conditioner", "#dbeafe"), (4.9, 4.4, 1.6, 1.6, "tower", "#e5e7eb")): c.box(x, y, w, h, t, fc=m, ec="#444")
    c.line([(5.7, 4.4), (5.7, 2.8)], lw=2.4); c.txt((6.8, 3.6), "cable"); c.circ((9.6, 5.2), .3, fc="#8bc34a"); c.line([(6.5, 5.2), (9.3, 5.2)], c="#3f8f3f"); c.txt((9.6, 4.5), "earth rod"); c.save(S, k)
@step(9, 9, "The limiter keeps the peaks below 75 kHz. Without it, loud voices go over the line.")
def f(k):
    import numpy as np; c = ckt.Ckt(U=.5); x = np.linspace(0, 12, 700); y = 1.9 * np.sin(x * 5) * (.55 + .5 * np.sin(x * .9)); c.plot(x, y, c="#f59e0b", lw=1.2); c.plot(x, np.clip(y, -1.35, 1.35), lw=1.6)
    for s in (1, -1): c.line([(0, 1.4 * s), (12, 1.4 * s)], c="#c2410c", ls="--")
    c.txt((13, 1.4), "+75 kHz", c="#c2410c"); c.txt((13, -1.4), "−75 kHz", c="#c2410c"); c.save(S, k)

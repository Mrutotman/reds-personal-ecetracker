"""Checks your files:   python3 check.py WHAT FILE
WHAT: fm (recording fm.iq), listen (makes heard.wav from fm.iq, as a radio does), yagi (output of nec2c or xnec2c), ts (transport stream), hls (master playlist), station (folder with SPLAT! reports)
Needs Python with numpy. ts and hls need ffprobe (FFmpeg)."""
import glob, json, math, os, re, subprocess, sys
import numpy as np
CODES = dict(fm=4261, yagi=8537, ts=6074, hls=2395, station=9713); E = []; bad = E.append
def fm(f):
    """FM stereo, 384 kS/s, complex 32-bit float. L = 1000 Hz, R = 400 Hz, both with the same level"""
    fs = 384000; x = np.fromfile(f, np.complex64)
    if len(x) < fs * 1.2: return bad(f"the recording has {len(x) / fs:.2f} s: 1.5 s or more are needed")
    x = x[int(.2 * fs):int(1.2 * fs)]; m = np.angle(x[1:] * np.conj(x[:-1])) * fs / 2 / np.pi; m = np.r_[m, m[-1]]; n = len(m); S = np.fft.rfft(m * np.hanning(n)) / n * 4; A = lambda q: abs(S[max(0, q - 3):q + 4]).max(); pk = np.percentile(abs(m), 99.99)
    pil = A(19000) / 75000 * 100; sub = A(38000) / 75000 * 100; print(f"peak deviation {pk / 1000:.1f} kHz, pilot {pil:.1f}%, rest of the 38 kHz carrier {sub:.2f}%")
    if not 70000 <= pk <= 76000: bad("the peak deviation must be 70 to 75 kHz")
    if not 8 <= pil <= 10: bad("the pilot with 19 kHz must have 8% to 10% of 75 kHz")
    if sub > 1: bad("the carrier at 38 kHz must be suppressed: multiply, do not use AM")
    t = np.arange(n) / fs; k = int(np.argmax(abs(S[18990:19011]))) + 18990; ph = np.angle(np.sum(m * np.exp(-2j * np.pi * k * t))) ; c38 = np.sin(2 * (2 * np.pi * k * t + ph + np.pi / 2)); lp = lambda y: np.fft.irfft(np.fft.rfft(y) * (np.arange(n // 2 + 1) < 15000), n)
    M = lp(m); D = lp(2 * m * c38); L, R = (M + D) / 2, (M - D) / 2; B = lambda y, q: 2 * abs(np.mean(y * np.exp(-2j * np.pi * q * t))); s1 = 20 * math.log10(B(L, 1000) / max(B(R, 1000), 1e-3) + 1e-9); s2 = 20 * math.log10(B(R, 400) / max(B(L, 400), 1e-3) + 1e-9); print(f"left channel {B(L, 1000) / 1000:.1f} kHz, right channel {B(R, 400) / 1000:.1f} kHz, separation {s1:.0f} and {s2:.0f} dB")
    if min(s1, s2) < 30: bad("left and right are mixed (or exchanged): the separation must be 30 dB. Check the phase of 19 and 38 kHz, and the levels of L+R and L-R")
    if abs(20 * math.log10(B(L, 1000) / max(B(R, 400), 1) + 1e-9)) > 1: bad("left and right must have the same level")
def listen(f):
    """an FM radio: demodulator, stereo decoder, de-emphasis 75 us (only if there is a pre-emphasis), 48 kHz"""
    import wave
    x = np.fromfile(f, np.complex64); m = np.angle(x[1:] * np.conj(x[:-1])) * 384000 / 2 / np.pi / 75000; n = len(m) // 8 * 8; m = m[:n]; S = np.fft.rfft(m); hz = np.arange(len(S)) * 384000 / n; lp = lambda y: np.fft.irfft(np.fft.rfft(y) * (hz < 15000), n)
    P = np.fft.irfft(S * (abs(hz - 19000) < 60), n); pil = np.sqrt(np.mean(P ** 2)); mono = lp(m); o = [mono, mono]
    if pil > .02: a = np.zeros(n, complex); H = np.fft.fft(P); H[n // 2:] = 0; a = np.fft.ifft(2 * H); a /= abs(a) + 1e-9; d = lp(-2 * m * (a ** 2).imag); o = [(mono + d) / 2, (mono - d) / 2]
    y = np.stack(o, 1)[::8]; y = y / max(1e-6, abs(y).max()) * .8; w = wave.open("heard.wav", "wb"); w.setparams((2, 2, 48000, 0, "NONE", "")); w.writeframes((y * 32767).astype("<i2").tobytes()); w.close(); print(f"heard.wav: {len(y) / 48000:.1f} s, {'stereo' if pil > .02 else 'mono'}, left {np.sqrt(np.mean(y[:, 0] ** 2)):.2f}, right {np.sqrt(np.mean(y[:, 1] ** 2)):.2f}")
def yagi(f):
    s = open(f, errors="replace").read(); z = re.findall(r"ANTENNA INPUT PARAMETERS.*?\n(?:.*\n){2}(.*)\n", s); g = {}
    P = re.findall(r"^\s*(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+[\d.]+", s.split("RADIATION PATTERNS")[1] if "RADIATION PATTERNS" in s else "", re.M)
    if not z or not P: return bad("this file has no input impedance or no radiation pattern: run the .nec file first")
    v = [float(x) for x in z[0].split()]; Z = complex(v[6], v[7]); G = {(round(float(a)), round(float(b)) % 360): float(t) for a, b, _, _, t in P}; fwd, back = G.get((90, 0)), G.get((90, 180))
    if fwd is None or back is None: return bad("the pattern must have the points theta 90, phi 0 and 180")
    r = abs((Z - 50) / (Z + 50)); vs = (1 + r) / (1 - r); fq = re.search(r"FREQUENCY\s*:\s*([\d.E+]+)", s); print(f"frequency {float(fq[1]) if fq else 0:.1f} MHz, impedance {Z.real:.1f} {Z.imag:+.1f}j ohm, VSWR {vs:.2f}, gain {fwd:.2f} dBi, front to back {fwd - back:.1f} dB")
    if fq and abs(float(fq[1]) - 98) > .2: bad("the frequency must be 98 MHz")
    if vs > 1.3: bad("the VSWR at 50 ohm must be 1.3 or less")
    if fwd < 8.5: bad("the gain to the front must be 8.5 dBi or more")
    if fwd - back < 20: bad("the front to back ratio must be 20 dB or more")
def ff(a): return json.loads(subprocess.run(["ffprobe", "-v", "error", "-of", "json", *a], capture_output=True).stdout or b"{}")
def ts(f):
    j = ff(["-show_programs", "-show_format", f]); P = j.get("programs", []); F = j.get("format", {}); size = os.path.getsize(f); b = open(f, "rb").read()
    if "mpegts" not in F.get("format_name", "") or size % 188: return bad("this is not a transport stream with packets of 188 bytes")
    W = {101: ("Campus News", 1), 102: ("Campus Sport", 1), 103: ("Campus Radio", 0)}; got = {int(p["program_id"]): p for p in P}
    for i, (n, vid) in W.items():
        p = got.get(i)
        if not p: bad(f"service {i} is missing"); continue
        nm = p.get("tags", {}).get("service_name", "?"); k = [s["codec_type"] for s in p["streams"]]
        if nm != n: bad(f"service {i} has the name \"{nm}\", not \"{n}\"")
        if k.count("video") != vid or k.count("audio") != 1: bad(f"service {i} must have {vid} video and 1 sound, but it has {k}")
    if set(got) - set(W): bad(f"services that nobody ordered: {sorted(set(got) - set(W))}")
    pid = np.frombuffer(b, np.uint8).reshape(-1, 188); p = ((pid[:, 1] & 31).astype(int) << 8) | pid[:, 2]; null = (p == 8191).mean() * 100; br = float(F.get("bit_rate", 0)) / 1e6; pcr = [(i, (int(q[6]) << 25 | int(q[7]) << 17 | int(q[8]) << 9 | int(q[9]) << 1 | int(q[10]) >> 7) / 90000) for i, q in enumerate(pid) if q[3] & 32 and q[4] > 6 and q[5] & 16 and p[i] == min(p[(pid[:, 3] & 32 > 0) & (pid[:, 4] > 6) & (pid[:, 5] & 16 > 0)])]
    if len(pcr) > 5: d = pcr[-1][1] - pcr[0][1]; br = (pcr[-1][0] - pcr[0][0]) * 1504 / d / 1e6
    print(f"{len(p)} packets, {br:.2f} Mbit/s, {null:.0f}% stuffing, PIDs: {', '.join(str(x) for x in sorted(set(p.tolist())))}")
    if abs(br - 8) > .25: bad("the stream must have a constant rate of 8 Mbit/s (muxrate)")
    if null < 1: bad("there are no stuffing packets: the rate is not constant")
    if len(pcr) > 5 and max(np.diff([t for _, t in pcr])) > .1: bad("the clock (PCR) must come every 100 ms or more often")
def hls(f):
    d = os.path.dirname(os.path.abspath(f)); s = open(f).read(); V = re.findall(r"#EXT-X-STREAM-INF:(.*)\n(.+)", s); T = []
    if len(V) < 3: return bad(f"the master playlist has {len(V)} versions, not 3")
    R = sorted((int(re.search(r"BANDWIDTH=(\d+)", a)[1]), (re.search(r"RESOLUTION=(\d+x\d+)", a) or [0, "?"])[1], u.strip()) for a, u in V)
    for i, (bw, res, u) in enumerate(R):
        m = open(os.path.join(d, u)).read(); L = [float(x) for x in re.findall(r"#EXTINF:([\d.]+)", m)]; seg = [x for x in m.split("\n") if x and x[0] != "#"]; T.append(L); by = sum(os.path.getsize(os.path.join(d, os.path.dirname(u), x)) for x in seg) * 8 / sum(L); print(f"{res:>9s}  playlist {bw / 1e6:.2f} Mbit/s, measured {by / 1e6:.2f} Mbit/s, {len(L)} pieces with {max(L):.2f} s")
        if max(L) > 4.1 or min(L[:-1] or [0]) < 3.9: bad(f"{res}: the pieces must have 4 s")
        k = [x for x in ff(["-select_streams", "v", "-show_entries", "packet=flags", os.path.join(d, os.path.dirname(u), seg[1] if len(seg) > 1 else seg[0])]).get("packets", [])]
        if not k or "K" not in k[0]["flags"]: bad(f"{res}: a piece does not start with a key frame")
        if by > bw * 1.05: bad(f"{res}: the playlist promises less than the pieces need")
    if [r[1] for r in R] != ["426x240", "640x360", "1280x720"]: bad(f"the sizes must be 426x240, 640x360 and 1280x720, from small to large. You have {[r[1] for r in R]}")
    if any(len(a) != len(T[0]) or max(abs(x - y) for x, y in zip(a, T[0])) > .05 for a in T): bad("the pieces of the three versions do not begin at the same time")
    lim = (.6, 1.2, 3.2)
    for (bw, res, _), q in zip(R, lim):
        if bw > q * 1e6: bad(f"{res}: {bw / 1e6:.2f} Mbit/s, but at most {q} are allowed")
def station(d):
    N = dict(RIVERSIDE=66, SANBERNARDINO=66, REDLANDS=66, CRESTLINE=66, HESPERIA=66); erp = None; seen = {}
    for f in glob.glob(os.path.join(d, "*-to-*.txt")):
        s = open(f, encoding="latin1").read(); a, b = re.search(r"([\w-]+)-to-(\w+)\.txt", os.path.basename(f)).groups()
        if b not in N or a != "STATION": continue
        q = lambda p: float((re.search(p, s) or [0, "nan"])[1]); seen[b] = q(r"Field strength at \w+: (-?[\d.]+) dBuV"); erp = q(r"Transmitter ERP: ([\d.]+)( kilo)?"); erp *= 1000 if re.search(r"Transmitter ERP: [\d.]+ kilo", s) else 1; h = q(r"Antenna height: ([\d.]+) meters AGL"); fq = q(r"Frequency: ([\d.]+) MHz"); gr = q(r"Ground elevation: ([\d.]+) meters")
        loc = re.search(r"Site location: ([\d.]+) North / ([\d.]+) West", s); pos = (float(loc[1]), float(loc[2]))
    miss = [n for n in N if n not in seen]
    if miss: return bad(f"no report STATION-to-... for: {', '.join(miss)}")
    print(f"site {pos[0]:.4f} N {pos[1]:.4f} W, ground {gr:.0f} m, antenna {h:.0f} m, ERP {erp:.0f} W, {fq:.1f} MHz"); [print(f"  {n:13s} {v:5.1f} dBuV/m (needs {N[n]})") for n, v in sorted(seen.items())]
    for n, v in seen.items():
        if not v >= N[n]: bad(f"{n}: {v:.1f} dBuV/m, but {N[n]} are needed")
    if abs(fq - 98) > .3: bad("the frequency must be 98 MHz")
    if erp > 3050: bad("the ERP may be 3 kW at most")
    if h > 60.5: bad("the antenna may be 60 m above the ground at most")
    S = dict(S1=(33.9617, 117.2802), S2=(34.2325, 117.2350), S3=(34.2229, 116.8929), S4=(34.0337, 117.0920)); w = [k for k, p in S.items() if math.hypot(p[0] - pos[0], p[1] - pos[1]) < .003]
    if not w: bad("the site is not one of the four that you can rent")
if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in (*CODES, "listen"): sys.exit(__doc__)
    if not os.path.exists(sys.argv[2]): sys.exit(f"{sys.argv[2]} is not here")
    globals()[sys.argv[1]](sys.argv[2])
    if sys.argv[1] == "listen": sys.exit()
    [print("  -", e) for e in E]; print(f"{len(E)} things to correct" if E else f"CODE {CODES[sys.argv[1]]}")

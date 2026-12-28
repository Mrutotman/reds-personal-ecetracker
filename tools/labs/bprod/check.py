"""Checks your files with FFmpeg:   python3 check.py WHAT FILE
WHAT: delivery, audio, color, key, edit, encode, playout, captions, program     (needs Python with numpy, ffmpeg and ffprobe)"""
import json, math, os, re, subprocess, sys
import numpy as np
CODES = dict(delivery=2075, audio=6391, color=4817, key=1546, edit=9120, encode=3768, playout=5234, captions=8053, program=7689)
E = []; bad = E.append
def run(a, **k): return subprocess.run(a, capture_output=True, **k)
def probe(f):
    if not os.path.exists(f): sys.exit(f"{f} is not here")
    j = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]).stdout or b"{}"); S = j.get("streams", []); g = lambda t: next((s for s in S if s["codec_type"] == t), None); return j.get("format", {}), g("video"), g("audio")
def rate(v): a, b = map(int, v["avg_frame_rate"].split("/")); return a / b if b else 0
def frames(f, w, h, flt="", pix="rgb24"):
    o = run(["ffmpeg", "-v", "error", "-i", f, "-an", "-vf", f"{flt + ',' if flt else ''}scale={w}:{h}:in_color_matrix=bt709:flags=area", "-pix_fmt", pix, "-f", "rawvideo", "-"]).stdout; n = w * h * 3; return np.frombuffer(o[:len(o) // n * n], np.uint8).reshape(-1, h, w, 3)
def sound(f, fs=48000): return np.frombuffer(run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", str(fs), "-f", "f32le", "-"]).stdout, np.float32)
def loud(f, a=None, d=None):
    o = run(["ffmpeg", "-hide_banner", *(["-ss", str(a), "-t", str(d)] if d else []), "-i", f, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr.decode(errors="replace").split("Summary:")[-1]; g = lambda k: float((re.findall(k + r":\s+(-?[\d.]+|-inf)", o) or ["-99"])[-1].replace("-inf", "-99")); return g("I"), g("Peak")
def marks(f):
    """clip number and source frame of each frame, from the strip of blocks"""
    o = run(["ffmpeg", "-v", "error", "-i", f, "-an", "-vf", "scale=1280:720,crop=840:16:60:688,scale=14:1:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"]).stdout; a = np.frombuffer(o, np.uint8).reshape(-1, 14).astype(int); v = ((a > 125) << np.arange(13, -1, -1)).sum(1); ok = (np.abs(a - 125) > 45).all(1) & (v >> 10 >= 1) & (v >> 10 <= 5); return np.where(ok, v >> 10, 0), v & 1023
def video(f, w, h, fps, codec="h264"):
    F, v, a = probe(f)
    if not v: sys.exit("no video in this file")
    if (v["width"], v["height"]) != (w, h): bad(f"the size is {v['width']}x{v['height']}, not {w}x{h}")
    if abs(rate(v) - fps) > .001: bad(f"the frame rate is {rate(v):.3f}, not {fps}")
    if v["codec_name"] != codec: bad(f"the video codec is {v['codec_name']}, not {codec}")
    if v.get("pix_fmt") not in ("yuv420p", "yuvj420p"): bad(f"the pixel format is {v.get('pix_fmt')}, not yuv420p")
    if v.get("sample_aspect_ratio", "1:1") not in ("1:1", "0:1"): bad(f"the pixels are not square: {v['sample_aspect_ratio']}")
    return F, v, a
def aac(a, ch=None):
    if not a: return bad("there is no sound")
    if a["codec_name"] != "aac" or a["sample_rate"] != "48000": bad(f"the sound is {a['codec_name']} with {a['sample_rate']} Hz, not AAC with 48000 Hz")
    if ch and a["channels"] != ch: bad(f"the sound has {a['channels']} channel(s), not {ch}")
def level(f, lo=-24, hi=-22, peak=-1):
    i, p = loud(f); print(f"loudness {i:.1f} LUFS, true peak {p:.1f} dBTP")
    if not lo <= i <= hi: bad(f"the loudness must be -23 LUFS (plus or minus 1)")
    if p > peak: bad(f"the true peak must be {peak} dBTP or less")
def delivery(f):
    F, v, a = video(f, 1920, 1080, 30); aac(a, 2)
    if v.get("field_order", "progressive") not in ("progressive", "unknown"): bad("the video is still interlaced")
    if v.get("color_space") != "bt709": bad("the color matrix is not marked as bt709 (HD)")
    if abs(float(F["duration"]) - 4) > .1: bad(f"the length is {float(F['duration']):.2f} s, not 4 s")
    im = frames(f, 480, 270)[10:12].mean(0); side = im[:, :50].mean() + im[:, -50:].mean()
    if side > 12: bad("the old picture is 4:3 or was stretched: keep its form, and put black bars at the sides")
    g = frames(f, 480, 540)[20].astype(int); comb = np.abs(np.diff(g, axis=0)).mean() / np.abs(g[2:] - g[:-2]).mean(); print(f"difference of neighbor lines: {comb:.2f}")
    if comb > .85: bad("combing: deinterlace before you change the size")
def audio(f):
    x = sound(f); r = sound(os.path.join(os.path.dirname(os.path.abspath(__file__)), "voice.flac")); level(f, peak=-1)
    if abs(len(x) - len(r)) > 14400: return bad(f"the length is {len(x) / 48000:.1f} s, not {len(r) / 48000:.1f} s")
    A = lambda y, a, b, F: abs(np.fft.rfft(y[int(a * 48000):int(b * 48000)] * np.hanning(int(b * 48000) - int(a * 48000))))[int(F * (int(b * 48000) - int(a * 48000)) / 48000) - 3:][:7].max() / (b - a) / 12000
    talk = np.sqrt(np.mean(x[int(1 * 48000):int(3 * 48000)] ** 2)); h = 20 * math.log10(max(A(x, 1, 3, 60), 1e-7) / talk); print(f"hum at 60 Hz: {h:.0f} dB against the voice")
    if h > -36: bad("the hum at 60 Hz is still there")
    q = np.concatenate([x[int(a * 48000):int(b * 48000)] for a, b in ((5.3, 6.0), (12.2, 12.8), (21.2, 21.8))]); nz = 20 * math.log10(max(np.sqrt(np.mean(q ** 2)), 1e-7)); print(f"noise in the pauses: {nz:.0f} dBFS")
    if nz > -54: bad("the pauses are too noisy")
    for t in SPIKE:
        if np.abs(x[int((t - .03) * 48000):int((t + .03) * 48000)]).max() > .05: bad(f"the click at {t:.2f} s is still there")
    def e(y):
        S = np.fft.rfft(y[:48000 * 25]); f_ = np.arange(len(S)) / 25; S[(f_ < 250) | (f_ > 4000)] = 0; y = np.fft.irfft(S)[:48000 * 25]
        for t in SPIKE: y[int((t - .05) * 48000):int((t + .05) * 48000)] = 0
        return np.sqrt(np.add.reduceat(y ** 2, np.arange(0, len(y), 2400)))
    E0 = e(r); k = max(np.corrcoef(e(np.roll(x, -n)), E0)[0, 1] for n in (0, 600, 1200, 1800, 2400, -600, -1200)); print(f"likeness with the original voice: {100 * k:.0f}%")
    if k < .93: bad("the voice was damaged or moved")
SPIKE = (.25, 8.47, 16.7)
def color(f):
    v = frames(f, 1280, 720, pix="yuv444p" if 0 else "rgb24")[5:15].mean(0) / 255; p = [v[100 + 310 * j:300 + 310 * j, 90 + 236 * i:240 + 236 * i].mean((0, 1)) * 255 for j in (0, 1) for i in range(5)]; n = ("black", "dark gray", "middle gray", "light gray", "white"); w = (16, 60, 128, 190, 235)
    for i in range(5):
        print(f"{n[i]:12s} R {p[i][0]:3.0f}  G {p[i][1]:3.0f}  B {p[i][2]:3.0f}")
        if max(p[i]) - min(p[i]) > 10: bad(f"{n[i]} is not neutral: R, G and B must be equal within 10")
        if abs(np.mean(p[i]) - w[i]) > 14: bad(f"{n[i]} is {np.mean(p[i]):.0f}, but {w[i]} is right")
    if p[5][0] - p[5][2] < 90 or p[7][2] - p[7][0] < 70: bad("the colors are too weak: did you turn the saturation down?")
def skin(v): r, g, b = (v[..., i].astype(int) for i in range(3)); return float(((r > 55) & (r > b + 18) & (r >= g)).mean() * 100)
def green(v): r, g, b = (v[..., i].astype(int) for i in range(3)); return ((g - np.maximum(r, b)) > 45).mean((1, 2)) * 100
def key(f):
    F, v, a = video(f, *((1920, 1080) if probe(f)[1] and probe(f)[1]["width"] == 1920 else (1280, 720)), 30); V = frames(f, 320, 180)
    if len(V) < 240: bad(f"the recording has {len(V) / 30:.1f} s: 8 s or more are needed")
    V = V[15:-15]; g = green(V); print(f"green pixels: {g.mean():.2f}% of the picture")
    if g.max() > .6: bad("there is still green around or behind the person")
    m = V.mean(0); st = np.array([m[5:30, 5:60].mean((0, 1)), m[5:30, -60:-5].mean((0, 1))])
    if not (st[:, 2] > st[:, 0] + 60).all(): bad("the studio picture is not in the corners at the top")
    if skin(V[:, 36:62, 150:172]) < 25: bad("the person is not in the middle, or the key took the face away")
    n = V.astype(int); l = n[len(n) // 2, 135:168, 20:300]; s = n[3, 135:168, 20:300]; d = np.abs(l - s).mean(); print(f"lower third: change of {d:.0f} between the start and the middle")
    if d < 25: bad("the name title must come in after the start (y = 75% to 93% of the picture)")
def edit(f):
    F, v, a = video(f, 1280, 720, 30) if probe(f)[1]["width"] == 1280 else video(f, 1920, 1080, 30); c, k = marks(f); L = [(1, 60, 90), (3, 45, 60), (2, 150, 90), (5, 10, 60), (4, 200, 90)]; t = 0
    if abs(len(c) - 390) > 1: bad(f"the edit has {len(c)} frames, not 390")
    for i, (cl, s, n) in enumerate(L):
        q = c[t + 1:t + n - 1]; z = k[t + 1:t + n - 1]
        if len(q) and (q == cl).mean() > .97:
            o = int(np.median(z - np.arange(len(z)) - 1)) - s
            if abs(o) > 1: bad(f"shot {i + 1}: clip {'ABCDE'[cl - 1]} begins {abs(o)} frames too {'late' if o > 0 else 'early'} in the source")
        else: bad(f"shot {i + 1} (frames {t} to {t + n - 1}): clip {'ABCDE'[cl - 1]} is not there, or the cut is at another place")
        t += n
    x = sound(f)
    def like(t, clip, src, d=.4):
        """is this piece of the edit the sound of this clip, at the right place (plus or minus 60 ms)?"""
        a = x[int(t * 48000):int((t + d) * 48000)]; b = sound(os.path.join(os.path.dirname(os.path.abspath(__file__)), "media", f"clip_{clip}.mp4"))[int((src - .06) * 48000):int((src + d + .06) * 48000)]
        if len(a) < d * 47000: return 0
        n = len(b); c = np.fft.irfft(np.fft.rfft(b, 2 * n) * np.conj(np.fft.rfft(a, 2 * n)))[:n - len(a) + 1]; e = np.sqrt(np.convolve(b ** 2, np.ones(len(a)), "valid")[:len(c)] * (a ** 2).sum()); return float((c / np.maximum(e, 1e-9)).max())
    if like(1, "A", 3) < .7: bad("shot 1 has not the sound of clip A")
    if like(4.55, "B", 4.55) < .7: bad("the sound of shot 3 must begin 15 frames before its picture (at 4.5 s)")
    if like(4.0, "C", 2.5) < .7: bad("before 4.5 s, the sound of clip C must play")
def encode(f):
    F, v, a = video(f, 1280, 720, 30); ref = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media", "sport.mp4"); br = float(F["size"]) * 8 / float(F["duration"]) / 1e6
    o = run(["ffmpeg", "-hide_banner", "-i", f, "-i", ref, "-lavfi", "ssim;[0:v][1:v]psnr", "-f", "null", "-"]).stderr.decode(errors="replace"); s = float((re.findall(r"All:([\d.]+)", o) or [0])[-1]); p = float((re.findall(r"average:([\d.]+)", o) or [0])[-1]); print(f"bit rate {br:.2f} Mbit/s, SSIM {s:.4f}, PSNR {p:.1f} dB")
    if abs(float(F["duration"]) - 6) > .1: bad("the length must be 6 s")
    if br > RATE: bad(f"the bit rate must be {RATE} Mbit/s or less")
    if s < SSIM: bad(f"the SSIM must be {SSIM} or more")
    P = [float(q["pts_time"]) for q in json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v", "-skip_frame", "nokey", "-show_entries", "frame=pts_time", "-of", "json", f]).stdout)["frames"]]
    if len(P) < 2 or max(np.diff(P + [6])) > 2.05: bad("a key frame is needed every 2 s or less (for changing the channel)")
RATE, SSIM = 1.5, .930
def playout(f):
    F, v, a = video(f, 1280, 720, 30); aac(a)
    if "mpegts" not in F["format_name"]: bad(f"the container is {F['format_name']}, not an MPEG transport stream (.ts)")
    c, k = marks(f); L = [(3, 0, 5), (1, 0, 10), (2, 0, 10), (4, 0, 5), (3, 0, 5), (5, 0, 10), (1, 0, 10), (4, 0, 5)]; t = 0
    if abs(len(c) - 1800) > 1: bad(f"the hour (here: the minute) has {len(c) / 30:.2f} s, not 60 s")
    for cl, s, d in L:
        q = c[t * 30 + 2:(t + d) * 30 - 2]
        if len(q) < 10 or (q == cl).mean() < .97: bad(f"at {t} s: clip {'ABCDE'[cl - 1]} for {d} s is not there")
        else:
            i, _ = loud(f, t + .3, d - .6)
            if abs(i + 23) > 1.2: bad(f"at {t} s: clip {'ABCDE'[cl - 1]} has {i:.1f} LUFS, not -23")
        t += d
TEXT = ["At the prow I carved the head, with open mouth and forked tongue thrust out.", "I painted the eyes red for anger.", "In the stern I curved the tail up almost as high as the head.", "There she sat on the rollers, as fair a ship as I ever saw.", "As our boat flashed down the rollers into the water, I made this song and sang it.", "A house smells of smoke, a ship smells of frolic."]
SPEECH = [[0.62, 5.12], [6.17, 7.95], [9.0, 11.97], [13.02, 16.17], [17.22, 20.97], [22.02, 24.77]]
def captions(f):
    s = open(f, encoding="utf-8-sig", errors="replace").read().replace("\r", ""); C = []; T = lambda x: (lambda h, m, z: int(h) * 3600 + int(m) * 60 + float(z.replace(",", ".")))(*x.split(":"))
    for m in re.finditer(r"(\d+:\d+:\d+[,.]\d+) --> (\d+:\d+:\d+[,.]\d+)[^\n]*\n((?:.+\n?)+)", s): C.append((T(m[1]), T(m[2]), [re.sub(r"<.*?>", "", l).strip() for l in m[3].strip().split("\n")]))
    if not C: return bad("no captions found: is it an .srt file?")
    w = lambda t: re.findall(r"[a-z0-9]+", t.lower()); got = w(" ".join(" ".join(c[2]) for c in C)); want = w(" ".join(TEXT)); miss = [x for x in want if x not in got]
    if len(got) != len(want) or miss: bad(f"the words are not complete or not right: {len(got)} words, {len(want)} are spoken" + (f". Missing: {', '.join(miss[:5])}" if miss else ""))
    for i, (a, b, l) in enumerate(C):
        n = sum(map(len, l)); d = b - a
        if len(l) > 2: bad(f"caption {i + 1} has {len(l)} lines: at most 2")
        if max(map(len, l)) > 37: bad(f"caption {i + 1} has a line with {max(map(len, l))} characters: at most 37")
        if d < 1: bad(f"caption {i + 1} is shorter than 1 s")
        if n / max(d, .01) > 18: bad(f"caption {i + 1} is too fast: {n / d:.0f} characters each second, at most 18")
        if i and a - C[i - 1][1] < .06: bad(f"between caption {i} and {i + 1}, two frames without text are needed")
    k = 0; W = [w(t) for t in TEXT]; P = [(c, w(" ".join(c[2]))) for c in C]; pos = 0; ST = np.cumsum([0] + [len(x) for x in W])
    for c, x in P:
        if pos in ST[:-1]:
            q = list(ST).index(pos)
            if not -.35 <= c[0] - SPEECH[q][0] <= .35: bad(f"the caption \"{c[2][0][:20]}...\" begins at {c[0]:.2f} s, but the voice at {SPEECH[q][0]:.2f} s")
        pos += len(x)
        if pos in ST[1:]:
            q = list(ST).index(pos) - 1
            if c[1] < SPEECH[q][1] - .25: bad(f"the caption \"{c[2][-1][:20]}...\" ends before the voice")
def program(f):
    F, v, a = video(f, 1920, 1080, 30); aac(a, 2); level(f); d = float(F["duration"])
    if not 26 <= d <= 32: bad(f"the program has {d:.1f} s: 26 to 32 s are right")
    V = frames(f, 160, 90); g = green(V); c, _ = marks(f); y = V.mean((1, 2, 3)); B = lambda t: int(t * 30)
    st = np.r_[g[:B(3.4)], g[B(22.5):B(24.5)]]
    if st.max() > 1.2: bad(f"green pixels around the speaker ({st.max():.1f}% of the picture): the key is not clean")
    if (y[5:-15] < 12).any(): bad(f"a black picture at {(5 + np.argmax(y[5:-15] < 12)) / 30:.1f} s")
    face = lambda n: skin(V[n, 18:31, 75:86]) > 25
    for t in (1.5, 3, 23, 25):
        if B(t) >= len(V) or not face(B(t)): bad(f"at {t} s, the speaker must be in the studio")
    s = c[B(4.4):B(21)]; n = set(s[s > 0]); L = np.diff(np.flatnonzero(np.diff(np.r_[-1, s, -1]) != 0))
    if len(n) < 3: bad(f"between 4.4 and 21 s, {len(n)} different clips run: at least 3 are needed (leave the strip of blocks in the picture)")
    if (s == 0).mean() > .5: bad("between 4.4 and 21 s, clips must run for most of the time")
    x = V[B(2.5)].astype(int)[68:84, 8:150]; z = V[2].astype(int)[68:84, 8:150]
    if np.abs(x - z).mean() < 18: bad("the name title of the speaker is missing at 2.5 s (it comes in after the start)")
    cp = os.path.splitext(f)[0] + ".srt"
    if not os.path.exists(cp): bad(f"the captions are missing: {cp}")
    else: captions(cp)
if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in CODES: sys.exit(__doc__)
    globals()[sys.argv[1]](sys.argv[2]); [print("  -", e) for e in E]; print(f"{len(E)} things to correct" if E else f"CODE {CODES[sys.argv[1]]}")

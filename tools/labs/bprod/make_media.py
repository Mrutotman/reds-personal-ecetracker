"""Makes the video files of the labs on your computer. You need Python with numpy, and FFmpeg.
   python3 make_media.py        about one or two minutes, 60 MB in the folder media"""
import os, subprocess, sys
import numpy as np
os.makedirs("media", exist_ok=True); W, H, FPS = 1280, 720, 30
FONT = {"A": "0E11111F111111", "B": "1E11111E11111E", "C": "0E11101010110E", "D": "1E11111111111E", "E": "1F10101E10101F", "0": "0E11131519110E", "1": "040C040404040E", "2": "0E11010204081F", "3": "1F02040201110E", "4": "02060A121F0202", "5": "1F101E0101110E", "6": "0608101E11110E", "7": "1F010204080808", "8": "0E11110E11110E", "9": "0E11110F01020C", ":": "000C0C000C0C00", " ": "00000000000000"}
def text(im, s, x, y, k, col):
    for ch in s:
        rows = bytes.fromhex(FONT[ch])
        for j, b in enumerate(rows):
            for i in range(5):
                if b >> (4 - i) & 1: im[y + j * k:y + j * k + k, x + i * k:x + i * k + k] = col
        x += 6 * k
def ff(args, frames=None):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", *(["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] if frames else []), *args], stdin=subprocess.PIPE if frames else None)
    if frames:
        for f in frames: p.stdin.write(f.tobytes())
        p.stdin.close()
    if p.wait(): sys.exit("FFmpeg stopped with an error")
X264 = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709"]
yy, xx = np.mgrid[0:H, 0:W]
# clips A to E: 10 s, with clip name, time code and a strip of blocks at the lower edge that check.py can read
for c, (name, col) in enumerate(zip("ABCDE", ((40, 70, 150), (150, 60, 40), (40, 120, 70), (120, 90, 30), (100, 50, 120)))):
    base = np.clip(np.array(col)[None, None] * (.6 + .6 * yy[..., None] / H) + 12 * np.sin(xx[..., None] / 40), 0, 255).astype(np.uint8)
    def frames():
        for n in range(300):
            f = base.copy(); cx = int(200 + 880 * n / 300); r = (xx[200:560, max(0, cx - 90):cx + 90] - cx) ** 2 + (yy[200:560, max(0, cx - 90):cx + 90] - 380) ** 2 < 80 ** 2; f[200:560, max(0, cx - 90):cx + 90][r] = (235, 215, 180)
            text(f, name, 60, 50, 18, (240, 240, 240)); text(f, f"00:{n // 30:02d}:{n % 30:02d}", 760, 60, 9, (240, 240, 240)); v = (c + 1) << 10 | n
            for b in range(14): f[680:712, 60 + b * 60:60 + b * 60 + 60] = 235 if v >> (13 - b) & 1 else 16
            yield f
    ff(["-f", "lavfi", "-i", f"sine=frequency={330 + 110 * c}:sample_rate=48000:duration=10", *X264, "-filter:a", f"volume={(.30, .08, .50, .15, .04)[c]}", "-c:a", "aac", "-shortest", f"media/clip_{name}.mp4"], frames())
# chart with a wrong white balance and wrong exposure
P = [(16, 16, 16), (60, 60, 60), (128, 128, 128), (190, 190, 190), (235, 235, 235), (180, 50, 45), (60, 140, 65), (45, 60, 150), (220, 190, 40), (200, 150, 125)]
ch = np.full((H, W, 3), 90, np.uint8)
for i, p in enumerate(P): x, y = 60 + (i % 5) * 236, 60 + (i // 5) * 310; ch[y:y + 280, x:x + 210] = p
bad = np.clip((((ch / 255.) ** 1.25) * np.array([.72, .86, 1.0]) * .80 + np.array([.10, .10, .13])) * 255, 0, 255).astype(np.uint8)
ff([*X264, "media/chart.mp4"], (bad for _ in range(90)))
# person in front of a green wall, and a studio picture
def person():
    for n in range(300):
        g = np.clip(np.array([25, 170, 50])[None, None] + 10 * np.sin(xx[..., None] / 200 + yy[..., None] / 150), 0, 255).astype(np.uint8); s = int(12 * np.sin(n / 14))
        b = ((xx - 640 - s) / 230.) ** 2 + ((yy - 760) / 330.) ** 2 < 1; h = ((xx - 640 - s) / 95.) ** 2 + ((yy - 300) / 125.) ** 2 < 1; g[b] = (45, 50, 75); g[h] = (205, 160, 130); g[270:290, 600 + s:615 + s] = 30; g[270:290, 665 + s:680 + s] = 30; g[350:350 + 6 + abs(int(14 * np.sin(n / 3))), 615 + s:665 + s] = (150, 60, 60); yield g
ff([*X264, "media/green.mp4"], person())
st = np.clip(np.stack([40 + 60 * yy / H + 30 * (xx // 160 % 2), 60 + 40 * yy / H, 130 + 80 * (1 - yy / H)], -1), 0, 255).astype(np.uint8); ff(["-frames:v", "1", "media/studio.png"], iter([st]))
# five files with different formats for lab 1
T = lambda size, rate, d=4: ["-f", "lavfi", "-i", f"testsrc2=size={size}:rate={rate}:duration={d}", "-f", "lavfi", "-i", f"sine=1000:sample_rate=48000:duration={d}"]
ff([*T("1920x1080", "30000/1001"), "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "media/file1.mp4"]); ff([*T("720x576", "50"), "-vf", "interlace,setsar=16/15", "-c:v", "mpeg2video", "-flags", "+ilme+ildct", "-b:v", "6M", "-c:a", "mp2", "media/file2.mpg"])
ff([*T("3840x2160", "60", 2), "-c:v", "libx265", "-preset", "ultrafast", "-x265-params", "log-level=none", "-pix_fmt", "yuv420p10le", "-c:a", "aac", "media/file3.mp4"]); ff([*T("1080x1920", "30"), "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-ar", "44100", "-ac", "1", "-c:a", "aac", "media/file4.mp4"])
ff([*T("1280x720", "25"), "-c:v", "prores_ks", "-profile:v", "2", "-pix_fmt", "yuv422p10le", "-c:a", "pcm_s24le", "media/file5.mov"])
# picture for the compression lab: noise, movement, details
r = np.random.default_rng(3); k = r.integers(20, 236, (46, 101, 3)).astype(float); u = np.linspace(0, 44.99, 720); v = np.linspace(0, 99.99, 1600); i, j = u.astype(int), v.astype(int); a, b = (u - i)[:, None, None], (v - j)[None, :, None]
tex = np.clip((k[i][:, j] * (1 - a) * (1 - b) + k[i + 1][:, j] * a * (1 - b) + k[i][:, j + 1] * (1 - a) * b + k[i + 1][:, j + 1] * a * b) + r.normal(size=(720, 1600, 1)) * 14, 0, 255).astype(np.uint8)
gr = [r.normal(size=(720, 1280, 1)) * 4 for _ in range(7)]
def sport():
    for n in range(180):
        q = np.concatenate([tex[:, 4 * n:4 * n + 700].astype(float), np.clip(base[:, 700:].astype(float) + (n % 60) - 30, 0, 255)], 1); cx, cy = int(640 + 400 * np.sin(n / 11)), int(360 + 220 * np.cos(n / 7)); q[max(0, cy - 60):cy + 60, cx - 60:cx + 60] = (240, 240, 235); q[max(0, cy - 60):cy + 60:12, cx - 60:cx + 60] = 30
        yield np.clip(q + gr[n % 7], 0, 255).astype(np.uint8)
ff(["-c:v", "libx264", "-preset", "veryfast", "-qp", "14", "-pix_fmt", "yuv420p", "media/sport.mp4"], sport())
print("done:", ", ".join(sorted(os.listdir("media"))))

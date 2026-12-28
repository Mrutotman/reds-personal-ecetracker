"""Makes the video files of the labs on your computer. You need Python with numpy, and FFmpeg.
   python3 make_media.py        about two minutes, 150 MB in the folder media.
   The film: Big Buck Bunny, (c) 2008 Blender Foundation, www.bigbuckbunny.org, CC BY 3.0. More about the sources: footage/README.md"""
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
BUNNY = "footage/bunny.mp4"; IN = "scale=in_color_matrix=bt709"
def film(start, length, flt, n):
    """n frames of the film "Big Buck Bunny" as arrays, stretched to 30 frames each second"""
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(start), "-t", str(length + .5), "-i", BUNNY, "-an", "-vf", f"{IN},setpts={n / 30 / length:.5f}*PTS,framerate=fps=30,{flt}scale={W}:{H}:flags=lanczos,tpad=stop_mode=clone:stop_duration=3", "-frames:v", str(n), "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    for _ in range(n): yield np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).copy()
    p.stdout.close(); p.wait()
# clips A to E: 10 s of a real film, with clip name, time code and a strip of blocks at the lower edge that check.py can read
CLIPS = [("A", 1.5, 9.8, "", 9, -4), ("B", 11.9, 4.2, "", 11, -15), ("C", 16.5, 3.8, "", 13, 3), ("D", 22.6, 6.0, "crop=440:248:20:380,", 10, -9), ("E", 5.0, 6.0, "crop=720:405:'520-200*t/10':300,", 15, -21)]
for c, (name, a, d, flt, sound, vol) in enumerate(CLIPS):
    def frames():
        for n, f in enumerate(film(a, d, flt, 300)):
            f[36:182, 44:168] = f[36:182, 44:168] // 3; f[48:134, 748:1236] = f[48:134, 748:1236] // 3; text(f, name, 60, 50, 18, (240, 240, 240)); text(f, f"00:{n // 30:02d}:{n % 30:02d}", 760, 60, 9, (240, 240, 240)); v = (c + 1) << 10 | n
            for b in range(14): f[680:712, 60 + b * 60:60 + b * 60 + 60] = 235 if v >> (13 - b) & 1 else 16
            yield f
    ff(["-ss", str(sound), "-t", "10", "-i", BUNNY, "-map", "0:v", "-map", "1:a", *X264, "-filter:a", f"volume={vol}dB", "-c:a", "aac", "-ac", "2", f"media/clip_{name}.mp4"], frames())
# chart with a wrong white balance and wrong exposure, and a scene from the same camera
P = [(16, 16, 16), (60, 60, 60), (128, 128, 128), (190, 190, 190), (235, 235, 235), (180, 50, 45), (60, 140, 65), (45, 60, 150), (220, 190, 40), (200, 150, 125)]
def raw(args): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", *args, "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE).stdout, np.uint8).reshape(-1, H, W, 3)
studio = raw(["-i", "footage/studio.jpg", "-vf", f"scale={W}:{H}"])[0]; ch = (studio * .5 + 40).astype(np.uint8); ch[36:676, 36:1244] = 90
for i, p in enumerate(P): x, y = 60 + (i % 5) * 236, 60 + (i // 5) * 310; ch[y:y + 280, x:x + 210] = p
camera = lambda im: np.clip((((im / 255.) ** 1.25) * np.array([.72, .86, 1.0]) * .80 + np.array([.10, .10, .13])) * 255, 0, 255).astype(np.uint8)
bad = camera(ch); ff([*X264, "media/chart.mp4"], (bad for _ in range(90)))
def scene():
    for f in raw(["-ss", "8", "-t", "3", "-i", "footage/presenter.mp4", "-vf", IN]).astype(int):
        m = np.maximum(f[..., 0], f[..., 2]); a = np.clip((f[..., 1] - m - 8) / 50, 0, 1)[..., None]; k = f.copy(); k[..., 1] = np.minimum(f[..., 1], m + 6); yield camera(k * (1 - a) + studio * a)
ff([*X264, "media/scene.mp4"], scene())
# presenter in front of a green wall, and the studio
ff(["-i", "footage/presenter.mp4", "-c", "copy", "media/green.mp4"]); ff(["-i", "footage/studio.jpg", "-frames:v", "1", "media/studio.png"])
# five files with different formats for lab 1
T = lambda size, rate, d=4, a=17, pre="": ["-ss", str(a), "-t", str(d), "-i", BUNNY, "-vf", f"{pre}framerate=fps={rate},scale={size.replace('x', ':')}"]
ff([*T("1920x1080", "30000/1001"), "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "media/file1.mp4"])
ff(["-ss", "5", "-t", "4", "-i", BUNNY, "-vf", "framerate=fps=50,scale=1920:1080,crop=1440:1080:'240+230*sin(t*3)':0,scale=720:576:out_color_matrix=bt470bg,interlace,setsar=16/15", "-c:v", "mpeg2video", "-flags", "+ilme+ildct", "-b:v", "8M", "-c:a", "mp2", "media/file2.mpg"])
ff([*T("3840x2160", "60", 2), "-c:v", "libx265", "-preset", "ultrafast", "-x265-params", "log-level=none", "-pix_fmt", "yuv420p10le", "-c:a", "aac", "media/file3.mp4"]); ff([*T("1080x1920", "30", pre="crop=405:720:430:0,"), "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-ar", "44100", "-ac", "1", "-c:a", "aac", "media/file4.mp4"])
ff([*T("1280x720", "25"), "-c:v", "prores_ks", "-profile:v", "2", "-pix_fmt", "yuv422p10le", "-c:a", "pcm_s24le", "media/file5.mov"])
# picture for the compression lab: a camera swings over water and plants, with the grain of a sensor in bad light
r = np.random.default_rng(3); gr = [r.normal(size=(H, W, 1)) * 4 for _ in range(7)]
def sport():
    for n, f in enumerate(film(11.9, 4.0, "scale=2048:1152,crop=1280:720:'380+300*sin(t*1.6)':'210+160*sin(t*1.1)',", 180)): yield np.clip(f + gr[n % 7], 0, 255).astype(np.uint8)
ff(["-c:v", "libx264", "-preset", "veryfast", "-qp", "14", "-pix_fmt", "yuv420p", "media/sport.mp4"], sport())
print("done:", ", ".join(sorted(os.listdir("media"))))

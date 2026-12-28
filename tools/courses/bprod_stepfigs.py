"""Pictures inside the steps of the broadcast production labs. Audacity, OBS, VLC and Aegisub are the real programs; the media files come from make_media.py."""
from stepfig import *
import ckt, numpy as np
S = "bprod"; ED = "Text editor: "; MEDIA = os.environ.get("BPROD_MEDIA", "/tmp/run/bprod/media")
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def bp(cmds, pre="", **o): return lambda: run([(f"ln -sfn {MEDIA} media; {pre}{a}", b) for a, b in ([(c, c) if isinstance(c, str) else c for c in ([cmds] if isinstance(cmds, str) else cmds)])], "bprod", **o)
def te(n, k, cap, cmds, part="", mask=(), hl=(), cols=88, pre="", **o): step(n, k, cap, part)(term(S, bp(cmds, pre, **o), mask=mask, hl=hl, cols=cols))
def frame(f, t=0, vf="null", w=None):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", f if f[0] == "/" else f"{MEDIA}/{f}", "-vf", vf, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
    import io; return Image.open(io.BytesIO(r)).convert("RGB")
def pair(k, ims, tx, w=500):
    ims = [i.resize((w, i.height * w // i.width), Image.LANCZOS) for i in ims]; o = Image.new("RGB", (len(ims) * (w + 8) - 8, ims[0].height + 34), "#fff"); d = ImageDraw.Draw(o)
    for i, (m, t) in enumerate(zip(ims, tx)): o.paste(m, (i * (w + 8), 34)); d.text((i * (w + 8) + w / 2, 16), t, font=font(18, True, True), fill="#111", anchor="mm")
    out(S, k, o, 1020)
FP = "ffprobe -hide_banner media/{0} 2>&1 | grep -E 'Input|Stream' | sed 's/ (avc1[^)]*)//; s/ (mp4a[^)]*)//; s/\\[0x[0-9a-f]*\\](und)//'"
# 1
te(1, 2, "The answer for file1.mp4. The line “Video” has codec, sampling, size and frame rate.", [(FP.format("file1.mp4"), "ffprobe -hide_banner media/file1.mp4")], hl=["Video:"])
@step(1, 2, "The table for the five files.", "t")
def f(k): sheet(S, k, [["File", "size", "frames/s", "codec", "sampling", "bits", "sound"], ["file1.mp4", "", "", "", "", "", ""], ["file2.mpg", "", "", "", "", "", ""], ["…", "", "", "", "", "", ""]], widths=[130, 130, 110, 120, 110, 70, 160])
here(1, "b", 2)
te(1, 4, "The two important lines of file2.mpg: tt means “top field first”, so it is interlaced.", [("ffprobe -v error -select_streams v -show_entries stream=field_order,sample_aspect_ratio media/file2.mpg | grep =", "ffprobe -v error -select_streams v -show_streams media/file2.mpg")], cols=92)
@step(1, 6, "The way of the picture through the filters.")
def f(k):
    c = ckt.Ckt(U=.5)
    for i, (a, b) in enumerate((("bwdif", "no more\ninterlacing"), ("scale", "1440 × 1080"), ("setsar", "square pixels"), ("pad", "bars, 1920 wide"), ("fps", "30"))):
        c.box(i * 3.1, 0, 2.3, 1.1, a, fc="#dbeafe", ec="#2563eb", bold=True); c.txt((i * 3.1 + 1.15, -.75), b, fs=10)
        if i: c.arrow((i * 3.1 - .8, .55), (i * 3.1, .55))
    c.save(S, k)
te(1, 7, "What the check says about the old file: a list of all differences.", ["python3 check.py delivery media/file2.mpg"])
@step(1, 8, "A part of file2.mpg, enlarged: as it is (left), and after bwdif (right).")
def f(k): v = "scale=1440:1080,crop=360:270:{0}:{1}:exact=1"; pair(k, [frame("file2.mpg", 2, "crop=180:144:270:216,scale=960:768:flags=neighbor"), frame("file2.mpg", 2, "bwdif=mode=send_frame,crop=180:144:270:216,scale=960:768:flags=neighbor")], ["interlaced", "after bwdif"])
# 2
sh(2, 3, "The menu Analyze with Plot Spectrum (here with the file of another lab).", "au_an", (0, 0, 1100, 320))
sh(2, 4, "voice.flac: the clicks are the thin high lines. Effect, Noise Removal and Repair, Repair works on at most 128 samples, so zoom in first.", "au_v2", (0, 0, 1100, 370))
sh(2, 5, "Effect, EQ and Filters: High-Pass Filter and Notch Filter.", "au_no", (0, 0, 1100, 370)); here(2, "b", 5)
sh(2, 7, "Effect, Volume and Compression: Loudness Normalization and Limiter.", "au_v1", (0, 0, 1100, 370))
te(2, 8, "The check of the original recording.", [("ffmpeg -loglevel error -i voice.flac v.wav; python3 check.py audio v.wav", "python3 check.py audio voice_new.wav")])
# 3
def parade(im, title):
    a = np.asarray(im.resize((320, 180))).astype(int); o = np.zeros((256, 3 * 330, 3), np.uint8) + 18
    for c in range(3):
        h = np.zeros((256, 320)); [np.add.at(h, (255 - a[:, x, c], x), 1) for x in range(320)]; h = np.maximum(h, np.maximum(np.roll(h, 1, 0), np.roll(h, -1, 0))); v = np.clip(h / 3, 0, 1) ** .4; col = ((255, 90, 80), (90, 230, 110), (110, 150, 255))[c]
        for q in range(3): o[:, c * 330:c * 330 + 320, q] = np.maximum(18, v * col[q])
    for y in (16, 128, 235): o[255 - y, ::4] = 120
    return Image.fromarray(o).resize((990, 330))
def lg(im, lift, gain):
    a = np.asarray(im).astype(float); L, G = np.array(lift), np.array(gain); return Image.fromarray(np.clip((a - L) * G + 16, 0, 255).astype(np.uint8))
def stage(n):
    im = frame("chart.mp4", 1); r = lambda nm: None; a = np.asarray(im).astype(float); H = a[: a.shape[0] // 2]; B = [29, 30, 39]; W = [158, 182, 215]
    return im if n == 0 else lg(im, B, [1, 1, 1]) if n == 1 else lg(im, B, [219 / (w - b) for w, b in zip(W, B)])
here(3, "b", 3)
def scope(n, k, m, cap): step(n, k, cap, "s")(lambda name: out(S, name, parade(stage(m), "")))
scope(3, 3, 0, "The parade of the whole start picture: red, green, blue from left to right. The dashed lines are 16, 128 and 235.")
scope(3, 4, 1, "After lift: the lowest line stands at 16 in all three channels.")
scope(3, 5, 2, "After gain: the white field stands at 235 in all three channels. The middle is not right yet: this is the work of gamma.")
te(3, 8, "The check of the start picture.", ["python3 check.py color media/chart.mp4"])
here(3, "b2", 9)
@step(3, 2, "The place of the tools on the color page of DaVinci Resolve (a simple drawing).")
def f(k):
    c = ckt.Ckt(U=.5); c.box(0, 2.6, 8.6, 3.2, "viewer: your picture", fc="#e5e7eb", ec="#555"); c.box(8.9, 2.6, 4.6, 3.2, "nodes", fc="#f3f4f6", ec="#555"); c.box(0, -.6, 8.6, 2.9, "", fc="#dbeafe", ec="#2563eb"); c.box(8.9, -.6, 4.6, 2.9, "scopes: Parade", fc="#fff1a8", ec="#d97706")
    for i, t in enumerate(("Lift", "Gamma", "Gain")): c.circ((1.7 + i * 2.6, 1.1), .75, fc="white"); c.txt((1.7 + i * 2.6, -.1), t)
    c.save(S, k)
# 4
sh(4, 2, "OBS: Settings, Video.", "ob_s0", (155, 0, 1145, 770))
sh(4, 3, "The list Sources: the lowest line stands at the back. A right click on a source opens this menu: here is Transform, and at the end Filters.", "ob_ctx", (0, 0, 1300, 790))
sh(4, 4, "The window Filters: Chroma Key. Similarity and smoothness are covered: find your own values.", "ob_fil", (0, 0, 1000, 715), [(480, 432, 485, 34), (480, 475, 485, 34)]); here(4, "b", 4)
sh(4, 5, "The title: a colored box and a text above it, in the lower third.", "ob1", (0, 20, 1300, 780))
sh(4, 6, "Show Transition stands in the menu of the group (right click).", "ob_ctx", (320, 540, 760, 800))
te(4, 9, "The check of the wall without a key.", ["python3 check.py key media/green.mp4"])
# 5
here(5, "b2", 2); here(5, "b", 3)
@step(5, 5, "The two tracks after this step. Only the sound of shot 3 moves its beginning to the left; the sound of shot 2 becomes shorter.")
def f(k):
    c = ckt.Ckt(U=.5); s = 1.05
    for y, off in ((1.4, 0), (0, .5)):
        for a, b, t, m in ((0, 3, "1", "#dbeafe"), (3, 5, "2", "#e8f5e9"), (5, 8, "3", "#fff1a8"), (8, 10, "4", "#dbeafe"), (10, 13, "5", "#e8f5e9")): a -= off if t == "3" else 0; b -= off if t == "2" else 0; c.box(a * s, y, (b - a) * s, 1, t, fc=m, ec="#444", r=0)
    c.txt((-1, 1.9), "picture"); c.txt((-1, .5), "sound"); c.line([(5 * s, -.5), (5 * s, 2.9)], ls="--", c="#c2410c"); c.txt((5 * s, 3.2), "5.0 s", c="#c2410c"); c.arrow((5 * s, -.6), (4.5 * s, -.6), c="#c2410c"); c.txt((4.75 * s, -1.05), "15 frames", c="#c2410c"); c.save(S, k)
te(5, 7, "The check of clip A alone: it names the wrong shots one after the other.", ["python3 check.py edit media/clip_A.mp4"], head=6)
step(5, 8, "One line of an EDL (an example, not from your list): number, reel, track, cut, in and out of the source, in and out of the edit.")(code(S, "", 1, 4, text="TITLE: EXAMPLE\nFCM: NON-DROP FRAME\n\n001  CLIP_X  V  C  00:00:10:00 00:00:12:00 00:00:00:00 00:00:02:00", title=ED + "cut.edl", com="*", hl=["001"], cols=80))
# 6
@step(6, 4, "The same part of one frame, enlarged: CRF 18 and CRF 33.")
def f(k): v = "crop=240:180:300:480,scale=960:720:flags=neighbor"; pair(k, [frame("/tmp/run/bprod/crf18.mp4", 4, v), frame("/tmp/run/bprod/crf33.mp4", 4, v)], ["CRF 18", "CRF 33"])
here(6, "b", 6)
te(6, 3, "The check of the file with CRF 33.", [("cp /tmp/run/bprod/crf33.mp4 .; python3 check.py encode crf33.mp4", "python3 check.py encode crf33.mp4")])
@step(6, 5, "The table for the four presets.")
def f(k): sheet(S, k, [["preset", "time (s)", "SSIM", "Mbit/s"], ["ultrafast", "", "", ""], ["veryfast", "", "", ""], ["medium", "", "", ""], ["slow", "", "", ""]], widths=[140, 120, 120, 120])
# 7
te(7, 3, "The end of the output. I is the loudness of the whole clip (covered).", [("ffmpeg -hide_banner -i media/clip_A.mp4 -af ebur128 -f null - 2>&1 | grep -A2 'Integrated'", "ffmpeg -i media/clip_A.mp4 -af ebur128 -f null -")], mask=[r"I: +(\S+) LUFS"]); here(7, "b", 3)
@step(7, 2, "The list as a line of 60 seconds.")
def f(k):
    c = ckt.Ckt(U=.5); s = .24; t = 0
    for n, l in (("C", 5), ("A", 10), ("B", 10), ("D", 5), ("C", 5), ("E", 10), ("A", 10), ("D", 5)): c.box(t * s, 0, l * s, 1.1, n, fc="#ffe4d5" if n == "C" else "#dbeafe", ec="#444", r=0); c.txt((t * s, -.35), str(t), fs=9.5); t += l
    c.txt((60 * s, -.35), "60 s", fs=9.5); c.save(S, k)
step(7, 4, "The list file for -f concat (the names are an example).")(code(S, "", 1, 4, text="file 'C_ready.mp4'\nfile 'A_ready.mp4'\nfile 'B_ready.mp4'\n…", title=ED + "list.txt", com="*", cols=50))
te(7, 6, "The check of a single clip: every place of the minute is tested.", ["python3 check.py playout media/clip_A.mp4"], head=6)
sh(7, 7, "VLC: Media, Open Network Stream. Write udp://@:1234.", "vl3", (0, 0, 992, 420))
# 8
sh(8, 2, "The waveform in the free program Aegisub. Subtitle Edit has the same parts: waveform, times, text, and the list below.", "ae1", (0, 0, 1102, 560))
sh(8, 4, "Drag the red line to the beginning of the voice, and the blue line to its end. The times in this example are not right yet.", "ae1", (0, 88, 1102, 345), part="w"); here(8, "b", 4)
sh(8, 6, "The column CPS: 20 is red, because it is too fast.", "ae1", (0, 460, 640, 520))
step(8, 8, "The form of an .srt file: number, times, one or two lines, empty line.")(code(S, "", 1, 9, text="1\n00:00:01,000 --> 00:00:03,000\nAt the prow I carved the head,\n\n2\n00:00:03,100 --> 00:00:05,000\nwith open mouth\nand forked tongue thrust out.\n", title=ED + "news.srt", com="*", cols=50))
te(8, 8, "What the check says about this example.", [("printf '1\\n00:00:01,000 --> 00:00:03,000\\nAt the prow I carved the head,\\n\\n2\\n00:00:03,100 --> 00:00:05,000\\nwith open mouth\\nand forked tongue thrust out.\\n' > news.srt; python3 check.py captions news.srt", "python3 check.py captions news.srt")], part="t", mask=[r"voice at (\S+) s"])
# 9
@step(9, 1, "The beginning of a script (your text and shots may be different).")
def f(k): sheet(S, k, [["Time", "Picture", "Sound", "Graphic"], ["0 to 4 s", "speaker in the studio", "voice", "name title"], ["4 to 10 s", "clip B", "voice, quiet music", ""], ["10 to 16 s", "clip D", "voice, quiet music", "graphic"], ["…", "", "", ""]], widths=[130, 260, 230, 150])
@step(9, 4, "The tracks of the project.")
def f(k):
    c = ckt.Ckt(U=.5); R = (("titles", [(1, 4), (12, 16)], "#fff1a8"), ("picture", [(0, 4), (4, 10), (10, 16), (16, 21), (21, 28)], "#dbeafe"), ("voice", [(0.6, 26)], "#e8f5e9"), ("music", [(4, 28)], "#ffe4d5"))
    for i, (t, B, m) in enumerate(R):
        y = -i * 1.3; c.txt((-1, y + .5), t)
        for a, b in B: c.box(a * .45, y, (b - a) * .45, 1, "", fc=m, ec="#444", r=0)
    c.save(S, k)
@step(9, 5, "Safe area: keep all text inside the inner frame (90% of width and height).")
def f(k):
    im = Image.open(f"{MEDIA}/studio.png").convert("RGB").resize((1000, 562)); d = ImageDraw.Draw(im); d.rectangle((50, 28, 950, 534), outline="#ffffff", width=3); d.rectangle((90, 400, 520, 500), fill="#123a7a"); d.text((110, 415), "NAME", font=font(30, True, True), fill="#fff"); d.text((110, 455), "Campus Culture", font=font(24, False, True), fill="#fff"); out(S, k, im)
te(9, 9, "The check of a single clip: the list of what a program needs.", ["python3 check.py program media/clip_A.mp4"])

"""Pictures inside the lab steps. <slug>_stepfigs.py calls step(n, k, caption)(function) or here(n, "b", k) to move an existing figure into step k.
The terminal, editor and window pictures are made from the real files and the real programs. Values that the lab asks for are covered with ?"""
import os, re, signal, subprocess, tempfile, time, shutil, pathlib
from PIL import Image, ImageDraw, ImageFont
import ckt, labfig
from labfig import REG, SHOTS
LABS = ckt.ROOT / "tools/labs"; FD = "/usr/share/fonts/truetype/dejavu/"; X = os.environ.get("XDISP", ":99"); XE = dict(os.environ, DISPLAY=X, LIBGL_ALWAYS_SOFTWARE="1")
_F = {}
def font(n, b=False, sans=False): return _F.setdefault((n, b, sans), ImageFont.truetype(FD + ("DejaVuSans" if sans else "DejaVuSansMono") + ("-Bold" if b else "") + ".ttf", n))
def step(n, k, cap, part=""):
    def d(f): REG[f"lab{n}s{k}{part}"] = (n, f"s{k}", cap, f); return f
    return d
def here(n, part, k, cap=None):
    r = f"lab{n}{part}"; o = REG[r]; REG[r] = (n, f"s{k}", cap or o[2], o[3])
def out(slug, k, im, w=1000):
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.convert("RGB").save(ckt.ROOT / "content" / slug / "fig" / f"{k}.webp", quality=80, method=6)
def _win(title, body_h, w, dark):
    bg, bar = ("#14181f", "#2a303b") if dark else ("#ffffff", "#e6e8ec"); im = Image.new("RGB", (w, body_h + 44), bg); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 36), fill=bar)
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")): d.ellipse((14 + 22 * i, 12, 26 + 22 * i, 24), fill=c)
    d.text((w / 2, 18), title, font=font(16, sans=True), fill="#c9d1dc" if dark else "#444", anchor="mm"); d.rectangle((0, 0, w - 1, body_h + 43), outline="#3a4250" if dark else "#b9bec7"); return im, d
def term(slug, lines, title="Terminal", cols=70, mask=(), hl=(), dim=()):
    """lines: text; '$ ' at the start = a command that you type. mask: regular expressions, group 1 is covered. hl: parts of lines to mark."""
    def f(k):
        L = lines() if callable(lines) else lines; L = L.split("\n") if isinstance(L, str) else L; O = []
        for l in L:
            l = l.expandtabs(4).rstrip(); cmd = l.startswith("$ "); spans = []
            for m in mask:
                for x in re.finditer(m, l): spans.append(x.span(1))
            for a, b in spans: l = l[:a] + "?" * (b - a) + l[b:]
            first = True
            while True:
                O.append((l[:cols], cmd, first, [(a, b) for a, b in spans if a < cols] if first else [], any(h in l for h in hl), any(h in l for h in dim))); l = l[cols:]; first = False
                if not l: break
                l = "    " + l
        fs, lh = font(20), 27; cw = fs.getlength("M"); w = int(max(min(cols, max(len(o[0]) for o in O)) * cw + 36, 640)); im, d = _win(title, lh * len(O) + 14, w, True)
        for i, (t, cmd, first, sp, h, dm) in enumerate(O):
            y = 44 + lh * i
            if h: d.rectangle((8, y - 1, w - 9, y + lh - 2), fill="#3b3a1e")
            if cmd and first: d.text((18, y), "$", font=font(20, True), fill="#5ee08a"); d.text((18 + 2 * cw, y), t[2:], font=font(20, True), fill="#ffffff")
            else: d.text((18, y), t, font=fs, fill="#ffffff" if cmd else "#7f8896" if dm else "#cdd6e2")
            for a, b in sp: d.rounded_rectangle((18 + a * cw - 1, y + 1, 18 + b * cw + 1, y + lh - 4), 4, fill="#5a6374"); d.text((18 + (a + b) / 2 * cw, y + lh / 2 - 1), "?", font=font(18, True), fill="#ffffff", anchor="mm")
        out(slug, k, im)
    return f
KW = re.compile(r"\b(module|endmodule|input|output|reg|wire|assign|always|begin|end|if|else|case|endcase|default|localparam|parameter|posedge|negedge|task|endtask|initial|for|def|return|import|from|class|function|while|int|void|unsigned|const|include|self|in|not|and|or|None|True|False)\b")
def code(slug, path, a=1, b=None, hl=(), title=None, cols=66, com="//", text=None, notes={}):
    """A part of a file in an editor. hl: strings, their lines are marked. notes: {string: note at the end of the line}."""
    def f(k):
        T = (text() if callable(text) else text) if text else (LABS / path).read_text(errors="replace"); L = T.split("\n"); lo = next((i + 1 for i, l in enumerate(L) if a in l or " ".join(a.split()) in " ".join(l.split())), 0) if isinstance(a, str) else a; assert lo, ("not in the file", path, a); hi = lo + b if isinstance(a, str) else (b or len(L)); S = L[lo - 1:hi]
        fs, lh = font(20), 27; cw = fs.getlength("M"); g = 58; n = min(cols, max(len(l.expandtabs(4)) for l in S)); extra = max((len(l) + 3 + len(v) for l in S for h, v in notes.items() if h in l), default=0); w = int(max(g + max(n, extra) * cw + 24, 640)); im, d = _win(title or os.path.basename(path), lh * len(S) + 14, w, False)
        d.rectangle((1, 37, g - 12, im.height - 2), fill="#f3f4f6")
        for i, l in enumerate(S):
            y = 44 + lh * i; l = l.expandtabs(4)
            if any(h in l for h in hl): d.rectangle((g - 12, y - 1, w - 2, y + lh - 2), fill="#fff1a8"); d.polygon([(g - 11, y + 5), (g - 11, y + 19), (g - 3, y + 12)], fill="#d97706")
            d.text((g - 20, y + 3), str(lo + i), font=font(16), fill="#9aa1ad", anchor="ra"); l = l if len(l) <= cols else l[:cols - 1] + "…"
            c = l.find(com); c = 0 if com == "*" and l.startswith("*") else (-1 if com == "*" else c); c = len(l) if c < 0 else c; d.text((g, y), l[:c], font=fs, fill="#1f2937"); d.text((g + c * cw, y), l[c:], font=fs, fill="#3d8b57")
            if com != "*":
                for m in KW.finditer(l[:c]): d.text((g + m.start() * cw, y), m[0], font=fs, fill="#7c3aed")
            for h, v in notes.items():
                if h in l: d.text((g + (len(l) + 2) * cw, y), "← " + v, font=font(19, True), fill="#c2410c")
        out(slug, k, im)
    return f
def run(cmd, cwd, keep=None, drop=r"^\s*$", stdin="", head=None, files=(), timeout=120, show=None, sub=()):
    """Runs a command in a copy of tools/labs/<cwd> and gives '$ command' and its real output."""
    t = tempfile.mkdtemp(); d = pathlib.Path(t) / "x"; shutil.copytree(LABS / cwd, d, symlinks=True)
    for a, b in files: shutil.copy(d / a, d / b)
    for p, a, b in sub: q = d / p; s = q.read_text(); assert a in s, (p, a); q.write_text(s.replace(a, b))
    O = []
    for c in ([cmd] if isinstance(cmd, str) else cmd):
        sh = c if isinstance(c, str) else c[0]; r = subprocess.run(["bash", "-c", sh], cwd=d, input=stdin, capture_output=True, text=True, timeout=timeout, env={k: v for k, v in os.environ.items() if k != "DISPLAY"} | dict(TERM="dumb")); s = [l for l in (r.stdout + r.stderr).split("\n") if not re.search(drop + r"|X11 DISPLAY|disabling GUI|gnuplot graphics toolkit", l) and (not keep or re.search(keep, l))]
        if c is None: continue
        O += ["$ " + (c if isinstance(c, str) else c[1])] + (s[:head] + ["…"] if head and len(s) > head else s)
    shutil.rmtree(t); return O
NG = r"^\s*$|^Note|^Doing|Circuit:|^Reference|Using|emperature|Total|Warn|SPARSE|tran simul|Initial|^-+$|^Node|branch|TEMP|DRAM|size|rows|Rows|Compat|compat"
def ng(slug, path, mask=(), show=None, sub=(), title="ngspice", keep=r"=", **o):
    c, f = path.split("/"); return term(slug, lambda: [re.sub(r"\s+(targ|from|at)=.*", "", l) for l in run([(f"ngspice -b {f} </dev/null", f"ngspice {f}")], c, keep=keep, drop=NG, sub=[(f, *s) for s in sub])], title, mask=mask, **o)
def xshot(cmd, name, size=(900, 600), wait=4, cwd=None, after=None, stdin=None, all=False):
    """Starts a program on the virtual screen, gives its window the size and takes the picture."""
    p = subprocess.Popen(cmd, cwd=cwd, env=XE, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=os.setsid); q = tempfile.mktemp(suffix=".png")
    try:
        if stdin: p.stdin.write(stdin.encode()); p.stdin.flush()
        x = lambda *a: subprocess.run(["xdotool", *map(str, a)], env=XE, capture_output=True, text=True).stdout.split(); w = []
        for _ in range(80):
            time.sleep(.5); w = x("search", "--onlyvisible", "--name", name)
            if w: break
        assert w, ("no window", name); time.sleep(wait); w = x("search", "--onlyvisible", "--name", name)[-1]; x("windowsize", w, *size); x("windowmove", w, 0, 0); x("windowraise", w); time.sleep(1.5)
        if after: subprocess.run(["bash", "-c", after], env=dict(XE, W=w)); time.sleep(1.5)
        subprocess.run(["import", "-window", "root", "-crop", f"{size[0]}x{size[1]}+0+0", "+repage", q], env=XE, check=True); return Image.open(q).convert("RGB")
    finally:
        try: os.killpg(p.pid, signal.SIGTERM); time.sleep(.5); os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
        p.wait()
def ngplot(slug, path, sub=(), size=(760, 480), wait=1.5, pre="", plots=None):
    """The real plot window of ngspice."""
    def f(k):
        t = (LABS / path).read_text()
        for a, b in sub: assert a in t, a; t = t.replace(a, b)
        if plots: t = re.sub(r"\n\s*plot [^\n]*", "", t); t = t.replace(".endc", f"plot {plots}\n.endc", 1)
        d = tempfile.mkdtemp(); open(d + "/x.sp", "w").write(t.replace(".control\n", ".control\nset xbrushwidth=2\n" + pre, 1)); im = xshot(["script", "-qc", "ngspice x.sp", "/dev/null"], r"^[a-z]+[0-9]+: ", size, wait, d); out(slug, k, im.crop((0, 0, size[0] - 102, size[1])))
    return f
def sheet(slug, k, rows, widths=None, bar=None, hl=(), first=1, cols="ABCDEFGHIJKLMNOP"):
    """Drawing of a spreadsheet. bar: text of the formula bar. hl: marked cells such as 'C5'."""
    n = max(map(len, rows)); fs = font(18, sans=True); W = widths or [max(int(max(fs.getlength(str(r[i])) if i < len(r) else 0 for r in rows)) + 22, 60) for i in range(n)]
    h, g, t = 31, 48, 44 if bar else 0; im = Image.new("RGB", (g + sum(W) + 1, t + h * (len(rows) + 1) + 1), "#fff"); d = ImageDraw.Draw(im)
    if bar: d.rectangle((0, 0, im.width, t), fill="#eef0f3"); d.rectangle((g, 7, im.width - 8, t - 7), fill="#fff", outline="#b9bec7"); d.text((8, t / 2), "fx", font=font(18, True, True), fill="#666", anchor="lm"); d.text((g + 8, t / 2), bar, font=font(18), fill="#111", anchor="lm")
    d.rectangle((0, t, im.width, t + h), fill="#e6e8ec"); d.rectangle((0, t, g, im.height), fill="#e6e8ec"); x = g
    for i, w in enumerate(W):
        d.text((x + w / 2, t + h / 2), cols[i], font=font(16, sans=True), fill="#444", anchor="mm")
        for j, r in enumerate(rows):
            y = t + h * (j + 1); v = str(r[i]) if i < len(r) else ""
            if i == 0: d.text((g / 2, y + h / 2), str(first + j), font=font(16, sans=True), fill="#444", anchor="mm")
            m = f"{cols[i]}{first + j}" in hl; num = re.fullmatch(r"[−\-+\d., %₱?…]+", v)
            if m: d.rectangle((x + 1, y + 1, x + w - 1, y + h - 1), fill="#fff1a8")
            d.text((x + w - 9 if num else x + 9, y + h / 2), v, font=font(18, j == 0 and first == 1, True), fill="#111", anchor="rm" if num else "lm"); d.rectangle((x, y, x + w, y + h), outline="#2563eb" if m else "#d0d4da", width=2 if m else 1)
        x += w
    out(slug, k, im)
def cover(slug, name, src, rects, crop=None, width=1000, label="?"):
    """A picture from SHOTS with boxes over the values that the lab asks for. rects: x, y, w, h in the pixels of the source."""
    def f(k):
        im = Image.open(f"{SHOTS}/{src}.png").convert("RGB"); d = ImageDraw.Draw(im)
        for x, y, w, h in rects: d.rounded_rectangle((x, y, x + w, y + h), 4, fill="#5a6374"); d.text((x + w / 2, y + h / 2), label, font=font(max(11, min(18, int(h * .8))), True), fill="#fff", anchor="mm")
        im = im.crop(crop) if crop else im
        if crop and im.height > im.width:   # cut the empty end of a high picture
            import numpy as np; a = np.asarray(im).astype(int); r = np.nonzero((a.max(1) - a.min(1)).max(1) > 40)[0]; im = im.crop((0, 0, im.width, min(im.height, int(r.max()) + 14)))
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS) if im.width < 620 else im; out(slug, k, im, width)
    return f
def pic(slug, src, crop=None): return cover(slug, "", src, [], crop)
def octplot(slug, path, extra="", sub=(), files=(), fig=None, pre="", timeout=200):
    """The plot window of Octave: runs tools/labs/<path> and saves its figure."""
    def f(k):
        c, n = path.split("/", 1); t = tempfile.mkdtemp(); d = pathlib.Path(t) / "x"; shutil.copytree(LABS / c, d); s = (d / n).read_text()
        for a, b in sub: assert a in s, a; s = s.replace(a, b)
        (d / "zz.m").write_text(pre + s + f"\n{extra}\n" + (f"figure({fig});" if fig else "") + f'set(gcf,"paperunits","inches","paperposition",[0 0 6.6 4]); print("-dpng","-r130","{t}/o.png");\n'); r = subprocess.run(["octave", "--no-gui", "zz.m"], cwd=d, capture_output=True, text=True, timeout=timeout)
        assert os.path.exists(t + "/o.png"), r.stderr[-600:]; out(slug, k, Image.open(t + "/o.png")); shutil.rmtree(t)
    return f
def octv(slug, path, mask=(), cols=76, sub=(), **o):
    c, f = path.split("/", 1); return term(slug, lambda: run([(f"octave --no-gui {f}", f"octave {f}")], c, drop=r"^\s*$|iconv|warning|Communication|uses a one|Octave interpreter|will not|example, if|notice|The gnuplot|of limitations|reference pres|gnuplot|qt toolkit", sub=[(f, *s) for s in sub], **o), mask=mask, cols=cols)

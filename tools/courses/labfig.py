"""Figures of the labs: content/<slug>/fig/lab<n><part>.svg or .webp, and the captions in content/<slug>/labfigs.json (labkit.write reads them).
part "" = below the goal, part "b" = after the steps, <slug>_stepfigs.py = inside the steps. Run: python3 <slug>_labfigs.py [names]"""
import json, sys, os, re
from figkit import *
import figkit, ckt
import matplotlib.pyplot as plt
pi = math.pi; REG = {}; SHOTS = os.environ.get("SHOTS", "/tmp/shot")
def lab(n, cap, part=""):
    def d(f): REG[f"lab{n}{part}"] = (n, "b" if part.startswith("b") else "a", cap, f); return f
    return d
def L(ck_, *a, **k): ck_.line(list(a), **k)
def plot(w=4.7, h=2.5, xl="", yl="", n=1):
    fig, ax = plt.subplots(1, n, figsize=(w, h)); A = [ax] if n == 1 else list(ax)
    for a in A: a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=9.5); a.set_xlabel(xl, fontsize=10.5); a.grid(alpha=.25)
    A[0].set_ylabel(yl, fontsize=10.5); fig.tight_layout(); return fig, (A[0] if n == 1 else A)
def bare(a): a.set_xticks([]); a.set_yticks([]); a.grid(False)
def shot(slug, name, src, crop=None, width=1000):
    """Screenshot from SHOTS (not kept in the repository) → webp."""
    from PIL import Image
    p = f"{SHOTS}/{src}.png"
    if not os.path.exists(p): return
    im = Image.open(p).convert("RGB"); im = im.crop(crop) if crop else im
    if im.width < 600: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    if im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(ckt.ROOT / "content" / slug / "fig" / f"{name}.webp", quality=82, method=6)
def picture(slug, name, src, crop=None): return lambda k: shot(slug, name, src, crop)
def go(slug):
    import importlib, pathlib
    if (pathlib.Path(__file__).parent / f"{slug}_stepfigs.py").exists(): importlib.import_module(f"{slug}_stepfigs")   # pictures inside the steps
    names = [k for a in sys.argv[1:] for k in REG if k == a or a not in REG and re.fullmatch(a, k)] or list(REG)   # names or regular expressions
    bad = 0
    for k in names:
        try: REG[k][3](k)
        except Exception as e: bad += 1; print("ERROR", k, repr(e)[:300])
    if bad: sys.exit(1)
    d = ckt.ROOT / "content" / slug; out = {}
    for k, (n, pos, cap, _) in REG.items():
        f = next((x for x in (f"{k}.svg", f"{k}.webp") if (d / "fig" / x).exists()), None); assert f, k; out.setdefault(str(n), []).append(dict(src=f"../../content/{slug}/fig/{f}", cap=cap, pos=pos))
    (d / "labfigs.json").write_text(json.dumps(out, ensure_ascii=False, indent=0)); print(slug, len(names), "figures, labs:", " ".join(sorted(out, key=int)))
def spice(path, xs, sub=()):
    """Run a netlist of tools/labs with its start values and return the vectors xs (first the time or sweep). The .control part is replaced."""
    import subprocess, tempfile
    t = (ckt.ROOT / "tools/labs" / path).read_text().split(".control")[0]
    for a, b in sub: assert a in t, a; t = t.replace(a, b)
    d = tempfile.mkdtemp(); cmd = "" if "\n.tran" in t else xs[0]; v = xs if "\n.tran" in t else xs[1:]
    open(d + "/x.sp", "w").write(t + f".control\nset wr_singlescale\n{cmd or 'run'}\nwrdata {d}/o.txt {' '.join(v)}\n.endc\n.end\n")
    subprocess.run(["ngspice", "-b", d + "/x.sp"], capture_output=True, timeout=300); return np.loadtxt(d + "/o.txt").T

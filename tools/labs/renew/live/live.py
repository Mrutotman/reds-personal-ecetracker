"""Live view of the renewable energy labs: your numbers in a landscape with real weather.

  python3 live/live.py pv.sp          Lab 2: the solar module, its cells and their heat
  python3 live/live.py roof           Lab 3: sun, shadow and energy for each hour of the year
  python3 live/live.py rotor.m        Lab 4: your blades on a turbine
  python3 live/live.py penstock.inp   Lab 5: your pipe on the hill
  python3 live/live.py village.m      Project: the island, hour by hour through one year

Then open http://localhost:8392/ and leave it open. Save your file, and the picture changes.
Needs Python 3.8 or newer, and ngspice (pv.sp) or GNU Octave (rotor.m, village.m). No other packages."""
import http.server, json, math, os, re, shutil, subprocess, sys, tempfile, threading, time, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
def tool(names, env, what):
    n = os.environ.get(env) or next((shutil.which(x) for x in names if shutil.which(x)), None)
    if not n: raise RuntimeError(f"{what} is not found. Install it, or tell me where it is: set {env}=...")
    return n
def run(cmd, cwd, sec=300):
    e = dict(os.environ); e.pop("DISPLAY", None)
    try: r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace", timeout=sec, env=e); return r.stdout + "\n" + r.stderr
    except subprocess.TimeoutExpired: raise RuntimeError(f"The program needs more than {sec} seconds. Look at your file.")
def table(f): return [[float(x) for x in l.split()] for l in open(f)] if os.path.exists(f) else []
def weather():
    R = [l.split(",") for l in open(os.path.join(UP, "ilocos.csv")).read().splitlines()]; k = R[1]; return dict(lat=float(k[5]), lon=float(k[6]), place=k[2], ghi=[int(r[5]) for r in R[3:]], dni=[int(r[6]) for r in R[3:]], dhi=[int(r[7]) for r in R[3:]], t=[float(r[8]) for r in R[3:]], w=[float(r[9]) for r in R[3:]])

def module(file):
    text = open(file, encoding="utf-8", errors="replace").read(); d = tempfile.mkdtemp(); out = os.path.join(d, "w.txt").replace("\\", "/"); L = []
    for l in text.splitlines():
        L.append(l)
        if l.strip().startswith("meas dc heat_cell"): L += ["let zv = v(m3)", "let zi = i(Vo)", "let zc = v(c)", "let zx = v(m1)", "let zy = v(m2)", "set wr_singlescale", f"wrdata {out} zv zi zc zx zy"]
    open(os.path.join(d, "r.sp"), "w").write("\n".join(L) + "\n"); o = run([tool(["ngspice_con", "ngspice"], "NGSPICE", "ngspice"), "-b", "r.sp"], d); R = table(out); shutil.rmtree(d, True)
    if len(R) < 20: raise RuntimeError("ngspice did not finish:\n" + "\n".join(o.strip().splitlines()[-6:]))
    R = [r for r in R if r[2] >= -.02][::5]; p = {k: float(v) for k, v in re.findall(r"(I0|RS|SHADE|BYPASS)=([\d.e+-]+)", "\n".join(l for l in text.splitlines() if l.startswith(".param I0")))}; num = {k.lower(): float(v) for k, v in re.findall(r"^\s*(\w+)\s*=\s*([-+]?\d[\d.]*(?:e[-+]?\d+)?)", o, re.M | re.I)}
    say = [l for l in re.findall(r"echo (.+)", text) if l in o and not l.startswith("CODE")]
    return dict(kind="module", title="Lab 2: Look inside a solar module", v=[r[1] for r in R], i=[r[2] for r in R], cell=[r[3] for r in R], m1=[r[4] for r in R], m2=[r[5] for r in R], param=p, num={k: num[k] for k in ("voc", "isc", "pmax", "vmp", "imp", "heat_cell") if k in num}, say=say, code=(re.search(r"CODE (\d+)", o) or [0, None])[1])
def roof(file): return dict(kind="roof", title="Lab 3: Design a solar roof", weather=weather(), say=[], code=None, num={}, param={})
def octave(file, more):
    d = tempfile.mkdtemp(); text = "\n".join(l for l in open(file, encoding="utf-8", errors="replace").read().splitlines() if not l.startswith("if ! isempty(getenv")); 
    for x in os.listdir(os.path.dirname(os.path.abspath(file))) + os.listdir(UP):
        for q in (os.path.dirname(os.path.abspath(file)), UP):
            s = os.path.join(q, x)
            if x.endswith((".csv", ".txt")) and os.path.isfile(s) and not os.path.exists(os.path.join(d, x)): shutil.copy(s, d)
    open(os.path.join(d, "run_live.m"), "w", encoding="utf-8").write(text + "\n" + more + "\n"); o = run([tool(["octave-cli", "octave"], "OCTAVE", "GNU Octave"), "--no-gui", "run_live.m"], d); R = table(os.path.join(d, "out.txt")); Q = table(os.path.join(d, "out2.txt")); shutil.rmtree(d, True); e = re.findall(r"^error: .*", o, re.M)
    if e or not R: raise RuntimeError("\n".join(e[:4]) or "Octave did not finish:\n" + "\n".join(o.strip().splitlines()[-6:]))
    return o, R, Q
def rotor(file):
    o, R, Q = octave(file, 'q = [r; chord; twist]\'; save("-ascii", "out.txt", "q"); q = [T; C]\'; save("-ascii", "out2.txt", "q");'); f = lambda a: (lambda m: float(m[1]) if m else None)(re.search(a, o))
    c = re.search(r"CODE (\d+)", o); return dict(kind="rotor", title="Lab 4: Design the blade of a wind turbine", r=[x[0] for x in R], chord=[x[1] for x in R], twist=[x[2] for x in R], tsr=[x[0] for x in Q], cp=[x[1] for x in Q], num={"cp at tip speed ratio 6": f(r"ratio 6: (-?\d+\.?\d*)"), "best cp": f(r"Best Cp (-?\d+\.?\d*)"), "best angle of attack": f(r"angle of attack (-?\d+\.?\d*)")}, param={}, say=[] if c else [re.sub(r"^not right yet: ", "", (re.search(r"not right yet.*", o) or ["the rotor is not right yet"])[0])], code=c and c[1])
def pipe(file):
    T = {}; s = None
    for l in open(file, encoding="utf-8", errors="replace"):
        l = l.split(";")[0].strip()
        if l.startswith("["): s = l.strip("[]").upper(); T[s] = []
        elif l and s: T[s].append(l.split())
    z = {j[0]: float(j[1]) for j in T["JUNCTIONS"]}; q = {j[0]: float(j[2]) if len(j) > 2 else 0 for j in T["JUNCTIONS"]}; res, head = T["RESERVOIRS"][0][0], float(T["RESERVOIRS"][0][1]); P = [dict(name=p[0], a=p[1], b=p[2], L=float(p[3]), d=float(p[4]) / 1000, C=float(p[5]), K=float(p[6]) if len(p) > 6 else 0) for p in T["PIPES"]]
    Q = sum(q.values()) / 1000; H = {res: head}; out = []
    for p in P: v = Q / (math.pi * p["d"]**2 / 4); h = 10.667 * p["L"] * Q**1.852 / (p["C"]**1.852 * p["d"]**4.871) + p["K"] * v * v / 19.62; H[p["b"]] = H[p["a"]] - h; out.append(dict(name=p["name"], d=p["d"] * 1000, v=round(v, 2), loss=round(h, 2), L=p["L"])); Q -= q.get(p["b"], 0) / 1000
    end = P[-1]["b"]; use = H[end] - z[end]; q0 = q[end] / 1000; kw = .72 * 9.81 * q0 * use; low = [k for k in z if H[k] - z[k] < 0]; say = [f"the pressure at {k} is negative: the pipe sucks air or is pressed flat" for k in low] + ([f"{100 * (1 - use / head):.0f}% of the height is lost. 10% is the goal"] if use < .9 * head else [])
    return dict(kind="pipe", title="Lab 5: A small water power plant", head=head, node=[dict(name=k, z=z[k], p=round(H[k] - z[k], 1)) for k in z], pipes=out, num={"height left at the turbine": round(use, 1), "power in kW": round(kw, 1), "height lost in %": round(100 * (1 - use / head), 1)}, param={p["name"] + " diameter": f'{p["d"]:.0f} mm' for p in out}, say=say, code=None)
def village(file):
    o, R, _ = octave(file, 'q = [load_; PV * pv1; NW * w1; Dg; S]\'; q = [q; PV NW CAP cost ren]; save("-ascii", "out.txt", "q");'); PV, NW, CAP, cost, ren = R[-1]; R = R[:-1]; c = re.search(r"CODE (\d+)", o); f = lambda a: float((re.search(a, o) or [0, "0"])[1]); w = weather()
    miss = f(r"missing ([\d.]+)"); say = ([f"{miss:.0f} kWh are missing in the year"] if miss >= .5 else []) + ([f"only {ren:.1f}% renewable: 85% or more"] if ren < 85 else []) + ([f"{cost:.2f} pesos for each kWh: at most 10.50"] if cost > 10.5 else [])
    return dict(kind="village", title="Final project: light for an island", weather=dict(ghi=w["ghi"], dni=w["dni"], w=w["w"], lat=w["lat"], lon=w["lon"]), pv=PV, nw=NW, cap=CAP, **{k: [round(r[i], 2) for r in R] for i, k in enumerate(("load", "sun", "wind", "gen", "soc"))}, num={"pesos for each kWh": round(cost, 2), "renewable in %": round(ren, 1), "hours of diesel": f(r"in (\d+) hours"), "thrown away in kWh": f(r"thrown away (\d+)")}, param={"PV": f"{PV:.0f} kWp", "wind turbines": f"{NW:.0f}", "battery": f"{CAP:.0f} kWh"}, say=say, code=c and c[1])
KIND = {"pv.sp": module, "rotor.m": rotor, "penstock.inp": pipe, "village.m": village, "roof": roof}

class Watch(threading.Thread):
    def __init__(s, file, make): super().__init__(daemon=True); s.file, s.make, s.seen, s.n, s.busy, s.res = file, make, None, 0, True, {}
    def run(s):
        while True:
            try: m = os.path.getmtime(s.file)
            except OSError: time.sleep(.5); continue
            if m != s.seen:
                s.seen, s.busy = m, True
                try: s.res = s.make(s.file)
                except Exception as e: s.res = dict(error=str(e) if isinstance(e, RuntimeError) else f"I cannot read this file: {e!r}")
                s.n += 1; s.busy = False; r = s.res; print(time.strftime("%H:%M:%S"), r.get("error") or ("CODE " + r["code"] if r["code"] else "; ".join(r["say"]) or "ready"), flush=True)
            time.sleep(.5)
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".glb": "model/gltf-binary"}
def serve(w, port=8392):
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def out(s, b, kind="application/json", code=200): b = b if isinstance(b, bytes) else json.dumps(b).encode(); s.send_response(code); s.send_header("Content-Type", kind); s.send_header("Content-Length", str(len(b))); s.send_header("Cache-Control", "no-store" if kind == "application/json" else "max-age=60"); s.end_headers(); s.wfile.write(b)
        def do_GET(s):
            if (s.headers.get("Host") or "").rsplit(":", 1)[0] not in ("localhost", "127.0.0.1"): return s.out({}, code=403)
            p = urllib.parse.unquote(urllib.parse.urlparse(s.path).path)
            if p == "/n": return s.out(dict(n=w.n, busy=w.busy, file=os.path.basename(w.file)))
            if p == "/result": return s.out(w.res)
            f = os.path.realpath(os.path.join(HERE, "index.html" if p == "/" else p.lstrip("/")))
            if not f.startswith(HERE + os.sep) or os.path.splitext(f)[1] not in TYPES or not os.path.isfile(f): return s.out({}, code=404)
            s.out(open(f, "rb").read(), TYPES[os.path.splitext(f)[1]])
    for q in range(port, port + 20):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start(); return f"http://localhost:{q}/"
def main():
    a = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__); f = os.path.join(UP, "ilocos.csv") if a == "roof" else next((x for x in (a, os.path.join(UP, a)) if os.path.isfile(x)), None) or sys.exit(f"There is no file {a}.")
    k = "roof" if a == "roof" else os.path.basename(f)
    if k not in KIND: sys.exit("I know these files: " + ", ".join(KIND))
    w = Watch(f, KIND[k]); print(f"Your file: {f}\nOpen this page: {serve(w)}\nSave your file, and the picture changes. Ctrl+C ends it.", flush=True); w.start()
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: print()
if __name__ == "__main__": main()

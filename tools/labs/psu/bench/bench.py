"""Live bench: your circuit file on a real board, with an oscilloscope and a thermal camera.

  python3 bench/bench.py buck.sp        (or supply.sp, linear.sp, flyback.sp, inductor.sp, loop.sp, mains.sp, charger.sp, project.sp; and inverter.sp in the renewable energy labs)

Then open http://localhost:8391/ and leave it open. Change the values in your file and save it: the bench starts ngspice again,
and shows the new waves, currents and temperatures. The CODE is the same as with "ngspice buck.sp".
Needs Python 3.8 or newer and ngspice. No other packages."""
import http.server, json, math, os, re, shutil, subprocess, sys, tempfile, threading, time, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
AIR = 25

# ------------------------------------------------------------------ numbers from the waves
def avg(t, y):
    """Mean over the time (the steps of ngspice are not equal)."""
    s = sum((t[i + 1] - t[i]) * (y[i] + y[i + 1]) / 2 for i in range(len(t) - 1)); return s / (t[-1] - t[0]) if len(t) > 1 and t[-1] > t[0] else y[0]
def rms(t, y): return math.sqrt(avg(t, [v * v for v in y]))
class W:
    """The waves of one run: w.vsw is a list, w.t the time. w.f(lambda i: ...) computes a new list."""
    def __init__(s, d, p, n): s.__dict__.update(d); s.p, s.n = p, n
    def f(s, g): return [g(i) for i in range(len(s.t))]
    def avg(s, y): return avg(s.t, y if isinstance(y, list) else s.f(y))
    def rms(s, y): return rms(s.t, y)
def ferrite(f, db, vol):
    """Core loss of ferrite N87 at 100 degrees (Steinmetz numbers: OpenMagnetics MAS, from the TDK data sheet)."""
    k, a, b, c = (3.0336, 1.5224, 2.8879, .344) if f <= 150e3 else (1.191e-4, 2.1879, 2.3354, .804); return k * f**a * (db / 2)**b * c * vol

# ------------------------------------------------------------------ the nine circuits
# waves: name -> what ngspice writes. after: write the waves after this line. rate: thermal resistance to the air (K/W), top: highest temperature.
# heat: part -> watts. flow: current, color, way over the board (part.pad). win: windows of the oscilloscope. ch: channels.
def buck_heat(w, vin=12):
    iq = [max(0, x) for x in w.iin]; idd = w.f(lambda i: max(0, w.il[i] - w.iin[i])); q = w.p
    return {"Q1": w.avg(lambda i: iq[i] * max(0, vin - w.vsw[i])), "D1": w.avg(lambda i: idd[i] * max(0, -w.vsw[i])), "L1": rms(w.t, w.il)**2 * .015, "C2": q.get("ESR", 0) * w.avg([(x - w.avg(w.il))**2 for x in w.il])}
BUCKFLOW = [("iin", "#ff5a3c", "J1.1 C1.1 C3.1 Q1.2 Q1.3"), ("id", "#37a6ff", "D1.2 D1.1 Q1.3"), ("il", "#ffc531", "Q1.3 L1.1 L1.2 C2.1 J2.2"), ("iret", "#8fe08a", "J2.1 C2.2 D1.2"), ("iin", "#ff5a3c", "D1.2 C3.2 C1.2 J1.2")]
def fly_heat(w):
    on = w.f(lambda i: w.vg[i] > 2.5); isec = [max(0, x) for x in w.isec]
    return {"Q1": w.avg(lambda i: max(0, w.vd[i]) * max(0, w.ip[i]) if on[i] else 0) + .5 * 60e-12 * 200**2 * 65e3, "RSN": w.avg([(x - 120)**2 for x in w.vcl]) / w.p["RSN"], "DO": w.avg(lambda i: isec[i] * max(0, w.vs[i] - w.vout[i])),
            "T1": ferrite(65e3, w.p["Lp"] * max(w.ip) / (60 * 52.5e-6), 2.99e-6) + .35 * rms(w.t, w.ip)**2 + .02 * rms(w.t, isec)**2, "CO": .015 * avg(w.t, [(x - 2)**2 for x in isec])}
def charge_time(t): return f"{t:.0f} min"
LAB = {
 "supply": dict(n=1, title="Test a power supply", board="supply", waves=dict(vout="v(out)"), add=lambda w: dict(iload=[w.p["IL"]] * len(w.t)), after="meas tran vmin", ch=[("vout", "Output, only the ripple", "V", "#ffd23c", 1)],
    win=[("20 ms", 0, 1), ("switching, 40 µs", .5, .5020)], heat=lambda w: {}, rate={}, flow=[("iload", "#ff5a3c", "PS1.4 J2.2"), ("iload", "#37a6ff", "J2.1 PS1.3")]),
 "linear": dict(n=2, title="Linear regulator", board="linear", waves=dict(vin="v(in)", vout="v(out)", vz="v(z)"), after="dc Vin", x=("Input voltage", "V"), ch=[("vin", "Input", "V", "#ff7a59", 0), ("vout", "Output", "V", "#ffd23c", 0)],
    win=[("9 to 20 V", 0, 1)], point=lambda w, i: {"Q1": (w.vin[i] - w.vout[i]) * .6, "RB": max(0, w.vin[i] - w.vout[i] - .8)**2 / w.p["RB"], "D1": .02, "Q2": .03, "Q3": .02}, rate={"Q1": 23.6, "RB": 160, "Q2": 200, "Q3": 200, "D1": 100}, top={"Q1": 125, "RB": 155}, sink=["Q1"],
    add=lambda w: dict(il=[.6] * len(w.t)), flow=[("il", "#ff5a3c", "J1.1 C1.1 Q1.2 Q1.3 C2.1 J2.2"), ("il", "#37a6ff", "J2.1 C2.2 C1.2 J1.2")]),
 "buck": dict(n=3, title="Buck converter", board="buck", waves=dict(vsw="v(sw)", vout="v(out)", il="i(L1)", iin="-i(Vin)"), after="meas tran iin", T=1 / 300e3, ch=[("vsw", "Switch node", "V", "#36d1c4", 0), ("il", "Inductor", "A", "#ffd23c", 0), ("id", "Diode", "A", "#37a6ff", 0), ("vout", "Output ripple", "V", "#ff7ab8", 1)],
    add=lambda w: dict(id=w.f(lambda i: max(0, w.il[i] - w.iin[i])), iret=w.il), heat=buck_heat, rate={"Q1": 55, "D1": 28, "L1": 30, "C2": 45}, top={"Q1": 150, "D1": 125, "L1": 125, "C2": 85}, flow=BUCKFLOW),
 "flyback": dict(n=4, title="Flyback adapter", board="flyback", waves=dict(vd="v(d)", vcl="v(cl)", vs="v(s)", vout="v(out)", ip="i(Llk)", isec="i(Lsec)", vg="v(g)"), after="meas tran iin", T=1 / 65e3, ch=[("vd", "Switch, drain", "V", "#36d1c4", 0), ("ip", "Primary", "A", "#ff5a3c", 0), ("isec", "Secondary", "A", "#37a6ff", 0)],
    heat=fly_heat, rate={"Q1": 45, "RSN": 45, "DO": 28, "T1": 24, "CO": 35}, top={"Q1": 150, "RSN": 155, "DO": 150, "T1": 110, "CO": 105},
    volt=lambda w, n: {"Q1": (n.get("vds_370v"), 700, 600), "DO": (n.get("vdiode_370v"), 100, 80)}, flow=[("ip", "#ff5a3c", "J1.1 C1.1 T1.p1 T1.p2 Q1.2 Q1.3 C1.2 J1.2"), ("isec", "#37a6ff", "T1.s2 DO.1 DO.2 CO2.1 CO.1 J2.2"), ("isec", "#37a6ff", "J2.1 CO.2 CO2.2 T1.s1")]),
 "inductor": dict(n=5, title="Your own inductor", board="inductor", waves=dict(il="i(v.x1.vs)", b="v(x1.p)", vsw="v(sw)", vout="v(out)", iin="-i(Vin)"), after="meas tran bmax", T=1 / 150e3, ch=[("il", "Inductor", "A", "#ffd23c", 0), ("b", "Flux density", "T", "#ff7ab8", 0), ("vsw", "Switch node", "V", "#36d1c4", 0)],
    add=lambda w: dict(id=w.f(lambda i: max(0, w.il[i] - w.iin[i])), iret=w.il),
    heat=lambda w: {"Q1": w.avg(lambda i: max(0, w.iin[i]) * max(0, 24 - w.vsw[i])), "D1": w.avg(lambda i: w.id[i] * max(0, -w.vsw[i])), "T1": ferrite(150e3, max(w.b) - min(w.b), 2.99e-6) + rms(w.t, w.il)**2 * .0172 * .052 * w.p["N"] / w.p["Acu"] * 1.6},
    rate={"Q1": 40, "D1": 20, "T1": 24}, top={"Q1": 150, "D1": 125, "T1": 120}, flow=[("iin", "#ff5a3c", "J1.1 C1.1 C3.1 Q1.2 Q1.3"), ("id", "#37a6ff", "D1.2 D1.1 Q1.3"), ("il", "#ffc531", "Q1.3 T1.p1 T1.p2 C2.1 J2.2"), ("iret", "#8fe08a", "J2.1 C2.2 D1.2"), ("iin", "#ff5a3c", "D1.2 C3.2 C1.2 J1.2")]),
 "loop": dict(n=6, title="Control loop", board="loop", waves=dict(vout="v(out2)", ea="v(o2)", il="i(l.xs2.l1)"), after="meas tran vlow", ch=[("vout", "Output", "V", "#ffd23c", 1), ("ea", "Error amplifier", "V", "#36d1c4", 0), ("il", "Inductor", "A", "#ff7ab8", 0)],
    add=lambda w: dict(istep=[2.0 if t > 200e-6 else 0 for t in w.t]), win=[("load step", 0, 1), ("the first 100 µs", .27, .43)], heat=lambda w: {}, rate={}, flow=[("il", "#ffc531", "Q1.3 L1.1 L1.2 C2.1 J2.2"), ("istep", "#ff5a3c", "C2.1 RL.2 RL.3 C2.2")]),
 "mains": dict(n=7, title="Rectifier at the mains", board="mains", waves=dict(vac="v(a,b)", iac="-i(Vac)", vbus="v(p,n)"), after="meas tran preal", ch=[("vac", "Mains", "V", "#36d1c4", 0), ("iac", "Mains current", "A", "#ffd23c", 0), ("vbus", "Capacitor", "V", "#ff7ab8", 0)], win=[("3 periods", .0, .5), ("6 periods", 0, 1), ("half a period", .0, .0834)],
    add=lambda w: dict(pos=[max(0, x) for x in w.iac], neg=[max(0, -x) for x in w.iac]), heat=lambda w: {"BR1": w.avg(lambda i: 1.8 * abs(w.iac[i])), "LCH": .8 * w.rms(w.iac)**2 + .35, "C1": .5 * w.rms(w.iac)**2}, rate={"BR1": 22, "LCH": 14, "C1": 16}, top={"BR1": 150, "LCH": 120, "C1": 85},
    flow=[("iac", "#ffc531", "J1.1 F1.1 F1.2 L1.1 L1.2 LCH.a LCH.b BR1.2"), ("iac", "#ffc531", "BR1.3 L1.4 L1.3 J1.2"), ("pos", "#ff5a3c", "BR1.2 BR1.1 C1.1"), ("pos", "#37a6ff", "C1.2 BR1.4 BR1.3"), ("neg", "#ff5a3c", "BR1.3 BR1.1 C1.1"), ("neg", "#37a6ff", "C1.2 BR1.4 BR1.2")]),
 "charger": dict(n=8, title="Lithium charger", board="charger", waves=dict(i="i(Vm)", vb="v(bat)", soc="v(soc)", fin="v(fin)"), after="meas tran socend", x=("Time", "min"), ch=[("vb", "Cell voltage", "V", "#ffd23c", 0), ("i", "Current", "A", "#36d1c4", 0), ("soc", "Charge", "", "#8fe08a", 0)], win=[("the whole charge", 0, 1), ("the last hour", .35, .6)],
    point=lambda w, i: {"U1": max(0, 5 - w.vb[i]) * w.i[i], "BT1": .06 * w.i[i]**2}, rate={"U1": 45, "BT1": 20}, top={"U1": 145, "BT1": 45}, flow=[("i", "#ff5a3c", "J1.A4 C1.1 U1.4 U1.5 C2.1 BT1.1"), ("i", "#37a6ff", "BT1.2 C1.2 J1.A1")]),
 "project": dict(n=9, title="Final project", board="project", waves=dict(vout="v(out)", vsw="v(sw)", il="i(L1)", iin="-i(Vsup)", ss="v(ss)"), after="meas tran v2 ", T=1 / 400e3, ch=[("vout", "Output", "V", "#ffd23c", 0), ("il", "Inductor", "A", "#ff7ab8", 0), ("vsw", "Switch node", "V", "#36d1c4", 0)], win=[("start", 0, .74), ("load step 1 A to 2 A", .74, 1), ("2 periods", None, None)],
    add=lambda w: dict(ihi=w.f(lambda i: w.il[i] if w.vsw[i] > 4 else 0), ilo=w.f(lambda i: w.il[i] if w.vsw[i] <= 4 else 0)),
    heat=lambda w: {k: v for k, v in zip(("Q1", "Q2", "L1"), (lambda z: (.035 * z[0] + .1, .025 * z[1] + .05, w.p["DCR"] * (z[0] + z[1])))([sum((w.t[i + 1] - w.t[i]) * w.il[i]**2 * (w.vsw[i] > 4 if h else w.vsw[i] <= 4) for i in range(len(w.t) - 1)) / (w.t[-1] - w.t[0]) for h in (1, 0)]))}, tail=2e-4,
    rate={"Q1": 62, "Q2": 62, "L1": 30}, top={"Q1": 150, "Q2": 150, "L1": 125}, flow=[("ihi", "#ff5a3c", "J1.1 C1.1 C3.1 Q1.2 Q1.3"), ("ilo", "#37a6ff", "Q2.3 Q2.2 Q1.3"), ("il", "#ffc531", "Q1.3 L1.1 L1.2 C2.1 J2.2"), ("il", "#8fe08a", "J2.1 C2.2 Q2.3")]),
 "inverter": dict(n=7, title="From DC to a clean 230 V", board="inverter", waves=dict(vsw="v(a1,b)", vo="v(o1,b)", il="i(L1)", io="i(L2)"), after="meas tran ripple", ch=[("vsw", "Bridge", "V", "#36d1c4", 0), ("il", "Current in L1", "A", "#ffd23c", 0), ("vo", "Output", "V", "#ff7ab8", 0)], win=[("2 periods", 0, 1), ("switching, 0.3 ms", .3, .309)],
    add=lambda w: dict(pos=[max(0, x) for x in w.il], neg=[max(0, -x) for x in w.il], ic=w.f(lambda i: w.il[i] - w.io[i])), heat=lambda w: (lambda q: {"Q1": q, "Q2": q, "Q3": q, "Q4": q, "L1": .02 * w.rms(w.il)**2, "L2": .03 * w.rms(w.io)**2, "RD": w.p["RD"] * w.rms(w.ic)**2})(.02 * w.rms(w.il)**2 + 400 * w.avg([abs(x) for x in w.il]) * 40e-9 * 16e3 / 2),
    rate={"Q1": 9, "Q2": 9, "Q3": 9, "Q4": 9, "L1": 14, "L2": 14, "RD": 45}, top={"Q1": 150, "Q2": 150, "Q3": 150, "Q4": 150, "L1": 125, "L2": 125, "RD": 155}, sink=["Q1", "Q2", "Q3", "Q4"],
    flow=[("pos", "#ff5a3c", "J1.1 C1.1 Q1.2 Q1.3 L1.1"), ("pos", "#37a6ff", "Q4.2 Q4.3 C1.2 J1.2"), ("neg", "#ff5a3c", "J1.1 C1.1 Q3.2 Q3.3 J2.1"), ("neg", "#37a6ff", "Q2.2 Q2.3 C1.2 J1.2"), ("il", "#ffc531", "Q1.3 L1.1 L1.2 L2.1 L2.2 J2.2"), ("il", "#8fe08a", "J2.1 Q4.2"), ("ic", "#c58bff", "L1.2 RD.1 RD.2 C2.1 C2.2")]),
}
UNIT = dict(t=1e12, g=1e9, meg=1e6, k=1e3, m=1e-3, u=1e-6, n=1e-9, p=1e-12, f=1e-15)
def number(s):
    m = re.fullmatch(r"([-+]?[\d.]+(?:e[-+]?\d+)?)(meg|[tgkmunpf])?[a-z]*", s.strip().lower()); return float(m[1]) * UNIT.get(m[2], 1) if m else None
def params(text):
    p = {}
    for l in re.findall(r"^\.param\s+(.*)$", text, re.M | re.I):
        for k, v in re.findall(r"(\w+)\s*=\s*([^\s{]+)", l):
            x = number(v)
            if x is not None: p.setdefault(k, x)
    return p
def spice():
    n = os.environ.get("NGSPICE") or shutil.which("ngspice_con") or shutil.which("ngspice")
    if not n: sys.exit("ngspice is not found. Install it, or tell me where it is: set NGSPICE=C:\\Spice64\\bin\\ngspice_con.exe")
    return n
def simulate(file, name):
    """Runs the student's file with one more line that writes the waves. Returns a dictionary for the picture."""
    L = LAB[name]; text = open(file, encoding="utf-8", errors="replace").read(); d = tempfile.mkdtemp(); keys = list(L["waves"]); out = os.path.join(d, "w.txt").replace("\\", "/")
    lines, done = [], False
    for l in text.splitlines():
        lines.append(l)
        if l.strip().startswith(L["after"]): lines += ["set wr_singlescale", "set wr_vecnames", "set numdgt=9", *[f"let zz_{k} = {L['waves'][k]}" for k in keys], f"wrdata {out} " + " ".join("zz_" + k for k in keys)]; done = True
    if not done: return dict(error=f'The line "{L["after"]}" is missing in the file. Take a new copy of it.')
    f = os.path.join(d, "run.sp"); open(f, "w", encoding="utf-8").write("\n".join(lines) + "\n"); t0 = time.time()
    try: r = subprocess.run([spice(), "-b", f], cwd=d, capture_output=True, text=True, errors="replace", timeout=300); o = r.stdout + "\n" + r.stderr
    except subprocess.TimeoutExpired: shutil.rmtree(d, True); return dict(error="ngspice needs more than 5 minutes. Look at your values.")
    num = {k.lower(): float(v) for k, v in re.findall(r"^\s*(\w+)\s*=\s*([-+]?\d[\d.]*(?:e[-+]?\d+)?)", o, re.M | re.I)}
    code = re.search(r"CODE (\d+)", o); say = [l for l in re.findall(r"echo (.+)", text) if l in o and not l.startswith(("CODE", "---"))]
    rows = []
    if os.path.exists(out):
        for l in open(out):
            q = l.split()
            try: rows.append([float(x) for x in q])
            except ValueError: pass
    shutil.rmtree(d, True)
    if len(rows) < 10: return dict(error="ngspice did not finish. Its last lines:\n" + "\n".join([l for l in o.splitlines() if l.strip()][-8:]))
    rows = [r for r in rows if len(r) == len(keys) + 1]; p = params(text); w = W(dict(t=[r[0] for r in rows], **{k: [r[i + 1] for r in rows] for i, k in enumerate(keys)}), p, num)
    if "add" in L: w.__dict__.update(L["add"](w))
    for c in L["flow"] + [(c[0],) for c in L["ch"]]: assert hasattr(w, c[0]), c[0]
    res = dict(lab=L["n"], name=name, title=L["title"], board=L["board"], code=code and code[1], say=say, num=num, param=p, secs=round(time.time() - t0, 1), x=L.get("x", ("Time", "s")), sink=L.get("sink", []), ch=[dict(k=c[0], name=c[1], unit=c[2], color=c[3], ac=c[4]) for c in L["ch"]], flow=[dict(k=a, color=b, way=c.split()) for a, b, c in L["flow"]])
    a, b = w.t[0], w.t[-1]; wins = []
    for (n, u, v) in L.get("win") or [("2 periods", None, None), ("5 periods", 5, None)]:
        if v is None: k = (u or 2) * L["T"]; m = b - k
        else: m, k = a + (b - a) * u, (b - a) * (v - u)
        wins.append((n, m, m + k))
    ks = sorted({c[0] for c in L["ch"]} | {c[0] for c in L["flow"]}); res["win"] = [dict(name=n, t0=m, t1=e, **{"w": {k: pick(w.t, getattr(w, k), m, e) for k in ks}}) for n, m, e in wins]
    rate, top = L["rate"], L.get("top", {}); res["top"] = top
    if "point" in L:
        z = res["win"][0]; idx = [near(w.t, z["t0"] + (z["t1"] - z["t0"]) * i / 100) for i in range(101)]; pw = [L["point"](w, i) for i in idx]
        res["watt"] = {k: [round(q[k], 3) for q in pw] for k in pw[0]}
    else:
        if "tail" in L: i = near(w.t, b - L["tail"]); w = W({k: v[i:] for k, v in w.__dict__.items() if isinstance(v, list)}, p, num)
        res["watt"] = {k: [round(v, 3)] for k, v in L["heat"](w).items()}
    res["temp"] = {k: [round(AIR + x * rate[k], 1) for x in v] for k, v in res["watt"].items() if k in rate}
    res["volt"] = {k: v for k, v in L["volt"](w, num).items() if v[0]} if "volt" in L else {}
    return res
def near(t, x):
    a, b = 0, len(t) - 1
    while b - a > 1:
        m = (a + b) // 2
        if t[m] < x: a = m
        else: b = m
    return a
def pick(t, y, a, b, n=900):
    """The wave between a and b with n points. Between two points of ngspice: a straight line."""
    q, i = [], near(t, a)
    for k in range(n):
        x = a + (b - a) * k / (n - 1)
        while i < len(t) - 2 and t[i + 1] < x: i += 1
        h = t[i + 1] - t[i]; q.append(float(f"{y[i] + (y[i + 1] - y[i]) * min(1, max(0, (x - t[i]) / h if h else 0)):.5g}"))
    return q

class Watch(threading.Thread):
    """Looks at the file each half second, and simulates when it was saved."""
    def __init__(s, file, name): super().__init__(daemon=True); s.file, s.name, s.seen, s.n, s.busy, s.res = file, name, None, 0, True, {}
    def run(s):
        while True:
            try: m = os.path.getmtime(s.file)
            except OSError: time.sleep(.5); continue
            if m != s.seen:
                s.seen, s.busy = m, True
                try: s.res = simulate(s.file, s.name)
                except Exception as e: s.res = dict(error=f"The bench cannot read this result: {e!r}")
                s.n += 1; s.busy = False; r = s.res; print(time.strftime("%H:%M:%S"), r.get("error") or ("CODE " + r["code"] if r["code"] else "; ".join(r["say"]) or "no CODE"), flush=True)
            time.sleep(.5)
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".glb": "model/gltf-binary", ".webp": "image/webp", ".json": "application/json"}
def serve(w, port=8391):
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
    a = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__); f = next((x for x in (a, a + ".sp", os.path.join(UP, a), os.path.join(UP, a + ".sp")) if os.path.isfile(x)), None) or sys.exit(f"There is no file {a}.")
    name = os.path.splitext(os.path.basename(f))[0]
    if name not in LAB: sys.exit("The name of the file must stay: " + ", ".join(k + ".sp" for k in LAB))
    spice(); w = Watch(f, name); print(f"Lab {LAB[name]['n']}: {LAB[name]['title']}. Your file: {f}\nOpen this page: {serve(w)}\nSave your file, and the bench measures again. Ctrl+C ends it.", flush=True); w.start()
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: print()
if __name__ == "__main__": main()

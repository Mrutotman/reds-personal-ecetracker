#!/usr/bin/env python3
"""Real mountains for your radio links. Needs Python 3 with numpy, and SPLAT!  (sudo apt install splat gnuplot python3-numpy)

  python3 terra.py map                       writes the map files for SPLAT! (San Bernardino Mountains, California, SRTM)
  python3 terra.py show hill.qth school.qth  shows the way in 3D: ground, ray, Fresnel zone, profile. Three or more files: a chain.
  python3 terra.py cover station.qth         lets SPLAT! compute the field in the whole map, and shows it on the mountains in 3D
  python3 terra.py check a.qth b.qth c.qth   tests the chain of the link lab, and prints the CODE
  python3 terra.py tile N14E121.hgt.gz       takes another place: any SRTM tile (see README.md), then use the commands as above
Options:  --f=5800 (MHz)   --rx=10 (height of the receiving antennas, m)   --km=60 (radius of the map)   --no-browser"""
import gzip, http.server, json, math, os, re, struct, subprocess, sys, threading, time, webbrowser
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RE = 6371.0


class Dem:
    """Heights in m. z[row, column]: the first row is the south, the first column is the west."""
    def __init__(s, path=None):
        path = path or next((os.path.join(HERE, f) for f in ("my_place.dem", "sanbern.dem") if os.path.exists(os.path.join(HERE, f)))); b = gzip.open(path).read(); s.name = os.path.basename(path); assert b[:4] == b"DEM1"
        s.lat0, s.lon0, h, w, s.n = struct.unpack("<ddiii", b[4:32]); s.z = np.cumsum(np.frombuffer(b[32:], "<i2").reshape(h, w), axis=1).astype(np.int16); s.h, s.w = h, w
    def at(s, lat, lon):
        y = np.clip((np.asarray(lat) - s.lat0) * s.n - .5, 0, s.h - 1.001); x = np.clip((np.asarray(lon) - s.lon0) * s.n - .5, 0, s.w - 1.001); i, j = y.astype(int), x.astype(int); a, b = y - i, x - j; z = s.z
        return (z[i, j] * (1 - a) + z[i + 1, j] * a) * (1 - b) + (z[i, j + 1] * (1 - a) + z[i + 1, j + 1] * a) * b
    def inside(s, lat, lon): return s.lat0 < lat < s.lat0 + s.h / s.n and s.lon0 < lon < s.lon0 + s.w / s.n
    def sdf(s, folder="."):
        """SPLAT! wants one text file for each square degree, and counts the longitude to the west."""
        out = []
        for la in range(math.floor(s.lat0), math.ceil(s.lat0 + s.h / s.n)):
            for lo in range(math.floor(s.lon0), math.ceil(s.lon0 + s.w / s.n)):
                g = np.zeros((1200, 1200), int); y, x = la + (np.arange(1200) + .5) / 1200, lo + (np.arange(1200) + .5) / 1200; Y, X = np.meshgrid(y, x, indexing="ij"); m = (Y > s.lat0) & (Y < s.lat0 + s.h / s.n) & (X > s.lon0) & (X < s.lon0 + s.w / s.n)
                if not m.any(): continue
                g[m] = np.round(s.at(Y[m], X[m])); w0 = (-lo - 1) % 360; w1 = w0 + 1; f = f"{la}:{la + 1}:{w0}:{w1 % 360}.sdf"
                with open(os.path.join(folder, f), "w") as o: o.write(f"{w1}\n{la}\n{w0}\n{la + 1}\n" + "\n".join(map(str, g[:, ::-1].ravel())) + "\n")
                out.append(f)
        return out


def qth(f):
    """A site: name, latitude, longitude to the west, height of the antenna."""
    if not f.endswith(".qth"): f += ".qth"
    if not os.path.exists(f): sys.exit(f"The file {f} is missing.")
    l = [x.split(";")[0].strip() for x in open(f) if x.strip()]; deg = lambda t: sum(abs(float(v)) / 60 ** i for i, v in enumerate(t.split())) * (-1 if t.strip().startswith("-") else 1)
    try: w = deg(l[2]); h = float(l[3].split()[0]); h *= 1 if "m" in l[3].lower() else .3048; return dict(name=l[0], lat=deg(l[1]), lon=-w if w <= 180 else 360 - w, h=h, file=f)
    except (IndexError, ValueError): sys.exit(f"{f} needs four lines: name, latitude, longitude (counted to the west), height with 'meters'.")
def km(a, b): p, q = math.radians(a["lat"]), math.radians(b["lat"]); d = math.radians(b["lon"] - a["lon"]); return 2 * RE * math.asin(math.sqrt(math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(d / 2) ** 2))
def azimuth(a, b): p, q, d = math.radians(a["lat"]), math.radians(b["lat"]), math.radians(b["lon"] - a["lon"]); return math.degrees(math.atan2(math.sin(d) * math.cos(q), math.cos(p) * math.sin(q) - math.sin(p) * math.cos(q) * math.cos(d))) % 360


def profile(dem, a, b, f, k=4 / 3, n=700):
    """The ground between two antennas with the curve of the earth, the ray, and the first Fresnel zone."""
    t = np.linspace(0, 1, n); D = km(a, b); la, lo = a["lat"] + (b["lat"] - a["lat"]) * t, a["lon"] + (b["lon"] - a["lon"]) * t; z = dem.at(la, lo); d = t * D; bulge = d * (D - d) / (2 * k * RE) * 1000; za, zb = z[0] + a["h"], z[-1] + b["h"]; ray = za + (zb - za) * t; r = 17.32 * np.sqrt(np.maximum(1e-9, d * (D - d) / (f / 1000 * D))); free = (ray - z - bulge) / np.maximum(r, 1e-6); m = (t > .01) & (t < .99); i = int(np.argmin(np.where(m, free, 9e9)))
    v = -math.sqrt(2) * free[i]; J = 6.9 + 20 * math.log10(math.sqrt((v - .1) ** 2 + 1) + v - .1) if v > -.78 else 0
    return dict(a=a["name"], b=b["name"], km=D, az=azimuth(a, b), fspl=92.45 + 20 * math.log10(D) + 20 * math.log10(f / 1000), worst=dict(km=float(d[i]), free=float(free[i]), z=float(z[i])), knife=J, d=d.round(3).tolist(), z=(z + bulge).round(1).tolist(), ray=ray.round(1).tolist(), r=r.round(2).tolist(), lat=la.round(5).tolist(), lon=lo.round(5).tolist())


def splat(*a, timeout=60):
    """Runs SPLAT!. A few points make it run for ever, so there is a time limit."""
    try: r = subprocess.run(["splat", *a], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout); return r.stdout + r.stderr
    except FileNotFoundError: sys.exit("SPLAT! is not installed: sudo apt install splat gnuplot")
    except subprocess.TimeoutExpired: return None
def report(a, b):
    """Numbers of the SPLAT! report A-to-B.txt in this folder."""
    f = f"{a}-to-{b}.txt"
    if not os.path.exists(f): return None
    t = open(f, errors="replace").read(); num = lambda p: (lambda m: float(m.group(1)) if m else None)(re.search(p, t)); return dict(loss=num(r"ITWOM Version 3.0 path loss: ([\d.]+)") or num(r"Longley-Rice path loss: ([\d.]+)"), free=num(r"Free space path loss: ([\d.]+)"), field=num(rf"Field strength at {re.escape(b)}: ([\d.]+)"), km=num(r"Distance to \S+: ([\d.]+) kilometers"), az=num(rf"Azimuth to {re.escape(b)}: ([\d.]+)"), mode=(re.search(r"Mode of propagation: (.+)", t) or [0, ""])[1].strip())


def coverage(site, rx, radius):
    """SPLAT! computes the field in all directions. Returns lat, lon, dBuV/m."""
    name = os.path.splitext(site["file"])[0]; out = f"{name}-field.txt"; print(f"SPLAT! computes the map of {site['name']}. This takes about a minute."); r = splat("-t", site["file"], "-L", str(rx), "-metric", "-d", ".", "-R", str(radius), "-ano", out, "-o", f"{name}-map", timeout=900)
    if r is None: sys.exit("SPLAT! did not finish. Move the site by 0.002 degrees, and try again.")
    p = []
    with open(out) as f:
        for l in f:
            q = l.split(";")[0].replace(",", " ").split()
            if len(q) >= 5: w = float(q[1]); p.append((float(q[0]), -w if w <= 180 else 360 - w, float(q[4])))
    os.remove(out)
    if not p: sys.exit("No field values: the last line of the .lrp file (ERP in W) is missing."); 
    return np.array(p)


def serve(data, dem, port=8420, browser=True):
    step = max(1, max(dem.h, dem.w) // 900); z = dem.z[::step, ::step]; grid = dict(lat0=dem.lat0, lon0=dem.lon0, h=z.shape[0], w=z.shape[1], n=dem.n / step); files = {"/": "view.html", "/view.js": "view.js", "/three.js": "three.js"}; types = {".html": "text/html; charset=utf-8", ".js": "text/javascript"}; field = data.pop("field", None); data["grid"] = grid; data["hasField"] = field is not None
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s):
            p = s.path.split("?")[0]
            if (s.headers.get("Host") or "").rsplit(":", 1)[0] not in ("localhost", "127.0.0.1"): return s.send_error(403)
            if p == "/data": b, t = json.dumps(data).encode(), "application/json"
            elif p == "/dem": b, t = z.astype("<i2").tobytes(), "application/octet-stream"
            elif p == "/field" and field is not None: b, t = field.astype("<f4").tobytes(), "application/octet-stream"
            elif p in files: b, t = open(os.path.join(HERE, files[p]), "rb").read(), types[os.path.splitext(files[p])[1]]
            else: return s.send_error(404)
            s.send_response(200); s.send_header("Content-Type", t); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
    for q in range(port, port + 20):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start(); u = f"http://localhost:{q}/"; print(f"Open this page in your browser:  {u}\nEnd with Ctrl+C.", flush=True)
    if browser: webbrowser.open(u)
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: print()


def check_link(names):
    """Lab "A link over a mountain ridge": every hop must be free, and must have a margin of 20 dB."""
    dem = Dem(); s = [qth(n) for n in names]; bad = []
    if s[0]["name"] != "REDLANDS" or s[-1]["name"] != "BIGBEAR": bad.append("the chain must begin with REDLANDS and end with BIGBEAR")
    for q, n in ((s[0], 20), (s[-1], 15)):
        if q["h"] > n + .1: bad.append(f"{q['name']}: the roof allows only {n} m")
    for q in s[1:-1]:
        if q["h"] > 40: bad.append(f"{q['name']}: a mast of more than 40 m is too expensive")
    if len(s) > 3: bad.append("one relay is enough: the second one costs a road, power and rent")
    for a, b in zip(s, s[1:]):
        r = splat("-t", a["file"], "-r", b["file"], "-metric", "-d", "."); q = report(a["name"], b["name"]) if r is not None else None
        if not q or not q["loss"]: bad.append(f"SPLAT! gives no loss for {a['name']} to {b['name']}. Is there a file {os.path.splitext(a['file'])[0]}.lrp?"); continue
        rx = 27 + 60 - 2 - q["loss"]; f = min(1, profile(dem, a, b, 5800)["worst"]["free"]); print(f"  {a['name']} to {b['name']}: {q['km']:.1f} km, loss {q['loss']:.1f} dB, received {rx:.1f} dBm, margin {rx + 75:.1f} dB, Fresnel zone {'blocked' if f < 0 else f'{f*100:.0f}% free'}")
        if rx + 75 < 20: bad.append(f"{a['name']} to {b['name']}: the margin is below 20 dB")
        if f < .6: bad.append(f"{a['name']} to {b['name']}: 60% of the Fresnel zone must be free")
    print("\n".join("  - " + x for x in bad) or "CODE 6417")


def lrp_mhz(site):
    f = os.path.splitext(site["file"])[0] + ".lrp"; f = f if os.path.exists(f) else "splat.lrp"
    if os.path.exists(f):
        l = [x.split(";")[0].strip() for x in open(f)]
        return float(l[3])


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; o = dict((x[2:].split("=", 1) + ["1"])[:2] for x in sys.argv[1:] if x.startswith("--"))
    if not a or a[0] not in ("map", "show", "cover", "tile", "check"): print(__doc__); return
    if a[0] == "check": return check_link(a[1:]) if len(a) > 2 else print("python3 terra.py check redlands.qth relay.qth bigbear.qth")
    if a[0] == "tile":
        f = a[1]; m = re.match(r"([NS])(\d\d)([EW])(\d\d\d)", os.path.basename(f)); b = (gzip.open(f) if f.endswith(".gz") else open(f, "rb")).read(); n = int(round(math.sqrt(len(b) / 2)))
        if not m or n not in (1201, 3601): sys.exit("This is not an SRTM tile. The name must be like N14E121.hgt, with 1201 or 3601 values in a row.")
        z = np.frombuffer(b, ">i2").reshape(n, n)[::-1].astype(float); z[z < -500] = 0; s = (n - 1) // 1200; z = (z[:-1, :-1] + z[1:, :-1] + z[:-1, 1:] + z[1:, 1:]) / 4; z = z.reshape(1200, s, 1200, s).mean((1, 3)).round().astype("<i2"); la = int(m[2]) * (1 if m[1] == "N" else -1); lo = int(m[4]) * (1 if m[3] == "E" else -1)
        open(os.path.join(HERE, "my_place.dem"), "wb").write(gzip.compress(b"DEM1" + struct.pack("<ddiii", la, lo, 1200, 1200, 1200) + np.diff(z, axis=1, prepend=0).astype("<i2").tobytes())); print(f"my_place.dem is ready: {z.min()} to {z.max()} m. Delete this file to go back to San Bernardino."); a = ["map"]
    dem = Dem()
    if a[0] == "map": print("Written:", *dem.sdf()); print(f"{dem.name}: {dem.lat0:.2f} to {dem.lat0 + dem.h / dem.n:.2f} N, {dem.lon0:.2f} to {dem.lon0 + dem.w / dem.n:.2f} E, {dem.z.min()} to {dem.z.max()} m"); return
    s = [qth(f) for f in a[1:]] or sys.exit("Which site? Give a .qth file.")
    for q in s:
        if not dem.inside(q["lat"], q["lon"]): sys.exit(f"{q['name']} is outside of the map: {q['lat']:.4f}, {q['lon']:.4f}")
        q["z"] = float(dem.at(q["lat"], q["lon"]))
    f = float(o.get("f") or lrp_mhz(s[0]) or 5800); d = dict(sites=s, f=f, title=" – ".join(q["name"] for q in s))
    if a[0] == "show":
        d["hops"] = [dict(profile(dem, p, q, f), splat=report(p["name"], q["name"])) for p, q in zip(s, s[1:])]
        for h in d["hops"]: print(f"{h['a']} to {h['b']}: {h['km']:.1f} km, {h['az']:.1f} degrees, free space {h['fspl']:.1f} dB. Tightest point at {h['worst']['km']:.1f} km: " + ("a mountain blocks the way." if h["worst"]["free"] < 0 else f"{min(100, h['worst']['free']*100):.0f}% of the Fresnel zone is free.") + (f" SPLAT!: {h['splat']['loss']} dB." if h["splat"] and h["splat"]["loss"] else " No SPLAT! report yet."))
    else:
        import glob
        d["hops"] = []; d["field"] = coverage(s[0], float(o.get("rx", 10)), float(o.get("km", 60))); own = {q["name"] for q in s}
        for g in sorted(glob.glob("*.qth")):
            q = qth(g)
            if q["name"] not in own and dem.inside(q["lat"], q["lon"]): q["z"] = float(dem.at(q["lat"], q["lon"])); q["town"] = True; q["field"] = (report(s[0]["name"], q["name"]) or {}).get("field"); s.append(q)
    serve(d, dem, browser="no-browser" not in o)


if __name__ == "__main__": main()

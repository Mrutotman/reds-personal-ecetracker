#!/usr/bin/env python3
"""Your plan as a real building. No extra packages needed.

  python3 walk.py school.dxf          shows the building in 3D in the browser. Save the plan in LibreCAD, and the building changes at once.
  python3 walk.py school.dxf drill    burns a waste bin in each room, and prints how long the alarm takes. All good: a CODE.
Option: --no-browser"""
import http.server, json, math, os, sys, threading, time, webbrowser
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); sys.dont_write_bytecode = True
import check
HEAT, V, SMOKE = 14.0, .35, 6.0        # a simple model: smoke needs 6 s to reach the ceiling, and runs there with 0.35 m/s. A heat detector needs 14 s of hot gas.
LIMIT = 30.0


def lines(path, layer):
    L = [x.strip() for x in open(path, encoding="utf-8", errors="replace")]; out = []; cur = None
    for c, v in zip(L[::2], L[1::2]):
        if c == "0":
            if cur and cur.get("8") == layer and all(k in cur for k in ("10", "20", "11", "21")): out.append([round(float(cur[k]), 3) for k in ("10", "20", "11", "21")])
            cur = {} if v == "LINE" else None
        elif cur is not None and c not in cur: cur[c] = v
    return out


def plan(path):
    """rooms, doors and devices of the drawing"""
    D = check.inserts(path); name = next((n for n in check.P if n in os.path.basename(path).lower()), None) or max(check.P, key=lambda n: sum(any(check.inside(r, d, 0) for r in check.P[n]["rooms"]) for d in D)); b = dict(check.P[name], name=name); W = max(r[2] + r[4] for r in b["rooms"]); H = max(r[3] + r[5] for r in b["rooms"]); D = [d for d in D if -.5 <= d["x"] <= W + .5 and -.5 <= d["y"] <= H + .5]
    return dict(name=name, W=W, H=H, rooms=[dict(name=r[0], kind=r[1], x=r[2], y=r[3], w=r[4], h=r[5]) for r in b["rooms"]], exits=b["exits"], doors=lines(path, "DOORS"), devices=D), b


def alarm(b, D, r, x, y, cook=False):
    """seconds until a detector in room r sees a fire at x, y; None = never"""
    t = []
    for d in D:
        if d["n"] in ("SMOKE", "HEAT") and check.inside(r, d) and not (cook and d["n"] == "HEAT"): t.append((SMOKE if d["n"] == "SMOKE" else HEAT) + math.hypot(d["x"] - x, d["y"] - y) / V)
    return min(t, default=None)


def drill(path, say=print):
    p, b = plan(path); D = p["devices"]; bad = []
    for r in b["rooms"]:
        w = max(((alarm(b, D, r, x, y) or 999, x, y) for x, y in check.grid(r, 1) if r[2] < x < r[2] + r[4] and r[3] < y < r[3] + r[5])); horn = any(d["n"] == "HORN" and check.inside(r, d) for d in D); say(f"  {r[0]:9s} fire at ({w[1]:g}, {w[2]:g}): " + ("nobody notices it" if w[0] > 900 else f"alarm after {w[0]:.0f} s") + ("" if horn else ", but no horn in this room"))
        if w[0] > LIMIT: bad.append(f"{r[0]}: the alarm must come within {LIMIT:.0f} s, wherever it burns")
        if not horn: bad.append(f"{r[0]}: the people do not hear it")
        if r[1] == "kitchen" and alarm(b, D, r, r[2] + r[4] / 2, r[3] + r[5] / 2, True): bad.append(f"{r[0]}: lunch is cooking, and a smoke detector makes a false alarm each day")
    for x in bad: say("  - " + x)
    say("CODE " + {"school": "3856", "clinic": "7204"}[p["name"]] if not bad else f"{len(bad)} things to correct"); return not bad


def serve(path, browser):
    T = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".glb": "model/gltf-binary"}
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(s, *a): pass
        def do_GET(s):
            if (s.headers.get("Host") or "").rsplit(":", 1)[0] not in ("localhost", "127.0.0.1"): return s.send_error(403)
            p = s.path.split("?")[0]
            try:
                if p == "/time": b, t = str(os.path.getmtime(path)).encode(), "text/plain"
                elif p == "/plan": q, _ = plan(path); q.update(file=os.path.basename(path), model=dict(smoke=SMOKE, heat=HEAT, v=V)); b, t = json.dumps(q).encode(), "application/json"
                else:
                    f = os.path.realpath(os.path.join(HERE, "walk.html" if p == "/" else p.lstrip("/")))
                    if not f.startswith(HERE + os.sep) or os.path.splitext(f)[1] not in T or not os.path.isfile(f): return s.send_error(404)
                    b, t = open(f, "rb").read(), T[os.path.splitext(f)[1]]
            except (OSError, ValueError): return s.send_error(503)
            s.send_response(200); s.send_header("Content-Type", t); s.send_header("Content-Length", str(len(b))); s.end_headers(); s.wfile.write(b)
    for q in range(8450, 8470):
        try: srv = http.server.ThreadingHTTPServer(("127.0.0.1", q), H); break
        except OSError: continue
    threading.Thread(target=srv.serve_forever, daemon=True).start(); u = f"http://localhost:{q}/"; print(f"Open this page in your browser:  {u}\nEnd with Ctrl+C.", flush=True)
    if browser: webbrowser.open(u)
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt: print()


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a or not os.path.exists(a[0]): sys.exit(__doc__ if not a else f"{a[0]} is not here")
    if "drill" in a: sys.exit(0 if drill(a[0]) else 1)
    serve(a[0], "--no-browser" not in sys.argv)

"""Checks a plan from LibreCAD:   python3 check.py fire school.dxf      (or: cctv, data, sound, all)
Devices are blocks: SMOKE HEAT PULL HORN CAMERA SPEAKER OUTLET RACK. The legend beside the plan is not counted."""
import math, sys
P = {"school": dict(rooms=[("101", "class", 0, 11, 9, 7), ("102", "class", 9, 11, 9, 7), ("Lab", "lab", 18, 11, 18, 7), ("Corridor", "corridor", 0, 8, 36, 3), ("Office", "office", 0, 0, 12, 8), ("Kitchen", "kitchen", 12, 0, 8, 8), ("Canteen", "class", 20, 0, 16, 8)], exits=[(0, 9.5), (36, 9.5)]),
     "clinic": dict(rooms=[("Waiting", "class", 0, 0, 14, 10), ("Office", "office", 14, 0, 8, 10), ("Lab", "lab", 22, 0, 10, 10), ("Pantry", "kitchen", 32, 0, 6, 10), ("Corridor", "corridor", 0, 10, 48, 3), ("Room 1", "class", 0, 13, 8, 6), ("Room 2", "class", 8, 13, 8, 6), ("Room 3", "class", 16, 13, 8, 6), ("X-ray", "lab", 24, 13, 12, 6), ("Records", "office", 36, 13, 12, 6), ("Storage", "class", 38, 0, 10, 10)], exits=[(0, 11.5), (48, 11.5)])}
CODES = {("fire", "school"): 4538, ("cctv", "school"): 7016, ("data", "school"): 2963, ("sound", "school"): 1684, ("all", "clinic"): 8895}
def inserts(path):
    L = [x.strip() for x in open(path, encoding="utf-8", errors="replace")]; T = list(zip(L[::2], L[1::2])); out = []; sec = None; cur = None
    for i, (c, v) in enumerate(T):
        if c == "2" and T[i - 1] == ("0", "SECTION"): sec = v
        if c == "0":
            if cur and "x" in cur and "n" in cur: out.append(cur)
            cur = dict(r=0.0) if v == "INSERT" and sec == "ENTITIES" else None
        elif cur is not None:
            if c == "2": cur["n"] = v.upper()
            elif c in ("10", "20", "50"): cur[{"10": "x", "20": "y", "50": "r"}[c]] = float(v)
    return out
def inside(r, d, e=.02): return r[2] - e <= d["x"] <= r[2] + r[4] + e and r[3] - e <= d["y"] <= r[3] + r[5] + e
def grid(r, s=.5):
    nx, ny = round(r[4] / s), round(r[5] / s); return [(r[2] + i * s, r[3] + j * s) for i in range(nx + 1) for j in range(ny + 1)]
def boxes(r, s): return math.ceil(r[4] / s - 1e-9) * math.ceil(r[5] / s - 1e-9)
def cover(b, D, kind, S, reach, use, err):
    for r in b["rooms"]:
        l = [d for d in D if d["n"] == kind and inside(r, d)]
        if not use(r):
            if l: err.append(f"{r[0]}: {kind} is wrong in this room")
            continue
        bad = [p for p in grid(r) if not any(math.hypot(d["x"] - p[0], d["y"] - p[1]) <= reach + 1e-6 for d in l)]
        if bad: err.append(f"{r[0]}: {len(bad)} points are too far from a {kind}, for example ({bad[0][0]:g}, {bad[0][1]:g})")
        if len(l) > boxes(r, S): err.append(f"{r[0]}: {len(l)} x {kind}, but {boxes(r, S)} are enough")
def fire(b, D):
    e = []; cover(b, D, "SMOKE", 9.1, 6.4, lambda r: r[1] != "kitchen", e); cover(b, D, "HEAT", 6, 4.2, lambda r: r[1] == "kitchen", e)
    for x, y in b["exits"]:
        if not any(d["n"] == "PULL" and math.hypot(d["x"] - x, d["y"] - y) <= 1.5 for d in D): e.append(f"no PULL station within 1.5 m of the exit ({x}, {y})")
    for r in b["rooms"]:
        if not any(d["n"] == "HORN" and inside(r, d) for d in D): e.append(f"{r[0]}: no HORN")
        for d in D:
            if d["n"] in ("SMOKE", "HEAT") and inside(r, d) and min(d["x"] - r[2], r[2] + r[4] - d["x"], d["y"] - r[3], r[3] + r[5] - d["y"]) < .1: e.append(f"{r[0]}: a detector is in the corner or in the wall")
    return e
def cctv(b, D):
    e = []; cor = [r for r in b["rooms"] if r[1] == "corridor"][0]; C = [d for d in D if d["n"] == "CAMERA"]
    if len(C) > len(b["exits"]): e.append(f"{len(C)} cameras, but {len(b['exits'])} are enough")
    for x, y in b["exits"]:
        why = []
        for d in C:
            if not inside(cor, d): why.append("the camera is not in the corridor (walls!)"); continue
            q = math.hypot(x - d["x"], y - d["y"]); a = abs((math.degrees(math.atan2(y - d["y"], x - d["x"])) - d["r"] + 180) % 360 - 180); px = 2560 / (2 * q * math.tan(math.radians(42))) if q else 0
            if q < 2: why.append(f"the camera is only {q:.1f} m away: faces from above")
            elif a > 32: why.append(f"the camera looks {a:.0f} degrees past the door")
            elif px < 250: why.append(f"only {px:.0f} pixels for each meter")
            else: why = None; break
        if why is not None: e.append(f"exit ({x}, {y}): " + (min(why, key=len) if len(why) == 1 else "; ".join(sorted(set(why))) or "no camera"))
    return e
def data(b, D):
    e = []; R = [d for d in D if d["n"] == "RACK"]
    if len(R) != 1: return [f"{len(R)} racks in the plan, but exactly 1 is needed"]
    k = R[0]; home = [r for r in b["rooms"] if inside(r, k)]
    if home and home[0][1] in ("kitchen", "corridor"): e.append(f"the RACK is in the {home[0][0]}: heat, water or people")
    for r in b["rooms"]:
        n = sum(d["n"] == "OUTLET" and inside(r, d) for d in D); w = math.ceil(r[4] * r[5] / 10 - 1e-9) if r[1] in ("office", "lab") else 0
        if n < w: e.append(f"{r[0]}: {n} x OUTLET, but {w} are needed")
    run = lambda d: (abs(d["x"] - k["x"]) + abs(d["y"] - k["y"])) * 1.1 + 7; L = []
    for d in D: L += [run(d)] * {"OUTLET": 2, "CAMERA": 1}.get(d["n"], 0)
    if L:
        print(f"cables: {len(L)}, longest {max(L):.1f} m, together {sum(L):.0f} m, that is {math.ceil(sum(L) / 305 * 1.05)} boxes with 305 m")
        if max(L) > 90: e.append(f"one cable has {max(L):.0f} m: the limit is 90 m")
        if sum(L) / len(L) > MEAN[b["name"]]: e.append(f"the mean cable has {sum(L) / len(L):.1f} m. A better place for the RACK gives less than {MEAN[b['name']]} m")
    return e
MEAN = dict(school=24.5, clinic=23)
def sound(b, D): e = []; cover(b, D, "SPEAKER", 5, 3.6, lambda r: True, e); return e
F = dict(fire=fire, cctv=cctv, data=data, sound=sound)
if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in (*F, "all"): sys.exit(__doc__)
    what, path = sys.argv[1:]; D = inserts(path); name = max(P, key=lambda n: sum(any(inside(r, d, 0) for r in P[n]["rooms"]) for d in D) if len(D) else 0)
    name = next((n for n in P if n in path.lower()), name); b = dict(P[name], name=name); W = max(r[2] + r[4] for r in b["rooms"]); H = max(r[3] + r[5] for r in b["rooms"]); D = [d for d in D if -.5 <= d["x"] <= W + .5 and -.5 <= d["y"] <= H + .5]
    n = {}; [n.update({d["n"]: n.get(d["n"], 0) + 1}) for d in D]; print(name + ":", ", ".join(f"{v} {k}" for k, v in sorted(n.items())) or "no devices yet")
    E = [(w, x) for w in (F if what == "all" else [what]) for x in F[w](b, D)]
    for w, x in E: print(f"  {w}: {x}")
    print(f"CODE {CODES.get((what, name), 0) or 'only for the plan of the project'}" if not E else f"{len(E)} things to correct")

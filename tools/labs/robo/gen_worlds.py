"""Writes robo_labs/worlds/*.sdf, the meshes of floor and walls, and config/rooms_map.pgm. Run gen_meshes.py first, then: python3 tools/labs/robo/gen_worlds.py"""
import pathlib
import numpy as np
import trimesh
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).parent / "robo_labs"; OUT, MESH = HERE / "worlds", HERE / "meshes"
def P(n, c, body=""): return f'    <plugin filename="ignition-gazebo-{n}-system" name="ignition::gazebo::systems::{c}">{body}</plugin>\n'
def world(name, body, step=.002, floor=0):
    s = f'<?xml version="1.0"?>\n<sdf version="1.8">\n  <world name="{name}">\n    <physics name="p" type="ode"><max_step_size>{step}</max_step_size><real_time_factor>1.0</real_time_factor></physics>\n'
    s += P("physics", "Physics") + P("user-commands", "UserCommands") + P("scene-broadcaster", "SceneBroadcaster") + P("sensors", "Sensors", "<render_engine>ogre2</render_engine>")
    s += '    <scene><ambient>0.55 0.55 0.55 1</ambient><background>0.80 0.86 0.92 1</background><grid>false</grid></scene>\n'
    s += '    <light type="directional" name="sun"><pose>0 0 10 0 0 0</pose><cast_shadows>true</cast_shadows><diffuse>0.85 0.85 0.82 1</diffuse><specular>0.2 0.2 0.2 1</specular><direction>-0.35 0.25 -0.9</direction></light>\n'
    s += model("ground", (0, 0, floor), "floor", box=(40, 40, .1), low=.1) + body + "  </world>\n</sdf>\n"; (OUT / f"{name}.sdf").write_text(s)
def size(n): v = np.array([[float(x) for x in l.split()[1:4]] for l in open(MESH / f"{n}.obj") if l.startswith("v ")]); return v.max(0) - v.min(0)
def model(n, p, mesh=None, yaw=0, static=True, m=.1, box=None, low=0):
    """A mesh with a box around it for the collisions. low: how far the box goes below z = 0."""
    d = box if box is not None else size(mesh or n); g = f'<pose>0 0 {d[2]/2-low:.4g} 0 0 0</pose><geometry><box><size>{d[0]:.4g} {d[1]:.4g} {d[2]:.4g}</size></box></geometry>'
    i = "" if static else f'<inertial><pose>0 0 {d[2]/2:.4g} 0 0 0</pose><mass>{m}</mass><inertia><ixx>{m*(d[1]**2+d[2]**2)/12:.2e}</ixx><iyy>{m*(d[0]**2+d[2]**2)/12:.2e}</iyy><izz>{m*(d[0]**2+d[1]**2)/12:.2e}</izz></inertia></inertial>'
    return f'    <model name="{n}"><static>{"true" if static else "false"}</static><pose>{p[0]:g} {p[1]:g} {p[2]:g} 0 0 {yaw:g}</pose><link name="link">{i}<collision name="c">{g}</collision><visual name="v"><geometry><mesh><uri>model://robo_labs/meshes/{mesh or n}.obj</uri></mesh></geometry></visual></link></model>\n'
def slab(name, boxes, picture, w, h):
    """Boxes (x1, y1, z1, x2, y2, z2) with a picture that repeats every w × h meters."""
    V, X, N, F = [], [], [], []
    for a in boxes:
        lo, hi = np.array(a[:3], float), np.array(a[3:], float)
        for k in range(3):
            u, v = ((1, 2), (0, 2), (0, 1))[k]
            for q, sgn in ((lo, -1), (hi, 1)):
                c = []
                for s, t in ((0, 0), (1, 0), (1, 1), (0, 1)): p = np.zeros(3); p[k] = q[k]; p[u] = (lo, hi)[s][u]; p[v] = (lo, hi)[t][v]; c.append(p)
                nn = np.zeros(3); nn[k] = sgn
                if np.dot(np.cross(c[1] - c[0], c[2] - c[0]), nn) < 0: c = c[::-1]
                b = len(V) + 1; V += c; X += [(p[u] / w, p[v] / h) for p in c]; N += [nn] * 4; F += [(b, b + 1, b + 2), (b, b + 2, b + 3)]
    j = lambda t, L: "\n".join(t + " " + " ".join(f"{x:.4g}" for x in p) for p in L)
    (MESH / f"{name}.obj").write_text(f"mtllib {name}.mtl\no {name}\n" + j("v", V) + "\n" + j("vt", X) + "\n" + j("vn", N) + "\nusemtl m\n" + "\n".join("f " + " ".join(f"{i}/{i}/{i}" for i in f) for f in F) + "\n")
    (MESH / f"{name}.mtl").write_text(f"newmtl m\nKa 1 1 1\nKd 1 1 1\nKs 0.05 0.05 0.05\nNs 10\nd 1\nillum 2\nmap_Kd {picture}.png\n")

slab("floor", [(-20, -20, -.1, 20, 20, 0)], "planks", 1.24, 2.0)
world("empty", "")
world("post", model("post", (2.0, 1.0, 0), "fire_hydrant", box=(.3, .3, .745)))

# ---------- three rooms ----------
TH, HIGH = .1, .6
LINES = [(-1, -3, 7, -3), (-1, 3, 7, 3), (-1, -3, -1, 3), (7, -3, 7, 3), (3, -3, 3, -2), (3, -1, 3, 1), (3, 2, 3, 3), (3, 0, 7, 0)]
WALLS = [(min(a, c) - TH / 2, min(b, d) - TH / 2, 0, max(a, c) + TH / 2, max(b, d) + TH / 2, HIGH) for a, b, c, d in LINES]
slab("walls", WALLS, "bricks", 1.45, 1.05)
rooms = '    <model name="walls"><static>true</static><link name="link"><visual name="v"><geometry><mesh><uri>model://robo_labs/meshes/walls.obj</uri></mesh></geometry></visual>'
rooms += "".join(f'<collision name="c{i}"><pose>{(w[0]+w[3])/2:g} {(w[1]+w[4])/2:g} {HIGH/2:g} 0 0 0</pose><geometry><box><size>{w[3]-w[0]:g} {w[4]-w[1]:g} {HIGH:g}</size></box></geometry></collision>' for i, w in enumerate(WALLS)) + "</link></model>\n"
THINGS = [("cabinet", .9, -2.65, 0), ("bin", 1.4, 1.3, 0), ("armchair", 5.2, 1.6, -np.pi / 2), ("shoe_rack", -.75, -1.9, np.pi / 2), ("chair", 2.3, 2.5, -2.2)]
rooms += "".join(model(n, (x, y, 0), yaw=round(w, 4)) for n, x, y, w in THINGS)
world("rooms", rooms + model("red_cube", (6.0, -2.2, 0)) + model("blue_cube", (6.4, 2.4, 0)))
# the map, as SLAM would make it: a cut through walls and furniture at the height of the lidar
RES, X0, Y0, NX, NY, S = .05, -1.5, -3.5, 180, 140, 4
im = Image.new("L", (NX * S, NY * S), 205); dr = ImageDraw.Draw(im); px = lambda x, y: ((x - X0) / RES * S, (NY - (y - Y0) / RES) * S)
dr.rectangle([*px(-1, 3), *px(7, -3)], fill=254); im = im.resize((NX, NY), Image.NEAREST); a = np.array(im); black = np.zeros_like(a, bool)
def cell(x, y): i, j = int((x - X0) / RES), NY - 1 - int((y - Y0) / RES); black[j, i] = True
for w in WALLS:
    for x in np.arange(w[0] + .001, w[3], RES / 2):
        for y in np.arange(w[1] + .001, w[4], RES / 2): cell(x, y)
for n, x, y, w in THINGS:
    m = trimesh.load(MESH / f"{n}.obj", force="mesh"); m.apply_transform(trimesh.transformations.euler_matrix(0, 0, w)); m.apply_translation((x, y, 0)); seg = trimesh.intersections.mesh_plane(m, (0, 0, 1), (0, 0, .193))
    for p, q in seg:
        for t in np.linspace(0, 1, max(2, int(np.linalg.norm(q - p) / .01))): cell(*(p + t * (q - p))[:2])
a[black] = 0; Image.fromarray(a).save(HERE / "config" / "rooms_map.pgm")
(HERE / "config" / "rooms_map.yaml").write_text(f"image: rooms_map.pgm\nmode: trinary\nresolution: {RES}\norigin: [{X0}, {Y0}, 0]\nnegate: 0\noccupied_thresh: 0.65\nfree_thresh: 0.25\n")

# ---------- table with a camera above it; z = 0 is the table top ----------
cam = '    <model name="table_camera"><static>true</static><pose>0.5 0 1.2 0 1.570796 0</pose><link name="link"><sensor name="camera" type="camera"><topic>camera/image</topic><update_rate>10</update_rate><always_on>1</always_on><camera><horizontal_fov>1.0</horizontal_fov><image><width>640</width><height>480</height></image><clip><near>0.1</near><far>5</far></clip></camera></sensor></link></model>\n'
tall = float(size("table")[2])
world("blocks", cam + model("table", (.5, 0, -tall)) + "".join(model(n, p) for n, p in (("red_block", (.6, .15, 0)), ("green_block", (.4, -.2, 0)), ("blue_block", (.7, -.1, 0)))), floor=-tall)

# ---------- the arm hangs on a wall; the floor is 0.35 m below z = 0, so that the arm can hang free ----------
slab("arm_wall", [(-.10, -1.2, -.35, 0, 1.2, 1.35)], "bricks", 1.45, 1.05)
world("arm", '    <model name="wall"><static>true</static><pose>-0.278 0 0 0 0 0</pose><link name="link"><visual name="v"><geometry><mesh><uri>model://robo_labs/meshes/arm_wall.obj</uri></mesh></geometry></visual></link></model>\n', .001, floor=-.35)

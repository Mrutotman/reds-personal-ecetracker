"""Writes robo_labs/meshes: real robots and scanned objects from open repositories, merged, reduced and saved as OBJ in meters.

Run: python3 tools/labs/robo/gen_meshes.py <folder with the clones>   (pip install trimesh pycollada fast-simplification pillow)
Sources and licenses: robo_labs/meshes/CREDITS.md"""
import pathlib, sys
import numpy as np
import trimesh
from PIL import Image
SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ext"); OUT = pathlib.Path(__file__).parent / "robo_labs" / "meshes"; OUT.mkdir(exist_ok=True); pi = np.pi
TB4 = "turtlebot4/turtlebot4_description/meshes/"; C3 = "create3_sim/irobot_create_common/irobot_create_description/meshes/"; G3 = "ros2_kortex/kortex_description/arms/gen3/"
AWS = "house/models/aws_robomaker_residential_"


def T(x=0, y=0, z=0, r=0, p=0, w=0, s=1.0):
    """URDF pose (xyz, rpy) and scale as a matrix."""
    M = trimesh.transformations.euler_matrix(r, p, w, "sxyz"); M[:3, :3] *= s; M[:3, 3] = x, y, z; return M


def load(f, M=np.eye(4), n=None, color=None):
    """Parts of a file as (mesh, color). n = number of triangles to keep."""
    s = trimesh.load(SRC / f, force="scene"); out = []; total = sum(len(g.faces) for g in s.geometry.values())
    for node in s.graph.nodes_geometry:
        A, g = s.graph[node]; m = s.geometry[g]; c = color
        if c is None: c = tuple(round(v / 255, 3) for v in np.array(m.visual.material.main_color)[:3])
        m = trimesh.Trimesh(m.vertices, m.faces, process=True); m.merge_vertices(merge_tex=True, merge_norm=True)
        if n and total > n and len(m.faces) > 60: m = m.simplify_quadric_decimation(face_count=max(40, int(n * len(m.faces) / total)))
        m.apply_transform(M @ A); out.append((m, c))
    return out


def obj(name, parts, shine=.35):
    """One OBJ and MTL. Sharp edges stay sharp, round ones are shaded smoothly."""
    by = {}
    for m, c in parts: by.setdefault(c, []).append(m)
    V, N, F, off = [], [], [], 0; mtl = ""
    for i, (c, L) in enumerate(by.items()):
        m = trimesh.graph.smooth_shade(trimesh.util.concatenate(L), angle=np.radians(32)); k = " ".join(f"{x:.3f}" for x in c)
        mtl += f"newmtl m{i}\nKa {k}\nKd {k}\nKs {shine} {shine} {shine}\nNs 60\nd 1\nillum 2\n"
        V += [f"v {a:.5f} {b:.5f} {d:.5f}" for a, b, d in m.vertices]; N += [f"vn {a:.3f} {b:.3f} {d:.3f}" for a, b, d in m.vertex_normals]
        F += [f"usemtl m{i}"] + ["f " + " ".join(f"{v + 1 + off}//{v + 1 + off}" for v in f) for f in m.faces]; off += len(m.vertices)
    (OUT / f"{name}.obj").write_text(f"mtllib {name}.mtl\no {name}\n" + "\n".join(V + N + F) + "\n"); (OUT / f"{name}.mtl").write_text(mtl)
    b = np.array([m.bounds for m, _ in parts]); print(f"{name:14s} {sum(len(m.faces) for m, _ in parts):6d} triangles", b[:, 0].min(0).round(3), b[:, 1].max(0).round(3), len(by), "colors")


def tex(name, f, picture, M=np.eye(4), size=512, edit=None, floor=True):
    """A model with one texture. floor: put it on z = 0, middle at x = y = 0."""
    s = trimesh.load(SRC / f, force="scene"); L = []
    for node in s.graph.nodes_geometry: A, g = s.graph[node]; m = s.geometry[g].copy(); m.apply_transform(M @ A); L.append(m)
    b = np.array([m.bounds for m in L]); lo, hi = b[:, 0].min(0), b[:, 1].max(0); d = -np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]]) if floor else np.zeros(3)
    im = Image.open(SRC / picture).convert("RGB"); im.thumbnail((size, size)); im = edit(im) if edit else im; im.save(OUT / f"{name}.png", optimize=True)
    V, X, N, F, off = [], [], [], [], 0
    for m in L:
        V += [f"v {a:.5f} {b_:.5f} {c:.5f}" for a, b_, c in m.vertices + d]; X += [f"vt {a:.5f} {b_:.5f}" for a, b_ in m.visual.uv]; N += [f"vn {a:.3f} {b_:.3f} {c:.3f}" for a, b_, c in m.vertex_normals]
        F += ["f " + " ".join(f"{v + 1 + off}/{v + 1 + off}/{v + 1 + off}" for v in f_) for f_ in m.faces]; off += len(m.vertices)
    (OUT / f"{name}.obj").write_text(f"mtllib {name}.mtl\no {name}\n" + "\n".join(V + X + N) + "\nusemtl m\n" + "\n".join(F) + "\n")
    (OUT / f"{name}.mtl").write_text(f"newmtl m\nKa 1 1 1\nKd 1 1 1\nKs 0.1 0.1 0.1\nNs 20\nd 1\nillum 2\nmap_Kd {name}.png\n"); print(f"{name:14s} {sum(len(m.faces) for m in L):6d} triangles, size", (hi - lo).round(3))


def hue(h, sat=1.0, val=1.0):
    """Paint a scanned toy brick in another color (h from 0 to 255), light and shadow stay."""
    def f(im): a = np.array(im.convert("HSV")).astype(float); a[..., 0] = h; a[..., 1] = np.clip(np.maximum(a[..., 1], 150) * sat, 0, 255); a[..., 2] = np.clip(a[..., 2] * val, 0, 255); return Image.fromarray(a.astype("uint8"), "HSV").convert("RGB")
    return f


def blue(im):
    """The red cloth of the storage cube becomes blue, the bright inside stays."""
    a = np.array(im.convert("HSV")); m = (a[..., 1] > 110) & ((a[..., 0] < 20) | (a[..., 0] > 225)); a[..., 0][m] = 156; return Image.fromarray(a, "HSV").convert("RGB")


# ---------- TurtleBot 4 (base: iRobot Create 3). Positions from its own URDF; z = 0 is the floor ----------
b0 = .0642; sh = b0 + .03; blk = (.10, .10, .11)
body = load(C3 + "body_visual.dae", T(z=b0 - .025, w=pi / 2), color=None) + load(C3 + "bumper_visual.dae", T(z=b0 - .025))
body += load(TB4 + "shell.dae", T(z=sh, r=pi / 2, w=pi / 2), 16000, blk)
for x, y in ((.03063, .11431), (.03063, -.11431), (-.07607, .09066), (-.07607, -.09066)): body += load(TB4 + "tower_standoff.dae", T(x, y, sh + .14757, p=pi / 2), 700, (.62, .63, .65))
body += load(TB4 + "tower_sensor_plate.dae", T(z=sh + .25257), color=blk) + load(TB4 + "camera_bracket.dae", T(x=-.118, z=sh + .05257), color=blk)
for y in (1, -1):
    for z in (.09788546, .10688546): body += load(TB4 + "weight_block.dae", T(.06005, y * .0875884, z, r=0 if y > 0 else pi), color=(.7, .7, .72))
obj("rover_body", body)
obj("rover_lidar", load(TB4 + "rplidar.dae", color=(.12, .12, .13)))
obj("rover_camera", load(TB4 + "oakd_pro.dae", n=9000, color=(.2, .21, .22)))
obj("rover_wheel", load("turtlebot3/turtlebot3_description/meshes/wheels/left_tire.stl", T(s=.001 * .03575 / .033), 6000, (.07, .07, .07)))

# ---------- Kinova Gen3 with six joints, 2.4% smaller: 0.41 m between shoulder and elbow become 0.40 m ----------
k = .40 / .41; white, dark = (.86, .87, .89), (.16, .17, .19)
link1 = np.array([[0, -1, 0, 0], [0, 0, 1, 0], [-1, 0, 0, 0], [0, 0, 0, 1.]]) @ np.diag([k, k, k, 1])       # the bicep frame points along -y; here the link lies along +x
shoulder = link1 @ np.linalg.inv(T(0, .005375, -.12838, r=pi / 2)); base = shoulder @ np.linalg.inv(T(0, 0, .15643, r=pi))
elbow = np.linalg.inv(T(x=.40)) @ link1 @ T(0, -.41, 0, r=pi); wrist = elbow @ T(0, .20843, -.006375, r=pi / 2); hand = wrist @ T(0, -.00017505, -.10593, r=-pi / 2)
obj("arm_base", [(m, white if c[0] > .5 else dark) for m, c in load(G3 + "7dof/meshes/base_link.dae", base)] + load(G3 + "6dof/meshes/shoulder_link.STL", shoulder, 8000, white))
obj("arm_link1", load(G3 + "6dof/meshes/bicep_link.STL", link1, 12000, white))
obj("arm_link2", load(G3 + "6dof/meshes/forearm_link.STL", elbow, 8000, white) + load(G3 + "6dof/meshes/spherical_wrist_1_link.STL", wrist, 8000, white))
tex("dumbbell", AWS + "Dumbbell_01/meshes/aws_Dumbbell_01_visual.DAE", AWS + "Dumbbell_01/materials/textures/aws_Dumbbell_01.png", T(s=.01), 128)

# ---------- things in the worlds ----------
GSO = "mujoco_scanned_objects/models/"
tex("fire_hydrant", "gazebo_models/fire_hydrant/meshes/fire_hydrant.dae", "gazebo_models/fire_hydrant/materials/textures/fire_hydrant_diffuse.png", T(s=.008))
tex("red_cube", GSO + "Closetmaid_Premium_Fabric_Cube_Red/model.obj", GSO + "Closetmaid_Premium_Fabric_Cube_Red/texture.png")
tex("blue_cube", GSO + "Closetmaid_Premium_Fabric_Cube_Red/model.obj", GSO + "Closetmaid_Premium_Fabric_Cube_Red/texture.png", edit=blue)
for n, f in (("bricks", "RoomWall"), ("planks", "FloorB")): Image.open(SRC / (AWS + f + f"_01/materials/textures/aws_{f}_01.png")).convert("RGB").resize((768, 512) if n == "bricks" else (384, 620)).save(OUT / f"{n}.png", optimize=True)
Y = "ycb_dataset/ycb/"
for n, s, h in (("red_block", "b", 1), ("green_block", "f", 88), ("blue_block", "e", 156)): tex(n, Y + s + "_lego_duplo/textured.obj", Y + s + "_lego_duplo/texture_map.png", T(s=.05 / .043), 512, hue(h, val=1.9 if h == 1 else 1))
for n, s, z in (("cabinet", "NightStand", 512), ("armchair", "SofaB", 256), ("bin", "Trash", 256), ("shoe_rack", "ShoeRack", 512), ("chair", "ChairA", 512), ("table", "KitchenTable", 1024)): tex(n, AWS + s + f"_01/meshes/aws_{s}_01_visual.DAE", AWS + s + f"_01/materials/textures/aws_{s}_01.png", T(s=.01), z)

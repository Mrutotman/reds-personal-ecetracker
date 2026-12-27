"""Figures of the robotics labs."""
from labfig import *
S = "robo"
MESH = ckt.ROOT / "tools/labs/robo/robo_labs/meshes"; CACHE = {}
def mesh(name, pose=(0, 0, 0), yaw=0, cut=None):
    """Triangles and colors of an OBJ of the labs."""
    col, cur, V, F, C = {}, None, [], [], []
    for l in (MESH / f"{name}.mtl").read_text().splitlines():
        t = l.split()
        if t and t[0] == "newmtl": cur = t[1]
        if t and t[0] == "Kd": col[cur] = [float(x) for x in t[1:4]]
        if t and t[0] == "map_Kd": from PIL import Image; q = np.asarray(Image.open(MESH / t[1]).convert("RGB")).reshape(-1, 3); col[cur] = (q[q.max(1) > 90].mean(0) / 255).tolist()
    for l in (MESH / f"{name}.obj").read_text().splitlines():
        t = l.split()
        if not t: continue
        if t[0] == "v": V.append([float(x) for x in t[1:4]])
        elif t[0] == "usemtl": cur = t[1]
        elif t[0] == "f": F.append([int(x.split("/")[0]) - 1 for x in t[1:4]]); C.append(col[cur])
    V, F, C = np.array(V), np.array(F), np.array(C); q = np.radians(yaw); V = V @ np.array([[np.cos(q), np.sin(q), 0], [-np.sin(q), np.cos(q), 0], [0, 0, 1]]) + np.array(pose); P_ = V[F]
    if cut: k = P_[:, :, 2].max(1) < cut; P_, C = P_[k], C[k]
    return P_, C
def view(key, parts, axes, light=.45, px=420):
    """Picture of real meshes without perspective. axes: (right, up) as (index, sign); the viewer looks along the third axis."""
    if key in CACHE: return CACHE[key]
    from matplotlib.backends.backend_agg import FigureCanvasAgg; from matplotlib.collections import PolyCollection; from matplotlib.figure import Figure
    P_ = np.concatenate([p for p, _ in parts]); C = np.concatenate([c for _, c in parts]); (i, a), (j, b) = axes; e = np.eye(3); d = np.cross(e[i] * a, e[j] * b); n = np.cross(P_[:, 1] - P_[:, 0], P_[:, 2] - P_[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    o = np.argsort((P_ @ d).max(1)); l = n @ (d + .5 * e[j] * b - .4 * e[i] * a) / 1.19; f = light + .62 * np.abs(l); col = np.clip((C * .85 + .12) * f[:, None], 0, 1); X = np.stack([P_[..., i] * a, P_[..., j] * b], -1); lo, hi = X.min((0, 1)), X.max((0, 1)); w, h = hi - lo
    fig = Figure(figsize=(px / 100, px / 100 * h / w), dpi=200); FigureCanvasAgg(fig); ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); fig.patch.set_alpha(0); ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.add_collection(PolyCollection(X[o], facecolors=col[o], edgecolors=col[o], linewidths=.15)); fig.canvas.draw(); im = np.asarray(fig.canvas.buffer_rgba()).copy()
    CACHE[key] = (im, lo, hi); return CACHE[key]
def put(c, v, x, y, a=0, s=1, z=2.2):
    """Place a view: its origin at (x, y), turned by a, s drawing units for each meter."""
    from matplotlib.transforms import Affine2D
    im, lo, hi = v; h = c.ax.imshow(im, extent=(lo[0], hi[0], lo[1], hi[1]), zorder=z, interpolation="antialiased", origin="upper"); X, Y = c._p((x, y)); h.set_transform(Affine2D().rotate(a).scale(s).translate(X, Y) + c.ax.transData)
    k = [(x + s * (u * math.cos(a) - w * math.sin(a)), y + s * (u * math.sin(a) + w * math.cos(a))) for u in (lo[0], hi[0]) for w in (lo[1], hi[1])]; c.ax.update_datalim([c._p(p) for p in k]); c.ax.set_aspect("equal"); c.ax.autoscale_view()
def rover(c, x, y, a=0, s=1):
    """The TurtleBot 4 from above, without its top plate. s = 1: 1.9 units long."""
    k = 5.5 * s; v = view("top", [mesh("rover_body", cut=.345), mesh("rover_lidar", (-.04, 0, .1929), 90), mesh("rover_camera", (-.0596, 0, .2435)), mesh("rover_wheel", (0, .1165, .036)), mesh("rover_wheel", (0, -.1165, .036))], ((0, 1), (1, 1)), 1.1); put(c, v, x, y, a, k)
    return lambda u, w: (x + k * (u * math.cos(a) - w * math.sin(a)), y + k * (u * math.sin(a) + w * math.cos(a)))
lab(1, "The rover in Gazebo: a TurtleBot 4.")(picture(S, "lab1", "gz_rover", (390, 225, 810, 575)))
@lab(1, "The wheels turn with different speed when the rover turns. The square ends where it started.", "b")
def f(k):
    c = Ckt(U=.42); rover(c, 0, 0, pi / 2, 1.6); c.arrow((-2, -.8), (-2, .8), c=GREEN, lw=2.2); c.arrow((2, -.8), (2, .8), c=GREEN, lw=2.2); c.txt((-2.2, 0), "ω left", ha="right", c=GREEN, fs=10.5); c.txt((2.2, 0), "ω right", ha="left", c=GREEN, fs=10.5)
    X = 6.4; [ar(c, a, b, BLUE, 1.9) for a, b in (((X, -1.8), (X + 4, -1.8)), ((X + 4, -1.8), (X + 4, 2.2)), ((X + 4, 2.2), (X, 2.2)), ((X, 2.2), (X, -1.8)))]; c.circ((X, -1.8), .2, fc=RED, ec=RED); c.txt((X, -2.4), "start and end", c=RED, fs=10.5); c.save(S, k)
lab(2, "The rover and the fire hydrant in Gazebo.")(picture(S, "lab2", "gz_post", (390, 255, 760, 620)))
@lab(2, "Three frames. The lidar sees the point in its own frame, and you want it in the world frame.", "a2")
def f(k):
    c = Ckt(U=.42); 
    def fr(x, y, a, n, d=(0, -.45), s=1.5): ar(c, (x, y), (x + s * math.cos(a), y + s * math.sin(a)), RED, 2); ar(c, (x, y), (x - s * math.sin(a), y + s * math.cos(a)), GREEN, 2); c.txt((x + d[0], y + d[1]), n, fs=10.5)
    fr(0, 0, 0, "world (odom)"); a = .45; R = rover(c, 6, 1.6, a, 2.1); fr(*R(0, 0), a, "base\u200a_link", (1.2, -2.7)); fr(*R(-.04, 0), a + pi / 2, "lidar", (-1.3, 2.3), 1.6); L(c, (R(-.04, 0)[0] - 1.1, R(-.04, 0)[1] + 2.05), R(-.04, 0), c="#777", lw=1, z=6); put(c, view("hyd", [mesh("fire_hydrant")], ((0, 1), (1, 1))), 10.9, 5.5, 0, 3.2); L(c, R(-.04, 0), (10.8, 5.4), c="#777", ls="--"); c.txt((11.7, 5.5), "hydrant", ha="left", fs=10.5); L(c, (0, 0), (6, 1.6), c="#bbb", ls=":"); c.save(S, k)
def arm(c, q1, q2, k=8.5, load=1.0, base=True):
    """The Kinova Gen3 from the side, k units for each meter. Returns elbow and tool."""
    side = ((0, 1), (2, 1)); a = (k * .4 * math.cos(q1), k * .4 * math.sin(q1)); b = (a[0] + k * .3 * math.cos(q1 + q2), a[1] + k * .3 * math.sin(q1 + q2))
    if base: put(c, view("base", [mesh("arm_base")], side), 0, 0, 0, k, 2.1)
    put(c, view("l1", [mesh("arm_link1")], side), 0, 0, q1, k, 2.3); put(c, view("l2", [mesh("arm_link2")], side), *a, q1 + q2, k, 2.4); put(c, view("bell", [mesh("dumbbell")], side), b[0], b[1] - .196 * .3 * load * k, 0, k * .3 * load, 2.5); return a, b
lab(3, "The arm in Gazebo: a Kinova Gen3 on a wall, with a dumbbell in the middle of the wrist.")(picture(S, "lab3", "gz_arm", (420, 250, 860, 660)))
@lab(3, "Given is the goal (x, y). Wanted are the two angles. The elbow could also be on the other side.", "a2")
def f(k):
    c = Ckt(U=.42); L(c, (0, 0), (7, 0), c="#aaa", lw=1.1); a, b = arm(c, .95, -.9, load=.5); q = np.linspace(0, .95, 20); c.plot(1.3 * np.cos(q), 1.3 * np.sin(q), c=RED); c.txt((1.6, .65), "q₁", c=RED, ha="left"); L(c, a, (a[0] + 1.7 * math.cos(.95), a[1] + 1.7 * math.sin(.95)), c="#aaa", ls=":"); q = np.linspace(.05, .95, 20); c.plot(a[0] + 1.3 * np.cos(q), a[1] + 1.3 * np.sin(q), c=RED); c.txt((a[0] + 1.5, a[1] + .85), "q₂", c=RED, ha="left"); c.circ(b, .16, fc=GREEN, ec=GREEN, z=6); c.txt((b[0] + .55, b[1]), "goal (x, y)", ha="left", c=GREEN); L(c, (0, 0), b, c="#999", ls="--"); c.save(S, k)
@lab(4, "The level arm needs the most torque. The weights of links and load all pull down.")
def f(k):
    c = Ckt(U=.42); arm(c, 0, 0, 10.5); [ar(c, (x, -.75), (x, -.75 - h), RED, 2) for x, h in ((2.1, .8), (5.8, .6), (7.35, 1.6))]; c.txt((2.4, -1.4), "link 1", ha="left", fs=10.5); c.txt((5.5, -1.2), "link 2", ha="right", fs=10.5); c.txt((8.3, .1), "3 kg", ha="left", c=RED); q = np.linspace(-.5, 2, 30); c.plot(1.2 * np.cos(q), 1.2 * np.sin(q), c=GREEN, lw=2); ar(c, (1.2 * math.cos(1.95), 1.2 * math.sin(1.95)), (1.2 * math.cos(2.25), 1.2 * math.sin(2.25)), GREEN, 2); c.txt((1.1, 1.3), "torque of the motor", c=GREEN, ha="left", fs=10.5); c.save(S, k)
@lab(4, "The gear trades speed for torque.", "b")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("motor", 0, "small torque, fast"), ("gear 1 : N", 2, "η = 0.9"), ("joint", 3, "large torque, slow")], w=2.8, g=1.5, h=1.2); c.save(S, k)
lab(5, "The table with the three toy bricks in Gazebo.")(picture(S, "lab5", "gz_blocks", (420, 320, 760, 520)))
@lab(5, "From pixels to meters: the same angle at the camera, once in the image and once on the table.", "a2")
def f(k):
    c = Ckt(U=.42); O = (5, 5.4); put(c, view("oak", [mesh("rover_camera")], ((1, 1), (0, -1))), 5, 5.42, 0, 13); c.txt((5, 6.05), "camera", fs=10.5); L(c, (0, 0), (10, 0), lw=2.4); L(c, (3.4, 3.9), (6.6, 3.9), c=BLUE, lw=2.2); c.txt((3.2, 3.9), "image", ha="right", c=BLUE, fs=10.5); [L(c, O, p, c="#999", ls="--") for p in ((5, 0), (7.9, 0))]; put(c, view("brick", [mesh("red_block")], ((0, 1), (2, 1))), 7.9, 0, 0, 14); c.arrow((5, 3.6), (5.8, 3.6), c=BLUE, both=True, lw=1.2, head=7); c.txt((4.8, 3.5), "pixels", ha="right", c=BLUE, fs=10.5); c.arrow((5, -.4), (7.9, -.4), c=RED, both=True, lw=1.2); c.txt((6.4, -.8), "meters", c=RED, fs=10.5); c.arrow((1.2, 0), (1.2, 5.4), c="#555", both=True, lw=1.1); c.txt((1, 2.6), "height", ha="right", fs=10.5); c.save(S, k)
lab(6, "The world with three rooms in Gazebo.")(picture(S, "lab6", "gz_rooms", (270, 250, 890, 710)))
@lab(6, "What a map looks like: free (white), wall (black), unknown (gray). The path of the planner keeps away from the walls.", "b")
def f(k):
    c = Ckt(U=.42); c.poly([(-.8, -.8), (12.8, -.8), (12.8, 6.8), (-.8, 6.8)], fc="#bdbdbd", ec="#bdbdbd", z=1); c.poly([(0, 0), (12, 0), (12, 6), (0, 6)], fc="white", lw=4, z=2)
    for a, b in (((6, 0), (6, 1.4)), ((6, 2.8), (6, 6)), ((6, 3.4), (8, 3.4)), ((9.4, 3.4), (12, 3.4))): L(c, a, b, lw=4, z=4)
    c.poly([(2.2, 3.6), (3.4, 3.6), (3.4, 4.6), (2.2, 4.6)], fc="#333", z=4); x = np.array([1, 3, 5, 6, 7, 8.2, 8.7, 8.8, 9.6]); y = np.array([1.6, 1.8, 2.05, 2.1, 2.1, 2.5, 3.4, 4.2, 4.8]); L(c, *zip(x, y), c=GREEN, lw=2.6, z=5); c.circ((1, 1.6), .25, fc=BLUE, ec=BLUE, z=6); c.circ((9.6, 4.8), .25, fc=RED, ec=RED, z=6); c.txt((1, 1), "start", fs=10.5); c.txt((10.1, 4.8), "goal", ha="left", fs=10.5); c.save(S, k)
@lab(7, "Your controller: a model holds the weight, and the PID removes the rest of the error.")
def f(k):
    c = Ckt(U=.42); bx(c, 0, 0, 1.8, 1, "target", 4); c.circ((2.5, 0), .35); c.txt((2.5, 0), "−"); bx(c, 5, 0, 2, 1.1, "PID", 2); c.circ((7.8, 0), .35); c.txt((7.8, 0), "+"); bx(c, 10.6, 0, 2.4, 1.2, "joint", 0); bx(c, 7.8, 2.2, 3, 1, "gravity(q₁, q₂)", 3, 10.5); [ar(c, a, b) for a, b in (((.9, 0), (2.15, 0)), ((2.85, 0), (4, 0)), ((6, 0), (7.45, 0)), ((8.15, 0), (9.4, 0)), ((7.8, 1.7), (7.8, .35)))]; c.txt((8.8, .35), "torque", fs=10.5); L(c, (10.6, -.6), (10.6, -1.7), (2.5, -1.7)); ar(c, (2.5, -1.7), (2.5, -.35)); c.txt((6.5, -2.05), "measured angle", fs=10.5); c.save(S, k)
@lab(7, "How to read your plots: too little Kd swings, a good setting comes to rest quickly.", "b")
def f(k):
    fig, a = plot(5, 2.5, "time", "angle"); t = np.linspace(0, 6, 400); a.axhline(1, c=GREY, ls="--"); [a.plot(t, 1 - np.exp(-z * 4 * t) * (np.cos(4 * math.sqrt(1 - z * z) * t) + z / math.sqrt(1 - z * z) * np.sin(4 * math.sqrt(1 - z * z) * t)), c=k_, lw=2, label=n) for z, k_, n in ((.12, RED, "little Kd"), (.75, GREEN, "good"))]; a.plot(t, .72 * (1 - np.exp(-1.6 * t)), c=ORANGE, lw=2, label="no gravity model"); a.legend(fontsize=9.5, frameon=False, loc="lower right"); bare(a); fig.tight_layout(); figkit.save(fig, S, k)
@lab(8, "The zones in front of the rover. Only points inside ±30° count.")
def f(k):
    c = Ckt(U=.42); q = np.linspace(-pi / 6, pi / 6, 30)
    for r, m in ((10, 2), (4.5, 1)): c.poly([(0, 0)] + [(r * math.cos(v), r * math.sin(v)) for v in q], fc=F[m][0], ec=F[m][1])
    rover(c, 0, 0, 0, 1.0); c.txt((3.1, 0), "stop\n0.45 m", c=RED); c.txt((7.2, 0), "slow: 0.15 m/s\nbelow 1.0 m", c=ORANGE); c.txt((11.8, 0), "free", c=GREEN); put(c, view("bin", [mesh("bin")], ((0, 1), (1, 1))), 9.8, 5.7, 0, 4); c.txt((10.4, 5.8), "beside: does not count", ha="left", fs=10.5) if 0 else c.txt((9.8, 6.5), "does not count", fs=10.5); c.save(S, k)
@lab(8, "Your node sits between the driver and the wheels.", "a2")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("driver", 4, "/cmd_vel_raw".replace("_", "\u200a_")), ("safety.py", 1, None), ("wheels", 0, "/cmd_vel".replace("_", "\u200a_"))], w=2.7, g=1.6, h=1.2); bx(c, 2.9, 2.2, 2.2, .9, "/scan", 3); bx(c, 5.9, 2.2, 2.2, .9, "/estop", 2); ar(c, (3.2, 1.75), (3.9, .6)); ar(c, (5.6, 1.75), (4.9, .6)); c.save(S, k)
@lab(9, "Everything comes together: your mission node talks with all parts of the last labs.")
def f(k):
    c = Ckt(U=.42); bx(c, 5.5, 0, 3, 1.4, "mission.py", 1)
    for x, y, t, m in ((0, 1.6, "camera:\nis it red?", 2), (0, -1.6, "lidar:\nhow far?", 3), (11, 1.6, "Nav2:\ndrive there", 0), (11, -1.6, "tf: place\non the map", 4)): bx(c, x, y, 2.9, 1.4, t, m, 10.5); s = 1 if x == 0 else -1; ar(c, (x + s * 1.45, y), (5.5 - s * 1.5, y * .25), INK, 1.5, x > 0)
    c.save(S, k)
if __name__ == "__main__": go(S)

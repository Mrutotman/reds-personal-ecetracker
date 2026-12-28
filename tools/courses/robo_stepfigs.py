"""Pictures inside the steps of the robotics labs. Terminal texts, RViz, Gazebo and the curves were recorded from the real programs (ROS 2, Gazebo, Nav2)."""
from stepfig import *
import ckt, math, robo_labfigs as RF, numpy as np
from ckt import *
S = "robo"; ED = "Text editor: "; P = "robo/robo_labs/robo_labs/"; RT = "/tmp/rt/"
def rd(n, keep=None, drop=r"^\s*$|ros2run|lost!!|total count", a=0, b=None):
    L = re.sub(r"\x1b?\[\d*m", "", open(f"{RT}{n}.txt", errors="replace").read()).replace("\r", "").split("\n"); return [l for l in L if not re.search(drop, l) and (not keep or re.search(keep, l))][a:b]
def te(n, k, cap, L, part="", title="Terminal", cols=74, **o): step(n, k, cap, part)(term(S, L, title, cols=cols, **o))
def co(n, k, cap, f, a, b, hl, notes={}, part="", **o): step(n, k, cap, part)(code(S, P + f if "/" not in f else f, a, b, hl=hl, notes=notes, com="#", title=ED + f.split("/")[-1], cols=o.pop("cols", 80), **o))
def sh(n, k, cap, src, crop=None, rects=(), part=""): step(n, k, cap, part)(cover(S, "", src, list(rects), crop))
def launch(n, k, args, cap="Terminal 1. Leave it open: it is the simulation.", extra=(), **o): te(n, k, cap, [f"$ ros2 launch robo_labs sim.launch.py {args}", *extra], **o)
def check(n, k, cap, lines=None, mask=(), part=""): te(n, k, cap, lambda: [f"$ ros2 run robo_labs check {n}"] + (lines() if lines else rd(f"{n}check")), title="Terminal 2", mask=mask, hl=("FAIL",), cols=100, part=part)
CK = "The check with the start file. It ends with a CODE when every line says PASS."
def plot(k, w, h, f):
    import matplotlib.pyplot as plt; fig, a = plt.subplots(figsize=(w, h)); f(a); a.grid(alpha=.35); [a.spines[s].set_visible(False) for s in ("top", "right")]; fig.tight_layout(); q = tempfile.mktemp(suffix=".png"); fig.savefig(q, dpi=170); plt.close(fig); out(S, k, Image.open(q))
def dot(src, k, lr=True):
    q = tempfile.mktemp(suffix=".png"); subprocess.run(["/opt/mamba/envs/ros/bin/dot", "-Tpng", "-Gdpi=130", "-o", q], input=src.encode(), check=True); im = Image.open(q).convert("RGB"); e = Image.new("RGB", (im.width + 30, im.height + 30), "#fff"); e.paste(im, (15, 15)); out(S, k, e)
# 1
launch(1, 1, "robot:=rover world:=empty", extra=["[INFO] [ign gazebo-1]: process started", "[ros_gz_bridge]: Creating GZ->ROS Bridge: [/scan ...]", "[ros_gz_bridge]: Creating ROS->GZ Bridge: [/cmd_vel ...]", "[ros_gz_sim]: OK creation of entity."], hl=("OK creation",), cap="Terminal 1 (shortened). Wait for the marked line, and leave this terminal open.")
te(1, 2, "Terminal 2: the topics of the rover, the rate of the lidar, and who uses /cmd_vel.", lambda: ["$ ros2 topic list"] + rd("1topics") + ["$ ros2 topic hz /scan"] + rd("1hz", b=2) + ["$ ros2 topic info /cmd_vel"] + rd("1info"), title="Terminal 2", mask=(r"rate: ([\d.]+)", r"min: ([\d.]+)", r"max: ([\d.]+)"))
te(1, 3, "Click into this terminal, then use the keys. The last line shows the speeds; q, w, e, z, x and c change them.", lambda: ["$ ros2 run teleop_twist_keyboard teleop_twist_keyboard"] + [l.expandtabs(4) for l in rd("1tele", drop=r"^\s*$|Session|holonomic|Holonomic|^   [UJM]  |^-+$")], title="Terminal 2")
te(1, 3, "The wheels at 0.3 m/s. The field velocity is in rad/s.", lambda: ["$ ros2 topic echo /joint_states --once"] + rd("1jsd", drop=r"^\s*$|lost|total|---", a=0), "j", "Terminal 3", mask=(r"^- ([\d.]{7,})",))
co(1, 5, "The place where you write.", "drive.py", "def on_odom", 13, ["TODO"], {"cmd.linear.x = 0.2": "this only drives straight"}); here(1, "b", 5)
@step(1, 6, "The turn error is the angle from the direction of the rover to the next corner.", "t")
def f(k):
    c = Ckt(U=.42); a = .25; b = .95; RF.rover(c, 0, 0, a, 1.3); r = 6.4; RF.L(c, (0, 0), (r * math.cos(a), r * math.sin(a)), c="#888", lw=1.3); c.txt((r * math.cos(a) + .2, r * math.sin(a)), "yaw: the rover looks here", ha="left", fs=10.5); e = (5.6 * math.cos(b), 5.6 * math.sin(b)); RF.L(c, (0, 0), e, c=BLUE, lw=1.6); c.circ(e, .17, fc=RED, ec=RED); c.txt((e[0] + .35, e[1]), "next corner (gx, gy)", c=RED, ha="left", fs=10.5); q = np.linspace(a, b, 30); c.plot(3.2 * np.cos(q), 3.2 * np.sin(q), c=RED, lw=1.8); c.txt((3.5 * math.cos(.6), 3.5 * math.sin(.6)), "turn error", c=RED, ha="left", fs=11); c.save("robo", k)
check(1, 7, CK)
@step(1, 8, "The nodes (ovals) and topics (boxes) while your node drives. rqt_graph shows the same parts in its own style.")
def f(k): dot('digraph{rankdir=LR;node[fontname="DejaVu Sans",fontsize=12];edge[color="#555"];node[shape=ellipse,style=filled,fillcolor="#dbeafe"];"/drive";"/ros_gz_bridge";"/robot_state_publisher";node[shape=box,fillcolor="#fff7d6"];"/ros_gz_bridge"->"/odom"->"/drive"->"/cmd_vel"->"/ros_gz_bridge";"/ros_gz_bridge"->"/joint_states"->"/robot_state_publisher"->"/tf_static";"/ros_gz_bridge"->"/scan";}', k)
# 2
launch(2, 2, "robot:=rover world:=post")
te(2, 3, "The position and the turn of the lidar on the rover. The turn comes in three ways: quaternion, radian and degree.", lambda: ["$ ros2 run tf2_ros tf2_echo base_link lidar"] + rd("2tf", drop=r"^\s*$|INFO", b=5), mask=(r"Quaternion \(xyzw\) \[(.*)\]", r"radian\) \[(.*)\]", r"degree\) \[(.*)\]"))
@step(2, 3, "The frames in the PDF (drawn again without the small numbers). An arrow goes from the parent to the child.", "f")
def f(k):
    import glob; t = open(sorted(glob.glob(RT + "frames*.gv"))[-1]).read(); E = re.findall(r'"([^"]+)"\s*->\s*"([^"]+)"', t); assert len(E) > 3; dot('digraph{node[fontname="DejaVu Sans",fontsize=12,style=filled,fillcolor="#dbeafe"];edge[color="#555"];' + "".join(f'"{a}"->"{b}";' for a, b in E) + "}", k)
sh(2, 4, "RViz with grid, robot and lidar. The red points are the side of the post that the lidar sees.", "ro_rviz2", (25, 71, 1125, 682))
co(2, 5, "The nearest lidar point, and the transformation from tf.", "locate.py", "def on_scan", 9, ["i = min", "lookup_transform"], cols=88)
co(2, 6, "The place where you write.", "locate.py", "out = PointStamped()", 8, ["TODO", "out.point.x = x", "out.point.y = y"], cols=88)
check(2, 7, "The check when no node runs. Start locate first. A CODE comes when every line says PASS.")
sh(2, 8, "The display PointStamped in RViz (blue). It lies on the floor, below the points of the lidar. Add new displays with the button Add.", "ro_rv2", (0, 0, 1200, 715))
# 3
launch(3, 2, "robot:=arm world:=arm")
te(3, 3, "Two controllers are active. The arm controller owns (claimed) the torque of both joints.", lambda: ["$ ros2 control list_controllers"] + rd("3ctl", drop=r"^\s*$|INFO") + ["$ ros2 control list_hardware_interfaces"] + rd("3hw", drop=r"^\s*$|INFO"), cols=90)
sh(3, 4, "The arm after this command: joint 1 is at 0.5 rad (up), joint 2 at −0.5 rad (back down).", "gz_arm05", (380, 300, 800, 620))
te(3, 5, "tf2_echo gives the position x, y, z of the tool. Compare x and z with your calculation.", lambda: ["$ ros2 run tf2_ros tf2_echo world tool"] + rd("3tf", drop=r"^\s*$|INFO", b=2), mask=(r"Translation: \[(.*)\]",))
co(3, 6, "The place where you write. Joint 1 sits at the height H.", "arm_ik.py", "L1, L2, H", 7, ["TODO", "return 0.0"], cols=96)
check(3, 7, CK, mask=(r"tool at \((.*?)\)",))
# 4
co(4, 2, "The file with your choice in the last three lines.", "robo/robo_labs/config/motor.yaml", 1, None, ["motor_torque:", "motor_rpm:", "gear:"])
@step(4, 3, "The table with 16 lines. Fill in torque, speed and price, and then your verdict.")
def f(k): sheet(S, k, [["Motor", "Gear", "Joint torque (N m)", "Joint speed (rad/s)", "Strong enough?", "Fast enough?", "Price"], ["M1", "20", "", "", "", "", "2,900"], ["M1", "50", "", "", "", "", "2,900"], ["M1", "100", "", "", "", "", "2,900"], ["…", "…", "", "", "", "", "…"], ["M4", "160", "", "", "", "", "8,400"]])
here(4, "b", 3)
sh(4, 4, "The first setting is too weak: the arm with 3 kg hangs down.", "gz_armweak", (380, 300, 800, 620)); check(4, 4, "The check with the first setting.", part="t")
launch(4, 5, "robot:=arm world:=arm payload:=3.0 motor:=…/motor.yaml", cap="The second line shows the limits of your choice. Here it is still the first setting (M1 with gear 20).", extra=["joint limits: 2.9 N m, 15.71 rad/s"], hl=("limits",), cols=86)
# 5
launch(5, 2, "robot:=none world:=blocks")
sh(5, 3, "The picture of the camera above the table.", "ro_cam1")
sh(5, 4, "The same camera after the red block was moved. Compare it with the picture of step 3.", "ro_cam2")
co(5, 5, "The place for the mask. The start value takes every pixel.", "find_block.py", "TODO: mask of the red", 2, ["TODO", "mask ="], cols=96)
@step(5, 5, "The hue circle of OpenCV as a strip, from 0 to 180. Red is at both ends.", "h")
def f(k):
    import cv2; h = np.linspace(0, 179, 900).astype(np.uint8); a = np.stack([np.tile(h, (80, 1)), np.full((80, 900), 255, np.uint8), np.full((80, 900), 235, np.uint8)], -1); im = Image.new("RGB", (960, 170), "#fff"); im.paste(Image.fromarray(cv2.cvtColor(a, cv2.COLOR_HSV2RGB)), (30, 20)); d = ImageDraw.Draw(im)
    for v in range(0, 181, 30): x = 30 + v * 5; d.line((x, 100, x, 110), fill="#333", width=2); d.text((x, 114), str(v), font=font(18, sans=True), fill="#111", anchor="ma")
    d.text((480, 142), "hue H in OpenCV", font=font(18, sans=True), fill="#444", anchor="ma"); out(S, k, im)
@step(5, 5, "What a good mask looks like: only the red block is white.", "m")
def f(k):
    import cv2; a = cv2.cvtColor(cv2.imread(f"{SHOTS}/ro_cam1.png"), cv2.COLOR_BGR2HSV); m = cv2.inRange(a, (0, 120, 60), (10, 255, 255)) | cv2.inRange(a, (170, 120, 60), (180, 255, 255)); out(S, k, Image.fromarray(m), 640)
co(5, 6, "The place for the position.", "find_block.py", "TODO: pixels to meters", 4, ["TODO", "out.point.x", "out.point.y"], cols=96)
check(5, 7, "The check when no node runs. Start find_block first. A CODE comes when every line says PASS.")
# 6
RV = (0, 0, 1200, 715)
te(6, 1, "Two terminals: the simulation, and the program that makes the map.", ["$ ros2 launch robo_labs sim.launch.py robot:=rover world:=rooms", "", "(Terminal 2)", "$ ros2 launch slam_toolbox online_async_launch.py use_sim_time:=true", "[slam_toolbox]: Registering sensor: [Custom Described Lidar]"], title="Terminals 1 and 2", cols=80)
sh(6, 2, "RViz at the start: the map has only what the lidar sees from here. White is free, black is a wall, gray-green is unknown. Red is the lidar.", "ro_slam1", RV)
sh(6, 3, "After the first meters the map is larger. Drive on until all three rooms are complete.", "ro_slam2", RV)
te(6, 4, "Saving makes two files: the picture and a small text file with the scale.", lambda: ["$ ros2 run nav2_map_server map_saver_cli -f ~/rooms_map", "[map_saver]: Map saved successfully", "$ cat ~/rooms_map.yaml"] + (LABS / "robo/robo_labs/config/rooms_map.yaml").read_text().strip().split("\n"), title="Terminal 4"); here(6, "b", 4)
@step(6, 4, "The picture of a finished map (rooms_map.pgm, enlarged). Yours looks a little different.", "m")
def f(k): im = Image.open(LABS / "robo/robo_labs/config/rooms_map.pgm").convert("RGB"); out(S, k, im.resize((im.width * 5, im.height * 5), Image.NEAREST), 900)
te(6, 5, "The simulation again, then Nav2 with your map.", ["$ ros2 launch robo_labs sim.launch.py robot:=rover world:=rooms", "", "(Terminal 2, all in one line)", "$ ros2 launch nav2_bringup bringup_launch.py use_sim_time:=true map:=$HOME/rooms_map.yaml params_file:=$HOME/ws/src/robo_labs/config/nav2.yaml"], title="Terminals 1 and 2", cols=80)
sh(6, 6, "The rover on its way to room C. The green line is the global path. The colors around the walls are the cost map. Both buttons are at the top.", "ro_nav1", RV)
co(6, 7, "The list of places, with one place as an example.", "patrol.py", "# TODO: room C", 2, ["TODO", "PLACES"], cols=100); co(6, 7, "The place for the second try.", "patrol.py", "for place in PLACES", 6, ["TODO"], part="b", cols=100)
check(6, 8, "The check waits for your node. Then it looks when the rover reaches room C, room B and home. A CODE comes when every line says PASS.", lambda: rd("6check", b=2))
@step(6, 9, "The cost around the walls near the door of a room, calculated from the map. Dark red is close to a wall.")
def f(k):
    import cv2; a = np.asarray(Image.open(LABS / "robo/robo_labs/config/rooms_map.pgm")); occ = (a < 60).astype(np.uint8); d = cv2.distanceTransform(1 - occ, cv2.DIST_L2, 5) * .05; im = Image.new("RGB", (960, 420), "#fff"); dr = ImageDraw.Draw(im)
    for i, r in enumerate((.55, .25)):
        c = np.where(d < r, np.clip(1 - d / r, 0, 1), 0); b = np.full((*a.shape, 3), 255, float); b[a < 215] = (200, 204, 210); b = b * (1 - c[..., None]) + np.array((200, 30, 40)) * c[..., None]; b[occ > 0] = 20; z = Image.fromarray(b.astype(np.uint8)).resize((460, 358), Image.NEAREST); im.paste(z, (10 + 480 * i, 44)); dr.text((240 + 480 * i, 22), f"inflation_radius: {r}", font=font(20, True, True), fill="#111", anchor="mm")
    out(S, k, im)
# 7
C1, C2 = "#2563eb", "#d97706"
def curves(n, k, cap, i, tg, part="", T=None, one=True):
    @step(n, k, cap, part)
    def f(key):
        z = np.load(f"{RT}p{i}.npz"); a, s = z["a"], float(z["s"]); t = a[:, 0] - a[0, 0] - s; m = t >= -.6
        def g(x):
            x.plot(t[m], a[m, 1], c=C1, lw=2, label="joint 1"); x.plot(t[m], a[m, 2], c=C2, lw=2, label="joint 2")
            for q, c in zip(tg, (C1, C2)): x.axhline(q, c=c, ls="--", lw=1.2)
            x.set_xlabel("time in s after the new target"); x.set_ylabel("angle in rad"); x.legend(frameon=False, ncol=2); x.set_xlim(-.6, T or t.max())
        plot(key, 6.4, 3.1, g)
sh(7, 2, "Without a controller the arm hangs straight down.", "gz_armfall", (380, 300, 800, 620))
te(7, 3, "Two terminals: your node, and the target 0 rad for both joints.", ["$ ros2 run robo_labs pid", "", "(Terminal 3)", '$ ros2 topic pub --once /target std_msgs/msg/Float64MultiArray "{data: [0.0, 0.0]}"'], title="Terminals 2 and 3", cols=84); curves(7, 3, "The start file with only P. The target is 0 rad (dashed). Both joints swing, and they stay below it.", 1, (0, 0), "c")
co(7, 4, "The place for the gravity model.", "pid.py", "def gravity", 4, ["TODO", "return 0.0"], cols=90); curves(7, 4, "The same P with your gravity model: the arm now swings around the target. Nothing brakes it yet.", 2, (0, 0), "c")
curves(7, 5, "Higher Kp, but too little Kd: it is fast, but it still rings.", 3, (.5, -.5), "a", 2.5); here(7, "b", 5); curves(7, 5, "A good setting: fast, and almost no overshoot.", 4, (0, 0), "g", 2.5)
co(7, 6, "Everything comes together in this line: P, I with a limit, D and gravity.", "pid.py", "for k in range(2):", 4, ["TODO", "out.append"], cols=90)
te(7, 7, "The two ways to plot. Quotes are needed because of the brackets.", ['$ ros2 run rqt_plot rqt_plot "/joint_states/position[0]"', "", "or", "$ ros2 run plotjuggler plotjuggler"])
check(7, 8, CK); launch(7, 9, "robot:=arm world:=arm control:=effort payload:=2.0", "Only the payload is different.", cols=90)
# 8
here(8, "a2", 2); co(8, 2, "Input and output of your node.", "safety.py", 'self.create_subscription(Twist, "/cmd_vel_raw"', 5, ["cmd_vel_raw", '"/cmd_vel"'], cols=90)
co(8, 3, "The place for the distance.", "safety.py", "def on_scan", 5, ["TODO", "self.front = 9.0"], cols=96)
@step(8, 3, "The rover from above. The angle 0° of the lidar points to the left side. You need only the points in the gray part.", "d")
def f(k):
    c = Ckt(U=.42); q = np.linspace(-math.pi / 6, math.pi / 6, 30); c.ax.fill(*zip(*[c._p(p) for p in [(0, 0)] + [(5.2 * math.cos(t), 5.2 * math.sin(t)) for t in q]]), color="#e3e6eb", zorder=1); RF.rover(c, 0, 0, 0, 1.3); c.arrow((0, 0), (0, 3.2), c=GREEN, lw=2); c.txt((.25, 3.1), "0° of the lidar", c=GREEN, ha="left", fs=10.5); c.arrow((0, 0), (5.8, 0), c=RED, lw=2); c.txt((6, 0), "front of the rover = −90° of the lidar", c=RED, ha="left", fs=10.5)
    for s in (1, -1): c.txt((5.4 * math.cos(math.pi / 6), s * 5.5 * math.sin(math.pi / 6)), "30°", ha="left", fs=10.5)
    c.save("robo", k)
co(8, 4, "The place for the zones, the watchdog and the E-stop. Your changes stand before publish.", "safety.py", "def step", 7, ["slow zone"], cols=90)
@step(8, 4, "The highest forward speed for each distance to the wall, for a driver who wants 0.4 m/s.", "g")
def f(k):
    def g(x): x.plot([0, .45, .45, 1, 1, 2], [0, 0, .15, .15, .4, .4], c=C1, lw=2.4); x.set_xlabel("distance in front (m)"); x.set_ylabel("forward (m/s)"); x.set_xlim(0, 2); x.set_ylim(-.01, .48); x.text(.22, .03, "stop", ha="center"); x.text(.72, .18, "slow", ha="center"); x.text(1.5, .43, "free", ha="center")
    plot(k, 6, 2.7, g)
co(8, 5, "The place for the E-stop.", "safety.py", "def on_estop", 7, ["TODO", "self.latched"], cols=96)
@step(8, 5, "The stop stays on after False. Only /reset ends it.", "g")
def f(k):
    def g(x):
        for i, (n, X, Y, c) in enumerate((("/estop", [0, 2, 2, 4, 4, 8], [0, 0, 1, 1, 0, 0], "#dc2626"), ("/reset", [0, 6, 6, 6.15, 6.15, 8], [0, 0, 1, 1, 0, 0], "#16a34a"), ("stopped", [0, 2, 2, 6, 6, 8], [0, 0, 1, 1, 0, 0], C1))): x.plot(X, np.array(Y) * .7 + 2.2 - 1.1 * i, c=c, lw=2.4)
        x.set_yticks([2.5, 1.4, .3]); x.set_yticklabels(["/estop", "/reset", "stopped"]); x.set_xlabel("time in s"); x.set_xlim(0, 8)
    plot(k, 6, 2.7, g)
co(8, 6, "Both times are there already. Compare them with now().", "safety.py", "def now", 8, ["self.t_raw", "self.t_scan"], cols=90)
check(8, 7, "The check with the start file: the commands go through, but nothing protects the rover.", mask=(r"slow zone.*\(([\d.]+) m/s",))
sh(8, 8, "The rover in front of a wall. With your node it must stop before it touches.", "gz_wall", (500, 215, 960, 565))
# 9
@step(9, 2, "The map of Lab 6 for printing. Draw your places and what the camera sees from there.")
def f(k):
    a = Image.open(LABS / "robo/robo_labs/config/rooms_map.pgm").convert("RGB"); s = 5; im = a.resize((a.width * s, a.height * s), Image.NEAREST); d = ImageDraw.Draw(im); px = lambda x, y: ((x + 1.5) / .05 * s, (a.height - (y + 3.5) / .05) * s)
    for n, x, y in (("room B", 4.2, 2.3), ("room C", 4.5, -1.5), ("start (0, 0)", 0, 0)): u, v = px(x, y); d.ellipse((u - 5, v - 5, u + 5, v + 5), fill="#dc2626"); d.text((u, v + 10), n, font=font(20, True, True), fill="#dc2626", anchor="ma")
    out(S, k, im, 900)
co(9, 4, "The list of places, with one place as an example.", "mission.py", "# TODO: places", 2, ["TODO", "VIEWS"], cols=100); co(9, 4, "The five parts of look().", "mission.py", "# TODO 1", 6, ["TODO"], part="b", cols=106)
sh(9, 5, "What the camera of the rover sees in room C.", "ro_view9")
check(9, 6, "The check has moved the cube and waits for your node. A CODE comes when every line says PASS.", lambda: rd("9check", b=2))
@step(9, 7, "A table for the four runs. You need it for the report, too.")
def f(k): sheet(S, k, [["Run", "Place of the cube", "Found?", "Error (cm)", "Time (s)", "Notes"], ["1", "", "", "", "", ""], ["2", "", "", "", "", ""], ["3", "", "", "", "", ""], ["4", "", "", "", "", ""]], widths=[60, 190, 100, 120, 110, 280])
te(9, 9, "Stop the recording with Ctrl+C. Then look what is inside. This example is only a few seconds long.", lambda: ["$ ros2 bag record -o run1 /odom /scan /found /cmd_vel", "$ ros2 bag info run1"] + [l.split(" | Serial")[0] for l in rd("9info")], cols=92)

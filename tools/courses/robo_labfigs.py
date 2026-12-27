"""Figures of the robotics labs."""
from labfig import *
S = "robo"
def rover(c, x, y, a=0, s=1):
    R = lambda u, v: (x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
    [c.poly([R(-.3, v - .1), R(.3, v - .1), R(.3, v + .1), R(-.3, v + .1)], fc="#444", z=2) for v in (-.62, .62)]; c.poly([R(-.8, -.5), R(.8, -.5), R(.8, .5), R(-.8, .5)], fc="#8fb4e8", ec=BLUE, z=3); c.poly([R(.45, .3), R(.45, -.3), R(.75, 0)], fc=BLUE, z=3); return R
lab(1, "The rover in the Gazebo window.")(picture(S, "lab1", "gz_rover", (400, 300, 760, 500)))
@lab(1, "The wheels turn with different speed when the rover turns. The square ends where it started.", "b")
def f(k):
    c = Ckt(U=.42); rover(c, 0, 0, pi / 2, 1.6); c.arrow((-1.7, -.6), (-1.7, 1), c=GREEN, lw=2.2); c.arrow((1.7, -.6), (1.7, 1), c=GREEN, lw=2.2); c.txt((-1.9, .2), "ω left", ha="right", c=GREEN, fs=10.5); c.txt((1.9, .2), "ω right", ha="left", c=GREEN, fs=10.5)
    X = 6.4; [ar(c, a, b, BLUE, 1.9) for a, b in (((X, -1.8), (X + 4, -1.8)), ((X + 4, -1.8), (X + 4, 2.2)), ((X + 4, 2.2), (X, 2.2)), ((X, 2.2), (X, -1.8)))]; c.circ((X, -1.8), .2, fc=RED, ec=RED); c.txt((X, -2.4), "start and end", c=RED, fs=10.5); c.save(S, k)
lab(2, "The rover and the post in Gazebo.")(picture(S, "lab2", "gz_post", (380, 300, 760, 510)))
@lab(2, "Three frames. The lidar sees the point in its own frame, and you want it in the world frame.", "a2")
def f(k):
    c = Ckt(U=.42); 
    def fr(x, y, a, n, d=(0, -.45), s=1.5): ar(c, (x, y), (x + s * math.cos(a), y + s * math.sin(a)), RED, 2); ar(c, (x, y), (x - s * math.sin(a), y + s * math.cos(a)), GREEN, 2); c.txt((x + d[0], y + d[1]), n, fs=10.5)
    fr(0, 0, 0, "world (odom)"); a = .45; R = rover(c, 6, 1.6, a, 1.7); fr(*R(0, 0), a, "base\u200a_link", (.6, -1.6)); fr(*R(.4, 0), a + pi / 2, "lidar", (1.5, .1), 1.6); c.box(10.6, 5.2, .6, .6, None, fc=F[2][0], ec=ORANGE); L(c, R(.4, 0), (10.8, 5.4), c="#777", ls="--"); c.txt((11.4, 5.5), "point", ha="left", fs=10.5); L(c, (0, 0), (6, 1.6), c="#bbb", ls=":"); c.save(S, k)
def arm(c, q1, q2, l=(3.4, 2.8), lw=9):
    a = (l[0] * math.cos(q1), l[0] * math.sin(q1)); b = (a[0] + l[1] * math.cos(q1 + q2), a[1] + l[1] * math.sin(q1 + q2)); L(c, (0, 0), a, c="#8fb4e8", lw=lw); L(c, a, b, c="#e8bd74", lw=lw); c.circ((0, 0), .28, z=5); c.circ(a, .28, z=5); return a, b
lab(3, "The two-link arm in Gazebo.")(picture(S, "lab3", "gz_arm", (400, 310, 760, 510)))
@lab(3, "Given is the goal (x, y). Wanted are the two angles. The elbow could also be on the other side.", "a2")
def f(k):
    c = Ckt(U=.42); L(c, (-1, 0), (7, 0), c="#aaa", lw=1.1); a, b = arm(c, .95, -.9); q = np.linspace(0, .95, 20); c.plot(1.3 * np.cos(q), 1.3 * np.sin(q), c=RED); c.txt((1.6, .65), "q₁", c=RED, ha="left"); L(c, a, (a[0] + 1.7 * math.cos(.95), a[1] + 1.7 * math.sin(.95)), c="#aaa", ls=":"); q = np.linspace(.05, .95, 20); c.plot(a[0] + 1.3 * np.cos(q), a[1] + 1.3 * np.sin(q), c=RED); c.txt((a[0] + 1.5, a[1] + .85), "q₂", c=RED, ha="left"); c.circ(b, .16, fc=GREEN, ec=GREEN, z=6); c.txt((b[0] + .3, b[1]), "goal (x, y)", ha="left", c=GREEN); L(c, (0, 0), b, c="#999", ls="--"); c.save(S, k)
@lab(4, "The level arm needs the most torque. The weights of links and load all pull down.")
def f(k):
    c = Ckt(U=.42); L(c, (0, -1.4), (0, 0), lw=6, c="#888"); arm(c, 0, 0, (4.2, 3.6), 11); c.box(7.4, -.5, 1, 1, "3 kg", fc=F[1][0], ec=RED, fs=10.5); [ar(c, (x, -.3), (x, -.3 - h), RED, 2) for x, h in ((2.1, 1), (6, .9), (7.9, 2))]; c.txt((2.4, -1.2), "link 1", ha="left", fs=10.5); c.txt((5.8, -1.2), "link 2", ha="right", fs=10.5); q = np.linspace(-.5, 2, 30); c.plot(1.2 * np.cos(q), 1.2 * np.sin(q), c=GREEN, lw=2); ar(c, (1.2 * math.cos(1.95), 1.2 * math.sin(1.95)), (1.2 * math.cos(2.25), 1.2 * math.sin(2.25)), GREEN, 2); c.txt((1.1, 1.3), "torque of the motor", c=GREEN, ha="left", fs=10.5); c.save(S, k)
@lab(4, "The gear trades speed for torque.", "b")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("motor", 0, "small torque, fast"), ("gear 1 : N", 2, "η = 0.9"), ("joint", 3, "large torque, slow")], w=2.8, g=1.5, h=1.2); c.save(S, k)
lab(5, "The table with the three blocks in Gazebo.")(picture(S, "lab5", "gz_blocks", (500, 370, 800, 540)))
@lab(5, "From pixels to meters: the same angle at the camera, once in the image and once on the table.", "a2")
def f(k):
    c = Ckt(U=.42); O = (5, 5.4); bx(c, 5, 5.7, 1.3, .7, "camera", 4, 10); L(c, (0, 0), (10, 0), lw=2.4); L(c, (3.4, 3.9), (6.6, 3.9), c=BLUE, lw=2.2); c.txt((3.2, 3.9), "image", ha="right", c=BLUE, fs=10.5); [L(c, O, p, c="#999", ls="--") for p in ((5, 0), (7.9, 0))]; c.box(7.6, 0, .6, .5, None, fc=F[1][0], ec=RED, r=0); c.arrow((5, 3.6), (5.8, 3.6), c=BLUE, both=True, lw=1.2, head=7); c.txt((5.4, 3.25), "pixels", c=BLUE, fs=10.5); c.arrow((5, -.4), (7.9, -.4), c=RED, both=True, lw=1.2); c.txt((6.4, -.8), "meters", c=RED, fs=10.5); c.arrow((1.2, 0), (1.2, 5.4), c="#555", both=True, lw=1.1); c.txt((1, 2.6), "height", ha="right", fs=10.5); c.save(S, k)
lab(6, "The world with three rooms in Gazebo.")(picture(S, "lab6", "gz_rooms", (380, 320, 820, 590)))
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
    rover(c, 0, 0); c.txt((3.1, 0), "stop\n0.45 m", c=RED); c.txt((7.2, 0), "slow: 0.15 m/s\nbelow 1.0 m", c=ORANGE); c.txt((11.8, 0), "free", c=GREEN); c.box(9.4, 5.4, .8, .8, None, fc=F[4][0]); c.txt((10.4, 5.8), "beside: does not count", ha="left", fs=10.5) if 0 else c.txt((9.8, 6.5), "does not count", fs=10.5); c.save(S, k)
@lab(8, "Your node sits between the driver and the wheels.", "a2")
def f(k):
    c = Ckt(U=.42); flowrow(c, [("driver", 4, "/cmd_vel_raw".replace("_", "\u200a_")), ("safety.py", 1, None), ("wheels", 0, "/cmd_vel".replace("_", "\u200a_"))], w=2.7, g=1.6, h=1.2); bx(c, 2.9, 2.2, 2.2, .9, "/scan", 3); bx(c, 5.9, 2.2, 2.2, .9, "/estop", 2); ar(c, (3.2, 1.75), (3.9, .6)); ar(c, (5.6, 1.75), (4.9, .6)); c.save(S, k)
@lab(9, "Everything comes together: your mission node talks with all parts of the last labs.")
def f(k):
    c = Ckt(U=.42); bx(c, 5.5, 0, 3, 1.4, "mission.py", 1)
    for x, y, t, m in ((0, 1.6, "camera:\nis it red?", 2), (0, -1.6, "lidar:\nhow far?", 3), (11, 1.6, "Nav2:\ndrive there", 0), (11, -1.6, "tf: place\non the map", 4)): bx(c, x, y, 2.9, 1.4, t, m, 10.5); s = 1 if x == 0 else -1; ar(c, (x + s * 1.45, y), (5.5 - s * 1.5, y * .25), INK, 1.5, x > 0)
    c.save(S, k)
if __name__ == "__main__": go(S)

"""Checks a lab while your node and the simulation run:  ros2 run robo_labs check 3"""
import math
import random
import re
import subprocess
import sys
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from rclpy.qos import DurabilityPolicy, QoSProfile
from rclpy.time import Time
from geometry_msgs.msg import Point, PointStamped, Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import JointState, LaserScan
from std_msgs.msg import Bool, Float64MultiArray, String
from std_srvs.srv import Trigger
from tf2_ros import Buffer, TransformListener, TransformException
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

CODE = {1: 4181, 2: 2718, 3: 7031, 4: 5925, 5: 6643, 6: 3907, 7: 8412, 8: 1379, 9: 9264}
H = 0.5


class Check(Node):
    def __init__(self):
        super().__init__("check", parameter_overrides=[Parameter("use_sim_time", value=True)])
        self.ok, self.last, self.n = True, {}, {}
        self.buf = Buffer()
        self.listener = TransformListener(self.buf, self)
        self.path = []

    # ---------- helpers ----------
    def now(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def listen(self, typ, topic):
        def f(m):
            self.last[topic] = m
            self.n[topic] = self.n.get(topic, 0) + 1
        self.create_subscription(typ, topic, f, 20)

    def wait(self, s, until=None):
        """Run for s seconds of simulated time. Stop early when until() is true."""
        while self.now() == 0.0:
            rclpy.spin_once(self, timeout_sec=0.1)
        t = self.now()
        while self.now() - t < s:
            rclpy.spin_once(self, timeout_sec=0.05)
            if until and until():
                return True
        return False

    def test(self, name, ok, info=""):
        self.ok &= bool(ok)
        print(("  PASS  " if ok else "  FAIL  ") + name + (f"   ({info})" if info else ""), flush=True)
        return ok

    def need(self, topic, what, s=15.0):
        """Wait for a topic; end the check if nothing comes."""
        if topic in self.last or self.wait(s, lambda: topic in self.last):
            return
        self.test(what, False, f"nothing arrives on {topic}")
        self.finish(0)

    def finish(self, lab):
        print(f"\nAll tests passed.  CODE {CODE[lab]}" if self.ok else "\nNot finished yet.", flush=True)
        rclpy.shutdown()
        sys.exit(0 if self.ok else 1)

    def pose(self):
        p, q = self.last["/truth"].pose.pose.position, self.last["/truth"].pose.pose.orientation
        return p.x, p.y, 2 * math.atan2(q.z, q.w)

    def speed(self):
        return abs(self.last["/truth"].twist.twist.linear.x)

    def tool(self):
        t = self.buf.lookup_transform("world", "tool", Time()).transform.translation
        return t.x, t.z

    def set_pose(self, world, model, x, y, z):
        req = f'name: "{model}", position: {{x: {x}, y: {y}, z: {z}}}, orientation: {{w: 1}}'
        subprocess.run(["ign", "service", "-s", f"/world/{world}/set_pose", "--reqtype", "ignition.msgs.Pose", "--reptype",
                        "ignition.msgs.Boolean", "--timeout", "3000", "--req", req], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # ---------- the labs ----------
    def lab1(self):
        self.listen(Odometry, "/truth")
        self.need("/truth", "the rover is in the simulation")
        print("Start your node now:  ros2 run robo_labs drive")
        for k, (x, y) in enumerate([(1, 0), (1, 1), (0, 1), (0, 0)]):
            far = [0.0]

            def there():
                px, py, _ = self.pose()
                far[0] = math.hypot(px - x, py - y)
                return far[0] < 0.10
            if not self.test(f"corner {k + 1} at ({x}, {y})", self.wait(40, there), f"distance {far[0]:.2f} m"):
                break
        self.wait(4)
        px, py, _ = self.pose()
        self.test("it stops at the start", self.speed() < 0.02 and math.hypot(px, py) < 0.12, f"{math.hypot(px, py) * 100:.1f} cm away")

    def lab2(self):
        self.listen(Odometry, "/truth")
        self.listen(PointStamped, "/target")
        pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.need("/truth", "the rover is in the simulation")
        self.need("/target", "your node publishes /target")
        for k, (v, w, s) in enumerate([(0, 0, 0.5), (0, 0.6, 2.5), (0.3, 0, 2.0), (0.2, -0.5, 3.0)]):
            cmd = Twist()
            cmd.linear.x, cmd.angular.z = float(v), float(w)
            pub.publish(cmd)
            self.wait(s)
            pub.publish(Twist())
            self.wait(1.5)
            n = self.n["/target"]
            self.wait(0.6)
            p, (x, y, yaw) = self.last["/target"].point, self.pose()
            e = math.hypot(p.x - 2.0, p.y - 1.0)
            self.test(f"pose {k + 1}: x = {x:.2f}, y = {y:.2f}, {math.degrees(yaw):.0f} degrees", e < 0.12 and self.n["/target"] > n + 2,
                      f"you say ({p.x:.2f}, {p.y:.2f}), the post stands at (2.00, 1.00)")
        self.test("the frame is odom", self.last["/target"].header.frame_id == "odom")

    def lab3(self):
        self.listen(JointState, "/joint_states")
        self.need("/joint_states", "the arm is in the simulation")
        pub = self.create_publisher(Point, "/goal", 10)
        self.wait(2, lambda: pub.get_subscription_count() > 0)
        self.test("your node listens to /goal", pub.get_subscription_count() > 0)
        for x, z in [(0.5, 0.7), (0.3, 1.0), (0.6, 0.35), (-0.2, 1.05), (0.45, 0.5)]:
            pub.publish(Point(x=x, z=z))
            self.wait(4.5)
            tx, tz = self.tool()
            q = dict(zip(self.last["/joint_states"].name, self.last["/joint_states"].position))
            e = math.hypot(tx - x, tz - z)
            self.test(f"goal ({x}, {z})", e < 0.01 and q["joint2"] < 0.02, f"tool at ({tx:.3f}, {tz:.3f}), error {e * 1000:.0f} mm, joint 2 {math.degrees(q['joint2']):.0f} degrees")
        a = self.tool()
        for x, z in [(0.8, 0.6), (0.05, 0.5)]:
            pub.publish(Point(x=x, z=z))
            self.wait(3)
            b = self.tool()
            self.test(f"({x}, {z}) is out of reach: the arm stays", math.dist(a, b) < 0.01, f"moved {math.dist(a, b) * 1000:.0f} mm")

    def lab4(self):
        self.listen(JointState, "/joint_states")
        self.create_subscription(String, "/robot_description", lambda m: self.last.update({"/robot_description": m}),
                                 QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        self.need("/joint_states", "the arm is in the simulation")
        self.need("/robot_description", "the robot description is there")
        pub = self.create_publisher(JointTrajectory, "/arm_controller/joint_trajectory", 10)
        self.wait(2)

        def move(q1, t):
            p = JointTrajectoryPoint(positions=[q1, 0.0], velocities=[0.0, 0.0])
            p.time_from_start.sec, p.time_from_start.nanosec = int(t), int((t % 1) * 1e9)
            pub.publish(JointTrajectory(joint_names=["joint1", "joint2"], points=[p]))
        z = lambda q1: H + 0.7 * math.sin(q1)
        move(-1.0, 3.0)
        self.wait(5)
        move(0.0, 2.0)
        self.wait(4)
        e = abs(self.tool()[1] - z(0))
        self.test("the arm holds 3 kg straight out", e < 0.02, f"the tool hangs {e * 1000:.0f} mm away")
        move(1.0, 0.7)
        peak = [0.0]

        def look():
            m = self.last["/joint_states"]
            peak[0] = max(peak[0], abs(m.velocity[m.name.index("joint1")]))
        self.wait(0.9, look)
        e = abs(self.tool()[1] - z(1.0))
        self.test("it lifts from 0 to 57 degrees in 0.7 s", e < 0.04, f"{e * 1000:.0f} mm away after 0.9 s")
        self.wait(2)
        w = {j: v for j, v in zip(self.last["/joint_states"].name, self.last["/joint_states"].effort)}
        lim = float(re.search(r'name="joint1".*?velocity="([\d.]+)"', self.last["/robot_description"].data, re.S).group(1))
        self.test("motor and gear are fast enough for this", peak[0] < 0.97 * lim, f"highest speed {peak[0]:.2f} rad/s, limit {lim:.2f} rad/s")
        self.test("it stays up", abs(self.tool()[1] - z(1.0)) < 0.02, f"torque of joint 1: {abs(w.get('joint1', 0)):.1f} N m")

    def lab5(self):
        self.listen(PointStamped, "/block")
        self.need("/block", "your node publishes /block")
        for k in range(4):
            x, y = round(random.uniform(0.25, 0.75), 3), round(random.uniform(-0.35, 0.35), 3)
            while min(math.dist((x, y), c) for c in ((0.4, -0.2), (0.7, -0.1))) < 0.1:
                x, y = round(random.uniform(0.25, 0.75), 3), round(random.uniform(-0.35, 0.35), 3)
            self.set_pose("blocks", "red_block", x, y, 0.025)
            self.wait(1.5)
            p = self.last["/block"].point
            e = math.hypot(p.x - x, p.y - y)
            self.test(f"block at ({x:.3f}, {y:.3f})", e < 0.010, f"you say ({p.x:.3f}, {p.y:.3f}), error {e * 1000:.1f} mm")
        self.set_pose("blocks", "red_block", 5, 5, 0.025)
        self.wait(1.5)
        n = self.n["/block"]
        self.wait(1.5)
        self.test("no block, no message", self.n["/block"] - n < 2, f"{self.n['/block'] - n} messages in 1.5 s")
        self.set_pose("blocks", "red_block", 0.6, 0.15, 0.025)

    def visit(self, places, s):
        for name, x, y, r in places:
            d = [99.0]

            def there():
                px, py, _ = self.pose()
                d[0] = min(d[0], math.hypot(px - x, py - y))
                return math.hypot(px - x, py - y) < r
            if not self.test(name, self.wait(s, there), f"nearest distance {d[0]:.2f} m"):
                return

    def lab6(self):
        self.listen(Odometry, "/truth")
        self.need("/truth", "the rover is in the simulation")
        print("Start your node now:  ros2 run robo_labs patrol")
        self.visit([("room C", 4.5, -1.5, 0.35), ("room B", 4.2, 2.3, 0.35), ("home again", 0, 0, 0.35)], 150)

    def lab7(self):
        self.listen(JointState, "/joint_states")
        self.need("/joint_states", "the arm is in the simulation")
        pub = self.create_publisher(Float64MultiArray, "/target", 10)
        js = lambda: [self.last["/joint_states"].position[self.last["/joint_states"].name.index(j)] for j in ("joint1", "joint2")]
        pub.publish(Float64MultiArray(data=js()))
        self.wait(1)
        pub.publish(Float64MultiArray(data=[0.0, 0.0]))
        self.wait(5)
        for goal in ([0.8, -0.6], [1.4, 0.0], [0.2, 0.5]):
            q0, t0, log = js(), self.now(), []
            pub.publish(Float64MultiArray(data=goal))
            self.wait(4, lambda: log.append((self.now() - t0, js())) is not None)
            for k in range(2):
                step = goal[k] - q0[k]
                if abs(step) < 0.1:
                    continue
                over = max((q[k] - goal[k]) * math.copysign(1, step) for _, q in log) / abs(step) * 100
                late = max([t for t, q in log if abs(q[k] - goal[k]) > 0.03], default=0)
                end = sum(abs(q[k] - goal[k]) for t, q in log if t > 3.5) / max(1, sum(t > 3.5 for t, _ in log))
                self.test(f"joint {k + 1} to {goal[k]} rad", over < 10 and late < 1.5 and end < 0.01, f"overshoot {over:.0f}%, settled after {late:.2f} s, final error {end:.3f} rad")

    def lab8(self):
        self.listen(Odometry, "/truth")
        self.listen(LaserScan, "/scan")
        raw, stop = self.create_publisher(Twist, "/cmd_vel_raw", 10), self.create_publisher(Bool, "/estop", 10)
        reset = self.create_client(Trigger, "/reset")
        self.need("/truth", "the rover is in the simulation")
        self.test("your node offers /reset", reset.wait_for_service(timeout_sec=5.0))

        def drive(v, w, s, until=None):
            log, t = [], self.now()
            while self.now() - t < s:
                c = Twist()
                c.linear.x, c.angular.z = float(v), float(w)
                raw.publish(c)
                self.wait(0.05)
                x, y, _ = self.pose()
                log.append((x, y, self.speed()))
                if until and until():
                    break
            return log
        log = drive(0.4, 0, 2.5)
        self.test("free way: full speed", max(v for *_, v in log) > 0.37, f"{max(v for *_, v in log):.2f} m/s")
        stop.publish(Bool(data=True))
        drive(0.4, 0, 1.0)
        self.test("E-stop", self.speed() < 0.02, f"{self.speed():.2f} m/s")
        stop.publish(Bool(data=False))
        drive(0.4, 0, 1.0)
        self.test("E-stop released, no reset: it still stands", self.speed() < 0.02, f"{self.speed():.2f} m/s")
        reset.call_async(Trigger.Request())
        drive(0.4, 0, 1.0)
        self.test("after the reset it drives again", self.speed() > 0.1, f"{self.speed():.2f} m/s")
        self.wait(1.6)
        self.test("the driver is silent: stop", self.speed() < 0.02, f"{self.speed():.2f} m/s")
        log = drive(0.4, 0, 16)                       # the wall is at x = 2.95
        near = [v for x, _, v in log if 2.95 - x < 0.85]
        self.test("slow zone: at most 0.15 m/s", near and max(near) < 0.18, f"{max(near, default=0):.2f} m/s")
        d = 2.95 - self.pose()[0]
        self.test("it stops 0.35 to 0.50 m before the wall", 0.35 < d < 0.50 and self.speed() < 0.02, f"{d:.2f} m")
        drive(-0.3, 0, 2.5)
        self.test("backwards is possible", 2.95 - self.pose()[0] > d + 0.3, f"{2.95 - self.pose()[0]:.2f} m")

    def lab9(self):
        self.listen(Odometry, "/truth")
        self.listen(PointStamped, "/found")
        self.need("/truth", "the rover is in the simulation")
        x, y = random.choice([(6.0, -2.2), (5.8, -0.6), (6.3, 1.0), (5.9, 2.4)])
        self.set_pose("rooms", "red_cube", x, y, 0.15)
        print("The red cube has a new place. Start your node now:  ros2 run robo_labs mission")
        hit = [9.0]

        def watch():
            px, py, _ = self.pose()
            hit[0] = min(hit[0], math.hypot(px - x, py - y))
            return "/found" in self.last
        if self.test("the rover reports the cube on /found", self.wait(400, watch)):
            p = self.last["/found"]
            e = math.hypot(p.point.x - x, p.point.y - y)
            self.test("the position is right (25 cm)", e < 0.25 and p.header.frame_id == "map", f"you say ({p.point.x:.2f}, {p.point.y:.2f}) in {p.header.frame_id}, it is ({x}, {y})")
            self.test("it did not touch the cube", hit[0] > 0.35, f"nearest distance {hit[0]:.2f} m")
            self.visit([("home again", 0, 0, 0.35)], 200)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in "123456789":
        sys.exit("Which lab? Example:  ros2 run robo_labs check 3")
    k = int(sys.argv[1])
    rclpy.init()
    c = Check()
    print(f"Lab {k}")
    getattr(c, f"lab{k}")()
    c.finish(k)

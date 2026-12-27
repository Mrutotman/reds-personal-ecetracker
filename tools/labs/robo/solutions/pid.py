"""Lab 7: hold the arm at /target (two angles in rad) with your own controller."""
import math
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray

G = 9.81
M1, M2, MT = 1.5, 1.0, 1.0          # link 1, link 2, tool in kg
L1, L2 = 0.40, 0.30


def gravity(q1, q2):
    """Torques in N m that hold the arm still. The mass of a link is at its middle."""
    c1, c12 = math.cos(q1), math.cos(q1 + q2)
    t2 = G * c12 * L2 * (M2 / 2 + MT)
    t1 = t2 + G * c1 * L1 * (M1 / 2 + M2 + MT)
    return t1, t2


class Pid(Node):
    def __init__(self):
        super().__init__("pid", parameter_overrides=[Parameter("use_sim_time", value=True)])
        self.kp, self.ki, self.kd = [180.0, 60.0], [60.0, 30.0], [22.0, 6.0]
        self.target, self.sum, self.t = None, [0.0, 0.0], None
        self.create_subscription(Float64MultiArray, "/target", self.on_target, 10)
        self.create_subscription(JointState, "/joint_states", self.on_state, 10)
        self.pub = self.create_publisher(Float64MultiArray, "/effort_controller/commands", 10)

    def on_target(self, msg):
        self.target = list(msg.data)

    def on_state(self, msg):
        q = [msg.position[msg.name.index(j)] for j in ("joint1", "joint2")]
        w = [msg.velocity[msg.name.index(j)] for j in ("joint1", "joint2")]
        t = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        dt = 0.0 if self.t is None else t - self.t
        self.t = t
        if self.target is None:
            self.target = q
        g = gravity(*q)
        out = []
        for k in range(2):
            e = self.target[k] - q[k]
            if abs(e) < 0.2:                                    # integral only near the target
                self.sum[k] = max(-0.5, min(0.5, self.sum[k] + e * dt))
            out.append(self.kp[k] * e + self.ki[k] * self.sum[k] - self.kd[k] * w[k] + g[k])
        self.pub.publish(Float64MultiArray(data=out))


def main():
    rclpy.init()
    try:
        rclpy.spin(Pid())
    except KeyboardInterrupt:
        pass

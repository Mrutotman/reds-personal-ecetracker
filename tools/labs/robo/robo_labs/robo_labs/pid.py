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
    # TODO
    return 0.0, 0.0


class Pid(Node):
    def __init__(self):
        super().__init__("pid", parameter_overrides=[Parameter("use_sim_time", value=True)])
        self.kp, self.ki, self.kd = [40.0, 20.0], [0.0, 0.0], [0.0, 0.0]     # TODO: tune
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
            # TODO: integral with a limit, D from the measured speed w[k], gravity
            out.append(self.kp[k] * e)
        self.pub.publish(Float64MultiArray(data=out))


def main():
    rclpy.init()
    try:
        rclpy.spin(Pid())
    except KeyboardInterrupt:
        pass

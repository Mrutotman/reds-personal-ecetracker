"""Lab 8: a guard between the driver (/cmd_vel_raw) and the rover (/cmd_vel)."""
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Bool
from std_srvs.srv import Trigger

STOP, SLOW, V_SLOW = 0.45, 1.0, 0.15        # m, m, m/s


class Safety(Node):
    def __init__(self):
        super().__init__("safety")
        self.raw, self.t_raw, self.t_scan = Twist(), -9.0, -9.0
        self.front, self.latched = 0.0, False
        self.create_subscription(Twist, "/cmd_vel_raw", self.on_raw, 10)
        self.create_subscription(LaserScan, "/scan", self.on_scan, 10)
        self.create_subscription(Bool, "/estop", self.on_estop, 10)
        self.create_service(Trigger, "/reset", self.on_reset)
        self.pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_timer(0.05, self.step)

    def now(self):
        return self.get_clock().now().nanoseconds * 1e-9

    def on_raw(self, msg):
        self.raw, self.t_raw = msg, self.now()

    def on_scan(self, s):
        self.t_scan = self.now()
        # The lidar is turned by +90 degrees. "Front" of the rover is -90 degrees of the lidar.
        # TODO: smallest distance within +-30 degrees of the front
        self.front = 9.0

    def on_estop(self, msg):
        pass            # TODO: True latches the stop. False alone does not release it.

    def on_reset(self, req, res):
        self.latched = False
        res.success = True
        return res

    def step(self):
        cmd = Twist()
        cmd.linear.x, cmd.angular.z = self.raw.linear.x, self.raw.angular.z
        # TODO: slow zone, stop zone (backwards and turning stay possible)
        # TODO: no raw command for 0.5 s, or no scan for 0.5 s: stop
        # TODO: latched: stop
        self.pub.publish(cmd)


def main():
    rclpy.init()
    try:
        rclpy.spin(Safety())
    except KeyboardInterrupt:
        pass

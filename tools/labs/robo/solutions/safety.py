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
        near = 9.0
        for i, r in enumerate(s.ranges):
            a = s.angle_min + i * s.angle_increment + math.pi / 2      # angle seen from the rover
            a = math.atan2(math.sin(a), math.cos(a))
            if abs(a) < math.radians(30) and math.isfinite(r):
                near = min(near, r)
        self.front = near

    def on_estop(self, msg):
        if msg.data:
            self.latched = True

    def on_reset(self, req, res):
        self.latched = False
        res.success = True
        return res

    def step(self):
        cmd = Twist()
        cmd.linear.x, cmd.angular.z = self.raw.linear.x, self.raw.angular.z
        if self.front < STOP:
            cmd.linear.x = min(0.0, cmd.linear.x)
        elif self.front < SLOW:
            cmd.linear.x = min(V_SLOW, cmd.linear.x)
        old = self.now() - self.t_raw > 0.5 or self.now() - self.t_scan > 0.5
        if self.latched or old:
            cmd = Twist()
        self.pub.publish(cmd)


def main():
    rclpy.init()
    try:
        rclpy.spin(Safety())
    except KeyboardInterrupt:
        pass

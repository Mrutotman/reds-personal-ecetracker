"""Lab 1: drive a square of 1 m x 1 m, counter-clockwise, and stop at the start."""
import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry


class Drive(Node):
    def __init__(self):
        super().__init__("drive")
        self.pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.create_subscription(Odometry, "/odom", self.on_odom, 10)
        self.goals = [(1.0, 0.0), (1.0, 1.0), (0.0, 1.0), (0.0, 0.0)]

    def on_odom(self, msg):
        p, q = msg.pose.pose.position, msg.pose.pose.orientation
        yaw = 2 * math.atan2(q.z, q.w)
        cmd = Twist()
        if self.goals:
            gx, gy = self.goals[0]
            dist = math.hypot(gx - p.x, gy - p.y)
            err = math.atan2(gy - p.y, gx - p.x) - yaw
            err = math.atan2(math.sin(err), math.cos(err))      # -pi ... pi
            if dist < 0.03:
                self.goals.pop(0)
            else:
                cmd.angular.z = max(-1.0, min(1.0, 2.0 * err))
                if abs(err) < 0.15:
                    cmd.linear.x = min(0.3, 0.05 + 0.8 * dist)
        self.pub.publish(cmd)


def main():
    rclpy.init()
    try:
        rclpy.spin(Drive())
    except KeyboardInterrupt:
        pass

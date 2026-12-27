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
            # TODO: angle to the goal, turn error between -pi and pi
            # TODO: turn first, then drive. Near the goal: self.goals.pop(0)
            cmd.linear.x = 0.2
        self.pub.publish(cmd)


def main():
    rclpy.init()
    try:
        rclpy.spin(Drive())
    except KeyboardInterrupt:
        pass

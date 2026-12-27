"""Lab 2: find the nearest object with the lidar and publish its position in the frame "odom"."""
import math
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import PointStamped
from tf2_ros import Buffer, TransformListener, TransformException


class Locate(Node):
    def __init__(self):
        super().__init__("locate")
        self.buf = Buffer()
        self.listener = TransformListener(self.buf, self)
        self.create_subscription(LaserScan, "/scan", self.on_scan, 10)
        self.pub = self.create_publisher(PointStamped, "/target", 10)

    def on_scan(self, scan):
        i = min(range(len(scan.ranges)), key=lambda k: scan.ranges[k])
        r = scan.ranges[i]
        a = scan.angle_min + i * scan.angle_increment
        x, y = r * math.cos(a), r * math.sin(a)        # point in the frame "lidar"
        try:
            T = self.buf.lookup_transform("odom", "lidar", Time()).transform
        except TransformException:
            return
        out = PointStamped()
        out.header.frame_id = "odom"
        out.header.stamp = scan.header.stamp
        q, t = T.rotation, T.translation
        yaw = 2 * math.atan2(q.z, q.w)
        c, s = math.cos(yaw), math.sin(yaw)
        out.point.x = t.x + c * x - s * y
        out.point.y = t.y + s * x + c * y
        self.pub.publish(out)


def main():
    rclpy.init()
    try:
        rclpy.spin(Locate())
    except KeyboardInterrupt:
        pass

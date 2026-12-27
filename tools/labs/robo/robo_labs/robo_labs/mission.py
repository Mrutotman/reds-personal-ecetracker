"""Lab 9: find the red cube, report its place on /found in the frame "map", and come home."""
import math
import cv2
import rclpy
from cv_bridge import CvBridge
from geometry_msgs.msg import PointStamped, PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from rclpy.time import Time
from sensor_msgs.msg import Image, LaserScan
from tf2_ros import Buffer, TransformListener, TransformException

FOV = 1.2                       # camera, rad
CUBE = 0.30                     # edge of the cube in m
# TODO: places from which you can see every corner of rooms B and C: (x, y, yaw in degrees)
VIEWS = [(4.5, -1.5, 0.0)]


class Mission(BasicNavigator):
    def __init__(self):
        super().__init__()
        self.bridge, self.image, self.scan = CvBridge(), None, None
        self.create_subscription(Image, "/camera/image", lambda m: setattr(self, "image", m), 5)
        self.create_subscription(LaserScan, "/scan", lambda m: setattr(self, "scan", m), 5)
        self.pub = self.create_publisher(PointStamped, "/found", 10)
        self.buf = Buffer()
        self.listener = TransformListener(self.buf, self)

    def place(self, x, y, yaw):
        p = PoseStamped()
        p.header.frame_id = "map"
        p.header.stamp = self.get_clock().now().to_msg()
        p.pose.position.x, p.pose.position.y = float(x), float(y)
        p.pose.orientation.z = math.sin(math.radians(yaw) / 2)
        p.pose.orientation.w = math.cos(math.radians(yaw) / 2)
        return p

    def drive(self, x, y, yaw):
        """True when the rover arrived."""
        for _ in range(3):
            self.goToPose(self.place(x, y, yaw))
            while not self.isTaskComplete():
                pass
            if self.getResult() == TaskResult.SUCCEEDED:
                return True
            self.clearAllCostmaps()
        return False

    def fresh(self):
        """Wait for a new picture and a new scan."""
        self.image = self.scan = None
        while self.image is None or self.scan is None:
            rclpy.spin_once(self, timeout_sec=0.1)

    def look(self):
        """Place of the red cube in the frame "map", or None."""
        self.fresh()
        img = self.bridge.imgmsg_to_cv2(self.image, "bgr8")
        # TODO 1: red pixels (Lab 5). Fewer than 60: return None
        # TODO 2: column u of the center -> angle to the left of the camera axis
        # TODO 3: distance of the lidar in this direction (Lab 8: the lidar is turned by +90 degrees)
        # TODO 4: the ray ends at the front of the cube. Go half an edge further
        # TODO 5: point in the frame "lidar" -> frame "map" with self.buf (Lab 2)
        return None


def main():
    rclpy.init()
    m = Mission()
    m.setInitialPose(m.place(0, 0, 0))
    m.waitUntilNav2Active()
    for v in VIEWS:
        if not m.drive(*v):
            continue
        p = m.look()
        if p is not None:
            out = PointStamped()
            out.header.frame_id = "map"
            out.point.x, out.point.y = p
            for _ in range(5):
                m.pub.publish(out)
                rclpy.spin_once(m, timeout_sec=0.1)
            print(f"red cube at ({p[0]:.2f}, {p[1]:.2f})")
            break
    m.drive(0, 0, 180)
    rclpy.shutdown()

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
VIEWS = [(4.5, -1.5, -30.0), (4.5, -1.5, 30.0), (4.2, 0.9, 0.0), (4.2, 2.4, 0.0)]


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
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (0, 120, 50), (10, 255, 255)) | cv2.inRange(hsv, (170, 120, 50), (180, 255, 255))
        k = cv2.moments(mask, binaryImage=True)
        if k["m00"] < 60:
            return None
        w = img.shape[1]
        f = w / 2 / math.tan(FOV / 2)
        left = math.atan2(w / 2 - k["m10"] / k["m00"], f)
        a = left - math.pi / 2                                  # the same direction, seen from the lidar
        s = self.scan
        i = round((a - s.angle_min) / s.angle_increment) % len(s.ranges)
        r = min(s.ranges[(i + d) % len(s.ranges)] for d in range(-2, 3))
        if not math.isfinite(r):
            return None
        r += CUBE / 2
        x, y = r * math.cos(a), r * math.sin(a)
        try:
            T = self.buf.lookup_transform("map", "lidar", Time()).transform
        except TransformException:
            return None
        yaw = 2 * math.atan2(T.rotation.z, T.rotation.w)
        return (T.translation.x + math.cos(yaw) * x - math.sin(yaw) * y, T.translation.y + math.sin(yaw) * x + math.cos(yaw) * y)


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

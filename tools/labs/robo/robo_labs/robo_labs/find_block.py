"""Lab 5: find the red block with OpenCV and publish its position on the table."""
import math
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from cv_bridge import CvBridge
from sensor_msgs.msg import Image
from geometry_msgs.msg import PointStamped

CAM_X, CAM_Y, CAM_Z = 0.5, 0.0, 1.2     # camera position, it looks straight down
TOP = 0.05                              # height of the block's top face
FOV = 1.0                               # horizontal angle of view in rad


class FindBlock(Node):
    def __init__(self):
        super().__init__("find_block")
        self.bridge = CvBridge()
        self.create_subscription(Image, "/camera/image", self.on_image, 10)
        self.pub = self.create_publisher(PointStamped, "/block", 10)

    def on_image(self, msg):
        img = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        h, w = img.shape[:2]
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        # TODO: mask of the red pixels. Red lies at both ends of the hue circle (0 and 180).
        mask = cv2.inRange(hsv, (0, 0, 0), (180, 255, 255))
        m = cv2.moments(mask, binaryImage=True)
        if m["m00"] < 50:
            return
        u, v = m["m10"] / m["m00"], m["m01"] / m["m00"]
        out = PointStamped()
        out.header.frame_id = "world"
        out.header.stamp = msg.header.stamp
        # TODO: pixels to meters with the pinhole model.
        # The top of the image is +x of the table, the left side is +y.
        out.point.x = CAM_X
        out.point.y = CAM_Y
        self.pub.publish(out)


def main():
    rclpy.init()
    try:
        rclpy.spin(FindBlock())
    except KeyboardInterrupt:
        pass

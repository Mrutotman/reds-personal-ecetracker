"""Lab 6: visit three places with Nav2, then go home."""
import math
import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

# TODO: room C (4.5, -1.5), room B (4.2, 2.3), home (0, 0). Each one as (x, y, yaw in degrees)
PLACES = [(1.5, 0.0, 0.0)]


def pose(nav, x, y, yaw):
    p = PoseStamped()
    p.header.frame_id = "map"
    p.header.stamp = nav.get_clock().now().to_msg()
    p.pose.position.x, p.pose.position.y = float(x), float(y)
    p.pose.orientation.z = math.sin(math.radians(yaw) / 2)
    p.pose.orientation.w = math.cos(math.radians(yaw) / 2)
    return p


def main():
    rclpy.init()
    nav = BasicNavigator()
    nav.setInitialPose(pose(nav, 0, 0, 0))
    nav.waitUntilNav2Active()
    for place in PLACES:
        nav.goToPose(pose(nav, *place))
        while not nav.isTaskComplete():
            pass
        # TODO: if the result is not TaskResult.SUCCEEDED, try the same place a second time
        print(place, nav.getResult())
    rclpy.shutdown()

"""Lab 6: visit three places with Nav2, then go home."""
import math
import rclpy
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult

PLACES = [(4.5, -1.5, 0.0), (4.2, 2.3, 0.0), (0.0, 0.0, 180.0)]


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
        for attempt in (1, 2):
            nav.goToPose(pose(nav, *place))
            while not nav.isTaskComplete():
                pass
            print(place, "attempt", attempt, nav.getResult())
            if nav.getResult() == TaskResult.SUCCEEDED:
                break
            nav.clearAllCostmaps()
    rclpy.shutdown()

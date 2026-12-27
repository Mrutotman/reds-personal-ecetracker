"""Lab 3: move the tool of the arm to the point /goal (x and z in the frame "world")."""
import math
import rclpy
from rclpy.node import Node
from rclpy.duration import Duration
from geometry_msgs.msg import Point
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

L1, L2, H = 0.40, 0.30, 0.50        # links and height of joint 1 in m


def ik(x, z):
    """Joint angles in rad with the elbow up (joint 2 negative), or None if the point is out of reach."""
    z = z - H
    c2 = (x * x + z * z - L1 * L1 - L2 * L2) / (2 * L1 * L2)
    if abs(c2) > 1:
        return None
    q2 = -math.acos(c2)
    q1 = math.atan2(z, x) - math.atan2(L2 * math.sin(q2), L1 + L2 * math.cos(q2))
    return q1, q2


class ArmIk(Node):
    def __init__(self):
        super().__init__("arm_ik")
        self.pub = self.create_publisher(JointTrajectory, "/arm_controller/joint_trajectory", 10)
        self.create_subscription(Point, "/goal", self.on_goal, 10)

    def on_goal(self, g):
        q = ik(g.x, g.z)
        if q is None:
            self.get_logger().warn(f"({g.x:.2f}, {g.z:.2f}) is out of reach")
            return
        p = JointTrajectoryPoint(positions=[float(v) for v in q], velocities=[0.0, 0.0])
        p.time_from_start = Duration(seconds=2.0).to_msg()
        self.pub.publish(JointTrajectory(joint_names=["joint1", "joint2"], points=[p]))


def main():
    rclpy.init()
    try:
        rclpy.spin(ArmIk())
    except KeyboardInterrupt:
        pass

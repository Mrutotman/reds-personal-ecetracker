"""Starts Gazebo with a robot.

ros2 launch robo_labs sim.launch.py robot:=rover world:=rooms
ros2 launch robo_labs sim.launch.py robot:=arm world:=arm control:=trajectory
Add gui:=false to run without the window.
"""
import os
import yaml
import xacro
from ament_index_python.packages import get_package_prefix, get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction, SetEnvironmentVariable, TimerAction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

ROVER_BRIDGE = [
    "/cmd_vel@geometry_msgs/msg/Twist]ignition.msgs.Twist",
    "/odom@nav_msgs/msg/Odometry[ignition.msgs.Odometry",
    "/truth@nav_msgs/msg/Odometry[ignition.msgs.Odometry",
    "/tf@tf2_msgs/msg/TFMessage[ignition.msgs.Pose_V",
    "/scan@sensor_msgs/msg/LaserScan[ignition.msgs.LaserScan",
    "/camera/image@sensor_msgs/msg/Image[ignition.msgs.Image",
    "/joint_states@sensor_msgs/msg/JointState[ignition.msgs.Model",
]


def setup(context):
    arg = lambda n: LaunchConfiguration(n).perform(context)
    share = get_package_share_directory("robo_labs")
    sim = {"use_sim_time": True}
    world = os.path.join(share, "worlds", arg("world") + ".sdf")
    gz = ["ign", "gazebo", "-r", "-v", "1", world] + ([] if arg("gui") == "true" else ["-s"])
    # Gazebo must find the plugin of ros2_control
    libs = os.path.join(get_package_prefix("ign_ros2_control"), "lib") + ":" + os.environ.get("LD_LIBRARY_PATH", "")
    models = os.path.dirname(share) + ":" + os.environ.get("IGN_GAZEBO_RESOURCE_PATH", "")   # and the meshes
    out = [SetEnvironmentVariable("IGN_GAZEBO_SYSTEM_PLUGIN_PATH", libs), SetEnvironmentVariable("IGN_GAZEBO_RESOURCE_PATH", models),
           ExecuteProcess(cmd=gz, output="screen")]
    bridge = ["/clock@rosgraph_msgs/msg/Clock[ignition.msgs.Clock"]

    if arg("robot") == "none":
        bridge.append("/camera/image@sensor_msgs/msg/Image[ignition.msgs.Image")
    else:
        maps = {}
        if arg("robot") == "rover":
            bridge += ROVER_BRIDGE
        else:
            maps = {"payload": arg("payload"), "controllers": os.path.join(share, "config", "arm.yaml")}
            if arg("motor"):                        # Lab 4: limits from the motor file
                m = yaml.safe_load(open(os.path.expanduser(arg("motor"))))
                eta = 0.9
                maps["effort"] = str(m["motor_torque"] * m["gear"] * eta)
                maps["velocity"] = str(m["motor_rpm"] * 2 * 3.14159265 / 60 / m["gear"])
                print(f"joint limits: {float(maps['effort']):.1f} N m, {float(maps['velocity']):.2f} rad/s")
        xml = xacro.process_file(os.path.join(share, "urdf", arg("robot") + ".urdf.xacro"), mappings=maps).toxml()
        out.append(Node(package="robot_state_publisher", executable="robot_state_publisher", parameters=[{"robot_description": xml}, sim]))
        out.append(TimerAction(period=4.0, actions=[Node(package="ros_gz_sim", executable="create", output="screen",
                   arguments=["-name", arg("robot"), "-topic", "robot_description", "-x", arg("x"), "-y", arg("y"), "-Y", arg("yaw")])]))
        if arg("robot") == "arm":
            c = {"trajectory": "arm_controller", "effort": "effort_controller"}[arg("control")]
            out.append(TimerAction(period=7.0, actions=[Node(package="controller_manager", executable="spawner", output="screen",
                       arguments=["joint_state_broadcaster", c, "--controller-manager-timeout", "60"])]))
    out.append(Node(package="ros_gz_bridge", executable="parameter_bridge", arguments=bridge, parameters=[sim]))
    if arg("rviz") == "true":
        out.append(Node(package="rviz2", executable="rviz2", parameters=[sim]))
    return out


def generate_launch_description():
    d = dict(robot="rover", world="empty", gui="true", rviz="false", x="0", y="0", yaw="0", payload="0.2", motor="", control="trajectory")
    return LaunchDescription([DeclareLaunchArgument(k, default_value=v) for k, v in d.items()] + [OpaqueFunction(function=setup)])

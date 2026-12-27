"""Labs of ECEN 453 with ROS 2 Humble and Gazebo Fortress. Sources: tools/labs/robo. All labs were run with ROS 2 Humble (RoboStack) and Gazebo Fortress 6.16."""
from labkit import *
import zipfile
D = ROOT / "tools" / "labs" / "robo"; K = D / "robo_labs"
st = lambda n: {n + ".py": (K / "robo_labs" / (n + ".py")).read_text()}; so = lambda n: (D / "solutions" / (n + ".py")).read_text()
T = "Tested in ROS 2 Humble with Gazebo Fortress"; R = "ROS 2, Gazebo"
ZIP = ("Download the package robo_labs (zip)", "../../content/robo/robo_labs.zip")
L = lambda *a: [ZIP, *a]
def pack():
    z = zipfile.ZipFile(ROOT / "content" / "robo" / "robo_labs.zip", "w", zipfile.ZIP_DEFLATED)
    for f in sorted(K.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts: i = zipfile.ZipInfo(str(f.relative_to(D)), (2026, 12, 27, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, f.read_bytes())
    z.close()
SETUP = r"""
These labs use the **real tools of robotics**: ROS 2 Humble, Gazebo, RViz, OpenCV, ros2_control, SLAM Toolbox and Nav2. You write ROS 2 nodes in Python. They drive a simulated **TurtleBot 4** (a rover for schools and research) and a simulated **Kinova Gen3** arm. Shape, size and sensors come from the open files of the makers.

The furniture and the toy bricks are open models too; `robo_labs/meshes/CREDITS.md` names the sources.

**You need a computer with Ubuntu 22.04.** On Windows 10 or 11, install it inside Windows with `wsl --install -d Ubuntu-22.04` (WSL 2 shows the Gazebo window too). 8 GB of memory is enough. A phone can only read the pages.

**1. Install ROS 2 Humble** with the official guide (link in Lab 1), then the other packages:
```
sudo apt install ros-humble-desktop ros-humble-ros-gz ros-humble-xacro \
  ros-humble-ign-ros2-control ros-humble-ros2-controllers \
  ros-humble-slam-toolbox ros-humble-navigation2 ros-humble-nav2-bringup \
  ros-humble-cv-bridge ros-humble-teleop-twist-keyboard \
  python3-colcon-common-extensions
```
**2. Download the package** `robo_labs.zip` (link in each lab), and build it:
```
mkdir -p ~/ws/src && cd ~/ws/src
unzip ~/Downloads/robo_labs.zip
cd ~/ws && colcon build
source /opt/ros/humble/setup.bash && source ~/ws/install/setup.bash
```
Type the last line in **every new terminal**, or put it into `~/.bashrc`.

**3. In each lab**, you change one file in `~/ws/src/robo_labs/robo_labs/`. After each change: `cd ~/ws && colcon build`, then start the node again.

**4. The check program** watches the simulation, not your code: `ros2 run robo_labs check 3`. When the robot really does the job, it prints a **CODE**. Enter this number to finish the lab.

I ran every lab with my solutions in ROS 2 Humble and Gazebo Fortress. I did not test the installation on WSL.
"""
DOC = ("ROS 2 Humble: install and tutorials", "https://docs.ros.org/en/humble/")
lab(1, "Drive a rover in Gazebo", tool=R, time="75 min", tested=T, links=L(DOC, ("Gazebo Fortress", "https://gazebosim.org/docs/fortress")), files=st("drive"),
goal="Start a robot simulation, look into it with the ROS 2 tools, and write your first node: the rover drives a square and stops where it started.",
hand=r"""
The rover is a TurtleBot 4. Its two driven wheels have a radius of 0.03575 m, and are 0.233 m apart. It drives with 0.3 m/s.
$ n&=\frac{v}{2\pi r}\times60
$ \omega_{wheel}&=\frac{\omega\,(0.233/2)}{r}
Compute the wheel speed in rpm. Then compute the speed of each wheel in rad/s when the rover turns on the spot with 1 rad/s.""",
steps="""
1. Terminal 1: `ros2 launch robo_labs sim.launch.py robot:=rover world:=empty`. Wait until you see the rover on the wooden floor.
2. Terminal 2: `ros2 topic list`, `ros2 topic hz /scan`, `ros2 topic echo /odom --once`, and `ros2 topic info /cmd_vel`. Which program listens to `/cmd_vel`?
3. Drive by hand: `ros2 run teleop_twist_keyboard teleop_twist_keyboard`. Hold 0.3 m/s and look at `ros2 topic echo /joint_states`. Compare the wheel speed with your calculation.
4. Stop the simulation with Ctrl+C, and start it again, so that the rover is at (0, 0).
5. Open `drive.py`. The node gets the position from `/odom` and has a list of four corners. Complete the TODO: the angle to the next corner is `atan2(gy - y, gx - x)`, and the turn error must be between −π and π.
6. Rule: turn while the error is large, then drive forward. Slow down near the corner.
7. Build. Terminal 2: `ros2 run robo_labs check 1`. Terminal 3: `ros2 run robo_labs drive`.
8. Run `rqt_graph`, and draw the picture of nodes and topics into your notes.""",
checks=r"""
num :: The CODE of `check 1` :: 4181 :: 0 ::  :: The rover drove the square. :: The simulation must be fresh: rover at (0, 0).
num :: Wheel speed at 0.3 m/s :: 80.1 :: 1.5 :: rpm :: 0.3/(2π · 0.03575) = 1.336 turns each second. :: In `/joint_states`, you see 8.4 rad/s.
num :: Speed of a wheel when the rover turns with 1 rad/s :: 3.26 :: 1 :: rad/s :: 0.1165/0.03575. :: One wheel turns forward, one backward.
rng :: Rate of `/scan` :: 9 :: 11 :: Hz :: The lidar is set to 10 scans in a second. :: `ros2 topic hz /scan`.
mc :: Which robot type is the rover? :: Differential drive: it cannot move sideways :: SCARA :: Omnidirectional :: Delta :: Two driven wheels and a caster.
""", fixes="""
`Package 'robo_labs' not found` :: This terminal does not know your workspace: `source ~/ws/install/setup.bash`.
The rover does not move :: Is the simulation running (play button at the lower left)? Is `/cmd_vel` published: `ros2 topic hz /cmd_vel`?
The rover turns in circles at corner 3 :: The error jumps from +π to −π. Use `atan2(sin(err), cos(err))`.
Your change has no effect :: `colcon build` again, then start the node again.
The window is black or very slow :: Add `gui:=false` to the launch command, and look at the robot in RViz.
""", sol=so("drive"), more="Drive a circle, a figure eight, and then the first letter of your name. Record it with `ros2 bag record /odom`, and plot the path.")

lab(2, "Find an object with lidar and tf", tool=R, time="75 min", tested=T, links=L(("tf2 tutorials", "https://docs.ros.org/en/humble/Tutorials/Intermediate/Tf2/Tf2-Main.html")), files=st("locate"),
goal="Turn a lidar point into world coordinates. The lidar of a TurtleBot 4 is really mounted with a turn of 90°, so you need the full transformation.",
hand=r"""
The rover stands at (1, 0.5) and looks along +x. The lidar is 0.04 m behind the center and turned by +90°. It sees a fire hydrant (the "post") at 1.2 m, at the angle −60° (seen from the lidar).
$ x&=1-0.04+1.2\cos(90^\circ-60^\circ)
$ y&=0.5+1.2\sin(90^\circ-60^\circ)
Compute the position of the post.""",
steps="""
1. Do the calculation by hand.
2. Start `ros2 launch robo_labs sim.launch.py robot:=rover world:=post`.
3. Look at the frames: `ros2 run tf2_ros tf2_echo base_link lidar` and `ros2 run tf2_tools view_frames` (it makes a PDF).
4. Start `rviz2`. Set the fixed frame to `odom`, and add TF, LaserScan (`/scan`) and RobotModel (description topic `/robot_description`). Drive a little with the keyboard. The points of the post must stay at the same place.
5. Open `locate.py`. It finds the nearest lidar point `x, y` and reads the transformation `T` from `odom` to `lidar`.
6. Complete the TODO: yaw from the quaternion, rotation, then the shift.
7. Terminal 2: `ros2 run robo_labs locate`. Terminal 3: `ros2 run robo_labs check 2`. The check drives the rover to four places.
8. Add a PointStamped (`/target`) in RViz. It must sit on the post.""",
checks=r"""
num :: The CODE of `check 2` :: 2718 :: 0 ::  :: Your point stayed on the post from four places. :: Start `locate` before the check.
num :: x of the post in the hand example :: 2 :: 0.5 :: m :: 0.96 + 1.2 cos 30° = 1.999. :: −60° + 90° = 30° in the world.
num :: y of the post in the hand example :: 1.1 :: 0.5 :: m :: 0.5 + 0.6. :: 1.2 sin 30°.
num :: z of the quaternion that `tf2_echo base_link lidar` shows :: 0.707 :: 1 ::  :: sin(90°/2). :: Order x, y, z, w.
mc :: Your point is right at the start, but wrong after the rover turned. What is missing? :: The rotation of the frame :: The shift :: The unit :: The wheel radius :: Only the shift was added.
""", fixes="""
The point is about 90° beside the post :: You ignored the turn of the lidar. Do not add 90° by hand: the transformation has it.
`"odom" passed to lookupTransform does not exist` :: Wait a second after the start. The first transformations are not there yet.
RViz shows nothing :: Set the fixed frame to `odom`, and set `use_sim_time`: `rviz2 --ros-args -p use_sim_time:=true`.
""", sol=so("locate"), more="Use `tf2_geometry_msgs.do_transform_point` in place of your own formula, and compare. Then publish a static frame for a second camera.")

lab(3, "Inverse kinematics of a real-time arm", tool="ROS 2, Gazebo, ros2_control", time="90 min", tested=T, links=L(("ros2_control", "https://control.ros.org/humble/")), files=st("arm_ik"),
goal="Write the inverse kinematics of a two-link arm. Your node sends the angles to a trajectory controller, and the check measures where the tool really is.",
hand=r"""
L₁ = 0.40 m, L₂ = 0.30 m, joint 1 is 0.50 m high (the frame `world` begins 0.35 m above the floor, so that the arm can hang free on its wall). The tool shall go to x = 0.5, z = 0.7. So z above joint 1 is 0.2.
$ \cos q_2&=\frac{x^2+z^2-L_1^2-L_2^2}{2L_1L_2}
$ q_1&=\tan^{-1}\frac zx-\tan^{-1}\frac{L_2\sin q_2}{L_1+L_2\cos q_2}
Compute both angles with the elbow **up** (q₂ negative).""",
steps="""
1. Do the calculation by hand.
2. Start `ros2 launch robo_labs sim.launch.py robot:=arm world:=arm`. You see a Kinova Gen3 on a wall. It falls first, then the controller holds it. Only shoulder and elbow move in these labs. The "tool" is the middle of the wrist, where the dumbbell sits.
3. Look around: `ros2 control list_controllers`, `ros2 control list_hardware_interfaces`, `ros2 topic echo /joint_states --once`.
4. Send one move by hand:
`ros2 topic pub --once /arm_controller/joint_trajectory trajectory_msgs/msg/JointTrajectory "{joint_names: [joint1, joint2], points: [{positions: [0.5, -0.5], time_from_start: {sec: 2}}]}"`
5. Where is the tool now? `ros2 run tf2_ros tf2_echo world tool`. Check it with the forward kinematics.
6. Open `arm_ik.py`, and complete `ik(x, z)`. Return `None` when |cos q₂| is larger than 1.
7. `ros2 run robo_labs arm_ik`, then `ros2 run robo_labs check 3` in another terminal.""",
checks=r"""
num :: The CODE of `check 3` :: 7031 :: 0 ::  :: Five goals within 10 mm, and two goals refused. :: `arm_ik` must run during the check.
num :: q₂ of the hand example :: -80.4 :: 1 :: ° :: cos q₂ = 0.04/0.24. :: 0.25 + 0.04 − 0.16 − 0.09 = 0.04.
num :: q₁ of the hand example :: 55.1 :: 1 :: ° :: 21.8° + 33.3°. :: atan2(0.2, 0.5) and atan2(−0.2958, 0.45).
num :: Height of the tool at q₁ = 0.5, q₂ = −0.5 rad (step 5) :: 0.692 :: 1 :: m :: 0.5 + 0.4 sin 0.5 + 0.3 sin 0. :: The second link is level.
mc :: The goal is 0.05 m beside joint 1. Why can the arm not reach it? :: The smallest reach is L₁ − L₂ = 0.10 m :: The motor is too weak :: The elbow is up :: Gazebo has no such point :: A hole in the middle of the work space.
""", fixes="""
`math domain error` :: `acos` of a number above 1: test the reach first and return `None`.
The height is wrong by 0.5 m :: Subtract the height of joint 1 (H) from z.
Joint 2 is positive :: Take the negative angle for the elbow up.
`Could not contact service /controller_manager` :: The arm is not in the simulation yet, or `ros-humble-ign-ros2-control` is not installed.
""", sol=so("arm_ik"), more="Drive the tool along a straight line: 20 points in one trajectory. Then install MoveIt 2, and let it plan the same move around a box.")

lab(4, "Choose motor and gear, then lift", tool="ROS 2, Gazebo", time="60 min", tested=T, links=L(), files={"motor.yaml": (K / "config" / "motor.yaml").read_text()},
goal="Choose the cheapest motor and gear that can hold and lift 3 kg with the arm. Gazebo uses your limits: a weak motor really drops the load.",
hand=r"""
The arm is level. Link 1 has 1.5 kg (middle at 0.20 m), link 2 has 1.0 kg (middle at 0.55 m), and the load has 3 kg at 0.70 m.
$ \tau&=9.81\,(1.5(0.20)+1.0(0.55)+3(0.70))
$ \tau_{joint}&=\tau_{motor}\,i\,\eta
$ \omega_{joint}&=\frac{\omega_{motor}}{i}
Compute the torque that holds the arm. The arm must move 1 rad in 0.7 s: the top speed of this smooth move is 1.5 · 1/0.7. Compute it too.""",
steps="""
1. Do both calculations.
2. Open `config/motor.yaml`. It has a list of four motors and four gears, with η = 0.9.
3. Make a table with all 16 combinations: joint torque and joint speed. Cross out what is too weak or too slow. The arm must also **accelerate**, so keep at least 50% more than the holding torque.
4. Before you choose: watch the first setting fail. `ros2 launch robo_labs sim.launch.py robot:=arm world:=arm payload:=3.0 motor:=$HOME/ws/src/robo_labs/config/motor.yaml`, then `ros2 run robo_labs check 4`.
5. Write the cheapest good combination into the file. Start the simulation again. The first lines of the launch show the joint limits.
6. Run the check. Then try motor M3 with gear 50, and note by how much the tool hangs down.""",
checks=r"""
num :: The CODE of `check 4` :: 5925 :: 0 ::  :: Holds, lifts and is fast enough. :: Restart the simulation after each change of the file.
num :: Torque that holds the level arm :: 28.9 :: 1 :: N·m :: 9.81 · 2.95. :: 0.3 + 0.55 + 2.1 = 2.95 kg·m.
num :: Top speed of the joint :: 2.14 :: 1.5 :: rad/s :: 1.5/0.7. :: Given in the task.
num :: Joint torque with M3 (0.64 N·m) and gear 100 :: 57.6 :: 0.5 :: N·m :: 0.64 · 100 · 0.9. :: η = 0.9.
mc :: M3 with gear 50 gives 28.8 N·m. What does the simulation show? :: The arm sinks: 28.8 is just below 28.9 :: It lifts easily :: It is too slow :: It breaks the gear :: Holding needs a little more.
mc :: M2 with gear 160 has 46 N·m. Why is it not good? :: The joint reaches only 1.96 rad/s :: It is too weak to hold :: It is too expensive :: The gear is too small :: 3000 rpm/160.
""", fixes="""
The arm hangs down and the check fails at the first line :: The joint torque is below 28.9 N·m.
"fast enough" fails :: The gear is too large. Torque and speed pull in opposite directions.
The limits do not change :: Give the full path of the file you edited, and restart the launch.
""", sol="motor_torque: 0.64\nmotor_rpm: 3000\ngear: 100", more="Move the motor of joint 2 to the base with a belt. How much torque does joint 1 save if each motor has 1.2 kg?")

lab(5, "Find a block with OpenCV", tool="ROS 2, Gazebo, OpenCV", time="75 min", tested=T, links=L(("OpenCV tutorials", "https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html")), files=st("find_block"),
goal="A camera looks down on a table with three toy bricks. Your node finds the red one and publishes its position in meters.",
hand=r"""
The image has 640 × 480 pixels, and the horizontal angle of view is 1.0 rad. The camera hangs 1.20 m high, and the top of a block is 0.05 m high.
$ f&=\frac{640/2}{\tan(1.0/2)}
$ \Delta&=\frac{Z}{f}
Compute f in pixels, and how many mm one pixel covers at the height of the block's top.""",
steps="""
1. Do the calculation by hand.
2. Start `ros2 launch robo_labs sim.launch.py robot:=none world:=blocks`.
3. Look at the picture: `ros2 run rqt_image_view rqt_image_view /camera/image`.
4. Move the red block in the Gazebo window, and watch the picture. Which direction of the table is "up" in the image?
5. Open `find_block.py`. First the mask: red is near hue 0 **and** near 180. Combine two `cv2.inRange` results with `|`. Use saturation above 120.
6. Then the position: from the pixel (u, v) to meters with the pinhole model. The top of the image is +x, the left side is +y.
7. Run your node and `ros2 run robo_labs check 5`. The check moves the block to random places and also takes it away.""",
checks=r"""
num :: The CODE of `check 5` :: 6643 :: 0 ::  :: Four places within 10 mm, and no message without a block. :: Look at the first FAIL line.
num :: f in pixels :: 586 :: 1 :: px :: 320/tan 0.5. :: 0.5 rad, not 0.5°.
num :: Size of one pixel on the block's top :: 1.96 :: 1.5 :: mm :: 1.15/586. :: Z = 1.20 − 0.05.
mc :: Your position has an error of 4% that grows toward the edge of the table. What did you forget? :: The height of the block (0.05 m) :: The color :: The frame name :: The lens cap :: 1.20 in place of 1.15.
mc :: Why HSV and not BGR for the mask? :: The hue stays nearly the same when the light changes :: HSV has more pixels :: BGR has no red :: HSV is a ROS message :: Brightness is separate.
""", fixes="""
The node finds nothing :: Hue in OpenCV goes from 0 to 180, not to 360.
The point is mirrored :: The top of the image is +x, and the left side is +y. Check both signs.
Messages come without a block :: Your mask also takes grey pixels: raise the lowest saturation.
`Unable to open camera topic` :: Look at the name with `ros2 topic list`.
""", sol=so("find_block"), more="Publish the positions of all three blocks. Then send the red one to the arm of Lab 3.")

lab(6, "Make a map and navigate", tool="ROS 2, Gazebo, SLAM Toolbox, Nav2", time="120 min", tested=T, links=L(("Nav2 documentation", "https://docs.nav2.org/"), ("SLAM Toolbox", "https://github.com/SteveMacenski/slam_toolbox")), files=st("patrol"),
goal="Build a map of three rooms with SLAM. Then let Nav2 plan paths on it, and write a patrol through the rooms.",
hand=r"""
Your map has 0.05 m for each pixel. The building is 8 m × 6 m. The rover needs a circle with a radius of 0.19 m, and the doors are 0.9 m wide.
Compute the size of the map in pixels, and how much space is left at each side of the rover in the middle of a door.""",
steps="""
1. **Make the map.** Terminal 1: `ros2 launch robo_labs sim.launch.py robot:=rover world:=rooms`. Terminal 2: `ros2 launch slam_toolbox online_async_launch.py use_sim_time:=true`.
2. Terminal 3: `rviz2 --ros-args -p use_sim_time:=true`. Fixed frame `map`, add Map (`/map`) and LaserScan.
3. Drive slowly through all rooms with `teleop_twist_keyboard`. Come back to the start: SLAM then corrects the map (loop closure).
4. Save it: `ros2 run nav2_map_server map_saver_cli -f ~/rooms_map`. Open the picture. Stop everything.
5. **Navigate.** Start the simulation again, then: `ros2 launch nav2_bringup bringup_launch.py use_sim_time:=true map:=$HOME/rooms_map.yaml params_file:=$HOME/ws/src/robo_labs/config/nav2.yaml`.
6. In RViz, click "2D Pose Estimate" at the start, then "2D Goal Pose" in another room. Watch the global path and the cost map.
7. Open `patrol.py`. Fill the list of places, and try a place a second time when the first try fails.
8. Restart simulation and Nav2. Run `ros2 run robo_labs check 6`, then `ros2 run robo_labs patrol`.
9. Change `inflation_radius` in `nav2.yaml` from 0.55 to 0.25, and compare the paths near the walls.""",
checks=r"""
num :: The CODE of `check 6` :: 3907 :: 0 ::  :: Room C, room B and home. :: Start the check first, then the patrol.
num :: Width of the map for 8 m :: 160 :: 2 :: px :: 8/0.05. :: Meters for each pixel.
num :: Free space at each side in the door :: 0.26 :: 3 :: m :: 0.45 − 0.19. :: Half of the door minus the radius.
mc :: What does the inflation layer do? :: It makes places near walls expensive, so that the path keeps away :: It makes the robot larger in Gazebo :: It fills the tires :: It deletes old obstacles :: Cost falls with the distance.
mc :: AMCL is started with a wrong pose. What do you see in RViz? :: The scan does not fit the walls of the map :: The map turns black :: The wheels stop :: The lidar gets slower :: Give a new pose estimate.
mc :: Which part of Nav2 makes the path through the whole map, and which one the wheel speeds? :: Planner, controller :: Controller, planner :: AMCL, map server :: Costmap, behavior tree :: Global and local.
""", fixes="""
Double walls in the map :: You turned too fast. Drive and turn slowly.
`Timed out waiting for transform from base_link to map` :: AMCL needs a pose: click "2D Pose Estimate", or start `patrol`, which sets it.
The rover does not enter the door :: The map is not clean there, or `inflation_radius` is too large.
You have no good map :: The package has one: `config/rooms_map.yaml`. Use it, and make your own later.
""", sol=so("patrol"), more="Put a new box into the corridor while the rover drives (Gazebo window, Insert). Does the path change? Then read about behavior trees in Nav2.")

lab(7, "Your own joint controller", tool="ROS 2, Gazebo, ros2_control", time="90 min", tested=T, links=L(("PlotJuggler", "https://github.com/facontidavide/PlotJuggler")), files=st("pid"),
goal="Now nobody holds the arm for you: your node sends torques. Write gravity compensation and PID for two joints, and tune them with real plots.",
hand=r"""
The arm is level (q₁ = q₂ = 0) and has a tool of 1 kg.
$ \tau_2&=9.81(0.30)(0.5+1)
$ \tau_1&=\tau_2+9.81(0.40)(0.75+1+1)
Compute both torques. With P control only and K_p = 40, how far does joint 1 hang down (error = τ₁/K_p, for a small angle)?""",
steps="""
1. Do the calculation by hand.
2. Start `ros2 launch robo_labs sim.launch.py robot:=arm world:=arm control:=effort payload:=1.0`. The arm falls down: no controller is active.
3. Start `ros2 run robo_labs pid`. Then: `ros2 topic pub --once /target std_msgs/msg/Float64MultiArray "{data: [0.0, 0.0]}"`. It hangs far below the target. Why?
4. Write `gravity(q1, q2)`: the general form of your hand calculation with cos q₁ and cos(q₁ + q₂). Add it to the output. Now the arm nearly floats.
5. Add D with the **measured** speed: − K_d · w. Raise K_p, then K_d, until the motion is fast without ringing.
6. Add I with a limit, only for the last small error.
7. Plot it: `ros2 run rqt_plot rqt_plot /joint_states/position[0]`, or PlotJuggler.
8. Run `ros2 run robo_labs check 7`: overshoot below 10%, settled in 1.5 s, final error below 0.01 rad.
9. Start the simulation with `payload:=2.0`, but leave MT = 1.0 in the code. Which part of your controller saves you?""",
checks=r"""
num :: The CODE of `check 7` :: 8412 :: 0 ::  :: Three steps with both joints. :: Tune joint 2 first, then joint 1.
num :: Torque of joint 2 for the level arm :: 4.41 :: 1 :: N·m :: 9.81 · 0.45. :: Half of link 2 plus the tool.
num :: Torque of joint 1 for the level arm :: 15.2 :: 1 :: N·m :: 4.41 + 10.79. :: 9.81 · 0.4 · 2.75.
num :: Error of joint 1 with K_p = 40 only :: 0.38 :: 2 :: rad :: 15.2/40. :: Without gravity compensation.
mc :: The load is 1 kg heavier than your model says. Which part removes the last error? :: The integral :: D :: The gravity model :: The time step :: It grows until the error is zero.
mc :: The joint trembles with a high tone after you raised K_d. What do you do? :: Lower K_d or filter the speed :: Raise K_d again :: Remove gravity :: Raise K_i :: Noise and delay.
""", fixes="""
The arm goes up when it should go down :: A positive torque lifts the arm. Check the sign of the gravity part: it must be positive for a level arm.
Large overshoot after a long move :: The integral grew during the move (windup). Limit it, or integrate only near the target.
Nothing moves :: Did you start with `control:=effort`? Look at `ros2 control list_controllers`.
""", sol=so("pid"), more="Read the inertia from the URDF, and add a feed-forward for a smooth trajectory (computed torque).")

lab(8, "A safety node for the rover", tool="ROS 2, Gazebo", time="75 min", tested=T, links=L(), files=st("safety"),
goal="Put a guard between the driver and the wheels: slow zone, stop zone, emergency stop with reset, and a watchdog.",
hand=r"""
The rover drives with 0.4 m/s. The lidar gives a new scan each 0.1 s, your node needs 0.05 s, and the brakes give 1 m/s².
$ s=v\,(t_{scan}+t_{node})+\frac{v^2}{2a}
Compute the stopping distance. Then add 0.21 m, because the lidar sits 0.04 m behind the middle and the rover has a radius of 0.17 m, and 0.10 m of reserve.""",
steps="""
1. Do the calculation by hand. Compare it with STOP = 0.45 m in the file.
2. Open `safety.py`. The driver now sends `/cmd_vel_raw`, and only your node sends `/cmd_vel`.
3. Write `on_scan`: the smallest distance within ±30° in front of the rover. Remember Lab 2: the lidar is turned by +90°.
4. Write the zones in `step`: below 1.0 m at most 0.15 m/s, below 0.45 m no forward motion. Backwards and turning stay possible.
5. Write the E-stop: `True` on `/estop` latches it. Only the service `/reset` releases it, not `False`.
6. Write the watchdog: no raw command or no scan for 0.5 s means stop.
7. Start `ros2 launch robo_labs sim.launch.py robot:=rover world:=rooms`, then `ros2 run robo_labs safety` and `ros2 run robo_labs check 8`.
8. Drive against a wall by hand: `ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=cmd_vel_raw`.
9. Write a list: what can still go wrong (glass, stairs, a crash of your node)? A real robot needs a **certified** safety scanner that cuts the power without ROS.""",
checks=r"""
num :: The CODE of `check 8` :: 1379 :: 0 ::  :: Zones, E-stop, reset and watchdog. :: Restart the simulation, so that the rover is at (0, 0).
num :: Stopping distance :: 0.14 :: 2 :: m :: 0.4 · 0.15 + 0.16/2. :: 0.06 + 0.08.
num :: Smallest useful STOP value with both additions :: 0.45 :: 2 :: m :: 0.14 + 0.21 + 0.10. :: This is the value in the file.
mc :: Why does `False` on `/estop` not release the stop? :: A person must look first and then reset on purpose :: ROS cannot send False :: It saves battery :: The lidar needs time :: No unexpected start.
mc :: Your safety node crashes. What does the rover do in this lab? :: It keeps the last command: ROS alone is not a safety system :: It stops always :: It goes home :: It restarts Gazebo :: The wheel controller needs its own timeout.
""", fixes="""
It stops because of walls at the side :: You look in the wrong direction: the front of the rover is at −90° of the lidar.
It never drives :: Is `t_scan` set in `on_scan`? Do scans arrive?
The reset does not work :: The check sends `False` before the reset. Only `True` may set `latched`.
""", sol=so("safety"), more="Use the ready packages: `twist_mux` for priorities and `nav2_collision_monitor` for zones. Compare them with your node.")

lab(9, "Final project: the search robot", tool="ROS 2, Gazebo, Nav2, OpenCV", time="8 to 12 hours", tested=T, project=True, m=7, links=L(("Nav2 simple commander", "https://docs.nav2.org/commander_api/index.html")), files=st("mission"),
goal=r"""
A red storage cube is hidden in one of two rooms. The rover must find it alone, report its place on the map, and come home. You join everything: navigation, camera, lidar and frames.
| Requirement | Value
| Start | (0, 0) in the hall, map known
| Search | rooms B and C, the cube has a new place each time
| Report | `/found` as PointStamped in the frame `map`, error below 25 cm
| Distance | never nearer than 35 cm to the cube
| End | back at the start, without help""",
hand=r"""
The camera sees the cube at column u = 80 of 320. The angle of view is 1.2 rad.
$ f&=\frac{160}{\tan0.6}
$ \alpha&=\tan^{-1}\frac{160-u}{f}
Compute α (to the left of the camera). Which direction is this for the lidar, which is turned by +90°?""",
steps="""
1. Do the calculation by hand.
2. Draw the map of Lab 6 on paper. From which places can the camera see every corner of rooms B and C? The armchair in room B hides a part.
3. Draw the plan of your program as boxes: drive, look, report, home. What happens when Nav2 fails?
4. Open `mission.py`. The driving part is there. Complete `VIEWS` and `look()` step by step. Test each step with a print.
5. Start the simulation (`world:=rooms`) and Nav2 as in Lab 6. Run your node first without the check: the cube then stands at (6.0, −2.2).
6. Run `ros2 run robo_labs check 9`, and start your node when it says so. The check moves the cube.
7. Run it four times. It must work for each place.
8. Make a launch file that starts simulation, Nav2 and mission together.
9. Record a run: `ros2 bag record /odom /scan /found /cmd_vel`, and film the Gazebo window.
10. Write a report of three pages: node graph, plan, tests with a table (place, error, time), failures, and what a real robot needs in addition.""",
checks=r"""
num :: The CODE of `check 9` :: 9264 :: 0 ::  :: Found, reported and back home. :: Test each part alone first.
num :: α for u = 80 :: 18.9 :: 1.5 :: ° :: atan(80/233.9). :: f = 160/tan 0.6 rad.
num :: The same direction, seen from the lidar :: -71.1 :: 1 :: ° :: 18.9 − 90. :: The lidar is turned by +90°.
mc :: Your reported place is always about 15 cm too near. What did you forget? :: The lidar sees the front of the cube, not its center :: The height of the camera :: The wheel radius :: The time stamp :: Add half an edge.
mc :: The place is right when the rover stands still, but wrong when it turns. Why? :: Picture, scan and tf are from different moments :: The cube moves :: The lidar gets slower :: The map turns :: Stop first, or use the time stamps.
""", fixes="""
The distance is infinite :: The ray misses the cube: check the sign of α. Left is positive.
It reports the brown shoe rack :: Raise the lowest saturation, and ask for more pixels.
`goToPose` ends at once with FAILED :: The place is inside an obstacle or too near a wall.
The rover finds nothing in room B :: The armchair hides the cube. Use a second place.
""", sol=so("mission"), more="Run the same nodes on a real robot. The real TurtleBot 4 has the same topics and frames as this simulation, up to a few names. A self-made rover with an ESP32 (micro-ROS) and a cheap lidar needs only new parameters.")
if __name__ == "__main__": write("robo", SETUP); pack()

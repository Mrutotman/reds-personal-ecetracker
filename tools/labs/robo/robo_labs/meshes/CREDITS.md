# Where the models come from

All meshes here are copies of open models. Changes: merged into fewer files, fewer triangles, saved as OBJ in meters, smaller pictures. Script: `tools/labs/robo/gen_meshes.py` in the repository of the ECE Personal Tracker.

| File | Model | Source | License |
|---|---|---|---|
| rover_body, rover_lidar, rover_camera | TurtleBot 4 (shell, tower, RPLIDAR A1, OAK-D Pro) | github.com/turtlebot/turtlebot4, Clearpath Robotics | Apache 2.0 |
| rover_body (base) | iRobot Create 3 | github.com/iRobotEducation/create3_sim, iRobot Corporation | BSD 3-Clause |
| rover_wheel | tire of the TurtleBot3, scaled to the wheel of the Create 3 | github.com/ROBOTIS-GIT/turtlebot3, ROBOTIS | Apache 2.0 |
| arm_base, arm_link1, arm_link2 | Kinova Gen3, 2.4% smaller | github.com/Kinovarobotics/ros2_kortex, Kinova inc. | BSD 3-Clause |
| dumbbell, cabinet, armchair, bin, shoe_rack, chair, table, bricks, planks | AWS RoboMaker Small House World | github.com/aws-robotics/aws-robomaker-small-house-world, Amazon | MIT-0 |
| fire_hydrant | Gazebo model "Fire hydrant" | github.com/osrf/gazebo_models | CC BY 3.0 |
| red_cube, blue_cube | Google Scanned Objects "Closetmaid Premium Fabric Cube Red" (the blue one is recolored) | github.com/kevinzakka/mujoco_scanned_objects, Google Research | CC BY 4.0 |
| red_block, green_block, blue_block | YCB Object and Model Set, toy bricks (recolored, 16% larger) | github.com/elpis-lab/ycb_dataset, ycbbenchmarks.com | CC BY 4.0 |

The full texts of the BSD licenses are in `LICENSES.txt`. The Apache 2.0 text: https://www.apache.org/licenses/LICENSE-2.0

# Task 4: Robot Description Package

## 1. Project Overview

This project contains a custom ROS 2 package developed by Youssef and Ahmed. It defines the physical and visual properties of a four-wheeled mobile robot using URDF and Xacro. The package is fully integrated with Gazebo for physics simulation (including the TurtleBot3 house world) and RViz2 for sensor visualization. The robot is equipped with functional LiDAR and Camera sensors, allowing for real-time obstacle detection and visual mapping.

---

## 2. Package Structure

```text
robot_description_youssef_ahmed/
├── config/
│   └── gz_bridge.yaml          # Configures the data bridge between ROS 2 and Gazebo
├── launch/
│   ├── display.launch.py       # Launches RViz and Robot State Publisher
│   └── gazebo.launch.py        # Spawns the robot into the Gazebo simulation environment
├── meshes/
│   ├── lidar.stl               # 3D mesh file for the LiDAR sensor
│   └── zed.stl                 # 3D mesh file for the camera sensor
├── rviz/
│   └── robot_view.rviz         # Pre-configured RViz visual settings and displays
├── urdf/
│   ├── robot.gazebo.xacro      # Gazebo-specific physics and sensor plugins
│   └── robot.urdf.xacro        # Main robot macro defining links, joints, and sensors
├── CMakeLists.txt              # Build instructions for the package
└── package.xml                 # Package metadata and dependencies

```

---

## 3. Detailed Linux Commands Used

This project required extensive use of the Linux terminal to navigate the file system, manage directories, and handle version control.

* `cd <directory_path>`: (Change Directory) Used to navigate through the file system. Example: `cd ~/workspaces/my_robot_ws` moves the terminal into the main workspace.
* `mkdir <directory_name>`: (Make Directory) Creates a new, empty folder. Used to create the `task4-robot_description` root repository.
* `cp -r <source> <destination>`: (Copy Recursive) Copies a folder and all of its internal contents to a new location. Used to migrate the package into the Git folder safely.
* `rm -rf <folder_name>`: (Remove Recursive Force) Permanently and forcefully deletes a directory and all of its contents without prompting for confirmation. Crucial for cleaning up build artifacts (`rm -rf build/ install/`) and fixing Git submodule tracking errors (`rm -rf .git`).
* `touch <file_name>`: Creates a brand-new, empty text file. Used to generate this `README.md` file.
* `ls` / `ls -la`: (List) Shows the files and folders in the current directory. The `-la` flag reveals hidden files (like `.git`) and permissions.
* `source <file_path>`: Executes the commands in a given file within the current terminal shell. Used constantly to load the ROS 2 environment settings (`source /opt/ros/jazzy/setup.bash`).

---

## 4. ROS 2 Commands Used

* `colcon build --packages-select robot_description_youssef_ahmed`: Compiles the ROS 2 workspace, isolating the build process to only this specific package to save time.
* `ros2 launch <package_name> <launch_file>`: Executes a Python launch script that can start multiple nodes and configurations simultaneously.
* `ros2 run <package_name> <executable_name>`: Starts a single, specific node (used for the keyboard teleoperation).
* `ros2 topic echo <topic_name>`: Subscribes to a specific data stream and prints the live output to the terminal. Used to verify the LiDAR `Distance` float values were successfully bridging from Gazebo to ROS 2.
* `ros2 topic list`: Prints a list of all currently active communication topics across the ROS 2 network.

---

## 5. How to Launch RViz

To visualize the robot's state, sensor data, and TF tree, open a terminal and run:

```bash
cd ~/workspaces/my_robot_ws
source install/setup.bash
ros2 launch robot_description_youssef_ahmed display.launch.py

```

*Alternatively, you can manually run `rviz2` in an open terminal and load the `robot_view.rviz` configuration file.*

---

## 6. How to Launch Gazebo

To start the physics engine and spawn the robot into the TurtleBot3 house environment, open a terminal and run:

```bash
cd ~/workspaces/my_robot_ws
source install/setup.bash
ros2 launch robot_description_youssef_ahmed gazebo.launch.py

```

---

## 7. Expected Topics

When the simulation and bridge are running correctly, querying `ros2 topic list` will output the following essential topics:

* `/cmd_vel`: (geometry_msgs/Twist) Receives velocity commands to drive the robot.
* `/odom`: (nav_msgs/Odometry) Broadcasts the robot's estimated position based on wheel rotation.
* `/scan`: (sensor_msgs/LaserScan) Contains the 2D array of laser distances for obstacle detection.
* `/camera/image_raw`: (sensor_msgs/Image) Broadcasts the visual RGB feed from the robot's front camera.
* `/robot_description`: (std_msgs/String) Contains the raw URDF string parsed by the Robot State Publisher.
* `/tf` & `/tf_static`: (tf2_msgs/TFMessage) Broadcasts the coordinate frames linking the robot's physical parts.

---

## 8. How to Move the Robot

Ensure the Gazebo simulation is running in the background. Open a **new** terminal window and run the standard ROS 2 keyboard teleoperation node:

```bash
source /opt/ros/jazzy/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard

```

Use the `i`, `j`, `k`, `l`, and `,` keys to publish linear and angular velocities to the `/cmd_vel` topic, driving the robot around the house world.

---

## 9. TF Tree Explanation

The Transform (TF) Tree represents the geometric relationship between every part of the robot and the world.

1. **`odom` (Odometry Frame):** The fixed starting point in the world.
2. **`base_footprint`:** A 2D projection of the robot on the ground plane, used for navigation mapping.
3. **`base_link`:** The physical center of the robot's chassis.
4. **`wheel_links`:** The four wheels, connected to `base_link` via continuous joints allowing rotation.
5. **`lidar_link` & `camera_link`:** Fixed joints mounted directly to the `base_link` that specify the exact physical offsets of where the sensors sit on the chassis. This ensures the laser scan and camera views match the robot's physical orientation.

---

## 10. Screenshots

### Robot in RViz

<img width="664" height="563" alt="image" src="https://github.com/user-attachments/assets/86bb18bd-1fbc-49aa-9e73-a109369ed171" />


### TF Tree

<img width="899" height="522" alt="image" src="https://github.com/user-attachments/assets/6c5710be-fd55-4014-b368-14cc8c541fc7" />


### Robot in Gazebo
<img width="952" height="730" alt="image" src="https://github.com/user-attachments/assets/1324ae25-da44-46b3-8416-85a05a4c35e5" />

### LiDAR Visualization

<img width="670" height="560" alt="image" src="https://github.com/user-attachments/assets/e858f1c1-8c7d-4795-8d8e-792bae1a5dc5" />
<img width="700" height="637" alt="image" src="https://github.com/user-attachments/assets/b76a8840-c7ba-4f62-810a-2b1cb6833fe5" />


### Camera Visualization

<img width="345" height="185" alt="image" src="https://github.com/user-attachments/assets/1fdb10ed-efe2-47f1-9edf-1ef1e00b53c0" />


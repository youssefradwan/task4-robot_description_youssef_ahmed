import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, AppendEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    pkg_name = 'robot_description_youssef_ahmed'
    pkg_share = get_package_share_directory(pkg_name)
    xacro_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')
    bridge_file = os.path.join(pkg_share, 'config', 'gz_bridge.yaml')
    
    # Process Xacro
    robot_description_config = Command(['xacro ', xacro_file])
    
    # Robot State Publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': ParameterValue(robot_description_config, value_type=str),
            'use_sim_time': True
        }]
    )
    
    # Tell Gazebo where to look for the meshes
    # We pass the parent directory of the package share path so Gazebo 
    # can successfully resolve 'robot_description_youssef_ahmed/meshes/...'
    mesh_workspace_path = os.path.dirname(pkg_share)
    
    set_gz_model_path = AppendEnvironmentVariable(
        'GZ_SIM_RESOURCE_PATH',
        mesh_workspace_path
    )
    
    # Fallback for older Gazebo versions (like Fortress)
    set_ign_model_path = AppendEnvironmentVariable(
        'IGN_GAZEBO_RESOURCE_PATH',
        mesh_workspace_path
    )
    
    # Include the default Gazebo Sim launch file
    # Include the default Gazebo Sim launch file
    ros_gz_sim_pkg = get_package_share_directory('ros_gz_sim')
    
    # Path to the Turtlebot3 House World
    house_world_path = '/root/workspaces/turtlebot_ws/install/turtlebot3_gazebo/share/turtlebot3_gazebo/worlds/turtlebot3_house.world'
    
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(ros_gz_sim_pkg, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': f'-r {house_world_path}'}.items()
    )
    
    # Spawn the robot in Gazebo
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-topic', 'robot_description',
                   '-name', 'two_wheeled_robot',
                   '-z', '0.1'],
        output='screen'
    )
    
    # Launch the ROS-Gazebo Bridge
    gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        parameters=[{'config_file': bridge_file}],
        output='screen'
    )
    
    return LaunchDescription([
        set_gz_model_path,
        set_ign_model_path,
        robot_state_publisher,
        gazebo,
        spawn_entity,
        gz_bridge
    ])
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('hiz', default_value='1.0'),
        DeclareLaunchArgument('donus', default_value='0.5'),
        Node(package='turtlesim', executable='turtlesim_node'),
        Node(package='launch_py', executable='daire_param',
             parameters=[{'linear_x': LaunchConfiguration('hiz'),
                          'angular_z': LaunchConfiguration('donus')}]),
    ])

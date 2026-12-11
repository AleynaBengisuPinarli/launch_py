from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim',
             executable='turtlesim_node',
             namespace='kt1',
             remappings=[('turtle1/cmd_vel', 'haraket')]),            
        Node(package='turtlesim',
             executable='turtlesim_node',
             namespace='kt2'),
    ])

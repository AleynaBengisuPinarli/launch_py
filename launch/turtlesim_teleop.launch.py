from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim',
             executable='turtlesim_node',
             name='aleyna'),
        Node(package='turtlesim',
             executable='turtle_teleop_key',
             name='pinarli',
             prefix='xterm -e'),
        Node(package='motion_py',
             executable='temizlik',
             name='al'),
        Node(package='yildiz_py',
             executable='yildiz',
             name='al2'),
    ])

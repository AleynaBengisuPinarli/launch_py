from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.5',
        description='kt1 kaplumbagasi icin dogrusal hiz (linear_x)'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.5',
        description='kt2 kaplumbagasi icin dogrusal hiz (linear_x)'
    )

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    sim_kt1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim_kt1',
        output='screen'
    )

    sim_kt2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim_kt2',
        output='screen'
    )

    daire_kt1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param_kt1',
        output='screen',
        parameters=[{'linear_x': hiz1, 'angular_z': 1.0}],
        remappings=[
            ('kt1/turtle1/cmd_vel', '/kt1/turtle1/cmd_vel'),
            ('kt2/turtle1/cmd_vel', '/dev/null_kt2'),
        ]
    )

    daire_kt2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param_kt2',
        output='screen',
        parameters=[{'linear_x': hiz2, 'angular_z': 1.5}],
        remappings=[
            ('kt2/turtle1/cmd_vel', '/kt2/turtle1/cmd_vel'),
            ('kt1/turtle1/cmd_vel', '/dev/null_kt1'),
        ]
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        sim_kt1,
        sim_kt2,
        daire_kt1,
        daire_kt2,
    ])

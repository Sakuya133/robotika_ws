from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    bg_r = DeclareLaunchArgument('bg_r', default_value='255')

    turtlesim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim',
        parameters=[{'background_r': LaunchConfiguration('bg_r')}],
    )

    teleop = Node(
        package='turtlesim',
        executable='turtle_teleop_key',
        name='teleop',
        prefix='xterm -e',
    )

    return LaunchDescription([bg_r, turtlesim, teleop])

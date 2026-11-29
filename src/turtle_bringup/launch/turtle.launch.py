import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    params = os.path.join(
        get_package_share_directory('turtle_bringup'), 'config', 'params.yaml')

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

    circle = Node(
        package='turtle_bringup',
        executable='circle_node',
        name='circle_node',
        parameters=[params],
    )

    return LaunchDescription([bg_r, turtlesim, teleop, circle])

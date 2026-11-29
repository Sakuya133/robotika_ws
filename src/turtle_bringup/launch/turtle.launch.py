import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    params = os.path.join(
        get_package_share_directory('turtle_bringup'), 'config', 'params.yaml')

    bg_r = DeclareLaunchArgument('bg_r', default_value='255')
    circle_arg = DeclareLaunchArgument('circle', default_value='true')

    turtlesim = Node(
        package='turtlesim',
        executable='turtlesim_node',
        name='turtlesim',
        namespace='robot1',
        parameters=[{'background_r': LaunchConfiguration('bg_r')}],
    )

    teleop = Node(
        package='turtlesim',
        executable='turtle_teleop_key',
        name='teleop',
        namespace='robot1',
        prefix='xterm -e',
    )

    circle = Node(
        package='turtle_bringup',
        executable='circle_node',
        name='circle_node',
        namespace='robot1',
        parameters=[params],
        condition=IfCondition(LaunchConfiguration('circle')),
    )

    return LaunchDescription([bg_r, circle_arg, turtlesim, teleop, circle])

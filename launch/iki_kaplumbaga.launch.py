import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    params_file = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'iki_kaplumbaga.yaml'
    )

    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.0',
        description='1. kaplumbaga dogrusal hizi'
    )
    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='2.0',
        description='2. kaplumbaga dogrusal hizi'
    )

    hiz1 = ParameterValue(LaunchConfiguration('hiz1'), value_type=float)
    hiz2 = ParameterValue(LaunchConfiguration('hiz2'), value_type=float)

    sim1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim'
    )
    hareket1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='hareket',
        parameters=[params_file, {'linear_x': hiz1}]
    )

    sim2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim'
    )
    hareket2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='hareket',
        parameters=[params_file, {'linear_x': hiz2}]
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        sim1,
        hareket1,
        sim2,
        hareket2
    ])

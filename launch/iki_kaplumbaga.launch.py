from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    config = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'params.yaml'
    )

    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim',
            output='screen'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim',
            output='screen'
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            parameters=[config],
            output='screen'
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            parameters=[config],
            output='screen'
        ),
    ])


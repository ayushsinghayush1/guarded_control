from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='guarded_control',
            executable='supervisor',
            name='supervisor_node',
            output='screen'
        ),
        Node(
            package='guarded_control',
            executable='mock_vla',
            name='vla_node',
            output='screen'
        ),
        Node(
            package='guarded_control',
            executable='rl_policy',
            name='rl_node',
            output='screen'
        )
    ])

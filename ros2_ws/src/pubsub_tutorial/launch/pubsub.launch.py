from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Return a launch description that starts publisher and subscriber."""
    return LaunchDescription([
        Node(
            package='pubsub_tutorial',
            executable='publisher_node',
            name='publisher_node',
            output='screen',
            emulate_tty=True,
        ),
        Node(
            package='pubsub_tutorial',
            executable='subscriber_node',
            name='subscriber_node',
            output='screen',
            emulate_tty=True,
        ),
    ])

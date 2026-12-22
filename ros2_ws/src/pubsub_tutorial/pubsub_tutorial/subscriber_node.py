import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class SubscriberNode(Node):
    """Listen to greeting messages and log each one."""

    def __init__(self):
        """Initialize the node and subscribe to the greetings topic."""
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(
            String,
            'greetings',
            self.listener_callback,
            10,
        )

    def listener_callback(self, msg):
        """Log the text inside each received message."""
        self.get_logger().info(f'I heard: "{msg.data}"')


def main(args=None):
    """Run the subscriber node until interrupted."""
    rclpy.init(args=args)
    node = SubscriberNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()

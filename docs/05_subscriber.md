# Lesson 5: Write the Subscriber Node

## Goal

Write a Python subscriber node (`subscriber_node.py`) that listens to `/greetings`, logs every message, and exits cleanly on `Ctrl+C`.

## Before You Start

- Complete [Lesson 4: Write the Publisher Node](04_publisher.md).

Key terms used in this lesson:

- **`create_subscription`:** A `Node` method that subscribes to a topic and links incoming messages to a callback function.
- **Callback function:** A Python function ROS 2 runs automatically whenever a new message arrives.
- **Queue size:** The maximum number of unread messages ROS 2 buffers if your callback falls behind.

---

## Steps

### 1. Create `subscriber_node.py`

Create the file below at `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/subscriber_node.py`.

```python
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
```

<details>
<summary>Line-by-line explanation of <code>subscriber_node.py</code></summary>

- `import rclpy`, `ExternalShutdownException`, `Node`, `String`: Same core imports as `publisher_node.py`.
- `class SubscriberNode(Node):`: Defines our subscriber node class.
- `super().__init__('subscriber_node')`: Registers this node's ROS 2 name as `subscriber_node`.
- `self.subscription = self.create_subscription(...)`: Subscribes to `/greetings` using `String`, `self.listener_callback`, and queue size `10`. Keeping `self.subscription` prevents garbage collection.
- `def listener_callback(self, msg):`: Receives each incoming `String` message as `msg`.
- `self.get_logger().info(f'I heard: "{msg.data}"')`: Prints the text inside `msg.data` to the terminal.
- `main(args=None)`: Initializes `rclpy`, spins the node, catches `KeyboardInterrupt` and `ExternalShutdownException`, destroys the node, and calls `rclpy.try_shutdown()`.

</details>

### 2. Register `subscriber_node` in `setup.py`

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` with the complete file below.

```python
from setuptools import find_packages, setup

package_name = 'pubsub_tutorial'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Josiah',
    maintainer_email='josiah@example.com',
    description='ROS 2 Humble Python publisher and subscriber tutorial',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'publisher_node = pubsub_tutorial.publisher_node:main',
            'subscriber_node = pubsub_tutorial.subscriber_node:main',
        ],
    },
)
```

<details>
<summary>What changed in <code>setup.py</code></summary>

- `'subscriber_node = pubsub_tutorial.subscriber_node:main'`: Adds the `subscriber_node` command for `ros2 run`.

</details>

### 3. Build and Run Both Nodes

Build, source, and start the publisher in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

Source both setup scripts and start the subscriber in **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

![Two terminals stacked vertically showing publisher_node sending "Hello ROS 2" messages on top and subscriber_node receiving them below](images/pubsub_terminals.png)

Expected output in **Terminal 1 (`publisher_node`)**:

```text
[INFO] [1797914269.045588591] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914269.528370572] [publisher_node]: Publishing: "Hello ROS 2: 1"
[INFO] [1797914270.028138902] [publisher_node]: Publishing: "Hello ROS 2: 2"
[INFO] [1797914270.528087988] [publisher_node]: Publishing: "Hello ROS 2: 3"
```

Expected output in **Terminal 2 (`subscriber_node`)**:

```text
[INFO] [1797914269.045588531] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914269.528692764] [subscriber_node]: I heard: "Hello ROS 2: 1"
[INFO] [1797914270.028554147] [subscriber_node]: I heard: "Hello ROS 2: 2"
[INFO] [1797914270.528553958] [subscriber_node]: I heard: "Hello ROS 2: 3"
```

*(If `publisher_node` started first, Terminal 2 starts at whichever counter value is published next.)*

---

## Check It Worked

1. Confirm **Terminal 2** logs `I heard: "Hello ROS 2: ..."` every 0.5 seconds.
2. Press `Ctrl+C` in **Terminal 2**, then press `Ctrl+C` in **Terminal 1**.
3. Confirm both terminals exit cleanly with no Python traceback.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `No executable found` for `subscriber_node` | `subscriber_node` is missing from `setup.py` or `colcon build` was not re-run. | Check `setup.py`, run `colcon build --packages-select pubsub_tutorial`, and source `install/setup.bash`. |
| `subscriber_node` starts and prints nothing | `publisher_node` is not running, or topic name / message type differs. | Start `publisher_node` in Terminal 1 and verify both nodes use `String` and `'greetings'`. |
| `ROS_DOMAIN_ID` mismatch between terminals | One terminal exported a different `ROS_DOMAIN_ID`. | Check `echo "$ROS_DOMAIN_ID"` in both terminals and match them. See [Lesson 9](09_domain_id.md). |

---

[Previous: Lesson 4 — Write the Publisher Node](04_publisher.md) | [Next: Lesson 6 — Run and Inspect Live Topics](06_run_and_inspect.md)

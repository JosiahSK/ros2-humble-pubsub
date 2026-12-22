# Lesson 5: Write the Subscriber Node

**Goal:** Write a Python subscriber node (`subscriber_node.py`) that listens to `/greetings`, logs every incoming message, and stops cleanly on `Ctrl+C`.

**Prerequisite:** [Lesson 4: Write the Publisher Node](04_publisher.md)

---

## Key Terms

- **`create_subscription`:** A `Node` method that subscribes to a topic and links incoming messages to a callback function.
- **Callback function:** A Python function that ROS 2 invokes automatically whenever a new message arrives on the subscribed topic.
- **Queue size:** The maximum number of incoming messages ROS 2 keeps buffered if your callback runs slower than messages arrive.

---

## Step 1: Create `subscriber_node.py`

Create the file below at the full path:
`~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/subscriber_node.py`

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

### Line-by-Line Explanation

- `import rclpy`, `ExternalShutdownException`, `Node`, `String`: Same core imports as `publisher_node.py`.
- `class SubscriberNode(Node):`: Defines our subscriber node class.
- `super().__init__('subscriber_node')`: Registers this node's ROS 2 name as `subscriber_node`.
- `self.subscription = self.create_subscription(...)`: Subscribes to the topic. Assigning it to `self.subscription` keeps the subscription object alive in Python so garbage collection does not delete it.
  - `String`: Message type. Must match the publisher's `String` type.
  - `'greetings'`: Topic name. Must match the publisher's `'greetings'` topic.
  - `self.listener_callback`: Function called every time a message arrives.
  - `10`: Queue size (keeps up to 10 unread messages).
- `def listener_callback(self, msg):`: Receives each incoming `String` message as `msg`.
- `self.get_logger().info(f'I heard: "{msg.data}"')`: Prints the text inside `msg.data` to the terminal.
- `main(args=None)`: Initializes `rclpy`, spins the node, catches `KeyboardInterrupt` and `ExternalShutdownException`, destroys the node, and calls `rclpy.try_shutdown()` so `Ctrl+C` exits with no traceback.

---

## Step 2: Register `subscriber_node` in `setup.py`

Open `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` and replace its contents with this complete file so `console_scripts` includes both `publisher_node` and `subscriber_node`:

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
    maintainer='Workshop Author',
    maintainer_email='workshop@ros2.dev',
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

**What changed:**

- `'subscriber_node = pubsub_tutorial.subscriber_node:main'`: Adds the `subscriber_node` executable command for `ros2 run`.

---

## Step 3: Build and Run Both Nodes

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`), source Humble, build `pubsub_tutorial`, source `install/setup.bash`, and start the publisher:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

In **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`), source Humble and `install/setup.bash`, then start the subscriber:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

### Expected Output

**Terminal 1 (`publisher_node`):**

```text
[INFO] [1797914269.045588591] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914269.528370572] [publisher_node]: Publishing: "Hello ROS 2: 1"
[INFO] [1797914270.028138902] [publisher_node]: Publishing: "Hello ROS 2: 2"
[INFO] [1797914270.528087988] [publisher_node]: Publishing: "Hello ROS 2: 3"
```

**Terminal 2 (`subscriber_node`):**

```text
[INFO] [1797914269.045588531] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914269.528692764] [subscriber_node]: I heard: "Hello ROS 2: 1"
[INFO] [1797914270.028554147] [subscriber_node]: I heard: "Hello ROS 2: 2"
[INFO] [1797914270.528553958] [subscriber_node]: I heard: "Hello ROS 2: 3"
```

*(If `publisher_node` was already running before you started `subscriber_node`, Terminal 2's count starts from whatever number the publisher sends next.)*

---

## Check It Worked

1. Confirm Terminal 2 prints `I heard: "Hello ROS 2: ..."` every 0.5 seconds.
2. Press `Ctrl+C` in **Terminal 2**, then press `Ctrl+C` in **Terminal 1**.
3. Confirm both terminals print `^C` and return to your shell prompt cleanly with no Python traceback.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `No executable found` when running `subscriber_node` | `subscriber_node` is missing from `setup.py` or `colcon build` was not re-run. | Verify `setup.py` matches Step 2, run `colcon build --packages-select pubsub_tutorial`, and source `install/setup.bash`. |
| `subscriber_node` starts and waits silently | `publisher_node` is not running, or the topic name / message type does not match. | Start `publisher_node` in Terminal 1 and verify both nodes use `String` and `'greetings'`. |
| `ROS_DOMAIN_ID` mismatch between terminals | One terminal exported a different `ROS_DOMAIN_ID`. | Run `echo "$ROS_DOMAIN_ID"` in both terminals and make sure they match (or unset it with `unset ROS_DOMAIN_ID`). |

---

**Next:** [Lesson 6: Run and Inspect Live Topics](06_run_and_inspect.md)

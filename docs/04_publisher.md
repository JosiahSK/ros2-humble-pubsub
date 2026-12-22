# Lesson 4: Write the Publisher Node

**Goal:** Write a Python publisher node (`publisher_node.py`) that publishes a greeting message every 0.5 seconds and stops cleanly on `Ctrl+C`.

**Prerequisite:** [Lesson 3: Create the Workspace and Package](03_workspace_and_package.md)

---

## Key Terms

- **`rclpy`:** The official ROS 2 Python client library.
- **Timer (`create_timer`):** A ROS 2 helper that runs a function repeatedly at a fixed interval in seconds.
- **Spin (`rclpy.spin`):** Keeps a node alive and waits for timers or incoming messages to trigger callbacks.
- **`ExternalShutdownException`:** An exception `rclpy` can raise when ROS 2 is shut down externally (for example, by a signal such as `SIGINT` during `Ctrl+C`).
- **Entry point (`console_scripts`):** A mapping in `setup.py` that links a command name (`publisher_node`) to a Python function (`main`) for `ros2 run`.

---

## Step 1: Create `publisher_node.py`

Create the file below using a text editor (such as `nano` or VS Code) at the full path:
`~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/publisher_node.py`

```python
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class PublisherNode(Node):
    """Publish a greeting message every 0.5 seconds."""

    def __init__(self):
        """Initialize the node, publisher, timer, and message counter."""
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(String, 'greetings', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.count = 0

    def timer_callback(self):
        """Create and publish one greeting message."""
        msg = String()
        msg.data = f'Hello ROS 2: {self.count}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.count += 1


def main(args=None):
    """Run the publisher node until interrupted."""
    rclpy.init(args=args)
    node = PublisherNode()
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

- `import rclpy`: Imports the ROS 2 Python client library.
- `from rclpy.executors import ExternalShutdownException`: Imports the exception raised if ROS 2 shuts down while spinning.
- `from rclpy.node import Node`: Imports the base `Node` class that all Python ROS 2 nodes inherit from.
- `from std_msgs.msg import String`: Imports the standard `String` message class.
- `class PublisherNode(Node):`: Defines our node class as a subclass of `Node`.
- `super().__init__('publisher_node')`: Calls the parent `Node` constructor and registers the node's ROS 2 name as `publisher_node`.
- `self.publisher_ = self.create_publisher(String, 'greetings', 10)`: Creates a publisher for `String` messages on the topic `greetings` (resolved as `/greetings`) with a queue size of `10`. The trailing underscore in `self.publisher_` avoids colliding with `Node` internals.
- `self.timer = self.create_timer(0.5, self.timer_callback)`: Calls `self.timer_callback` every `0.5` seconds (2 times per second, or 2 Hz).
- `self.count = 0`: Initializes a counter for the message number.
- `msg = String()`: Creates an empty `String` message instance.
- `msg.data = f'Hello ROS 2: {self.count}'`: Fills the message's `data` field with text.
- `self.publisher_.publish(msg)`: Sends the message onto the `/greetings` topic.
- `self.get_logger().info(...)`: Prints an `[INFO]` log line to the terminal.
- `self.count += 1`: Increments the counter for the next message.
- `rclpy.init(args=args)`: Initializes the ROS 2 Python communication system.
- `node = PublisherNode()`: Creates one instance of our node.
- `try: rclpy.spin(node)`: Keeps the program running so the timer fires every 0.5 seconds.
- `except (KeyboardInterrupt, ExternalShutdownException): pass`: Catches `Ctrl+C` (`KeyboardInterrupt`) or external ROS shutdown cleanly instead of printing a Python traceback.
- `finally: node.destroy_node()` and `rclpy.try_shutdown()`: Cleans up the node and shuts down `rclpy` safely without error even if ROS 2's signal handler already shut down the context.
- `if __name__ == '__main__': main()`: Allows running the script directly with Python if needed.

---

## Step 2: Register the Executable in `setup.py`

Open `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` and replace its contents with this complete file so `entry_points` includes `publisher_node`:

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
        ],
    },
)
```

**What changed:**

- `'publisher_node = pubsub_tutorial.publisher_node:main'`: Tells ROS 2 to create an executable named `publisher_node` that calls `main()` inside `pubsub_tutorial/publisher_node.py`.

*(Verify that `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/package.xml` still has `<depend>rclpy</depend>` and `<depend>std_msgs</depend>` from Lesson 3. Both dependencies are already declared.)*

---

## Step 3: Build, Source, and Run the Publisher

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`), source `/opt/ros/humble/setup.bash`, build the package, source the workspace overlay, and run `publisher_node`:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

### Expected Output

```text
[INFO] [1797914283.012931280] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914283.494849281] [publisher_node]: Publishing: "Hello ROS 2: 1"
[INFO] [1797914283.994567388] [publisher_node]: Publishing: "Hello ROS 2: 2"
[INFO] [1797914284.495111798] [publisher_node]: Publishing: "Hello ROS 2: 3"
^C
```

When you press `Ctrl+C`, the node stops immediately with no Python traceback and exit code `0`.

---

## Check It Worked

Leave `publisher_node` running in **Terminal 1**. Open **Terminal 2**, move to `~/ros2-humble-pubsub/ros2_ws`, source ROS 2 Humble and your workspace, and inspect `/greetings` with `ros2 topic echo`:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic echo /greetings
```

### Expected Output (Terminal 2)

```text
data: 'Hello ROS 2: 15'
---
data: 'Hello ROS 2: 16'
---
data: 'Hello ROS 2: 17'
---
```

Press `Ctrl+C` in **Terminal 2** and **Terminal 1** to stop both commands.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `No executable found` | `publisher_node` was not added to `console_scripts` in `setup.py`, or you did not re-run `colcon build`. | Check `setup.py`, run `colcon build --packages-select pubsub_tutorial`, and run `source install/setup.bash`. |
| `Package 'pubsub_tutorial' not found` | You forgot to source `install/setup.bash` in that terminal. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| Edits to `publisher_node.py` do not take effect | `colcon build` copies files into `install/`. Without rebuilding, `ros2 run` executes the old copy. | Re-run `colcon build --packages-select pubsub_tutorial` after every edit. |
| Traceback on `Ctrl+C` (`RCLError: failed to shutdown`) | Code called `rclpy.shutdown()` instead of `rclpy.try_shutdown()`, or did not catch `ExternalShutdownException`. | Match the exact `try / except / finally` block in Step 1. |

---

**Next:** [Lesson 5: Write the Subscriber Node](05_subscriber.md)

# Lesson 4: Write the Publisher Node

## Goal

Write a Python publisher node (`publisher_node.py`) that publishes a greeting message every 0.5 seconds and exits cleanly on `Ctrl+C`.

## Before You Start

- Complete [Lesson 3: Create the Workspace and Package](03_workspace_and_package.md).
- Confirm `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/package.xml` declares `<depend>rclpy</depend>` and `<depend>std_msgs</depend>`.

Key terms used in this lesson:

- **`rclpy`:** The official ROS 2 Python client library.
- **Timer (`create_timer`):** A ROS 2 helper that calls a function repeatedly at a fixed interval in seconds.
- **Spin (`rclpy.spin`):** Keeps a node running so timers and callbacks execute until shutdown.
- **`ExternalShutdownException`:** An exception `rclpy` can raise when ROS 2 is stopped externally (such as during `Ctrl+C`).
- **Entry point (`console_scripts`):** A mapping in `setup.py` that links a command name (`publisher_node`) to a Python function (`main`) for `ros2 run`.

---

## Steps

### 1. Create `publisher_node.py`

Create the file below at `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/publisher_node.py`.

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

<details>
<summary>Line-by-line explanation of <code>publisher_node.py</code></summary>

- `import rclpy`: Imports the ROS 2 Python client library.
- `from rclpy.executors import ExternalShutdownException`: Imports the exception raised if ROS 2 shuts down while spinning.
- `from rclpy.node import Node`: Imports the base `Node` class that all Python ROS 2 nodes inherit from.
- `from std_msgs.msg import String`: Imports the standard `String` message class.
- `class PublisherNode(Node):`: Defines our node class as a subclass of `Node`.
- `super().__init__('publisher_node')`: Calls the parent `Node` constructor and registers the node's ROS 2 name as `publisher_node`.
- `self.publisher_ = self.create_publisher(String, 'greetings', 10)`: Creates a publisher for `String` messages on topic `greetings` (resolved as `/greetings`) with a queue size of `10`. The trailing underscore in `self.publisher_` avoids colliding with `Node` internals.
- `self.timer = self.create_timer(0.5, self.timer_callback)`: Calls `self.timer_callback` every `0.5` seconds (2 Hz).
- `self.count = 0`: Initializes a counter for the message number.
- `msg = String()`: Creates an empty `String` message instance.
- `msg.data = f'Hello ROS 2: {self.count}'`: Fills the message's `data` field with text.
- `self.publisher_.publish(msg)`: Sends the message onto `/greetings`.
- `self.get_logger().info(...)`: Prints an `[INFO]` log line to the terminal.
- `self.count += 1`: Increments the counter for the next message.
- `rclpy.init(args=args)`: Initializes the ROS 2 Python communication system.
- `node = PublisherNode()`: Creates one instance of our node.
- `try: rclpy.spin(node)`: Keeps the program running so the timer fires every 0.5 seconds.
- `except (KeyboardInterrupt, ExternalShutdownException): pass`: Catches `Ctrl+C` (`KeyboardInterrupt`) or external ROS shutdown cleanly instead of printing a Python traceback.
- `finally: node.destroy_node()` and `rclpy.try_shutdown()`: Cleans up the node and shuts down `rclpy` safely without error even if ROS 2's signal handler already shut down the context.
- `if __name__ == '__main__': main()`: Allows running the script directly with Python if needed.

</details>

### 2. Register `publisher_node` in `setup.py`

Replace the contents of `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` with the complete file below.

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
        ],
    },
)
```

<details>
<summary>What changed in <code>setup.py</code></summary>

- `'publisher_node = pubsub_tutorial.publisher_node:main'`: Tells ROS 2 to install an executable named `publisher_node` that calls `main()` inside `pubsub_tutorial/publisher_node.py`.

</details>

### 3. Build and Source the Package

Run these commands in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
```

![Terminal 1 running colcon build --packages-select pubsub_tutorial and completing 1 package in 0.87 seconds](images/colcon_build.png)

Expected build output:

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.70s]

Summary: 1 package finished [0.87s]
```

> [!NOTE]
> `colcon build` copies your Python files into `install/`. Re-run `colcon build --packages-select pubsub_tutorial` after every code edit.

### 4. Run the Publisher Node

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
ros2 run pubsub_tutorial publisher_node
```

Expected output:

```text
[INFO] [1797914283.012931280] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914283.494849281] [publisher_node]: Publishing: "Hello ROS 2: 1"
[INFO] [1797914283.994567388] [publisher_node]: Publishing: "Hello ROS 2: 2"
[INFO] [1797914284.495111798] [publisher_node]: Publishing: "Hello ROS 2: 3"
^C
```

Leave `publisher_node` running for the verification step below, then press `Ctrl+C` to verify it exits cleanly with zero traceback.

---

## Check It Worked

Open **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`) while **Terminal 1** is running:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic echo /greetings
```

Expected output in **Terminal 2**:

```text
data: 'Hello ROS 2: 15'
---
data: 'Hello ROS 2: 16'
---
data: 'Hello ROS 2: 17'
---
```

Press `Ctrl+C` in **Terminal 2** and **Terminal 1** to stop both commands cleanly.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `No executable found` | `publisher_node` was not added to `console_scripts` in `setup.py`, or you did not rebuild. | Check `setup.py`, run `colcon build --packages-select pubsub_tutorial`, and run `source install/setup.bash`. |
| `Package 'pubsub_tutorial' not found` | `install/setup.bash` was not sourced in that terminal. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| Edits to `publisher_node.py` do not take effect | `ros2 run` executes the built copy inside `install/`. | Re-run `colcon build --packages-select pubsub_tutorial` after editing. |
| Traceback on `Ctrl+C` (`RCLError: failed to shutdown`) | Code called `rclpy.shutdown()` instead of `rclpy.try_shutdown()`, or skipped `ExternalShutdownException`. | Match the exact `try / except / finally` block in Step 1. |

---

[Previous: Lesson 3 — Create the Workspace and Package](03_workspace_and_package.md) | [Next: Lesson 5 — Write the Subscriber Node](05_subscriber.md)

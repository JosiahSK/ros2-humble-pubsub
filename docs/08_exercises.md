# Lesson 8: Hands-On Exercises and Solutions

**Goal:** Practice modifying a ROS 2 publisher and subscriber by changing the publish rate, topic name, and message type.

**Prerequisite:** [Lesson 7: Start Both Nodes with a Launch File](07_launch_file.md)

Each exercise below starts from your finished Lesson 7 files (`publisher_node.py` and `subscriber_node.py`).

---

## Exercise 1: Change the Publish Rate to 5 Hz

### Task

Modify `publisher_node.py` so it publishes **5 messages per second** (every `0.2` seconds) instead of 2 messages per second (`0.5` seconds).

### Hint

Look at the first argument passed to `self.create_timer(...)` in `publisher_node.py`.

### Solution

Replace the contents of `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/publisher_node.py` with this complete file:

```python
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class PublisherNode(Node):
    """Publish a greeting message every 0.2 seconds (5 Hz)."""

    def __init__(self):
        """Initialize the node, publisher, timer, and message counter."""
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(String, 'greetings', 10)
        self.timer = self.create_timer(0.2, self.timer_callback)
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

**Line-by-line explanation of what changed:**

- `self.timer = self.create_timer(0.2, self.timer_callback)`: Changed the timer period from `0.5` seconds (2 Hz) to `0.2` seconds (`1 / 0.2 = 5` Hz).
- Docstring updated to match the new 0.2-second period.

### Build, Run, and Verify

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic hz /greetings
```

### Expected Output (Terminal 2)

```text
average rate: 5.000
	min: 0.200s max: 0.200s std dev: 0.00007s window: 6
average rate: 4.999
	min: 0.200s max: 0.200s std dev: 0.00006s window: 11
```

### Check It Worked

Confirm `ros2 topic hz /greetings` reports an average rate close to `5.000`. Press `Ctrl+C` in **Terminal 2** and **Terminal 1**.

---

## Exercise 2: Change the Topic Name to `/status_updates`

### Task

Start from your Lesson 7 files and rename the topic from `'greetings'` to `'status_updates'` in both nodes so `/greetings` is no longer used.

### Hint

Both `create_publisher` in `publisher_node.py` and `create_subscription` in `subscriber_node.py` take the topic name as their second argument.

### Solution

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/publisher_node.py` with:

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
        self.publisher_ = self.create_publisher(String, 'status_updates', 10)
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

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/subscriber_node.py` with:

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
            'status_updates',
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

**Line-by-line explanation of what changed:**

- In `publisher_node.py`: `self.create_publisher(String, 'status_updates', 10)` publishes on `/status_updates` instead of `/greetings`.
- In `subscriber_node.py`: `self.create_subscription(String, 'status_updates', ...)` subscribes to `/status_updates` so both nodes use the exact same topic.

### Build, Run, and Verify

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic list -t
ros2 topic info /status_updates
ros2 topic echo /status_updates
```

### Expected Output (Terminal 2)

```text
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/status_updates [std_msgs/msg/String]
```

`ros2 topic info /status_updates`:

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

`ros2 topic echo /status_updates`:

```text
data: 'Hello ROS 2: 7'
---
data: 'Hello ROS 2: 8'
---
data: 'Hello ROS 2: 9'
---
```

### Check It Worked

Confirm `/status_updates` appears in `ros2 topic list -t`, `Subscription count` is `1`, and Terminal 1 logs `[subscriber_node-2] ... I heard: "Hello ROS 2: ..."`. Press `Ctrl+C` in **Terminal 2** and **Terminal 1**.

---

## Exercise 3: Change the Message Type to `std_msgs/msg/Int32`

### Task

Start from your Lesson 7 files and switch both nodes from text (`std_msgs/msg/String`) to integers (`std_msgs/msg/Int32`) on `/greetings`. Publish `self.count` (`0`, `1`, `2`, ...) directly as an integer.

### Hint

- Import `Int32` from `std_msgs.msg` instead of `String`.
- `Int32.data` must be a Python `int`, not a `str`.
- Notice `package.xml` already declares `<depend>std_msgs</depend>`, which includes `Int32`, so no `package.xml` edit is needed.

### Solution

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/publisher_node.py` with:

```python
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32


class PublisherNode(Node):
    """Publish an integer counter every 0.5 seconds."""

    def __init__(self):
        """Initialize the node, publisher, timer, and counter."""
        super().__init__('publisher_node')
        self.publisher_ = self.create_publisher(Int32, 'greetings', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.count = 0

    def timer_callback(self):
        """Create and publish one integer message."""
        msg = Int32()
        msg.data = self.count
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')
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

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/subscriber_node.py` with:

```python
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Int32


class SubscriberNode(Node):
    """Listen to integer messages and log each one."""

    def __init__(self):
        """Initialize the node and subscribe to the greetings topic."""
        super().__init__('subscriber_node')
        self.subscription = self.create_subscription(
            Int32,
            'greetings',
            self.listener_callback,
            10,
        )

    def listener_callback(self, msg):
        """Log each received integer."""
        self.get_logger().info(f'I heard: {msg.data}')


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

**Line-by-line explanation of what changed:**

- `from std_msgs.msg import Int32`: Imports the 32-bit integer message type instead of `String`.
- `self.create_publisher(Int32, 'greetings', 10)` and `self.create_subscription(Int32, 'greetings', ...)`: Configures both sides of `/greetings` to use `Int32`.
- `msg = Int32()` and `msg.data = self.count`: Assigns an integer directly to `msg.data`.
- `f'Publishing: {msg.data}'` and `f'I heard: {msg.data}'`: Logs the integer without quotation marks.

### Build, Run, and Verify

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic info /greetings
ros2 topic echo /greetings
```

### Expected Output

**Terminal 1 (`ros2 launch`):**

```text
[publisher_node-1] [INFO] [1797914338.599192983] [publisher_node]: Publishing: 0
[subscriber_node-2] [INFO] [1797914338.599195588] [subscriber_node]: I heard: 0
[publisher_node-1] [INFO] [1797914339.082021867] [publisher_node]: Publishing: 1
[subscriber_node-2] [INFO] [1797914339.082149284] [subscriber_node]: I heard: 1
...
^C[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
[INFO] [publisher_node-1]: process has finished cleanly [pid 540]
[INFO] [subscriber_node-2]: process has finished cleanly [pid 542]
```

**Terminal 2 (`ros2 topic info /greetings` and `ros2 topic echo /greetings`):**

```text
Type: std_msgs/msg/Int32
Publisher count: 1
Subscription count: 1
```

```text
data: 6
---
data: 7
---
data: 8
---
```

### Check It Worked

Confirm `ros2 topic info /greetings` reports `Type: std_msgs/msg/Int32` and `ros2 topic echo /greetings` prints plain numbers without quotes (`data: 6`). Press `Ctrl+C` in **Terminal 2** and **Terminal 1**.

---

## Common Errors Across All Exercises

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| Subscriber prints nothing in Exercise 2 or Exercise 3 | Only `publisher_node.py` was updated while `subscriber_node.py` still uses the old topic name or message type. | Update **both** `publisher_node.py` and `subscriber_node.py`, rebuild with `colcon build --packages-select pubsub_tutorial`, and re-source `install/setup.bash`. |
| `TypeError` or assertion error on `msg.data = ...` in Exercise 3 | Assigned a string to `Int32.data` instead of an `int`. | Use `msg.data = self.count` (an integer). |
| Rate or topic did not change after editing Python files | Forgot to run `colcon build` before launching. | Re-run `colcon build --packages-select pubsub_tutorial` in `~/ros2-humble-pubsub/ros2_ws`. |

---

If you want your package to match the end of Lesson 7 again, restore `publisher_node.py` from [Lesson 4](04_publisher.md) and `subscriber_node.py` from [Lesson 5](05_subscriber.md), then run `colcon build --packages-select pubsub_tutorial`.

**Next:** [Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`](09_domain_id.md) · **Reference:** [Troubleshooting Guide](troubleshooting.md)

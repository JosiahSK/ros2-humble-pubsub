# Lesson 7: Start Both Nodes with a Launch File

## Goal

Create `launch/pubsub.launch.py`, install it via `setup.py`, declare launch dependencies in `package.xml`, and run both nodes with one command.

## Before You Start

- Complete [Lesson 6: Run and Inspect Live Topics](06_run_and_inspect.md).

Key terms used in this lesson:

- **Launch file:** A Python script that starts and configures multiple ROS 2 nodes together.
- **`LaunchDescription`:** A ROS 2 launch container listing actions (such as starting nodes) to run.
- **Share directory (`share/<package>`):** Folder inside `install/` where `colcon` copies `package.xml` and launch files.
- **`exec_depend`:** Tag in `package.xml` for packages required at runtime when executing or launching nodes.
- **`output='screen'` and `emulate_tty=True`:** Launch options that print flushed, formatted node logs directly to your terminal.

```mermaid
flowchart LR
    LF["pubsub.launch.py"] -->|"starts"| PUB["/publisher_node"]
    LF -->|"starts"| SUB["/subscriber_node"]
    PUB -->|"std_msgs/msg/String on /greetings"| SUB
```

---

## Steps

### 1. Create `launch/pubsub.launch.py`

Create the `launch/` folder in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial`, nothing sourced needed):

```bash
mkdir -p ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/launch
```

Create the file below at `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/launch/pubsub.launch.py`.

```python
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
```

<details>
<summary>Line-by-line explanation of <code>pubsub.launch.py</code></summary>

- `from launch import LaunchDescription`: Imports the container holding all launch actions.
- `from launch_ros.actions import Node`: Imports the launch action that starts a ROS 2 node process.
- `def generate_launch_description():`: Required function name `ros2 launch` looks for inside `.launch.py` files.
- `Node(...)` for `publisher_node` and `subscriber_node`:
  - `package='pubsub_tutorial'`: Package containing the executable.
  - `executable=...`: Entry point registered in `setup.py`.
  - `name=...`: ROS 2 node name visible in `ros2 node list`.
  - `output='screen'`: Sends node log lines to your terminal screen.
  - `emulate_tty=True`: Emulates a terminal so output flushes immediately with formatting.

</details>

### 2. Install the Launch File in `setup.py`

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` with the complete file below.

```python
from glob import glob
import os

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
        (os.path.join('share', package_name, 'launch'),
            glob(os.path.join('launch', '*.launch.py'))),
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
<summary>Line-by-line explanation of changes to <code>setup.py</code></summary>

- `from glob import glob` and `import os`: Imports helpers for file pattern matching and cross-platform path construction.
- `(os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*.launch.py')))`: Copies every `*.launch.py` file from `launch/` into `install/pubsub_tutorial/share/pubsub_tutorial/launch/` during `colcon build`.

</details>

### 3. Declare Launch Dependencies in `package.xml`

Replace `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/package.xml` with the complete file below.

```xml
<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>pubsub_tutorial</name>
  <version>0.0.0</version>
  <description>ROS 2 Humble Python publisher and subscriber tutorial</description>
  <maintainer email="josiah@example.com">Josiah</maintainer>
  <license>MIT</license>

  <depend>rclpy</depend>
  <depend>std_msgs</depend>

  <exec_depend>launch</exec_depend>
  <exec_depend>launch_ros</exec_depend>
  <exec_depend>ros2launch</exec_depend>

  <test_depend>ament_copyright</test_depend>
  <test_depend>ament_flake8</test_depend>
  <test_depend>ament_pep257</test_depend>
  <test_depend>python3-pytest</test_depend>

  <export>
    <build_type>ament_python</build_type>
  </export>
</package>
```

<details>
<summary>Line-by-line explanation of changes to <code>package.xml</code></summary>

- `<exec_depend>launch</exec_depend>`: Required because `pubsub.launch.py` imports `LaunchDescription`.
- `<exec_depend>launch_ros</exec_depend>`: Required because `pubsub.launch.py` imports `Node`.
- `<exec_depend>ros2launch</exec_depend>`: Required to execute the `ros2 launch` CLI command.

</details>

### 4. Build and Run the Launch File

Run these commands in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

![Terminal 1 running ros2 launch pubsub_tutorial pubsub.launch.py showing both nodes exchanging messages and exiting cleanly on Ctrl+C](images/launch_output.png)

Expected output:

```text
[INFO] [launch]: All log files can be found below /root/.ros/log/2026-12-22-04-38-07-956338-1e66e5632edb-406
[INFO] [launch]: Default logging verbosity is set to INFO
[INFO] [publisher_node-1]: process started with pid [422]
[INFO] [subscriber_node-2]: process started with pid [424]
[subscriber_node-2] [INFO] [1797914288.673691419] [subscriber_node]: I heard: "Hello ROS 2: 0"
[publisher_node-1] [INFO] [1797914288.673692491] [publisher_node]: Publishing: "Hello ROS 2: 0"
[publisher_node-1] [INFO] [1797914289.156578782] [publisher_node]: Publishing: "Hello ROS 2: 1"
[subscriber_node-2] [INFO] [1797914289.157114161] [subscriber_node]: I heard: "Hello ROS 2: 1"
[publisher_node-1] [INFO] [1797914289.656729705] [publisher_node]: Publishing: "Hello ROS 2: 2"
[subscriber_node-2] [INFO] [1797914289.656968009] [subscriber_node]: I heard: "Hello ROS 2: 2"
^C[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
[INFO] [subscriber_node-2]: process has finished cleanly [pid 424]
[INFO] [publisher_node-1]: process has finished cleanly [pid 422]
```

*(Log path and PIDs will vary on your machine.)*

---

## Check It Worked

Leave `ros2 launch pubsub_tutorial pubsub.launch.py` running in **Terminal 1**. Open **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 node list
ros2 topic info /greetings
```

Expected output:

```text
/publisher_node
/subscriber_node
```

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Press `Ctrl+C` in **Terminal 1** and confirm both nodes print `process has finished cleanly`.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `file 'pubsub.launch.py' was not found in the share directory` | `setup.py` does not install `launch/*.launch.py` in `data_files`, or you did not rebuild. | Check `data_files` in `setup.py`, run `colcon build --packages-select pubsub_tutorial`, and source `install/setup.bash`. |
| `Package 'pubsub_tutorial' not found` | `install/setup.bash` was not sourced in that terminal. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| `NameError: name 'glob' is not defined` during `colcon build` | Missing `from glob import glob` in `setup.py`. | Use the complete `setup.py` from Step 2. |
| Launch starts nodes, but no output prints to the terminal | `output='screen'` is missing from `Node(...)`. | Add `output='screen'` and `emulate_tty=True` to both `Node(...)` blocks, then rebuild. |

---

[Previous: Lesson 6 — Run and Inspect Live Topics](06_run_and_inspect.md) | [Next: Lesson 8 — Hands-On Exercises and Solutions](08_exercises.md)

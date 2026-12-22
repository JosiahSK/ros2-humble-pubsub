# Lesson 7: Start Both Nodes with a Launch File

**Goal:** Create `launch/pubsub.launch.py`, install it with `setup.py`, declare launch dependencies in `package.xml`, and start both nodes with one command.

**Prerequisite:** [Lesson 6: Run and Inspect Live Topics](06_run_and_inspect.md)

---

## Key Terms

- **Launch file:** A Python script that starts and configures one or more ROS 2 nodes together.
- **`LaunchDescription`:** A ROS 2 launch container object that lists the actions (such as starting nodes) to run.
- **Share directory (`share/<package>`):** The folder inside `install/` where `colcon` copies non-code files like `package.xml` and launch files so `ros2 launch` can find them.
- **`exec_depend`:** A tag in `package.xml` for packages required at runtime (when running or launching nodes), not when building Python code.
- **`output='screen'` and `emulate_tty=True`:** Launch options that print node log messages directly to your terminal with normal terminal formatting.

---

## Step 1: Create `launch/pubsub.launch.py`

First create the `launch/` folder inside `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial`:

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial`, no sourcing needed):

```bash
mkdir -p ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/launch
```

Now create the launch file at the full path:
`~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/launch/pubsub.launch.py`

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

### Line-by-Line Explanation

- `from launch import LaunchDescription`: Imports the container class that holds all launch actions.
- `from launch_ros.actions import Node`: Imports the ROS 2 launch action used to start a node process.
- `def generate_launch_description():`: Required entry-point function name that `ros2 launch` looks for inside every `.launch.py` file.
- `return LaunchDescription([...])`: Returns the list of nodes to start together.
- `Node(...)` for `publisher_node`:
  - `package='pubsub_tutorial'`: Name of the ROS 2 package containing the executable.
  - `executable='publisher_node'`: Console script name registered in `setup.py`.
  - `name='publisher_node'`: ROS 2 node name shown in `ros2 node list`.
  - `output='screen'`: Sends the node's log messages to the terminal screen instead of only writing to a log file.
  - `emulate_tty=True`: Emulates a terminal (TTY) so log output flushes immediately and shows color formatting.
- Second `Node(...)`: Starts `subscriber_node` with the same `output='screen'` and `emulate_tty=True` settings.

---

## Step 2: Install the Launch File in `setup.py`

Open `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` and replace its contents with this complete file:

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

### Line-by-Line Explanation of Changes

- `from glob import glob` and `import os`: Imports Python helpers for matching file patterns (`*.launch.py`) and building cross-platform file paths.
- `(os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*.launch.py')))`: Copies every `*.launch.py` file from `launch/` into `install/pubsub_tutorial/share/pubsub_tutorial/launch/` during `colcon build`.

---

## Step 3: Declare Launch Dependencies in `package.xml`

Open `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/package.xml` and replace its contents with this complete file so `launch`, `launch_ros`, and `ros2launch` are declared as runtime dependencies:

```xml
<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>pubsub_tutorial</name>
  <version>0.0.0</version>
  <description>ROS 2 Humble Python publisher and subscriber tutorial</description>
  <maintainer email="workshop@ros2.dev">Workshop Author</maintainer>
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

### Line-by-Line Explanation of Changes

- `<exec_depend>launch</exec_depend>`: Required because `pubsub.launch.py` imports `LaunchDescription` from `launch`.
- `<exec_depend>launch_ros</exec_depend>`: Required because `pubsub.launch.py` imports `Node` from `launch_ros.actions`.
- `<exec_depend>ros2launch</exec_depend>`: Required to run the `ros2 launch` command-line tool.

---

## Step 4: Build and Run the Launch File

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`), source ROS 2 Humble, rebuild `pubsub_tutorial`, source `install/setup.bash`, and launch both nodes with one command:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

### Expected Output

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

*(Log folder path and process IDs will differ on your computer.)*

---

## Check It Worked

Leave `ros2 launch pubsub_tutorial pubsub.launch.py` running in **Terminal 1**. Open **Terminal 2** in `~/ros2-humble-pubsub/ros2_ws`, source Humble and `install/setup.bash`, and inspect the active graph:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 node list
ros2 topic info /greetings
```

You should see:

```text
/publisher_node
/subscriber_node
```

and:

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Then press `Ctrl+C` in **Terminal 1**. Confirm both child processes report `process has finished cleanly` with no Python traceback.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `file 'pubsub.launch.py' was not found in the share directory of package 'pubsub_tutorial'` | `setup.py` does not install `launch/*.launch.py` into `data_files`, or you forgot to run `colcon build`. | Verify `data_files` in `setup.py` matches Step 2, rebuild with `colcon build --packages-select pubsub_tutorial`, and run `source install/setup.bash`. |
| `Package 'pubsub_tutorial' not found` | You did not source `install/setup.bash` in that terminal. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| `NameError: name 'glob' is not defined` during `colcon build` | Missing `from glob import glob` (or `import os`) at the top of `setup.py`. | Copy the complete `setup.py` from Step 2. |
| Launch starts nodes, but no node output appears in the terminal | `output='screen'` is missing from `Node(...)`. | Add `output='screen'` and `emulate_tty=True` to both `Node(...)` blocks in `pubsub.launch.py`, then rebuild. |

---

**Next:** [Lesson 8: Hands-On Exercises and Solutions](08_exercises.md)

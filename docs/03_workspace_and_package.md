# Lesson 3: Create the Workspace and Package

**Goal:** Create a ROS 2 workspace (`ros2_ws`), generate a Python package named `pubsub_tutorial`, inspect its files, and build it with `colcon`.

**Prerequisite:** [Lesson 2: Core Publish-Subscribe Concepts](02_concepts.md)

---

## Key Terms

- **Workspace:** A folder (commonly `ros2_ws`) where you write, build, and install your own ROS 2 packages.
- **Source directory (`src/`):** The folder inside your workspace that holds your package source code.
- **`colcon`:** The command-line tool that builds ROS 2 packages inside a workspace.
- **`ament_python`:** The ROS 2 package build type for pure Python packages.
- **Overlay:** Your local workspace's `install/setup.bash` script. You source it on top of the ROS 2 underlay (`/opt/ros/humble/setup.bash`) so `ros2` finds your custom packages.

---

## Step 1: Create the Workspace Folder

Open **Terminal 1** in your home directory (`~`). Create an empty project folder named `ros2-humble-pubsub` with `ros2_ws/src` inside it, then move into `src`:

```bash
mkdir -p ~/ros2-humble-pubsub/ros2_ws/src
cd ~/ros2-humble-pubsub/ros2_ws/src
```

---

## Step 2: Generate the `pubsub_tutorial` Package

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws/src`), source ROS 2 Humble and run `ros2 pkg create`:

```bash
source /opt/ros/humble/setup.bash
ros2 pkg create pubsub_tutorial \
  --build-type ament_python \
  --license MIT \
  --description "ROS 2 Humble Python publisher and subscriber tutorial" \
  --maintainer-name "Josiah" \
  --maintainer-email "josiah@example.com" \
  --dependencies rclpy std_msgs
```

> Put `pubsub_tutorial` before `--dependencies`. The `--dependencies` option accepts multiple names, so placing the package name after it causes an argument error.

### Expected Output

```text
going to create a new package
package name: pubsub_tutorial
destination directory: /home/user/ros2-humble-pubsub/ros2_ws/src
package format: 3
version: 0.0.0
description: ROS 2 Humble Python publisher and subscriber tutorial
maintainer: ['Josiah <josiah@example.com>']
licenses: ['MIT']
build type: ament_python
dependencies: ['rclpy', 'std_msgs']
creating folder ./pubsub_tutorial
creating ./pubsub_tutorial/package.xml
creating source folder
creating folder ./pubsub_tutorial/pubsub_tutorial
creating ./pubsub_tutorial/setup.py
creating ./pubsub_tutorial/setup.cfg
creating folder ./pubsub_tutorial/resource
creating ./pubsub_tutorial/resource/pubsub_tutorial
creating ./pubsub_tutorial/pubsub_tutorial/__init__.py
creating folder ./pubsub_tutorial/test
creating ./pubsub_tutorial/test/test_copyright.py
creating ./pubsub_tutorial/test/test_flake8.py
creating ./pubsub_tutorial/test/test_pep257.py
```

*(Your home path will show your own Linux username instead of `user`.)*

---

## Step 3: Inspect the Generated Package Files

`ros2 pkg create` created every file below automatically. Do not delete them.

### 1. `ros2_ws/src/pubsub_tutorial/package.xml`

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

  <test_depend>ament_copyright</test_depend>
  <test_depend>ament_flake8</test_depend>
  <test_depend>ament_pep257</test_depend>
  <test_depend>python3-pytest</test_depend>

  <export>
    <build_type>ament_python</build_type>
  </export>
</package>
```

**Line-by-line explanation:**

- Lines 1–3: Standard XML header and ROS 2 package format version (`3`).
- Lines 4–8: Package metadata (`name`, `version`, `description`, `maintainer`, and `license`).
- `<depend>rclpy</depend>`: Declares the ROS 2 Python client library (`rclpy`) used to write Python nodes.
- `<depend>std_msgs</depend>`: Declares the standard message package (`String`, `Int32`, and others).
- `<test_depend>...</test_depend>`: Lists tools used when running automated code-style tests (`colcon test`).
- `<export><build_type>ament_python</build_type></export>`: Tells `colcon` to build this package with Python `setuptools` instead of CMake.

### 2. `ros2_ws/src/pubsub_tutorial/setup.py`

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
        ],
    },
)
```

**Line-by-line explanation:**

- `from setuptools import find_packages, setup`: Imports Python packaging functions.
- `package_name = 'pubsub_tutorial'`: Stores the package name once so it can be reused below.
- `packages=find_packages(exclude=['test'])`: Finds Python module folders (such as `pubsub_tutorial/`) while ignoring `test/`.
- `data_files=[...]`: Copies non-Python files (`resource/pubsub_tutorial` and `package.xml`) into the `install/` directory so ROS 2 can discover the package.
- `install_requires=['setuptools']` and `zip_safe=True`: Standard Python packaging options required by `setuptools`.
- `maintainer`, `maintainer_email`, `description`, `license`: Should match the values in `package.xml`.
- `extras_require={'test': ['pytest']}`: Declares `pytest` as an optional test dependency.
- `entry_points={'console_scripts': []}`: Registers executable commands for `ros2 run`. We will populate this in Lessons 4 and 5.

### 3. `ros2_ws/src/pubsub_tutorial/setup.cfg`

```ini
[develop]
script_dir=$base/lib/pubsub_tutorial
[install]
install_scripts=$base/lib/pubsub_tutorial
```

**Line-by-line explanation:**

- `[develop]` and `script_dir`: Tells `setuptools` where to put scripts during editable/development installs.
- `[install]` and `install_scripts`: Tells `setuptools` to install node executables inside `lib/pubsub_tutorial` so `ros2 run` can find them.

### 4. `ros2_ws/src/pubsub_tutorial/resource/pubsub_tutorial`

This file is completely empty (0 bytes). ROS 2's package index (`ament_index`) checks for this marker file in `share/ament_index/resource_index/packages/` to confirm `pubsub_tutorial` exists.

### 5. `ros2_ws/src/pubsub_tutorial/pubsub_tutorial/__init__.py`

This file is completely empty (0 bytes). It tells Python that the inner `pubsub_tutorial/` folder is an importable Python package.

### 6. `ros2_ws/src/pubsub_tutorial/test/`

`ros2 pkg create` also generates `test/test_copyright.py`, `test/test_flake8.py`, and `test/test_pep257.py` (plus `LICENSE`). Keep these `test/` files: they run `pytest` checks for license headers (`ament_copyright`, skipped by default), Python formatting (`ament_flake8`), and docstrings (`ament_pep257`) when you run `colcon test`.

---

## Step 4: Build the Workspace

Always run `colcon build` from the workspace root (`ros2_ws`), **not** inside `src/`.

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
```

### Expected Output

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.71s]

Summary: 1 package finished [0.90s]
```

After building, `ros2_ws/` contains three new generated folders: `build/`, `install/`, and `log/`.

---

## Check It Worked

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`), source the underlay and your new workspace overlay, then verify ROS 2 detects `pubsub_tutorial` and the built-in linter tests pass:

```bash
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 pkg list | grep pubsub_tutorial
colcon test && colcon test-result --verbose
```

### Expected Output

```text
pubsub_tutorial
```

And from `colcon test && colcon test-result --verbose`:

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.63s]
--- stderr: pubsub_tutorial

=============================== warnings summary ===============================
test/test_flake8.py::test_flake8
test/test_flake8.py::test_flake8
  Warning: SelectableGroups dict interface is deprecated. Use select.

-- Docs: https://docs.pytest.org/en/stable/warnings.html
---

Summary: 1 package finished [0.85s]
  1 package had stderr output: pubsub_tutorial
Summary: 3 tests, 0 errors, 0 failures, 1 skipped
```

The `stderr` warning (`SelectableGroups dict interface is deprecated`) comes from Humble's `flake8` plugin loader rather than your package, and the 1 skipped test is the default `test_copyright` stub from `ros2 pkg create`.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `ros2 pkg create: error: the following arguments are required: package_name` | `pubsub_tutorial` was placed right after `--dependencies`, so `--dependencies` consumed it. | Put `pubsub_tutorial` before `--dependencies` as shown in Step 2. |
| `ros2 pkg list \| grep pubsub_tutorial` prints nothing | You did not source `install/setup.bash` after `colcon build`. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| `build/`, `install/`, and `log/` folders appeared inside `src/` | You ran `colcon build` from `ros2_ws/src` instead of `ros2_ws`. | Delete the `build/`, `install/`, and `log/` folders inside `src/`, `cd ~/ros2-humble-pubsub/ros2_ws`, and run `colcon build` again. |
| `colcon: command not found` | `python3-colcon-common-extensions` is not installed. | Run `sudo apt update && sudo apt install -y python3-colcon-common-extensions`. |

---

**Next:** [Lesson 4: Write the Publisher Node](04_publisher.md)

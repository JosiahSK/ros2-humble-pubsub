# Lesson 3: Create the Workspace and Package

## Goal

Create a ROS 2 workspace (`ros2_ws`), generate the `pubsub_tutorial` Python package, inspect its files, and build it with `colcon`.

## Before You Start

- Complete [Lesson 2: Core Publish-Subscribe Concepts](02_concepts.md).

Key terms used in this lesson:

- **Workspace:** A folder (`ros2_ws`) where you store, build, and install your own ROS 2 packages.
- **Source directory (`src/`):** The folder inside `ros2_ws` that holds package source files.
- **`colcon`:** The command-line build tool used to compile and install ROS 2 packages.
- **`ament_python`:** The ROS 2 package build type for pure Python packages.
- **Overlay:** Your workspace's `install/setup.bash` script, sourced on top of `/opt/ros/humble/setup.bash`.

```mermaid
flowchart TD
    WS["ros2_ws/"] --> SRC["src/ (your code)"]
    WS --> BUILD["build/ (generated)"]
    WS --> INSTALL["install/ (runnable overlay)"]
    WS --> LOG["log/ (build and test logs)"]
    SRC --> PKG["pubsub_tutorial/"]
    PKG --> PXML["package.xml"]
    PKG --> SPY["setup.py and setup.cfg"]
    PKG --> RES["resource/pubsub_tutorial"]
    PKG --> MOD["pubsub_tutorial/__init__.py"]
    PKG --> TDIR["test/"]
```

---

## Steps

### 1. Create the Workspace Folder

Run these commands in **Terminal 1** (folder: `~`):

```bash
mkdir -p ~/ros2-humble-pubsub/ros2_ws/src
cd ~/ros2-humble-pubsub/ros2_ws/src
```

### 2. Generate the `pubsub_tutorial` Package

Source ROS 2 Humble and run `ros2 pkg create` in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws/src`):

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

> [!NOTE]
> Place `pubsub_tutorial` before `--dependencies`. Because `--dependencies` accepts multiple package names, putting `pubsub_tutorial` after it causes an argument error.

Expected output:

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

### 3. Inspect the Generated Files

`ros2 pkg create` generates the package files below automatically. Keep all of them, including `test/` (which runs `pytest` copyright, `flake8` style, and `pep257` docstring checks during `colcon test`).

![Terminal 1 running tree -L 4 ros2_ws/src showing the pubsub_tutorial package layout](images/workspace_tree.png)

#### `ros2_ws/src/pubsub_tutorial/package.xml`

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

<details>
<summary>Line-by-line explanation of <code>package.xml</code></summary>

- Lines 1–3: XML header and ROS 2 package format `3` schema declaration.
- Lines 4–8: Package name, version, description, maintainer, and MIT license.
- `<depend>rclpy</depend>`: Declares the ROS 2 Python client library.
- `<depend>std_msgs</depend>`: Declares standard message types (`String`, `Int32`).
- `<test_depend>...</test_depend>`: Lists tools used by `colcon test`.
- `<export><build_type>ament_python</build_type></export>`: Tells `colcon` to build this package with Python `setuptools`.

</details>

#### `ros2_ws/src/pubsub_tutorial/setup.py`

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

<details>
<summary>Line-by-line explanation of <code>setup.py</code></summary>

- `from setuptools import find_packages, setup`: Imports Python packaging functions.
- `package_name = 'pubsub_tutorial'`: Stores the package name for reuse.
- `packages=find_packages(exclude=['test'])`: Packages Python modules while excluding `test/`.
- `data_files=[...]`: Installs `resource/pubsub_tutorial` and `package.xml` into `install/` so ROS 2 discovers the package.
- `extras_require={'test': ['pytest']}`: Declares optional test dependency `pytest`.
- `entry_points={'console_scripts': []}`: Registers node commands for `ros2 run` (populated in Lessons 4 and 5).

</details>

#### `ros2_ws/src/pubsub_tutorial/setup.cfg`

```ini
[develop]
script_dir=$base/lib/pubsub_tutorial
[install]
install_scripts=$base/lib/pubsub_tutorial
```

<details>
<summary>Line-by-line explanation of <code>setup.cfg</code> and empty marker files</summary>

- `[develop]` and `script_dir`: Places scripts in `lib/pubsub_tutorial` during editable builds.
- `[install]` and `install_scripts`: Installs node executables into `lib/pubsub_tutorial` for `ros2 run`.
- `resource/pubsub_tutorial`: Empty 0-byte marker file used by ROS 2's `ament_index`.
- `pubsub_tutorial/__init__.py`: Empty 0-byte file marking `pubsub_tutorial/` as an importable Python package.

</details>

### 4. Build the Workspace

Always run `colcon build` from `ros2_ws`, **not** inside `src/`. Run in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
```

Expected build output:

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.71s]

Summary: 1 package finished [0.90s]
```

After building, `ros2_ws/` contains `build/`, `install/`, and `log/`.

---

## Check It Worked

In **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`), source both setup scripts, confirm ROS 2 detects `pubsub_tutorial`, and run the built-in tests:

```bash
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 pkg list | grep pubsub_tutorial
colcon test && colcon test-result --verbose
```

Expected output:

```text
pubsub_tutorial
```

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
| `ros2 pkg create: error: the following arguments are required: package_name` | `pubsub_tutorial` was placed after `--dependencies`. | Put `pubsub_tutorial` before `--dependencies` as in Step 2. |
| `ros2 pkg list \| grep pubsub_tutorial` prints nothing | `install/setup.bash` was not sourced after `colcon build`. | Run `source ~/ros2-humble-pubsub/ros2_ws/install/setup.bash`. |
| `build/`, `install/`, and `log/` appeared inside `src/` | `colcon build` ran inside `ros2_ws/src`. | Move or remove `build/`, `install/`, and `log/` from `src/`, move to `ros2_ws`, and rebuild. |
| `error: can't copy 'resource/pubsub_tutorial'` | `package.xml` and `setup.py` are directly inside `src/`. | Run the `ls` check below and move stray files to a backup folder. |
| `colcon: command not found` | `python3-colcon-common-extensions` is missing. | Run `sudo apt update && sudo apt install -y python3-colcon-common-extensions`. |

### Fixing `error: can't copy 'resource/pubsub_tutorial'`

If `package.xml`, `setup.py`, and `setup.cfg` sit directly inside `ros2_ws/src/` (and `src/pubsub_tutorial/` is empty or missing package files), `colcon build` fails with:

```text
--- stderr: pubsub_tutorial
error: can't copy 'resource/pubsub_tutorial': doesn't exist or not a regular file
---
Failed   <<< pubsub_tutorial [0.66s, exited with code 1]
```

Check `src/` and `src/pubsub_tutorial/` in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
ls -la src
ls -la src/pubsub_tutorial
```

Move all of `src/` to a timestamped backup outside `ros2_ws` (delete no source files), remove `build`, `install`, and `log`, recreate `src`, and re-run `ros2 pkg create`:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
mv src "../src_backup_$(date +%Y%m%d_%H%M%S)"
rm -rf build install log
mkdir -p src
cd src
source /opt/ros/humble/setup.bash
ros2 pkg create pubsub_tutorial \
  --build-type ament_python \
  --license MIT \
  --description "ROS 2 Humble Python publisher and subscriber tutorial" \
  --maintainer-name "Josiah" \
  --maintainer-email "josiah@example.com" \
  --dependencies rclpy std_msgs
```

If you had already written node or launch files inside the old `src/`, inspect your backup (`ls -R ~/ros2-humble-pubsub/src_backup_*`) and copy back only your own `.py` or `.launch.py` files (skip any you have not created yet):

```bash
cp ~/ros2-humble-pubsub/src_backup_<TIMESTAMP>/pubsub_tutorial/publisher_node.py ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/
cp ~/ros2-humble-pubsub/src_backup_<TIMESTAMP>/pubsub_tutorial/subscriber_node.py ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/
```

*(If your backed-up files were inside `src_backup_<TIMESTAMP>/pubsub_tutorial/pubsub_tutorial/`, copy from that inner folder instead. Re-apply any `setup.py` or `package.xml` edits from Lessons 4, 5, or 7.)*

Rebuild from `ros2_ws` in **Terminal 1**:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

The correct tree looks like this:

```text
ros2_ws/
└── src/
    └── pubsub_tutorial/
        ├── LICENSE
        ├── package.xml
        ├── pubsub_tutorial/
        │   └── __init__.py
        ├── resource/
        │   └── pubsub_tutorial
        ├── setup.cfg
        ├── setup.py
        └── test/
```

---

[Previous: Lesson 2 — Core Publish-Subscribe Concepts](02_concepts.md) | [Next: Lesson 4 — Write the Publisher Node](04_publisher.md)

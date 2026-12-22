# Troubleshooting Guide

## Goal

Diagnose and fix common setup, build, launch, and runtime errors when running Python publishers and subscribers in ROS 2 Humble.

## Before You Start

- Complete [Lesson 1: Install and Verify ROS 2 Humble](01_setup.md).
- This reference guide creates or edits no files.

---

## Steps

### 1. `ros2: command not found`

**Cause:** `/opt/ros/humble/setup.bash` was not sourced in this terminal.

**Fix:** Run in **Terminal 1** (any folder):

```bash
source /opt/ros/humble/setup.bash
```

To source automatically in new terminals, append it once to `~/.bashrc`:

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### 2. `Package 'pubsub_tutorial' not found`

**What it looks like:** `Package 'pubsub_tutorial' not found` or `package 'pubsub_tutorial' not found, searching: ['/opt/ros/humble']`.

**Cause:** You sourced the underlay without sourcing your workspace overlay `install/setup.bash`.

**Fix:** Run in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

*(If `install/setup.bash` does not exist yet, run `colcon build` first.)*

### 3. `No executable found`

**Cause:** `publisher_node` or `subscriber_node` is missing from `setup.py`, `colcon build` was not re-run, or `install/setup.bash` was not sourced.

**Fix:** Confirm both entries are in `console_scripts` inside `setup.py` ([Lesson 5](05_subscriber.md)), then run in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
```

### 4. `file 'pubsub.launch.py' was not found in the share directory`

**Cause:** `setup.py` does not install `launch/*.launch.py` in `data_files`, or `colcon build` was not run after adding the launch file.

**Fix:** Confirm `data_files` matches [Lesson 7](07_launch_file.md), then rebuild and source in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
```

### 5. `build/`, `install/`, and `log/` Created Inside `src/`

**Cause:** `colcon build` ran inside `~/ros2-humble-pubsub/ros2_ws/src` instead of `~/ros2-humble-pubsub/ros2_ws`.

**Fix:** Remove the misplaced folders and rebuild from `ros2_ws` in **Terminal 1**:

```bash
cd ~/ros2-humble-pubsub/ros2_ws/src
rm -rf build install log
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

### 6. `error: can't copy 'resource/pubsub_tutorial'`

**What it looks like:**

```text
--- stderr: pubsub_tutorial
error: can't copy 'resource/pubsub_tutorial': doesn't exist or not a regular file
---
Failed   <<< pubsub_tutorial [0.66s, exited with code 1]
```

**Cause:** `package.xml`, `setup.py`, and `setup.cfg` were placed directly inside `ros2_ws/src/` while `src/pubsub_tutorial/` is empty or missing package files.

**Check with `ls`:** Run in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
ls -la src
ls -la src/pubsub_tutorial
```

The correct tree has `package.xml`, `setup.py`, `setup.cfg`, and `resource/pubsub_tutorial` inside `src/pubsub_tutorial/`, never directly in `src/`:

```text
ros2_ws/
└── src/
    └── pubsub_tutorial/
        ├── LICENSE
        ├── launch/
        ├── package.xml
        ├── pubsub_tutorial/
        ├── resource/
        │   └── pubsub_tutorial
        ├── setup.cfg
        ├── setup.py
        └── test/
```

**Fix:** Move all of `src/` to a timestamped backup outside `ros2_ws` (delete no source files), remove `build`, `install`, and `log`, recreate `src`, and re-run `ros2 pkg create`:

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

If you already wrote node or launch files in the old `src/`, check your backup (`ls -R ~/ros2-humble-pubsub/src_backup_*`) and copy back your files (skip any you have not written yet):

```bash
cp ~/ros2-humble-pubsub/src_backup_<TIMESTAMP>/pubsub_tutorial/publisher_node.py ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/
cp ~/ros2-humble-pubsub/src_backup_<TIMESTAMP>/pubsub_tutorial/subscriber_node.py ~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/pubsub_tutorial/
```

*(If your files were inside `src_backup_<TIMESTAMP>/pubsub_tutorial/pubsub_tutorial/`, copy from that inner folder instead, and re-apply `setup.py` or `package.xml` edits from Lessons 4, 5, or 7.)*

Rebuild from `ros2_ws` in **Terminal 1**:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

### 7. Subscriber Runs but Prints Nothing

**Cause:** Publisher is not running, topic names or message types differ, or `ROS_DOMAIN_ID` does not match across terminals.

**Fix:** Inspect in **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
ros2 node list
ros2 topic list -t
ros2 topic info /greetings --verbose
```

Match `ROS_DOMAIN_ID`, topic name, and message type across all terminals, then restart your nodes (each `ROS_DOMAIN_ID` uses its own CLI daemon on port `11511 + ROS_DOMAIN_ID`; run `ros2 daemon stop` only to stop or refresh the daemon for the current domain). See [Lesson 9](09_domain_id.md).

### 8. `Ctrl+C` Prints a Python Traceback (`RCLError` or `KeyboardInterrupt`)

**Cause:** Calling `rclpy.shutdown()` unconditionally after `rclpy.spin()`, or not catching `KeyboardInterrupt` and `ExternalShutdownException`.

**Fix:** Use this exact shutdown pattern in `main()` ([Lesson 4](04_publisher.md) and [Lesson 5](05_subscriber.md)):

```python
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
```

### 9. Intermittent `ros2 launch` Warning or Timeout on `Ctrl+C`

**What it looks like:** Occasionally in Humble, pressing `Ctrl+C` on `ros2 launch` prints a `RuntimeWarning` from `launch_service.py` even though both nodes still finish cleanly (or ignores the first `Ctrl+C` if pressed right during startup):

```text
^CTask was destroyed but it is pending!
task: <Task pending name='Task-13' coro=<LaunchService._process_one_event() running at /opt/ros/humble/lib/python3.10/site-packages/launch/launch_service.py:228>>
/opt/ros/humble/lib/python3.10/site-packages/launch/launch_service.py:339: RuntimeWarning: coroutine 'LaunchService._process_one_event' was never awaited
  continue
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)
[INFO] [publisher_node-1]: process has finished cleanly [pid 489]
[INFO] [subscriber_node-2]: process has finished cleanly [pid 491]
```

**Cause:** Upstream signal/asyncio timing race inside ROS 2 Humble's `launch_service.py`, not in `publisher_node.py` or `subscriber_node.py`.

**Fix & How to Check No Node Is Still Running:** Press `Ctrl+C` a second time if `ros2 launch` stalls, then verify in **Terminal 2** (any folder, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 daemon stop
ros2 node list
ps -eo pid,args | grep -E "[p]ublisher_node|[s]ubscriber_node" || echo "(no matching processes)"
```

Expected output when nothing is running (`ros2 node list` prints nothing):

```text
The daemon has been stopped
(no matching processes)
```

*(If `ps` still lists a leftover PID, stop it with `kill -INT <PID>` and re-run the `ps` check.)*

### 10. `rqt_graph` Fails to Open or Shows Nothing

**What it looks like (headless shell):**

```text
could not connect to display
This application failed to start because no Qt platform plugin could be initialized.
```

**Cause:** `rqt_graph` requires an X11/Wayland graphical display (`DISPLAY`).

**Fix:** Run `rqt_graph` on an Ubuntu desktop session, or use `ros2 node list` and `ros2 topic info /greetings --verbose` over SSH or containers. If the window opens empty, confirm both nodes are running and click the refresh button.

---

## Check It Worked

Run this check in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 pkg list | grep pubsub_tutorial
colcon test --packages-select pubsub_tutorial && colcon test-result --verbose
```

Expected output:

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.71s]

Summary: 1 package finished [0.90s]
pubsub_tutorial
...
Summary: 3 tests, 0 errors, 0 failures, 1 skipped
```

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| Error remains after fixing a config or Python file | `colcon build` or `source install/setup.bash` was skipped. | Run `colcon build --packages-select pubsub_tutorial` and `source install/setup.bash`. |

---

[Previous: Lesson 9 — Isolate Nodes with `ROS_DOMAIN_ID`](09_domain_id.md) | [Back to README](../README.md)

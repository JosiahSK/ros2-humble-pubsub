# Troubleshooting Guide

**Goal:** Diagnose and fix common setup, build, launch, and runtime issues when running Python publishers and subscribers in ROS 2 Humble.

**Prerequisite:** [Lesson 1: Install and Verify ROS 2 Humble](01_setup.md)

*(This reference guide creates or edits no files.)*

---

## 1. `ros2: command not found`

**Cause:** The ROS 2 Humble underlay setup script was not sourced in this terminal.

**Fix:** Run in **Terminal 1** (any folder):

```bash
source /opt/ros/humble/setup.bash
```

To make this automatic in future terminals, append it once to `~/.bashrc`:

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

---

## 2. `Package 'pubsub_tutorial' not found`

**Exact error:**

```text
Package 'pubsub_tutorial' not found
```

or with `ros2 launch`:

```text
Package 'pubsub_tutorial' not found: "package 'pubsub_tutorial' not found, searching: ['/opt/ros/humble']"
```

**Cause:** You sourced `/opt/ros/humble/setup.bash` (the underlay), or neither script, without sourcing your workspace overlay `install/setup.bash`.

**Fix:** Run in the terminal where you saw the error (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

If `install/setup.bash` does not exist yet, run `colcon build` first inside `~/ros2-humble-pubsub/ros2_ws`.

---

## 3. `No executable found`

**Exact error:**

```text
No executable found
```

**Cause:** One of three things happened:
- `publisher_node` or `subscriber_node` is missing from `entry_points['console_scripts']` in `setup.py`.
- You edited `setup.py` without re-running `colcon build`.
- You opened a new terminal and did not source `install/setup.bash`.

**Fix:** Check `~/ros2-humble-pubsub/ros2_ws/src/pubsub_tutorial/setup.py` contains both `console_scripts` entries from [Lesson 5](05_subscriber.md), then rebuild and source in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
```

---

## 4. `file 'pubsub.launch.py' was not found in the share directory`

**Exact error:**

```text
file 'pubsub.launch.py' was not found in the share directory of package 'pubsub_tutorial' which is at '.../install/pubsub_tutorial/share/pubsub_tutorial'
```

**Cause:** `setup.py` does not copy `launch/*.launch.py` in `data_files`, or `colcon build` was not run after adding `launch/pubsub.launch.py`.

**Fix:** Confirm `setup.py` includes `(os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*.launch.py')))` as shown in [Lesson 7](07_launch_file.md), then run in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
```

---

## 5. `build/`, `install/`, and `log/` Created Inside `src/`

**Cause:** `colcon build` was run from `~/ros2-humble-pubsub/ros2_ws/src` instead of `~/ros2-humble-pubsub/ros2_ws`.

**Fix:** Remove the misplaced generated folders from `src/`, move up to `ros2_ws`, and build again in **Terminal 1**:

```bash
cd ~/ros2-humble-pubsub/ros2_ws/src
rm -rf build install log
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
```

---

## 6. Subscriber Runs but Prints Nothing

**Cause:**
1. The publisher node is not running.
2. Topic names do not match (for example, `/greetings` vs `/status_updates`).
3. Message types do not match (for example, `std_msgs/msg/String` vs `std_msgs/msg/Int32`).
4. `ROS_DOMAIN_ID` differs between terminals.

**Diagnostic steps in Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
ros2 node list
ros2 topic list -t
ros2 topic info /greetings --verbose
```

**Expected output when healthy:**

```text
/publisher_node
/subscriber_node
```

and `ros2 topic info /greetings --verbose` lists both `Endpoint type: PUBLISHER` and `Endpoint type: SUBSCRIPTION` with identical `Topic type`.

**Fix:** Ensure `echo "$ROS_DOMAIN_ID"` matches in every terminal, verify both nodes use the same topic name and message type, rebuild if you edited code, and keep both nodes running. After changing `ROS_DOMAIN_ID`, restart your nodes (each `ROS_DOMAIN_ID` uses its own CLI daemon on port `11511 + ROS_DOMAIN_ID`; run `ros2 daemon stop` only to stop or refresh the daemon for the current domain). See [Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`](09_domain_id.md) for setting, checking, and testing domain IDs.

---

## 7. `Ctrl+C` Prints a Python Traceback (`RCLError` or `KeyboardInterrupt`)

**Cause:** Calling `rclpy.shutdown()` unconditionally after `rclpy.spin()` when `rclpy`'s signal handler already shut down the context, or failing to catch `KeyboardInterrupt` and `ExternalShutdownException`.

**Fix:** Use this exact shutdown pattern in `main()` for both nodes (already used in [Lesson 4](04_publisher.md) and [Lesson 5](05_subscriber.md)):

```python
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
```

---

## 8. Intermittent `ros2 launch` Warning or Timeout on `Ctrl+C`

**What it looks like:**

Occasionally in ROS 2 Humble, pressing `Ctrl+C` during `ros2 launch pubsub_tutorial pubsub.launch.py` prints a Python `RuntimeWarning` from `launch_service.py` (even though both nodes still finish cleanly):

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

*(You may also see a similar `RuntimeWarning` at `launch_service.py:229`: `next_event = await self.__context._event_queue.get()`.)*

If `Ctrl+C` is pressed right as `ros2 launch` starts up, `launch` may ignore the first `Ctrl+C` and appear to stall instead of exiting immediately.

**Cause:** An intermittent signal/asyncio timing race inside ROS 2 Humble's `ros2launch` (`launch_service.py`), not an issue in `publisher_node.py` or `subscriber_node.py`.

**Fix & How to Check No Node Is Still Running:**

1. If `ros2 launch` does not exit after the first `Ctrl+C`, press `Ctrl+C` a second time.
2. Verify that neither node is still running in **Terminal 2** (any folder, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 daemon stop
ros2 node list
ps -eo pid,args | grep -E "[p]ublisher_node|[s]ubscriber_node" || echo "(no matching processes)"
```

**Expected output when nothing is running:**

```text
The daemon has been stopped
(no matching processes)
```

*(If `ros2 daemon stop` prints `The daemon is not running`, that is also normal. `ros2 node list` prints nothing when no nodes are active.)*

3. If `ps` still lists a leftover PID for `publisher_node` or `subscriber_node`, stop it with `kill -INT <PID>` and re-run the `ps` check.

---

## 9. `rqt_graph` Fails to Open or Shows Nothing

**Exact error in a headless terminal/container:**

```text
could not connect to display
This application failed to start because no Qt platform plugin could be initialized.
```

**Cause:** `rqt_graph` needs a graphical display (`DISPLAY`).

**Fix:** Run `rqt_graph` inside your Ubuntu 22.04 desktop session. If you are working over SSH or inside a headless container without X11 forwarding, use the CLI inspection tools from [Lesson 6](06_run_and_inspect.md) instead (`ros2 node list`, `ros2 topic list -t`, `ros2 topic info /greetings --verbose`).

If the window opens empty on desktop, confirm the nodes are still running and click the circular refresh button in `rqt_graph`.

---

## Check It Worked

Run this quick check in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`) to confirm your environment, build, and tests are healthy:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select pubsub_tutorial
source install/setup.bash
ros2 pkg list | grep pubsub_tutorial
colcon test --packages-select pubsub_tutorial && colcon test-result --verbose
```

**Expected Output:**

```text
Starting >>> pubsub_tutorial
Finished <<< pubsub_tutorial [0.71s]

Summary: 1 package finished [0.90s]
pubsub_tutorial
...
Summary: 3 tests, 0 errors, 0 failures, 1 skipped
```

# Lesson 6: Run and Inspect Live Topics

## Goal

Run both nodes in separate terminals and inspect live ROS 2 communication using `ros2 node`, `ros2 topic`, and `rqt_graph`.

## Before You Start

- Complete [Lesson 5: Write the Subscriber Node](05_subscriber.md).
- This lesson creates or edits no files.

Key terms used in this lesson:

- **Introspection:** Inspecting running nodes, topics, and rates from the terminal without editing code.
- **QoS (Quality of Service):** Rules controlling message delivery (such as `RELIABLE` vs `BEST_EFFORT` and `VOLATILE` history).
- **`rqt_graph`:** A graphical ROS 2 tool that draws running nodes and connecting topics.

---

## Steps

### 1. Start Both Nodes in Separate Terminals

Start the publisher in **Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

Start the subscriber in **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

### 2. Inspect Topics (`list`, `info`, `echo`, `hz`)

Open **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`) and source both setup scripts:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

List active topics and their types in **Terminal 3**:

```bash
ros2 topic list
ros2 topic list -t
```

Expected output:

```text
/greetings
/parameter_events
/rosout
```

```text
/greetings [std_msgs/msg/String]
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
```

Inspect `/greetings` connections and publish rate in **Terminal 3**:

```bash
ros2 topic info /greetings
ros2 topic hz /greetings
```

![Terminal 3 showing ros2 topic info /greetings and ros2 topic hz /greetings reporting 2.000 Hz](images/topic_info_hz.png)

Expected output:

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

```text
average rate: 2.000
	min: 0.500s max: 0.500s std dev: 0.00006s window: 3
```

Press `Ctrl+C` in **Terminal 3** to stop `ros2 topic hz`, then watch live messages with `ros2 topic echo` (and press `Ctrl+C` again to stop):

```bash
ros2 topic echo /greetings
```

```text
data: 'Hello ROS 2: 15'
---
data: 'Hello ROS 2: 16'
---
data: 'Hello ROS 2: 17'
---
```

<details>
<summary>Show verbose topic QoS details (<code>ros2 topic info /greetings --verbose</code>)</summary>

Run in **Terminal 3**:

```bash
ros2 topic info /greetings --verbose
```

```text
Type: std_msgs/msg/String

Publisher count: 1

Node name: publisher_node
Node namespace: /
Topic type: std_msgs/msg/String
Endpoint type: PUBLISHER
GID: 01.0f.eb.7d.85.00.7c.54.00.00.00.00.00.00.11.03.00.00.00.00.00.00.00.00
QoS profile:
  Reliability: RELIABLE
  History (Depth): UNKNOWN
  Durability: VOLATILE
  Lifespan: Infinite
  Deadline: Infinite
  Liveliness: AUTOMATIC
  Liveliness lease duration: Infinite

Subscription count: 1

Node name: subscriber_node
Node namespace: /
Topic type: std_msgs/msg/String
Endpoint type: SUBSCRIPTION
GID: 01.0f.eb.7d.84.00.97.14.00.00.00.00.00.00.11.04.00.00.00.00.00.00.00.00
QoS profile:
  Reliability: RELIABLE
  History (Depth): UNKNOWN
  Durability: VOLATILE
  Lifespan: Infinite
  Deadline: Infinite
  Liveliness: AUTOMATIC
  Liveliness lease duration: Infinite
```

</details>

### 3. Inspect Nodes (`ros2 node list` and `info`)

Run in **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
ros2 node list
ros2 node info /publisher_node
```

Expected output:

```text
/publisher_node
/subscriber_node
```

```text
/publisher_node
  Subscribers:

  Publishers:
    /greetings: std_msgs/msg/String
    /parameter_events: rcl_interfaces/msg/ParameterEvent
    /rosout: rcl_interfaces/msg/Log
  Service Servers:
    ...
```

### 4. Visualize the Graph with `rqt_graph`

On an Ubuntu 22.04 desktop session with a graphical display, run `rqt_graph` in **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
rqt_graph
```

![rqt_graph window displaying /publisher_node connected via /greetings to /subscriber_node](images/rqt_graph.png)

By default (`Nodes only`), `rqt_graph` draws `/publisher_node` and `/subscriber_node` as ovals linked by `/greetings`. Click the refresh icon if newly started nodes do not appear yet, then close `rqt_graph` when finished.

---

## Check It Worked

1. Confirm `ros2 topic info /greetings` shows `Publisher count: 1` and `Subscription count: 1`.
2. Confirm `ros2 topic hz /greetings` reports an average rate near `2.000`.
3. Press `Ctrl+C` in **Terminal 1** and **Terminal 2** to stop both nodes cleanly.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `WARNING: topic [/greetings] does not appear to be published yet` | `publisher_node` is not running, or the topic name has a typo. | Start `publisher_node` in Terminal 1 and verify with `ros2 topic list`. |
| `rqt_graph` prints `could not connect to display` / `no Qt platform plugin` | Running in a headless terminal or container without X11/Wayland. | Run `rqt_graph` on a desktop session, or use `ros2 node list` and `ros2 topic info`. |
| `rqt_graph` shows an empty canvas | Nodes exited or graph needs a refresh. | Confirm both nodes are running and click the circular refresh button. |

---

[Previous: Lesson 5 — Write the Subscriber Node](05_subscriber.md) | [Next: Lesson 7 — Start Both Nodes with a Launch File](07_launch_file.md)

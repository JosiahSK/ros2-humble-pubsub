# Lesson 6: Run and Inspect Live Topics

**Goal:** Run both nodes in separate terminals and inspect live ROS 2 communication using `ros2 node`, `ros2 topic`, and `rqt_graph`.

**Prerequisite:** [Lesson 5: Write the Subscriber Node](05_subscriber.md)

*(This lesson creates or edits no files.)*

---

## Key Terms

- **Introspection:** Inspecting running nodes, topics, and message rates from the command line without editing code.
- **QoS (Quality of Service):** Rules that control how ROS 2 delivers messages (such as `RELIABLE` vs `BEST_EFFORT` delivery and `VOLATILE` history).
- **`rqt_graph`:** A graphical ROS 2 tool that draws running nodes and the topics connecting them.

---

## Step 1: Start Both Nodes in Separate Terminals

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

Leave both nodes running while you run all inspection commands in **Terminal 3**.

---

## Step 2: Inspect Nodes and Topics with CLI Tools

Open **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`) and source both setup scripts:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

### 1. List Active Topics (`ros2 topic list`)

Run in **Terminal 3**:

```bash
ros2 topic list
ros2 topic list -t
```

**Expected Output:**

```text
/greetings
/parameter_events
/rosout
```

And with `-t` (shows each topic's message type):

```text
/greetings [std_msgs/msg/String]
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
```

### 2. Inspect Topic Connections (`ros2 topic info`)

Run in **Terminal 3**:

```bash
ros2 topic info /greetings
ros2 topic info /greetings --verbose
```

**Expected Output:**

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

And with `--verbose` (shows the node names and QoS settings):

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

### 3. Print Live Messages (`ros2 topic echo`)

Run in **Terminal 3**:

```bash
ros2 topic echo /greetings
```

**Expected Output:**

```text
data: 'Hello ROS 2: 15'
---
data: 'Hello ROS 2: 16'
---
data: 'Hello ROS 2: 17'
---
```

Press `Ctrl+C` in **Terminal 3** when you want to stop watching the stream.

### 4. Measure Publish Rate (`ros2 topic hz`)

Run in **Terminal 3**:

```bash
ros2 topic hz /greetings
```

**Expected Output:**

```text
average rate: 2.000
	min: 0.500s max: 0.500s std dev: 0.00006s window: 3
```

Because `publisher_node` uses a `0.5` second timer, the measured rate is `2.000` Hz (2 messages per second). Press `Ctrl+C` in **Terminal 3** to stop `ros2 topic hz`.

### 5. Inspect Running Nodes (`ros2 node list` and `ros2 node info`)

Run in **Terminal 3**:

```bash
ros2 node list
ros2 node info /publisher_node
```

**Expected Output:**

```text
/publisher_node
/subscriber_node
```

And from `ros2 node info /publisher_node`:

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

---

## Step 3: Visualize the Graph with `rqt_graph`

If you are on an Ubuntu 22.04 desktop session with a graphical display, run `rqt_graph` in **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash`):

```bash
rqt_graph
```

In the `rqt_graph` window:

- Set the top-left dropdown to **Nodes/Topics (all)** if it only shows nodes.
- You will see an oval for `/publisher_node`, an arrow pointing through `/greetings`, and an oval for `/subscriber_node`.
- Click the circular refresh icon in the top-left if a newly started node does not appear yet.

Close the `rqt_graph` window (or press `Ctrl+C` in Terminal 3) when finished.

---

## Check It Worked

1. Confirm `ros2 topic info /greetings` shows `Publisher count: 1` and `Subscription count: 1`.
2. Confirm `ros2 topic hz /greetings` reports an average rate near `2.000`.
3. Press `Ctrl+C` in **Terminal 1** and **Terminal 2** to stop both nodes cleanly.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `WARNING: topic [/greetings] does not appear to be published yet` | `publisher_node` is not running, or you typed the wrong topic name. | Start `publisher_node` in Terminal 1 and verify the exact name with `ros2 topic list`. |
| `rqt_graph` prints `could not connect to display` / `no Qt platform plugin could be initialized` | You are in a headless terminal or container without an X11/Wayland GUI display. | Run `rqt_graph` on your Ubuntu desktop session, or use `ros2 node list` and `ros2 topic info /greetings --verbose` in the terminal. |
| `rqt_graph` shows an empty window | The nodes stopped, or `rqt_graph` needs a refresh. | Confirm both nodes are running in Terminals 1 and 2, then click the refresh button in `rqt_graph`. |

---

**Next:** [Lesson 7: Start Both Nodes with a Launch File](07_launch_file.md)

# Lesson 2: Core Publish-Subscribe Concepts

## Goal

Understand the five core ROS 2 communication concepts: node, topic, message, publisher, and subscriber.

## Before You Start

- Complete [Lesson 1: Install and Verify ROS 2 Humble](01_setup.md).

Key terms used in this lesson:

- **Publish-subscribe (pub/sub):** A messaging pattern where senders and receivers communicate through named channels instead of calling each other directly.
- **Node:** A single running ROS 2 program responsible for one clear task.
- **Topic:** A named, typed data channel (starting with `/`) that carries messages between nodes.
- **Message:** A structured data packet sent over a topic (such as `std_msgs/msg/String` or `std_msgs/msg/Int32`).
- **Publisher:** An object inside a node that sends messages onto a topic.
- **Subscriber:** An object inside a node that listens to a topic and triggers a callback function when messages arrive.

---

## Steps

### 1. How Publish-Subscribe Connects Nodes

In ROS 2, small independent nodes exchange data over named topics. Publishers do not know which subscribers are listening, and subscribers do not know which publisher sent a message.

```mermaid
flowchart LR
    Talker["/talker node (Publisher)"] -->|"std_msgs/msg/String"| Chatter["Topic: /chatter"]
    Chatter -->|"std_msgs/msg/String"| Listener["/listener node (Subscriber)"]
```

A single topic can connect multiple publishers and multiple subscribers at the same time:

```mermaid
flowchart LR
    PA["Publisher A"] --> T["Topic: /greetings"]
    PB["Publisher B"] --> T
    T --> S1["Subscriber 1"]
    T --> S2["Subscriber 2"]
```

### 2. Review Each Core Concept

1. **Node:** In Lesson 1, `/talker` and `/listener` were two separate nodes running in separate terminals.
2. **Topic:** Every publisher and subscriber on a topic must use the exact same topic name and message type.
3. **Message:** Standard package `std_msgs` provides `std_msgs/msg/String` (text in `.data`) and `std_msgs/msg/Int32` (32-bit integer in `.data`).
4. **Publisher:** Created with a message type, topic name, and queue size; calling `publish(msg)` sends a copy to all connected subscribers.
5. **Subscriber:** Created with a message type, topic name, callback function, and queue size; ROS 2 calls your callback whenever a message arrives.

### 3. Observe Live Nodes and Topics

Run `talker` in **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_cpp talker
```

Run `listener` in **Terminal 2** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_py listener
```

---

## Check It Worked

Leave Terminals 1 and 2 running, then open **Terminal 3** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 node list
ros2 topic list -t
```

Expected output in **Terminal 3**:

```text
/listener
/talker
```

```text
/chatter [std_msgs/msg/String]
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
```

> [!NOTE]
> Ignore `/parameter_events` and `/rosout` for now. ROS 2 creates those two built-in system topics automatically for every node.

Press `Ctrl+C` in **Terminals 1 and 2** to stop the demo nodes.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `listener` missed message 1 after starting late | Topics do not replay past messages by default (`VOLATILE` durability). | Start the subscriber before the publisher if you need early messages. |
| Worried publisher will crash with no subscriber | Publishers work independently of subscribers. | Run publishers alone and inspect with CLI tools anytime. |
| `ros2 node list` prints nothing | Demo nodes stopped, or `/opt/ros/humble/setup.bash` was not sourced. | Keep `talker` and `listener` running in Terminals 1 and 2 and source Humble in Terminal 3. |

---

[Previous: Lesson 1 — Install and Verify ROS 2 Humble](01_setup.md) | [Next: Lesson 3 — Create the Workspace and Package](03_workspace_and_package.md)

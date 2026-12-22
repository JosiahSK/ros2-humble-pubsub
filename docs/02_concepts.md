# Lesson 2: Core Publish-Subscribe Concepts

**Goal:** Understand the five core ROS 2 communication concepts: node, topic, message, publisher, and subscriber.

**Prerequisite:** [Lesson 1: Install and Verify ROS 2 Humble](01_setup.md)

---

## The Publish-Subscribe Pattern

In ROS 2, a robot system is split into small, independent programs instead of one giant script. These programs communicate by sending data over named channels. This pattern is called **publish-subscribe** (or **pub/sub**).

```text
+------------------+         Topic: /chatter          +--------------------+
|   /talker node   |  ---[ std_msgs/msg/String ]--->  |   /listener node   |
|   (Publisher)    |                                  |    (Subscriber)    |
+------------------+                                  +--------------------+
```

One topic can connect many publishers and many subscribers at the same time:

```text
+-------------------+                              +----------------------+
|   Publisher A     | ---\                    /--> |    Subscriber 1      |
+-------------------+     \                  /     +----------------------+
                           +--> Topic /greetings
+-------------------+     /                  \     +----------------------+
|   Publisher B     | ---/                    \--> |    Subscriber 2      |
+-------------------+                              +----------------------+
```

---

## The Five Core Concepts

### 1. Node

A **node** is a single running ROS 2 program that handles one clear task.

- Example: One node reads a camera, another processes images, and another drives the wheels.
- In Lesson 1, `/talker` and `/listener` were two separate nodes.
- Nodes do not call each other's Python functions directly. Instead, they exchange data through ROS 2.

### 2. Topic

A **topic** is a named, typed data channel (like a radio station frequency) that carries messages between nodes.

- Topic names start with a forward slash `/`, such as `/chatter` or `/greetings`.
- A topic has a fixed **message type**. Every publisher and subscriber on that topic must use the exact same type.
- Topics are **decoupled**: a publisher does not know or care which subscribers are listening, and a subscriber does not know which publisher sent the data.

### 3. Message

A **message** is a structured piece of data sent over a topic.

- ROS 2 includes standard message packages so you do not have to invent data formats from scratch.
- For example, `std_msgs/msg/String` is a message type from the `std_msgs` (**standard messages**) package.
- A `std_msgs/msg/String` message has one field named `data` that holds a Python string (`str`).
- Another standard type is `std_msgs/msg/Int32`, whose `data` field holds a 32-bit integer (`int`).

### 4. Publisher

A **publisher** is an object inside a node that sends messages onto a topic.

- A node creates a publisher by specifying three things: the message type, the topic name, and a **queue size** (how many outgoing messages to buffer if delivery falls behind).
- Calling `publish(msg)` sends a copy of the message to every subscriber currently connected to that topic.

### 5. Subscriber

A **subscriber** (often called a **subscription** in ROS 2 Python code) is an object inside a node that listens to a topic.

- A node creates a subscriber by specifying the message type, the topic name, a **callback function** (a function ROS 2 runs automatically whenever a new message arrives), and a queue size.
- Whenever a message arrives on the topic, ROS 2 passes it to that callback function.

---

## Check It Worked

Use the demo nodes from Lesson 1 to see real nodes and topics live in ROS 2.

**Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_cpp talker
```

**Terminal 2** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_py listener
```

**Terminal 3** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 node list
ros2 topic list -t
```

### Expected Output (Terminal 3)

```text
/listener
/talker
```

And from `ros2 topic list -t` (the `-t` flag prints each topic's message type):

```text
/chatter [std_msgs/msg/String]
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
```

You can ignore `/parameter_events` and `/rosout` for now. ROS 2 creates those two built-in system topics automatically for every node. The `/chatter` topic is where `/talker` sends `std_msgs/msg/String` messages to `/listener`.

Press `Ctrl+C` in Terminals 1 and 2 to stop the demo nodes.

---

## Common Misconceptions and Fixes

| Misconception / Symptom | Reality | What to Remember |
| :--- | :--- | :--- |
| "I started `talker` before `listener`, why did `listener` miss message 1?" | By default, topics do not replay past messages (`VOLATILE` durability). | Subscribers only receive messages published after they connect. |
| "My publisher crashes if no subscriber is running." | Publishers do not require a subscriber to exist. | You can run a publisher alone and inspect its topic later. |
| "`ros2 node list` prints nothing." | Nodes stop appearing once their process exits, or ROS 2 was not sourced. | Keep the nodes running in Terminals 1 and 2 while inspecting in Terminal 3. |

---

**Next:** [Lesson 3: Create the Workspace and Package](03_workspace_and_package.md)

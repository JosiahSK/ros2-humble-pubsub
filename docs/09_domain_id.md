# Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`

## Goal

Separate your ROS 2 Humble publishers and subscribers from other users on the same network using `ROS_DOMAIN_ID` (and `ROS_LOCALHOST_ONLY=1` on one computer).

## Before You Start

- Complete [Lesson 8: Hands-On Exercises and Solutions](08_exercises.md) and restore the Lesson 7 package.
- Do **not** hard-code a domain ID inside Python nodes or launch files. Keep `ROS_DOMAIN_ID` in your terminal environment.

Key terms used in this lesson:

- **DDS (Data Distribution Service):** The networking layer ROS 2 uses underneath to discover nodes and deliver topic messages.
- **Multicast:** A network broadcast method DDS uses to announce nodes across the same local subnet.
- **`ROS_DOMAIN_ID`:** An environment variable integer (`0` to `101` in ROS 2 Humble) that isolates DDS discovery onto separate UDP ports.
- **ROS 2 daemon:** A background helper started by `ros2` CLI commands (`ros2 node`, `ros2 topic`) that caches endpoints. ROS 2 runs one separate daemon per `ROS_DOMAIN_ID` on localhost port `11511 + ROS_DOMAIN_ID`.
- **`ROS_LOCALHOST_ONLY`:** An environment variable (`1`) that restricts all ROS 2 discovery and messages to your own computer (`localhost`).

---

## Steps

### 1. How `ROS_DOMAIN_ID` Separates Teams

When `ROS_DOMAIN_ID` is unset, ROS 2 defaults to domain **`0`** and broadcasts discovery packets over local network multicast. Anyone on the same Wi-Fi or lab network using domain `0` can receive each other's `/greetings` messages.

```mermaid
flowchart LR
    subgraph D1["ROS_DOMAIN_ID=1 (Daemon port 11512)"]
        P1["/publisher_node"] -->|"/greetings"| S1["/subscriber_node"]
    end
    subgraph D2["ROS_DOMAIN_ID=2 (Daemon port 11513)"]
        P2["/publisher_node"] -->|"/greetings"| S2["/subscriber_node"]
    end
```

Setting `ROS_DOMAIN_ID` moves DDS onto different UDP ports. On ROS 2 Humble (Linux), safe values are **`0` to `101`** (below the Linux ephemeral port range), so reserve `0` as default and assign **`1`–`101`** per student or team.

> [!WARNING]
> `ROS_DOMAIN_ID` is **not** a security feature. It does not encrypt messages or restrict access—anyone on the same network can set the same ID and read or publish to your topics.

| Team / Student | `ROS_DOMAIN_ID` | Notes |
| :--- | :---: | :--- |
| Unassigned / Default | `0` | Used automatically when `ROS_DOMAIN_ID` is unset |
| Team 1 | `1` | Used for Team 1 in the tests below |
| Team 2 | `2` | Used for Team 2 in the tests below |
| Team 3 | `3` | Isolated from Teams 1, 2, and default `0` |
| ... | ... | Increment by 1 per student or team |
| Team 101 | `101` | Maximum safe ID in ROS 2 Humble on Linux |

### 2. Check, Set, Change, Make Permanent, and Unset `ROS_DOMAIN_ID`

Check the current value in **Terminal 1** (folder: `~`):

```bash
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

Set `ROS_DOMAIN_ID` for **Terminal 1** only (folder: `~`):

```bash
export ROS_DOMAIN_ID=1
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

Make `ROS_DOMAIN_ID=1` permanent across new terminals by appending it to `~/.bashrc` in **Terminal 1** (folder: `~`):

```bash
echo "export ROS_DOMAIN_ID=1" >> ~/.bashrc
source ~/.bashrc
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

*(Delete that line from `~/.bashrc` with `nano ~/.bashrc` if you want to undo it later.)*

When switching IDs, stop running nodes first (`Ctrl+C`) and export the same new ID in both publisher and subscriber terminals. Because each `ROS_DOMAIN_ID` runs its own CLI daemon (`11511 + ROS_DOMAIN_ID`), switching IDs automatically avoids old-domain cache without calling `ros2 daemon stop`.

<details>
<summary>Verify per-domain daemon behavior and how to unset <code>ROS_DOMAIN_ID</code></summary>

Running `ros2 daemon stop` *after* changing `ROS_DOMAIN_ID` only stops the **new** domain's daemon, not the old one. Run in **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ROS_DOMAIN_ID=1 ros2 daemon start
ROS_DOMAIN_ID=1 ros2 daemon status
ROS_DOMAIN_ID=2 ros2 daemon stop
ROS_DOMAIN_ID=1 ros2 daemon status
ROS_DOMAIN_ID=1 ros2 daemon stop
```

```text
The daemon has been started
The daemon is running
The daemon is not running
The daemon is running
The daemon has been stopped
```

To unset `ROS_DOMAIN_ID` and stop the previous domain's daemon cleanly in **Terminal 1** (folder: `~`):

```bash
source /opt/ros/humble/setup.bash
ros2 daemon stop
unset ROS_DOMAIN_ID
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

</details>

### 3. Single-Computer Isolation (`ROS_LOCALHOST_ONLY=1`)

When both nodes run on one computer and you want zero network traffic leaving your machine, export `ROS_LOCALHOST_ONLY=1` in both **Terminal 1** and **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_LOCALHOST_ONLY=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_LOCALHOST_ONLY=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

Expected output in **Terminal 2**:

```text
[INFO] [1797914916.637948565] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914917.120871197] [subscriber_node]: I heard: "Hello ROS 2: 1"
```

Stop both nodes with `Ctrl+C`, then run `unset ROS_LOCALHOST_ONLY` in both terminals before Test 4 below.

### 4. Test Matching IDs (`1` vs `1`) and Mismatched IDs (`1` vs `2`)

**Matching IDs (`1` and `1`):** Run `publisher_node` in **Terminal 1** and `subscriber_node` in **Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

Inspect in **Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, `ROS_DOMAIN_ID=1`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic info /greetings
```

Expected output (**Terminal 1**, **Terminal 2**, and **Terminal 3**):

```text
[INFO] [1797914900.149129098] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914900.626329335] [publisher_node]: Publishing: "Hello ROS 2: 1"
```

```text
[INFO] [1797914900.149924815] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914900.626687891] [subscriber_node]: I heard: "Hello ROS 2: 1"
```

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

**Mismatched IDs (`1` vs `2`):** Press `Ctrl+C` in **Terminal 2** and **Terminal 3**, change both to `export ROS_DOMAIN_ID=2`, and run `subscriber_node` in **Terminal 2** while **Terminal 1** keeps `ROS_DOMAIN_ID=1`:

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 node list
ros2 topic info /greetings
```

**Terminal 2** prints **nothing** (`0` lines received), and **Terminal 3** prints:

```text
/subscriber_node
```

```text
Type: std_msgs/msg/String
Publisher count: 0
Subscription count: 1
```

Press `Ctrl+C` in **Terminal 1** and **Terminal 2**.

### 5. Run Two Teams Simultaneously (`1` and `2`)

Start **Team 1** (`ROS_DOMAIN_ID=1`) first and wait 3 seconds so its counter advances past `0`, then start **Team 2** (`ROS_DOMAIN_ID=2`) from `0`:

**Terminal 1** (Team 1 publisher, start first):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (Team 1 subscriber, start after 3 seconds):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

**Terminal 3** (Team 2 publisher) and **Terminal 4** (Team 2 subscriber):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

![Stacked terminals showing Team 1 on ROS_DOMAIN_ID=1 above receiving counter 9-15 and Team 2 on ROS_DOMAIN_ID=2 below receiving counter 2-7](images/domain_isolation.png)

*(Your timestamps and counter numbers will differ depending on when you start each node; the key is that Team 1 and Team 2 stay on separate counters.)*

Expected output (**Terminal 2** sees only Team 1's `6, 7, 8...`; **Terminal 4** sees only Team 2's `0, 1, 2...`):

```text
[INFO] [1797914912.281890371] [subscriber_node]: I heard: "Hello ROS 2: 6"
[INFO] [1797914912.764434748] [subscriber_node]: I heard: "Hello ROS 2: 7"
[INFO] [1797914913.264429119] [subscriber_node]: I heard: "Hello ROS 2: 8"
```

```text
[INFO] [1797914912.312981428] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914912.795751975] [subscriber_node]: I heard: "Hello ROS 2: 1"
[INFO] [1797914913.295978126] [subscriber_node]: I heard: "Hello ROS 2: 2"
```

---

## Check It Worked

While both teams are running, check each domain in **Terminal 5** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ROS_DOMAIN_ID=1 ros2 topic info /greetings
ROS_DOMAIN_ID=2 ros2 topic info /greetings
```

Both commands should report **1** publisher and **1** subscription (never `2`):

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Press `Ctrl+C` in **Terminals 1–4** to stop all four nodes cleanly.

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `publisher_node` runs, but `subscriber_node` prints nothing and `Publisher count` is `0` | `ROS_DOMAIN_ID` was set in one terminal (for example `1`) but not in the other (unset / `0`). | Run `echo "$ROS_DOMAIN_ID"` in every terminal, export the same ID in all of them, and restart the nodes. |
| `ros2 topic list` briefly shows a recently stopped node on the **same** domain, or `ros2 daemon stop` after changing IDs prints `The daemon is not running` | Each `ROS_DOMAIN_ID` runs its own CLI daemon (`11511 + ROS_DOMAIN_ID`). Changing `ROS_DOMAIN_ID` switches to a different daemon rather than stopping the old one. | Run `ros2 daemon stop` while `ROS_DOMAIN_ID` is set to the domain whose daemon you want to stop or refresh. |
| Changed `export ROS_DOMAIN_ID=...`, but running nodes still talk on the old domain | Running nodes read `ROS_DOMAIN_ID` only at startup. | Press `Ctrl+C` to stop the nodes, confirm `echo "$ROS_DOMAIN_ID"`, and start them again. |
| Nodes fail or behave inconsistently with an ID like `250` | IDs above `101` collide with Linux ephemeral UDP ports in Humble. | Pick an integer from `1` to `101`. |

---

[Previous: Lesson 8 — Hands-On Exercises and Solutions](08_exercises.md) | [Next: Troubleshooting Guide](troubleshooting.md)

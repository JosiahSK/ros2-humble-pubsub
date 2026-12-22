# Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`

**Goal:** Separate your ROS 2 Humble publishers and subscribers from other users on the same network using `ROS_DOMAIN_ID` (and `ROS_LOCALHOST_ONLY=1` on a single computer).

**Prerequisite:** [Lesson 8: Hands-On Exercises and Solutions](08_exercises.md) (uses the finished package from [Lesson 7](07_launch_file.md))

*(Do **not** hard-code a domain ID inside Python nodes or launch files. Keep `ROS_DOMAIN_ID` in your terminal environment so the same code works on any team or robot.)*

---

## Key Terms

- **DDS (Data Distribution Service):** The networking layer ROS 2 uses underneath to discover nodes and deliver topic messages.
- **Multicast:** A network broadcast method DDS uses to announce nodes to every computer on the same local network.
- **`ROS_DOMAIN_ID`:** An environment variable integer (`0` to `101` in ROS 2 Humble) that puts DDS discovery and messages onto separate UDP ports.
- **ROS 2 daemon:** A background helper process started by `ros2` CLI commands (`ros2 node`, `ros2 topic`) that caches active nodes and topics. ROS 2 runs one separate daemon per `ROS_DOMAIN_ID` on localhost port `11511 + ROS_DOMAIN_ID`.
- **`ROS_LOCALHOST_ONLY`:** An environment variable (`1`) that keeps all ROS 2 discovery and messages inside your own computer (`localhost`).

---

## Why Nodes on One Network Mix Together

When `ROS_DOMAIN_ID` is unset, ROS 2 uses domain **`0`** by default. DDS sends multicast discovery packets across your local Wi-Fi or Ethernet subnet so nodes on different computers can find each other automatically.

In a classroom or shared lab, this creates a problem:

- Student A runs `publisher_node` on `/greetings` (domain `0`).
- Student B runs `subscriber_node` on `/greetings` (domain `0`).
- Student B's subscriber receives Student A's messages, and `ros2 topic list` shows everyone else's topics.

Setting a different `ROS_DOMAIN_ID` for each student or team moves each group onto separate DDS UDP ports (calculated from the domain number). On ROS 2 Humble (Linux), safe domain IDs are **`0` to `101`** so ports stay below the Linux ephemeral port range. Reserve `0` for unassigned/default testing, and assign **`1` to `101`**—one ID per student or team.

> **Security note:** `ROS_DOMAIN_ID` is **not** a security feature. It does not encrypt messages or block access. Anyone on the same network can set the same `ROS_DOMAIN_ID` and read or publish to your topics.

---

## Team Assignment Table

Assign one unique ID (`1`–`101`) per student or team on the same network:

| Team / Student | `ROS_DOMAIN_ID` | Notes |
| :--- | :---: | :--- |
| Unassigned / Default | `0` | Used automatically when `ROS_DOMAIN_ID` is unset |
| Team 1 | `1` | Used for Team 1 in the tests below |
| Team 2 | `2` | Used for Team 2 in the tests below |
| Team 3 | `3` | Isolated from Teams 1, 2, and default `0` |
| ... | ... | Increment by 1 per student or team |
| Team 101 | `101` | Maximum safe ID in ROS 2 Humble on Linux |

---

## Set, Check, Change, Make Permanent, and Unset `ROS_DOMAIN_ID`

### Check the Current Value

Run in **Terminal 1** (folder: `~`, no sourcing required):

```bash
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

If it prints `ROS_DOMAIN_ID=`, it is unset and ROS 2 uses default `0`.

### Set for the Current Terminal

Run in **Terminal 1** (folder: `~`):

```bash
export ROS_DOMAIN_ID=1
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

Every node or `ros2` command started later in that same terminal uses domain `1`.

### Change to a Different ID

**Important rules:**
- Publisher and subscriber terminals must use the exact same `ROS_DOMAIN_ID`.
- Press `Ctrl+C` to stop any running nodes before changing `ROS_DOMAIN_ID` (nodes read `ROS_DOMAIN_ID` only when they start), then export the new ID and restart your nodes.
- Each `ROS_DOMAIN_ID` runs its own separate `ros2` CLI daemon on localhost port `11511 + ROS_DOMAIN_ID` (for example, `11512` for domain `1` and `11513` for domain `2`). Because the new ID uses a different daemon, you do **not** inherit cached topics from the previous domain.
- Running `ros2 daemon stop` *after* changing `ROS_DOMAIN_ID` only checks or stops the daemon for the **new** ID (`11511 + new ID`), not the old one. Only run `ros2 daemon stop` while the **target** `ROS_DOMAIN_ID` is active if you want to shut down that domain's daemon or refresh stale CLI output inside that same domain.

Verify how separate daemons behave in **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ROS_DOMAIN_ID=1 ros2 daemon start
ROS_DOMAIN_ID=1 ros2 daemon status
ROS_DOMAIN_ID=2 ros2 daemon stop
ROS_DOMAIN_ID=1 ros2 daemon status
ROS_DOMAIN_ID=1 ros2 daemon stop
```

### Expected Output

```text
The daemon has been started
The daemon is running
The daemon is not running
The daemon is running
The daemon has been stopped
```

Notice that `ROS_DOMAIN_ID=2 ros2 daemon stop` reported `The daemon is not running` for domain `2` while domain `1`'s daemon stayed running until `ROS_DOMAIN_ID=1 ros2 daemon stop` stopped it.

### Make `ROS_DOMAIN_ID` Permanent (`~/.bashrc`)

To set your team's domain ID automatically in every new terminal, append it to `~/.bashrc` and reload it:

**Terminal 1** (folder: `~`):

```bash
echo "export ROS_DOMAIN_ID=1" >> ~/.bashrc
source ~/.bashrc
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

To remove it permanently later, delete the `export ROS_DOMAIN_ID=1` line from `~/.bashrc` with a text editor (`nano ~/.bashrc`), then open a new terminal or run `unset ROS_DOMAIN_ID`.

### Unset `ROS_DOMAIN_ID` (Return to Default `0`)

Run in **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
source /opt/ros/humble/setup.bash
ros2 daemon stop
unset ROS_DOMAIN_ID
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
```

Running `ros2 daemon stop` **before** `unset` stops the previous domain's daemon cleanly; running it after `unset` targets domain `0` (port `11511`). Restart any running nodes after unsetting `ROS_DOMAIN_ID`.

---

## Single-Computer Option: `ROS_LOCALHOST_ONLY=1`

If both your publisher and subscriber run on the **same** computer and you do not want any ROS 2 traffic to leave your computer or see other computers on the Wi-Fi/LAN, set `ROS_LOCALHOST_ONLY=1`:

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_LOCALHOST_ONLY=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_LOCALHOST_ONLY=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

### Expected Output (Terminal 2)

```text
[INFO] [1797914916.637948565] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914917.120871197] [subscriber_node]: I heard: "Hello ROS 2: 1"
```

Stop both nodes with `Ctrl+C`, then run `unset ROS_LOCALHOST_ONLY` in both terminals before continuing to the multi-team tests below.

---

## Test 1: Matching IDs Receive Messages (`1` and `1`)

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

**Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 topic info /greetings
```

### Expected Output

**Terminal 1 (`publisher_node`):**

```text
[INFO] [1797914900.149129098] [publisher_node]: Publishing: "Hello ROS 2: 0"
[INFO] [1797914900.626329335] [publisher_node]: Publishing: "Hello ROS 2: 1"
[INFO] [1797914901.126265951] [publisher_node]: Publishing: "Hello ROS 2: 2"
[INFO] [1797914901.625997695] [publisher_node]: Publishing: "Hello ROS 2: 3"
[INFO] [1797914902.125979963] [publisher_node]: Publishing: "Hello ROS 2: 4"
```

**Terminal 2 (`subscriber_node`):**

```text
[INFO] [1797914900.149924815] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914900.626687891] [subscriber_node]: I heard: "Hello ROS 2: 1"
[INFO] [1797914901.126520473] [subscriber_node]: I heard: "Hello ROS 2: 2"
[INFO] [1797914901.626313030] [subscriber_node]: I heard: "Hello ROS 2: 3"
[INFO] [1797914902.126268279] [subscriber_node]: I heard: "Hello ROS 2: 4"
```

**Terminal 3 (`ros2 topic info /greetings`):**

```text
Type: std_msgs/msg/String
Publisher count: 1
Subscription count: 1
```

Press `Ctrl+C` in **Terminal 1** and **Terminal 2** before starting Test 2.

---

## Test 2: Different IDs Receive Nothing (`1` vs `2`)

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, `ROS_DOMAIN_ID=1`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, `ROS_DOMAIN_ID=2`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

**Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`, `ROS_DOMAIN_ID=2`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 node list
ros2 topic info /greetings
```

### Expected Output

- **Terminal 2 (`subscriber_node` on ID `2`)** prints **nothing** (`0` lines received).
- **Terminal 3 (`ROS_DOMAIN_ID=2`):**

```text
/subscriber_node
```

```text
Type: std_msgs/msg/String
Publisher count: 0
Subscription count: 1
```

Press `Ctrl+C` in **Terminal 1** and **Terminal 2**.

---

## Test 3: Run Two Teams at the Same Time

Start **Team 1** first so its message counter advances past `0`. Wait 3 seconds, then start **Team 2** from `0` in separate terminals.

### Team 1 (`ROS_DOMAIN_ID=1`)

**Terminal 1** (folder: `~/ros2-humble-pubsub/ros2_ws`, start first and wait 3 seconds):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 2** (folder: `~/ros2-humble-pubsub/ros2_ws`, start after 3 seconds):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=1
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

### Team 2 (`ROS_DOMAIN_ID=2`)

**Terminal 3** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial publisher_node
```

**Terminal 4** (folder: `~/ros2-humble-pubsub/ros2_ws`):

```bash
cd ~/ros2-humble-pubsub/ros2_ws
export ROS_DOMAIN_ID=2
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run pubsub_tutorial subscriber_node
```

### Expected Output

**Terminal 2 (Team 1 subscriber, `ROS_DOMAIN_ID=1`)** only receives Team 1's counter (`6, 7, 8...`) and never sees `0, 1, 2...` from Team 2:

```text
[INFO] [1797914912.281890371] [subscriber_node]: I heard: "Hello ROS 2: 6"
[INFO] [1797914912.764434748] [subscriber_node]: I heard: "Hello ROS 2: 7"
[INFO] [1797914913.264429119] [subscriber_node]: I heard: "Hello ROS 2: 8"
[INFO] [1797914913.764549082] [subscriber_node]: I heard: "Hello ROS 2: 9"
[INFO] [1797914914.264580900] [subscriber_node]: I heard: "Hello ROS 2: 10"
```

**Terminal 4 (Team 2 subscriber, `ROS_DOMAIN_ID=2`)** only receives Team 2's counter (`0, 1, 2...`) and never sees `6, 7, 8...` from Team 1:

```text
[INFO] [1797914912.312981428] [subscriber_node]: I heard: "Hello ROS 2: 0"
[INFO] [1797914912.795751975] [subscriber_node]: I heard: "Hello ROS 2: 1"
[INFO] [1797914913.295978126] [subscriber_node]: I heard: "Hello ROS 2: 2"
[INFO] [1797914913.795839109] [subscriber_node]: I heard: "Hello ROS 2: 3"
[INFO] [1797914914.295949222] [subscriber_node]: I heard: "Hello ROS 2: 4"
```

---

## Check It Worked

While both teams from Test 3 are running, open **Terminal 5** (folder: `~/ros2-humble-pubsub/ros2_ws`, sourced: `/opt/ros/humble/setup.bash` and `install/setup.bash`) and check each domain separately:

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
| `publisher_node` runs, but `subscriber_node` prints nothing and `Publisher count` is `0` | `ROS_DOMAIN_ID` was set in one terminal (for example `1`) but not in the other terminal (still unset / `0`). | Run `echo "$ROS_DOMAIN_ID"` in every terminal, export the same ID in all of them, and stop and restart the nodes. |
| `ros2 topic list` or `ros2 node list` briefly shows a recently stopped node on the **same** domain, or `ros2 daemon stop` after changing IDs prints `The daemon is not running` | Each `ROS_DOMAIN_ID` runs its own CLI daemon (`11511 + ROS_DOMAIN_ID`). Changing `ROS_DOMAIN_ID` switches to a different daemon rather than stopping the old one. | Run `ros2 daemon stop` while `ROS_DOMAIN_ID` is set to the domain whose daemon you want to stop or refresh. |
| Changed `export ROS_DOMAIN_ID=...`, but running nodes still talk on the old domain | Running nodes read `ROS_DOMAIN_ID` only at startup. | Press `Ctrl+C` to stop the nodes, confirm `echo "$ROS_DOMAIN_ID"`, and start them again. |
| Nodes fail to start or behave inconsistently with a huge domain ID (like `250`) | Domain IDs above `101` collide with Linux ephemeral UDP ports in ROS 2 Humble. | Pick a number from `1` to `101`. |

---

**Reference:** [Troubleshooting Guide](troubleshooting.md)

# Lesson 1: Install and Verify ROS 2 Humble

## Goal

Install ROS 2 Humble on Ubuntu 22.04, configure your terminal, and verify node communication with `talker` and `listener`.

## Before You Start

- Ensure you have Ubuntu 22.04, `sudo` permissions, an internet connection, and basic terminal skills.
- If you ran Quick Start first, open a fresh terminal before starting here.

Key terms used in this lesson:

- **ROS 2 (Robot Operating System 2):** Software libraries and CLI tools for building robot applications.
- **Humble (Humble Hawksbill):** The long-term support ROS 2 release built for Ubuntu 22.04 (Jammy Jellyfish).
- **APT (`apt`):** Ubuntu's package manager for installing software.
- **Locale:** Your terminal's language and character encoding settings (ROS 2 requires UTF-8).
- **Universe repository:** An Ubuntu package channel holding community-maintained dependencies needed by ROS 2.
- **Source (`source`):** A shell command that loads environment variables from a setup script into your terminal.
- **Node:** A single running ROS 2 program that handles one job.

---

## Steps

### 1. Set a UTF-8 Locale

Run these commands in **Terminal 1** (folder: `~`, nothing sourced yet):

```bash
cd ~
locale
```

If `locale` does not show `UTF-8`, install and enable `en_US.UTF-8` in **Terminal 1** (folder: `~`):

```bash
sudo apt update && sudo apt install -y locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
locale
```

Expected output:

```text
LANG=en_US.UTF-8
LANGUAGE=
LC_CTYPE="en_US.UTF-8"
LC_NUMERIC="en_US.UTF-8"
LC_TIME="en_US.UTF-8"
LC_COLLATE="en_US.UTF-8"
LC_MONETARY="en_US.UTF-8"
LC_MESSAGES="en_US.UTF-8"
LC_PAPER="en_US.UTF-8"
LC_NAME="en_US.UTF-8"
LC_ADDRESS="en_US.UTF-8"
LC_TELEPHONE="en_US.UTF-8"
LC_MEASUREMENT="en_US.UTF-8"
LC_IDENTIFICATION="en_US.UTF-8"
LC_ALL=en_US.UTF-8
```

### 2. Enable the Ubuntu Universe Repository

Run these commands in **Terminal 1** (folder: `~`):

```bash
sudo apt update && sudo apt install -y software-properties-common
sudo add-apt-repository -y universe
```

Expected output:

```text
Adding component(s) 'universe' to all repositories.
```

### 3. Add the ROS 2 APT Key and Repository

Install `curl`, download the ROS 2 GPG key, and write `/etc/apt/sources.list.d/ros2.list` in **Terminal 1** (folder: `~`):

```bash
sudo apt update && sudo apt install -y curl
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

### 4. Install ROS 2 Humble and `colcon`

Update APT, upgrade existing packages, and install `ros-humble-desktop` plus `python3-colcon-common-extensions` in **Terminal 1** (folder: `~`):

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y ros-humble-desktop python3-colcon-common-extensions
```

Expected output during update and installation:

```text
Get:3 http://packages.ros.org/ros2/ubuntu jammy InRelease [4,682 B]
...
Get:6 http://packages.ros.org/ros2/ubuntu jammy/main amd64 Packages [1,879 kB]
```

```text
Setting up ros-humble-ros-core (0.10.0-1jammy...) ...
Setting up ros-humble-ros-base (0.10.0-1jammy...) ...
Setting up ros-humble-desktop (0.10.0-1jammy...) ...
```

### 5. Source the ROS 2 Humble Environment

Load the ROS 2 **underlay** (`/opt/ros/humble/setup.bash`) in **Terminal 1** (folder: `~`):

```bash
source /opt/ros/humble/setup.bash
```

Append the line to `~/.bashrc` so future terminals load ROS 2 automatically, then reload it in **Terminal 1**:

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

### 6. Test with `talker` and `listener`

Start `talker` in **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
ros2 run demo_nodes_cpp talker
```

Open **Terminal 2** (folder: `~`), source Humble, and start `listener`:

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_py listener
```

Expected output in **Terminal 1 (`talker`)**:

```text
[INFO] [1797914145.008998396] [talker]: Publishing: 'Hello World: 1'
[INFO] [1797914146.008981104] [talker]: Publishing: 'Hello World: 2'
[INFO] [1797914147.009013704] [talker]: Publishing: 'Hello World: 3'
[INFO] [1797914148.009006699] [talker]: Publishing: 'Hello World: 4'
[INFO] [1797914149.008991618] [talker]: Publishing: 'Hello World: 5'
```

Expected output in **Terminal 2 (`listener`)**:

```text
[INFO] [1797914145.027893761] [listener]: I heard: [Hello World: 1]
[INFO] [1797914146.009965548] [listener]: I heard: [Hello World: 2]
[INFO] [1797914147.010093327] [listener]: I heard: [Hello World: 3]
[INFO] [1797914148.010065803] [listener]: I heard: [Hello World: 4]
[INFO] [1797914149.009977816] [listener]: I heard: [Hello World: 5]
```

Press `Ctrl+C` in both terminals to stop the demo nodes.

---

## Check It Worked

In **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`), confirm `ROS_DISTRO`, `ros2`, and `colcon` respond:

```bash
echo "$ROS_DISTRO"
ros2 --help | head -n 4
colcon --help | head -n 4
```

Expected output:

```text
humble
usage: ros2 [-h] [--use-python-default-buffering]
            Call `ros2 <command> -h` for more detailed usage. ...

ros2 is an extensible command-line tool for ROS 2.
usage: colcon [-h] [--log-base LOG_BASE] [--log-level LOG_LEVEL]
              {build,extension-points,extensions,graph,info,list,metadata,test,test-result,version-check}
              ...
```

---

## Common Errors

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `ros2: command not found` | `/opt/ros/humble/setup.bash` was not sourced in this terminal. | Run `source /opt/ros/humble/setup.bash`, or add it to `~/.bashrc` and open a new terminal. |
| `E: Unable to locate package ros-humble-desktop` | Universe repo or ROS 2 APT source was not added, or `apt update` was skipped. | Re-run Steps 2, 3, and `sudo apt update` in Step 4. Confirm Ubuntu 22.04 (`jammy`). |
| `talker` runs, but `listener` prints nothing | Terminals have different `ROS_DOMAIN_ID` values, or firewall blocks local discovery. | Check `echo "$ROS_DOMAIN_ID"` in both terminals. See [Lesson 9](09_domain_id.md). |
| Non-UTF-8 locale or encoding errors | Terminal locale is `POSIX` or `C` instead of `UTF-8`. | Re-run Step 1 and verify `locale` prints `UTF-8`. |

---

[Previous: README](../README.md) | [Next: Lesson 2 — Core Publish-Subscribe Concepts](02_concepts.md)

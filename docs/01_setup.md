# Lesson 1: Install and Verify ROS 2 Humble

**Goal:** Install ROS 2 Humble on Ubuntu 22.04, configure your terminal environment, and verify node communication with `talker` and `listener`.

**Prerequisite:** None. You only need Ubuntu 22.04, `sudo` permissions, an internet connection, and basic Linux terminal skills.

---

## Key Terms

- **ROS 2 (Robot Operating System 2):** A set of software libraries and command-line tools for building robot applications.
- **Humble (Humble Hawksbill):** The long-term support release of ROS 2 built for Ubuntu 22.04 (Jammy Jellyfish).
- **APT (`apt`):** Ubuntu's package manager for downloading and installing software.
- **Locale:** Your terminal's language and character encoding settings. ROS 2 requires UTF-8 encoding.
- **Universe repository:** An Ubuntu software channel that contains community-maintained dependencies needed by ROS 2.
- **Source (`source`):** A shell command that loads environment variables from a setup script into your current terminal.
- **Node:** A single running ROS 2 program that performs one job.

---

## Step 1: Set a UTF-8 Locale

Run these commands in **Terminal 1** from your home folder (`~`). No ROS 2 setup script needs to be sourced yet.

```bash
cd ~
locale
```

If your output does not already show `UTF-8`, install and generate the `en_US.UTF-8` locale:

```bash
sudo apt update && sudo apt install -y locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
locale
```

### Expected Output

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

---

## Step 2: Enable the Ubuntu Universe Repository

Run these commands in **Terminal 1** from `~`:

```bash
sudo apt update && sudo apt install -y software-properties-common
sudo add-apt-repository -y universe
```

### Expected Output

```text
Adding component(s) 'universe' to all repositories.
```

---

## Step 3: Add the ROS 2 APT Key and Repository

Install `curl`, download the official ROS 2 GPG key (a cryptographic key that verifies package authenticity), and register the ROS 2 Humble APT source list.

Run these commands in **Terminal 1** from `~`:

```bash
sudo apt update && sudo apt install -y curl
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

This creates `/etc/apt/sources.list.d/ros2.list` with the ROS 2 package repository for Ubuntu 22.04 (`jammy`).

---

## Step 4: Install ROS 2 Humble and `colcon`

Refresh your APT package list, upgrade existing packages, then install `ros-humble-desktop` (ROS 2 Humble libraries, CLI tools, and GUI tools) and `python3-colcon-common-extensions` (the build tool used in later lessons).

Run these commands in **Terminal 1** from `~`:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y ros-humble-desktop python3-colcon-common-extensions
```

### Expected Output

During `sudo apt update`, APT fetches the ROS 2 repository:

```text
Get:3 http://packages.ros.org/ros2/ubuntu jammy InRelease [4,682 B]
...
Get:6 http://packages.ros.org/ros2/ubuntu jammy/main amd64 Packages [1,879 kB]
```

At the end of `sudo apt install`, APT finishes setting up `ros-humble-desktop`:

```text
Setting up ros-humble-ros-core (0.10.0-1jammy...) ...
Setting up ros-humble-ros-base (0.10.0-1jammy...) ...
Setting up ros-humble-desktop (0.10.0-1jammy...) ...
```

---

## Step 5: Source the ROS 2 Humble Environment

ROS 2 installs into `/opt/ros/humble`. Your shell does not see `ros2` commands until you source the **underlay** (the base ROS 2 installation setup script).

Run this in **Terminal 1** from `~`:

```bash
source /opt/ros/humble/setup.bash
```

To avoid typing that command in every new terminal, append it to `~/.bashrc` (your Bash startup file) and reload it:

```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
source ~/.bashrc
```

---

## Step 6: Test with `talker` and `listener`

ROS 2 includes two built-in demo packages: `demo_nodes_cpp` (contains `talker`) and `demo_nodes_py` (contains `listener`).

**Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`):

```bash
ros2 run demo_nodes_cpp talker
```

Open **Terminal 2** (folder: `~`), source ROS 2 Humble, and run `listener`:

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_py listener
```

### Expected Output

**Terminal 1 (`talker`):**

```text
[INFO] [1797914145.008998396] [talker]: Publishing: 'Hello World: 1'
[INFO] [1797914146.008981104] [talker]: Publishing: 'Hello World: 2'
[INFO] [1797914147.009013704] [talker]: Publishing: 'Hello World: 3'
[INFO] [1797914148.009006699] [talker]: Publishing: 'Hello World: 4'
[INFO] [1797914149.008991618] [talker]: Publishing: 'Hello World: 5'
```

**Terminal 2 (`listener`):**

```text
[INFO] [1797914145.027893761] [listener]: I heard: [Hello World: 1]
[INFO] [1797914146.009965548] [listener]: I heard: [Hello World: 2]
[INFO] [1797914147.010093327] [listener]: I heard: [Hello World: 3]
[INFO] [1797914148.010065803] [listener]: I heard: [Hello World: 4]
[INFO] [1797914149.009977816] [listener]: I heard: [Hello World: 5]
```

Press `Ctrl+C` in both terminals to stop the nodes.

---

## Check It Worked

In **Terminal 1** (folder: `~`, sourced: `/opt/ros/humble/setup.bash`), verify `ROS_DISTRO`, `ros2`, and `colcon`:

```bash
echo "$ROS_DISTRO"
ros2 --help | head -n 4
colcon --help | head -n 4
```

You should see:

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
| `E: Unable to locate package ros-humble-desktop` | Universe repo or ROS 2 APT source list was not added, or `apt update` was skipped. | Re-run Steps 2, 3, and `sudo apt update` in Step 4. Confirm you are on Ubuntu 22.04 (`jammy`). |
| `talker` runs, but `listener` prints nothing | Terminals have different `ROS_DOMAIN_ID` values, or firewall blocks local discovery. | Check `echo "$ROS_DOMAIN_ID"` in both terminals (both should be empty or match). See [Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`](09_domain_id.md). |
| Non-UTF-8 locale or encoding errors | Terminal locale is `POSIX` or `C` instead of `UTF-8`. | Re-run Step 1 and verify `locale` prints `UTF-8`. |

---

**Next:** [Lesson 2: Core Publish-Subscribe Concepts](02_concepts.md)

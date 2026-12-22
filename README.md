# ROS 2 Humble Publisher and Subscriber Tutorial (Python)

Build, run, inspect, launch, and isolate Python publishers and subscribers in ROS 2 Humble on Ubuntu 22.04.

![Two terminals side by side showing publisher_node sending "Hello ROS 2" messages on the left and subscriber_node receiving them on the right](docs/images/pubsub_side_by_side.png)

> [!NOTE]
> This tutorial teaches **only** publishers and subscribers in ROS 2 Humble with Python. No prior ROS experience is required.

## Requirements

| Requirement | Version / Detail | Notes |
| :--- | :--- | :--- |
| Operating System | Ubuntu 22.04 (Jammy Jellyfish) | Desktop install or container |
| ROS 2 Distribution | ROS 2 Humble Hawksbill | Installed in [Lesson 1](docs/01_setup.md) |
| Language | Python 3.10 | Basic functions, classes, and imports |
| Terminal Skills | Bash | Basic commands (`cd`, `mkdir`, `ls`) |
| Prior ROS Experience | None | Starts from an empty folder |

## Lessons

Follow the lessons in order to build the package from scratch:

| Lesson | What You Learn | Approx. Time |
| :--- | :--- | :--- |
| [1. Install and Verify ROS 2 Humble](docs/01_setup.md) | Configure locale, install Humble and `colcon`, and test `talker` and `listener`. | ~15 min |
| [2. Core Publish-Subscribe Concepts](docs/02_concepts.md) | Learn what a node, topic, message, publisher, and subscriber are. | ~10 min |
| [3. Create the Workspace and Package](docs/03_workspace_and_package.md) | Create `ros2_ws`, generate `pubsub_tutorial`, and build with `colcon`. | ~10 min |
| [4. Write the Publisher Node](docs/04_publisher.md) | Write, register, build, and run `publisher_node.py` with clean `Ctrl+C` exit. | ~15 min |
| [5. Write the Subscriber Node](docs/05_subscriber.md) | Write `subscriber_node.py` and receive messages from `publisher_node`. | ~10 min |
| [6. Run and Inspect Live Topics](docs/06_run_and_inspect.md) | Inspect topics, rates, and nodes with CLI tools and `rqt_graph`. | ~10 min |
| [7. Start Both Nodes with a Launch File](docs/07_launch_file.md) | Write and install `pubsub.launch.py` to start both nodes with one command. | ~10 min |
| [8. Hands-On Exercises and Solutions](docs/08_exercises.md) | Change the publish rate, topic name, and message type (`Int32`). | ~20 min |
| [9. Isolate Nodes with `ROS_DOMAIN_ID`](docs/09_domain_id.md) | Separate teams on a shared network using `ROS_DOMAIN_ID` and `ROS_LOCALHOST_ONLY`. | ~10 min |
| [Troubleshooting Guide](docs/troubleshooting.md) | Fix setup, build, launch, `Ctrl+C`, and inspection errors. | Reference |

## Quick Start

If ROS 2 Humble and `colcon` are already installed, clone the finished repo into `~/pubsub-finished` and run it in **Terminal 1** (folder: `~`):

```bash
git clone https://github.com/JosiahSK/ros2-humble-pubsub.git ~/pubsub-finished
cd ~/pubsub-finished/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash
ros2 launch pubsub_tutorial pubsub.launch.py
```

Press `Ctrl+C` to stop both nodes cleanly. If you tried Quick Start first, open a new terminal before starting [Lesson 1](docs/01_setup.md) so the `~/pubsub-finished` overlay is not sourced.

You do **not** need to copy anything from `ros2_ws/` to follow the lessons—every lesson gives the complete contents of every file you create or edit.

## Repository Tree

```text
ros2-humble-pubsub/
├── .gitignore
├── LICENSE
├── README.md
├── docs/
│   ├── 01_setup.md
│   ├── 02_concepts.md
│   ├── 03_workspace_and_package.md
│   ├── 04_publisher.md
│   ├── 05_subscriber.md
│   ├── 06_run_and_inspect.md
│   ├── 07_launch_file.md
│   ├── 08_exercises.md
│   ├── 09_domain_id.md
│   ├── troubleshooting.md
│   └── images/
│       ├── colcon_build.png
│       ├── domain_isolation.png
│       ├── exercises_int32.png
│       ├── launch_output.png
│       ├── pubsub_side_by_side.png
│       ├── rqt_graph.png
│       ├── topic_info_hz.png
│       └── workspace_tree.png
└── ros2_ws/
    └── src/
        └── pubsub_tutorial/
            ├── LICENSE
            ├── launch/
            │   └── pubsub.launch.py
            ├── pubsub_tutorial/
            │   ├── __init__.py
            │   ├── publisher_node.py
            │   └── subscriber_node.py
            ├── resource/
            │   └── pubsub_tutorial
            ├── test/
            │   ├── test_copyright.py
            │   ├── test_flake8.py
            │   └── test_pep257.py
            ├── package.xml
            ├── setup.cfg
            └── setup.py
```

## License

Licensed under the MIT License. See [LICENSE](LICENSE).

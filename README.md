# ROS 2 Humble Publisher and Subscriber Tutorial (Python)

Learn how ROS 2 Humble nodes talk to each other using Python publishers and subscribers on Ubuntu 22.04.

## What You Will Build

By the end of these lessons, you will build a complete ROS 2 Python package named `pubsub_tutorial` from an empty folder. It includes:

- **A publisher node** (`publisher_node`) that sends a text message every 0.5 seconds on a topic.
- **A subscriber node** (`subscriber_node`) that listens to that topic and prints every message it receives.
- **A launch file** (`pubsub.launch.py`) that starts both nodes with a single command and exits cleanly on `Ctrl+C`.

This tutorial teaches **only** publishers and subscribers in ROS 2 Humble with Python. It does not cover services, actions, parameters, or C++.

## Requirements

- **Operating System:** Ubuntu 22.04 (Jammy Jellyfish)
- **ROS 2 Version:** ROS 2 Humble Hawksbill (you will install it in Lesson 1)
- **Skills:** Basic Python (functions, classes, imports) and basic Linux terminal commands (`cd`, `mkdir`, `ls`)
- **Prior ROS Experience:** None required

## Lesson Order

Follow the lessons in order from start to finish:

1. [Lesson 1: Install and Verify ROS 2 Humble](docs/01_setup.md) — Install ROS 2 Humble, configure your terminal, and test with `talker` and `listener`.
2. [Lesson 2: Core Publish-Subscribe Concepts](docs/02_concepts.md) — Learn what a node, topic, message, publisher, and subscriber are.
3. [Lesson 3: Create the Workspace and Package](docs/03_workspace_and_package.md) — Set up `ros2_ws`, create the `pubsub_tutorial` Python package, and build it with `colcon`.
4. [Lesson 4: Write the Publisher Node](docs/04_publisher.md) — Write, build, and run your first Python publisher node.
5. [Lesson 5: Write the Subscriber Node](docs/05_subscriber.md) — Write, build, and run a Python subscriber node that listens to your publisher.
6. [Lesson 6: Run and Inspect Live Topics](docs/06_run_and_inspect.md) — Run both nodes across two terminals and inspect them with `ros2 topic` tools and `rqt_graph`.
7. [Lesson 7: Start Both Nodes with a Launch File](docs/07_launch_file.md) — Write and install `pubsub.launch.py` to start both nodes together.
8. [Lesson 8: Hands-On Exercises and Solutions](docs/08_exercises.md) — Change the publish rate, topic name, and message type, with full solutions.
9. [Lesson 9: Isolate Nodes with `ROS_DOMAIN_ID`](docs/09_domain_id.md) — Separate teams on a shared network using `ROS_DOMAIN_ID` and `ROS_LOCALHOST_ONLY`.
- [Troubleshooting Guide](docs/troubleshooting.md) — Common errors and exact fixes if you get stuck at any step.

## Repository Layout

- `docs/` — Step-by-step lessons and troubleshooting guide.
- `ros2_ws/src/pubsub_tutorial/` — The finished ROS 2 package matching the end of [Lesson 7](docs/07_launch_file.md).

You do **not** need to copy code from `ros2_ws/` to complete the tutorial. Every lesson gives the full contents of every file you need to create or edit from scratch.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

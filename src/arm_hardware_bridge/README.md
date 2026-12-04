# Arm Hardware Bridge

## Overview

This package connects the ROS 2 robotic arm simulation to a physical
robotic arm controlled by an Arduino Uno.

The hardware bridge subscribes to the ROS 2 joint trajectory topic,
converts joint positions from radians to servo angles in degrees,
and sends the commands to the Arduino through USB serial communication.

## Hardware Components

- Arduino Uno
- Two servo motors
- External regulated 5V power supply for the servos
- USB cable
- Jumper wires

## Wiring

| Component | Connection |
|---|---|
| Servo 1 signal | Arduino pin 6 |
| Servo 2 signal | Arduino pin 7 |
| Servo power | External 5V supply |
| Servo ground | External supply GND |
| Arduino GND | External supply GND |

**Important:** The Arduino and external power supply must share a
common ground. The external 5V positive connection is not connected
to the Arduino 5V pin.

## Communication Protocol

The Arduino communicates with the ROS 2 bridge through USB serial.

- Serial port: `/dev/ttyACM0`
- Baud rate: `115200`
- Message format: `angle1,angle2\n`

Example:

`90,120`

This commands servo 1 to 90 degrees and servo 2 to 120 degrees.

The Arduino reads each line, separates the two angles, constrains
them to the range 0–180 degrees, and commands the servos.

## ROS 2 Hardware Bridge

The node is implemented in:

`arm_hardware_bridge/serial_bridge.py`

It subscribes to:

`/arm_controller/joint_trajectory`

Message type:

`trajectory_msgs/msg/JointTrajectory`

The bridge uses the final point of each received trajectory and
extracts the positions of `joint1` and `joint2`.

The joint positions are converted from radians to servo angles
using the corresponding URDF joint limits.

The mapping is:

`servo_angle = (joint_position - lower_limit) / (upper_limit - lower_limit) * 180`

The resulting angle is clamped to the range 0–180 degrees.

## Joint-to-Servo Mapping

| ROS joint | Arduino pin | Servo |
|---|---|---|
| joint1 | 6 | Servo 1 |
| joint2 | 7 | Servo 2 |

## Running the Hardware Bridge

1. Connect the Arduino Uno through USB.
2. Make sure the Arduino firmware is uploaded.
3. Close the Arduino IDE Serial Monitor.
4. Source the ROS 2 and workspace environments:

```bash
source /opt/ros/jazzy/setup.bash
source ~/assignment_ws/install/setup.bash
```

## Python Trajectory Publisher

The `trajectory_publisher` node publishes joint trajectories to
`/arm_controller/joint_trajectory`.

It sends commands for all four joints so that the Gazebo controller
accepts the trajectory. The hardware bridge uses joint1 and joint2
to control the two physical servos.

Build the package:

```bash
cd ~/assignment_ws
colcon build --packages-select arm_hardware_bridge
source install/setup.bash

Running the publisher
The trajectory_publisher node sends commands for all four joints to /arm_controller/joint_trajectory.

Run the hardware bridge in one terminal:
ros2 run arm_hardware_bridge serial_bridge


Run the publisher in another terminal:
ros2 run arm_hardware_bridge trajectory_publisher


To command a different pose:
ros2 run arm_hardware_bridge trajectory_publisher --ros-args -p joint1_position:=-0.7 -p joint2_position:=0.7 -p joint3_position:=0.0 -p joint4_position:=0.0


The same trajectory controls Gazebo and RViz2, while the hardware bridge sends the first two joint positions to the Arduino servos.

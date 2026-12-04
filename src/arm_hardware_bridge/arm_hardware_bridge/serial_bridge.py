import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
import serial
import time


class SerialBridge(Node):

    def __init__(self):
        super().__init__('serial_bridge')

        # Connect to Arduino
        self.arduino = serial.Serial(
            '/dev/ttyACM0',
            115200,
            timeout=1
        )

        # Arduino Uno resets when serial connection opens
        time.sleep(2)

        self.get_logger().info('Connected to Arduino!')

        # Joint limits in radians
        self.joint_limits = {
            'joint1': (-3.14, 3.14),
            'joint2': (-1.57, 1.57)
        }

        # Subscribe to the robot trajectory topic
        self.subscription = self.create_subscription(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            self.trajectory_callback,
            10
        )

        self.get_logger().info(
            'Listening to /arm_controller/joint_trajectory'
        )

    def radians_to_servo(self, joint_name, radians):

        lower, upper = self.joint_limits[joint_name]

        # Convert radians into servo degrees
        angle = (radians - lower) / (upper - lower) * 180.0

        # Keep the servo within its safe command range
        angle = max(0, min(180, angle))

        return round(angle)

    def trajectory_callback(self, msg):

        if not msg.points:
            return

        # Use the final trajectory point as the target
        point = msg.points[-1]

        # Match positions to their joint names
        positions = dict(zip(msg.joint_names, point.positions))

        if 'joint1' not in positions or 'joint2' not in positions:
            self.get_logger().warning(
                'Trajectory does not contain both hardware joints'
            )
            return

        angle1 = self.radians_to_servo('joint1', positions['joint1'])
        angle2 = self.radians_to_servo('joint2', positions['joint2'])

        # Send CSV command to Arduino
        command = f'{angle1},{angle2}\n'

        try:
            self.arduino.write(command.encode('utf-8'))

            self.get_logger().info(
                f'Sent to Arduino: {angle1}, {angle2}'
            )

        except serial.SerialException as error:
            self.get_logger().error(f'Serial error: {error}')

    def destroy_node(self):
        if self.arduino.is_open:
            self.arduino.close()

        super().destroy_node()


def main(args=None):

    rclpy.init(args=args)

    node = SerialBridge()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

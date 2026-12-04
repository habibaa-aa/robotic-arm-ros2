import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint


class TrajectoryPublisher(Node):

    def __init__(self):
        super().__init__('trajectory_publisher')

        self.publisher = self.create_publisher(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            10
        )

        self.declare_parameter('joint1_position', 0.5)
        self.declare_parameter('joint2_position', 0.3)
        self.declare_parameter('joint3_position', 0.0)
        self.declare_parameter('joint4_position', 0.0)

        self.timer = self.create_timer(1.0, self.publish_trajectory)

    def publish_trajectory(self):
        msg = JointTrajectory()
        msg.joint_names = ['joint1', 'joint2', 'joint3', 'joint4']

        point = JointTrajectoryPoint()
        point.positions = [
            self.get_parameter('joint1_position').value,
            self.get_parameter('joint2_position').value,
            self.get_parameter('joint3_position').value,
            self.get_parameter('joint4_position').value
        ]
        point.time_from_start.sec = 2

        msg.points = [point]
        self.publisher.publish(msg)

        self.get_logger().info(
            f'Published joint positions: {point.positions}'
        )

        self.timer.cancel()


def main(args=None):
    rclpy.init(args=args)
    node = TrajectoryPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

class MockVLANode(Node):
    def __init__(self):
        super().__init__('mock_vla_node')
        self.pub = self.create_publisher(JointTrajectory, 'vla_trajectory', 10)
        self.timer = self.create_timer(2.0, self.publish_vla)
        self.count = 0
    def publish_vla(self):
        msg = JointTrajectory()
        msg.header.stamp = self.get_clock().now().to_msg()
        p = JointTrajectoryPoint()
        if self.count % 4 == 2:
            p.positions = [float('nan')] * 7
            self.get_logger().info("Sending Poisoned Data (NaN)...")
        elif self.count % 4 == 3:
            p.positions = [99.0] * 7
            self.get_logger().info("Sending Poisoned Data (Limits)...")
        else:
            p.positions = [0.1 * self.count] * 7
            self.get_logger().info(f"Sending Valid Data: {p.positions[0]}")
        msg.points = [p]
        self.pub.publish(msg)
        self.count += 1

def main():
    rclpy.init()
    rclpy.spin(MockVLANode())
    rclpy.shutdown()

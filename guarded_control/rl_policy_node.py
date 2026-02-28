import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray

class RLPolicyNode(Node):
    def __init__(self):
        super().__init__('rl_policy_node')
        self.sub = self.create_subscription(Float64MultiArray, 'rl_command', self.cb, 10)
        self.last_t = self.get_clock().now()
        self.create_timer(0.01, self.watchdog)
    def cb(self, msg):
        self.last_t = self.get_clock().now()
        self.get_logger().info(f"RL Executing Joint 0: {msg.data[0]:.2f}")
    def watchdog(self):
        ms = (self.get_clock().now() - self.last_t).nanoseconds / 1e6
        if ms > 30.0:
            self.get_logger().error(f"STARVATION ALERT: {ms:.1f}ms delay!")

def main():
    rclpy.init()
    rclpy.spin(RLPolicyNode())
    rclpy.shutdown()

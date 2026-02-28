import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
from std_msgs.msg import Float64MultiArray
import numpy as np

class SupervisorNode(Node):
    def __init__(self):
        super().__init__('behavior_tree_node')
        self.sub = self.create_subscription(JointTrajectory, 'vla_trajectory', self.vla_cb, 10)
        self.pub = self.create_publisher(Float64MultiArray, 'rl_command', 10)
        
        # Part 3 State
        self.current_q = np.zeros(7)
        self.target_q = np.zeros(7)
        self.last_msg_time = self.get_clock().now()
        
        # 50Hz Control Loop
        self.timer = self.create_timer(0.02, self.control_loop)

    def vla_cb(self, msg):
        pos = np.array(msg.points[0].positions)
        
        # Validation Guard (Safety Check)
        if np.isnan(pos).any() or np.any(np.abs(pos) > 3.14):
            self.get_logger().warn("GUARD: Rejected Bad VLA Packet!")
            return
        
        self.target_q = pos
        self.last_msg_time = self.get_clock().now()

    def control_loop(self):
        now = self.get_clock().now()
        dt_vla = (now - self.last_msg_time).nanoseconds / 1e9
        
        # ALGORITHM: Exponential Smoothing for 5Hz -> 50Hz Upsampling
        # Handles Latency: If data is stale (>0.5s), alpha drops to 0 (Freeze).
        if dt_vla > 0.5:
            alpha = 0.0  # Safety Fallback: Hold current interpolated position
        else:
            # Alpha 0.2 provides a smooth ramp-up to the 5Hz target over ~5-8 steps
            alpha = 0.2  
            
        # Interpolation Step
        self.current_q = (1 - alpha) * self.current_q + alpha * self.target_q

        msg = Float64MultiArray(data=self.current_q.tolist())
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(SupervisorNode())
    rclpy.shutdown()

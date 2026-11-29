import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class CircleNode(Node):
    def __init__(self):
        super().__init__('circle_node')
        self.declare_parameter('linear_speed', 2.0)
        self.declare_parameter('angular_speed', 1.0)
        self.linear = self.get_parameter('linear_speed').value
        self.angular = self.get_parameter('angular_speed').value
        self.pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.move)

    def move(self):
        msg = Twist()
        msg.linear.x = self.linear
        msg.angular.z = self.angular
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = CircleNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()

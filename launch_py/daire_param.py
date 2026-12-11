import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__('daire_param')
        self.declare_parameter('linear_x', 1.0)
        self.declare_parameter('angular_z', 0.5)
        self.pub = self.create_publisher(
            Twist, '/kt2/turtle1/cmd_vel', 10)
        self.pub1 = self.create_publisher(
            Twist, '/kt1/turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.tick)

    def tick(self):
        msg = Twist()
        msg.linear.x = self.get_parameter('linear_x').value
        msg.angular.z = self.get_parameter('angular_z').value
        self.pub.publish(msg)
        self.pub1.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(DaireParam())
    rclpy.shutdown()


if __name__ == '__main__':
    main()

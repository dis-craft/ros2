import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from example_interfaces.msg import String

class subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')

        self.subscription = self.create_subscription(
            String,
            'my_topic',
            self._listener_callback,
            10
        )
    def _listener_callback(self, msg):
        self.get_logger().info(f"Recieved message: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = None
    try:
        node = subscriber()   
        rclpy.spin(node)

    except (KeyboardInterrupt, ExternalShutdownException):
        print("U pressed ctrl + c")

    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
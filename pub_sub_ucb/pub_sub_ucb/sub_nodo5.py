import rclpy  
from rclpy.node import Node  
from filtered_sensor.msg import FilteredSensor  

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('subscriptor_nodo5')  

        
        self.subscription = self.create_subscription(
            FilteredSensor,          # tipo de mensaje
            '/filtered_sensor',      # tópico
            self.listener_callback,  # callback
            10                       # cola
        )
        self.subscription  

        self.get_logger().info('Nodo 5 preparado: escuchando /filtered_sensor')

    def listener_callback(self, msg: FilteredSensor):
        
        self.get_logger().info(
            'I heard: "%0.2f" (name="%s")' % (msg.sensor_value, msg.name)
        )

def main(args=None):
    rclpy.init(args=args)
    node = MinimalSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

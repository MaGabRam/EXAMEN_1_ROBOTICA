import rclpy  #libreria principal de ros python
import random
from rclpy.node import Node  #se importan los nodos porque tienen distintas  herramientas 

from std_msgs.msg import Float64 # NUMERO




class MinimalPublisher(Node): # clase y heredando

    def __init__(self):  # metodo contructor
        super().__init__('nodo_sensor1') # este es el nombre 
        self.publisher_ = self.create_publisher(Float64, 'sensor_1', 10) # asignar a la varibale publisher, argumentos (tipo de mensaje, nombre de topico, cola de espera ej. 10 dtaos en cola )
        timer_period = 0.5  # seconds este es el itempo de publicacion
        self.timer = self.create_timer(timer_period, self.timer_callback) # callback accion que se ejecuta a traves de un evento y se ejecuta cada 0.5 seg , en embebdbidos se vio con interuppciones
        self.i = 0 # es un contador que se incrementa al publicar

    def timer_callback(self):
        msg = Float64() # instancia del mensaje 
        msg.data = random.uniform(0.0, 10.0) 
        self.publisher_.publish(msg)
        self.get_logger().info(f'/sensor_1 → {msg.data:.1f}')
        self.i += 1 # incrementar contador


def main(args=None): 
    rclpy.init(args=args) # utilizando libreria rcly

    minimal_publisher = MinimalPublisher()

    rclpy.spin(minimal_publisher) # SIEMPRE PONER ESTO PARA QUE SE EJECUTE EL CODIGOOOOOO-------------------------------------------------------------!!!!!!!

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node() # DESTRUIR EL NODO
    rclpy.shutdown() # APAGAR COMUNICACION

if __name__ == '__main__':
    main()
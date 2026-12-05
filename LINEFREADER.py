from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor, ColorSensor

hub = PrimeHub()

motor_a = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motor_b = Motor(Port.B)
color_sensor = ColorSensor(Port.C)

while True:
    error = 70 - color_sensor.reflection()
    correction = 0.1 * error

    motor_a.run(500 - correction * 10)
    motor_b.run(500 + correction * 10)
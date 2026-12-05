from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

from pybricks.pupdevices import Motor
from pybricks.parameters import Port
from pybricks.tools import wait

# Motor conectado al puerto F
motor = Motor(Port.F)

# Mover 5 rotaciones
motor.run_angle(500,40)

# Esperar a que termine
wait(100)
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
#Setup

from line_sensor_pybricks import LineSensorUR
ls = LineSensorUR('B')
inventor_hub = InventorHub()
leftMotor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
rightMotor = Motor(Port.B)
colorDetector = ColorSensor(Port.C)
distanceDetector = UltrasonicSensor(Port.D)
drive_base = DriveBase(left_motor, right_motor, 56, 128)

print(ls.mode_calibrated())
while True:
    if any(inventor_hub.buttons.pressed()):
        ls.calibrate()
    drive_base.drive(100, ls.position())

print("ana and sami")



print("finished :D💗💗💗💗💗")



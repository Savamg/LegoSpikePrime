from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
#Setup
leftMotor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
rightMotor = Motor(Port.B)
colorDetector = ColorSensor(Port.C)
distanceDetector = UltrasonicSensor(Port.D)

print("ana and sami")

drive = DriveBase(leftMotor,rightMotor,56,128)
drive.straight(250,Stop.HOLD,True)#forward
drive.straight(-250,Stop.HOLD,True)#Backwards

drive.turn(90, Stop.HOLD) #turns custom degrees or more
wait(1000) #1 sec wait
drive.turn(-90, Stop.HOLD)

print("finished :D💗💗💗💗💗")



from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# Setup
leftMotor = Motor(Port.A)
rightMotor = Motor(Port.B, Direction.COUNTERCLOCKWISE)

# Initialize drivetrain
drivetrain = DriveBase(
    left_motor,
    right_motor,
    wheel_diameter=56,
    axle_track=120
)
#Function Drive Distance
 def DriveDistance(MP, Distance):
    drivetrain.drive(MP, 0)
    drivetrain.straight(Distance * 10)
    drivetrain.stop()

#Function Spin Turn
def SpineTurn(MP, Angle):
    speed = abs(MP)
    degrees = Angle * 2.86

    if MP < 0:
        drivetrain.turn(-100, degrees)
    else:
        drivetrain.turn(100, degrees)

#Move garra


        
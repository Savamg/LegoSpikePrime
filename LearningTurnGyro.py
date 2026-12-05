Error = Sensor - Target
Correction = Kp * Error

Left Motor = Speed + Correction
Right Motor = Speed - Correction



π = 3.1416

D = Distance between the wheels (track width)
A = Turn angle in degrees
d = Wheel diameter
l = Distance traveled by each wheel

l = (π * D * A) / 360

Motor Degrees = (l * 360) / (π * d)


new code converted

from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Setup
hub = PrimeHub()

motor_a = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motor_b = Motor(Port.B)

drivebase = DriveBase(motor_a, motor_b, 55.7, 117)

# Turn using the gyro
hub.imu.reset_heading(0)

while hub.imu.heading() <= 88:
    motor_a.run(200)
    motor_b.stop()
    wait(10)

drivebase.stop()
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# Setup
leftMotor = Motor(Port.A)
rightMotor = Motor(Port.B, Direction.COUNTERCLOCKWISE)

print("Succesful test")

# P-control settings
Base_Speed = 250
Kp = 1

# Reset encoders
leftMotor.reset_angle(0)
rightMotor.reset_angle(0)

# Main control loop
while True:

    # Update encoder readings
    leftEncoder = leftMotor.angle()
    rightEncoder = rightMotor.angle()

    # Compute error
    error = leftEncoder - rightEncoder

    # Compute correction
    correction = Kp * error

    # Set motor speeds
    leftMotor.run(Base_Speed - correction)
    rightMotor.run(Base_Speed + correction)


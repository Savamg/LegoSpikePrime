from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

# Hub
hub = PrimeHub()

# Motors
right_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
left_motor = Motor(Port.B)

# Turn variables
angleCorrection = 5
angle = 90
Pi = 3.1416
D = 12.5
d = 5.6
L = 0
motorDegrees = 0

# Calculate target motor rotation
L = (Pi * D * (angle - angleCorrection)) / 360
motorDegrees = (L * 360) / (Pi * d)

# Reset motor encoders
right_motor.reset_angle(0)
left_motor.reset_angle(0)

# Start turning in opposite directions
left_motor.run(40)
right_motor.run(-40)

# Wait until average motor rotation reaches motorDegrees
while True:
    left_encoder = abs(left_motor.angle())
    right_encoder = abs(right_motor.angle())

    averageMotorRotation = (left_encoder + right_encoder) / 2

    if averageMotorRotation >= motorDegrees:
        break

    wait(5)

# Stop both motors
left_motor.stop()
right_motor.stop()

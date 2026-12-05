from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

# Hub
hub = PrimeHub()

# Motors
left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)

# Encoder variables
left_encoder = 0
right_encoder = 0

# Turn settings
turn_speed = 300
turn_target = 90

# Main program
while True:

    # Reset encoders
    left_motor.reset_angle(0)
    right_motor.reset_angle(0)

    # Reset encoder values
    left_encoder = 0
    right_encoder = 0

    # Start turning
    left_motor.run(turn_speed)
    right_motor.run(-turn_speed)

    # Turn until average encoder value reaches target
    while (left_encoder + right_encoder) / 2 < turn_target:

        # Read encoder values
        left_encoder = abs(left_motor.angle())
        right_encoder = abs(right_motor.angle())

        wait(5)

    # Stop motors
    left_motor.stop()
    right_motor.stop()

    # Wait before repeating
    wait(5000)
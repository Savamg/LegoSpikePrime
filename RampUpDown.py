from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

# Hub
hub = PrimeHub()

# Motors
left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.B)

# Control variables
left_encoder = 0
right_encoder = 0
correction = 0
error = 0

base_speed = 150
max_speed = 1100
kp = 8

# Maximum-speed hold time in milliseconds
hold_time = 6509

# Reset motor encoders
left_motor.reset_angle(0)
right_motor.reset_angle(0)

# Main program
while True:

    speed = base_speed

    # Reset encoders for this run
    left_motor.reset_angle(0)
    right_motor.reset_angle(0)

    # -------------------------
    # Ramp UP
    # -------------------------
    while speed < max_speed:

        left_encoder = left_motor.angle()
        right_encoder = right_motor.angle()

        error = left_encoder - right_encoder
        correction = kp * error

        left_motor.run(speed - correction)
        right_motor.run(speed + correction)

        speed += 5

        wait(5)

    # -------------------------
    # Hold maximum speed
    # -------------------------
    time = 0

    while time < hold_time:

        # Continuously update encoders
        left_encoder = left_motor.angle()
        right_encoder = right_motor.angle()

        # Continuously calculate error
        error = left_encoder - right_encoder
        correction = kp * error

        # Apply correction at maximum speed
        left_motor.run(max_speed - correction)
        right_motor.run(max_speed + correction)

        # Update elapsed time
        wait(5)
        time += 5

    # -------------------------
    # Ramp DOWN
    # -------------------------
    while speed > base_speed:

        left_encoder = left_motor.angle()
        right_encoder = right_motor.angle()

        error = left_encoder - right_encoder
        correction = kp * error

        left_motor.run(speed - correction)
        right_motor.run(speed + correction)

        speed -= 5

        wait(5)

    # -------------------------
    # Stop and pause
    # -------------------------
    left_motor.stop()
    right_motor.stop()

    wait(10000)
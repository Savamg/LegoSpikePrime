from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Port, Direction
from pybricks.tools import wait

hub = PrimeHub()

left_motor = Motor(Port.A)
right_motor = Motor(Port.B, Direction.COUNTERCLOCKWISE)

target_speed = 300
yaw_target = 0
kp = 1

hub.imu.reset_heading(0)

while True:

    yaw_angle = hub.imu.heading()

    # Calculate error
    error = yaw_target - yaw_angle

    # Calculate correction
    correction = kp * error

    # Apply correction to motor speeds
    left_motor.run(target_speed - correction)
    right_motor.run(target_speed + correction)

    wait(10)



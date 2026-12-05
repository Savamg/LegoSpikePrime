from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait

hub = PrimeHub()

motor_a = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motor_b = Motor(Port.B)
colorsensor_d = ColorSensor(Port.D)

TARGET_REFLECTION = 70
KP = 0.1

START_SPEED = 10
CRUISE_SPEED = 50
RAMP_STEP = 1
SPEED_SCALE = 10

LINE_REFLECTION = 60
JUNCTION_REFLECTION = 40

LOOP_TIME = 10
STOP_AT_JUNCTION = 1

junction_count = 0
speed = START_SPEED
on_junction = False

print("Started")

while True:
    if speed < CRUISE_SPEED:
        speed = min(speed + RAMP_STEP, CRUISE_SPEED)

    reflection = colorsensor_d.reflection()

    if reflection < JUNCTION_REFLECTION:
        if not on_junction:
            junction_count += 1
            on_junction = True
            print("Junction:", junction_count)
        if junction_count >= STOP_AT_JUNCTION:
            break
    elif reflection > LINE_REFLECTION:
        on_junction = False

    error = TARGET_REFLECTION - reflection
    correction = KP * error

    motor_a.run((speed - correction) * SPEED_SCALE)
    motor_b.run((speed + correction) * SPEED_SCALE)

    wait(LOOP_TIME)

while speed > START_SPEED:
    speed = max(speed - RAMP_STEP, START_SPEED)
    error = TARGET_REFLECTION - colorsensor_d.reflection()
    correction = KP * error
    motor_a.run((speed - correction) * SPEED_SCALE)
    motor_b.run((speed + correction) * SPEED_SCALE)
    wait(LOOP_TIME)

motor_a.stop()
motor_b.stop()
print("Stopped")

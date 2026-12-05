from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.tools import wait

# --- Hardware ---
hub = PrimeHub()

motor_a = Motor(Port.A)
motor_b = Motor(Port.B,Direction.COUNTERCLOCKWISE)
colorsensor_d = ColorSensor(Port.D)

# --- Settings ---
TARGET_REFLECTION = 60
KP = 0.1

START_SPEED = 10
CRUISE_SPEED = 85
RAMP_STEP = 1
SPEED_SCALE = 10

LINE_REFLECTION = 60
JUNCTION_REFLECTION = 30

LOOP_TIME = 10

STOP_AT_JUNCTION =  1

# --- Junction Counter ---
junction_count = 0
speed = START_SPEED
on_junction = False

print("Junction counter started")
print("Will stop at junction:", STOP_AT_JUNCTION)

# --- Main Program ---
while True:
    # Ramp up, then maintain cruise speed.
    if speed < CRUISE_SPEED:
        speed = min(speed + RAMP_STEP, CRUISE_SPEED)

    reflection = colorsensor_d.reflection()

    # Count each junction only once.
    if reflection < JUNCTION_REFLECTION:
        if not on_junction:
            junction_count += 1
            on_junction = True
    print("Junction:", junction_count)

    if junction_count >= STOP_AT_JUNCTION:
        print("Target junction reached!")
        break

    elif reflection > LINE_REFLECTION:
        on_junction = False

    # Original left/right steering logic.
    error = TARGET_REFLECTION - reflection
    correction = KP * error

    motor_a.run((speed - correction) * SPEED_SCALE)
    motor_b.run((speed + correction) * SPEED_SCALE)

    wait(LOOP_TIME)

# --- Ramp Down ---
while speed > START_SPEED:
    speed = max(speed - RAMP_STEP, START_SPEED)

    error = TARGET_REFLECTION - colorsensor_d.reflection()
    correction = KP * error

    motor_a.run((speed - correction) * SPEED_SCALE)
    motor_b.run((speed + correction) * SPEED_SCALE)

    wait(LOOP_TIME)

motor_a.stop()
motor_b.stop()

print("Robot stopped at junction", junction_count)

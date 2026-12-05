# LEGO SPIKE Prime | Pybricks Learning Repository

A personal learning notebook for programming LEGO SPIKE Prime with Pybricks.

## Purpose

Keep code examples, experiments, notes, and discoveries organized so each concept can be understood, tested, and improved over time.

## Repository map

| Folder | What belongs here |
|---|---|
| [01_Basics](01_Basics/) | First programs and basic Pybricks setup |
| [02_Motors_and_Movement](02_Motors_and_Movement/) | Motor control, encoders, movement, and turning |
| [03_Sensors](03_Sensors/) | Gyro/IMU and other sensor experiments |
| [04_Line_Following](04_Line_Following/) | Line-reading and line-following approaches |
| [05_Navigation](05_Navigation/) | Junction detection, counting, and navigation |
| [06_Mechanisms](06_Mechanisms/) | Attachments and mechanism motors |
| [07_Experiments](07_Experiments/) | Work in progress and experiments awaiting review |
| [08_Reusable_Functions](08_Reusable_Functions/) | Validated, documented routines ready to reuse |
| [Documentation](Documentation/) | Formula notes, learning log, and experiment template |

## Code index

Short descriptions of what each Python file currently explores. Some files are experiments and may need debugging before they run as expected.

### 01_Basics

- **[Firstprogram.py](01_Basics/Firstprogram.py)** — Sets up the PrimeHub, two drive motors, and sensors; then tests straight driving and 90-degree turns with a DriveBase.

### 02_Motors_and_Movement

- **[EncodersLearning.py](02_Motors_and_Movement/EncodersLearning.py)** — Reads both motor encoders and applies proportional correction to help the robot drive straight.
- **[LearningToTurn.py](02_Motors_and_Movement/LearningToTurn.py)** — Uses wheel diameter, axle distance, and turn angle to calculate the motor rotation needed for an encoder-based turn.
- **[RampUpDown.py](02_Motors_and_Movement/RampUpDown.py)** — Experiments with gradually increasing and decreasing motor speed while using encoder feedback to correct differences between the drive motors.

### 03_Sensors

- **[GyroSensorLearning.py](03_Sensors/GyroSensorLearning.py)** — Uses the hub's IMU heading to calculate a correction intended to keep the robot driving in a straight direction.
- **[LearningTurnGyro.py](03_Sensors/LearningTurnGyro.py)** — Collects turning formulas and tests a gyro-based turn using the hub's heading measurement and a DriveBase.

### 04_Line_Following

- **[FirstprogramLINEFOLLOWER.py](04_Line_Following/FirstprogramLINEFOLLOWER.py)** — Experiments with a line sensor to read line position and steer the robot while following a line.
- **[LINEFREADER.py](04_Line_Following/LINEFREADER.py)** — Uses color-sensor reflection and proportional correction to adjust the speed of each motor while following a line.

### 05_Navigation

- **[JunctionsJP1.py](05_Navigation/JunctionsJP1.py)** — Combines line following, gradual speed increase, and junction counting; the program is configured to stop at a selected junction.
- **[JunctionsLinda1.py](05_Navigation/JunctionsLinda1.py)** — Another junction-counting line follower, with adjustable reflection thresholds, cruise speed, and stopping junction.

### 06_Mechanisms

- **[Garrita.py](06_Mechanisms/Garrita.py)** — Runs a motor connected to Port F through a specified angle, as a basic mechanism test.

### 07_Experiments

- **[December4th.py](07_Experiments/December4th.py)** — A work-in-progress draft for DriveDistance and SpinTurn functions, alongside drivetrain setup.
- **[TestingAbsEncodersRamp.py](07_Experiments/TestingAbsEncodersRamp.py)** — Tests a motor-encoder-based turn by comparing the absolute rotation readings of both drive motors.

## Documentation

- **[Code_Notes_and_Formulas.md](Documentation/Code_Notes_and_Formulas.md)** — Reference notes for control corrections, encoder calculations, wheel geometry, and turning formulas.
- **[Learning_Log.md](Documentation/Learning_Log.md)** — A place to record concepts learned, experiments, observations, and next steps.
- **[Experiment_Template.md](Documentation/Experiment_Template.md)** — A reusable structure for documenting a new test.

## Suggested workflow

1. Choose one concept, such as encoder feedback or gyro turning.
2. Create a small, focused experiment.
3. Record the robot setup, motor and sensor ports, wheel dimensions, and sensor placement.
4. Test it on the robot and write down what actually happened.
5. Document bugs, adjustments, and what was learned.
6. Move a routine into **08_Reusable_Functions** only after testing it and documenting its assumptions.

## Experiment status

- **Learning:** exploring a concept; code may be incomplete.
- **Testing:** implemented but still being validated.
- **Reusable:** tested and documented for reuse after checking the hardware configuration.

## Important notes

The Python files are preserved as learning material; their presence does not mean they are error-free. Before running a program, check its motor and sensor ports, motor directions, wheel dimensions, calibration values, and Pybricks API version. Test changes on the robot before relying on them.


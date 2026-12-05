# LEGO SPIKE Prime | Pybricks Learning Repository

A personal learning notebook and WRO preparation toolkit for programming LEGO SPIKE Prime with Pybricks.

## Goals

- **Learning notebook:** document experiments, concepts, debugging discoveries, and lessons learned.
- **WRO preparation:** develop and validate movement, sensor, navigation, and mechanism routines for future robot programs.

## Repository map

| Folder | What belongs here |
|---|---|
| [01_Basics](01_Basics/) | First programs and basic Pybricks setup |
| [02_Motors_and_Movement](02_Motors_and_Movement/) | Motor control, encoders, movement, and turning |
| [03_Sensors](03_Sensors/) | Gyro/IMU and other sensor experiments |
| [04_Line_Following](04_Line_Following/) | Line-reading and line-following approaches |
| [05_Navigation](05_Navigation/) | Junctions, route decisions, and navigation |
| [06_Mechanisms](06_Mechanisms/) | Attachments and mechanism motors |
| [07_Experiments](07_Experiments/) | Work in progress and experiments awaiting review |
| [08_Reusable_Functions](08_Reusable_Functions/) | Validated, documented routines ready to reuse |
| [Documentation](Documentation/) | Formula notes, learning log, and experiment template |

## Suggested workflow

1. Choose one concept, such as encoder feedback or gyro turning.
2. Create a small, focused experiment.
3. Record the robot setup, ports, wheel dimensions, and sensor placement.
4. Test it on the robot and record the observed behavior.
5. Document bugs, adjustments, and what was learned.
6. Move a routine into **08_Reusable_Functions** only after testing it and documenting its assumptions.

## Experiment status

- **Learning:** exploring a concept; code may be incomplete.
- **Testing:** implemented but still being validated.
- **Reusable:** tested and documented for reuse after checking the hardware configuration.

## Important notes

The Python files are preserved as learning material; their presence does not mean they are error-free or competition-ready. Before using a program, check its motor and sensor ports, motor directions, wheel dimensions, calibration values, and Pybricks API version. Test changes on the robot before relying on them in a WRO run.

See [Documentation/Learning_Log.md](Documentation/Learning_Log.md) to track progress and [Documentation/Experiment_Template.md](Documentation/Experiment_Template.md) to document new tests.

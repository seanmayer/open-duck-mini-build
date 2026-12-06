# Roadmap

This roadmap keeps the build phased so purchases and work stay manageable.

## Current Focus - 2026-12-06

All 14 main servos are assembled and daisy chained, their IDs have been verified, and the physical joint mapping is recorded. Horn centring/alignment was completed before fitting and the cables have slack. The replacement Pi has working OS/SSH access and an existing v2 runtime installation with passing dependency checks. All 14 IDs passed Pi ping/status checks on 2026-11-09 with torque disabled, error status 0, and 7.9–8.0V reported.

The BNO055 is now connected through its STEMMA QT cable. I2C chip identification and Python gravity readings passed, including a response to tilt. Blue/black foot-switch leads are prepared. The immediate tasks are completing and testing those switch connections, recording IMU calibration status, and checking its axis orientation against the runtime. See the [latest results, explanations, and photos](build-log.md#2026-12-06---pi-imu-checks-and-foot-switch-wire-preparation).

## Phase 1 - Workshop And Core Tools

Status: Complete enough to move forward.

Goal: Prepare the tools and consumables needed for 3D printing, mechanical assembly, soldering, and basic electronics work.

Key outputs:

- Core workshop tools purchased.
- Soldering setup ready.
- Mechanical fasteners and heat-set inserts ready.
- Basic wiring consumables ready.
- Phase 1 BOM checklist documented.

## Phase 2 - Source Robot Hardware

Status: In progress.

Goal: Build a reliable shopping list from the official Open Duck Mini BOM, then source parts in sensible batches.

Planned groups:

- Motion: STS3215 serial servos, SG90 servos, and any required servo programming tools.
- Brain: Raspberry Pi Zero 2 W, microSD card, and setup notes.
- Electronics: servo controller, IMU, contact switches, wiring, and connectors.
- Power: cells, battery holder, BMS, regulators, charger board, switch, and connectors.
- Mechanical extras: bearings and any missing fasteners not covered by the starter assortment.

Current progress:

- Foot micro switches have arrived and are being wired. Blue signal and black ground leads with female Pi-header connectors are prepared; switch soldering, continuity checks, and GPIO tests remain.
- Battery charger and 18650 cells have arrived.
- All 14 Feetech STS3215 main servos have arrived, been assigned persistent IDs, centred before horn fitting, and assembled into the robot.
- Two Waveshare serial bus servo driver boards have arrived. One board should be used for the first bench setup; the second can remain as a spare or future second bus.
- The BNO055 IMU is connected to the Pi using its STEMMA QT socket. Chip-ID and live gravity checks passed. Mounting/axis agreement with the runtime and calibration status still need verification.
- SG90 micro servos and 8 x 22 x 7 mm bearings have arrived.
- Two 2S battery holders, a 5V 5A UBEC, XT30 connectors, DC barrel adapters, and red/black wire have arrived.
- The original battery holders did not fit the rear-panel mounting area. A compact replacement holder has arrived, fits the reprinted rear panel, and has now been used in the completed 2S power-pack subassembly.
- One 2S BMS/protection board has been wired into the pack with battery negative, midpoint, battery positive, and protected P+/P- rails verified; remaining BMS boards are spares.
- A DC barrel power adapter, 4K HDMI cable, and GeekPi 40-pin GPIO header kit are ready for later bench setup.
- Loctite 243 is ready for final metal fasteners.
- The main power switch has been installed in the protected negative rail and tested with continuity and switched output checks.
- The USB-C charging board and 5V / 5A UBEC are wired. The UBEC produces approximately 5V when switched on and 0V when switched off; USB-C charging still needs a controlled test.
- The switched raw battery-voltage branch powers the Waveshare controller and complete servo chain; all 14 IDs have now responded to both laptop and Pi status checks. Loaded supply performance remains unverified.
- The replacement Raspberry Pi Zero 2 W has a pre-soldered header after the original header was damaged during soldering/desoldering. The microSD installation, SSH access, runtime dependency check, and read-only controller/servo communication are verified.
- The USB OTG adapter/data cable has arrived and is working between the Pi and Waveshare. The adapter is detected at `/dev/ttyACM0`, with its stable `by-id` path recorded in the build log.
- Remaining robot-specific hardware is tracked in [Hardware Sourcing Tracker](hardware-sourcing.md).

## Phase 3 - Print And Fit Check

Goal: Print the robot parts, clean them up, and check fit before committing expensive electronics to the assembly.

Planned work:

- Download official files from upstream sources.
- Record slicer settings.
- Photograph successful and failed prints.
- Check critical tolerances with calipers.
- Test heat-set insert installation on scrap or non-critical parts.

## Phase 4 - Assembly

Goal: Assemble the robot mechanically and electrically.

Planned work:

- Assign servo IDs before final installation.
- Assemble legs, torso, and head.
- Route wiring neatly.
- Install Raspberry Pi and controller electronics.
- Perform power checks before first boot.

Immediate sequence:

1. Shut down the Pi and disconnect all power before wiring changes. Finish the foot-switch leads and insulation, then confirm each parallel pair opens/releases and closes when either switch is pressed using a multimeter.
2. Connect the tested foot-switch leads and verify the left/right GPIO readings with internal pull-ups enabled. Record IMU calibration status and check forward/sideways tilts against runtime axis conventions without starting the motor runtime.
3. Complete final board mounting, cable dressing, power-source verification, and controlled charging checks. Basic IMU detection/readings have passed; loaded supply testing remains outstanding.
4. Review the recorded joint mapping, runtime reference positions, offsets, limits, and automatic startup behaviour before commanding any movement. The Pi read-only communication checkpoint is already complete.

## Phase 5 - Calibration And First Motion

Goal: Bring the robot up safely and get repeatable baseline movement.

Planned work:

- Verify runtime calibration requirements against the completed pre-assembly horn alignment; do not assume realignment or ID changes are required.
- Pi/controller read-only checks passed on 2026-11-09. Review a supported initial pose before commanding movement. S09's earlier collision remains to be explained; do not repeat assembled midpoint commands as a diagnostic.
- Build on the successful IMU detection/gravity tests by verifying mounting orientation, runtime axis mapping, and calibration status.
- Validate contact switches.
- Run basic pose and balance checks.
- Document first stand and first walk attempts.

## Phase 6 - Software Experiments

Goal: Extend the build beyond the stock assembly once the robot is mechanically stable.

Possible work:

- Runtime setup scripts.
- Calibration helpers.
- Telemetry logging.
- Computer vision experiments.
- Voice or AI interaction experiments.
- Custom behavior demos for portfolio use.

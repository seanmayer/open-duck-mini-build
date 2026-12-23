# open-duck-mini-build

Building an open-source humanoid robot while exploring robotics, embedded systems, and AI.

This repository is my build journal for the Open Duck Mini v2: sourcing parts, printing and assembling the robot, documenting calibration, and eventually experimenting with the software stack.

## Build Preview

Latest build photo (2026-12-23). The Duck is on its stand with the front shell fitted. Walking has begun in TNKR Studio and remains unstable.

![RoboDuck Mini on its stand with the front shell and head fitted](photos/assembly/duck-walking-progress-2026-12-23.jpg)


The main body, leg, neck, and head servo assemblies are complete. These photos follow the build from early servo fitting to the assembled structure:

![Assembly progress](photos/assembly/assembly-progress-0918-2026-09-23.jpeg)

![Assembly progress](photos/assembly/assembly-progress-0920-2026-09-23.jpeg)

![Assembly progress](photos/assembly/assembly-progress-0960-2026-09-27.jpeg)

![Full servo assembly progress](photos/assembly/full-servo-assembly-2026-10-03.jpg)

Replacement Pi checkpoint: the Raspberry Pi Zero 2 W with a pre-soldered GPIO header arrived and was verified over SSH.

![Replacement Raspberry Pi Zero 2 W with pre-soldered header, microSD card, and power connected](photos/hardware/raspberry-pi-zero-2w-presoldered-2026-11-07.jpg)

Servo communication checkpoint (2026-11-09): all 14 servos responded to read-only checks from the Pi through the Waveshare controller. Every servo reported torque disabled, error status 0, and 7.9–8.0V.

![Pi-to-Waveshare servo communication bench setup beside the assembled robot](photos/hardware/pi-servo-communication-checkpoint-2026-11-09.jpg)

Latest checkpoint (2026-12-06): the BNO055 is connected to the Pi. I2C chip identification and live gravity readings passed, including a response to tilt. Blue signal and black ground leads are prepared for the foot switches. The [new build-log entry](docs/build-log.md#2026-12-06---pi-imu-checks-and-foot-switch-wire-preparation) records the commands, results, reasons for each check, and remaining work.

![Raspberry Pi with GPIO leads connected during IMU integration](photos/hardware/raspberry-pi-imu-connections-2026-12-06.jpg)

![Prepared blue signal and black ground leads for the foot switches](photos/hardware/foot-switch-wires-prepared-2026-12-06.jpg)

## Attribution

Open Duck Mini is an open-source robotics project by the original project maintainers at [apirrone/Open_Duck_Mini](https://github.com/apirrone/Open_Duck_Mini). This repository is not a fork of the upstream project and does not duplicate the upstream source files. It is a personal build log, workshop notes, shopping tracker, and place for my own modifications or scripts as the build progresses.

Useful upstream links:

- [Open Duck Mini repository](https://github.com/apirrone/Open_Duck_Mini)
- [Open Duck Mini Runtime](https://github.com/apirrone/Open_Duck_Mini_Runtime)
- [Open Duck Mini v2 project listing](https://robotics.growbotics.ai/projects/hardware/open-duck-mini-v2)

## Current Status

The main body, legs, neck and head servo assemblies are fitted. All 14 main servos have persistent IDs and a recorded joint mapping. The Pi communicates with the Waveshare controller, BNO055 and foot switches. The replacement Pi Zero 2 W has a pre-soldered header after the original header was damaged during soldering.

Physical zero positions were recorded and the servo midpoints calibrated. Supported startup and walking trials followed. TNKR Studio is now connected to the Pi runtime with the custom S01–S14 mapping and saved offsets. Initial walking works but is unstable. Gait tuning and repeatable forward movement remain to be developed.

The Pi stopped during a walk when power was lost. It booted independently on its USB supply. A loose red UBEC lead at the Pi header was subsequently found. Secure the 5 V connection and verify supply performance under load before further walking. A lit Waveshare LED only confirms its own power branch.

The head is slightly damaged and needs reprinting. The current head remains usable for testing. Mechanical fitting of the expression components is next, including the ears and eye/projector parts as available. Camera, audio and lighting integration still need checking. A custom front-shell battery indicator is an optional idea for the end of the build.

See the [latest build log](docs/build-log.md#2026-12-23---first-tnkr-walking-and-shell-progress) for the progress and remaining work.

## Project Progress

Updated: 2026-12-23

| Area | Status |
| --- | --- |
| Printing | Required prints and TPU feet completed. Reprint the damaged head. |
| Hardware | Main motion, power and sensor hardware received. Confirm expression parts and remaining fasteners before ordering. |
| Mechanical assembly | Main servo structure and front shell fitted. Expression components, final cable dressing and head replacement remain. |
| Electronics | Pi, Waveshare, IMU and foot-switch communication checked. Loose Pi power lead found after a power interruption. Verify power under load and charging behaviour. |
| Calibration and walking | Joint mapping and physical zeros recorded. Supported poses and initial TNKR walking tried. Walking is unstable and needs tuning. |
| Software | TNKR Studio and Pi runtime connected. Preserve custom servo IDs and calibration when updating. |

### Next steps

1. Secure the Pi power connection and verify the 5 V rail and battery behaviour under load.
2. Continue supported walking trials and review stability, IMU orientation/calibration, foot contacts and joint limits before longer floor runs.
3. Fit expression components, checking power budgets and wiring for the ears, eyes, projector, audio and camera.
4. Reprint the damaged head when ready and transfer the fitted parts.
5. Leave the optional front-shell battery indicator until the core build is complete.

## Repository Layout

```text
.
├── README.md
├── bom/
│   └── phase-1.csv
├── cad/
│   └── modified-parts/
├── docs/
│   ├── build-log.md
│   ├── phase-1-workshop.md
│   ├── printing-progress.md
│   └── roadmap.md
├── photos/
│   ├── hardware/
│   ├── phase-1-tools/
│   └── printing/
└── scripts/
```

## Documentation

- [Phase 1 Workshop Setup](docs/phase-1-workshop.md)
- [Printing Progress Tracker](docs/printing-progress.md)
- [Build Log](docs/build-log.md)
- [Roadmap](docs/roadmap.md)
- [Hardware Sourcing Tracker](docs/hardware-sourcing.md)
- [Phase 1 BOM Checklist](bom/phase-1.csv)

## Principles

- Keep attribution clear and link back to the upstream project.
- Document the build process honestly, including mistakes and fixes.
- Avoid copying upstream files unless I am intentionally modifying or extending them.
- Keep purchases phased so the project stays manageable.
- Prefer small, useful commits that show the engineering journey.

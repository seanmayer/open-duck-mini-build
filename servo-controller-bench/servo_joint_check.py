#!/usr/bin/env python3
"""Check the assembled Duck's joints one at a time from the Raspberry Pi."""

import argparse
import math
import sys
import time

import serial
from servo_status import read_register

PORT = "/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79014915-if00"
NAMES = (
    "neck_pitch", "right_ankle", "left_ankle", "right_knee", "left_knee",
    "right_hip_pitch", "left_hip_pitch", "left_hip_yaw", "right_hip_roll",
    "right_hip_yaw", "left_hip_roll", "head_yaw", "head_pitch", "head_roll",
)
STEP = math.radians(3)


def write(bus, servo_id, address, data):
    body = [servo_id, len(data) + 3, 3, address, *data]
    bus.reset_input_buffer()
    bus.write(bytes([255, 255, *body, (~sum(body)) & 255]))
    bus.flush()
    reply = bus.read(6)
    if (len(reply) != 6 or reply[:5] != bytes([255, 255, servo_id, 2, 0])
            or sum(reply[2:]) % 256 != 255):
        raise RuntimeError(f"S{servo_id:02d} did not acknowledge write to {address}.")


def goal(bus, servo_id, radians):
    ticks = round(radians * 4096 / math.tau) + 2048
    if not 0 <= ticks <= 4095:
        raise RuntimeError("Target crosses the encoder boundary.")
    # STS3215 acceleration, goal position, goal time and speed (100 ticks/s).
    write(bus, servo_id, 41, [10, ticks & 255, ticks >> 8, 0, 0, 100, 0])


def position(bus, servo_id):
    ticks = read_register(bus, servo_id, 56, 2)
    if ticks > 4095:
        raise RuntimeError(f"Unexpected position {ticks} on S{servo_id:02d}")
    return (ticks - 2048) * math.tau / 4096


def wait_for_goal(bus, servo_id, label, origin, target):
    deadline = time.monotonic() + 1.0
    in_range = 0
    wrong_way = 0
    while True:
        time.sleep(0.08)
        actual = position(bus, servo_id)
        difference = actual - target
        error = math.degrees(math.remainder(difference, math.tau))
        if abs(difference) > math.pi:
            raise RuntimeError(f"{label}: encoder crossed boundary (error {error:+.2f}°).")
        in_range = in_range + 1 if abs(error) <= 2 else 0
        direction = math.copysign(1, target - origin)
        progress = math.degrees(actual - origin) * direction
        wrong_way = wrong_way + 1 if progress < -2 else 0
        if in_range >= 2:
            print(f"  {label}: target {target:+.3f}, measured {actual:+.3f} rad, "
                  f"error {error:+.2f}°", flush=True)
            return actual
        if wrong_way >= 2 or time.monotonic() >= deadline:
            raise RuntimeError(f"{label}: target {target:+.3f}, measured {actual:+.3f} rad, "
                               f"error {error:+.2f}°. Releasing torque.")


def check_joint(bus, servo_id, name):
    start = position(bus, servo_id)
    if name.endswith("hip_roll"):
        # Use an observed clear direction on the assembled hips.
        input("With torque off, gently move this hip a few degrees into free space. "
              "Hold the pose lightly and press Enter (Ctrl-C to stop). ")
        sample = position(bus, servo_id)
        delta = sample - start
        if not STEP <= abs(delta) <= math.radians(15):
            raise RuntimeError("Need a clear 3–15 degree movement without encoder wrap.")
        target = start + math.copysign(STEP, delta)
        input("Return the hip to its starting pose, take your hands clear, then press Enter. ")
        if abs(position(bus, servo_id) - start) > math.radians(1):
            raise RuntimeError("Hip is more than 1 degree from the demonstrated start.")
    else:
        target = start - math.copysign(STEP, start)

    for _ in range(3):
        time.sleep(0.1)
        if abs(position(bus, servo_id) - start) > math.radians(1):
            raise RuntimeError("Joint shifted before power was applied. Let the leg settle.")
    print(f"  start {start:+.3f} rad", flush=True)
    try:
        goal(bus, servo_id, start)
        write(bus, servo_id, 40, [1])
        goal(bus, servo_id, target)
        reached = wait_for_goal(bus, servo_id, "out", start, target)
        goal(bus, servo_id, start)
        wait_for_goal(bus, servo_id, "back", reached, start)
    finally:
        write(bus, servo_id, 40, [0])
        if read_register(bus, servo_id, 40, 1):
            raise RuntimeError("Torque still enabled after release.")



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--move", action="store_true", help="perform the physical checks")
    parser.add_argument("--id", type=int, choices=range(1, 15), help="check just this servo")
    args = parser.parse_args()
    joints = [(i, name) for i, name in enumerate(NAMES, 1) if args.id in (None, i)]
    with serial.Serial(PORT, 1_000_000, timeout=0.3) as bus:
        for servo_id, name in joints:
            torque = read_register(bus, servo_id, 40, 1)
            error = read_register(bus, servo_id, 65, 1)
            print(f"S{servo_id:02d} {name}: torque={torque}, status={error}", flush=True)
            if torque or error:
                raise RuntimeError("Resolve the reported torque or status before moving.")
        if not args.move:
            return
        next_start = time.monotonic() + 5
        for servo_id, name in joints:
            print(f"Next: S{servo_id:02d} {name}. Ctrl-C to stop.", flush=True)
            time.sleep(max(0, next_start - time.monotonic()))
            next_start = time.monotonic() + 5
            check_joint(bus, servo_id, name)
            if read_register(bus, servo_id, 65, 1):
                raise RuntimeError("Servo reported an error after the move.")
            if name.endswith("hip_roll"):
                next_start = time.monotonic() + 5
    print(f"Finished {len(joints)} joint check(s).")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("Stopped by operator.")
    except Exception as exc:
        sys.exit(f"Stopped: {exc}")

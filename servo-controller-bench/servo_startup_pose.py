#!/usr/bin/env python3
"""Preview the Duck's pose, align on a stand, or run a supported walking test."""
import argparse
import json
import math
import signal
import select
import termios
from contextlib import ExitStack
import sys
import time
from pathlib import Path

import serial
from servo_status import read_register
from servo_joint_check import NAMES, write
from servo_calibrate_midpoints import InvalidReadReply, read

sys.path.insert(0, str(Path.home() / "Open_Duck_Mini_Runtime/mini_bdx_runtime"))
from mini_bdx_runtime.duck_config import DuckConfig
from mini_bdx_runtime.rustypot_position_hwi import HWI

PORT = "/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79014915-if00"
CONFIG = Path.home() / "duck_config.json"
MAX_STEP = math.radians(5)

# Stand-only starting angles in degrees relative to each calibrated joint zero.
# These are deliberately narrower than the v2 simulation limits. The model
# cannot account for the stand, cable routing or a particular build's hard stops.
# https://github.com/apirrone/Open_Duck_Playground/blob/main/playground/open_duck_mini_v2/xmls/open_duck_mini_v2.xml
STAND_LIMITS = {
    "left_hip_yaw": (-20, 20), "right_hip_yaw": (-20, 20),
    "left_hip_roll": (-16, 16), "right_hip_roll": (-16, 16),
    "left_hip_pitch": (-60, 20), "right_hip_pitch": (-20, 60),
    "left_knee": (-10, 87), "right_knee": (-10, 87),
    "left_ankle": (-75, 20), "right_ankle": (-75, 20),
    "neck_pitch": (-12, 20), "head_pitch": (-15, 15),
    "head_yaw": (-20, 20), "head_roll": (-15, 15),
}


def plan_entry(name, sid, start, end, offset, stand):
    """Return the nearest point on the original approach and any blocking reason."""
    margin = 80 if name == "neck_pitch" else 57
    low, high = min(2048, end) - margin, max(2048, end) + margin
    if sid in (8, 11):
        low, high = end - 136, end + 136
    entry = max(low, min(start, high))
    if stand:
        minimum, maximum = STAND_LIMITS[name]
        zero = 2048 + offset * 4096 / math.tau
        low = round(zero + minimum * 4096 / 360)
        high = round(zero + maximum * 4096 / 360)
    if not low <= end <= high:
        return entry, f"S{sid:02d} {name}: startup target outside joint limits."
    if not low <= start <= high:
        scale = 360 / 4096
        return entry, (f"S{sid:02d} {name}: {(start-2048)*scale:+.1f}°, "
                       f"allowed {(low-2048)*scale:+.1f}° to {(high-2048)*scale:+.1f}°")
    return entry, None


def inspect(hwi, names, ids, goals, preview=False):
    readings = hwi.io.read_present_position(ids)
    print("Servo  Joint                Now°    Target°    Change°", flush=True)
    issues = []
    blocked = []
    align = []
    for name, sid, now, goal in zip(names, ids, readings, goals, strict=True):
        change = goal - now
        print(f"S{sid:02d}    {name:16} {math.degrees(now):7.1f} "
              f"{math.degrees(goal):9.1f} {math.degrees(change):10.1f}")
        # Compare direct travel: never assume the servo takes a shortcut at wrap.
        if not (-math.pi <= now <= math.pi and -math.pi <= goal < math.pi
                and abs(change) <= MAX_STEP):
            issues.append(name)
        if preview:
            if not (math.isfinite(now) and math.isfinite(goal) and abs(goal) <= math.radians(85)):
                blocked.append(f"S{sid:02d} {name}: invalid reading or target.")
                continue
            start = round(2048 + now * 4096 / math.tau)
            end = round(2048 + goal * 4096 / math.tau)
            entry, reason = plan_entry(name, sid, start, end, hwi.joints_offsets[name], True)
            if reason:
                blocked.append(reason)
            elif entry != start:
                align.append(f"S{sid:02d} {name}")
    if preview:
        if blocked:
            print("Stand approach blocked by angle:\n" + "\n".join(blocked))
        elif align:
            print("Stand approach will first align: " + ", ".join(align))
        else:
            print("All angles within the normal stand approach.")
    return issues


def read_start_position(bus, sid):
    try:
        return read(bus, sid, 56, 2)
    except InvalidReadReply as error:
        print(f"{error}; retrying position read once.", flush=True)
        time.sleep(0.04)
        return read(bus, sid, 56, 2)


def check_crouch_feedback(bus, ids, ends):
    for sid, target in zip(ids, ends, strict=True):
        feedback = read(bus, sid, 56, 10)
        if (feedback >> 72) or abs((feedback & 65535) - target) > 45:
            raise RuntimeError(f"S{sid:02d}: fault or tracking error during crouch hold.")


def finish_floor_hold(bus, ids, last_goal, ends):
    """Ease back to crouch and keep supervising torque until operator release."""
    targets = [int(value) for value in last_goal]
    check_crouch_feedback(bus, ids, targets)
    while targets != ends:
        for index, (sid, end) in enumerate(zip(ids, ends, strict=True)):
            step = max(-5, min(5, end - targets[index]))
            if step:
                targets[index] += step
                write(bus, sid, 42, targets[index].to_bytes(2, "little"))
        time.sleep(0.1)
        check_crouch_feedback(bus, ids, targets)
    print("Holding crouch with torque ON. Support the torso, then type RELEASE "
          "and press Enter (or Ctrl-C).", flush=True)
    while True:
        check_crouch_feedback(bus, ids, ends)
        if select.select([sys.stdin], [], [], 0.1)[0]:
            line = sys.stdin.readline()
            if not line or line.strip().upper() == "RELEASE":
                return
            print("Still holding. Type RELEASE to finish.", flush=True)


def wait_for_floor_ready(bus, ids, ends, feet, cue="STEP"):
    """Maintain the powered crouch while checking feedback and the operator terminal."""
    termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)
    print(f"Support the torso. Type {cue} and press Enter when BOTH feet are down. "
          "Ctrl-C to release. Timeout: 60 seconds.", flush=True)
    deadline = time.monotonic() + 60
    both_since = None
    previous = None
    while time.monotonic() < deadline:
        check_crouch_feedback(bus, ids, ends)
        contacts = tuple(feet.get())
        if contacts != previous:
            print("Left foot:", "down" if contacts[0] else "up",
                  "| Right foot:", "down" if contacts[1] else "up", flush=True)
            previous = contacts
        now = time.monotonic()
        if not all(contacts):
            both_since = None
        elif both_since is None:
            both_since = now
        if select.select([sys.stdin], [], [], 0.05)[0]:
            line = sys.stdin.readline()
            if not line:
                raise RuntimeError("Terminal closed during crouch hold.")
            if (line.strip() == cue and both_since is not None
                    and now - both_since >= 0.5 and all(feet.get())):
                return
            print(f"Waiting: both feet must be down for half a second, then type {cue}.", flush=True)
    raise RuntimeError("Crouch hold timed out. Releasing torque.")


def prepare_stand_policy(cfg, names, stance, stack, floor=False, forward=False):
    """Load the v2 policy and sensors before enabling any servo."""
    import numpy as np
    from mini_bdx_runtime.feet_contacts import FeetContacts
    from mini_bdx_runtime.onnx_infer import OnnxInfer
    from mini_bdx_runtime.poly_reference_motion import PolyReferenceMotion
    from mini_bdx_runtime.raw_imu import Imu
    from mini_bdx_runtime.rl_utils import mujoco_joints_order

    if names != [name for name in mujoco_joints_order if "antenna" not in name]:
        raise SystemExit("Joint order differs from the v2 walking model.")
    model = Path.home() / "BEST_WALK_ONNX_2.onnx"
    if not model.is_file():
        raise SystemExit(f"Walking model missing: {model}")
    scripts = Path.home() / "Open_Duck_Mini_Runtime/scripts"
    ref = PolyReferenceMotion(str(scripts / "polynomial_coefficients.pkl"))
    period = ref.nb_steps_in_period
    if not period or period <= 0:
        raise SystemExit("Invalid walking phase period.")
    policy = OnnxInfer(str(model), awd=True)
    stance = np.array(stance, dtype=float)
    offsets = np.array([cfg.joints_offset[name] for name in names])
    feet = FeetContacts()
    stack.callback(feet.stop)
    imu = Imu(50, upside_down=cfg.imu_upside_down)
    commands = np.zeros(7)  # step in place
    tick_angle = math.tau / 4096

    def infer(obs):
        action = np.asarray(policy.infer(obs.astype(np.float32)))
        if action.shape != (14,) or not np.isfinite(action).all():
            raise RuntimeError("Policy returned an invalid action.")
        return action

    def sensors():
        sample = imu.imu_queue.get(timeout=0.25)
        values = np.asarray([*sample["gyro"], *sample["accelero"]], dtype=float)
        contacts = feet.get()
        if values.shape != (6,) or not np.isfinite(values).all() or len(contacts) != 2:
            raise RuntimeError("Invalid IMU or foot-switch observation.")
        return values, contacts

    sensors()
    infer(np.zeros(101))  # warm the model and check input shape with torque off

    def run(bus, ids, ends):
        if floor:
            if forward:
                print("Forward trial: requested speed ramps to 0.04 m/s.", flush=True)
            wait_for_floor_ready(bus, ids, ends, feet, "FORWARD" if forward else "STEP")
        for _ in range(2):  # discard queued IMU readings from the crouch approach
            sensors()
        centre = np.array(ends)
        last_goal = centre.copy()
        last_pos = None
        previous_time = None
        history = np.zeros((3, 14))
        phase = np.zeros(2)
        frames = 0
        if floor and not all(feet.get()):
            raise RuntimeError("Foot contact lost before first step.")
        print("Starting supported floor trial." if floor else
              "Crouch reached. Starting two-second supported policy test.", flush=True)
        steps = 0
        airborne = None
        previous_landing = None
        candidate = None
        stable_count = 0
        limit = math.radians(8 if floor else 3)
        started = time.monotonic()
        deadline = started + (4 if floor else 2)
        while time.monotonic() < deadline:
            frame_start = time.monotonic()
            ticks = []
            for sid, expected in zip(ids, last_goal):
                # Read contiguous feedback registers 56..65 in one validated reply.
                feedback = read(bus, sid, 56, 10)
                actual = feedback & 0xffff
                status = (feedback >> 72) & 255
                if status or abs(actual - expected) > 45:
                    raise RuntimeError(f"S{sid:02d}: goal {expected}, actual {actual}, status {status}.")
                ticks.append(actual)
            now = time.monotonic()
            pos = (np.array(ticks) - 2048) * tick_angle - offsets
            velocity = np.zeros(14) if last_pos is None else (pos - last_pos) / (now - previous_time)
            previous_time, last_pos = now, pos
            imu_values, contacts = sensors()
            if floor:
                contact_pair = tuple(bool(v) for v in contacts)
                if not any(contact_pair):
                    raise RuntimeError("Both feet lost contact. Releasing torque.")
                stable_count = stable_count + 1 if candidate == contact_pair else 1
                candidate = contact_pair
                if stable_count >= 2:
                    if not all(contact_pair):
                        airborne = contact_pair.index(False)
                    elif airborne is not None:
                        if airborne != previous_landing:
                            steps += 1
                            previous_landing = airborne
                            print(f"Foot-switch landing {steps}/3", flush=True)
                        airborne = None
                        if steps == 3:
                            break
            motor_targets = (last_goal - 2048) * tick_angle - offsets
            if forward:
                commands[0] = 0.04 * min(1.0, (time.monotonic() - started) / 0.5)
            obs = np.concatenate((imu_values, commands, pos - stance, velocity * 0.05,
                                  history.ravel(), motor_targets, contacts, phase))
            action = infer(obs)
            elapsed = time.monotonic() - started
            theta = math.tau * elapsed * 50 * (1 + cfg.phase_frequency_factor_offset) / period
            phase = np.array([math.cos(theta), math.sin(theta)])
            history = np.vstack((action, history[:2]))
            # Bound excursion around crouch and slew per update.
            desired = centre + np.rint(np.clip(action * 0.25, -limit, limit) / tick_angle).astype(int)
            goal = last_goal + np.clip(desired - last_goal, -5, 5)
            if time.monotonic() >= deadline:
                break
            if time.monotonic() - frame_start > 0.20:
                raise RuntimeError("Policy feedback or inference took over 200 ms. Ending trial.")
            # STS sync-write: one goal per ID in one packet; feedback is checked next frame.
            params = [42, 2]
            for sid, target in zip(ids, goal):
                params.extend([sid, int(target) & 255, int(target) >> 8])
            body = [254, len(params) + 2, 131, *params]
            bus.write(bytes([255, 255, *body, (~sum(body)) & 255]))
            bus.flush()
            last_goal = goal
            frames += 1
            time.sleep(max(0, 0.02 - (time.monotonic() - frame_start)))
        if not frames:
            raise RuntimeError("No policy targets sent before timeout.")
        if floor:
            print(f"Floor trial finished: {steps}/3 alternating landings, {frames} updates. "
                  "Returning to crouch.", flush=True)
            finish_floor_hold(bus, ids, last_goal, ends)
        else:
            print(f"Supported policy test finished: {frames} target updates.", flush=True)

    return run


def ramp_to_crouch(names, ids, goals, offsets, after_crouch=None, stand=False):
    with serial.Serial(PORT, 1_000_000, timeout=0.25, write_timeout=0.25, exclusive=True) as bus:
        starts = []
        ends = []
        outside = []
        entry_targets = []
        for name, sid, goal in zip(names, ids, goals, strict=True):
            if NAMES[sid - 1] != name or not math.isfinite(goal) or abs(goal) > math.radians(85):
                raise SystemExit(f"Unexpected mapping or startup target for {name}.")
            if read(bus, sid, 40, 1) or read(bus, sid, 65, 1):
                raise SystemExit(f"S{sid:02d}: torque already enabled or fault reported.")
            start = read_start_position(bus, sid)
            end = round(2048 + goal * 4096 / math.tau)
            entry, reason = plan_entry(name, sid, start, end, offsets[name], stand)
            entry_targets.append(entry)
            if reason:
                outside.append(reason)
            starts.append(start)
            ends.append(end)

        if outside:
            raise SystemExit("Crouch blocked before torque enable:\n" + "\n".join(outside))

        def check(expected, tolerance):
            errors = []
            for name, sid, target in zip(names, ids, expected, strict=True):
                actual = read(bus, sid, 56, 2)
                status = read(bus, sid, 65, 1)
                errors.append(abs(actual - target))
                if errors[-1] > tolerance or status:
                    raise RuntimeError(f"S{sid:02d} {name}: goal {target}, actual {actual}, status {status}.")

            return errors

        enabled = []
        try:
            for sid, start in zip(ids, starts, strict=True):
                if abs(read_start_position(bus, sid) - start) > 12:
                    raise RuntimeError(f"S{sid:02d}: shifted before torque enable.")
                write(bus, sid, 42, start.to_bytes(2, "little"))
                if read(bus, sid, 42, 2) != start:
                    raise RuntimeError(f"S{sid:02d}: starting goal readback mismatch.")
                enabled.append(sid)
                write(bus, sid, 40, [1])
                if read(bus, sid, 40, 1) != 1:
                    raise RuntimeError(f"S{sid:02d}: torque enable not confirmed.")
            if starts != entry_targets:
                check(starts, 23)
                for sid, name, start, entry in zip(ids, names, starts, entry_targets, strict=True):
                    if start != entry:
                        print(f"Stand alignment S{sid:02d} {name}: "
                              f"{(start-2048)*360/4096:+.1f}° to "
                              f"{(entry-2048)*360/4096:+.1f}°", flush=True)
            while starts != entry_targets:
                for index, (sid, target) in enumerate(zip(ids, entry_targets, strict=True)):
                    change = max(-5, min(5, target - starts[index]))
                    if change:
                        starts[index] += change
                        write(bus, sid, 42, starts[index].to_bytes(2, "little"))
                time.sleep(0.2)
                check(starts, 23)
            for hip_id in (11, 8):
                index = ids.index(hip_id)
                current_goal, end = starts[index], ends[index]
                print(f"Aligning S{hip_id:02d} {names[index]}: "
                      f"{(current_goal-2048)*360/4096:+.1f}° to "
                      f"{(end-2048)*360/4096:+.1f}°", flush=True)
                while current_goal != end:
                    current_goal += max(-5, min(5, end - current_goal))
                    write(bus, hip_id, 42, current_goal.to_bytes(2, "little"))
                    starts[index] = current_goal
                    time.sleep(0.2)
                    check(starts, 23 if stand else 45)
                    actual = read(bus, hip_id, 56, 2)
                    if abs(actual - current_goal) > 17:
                        raise RuntimeError(f"S{hip_id:02d}: hip alignment lagged; "
                                           f"goal {current_goal}, actual {actual}.")
            steps = max(1, math.ceil(max(abs(b-a) for a, b in zip(starts, ends)) / 11))
            for step in range(1, steps + 1):
                targets = [round(a + (b-a) * step / steps) for a, b in zip(starts, ends)]
                for sid, target in zip(ids, targets, strict=True):
                    write(bus, sid, 42, target.to_bytes(2, "little"))
                time.sleep(0.2)
                check(targets, 23 if stand else 45)
                if step % 10 == 0:
                    print(f"Crouch approach {step}/{steps}", flush=True)
            if stand:
                # Keep commanding the final crouch while any small residual error settles.
                # Require a full stable interval across all joints before policy handoff.
                stable_since = None
                deadline = time.monotonic() + 5
                while True:
                    errors = check(ends, 45)
                    now = time.monotonic()
                    if max(errors) <= 12:  # about one degree
                        if stable_since is None:
                            stable_since = now
                        elif now - stable_since >= 1:
                            print("All 14 joints settled in the startup crouch.", flush=True)
                            break
                    else:
                        stable_since = None
                    if now >= deadline:
                        worst = errors.index(max(errors))
                        raise RuntimeError(f"Crouch did not settle; largest current error: "
                                           f"S{ids[worst]:02d} {names[worst]} "
                                           f"{errors[worst] * 360 / 4096:.1f} degrees.")
                    time.sleep(0.1)
            else:
                for _ in range(5):
                    time.sleep(0.2)
                    check(ends, 23)
                print("Startup crouch reached; one-second hold finished.", flush=True)
            if after_crouch is not None:
                after_crouch(bus, ids, ends)
        finally:
            uncertain = []
            for sid in reversed(enabled):
                try:
                    write(bus, sid, 40, [0])
                    if read(bus, sid, 40, 1):
                        uncertain.append(sid)
                except Exception:
                    uncertain.append(sid)
            if uncertain:
                raise RuntimeError(f"Switch servo power off. Release unconfirmed: {uncertain}")
            if enabled:
                print("Torque off confirmed for all engaged servos.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--crouch", action="store_true", help="auto-align on the stand, crouch, then release")
    modes.add_argument("--hold", action="store_true", help="request a brief supported hold")
    modes.add_argument("--stand-walk", action="store_true", help="auto-align, crouch and run the policy briefly on the stand")
    modes.add_argument("--floor-walk", action="store_true", help="supported crouch, live contact check, then short step-in-place trial")
    modes.add_argument("--floor-forward", action="store_true", help="supported short forward walking trial")
    args = parser.parse_args()
    floor = args.floor_walk or args.floor_forward
    if floor and not sys.stdin.isatty():
        parser.error("Floor trials require an interactive terminal.")
    cfg = DuckConfig(config_json_path=str(CONFIG), ignore_default=True)
    hwi = HWI(cfg, usb_port=PORT)
    names = list(hwi.joints)
    ids = list(hwi.joints.values())
    if (len(ids) != 14 or set(ids) != set(range(1, 15))
            or any(NAMES[sid - 1] != name for name, sid in hwi.joints.items())):
        raise SystemExit("Unexpected servo ID map.")
    joint_offsets = hwi.joints_offsets
    if any(n not in joint_offsets or not math.isfinite(joint_offsets[n]) for n in names):
        raise SystemExit("Invalid runtime joint offset.")
    goals = [hwi.init_pos[n] + hwi.joints_offsets[n] for n in names]
    if args.crouch or args.stand_walk or floor:
        if not CONFIG.is_file():
            raise SystemExit("Missing calibrated duck_config.json.")
        offsets = json.loads(CONFIG.read_text()).get("joints_offsets", {})
        if any(n not in offsets or not math.isfinite(offsets[n])
               or abs(offsets[n]) > math.radians(5)
               or not math.isclose(offsets[n], joint_offsets[n], abs_tol=1e-7) for n in names):
            raise SystemExit("This approach expects the verified hardware midpoints and small software offsets.")
        stance = [hwi.init_pos[name] for name in names]
        del hwi
        with ExitStack() as stack:
            policy_run = None

            def interrupt(signum, frame):
                raise KeyboardInterrupt

            for sig in (signal.SIGHUP, signal.SIGTERM):
                old_handler = signal.signal(sig, interrupt)
                stack.callback(signal.signal, sig, old_handler)
            if args.stand_walk or floor:
                policy_run = prepare_stand_policy(cfg, names, stance, stack, floor=floor, forward=args.floor_forward)
            if not floor:
                print("Stand auto-alignment active. Support the torso with both feet clear.", flush=True)
            print("Starting supported crouch in 5 seconds. Keep clear; Ctrl-C to stop.", flush=True)
            time.sleep(5)
            ramp_to_crouch(names, ids, goals, joint_offsets, policy_run, stand=not floor)
        return
    issues = inspect(hwi, names, ids, goals, preview=not args.hold)
    if issues:
        print("Outside the 5° direct --hold range: " + ", ".join(issues))
    if not args.hold:
        print("Preview complete. No motor commands sent.")
        return
    if issues or not CONFIG.is_file():
        raise SystemExit("Hold blocked: check the physical pose and calibrated offsets.")
    offsets = json.loads(CONFIG.read_text()).get("joints_offsets", {})
    if not all(n in offsets for n in names):
        raise SystemExit("Hold blocked: the config must specify all 14 joint offsets.")
    if input("Duck supported, legs clear, calibrated offsets verified? Type HOLD: ") != "HOLD":
        return
    # Release the HWI serial handle before the bench register reader opens it.
    del hwi
    with serial.Serial(PORT, 1_000_000, timeout=0.3) as bus:
        for sid in ids:
            if read_register(bus, sid, 40, 1) or read_register(bus, sid, 65, 1):
                raise SystemExit(f"S{sid:02d} has torque enabled or an error. Stopping.")
    hwi = HWI(cfg, usb_port=PORT)
    if inspect(hwi, names, ids, goals):
        raise SystemExit("Pose changed. No movement commanded.")
    try:
        hwi.io.write_goal_position(ids, goals)
        hwi.io.enable_torque(ids)
        for _ in range(5):
            time.sleep(0.2)
            actual = hwi.io.read_present_position(ids)
            for sid, goal, now in zip(ids, goals, actual, strict=True):
                if not abs(now - goal) <= MAX_STEP:
                    raise RuntimeError(f"S{sid:02d} left the hold range.")
        print("One-second hold finished.")
    finally:
        hwi.io.disable_torque(ids)
        print("Torque release command sent.", flush=True)


if __name__ == "__main__":
    main()

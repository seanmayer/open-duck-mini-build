"""Record the current physical zero as the midpoint on each remaining STS3215."""
import argparse
import json
import time
from pathlib import Path

import serial
from servo_joint_check import NAMES, PORT, write

ZEROS = Path.home() / "servo-zero-observations.json"
LOG = Path.home() / "servo-midpoint-progress.json"
TOL = 23  # roughly two degrees


def delta(a, b):
    return (a - b + 2048) % 4096 - 2048


def save(log):
    tmp = LOG.with_suffix(".tmp")
    tmp.write_text(json.dumps(log, indent=2) + "\n")
    tmp.replace(LOG)


class InvalidReadReply(RuntimeError):
    """No complete, valid packet from the requested servo."""


def read(bus, sid, addr, size):
    body = [sid, 4, 2, addr, size]
    bus.reset_input_buffer()
    bus.write(bytes([255, 255, *body, (~sum(body)) & 255]))
    bus.flush()
    packet = bus.read(size + 6)
    if (len(packet) != size + 6 or packet[:4] != bytes([255, 255, sid, size + 2])
            or sum(packet[2:]) % 256 != 255):
        detail = packet.hex(" ") if packet else "timeout (no bytes)"
        raise InvalidReadReply(f"S{sid:02d} register {addr}: invalid reply: {detail}")
    if packet[4]:
        raise RuntimeError(f"S{sid:02d} register {addr}: servo reported error 0x{packet[4]:02x}.")
    return int.from_bytes(packet[5:-1], "little")


def position(bus, sid):
    torque = read(bus, sid, 40, 1)
    status = read(bus, sid, 65, 1)
    pos = read(bus, sid, 56, 2)
    if torque or status or pos > 4095:
        raise RuntimeError(f"S{sid:02d}: torque={torque}, status={status}, position={pos}.")
    return pos


def check_pose(bus, sid, reference):
    offsets = []
    for _ in range(4):
        pos = position(bus, sid)
        offsets.append(delta(pos, reference))
        time.sleep(0.05)
    stable = max(offsets) - min(offsets) <= 6
    aligned = max(map(abs, offsets)) <= TOL
    print(f"S{sid:02d}: expected {reference}, measured {pos}, "
          f"difference {offsets[-1]:+d} ticks", flush=True)
    return pos, stable and aligned


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--apply", action="store_true", help="calibrate interactively")
    modes.add_argument("--apply-all", action="store_true",
                       help="check the stand pose, then calibrate all pending joints")
    modes.add_argument("--verify-all", action="store_true",
                       help="verify all midpoints with the robot held at physical zero")
    modes.add_argument("--verify", action="store_true", help="read back each physical zero")
    args = parser.parse_args()
    zeros = json.loads(ZEROS.read_text())
    if any(type(zeros.get(n)) is not int or not 0 <= zeros[n] < 4096 for n in NAMES):
        raise SystemExit(f"Missing or invalid original reading in {ZEROS}")
    log = json.loads(LOG.read_text()) if LOG.exists() else {}
    with serial.Serial(PORT, 1_000_000, timeout=0.3, write_timeout=1, exclusive=True) as bus:
        for sid, name in enumerate(NAMES, 1):
            pos = position(bus, sid)
            print(f"S{sid:02d} {name:16} original={zeros[name]:4} live={pos:4}  "
                  f"{'S12 reference' if sid == 12 else log.get(name, {}).get('state', 'pending')}")
        if args.verify_all or args.apply_all:
            failures = []
            for sid, name in enumerate(NAMES, 1):
                state = log.get(name, {}).get("state")
                if args.apply_all and state == "pending verification":
                    raise SystemExit(f"S{sid:02d}: interrupted write. Use --apply to resolve it.")
                expected = 2048 if args.verify_all or sid == 12 or state == "verified" else zeros[name]
                _, ok = check_pose(bus, sid, expected)
                if not ok:
                    failures.append(f"S{sid:02d} {name}")
            if failures:
                raise SystemExit("No midpoints written. Check the pose of: " + ", ".join(failures))
            if args.verify_all:
                print("All 14 physical zeros checked.")
                return
        if args.verify:
            for sid, name in enumerate(NAMES, 1):
                input(f"Place {name} at its physical zero and press Enter: ")
                pos = position(bus, sid)
                print(f"S{sid:02d}: {pos} ticks")
                if abs(pos - 2048) > TOL:
                    raise SystemExit("Outside midpoint tolerance. Verify pose and calibration.")
            print("All 14 physical zeros checked.")
            return
        if not (args.apply or args.apply_all):
            return
        if abs(position(bus, 12) - 2048) > TOL:
            raise SystemExit("S12 must read near 2048 with the head facing forwards after power cycling.")
        for sid, name in enumerate(NAMES, 1):
            state = log.get(name, {}).get("state")
            if sid == 12 or state == "verified":
                continue
            tag = f"S{sid:02d}"
            if state == "pending verification":
                print(f"{tag}: previous write may have completed. Check before retrying.")
                input(f"Align {name} at its original physical zero and press Enter: ")
                pos = position(bus, sid)
                if abs(pos - 2048) <= TOL:
                    log[name].update(state="verified", after=pos)
                    save(log)
                    continue
                if abs(delta(pos, zeros[name])) > TOL:
                    raise SystemExit(f"{tag}: ambiguous reading {pos}. Stopped.")
            while True:
                reply = tag if args.apply_all else input(
                    f"{tag} {name}: align and hold at physical zero. "
                    f"Type {tag} to save, Enter to reread, or q to quit: ").strip()
                if reply.lower() == "q":
                    return
                before, ok = check_pose(bus, sid, zeros[name])
                if reply != tag:
                    continue
                if not ok:
                    if args.apply_all:
                        raise SystemExit(f"{tag}: pose shifted. Stopped; earlier results saved.")
                    print("Position is outside tolerance or moving. Reposition and retry.")
                    continue
                break
            log[name] = dict(state="pending verification", id=sid, before=before)
            save(log)
            try:
                write(bus, sid, 40, [128])
                time.sleep(0.3)
            finally:
                write(bus, sid, 40, [0])
            pos = position(bus, sid)
            if abs(pos - 2048) > TOL:
                raise SystemExit(f"{tag}: readback {pos}, expected near 2048. Stopped.")
            log[name].update(state="verified", after=pos)
            save(log)
            print(f"{tag}: midpoint {pos}, torque off, status clear.")
        print("All 13 recorded. After a power cycle in the same zero pose, run --verify-all.")


if __name__ == "__main__":
    main()

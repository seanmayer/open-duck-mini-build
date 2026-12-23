"""Record physical zero observations. This script only reads servo registers."""
import argparse
import json
import statistics
import time
from pathlib import Path

import serial
from servo_joint_check import NAMES, PORT
from servo_status import read_register

RECORD = Path.home() / "servo-zero-observations.json"


def report(records):
    for sid, name in enumerate(NAMES, 1):
        if name not in records:
            print(f"S{sid:02d} {name:16} pending")
            continue
        ticks = records[name]
        degrees = (ticks - 2048) * 360 / 4096
        edge = min(ticks, 4096 - ticks) * 360 / 4096
        print(f"S{sid:02d} {name:16} {ticks:4} ticks  {degrees:+7.2f} deg"
              f"  ({edge:.1f} deg from wrap)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--id", type=int, choices=range(1, 15), help="capture or replace one joint")
    modes.add_argument("--show", action="store_true", help="print observations saved so far")
    args = parser.parse_args()
    records = json.loads(RECORD.read_text()) if RECORD.exists() else {}
    if args.show:
        report(records)
        return
    with serial.Serial(PORT, 1_000_000, timeout=0.3) as bus:
        for sid in range(1, 15):
            if read_register(bus, sid, 40, 1) or read_register(bus, sid, 65, 1):
                raise SystemExit(f"S{sid:02d} has torque enabled or reports an error.")
        for sid, name in enumerate(NAMES, 1):
            if (args.id and sid != args.id) or (args.id is None and name in records):
                continue
            reply = input(f"S{sid:02d} {name}: align this joint with the zero-pose photo. "
                          "Enter to record, s to skip, q to finish: ").strip().lower()
            if reply == "q":
                break
            if reply:
                continue
            samples = []
            for _ in range(7):
                samples.append(read_register(bus, sid, 56, 2))
                time.sleep(0.08)
            if any(not 0 <= n < 4096 for n in samples):
                raise SystemExit("Invalid encoder reading.")
            # Unwrap relative to the first reading so 4095 and 0 stay adjacent.
            relative = [(n - samples[0] + 2048) % 4096 - 2048 for n in samples]
            if max(relative) - min(relative) > 12:
                print("Joint moved during capture. Skipped; rerun to record.")
                continue
            ticks = (samples[0] + int(statistics.median(relative))) % 4096
            records[name] = ticks
            tmp = RECORD.with_suffix(".tmp")
            tmp.write_text(json.dumps(records, indent=2) + "\n")
            tmp.replace(RECORD)
            print(f"Saved S{sid:02d} at {ticks} ticks.")
    report(records)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Read left and right Open Duck Mini foot contact switches."""

import time

from mini_bdx_runtime.feet_contacts import FeetContacts


def main():
    feet = FeetContacts()
    previous = None
    try:
        while True:
            left, right = feet.get()
            state = (left, right)
            if state != previous:
                left_text = "pressed" if left else "released"
                right_text = "pressed" if right else "released"
                print(f"LEFT: {left_text} | RIGHT: {right_text}", flush=True)
                previous = state
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        feet.stop()


if __name__ == "__main__":
    main()

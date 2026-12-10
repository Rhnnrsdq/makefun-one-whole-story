"""One Line, One Whole Story: writes one line to /output/entry.txt."""

import os
import sys

LINE = (
    "The night he moved out she paid a locksmith triple, slept nine hours for "
    "the first time in years, and at dawn, out of pure habit, hid the new key "
    "under the mat where he'd always find it."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One egg, one seriously upgraded breakfast: writes the entry text."""
import os

ENTRY = (
    "Fry one egg in foaming brown butter till the edges lace crisp, "
    "spoon the nutty butter over its jammy yolk, add flaky salt and "
    "lemon: rich, bright, shattering."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

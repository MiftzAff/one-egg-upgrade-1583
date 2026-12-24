#!/usr/bin/env python3
"""Writes the single judged line to /output/entry.txt."""
import os
TEXT = 'Fry one egg in chili crisp until the edges lace and crisp, then spoon the hot oil over the jammy yolk: crunchy, silky, gently fiery, done in three minutes.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

"""Funniest Robot Vacuum Dating Bio: one line, a robot vacuum's dating bio.

Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Deterministic:
same line on every run, no input, no clock, no randomness.
"""
import os

LINE = "6 feet tall if you count the charging dock. I suck, literally, and my love language is bumping into your ankles at 3 a.m."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

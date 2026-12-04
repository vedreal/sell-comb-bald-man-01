#!/usr/bin/env python3
"""Sell a comb to a bald man in one line (make.fun entry).

Writes the chosen sales line to /output/entry.txt: a dead-straight
de-icer pitch to a snowman, 84 characters, inside the 199 limit.
Deterministic: same output on every run, no network, no randomness.
"""
import os

LINE = "De-icer spray, $7, melts frost in seconds, for the snowman guarding your front lawn."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(LINE) <= 199, "line must be 1-199 characters (gate)"
assert LINE.strip(), "line must not be only whitespace (gate)"
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

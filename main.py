#!/usr/bin/env python3
"""The Pale Verdict -- Name the Final Boss.

Writes a single final-boss name, exactly 16 characters, to entry.txt.

Freshness anchor (drand):
    round 6694455, 2026-12-03T02:24:36Z
    randomness 27e2a13aed1215e382dea9c51e8e0a1d0261de1c1a87e3b9070f6fb7801c8e9c

The name:
    "Verdict" is the final judgement -- finality, fitting for the last boss.
    "Pale" is pallid -- a shade of death and menace. Spoken aloud it
    sounds weighty. Three words, easy to remember, fresh, and not a
    remix of overused fantasy / sci-fi name parts.

Deterministic: every run produces byte-identical output. No randomness,
no clock, no network input. The output directory can be overridden with
the MAKEFUN_OUTPUT_DIR environment variable (default /output) for local
testing.

Permission rules (learned the hard way -- a 422 EPERM once rejected a
submission): NEVER chmod the output directory itself. A newly created
subdirectory inside it is chmodded 0755 right after creation, wrapped in
try/except OSError. Files written are chmodded 0644, also wrapped in
try/except OSError. Nothing outside the output directory is chmodded.
"""

import os

BOSS_NAME = "The Pale Verdict"
OUTPUT_FILE = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    path = os.path.join(output_dir, OUTPUT_FILE)
    # No trailing newline: entry.txt stays exactly the 16-character name.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

"""UNDELIVERED — a one-line game pitch for make.fun.

Writes /output/entry.txt with a single 1-140 character pitch line:
the game's name, its hook, and a concrete moment of play.
The pitch is 138 characters. Deterministic: the same bytes on every run.
"""

import os

PITCH = (
    "UNDELIVERED: you deliver mail to the dead \u2014 each letter lets a ghost "
    "finish the sentence it died mid-saying, if you can find who it's for."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be one line"
    assert PITCH.strip() == PITCH, "pitch must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

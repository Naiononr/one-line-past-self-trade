#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

make.fun bounty entry: u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966

Writes exactly one line - the warning to my past self moments before a
specific trade - to /output/entry.txt (falling back to ./output/entry.txt).

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os

LINE = (
    "Don't open that 50x ETH long at 2am \u2014 you're not buying the dip, "
    "you're the exit liquidity, and by sunrise your $4,200 is $37 and your "
    "group chat has already screenshotted the liquidation."
)

MAX_CHARS = 280


def self_check(line: str) -> None:
    """Enforce the kit gate before writing anything."""
    assert isinstance(line, str) and line.strip(), "line must be non-blank"
    assert line == line.strip(), "line must have no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert line.endswith("."), "line must end with a period"
    assert line.count(".") == 1, "line must be exactly one sentence"


def main() -> None:
    self_check(LINE)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline: the file holds exactly the line
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()

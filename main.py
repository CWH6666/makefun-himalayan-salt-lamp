"""Himalayan Salt Lamp

I considered Last Will and Moon Shots. The salt lamp won for the instant
image of a dying phone watching a pink rock get the only outlet.

Revision note: I cut the lamp's name from the line and let the phone
call it "a rock" to show how personally it took the decision.
"""

import os
from pathlib import Path


ENTRY = "You unplugged me at 12% so a rock could glow."
assert 0 < len(ENTRY) < 160, f"Entry must be 1–159 characters long. Got {len(ENTRY)}."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} characters. The rock is fully charged.")


if __name__ == "__main__":
    main()

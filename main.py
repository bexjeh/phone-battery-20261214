"""Last-words emitter for the phone-battery one-liner bounty."""

import os
from pathlib import Path

# The verdict stays one deadpan scene: pocket, flashlight, warm leg, then
# the three-percent search for battery tips that arrives a day too late.
BATTERY_VERDICT = (
    "You carried me at full brightness in your pocket since breakfast, "
    "flashlight on, warming your leg \u2014 and at three percent, "
    "you're googling 'battery tips'."
)


def emit_verdict() -> Path:
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    destination_dir.mkdir(parents=True, exist_ok=True)
    verdict_file = destination_dir / "entry.txt"
    verdict_file.write_text(BATTERY_VERDICT + "\n", encoding="utf-8")
    return verdict_file


if __name__ == "__main__":
    emit_verdict()

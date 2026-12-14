#!/usr/bin/env python3
"""The funniest excuse for oversleeping, 120 characters at most."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I snoozed my 6:47 alarm 11 times and woke up after "
    "my own wedding rehearsal. The bride sent photos."
)
MAX_CHARS = 120


def store() -> Path:
    targets = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        targets.append(Path(configured))
    targets.extend([Path("/output"), Path("output")])
    error = None
    for folder in targets:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return target
        except OSError as exc:
            error = exc
    raise error


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= MAX_CHARS
    assert "11 times" in ENTRY
    assert ENTRY.endswith("The bride sent photos.")
    assert "6:47 alarm" in ENTRY
    store()
    print(ENTRY)


if __name__ == "__main__":
    main()

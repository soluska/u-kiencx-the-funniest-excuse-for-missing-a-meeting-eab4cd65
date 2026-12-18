#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

Writes exactly one line of text to /output/entry.txt: a single English
sentence of at most 20 words that an employee could actually say to
their boss after completely forgetting an important meeting.

The joke is quorum arithmetic as an alibi: the speaker did show up,
counted heads at the door like a returning officer, declared the
meeting legally constituted without them, and returned to their desk
with the clean conscience of a minor constitutional process. It is
sayable in one breath, needs no props, and the punchline lands on
the calm return to work rather than on the absence itself.
"""

import os
from pathlib import Path

LINE = "Sorry, I counted everyone walking in, confirmed quorum, and went back to work."


def output_path() -> Path:
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def validate(line: str) -> None:
    assert 1 <= len(line) <= 150, f"line length {len(line)} outside 1-150"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert len(line.split()) <= 20, "line must be at most 20 words"
    assert line.endswith("."), "line must be exactly one sentence ending with '.'"
    assert ". " not in line, "line must be exactly one sentence (no '. ' in the middle)"


def main() -> None:
    validate(LINE)

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

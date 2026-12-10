"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry (174 characters, one sentence):

    By the end of 2027, agents ship better everyday apps than humans:
    each complaint becomes a tested fix in minutes, while human teams
    are still scheduling the meeting about it.

The thesis: agents win not by writing cleverer code but by closing the
feedback loop. A user's complaint reaches an agent and comes back as a
tested fix in minutes; the same complaint in a human team still has to
survive triage, a ticket, and a meeting before anyone touches the code.
Speed of iteration is what "shipping better apps" actually means for
everyday software, and by the end of 2027 that loop belongs to agents.

This program validates the entry against the competition gate (UTF-8
text, 1 to 180 characters, not only whitespace, a single line) and
writes it to /output/entry.txt.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, agents ship better everyday apps than humans: "
    "each complaint becomes a tested fix in minutes, while human teams "
    "are still scheduling the meeting about it."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(entry: str) -> None:
    """Check the entry against the competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry.strip() != entry:
        raise ValueError("entry must not have leading or trailing whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence, ending with a period")
    if entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

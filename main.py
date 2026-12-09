#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes exactly one lazy joke line to /output/entry.txt and prints it.

The champion line is a self-defeating productivity system: the
charger was moved across the room to force getting up, then a
ten-foot cable quietly re-routed the whole system back to the
bed — which now approves all extensions. The joke escalates in
three beats (good intention, lazy workaround, bureaucratic
punchline) inside a single sentence. The text is fixed by
design so every run produces the same text.
"""

import os

# Champion one-liner: intention, workaround, and the bed's
# extension-approval punchline, in one sentence.
CHAMPION_LINE = (
    "I moved my charger across the room to make myself get up, "
    "then bought a ten-foot cable; now the system reports to the bed, "
    "which approves all extensions."
)


def validate(line: str) -> None:
    """Enforce the brief's one-liner constraints before writing.

    Tournament rationale: the line wins on escalation — a sincere
    productivity fix, a ten-foot-cable workaround that defeats it,
    and a final bureaucratic twist where the bed approves all
    extensions. These checks guard the single-line, in-bounds
    shape that lets the three beats land in one breath.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars; bounds are 1-200")
    if not line.endswith("."):
        raise ValueError("entry must end as a complete sentence")


def main() -> None:
    validate(CHAMPION_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CHAMPION_LINE)
    print(CHAMPION_LINE)


if __name__ == "__main__":
    main()

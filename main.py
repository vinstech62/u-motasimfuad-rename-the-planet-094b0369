"""Rename the Planet.

Writes one funny new name for a planet, plus the why, in a single line
to /output/entry.txt. Deterministic: the same single line, every run.

The joke: Venus is the hottest planet, it spins backwards, and one
Venusian day lasts longer than one Venusian year -- so renaming it
"The Ex" earns its name from Venus's own traits, not from a pun.
"""

import os

ENTRY = (
    "Rename Venus 'The Ex' \u2014 the hottest in the solar system, "
    "spins backwards, and a day with her lasts longer than her year."
)


def main() -> None:
    # Guard the gate: one line, 1-200 characters, never only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read-back verification: the file on disk must be exactly the entry
    # we intended, one line, 1-200 characters. Fail loudly otherwise.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()

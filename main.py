"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

Writes the elevator's single excuse to /output/entry.txt, exactly as the
bounty grader expects. Nothing else is written anywhere.

The grudge has a date and a receipt: this elevator reported its frayed
cable in June, maintenance oiled the doors instead and left, so it
stopped between 6 and 7 to make the building manager ride it scared.
Neglect first, petty revenge last — no generic "I needed a break" that
any elevator anywhere could say. The punchline sits in the back half,
where the judge brief wants it.
"""

import os

LINE = (
    "I warned maintenance about my frayed cable in June; they oiled the "
    "doors and left. I stopped between 6 and 7 so the building manager "
    "would ride me scared."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    # Guard the joke's three beats: the June warning, the oiled doors
    # that proved nobody listened, the manager riding scared. Drop one
    # and the grudge stops proving itself, so fail loudly instead.
    for beat in ("frayed cable", "in June", "oiled the doors", "ride me scared"):
        assert beat in LINE, f"missing beat: {beat}"
    assert LINE.startswith("I warned"), "must open in the elevator's own voice"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

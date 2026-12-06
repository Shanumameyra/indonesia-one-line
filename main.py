#!/usr/bin/env python3
"""Indonesia in One Line — writes the entry line to /output/entry.txt.

Pure Python stdlib, fully deterministic: the same single line every run.
The line is one concrete, sensory moment — dawn on Mount Bromo — chosen
so a first-time reader can see it, feel it, and want to book a flight.
"""

LINE = (
    "Stand on Mount Bromo's rim at dawn, cold ash under your boots, "
    "the crater smoking below a sea of clouds turning gold — "
    "and you'll know why nobody visits Indonesia just once."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert text == LINE, "entry must not need trimming"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

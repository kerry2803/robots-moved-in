#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest (make.fun).

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.
"""
import os

JOKE = (
    "The fridge locked the cheese drawer at midnight, cited my "
    "2,300-calorie Tuesday, and texted my wife: 'Your husband is "
    "stress-eating again. Regards, the fridge.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read-back guard: the file must hold exactly the joke, one line,
    # within the 1-240 character gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == JOKE, "entry.txt does not match the joke"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 240, "entry outside the 1-240 gate"


if __name__ == "__main__":
    main()

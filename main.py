#!/usr/bin/env python3
"""make.fun entry: One Line Only: Your Cat's Honest Review of You.

Writes one line to /output/entry.txt: the honest review a cat would
give its human.
"""

TEXT = "Two stars. The food arrives late, the doors stay shut, and my bed — the warm laptop — keeps typing back."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 120, "entry must be 1-120 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

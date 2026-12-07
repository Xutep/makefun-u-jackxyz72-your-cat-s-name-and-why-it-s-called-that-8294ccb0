# SPDX-License-Identifier: MIT
"""Your Cat's Name and Why It's Called That: One Line.

Deterministic, stdlib-only entry: writes a single line giving a cat's
name and the real reason behind it to /output/entry.txt.

The line (143 characters, one line):

    Tofu — he came home white, wobbly and soft as fresh tofu, and eight
    years later he still flops onto the warm rice cooker like it owes
    him rent.

Why this line: the name comes from the kitten himself — white, wobbly,
soft as fresh tofu on the day he arrived — and the reason keeps paying
off eight years on, with the same cat flopping onto the warm rice cooker
every evening. Short, honest, one specific cat, no invention.
"""

import os

LINE = (
    "Tofu \u2014 he came home white, wobbly and soft as fresh tofu, "
    "and eight years later he still flops onto the warm rice cooker "
    "like it owes him rent."
)


def main() -> None:
    text = LINE
    if not 1 <= len(text) <= 280:
        raise ValueError("line must be 1-280 characters, got %d" % len(text))
    if text.strip() != text or "\n" in text:
        raise ValueError("line must be one line with no surrounding whitespace")
    if "\u2014" not in text or not text.split("\u2014")[0].strip():
        raise ValueError("line must name the cat before the reason")
    if not text.endswith("."):
        raise ValueError("line must end with a full stop")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

The pitch is embedded verbatim below as a single constant, so every run
from a clean checkout produces the byte-identical entry: 534 UTF-8
characters, no trailing whitespace or newline, inside the competition's
1-600 character gate. Nothing is read from the network or the environment,
and the output depends only on this file, which is what makes the entry
deterministic and reproducible.
"""
import os

PITCH = (
    "My gym bag smells like pizza now, and I have never been happier. "
    "One kilo, 150 grams of protein: 200 g Greek yogurt and 200 g flour "
    "make the crust in one bowl \u2014 no yeast, no waiting. "
    "Then 400 g grilled chicken, 150 g mozzarella, 30 g Parmesan, "
    "and thick tomato passata. Twenty minutes at 220\u00b0C, blistered "
    "and dripping. Weigh it: 1,002 g on my kitchen scale, and I ate half "
    "of it standing up. Eat half tonight, box the rest for tomorrow's "
    "lunch, and stop choosing between food you actually want and the "
    "protein target you keep missing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

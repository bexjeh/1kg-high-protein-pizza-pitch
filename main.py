#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

The pitch is embedded verbatim below as a single constant, so every run
from a clean checkout produces the byte-identical entry: 508 UTF-8
characters, no trailing whitespace or newline, inside the competition's
1-600 character gate. Nothing is read from the network or the environment,
and the output depends only on this file, which is what makes the entry
deterministic and reproducible.
"""
import os

PITCH = (
    "One kilo of pizza. 150 grams of protein. No compromise. "
    "A Greek-yogurt dough (250g yogurt, 200g flour) bakes crisp and chewy "
    "in a home oven, then 220g of garlicky grilled chicken, 130g of bubbling "
    "mozzarella and 30g of salty Parmesan pile onto rich tomato passata. "
    "That's 150g of protein in a whole kilo of real pizza \u2014 every slice "
    "pulls, every bite tastes like Friday night, not a diet. "
    "Shop-bought ingredients, one tray, 25 minutes at 220\u00b0C. "
    "Bake it tonight and tell me a salad ever made you this happy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

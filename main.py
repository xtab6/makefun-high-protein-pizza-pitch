#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes one short pitch (1-600 chars) for the 1 kg high-protein pizza
recipe to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input files, no secrets.
"""

import os

PITCH = (
    "One kilo of pizza. 128 grams of protein. And not a chalky "
    "compromise \u2014 a real pizza that eats like Friday night and counts "
    "like meal prep.\n"
    "\n"
    "The trick is the base: 250 g Greek yogurt kneaded with 250 g "
    "self-raising flour into a dough that bakes crisp at the edges and "
    "chewy in the middle. On it, 120 g tomato passata, 150 g "
    "reduced-fat mozzarella bubbling, and 150 g charred chicken "
    "breast, finished with peppers and mushrooms.\n"
    "\n"
    "Fifteen minutes at 220°C in your home oven, then slice in four. "
    "Thirty-two grams of protein a slice \u2014 a whole kilo of pizza, and "
    "the only thing missing is the guilt."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

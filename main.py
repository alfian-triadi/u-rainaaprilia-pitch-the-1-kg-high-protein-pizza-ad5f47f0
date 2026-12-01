#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

Deterministic, stdlib only, no network, no reads outside this repo.
"""

import os

PITCH = (
    "One kilo, 120 grams of protein — this is pizza that eats like a cheat meal "
    "and fuels like a meal prep. The crust is a Greek-yogurt dough: 300 g flour, "
    "250 g Greek yogurt, a pinch of salt — soft inside, golden and chewy at the "
    "edges, no yeast, no waiting. Garlic tomato sauce with oregano, 150 g "
    "low-fat mozzarella melted into long pulls, and 250 g grilled chicken "
    "breast with smoked paprika. Bake at 220°C for 14 minutes in a home oven "
    "until the cheese bubbles. Every slice is juicy, cheesy, and genuinely "
    "high-protein — no compromise, just pizza."
)


def main() -> None:
    # Gate self-check (RULES.txt): UTF-8 text of 1 to 600 characters,
    # not only white space.
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch length {len(text)} outside 1-600"
    assert text, "pitch must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

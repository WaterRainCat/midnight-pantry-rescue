#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card.

Writes one structured recipe card (600-950 chars) to $OUTPUT_PATH,
defaulting to /output/entry.txt, then reads it back and validates it.
Standard library only.
"""

import os
import sys

CARD = """\
MIDNIGHT CHILI-PEANUT NOODLES (1 bowl, 10 min)
Silky, spicy, salty-sweet: no shop, no chopping.

You need
- 100g dried spaghetti or instant noodles
- Sauce: 2 Tbsp peanut butter, 1 Tbsp soy sauce, 2 tsp rice vinegar,
  1 tsp sugar, 1 tsp chili crisp/flakes, 1/2 tsp garlic powder,
  1 tsp sesame oil
- Optional: 1/2 tin tuna or a handful of frozen peas

Method
1. Boil noodles in salted water till just tender, 1 min shy of packet
   time. Save 120ml (1/2 cup) cooking water, then drain.
2. Meanwhile whisk sauce in your serving bowl; thick and split
   is normal.
3. Add noodles plus 60ml cooking water. Toss 30 sec, adding water
   1 Tbsp at a time till glossy and clinging, not pooling.
4. Fold in tuna/peas (heat thaws peas). Taste: vinegar=bright,
   soy=salt, chili=heat. Eat now.

Pro tip: never cook peanut butter in the pan; it seizes and turns
greasy. Hot noodle water, added gradually off the heat, makes it silky.
"""


def main() -> int:
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)

    with open(out, "r", encoding="utf-8") as f:
        text = f.read()
    n = len(text)
    assert text == CARD, "read-back mismatch"
    assert text.strip(), "entry is only whitespace"
    assert 1 <= n <= 1000, f"entry is {n} chars, gate allows 1-1000"
    assert n <= 950, f"entry is {n} chars, brief asks for at most 950"
    print(f"wrote {out}: {n} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

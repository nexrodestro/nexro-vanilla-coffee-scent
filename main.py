#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe entry deterministically."""
import os
import sys

ENTRY = """Luxury Vanilla-Coffee Room Scent (simmer pot)
Ingredients: 750 ml water, 2 tbsp whole coffee beans (lightly cracked), 1/2 vanilla pod (split, seeds scraped in), 1 cinnamon stick, 1 tbsp brown sugar, 2 strips orange peel, 2 cardamom pods (cracked), 1 pinch salt.
Method: Add everything to a small pan. Bring to a bare simmer, then lowest heat with lid ajar for 45-60 minutes, topping up with hot water as needed; never let it boil dry or leave it unattended.
Scent: warm espresso softened by vanilla and caramel, lifted by orange and spice - a boutique-hotel cafe. Room scent only; do not apply to skin.
"""


def main() -> None:
    # Gate guard: the competition accepts 1-800 characters; fail loudly
    # rather than emit an entry the sealed scorer would refuse.
    body = ENTRY.rstrip("\n")
    if not 1 <= len(body) <= 800:
        raise SystemExit(f"entry is {len(body)} chars, outside the 1-800 gate")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    try:
        sys.stdout.write(ENTRY)
    except BrokenPipeError:
        # The file is the deliverable; a closed stdout pipe is not an error.
        pass


if __name__ == "__main__":
    main()

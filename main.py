"""Midnight Toast entry: writes the gochujang honey-butter toast recipe
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and echoes it to
stdout. Deterministic, stdlib only, no network."""

import os
import sys

RECIPE = """Seoul After Midnight: Gochujang Honey-Butter Toast

1 thick slice milk bread; 2 tbsp soft salted butter; 1 tsp gochujang; 2 tsp runny honey; 1 tsp sesame seeds.

1. Mash the butter, gochujang and honey into a smooth, glossy, sunset-red paste.
2. Spread the paste thickly over both sides of the bread, all the way to the edges.
3. Fry in a dry pan over medium heat, about 2 minutes a side, until lacquered and crisp, with caramel-dark edges.
4. Rest 1 minute, shower with sesame, and eat it hot, right at the counter: shattering crust, pillowy middle, sweet fire in every bite.
"""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    sys.stdout.write(RECIPE)


if __name__ == "__main__":
    main()

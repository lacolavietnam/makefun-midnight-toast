"""Midnight Toast entry: writes the hot-honey brown-butter toast recipe
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic,
stdlib only, no network."""

import os

RECIPE = """Midnight Hot-Honey Brown-Butter Toast

1 thick slice white sandwich bread; 1 tbsp salted butter; 1 tsp honey; a pinch of chilli flakes; a pinch of flaky sea salt.

1. Toast the bread in a dry pan over medium heat until golden and crisp, about 2 minutes a side.
2. Melt the butter in the same pan until it foams and smells nutty, about 30 seconds - don't let it burn.
3. Drizzle the honey over the hot toast, then spoon the brown butter on top.
4. Scatter the chilli flakes and flaky salt. Eat at once: sweet heat, salty crunch, butter still crackling.
"""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

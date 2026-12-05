"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty. It keeps a single
line of text, checks the line fits inside the bounty's length limit,
and writes it out as UTF-8 with no trailing newline. It needs nothing
beyond the Python standard library, so it runs wherever python3 is installed.
"""

import os

LINE = "Eggy Oat Power Bowl — 10 min, ~32g protein, ~$3.50. Ingredients: 2 eggs, 40g oats, 150g Greek yogurt, 1 slice bread, 1 tbsp peanut butter, salt. 1. Whisk eggs with salt; scramble in an oiled pan on medium heat, 2 min. 2. Toast the bread; spread peanut butter. 3. Stir oats into the yogurt. 4. Plate eggs on toast, yogurt-oats on the side. 5. Eat while hot — protein now, dishes later. Tip: frozen spinach in the eggs adds iron for free."

MAX_LEN = 1000


def main():
    """Check the line length, then write it to /output/entry.txt."""
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

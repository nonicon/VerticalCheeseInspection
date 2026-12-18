"""VerticalCheeseInspection: a single sentence about the midnight fridge.

Writes the single-sentence entry to entry.txt in the output directory
(OUTPUT_DIR when set, otherwise /output), as the program/v1 harness
expects. Standard library only; no network access.
"""

import os

LINE = (
    "At midnight I ate three slices of cheese standing in front of the "
    "open fridge, because food eaten vertically isn't a meal \u2014 it's "
    "a quality-control inspection, and the cheese passed."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

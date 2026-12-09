"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the review a cat would write about its human's
life choices -- to /output/entry.txt. Standard library only, deterministic:
every run writes exactly the same bytes.
"""

import os

LINE = (
    "One star: he works fourteen hours a day to afford the food I refuse, "
    "the bed I ignore, and the vet I bite \u2014 then wonders why I would "
    "not re-adopt him."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

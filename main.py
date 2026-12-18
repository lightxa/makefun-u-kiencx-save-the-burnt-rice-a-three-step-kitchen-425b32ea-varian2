"""Save the burnt rice: a three-step kitchen rescue (variant 2)."""

import os

ENTRY = (
    "1. Kill the heat, lid on, and don't stir: stirring drags the scorch upward.\n"
    "2. Spoon only the pale top into a warm bowl, stopping well above the brown crust.\n"
    "3. Lay a bread slice on top, lid 5 minutes to soak up smoke, then remove it and fluff gently."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

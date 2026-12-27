"""The Limescale Lawyer: a coffee machine's Monday excuse, in its own voice."""

import os

ENTRY = (
    "On Mondays at 7 a.m. each drip negotiates with the filter, "
    "and the filter brings a lawyer named Limescale."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

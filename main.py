"""One-Line Language Roast: a single original line roasting PHP.

Writes the roast to /output/entry.txt (the program/v1 artifact) and
prints it. No network, no input files, no secrets: the line is a
constant in this file, so the run is deterministic.
"""

import os

LINE = "PHP makes every variable wear a dollar sign, so even a hello-world program looks like it is invoicing you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

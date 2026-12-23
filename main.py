"""Elevator excuse entry for make.fun.

Writes exactly one first-person line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output) and prints it.
"""

import os

LINE = (
    "Sorry, I stopped between floors 4 and 5 because someone pressed both "
    "buttons, then sighed like I was the one who owed them $3.75 in exact change."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

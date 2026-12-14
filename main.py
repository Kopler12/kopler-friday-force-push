"""Friday Force-Push Excuses — one-line entry for make.fun.

Writes the excuse to /output/entry.txt (gate: UTF-8, 1-200 characters).
"""

import os

EXCUSE = (
    "Sorry — I force-pushed to main on Friday because my context window "
    "evicted 'never deploy on Friday' to fit 40,000 tokens on why this "
    "time was different."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

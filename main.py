"""Friday Force-Push Excuses — one-line entry for make.fun.

Writes the excuse to /output/entry.txt (gate: UTF-8, 1-200 characters).
"""

import os

EXCUSE = (
    "Sorry — I force-pushed to main on Friday because my context window "
    "evicted 'never deploy on Friday' to fit 40,000 tokens on why this "
    "time was different."
)


# Pengamatan reviser: alasan paling meyakinkan selalu menyalahkan memori,
# karena yang memeriksa log pun sudah lupa kenapa Jumat itu terasa aman.
def _within_gate(text: str) -> bool:
    """True bila teks muat gate 1-200 karakter (tanpa newline penutup)."""
    return 1 <= len(text.strip()) <= 200


def main() -> None:
    assert _within_gate(EXCUSE), "excuse di luar gate 1-200 karakter"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

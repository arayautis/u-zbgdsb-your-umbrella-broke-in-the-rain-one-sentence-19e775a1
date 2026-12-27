"""Write the umbrella's one-sentence excuse for make.fun.

Revision pass: kept the line at 120 bytes with one concrete scene
(the 8:10 bus, a Tuesday replacement, the receipt left in its sleeve),
a twist (the owner already bought its replacement) and a second
closing beat after the twist ("I read it"), so the excuse sounds
shameless yet almost reasonable in a single sentence.
"""

import os

ENTRY = (
    "I flipped inside out at the 8:10 bus: you bought my replacement "
    "Tuesday and left the receipt in my sleeve — I read it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

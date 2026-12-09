"""The sharpest ETH call for the next trading day.

ETH is sliding — down about 13% on the week — and every bounce has
been capped by the $1,467 double rejection, so the call is down,
targeting a break of the $1,400 shelf. The catalyst is that rejection
itself, a specific checkable level, and the call is only wrong if ETH
closes above $1,467.20. One direction, one catalyst, one exact
invalidation level, written out to the entry file when this script runs.
"""

import os

TEXT = "ETH falls tomorrow as the $1,467 double rejection caps every bounce and sellers target the $1,400 shelf. Call dies if ETH closes above $1,467.20."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

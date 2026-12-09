"""ETH tomorrow — the sharpest price call wins.

The call is short because a tradable call has to be: ETH is sliding,
down roughly 13% on the week, and every bounce keeps dying at the same
ceiling — the $1,467 double rejection. That rejected level is the whole
catalyst: sellers keep defending it, so the call is for the slide to
continue toward the $1,400 shelf below. There is no hedge and no second
direction; the call lives or dies on one checkable number, a daily close
above $1,467.20, which is exactly the level that would prove it wrong.

The winning call lives in ENTRY below. write_entry() checks its length
against the competition gate (1-240 characters) and refuses to emit an
over-long or empty text, then writes it to /output/entry.txt.

Note the two prices do different jobs: $1,467 is the rejected ceiling that
drives the direction, $1,400 is the target shelf below, and $1,467.20 is
the exact invalidation — one number, one close, no range or approximation.
"""

from pathlib import Path

ENTRY = "ETH falls tomorrow as the $1,467 double rejection caps every bounce and sellers target the $1,400 shelf. Call dies if ETH closes above $1,467.20."

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = Path("/output/entry.txt")


def check_length(text: str) -> int:
    """Return the character count, raising if the text breaks the gate."""
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise ValueError(
            f"Entry is {count} characters, outside the gate of "
            f"{MIN_CHARS}-{MAX_CHARS} characters."
        )
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    return count


def write_entry() -> int:
    """Validate the winning call and write it to the output file."""
    count = check_length(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {count} characters to {OUTPUT_PATH}")
    return count


if __name__ == "__main__":
    write_entry()

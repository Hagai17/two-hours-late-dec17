"""Write one flustered text to the boss after oversleeping by two hours.

The excuse is one concrete scene rather than a stock alarm story:
waking on the sofa, already dressed with keys in hand, as if sleep
interrupted an escape -- followed by the only facts the boss needs,
two hours late and leaving now.
"""

import os
from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 180

MESSAGE = (
    "Sorry boss, just woke on the sofa fully dressed, keys in hand, "
    "like I fell asleep mid-escape. Two hours late, leaving now!"
)


def check(message: str) -> str:
    """Return the message unchanged, refusing anything over the limits."""
    if not 1 <= len(message) <= MAX_CHARS:
        raise ValueError(f"message must be 1-{MAX_CHARS} characters")
    if len(message.split()) > MAX_WORDS:
        raise ValueError(f"message must be at most {MAX_WORDS} words")
    return message


def main() -> None:
    """Write the excuse to ENTRY_OUTPUT, or /output/entry.txt by default."""
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(check(MESSAGE), encoding="utf-8")


if __name__ == "__main__":
    main()

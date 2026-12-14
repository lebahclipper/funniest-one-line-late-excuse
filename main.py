"""Write a one-line late excuse for the make.fun bounty gate."""

import os
from pathlib import Path

# The joke: the alarm still works, it just works for the parrot now.
# One clause, one image, and a motive ("for the applause") that lands last.
ENTRY = (
    "Sorry I'm late — my neighbour's parrot learned my alarm tone, "
    "so now I only wake up when it wants an audience."
)


def validate(text: str) -> str:
    """Return the trimmed line, rejecting anything the gate would refuse."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"entry is {len(cleaned)} chars; gate allows 1-160")
    if cleaned.count(".") + cleaned.count("!") + cleaned.count("?") > 1:
        raise ValueError("entry must stay a single sentence")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

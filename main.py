"""Printer Excuse Open entry: why it dies at the worst moment.

Writes the excuse to ``/output/entry.txt`` (or ``$OUTPUT_DIR``) after
validating it against the bounty gate.
"""

import os
from pathlib import Path

# One spoken breath, a fresh angle, punchline last.
EXCUSE = (
    "The printer saw my deadline, printed one perfect test page to prove "
    "it could, then retired on the spot like a tiny paper union leader."
)
LIMIT = 160  # gate: 1-160 UTF-8 characters, one line
__all__ = ["EXCUSE", "LIMIT", "entry_text", "save"]


def entry_text() -> str:
    """Return the excuse after checking it fits the gate exactly."""
    text = EXCUSE.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    save(entry_text())

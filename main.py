"""The Printer Excuse Open

Writes exactly one line (134 characters, limit 160) to /output/entry.txt as UTF-8.
"""

import os

LINE = "The printer saw my deadline, printed one perfect test page to prove it could, then retired on the spot like a tiny paper union leader."
MAX_CHARS = 160


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()

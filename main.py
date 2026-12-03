"""One-line office joke, at most 200 characters.

The gag: a 'focus hour' does not stop anyone ignoring messages,
it just makes the ignoring official — complete with a calendar
invite as documentary proof that it was deliberate.
"""

import os
from pathlib import Path

MAX_CHARS = 200

SETUP = "Our office added a 'focus hour,' so now I ignore messages professionally"
PUNCHLINE = "with a calendar invite proving I meant it."


def joke() -> str:
    line = f"{SETUP}, {PUNCHLINE}"
    # One line only, and inside the 200-character limit.
    assert "\n" not in line
    if len(line) > MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = joke()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

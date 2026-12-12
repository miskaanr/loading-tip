"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip (a single sentence of at most 25 words,
1-160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), no trailing newline, mode 0644. Standard library
only, fully deterministic.
"""

import os
import sys

TIP = (
    "Tip: When toilet paper hits four rolls, restock; the last sheet "
    "at midnight is a boss fight with no save point."
)

MAX_WORDS = 25
MAX_CHARS = 160


def validate(tip: str) -> bool:
    """Return True only if the tip is one sentence within the limits."""
    if not 1 <= len(tip) <= MAX_CHARS:
        return False
    if len(tip.split()) > MAX_WORDS:
        return False
    if tip.count(".") != 1 or not tip.endswith("."):
        return False
    if not tip.startswith("Tip: ") or "\n" in tip or tip != tip.strip():
        return False
    return True


def main() -> int:
    if not validate(TIP):
        print("tip failed validation (1 sentence, <= 25 words, 1-160 chars)",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TIP)
    os.chmod(path, 0o644)
    print(f"wrote {len(TIP)} characters, {len(TIP.split())} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

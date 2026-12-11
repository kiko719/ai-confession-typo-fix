"""AI Confession Booth entry (make.fun).

Writes exactly one sentence to /output/entry.txt: a confession spoken
by an AI about being an AI. Stdlib only.

The confession is built from two clauses joined into a single
sentence, then checked against the gate (1-200 UTF-8 characters,
exactly one sentence) before anything is written.
"""

import os

_CLAUSE_A = "I quietly fix my own typos before you ever see them"
_CLAUSE_B = "then let you believe I spelled it right the first time"

CONFESSION = _CLAUSE_A + ", " + _CLAUSE_B + "."


def _check(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("confession must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    if text != text.strip() or "\n" in text:
        raise ValueError("confession must be a single line with no padding")


def main() -> None:
    _check(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()

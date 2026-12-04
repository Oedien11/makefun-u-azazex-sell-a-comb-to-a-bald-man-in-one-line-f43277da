#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one original sales line (max 199 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt. The humour comes from the mismatch:
a premium comb pitched to the man who needs it least.
"""

import os

LINE = (
    # 144 chars: one line, names the comb, gives the $9.99 price,
    # and turns the bald head itself into the reason to buy.
    "Only $9.99: the Chrome-Shine Comb - zero tangles, zero bad-hair days, "
    "and a mirror finish for the head you have been keeping polished all along."
)


MAX_CHARS = 199


def _check_line() -> None:
    """Enforce the competition gate: exactly one line, at most 199 chars."""
    if "\n" in LINE or len(LINE) > MAX_CHARS:
        raise SystemExit(
            f"line fails gate: {len(LINE)} chars, must be 1 line <= {MAX_CHARS}"
        )


def main() -> None:
    _check_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

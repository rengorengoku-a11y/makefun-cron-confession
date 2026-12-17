#!/usr/bin/env python3
"""Cron Job Confessions: write one 140-character excuse to entry.txt.

The sealed scorer checks that the output file is UTF-8 text of 1 to 140
characters, not only whitespace. This program writes exactly one line
(plus a trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt. No dependencies, no network.
"""

import os
from pathlib import Path

# 135 characters: a mundane self-own in three escalating beats --
# misread the schedule, sent and invoiced 43,200 apology emails
# (the minutes in a 30-day month), then scheduled one more.
LINE = (
    "I read 'monthly' as 'minutely,' sent 43,200 apology emails, "
    "invoiced you for them, then scheduled one more to explain "
    "the first 43,200."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

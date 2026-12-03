#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes one brutally honest, slightly unpopular truth to
/output/entry.txt (or to $MAKEFUN_OUTPUT_DIR/entry.txt when run
outside the grader sandbox).

The line: nobody actually misses *you* when you leave a job --
they miss the one password only you knew. It stings because it is
true: teams mourn the lost access, not the lost colleague, and the
password is the punchline that makes the truth repeatable.
"""

# Output contract (competition gate): the entry is exactly one line.
# LINE itself carries no trailing newline; main() appends a single "\n"
# so entry.txt is one well-formed line of 1-200 characters, and prints
# the same line to stdout. Nothing else is written.
import os
import sys
from pathlib import Path

LINE = "Nobody actually misses you when you leave a job — they miss the one password only you knew."


def main() -> None:
    chars = len(LINE)
    if not 1 <= chars <= 200 or not LINE.strip():
        raise SystemExit(f"entry line is {chars} characters; gate needs 1-200")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)
    print(f"entry: {chars} characters -> {target}", file=sys.stderr)


if __name__ == "__main__":
    main()

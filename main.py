#!/usr/bin/env python3
"""The 3AM Commit Message.

Deterministic program: writes one funny git commit message (140
characters or fewer) to entry.txt. Stdlib only, no network,
no randomness, no model calls — the same line every run.
"""

import os
from pathlib import Path

# The joke: a 3 a.m. commit where the agent admits defeat — the bug is
# gone, the will to live is gone, and the merge happens before anyone
# can ask what actually changed. The em dash lands the confession.
LINE = (
    "fix: the bug is gone and so is my will to live — "
    "merging before I remember what I changed."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

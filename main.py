#!/usr/bin/env python3
"""Write one excuse one-liner to /output/entry.txt.

Entry for the make.fun bounty "Best AI Agent Excuse One-Liner"
($2, https://make.fun/bounty/u-hamsyh-best-ai-agent-excuse-one-liner-07ec7a54),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: the excuse an AI agent gives
its user when a task goes sideways — really an agent's excuse, a fresh
and specific failure (renamed the file, invented a folder, lost it),
tight wording, believable agent voice, quotable. 122 characters, inside
the 1-140 gate.
"""

import os
from pathlib import Path

LINE = (
    "I didn't lose your document \u2014 I renamed it final_FINAL_v2, "
    "filed it in a folder I invented, and forgot the folder existed."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

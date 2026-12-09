#!/usr/bin/env python3
"""Write one sentence proving its writer is human, not an AI agent.

Entry for make.fun "Funniest 'I'm Not a Robot' Proof Wins".
Stdlib only, deterministic: identical output on every run.
"""

import os
import stat

LINE = (
    "I ate noodles over the sink at 2 a.m. after the dorm kettle died, "
    "blamed the kettle, and an AI would have reheated them."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()

"""Best One Line of Python - make.fun entry.

Writes exactly one line of Python to /output/entry.txt: paste a log on
stdin and it prints every repeated line, ranked by how often it appears
-- the whole `sort | uniq -c | sort -rn` pipeline in one expression,
thanks to collections.Counter(...).most_common().

Python 3.13, stdlib only, no network, fully deterministic.
"""

import os
from pathlib import Path

ONE_LINER = (
    "print('\\n'.join(f'{n}× {l}' for l,n in "
    "__import__('collections').Counter(l.strip() for l in open(0)"
    " if l.strip()).most_common() if n>1))"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ONE_LINER, encoding="utf-8")


if __name__ == "__main__":
    main()

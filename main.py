"""Small Refactor, 214 Files, One Line.

Writes one commit message: an AI agent moved a single function and
213 files followed it. The joke is the cascade, not the stat.
"""

import os

LINE = "refactor: moved one function, 213 files followed"
assert 1 <= len(LINE) <= 140, "commit line must fit the 1-140 char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

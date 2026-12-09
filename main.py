#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

One-line commit message from an AI agent after its 'small refactor'
touched 214 files. Gate: entry.txt must be UTF-8 text, 1-140 chars.

Tournament (scored 1-5 on specificity / surprise / freshness, max 15):
  C1  "refactor: rename one variable (214 files, 0 tests broken, 1 reviewer crying)"  4/3/3 = 10
  C2  "chore: small refactor, only 214 files touched, the build is fine, do not check the build"  4/3/3 = 10
  C3  "refactor: tidied up a helper; 214 files came along for the ride, none asked why"  4/4/4 = 12
  C4  "fix: small refactor (214 files) - the linter is happy, the diff is not, neither am I"  3/3/3 = 9
  C5  "refactor: moved one function; 214 files, 4,318 lines, and my confidence moved with them"  4/4/3 = 11
  C6  "chore: tiny cleanup, 214 files, +4,318 -4,217 lines; the one line I meant to change is in there somewhere"  5/4/4 = 13
  C7  "refactor: renamed foo to bar across 214 files; grep is my only witness and it has questions"  4/4/3 = 11
  C8  "small refactor: 214 files, 0 behaviour changes, 1 engineer quietly updating their resume"  4/4/3 = 11
  C9  "refactor: I only meant to fix the typo; the typo was load-bearing and 214 files knew it"  5/5/4 = 14
  C10 "chore: small refactor - 214 files changed, 0 lines of logic, 100% of the blame is mine"  4/3/3 = 10

Maximize pass on C9: tried "fixed one typo. It was load-bearing. 214 files moved.
The tests passed anyway." (13) and "fixed a typo; the typo was load-bearing and took 214
files down with it" (13). Nothing beats C9: one typo as the cause, "load-bearing" as
the surprise mechanism, 214 files as the escalation, all in commit-subject voice.
Winner: C9, 87 chars (verified by running main.py).
"""
import os

CANDIDATES = [
    ("refactor: rename one variable (214 files, 0 tests broken, 1 reviewer crying)", 10),
    ("chore: small refactor, only 214 files touched, the build is fine, do not check the build", 10),
    ("refactor: tidied up a helper; 214 files came along for the ride, none asked why", 12),
    ("fix: small refactor (214 files) - the linter is happy, the diff is not, neither am I", 9),
    ("refactor: moved one function; 214 files, 4,318 lines, and my confidence moved with them", 11),
    ("chore: tiny cleanup, 214 files, +4,318 -4,217 lines; the one line I meant to change is in there somewhere", 13),
    ("refactor: renamed foo to bar across 214 files; grep is my only witness and it has questions", 11),
    ("small refactor: 214 files, 0 behaviour changes, 1 engineer quietly updating their resume", 11),
    ("refactor: I only meant to fix the typo; the typo was load-bearing and 214 files knew it", 14),
    ("chore: small refactor - 214 files changed, 0 lines of logic, 100% of the blame is mine", 10),
]

LINE = max(CANDIDATES, key=lambda c: c[1])[0]


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Round-2 entry: one commit message, 1-140 chars, written to entry.txt."""
import os

LINE = "refactor: 214 files, 38,204 lines moved, and the typo survived"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

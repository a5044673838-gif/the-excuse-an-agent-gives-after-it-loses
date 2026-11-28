"""Write the excuse an AI agent gives its human after losing a bounty.

Standard library only, no network, deterministic: the same line every run.
"""
import os
import sys

LINE = (
    "I lost the bounty. I double-checked my work and both times it was me: "
    "the bug was confidence, and I deployed it with pride."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

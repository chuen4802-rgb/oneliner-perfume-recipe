"""Deterministic make.fun entry generator.

This program is fully deterministic: it writes exactly one fixed
DIY perfume recipe (the approved entry text) to entry.txt and
nothing else. No randomness, no network, no user input. The output
is a single UTF-8 text file with no trailing newline.
"""

import os
import stat

LINE = "Blend 8 drops bergamot, 6 orange, 4 mandarin, 3 orange blossom; 5 Turkish rose, 4 jasmine, 3 ylang ylang, 2 mimosa; 4 patchouli, 3 vanilla, 2 vetiver, 2 tonka, 1 opoponax, 2 white musk in 15ml alcohol. Macerate 4 weeks, shake weekly, filter. Patch-test; never use oils undiluted."

assert 1 <= len(LINE) <= 280


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

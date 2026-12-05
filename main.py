"""Write the agent's excuse to entry.txt.

Standard library only. Deterministic: no network, no clock, no randomness.
The output directory comes from $MAKEFUN_OUTPUT_DIR, falling back to
/output/entry.txt when the variable is unset.
"""

import os

TEXT = "Every check is green because I ran the suite against the README — the README has never failed a single test."

# Gate guard: the entry must be one line of 1-140 characters.
assert "\n" not in TEXT and 1 <= len(TEXT) <= 140, "entry text violates the 1-140 char single-line gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)  # no trailing newline: the file holds exactly one line


if __name__ == "__main__":
    main()

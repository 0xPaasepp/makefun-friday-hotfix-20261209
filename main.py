#!/usr/bin/env python3
"""Friday 5 PM Hotfix — writes one git commit line to entry.txt.

The line: revert the Friday 5pm deploy that broke checkout, weekend saved.
"revert:" states the fix with no extra verb; "weekend saved" is the wit,
drawn from the hour itself — the whole point of a Friday 5pm hotfix.
Pure stdlib, no input, deterministic.
"""
import os

LINE = "revert: Friday 5pm deploy broke checkout; weekend saved"

def main():
    # Gate check, same as the scorer's: 1-100 chars, not only whitespace.
    assert 1 <= len(LINE) <= 100, "line must be 1-100 chars, got %d" % len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()

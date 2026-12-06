"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt
and prints it to stdout.
"""

import os

LINE = (
    # The target is the mess every developer recognises: a "temporary"
    # fix that outlived its author and became permanent infrastructure.
    "The 'temporary' workaround from 2019 now has unit tests, a README, "
    "and a Slack channel where three engineers defend it like it's their child."
)


def main():
    # Gate: the entry must be 1-180 characters of UTF-8 text, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Vibe Check entry: name the vibe this very codebase gives off.

The codebase in question is this repo itself: one tiny program plus a
README that is longer than the code it describes.
"""

import os

LINE = (
    "The vibe here is one print statement wearing a README longer than "
    "its own code, pretending to be a product."
)


def main() -> None:
    # One sentence, no trailing whitespace, 1-199 chars.
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.umask(0o022)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

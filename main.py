#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single original one-line excuse for breaking production to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 180 characters, a single line, not only white space.
"""

import os

ENTRY = (
    "I flipped the feature flag at 3am, the cache believed me, and "
    "40,000 users got the admin panel instead of the checkout."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

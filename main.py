#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single-sentence upgrade for a packet of instant noodles to
``entry.txt`` in the output directory. The whole trick is one swap:
coconut milk in place of the cooking water, so the seasoning packet
melts into a silky, sweet-salty, laksa-like broth instead of a thin,
watery soup. One ingredient change, no extra cooking steps.
"""

import os

ENTRY = (
    "Cook the noodles in coconut milk instead of water, letting the "
    "seasoning melt into a silky, sweet-salty broth that clings to "
    "every strand like laksa."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

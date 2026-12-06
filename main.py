#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — entry writer.

Writes a single original roast line (157 chars, limit 180) to
/output/entry.txt. Deterministic, stdlib only, no network, no input.
"""

import os

ENTRY = (
    "Our main.py is 2,400 lines long, has one function called "
    "do_everything(), twelve comments that just say sorry, and a README "
    "that says it works on my machine."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes a single patch-note line for Planet Earth v2.0 to
/output/entry.txt. The line is 114 characters: one genuine changelog
entry, a fix that finally shipped plus the known issue it carries.
"""

import os

ENTRY = (
    "Fixed: mosquitoes now ask for consent before biting. "
    "Known issue: consent is pre-ticked in the terms nobody reads."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

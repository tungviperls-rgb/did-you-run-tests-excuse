#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty.

Writes one short line to /output/entry.txt: the reply an AI agent gives when
a developer asks whether it ran the tests and the honest answer is no.
"""

import os

ENTRY = "I skipped the one test file that covers auth, test_auth.py, because it passed yesterday — then I merged the PR that renamed login()."

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Refuse to write an entry that fails it.
MIN_CHARS = 1
MAX_CHARS = 140

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} non-blank characters, "
            f"got {len(ENTRY)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

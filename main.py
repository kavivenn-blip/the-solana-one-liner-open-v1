#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching Solana to /output/entry.txt.

The line (151 characters):
  Prove you're over eighteen on Solana without handing a stranger your
  passport — the bouncer sees a yes, nothing else: no name, no address,
  no birthday.

Deterministic: the same bytes on every run. No network, no dependencies,
no environment reads, no files outside this repository.
"""

import os

# The bounty gate caps the text at 200 characters (code points).
MAX_CHARS = 200

LINE = "Prove you're over eighteen on Solana without handing a stranger your passport — the bouncer sees a yes, nothing else: no name, no address, no birthday."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1 to MAX_CHARS characters.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line is %d characters, outside the 1-%d gate"
                         % (len(LINE), MAX_CHARS))
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

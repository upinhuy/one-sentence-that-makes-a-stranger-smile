#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.

Judge brief (competition.yaml, most important first):
  1. Is one sentence that would make a complete stranger smile.
  2. Genuine warmth. 3. Wit or cleverness. 4. Original, not cliched.
  5. A single sentence with no links or wallet addresses.
"""

import os

SENTENCE = (
    "You have exactly the smile today was missing, so thank you "
    "for wearing it in public, where the rest of us could borrow "
    "a little of it."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

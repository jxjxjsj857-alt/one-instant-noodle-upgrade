#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes exactly one sentence (162 characters) to /output/entry.txt:
the single best real-world upgrade for a packet of instant noodles —
a jammy soft-boiled egg whose golden yolk melts into the broth.

Deterministic: no input, no network, no randomness, no clock.
"""

import os

UPGRADE = (
    "Crack a jammy soft-boiled egg over the steaming noodles and let its "
    "golden yolk melt into the broth, turning a 50-cent packet into a "
    "silky, restaurant-grade bowl."
)


def validate(text: str) -> None:
    """Gate: 1-180 characters of UTF-8 text, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only whitespace")
    if len(stripped) > 180:
        raise ValueError(f"entry is {len(stripped)} chars, over the 180-char cap")
    if "\n" in stripped:
        raise ValueError("entry must be a single sentence on one line")


def main() -> None:
    validate(UPGRADE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(UPGRADE + "\n")


if __name__ == "__main__":
    main()

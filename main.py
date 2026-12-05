#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

One line on where Bitcoin goes next, written to /output/entry.txt.
Call grounded in the 5 Dec 2026 tape: BTC near $44,800 after a flash
crash to $41,541, $3.7B of liquidations, Fear & Greed at 9.
"""

import os

CALL = (
    "Bitcoin retests $41,541 before $50,000: the quantum-panic dump "
    "broke $46,000 with $3.7B liquidated, and every bounce is a sell "
    "until $48,000 reclaims."
)


def validate(text: str) -> str:
    """Enforce the competition gate: 1-160 chars, one line, not blank."""
    if not text or text.isspace():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-160")
    return text


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(CALL.strip())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()

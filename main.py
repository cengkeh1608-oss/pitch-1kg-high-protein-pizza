"""Pitch the 1 kg High-Protein Pizza — entry writer.

Writes the pitch text to entry.txt inside MAKEFUN_OUTPUT_DIR.
Stdlib only. The only environment variable read is MAKEFUN_OUTPUT_DIR,
the output path the grader provides.
"""

import os
from pathlib import Path

# Gate: entry.txt must be UTF-8 text of 1 to 600 characters.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 600

PITCH = (
    "One kilo of pizza, 177 g of protein, and the maths is on the table: "
    "the dough alone carries 54 g (240 g strong flour, 160 g low-fat quark, "
    "one egg white), the mozzarella and parmesan add 51 g, 210 g of chicken "
    "breast adds 65 g, and the tomato-cottage-cheese sauce chips in 7 g. "
    "That is 44 g of protein in every quarter. It still eats like pizza: "
    "a yeasted crust that blisters and chews, sauce with a tang that cuts "
    "the cheese, chicken under a proper mozzarella pull. One tray, 250°C, "
    "ten minutes. Supermarket ingredients, first-try steps, no powder, "
    "no apology."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-600 chars, not only whitespace."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(f"pitch is {len(text)} chars, outside the gate")
    if not text.strip():
        raise ValueError("pitch is only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main():
    check_gate(PITCH)
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

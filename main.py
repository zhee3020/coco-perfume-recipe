#!/usr/bin/env python3
"""Entry for make.fun 'The Coco Mademoiselle Copycat Perfume Recipe Contest'.

Writes the recipe to entry.txt (gate: UTF-8, 1-800 chars).
"""
import os

ENTRY = (
    "Weekend Mademoiselle (30 ml spray): pour 24 ml perfumer's alcohol into a "
    "clean glass bottle. Add 10 drops bergamot, 8 drops sweet orange, 6 drops "
    "rose absolute, 5 drops jasmine, 3 drops lychee fragrance oil, 6 drops "
    "patchouli, 4 drops vetiver, 5 drops vanilla and 4 drops white musk oil. "
    "Swirl gently, cap, and rest it in a dark drawer for 7 days, shaking once "
    "a day. Top up with 5 ml distilled water, rest 2 more days, then spray. "
    "Bright citrus first, rosy heart, warm musky base - simple, cheap, yours."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 800 characters."""
    assert text.strip() and len(text) <= 800, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

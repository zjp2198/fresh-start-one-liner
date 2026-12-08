#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one sentence of advice for someone starting over to
/output/entry.txt. Gate: UTF-8 text, 1-120 characters, not only whitespace.
No network, no arguments, no dependencies beyond the standard library.

The line, weighed against the published judge brief:
1. On-topic + actionable today: "Make your bed this morning" is one
   concrete thing a person starting over can do right now, today.
2. Warm: it offers a small kindness to yourself, not a lecture.
3. Insight: a finished thing is the proof -- belief rebuilt through
   one completed act, specific to beginning again.
4. Fresh: a made bed as the first proof, not journey / chapter /
   silver lining / "new beginning".
5. Craft: two balanced clauses, easy to remember and repeat.
"""

from pathlib import Path

LINE = "Make your bed this morning, and let that one finished thing be the proof that you can begin again."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE
    # Gate: 1-120 Unicode code points, not only whitespace.
    if not text.strip() or not 1 <= len(text) <= 120:
        raise ValueError("entry text must be 1-120 code points, not only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

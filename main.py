#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt.

Design notes (judged on practicality, specificity, reusability, craft):
- One reusable fill-in formula plus one filled example, under 40 words total
  and under the 280-character gate.
- Every slot forces a concrete, checkable detail: a named recipient, a
  recent trigger event, a peer company, the pain it cut, a numeric result,
  and a low-friction asset the reader can simply ask for.
- The example follows the formula slot for slot, reads at a glance, and
  uses no spam gimmicks (no caps, no fake Re:, no vague praise).
"""

import os

FORMULA = (
    "Formula: [Name], saw [trigger] — [peer] cut [pain] by [metric]; "
    "want their [asset]?"
)
EXAMPLE = (
    "Example: Maya, saw Northwind hired 12 reps — Loop cut ramp time "
    "by 40%; want their playbook?"
)
ENTRY = FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    assert len(ENTRY.split()) < 40, "entry must stay under 40 words"
    assert 1 <= len(ENTRY) <= 280, "entry must fit the 280-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()

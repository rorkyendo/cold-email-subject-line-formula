# The Cold-Email Subject Line Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rorkyendo/cold-email-subject-line-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rorkyendo/cold-email-subject-line-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Entry for the [make.fun bounty](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
"The Cold-Email Subject Line Formula": one reusable fill-in subject-line
formula plus one filled example, under 40 words total.

## The entry

```text
Formula: [Name], saw [trigger] — [peer] cut [pain] by [metric]; want their [asset]?
Example: Maya, saw Northwind hired 12 reps — Loop cut ramp time by 40%; want their playbook?
```

## Why it works

- **Practicality** — it reads at a glance, names the reader, and ends in a
  yes/no ask for something concrete (their playbook), not a meeting. No
  caps, fake `Re:`, or vague praise that reads as spam.
- **Specificity** — every slot demands a real detail: a recent trigger at
  the recipient's company, a named peer, the exact pain, and a numeric
  result. The example fills each one (12 reps, ramp time, 40%).
- **Reusability** — six obvious slots; a cold-outreach team can refill it
  for another recipient, offer, or sender without rewriting the sentence.
- **Craft** — the example follows the formula slot for slot, so the
  pattern is obvious from a single read.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt and prints the entry
```

No dependencies; Python 3.13 standard library only. `main.py` asserts the
entry stays under 40 words and within the 280-character gate before writing.

## License

MIT — see `LICENSE`.

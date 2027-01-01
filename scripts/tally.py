"""Summarize daily scorecards into evidence for governance/laws.md.

Every field in the scorecards is summarized, so the script works with any
set of laws: ratings are listed, yes/no fields are counted (by the first
word, so "yes, cycling" counts as yes), and free-text
fields show how many days they were filled in. The Notes section is free
text and is skipped.

Usage:
    python scripts/tally.py                  # last 7 days
    python scripts/tally.py 2026-10-20       # from date to today
    python scripts/tally.py 2026-10-20 2026-10-26
"""

import re
import sys
from datetime import date, timedelta
from pathlib import Path

JOURNALS = Path(__file__).resolve().parent.parent / "journals"
FIELD = re.compile(r"^([A-Za-z][^:]*?)\s*(?:\([^)]*\))?\s*:\s*(.*)$")



def parse(path):
    """Return the scorecard fields, stopping at the free-text Notes section."""
    fields = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().lower().startswith("## notes"):
            break
        m = FIELD.match(line)
        if m and m.group(1).lower() != "date":
            fields[m.group(1).strip()] = m.group(2).strip()
    return fields


def answer(value):
    """First word of a yes/no answer ("yes, cycling" -> "yes"), or None."""
    m = re.match(r"(yes|no|n/a)\b", value.lower())
    return m.group(1) if m else None


def summarize(values):
    lowered = [v.lower() for v in values]
    if all(v.isdigit() for v in values):
        return ", ".join(values)
    if all(re.fullmatch(r"\d{1,2}[:h]\d{2}", v) for v in lowered):
        return ", ".join(values)
    # Yes/no field if most answers start with yes, no or n/a; details after
    # the first word are allowed. Unreadable answers are shown, not guessed.
    answers = [answer(v) for v in values]
    if sum(a is not None for a in answers) * 2 > len(values):
        applicable = [a for a in answers if a in ("yes", "no")]
        result = f"{applicable.count('yes')} of {len(applicable)} days"
        unclear = [v for v, a in zip(values, answers) if a is None]
        if unclear:
            result += f" (unclear, not counted: {'; '.join(unclear)})"
        return result
    return f"filled in {len(values)} days"


def main(argv):
    end = date.fromisoformat(argv[2]) if len(argv) > 2 else date.today()
    start = date.fromisoformat(argv[1]) if len(argv) > 1 else end - timedelta(days=6)

    # rglob: finished months are archived in journals/archive/YYYY-MM/.
    paths = sorted(JOURNALS.rglob("????-??-??.md"), key=lambda p: p.stem)
    cards = [parse(p) for p in paths
             if start <= date.fromisoformat(p.stem) <= end]

    days = (end - start).days + 1
    print(f"{start} to {end}: {len(cards)} of {days} days recorded.\n")

    fields = []
    for card in cards:
        fields += [f for f in card if f not in fields]

    for field in fields:
        values = [c[field] for c in cards if c.get(field)]
        print(f"{field}: {summarize(values) if values else 'not recorded'}")


if __name__ == "__main__":
    main(sys.argv)

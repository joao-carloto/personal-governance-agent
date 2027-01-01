# Usage

How to use the system over time, and how to gather evidence for your laws. Start with the [README](../README.md).

## Operating Cycle

Matches Article XV of the Constitution. Reviews should be brief.

### Daily

```text
Observe
→ Plan
→ Act
→ Record (daily scorecard)
```

### Weekly

```text
Review habits
→ Learn
→ Adjust
→ Propose law candidates
```

### Monthly

```text
Review objectives
→ Evaluate progress
→ Adopt or retire laws
→ Update current situation (context)
```

### Quarterly

```text
Review life balance
→ Reassess priorities
→ Refine objectives
→ Update context (profile and private)
```

### Yearly

```text
Review Constitution
→ Amend only when needed
```

## Law Evidence

`scripts/tally.py` summarizes every field in the daily scorecards (ratings listed, yes/no fields counted) as evidence for `governance/laws.md` during the weekly review. It works with any set of laws.

```text
python scripts/tally.py                          # last 7 days
python scripts/tally.py 2026-10-20               # from a date to today
python scripts/tally.py 2026-10-20 2026-10-26    # date range
```

The script needs Python 3.9 or newer and uses only the standard library. If Python is not installed, [uv](https://docs.astral.sh/uv/) can run it, downloading Python if needed:

```text
uv run --no-project python scripts/tally.py
```

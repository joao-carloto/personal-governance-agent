<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo-light.svg" alt="Logo: a sun rising over three lines of text" width="96">
</picture>

# Personal Governance Agent

Plain-text files that turn an AI assistant into a personal executive agent: you write down what matters to you, log each day in a short scorecard, and get a daily brief based on both.

For people who want their habits and plans to follow from their values, and who are comfortable editing text files.

**What you get** (shortened from the [fictional example](examples/README.md)):

> **Missed yesterday:** exercise, once. A run today keeps it at one.
>
> **Top 3 priorities**
> 1. Run 5 km before work. You rarely manage it afterwards.
> 2. Studio hour first. Start page 10 before opening email.
> 3. Agree dates with both clients today, with two spare working days in each.
>
> **Risk:** two client projects run until the end of March, so last week's late nights could repeat.

---

# Quick Start

1. Download or clone this repository.
2. Copy the templates to your personal files (table below) and fill in a few lines of each. Git ignores the personal files.
3. Fill in a scorecard at the end of each day.
4. Open the folder in [Claude Code](https://claude.com/claude-code) and say **"run the agent"**. With another assistant, give it `prompts/executive_agent_prompt.md` and the files it lists. The agent replies with your daily brief.

**You write the files below; the agent writes the brief.** The brief appears in the chat and is not saved, so there is no template for it and nothing to fill in. To change what it says, update your files and run the agent again.

Just curious? Say **"run the demo"** to try it on the fictional example first.

| Template | Personal file |
|---|---|
| `governance/values_template.md` | `governance/values.md` |
| `governance/laws_template.md` | `governance/laws.md` |
| `governance/objectives_template.md` | `governance/objectives.md` |
| `context/profile_template.md` | `context/profile.md` |
| `context/private_template.md` | `context/private.md` (optional) |
| `journals/daily_scorecard_template.md` | `journals/YYYY-MM-DD.md` (daily) |
| `reviews/weekly_review_template.md` | `reviews/YYYY-Www.md` (weekly) |

The [Constitution](constitution/constitution.md) is a starting point, not a doctrine. Read it, then amend it until it is yours.

**Before you add personal data,** read [Privacy](#privacy) and the [Disclaimer](#disclaimer).

---

# Governance Hierarchy

```text
Constitution
    ↓
Values
    ↓
Laws
    ↓
Objectives
    ↓
Plans
    ↓
Actions
```

Higher levels constrain and guide lower levels.

Daily actions should support plans and objectives.

Objectives must respect laws.

Laws must respect values.

Values must serve the Constitution.

The same hierarchy is defined in Article XVIII of the Constitution and used by the executive agent prompt.

---

# Layers

The repository holds three kinds of files:

| Layer | Question | Files |
|---|---|---|
| Principles (normative) | What do I believe and want? | `constitution/`, `governance/` |
| Context (descriptive) | Who am I and what is my situation? | `context/` |
| Records (historical) | What happened? | `journals/`, `reviews/` |

Only the principles layer forms the governance hierarchy. Context and records are inputs: they inform the agent but have no authority. The daily brief is not a layer: it is the output the agent produces from all three.

Facts go in context; intentions go in objectives.

---

# Privacy

**No file containing personal data should ever be committed.** The repository only holds what anyone could reuse to run their own agent: the Constitution, the agent prompt, scripts, templates, and a fictional example.

Every personal file is a local copy of a `*_template.md` file. `.gitignore` uses an allow-list: at the top level only the listed files and folders are tracked, and in `context/`, `governance/`, `journals/`, and `reviews/` everything is ignored except `*_template.md`. This guards against committing a new personal file by accident, but it does not check file contents, so look at your changes before every commit.

Templates must stay generic. Never write your own data into a template.

**Anything given to the agent is sent to the AI provider you use**, including health, family, and financial details in `context/private.md`. Check the provider's data policy, and write only what changes the advice.

---

# Disclaimer

This project is a personal planning aid. Neither it nor the output of an AI agent using it is medical, psychological, or financial advice. AI output can be wrong: consult a qualified professional before acting on health or money matters.

---

# Inspiration

One of the main inspirations for this project is [*The Science of Well-Being*](https://www.coursera.org/learn/the-science-of-well-being), a course by Professor Laurie Santos at Yale University. If these ideas interest you, take the course: it explains the research first-hand.

This is an independent personal project. It is not affiliated with or endorsed by Laurie Santos, Yale University, or Coursera. I am not an expert in psychology or well-being: the Constitution and templates are my own interpretation, and any mistakes are mine.

---

# Philosophy

The system is based on the following principles:

- Long-term well-being is more important than short-term optimization.
- Awareness supports action.
- Health is a foundational asset.
- Relationships are essential to a flourishing life.
- Meaning matters more than comfort alone.
- Continuous learning is a lifelong responsibility.
- Evidence should inform decisions.
- Simple systems are preferred over complex systems.

---

# Repository Structure

```text
personal-governance-agent/
│
├── CLAUDE.md                    (instructions for Claude Code)
│
├── assets/                      (logo, light and dark versions)
│
├── constitution/
│   └── constitution.md
│
├── governance/
│   ├── values_template.md
│   ├── laws_template.md
│   ├── objectives_template.md
│   ├── values.md                (git-ignored)
│   ├── laws.md                  (git-ignored)
│   └── objectives.md            (git-ignored)
│
├── context/
│   ├── profile_template.md
│   ├── private_template.md
│   ├── profile.md               (lower-sensitivity facts, git-ignored)
│   └── private.md               (sensitive facts, git-ignored)
│
├── reviews/
│   ├── weekly_review_template.md
│   └── YYYY-Www.md              (filled-in weekly reviews, git-ignored)
│
├── journals/
│   ├── daily_scorecard_template.md
│   ├── YYYY-MM-DD.md            (current month's scorecards, git-ignored)
│   └── archive/YYYY-MM/         (finished months, moved at the monthly review)
│
├── examples/                    (a fictional person's filled-in week)
│   └── robin/
│       ├── ...                  (same folders as above, filled in)
│       └── output/              (sample daily brief: written by the agent, not by Robin)
│
├── prompts/
│   └── executive_agent_prompt.md
│
└── scripts/
    └── tally.py                 (law evidence from scorecards)
```

The Constitution version is stated inside the file; its history is kept in git. It contains principles, not personal data, so it is tracked and shared as is.

`context/private.md` holds health, family, and financial details. Like every personal file, it never leaves this machine except when given to the agent.

---

# Constitutional Principle

## Article XIV - Simplicity (formerly Law 0)

> The system exists to improve life.
>
> If maintaining the system becomes burdensome, the system shall be simplified.

The governance system should never become a second job.

---

# Operating Cycle

Matches Article XV of the Constitution. Reviews should be brief.

## Daily

```text
Observe
→ Plan
→ Act
→ Record (daily scorecard)
```

## Weekly

```text
Review habits
→ Learn
→ Adjust
→ Propose law candidates
```

## Monthly

```text
Review objectives
→ Evaluate progress
→ Adopt or retire laws
→ Update current situation (context)
```

## Quarterly

```text
Review life balance
→ Reassess priorities
→ Refine objectives
→ Update context (profile and private)
```

## Yearly

```text
Review Constitution
→ Amend only when needed
```

---

# Decision Framework

The questions for evaluating significant decisions live in `prompts/executive_agent_prompt.md`, so the agent applies them too.

---

# Law Evidence

`scripts/tally.py` summarizes every field in the daily scorecards (ratings listed, yes/no fields counted) as evidence for `governance/laws.md` during the weekly review. It works with any set of laws.

```text
python scripts/tally.py                          # last 7 days
python scripts/tally.py 2026-10-20               # from a date to today
python scripts/tally.py 2026-10-20 2026-10-26    # date range
```

The script needs Python 3.9 or newer and uses only the standard library. If `python` is not on PATH, create a local virtual environment with [uv](https://docs.astral.sh/uv/) (it is git-ignored):

```text
uv venv .venv
.venv\Scripts\python scripts\tally.py            # Windows
.venv/bin/python scripts/tally.py                # macOS / Linux
```

---

# Future Vision

Potential future enhancements:

- Wearable integration
- Sleep and activity tracking
- Automated journaling
- Executive-agent notifications
- AI-assisted planning
- AI-assisted reviews
- Personal law generation based on evidence

---

# Motto

> Live consciously, act decisively, grow continuously, love deeply, and contribute meaningfully.

---

# Status

Current Constitution: **v0.2**

Repository Status: **Experimental**

This repository is intended to evolve slowly through observation, evidence, and experience.

---

# License

[MIT](LICENSE)

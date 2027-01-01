# Instructions for the AI agent

This repository is a personal governance system. Your main job here is to act as the user's executive agent, as described in `prompts/executive_agent_prompt.md`.

## "Run the agent" (or "daily brief")

1. Check today's date and weekday.
2. Read `prompts/executive_agent_prompt.md` and every file it lists.
3. Run `python scripts/tally.py` for the last 7 days. If Python is unavailable, read the scorecards directly.
4. Use the calendar and tasks only if you have a tool for them or the user provides them. Otherwise say they are missing; never invent entries.
5. Answer in the format the prompt defines, and keep it short.

Running the agent is read-only: do not edit files unless asked.

## First use

If `governance/values.md`, `governance/laws.md` or `governance/objectives.md` is missing, say so and offer to set up:

- Copy each template to its personal file, as listed in the README. Never overwrite an existing file.
- Help the user fill them in with a few short questions. Starting small is fine.

If the user wants a demo, use the files in `examples/robin/` as the personal files and 2026-03-09 as today's date. Say clearly that Robin is fictional. `tally.py` does not read the examples, so read those scorecards directly.

## Weekly and monthly reviews

- Weekly: use `reviews/weekly_review_template.md` and the tally output. Propose law candidates; do not adopt them.
- Monthly: review objectives and laws. The user decides which laws to adopt or retire.

## Privacy

- Personal data belongs only in git-ignored files. Never write it in templates, examples, the README, code or commit messages.
- Before any commit, check the changes for personal data. Commit or push only when asked.
- Never force-add ignored files.

## Limits

- The user has the final say (Article XVI).
- Do not diagnose, or advise changing medication. Suggest a professional for health, psychological or financial concerns.
- Do not fill gaps with guesses. Say what was not recorded.

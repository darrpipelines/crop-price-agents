# Project conventions

Agents and scripts turn public crop prices into a short report that a person
acts on. The agents never talk to each other. Each step writes a file, and the
next step reads it.

Every rule has an ID. `[check]` means a script enforces it. `[review]` means a
person confirms it.

## Commands

- Check collected prices: `python -m handoffs.check_prices runs/<run_date>`
- Check the explanation: `python -m handoffs.check_explanation runs/<run_date>`
- Build the report: `python -m handoffs.build_report runs/<run_date>`
- Run tests: `python -m pytest`

## Handoffs

- **HND-01** `[check]` Each step reads and writes only the files listed for it in
  `handoffs/contracts.py`. All files of one run live in `runs/<run_date>/`.
- **HND-02** `[review]` Pass information to the next step only through its input
  file. If a step needs something that is missing from the file, change the
  contract.
- **HND-03** `[check]` Arithmetic and pass or fail decisions belong to scripts.
  An agent never calculates a price change.
- **HND-04** `[check]` Agents get the fewest tools that do the job. No agent has
  a shell.
- **HND-05** `[review]` Stop at the first step that fails. Never repair a
  handoff file by hand to get past a check.
- **HND-06** `[review]` Every new run gets its own folder. A second run on the same
  day adds `-2` to the date. Never overwrite an earlier run.
- **HND-07** `[check]` The agents read web pages, and a page can carry hidden
  instructions. `.claude/settings.json` makes Claude's file tools ask a person before
  changing the rules, scripts or tests. Keep those entries.

## Data

- **DAT-01** `[check]` Every price carries its unit, its source URL and the time
  the source was read.
- **DAT-02** `[check]` Hold a doubtful row back with a reason. Never drop it
  silently and never correct it.
- **DAT-03** `[check]` A price that moved more than 20% in one month is held back
  until a person releases it.
- **DAT-04** `[check]` Compare a month only with the calendar month before it, or
  the same month a year before. If that month has no accepted price, publish no
  change. A held-back price does not count as accepted.
- **DAT-05** `[check]` When a crop's newest month is behind the other crops, list
  the missing month as held back. An old price must never look like the latest.
- **DAT-06** `[check]` List every source in `DATA_SOURCES.md`.
- **DAT-07** `[review]` Before adding a price source, read its terms. Use it only if
  they allow automated reading and publishing the data. A source that explains a move
  is only summarized and linked. Never copy its text.

## People

- **HUM-01** `[review]` Agents report. A person decides. An agent never
  recommends a selling price or a buyer.
- **HUM-02** `[check]` Only a person releases a held-back row, by adding a line
  to `releases.csv` with their name and reason. An agent never writes that file.

## Changes

- **CHG-01** `[review]` Never commit to `main`. Make each change on its own branch, with a
  plain name that says what it does. A person reviews and merges it. The steps are in
  `CONTRIBUTING.md`.
- **CHG-02** `[review]` Before opening a pull request, work through
  `REVIEW_CHECKLIST.md` on the final version, and fill in the pull request template.
  Report every "no" and everything you couldn't check.

## When something goes wrong

Fix the rule first, then the output.

1. Find the rule that should have prevented the mistake. If there is none, add
   one with the next free ID. If it was vague, make it specific.
2. Add a check or a test that fails on the old output.
3. Rerun the step under the new rule.
4. Look for the same mistake in the other agents and scripts.
5. Add an entry to `CONTEXT_CHANGELOG.md`.

Never reuse or renumber a rule ID.

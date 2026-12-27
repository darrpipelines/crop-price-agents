---
name: price-run
description: Run the crop price agents and scripts in order, and stop for a person at the end.
disable-model-invocation: true
---

Run one price run in a new folder. Use today's date as `<run_date>`. If
`runs/<run_date>/` already exists, use `<run_date>-2`, then `-3`, and so on. Never
write into the folder of an earlier run, unless the person asks you to repeat that run
after releasing a price.

1. Ask the `price-collector` agent to write `1_collected.csv`. If it could not read a
   source, stop, delete nothing from earlier runs, and tell the person in plain words:
   - which website could not be opened, and that no price was guessed
   - if network settings blocked it: "Add this site under Allowed domains in your
     environment's Network access settings, then type /price-run in a new session.
     HOW_TO_USE.md shows each step."
2. Run `python -m handoffs.check_prices runs/<run_date>`.
3. Ask the `price-explainer` agent to write `3_explanation.md`.
4. Run `python -m handoffs.check_explanation runs/<run_date>`. If it fails, give
   its output to the `price-explainer` agent once. If it fails again, stop.
5. Run `python -m handoffs.build_report runs/<run_date>`.
6. Stop. Show the person `4_report.md` and list the held-back rows. Never write
   `releases.csv` or `5_decision.md` yourself.

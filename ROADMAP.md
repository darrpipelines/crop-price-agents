# Roadmap

Version 1 explains one idea: agents and scripts that hand off through files, with
a person deciding. Each stage below is useful by itself, so the project can stop
after any of them.

| Stage | What it adds | Size | What it shows |
| --- | --- | --- | --- |
| 1. Multi-agent example | This version | Done | Handoffs, checks, feedback loop |
| 2. Separate live agents | Run both agents as separate Claude Code subagents, and compare the result with the sample run | Small | The instructions work without help |
| 3. Decision history | Read past decisions and releases back into the next run | Small | A person's judgment improves the next run |
| 4. Rule testing | Run the old and new version of a rule on the same input and compare the results | Medium | Evidence that a rule change helped |
| 5. More sources | Add wholesale prices beside retail prices, and run after each monthly release | Medium | The contract holds as inputs grow |
| 6. Bronze, silver and gold | Store the data in Apache Iceberg tables with PySpark, built by Claude from written conventions | Large | The same approach on data pipelines |

## Order

Stage 2 comes first because it tests what version 1 claims. Stages 3 to 5 can
come in any order. Stage 6 is close to a second project, and might deserve its own
repo.

## Not planned

- Agents that set prices, contact buyers or place orders.
- A web app or a hosted service.

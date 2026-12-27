# Roadmap

Today this repo holds one finished sample run: two agents and three scripts turned
public crop prices into a report, and stopped for a person to decide.

These are the next steps I'm considering. Each one is useful by itself, so the
project can stop after any of them.

| Step | Business value | Size |
| --- | --- | --- |
| [1. Run the agents separately](#1-run-the-agents-separately) | Shows the process doesn't depend on one person or one session | Small |
| [2. Remember decisions](#2-remember-decisions) | Nobody answers the same question twice | Small |
| [3. Test rule changes](#3-test-rule-changes) | Shows that a fix really improved the results | Medium |
| [4. Add more prices](#4-add-more-prices) | Gives a fuller picture of the market, sooner | Medium |

## 1. Run the agents separately

**Business view:** Today, one AI session played both roles in the sample. Splitting
them shows that the written instructions work without anyone filling in the gaps.
It comes first because the other steps rely on it.

**Technical view:** Run `price-collector` and `price-explainer` as separate Claude
Code subagents through `/price-run`. Compare the handoff files with the sample run,
and record any rule that needed changing.

## 2. Remember decisions

**Business view:** Today, someone can accept a doubtful price, but the next run
doesn't know about it. After this step, each run starts from what people already
decided and why.

**Technical view:** Carry `releases.csv` and `5_decision.md` forward as inputs to
the next run. Add them to `contracts.py`, with tests that an agent can't write them.

## 3. Test rule changes

**Business view:** Today, a fix is checked by rerunning one step once. After this
step, there is evidence that a change made the results better, and didn't make
something else worse.

**Technical view:** Run the explaining agent several times on the same input, under
the old and the new version of a rule. Compare how often each version passes
`check_explanation`.

## 4. Add more prices

**Business view:** Today, the report covers monthly store prices for three crops.
Wholesale prices would show what buyers pay before the store adds its share, and a
run would start whenever new prices come out.

**Technical view:** Add wholesale series to `series.csv`, with a price type column
in the contract so that store and wholesale prices are never compared. Start runs on
the release schedule.

## A separate project: data pipelines

**Business view:** The same way of working, with written rules, checks and a record
of mistakes, applied to building data pipelines. It will have its own repo, because
it is a different project.

**Technical view:** Bronze, silver and gold tables in Apache Iceberg, built with
PySpark on public data, with the conventions in `CLAUDE.md`.

## Not planned

- Agents that set prices, contact buyers or place orders.
- A web app or a hosted service.

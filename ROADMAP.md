# Roadmap

Today this repo holds one finished sample run: two agents and three scripts turned
public crop prices into a report, and stopped for a person to decide.

These are the next steps I'm considering. Each one is useful by itself, so the
project can stop after any of them.

| Step | Business value | Size |
| --- | --- | --- |
| [1. Run the agents separately](#1-run-the-agents-separately) | Shows the process doesn't depend on one person or one session | Small |
| [2. Collect prices with a script](#2-collect-prices-with-a-script) | New reports don't stop because a website turned the AI away | Medium |
| [3. Put the report on a web page](#3-put-the-report-on-a-web-page) | Growers can read it and see charts from a link, with no account | Medium |
| [4. Remember decisions](#4-remember-decisions) | Nobody answers the same question twice | Small |
| [5. Test rule changes](#5-test-rule-changes) | Shows that a fix really improved the results | Medium |
| [6. Add more prices](#6-add-more-prices) | Gives a fuller picture of the market, sooner | Medium |

## 1. Run the agents separately

**Business view:** Today, one AI session played both roles in the sample. Splitting
them shows that the written instructions work without anyone filling in the gaps.
It comes first because the other steps rely on it.

**Technical view:** Run `price-collector` and `price-explainer` as separate Claude
Code subagents through `/price-run`. Compare the handoff files with the sample run,
and record any rule that needed changing.

## 2. Collect prices with a script

**Business view:** Today, an AI agent reads the prices from a government web page,
and that site limits automated visits, so a new run may stop at the first step. The
same agency offers a data service made for programs. Using it makes new reports
dependable, which the web page and scheduled runs in step 3 need.

**Technical view:** Replace `price-collector` with a script that calls the
[BLS public data API](https://www.bls.gov/developers/) and writes the same
`1_collected.csv`, so the later steps don't change. The collecting agent becomes a
reviewer that checks each explanation against its linked sources. Update the contract,
the rules and `DATA_SOURCES.md` to match.

## 3. Put the report on a web page

**Business view:** Today, reading a report means finding a file on GitHub, and
making one takes a paid Claude plan. With a simple page, one person runs the process
and growers only open a link. A market page would show the same prices as charts, so a
trend is easy to see. Prices that nobody has accepted yet would be marked as not
confirmed.

**Technical view:** Build two static pages with a script: the report, and a market page
with a chart for each crop. Use only the checked and held-back files in `runs/`, and
keep past months from run to run so the charts have a history. Publish with GitHub
Pages after each run. Start runs on a schedule as a cloud session, and keep the
stop for a person before a held-back price is shown as confirmed.

## 4. Remember decisions

**Business view:** Today, someone can accept a doubtful price, but the next run
doesn't know about it. After this step, each run starts from what people already
decided and why.

**Technical view:** Carry `releases.csv` and `5_decision.md` forward as inputs to
the next run. Add them to `contracts.py`, with tests that an agent can't write them.

## 5. Test rule changes

**Business view:** Today, a fix is checked by rerunning one step once. After this
step, there is evidence that a change made the results better, and didn't make
something else worse.

**Technical view:** Run the explaining agent several times on the same input, under
the old and the new version of a rule. Compare how often each version passes
`check_explanation`.

## 6. Add more prices

**Business view:** Today, the report covers monthly store prices for three crops.
Wholesale prices would show what buyers pay before the store adds its share, and a
run would start whenever new prices come out.

**Technical view:** Add wholesale series to `series.csv` and `DATA_SOURCES.md`, with
a price type column in the contract so that store and wholesale prices are never
compared. Start a run when a source publishes new figures.

## A separate project: data pipelines

**Business view:** The same way of working, with written rules, checks and a record
of mistakes, applied to building data pipelines. It will have its own repo, because
it is a different project.

**Technical view:** Bronze, silver and gold tables in Apache Iceberg, built with
PySpark on public data, with the conventions in `CLAUDE.md`.

## Not planned

- Agents that set prices, contact buyers or place orders.
- A web app with accounts or logins. The page in step 3 only shows the report.

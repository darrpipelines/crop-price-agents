# Roadmap

Today this repo holds one finished sample run: two agents and three scripts turned
public crop prices into a report, and stopped for a person to decide.

These are the next steps I'm considering. Each one is useful by itself, so the
project can stop after any of them.

## 1. Run the agents separately

**Today:** One Claude session played both agent roles for the sample run.

**Next:** Start the collecting agent and the explaining agent as two separate
agents, each seeing only its own instructions and files. Then compare their report
with the sample.

**Why:** It proves that the written instructions are clear enough by themselves.
This comes first because the rest builds on it. It is a small step.

## 2. Remember what the person decided

**Today:** A person can release a held-back price, but the next run doesn't know
about it.

**Next:** Each run starts by reading the earlier decisions and the reasons given.

**Why:** Nobody has to answer the same question twice. It is a small step.

## 3. Test a rule before trusting it

**Today:** When something goes wrong, I fix the rule and rerun that step once.

**Next:** Run the old rule and the new rule on the same data, several times, and
compare the results.

**Why:** It shows whether a rule change really helped. It is a medium step.

## 4. Add more price sources

**Today:** The prices are monthly store prices for three crops.

**Next:** Add wholesale prices, and start a run whenever new prices are published.

**Why:** It shows that the same handoffs still work with more data. It is a medium
step.

## A separate project: data pipelines

I also want to use this way of working on a data engineering project: raw, cleaned
and summary tables (bronze, silver and gold) in Apache Iceberg, built with PySpark
from written rules. It will have its own repo, because it is a different project.

## Not planned

- Agents that set prices, contact buyers or place orders.
- A web app or a hosted service.

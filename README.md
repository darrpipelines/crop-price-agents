# AI agents that hand off through files

Two AI agents and three small scripts turn public crop prices into a short report.
A person makes every decision. This repo shows how I work with AI agents: clear
written rules, narrow jobs, automatic checks, and a record of what went wrong.

It is a simplified, public version of a crop price workflow I built. All the data
is public.

- **Want to use it?** [How to use this](HOW_TO_USE.md) explains it without technical
  terms.
- **Want to know what it does and why?** Read [the business view](#the-business-view).
- **Want to know how it is built?** Read [the technical view](#the-technical-view).

## The business view

**The problem.** Good market information is public, but it is spread across
government data, industry reports and news, and much of it is written for
specialists. Many growers, especially small ones, don't have the technical
background to make sense of it all. That makes it harder for them to make accurate,
well-informed business decisions.

**What this does.** It collects the prices, sets aside any that look doubtful,
explains in plain words why prices moved, with links to sources, and puts
everything on one page. The grower doesn't have to find or decode the original data,
and still makes the decision.

**Why you can trust the result:**

- **Doubtful numbers don't slip through.** A price that jumps more than 20% in a
  month waits until a person accepts it.
- **Every reason has a source.** You can click through and check it.
- **People make the decisions.** The AI never recommends a price or a buyer.
- **Mistakes improve the process.** Each one leads to a clearer rule, so the same
  mistake is less likely in later runs.

**See it work.** Open
[the sample report from December 27, 2026](runs/2026-12-27-2/4_report.md). Tomatoes
jumped 21.5% in a month and strawberries 25.7%, so both new prices were held back.
Nobody has accepted them yet, so the report still shows October for those two crops.

**Where the numbers come from.** [Data sources](DATA_SOURCES.md) lists every source,
what it is used for and how often it is updated.

## The technical view

### How it works

```mermaid
flowchart LR
    S[(Public prices)] --> A["1. Agent collects"]
    A -->|1_collected.csv| B["2. Script checks"]
    B -->|2_checked.csv<br>2_held_back.csv| C["3. Agent explains"]
    C -->|3_explanation.md| D["4. Script checks<br>the explanation"]
    D --> E["5. Script builds<br>the report"]
    E -->|4_report.md| P(["Person decides"])
    P -.->|releases.csv| B

    classDef agent fill:#cfe3ff,stroke:#2f6fd0,color:#111
    classDef script fill:#d3f0d8,stroke:#2e8b47,color:#111
    classDef person fill:#ffe0b8,stroke:#cc7a00,color:#111
    class A,C agent
    class B,D,E script
    class P person
```

Blue is an agent, green is a script and orange is a person.

The agents never talk to each other. Each step leaves a file, and the next step
reads it. That gives three things:

- **You can see where it went wrong.** Every step's output is a file you can open.
- **Agents do only what needs judgment.** Scripts do the arithmetic and decide
  what passes, so those parts give the same answer every time.
- **A person stays in charge.** Doubtful prices are held back until someone
  releases them by name, and no agent recommends a price or a buyer.

### The feedback loop

When an agent gets something wrong, I fix the rule it was following, and then the
output. A corrected output helps once. A corrected rule helps every later run.

1. Find the rule that should have prevented the mistake, and add or sharpen it.
2. Add a check or a test that fails on the old output.
3. Rerun the step, and look for the same mistake elsewhere.
4. Record it in [CONTEXT_CHANGELOG.md](CONTEXT_CHANGELOG.md).

One example from the first run: two rules contradicted each other about held-back
prices. The explanation followed one and broke the other, and the check caught it.
The fix was to the rule, and the changelog says which.

### Where to look

| File | What it is |
| --- | --- |
| [CLAUDE.md](CLAUDE.md) | The rules every agent and script follows, each with an ID |
| [.claude/agents/](.claude/agents) | The instructions for each agent |
| [handoffs/contracts.py](handoffs/contracts.py) | Which step reads and writes which file |
| [handoffs/](handoffs) | The scripts that check prices, check the explanation and build the report |
| [CONTEXT_CHANGELOG.md](CONTEXT_CHANGELOG.md) | What went wrong, and which rule changed |
| [DATA_SOURCES.md](DATA_SOURCES.md) | Where the prices and explanations come from |
| [HOW_TO_USE.md](HOW_TO_USE.md) | A plain guide to reading a report or making one in a browser |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How a change gets from its own branch into `main` |
| [REVIEW_CHECKLIST.md](REVIEW_CHECKLIST.md) | What an agent checks before it asks for a review |
| [ROADMAP.md](ROADMAP.md) | Where this could go next |

Claude Code reads `CLAUDE.md` as
[guidance, not as enforced settings](https://code.claude.com/docs/en/memory). That
is why the rules that matter most also have a script or a test behind them.

### Run it

You need Git and Python 3.10 or later. The scripts and tests use no accounts, keys
or settings of mine, and after setup they work offline.

Get the code:

```
git clone https://github.com/darrpipelines/crop-price-agents
cd crop-price-agents
```

Set it up on Windows, in PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\Activate.ps1
```

If PowerShell blocks the last line, run
`Set-ExecutionPolicy -Scope Process RemoteSigned` and try it again.

Set it up on Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Then, on any system, repeat the script steps of the sample run and run the tests:

```
python -m handoffs.check_prices runs/2026-12-27-2
python -m handoffs.check_explanation runs/2026-12-27-2
python -m handoffs.build_report runs/2026-12-27-2
python -m pytest
```

The files in `runs/2026-12-27-2` should come out exactly as they were.

To make a new run with the agents, open the repo in
[Claude Code](https://code.claude.com/docs) and type `/price-run`. That part needs
your own Claude account and an internet connection.

## What this version does not show yet

One Claude session produced the sample run by following each agent's instructions
in order. In a first test in a browser, the collecting agent did run separately, but
it couldn't reach the price site and stopped. A complete run with separate agents is
the next step on the [roadmap](ROADMAP.md).

Claude wrote the code and the first draft of the rules, under my direction.

## Data

Prices are U.S. city averages from the U.S. Bureau of Labor Statistics.
[DATA_SOURCES.md](DATA_SOURCES.md) lists every source and its terms.

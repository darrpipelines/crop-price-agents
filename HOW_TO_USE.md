# How to use this

You don't need a technical background for this page. Choose what you want to do:

- [Read a report](#read-a-report): free, with nothing to install.
- [Make your own report in a browser](#make-your-own-report-in-a-browser): needs a
  paid Claude plan and a free GitHub account.

If you are comfortable with a command line, follow
[the setup steps in the README](README.md#run-it) instead.

## Read a report

Open [the sample report](runs/2026-12-27/4_report.md). It has four parts:

| Part | What it tells you |
| --- | --- |
| **The price table** | The latest price for each crop that passed the checks, and how much it changed in a month and in a year |
| **Held back** | Prices that are missing or look doubtful, and why. Don't rely on these yet |
| **Why prices moved** | A short explanation for each crop. Click a link to read the source |
| **Your decision** | A reminder that the report gives you information. What to charge is up to you |

These are average store prices across U.S. cities. They are not what a store or a
restaurant would pay a grower, and prices near you may differ.

## Make your own report in a browser

> **Not tested yet.** These steps follow the
> [Claude Code guide](https://code.claude.com/docs/en/web-quickstart), but nobody
> has tried them with this project from start to finish.

**What you need**

- A paid Claude plan that includes Claude Code. Each run counts toward the plan's
  usage limits.
- A free [GitHub](https://github.com/signup) account. Your reports are saved there.

**Set it up once**

1. Sign in to GitHub, come back to this project's page, and press **Fork** near the
   top right. Then press **Create fork**. This gives you your own copy. A copy of a
   public project is public too.
2. In your browser, go to **claude.ai/code** and sign in.
3. When Claude asks to connect GitHub, say yes. If it offers to install the Claude
   GitHub App, say yes to that too, and choose your copy. That lets it save your
   reports.

**Make a report**

1. Go to **claude.ai/code**.
2. Start a new session.
3. Choose your copy of `crop-price-agents` from the list of repositories, near the
   message box.
4. Type `/price-run` in the message box.
5. Press Enter, and wait. Claude shows you the report when it is done, and lists any
   prices that were held back.

That's all: `/price-run` is the only command you need.

If Claude says it can't reach a price source, it leaves that crop out and tells you.
It is not allowed to guess a price.

**Accept a price that was held back**

Only do this if you have checked the price and believe it. Claude is not allowed to
do it for you.

1. On GitHub, open your copy. Switch to the branch that Claude saved the report on,
   then open the `runs` folder and the folder with the date of your report.
2. Choose **Add file**, then **Create new file**, and name it `releases.csv`.
3. Type two lines like these, with your own crop, month, name and reason. Don't use
   commas inside your reason:

   ```
   crop,month,released_by,reason
   tomatoes,2026-11,Your name,Matches the news about the Florida harvest
   ```

4. Save it with **Commit changes**.
5. Go back to Claude and type: `Get my latest changes, then repeat this run from the
   price check.`

Your file is public if your copy is public, so use initials if you prefer.

## Words you may see

- **Repo:** a project folder on GitHub.
- **Fork:** your own copy of someone else's repo.
- **Branch:** a separate version of the project, where Claude saves its work.
- **Agent:** an AI helper with one job and written instructions.
- **Script:** a small program that does the same thing every time.

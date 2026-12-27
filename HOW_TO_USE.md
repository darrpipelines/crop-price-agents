# How to use this

You don't need a technical background for this page. Choose what you want to do:

- [Read a report](#read-a-report): free, with nothing to install.
- [Make your own report in a browser](#make-your-own-report-in-a-browser): needs a
  paid Claude plan and a free GitHub account.

If you are comfortable with a command line, follow
[the setup steps in the README](README.md#run-it) instead.

## Read a report

Open [the sample report](runs/2026-12-27-2/4_report.md). It has four parts:

| Part | What it tells you |
| --- | --- |
| **The price table** | The latest price for each crop that passed the checks, and how much it changed in a month and in a year |
| **Held back** | Prices that are missing or look doubtful, and why. Don't rely on these yet |
| **Why prices moved** | A short explanation for each crop. Click a link to read the source |
| **Your decision** | A reminder that the report gives you information. What to charge is up to you |

These are average store prices across U.S. cities. They are not what a store or a
restaurant would pay a grower, and prices near you may differ.

## Make your own report in a browser

> **Still being tested.** The first tries started correctly and then stopped, because
> the price site was blocked. The steps below now cover that setting, but the price site
> may still refuse automated visits, so a new run may stop there. See the known problem in
> [Data sources](DATA_SOURCES.md). The steps follow the
> [Claude Code guide](https://code.claude.com/docs/en/web-quickstart).

**What you need**

- A paid Claude plan that includes Claude Code. Each run counts toward the plan's
  usage limits.
- A free [GitHub](https://github.com/signup) account. Your reports are saved there.

### Set it up once

1. Sign in to GitHub, come back to this project's page, and press **Fork** near the
   top right. Then press **Create fork**. This gives you your own copy. A copy of a
   public project is public too.
2. In your browser, go to **claude.ai/code** and sign in.
3. When Claude asks to connect GitHub, say yes. If it offers to install the Claude
   GitHub App, say yes to that too, and choose your copy. That lets it save your
   reports.
4. Let Claude reach the price sites, as described next.

### Let Claude reach the price sites

For safety, Claude's cloud computer can open only a short list of websites. The site
with the prices isn't on it, so you need to add it once.

1. Go to **claude.ai/code** and start a new session, but don't send a message yet.
2. Open the first menu in the row under the message box, and find **Default** under
   **Environments** or **Cloud**.
3. Point at **Default**, select the settings icon that appears on its right, then
   select **Network access**.
4. Choose **Limited**, and leave **Allow package managers** checked.
5. In **Allowed domains**, type these three lines:

   ```
   www.bls.gov
   *.usda.gov
   ag.purdue.edu
   ```

   The first has the prices, and nothing works without it. The other two help Claude
   explain why prices moved. [Data sources](DATA_SOURCES.md) says more about each.
6. Press **Save changes**, then start a new session. A session that was already open
   may not notice the change.

This lets Claude open those sites in every session that uses **Default**. All three
are public information sites.

### Make a report

1. Go to **claude.ai/code**.
2. Start a new session.
3. Choose your copy of `crop-price-agents` from the list of repositories, near the
   message box.
4. Type `/price-run` in the message box.
5. Press Enter, and wait. Claude shows you the report when it is done, and lists any
   prices that were held back.

That's all: `/price-run` is the only command you need.

**If Claude says a site is blocked,** go back to
[Let Claude reach the price sites](#let-claude-reach-the-price-sites), add the site it
names, and type `/price-run` again in a new session. Claude stops instead of guessing
a price.

### Accept a price that was held back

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

# Data sources

Everything here is public. No account, key or payment is needed to read any of it.

## Where the prices come from

All the prices come from one page.

| | |
| --- | --- |
| **Source** | U.S. Bureau of Labor Statistics (BLS), [average retail food and energy prices](https://www.bls.gov/regions/mid-atlantic/data/averageretailfoodandenergyprices_usandmidwest_table.htm) |
| **What it is** | The average price shoppers pay in stores, across U.S. cities |
| **Crops** | Tomatoes and romaine lettuce, per pound. Strawberries, per 12 ounces |
| **What the page shows** | The latest month, the month before, and the same month a year earlier |
| **Updated** | Monthly, with the [consumer price release](https://www.bls.gov/schedule/news_release/cpi.htm) |
| **Used by** | Step 1, the agent that collects prices |
| **Reuse** | [Public domain](https://www.bls.gov/opub/copyright-information.htm). BLS asks to be named as the source |

These are store prices. They are not what a store or a restaurant pays a grower.
BLS doesn't publish every price every month, so some are missing. The page the
prices come from also has a column for Midwest cities, which this project doesn't
use.

**Known problem:** BLS limits automated visits to its web pages, and it refused a direct
request from a cloud computer. The sample run read a stored copy of the page from
December 27, 2026. A new run may stop at this step. BLS offers a separate
[data service for programs](https://www.bls.gov/developers/), and using it
is step 2 on the [roadmap](ROADMAP.md#2-collect-prices-with-a-script).

BLS published the prices, but it has not checked or approved this project's reports.

## What explains the price moves

These are used only in step 3, for the reasons behind a price. No price in the report
table comes from them. The agent searches for what is relevant to each run, so later
runs may use others. The links in each report show exactly what it used.

| Source | Used in the sample run for | Updated | Reuse |
| --- | --- | --- | --- |
| USDA Economic Research Service, [Vegetables and Pulses Outlook](https://www.ers.usda.gov/media/30546/vgs-380.pdf?v=16407) | Romaine lettuce | About twice a year | Summarized and linked |
| Purdue University, [food price report](https://ag.purdue.edu/commercialag/home/paer-article/the-november-2026-cpi-and-ppi-reports-what-moved-food-prices-in-november/) | Tomatoes | Not confirmed. This one covers November 2026 | Summarized and linked |
| Markon, a produce buying company, [weekly market update](https://www.markon.com/update-summary-week-of-november-2-2026/) | Strawberries | Weekly | Summarized and linked |

The reports say in a sentence what a source found, and link to it. They don't copy
its text. The terms of these sites have not been reviewed in detail, so check them
before using more than a summary and a link.

## Adding a source

1. For a price source, read its terms first. Check that they allow automated reading
   and publishing the data.
2. Add it to this page.
3. For a price source, add a row to [handoffs/series.csv](handoffs/series.csv).

A test fails if a price source, or a source linked in a saved run, is missing here.

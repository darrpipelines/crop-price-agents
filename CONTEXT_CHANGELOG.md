# Context changelog

Each entry records a mistake, and the rule that changed because of it. Entries
come only from mistakes that really happened in this repo. The newest is first.

## 2026-12-27: Two limits on the agents were only words

- **What went wrong:** The agents read web pages and can write files. Nothing but their
  instructions kept a misleading page from getting an agent to change the project's
  rules or scripts, or to release a held-back price.
- **Found by:** A security review before publishing. Nothing had been misused.
- **Rule added:** HND-07. Claude's file tools now ask a person before changing rules,
  scripts or tests, and can't write `releases.csv` or `5_decision.md` at all.
- **Now enforced by:** `.claude/settings.json`, and `test_settings_protect_the_project`
  keeps those entries in place. It covers the file tools, not shell commands. The two
  agents have no shell.

## 2026-12-27: The price source's terms didn't fit this use

- **What went wrong:** The prices were read from FRED, a site that republishes them.
  Its [terms](https://fred.stlouisfed.org/legal/) don't allow automated extraction or
  storing its content. The rules never asked anyone to check.
- **Found by:** Checking reuse terms while listing the data sources.
- **Rules added:** DAT-06, list every source in `DATA_SOURCES.md`. DAT-07, read a price
  source's terms before using it.
- **What else changed:** The prices now come straight from the Bureau of Labor
  Statistics, which published them first and puts them in the public domain. The first
  sample run was removed and replaced by a new one. The older entries below describe
  the removed run.
- **Now enforced by:** `test_every_source_is_listed`, for the listing. Reading the terms
  (DAT-07) is still up to a person.

## 2026-12-27: The first browser run stopped at a blocked website

- **What went wrong:** The cloud environment did not allow the site that publishes the
  prices. The run stopped as it should, but the guide never mentioned this setting,
  and the instructions didn't say what to tell the person.
- **Found by:** The first real run in a browser, started by a person following the
  guide.
- **Rule changed:** COL-04 now asks the agent to name the site and say why it failed.
  The run instructions now give the exact words to show. EXP-06 is new, because the
  same limit applies to the pages used as sources: link only pages that were opened.
- **Second attempt:** The site was then allowed, but the run was repeated in the session
  that was already open, and it was still blocked. The guide now says to start a new one.
- **Now enforced by:** Review only. The setup steps are in `HOW_TO_USE.md`.

## 2026-12-27: A second run on the same day would replace the first

- **What went wrong:** The run instructions used the date as the folder name and
  said nothing about a folder that already existed. A new run on the day of the
  sample run would have written over it.
- **Found by:** Rereading the instructions before the first test in a browser. No
  run was lost.
- **Rule added:** HND-06. Every new run gets its own folder.
- **Now enforced by:** Review only.

## 2026-12-27: A sourced figure had no source beside it

- **What went wrong:** The explanation said romaine fell "about 75%" at the
  shipping point. The source was linked one sentence earlier, so a reader could
  take the figure for one of our own checked numbers.
- **Found by:** `check_explanation`, on the first draft of the first run.
- **Rule changed:** EXP-02 asked for a link for every reason. It now asks for the
  link in the same sentence as the figure.
- **Now enforced by:** `check_explanation`, which already rejected the sentence.
  The rule had been vaguer than the check.

## 2026-12-27: Two rules disagreed about held-back prices

- **What went wrong:** EXP-01 allowed figures only from `2_checked.csv`. EXP-03
  asked the agent to mention held-back prices, which are only in
  `2_held_back.csv`. The first draft followed one rule and broke the other.
- **Found by:** `check_explanation`, on the first draft of the first run.
- **Rule changed:** EXP-01 now says to copy a held-back price and its change from
  `2_held_back.csv`. EXP-03 now gives the exact words to use.
- **Now enforced by:** `test_held_back_price_must_be_called_that`.

## 2026-12-27: A change could be measured against an unconfirmed price

- **What went wrong:** After a price was held back, the next month's change was
  still worked out from it. The report could have shown a change based on a number
  nobody had accepted.
- **Found by:** Reading the script after the first run held back a tomato price.
- **Rule changed:** DAT-04 now says that a held-back price does not count as
  accepted, so no change is published against it.
- **Now enforced by:** `test_no_change_is_published_against_a_held_back_price`.

## 2026-12-27: An old price passed as the latest one

- **What went wrong:** The strawberry source was served as a stored copy from
  November 28, so it ended in October while the other crops had November. The
  price check passed it without a word.
- **Found by:** Reading the output of the first price check.
- **Rule added:** DAT-05. When a crop's newest month is behind the others, the
  missing month is listed as held back.
- **Now enforced by:** `test_crop_that_ends_early_gets_a_held_back_row`.

## 2026-12-27: The time of reading hid a stored copy

- **What went wrong:** The web tool can return a stored copy of a page. Recording
  the current time would make old data look fresh.
- **Found by:** A trial read of the sources, before the first version of the rules
  was committed. COL-03 therefore had this wording from the start.
- **Rule added:** COL-03. Record the time of the stored copy, not the current
  time.
- **Now enforced by:** Review only. DAT-05 catches the result, not the cause.

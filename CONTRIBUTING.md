# How changes are made

This repo has one long-lived branch, `main`. It always holds a version that works.
Every change is made on its own short-lived branch and goes into `main` after a review.

```mermaid
gitGraph
    commit id: "working version"
    branch add-wholesale-prices
    commit id: "make the change"
    commit id: "add a test"
    checkout main
    merge add-wholesale-prices id: "reviewed and merged"
```

## Steps

1. Start from the latest `main`:

   ```
   git switch main
   git pull
   git switch -c add-wholesale-prices
   ```

2. Make one change, with its tests. If a rule changed, add an entry to
   [CONTEXT_CHANGELOG.md](CONTEXT_CHANGELOG.md).
3. Run the same checks that GitHub runs:

   ```
   python -m pytest
   ruff check .
   ruff format --check .
   ```

4. Work through the [review checklist](REVIEW_CHECKLIST.md), and fix what it finds.
5. Push the branch, and open a pull request into `main`. GitHub fills in a template that
   asks what changed, why, and how it was checked:

   ```
   git push -u origin add-wholesale-prices
   ```

6. Wait for the checks to pass on Windows, Mac and Linux. Then the owner reviews the
   change and merges it.
7. Delete the branch.

## Rules

- **One change per branch.** A small branch is easier to review and to undo.
- **Plain names.** Say what the change does, in lowercase words joined by hyphens, such
  as `fix-missing-month`. Leave out names, dates and ticket numbers.
- **Short-lived.** Merge or close a branch within days. If `main` moves on, bring the
  branch up to date before merging.
- **A mistake in `main` is fixed the same way.** Make a new branch, and never rewrite the
  history of `main`.
- **A person merges.** An AI agent can prepare a branch, but it never merges one.

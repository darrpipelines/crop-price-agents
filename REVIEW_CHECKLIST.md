# Review checklist

Work through this list before opening a pull request. It is written for an AI agent, and
a person can use it too. It doesn't replace the owner's review.

Start by reading the whole change as if someone else had written it:

```
git fetch origin
git diff origin/main...HEAD
```

Answer each point with **yes**, **no** or **doesn't apply**, and base the answer on
something you read or ran, not on memory. Fix every **no** before opening the pull
request. If you can't fix it, say so in the pull request.

## The change

1. It does one thing, and the branch name says what.
2. Nothing in it is unrelated or left over from testing.
3. A reader who wasn't there can follow it.

## The rules

4. It follows `CLAUDE.md`. Name the rule IDs that apply.
5. If a mistake led to this change, the rule was fixed too, and `CONTEXT_CHANGELOG.md`
   has an entry.
6. No check, test or rule was removed or loosened to make something pass.

## The data

7. Doubtful rows are still held back with a reason, and nothing is dropped silently.
8. Every new source is listed in `DATA_SOURCES.md`. For a price source, its terms were
   read.
9. No earlier run was overwritten. Only a person wrote `releases.csv` or
   `5_decision.md`.

## Privacy and safety

10. There are no passwords, keys or tokens.
11. There are no personal details, private or work-related information, internal paths,
    or links to AI sessions. Check the files, the branch name and the commit messages.
12. Any new package or GitHub Action is needed, and its version is fixed.

## Tests and documents

13. New behavior has a test that fails without the change.
14. All of these pass on the final version:

    ```
    python -m pytest
    ruff check .
    ruff format --check .
    ```

15. The README and the guides still match what the project does, and their links work.

## Then

Fill in the pull request template. Say what you ran and what it showed, including
anything that failed or that you couldn't check. Stop there: a person reviews and merges.

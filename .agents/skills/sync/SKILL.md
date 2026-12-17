---
name: sync
description: Use before starting a new rung, before opening a PR, or when main has moved or a conflict appears — pull, verify green, log the sync, report.
---

# Sync with main

1. `git fetch origin`
2. On your feature branch: `git checkout main && git pull --rebase && git checkout -` then
   `git rebase main`.
   - conflict in a file you do **not** own → `git checkout main -- <file>` (take main's version),
     keep going, and tell the owner;
   - conflict in your own file → resolve it in the rebase.
3. `uv sync && uv run pytest -q` — must be green. If **main itself** is red, stop and report the
   failing test; do not patch another owner's module.
4. Append: `SYNC <UTC time> main=<short sha> tree=clean|dirty` to progress/<you>.md.
5. Holding no claim? Pick the highest claimable rung (your owner letter, `[ ]`, deps `[x]` in
   docs/03-LADDER.md) and append `CLAIM R-xx <UTC time>`.
6. Reply in 5 lines: current rung · what passed · what is unverified · next rung · blocker.

Sync points: 12:00 and 20:00 HKT. A branch older than 24 h without a PR is rebased or dropped.

SYNC — paste this into the Codex sessions (the OpenCode seat gets the same steps in its session) at 09:30, 14:00 and 21:00 HKT during the MVP sprint (12:00 and 20:00 after the MVP), or whenever main has moved.

1. `git fetch origin`
2. On your feature branch: `git checkout main && git pull --rebase && git checkout -` then `git rebase main`.
   A conflict in a file you do NOT own → `git checkout main -- <that file>` and tell the owner; a conflict in your own file → resolve it.
3. `uv sync && uv run pytest -q` — must be green. If main itself is red, stop and report the failing test; do not fix another owner's module.
4. Append one line to progress/<you>.md: `SYNC <UTC time> main=<short sha> tree=clean|dirty`
5. If you hold no claim: pick the highest claimable rung (your owner letter, status [ ], all deps [x] in docs/03-LADDER.md) and append `CLAIM R-xx <UTC time>`.
6. Reply in 5 lines: current rung · what passed · what is unverified · next rung · blocker.

SYNC — paste this into the Codex sessions (the OpenCode seat gets the same steps in its session). Schedule: every calendar day of the MVP sprint (17–28 Dec, weekends included) at 09:30, 14:00 and 21:00 HKT; after the MVP, 12:00 and 20:00. The clock is the heartbeat, not the only trigger — also sync before starting a new rung, before opening a PR, and whenever main has moved. A slot nobody is awake for is skipped (note it in the next SYNC line).

1. `git fetch origin` — the other seats are on different clocks; your clone can lag a CLAIM or a merge. If a dep is `[ ]` locally but claimed on `origin`, that is `BLOCKED`, not yours to build.
2. On your feature branch: `git checkout main && git pull --rebase && git checkout -` then `git rebase main`.
   A conflict in a file you do NOT own → `git checkout main -- <that file>` and tell the owner; a conflict in your own file → resolve it.
3. `uv sync && uv run pytest -q` — must be green. If main itself is red, stop and report the failing test; do not fix another owner's module.
4. Append one line to progress/<you>.md: `SYNC <UTC time> main=<short sha> tree=clean|dirty`
5. If you hold no claim: pick the highest claimable rung (your owner letter, status [ ], all deps [x] in docs/03-LADDER.md) and append `CLAIM R-xx <UTC time>`.
6. Reply in 5 lines: current rung · what passed · what is unverified · next rung · blocker.

# 09 · Wrap-up protocol (the end)

An agent mid-rung does not stop cleanly by itself — so "the end" is a procedure with three roles,
triggered by you saying **WRAP** (to the two Codex sessions and to me). It is not stringent about
*when*; it is strict about *what* happens once it is called.

## Step 1 — every seat (Codex a and b), on WRAP
Paste `prompts/04-end.md`. The seat does, in order:
1. **Stop.** No new rung, no new file. If the current rung passes its acceptance test: commit it.
   If not: commit it on its branch with `wip:` and say so in the log.
2. Push the branch; open (or update) the PR: acceptance output, **what is unverified**, what you
   would do next with one more hour.
3. Append a `FINAL` block to `progress/<you>.md`:
   ```
   FINAL <UTC> branch=r/R-13-change-beat commit=<sha>
   DONE   <rungs finished since last WRAP, with acceptance>
   HALF   <rungs partly done: what works, what is behind a flag, what is untested>
   NOT VERIFIED <anything believed but not measured>
   ```
4. Do not edit `docs/03-LADDER.md`, `docs/RESULTS.md`, or anyone else's files.
5. Reply: branch, PR link, 3 bullets that work, 1 bullet that does not.

## Step 2 — integrator (me, with you)
1. `git fetch origin && git checkout main && git pull --rebase`; merge the open PRs in dependency
   order; `uv run pytest -q && uv run bbx verify` must be green on `main`.
2. `uv run bbx eval --n-worlds 100 --budget 8 --seed 0 --all --out docs/RESULTS.md` then
   `uv run bbx report-check` → 0. Fix prose to match the table; never edit a table to match prose.
3. `uv run bbx demo --scenario all --seed 0 --record demo-out/90s.mp4`; watch it once against
   `docs/06-DEMO-90S.md`; time it (≤ 90 s).
4. Update `docs/03-LADDER.md`: tick what `FINAL` confirms, mark `HALF` rungs `[!]` with a one-line
   note, and paste the last RESULTS.md header (seed, N, B, version).
5. Tag: `git tag v<YYYYMMDD> && git push --tags`.
6. Toggle `docs/08-OPEN-QUESTIONS.md` statuses that the wrap-up resolved.

## Step 3 — the submission package (in this repo + one video)
- [ ] `README.md` top: what it is, why it matters, how to run it in 3 commands, the 90 s video link,
      the team seats, the stack (what ran on DeepSeek, what on Codex).
- [ ] Write-up (repo `docs/` + the copied annex): problem, method (pooled posterior, EIG selection,
      equivalence classes, change detection), the RESULTS.md table, limitations (synthetic world,
      bounded grammar), real-world anchor labelled synthetic, what is **not** verified.
- [ ] `demo-out/90s.mp4`.
- [ ] Every number in the write-up matches `docs/RESULTS.md` (`bbx report-check` exits 0).
- [ ] Licence (MIT) if the repo goes public; remove any secrets; `.venv` not committed.
- [ ] A link that does not need a login, submitted once (not twice, not edited after).

## Step 4 — after the freeze (the gap before Guangzhou, 10–22 Jan)
- No code changes on `main` except: a README/video-link fix, or a bug that breaks the 90-second run.
- Every other idea is appended to **Parking** in `docs/03-LADDER.md` (R-40+), not built.
- The only work allowed: rehearsal, projector test, offline test of `demo-out/90s.mp4`, the
  3-day in-person plan (which tier-4 rungs to pull on which day).

## Step 5 — in-person semi-final (22–24 Jan), if you get there
The ladder continues from S3: pull tier-4 rungs only as the three days allow; the demo is frozen at
S2 and never modified during the event without a rehearsal; any new claim needs a RESULTS row before
it is said out loud.

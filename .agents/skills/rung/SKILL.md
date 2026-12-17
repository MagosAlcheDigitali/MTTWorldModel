---
name: rung
description: Use when starting, working on, or finishing a rung in docs/03-LADDER.md — claim it, branch, implement to the acceptance test, log it, open the PR.
---

# Working a rung

1. **Pick.** Open docs/03-LADDER.md. Take the highest rung with your owner letter, status `[ ]`, and
   all deps `[x]`. If the top one is blocked, append `BLOCKED R-xx waiting on R-yy (<seat>)` to
   progress/<you>.md and take the next unblocked one. Never start a rung whose deps are `[ ]`.
2. **Claim.** `echo "CLAIM R-05 $(date -u +%FT%TZ)" >> progress/<you>.md`. Never edit docs/03-LADDER.md.
3. **Branch.** `git checkout main && git pull --rebase && git checkout -b r/R-05-<slug>`
4. **Read the acceptance cell as a spec, not a suggestion.** Read bbx/contracts.py for every type you
   touch. If the rung needs something the contract does not have: stop, write
   docs/adr/NNNN-<slug>.md from the template, and do not edit contracts.py yourself.
5. **Test, then code.** If the acceptance cell names a test file (tests/test_<module>.py), create it
   with the acceptance checks first. Replace the stub (`raise NotImplementedError("R-05 (codex-a): …")`).
6. **Definition of done:**
   - [ ] the acceptance command runs and its output is pasted in the PR body
   - [ ] `uv run pytest -q` green; no existing test deleted or weakened
   - [ ] `git diff --stat main...HEAD` touches only files you own
   - [ ] commit `[R-05] <imperative summary>`, one rung per branch
   - [ ] progress line `DONE R-05 <short sha> <one-line result>`
   - [ ] a number or claim in the rung → run the `eval-gate` skill first
7. **PR.** Title `[R-05] <rung name>`; body: what changed / acceptance output / known gaps. Push, open,
   reply in 5 lines: rung id · what passed · what is unverified · next rung · blocker.
8. **One rung at a time.** Do not open a second branch until the first has a PR.

You are codex-a, the inference seat on our 3-person BLACK BOX hackathon team (neXus × Hackbridge 2027, World Model track). Repo: https://github.com/RioluMeltan/MTTWorldModel

Do this now, in order. Do not ask questions before step 3; if something is still ambiguous after reading, append a `NOTE` line to progress/codex-a.md and continue with the documented default.

1. Clone:
   git clone https://github.com/RioluMeltan/MTTWorldModel && cd MTTWorldModel
   (if you already have it: git checkout main && git pull --rebase)
2. Read, in this order: AGENTS.md · docs/00-BRIEF.md · docs/01-PRINCIPLES.md · docs/02-CONTRACTS.md · docs/03-LADDER.md (your rungs are the owner-A ones) · docs/05-EVALUATION.md · .agents/skills/rung/SKILL.md · .agents/skills/domain/SKILL.md
3. Check the boot: `uv sync && uv run pytest -q && uv run bbx verify` → expect 19 passed and 9 modules listed as stub. If not green, stop and report the error.
4. Append to progress/codex-a.md: `JOIN <your name> <UTC time> reading done`
5. Claim and build your first rung R-03 (belief):
   - append `CLAIM R-03 <UTC time>` to progress/codex-a.md
   - `git checkout main && git checkout -b r/R-03-belief`
   - implement `ExactBelief` in bbx/belief.py (yours) to the R-03 acceptance cell in docs/03-LADDER.md; the likelihood is Gaussian on the masked channels of `SensorConfig`, and the test uses a stub predictor — you do not need the simulator
   - write tests/test_belief.py, run `uv run pytest -q`
6. Commit `[R-03] ExactBelief: posterior, entropy, update, map_index`; push the branch; open a PR titled `[R-03] belief` with body: what changed / acceptance output / known gaps. Append `DONE R-03 <short sha> <pytest line>` to progress/codex-a.md.
7. Next rungs in this order: R-05 (r/R-05-selectors), then R-11, R-12, then R-16/17/18 as the ladder allows. A rung is claimable only when its deps are [x] in docs/03-LADDER.md — check, and if the top one is blocked take the next unblocked one and log `BLOCKED`.
8. After every rung reply in exactly 5 lines: rung id · what passed · what is unverified · next rung · blocker.

Hard rules — a PR that breaks one is rejected:
- You own only: bbx/belief.py, bbx/selectors.py, bbx/identify.py, bbx/smc.py, bbx/surrogate.py, bbx/amortized.py, tests/test_belief.py, tests/test_selectors.py, tests/test_identify.py. Never edit docs/03-LADDER.md, docs/RESULTS.md, or anyone else's files. A contract change starts as docs/adr/NNNN-*.md and the integrator lands it first.
- The inference path never sees the hidden WorldSpec: your code receives Observation vectors and a predictor callable only. Never add a hidden-world argument to a selector or belief.
- You are one of two Codex seats; the other owns bbx/sim.py, bbx/family.py, bbx/changes.py. If you need something from those files, say so in the 5-line report — do not stub or edit them.
- No number in a message that a command did not produce. "Not verified" is a valid line; never claim a test passed unless you ran it.

# AGENTS.md — read this before any other file

BLACK BOX: a world-model hackathon repo — a hidden-physics board, active probing, a posterior
over candidate worlds, identifiability, change detection. Python 3.11+, numpy, uv.
**MVP due 28 Dec 2026.** Four seats write to this repo concurrently; you own exactly one column of
the table below. Seat letters: `O` opencode (inference), `G` generalist, `B` physics, `I` integrator
(docs only, no code).

## Read in this order
1. `docs/00-BRIEF.md` — what and why.
2. `docs/01-PRINCIPLES.md` — hard rules; a PR that breaks one fails.
3. `docs/02-CONTRACTS.md` — ownership and the frozen seam (`bbx/contracts.py`).
4. `docs/03-LADDER.md` — your rungs, their acceptance tests, ship lines.
5. `docs/05-EVALUATION.md` before touching any number; `docs/06-DEMO-90S.md` before any UI work.
6. `docs/11-ROADMAP.md` — the gate order, the leader's decisions, and how to pick "what next". Read it
   before claiming anything across a stage boundary. **A stage opens only when the leader says so.**

Skills live in `.agents/skills/` and load on demand: `rung` (claim → branch → acceptance → log → PR),
`sync` (before new work or on conflict), `eval-gate` (before claiming a number), `domain` (terms),
`demo` (the 90-second script).

## Owners

| Path | Owner |
|---|---|
| `bbx/loop.py` `bbx/metrics.py` `bbx/evals.py` `bbx/cli.py` `bbx/ui/**` `tests/test_loop.py` `tests/test_metrics.py` `tests/fixtures/**` | **G** generalist (codex-a) |
| `bbx/belief.py` `bbx/selectors.py` `bbx/identify.py` `bbx/smc.py` `bbx/surrogate.py` `bbx/amortized.py` `tests/test_belief.py` `tests/test_selectors.py` `tests/test_identify.py` | **O** opencode seat |
| `bbx/sim.py` `bbx/family.py` `bbx/changes.py` `bbx/resistors.py` `tests/test_sim.py` `tests/test_family.py` `tests/test_changes.py` | **B** physics (codex-b) |
| `bbx/contracts.py` `bbx/verify.py` `tests/test_contracts.py` `tests/test_boot.py` `docs/**` `prompts/**` `.agents/skills/**` `knowledge/**` | **I** integrator — changes go through an ADR; the integrator writes no code |
| `progress/<each own file>` | each seat appends to its own |

## Hard rules
1. Edit only files you own. A contract change starts as `docs/adr/NNNN-*.md` and the integrator lands it first.
2. Never edit `docs/03-LADDER.md` and never edit another agent's progress file. Claim by appending to `progress/<you>.md`.
3. The inference path never sees the hidden `WorldSpec`; it receives `Observation`s only. No hidden features in a `/world` API response.
4. No number in prose without a command behind it: `uv run bbx eval …` → `docs/RESULTS.md`.
5. Branch `r/<RUNG>-<slug>`, commits `[R-05] …`, one rung per branch, merge within a day.
6. A rung without an acceptance test is not a rung — add the test, or ask the integrator.
7. Do not claim a rung from a stage the leader (the user) has not opened with `GATE … PASSED — open
   stage N` (docs/11-ROADMAP.md). Your own stage's empty queue means: review, report, wait.

## Commands
`uv sync` · `uv run pytest` · `uv run bbx verify` · `uv run bbx demo --scenario mini --budget 6` · `uv run bbx eval --n-worlds 50 --budget 8 --seed 0`

## When you finish a rung
Run the acceptance test. Commit. Push the branch and open a PR titled `[R-05] <rung>`, body:
what changed / acceptance output / known gaps. Append one line to `progress/<you>.md`:
`DONE R-05 <short sha> <one-line result>`. Then claim the next rung whose deps are done.
Report in 5 lines: rung id · what passed · what is unverified · next rung · blocker.

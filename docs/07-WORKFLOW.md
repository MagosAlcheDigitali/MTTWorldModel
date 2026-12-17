# 07 · Workflow — three agents, one repo, one clock

Repo: `https://github.com/RioluMeltan/MTTWorldModel` · branch `main` is always green.

## Seats
| seat | who | owns | the job in one line |
|---|---|---|---|
| integrator | you + DeepSeek | contracts, loop, metrics, eval harness, UI, docs, ladder, prompts, skills | keeps the seam frozen, the numbers generated, the ladder honest |
| codex-a | Codex teammate 1 | `belief.py`, `selectors.py`, `identify.py`, `smc.py`, `surrogate.py` | inference: posterior, experiment choice, identifiability, adaptation |
| codex-b | Codex teammate 2 | `sim.py`, `family.py`, `changes.py`, `resistors.py` | ground truth: physics, world grammar, hidden changes, second domain |

Ownership is a column in `docs/02-CONTRACTS.md`; edits outside it fail review.

## Why the work is split this way (the evidence, read 17 Dec 2026)
Artificial Analysis, Coding Agent Index comparison Codex vs DSH
(`artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-deepseek-harness`), and the
harness × model field guide (`blog.niradler.com/harness-x-model-field-guide-coding-agents`, 10 Nov 2026):

| | Codex — GPT-6.3 Astra (Max) | DSH — DeepSeek V4.1 Flash 1214 (Max) |
|---|---|---|
| Coding Agent Index | 55 | 49 |
| FrontierCode-AA 2.0 | 45 | 29 |
| Terminal-Bench 4.1 | 66 | 54 |
| SWE-Atlas-QnA-AA (repo Q&A) | 55 | **63** |
| cost per task | $6.20 | **$0.43** (14× cheaper) |
| time per task | 22.7 min | 19.4 min |
| token cache hit rate | 22 % | **97 %** |

The same field guide's harness table says DeepSeek V4.1 Flash shows best in its own CLI (DSH) or Pi
and is an "edge" case inside Codex CLI, while GPT-6.x shows best in Codex. Practical reading:

1. **Codex is the scarce, correct-most-often seat.** Give it the rungs where being right has
   leverage: simulator edge cases (tunnelling, grazing bounces, friction degeneracy), the EIG
   integral and its numerics, calibration, debugging a failing test. One rung per prompt. Do not
   spend Codex on docs or boilerplate.
2. **DeepSeek is the bulk seat.** Docs, ladder, contracts, metrics, eval harness, fixtures, UI
   wiring, reading and triaging, the write-up. At 1/14 the cost it can afford many short,
   reversible iterations — and its Q&A score is the one place it *beats* Codex, which is why the
   integrator seat also chases the cross-module "how does X actually work" questions.
3. **Escalate by task shape, not by preference.** A task that turns out to be five small files
   stays on DeepSeek; the moment it is *one hard, load-bearing bug* it moves to a Codex seat and
   the integrator takes the next rung.

## Mechanics
**Branch** — `r/<RUNG>-<slug>`, e.g. `r/R-05-selectors`. Created from an up-to-date `main`.
**Commit** — `[R-05] <imperative summary>`; one rung per branch; merge within a day of opening.
**Claim** — append to `progress/<you>.md`: `CLAIM R-05 2026-12-18T09:10Z`. Never touch
`docs/03-LADDER.md` — the integrator ticks `[~]` / `[x]` from those lines.
**PR** — title `[R-05] selectors`; body = *what changed / acceptance output / known gaps*. If the
acceptance command did not run, the PR is a draft and says so.
**Merge** — the integrator merges (squash) in dependency order; the owner resolves conflicts in
their own files. A branch older than 24 h without a PR is rebased or dropped.
**Blocked** — append `BLOCKED R-11 waiting on R-04 (<codex-b>)` and take the next unblocked rung.
Do not start a rung whose deps are `[ ]`; do not "temporarily stub" another owner's module.
**Contract change** — ADR first (`docs/adr/0000-template.md`), PR containing only the ADR +
`bbx/contracts.py` + `tests/test_contracts.py`, integrator lands it, everyone rebases.
**Tests** — nobody edits another owner's test file; nobody deletes or loosens a test.

## Sync cadence (three machines, no shared filesystem)
Two sync points a day, 12:00 and 20:00 HKT. At each one, every seat does exactly this
(`prompts/03-sync.md`, also as the `sync` skill):
1. `git fetch origin && git checkout main && git pull --rebase && git checkout -`
2. `uv sync && uv run pytest -q` — must be green; if not, stop and report, do not "fix" it.
3. Append `SYNC <UTC> main=<short sha> tree=clean|dirty` to `progress/<you>.md`.
4. On conflict in a file you do not own: `git checkout main -- <that file>` and tell the owner.
5. Post the 5-line report: current rung · what passed · what is unverified · next rung · blocker.

## Your plan ✎ what changed and why
| your plan | what we do instead | why |
|---|---|---|
| one repo all three push to | one repo, **path ownership** + one branch per rung | three agents on one branch overwrite each other with no error — the damage is silent |
| one progress doc everyone ticks in | per-agent append-only logs; the integrator is the **single writer** of `docs/03-LADDER.md` | a shared checklist is a merge conflict on every single commit |
| "ladder never stops" | ladder keeps growing, but it has **ship lines S1–S3** and a rule that nothing from tier 3 opens before S2 | an open-ended ladder lets a team climb to QoL while the five demo beats are unbuilt |
| one prompt per teammate at the start | start prompt **plus** a sync prompt **plus** an end prompt | without a sync prompt three agents drift and re-do each other's work; without an end protocol an agent mid-rung does not stop cleanly |
| "end is not stringent" | a written freeze protocol (`docs/09-WRAP-UP.md`) and a fixed submission-ready date | "we'll wrap up when it feels done" is how hackathons submit at 04:00 with a broken demo |
| prompt installs and starts | start prompt ends with ONE named rung and its acceptance test | a prompt that says "start developing" produces a plan document; a prompt that names R-03 produces a belief module |
| docs "detailing everything" | one doc per question, the seam in one file, the numbers in one generated file | the more prose, the less of it anyone reads; a doc set that does not fit in a context window is an archive |
| DeepSeek = cheap seat | cheap **and** integrated: owns contracts, loop, eval, UI, docs, ladder | the integrator is the only seat that sees all three surfaces; making it the optimizer of the seam is what keeps the cost advantage |

## Failure modes we expect (and the antidote in this repo)
- **Agents re-litigate the design mid-build.** → `docs/08-OPEN-QUESTIONS.md` is the only place a
  doubt goes; the direction is closed until the integrator moves it.
- **Agents build more than they understand.** → every rung has an acceptance test; the owner of a
  demo beat must be able to answer "why this probe, why a world model?" without notes
  (`docs/06-DEMO-90S.md` must-say sentences).
- **Integrator becomes the bottleneck.** → nobody waits on the integrator to code: ownership is per
  file; the integrator's files are exactly the wiring, and the ladder is the only thing only it writes.
- **The contract drifts.** → ADR + one PR + rebase; `tests/test_contracts.py` is the executable copy.
- **Rung inflation.** → tier gates; an unplaced idea goes to Parking and is not work.
- **A silent number.** → `uv run bbx report-check` (R-20) fails when prose and RESULTS.md disagree.

# 0002 · One repo, path ownership, a single-writer ladder

**Status:** accepted · seat list amended by 0005 (four owners; integrator writes no code) · ladder
single-writer and integrator-merge rules amended by 0006 (owner ticks own row, author self-merges,
gates auto-advance)
**Date:** 2026-12-17
**Owner:** integrator

## Context
Three agents on three machines (two Codex, one DeepSeek) share one GitHub repo and must develop in
parallel for ~3 weeks. Their failure mode is not a bad design — it is silent overwriting: two agents
editing the same file, or a shared checklist that conflicts on every commit.

## Decision
1. **One repo** (`RioluMeltan/MTTWorldModel`), one frozen seam `bbx/contracts.py`, path ownership
   per seat (`docs/02-CONTRACTS.md`).
2. **One branch per rung** (`r/R-05-selectors`), commit prefix `[R-05]`, PR into `main`, merged by
   the integrator within a day.
3. **Single-writer ladder**: only the integrator edits `docs/03-LADDER.md`; agents claim with
   append-only lines in `progress/<seat>.md`.
4. **Contract change = ADR first**, landed before anyone builds on it.
5. Repo skills live in `.agents/skills/` (the open agent-skills standard; Codex loads them from the
   repo root automatically).

## Alternatives rejected
| alternative | why not |
|---|---|
| Three repos per module | needs a published contract package, version pinning, three CIs; too much overhead for 3 weeks |
| Shared STATUS.md checklist everyone ticks | a merge conflict on every commit, from three machines |
| Shared branch, no ownership | silent overwrite; the damage is invisible in review |
| GitHub Issues as the only queue | the queue would live outside the repo the agents read; the ladder must be one file they can parse |

## Consequences
- Every rung maps 1:1 to a branch and a PR → a traceable history: rung → commit → acceptance output → RESULTS row.
- The integrator is on the critical path for ladder edits and contract changes only — not for other
  people's code.
- **Which earlier claims die:** none (first ADR set).
- Cost: ~10 minutes per rung of merge and rebase overhead; worth it against silent overwrites.

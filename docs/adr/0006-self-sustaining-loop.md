# 0006 · Self-sustaining loop: owner ticks its own row, author self-merges, gates auto-advance on evidence

**Status:** accepted — **amends 0002** (its single-writer ladder and integrator-merged PRs die; the rest of 0002 survives)
**Date:** 2026-12-17
**Owner:** integrator · requested by: user

## Context
0002 made the integrator the single writer of `docs/03-LADDER.md` and the merger of every PR. With
the integrator now a docs-only seat that no seat waits on, those two rules turn into a round-trip:
every tick, every merge and every stage opening needs the integrator or the leader in the loop.
The user asked the flow to be **self-sustaining** — each seat always knows its next move — while the
leader keeps the calls.

## Decision
1. **Owner-ticks-own-row.** A seat edits only the Status cell of its own rung's row in
   `docs/03-LADDER.md`: `[ ]` → `[~]` on claim, `[~]` → `[x]` on done, in the same branch/PR. One owner
   per row → single-line edits, no real conflict. The integrator spot-checks.
2. **Author self-merges** once the acceptance output is in the PR body. The leader or the integrator
   may block with a one-line comment; otherwise nobody waits.
3. **Stages 1 → 2 → 3 → R-38 advance themselves on green evidence.** The seat that lands a stage's last
   rung runs the gate command (`docs/11-ROADMAP.md`), writes `GATE Sx …` in its `progress/<seat>.md`,
   and rewrites the `STATE` line at the top of `docs/03-LADDER.md` (`STAGE N+1 open · gate passed: Sx`).
   Evidence not green → `GATE Sx FAILED <missing>`, stage does not open.
4. **Leader keeps:** `HOLD STAGE N` / `RELEASE` / `CUT R-xx` (`[!]`) / `PARK <idea>` / `REASSIGN` /
   `WRAP` / `DOMAIN: A|B` (at S1) / `OPEN STAGE 4|5` / `PULL R-xx`. Stages 4 and 5 never auto-open.
5. The `O` seat (OpenCode, this machine) still commits and the **user** reviews, ticks and pushes —
   that review is the user's own gate, not a bottleneck for the other seats.

## Alternatives rejected
| alternative | why not |
|---|---|
| keep the single-writer ladder | every tick and stage opening waits on the integrator; the loop stalls whenever it is offline |
| a bot / chat command that opens gates | new infrastructure to trust; the evidence is already a command output in the repo |
| auto-merge PRs with no acceptance output | the evidence turns into a self-report (docs/01 rule 3) |
| fully autonomous stages | stage 4/5 are optional and stage 5 is pure polish — they should cost the leader a decision |

## Consequences
- **Which earlier claims die:** 0002's "single-writer ladder" and "the integrator merges" are replaced;
  its path ownership, one-branch-per-unit, ADR-first contract changes and frozen seam survive.
  `docs/02-CONTRACTS.md` ownership row for the ladder, `docs/07` Mechanics (Claim/Merge), `AGENTS.md`
  rules 2/5/7→9, the `rung` and `sync` skills and the start prompts are updated to match.
- A seat can now go from "last rung merged" to "next stage claimed" with no message from anyone; the
  leader's `HOLD` is the only thing that stops it.
- Risk accepted: two seats editing adjacent ladder rows can produce a trivial rebase conflict — keep
  both rows' edits. The STATE line is written by one seat at a time (the stage's last-rung owner).

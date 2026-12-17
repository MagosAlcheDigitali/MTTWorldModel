# 0003 · Pacing is backwards from "submission-ready 10 Jan 2027"

**Status:** superseded by [0004](0004-mvp-28-dec.md) — the 28 Dec MVP date replaces the assumed 10 Jan pace; the tier order survives
**Date:** 2026-12-17
**Owner:** integrator

## Context
The organiser publishes the semi-final (22–24 Jan 2027, Guangzhou) and an "online qualifier, code +
write-up or video before the final" with **no date**. Planning against the latest possible date is
how teams submit a broken demo at 04:00.

## Decision
Work backwards from **Sat 10 Jan 2027 = submission-ready**, then freeze.

| window | goal | exit |
|---|---|---|
| 17–21 Dec | Tier 1 + S1 | loop runs, eval table v1 exists, UI v1 |
| 22 Dec – 3 Jan | Tier 2 + S2 | 90 s five-beat demo runs live 3× |
| 4–10 Jan | Tier 3 + write-up + video + submission | report-check exits 0; package sent |
| 11–21 Jan | frozen; rehearsal, offline/projector tests; in-person plan | no code on main |
| 22–24 Jan | Guangzhou; tier-4 rungs only as the days allow | demo frozen at S2 |

## Alternatives rejected
| alternative | why not |
|---|---|
| plan to the semi-final date | leaves zero slack for the qualifier, which may close a week before |
| no dates, ladder only | an open ladder has no forcing function; the ship lines need dates behind them |

## Consequences
- If Q1 turns out earlier than 10 Jan, Tier 3 (R-16…R-21) is cut whole and S2 is the submission.
- If Q1 is later / no qualifier, the S1–S2 dates move later but the order never changes.
- **Which earlier claims die:** none yet — this ADR fixes a budget for everything else.

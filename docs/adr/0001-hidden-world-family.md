# 0001 · The hidden world is a 2D ball board

**Status:** accepted (default — confirm with Q2 in docs/08-OPEN-QUESTIONS.md)
**Date:** 2026-12-17
**Owner:** integrator

## Context
The judge needs a world the AI cannot see, with rich enough structure that active probing is
non-trivial, cheap enough to simulate thousands of times per decision (EIG needs that), and visual
enough to carry the demo. The prior conversation named three candidates: a 2D physics sandbox with
hidden obstacles/friction, a hidden water network (WNTR/EPANET), a hidden resistor network; plus a
rejected option: the judge draws an arbitrary world.

## Decision
The world is a **2D board** (12 × 8, y grows downward) with a 4 × 3 lattice of slots. A world is
exactly 1 peg + 1 wall + 1 friction cell on distinct slots (1 320 worlds for the default grammar in
`bbx/family.py`). Probes: 3 entries × 3 angles × 3 speeds = 27. Observations: exit_x, exit_speed,
flight_time with Gaussian sensor noise (`SensorConfig`).

## Alternatives rejected
| alternative | why not |
|---|---|
| Arbitrary judge-drawn world | infinite hypothesis space; posterior over nothing; not defensible live |
| Water network (WNTR/EPANET) first | strongest real-world story, but Python hydraulic sims are 100–1000× slower per rollout; EIG needs thousands; heavy dependency on day one. Returns as R-21/R-27, never the core |
| Resistor network first | cleanest identifiability math, static (no dynamics, no flight time), weakest spectacle; kept as the R-21 second domain |
| Continuous-parameter worlds (arbitrary positions/radii) | needs SMC from day one (R-16) — an inference problem before any inference exists |

## Consequences
- Fast, deterministic, CPU-only rollouts; the default family is fully enumerable → exact Bayes works
  from day one (R-03), and SMC is a later, gated rung (R-16).
- Identifiability is **constructed**: with 27 probes and 3 observed channels, ambiguous pairs exist
  (a peg in a never-reached corner, say) and the demo uses scenario `ambig` (R-11). If the rate
  turns out ≈ 0, kill criterion K2 fires.
- Scope is a toy physical system on purpose: the real-world anchor is a labelled slide (R-27), not
  a field claim.
- Any change to the grammar/probe count changes every number in RESULTS.md and needs a new ADR.

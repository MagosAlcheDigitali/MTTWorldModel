---
name: domain
description: Use when you need to know what a term means in this repo — world, family, probe, observation, belief, EIG, equivalence class, identifiability, counterfactual, calibration — or the physics and likelihood conventions.
---

# The domain, in one page

**The box.** A 12 × 8 board, 4 × 3 lattice of slots, y grows **downward**. A hidden world is
exactly 1 peg (circle, radius `Feature.param`), 1 wall (axis-aligned square block, half-size
`Feature.param`) and 1 friction cell (speed decays `v *= exp(-mu·ds)` inside the slot) on **distinct**
slots → 12·11·10 = **1 320 worlds**. The judge picks one and seals it.

**The probe.** `Probe(entry, angle, speed)`: entry 0..2 across the top edge, angle degrees from
straight down (+ steers right), speed. 3 × 3 × 3 = **27 allowed probes**. Use
`Probe.launch_velocity()` — never re-derive the trig.

**The observation.** `[exit_x, exit_speed, flight_time]`; if the ball has not left by `T_MAX` the
episode records `timeout=True` and the vector is `[-1, 0, flight_time]`. Sensors add Gaussian noise
per channel (`SensorConfig.corrupt`), and a channel with `observe=False` is **not** in the likelihood.

**What the agent sees.** Observations (and the public probe space + sensor config). Never the
`WorldSpec`. If your function takes a hidden world, you are on the judge side.

**Belief.** A posterior over the candidate set. `entropy()` in bits (`log2`). `EIG(a) = H(belief) −
E_y[H(belief | y_a)]` — how much probe `a` is expected to cut the entropy. `rationale` carries that
number so the judge can read why the probe was chosen.

**Equivalence class.** Worlds whose noiseless answers are identical on **every** probe in the space
(`atol=1e-6`), for the current observation model. Size > 1 means: *no allowed probe can separate
them* — the agent must say so rather than pick one. `identifiability_rate` = share of worlds whose
class has size > 1.

**Counterfactual.** A prediction for a probe not executed in the episode, made **before** the
simulator runs it. Judged by `cf_rmse_x`, `cf_rmse_speed` and `cf_coverage` (90 % interval).

**Calibration.** `ece` of MAP confidence `max_i w_i` against whether MAP ∈ true class.

**`probes_to_identify`.** First step where posterior mass on the true **class** (not the exact
world) is ≥ 0.9; else `B+1`.

**Change event.** `ChangeEvent(at_step, world_after)` — a secret edit after step `at_step`. Detection
latency = probes from the change to the "model invalid" flag; a flag in a no-change control episode
is a false alarm.

Full definitions: `knowledge/GLOSSARY.md`, `docs/05-EVALUATION.md`. If a term you need is missing,
add it there (an ADR if it changes a contract) rather than inventing a private meaning.

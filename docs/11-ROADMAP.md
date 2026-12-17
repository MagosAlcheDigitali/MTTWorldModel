# 11 · Roadmap — from the boot to the last rung, in gates (no dates)

The MVP date (28 Dec) is the only dated gate. Everything after it is **gate-driven**: a stage opens
when the previous gate's evidence exists and **the leader says open** — not when a calendar says so.
Stages, rungs and acceptance tests are what the seats follow. The ladder (`docs/03-LADDER.md`) is
the queue; this file is the order in which queues may open and who opens them.

**Roles.** **Leader = the user.** Seats: `O` opencode (inference) · `G` generalist · `B` physics ·
`I` integrator (Hermes — docs, ladder, ADRs, no code). The leader may: open a stage, cut rungs,
reassign a rung's Owner, call WRAP, or append to Parking. Nobody else changes the stage. The
integrator writes the decision into `docs/03-LADDER.md` (and an ADR if a contract or a claim changes).

## How any seat decides "what next" (the loop, every time)
1. Sync (docs/07): fetch, rebase on `main`, `uv run pytest -q` green, append `SYNC`.
2. Look at `docs/03-LADDER.md`: the highest rung with status `[ ]`, **your owner letter**, all deps
   `[x]`, **and its stage is open** (a stage is open when the leader has posted `GATE … PASSED — open
   stage N`, or it is already the current stage). Claim it: `CLAIM R-xx <UTC>` in `progress/<you>.md`.
3. Branch `r/<RUNG>-<slug>`, build to the acceptance cell, PR, `DONE`.
4. Nothing claimable for you?
   - a dep is a stub → append `BLOCKED R-xx waiting on R-yy (<seat>)` and take the next unblocked
     rung of an open stage;
   - your stage's queue for you is empty → say so in the 5-line report ("queue empty — awaiting
     gate N") and do the one non-rung job you always have: review another seat's open PR, reread
     your `knowledge/CONCEPTS.md` rows, check the demo script still matches what exists;
   - the leader has not opened a new stage → do **not** start a later stage's rung. Parking is
     where an idea goes; the ladder is where work comes from.
5. After every stage gate the leader may reassign Owners (a rung's Owner cell changes). Check the
   ladder again after any message from the leader.

## The stages

### Stage 0 — Boot (done)
`R-00`. Evidence: `uv run pytest` 19 passed, `uv run bbx verify` lists 9 stubs, docs 00–11, prompts,
skills, `knowledge/CONCEPTS.md`, ADRs 0001–0005.

### Stage 1 — Core loop → gate **S1** · rungs R-01 … R-08
| who | rungs, in order |
|---|---|
| B | R-01 sim-core → R-02 family → R-04 predict-grid |
| O | R-03 belief → R-05 selectors |
| G | R-08 ui v1 (fixture trace, unblocked) → R-06 loop → R-07 eval v1 |

**Gate S1 evidence** (a command's output, not a feeling):
`uv run bbx demo --scenario mini --budget 6` identifies the true class in ≤ 6 probes at seed 0;
`uv run bbx eval --n-worlds 50 --budget 8 --seed 0` writes RESULTS.md with the four baselines in
< 5 min on the generalist's laptop, and a second run reproduces the numbers; `uv run bbx demo --serve
--trace tests/fixtures/trace_mini.json` renders the page; `uv run pytest -q` green;
`uv run bbx verify` shows R-01…R-08 modules implemented.
**Leader at S1:** confirm the evidence, then — the one time it is still cheap — confirm or change the
world domain (docs/10; default A, recommendation B; a change re-opens the B rungs only).
**Cut if behind:** simplify R-08 to a table (no canvas). Never cut R-06 or R-07.

### Stage 2 — The five hero beats → gate **S2 = the MVP** · rungs R-09 … R-15
| who | rungs, in order |
|---|---|
| G | R-09 judge-builder → R-14 open-the-box → R-15 spectacle |
| O | R-11 identifiability → R-12 sensor advisor → R-10 counterfactual (code side) |
| B | R-13 change injection (code side) |
G owns the loop wiring and the UI side of R-10/R-13; O owns the detection logic of R-13.

**Gate S2 evidence:** the 90-second script (`docs/06-DEMO-90S.md`) runs **live 3× back to back, each
≤ 90 s, `--seed 0`, no manual fixups**; `demo-out/90s.mp4` recorded; RESULTS.md table current; the
reveal screen shows numbers read from the trace; the no-change control episode reports 0 false alarms.
Then **WRAP (W-MVP, docs/09 steps 1–4):** seat FINAL blocks, merge, `bbx eval` re-run, tag, the
submission package **and the learning packs**.
**Leader at S2:** (1) does a person who has not read the docs understand it? (2) which claims may be
quoted (only those with a RESULTS row)? (3) after the submission: open Stage 3, or open Stage 4, or go
straight to Stage 6.
**Cut if behind:** R-15 first (animation polish), then R-14 simplified. Never R-11, R-12, R-13.

### Stage 3 — Depth a technical judge can pull on → gate **S3** · rungs R-16 … R-21
| who | rungs, in order |
|---|---|
| O | R-16 SMC → R-17 surrogate → R-18 amortised posterior |
| G | R-19 cost / value of information → R-20 ablations + report-check |
| B | R-21 second domain (resistor network) |

**Gate S3 evidence:** `uv run bbx eval --n-worlds 100 --budget 8 --seed 0 --all` regenerates every
number; `uv run bbx report-check` exits 0; every claim quoted in `docs/00-BRIEF.md` §Evidence has a
row; R-16's row exists; R-17/R-18 have a verdict **either way** (win or honest loss).
**Leader at S3:** accept the negative results and write them; decide whether a second domain is
worth B's time; decide whether to open Stage 4 now, open Stage 5 (QoL), or prepare the final WRAP.
**Cut if behind:** R-18 to "future work", R-17 to a paragraph in the write-up; R-21 only if B is ahead.

### Stage 4 — Stretch (the awe rungs) · rungs R-22 … R-27
**Opened by the leader only**, usually around the in-person event, one rung at a time.
R-22 live hardware (B, XL — only if the parts exist and were tested) · R-23 beat-the-AI (G) ·
R-24 plain-language "why this probe" (G) · R-25 parallel probes (B; contract change → ADR first) ·
R-26 3D box render (G) · R-27 real-anchor slide (G, labelled synthetic).
**Gate rule:** each rung's acceptance test passes **and the 90 s demo still runs ≤ 90 s after adding
it** (re-rehearse after each). **Default is to skip this stage**; nothing here is on the path to S3.

### Stage 5 — Quality of life · rungs R-28 … R-37
**Opened by the leader** when every ship line that matters is met and there is slack. The list and
the one rule are in `docs/03-LADDER.md` §Tier 5: *a judge uses it in the demo without being told it
exists, and the 90 s run gets no slower.* The leader closes this stage by calling WRAP.

### Stage 6 — The final rung · **R-38** (final pack & freeze)
`R-38` is the last rung of the ladder: assemble the final submission package, the learning packs,
the rehearsal and the tag (`docs/09` steps 1–4). Owner `I`, with every seat's `FINAL` block. When
`R-38` is `[x]`, the ladder is done; after that only a demo-breaking fix or a README link changes.

## Per-seat full queue (so every seat can see its whole path)
| seat | queue, in stage order | after the list ends |
|---|---|---|
| **B** physics | R-01 · R-02 · R-04 ‖ R-13 (injection) ‖ R-21 ‖ R-22 (stage 4) · R-25 (stage 4) | review, or the leader reassigns an Owner; then "queue empty" line |
| **O** inference | R-03 · R-05 ‖ R-11 · R-12 · R-10 (code) ‖ R-16 · R-17 · R-18 | as above |
| **G** generalist | R-08 · R-06 · R-07 ‖ R-09 · R-14 · R-15 ‖ R-19 · R-20 ‖ R-23 · R-24 · R-26 · R-27 ‖ R-28…R-37 | as above |
| **I** integrator | ladder ticks from `progress/*.md`; ADRs; the S3 write-up table; R-38 pack; learning-pack prompt; reviews | keeps the ledger true |

(`‖` marks a stage boundary — don't cross it without the leader's `GATE … PASSED — open stage N`.)

## The leader's loop — what the user does along the way
- **Between gates:** read the 5-line reports (current rung · passed · unverified · next · blocker);
  answer blockers in one line; keep the ladder's Owner column honest through the integrator.
- **At a gate:** collect the gate evidence above (command output, not self-report), then post one of:
  - `GATE S1 PASSED — open Stage 2` (and, at S1 only, `DOMAIN: A` or `DOMAIN: B` …)
  - `CUT R-14, R-15 — advance` (name what dies; the integrator marks `[!]`)
  - `OPEN STAGE 4 — pull R-26` (one rung at a time)
  - `WRAP` (→ `docs/09`, every seat's `FINAL`)
  - `PARK <idea>` (a one-line idea appended under Parking, not built)
- **Rule of the leader:** a stage opens on evidence, not on hope. If the evidence command has not run,
  the answer is "not yet".
- **If a seat is stuck or wrong:** the leader may reassign a rung (Owner cell) — do this before
  debugging someone else's module.

## What is not in a stage
Parking ideas (R-40+), hardware the team does not own, anything that changes a claim without a
RESULTS row, and any rung claimed from a stage the leader has not opened.

Goal: Implement the inference core of BLACK BOX in bbx/belief.py and bbx/selectors.py — a Bayesian
posterior over candidate hidden worlds (rung R-03) and three experiment selectors (rung R-05) — with
unit tests. After this module `uv run pytest -q` includes tests/test_belief.py and
tests/test_selectors.py, `uv run bbx verify` lists bbx/belief.py and bbx/selectors.py as
implemented, and a selector's rationale carries the expected-information number the UI will show.

Read: AGENTS.md · docs/00-BRIEF.md · docs/01-PRINCIPLES.md (rules 2, 3, 5) · docs/02-CONTRACTS.md
(the encodings and the Belief / Selector / Predictor protocols) · docs/03-LADDER.md rows R-03 and
R-05 (their acceptance cells are your spec) · docs/05-EVALUATION.md · knowledge/GLOSSARY.md ·
bbx/contracts.py · bbx/belief.py · bbx/selectors.py · tests/test_contracts.py

Do:
1. Audit the two stubs and bbx/contracts.py; list what exists and what is missing. Do NOT edit
   bbx/contracts.py, bbx/sim.py, bbx/family.py, bbx/loop.py or anything in docs/ except the Status
   cells of your own rows (R-03, R-05) in docs/03-LADDER.md (tick `[~]` on claim, `[x]` on done) —
   if the contract lacks something you need, stop and report exactly what is missing.
2. R-03 — ExactBelief(worlds, predictor, log_prior=None) in bbx/belief.py.
   - predictor is the contracts.Predictor callable: predictor(worlds, probes) -> ndarray (W, P, 3)
     of noiseless observation vectors; for one probe pass [probe].
   - update(probe, obs, sensor): add the log likelihood per world. Likelihood = product of
     independent normals on the channels where sensor.mask() is True, mean = the world's predicted
     vector for that probe, sigma = sensor.sigma(); drop the constant term. A timeout observation
     is compared using its vector encoding (docs/02-CONTRACTS.md).
   - posterior(), entropy() in bits (log2; 0·log0 = 0), map_index(), and update() returning a NEW
     ExactBelief (never mutate the old one). Numerically stable (subtract the max log-weight before
     exp).
3. R-05 — selectors in bbx/selectors.py, each returning contracts.Selection(probe=…, rationale={…}):
   - RandomSelector(seed): uniform over the probes, reproducible from the seed; rationale
     {"criterion": "random", "entropy_before": H}.
   - MaxDisagreementSelector: the probe with the largest posterior-weighted spread of the exit_x
     prediction; rationale {"criterion": "disagreement", "spread_x": float, "entropy_before": H}.
   - ExpectedInfoGainSelector: EIG(a) = H(p) − Σ_i p_i · H(p(· | y_i)) with y_i = world i's noiseless
     prediction for probe a on the masked channels. Say in the docstring that this is exact in the
     noiseless limit and an approximation under sensor noise. rationale {"criterion": "eig",
     "expected_info_bits": float, "expected_entropy_after": float}.
   - Rationale values must be plain Python floats (JSON-serialisable). All three deterministic given
     a seed.
4. Tests in tests/test_belief.py and tests/test_selectors.py with a stub predictor (a dict of
   vectors — no simulator): exactly the checks in the R-03 and R-05 acceptance cells.
5. Run `uv run pytest -q` and `uv run bbx verify`; paste both outputs.
6. progress/opencode.md: append CLAIM R-03 and CLAIM R-05 lines at the start; DONE lines at the end
   (one per rung, UTC time, short sha, pytest line).

Constraints
- Edit only bbx/belief.py, bbx/selectors.py, tests/test_belief.py, tests/test_selectors.py,
  progress/opencode.md, and the Status cells of rows R-03 and R-05 in docs/03-LADDER.md. numpy only
  — no new dependency. No unseeded randomness.
- Do not import bbx.sim from bbx/belief.py or bbx/selectors.py — the predictor is passed in.
- Branch r/R-03-R-05-inference-core from main. Commit with prefixes "[R-03] …" and "[R-05] …".
  **Commit; do not push** — the user reviews and pushes.
- Do not start R-11 or any other rung after this module.

Acceptance
- `uv run pytest -q` green including the two new test files; `uv run bbx verify` reports
  bbx/belief.py and bbx/selectors.py as implemented.
- A 2-world toy where only probe B separates the worlds: eig and disagreement both choose B, and
  rationale["expected_info_bits"] equals the recomputed entropy drop to 1e-9.

Report: files changed · the two commands with output · the EIG formula as implemented (one line) ·
assumptions · what is unverified.

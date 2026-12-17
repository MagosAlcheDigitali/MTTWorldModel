Goal: Identifiability — partition candidate worlds into behaviourally identical equivalence classes
(rung R-11, equivalence_classes) and rank the added observation that would split an unresolved class
(rung R-12, sensor_advisor) in bbx/identify.py, with tests. After this module the demo can say "two
worlds fit everything, no available probe separates them, and one extra sensor at (x, y) would".

Read: AGENTS.md · docs/02-CONTRACTS.md · docs/03-LADDER.md rows R-11 and R-12 (acceptance cells) ·
docs/05-EVALUATION.md (identifiability_rate) · knowledge/GLOSSARY.md · knowledge/CONCEPTS.md § O ·
bbx/contracts.py · bbx/identify.py · bbx/selectors.py (for the EIG definition from R-05)

Do:
0. Sync first: `git fetch origin && git status -sb`; if behind, `git pull --rebase`; re-read the STATE line and the R-11/R-12 acceptance cells.
1. Audit bbx/identify.py and the predictor interface; list what is missing. Do not edit
   bbx/contracts.py, bbx/loop.py or docs/ — except the Status cells of your own rows (R-11, R-12) in
   docs/03-LADDER.md.
2. R-11 — equivalence_classes(worlds, probes, predictor, atol=1e-6) -> list[list[int]]: two worlds
   are in the same class iff for every probe their predicted 3-vectors agree within atol on the
   masked channels; return groups of world indices in a deterministic order (sorted members, sorted
   groups by first index). Include a small helper `unresolved(belief, classes)` if the UI needs it.
3. R-12 — sensor_advisor(worlds, probes, predictor, cls) -> list[dict]: given a class (list of world
   indices), rank candidate *added observations* that separate its members. Define a small,
   documented candidate set (an extra sensor at a board slot / an extra reading with a tighter
   sigma / a new probe entry) — justify the choice in the docstring. Score = expected information
   gain about class membership per cost (reuse R-05's EIG definition), and verify by predicting
   every class member's response. Return dicts {"kind": str, "where": str, "info_bits": float,
   "cost": float} best first.
4. Tests in tests/test_identify.py: identical worlds → one class; a constructed pair that gives the
   same vector on all 27 probes → one class of size ≥ 2; a pair separated by some probe → two
   classes; the top advice, simulated, splits the class into singletons.
5. `uv run pytest -q` and `uv run bbx verify`; paste both outputs. progress/opencode.md: CLAIM and
   DONE lines for R-11 and R-12.

Constraints: edit only bbx/identify.py, tests/test_identify.py, progress/opencode.md, and the Status
cells of rows R-11/R-12 in docs/03-LADDER.md. Branch
r/R-11-R-12-identifiability. Commit; do not push. Do not start R-16/R-17/R-18.
Note: the R-11 acceptance cell also names `uv run bbx demo --scenario ambig`, which needs R-06
(generalist) — if the loop is not merged yet, say so in the report; the unit tests are the acceptance.

# RESULTS.md — generated, never edited by hand

**Status: not run yet.** Populated by `uv run bbx eval --n-worlds … --budget … --seed …`
(R-07 for the v1 table, R-20 for the full ablation table). When it has run, its header records
`seed`, `N`, `B`, the family config and the `bbx` version, so two runs can be told apart.

## Template (what R-07 must produce)

```
seed=<s>  N=<n>  B=<b>  family: 1 peg, 1 wall, 1 friction on 4x3 slots (1320 worlds)  bbx=<ver>

| baseline      | probes_to_identify ↓ | solved@B | top1_acc | cf_rmse_x ↓ | cf_rmse_speed ↓ | cf_coverage | ece ↓ |
|---------------|----------------------|----------|----------|-------------|-----------------|-------------|-------|
| random        |                      |          |          |             |                 |             |       |
| fixed         |                      |          |          |             |                 |             |       |
| map_only      |                      |          |          |             |                 |             |       |
| disagreement  |                      |          |          |             |                 |             |       |
| eig (ours)    |                      |          |          |             |                 |             |       |

identifiability_rate =            (fraction of worlds whose equivalence class has size > 1)

| change scenario | detection_latency ↓ | recovery_probes ↓ | false_alarm_rate ↓ |
|-----------------|---------------------|-------------------|--------------------|
| eig (ours)      |                     |                   |                    |
```

Metric definitions and the kill criteria behind each column: `docs/05-EVALUATION.md`.

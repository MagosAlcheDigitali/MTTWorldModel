"""The evaluation harness: baselines x metrics -> docs/RESULTS.md. Owner: integrator.

Rungs R-07 (v1), R-20 (ablations). Everything here is seeded and reproducible:

    uv run bbx eval --n-worlds 50 --budget 8 --seed 0
"""

from __future__ import annotations

from . import __version__

METRICS = ("probes_to_identify", "counterfactual_rmse", "ece", "change_latency")
BASELINES = ("random", "fixed", "map_only", "eig")


def run_eval(n_worlds: int = 50, budget: int = 8, seed: int = 0, out: str = "docs/RESULTS.md", **kw) -> str:
    """Run all baselines on `n_worlds` sampled worlds; write the markdown table; return it."""
    raise NotImplementedError("R-07 (integrator): run_eval")

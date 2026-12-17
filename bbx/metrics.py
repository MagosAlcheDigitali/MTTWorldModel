"""Metrics computed from a trace (or a batch of traces). Owner: integrator. R-07, R-20."""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import EpisodeTrace


def probes_to_identify(trace: EpisodeTrace, threshold: float = 0.9) -> int | None:
    """First step at which the MAP posterior crosses `threshold` (None if never)."""
    raise NotImplementedError("R-07 (integrator): probes_to_identify")


def counterfactual_error(predictions: np.ndarray, actuals: np.ndarray) -> float:
    """RMSE over held-out probes of the posterior-predictive mean vs the true simulator."""
    raise NotImplementedError("R-07 (integrator): counterfactual_error")


def expected_calibration_error(probs: np.ndarray, hits: np.ndarray, bins: int = 10) -> float:
    """ECE of the MAP confidence against whether the MAP world is the true world."""
    raise NotImplementedError("R-07 (integrator): expected_calibration_error")


def change_latency(trace: EpisodeTrace) -> dict[str, int | None]:
    """{"detected_after": int|None, "recovered_after": int|None} relative to changed_at."""
    raise NotImplementedError("R-13 (integrator): change_latency")

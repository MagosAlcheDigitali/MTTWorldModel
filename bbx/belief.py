"""Posterior over candidate worlds. Owner: codex-a. Rungs R-03, R-16, R-18."""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import Observation, Probe, SensorConfig, WorldSpec


class ExactBelief:
    """Belief over an enumerated candidate set (satisfies contracts.Belief).

    R-03. Likelihood: product of independent normals on the observed channels of the
    noiseless prediction, using SensorConfig.sigma() and SensorConfig.mask().
    """

    def __init__(self, worlds: Sequence[WorldSpec], log_prior: np.ndarray | None = None) -> None:
        raise NotImplementedError("R-03 (codex-a): ExactBelief.__init__")

    worlds: Sequence[WorldSpec]

    def posterior(self) -> np.ndarray:
        raise NotImplementedError("R-03 (codex-a): ExactBelief.posterior")

    def entropy(self) -> float:
        raise NotImplementedError("R-03 (codex-a): ExactBelief.entropy")

    def update(self, probe: Probe, obs: Observation, sensor: SensorConfig) -> "ExactBelief":
        raise NotImplementedError("R-03 (codex-a): ExactBelief.update")

    def map_index(self) -> int:
        raise NotImplementedError("R-03 (codex-a): ExactBelief.map_index")

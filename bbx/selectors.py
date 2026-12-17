"""Experiment selectors. Owner: codex-a. Rung R-05 (plus R-19 cost-aware).

Every selector has `.name` and `.select(belief, probes, sensor, predictor) -> Selection`.
The rationale dict is shown to the judge, so it must carry the number that drove the choice,
e.g. {"criterion": "eig", "expected_info_bits": 0.41, "expected_entropy_after": 2.10}.
"""

from __future__ import annotations

from typing import Sequence

from .contracts import Belief, Probe, Selection, SensorConfig


class RandomSelector:
    """Baseline: uniform over the probe space (seeded). R-05."""

    name = "random"

    def __init__(self, seed: int = 0) -> None:
        raise NotImplementedError("R-05 (codex-a): RandomSelector")

    def select(self, belief, probes: Sequence[Probe], sensor: SensorConfig, predictor) -> Selection:
        raise NotImplementedError("R-05 (codex-a): RandomSelector.select")


class MaxDisagreementSelector:
    """Baseline: the probe on which the current posterior's predictions disagree most. R-05."""

    name = "disagreement"

    def select(self, belief, probes: Sequence[Probe], sensor: SensorConfig, predictor) -> Selection:
        raise NotImplementedError("R-05 (codex-a): MaxDisagreementSelector.select")


class ExpectedInfoGainSelector:
    """Ours: argmax_a E_w[ H(belief) - H(belief | y_a) ] over the posterior. R-05."""

    name = "eig"

    def select(self, belief, probes: Sequence[Probe], sensor: SensorConfig, predictor) -> Selection:
        raise NotImplementedError("R-05 (codex-a): ExpectedInfoGainSelector.select")

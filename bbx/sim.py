"""Ground-truth physics: a 2D ball on a Board. Owner: codex-b. Rungs R-01, R-04.

Rules that the acceptance tests pin down (docs/03-LADDER.md):
  * start: (entry_x, 0), velocity = probe.launch_velocity(); y grows downward
  * walls at x=0, x=width and y=0 reflect elastically; y=height is the exit line
  * peg at slot centre: circle of radius Feature.param, specular reflection
  * wall feature: square of half-size Feature.param centred on the slot centre, axis-aligned
  * friction feature: inside that slot, speed decays as v *= exp(-mu * ds)
  * give up at t = T_MAX (freeze the constant below) -> Observation(timeout=True)
  * deterministic: same (world, probe) -> same Observation
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import Board, Observation, Probe, WorldSpec

T_MAX = 12.0  # simulated seconds before a probe counts as stuck
DT = 0.01  # integration step, seconds


class BoardSimulator:
    """BoardSimulator satisfies contracts.Simulator."""

    def __init__(self, board: Board | None = None) -> None:
        self.board = board or Board()

    def run(self, world: WorldSpec, probe: Probe) -> Observation:
        raise NotImplementedError("R-01 (codex-b): BoardSimulator.run")

    def simulate_grid(self, worlds: Sequence[WorldSpec], probes: Sequence[Probe]) -> np.ndarray:
        raise NotImplementedError("R-04 (codex-b): BoardSimulator.simulate_grid")

"""The closed loop. Owner: integrator (deepseek). Rungs R-06, R-13 hooks.

One episode = the judge's simulator + a belief over `family` + a selector.
Rules (docs/01-PRINCIPLES.md rule 2): the selector and belief only ever receive observations.
`hidden` is touched only by this function's judge side.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import (ChangeEvent, EpisodeTrace, Probe, ProbeSpace, SensorConfig, Simulator,
                        WorldSpec)


def run_episode(
    hidden: WorldSpec,
    simulator: Simulator,
    selector,
    *,
    family: Sequence[WorldSpec],
    probe_space: ProbeSpace | None = None,
    sensor: SensorConfig | None = None,
    budget: int = 8,
    seed: int = 0,
    change: ChangeEvent | None = None,
    scenario: str = "mini",
) -> EpisodeTrace:
    """Run one closed-loop episode and return its trace. R-06 (change: R-13).

    Acceptance: a spy selector asserts it never receives a WorldSpec for the hidden world;
    with the default scenario `mini` and seed 0, MAP == hidden in <= 6 probes.
    """
    raise NotImplementedError("R-06 (integrator): run_episode")

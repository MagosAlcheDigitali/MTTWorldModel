"""Identifiability: which worlds cannot be told apart by any allowed probe. Owner: codex-a.

Rungs R-11 (equivalence classes) and R-12 (which extra sensor would resolve a class).
Definition used everywhere in this repo:
  two worlds w, w' are equivalent under ProbeSpace P iff for every p in P the predicted
  observation vectors are equal within `atol` (a noiseless, noise-free notion).
"""

from __future__ import annotations

from typing import Sequence

from .contracts import Probe, WorldSpec


def equivalence_classes(worlds: Sequence[WorldSpec], probes: Sequence[Probe], predictor, atol: float = 1e-6) -> list[list[int]]:
    """Partition of world indices into behaviourally identical classes. R-11."""
    raise NotImplementedError("R-11 (codex-a): equivalence_classes")


def sensor_advisor(worlds: Sequence[WorldSpec], probes: Sequence[Probe], predictor, cls: list[int]) -> list[dict]:
    """Rank added observations (new sensor location / new probe type) that separate `cls`.

    Returns a ranked list of dicts, best first:
        {"kind": "sensor" | "probe", "where": ..., "info_bits": float, "cost": float}
    Verified by simulating all class members. R-12.
    """
    raise NotImplementedError("R-12 (codex-a): sensor_advisor")

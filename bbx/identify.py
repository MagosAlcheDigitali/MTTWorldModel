"""Identifiability: which worlds cannot be told apart by any allowed probe. Owner: opencode seat O.

Rungs R-11 (equivalence classes) and R-12 (which extra sensor would resolve a class).
Definition used everywhere in this repo:
  two worlds w, w' are equivalent under ProbeSpace P iff for every p in P the predicted
  observation vectors are equal within `atol` (a noiseless, noise-free notion).
"""

from __future__ import annotations

from typing import Sequence

import numpy as np

from .contracts import Belief, Probe, WorldSpec


def equivalence_classes(worlds: Sequence[WorldSpec], probes: Sequence[Probe], predictor, atol: float = 1e-6) -> list[list[int]]:
    """Partition of world indices into behaviourally identical classes. R-11.

    Two worlds share a class iff for every probe in `probes` their predicted 3-vectors
    agree within `atol` on every channel. Groups and their members are returned in
    ascending index order, groups sorted by their first index.
    """
    n_worlds = len(worlds)
    if n_worlds == 0:
        return []
    probe_list = list(probes)
    if not probe_list:
        return [list(range(n_worlds))]

    raw = np.asarray(predictor(worlds, probe_list), dtype=np.float64)
    expected = (n_worlds, len(probe_list), 3)
    if raw.shape != expected:
        raise ValueError(f"predictor returned shape {raw.shape}, expected {expected}")

    groups: list[list[int]] = []
    representatives: list[int] = []
    for i in range(n_worlds):
        for group_idx, rep in enumerate(representatives):
            if bool(np.all(np.abs(raw[i] - raw[rep]) <= atol)):
                groups[group_idx].append(i)
                break
        else:
            representatives.append(i)
            groups.append([i])
    return groups


def unresolved(belief: Belief, classes: Sequence[Sequence[int]]) -> list[int]:
    """Return the MAP world's class when it is unresolved (size > 1), else an empty list.

    Truthiness tells the UI whether to show the "cannot distinguish" badge; the returned
    indices name the worlds that still fit. R-11 helper.
    """
    idx = belief.map_index()
    for cls in classes:
        if idx in cls:
            return list(cls) if len(cls) > 1 else []
    return []


def sensor_advisor(worlds: Sequence[WorldSpec], probes: Sequence[Probe], predictor, cls: list[int]) -> list[dict]:
    """Rank added observations (new sensor location / new probe type) that separate `cls`.

    Returns a ranked list of dicts, best first:
        {"kind": "sensor" | "probe", "where": ..., "info_bits": float, "cost": float}
    Verified by simulating all class members. R-12.
    """
    raise NotImplementedError("R-12 (codex-a): sensor_advisor")

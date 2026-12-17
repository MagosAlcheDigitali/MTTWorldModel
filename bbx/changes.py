"""Secret changes to the hidden world. Owner: codex-b. Feeds rung R-13."""

from __future__ import annotations

import numpy as np

from .contracts import ChangeEvent, WorldSpec


def make_change(world: WorldSpec, at_step: int, rng: np.random.Generator, kind: str = "move") -> ChangeEvent:
    """Produce the hidden world after a change.

    kind="move": relocate one feature to an empty slot;
    kind="swap": swap a feature's kind (e.g. peg -> friction);
    kind="remove": drop a feature (must leave the family valid: caller may pass min counts).
    The new world must differ from the old one in at least one slot. R-13.
    """
    raise NotImplementedError("R-13 (codex-b): make_change")

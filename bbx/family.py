"""The world grammar: what a hidden world may contain. Owner: codex-b. Rung R-02.

A world is `n_pegs` pegs + `n_walls` walls + `n_friction` friction cells on distinct slots of
the board lattice. That is the whole hypothesis space -- a judge may pick any world from it,
but never one outside it (docs/01-PRINCIPLES.md rule 1).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .contracts import Board, Feature, WorldSpec


@dataclass(frozen=True)
class FamilyConfig:
    board: Board = field(default_factory=Board)
    n_pegs: int = 1
    n_walls: int = 1
    n_friction: int = 1
    peg_radius: float = 0.45
    wall_half: float = 0.9
    friction_mu: float = 0.35


def enumerate_family(cfg: FamilyConfig | None = None) -> list[WorldSpec]:
    """Every canonical world in the family (deterministic order). R-02."""
    raise NotImplementedError("R-02 (codex-b): enumerate_family")


def sample_family(n: int, cfg: FamilyConfig | None = None, rng: np.random.Generator | None = None) -> list[WorldSpec]:
    """n distinct worlds drawn from the family. R-02."""
    raise NotImplementedError("R-02 (codex-b): sample_family")


def log_prior(worlds: list[WorldSpec]) -> np.ndarray:
    """Uniform prior over the candidate set (log probabilities). R-02."""
    raise NotImplementedError("R-02 (codex-b): log_prior")

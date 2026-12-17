"""The world grammar: what a hidden world may contain. Owner: codex-b. Rung R-02.

A world is `n_pegs` pegs + `n_walls` walls + `n_friction` friction cells on distinct slots of
the board lattice. That is the whole hypothesis space -- a judge may pick any world from it,
but never one outside it (docs/01-PRINCIPLES.md rule 1).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from itertools import combinations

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
    cfg = cfg if cfg is not None else FamilyConfig()
    if min(cfg.n_pegs, cfg.n_walls, cfg.n_friction) < 0:
        raise ValueError("feature counts must be nonnegative")

    slots = range(cfg.board.n_slots)
    pegs = tuple(Feature("peg", slot, cfg.peg_radius) for slot in slots)
    walls = tuple(Feature("wall", slot, cfg.wall_half) for slot in slots)
    friction = tuple(Feature("friction", slot, cfg.friction_mu) for slot in slots)
    worlds = []

    for peg_slots in combinations(slots, cfg.n_pegs):
        open_after_pegs = tuple(slot for slot in slots if slot not in peg_slots)
        for wall_slots in combinations(open_after_pegs, cfg.n_walls):
            open_after_walls = tuple(slot for slot in open_after_pegs if slot not in wall_slots)
            for friction_slots in combinations(open_after_walls, cfg.n_friction):
                features = tuple(
                    by_slot[slot]
                    for by_slot, chosen in (
                        (pegs, peg_slots),
                        (walls, wall_slots),
                        (friction, friction_slots),
                    )
                    for slot in chosen
                )
                worlds.append(WorldSpec(features=features).canonical())
    return worlds


def sample_family(
    n: int, cfg: FamilyConfig | None = None, rng: np.random.Generator | None = None
) -> list[WorldSpec]:
    """n distinct worlds drawn from the family. R-02."""
    worlds = enumerate_family(cfg)
    if not 0 <= n <= len(worlds):
        raise ValueError(f"sample size {n} is outside 0..{len(worlds)}")
    rng = rng if rng is not None else np.random.default_rng()
    indices = rng.choice(len(worlds), size=n, replace=False)
    return [worlds[index] for index in indices]


def log_prior(worlds: list[WorldSpec]) -> np.ndarray:
    """Uniform prior over the candidate set (log probabilities). R-02."""
    if not worlds:
        raise ValueError("a uniform prior requires at least one world")
    return np.full(len(worlds), -math.log(len(worlds)), dtype=np.float64)

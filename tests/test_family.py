from collections import Counter
from math import comb

import numpy as np
import pytest

from bbx.contracts import Board, Feature, WorldSpec
from bbx.family import FamilyConfig, enumerate_family, log_prior, sample_family


def test_default_family_size_and_uniqueness():
    cfg = FamilyConfig()
    worlds = enumerate_family(cfg)
    slots = cfg.board.n_slots

    assert len(worlds) == 1320 == comb(slots, 1) * comb(slots - 1, 1) * comb(slots - 2, 1)
    assert len({world.features for world in worlds}) == len(worlds)
    assert worlds == enumerate_family(cfg)


def test_default_worlds_follow_the_canonical_grammar():
    cfg = FamilyConfig()
    expected_params = {"peg": cfg.peg_radius, "wall": cfg.wall_half, "friction": cfg.friction_mu}
    slots = set(range(cfg.board.n_slots))

    for world in enumerate_family(cfg):
        assert world == world.canonical()
        assert len(world.features) == 3
        assert {feature.slot for feature in world.features} <= slots
        assert len({feature.slot for feature in world.features}) == len(world.features)
        assert {feature.kind: feature.param for feature in world.features} == expected_params


def test_custom_grammar_treats_features_of_the_same_kind_as_interchangeable():
    cfg = FamilyConfig(
        board=Board(cols=2, rows=2),
        n_pegs=2,
        n_walls=0,
        n_friction=1,
        peg_radius=0.3,
        friction_mu=0.2,
    )
    worlds = enumerate_family(cfg)
    expected = WorldSpec(
        (Feature("peg", 0, 0.3), Feature("friction", 1, 0.2), Feature("peg", 3, 0.3))
    )

    assert len(worlds) == comb(4, 2) * comb(2, 1)
    assert len(set(worlds)) == len(worlds)
    assert expected in worlds
    for world in worlds:
        assert world == world.canonical()
        assert Counter(feature.kind for feature in world.features) == {"peg": 2, "friction": 1}
        assert len({feature.slot for feature in world.features}) == 3


def test_family_sample_is_reproducible_and_without_replacement():
    worlds = enumerate_family()
    sampled = sample_family(50, rng=np.random.default_rng((7, 0)))

    assert len(sampled) == len(set(sampled)) == 50
    assert set(sampled) <= set(worlds)
    assert sampled == sample_family(50, rng=np.random.default_rng((7, 0)))


def test_uniform_log_prior_is_normalized():
    worlds = enumerate_family()
    prior = log_prior(worlds)

    assert prior.shape == (len(worlds),)
    np.testing.assert_allclose(np.exp(prior), 1 / len(worlds))
    assert np.exp(prior).sum() == pytest.approx(1.0)

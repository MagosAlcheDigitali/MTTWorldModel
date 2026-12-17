import math

import numpy as np
import pytest

from bbx.contracts import Board, Feature, Probe, ProbeSpace, WorldSpec
from bbx.family import enumerate_family
from bbx.sim import T_MAX, BoardSimulator


def test_empty_board_straight_probe():
    sim = BoardSimulator()
    probe = Probe(entry=1, angle=0.0, speed=3.0)

    obs = sim.run(WorldSpec(), probe)

    assert not obs.timeout
    assert obs.exit_x == pytest.approx(ProbeSpace().entry_x(sim.board, probe.entry), abs=1e-6)
    assert obs.exit_speed == pytest.approx(probe.speed, abs=1e-6)
    assert obs.flight_time == pytest.approx(sim.board.height / probe.speed)


def test_mirrored_world_mirrors_exit():
    sim = BoardSimulator()
    left = WorldSpec((Feature("peg", 0, 0.55), Feature("friction", 10, 0.35)))
    right = WorldSpec((Feature("peg", 3, 0.55), Feature("friction", 9, 0.35)))

    a = sim.run(left, Probe(entry=0, angle=0.0, speed=3.0))
    b = sim.run(right, Probe(entry=2, angle=0.0, speed=3.0))

    assert not a.timeout and not b.timeout
    assert a.exit_speed < 3.0
    assert a.exit_x == pytest.approx(sim.board.width - b.exit_x, abs=1e-6)
    assert a.exit_speed == pytest.approx(b.exit_speed, abs=1e-6)
    assert a.flight_time == pytest.approx(b.flight_time, abs=1e-6)


def test_exit_speed_never_exceeds_launch_speed():
    sim = BoardSimulator()
    worlds = (
        WorldSpec(),
        WorldSpec((Feature("peg", 0, 0.7),)),
        WorldSpec((Feature("wall", 6, 0.9),)),
        WorldSpec((Feature("peg", 0, 0.7), Feature("wall", 6, 0.9), Feature("friction", 9, 0.35))),
    )

    for world in worlds:
        for probe in ProbeSpace().probes():
            obs = sim.run(world, probe)
            assert 0.0 <= obs.exit_speed <= probe.speed


def test_same_input_produces_same_observation():
    sim = BoardSimulator()
    world = WorldSpec((Feature("peg", 0, 0.55), Feature("friction", 10, 0.35)))
    probe = Probe(entry=0, angle=0.0, speed=3.0)

    obs = sim.run(world, probe)
    assert not obs.timeout
    assert obs == sim.run(world, probe)


def test_peg_on_straight_path_deflects_ball():
    sim = BoardSimulator()
    world = WorldSpec((Feature("peg", 0, 0.55),))
    probe = Probe(entry=0, angle=0.0, speed=3.0)

    empty = sim.run(WorldSpec(), probe)
    deflected = sim.run(world, probe)

    assert not deflected.timeout
    assert abs(deflected.exit_x - empty.exit_x) > 0.2


def test_friction_on_path_reduces_speed():
    sim = BoardSimulator()
    world = WorldSpec((Feature("friction", 4, 0.35),))
    probe = Probe(entry=0, angle=0.0, speed=3.0)

    empty = sim.run(WorldSpec(), probe)
    damped = sim.run(world, probe)
    slot_height = sim.board.height / sim.board.rows

    assert not damped.timeout
    assert damped.exit_speed < empty.exit_speed
    assert damped.exit_speed == pytest.approx(probe.speed * math.exp(-0.35 * slot_height))
    assert damped.flight_time > empty.flight_time


def test_path_along_slot_edge_does_not_enter_friction_cell():
    sim = BoardSimulator()
    probe = Probe(entry=1, angle=0.0, speed=3.0)
    empty = sim.run(WorldSpec(), probe)

    for slot in (1, 2):
        world = WorldSpec((Feature("friction", slot, 0.35),))
        assert sim.run(world, probe) == empty


def test_trapped_between_block_and_top_wall_times_out():
    sim = BoardSimulator(Board(cols=3))
    world = WorldSpec((Feature("wall", 4, 0.9),))
    probe = Probe(entry=1, angle=0.0, speed=3.0)

    obs = sim.run(world, probe)

    assert obs.timeout
    assert obs.flight_time == T_MAX
    assert obs.vector().tolist() == [-1.0, 0.0, T_MAX]


def test_side_wall_reflection_preserves_speed_and_flight_time():
    sim = BoardSimulator()
    probe = Probe(entry=2, angle=30.0, speed=4.0)
    vx, vy = probe.launch_velocity()
    entry_x = ProbeSpace().entry_x(sim.board, probe.entry)
    exit_time = sim.board.height / vy
    unconstrained_x = entry_x + vx * exit_time

    obs = sim.run(WorldSpec(), probe)

    assert not obs.timeout
    assert obs.exit_x == pytest.approx(2.0 * sim.board.width - unconstrained_x)
    assert obs.exit_speed == pytest.approx(probe.speed)
    assert obs.flight_time == pytest.approx(exit_time)


def test_grid_matches_scalar_observations_exactly():
    sim = BoardSimulator()
    worlds = enumerate_family()[:100]
    probes = ProbeSpace().probes()

    grid = sim.simulate_grid(worlds, probes)

    assert grid.shape == (100, 27, 3)
    assert grid.dtype == np.float64
    expected = np.array([[sim.run(world, probe).vector() for probe in probes] for world in worlds])
    np.testing.assert_array_equal(grid, expected)


def test_grid_preserves_timeout_encoding():
    sim = BoardSimulator(Board(cols=3))
    world = WorldSpec((Feature("wall", 4, 0.9),))
    probe = Probe(entry=1, angle=0.0, speed=3.0)

    grid = sim.simulate_grid([world], [probe])

    np.testing.assert_array_equal(grid, [[[-1.0, 0.0, T_MAX]]])


def test_grid_preserves_empty_axes():
    sim = BoardSimulator()
    world = WorldSpec()
    probe = Probe(entry=0, angle=0.0, speed=3.0)

    assert sim.simulate_grid([], [probe]).shape == (0, 1, 3)
    assert sim.simulate_grid([world], []).shape == (1, 0, 3)
    assert sim.simulate_grid([], []).shape == (0, 0, 3)

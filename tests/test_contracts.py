"""Contracts are frozen: these tests are the executable copy of docs/02-CONTRACTS.md."""

from __future__ import annotations

import numpy as np
import pytest

from bbx.contracts import (Board, ChangeEvent, EpisodeTrace, Feature, Observation, Probe,
                           ProbeSpace, Selection, SensorConfig, StepRecord, WorldSpec)


def test_board_grid():
    b = Board()
    assert b.n_slots == b.cols * b.rows
    xs = [b.slot_center(i)[0] for i in range(b.n_slots)]
    assert min(xs) > 0 and max(xs) < b.width
    assert b.slot_of(*b.slot_center(5)) == 5
    assert b.slot_of(-1, 0.5) is None
    assert b.exit_bin(-1.0) == -1
    assert 0 <= b.exit_bin(11.9) < 6


def test_probe_space_and_kinematics():
    sp = ProbeSpace()
    ps = sp.probes()
    assert len(ps) == len(sp) == 27
    assert ps[0] == Probe(entry=0, angle=-30.0, speed=2.0)
    assert sp.index(ps[7]) == 7
    vx, vy = Probe(entry=0, angle=0.0, speed=2.0).launch_velocity()
    assert vx == 0.0 and vy == 2.0  # y grows downward
    vx, vy = Probe(entry=0, angle=30.0, speed=2.0).launch_velocity()
    assert vx > 0 and vy > 0  # positive angle steers right
    b = Board()
    assert sp.entry_x(b, 0) < sp.entry_x(b, 1) < sp.entry_x(b, 2)


def test_observation_encoding():
    o = Observation(exit_x=3.0, exit_speed=1.0, flight_time=2.0)
    assert o.vector().tolist() == [3.0, 1.0, 2.0]
    assert Observation(exit_x=-1.0, exit_speed=0.0, flight_time=4.0, timeout=True).vector().tolist() == [-1.0, 0.0, 4.0]


def test_sensor_noise_is_reproducible_and_masked():
    b, o = Board(), Observation(exit_x=6.0, exit_speed=2.0, flight_time=3.0)
    s = SensorConfig()
    a = s.corrupt(o, b, np.random.default_rng(1))
    b2 = s.corrupt(o, b, np.random.default_rng(1))
    assert a == b2 and a != o
    blind = SensorConfig(observe=(True, False, True))
    c = blind.corrupt(o, b, np.random.default_rng(1))
    assert c.exit_speed == pytest.approx(o.exit_speed)
    t = Observation(exit_x=-1.0, exit_speed=0.0, flight_time=4.0, timeout=True)
    assert s.corrupt(t, b, np.random.default_rng(1)) == t


def test_world_spec_canonical_and_roundtrip():
    w = WorldSpec(features=(Feature("wall", 3, 0.9), Feature("peg", 1, 0.45)), label="W-001")
    c = w.canonical()
    assert [f.slot for f in c.features] == [1, 3]
    assert WorldSpec.from_dict(w.to_dict()) == w
    with pytest.raises(ValueError):
        Feature("lava", 0)
    with pytest.raises(ValueError):
        Feature("peg", -1)


def test_trace_json_roundtrip():
    step = StepRecord(step=0, probe=Probe(0, 0.0, 2.0), observation=Observation(5.5, 1.2, 3.1),
                      selector="eig", rationale={"expected_info_bits": 0.4, "pick": "a"}, entropy_after=2.1)
    tr = EpisodeTrace(scenario="mini", seed=0, steps=(step,), truth_label="W-001", meta={"budget": 6})
    assert EpisodeTrace.from_json(tr.to_json()) == tr
    assert ChangeEvent(at_step=4, world_after=WorldSpec(), note="x").world_after.features == ()
    assert Selection(probe=step.probe, rationale={"a": 1}).rationale["a"] == 1

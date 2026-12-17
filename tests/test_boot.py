"""Boot checks: every module imports; stubs name their rung; verify() runs."""

from __future__ import annotations

import importlib
import pytest

from bbx.verify import self_check, verify


MODULES = ["bbx.contracts", "bbx.sim", "bbx.family", "bbx.changes", "bbx.belief",
           "bbx.selectors", "bbx.identify", "bbx.loop", "bbx.metrics", "bbx.evals", "bbx.cli"]


@pytest.mark.parametrize("name", MODULES)
def test_import(name):
    importlib.import_module(name)


def test_stub_names_its_rung():
    from bbx.sim import BoardSimulator

    with pytest.raises(NotImplementedError) as e:
        BoardSimulator().run(None, None)
    assert "R-01" in str(e.value)


def test_verify_runs():
    self_check()
    assert verify() == 0

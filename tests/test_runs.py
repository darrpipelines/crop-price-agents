"""Every committed run must still pass its own checks and rebuild to the same files."""

import shutil
from pathlib import Path

import pytest

from handoffs import build_report, check_explanation, check_prices
from handoffs.contracts import CHECKED, HELD_BACK, REPORT

RUNS = sorted(path for path in (Path(__file__).parent.parent / "runs").iterdir() if path.is_dir())


@pytest.mark.parametrize("run", RUNS, ids=lambda run: run.name)
def test_run_rebuilds_to_the_same_files(run, tmp_path):
    copy = tmp_path / run.name
    shutil.copytree(run, copy)
    check_prices.main(copy)
    check_explanation.main(copy)
    build_report.main(copy)
    for name in (CHECKED, HELD_BACK, REPORT):
        assert (copy / name).read_bytes() == (run / name).read_bytes()

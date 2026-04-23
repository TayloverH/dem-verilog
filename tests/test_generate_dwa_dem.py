"""Smoke tests for the DWA DEM SystemVerilog generator."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from _pytest.capture import CaptureFixture
    from _pytest.fixtures import FixtureRequest
    from _pytest.logging import LogCaptureFixture
    from _pytest.monkeypatch import MonkeyPatch
    from pytest_mock.plugin import MockerFixture


def test_generator_writes_expected_module(tmp_path: Path) -> None:
    """The CLI should emit a module whose name reflects the element count.

    Args:
        tmp_path: Pytest temporary directory fixture.
    """
    repo = Path(__file__).resolve().parents[1]
    out = tmp_path / "dwa_dem_g4.sv"
    subprocess.run(
        [
            sys.executable,
            str(repo / "scripts" / "generate_dwa_dem.py"),
            "--elements",
            "4",
            "--output",
            str(out),
        ],
        check=True,
    )
    text = out.read_text(encoding="utf-8")
    assert "module dwa_dem_g4" in text
    assert "elem_en" in text


def test_generator_rejects_small_n(tmp_path: Path) -> None:
    """Element counts below two should fail fast.

    Args:
        tmp_path: Pytest temporary directory fixture.
    """
    repo = Path(__file__).resolve().parents[1]
    out = tmp_path / "bad.sv"
    proc = subprocess.run(
        [
            sys.executable,
            str(repo / "scripts" / "generate_dwa_dem.py"),
            "--elements",
            "1",
            "--output",
            str(out),
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0

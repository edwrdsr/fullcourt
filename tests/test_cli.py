"""Smoke test for the FullCourt command-line entry point."""

import subprocess
import sys
from pathlib import Path


def test_help_command() -> None:
    """Verify that the entry point displays help and exits successfully."""
    entry_point = Path(__file__).resolve().parents[1] / "main.py"
    result = subprocess.run(
        [sys.executable, "-B", str(entry_point), "--help"],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "usage:" in result.stdout
    assert "FullCourt continuous control assurance" in result.stdout

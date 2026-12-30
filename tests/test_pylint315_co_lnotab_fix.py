"""Regression test for pylint Python 3.15 co_lnotab compatibility.

Issue: pylint-dev/pylint#11528 - AttributeError: 'code' object has no attribute 'co_lnotab'
when using pylint -j flag on Python 3.15+.

The root cause is that Python 3.15 code objects no longer have co_lnotab attribute,
causing dill pickling to fail when pickling the PyLinter object for parallel execution.

This test verifies that pylint -j 4 works correctly on Python 3.15 with the dill fix.
"""
import subprocess
import sys


def test_pylint_j4_no_crash():
    """Test that pylint -j 4 does not crash on Python 3.15."""
    result = subprocess.run(
        ["pylint", "-j", "4", "/tmp/test_pylint.py"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, (
        f"pylint -j 4 failed with code {result.returncode}: {result.stderr}"
    )


def test_pylint_j1_regression():
    """Test that pylint -j 1 still works (regression check)."""
    result = subprocess.run(
        ["pylint", "-j", "1", "/tmp/test_pylint.py"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, (
        f"pylint -j 1 failed with code {result.returncode}"
    )


if __name__ == "__main__":
    test_pylint_j4_no_crash()
    print("PASS: test_pylint_j4_no_crash")
    test_pylint_j1_regression()
    print("PASS: test_pylint_j1_regression")
    print("\nAll regression tests passed!")

"""
Test to verify that optimizations output contains no hard-coded speed figures.
"""

import io
import os
import re
import sys
from contextlib import redirect_stdout

# Add the python directory to the path if necessary
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))

from fast_langgraph.optimizations import (
    enable_all_optimizations,
    get_optimization_status,
    print_optimization_report,
)


def test_enable_all_optimizations_output():
    """Test that enable_all_optimizations does not print fixed speed figures."""
    f = io.StringIO()
    with redirect_stdout(f):
        enable_all_optimizations(verbose=True)
    output = f.getvalue()

    # Should not contain speed figures
    assert "2-4x" not in output
    assert "speedup" not in output.lower()


def test_optimization_report_output():
    """Test that print_optimization_report does not print fixed speed figures."""
    f = io.StringIO()
    with redirect_stdout(f):
        print_optimization_report()
    output = f.getvalue()

    # Header should be there
    assert "Fast LangGraph Optimization Report" in output
    # Speed figures or performance estimates should not
    assert "Expected Performance" not in output
    assert "2-4x" not in output
    # Should not contain speedup multipliers like 2.33x or 2.00x
    assert not re.search(r"\d+\.\d+x", output)


def test_get_optimization_status_fields():
    """Test that expected_speedup is removed from the status dictionary."""
    status = get_optimization_status()
    assert "expected_speedup" not in status

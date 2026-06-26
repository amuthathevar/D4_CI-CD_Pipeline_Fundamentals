"""
Unit Tests for the Calculator Module
------------------------------------
This test suite uses `pytest` to verify the functionality of our calculator.
These tests are run automatically by our GitHub Actions CI pipeline whenever
we push code or create a pull request.
"""

import pytest
# We import our calculator functions from the src folder
from src.calculator import add, subtract, multiply, divide


def test_add():
    """Test that addition works correctly with integers and floats."""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(1.5, 2.5) == 4.0


def test_subtract():
    """Test that subtraction works correctly."""
    assert subtract(5, 3) == 2
    assert subtract(1, 5) == -4
    assert subtract(0, 0) == 0


def test_multiply():
    """Test that multiplication works correctly."""
    assert multiply(3, 4) == 12
    assert multiply(-2, 3) == -6
    assert multiply(5, 0) == 0


def test_divide():
    """Test that division works correctly."""
    assert divide(6, 3) == 2.0
    assert divide(-10, 2) == -5.0
    assert divide(5, 2) == 2.5


def test_divide_by_zero():
    """
    Test that dividing by zero raises a ValueError.

    This is an important safety check. If a developer accidentally changes
    the divide function so that it doesn't check for division by zero,
    this test will fail and halt the pipeline.
    """
    with pytest.raises(ValueError) as excinfo:
        divide(10, 0)

    # Check that the error message is exactly what we expect
    assert str(excinfo.value) == "Cannot divide by zero!"

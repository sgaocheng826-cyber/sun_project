import pytest

from math_utils import add, factorial, multiply


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, 1) == 0


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_small():
    assert factorial(5) == 120


def test_factorial_negative_raises():
    with pytest.raises(ValueError, match="非负整数"):
        factorial(-1)

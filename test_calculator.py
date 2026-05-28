import pytest
from calculator import (
    add, subtract, multiply, divide, power, square_root,
    DivisionByZeroError, NegativeSqrtError,
)


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(1.5, 2.5) == 4.0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5
    assert subtract(-3, -3) == 0
    assert subtract(1.5, 0.5) == 1.0


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 999) == 0
    assert multiply(1.5, 2) == 3.0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(-9, 3) == -3.0
    assert divide(1, 4) == 0.25


def test_divide_by_zero():
    with pytest.raises(DivisionByZeroError):
        divide(5, 0)


def test_power():
    assert power(2, 10) == 1024
    assert power(5, 0) == 1
    assert power(3, -1) == pytest.approx(1 / 3)
    assert power(-2, 3) == -8


def test_square_root():
    assert square_root(9) == 3.0
    assert square_root(0) == 0.0
    assert square_root(2) == pytest.approx(1.41421356, rel=1e-6)


def test_square_root_negative():
    with pytest.raises(NegativeSqrtError):
        square_root(-1)

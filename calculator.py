import math


class DivisionByZeroError(ValueError):
    pass


class NegativeSqrtError(ValueError):
    pass


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return a / b


def power(base: float, exponent: float) -> float:
    return base ** exponent


def square_root(n: float) -> float:
    if n < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(n)

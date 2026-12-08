"""Rounding, percentages and equations

School-style rounding, percentages and the quadratic formula.
"""

import decimal
import math


def round_half_up(x, digits: int = 0):
    """Round like in school: halves go away from zero, so 2.5 becomes 3.

    Python's own round() sends halves to the nearest even number
    (round(2.5) == 2) and trips over floating point (round(2.675, 2) == 2.67).
    With digits=0 you get a whole number back.

    >>> round_half_up(2.5)
    3
    >>> round_half_up(2.675, 2)
    2.68
    >>> round_half_up(-1.5)
    -2
    """
    step = decimal.Decimal(1).scaleb(-digits)
    rounded = decimal.Decimal(str(x)).quantize(step, rounding=decimal.ROUND_HALF_UP)
    return int(rounded) if digits <= 0 else float(rounded)


def percent(part, whole, digits=None):
    """Return what percent part is of whole, optionally rounded.

    >>> percent(15, 60)
    25.0
    >>> percent(1, 3, 2)
    33.33
    """
    if whole == 0:
        raise ValueError("percent() cannot work with a whole of 0")
    value = part / whole * 100
    return value if digits is None else round_half_up(value, digits)


def solve_quadratic(a, b, c) -> list:
    """Solve a*x^2 + b*x + c = 0; return the real solutions in increasing order.

    The list has two, one or no elements.

    >>> solve_quadratic(1, -3, 2)
    [1.0, 2.0]
    >>> solve_quadratic(1, 2, 1)
    [-1.0]
    >>> solve_quadratic(1, 0, 1)
    []
    """
    if a == 0:
        raise ValueError("a must not be 0, otherwise it is not a quadratic equation")
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return []
    if discriminant == 0:
        return [-b / (2 * a)]
    root = math.sqrt(discriminant)
    return sorted([(-b - root) / (2 * a), (-b + root) / (2 * a)])

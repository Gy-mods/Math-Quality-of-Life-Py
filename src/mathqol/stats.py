"""Statistics

Mean, median, mode and standard deviation.
"""

import math

from .lists import most_common


def mean(numbers) -> float:
    """Return the average (arithmetic mean) of the numbers.

    >>> mean([1, 2, 3, 4])
    2.5
    """
    numbers = list(numbers)
    if not numbers:
        raise ValueError("mean() needs at least one number")
    return sum(numbers) / len(numbers)


def median(numbers):
    """Return the middle value of the numbers once they are sorted.

    With an even count it is the average of the two middle values.

    >>> median([1, 3, 2])
    2
    >>> median([4, 1, 3, 2])
    2.5
    """
    ordered = sorted(numbers)
    if not ordered:
        raise ValueError("median() needs at least one number")
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def mode(items) -> list:
    """Return the most frequent value(s): most_common() under its math name.

    >>> mode([1, 2, 2, 3, 3])
    [2, 3]
    """
    return most_common(items)


def std_dev(numbers, sample: bool = False) -> float:
    """Return the standard deviation of the numbers (population by default).

    The population formula divides by n, as taught in school. With
    sample=True the sample formula is used, which divides by n - 1.

    >>> std_dev([2, 4, 4, 4, 5, 5, 7, 9])
    2.0
    """
    numbers = list(numbers)
    count = len(numbers)
    if count < (2 if sample else 1):
        raise ValueError("std_dev() needs more numbers")
    average = sum(numbers) / count
    squares = sum((x - average) ** 2 for x in numbers)
    return math.sqrt(squares / (count - 1 if sample else count))

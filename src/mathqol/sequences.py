"""Sequences and combinatorics

Fibonacci and Collatz sequences, Pascal's triangle, factorial, binomial
coefficients, arithmetic and geometric sequences, subsets and permutations.
"""

import itertools
import math


def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number, counting from 0 (0, 1, 1, 2, 3, 5, ...).

    >>> fibonacci(10)
    55
    >>> fibonacci(0)
    0
    """
    if n < 0:
        raise ValueError(f"fibonacci() needs a non-negative index, got {n!r}")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_sequence(count: int) -> list:
    """Return the first `count` Fibonacci numbers.

    >>> fibonacci_sequence(8)
    [0, 1, 1, 2, 3, 5, 8, 13]
    """
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def collatz_sequence(n: int) -> list:
    """Return the Collatz (3n + 1) sequence that starts at n and ends at 1.

    Even numbers are halved, odd numbers become 3n + 1.

    >>> collatz_sequence(6)
    [6, 3, 10, 5, 16, 8, 4, 2, 1]
    """
    if n < 1:
        raise ValueError(f"collatz_sequence() needs a positive whole number, got {n!r}")
    sequence = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        sequence.append(n)
    return sequence


def pascal_triangle(rows: int) -> list:
    """Return the first `rows` rows of Pascal's triangle.

    >>> pascal_triangle(4)
    [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
    """
    triangle = []
    row = [1]
    for _ in range(rows):
        triangle.append(row)
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return triangle


def factorial(n: int) -> int:
    """Return n! = 1 * 2 * ... * n (and 0! = 1).

    >>> factorial(5)
    120
    """
    return math.factorial(n)


def binomial(n: int, k: int) -> int:
    """Return 'n choose k': the number of ways to pick k items out of n.

    >>> binomial(5, 2)
    10
    """
    return math.comb(n, k)


def arithmetic_term(first, difference, n: int):
    """Return the n-th term of an arithmetic sequence (n counts from 1).

    a_n = a_1 + (n - 1) * d. For 3, 5, 7, 9, ... the 10th term is 21.

    >>> arithmetic_term(3, 2, 10)
    21
    """
    return first + (n - 1) * difference


def arithmetic_sum(first, difference, n: int):
    """Return the sum of the first n terms of an arithmetic sequence.

    3 + 5 + 7 + ... + 21 (10 terms) = 120

    >>> arithmetic_sum(3, 2, 10)
    120
    """
    doubled = n * (2 * first + (n - 1) * difference)
    return doubled // 2 if isinstance(doubled, int) else doubled / 2


def geometric_term(first, ratio, n: int):
    """Return the n-th term of a geometric sequence (n counts from 1).

    a_n = a_1 * q^(n - 1). For 3, 6, 12, 24, ... the 5th term is 48.

    >>> geometric_term(3, 2, 5)
    48
    """
    return first * ratio ** (n - 1)


def geometric_sum(first, ratio, n: int):
    """Return the sum of the first n terms of a geometric sequence.

    3 + 6 + 12 + 24 + 48 = 93

    >>> geometric_sum(3, 2, 5)
    93
    """
    if ratio == 1:
        return first * n
    top = first * (ratio ** n - 1)
    if isinstance(top, int) and isinstance(ratio, int):
        return top // (ratio - 1)
    return top / (ratio - 1)


def subsets(items) -> list:
    """Return every subset of the items, from the smallest to the largest.

    For a text you get texts, otherwise lists.

    >>> subsets([1, 2])
    [[], [1], [2], [1, 2]]
    >>> subsets("abc")
    ['', 'a', 'b', 'c', 'ab', 'ac', 'bc', 'abc']
    """
    pool = list(items)
    result = []
    for size in range(len(pool) + 1):
        for combination in itertools.combinations(pool, size):
            if isinstance(items, str):
                result.append("".join(combination))
            else:
                result.append(list(combination))
    return result


def permutations(items, unique: bool = False) -> list:
    """Return every ordering (permutation) of the items.

    For a text you get texts, otherwise lists. With unique=True the repeated
    orderings (caused by repeated items) are left out.

    >>> permutations("abc")
    ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
    >>> permutations([1, 1, 2], unique=True)
    [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    """
    result = []
    seen = set()
    for ordering in itertools.permutations(items):
        if unique:
            if ordering in seen:
                continue
            seen.add(ordering)
        result.append("".join(ordering) if isinstance(items, str) else list(ordering))
    return result

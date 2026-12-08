"""Digits of whole numbers

Sum, product and count of the digits, reversing a number, digital root.
"""


def digits(n: int) -> list:
    """Return the digits of a whole number as a list (the sign is ignored).

    >>> digits(1234)
    [1, 2, 3, 4]
    >>> digits(-907)
    [9, 0, 7]
    """
    if not isinstance(n, int):
        raise TypeError(f"digits() needs a whole number (int), got {n!r}")
    return [int(d) for d in str(abs(n))]


def digit_sum(n: int) -> int:
    """Return the sum of the digits of a whole number.

    >>> digit_sum(1234)
    10
    >>> digit_sum(-505)
    10
    """
    if not isinstance(n, int):
        raise TypeError(f"digit_sum() needs a whole number (int), got {n!r}")
    return sum(int(d) for d in str(abs(n)))


def digit_product(n: int) -> int:
    """Return the product of the digits of a whole number.

    >>> digit_product(1234)
    24
    >>> digit_product(105)
    0
    """
    if not isinstance(n, int):
        raise TypeError(f"digit_product() needs a whole number (int), got {n!r}")
    product = 1
    for d in str(abs(n)):
        product *= int(d)
    return product


def digit_count(n: int) -> int:
    """Return how many digits a whole number has.

    >>> digit_count(1234)
    4
    >>> digit_count(0)
    1
    """
    if not isinstance(n, int):
        raise TypeError(f"digit_count() needs a whole number (int), got {n!r}")
    return len(str(abs(n)))


def reverse_number(n: int) -> int:
    """Return the number with its digits in reverse order (the sign stays).

    >>> reverse_number(1234)
    4321
    >>> reverse_number(1200)
    21
    >>> reverse_number(-56)
    -65
    """
    if not isinstance(n, int):
        raise TypeError(f"reverse_number() needs a whole number (int), got {n!r}")
    reversed_value = int(str(abs(n))[::-1])
    return -reversed_value if n < 0 else reversed_value


def digital_root(n: int) -> int:
    """Add up the digits again and again until a single digit is left.

    9875 -> 9 + 8 + 7 + 5 = 29 -> 2 + 9 = 11 -> 1 + 1 = 2

    >>> digital_root(9875)
    2
    >>> digital_root(7)
    7
    """
    if not isinstance(n, int):
        raise TypeError(f"digital_root() needs a whole number (int), got {n!r}")
    n = abs(n)
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n


def from_digits(digit_list) -> int:
    """Build a whole number from a list of digits.

    >>> from_digits([1, 2, 3])
    123
    >>> from_digits([0, 0, 7])
    7
    """
    number = 0
    for d in digit_list:
        if not isinstance(d, int) or not 0 <= d <= 9:
            raise ValueError(f"from_digits() needs digits from 0 to 9, got {d!r}")
        number = number * 10 + d
    return number

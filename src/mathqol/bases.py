"""Number bases and Roman numerals

Writing numbers in base 2 to 36 (binary, octal, hex, ...) and reading them
back, converting between bases, Roman numerals in both directions.
"""


def to_base(n: int, base: int) -> str:
    """Write a whole number in base 2 to 36 (digits above 9 are A, B, C, ...).

    >>> to_base(255, 16)
    'FF'
    >>> to_base(10, 2)
    '1010'
    >>> to_base(-7, 2)
    '-111'
    """
    if not 2 <= base <= 36:
        raise ValueError(f"the base must be between 2 and 36, got {base!r}")
    symbols = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if n == 0:
        return "0"
    sign = "-" if n < 0 else ""
    n = abs(n)
    result = []
    while n > 0:
        result.append(symbols[n % base])
        n //= base
    return sign + "".join(reversed(result))


def from_base(text: str, base: int) -> int:
    """Read a number written in base 2 to 36 and return its value.

    >>> from_base("FF", 16)
    255
    >>> from_base("1010", 2)
    10
    """
    return int(str(text).strip(), base)


def convert_base(text, source_base: int, target_base: int) -> str:
    """Convert a number written in one base to another base.

    >>> convert_base("FF", 16, 2)
    '11111111'
    >>> convert_base("777", 8, 10)
    '511'
    """
    return to_base(from_base(text, source_base), target_base)


def to_roman(n: int) -> str:
    """Write a whole number from 1 to 3999 in Roman numerals.

    >>> to_roman(1994)
    'MCMXCIV'
    >>> to_roman(2026)
    'MMXXVI'
    """
    if not isinstance(n, int) or not 1 <= n <= 3999:
        raise ValueError(f"Roman numerals go from 1 to 3999, got {n!r}")
    values = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    result = ""
    for value, letters in values:
        while n >= value:
            result += letters
            n -= value
    return result


def from_roman(text: str) -> int:
    """Read a Roman numeral (like 'MCMXCIV') and return its value.

    Lowercase is fine. Invalid numerals such as 'IIII' raise ValueError.

    >>> from_roman("MCMXCIV")
    1994
    >>> from_roman("xiv")
    14
    """
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    numeral = str(text).strip().upper()
    if not numeral or any(letter not in values for letter in numeral):
        raise ValueError(f"not a Roman numeral: {text!r}")
    total = 0
    for i, letter in enumerate(numeral):
        value = values[letter]
        if i + 1 < len(numeral) and values[numeral[i + 1]] > value:
            total -= value
        else:
            total += value
    if not 1 <= total <= 3999 or to_roman(total) != numeral:
        raise ValueError(f"not a valid Roman numeral: {text!r}")
    return total

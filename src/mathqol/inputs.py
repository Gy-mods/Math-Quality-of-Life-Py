"""Reading input

Turn a line of input into numbers, for contest-style programs that read
their data line by line.
"""


def read_ints(text=None, sep=None) -> list:
    """Return the whole numbers on the next line of input, or in the given text.

    Without text it reads one line with input(). The numbers are separated
    by spaces, or by sep if you give it (sep=","). Typical first lines of a
    contest solution: n, m = read_ints() and then numbers = read_ints().

    >>> read_ints("3 5 7")
    [3, 5, 7]
    >>> read_ints("12, -4, 9", sep=",")
    [12, -4, 9]
    """
    if text is None:
        text = input()
    return [int(piece) for piece in text.split(sep) if piece.strip()]

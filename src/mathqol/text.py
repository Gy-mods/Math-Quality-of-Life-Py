"""Text

Palindromes, anagrams, vowels, accents, words, spacing, Hamming distance,
run-length encoding and repeating patterns.
"""

import re
import unicodedata


def is_palindrome(text, strict: bool = False) -> bool:
    """Return True if a text (or number) reads the same backwards.

    Case, spaces, punctuation and accents are ignored, unless strict=True.

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome(12321)
    True
    >>> is_palindrome("Abba", strict=True)
    False
    """
    text = str(text)
    if not strict:
        text = remove_accents(text).casefold()
        text = "".join(ch for ch in text if ch.isalnum())
    return text == text[::-1]


def is_anagram(first: str, second: str) -> bool:
    """Return True if two texts are made of exactly the same letters.

    Case, spaces, punctuation and accents are ignored.

    >>> is_anagram("listen", "silent")
    True
    >>> is_anagram("Dormitory", "dirty room")
    True
    >>> is_anagram("apple", "paper")
    False
    """

    def letters(text):
        text = remove_accents(text).casefold()
        return sorted(ch for ch in text if ch.isalnum())

    return letters(first) == letters(second)


def count_vowels(text: str, vowels: str = "aeiou") -> int:
    """Count the vowels in a text; accented ones count too ('é' counts as 'e').

    Give vowels="aeiouy" if you want y to count as well.

    >>> count_vowels("Hello World")
    3
    >>> count_vowels("Árvíztűrő")
    4
    """
    vowels = vowels.casefold()
    text = remove_accents(text).casefold()
    return sum(1 for ch in text if ch in vowels)


def remove_accents(text: str) -> str:
    """Remove the accents from letters, e.g. 'é' -> 'e' and 'ő' -> 'o'.

    >>> remove_accents("Crème brûlée")
    'Creme brulee'
    >>> remove_accents("Árvíztűrő tükörfúrógép")
    'Arvizturo tukorfurogep'
    """
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def words(text: str) -> list:
    """Split a text into words, dropping punctuation and extra spaces.

    Apostrophes and hyphens inside a word are kept (it's, well-known).

    >>> words("Hello,   world! It's a well-known fact.")
    ['Hello', 'world', "It's", 'a', 'well-known', 'fact']
    """
    return re.findall(r"[^\W_]+(?:['’-][^\W_]+)*", text)


def normalize_spaces(text: str) -> str:
    """Squeeze runs of spaces, tabs and newlines into one space; trim the ends.

    >>> normalize_spaces("  too    many   spaces  ")
    'too many spaces'
    """
    return " ".join(text.split())


def hamming_distance(first, second) -> int:
    """Count the positions where two equally long texts (or lists) differ.

    >>> hamming_distance("karolin", "kathrin")
    3
    """
    if len(first) != len(second):
        raise ValueError("hamming_distance() needs two sequences of the same length")
    return sum(1 for a, b in zip(first, second) if a != b)


def rle_encode(text: str) -> str:
    """Run-length encode a text: each run of a character becomes char + count.

    The text must not contain digits, because they would make decoding
    ambiguous.

    >>> rle_encode("aaabbc")
    'a3b2c1'
    """
    if any(ch.isdecimal() for ch in text):
        raise ValueError("rle_encode() cannot encode a text that contains digits")
    pieces = []
    i = 0
    while i < len(text):
        j = i
        while j < len(text) and text[j] == text[i]:
            j += 1
        pieces.append(f"{text[i]}{j - i}")
        i = j
    return "".join(pieces)


def rle_decode(code: str) -> str:
    """Undo run-length encoding: 'a3b2c1' -> 'aaabbc'.

    >>> rle_decode("a3b2c1")
    'aaabbc'
    >>> rle_decode("x12")
    'xxxxxxxxxxxx'
    """
    pairs = re.findall(r"(\D)(\d+)", code)
    if "".join(ch + count for ch, count in pairs) != code:
        raise ValueError(f"not a valid run-length code: {code!r}")
    return "".join(ch * int(count) for ch, count in pairs)


def smallest_period(text):
    """Return the shortest piece that, repeated, gives the whole text.

    If the text is not a repetition of a shorter piece, the whole text comes
    back, so the text is periodic exactly when the result is shorter.
    len(text) // len(result) tells how many times the piece repeats. Works
    for lists too.

    >>> smallest_period("abcabcabc")
    'abc'
    >>> smallest_period("abcabcab")
    'abcabcab'
    >>> smallest_period([1, 2, 1, 2])
    [1, 2]
    """
    n = len(text)
    if n == 0:
        return text[:0]
    border = [0] * n  # border[i]: longest proper start of text[:i + 1] that is also its end
    for i in range(1, n):
        k = border[i - 1]
        while k and text[i] != text[k]:
            k = border[k - 1]
        if text[i] == text[k]:
            k += 1
        border[i] = k
    period = n - border[-1]
    return text[:period] if n % period == 0 else text[:]

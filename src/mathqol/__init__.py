"""mathqol - Math: quality of life

Ready-made helpers for the small calculations that school and competition
programming tasks ask for again and again: digit sums, primes, Roman numerals,
number bases, time conversions, longest runs, mazes and more.

>>> from mathqol import digit_sum, to_roman, max_indices
>>> digit_sum(1234)
10
>>> to_roman(2026)
'MMXXVI'
>>> max_indices([3, 7, 2, 7])
[1, 3]

Run cheatsheet() (or ``python -m mathqol``) to see every function with an
example, and show_source() to print the code of any function.
"""

from .bases import convert_base, from_base, from_roman, to_base, to_roman
from .calc import percent, round_half_up, solve_quadratic
from .digit_ops import (
    digit_count,
    digit_product,
    digit_sum,
    digital_root,
    digits,
    from_digits,
    reverse_number,
)
from .geometry import (
    distance,
    is_right_triangle,
    is_triangle,
    polygon_area,
    polygon_perimeter,
    triangle_area,
)
from .graphs import UnionFind, topological_sort
from .grid import find_regions, follow_path, grid_distances, neighbors
from .inputs import read_ints
from .lists import (
    binary_search,
    chunks,
    count_pairs_with_sum,
    differences,
    duplicates,
    first_true,
    frequencies,
    is_sorted,
    longest_increasing_subsequence,
    longest_run,
    max_indices,
    merge_sorted,
    min_indices,
    most_common,
    partition,
    peaks,
    runs,
    unique,
)
from .primes import (
    divisors,
    factorization_string,
    first_primes,
    gcd,
    goldbach_pair,
    is_amicable,
    is_armstrong,
    is_coprime,
    is_perfect,
    is_perfect_square,
    is_prime,
    lcm,
    next_prime,
    nontrivial_divisors,
    prime_factors,
    primes_up_to,
    proper_divisors,
    twin_primes,
)
from .sequences import (
    arithmetic_sum,
    arithmetic_term,
    binomial,
    collatz_sequence,
    factorial,
    fibonacci,
    fibonacci_sequence,
    geometric_sum,
    geometric_term,
    pascal_triangle,
    permutations,
    subsets,
)
from .stats import mean, median, mode, std_dev
from .text import (
    count_vowels,
    hamming_distance,
    is_anagram,
    is_palindrome,
    normalize_spaces,
    remove_accents,
    rle_decode,
    rle_encode,
    smallest_period,
    words,
)
from .timedate import (
    day_of_year,
    days_between,
    days_in_month,
    is_leap_year,
    minutes_to_time,
    month_name,
    seconds_to_time,
    time_to_minutes,
    time_to_seconds,
    weekday_name,
)
from .tools import cheatsheet, show_source

__version__ = "0.2.0"

# The order here is the order of cheatsheet() and of the README reference.
__all__ = [
    # Digits of whole numbers
    "digits",
    "digit_sum",
    "digit_product",
    "digit_count",
    "reverse_number",
    "digital_root",
    "from_digits",
    # Primes and divisors
    "is_prime",
    "primes_up_to",
    "first_primes",
    "next_prime",
    "prime_factors",
    "factorization_string",
    "divisors",
    "proper_divisors",
    "nontrivial_divisors",
    "gcd",
    "lcm",
    "is_perfect",
    "is_amicable",
    "is_perfect_square",
    "is_coprime",
    "is_armstrong",
    "twin_primes",
    "goldbach_pair",
    # Sequences and combinatorics
    "fibonacci",
    "fibonacci_sequence",
    "collatz_sequence",
    "pascal_triangle",
    "factorial",
    "binomial",
    "arithmetic_term",
    "arithmetic_sum",
    "geometric_term",
    "geometric_sum",
    "subsets",
    "permutations",
    # Number bases and Roman numerals
    "to_base",
    "from_base",
    "convert_base",
    "to_roman",
    "from_roman",
    # Text
    "is_palindrome",
    "is_anagram",
    "count_vowels",
    "remove_accents",
    "words",
    "normalize_spaces",
    "hamming_distance",
    "rle_encode",
    "rle_decode",
    "smallest_period",
    # Time and date
    "time_to_seconds",
    "seconds_to_time",
    "time_to_minutes",
    "minutes_to_time",
    "is_leap_year",
    "days_in_month",
    "day_of_year",
    "days_between",
    "weekday_name",
    "month_name",
    # Lists
    "max_indices",
    "min_indices",
    "runs",
    "longest_run",
    "frequencies",
    "most_common",
    "partition",
    "unique",
    "duplicates",
    "differences",
    "is_sorted",
    "peaks",
    "chunks",
    "merge_sorted",
    "binary_search",
    "first_true",
    "count_pairs_with_sum",
    "longest_increasing_subsequence",
    # Grids
    "neighbors",
    "grid_distances",
    "find_regions",
    "follow_path",
    # Graphs and groups
    "UnionFind",
    "topological_sort",
    # Geometry
    "distance",
    "is_triangle",
    "triangle_area",
    "is_right_triangle",
    "polygon_perimeter",
    "polygon_area",
    # Statistics
    "mean",
    "median",
    "mode",
    "std_dev",
    # Rounding, percentages and equations
    "round_half_up",
    "percent",
    "solve_quadratic",
    # Reading input
    "read_ints",
    # Tools
    "show_source",
    "cheatsheet",
]

"""Edge cases and cross-checks that go beyond the docstring examples."""

import calendar
import contextlib
import datetime
import io
import itertools
import math
import pathlib
import random
import statistics
import sys
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import mathqol as mq  # noqa: E402


class DigitTests(unittest.TestCase):
    def test_digit_helpers_agree(self):
        for n in [0, 7, 10, 1234, -505, 10**30 + 7]:
            ds = mq.digits(n)
            self.assertEqual(mq.digit_sum(n), sum(ds))
            self.assertEqual(mq.digit_count(n), len(ds))
            self.assertEqual(mq.digit_product(n), math.prod(ds))
            self.assertEqual(mq.from_digits(ds), abs(n))

    def test_digital_root_matches_formula(self):
        for n in range(1, 3000):
            self.assertEqual(mq.digital_root(n), 1 + (n - 1) % 9)
        self.assertEqual(mq.digital_root(0), 0)

    def test_reverse_number(self):
        self.assertEqual(mq.reverse_number(0), 0)
        self.assertEqual(mq.reverse_number(-1200), -21)

    def test_bad_input(self):
        for func in (mq.digits, mq.digit_sum, mq.digit_product, mq.digit_count,
                     mq.reverse_number, mq.digital_root):
            with self.assertRaises(TypeError):
                func(12.5)
            with self.assertRaises(TypeError):
                func("123")
        for bad in ([1, 10], [-1], [1.5]):
            with self.assertRaises(ValueError):
                mq.from_digits(bad)


class PrimeTests(unittest.TestCase):
    def test_is_prime_agrees_with_sieve(self):
        primes = set(mq.primes_up_to(20000))
        for n in range(-5, 20001):
            self.assertEqual(mq.is_prime(n), n in primes, n)

    def test_prime_lists(self):
        self.assertEqual(mq.primes_up_to(1), [])
        self.assertEqual(mq.primes_up_to(2), [2])
        self.assertEqual(mq.first_primes(0), [])
        self.assertEqual(mq.first_primes(100), mq.primes_up_to(541))  # 541 is the 100th prime
        self.assertEqual(len(mq.primes_up_to(1_000_000)), 78498)
        self.assertEqual(mq.next_prime(-10), 2)
        self.assertEqual(mq.next_prime(2), 3)

    def test_prime_factors_multiply_back(self):
        for n in range(1, 5000):
            factors = mq.prime_factors(n)
            self.assertEqual(math.prod(factors), n)
            self.assertEqual(factors, sorted(factors))
            self.assertTrue(all(mq.is_prime(p) for p in factors))
        self.assertEqual(mq.prime_factors(1), [])
        with self.assertRaises(ValueError):
            mq.prime_factors(0)
        self.assertEqual(mq.factorization_string(1), "1")
        self.assertEqual(mq.factorization_string(2**10), "2^10")

    def test_divisors_brute_force(self):
        for n in range(1, 600):
            expected = [d for d in range(1, n + 1) if n % d == 0]
            self.assertEqual(mq.divisors(n), expected)
            self.assertEqual(mq.proper_divisors(n), expected[:-1])
            self.assertEqual(mq.nontrivial_divisors(n), expected[1:-1])
        self.assertEqual(mq.divisors(-12), [1, 2, 3, 4, 6, 12])
        self.assertEqual(mq.proper_divisors(1), [])
        self.assertEqual(mq.nontrivial_divisors(1), [])
        with self.assertRaises(ValueError):
            mq.divisors(0)

    def test_gcd_and_lcm(self):
        self.assertEqual(mq.gcd(0, 5), 5)
        self.assertEqual(mq.gcd(-12, 18), 6)
        self.assertEqual(mq.gcd((12, 18)), 6)
        self.assertEqual(mq.gcd(7), 7)
        self.assertEqual(mq.lcm(0, 5), 0)
        self.assertEqual(mq.lcm(-4, 6), 12)
        self.assertEqual(mq.lcm(range(1, 11)), 2520)
        with self.assertRaises(ValueError):
            mq.gcd()
        with self.assertRaises(ValueError):
            mq.lcm([])

    def test_special_numbers(self):
        self.assertEqual([n for n in range(1, 10000) if mq.is_perfect(n)], [6, 28, 496, 8128])
        self.assertTrue(mq.is_amicable(1184, 1210))
        self.assertFalse(mq.is_amicable(220, 285))
        self.assertEqual([n for n in range(1000) if mq.is_armstrong(n)],
                         [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407])
        self.assertFalse(mq.is_armstrong(-153))
        self.assertTrue(mq.is_coprime(1, 1))
        self.assertFalse(mq.is_coprime(0, 0))

    def test_perfect_square_avoids_the_float_trap(self):
        big = 10**16 + 1
        self.assertTrue(math.sqrt(big).is_integer())  # the trap this function avoids
        self.assertFalse(mq.is_perfect_square(big))
        self.assertTrue(mq.is_perfect_square((10**20 + 3) ** 2))
        self.assertTrue(mq.is_perfect_square(0))
        self.assertFalse(mq.is_perfect_square(-4))

    def test_twin_primes_and_goldbach(self):
        self.assertEqual(mq.twin_primes(4), [])
        self.assertEqual(mq.twin_primes(5), [(3, 5)])
        for n in range(4, 3000, 2):
            p, q = mq.goldbach_pair(n)
            self.assertTrue(mq.is_prime(p) and mq.is_prime(q))
            self.assertEqual(p + q, n)
            self.assertLessEqual(p, q)
        for bad in (0, 2, 3, 7):
            with self.assertRaises(ValueError):
                mq.goldbach_pair(bad)


class SequenceTests(unittest.TestCase):
    def test_fibonacci_functions_agree(self):
        self.assertEqual(mq.fibonacci_sequence(40), [mq.fibonacci(i) for i in range(40)])
        self.assertEqual(mq.fibonacci_sequence(0), [])
        with self.assertRaises(ValueError):
            mq.fibonacci(-1)

    def test_collatz(self):
        self.assertEqual(mq.collatz_sequence(1), [1])
        self.assertEqual(len(mq.collatz_sequence(27)), 112)  # 27 takes 111 steps
        with self.assertRaises(ValueError):
            mq.collatz_sequence(0)

    def test_pascal_matches_binomial(self):
        for i, row in enumerate(mq.pascal_triangle(20)):
            self.assertEqual(row, [mq.binomial(i, k) for k in range(i + 1)])
        self.assertEqual(mq.pascal_triangle(0), [])
        self.assertEqual(mq.factorial(0), 1)
        self.assertEqual(mq.binomial(3, 5), 0)

    def test_arithmetic_sequences(self):
        for first, diff, n in [(3, 2, 10), (5, -3, 7), (0, 0, 4), (1, 1, 1), (-4, 3, 9)]:
            terms = [first + i * diff for i in range(n)]
            self.assertEqual(mq.arithmetic_term(first, diff, n), terms[-1])
            self.assertEqual(mq.arithmetic_sum(first, diff, n), sum(terms))
        self.assertEqual(mq.arithmetic_sum(0.5, 0.5, 4), 5.0)

    def test_geometric_sequences(self):
        for first, ratio, n in [(3, 2, 5), (1, -2, 6), (7, 1, 4), (2, 3, 1), (5, 0, 3)]:
            terms = [first * ratio ** i for i in range(n)]
            self.assertEqual(mq.geometric_term(first, ratio, n), terms[-1])
            self.assertEqual(mq.geometric_sum(first, ratio, n), sum(terms))
        self.assertAlmostEqual(mq.geometric_sum(1, 0.5, 10), sum(0.5 ** i for i in range(10)))

    def test_subsets_and_permutations(self):
        self.assertEqual(len(mq.subsets(range(5))), 32)
        self.assertEqual(mq.subsets([]), [[]])
        self.assertEqual(mq.subsets(""), [""])
        self.assertEqual(len(mq.permutations("abcd")), 24)
        self.assertEqual(len(mq.permutations("aab")), 6)
        self.assertEqual(mq.permutations("aab", unique=True), ["aab", "aba", "baa"])


class BaseTests(unittest.TestCase):
    def test_round_trips_in_every_base(self):
        for base in range(2, 37):
            for n in [0, 1, 5, 35, 36, 255, 10**12 + 7, -99]:
                self.assertEqual(mq.from_base(mq.to_base(n, base), base), n)
        self.assertEqual(mq.to_base(255, 2), bin(255)[2:])
        self.assertEqual(mq.from_base("ff", 16), 255)
        self.assertEqual(mq.convert_base("-1010", 2, 16), "-A")

    def test_bad_bases_and_digits(self):
        with self.assertRaises(ValueError):
            mq.to_base(5, 1)
        with self.assertRaises(ValueError):
            mq.to_base(5, 37)
        with self.assertRaises(ValueError):
            mq.from_base("12", 2)

    def test_roman_round_trip(self):
        for n in range(1, 4000):
            self.assertEqual(mq.from_roman(mq.to_roman(n)), n)
        for bad in ["", "IIII", "IC", "VX", "MMMM", "ABC", "XIIV"]:
            with self.assertRaises(ValueError):
                mq.from_roman(bad)
        for bad in [0, 4000, -1, 2.5]:
            with self.assertRaises(ValueError):
                mq.to_roman(bad)


class TextTests(unittest.TestCase):
    def test_palindromes(self):
        self.assertTrue(mq.is_palindrome("Indul a görög aludni"))
        self.assertTrue(mq.is_palindrome("Dábale arroz a la zorra el abad"))
        self.assertTrue(mq.is_palindrome(""))
        self.assertFalse(mq.is_palindrome("hello"))
        self.assertTrue(mq.is_palindrome("abba", strict=True))

    def test_anagrams(self):
        self.assertTrue(mq.is_anagram("Tom Marvolo Riddle", "I am Lord Voldemort"))
        self.assertFalse(mq.is_anagram("aab", "abb"))

    def test_vowels_and_accents(self):
        self.assertEqual(mq.count_vowels("rhythm"), 0)
        self.assertEqual(mq.count_vowels("rhythm", vowels="aeiouy"), 1)
        self.assertEqual(mq.count_vowels("AEIOU"), 5)
        self.assertEqual(mq.remove_accents("ÁÉÍÓÖŐÚÜŰ"), "AEIOOOUUU")
        self.assertEqual(mq.remove_accents("plain"), "plain")

    def test_words_and_spaces(self):
        self.assertEqual(mq.words(""), [])
        self.assertEqual(mq.words("one-two three"), ["one-two", "three"])
        self.assertEqual(mq.words("árvíztűrő tükör"), ["árvíztűrő", "tükör"])
        self.assertEqual(mq.words("snake_case -dash"), ["snake", "case", "dash"])
        self.assertEqual(mq.normalize_spaces("a\t\tb\n c"), "a b c")

    def test_hamming(self):
        self.assertEqual(mq.hamming_distance([1, 2, 3], [1, 2, 4]), 1)
        with self.assertRaises(ValueError):
            mq.hamming_distance("ab", "abc")

    def test_run_length_round_trip(self):
        for text in ["", "a", "aaaa", "abc", "aaabbbcccd", "xyyzzz  !!", "ééé"]:
            self.assertEqual(mq.rle_decode(mq.rle_encode(text)), text)
        with self.assertRaises(ValueError):
            mq.rle_encode("a1")
        for bad in ["a", "3a", "a3b"]:
            with self.assertRaises(ValueError):
                mq.rle_decode(bad)


class PeriodTests(unittest.TestCase):
    def test_smallest_period_against_brute_force(self):
        for length in range(0, 11):
            for letters in itertools.product("ab", repeat=length):
                text = "".join(letters)
                expected = next(
                    (text[:p] for p in range(1, length + 1)
                     if length % p == 0 and text[:p] * (length // p) == text),
                    "",
                )
                self.assertEqual(mq.smallest_period(text), expected, text)

    def test_smallest_period_other_sequences(self):
        self.assertEqual(mq.smallest_period([]), [])
        self.assertEqual(mq.smallest_period((7, 7, 7)), (7,))
        self.assertEqual(mq.smallest_period("aaaa"), "a")
        self.assertEqual(mq.smallest_period("abaab"), "abaab")  # "aba" + "ab" is not a repetition
        self.assertEqual(mq.smallest_period("ab" * 50000), "ab")


class TimeAndDateTests(unittest.TestCase):
    def test_time_round_trips(self):
        for s in range(0, 2 * 86400, 997):
            self.assertEqual(mq.time_to_seconds(mq.seconds_to_time(s)), s)
        for m in range(0, 3000, 7):
            self.assertEqual(mq.time_to_minutes(mq.minutes_to_time(m)), m)

    def test_time_inputs(self):
        self.assertEqual(mq.time_to_seconds("8:30"), 30600)
        self.assertEqual(mq.time_to_seconds("8 30 15"), 30615)
        self.assertEqual(mq.time_to_seconds((1, 2, 3)), 3723)
        self.assertEqual(mq.time_to_seconds(5), 18000)
        self.assertEqual(mq.time_to_minutes("8h05"), 485)
        with self.assertRaises(ValueError):
            mq.time_to_seconds("1:2:3:4")
        with self.assertRaises(ValueError):
            mq.time_to_minutes(1, 2, 3)
        with self.assertRaises(ValueError):
            mq.seconds_to_time(-1)
        with self.assertRaises(ValueError):
            mq.minutes_to_time(-1)

    def test_calendar_against_standard_library(self):
        names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day = datetime.date(1999, 12, 25)
        while day.year < 2032:
            self.assertEqual(mq.day_of_year(day), day.timetuple().tm_yday)
            self.assertEqual(mq.weekday_name(day.year, day.month, day.day), names[day.weekday()])
            day += datetime.timedelta(days=13)
        for year in range(1800, 2101):
            self.assertEqual(mq.is_leap_year(year), calendar.isleap(year))
            for month in range(1, 13):
                self.assertEqual(mq.days_in_month(year, month), calendar.monthrange(year, month)[1])

    def test_date_formats(self):
        for text in ["2024-03-01", "2024.03.01.", "2024. 03. 01.", "2024/3/1"]:
            self.assertEqual(mq.day_of_year(text), 61)
        self.assertEqual(mq.day_of_year((2024, 3, 1)), 61)
        self.assertEqual(mq.days_between("2024-03-01", "2024-01-01"), 60)
        self.assertEqual(mq.days_between(datetime.date(2026, 1, 1),
                                         datetime.datetime(2026, 1, 2, 15, 30)), 1)
        self.assertEqual(mq.month_name(12), "December")
        for bad in ["03/01/2024", "2024-02-30", "2024-03"]:
            with self.assertRaises(ValueError):
                mq.day_of_year(bad)
        with self.assertRaises(ValueError):
            mq.month_name(13)
        with self.assertRaises(ValueError):
            mq.days_in_month(2024, 0)


class ListTests(unittest.TestCase):
    def test_max_and_min_indices(self):
        self.assertEqual(mq.max_indices([]), [])
        self.assertEqual(mq.min_indices([5]), [0])
        self.assertEqual(mq.min_indices(["pear", "fig", "kiwi"], key=len), [1])
        self.assertEqual(mq.max_indices((x for x in [1, 3, 3])), [1, 2])

    def test_runs_properties(self):
        rng = random.Random(1)
        condition = lambda x: x > 0  # noqa: E731
        for _ in range(500):
            items = [rng.randint(0, 2) for _ in range(rng.randint(0, 15))]
            equal_runs = mq.runs(items)
            self.assertEqual(sum(length for _, length in equal_runs), len(items))
            for start, length in equal_runs:
                self.assertEqual(len(set(items[start:start + length])), 1)
            covered = set()
            for start, length in mq.runs(items, condition):
                covered.update(range(start, start + length))
                self.assertTrue(start == 0 or not condition(items[start - 1]))
                end = start + length
                self.assertTrue(end == len(items) or not condition(items[end]))
            self.assertEqual(covered, {i for i, x in enumerate(items) if condition(x)})

    def test_longest_run(self):
        self.assertIsNone(mq.longest_run([]))
        self.assertIsNone(mq.longest_run([1, 2], lambda x: x > 5))
        self.assertEqual(mq.longest_run([1, 1, 2, 2]), (0, 2))  # a tie goes to the first

    def test_frequencies_and_most_common(self):
        self.assertEqual(mq.frequencies([]), {})
        self.assertEqual(mq.most_common([]), [])
        self.assertEqual(list(mq.frequencies("banana")), ["a", "n", "b"])
        self.assertEqual(mq.most_common("aabb"), ["a", "b"])

    def test_other_list_helpers(self):
        self.assertEqual(mq.partition([], bool), ([], []))
        self.assertEqual(mq.unique("mississippi"), ["m", "i", "s", "p"])
        self.assertEqual(mq.duplicates("mississippi"), ["i", "s", "p"])
        self.assertEqual(mq.differences([5]), [])
        self.assertTrue(mq.is_sorted([]))
        self.assertTrue(mq.is_sorted([3, 3], reverse=True))
        self.assertFalse(mq.is_sorted([3, 3], reverse=True, strict=True))
        self.assertFalse(mq.is_sorted([1, 3, 2]))
        self.assertEqual(mq.peaks([1, 2, 2, 1]), [])
        self.assertEqual(mq.peaks([5]), [])
        self.assertEqual(mq.chunks(range(5), 2), [[0, 1], [2, 3], [4]])
        with self.assertRaises(ValueError):
            mq.chunks([1], 0)
        self.assertEqual(mq.merge_sorted([], [1]), [1])

    def test_merge_and_binary_search_against_brute_force(self):
        rng = random.Random(2)
        for _ in range(300):
            a = sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 10)))
            b = sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 10)))
            merged = mq.merge_sorted(a, b)
            self.assertEqual(merged, sorted(a + b))
            for target in range(-1, 22):
                expected = merged.index(target) if target in merged else -1
                self.assertEqual(mq.binary_search(merged, target), expected)


    def test_first_true_against_a_linear_scan(self):
        rng = random.Random(5)
        for _ in range(500):
            low = rng.randint(-20, 20)
            high = low + rng.randint(-2, 30)
            threshold = rng.randint(low - 3, high + 3)
            condition = lambda x, t=threshold: x >= t  # noqa: E731
            expected = next((x for x in range(low, high + 1) if condition(x)), None)
            self.assertEqual(mq.first_true(low, high, condition), expected)
        self.assertIsNone(mq.first_true(5, 4, lambda x: True))
        self.assertEqual(mq.first_true(3, 3, lambda x: True), 3)
        self.assertEqual(mq.first_true(0, 2**62, lambda x: x * x > 10**30), 10**15 + 1)

    def test_count_pairs_with_sum_against_brute_force(self):
        rng = random.Random(6)
        for _ in range(300):
            items = [rng.randint(-5, 5) for _ in range(rng.randint(0, 12))]
            total = rng.randint(-6, 6)
            expected = sum(1 for a, b in itertools.combinations(items, 2) if a + b == total)
            self.assertEqual(mq.count_pairs_with_sum(items, total), expected)
        self.assertEqual(mq.count_pairs_with_sum([0.5, 1.5, 1.0, 1.0], 2.0), 2)
        self.assertEqual(mq.count_pairs_with_sum([3], 6), 0)

    def test_longest_increasing_subsequence_against_brute_force(self):
        rng = random.Random(7)
        for _ in range(400):
            items = [rng.randint(0, 6) for _ in range(rng.randint(0, 12))]
            for strict in (True, False):
                result = mq.longest_increasing_subsequence(items, strict=strict)
                self.assertTrue(mq.is_sorted(result, strict=strict))
                rest = iter(items)
                self.assertTrue(all(item in rest for item in result), "not a subsequence")
                best = [1] * len(items)  # the classic slow method
                for i in range(len(items)):
                    for j in range(i):
                        if items[j] < items[i] or (not strict and items[j] == items[i]):
                            best[i] = max(best[i], best[j] + 1)
                self.assertEqual(len(result), max(best, default=0))
        self.assertEqual(mq.longest_increasing_subsequence([]), [])
        self.assertEqual(mq.longest_increasing_subsequence("bcadef"), list("bcdef"))
        self.assertEqual(len(mq.longest_increasing_subsequence(range(100000, 0, -1))), 1)


class GridAndGeometryTests(unittest.TestCase):
    def test_neighbors(self):
        self.assertEqual(len(mq.neighbors(1, 1, 3, 3)), 8)
        self.assertEqual(len(mq.neighbors(0, 1, 3, 3)), 5)
        self.assertEqual(mq.neighbors(0, 0, 1, 1), [])
        self.assertEqual(mq.neighbors(0, 0, 2, 3, diagonal=False), [(0, 1), (1, 0)])

    @staticmethod
    def slow_distances(rows, start, wall, diagonal):
        """Shortest steps by relaxing every cell until nothing changes."""
        height, width = len(rows), len(rows[0])
        steps = [[None] * width for _ in range(height)]
        steps[start[0]][start[1]] = 0
        changed = True
        while changed:
            changed = False
            for r in range(height):
                for c in range(width):
                    if rows[r][c] == wall:
                        continue
                    for nr, nc in mq.neighbors(r, c, height, width, diagonal):
                        if steps[nr][nc] is not None and (
                            steps[r][c] is None or steps[nr][nc] + 1 < steps[r][c]
                        ):
                            steps[r][c] = steps[nr][nc] + 1
                            changed = True
        return steps

    def test_grid_distances_against_brute_force(self):
        rng = random.Random(8)
        for _ in range(200):
            height, width = rng.randint(1, 6), rng.randint(1, 6)
            rows = ["".join(rng.choice("..#") for _ in range(width)) for _ in range(height)]
            free = [(r, c) for r in range(height) for c in range(width) if rows[r][c] != "#"]
            if not free:
                continue
            start = rng.choice(free)
            for diagonal in (False, True):
                self.assertEqual(mq.grid_distances(rows, start, diagonal=diagonal),
                                 self.slow_distances(rows, start, "#", diagonal))

    def test_grid_distances_inputs(self):
        maze = """
..#
...
"""
        self.assertEqual(mq.grid_distances(maze, (0, 0)), [[0, 1, None], [1, 2, 3]])
        numbers = [[0, 1, 0], [0, 0, 0]]
        self.assertEqual(mq.grid_distances(numbers, (0, 0), wall=1), [[0, None, 4], [1, 2, 3]])
        self.assertEqual(mq.grid_distances(["#  ", "  #"], (1, 0), wall="#"),
                         [[None, 2, 3], [0, 1, None]])
        for start in [(2, 0), (0, -1), (0, 3)]:
            with self.assertRaises(ValueError):
                mq.grid_distances(["...", "..."], start)
        with self.assertRaises(ValueError):
            mq.grid_distances(["#.."], (0, 0))
        with self.assertRaises(ValueError):
            mq.grid_distances(["...", ".."], (0, 0))
        big = ["." * 300] * 300  # no recursion, so no RecursionError
        self.assertEqual(mq.grid_distances(big, (0, 0))[299][299], 598)

    def test_find_regions_against_label_spreading(self):
        rng = random.Random(9)
        for _ in range(200):
            height, width = rng.randint(1, 6), rng.randint(1, 6)
            rows = ["".join(rng.choice("ab#") for _ in range(width)) for _ in range(height)]
            for value in (None, "#"):
                for diagonal in (False, True):
                    cells = [(r, c) for r in range(height) for c in range(width)
                             if value is None or rows[r][c] == value]
                    label = {cell: cell for cell in cells}
                    changed = True
                    while changed:
                        changed = False
                        for r, c in cells:
                            for nr, nc in mq.neighbors(r, c, height, width, diagonal):
                                if (nr, nc) in label and rows[nr][nc] == rows[r][c] \
                                        and label[(nr, nc)] < label[(r, c)]:
                                    label[(r, c)] = label[(nr, nc)]
                                    changed = True
                    expected = {}
                    for cell in cells:
                        expected.setdefault(label[cell], []).append(cell)
                    regions = mq.find_regions(rows, value, diagonal)
                    self.assertEqual(regions, [sorted(group) for group in expected.values()])

    def test_find_regions_inputs(self):
        self.assertEqual(mq.find_regions([]), [])
        self.assertEqual(mq.find_regions(["..."], "#"), [])
        self.assertEqual(mq.find_regions("#.\n.#", "#"), [[(0, 0)], [(1, 1)]])
        self.assertEqual(mq.find_regions("#.\n.#", "#", diagonal=True), [[(0, 0), (1, 1)]])
        self.assertEqual(mq.find_regions([[1, 1], [0, 1]], 1), [[(0, 0), (0, 1), (1, 1)]])
        big = ["#" * 400] * 400  # no recursion, so no RecursionError
        self.assertEqual(len(mq.find_regions(big, "#")[0]), 160000)

    def test_follow_path(self):
        self.assertEqual(mq.follow_path(""), [(0, 0)])
        self.assertEqual(mq.follow_path("r d l u"), mq.follow_path("RDLU"))
        self.assertEqual(mq.follow_path("NESW", start=(2, 2)),
                         [(2, 2), (1, 2), (1, 3), (2, 3), (2, 2)])
        self.assertEqual(mq.follow_path(["U", "U"])[-1], (-2, 0))
        hungarian = {"F": (-1, 0), "L": (1, 0), "B": (0, -1), "J": (0, 1)}
        self.assertEqual(mq.follow_path("JJL", directions=hungarian)[-1], (1, 2))
        with self.assertRaises(ValueError):
            mq.follow_path("RX")
        with self.assertRaises(ValueError):
            mq.follow_path("R", directions=hungarian)

    def test_triangles(self):
        self.assertFalse(mq.is_triangle(0, 1, 1))
        self.assertFalse(mq.is_triangle(-3, 4, 5))
        self.assertTrue(mq.is_right_triangle(1, 1, math.sqrt(2)))
        self.assertFalse(mq.is_right_triangle(1, 2, 3))
        self.assertAlmostEqual(mq.triangle_area(2, 2, 2), math.sqrt(3))
        with self.assertRaises(ValueError):
            mq.triangle_area(1, 2, 3)

    def test_points_and_polygons(self):
        self.assertEqual(mq.distance((1, 1, 1), (2, 3, 3)), 3.0)
        with self.assertRaises(ValueError):
            mq.distance((0, 0), (1, 2, 3))
        square = [(0, 0), (2, 0), (2, 2), (0, 2)]
        self.assertEqual(mq.polygon_perimeter(square), 8.0)
        self.assertEqual(mq.polygon_area(square), 4.0)
        self.assertEqual(mq.polygon_area(list(reversed(square))), 4.0)


class GraphTests(unittest.TestCase):
    def test_union_find_against_brute_force(self):
        rng = random.Random(10)
        for _ in range(200):
            n = rng.randint(1, 12)
            uf = mq.UnionFind(n)
            group_of = {item: {item} for item in range(n)}
            for _ in range(rng.randint(0, 15)):
                a, b = rng.randrange(n), rng.randrange(n)
                was_separate = group_of[a] is not group_of[b]
                self.assertEqual(uf.union(a, b), was_separate)
                if was_separate:
                    merged = group_of[a] | group_of[b]
                    for item in merged:
                        group_of[item] = merged
            for a in range(n):
                self.assertEqual(uf.size(a), len(group_of[a]))
                for b in range(n):
                    self.assertEqual(uf.same(a, b), b in group_of[a])
            expected = []
            for item in range(n):
                if sorted(group_of[item]) not in expected:
                    expected.append(sorted(group_of[item]))
            self.assertEqual(uf.groups(), expected)
            self.assertEqual(uf.group_count(), len(expected))

    def test_union_find_items(self):
        uf = mq.UnionFind("abc", [("c", "a")])
        self.assertEqual(uf.groups(), [["a", "c"], ["b"]])
        self.assertFalse(uf.union("a", "c"))
        self.assertTrue(uf.same("x", "x"))  # an unknown item joins as a new group
        self.assertEqual(uf.group_count(), 3)
        self.assertEqual(repr(uf), "<UnionFind [['a', 'c'], ['b'], ['x']]>")
        empty = mq.UnionFind()
        self.assertEqual((empty.groups(), empty.group_count()), ([], 0))
        chain = mq.UnionFind(range(1, 100001), [(i, i + 1) for i in range(1, 100000)])
        self.assertEqual(chain.size(1), 100000)
        self.assertEqual(chain.group_count(), 1)

    def test_topological_sort_against_brute_force(self):
        rng = random.Random(11)
        for _ in range(300):
            n = rng.randint(1, 6)
            pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 7))]
            valid = [order for order in itertools.permutations(range(n))
                     if all(order.index(a) < order.index(b) for a, b in pairs)]
            expected = list(min(valid)) if valid else None
            self.assertEqual(mq.topological_sort(pairs, items=range(n)), expected, pairs)

    def test_topological_sort_inputs(self):
        self.assertEqual(mq.topological_sort([]), [])
        self.assertEqual(mq.topological_sort([], items=[3, 1, 2]), [1, 2, 3])
        self.assertEqual(mq.topological_sort([(1, 2), (1, 2)]), [1, 2])
        self.assertIsNone(mq.topological_sort([(5, 5)]))
        self.assertEqual(mq.topological_sort([("b", "a")], items="abc"), ["b", "a", "c"])


class StatsAndCalcTests(unittest.TestCase):
    def test_statistics_against_standard_library(self):
        rng = random.Random(3)
        for _ in range(200):
            data = [rng.randint(-50, 50) for _ in range(rng.randint(2, 20))]
            self.assertAlmostEqual(mq.mean(data), statistics.mean(data))
            self.assertEqual(mq.median(data), statistics.median(data))
            self.assertEqual(sorted(mq.mode(data)), sorted(statistics.multimode(data)))
            self.assertAlmostEqual(mq.std_dev(data), statistics.pstdev(data))
            self.assertAlmostEqual(mq.std_dev(data, sample=True), statistics.stdev(data))
        for func in (mq.mean, mq.median, mq.std_dev):
            with self.assertRaises(ValueError):
                func([])
        with self.assertRaises(ValueError):
            mq.std_dev([1], sample=True)

    def test_round_half_up(self):
        cases = [((0.5,), 1), ((1.5,), 2), ((2.5,), 3), ((-2.5,), -3), ((2.4,), 2),
                 ((2.675, 2), 2.68), ((1.005, 2), 1.01), ((0.125, 2), 0.13),
                 ((1250, -2), 1300), ((7,), 7)]
        for args, expected in cases:
            self.assertEqual(mq.round_half_up(*args), expected, args)
        self.assertIsInstance(mq.round_half_up(2.5), int)
        self.assertEqual(round(2.5), 2)  # the built-in trap

    def test_percent(self):
        self.assertEqual(mq.percent(1, 8), 12.5)
        self.assertEqual(mq.percent(2, 3, 0), 67)
        with self.assertRaises(ValueError):
            mq.percent(1, 0)

    def test_quadratic(self):
        self.assertEqual(mq.solve_quadratic(1, 0, -4), [-2.0, 2.0])
        self.assertEqual(mq.solve_quadratic(2, 4, 2), [-1.0])
        self.assertEqual(mq.solve_quadratic(-1, 0, 4), [-2.0, 2.0])
        with self.assertRaises(ValueError):
            mq.solve_quadratic(0, 1, 1)
        rng = random.Random(4)
        for _ in range(300):
            a, b, c = rng.choice([-3, -2, -1, 1, 2, 3]), rng.randint(-9, 9), rng.randint(-9, 9)
            for x in mq.solve_quadratic(a, b, c):
                self.assertAlmostEqual(a * x * x + b * x + c, 0, places=9)


class InputTests(unittest.TestCase):
    def test_read_ints_from_text(self):
        self.assertEqual(mq.read_ints(""), [])
        self.assertEqual(mq.read_ints("  4\t-2   10 \n"), [4, -2, 10])
        self.assertEqual(mq.read_ints("1;2;;3;", sep=";"), [1, 2, 3])
        with self.assertRaises(ValueError):
            mq.read_ints("1 2.5")

    def test_read_ints_from_input(self):
        with mock.patch("sys.stdin", io.StringIO("3 4\n10 20 30\n")):
            n, m = mq.read_ints()
            numbers = mq.read_ints()
        self.assertEqual((n, m, numbers), (3, 4, [10, 20, 30]))


class ToolTests(unittest.TestCase):
    def capture(self, func, *args, **kwargs):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            func(*args, **kwargs)
        return buffer.getvalue()

    def test_show_source_accepts_function_or_name(self):
        self.assertEqual(self.capture(mq.show_source, mq.is_prime),
                         self.capture(mq.show_source, "is_prime"))

    def test_show_source_puts_imports_first(self):
        self.assertTrue(self.capture(mq.show_source, "primes_up_to").startswith("import math\n"))

    def test_show_source_of_a_class(self):
        with_docs = self.capture(mq.show_source, "UnionFind")
        self.assertEqual(with_docs, self.capture(mq.show_source, mq.UnionFind))
        self.assertTrue(with_docs.startswith("class UnionFind:\n"))
        self.assertIn('"""Return True if a and b are in the same group."""', with_docs)
        without_docs = self.capture(mq.show_source, "UnionFind", docstrings=False)
        self.assertNotIn('"""', without_docs)
        self.assertTrue(without_docs.startswith("class UnionFind:\n    def __init__("))

    def test_show_source_of_a_function_with_a_nested_function(self):
        code = self.capture(mq.show_source, "is_anagram", docstrings=False)
        self.assertIn("-> bool:\n    def letters(text):", code)

    def test_show_source_unknown_name(self):
        with self.assertRaises(ValueError):
            mq.show_source("no_such_function")

    def test_cheatsheet_lists_everything(self):
        text = self.capture(mq.cheatsheet)
        for name in mq.__all__:
            self.assertIn(f"  {name}(", text)

    def test_cheatsheet_without_match(self):
        self.assertIn("No function matches", self.capture(mq.cheatsheet, "zzzz"))

    def test_printing_on_a_limited_console(self):
        raw = io.BytesIO()
        ascii_console = io.TextIOWrapper(raw, encoding="ascii")
        with contextlib.redirect_stdout(ascii_console):
            mq.show_source("remove_accents")
            mq.cheatsheet("accents")
        ascii_console.flush()
        self.assertIn(b"def remove_accents", raw.getvalue())


if __name__ == "__main__":
    unittest.main()

# mathqol: Math, quality of life

*Magyar leírás: lejjebb, a [mathqol magyarul](#mathqol-magyarul) résznél.*

Ready-made helpers for the small calculations that school and competition
programming tasks ask for again and again: digit sums, primes and divisors,
Roman numerals, number bases, time conversions, longest runs, mazes and more.
Stop rewriting `digit_sum` for the hundredth time.

- 102 ready-made helpers (101 functions and a class), each with an example
- pure Python, no dependencies, Python 3.8 or newer
- every function can print its own code, so you can paste it where you
  cannot install packages

## Install

```
pip install mathqol
```

## Quick start

```python
from mathqol import digit_sum, is_prime, to_roman, max_indices, longest_run, time_to_seconds

digit_sum(1234)                                # 10
is_prime(97)                                   # True
to_roman(2026)                                 # 'MMXXVI'
max_indices([3, 7, 2, 7])                      # [1, 3]  every position of the maximum
longest_run([0, 5, 6, 0, 7], lambda x: x > 0)  # (1, 2)  start and length
time_to_seconds("01:02:03")                    # 3723
```

Or keep the whole toolbox at hand:

```python
import mathqol as mq

mq.digital_root(9875)          # 2
mq.weekday_name(2026, 12, 7)   # 'Monday'
```

A contest solution can start like this:

```python
from mathqol import read_ints, grid_distances

height, width = read_ints()               # the first line of the input, e.g. "3 4"
maze = [input() for _ in range(height)]   # then the rows of the maze
steps = grid_distances(maze, (0, 0))      # fewest steps to every cell, None if unreachable
print(steps[height - 1][width - 1])
```

## Find what you need

```python
import mathqol

mathqol.cheatsheet()           # every function with an example
mathqol.cheatsheet("prime")    # only the ones that mention primes
help(mathqol.runs)             # the full description of one function
```

The same from the command line:

```
python -m mathqol
python -m mathqol time
```

## Cannot install packages? Copy the code

In exams, programming contests and online judges you usually cannot
`pip install` anything. `show_source` prints a function together with
everything it needs, ready to paste into your solution:

```python
>>> from mathqol import show_source
>>> show_source("is_perfect", docstrings=False)
import math


def divisors(n: int) -> list:
    n = abs(n)
    if n == 0:
        raise ValueError("every number divides 0, so divisors(0) has no answer")
    small, large = [], []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d != n // d:
                large.append(n // d)
    return small + large[::-1]


def proper_divisors(n: int) -> list:
    return divisors(n)[:-1]


def is_perfect(n: int) -> bool:
    return n > 1 and sum(proper_divisors(n)) == n
```

## Small traps it saves you from

- `round_half_up(2.5)` gives `3`. Python's own `round(2.5)` gives `2`, because
  it rounds halves to the nearest even number, and `round(2.675, 2)` gives
  `2.67` because of floating point.
- `max_indices`, `min_indices` and `most_common` return every element in a tie,
  not just the first one.
- `is_perfect_square(10**16 + 1)` is correctly `False`, while
  `math.sqrt(10**16 + 1).is_integer()` wrongly says `True`.
- `divisors`, `proper_divisors` (smaller than n, 1 included) and
  `nontrivial_divisors` (without 1 and n) make it clear which divisors you mean.
- `weekday_name` and `month_name` always answer in English, whatever language
  your computer is set to.
- `grid_distances` and `find_regions` do not use recursion, so a 1000 x 1000
  grid works, where a recursive flood fill stops with `RecursionError`.
- `count_pairs_with_sum` and `longest_increasing_subsequence` stay fast for a
  million elements, where trying every pair would take hours.

## Function reference

<!-- reference:start -->

### Digits of whole numbers

| Function | What it does | Example |
| --- | --- | --- |
| `digits(n)` | Return the digits of a whole number as a list (the sign is ignored). | `digits(1234)` → `[1, 2, 3, 4]` |
| `digit_sum(n)` | Return the sum of the digits of a whole number. | `digit_sum(1234)` → `10` |
| `digit_product(n)` | Return the product of the digits of a whole number. | `digit_product(1234)` → `24` |
| `digit_count(n)` | Return how many digits a whole number has. | `digit_count(1234)` → `4` |
| `reverse_number(n)` | Return the number with its digits in reverse order (the sign stays). | `reverse_number(1234)` → `4321` |
| `digital_root(n)` | Add up the digits again and again until a single digit is left. | `digital_root(9875)` → `2` |
| `from_digits(digit_list)` | Build a whole number from a list of digits. | `from_digits([1, 2, 3])` → `123` |

### Primes and divisors

| Function | What it does | Example |
| --- | --- | --- |
| `is_prime(n)` | Return True if n is a prime number. | `is_prime(97)` → `True` |
| `primes_up_to(n)` | Return every prime number from 2 up to n (n included). | `primes_up_to(30)` → `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]` |
| `first_primes(count)` | Return the first `count` prime numbers. | `first_primes(5)` → `[2, 3, 5, 7, 11]` |
| `next_prime(n)` | Return the smallest prime number that is greater than n. | `next_prime(100)` → `101` |
| `prime_factors(n)` | Return the prime factors of n in increasing order, with repetition. | `prime_factors(360)` → `[2, 2, 2, 3, 3, 5]` |
| `factorization_string(n)` | Return the prime factorization of n as text, like '2^3 \* 3^2 \* 5'. | `factorization_string(360)` → `'2^3 * 3^2 * 5'` |
| `divisors(n)` | Return every positive divisor of n in increasing order. | `divisors(12)` → `[1, 2, 3, 4, 6, 12]` |
| `proper_divisors(n)` | Return the divisors of n that are smaller than n (1 included). | `proper_divisors(12)` → `[1, 2, 3, 4, 6]` |
| `nontrivial_divisors(n)` | Return the divisors of n other than 1 and n itself. | `nontrivial_divisors(12)` → `[2, 3, 4, 6]` |
| `gcd(*numbers)` | Return the greatest common divisor of two or more whole numbers. | `gcd(12, 18)` → `6` |
| `lcm(*numbers)` | Return the least common multiple of two or more whole numbers. | `lcm(4, 6)` → `12` |
| `is_perfect(n)` | Return True if n equals the sum of its proper divisors (a perfect number). | `is_perfect(28)` → `True` |
| `is_amicable(a, b)` | Return True if a and b are an amicable pair of numbers. | `is_amicable(220, 284)` → `True` |
| `is_perfect_square(n)` | Return True if n is a perfect square (0, 1, 4, 9, 16, ...). | `is_perfect_square(49)` → `True` |
| `is_coprime(a, b)` | Return True if a and b have no common divisor except 1. | `is_coprime(8, 15)` → `True` |
| `is_armstrong(n)` | Return True if n is an Armstrong (narcissistic) number, like 153. | `is_armstrong(153)` → `True` |
| `twin_primes(n)` | Return the twin prime pairs (p, p + 2) where both numbers are at most n. | `twin_primes(20)` → `[(3, 5), (5, 7), (11, 13), (17, 19)]` |
| `goldbach_pair(n)` | Write an even number n >= 4 as the sum of two primes (p, q), p <= q. | `goldbach_pair(28)` → `(5, 23)` |

### Sequences and combinatorics

| Function | What it does | Example |
| --- | --- | --- |
| `fibonacci(n)` | Return the n-th Fibonacci number, counting from 0 (0, 1, 1, 2, 3, 5, ...). | `fibonacci(10)` → `55` |
| `fibonacci_sequence(count)` | Return the first `count` Fibonacci numbers. | `fibonacci_sequence(8)` → `[0, 1, 1, 2, 3, 5, 8, 13]` |
| `collatz_sequence(n)` | Return the Collatz (3n + 1) sequence that starts at n and ends at 1. | `collatz_sequence(6)` → `[6, 3, 10, 5, 16, 8, 4, 2, 1]` |
| `pascal_triangle(rows)` | Return the first `rows` rows of Pascal's triangle. | `pascal_triangle(4)` → `[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]` |
| `factorial(n)` | Return n! = 1 \* 2 \* ... \* n (and 0! = 1). | `factorial(5)` → `120` |
| `binomial(n, k)` | Return 'n choose k': the number of ways to pick k items out of n. | `binomial(5, 2)` → `10` |
| `arithmetic_term(first, difference, n)` | Return the n-th term of an arithmetic sequence (n counts from 1). | `arithmetic_term(3, 2, 10)` → `21` |
| `arithmetic_sum(first, difference, n)` | Return the sum of the first n terms of an arithmetic sequence. | `arithmetic_sum(3, 2, 10)` → `120` |
| `geometric_term(first, ratio, n)` | Return the n-th term of a geometric sequence (n counts from 1). | `geometric_term(3, 2, 5)` → `48` |
| `geometric_sum(first, ratio, n)` | Return the sum of the first n terms of a geometric sequence. | `geometric_sum(3, 2, 5)` → `93` |
| `subsets(items)` | Return every subset of the items, from the smallest to the largest. | `subsets([1, 2])` → `[[], [1], [2], [1, 2]]` |
| `permutations(items, unique=False)` | Return every ordering (permutation) of the items. | `permutations("abc")` → `['abc', 'acb', 'bac', 'bca', 'cab', 'cba']` |

### Number bases and Roman numerals

| Function | What it does | Example |
| --- | --- | --- |
| `to_base(n, base)` | Write a whole number in base 2 to 36 (digits above 9 are A, B, C, ...). | `to_base(255, 16)` → `'FF'` |
| `from_base(text, base)` | Read a number written in base 2 to 36 and return its value. | `from_base("FF", 16)` → `255` |
| `convert_base(text, source_base, target_base)` | Convert a number written in one base to another base. | `convert_base("FF", 16, 2)` → `'11111111'` |
| `to_roman(n)` | Write a whole number from 1 to 3999 in Roman numerals. | `to_roman(1994)` → `'MCMXCIV'` |
| `from_roman(text)` | Read a Roman numeral (like 'MCMXCIV') and return its value. | `from_roman("MCMXCIV")` → `1994` |

### Text

| Function | What it does | Example |
| --- | --- | --- |
| `is_palindrome(text, strict=False)` | Return True if a text (or number) reads the same backwards. | `is_palindrome("A man, a plan, a canal: Panama")` → `True` |
| `is_anagram(first, second)` | Return True if two texts are made of exactly the same letters. | `is_anagram("listen", "silent")` → `True` |
| `count_vowels(text, vowels='aeiou')` | Count the vowels in a text; accented ones count too ('é' counts as 'e'). | `count_vowels("Hello World")` → `3` |
| `remove_accents(text)` | Remove the accents from letters, e.g. 'é' -> 'e' and 'ő' -> 'o'. | `remove_accents("Crème brûlée")` → `'Creme brulee'` |
| `words(text)` | Split a text into words, dropping punctuation and extra spaces. | `words("Hello,   world! It's a well-known fact.")` → `['Hello', 'world', "It's", 'a', 'well-known', 'fact']` |
| `normalize_spaces(text)` | Squeeze runs of spaces, tabs and newlines into one space; trim the ends. | `normalize_spaces("  too    many   spaces  ")` → `'too many spaces'` |
| `hamming_distance(first, second)` | Count the positions where two equally long texts (or lists) differ. | `hamming_distance("karolin", "kathrin")` → `3` |
| `rle_encode(text)` | Run-length encode a text: each run of a character becomes char + count. | `rle_encode("aaabbc")` → `'a3b2c1'` |
| `rle_decode(code)` | Undo run-length encoding: 'a3b2c1' -> 'aaabbc'. | `rle_decode("a3b2c1")` → `'aaabbc'` |
| `smallest_period(text)` | Return the shortest piece that, repeated, gives the whole text. | `smallest_period("abcabcabc")` → `'abc'` |

### Time and date

| Function | What it does | Example |
| --- | --- | --- |
| `time_to_seconds(*time)` | Convert a time of day to the number of seconds since midnight. | `time_to_seconds("01:02:03")` → `3723` |
| `seconds_to_time(seconds)` | Write a number of seconds as 'hh:mm:ss'. | `seconds_to_time(3723)` → `'01:02:03'` |
| `time_to_minutes(*time)` | Convert a time of day to the number of minutes since midnight. | `time_to_minutes("08:30")` → `510` |
| `minutes_to_time(minutes)` | Write a number of minutes as 'hh:mm'. | `minutes_to_time(510)` → `'08:30'` |
| `is_leap_year(year)` | Return True if the year is a leap year (Gregorian calendar). | `is_leap_year(2024)` → `True` |
| `days_in_month(year, month)` | Return how many days a month has, counting leap years. | `days_in_month(2024, 2)` → `29` |
| `day_of_year(*date)` | Return which day of its year a date is (1 January is day 1). | `day_of_year(2024, 3, 1)` → `61` |
| `days_between(first, second)` | Return how many days there are between two dates (never negative). | `days_between("2024-01-01", "2024-03-01")` → `60` |
| `weekday_name(*date)` | Return the English name of the day of the week of a date. | `weekday_name(2026, 12, 7)` → `'Monday'` |
| `month_name(month)` | Return the English name of a month (1 = January). | `month_name(3)` → `'March'` |

### Lists

| Function | What it does | Example |
| --- | --- | --- |
| `max_indices(items, key=None)` | Return every position where the largest value occurs. | `max_indices([3, 7, 2, 7])` → `[1, 3]` |
| `min_indices(items, key=None)` | Return every position where the smallest value occurs. | `min_indices([3, 1, 2, 1])` → `[1, 3]` |
| `runs(items, condition=None)` | Return the runs (blocks of neighboring elements) as (start, length) pairs. | `runs([0, 5, 6, 0, 7], lambda x: x > 0)` → `[(1, 2), (4, 1)]` |
| `longest_run(items, condition=None)` | Return the longest run as (start, length), or None if there is no run. | `longest_run([0, 5, 6, 0, 7], lambda x: x > 0)` → `(1, 2)` |
| `frequencies(items)` | Count how many times each element occurs, most frequent first. | `frequencies("abca")` → `{'a': 2, 'b': 1, 'c': 1}` |
| `most_common(items)` | Return the most frequent element; in a tie, every one of them. | `most_common([1, 2, 2, 3, 3])` → `[2, 3]` |
| `partition(items, condition)` | Split the items into those that meet the condition and those that don't. | `partition([1, 2, 3, 4], lambda x: x % 2 == 0)` → `([2, 4], [1, 3])` |
| `unique(items)` | Remove repeated elements but keep the original order. | `unique([3, 1, 3, 2, 1])` → `[3, 1, 2]` |
| `duplicates(items)` | Return the elements that occur more than once, each listed once. | `duplicates([1, 2, 2, 3, 3, 3])` → `[2, 3]` |
| `differences(items)` | Return the differences between neighboring elements (next - previous). | `differences([1, 4, 9, 16])` → `[3, 5, 7]` |
| `is_sorted(items, reverse=False, strict=False)` | Return True if the items are in increasing order. | `is_sorted([1, 2, 2, 5])` → `True` |
| `peaks(items)` | Return the positions of the elements that are larger than both neighbors. | `peaks([1, 3, 2, 5, 4])` → `[1, 3]` |
| `chunks(items, size)` | Cut the items into pieces of the given size; the last may be shorter. | `chunks([1, 2, 3, 4, 5, 6, 7], 3)` → `[[1, 2, 3], [4, 5, 6], [7]]` |
| `merge_sorted(first, second)` | Merge two sorted lists into one sorted list. | `merge_sorted([1, 4, 9], [2, 3, 10])` → `[1, 2, 3, 4, 9, 10]` |
| `binary_search(items, target)` | Find target in a sorted list by binary search; return its first index. | `binary_search([1, 3, 5, 7, 9], 7)` → `3` |
| `first_true(low, high, condition)` | Return the smallest whole number in low..high for which condition is True. | `first_true(1, 100, lambda x: x * x >= 50)` → `8` |
| `count_pairs_with_sum(items, total)` | Count the pairs of positions i < j where items[i] + items[j] == total. | `count_pairs_with_sum([1, 5, 3, 3], 6)` → `2` |
| `longest_increasing_subsequence(items, strict=True)` | Return a longest increasing subsequence (its elements need not be neighbors). | `longest_increasing_subsequence([1, 5, 2, 3])` → `[1, 2, 3]` |

### Grids

| Function | What it does | Example |
| --- | --- | --- |
| `neighbors(row, col, height, width, diagonal=True)` | Return the neighboring cells of (row, col) inside a height x width grid. | `neighbors(0, 0, 3, 3)` → `[(0, 1), (1, 0), (1, 1)]` |
| `grid_distances(grid, start, wall='#', diagonal=False)` | Return the fewest steps from start to each cell of a maze (None: unreachable). | `grid_distances([".#.", "..."], (0, 0))` → `[[0, None, 4], [1, 2, 3]]` |
| `find_regions(grid, value=None, diagonal=False)` | Return the connected regions (islands) of a grid as lists of (row, col). | `find_regions(["#.#", "#.."], "#")` → `[[(0, 0), (1, 0)], [(0, 2)]]` |
| `follow_path(moves, start=(0, 0), directions=None)` | Walk along moves like "RRDL" and return every cell visited, start included. | `follow_path("RRU")` → `[(0, 0), (0, 1), (0, 2), (-1, 2)]` |

### Graphs and groups

| Function | What it does | Example |
| --- | --- | --- |
| `UnionFind(items=(), pairs=())` | Keep track of groups that can be merged ("disjoint sets", union-find). | `UnionFind(5, [(0, 1), (3, 4)]).groups()` → `[[0, 1], [2], [3, 4]]` |
| `topological_sort(pairs, items=())` | Order things so that in every (before, after) pair, before comes first. | `topological_sort([(1, 3), (2, 3)])` → `[1, 2, 3]` |

### Geometry

| Function | What it does | Example |
| --- | --- | --- |
| `distance(p, q)` | Return the straight-line distance between two points (any dimension). | `distance((0, 0), (3, 4))` → `5.0` |
| `is_triangle(a, b, c)` | Return True if three lengths can be the sides of a triangle. | `is_triangle(3, 4, 5)` → `True` |
| `triangle_area(a, b, c)` | Return the area of a triangle from its three sides (Heron's formula). | `triangle_area(3, 4, 5)` → `6.0` |
| `is_right_triangle(a, b, c)` | Return True if three sides form a right triangle (in any order). | `is_right_triangle(5, 3, 4)` → `True` |
| `polygon_perimeter(points)` | Return the perimeter of a polygon given by its corners in order. | `polygon_perimeter([(0, 0), (4, 0), (4, 3)])` → `12.0` |
| `polygon_area(points)` | Return the area of a polygon given by its corners in order. | `polygon_area([(0, 0), (4, 0), (4, 3)])` → `6.0` |

### Statistics

| Function | What it does | Example |
| --- | --- | --- |
| `mean(numbers)` | Return the average (arithmetic mean) of the numbers. | `mean([1, 2, 3, 4])` → `2.5` |
| `median(numbers)` | Return the middle value of the numbers once they are sorted. | `median([1, 3, 2])` → `2` |
| `mode(items)` | Return the most frequent value(s): most_common() under its math name. | `mode([1, 2, 2, 3, 3])` → `[2, 3]` |
| `std_dev(numbers, sample=False)` | Return the standard deviation of the numbers (population by default). | `std_dev([2, 4, 4, 4, 5, 5, 7, 9])` → `2.0` |

### Rounding, percentages and equations

| Function | What it does | Example |
| --- | --- | --- |
| `round_half_up(x, digits=0)` | Round like in school: halves go away from zero, so 2.5 becomes 3. | `round_half_up(2.5)` → `3` |
| `percent(part, whole, digits=None)` | Return what percent part is of whole, optionally rounded. | `percent(15, 60)` → `25.0` |
| `solve_quadratic(a, b, c)` | Solve a\*x^2 + b\*x + c = 0; return the real solutions in increasing order. | `solve_quadratic(1, -3, 2)` → `[1.0, 2.0]` |

### Reading input

| Function | What it does | Example |
| --- | --- | --- |
| `read_ints(text=None, sep=None)` | Return the whole numbers on the next line of input, or in the given text. | `read_ints("3 5 7")` → `[3, 5, 7]` |

### Tools

| Function | What it does | Example |
| --- | --- | --- |
| `show_source(func, docstrings=True)` | Print a function's code and everything it needs, ready to copy. | `show_source("digit_sum", docstrings=False)` |
| `cheatsheet(search='')` | Print every function with a one-line description and an example. | `cheatsheet("roman")` |

<!-- reference:end -->

## Development

The source code lives at https://github.com/Gy-mods/Math-Quality-of-Life-Py.

```
python -m unittest discover -s tests   # run the tests (every example above is a test too)
python scripts/make_readme.py          # refresh both function references in this file
```

Releasing a new version to PyPI is described in
[PUBLISHING.md](https://github.com/Gy-mods/Math-Quality-of-Life-Py/blob/main/PUBLISHING.md).

## License

MIT

---

# mathqol magyarul

Kész függvények azokhoz az apró számításokhoz, amelyeket az iskolai és a
versenyfeladatok újra és újra kérnek: számjegyösszeg, prímek és osztók, római
számok, számrendszerek, időátváltás, leghosszabb szakaszok, labirintusok és még
sok más.
Nem kell századszor is megírnod a `digit_sum`-ot.

- 102 kész segédeszköz (101 függvény és egy osztály), mindegyikhez példával
- tiszta Python, nincs függősége, Python 3.8 vagy újabb kell hozzá
- minden függvény ki tudja írni a saját kódját, így bemásolhatod oda is, ahol
  nem lehet csomagot telepíteni

A függvények neve és a beépített súgó angol, hogy bárki használhassa; ez a rész
a magyar ismertető.

## Telepítés

```
pip install mathqol
```

## Gyors kezdés

```python
from mathqol import digit_sum, is_prime, to_roman, max_indices, longest_run, time_to_seconds

digit_sum(1234)                                # 10
is_prime(97)                                   # True
to_roman(2026)                                 # 'MMXXVI'
max_indices([3, 7, 2, 7])                      # [1, 3]  a maximum összes helye
longest_run([0, 5, 6, 0, 7], lambda x: x > 0)  # (1, 2)  kezdőhely és hossz
time_to_seconds("01:02:03")                    # 3723
```

Vagy legyen kéznél az egész eszköztár:

```python
import mathqol as mq

mq.digital_root(9875)          # 2
mq.weekday_name(2026, 12, 7)   # 'Monday'
```

Egy versenymegoldás így kezdődhet:

```python
from mathqol import read_ints, grid_distances

height, width = read_ints()               # a bemenet első sora, például "3 4"
maze = [input() for _ in range(height)]   # utána a labirintus sorai
steps = grid_distances(maze, (0, 0))      # a legkevesebb lépés minden mezőig, None, ha elérhetetlen
print(steps[height - 1][width - 1])
```

## Keresd meg, ami kell

```python
import mathqol

mathqol.cheatsheet()           # az összes függvény egy-egy példával
mathqol.cheatsheet("prime")    # csak azok, amelyek nevében vagy leírásában ott a "prime" szó
help(mathqol.runs)             # egy függvény teljes leírása
```

Ugyanez parancssorból:

```
python -m mathqol
python -m mathqol time
```

A `cheatsheet` az angol nevekben és leírásokban keres, ezért angol szót adj meg neki.

## Nem telepíthetsz csomagot? Másold be a kódot

Dolgozatokon, programozási versenyeken és online értékelőkben általában nem
lehet semmit telepíteni `pip install`-lal. A `show_source` kiírja a függvényt
mindazzal együtt, ami kell hozzá, és ezt egyszerűen bemásolhatod a megoldásodba:

```python
>>> from mathqol import show_source
>>> show_source("is_perfect", docstrings=False)
import math


def divisors(n: int) -> list:
    n = abs(n)
    if n == 0:
        raise ValueError("every number divides 0, so divisors(0) has no answer")
    small, large = [], []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d != n // d:
                large.append(n // d)
    return small + large[::-1]


def proper_divisors(n: int) -> list:
    return divisors(n)[:-1]


def is_perfect(n: int) -> bool:
    return n > 1 and sum(proper_divisors(n)) == n
```

## Apró csapdák, amelyektől megkímél

- A `round_half_up(2.5)` eredménye `3`. A Python saját `round(2.5)`-je `2`-t
  ad, mert a feles értékeket a legközelebbi páros számra kerekíti, a
  `round(2.675, 2)` pedig a lebegőpontos ábrázolás miatt `2.67`.
- A `max_indices`, a `min_indices` és a `most_common` holtversenynél minden
  elemet visszaad, nem csak az elsőt.
- Az `is_perfect_square(10**16 + 1)` helyesen `False`, a
  `math.sqrt(10**16 + 1).is_integer()` viszont tévesen `True`-t ad.
- A „valódi osztó” kifejezést kétféleképpen is használják. A `divisors` (minden
  osztó), a `proper_divisors` (a számnál kisebb osztók, az 1-gyel együtt) és a
  `nontrivial_divisors` (az 1 és a szám nélkül) egyértelművé teszi, melyikre
  gondolsz.
- A `weekday_name` és a `month_name` mindig angolul válaszol, akármilyen nyelvre
  van állítva a gép.
- A `grid_distances` és a `find_regions` nem használ rekurziót, ezért egy
  1000 x 1000-es rácson is működik, ahol a rekurzív kitöltés `RecursionError`-ral
  leáll.
- A `count_pairs_with_sum` és a `longest_increasing_subsequence` egymillió elemre
  is gyors, pedig az összes pár végigpróbálása órákig tartana.

## Függvénylista

<!-- reference-hu:start -->

### Számjegyek

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `digits(n)` | A szám számjegyei listában (az előjel nem számít). | `digits(1234)` → `[1, 2, 3, 4]` |
| `digit_sum(n)` | A szám számjegyeinek összege. | `digit_sum(1234)` → `10` |
| `digit_product(n)` | A szám számjegyeinek szorzata. | `digit_product(1234)` → `24` |
| `digit_count(n)` | Hány számjegyből áll a szám. | `digit_count(1234)` → `4` |
| `reverse_number(n)` | A szám fordított számjegysorrenddel (az előjel marad). | `reverse_number(1234)` → `4321` |
| `digital_root(n)` | Addig adja össze a számjegyeket, amíg egyjegyű szám nem marad. | `digital_root(9875)` → `2` |
| `from_digits(digit_list)` | Számjegyek listájából összerakja a számot. | `from_digits([1, 2, 3])` → `123` |

### Prímek és osztók

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `is_prime(n)` | Igaz, ha n prímszám. | `is_prime(97)` → `True` |
| `primes_up_to(n)` | Az összes prímszám 2-től n-ig (n is benne lehet). | `primes_up_to(30)` → `[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]` |
| `first_primes(count)` | Az első `count` darab prímszám. | `first_primes(5)` → `[2, 3, 5, 7, 11]` |
| `next_prime(n)` | A legkisebb prímszám, amely nagyobb n-nél. | `next_prime(100)` → `101` |
| `prime_factors(n)` | n prímtényezői növekvő sorrendben, ismétlődéssel. | `prime_factors(360)` → `[2, 2, 2, 3, 3, 5]` |
| `factorization_string(n)` | n prímtényezős alakja szövegként, például '2^3 \* 3^2 \* 5'. | `factorization_string(360)` → `'2^3 * 3^2 * 5'` |
| `divisors(n)` | n összes pozitív osztója növekvő sorrendben. | `divisors(12)` → `[1, 2, 3, 4, 6, 12]` |
| `proper_divisors(n)` | n nála kisebb osztói (az 1 is köztük van). | `proper_divisors(12)` → `[1, 2, 3, 4, 6]` |
| `nontrivial_divisors(n)` | n osztói az 1 és önmaga nélkül. | `nontrivial_divisors(12)` → `[2, 3, 4, 6]` |
| `gcd(*numbers)` | Két vagy több egész szám legnagyobb közös osztója. | `gcd(12, 18)` → `6` |
| `lcm(*numbers)` | Két vagy több egész szám legkisebb közös többszöröse. | `lcm(4, 6)` → `12` |
| `is_perfect(n)` | Igaz, ha n tökéletes szám (egyenlő a nála kisebb osztói összegével). | `is_perfect(28)` → `True` |
| `is_amicable(a, b)` | Igaz, ha a és b barátságos számpár. | `is_amicable(220, 284)` → `True` |
| `is_perfect_square(n)` | Igaz, ha n négyzetszám (0, 1, 4, 9, 16, ...). | `is_perfect_square(49)` → `True` |
| `is_coprime(a, b)` | Igaz, ha a-nak és b-nek az 1-en kívül nincs közös osztója. | `is_coprime(8, 15)` → `True` |
| `is_armstrong(n)` | Igaz, ha n Armstrong-szám (nárcisztikus szám), mint a 153. | `is_armstrong(153)` → `True` |
| `twin_primes(n)` | Az ikerprímpárok (p, p + 2), amelyeknek mindkét tagja legfeljebb n. | `twin_primes(20)` → `[(3, 5), (5, 7), (11, 13), (17, 19)]` |
| `goldbach_pair(n)` | Egy legalább 4 páros számot két prím összegére bont (p, q), p <= q. | `goldbach_pair(28)` → `(5, 23)` |

### Sorozatok és kombinatorika

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `fibonacci(n)` | Az n-edik Fibonacci-szám 0-tól számolva (0, 1, 1, 2, 3, 5, ...). | `fibonacci(10)` → `55` |
| `fibonacci_sequence(count)` | Az első `count` darab Fibonacci-szám. | `fibonacci_sequence(8)` → `[0, 1, 1, 2, 3, 5, 8, 13]` |
| `collatz_sequence(n)` | A Collatz-sorozat (3n + 1) n-től 1-ig. | `collatz_sequence(6)` → `[6, 3, 10, 5, 16, 8, 4, 2, 1]` |
| `pascal_triangle(rows)` | A Pascal-háromszög első `rows` sora. | `pascal_triangle(4)` → `[[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]` |
| `factorial(n)` | n! = 1 \* 2 \* ... \* n (és 0! = 1). | `factorial(5)` → `120` |
| `binomial(n, k)` | 'n alatt a k': hányféleképpen lehet k elemet kiválasztani n közül. | `binomial(5, 2)` → `10` |
| `arithmetic_term(first, difference, n)` | Számtani sorozat n-edik tagja (n 1-től számolva). | `arithmetic_term(3, 2, 10)` → `21` |
| `arithmetic_sum(first, difference, n)` | Számtani sorozat első n tagjának összege. | `arithmetic_sum(3, 2, 10)` → `120` |
| `geometric_term(first, ratio, n)` | Mértani sorozat n-edik tagja (n 1-től számolva). | `geometric_term(3, 2, 5)` → `48` |
| `geometric_sum(first, ratio, n)` | Mértani sorozat első n tagjának összege. | `geometric_sum(3, 2, 5)` → `93` |
| `subsets(items)` | Az elemek összes részhalmaza, a legkisebbtől a legnagyobbig. | `subsets([1, 2])` → `[[], [1], [2], [1, 2]]` |
| `permutations(items, unique=False)` | Az elemek összes sorrendje (permutációja). | `permutations("abc")` → `['abc', 'acb', 'bac', 'bca', 'cab', 'cba']` |

### Számrendszerek és római számok

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `to_base(n, base)` | Egész szám felírása 2-es és 36-os közötti számrendszerben (9 fölött A, B, C, ...). | `to_base(255, 16)` → `'FF'` |
| `from_base(text, base)` | Egy 2-es és 36-os közötti számrendszerben felírt szám értéke. | `from_base("FF", 16)` → `255` |
| `convert_base(text, source_base, target_base)` | Szám átváltása egyik számrendszerből a másikba. | `convert_base("FF", 16, 2)` → `'11111111'` |
| `to_roman(n)` | Egész szám 1-től 3999-ig római számmal. | `to_roman(1994)` → `'MCMXCIV'` |
| `from_roman(text)` | Egy római szám (például 'MCMXCIV') értéke. | `from_roman("MCMXCIV")` → `1994` |

### Szövegek

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `is_palindrome(text, strict=False)` | Igaz, ha a szöveg (vagy szám) visszafelé olvasva ugyanaz. | `is_palindrome("A man, a plan, a canal: Panama")` → `True` |
| `is_anagram(first, second)` | Igaz, ha a két szöveg pontosan ugyanazokból a betűkből áll. | `is_anagram("listen", "silent")` → `True` |
| `count_vowels(text, vowels='aeiou')` | Megszámolja a magánhangzókat; az ékezetesek is számítanak ('é' = 'e'). | `count_vowels("Hello World")` → `3` |
| `remove_accents(text)` | Leveszi az ékezeteket a betűkről, például 'é' -> 'e' és 'ő' -> 'o'. | `remove_accents("Crème brûlée")` → `'Creme brulee'` |
| `words(text)` | Szavakra bontja a szöveget, az írásjeleket és a fölös szóközöket elhagyja. | `words("Hello,   world! It's a well-known fact.")` → `['Hello', 'world', "It's", 'a', 'well-known', 'fact']` |
| `normalize_spaces(text)` | A szóközök, tabulátorok és sortörések sorozatait egy szóközre cseréli, a végeket levágja. | `normalize_spaces("  too    many   spaces  ")` → `'too many spaces'` |
| `hamming_distance(first, second)` | Hány helyen tér el két egyforma hosszú szöveg (vagy lista). | `hamming_distance("karolin", "kathrin")` → `3` |
| `rle_encode(text)` | Futáshossz-kódolás: minden betűsorozatból betű + darabszám lesz. | `rle_encode("aaabbc")` → `'a3b2c1'` |
| `rle_decode(code)` | Visszafejti a futáshossz-kódolást: 'a3b2c1' -> 'aaabbc'. | `rle_decode("a3b2c1")` → `'aaabbc'` |
| `smallest_period(text)` | A legrövidebb részlet, amelyet egymás után többször leírva a teljes szöveget kapjuk. | `smallest_period("abcabcabc")` → `'abc'` |

### Idő és dátum

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `time_to_seconds(*time)` | Időpont átváltása az éjfél óta eltelt másodpercekre. | `time_to_seconds("01:02:03")` → `3723` |
| `seconds_to_time(seconds)` | Másodpercek felírása 'óó:pp:mm' alakban. | `seconds_to_time(3723)` → `'01:02:03'` |
| `time_to_minutes(*time)` | Időpont átváltása az éjfél óta eltelt percekre. | `time_to_minutes("08:30")` → `510` |
| `minutes_to_time(minutes)` | Percek felírása 'óó:pp' alakban. | `minutes_to_time(510)` → `'08:30'` |
| `is_leap_year(year)` | Igaz, ha az év szökőév (Gergely-naptár szerint). | `is_leap_year(2024)` → `True` |
| `days_in_month(year, month)` | Hány napos a hónap, a szökőéveket is figyelembe véve. | `days_in_month(2024, 2)` → `29` |
| `day_of_year(*date)` | Hányadik napja a dátum az évnek (január 1. az 1. nap). | `day_of_year(2024, 3, 1)` → `61` |
| `days_between(first, second)` | Hány nap van két dátum között (sosem negatív). | `days_between("2024-01-01", "2024-03-01")` → `60` |
| `weekday_name(*date)` | A dátum napjának angol neve (például 'Monday'). | `weekday_name(2026, 12, 7)` → `'Monday'` |
| `month_name(month)` | A hónap angol neve (1 = 'January'). | `month_name(3)` → `'March'` |

### Listák

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `max_indices(items, key=None)` | Az összes hely (index), ahol a legnagyobb érték áll. | `max_indices([3, 7, 2, 7])` → `[1, 3]` |
| `min_indices(items, key=None)` | Az összes hely (index), ahol a legkisebb érték áll. | `min_indices([3, 1, 2, 1])` → `[1, 3]` |
| `runs(items, condition=None)` | Az egymás melletti elemek szakaszai (kezdet, hossz) párokként. | `runs([0, 5, 6, 0, 7], lambda x: x > 0)` → `[(1, 2), (4, 1)]` |
| `longest_run(items, condition=None)` | A leghosszabb szakasz (kezdet, hossz) alakban, vagy None, ha nincs ilyen. | `longest_run([0, 5, 6, 0, 7], lambda x: x > 0)` → `(1, 2)` |
| `frequencies(items)` | Melyik elem hányszor fordul elő, a leggyakoribb elöl. | `frequencies("abca")` → `{'a': 2, 'b': 1, 'c': 1}` |
| `most_common(items)` | A leggyakoribb elem; holtversenynél mindegyik. | `most_common([1, 2, 2, 3, 3])` → `[2, 3]` |
| `partition(items, condition)` | Szétválogatja az elemeket: amelyek teljesítik a feltételt, és amelyek nem. | `partition([1, 2, 3, 4], lambda x: x % 2 == 0)` → `([2, 4], [1, 3])` |
| `unique(items)` | Elhagyja az ismétlődő elemeket, de megtartja az eredeti sorrendet. | `unique([3, 1, 3, 2, 1])` → `[3, 1, 2]` |
| `duplicates(items)` | Azok az elemek, amelyek többször is előfordulnak, mindegyik egyszer. | `duplicates([1, 2, 2, 3, 3, 3])` → `[2, 3]` |
| `differences(items)` | A szomszédos elemek különbségei (következő - előző). | `differences([1, 4, 9, 16])` → `[3, 5, 7]` |
| `is_sorted(items, reverse=False, strict=False)` | Igaz, ha az elemek növekvő sorrendben vannak. | `is_sorted([1, 2, 2, 5])` → `True` |
| `peaks(items)` | Azok a helyek, ahol az elem nagyobb mindkét szomszédjánál. | `peaks([1, 3, 2, 5, 4])` → `[1, 3]` |
| `chunks(items, size)` | Adott méretű darabokra vágja az elemeket; az utolsó lehet rövidebb. | `chunks([1, 2, 3, 4, 5, 6, 7], 3)` → `[[1, 2, 3], [4, 5, 6], [7]]` |
| `merge_sorted(first, second)` | Két rendezett listát egy rendezett listává fésül össze. | `merge_sorted([1, 4, 9], [2, 3, 10])` → `[1, 2, 3, 4, 9, 10]` |
| `binary_search(items, target)` | Bináris kereséssel megkeresi az elemet egy rendezett listában, és az első helyét adja. | `binary_search([1, 3, 5, 7, 9], 7)` → `3` |
| `first_true(low, high, condition)` | A legkisebb egész low és high között, amelyre a feltétel igaz (bináris keresés a válaszra). | `first_true(1, 100, lambda x: x * x >= 50)` → `8` |
| `count_pairs_with_sum(items, total)` | Hány olyan i < j indexpár van, amelyre items[i] + items[j] == total. | `count_pairs_with_sum([1, 5, 3, 3], 6)` → `2` |
| `longest_increasing_subsequence(items, strict=True)` | Egy leghosszabb növekvő részsorozat (az elemeinek nem kell szomszédosnak lenniük). | `longest_increasing_subsequence([1, 5, 2, 3])` → `[1, 2, 3]` |

### Rácsok

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `neighbors(row, col, height, width, diagonal=True)` | A (sor, oszlop) mező szomszédai egy magasság x szélesség méretű rácson belül. | `neighbors(0, 0, 3, 3)` → `[(0, 1), (1, 0), (1, 1)]` |
| `grid_distances(grid, start, wall='#', diagonal=False)` | Legalább hány lépés kell a kezdőmezőről a labirintus egyes mezőire (None: oda nem lehet eljutni). | `grid_distances([".#.", "..."], (0, 0))` → `[[0, None, 4], [1, 2, 3]]` |
| `find_regions(grid, value=None, diagonal=False)` | A rács összefüggő területei (például a szigetek), mindegyik (sor, oszlop) párok listájaként. | `find_regions(["#.#", "#.."], "#")` → `[[(0, 0), (1, 0)], [(0, 2)]]` |
| `follow_path(moves, start=(0, 0), directions=None)` | Végigmegy egy 'RRDL'-hez hasonló lépéssoron, és visszaadja az összes érintett mezőt. | `follow_path("RRU")` → `[(0, 0), (0, 1), (0, 2), (-1, 2)]` |

### Gráfok és csoportok

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `UnionFind(items=(), pairs=())` | Összevonható csoportok nyilvántartása (diszjunkt halmazok, unió-holvan). | `UnionFind(5, [(0, 1), (3, 4)]).groups()` → `[[0, 1], [2], [3, 4]]` |
| `topological_sort(pairs, items=())` | Úgy rendezi sorba a dolgokat, hogy minden (előbb, később) párban az első kerüljön előre. | `topological_sort([(1, 3), (2, 3)])` → `[1, 2, 3]` |

### Geometria

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `distance(p, q)` | Két pont távolsága (bármennyi koordinátával). | `distance((0, 0), (3, 4))` → `5.0` |
| `is_triangle(a, b, c)` | Igaz, ha a három hosszból háromszög szerkeszthető. | `is_triangle(3, 4, 5)` → `True` |
| `triangle_area(a, b, c)` | A háromszög területe a három oldalából (Hérón-képlet). | `triangle_area(3, 4, 5)` → `6.0` |
| `is_right_triangle(a, b, c)` | Igaz, ha a három oldal derékszögű háromszöget alkot (bármilyen sorrendben). | `is_right_triangle(5, 3, 4)` → `True` |
| `polygon_perimeter(points)` | A sokszög kerülete a sorrendben megadott csúcsaiból. | `polygon_perimeter([(0, 0), (4, 0), (4, 3)])` → `12.0` |
| `polygon_area(points)` | A sokszög területe a sorrendben megadott csúcsaiból. | `polygon_area([(0, 0), (4, 0), (4, 3)])` → `6.0` |

### Statisztika

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `mean(numbers)` | A számok átlaga (számtani közepe). | `mean([1, 2, 3, 4])` → `2.5` |
| `median(numbers)` | A számok mediánja (a rendezés utáni középső érték). | `median([1, 3, 2])` → `2` |
| `mode(items)` | A leggyakoribb érték(ek): a most_common() matekos néven. | `mode([1, 2, 2, 3, 3])` → `[2, 3]` |
| `std_dev(numbers, sample=False)` | A számok szórása (alapból n-nel oszt, ahogy az iskolában). | `std_dev([2, 4, 4, 4, 5, 5, 7, 9])` → `2.0` |

### Kerekítés, százalék, egyenletek

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `round_half_up(x, digits=0)` | Kerekítés úgy, ahogy az iskolában: a feles értékek a nullától távolabbra kerekednek, 2.5-ből 3 lesz. | `round_half_up(2.5)` → `3` |
| `percent(part, whole, digits=None)` | Hány százaléka a rész az egésznek, kérésre kerekítve. | `percent(15, 60)` → `25.0` |
| `solve_quadratic(a, b, c)` | Megoldja az a\*x^2 + b\*x + c = 0 egyenletet; a valós megoldások növekvő sorrendben. | `solve_quadratic(1, -3, 2)` → `[1.0, 2.0]` |

### Bemenet beolvasása

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `read_ints(text=None, sep=None)` | A bemenet következő sorában (vagy a megadott szövegben) álló egész számok. | `read_ints("3 5 7")` → `[3, 5, 7]` |

### Eszközök

| Függvény | Mit csinál | Példa |
| --- | --- | --- |
| `show_source(func, docstrings=True)` | Kiírja a függvény kódját mindazzal együtt, ami kell hozzá, bemásolható formában. | `show_source("digit_sum", docstrings=False)` |
| `cheatsheet(search='')` | Kiírja az összes függvényt egysoros leírással és példával. | `cheatsheet("roman")` |

<!-- reference-hu:end -->

## Fejlesztés

A forráskód itt található: https://github.com/Gy-mods/Math-Quality-of-Life-Py

```
python -m unittest discover -s tests   # tesztek (minden fenti példa egyben teszt is)
python scripts/make_readme.py          # a két függvénylista frissítése ebben a fájlban
```

Új verzió kiadása a PyPI-ra:
[PUBLISHING.md](https://github.com/Gy-mods/Math-Quality-of-Life-Py/blob/main/PUBLISHING.md) (angolul).

## Licenc

MIT

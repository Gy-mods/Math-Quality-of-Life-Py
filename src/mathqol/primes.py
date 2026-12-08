"""Primes and divisors

Prime tests and prime lists, prime factors, divisors, gcd and lcm, and special
numbers: perfect, amicable, Armstrong, twin primes, Goldbach pairs.
"""

import math


def is_prime(n: int) -> bool:
    """Return True if n is a prime number.

    >>> is_prime(97)
    True
    >>> is_prime(1)
    False
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    divisor = 5
    while divisor * divisor <= n:
        if n % divisor == 0 or n % (divisor + 2) == 0:
            return False
        divisor += 6
    return True


def primes_up_to(n: int) -> list:
    """Return every prime number from 2 up to n (n included).

    Uses the sieve of Eratosthenes, so it is quick even for millions.

    >>> primes_up_to(30)
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    if n < 2:
        return []
    is_candidate = [True] * (n + 1)
    is_candidate[0] = is_candidate[1] = False
    for p in range(2, math.isqrt(n) + 1):
        if is_candidate[p]:
            # cross out every multiple of p, starting at p * p
            is_candidate[p * p :: p] = [False] * len(range(p * p, n + 1, p))
    return [number for number in range(n + 1) if is_candidate[number]]


def first_primes(count: int) -> list:
    """Return the first `count` prime numbers.

    >>> first_primes(5)
    [2, 3, 5, 7, 11]
    """
    primes = []
    candidate = 2
    while len(primes) < count:
        if is_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes


def next_prime(n: int) -> int:
    """Return the smallest prime number that is greater than n.

    >>> next_prime(100)
    101
    >>> next_prime(7)
    11
    """
    candidate = max(n + 1, 2)
    while not is_prime(candidate):
        candidate += 1
    return candidate


def prime_factors(n: int) -> list:
    """Return the prime factors of n in increasing order, with repetition.

    >>> prime_factors(360)
    [2, 2, 2, 3, 3, 5]
    >>> prime_factors(97)
    [97]
    """
    if n < 1:
        raise ValueError(f"prime_factors() needs a positive whole number, got {n!r}")
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def factorization_string(n: int) -> str:
    """Return the prime factorization of n as text, like '2^3 * 3^2 * 5'.

    >>> factorization_string(360)
    '2^3 * 3^2 * 5'
    >>> factorization_string(13)
    '13'
    """
    factors = prime_factors(n)
    if not factors:
        return "1"
    parts = []
    for p in sorted(set(factors)):
        power = factors.count(p)
        parts.append(f"{p}^{power}" if power > 1 else str(p))
    return " * ".join(parts)


def divisors(n: int) -> list:
    """Return every positive divisor of n in increasing order.

    >>> divisors(12)
    [1, 2, 3, 4, 6, 12]
    """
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
    """Return the divisors of n that are smaller than n (1 included).

    These are the divisors used for perfect and amicable numbers.

    >>> proper_divisors(12)
    [1, 2, 3, 4, 6]
    """
    return divisors(n)[:-1]


def nontrivial_divisors(n: int) -> list:
    """Return the divisors of n other than 1 and n itself.

    >>> nontrivial_divisors(12)
    [2, 3, 4, 6]
    >>> nontrivial_divisors(13)
    []
    """
    return divisors(n)[1:-1]


def gcd(*numbers) -> int:
    """Return the greatest common divisor of two or more whole numbers.

    You can also give a single list of numbers.

    >>> gcd(12, 18)
    6
    >>> gcd([12, 18, 30])
    6
    """
    if len(numbers) == 1 and not isinstance(numbers[0], int):
        numbers = tuple(numbers[0])
    if not numbers:
        raise ValueError("gcd() needs at least one number")
    result = 0
    for x in numbers:
        result = math.gcd(result, x)
    return result


def lcm(*numbers) -> int:
    """Return the least common multiple of two or more whole numbers.

    You can also give a single list of numbers.

    >>> lcm(4, 6)
    12
    >>> lcm([2, 3, 4])
    12
    """
    if len(numbers) == 1 and not isinstance(numbers[0], int):
        numbers = tuple(numbers[0])
    if not numbers:
        raise ValueError("lcm() needs at least one number")
    result = 1
    for x in numbers:
        if x == 0:
            return 0
        result = abs(result * x) // math.gcd(result, x)
    return result


def is_perfect(n: int) -> bool:
    """Return True if n equals the sum of its proper divisors (a perfect number).

    >>> is_perfect(28)
    True
    >>> is_perfect(12)
    False
    """
    return n > 1 and sum(proper_divisors(n)) == n


def is_amicable(a: int, b: int) -> bool:
    """Return True if a and b are an amicable pair of numbers.

    Two different numbers are amicable when each one is the sum of the
    other one's proper divisors.

    >>> is_amicable(220, 284)
    True
    >>> is_amicable(6, 6)
    False
    """
    if a == b or a < 2 or b < 2:
        return False
    return sum(proper_divisors(a)) == b and sum(proper_divisors(b)) == a


def is_perfect_square(n: int) -> bool:
    """Return True if n is a perfect square (0, 1, 4, 9, 16, ...).

    Exact even for huge numbers: no floating point rounding errors.

    >>> is_perfect_square(49)
    True
    >>> is_perfect_square(50)
    False
    """
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


def is_coprime(a: int, b: int) -> bool:
    """Return True if a and b have no common divisor except 1.

    >>> is_coprime(8, 15)
    True
    >>> is_coprime(8, 12)
    False
    """
    return math.gcd(a, b) == 1


def is_armstrong(n: int) -> bool:
    """Return True if n is an Armstrong (narcissistic) number, like 153.

    Each digit is raised to the power of the number of digits, and the sum
    must give n back: 153 = 1^3 + 5^3 + 3^3.

    >>> is_armstrong(153)
    True
    >>> is_armstrong(154)
    False
    """
    if n < 0:
        return False
    text = str(n)
    return sum(int(d) ** len(text) for d in text) == n


def twin_primes(n: int) -> list:
    """Return the twin prime pairs (p, p + 2) where both numbers are at most n.

    >>> twin_primes(20)
    [(3, 5), (5, 7), (11, 13), (17, 19)]
    """
    primes = primes_up_to(n)
    prime_set = set(primes)
    return [(p, p + 2) for p in primes if p + 2 in prime_set]


def goldbach_pair(n: int) -> tuple:
    """Write an even number n >= 4 as the sum of two primes (p, q), p <= q.

    The pair with the smallest p is returned.

    >>> goldbach_pair(28)
    (5, 23)
    >>> goldbach_pair(4)
    (2, 2)
    """
    if n < 4 or n % 2 != 0:
        raise ValueError(f"goldbach_pair() needs an even number of at least 4, got {n!r}")
    for p in range(2, n // 2 + 1):
        if is_prime(p) and is_prime(n - p):
            return (p, n - p)
    raise ValueError(f"no Goldbach pair found for {n}")

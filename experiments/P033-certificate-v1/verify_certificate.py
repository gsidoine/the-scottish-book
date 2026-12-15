#!/usr/bin/env python3
"""Independent, dependency-free verification for Three Prime Sums Suffice...

Usage: python3 verify_certificate.py
Checks the 103-row CSV certificate, 3 <= n <= 120 by exhaustive
prime-label search, and the three exact rational sieve-error budgets.
This program does not establish the cited analytic number-theory bounds.
"""
from csv import DictReader
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path

DATA = Path(__file__).with_name('prime_triples.csv')


def primes_leq(n):
    s = bytearray(b'\1') * (n + 1)
    s[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if s[p]:
            s[p*p::p] = b'\0' * len(s[p*p::p])
    return [i for i, yes in enumerate(s) if yes]


def is_prime_by_trial(n, divisors):
    if n < 2:
        return False
    for p in divisors:
        if p*p > n:
            return True
        if n % p == 0:
            return False
    # Complete divisor sieve includes all primes up to floor(sqrt(max label)).
    return True


def connected(n, colors):
    parent = list(range(n+1))
    size = [1] * (n+1)

    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for prime in colors:
        for a in range(max(1, prime-n), min(n, (prime-1)//2)+1):
            b = prime - a
            if not a < b <= n:
                continue
            x, y = find(a), find(b)
            if x == y:
                continue
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]
            if size[x] == n:
                return True
    return size[find(1)] == n


def check_small():
    two = three = 0
    for n in range(3, 121):
        colors = primes_leq(2*n-1)
        found = 0
        for count in (2, 3):
            if any(connected(n, colorset) for colorset in combinations(colors, count)):
                found = count
                break
        assert found in (2, 3), f'No connecting palette for n={n}'
        two += found == 2
        three += found == 3
    assert (two, three) == (28, 90)
    return two, three


def check_table():
    with DATA.open(newline='', encoding='utf-8') as handle:
        rows = [{k: int(v) for k, v in row.items()} for row in DictReader(handle)]
    assert len(rows) == 103, len(rows)
    maxlabel = max(row['r'] for row in rows)
    smallprimes = primes_leq(isqrt(maxlabel) + 1)
    expected = 121
    labels = set()
    for idx, row in enumerate(rows, 1):
        low, high, p, q, r = (row[k] for k in ('first_n', 'last_n', 'p', 'q', 'r'))
        assert low == expected, (idx, low, expected)
        assert p < q < low <= high < r, idx
        for label in (p, q, r):
            assert is_prime_by_trial(label, smallprimes), (idx, label)
            labels.add(label)
        assert gcd((q-p)//2, (r-p)//2) == 1, idx
        assert (q-p) % 2 == (r-p) % 2 == 0
        assert 6*low >= 5*r-2, idx
        assert 4*high <= 5*p+2, idx
        # The endpoint inequalities imply for *all* low <= n <= high:
        # 5*max(n-p,r-n) <= n+2 (monotonicity on each side).
        for n in (low, high):
            assert 5*max(n-p, r-n) <= n+2, idx
        expected = high+1
    assert expected-1 == 10_034_390_380
    assert expected-1 >= 10**10
    return len(rows), expected-1, len(labels)


def check_rational_bounds():
    epsilon = F(7, 10_000)
    small = (
        (1+2*epsilon)**3/4 + F(1, 2) + 12*epsilon
        + 1500*epsilon**2 + 250500*epsilon**3
    ) / (F(98, 100)*F(99, 100)**2)
    middle = 8 / (F(98, 100)*F(42, 100)**3*999)
    large = F(102, 49) * (
        F(24**2, 10**5-1) + F(6*24**2*25, 10**10))
    assert small < F(4, 5)
    assert middle < F(3, 25)
    assert large < F(1, 50)
    assert small + middle + large < 1
    return small, middle, large


def main():
    two, three = check_small()
    rows, end, distinct = check_table()
    s, m, l = check_rational_bounds()
    print(f'Small orders 3..120: {two} two-label cases; {three} three-label cases.')
    print(f'Rows: {rows}; contiguous coverage: 121..{end:,}.')
    print(f'Prime-label occurrences: {3*rows}; distinct labels: {distinct}.')
    print('Rational obstruction bounds:',*[f'{float(x):.9f}' for x in (s,m,l)])
    print(f'Total: {float(s+m+l):.9f} < 1.')
    print('Certificate verification passed.')


if __name__ == '__main__':
    main()

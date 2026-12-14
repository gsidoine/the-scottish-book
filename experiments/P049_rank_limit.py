"""Exact finite checks and rational block integrals for P049.

The integral returned excludes the density factor c_K.
Run: python experiments/P049_rank_limit.py
"""
from fractions import Fraction
from math import gcd, isqrt, prod


def primes_through(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i in pivots:
                row ^= pivots[i]
            else:
                pivots[i] = row
                break
    return len(pivots)


def smooth_up_to(n, primes):
    values = [1]
    for p in primes:
        new = []
        for a in values:
            while a <= n:
                new.append(a)
                a *= p
        values = new
    return sorted(values)


def restrict_rows(rows, mask):
    return [row & mask for i, row in enumerate(rows) if mask >> i & 1]


def mobius(n):
    sign = 1
    for p in primes_through(isqrt(n)):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign = -sign
    return -sign if n > 1 else sign


def rough_part(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def check_truncation(max_n=9):
    checked = 0
    for n in range(1, max_n + 1):
        mu = [0] + [mobius(d) for d in range(1, n + 1)]
        full = [sum((gcd(a, b) == 1) << (b - 1)
                    for b in range(1, n + 1))
                for a in range(1, n + 1)]
        for K in range(2, 6):
            small = primes_through(K)
            rough = [rough_part(a, small) for a in range(1, n + 1)]
            rows = []
            block_rows = []
            for a in range(1, n + 1):
                r = rough[a-1]
                direct = 0
                blocked = 0
                for b in range(1, n + 1):
                    z = sum(mu[d] for d in range(1, min(a, b) + 1)
                            if K*d > n and a % d == b % d == 0)
                    direct |= (z % 2) << (b-1)
                    if rough[b-1] == r and mu[r]:
                        h = gcd(a//r, b//r)
                        z = sum(mu[d] for d in range(1, h + 1)
                                if h % d == 0 and K*r*d > n)
                        blocked |= (z % 2) << (b-1)
                rows.append(direct)
                block_rows.append(blocked)
            assert rows == block_rows
            error = sum(abs(mu[d]) for d in range(1, n//K + 1))
            for mask in range(1 << n):
                a = binary_rank(restrict_rows(full, mask))
                b = binary_rank(restrict_rows(rows, mask))
                assert abs(a-b) <= error
                checked += 1
    return checked


def block_integral(K, p):
    """Compute the integral as an exact Fraction (small K recommended)."""
    p = Fraction(p)
    primes = primes_through(K)
    P = prod(primes)
    values = smooth_up_to(K*P, primes)
    divisors = [a for a in values if P % a == 0]
    bounds = sorted({Fraction(1, K*P), Fraction(1)} |
                    {Fraction(1, a) for a in values} |
                    {Fraction(1, K*d) for d in divisors})
    answer = Fraction(0)
    cache = {}
    for left, right in zip(bounds, bounds[1:]):
        x = (left+right)/2
        counts = {}
        for a in values:
            if a*x > 1:
                break
            r = gcd(a, P)
            counts[r] = counts.get(r, 0) + 1
        radicals = list(counts)
        active = [d for d in divisors if K*x*d > 1]
        rows = [sum((sum(gcd(a, b) % d == 0 for d in active) % 2) << j
                    for j, b in enumerate(radicals)) for a in radicals]
        # Zero rows do not contribute. Identical rows in a symmetric
        # matrix may be represented by one index, retained if any copy is.
        idx = [i for i, row in enumerate(rows) if row]
        radicals = [radicals[i] for i in idx]
        rows = [sum(((rows[i] >> j) & 1) << k for k, j in enumerate(idx))
                for i in idx]
        groups = {}
        for i, row in enumerate(rows):
            groups.setdefault(row, []).append(i)
        idx = [g[0] for g in groups.values()]
        multiplicities = [sum(counts[radicals[i]] for i in g)
                          for g in groups.values()]
        rows = [sum(((rows[i] >> j) & 1) << k for k, j in enumerate(idx))
                for i in idx]
        key = (tuple(rows), tuple(multiplicities))
        if key not in cache:
            den, num = p.denominator, p.numerator
            weights = [den**c for c in multiplicities]
            w0 = [(den-num)**c for c in multiplicities]
            w1 = [a-b for a,b in zip(weights, w0)]
            total = 0
            for mask in range(1, 1 << len(rows)):
                weight = prod(w1[i] if mask >> i & 1 else w0[i]
                              for i in range(len(rows)))
                total += weight*binary_rank(restrict_rows(rows, mask))
            cache[key] = Fraction(total, prod(weights))
        answer += (right-left)*cache[key]
    return answer


def verify():
    checked = check_truncation()
    assert block_integral(2, Fraction(1, 2)) == Fraction(3, 8)
    assert block_integral(3, Fraction(1, 2)) == Fraction(23, 36)
    assert block_integral(5, Fraction(1, 2)) == Fraction(889, 960)
    assert block_integral(7, Fraction(1, 2)) == Fraction(179853, 156800)
    print("Verified", checked, "finite truncation cases and four exact integrals")


if __name__ == "__main__":
    verify()

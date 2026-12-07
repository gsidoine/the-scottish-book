#!/usr/bin/env python3
"""Check the exact interval certificate for four prime sums (P034).

For every odd n in a certified interval [lo,hi], the four labels satisfy
p<q<=n<r<s, n-1>=3*(s-p), and gcd-one half-differences.
The four-offset component theorem and six-cycle lemma supply connectivity
and 2-vertex-connectivity, respectively.
This verifier uses integer arithmetic and trial division only.
"""
import csv
from math import gcd, isqrt
from pathlib import Path


def prime(p):
    if p == 2:
        return True
    if p < 2 or p % 2 == 0:
        return False
    return all(p % d for d in range(3, isqrt(p) + 1, 2))


def main():
    path = Path(__file__).with_name('P034_palette_intervals.csv')
    expected = 3003
    count = 0
    with path.open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            lo, hi, p, q, r, s = (int(row[k]) for k in ('lo','hi','p','q','r','s'))
            assert lo == expected and lo <= hi and lo % 2 == hi % 2 == 1
            assert 3 <= p < q <= lo <= hi <= r-2 < r < s
            assert all(x % 2 and prime(x) for x in (p,q,r,s))
            assert gcd((q-p)//2, (r-p)//2) == 1
            assert lo-1 >= 3*(s-p)
            # Redundant endpoint bounds retained for comparison with P033.
            assert lo >= 5*(r-lo)-2
            assert hi >= 5*(hi-p)-2
            expected = hi + 2
            count += 1
    assert count == 108 and expected == 11057258197
    assert expected > 10**10
    print(f'PASS: {count} prime palettes cover every odd n from 3003 to {expected-2}.')

if __name__ == '__main__':
    main()

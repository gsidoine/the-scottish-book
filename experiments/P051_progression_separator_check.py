"""Finite check of progression-core separator patterns using integer bit masks.

The step-two tests concern odd periods only. These finite checks are not
a proof of the step-two case for unbounded periods.
"""
from itertools import product


def masks(m, r, step):
    def mask(indices):
        return sum(1 << x for x in set(indices))

    for l in range(1, m):
        for u in range(l+r, m):
            for alpha, beta in product(range(r+1), repeat=2):
                if l-alpha < 1 or u+beta >= m:
                    continue
                M = u-l+1
                s_A = alpha+beta
                if m-M-s_A < r+1:
                    continue
                # Minimum degree at surviving right vertices.
                if M+s_A < 2*r+1 or m-M < 2*r:
                    continue
                X = set(range(l-alpha)) | set(range(u+beta+1, m))
                Y = set(range(l, u+1))
                XP = {(x+t) % m for x in X for t in range(r+1)}
                YP = {(x+t) % m for x in Y for t in range(r+1)}
                assert XP | YP == set(range(m))
                assert len(XP & YP) == 2*r-s_A
                Ared = mask(step*x % m for x in X) | (1 << m)
                Ablue = mask(step*x % m for x in Y)
                Bred = mask(step*x % m for x in XP-YP)
                Bblue = mask(step*x % m for x in YP-XP)
                yield Ared, Ablue, Bred, Bblue


def check(m, r, step):
    k = 2*r+1
    whole = (1 << m)-1
    span_left = 2*r-step*r
    patterns = 0
    tested_ranges = 0
    max_min_sign = 0
    for Ared, Ablue, Bred, Bblue in masks(m, r, step):
        for p in range(m-step*r):
            R = ((Bred << p) | (Bred >> (m-p))) & whole
            B = ((Bblue << p) | (Bblue >> (m-p))) & whole
            good = set()
            for d in range(max(-m, p-m-span_left),
                           min(m-1, p+step*r+span_left)+1):
                if d >= 0:
                    bad = ((Ared << d) & B) or ((Ablue << d) & R)
                else:
                    bad = ((Ared >> -d) & B) or ((Ablue >> -d) & R)
                if not bad:
                    good.add(d)
            patterns += 1
            for e in range(span_left+1):
                for f in range(span_left-e+1):
                    a, b = m-p+e, p+step*r+f
                    if a > m or b >= m or a < k or b < k-1:
                        continue
                    n = sum(-a <= d < 0 for d in good)
                    z = sum(0 <= d <= b for d in good)
                    max_min_sign = max(max_min_sign, min(n, z))
                    tested_ranges += 1
                    assert min(n, z) < k, (m, r, step, p, a, b, n, z)
    return patterns, tested_ranges, max_min_sign


def main():
    for r in range(2, 5):
        for m in range(2*r+1, 4*r+6):
            count, ranges, bound = check(m, r, 1)
            print(f'step=1 k={2*r+1} m={m}: {count} patterns, {ranges} ranges, max min-sign={bound}', flush=True)
    for r in range(2, 5):
        for m in range(4*r+1, 4*r+8, 2):
            count, ranges, bound = check(m, r, 2)
            print(f'step=2 k={2*r+1} m={m}: {count} patterns, {ranges} ranges, max min-sign={bound}', flush=True)


if __name__ == '__main__':
    main()

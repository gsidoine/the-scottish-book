"""Finite checks of the critical paired-core criteria (requires NetworkX)."""
from math import gcd, isqrt
from random import Random
import networkx as nx


def prime(m):
    return m >= 2 and all(m % j for j in range(2, isqrt(m) + 1))


def progression(P, m):
    return any({(a + j*t) % m for j in range(len(P))} == P
               for a in P for t in range(1, m) if gcd(t, m) == 1)


def paired(D, m):
    return {p for p in range(m) if p in D and p-m in D}


def verify(D, m, k):
    assert sum(d < 0 for d in D) == sum(d >= 0 for d in D) == k
    assert m == max(D) - min(D) - k + 1
    G = nx.Graph()
    G.add_nodes_from((0, i) for i in range(m+1))
    G.add_nodes_from((1, j) for j in range(m))
    G.add_edges_from(((0, i), (1, i+d)) for i in range(m+1)
                     for d in D if 0 <= i+d < m)
    assert nx.node_connectivity(G) == k, (D, m, k)


def main():
    rng = Random(512026)
    for k in (5, 7, 9, 11):
        r = (k-1)//2
        m = next(t for t in range(2*k+1, 4*k) if prime(t))
        nonap = set()
        while len(nonap) < 15:
            P = {0, *rng.sample(range(1, k), r)}
            if progression(P, m):
                continue
            D = frozenset({*range(k), *(p-m for p in P),
                           *rng.sample(range(-m+k, 0), r)})
            if D in nonap:
                continue
            assert paired(D, m) == P
            verify(D, m, k)
            nonap.add(D)
        for j in range(15):
            t = 2*k+j
            P = set(range(r+1))
            D = {*range(k), *(p-t for p in P),
                 *rng.sample(range(-t+k, 0), r)}
            assert paired(D, t) == P
            verify(D, t, k)
        print(f'k={k}: 15 prime non-AP, 15 incomplete-boundary examples', flush=True)


if __name__ == '__main__':
    main()

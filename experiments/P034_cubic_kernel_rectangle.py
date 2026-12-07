#!/usr/bin/env python3
"""Exact critical-graph tests for the P034 cubic-kernel reduction.

For each 1 <= u,v <= MAX_GAP, test all representative pairs
u+1 <= a <= 2u+v-1 and v <= b <= 2v+u-2.
When gcd(a+b,u,v)=1, verify 2-vertex-connectivity.

The elementary periodicity lemma proves that these tests cover ALL
a >= u+1 and b >= v with the specified gaps, without a span bound.
The finite computation is part of the computer-assisted theorem.
No numerical test proves the unrestricted conjecture (arbitrary u,v).
"""
import argparse
from collections import Counter
from math import gcd


def graph(a, b, u, v):
    assert a >= u + 1 and b >= v >= 1 and u >= 1
    Q = a + b
    adj = [[] for _ in range(2 * Q - 1)]
    for k in range(Q):
        for d in (-a, -a + u, b - v, b):
            j = k + d
            if 0 <= j < Q - 1:
                y = Q + j
                adj[k].append(y)
                adj[y].append(k)
    return adj


def biconnected(adj):
    """Iterative low-link articulation test, including root and reachability."""
    n = len(adj)
    if n < 3 or any(len(row) < 2 for row in adj):
        return False
    tin = [-1] * n
    low = [0] * n
    parent = [-1] * n
    next_edge = [0] * n
    tin[0] = low[0] = 0
    clock = 1
    root_children = 0
    stack = [0]
    while stack:
        x = stack[-1]
        if next_edge[x] == len(adj[x]):
            stack.pop()
            if parent[x] != -1:
                p = parent[x]
                if parent[p] != -1 and low[x] >= tin[p]:
                    return False
                low[p] = min(low[p], low[x])
            continue
        y = adj[x][next_edge[x]]
        next_edge[x] += 1
        if tin[y] == -1:
            parent[y] = x
            if x == 0:
                root_children += 1
                if root_children > 1:
                    return False
            tin[y] = low[y] = clock
            clock += 1
            stack.append(y)
        elif y != parent[x]:
            low[x] = min(low[x], tin[y])
    return clock == n


def cubic_kernel(a, b, u, v):
    """Multiset of kernel edges, degree-three vertices labelled relative to a,b."""
    adj = graph(a, b, u, v)
    Q = a + b
    hubs = {k for k, row in enumerate(adj) if len(row) == 3}
    assert len(hubs) == 2 * (u + v - 1)
    assert all(len(row) in (2, 3) for row in adj)

    def label(z):
        return ("A", z - a) if z < Q else ("B", z - Q - b)

    seen = set()
    edges = Counter()
    for x in hubs:
        for y in adj[x]:
            e = (min(x, y), max(x, y))
            if e in seen:
                continue
            prev, cur = x, y
            while cur not in hubs:
                seen.add((min(prev, cur), max(prev, cur)))
                nxt = next(t for t in adj[cur] if t != prev)
                prev, cur = cur, nxt
            seen.add((min(prev, cur), max(prev, cur)))
            edges[tuple(sorted((label(x), label(cur))))] += 1
    return edges


def verify_periodicity():
    cases = 0
    for u in range(1, 13):
        for v in range(1, 13):
            for a in range(2 * u, 2 * u + 8):
                for b in range(v, v + 8):
                    assert cubic_kernel(a, b, u, v) == cubic_kernel(
                        a + v, b, u, v), ("a-period", a, b, u, v)
                    cases += 1
            for b in range(2 * v - 1, 2 * v + 7):
                for a in range(u + 1, u + 9):
                    assert cubic_kernel(a, b, u, v) == cubic_kernel(
                        a, b + u, u, v), ("b-period", a, b, u, v)
                    cases += 1
    assert cases == 18432
    print(f"Periodicity cross-checks: {cases:,} passed.")


def verify_petersen():
    adj = graph(3, 4, 2, 4)
    assert [k for k, row in enumerate(adj) if len(row) == 2] == [0, 2, 6]
    # Raw vertices: A_0,...,A_6 are 0,...,6; B_0,...,B_5 are 7,...,12.
    # Explicit isomorphism from the ten cubic vertices to standard G(5,2).
    mapping = {1: 0, 3: 3, 4: 6, 5: 7, 7: 4,
               8: 1, 9: 2, 10: 8, 11: 9, 12: 5}
    seen, actual = set(), Counter()
    for x in mapping:
        for y in adj[x]:
            if (min(x, y), max(x, y)) in seen:
                continue
            prev, cur = x, y
            while cur not in mapping:
                seen.add((min(prev, cur), max(prev, cur)))
                nxt = next(z for z in adj[cur] if z != prev)
                prev, cur = cur, nxt
            seen.add((min(prev, cur), max(prev, cur)))
            actual[tuple(sorted((mapping[x], mapping[cur])))] += 1
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((i, i + 5))
        edges.append((5 + i, 5 + (i + 2) % 5))
    expected = Counter(tuple(sorted(e)) for e in edges)
    assert actual == expected and sum(actual.values()) == 15
    assert biconnected(adj)
    print("Petersen cubic kernel: exact labelled edge correspondence passed.")


def verify_rectangle(max_gap):
    total = 0
    qualifying = 0
    for u in range(1, max_gap + 1):
        for v in range(1, max_gap + 1):
            for a in range(u + 1, 2 * u + v):
                for b in range(v, 2 * v + u - 1):
                    total += 1
                    if gcd(a + b, gcd(u, v)) != 1:
                        continue
                    assert biconnected(graph(a, b, u, v)), (a, b, u, v)
                    qualifying += 1
    expected_total = sum((u + v - 1) ** 2
                         for u in range(1, max_gap + 1)
                         for v in range(1, max_gap + 1))
    assert total == expected_total
    if max_gap == 24:
        assert total == 386976 and qualifying == 318150
    print(f"PASS: gaps <= {max_gap}: {qualifying:,} gcd-one graphs "
          f"out of {total:,} representatives.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--max-gap", type=int, default=24)
    args = p.parse_args()
    assert 1 <= args.max_gap <= 100
    verify_petersen()
    verify_periodicity()
    verify_rectangle(args.max_gap)


if __name__ == "__main__":
    main()

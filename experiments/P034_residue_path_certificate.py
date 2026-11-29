#!/usr/bin/env python3
"""Check exact component counts and divisible-gap biconnectivity.

Finite tests support, but are not used in place of, the accompanying
all-order proofs. Python standard library only.
"""
from math import gcd
from random import Random


def graph(a, b, u, v):
    assert a >= u + 1 and b >= v >= 1 and u >= 1
    Q = a + b
    m = Q - 1
    G = [[] for _ in range(2 * Q - 1)]
    for k in range(Q):
        for delta in (-a, -a + u, b - v, b):
            j = k + delta
            if 0 <= j < m:
                y = Q + j
                G[k].append(y)
                G[y].append(k)
    return G


def components(G):
    n = len(G)
    seen = bytearray(n)
    count = 0
    for root in range(n):
        if seen[root]:
            continue
        count += 1
        seen[root] = 1
        todo = [root]
        while todo:
            for z in G[todo.pop()]:
                if not seen[z]:
                    seen[z] = 1
                    todo.append(z)
    return count


def biconnected(G):
    n = len(G)
    if n < 3 or any(len(row) < 2 for row in G):
        return False
    tin = [-1] * n
    low = [0] * n
    parent = [-1] * n
    next_neighbor = [0] * n
    t = 0
    tin[0] = low[0] = t
    t += 1
    stack = [0]
    root_children = 0
    while stack:
        x = stack[-1]
        if next_neighbor[x] == len(G[x]):
            stack.pop()
            if parent[x] != -1:
                y = parent[x]
                low[y] = min(low[y], low[x])
                if parent[y] != -1 and low[x] >= tin[y]:
                    return False
            continue
        y = G[x][next_neighbor[x]]
        next_neighbor[x] += 1
        if tin[y] == -1:
            parent[y] = x
            if x == 0:
                root_children += 1
                if root_children > 1:
                    return False
            tin[y] = low[y] = t
            t += 1
            stack.append(y)
        elif y != parent[x]:
            low[x] = min(low[x], tin[y])
    return t == n


def main():
    count = 0
    for Q in range(3, 36):
        for a in range(2, Q):
            b = Q - a
            for u in range(1, a):
                for v in range(1, b + 1):
                    got = components(graph(a, b, u, v))
                    expected = gcd(Q, gcd(u, v))
                    assert got == expected, (Q, a, u, v, got, expected)
                    count += 1
    assert count == 58905
    print(f"Component formula: {count:,} configurations, all passed.")

    same = 0
    for Q in range(3, 91):
        for d in range(1, (Q - 1) // 2 + 1):
            for a in range(d + 1, Q - d + 1):
                b = Q - a
                H = graph(a, b, d, d)
                expected = gcd(Q, d) == 1
                result = biconnected(H)
                assert result == expected, (Q, a, d, result, expected)
                same += 1
    assert same == 59730
    print(f"Equal-gap criterion: {same:,} configurations, all passed.")

    divisible = 0
    for Q in range(3, 53):
        for a in range(2, Q):
            b = Q - a
            for u in range(1, a):
                for v in range(1, b + 1):
                    if u % v != 0 and v % u != 0:
                        continue
                    expected = gcd(Q, gcd(u, v)) == 1
                    result = biconnected(graph(a, b, u, v))
                    assert result == expected, (Q, a, u, v, result, expected)
                    divisible += 1
    assert divisible == 100709
    print(f"Divisible-gap criterion: {divisible:,} configurations, all passed.")

    # The incidence-graph criterion is sufficient but not necessary.
    # (a,b,u,v)=(3,4,2,3) is biconnected although its incidence
    # graph has a degree-one path vertex P_0.
    assert biconnected(graph(3, 4, 2, 3))

    rng = Random(34)
    for _ in range(1000):
        Q = rng.randrange(91, 701)
        a = rng.randrange(2, Q)
        b = Q - a
        u = rng.randrange(1, a)
        v = rng.randrange(1, b + 1)
        assert components(graph(a, b, u, v)) == gcd(Q, gcd(u, v))
    print("Large-span component formula: 1,000 deterministic samples passed.")


if __name__ == '__main__':
    main()

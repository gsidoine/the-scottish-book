"""Finite checks of composite-period rigidity (requires NetworkX)."""
from itertools import combinations
from random import Random
import networkx as nx


def ap(P):
    a = sorted(P)
    return len(set(y-x for x, y in zip(a, a[1:]))) == 1


def paired(D, m):
    return {p for p in range(m) if p in D and p-m in D}


def verify(D, m, k):
    assert len(D) == 2*k and sum(x < 0 for x in D) == k
    assert m == max(D) - min(D) - k + 1
    P = paired(D, m)
    assert len(P) >= (k+1)//2 and (len(P) > (k+1)//2 or not ap(P))
    G = nx.Graph()
    G.add_nodes_from((0, i) for i in range(m+1))
    G.add_nodes_from((1, j) for j in range(m))
    G.add_edges_from(((0, i), (1, i+d)) for i in range(m+1)
                     for d in D if 0 <= i+d < m)
    assert nx.node_connectivity(G) == k, (D, m, k)


def main():
    rng = Random(20261214)
    for k in (5, 7, 9, 11):
        r = (k-1)//2
        count = 0
        example = None
        # Composite critical periods, all greater than 4r.
        for m in (4*r+2, 4*r+4, 4*r+6):
            for j in range(8):
                while True:
                    P = {0, *rng.sample(range(1, k), r)}
                    if not ap(P):
                        break
                D = {*range(k), *(p-m for p in P),
                     *rng.sample(range(-m+k, 0), r)}
                verify(D, m, k)
                count += 1
                if example is None and all(
                    sum(d < 0 and d+t in D and d+t >= 0 for d in D) <= r+1
                    for t in range(k, m+1)
                ):
                    example = (m, sorted(D), sorted(P))
        print(f'k={k}: {count} composite instances; example={example}', flush=True)

    # Exceptional quotient at (k,m)=(7,15).
    G5 = set(range(5))
    P5 = {0, 1}
    patterns = []
    for n in (2, 3):
        for X0 in combinations(range(5), n):
            X = set(X0)
            XP = {(x+p) % 5 for x in X for p in P5}
            if len(XP) != len(X)+1:
                continue
            for s in (2, 3):
                for Y0 in combinations(G5-X, s):
                    Y = set(Y0)
                    YP = {(y+p) % 5 for y in Y for p in P5}
                    if len(YP) != len(Y)+1 or XP | YP != G5:
                        continue
                    Bred = XP-YP
                    Bblue = YP-XP
                    active = ({(b-a) % 5 for a in X for b in Bblue}
                              | {(b-a) % 5 for a in Y for b in Bred})
                    assert active == G5-P5
                    patterns.append((X, Y))
    assert len(patterns) == 20
    print(f'exceptional quotient: {len(patterns)} patterns, '
          'all have exactly the three noncore shifts active', flush=True)


if __name__ == '__main__':
    main()

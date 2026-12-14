"""Finite checks of collision-tolerant central path lifting. Requires NetworkX."""
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


def quotient(D, k):
    m = D[-1]-D[0]-k+1
    L, b = D[k]-D[k-1], D[k]
    J = nx.Graph()
    J.add_nodes_from(range(L))
    for d in D:
        if (d-b) % L == 0:
            continue
        lo, hi = max(0, -d), min(m, m-1-d)
        J.add_edges_from((i % L, (i+d-b) % L)
                         for i in range(lo, min(hi+1, lo+L)))
    return m, L, J


def old_local(D, k, m, L):
    for side, size in [(0, m+1), (1, m)]:
        for i in range(size):
            ds = [d for d in D if (0 <= i+d < m if side == 0
                                   else 0 <= i-d <= m)]
            other = len({(d-D[k]) % L for d in ds if (d-D[k]) % L})
            central = int(D[k-1] in ds)+int(D[k] in ds)
            if other < k-2+int(central < 2):
                return False
    return True


def graph(D, m):
    G = nx.Graph()
    G.add_nodes_from((0, i) for i in range(m+1))
    G.add_nodes_from((1, j) for j in range(m))
    G.add_edges_from(((0, i), (1, i+d)) for i in range(m+1)
                     for d in D if 0 <= i+d < m)
    return G


def enumerate_palettes(qmax=20):
    for k in (3, 4, 5):
        eligible = rejected = gained = 0
        for Q in range(2*k-1, qmax+1):
            for mid in combinations(range(1, Q), 2*k-2):
                marks = (0, *mid, Q)
                if gcd(*marks) != 1:
                    continue
                L = marks[k]-marks[k-1]
                if L <= k or any(len({d % L for d in side}) < k
                                 for side in (marks[:k], marks[k:])):
                    continue
                for a in range(marks[k-1]+1, marks[k]+1):
                    D = tuple(d-a for d in marks)
                    eligible += 1
                    m = Q-k+1
                    if old_local(D, k, m, L):
                        continue
                    rejected += 1
                    _, _, J = quotient(D, k)
                    if nx.node_connectivity(J) >= k:
                        gained += 1
                        assert nx.node_connectivity(graph(D, m)) == k, D
        print(k, eligible, rejected, gained, flush=True)


def family(k, L):
    assert 4 <= k < L
    return tuple(sorted(set(range(-k, 0)) | {L-1, 2*L-2, 2*L, 2*L+1}
                        | set(range(L+2, L+k-2))))


def test_families():
    count = 0
    for k in range(4, 10):
        for L in (k+1, 2*k, 3*k+1):
            D = family(k, L)
            m, _, J = quotient(D, k)
            assert len(D) == 2*k and m == 2*L+2
            assert not old_local(D, k, m, L)
            assert nx.node_connectivity(J) >= k
            assert nx.node_connectivity(graph(D, m)) == k
            count += 1
    D = (-7, -6, -5, 0, 2, 3)
    m, L, J = quotient(D, 3)
    assert m < 2*L and nx.node_connectivity(J) == 2
    assert nx.node_connectivity(graph(D, m)) == 3
    print(f'{count} family examples; central-quotient limitation verified', flush=True)


def sign_injective(D, k, L):
    return all(len({d % L for d in side}) == k for side in (D[:k], D[k:]))


def near_minimal_gap(qmax=20):
    # Exhaust all minimal sign-injective palettes with L=k+1 in these ranges.
    # Check the original graph directly whenever the quotient has a cut <k.
    for k in (3, 4, 5, 6, 7):
        L = k+1
        total = bad_quotient = 0
        for n in range(k-1, qmax-L-k+2):
            for N0 in combinations(range(1, n), k-2):
                N = (0, *N0, n)
                if len({v % L for v in N}) != k:
                    continue
                for p in range(k-1, qmax-L-n+1):
                    for P0 in combinations(range(1, p), k-2):
                        P = (0, *P0, p)
                        if len({v % L for v in P}) != k:
                            continue
                        for a in range(1, L+1):
                            D = tuple(sorted([-a-v for v in N]+[L-a+v for v in P]))
                            m, _, J = quotient(D, k)
                            total += 1
                            if nx.node_connectivity(J) < k:
                                bad_quotient += 1
                                assert nx.node_connectivity(graph(D, m)) == k, D
        print(f'L=k+1, k={k}: {total} palettes; {bad_quotient} exact checks with deficient quotient', flush=True)


def higher_order_samples():
    rng = Random(510146)
    count = 0
    for k, d in [(3, 0), (5, 1), (8, 1), (12, 2), (18, 3)]:
        L = k+d
        for _ in range(4):
            a = rng.randrange(1, L+1)
            def gaps():
                return [0]+[r+L*rng.randrange(2) for r in rng.sample(range(1,L),k-1)]
            D = tuple(sorted([-a-v for v in gaps()]+[L-a+v for v in gaps()]))
            m, _, J = quotient(D, k)
            assert sign_injective(D,k,L)
            assert nx.node_connectivity(graph(D,m)) == k
            count += 1
    print(f'{count} near-minimal-gap sampled connectivity checks passed', flush=True)


if __name__ == '__main__':
    enumerate_palettes()
    test_families()
    near_minimal_gap()
    higher_order_samples()

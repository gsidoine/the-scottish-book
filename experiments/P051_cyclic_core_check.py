"""Exact finite checks for cyclic cores and two-offset path contractions.

Requires NetworkX. No finite check is a premise of a theorem.
"""
from functools import reduce
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


def graph(D, m):
    G = nx.Graph()
    G.add_nodes_from(range(2*m+1))
    G.add_edges_from((i, m+1+i+d) for i in range(m+1)
                     for d in D if 0 <= i+d < m)
    return G


def check(D, m, k, exact):
    D = sorted(D)
    h = reduce(gcd, (d-D[0] for d in D))
    G = graph(D, m)
    predicted = {frozenset(v for v in G
                 if (v if v <= m else v-m-1-D[0]) % h == r)
                 for r in range(h)}
    assert {frozenset(C) for C in nx.connected_components(G)} == predicted
    for C in predicted:
        conn = nx.node_connectivity(G.subgraph(C))
        assert conn >= k and (not exact or conn == k), (D,m,k,conn)
    return h


def quotient(G, m, d, e):
    L = e-d
    label = lambda v: (v if v <= m else v-m-1-d) % L
    J = nx.Graph()
    J.add_nodes_from(range(L))
    J.add_edges_from((label(u), label(v)) for u,v in G.edges
                     if label(u) != label(v))
    return J, label


def local_condition(G, m, k, d, e, label):
    for v in G:
        i = v if v <= m else v-m-1
        central = sum((0 <= i+t < m if v <= m else 0 <= i-t <= m)
                      for t in (d,e))
        outside = len({label(w) for w in G[v] if label(w) != label(v)})
        if outside < k-2+(central <= 1):
            return False
    return True


def covered(D, m, k):
    G = graph(D,m)
    pairs = [(d,e) for d in D if d<0 for e in D if e>=0 and e-d<=m]
    L = max(e-d for d,e in pairs)
    # The local-collision lemma applies to all maximum-span choices.
    for d,e in pairs:
        if e-d==L:
            _, label = quotient(G,m,d,e)
            assert all(len({label(w) for w in G[v]})>=k for v in G)
    for d,e in pairs:
        J,label = quotient(G,m,d,e)
        if not local_condition(G,m,k,d,e,label):
            continue
        if all(len(C)>k and nx.node_connectivity(J.subgraph(C))>=k
               for C in nx.connected_components(J)):
            return True
    return False


def main():
    n = nonprimitive = 0
    for T in range(2, 11):
        for k in range(2, T+1):
            for P in combinations(range(T), k):
                D = set(P) | {p-T for p in P}
                for m in (T, T+1):
                    nonprimitive += check(D,m,k,True)>1
                    n += 1
    print(f'translated: {n} cases, {nonprimitive} nonprimitive', flush=True)

    rng = Random(20261209)
    n = merged = 0
    for k in range(2, 7):
        for _ in range(40):
            h = rng.randrange(2, 6)
            q = rng.randrange(k, k+4)
            T = h*q
            r = rng.randrange(h)
            P = [r+h*t for t in rng.sample(range(q), k)]
            D0 = set(P) | {p-T for p in P}
            D = D0 | {rng.randrange(-T-2,T+2) for _ in range(3)}
            m = max(D)-min(D)-k+1
            h0 = reduce(gcd,(d-min(D0) for d in D0))
            h1 = check(D,m,k,False)
            merged += h1 < h0
            n += 1
    print(f'core completion: {n} cases, {merged} with merged residue classes', flush=True)

    for k in (3,4,5):
        n = t = 0
        for Q in range(2*k-1,14):
            for a in range(k,Q-k+2):
                b = Q-a
                for N in combinations(range(-a+1,0),k-1):
                    for P in combinations(range(b),k-1):
                        D = (-a,)+N+P+(b,)
                        m = Q-k+1
                        if len({D[i+k]-D[i] for i in range(k)}) == 1:
                            t += 1
                            continue
                        assert covered(D,m,k), (D,m,k)
                        n += 1
        print(f'k={k}, span<=13: {n} contraction cases, {t} translated palettes', flush=True)

    D=(-4,-3,-2,0,2,4)
    G=graph(D,6)
    for d,e in ((-4,2),(-2,4)):
        J,_=quotient(G,6,d,e)
        assert nx.node_connectivity(J)==2
    assert covered(D,6,3)
    assert nx.node_connectivity(G)==3
    print('maximum-span quotient obstruction verified', flush=True)

if __name__ == '__main__':
    main()

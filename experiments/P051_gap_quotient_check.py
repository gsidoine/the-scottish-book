"""Deterministic finite checks for the full-gap quotient criterion.

Requires NetworkX. Tests selected palettes satisfying the sufficient
conditions; neither these tests nor their sampling certify the conjecture.
"""
from functools import reduce
from math import gcd
import random
import networkx as nx


def check(c, p, N, P):
    L, k = c+p, len(N)+1
    signed = [0]+[-t % L for t in N]+[t % L for t in P]
    if len(set(signed)) != 2*k-1:
        return None
    m = L+max(N)+max(P)-k+1
    U = {t for t in N | P if
         (t in N and t in P) or
         (t in N and m-c-t+1 >= L) or
         (t in P and m-p-t >= L)}
    d = len({s % L for t in U for s in (t, -t)})
    if 2*(d+1) < 3*k or reduce(gcd,U,L) != reduce(gcd,N|P,L):
        return None
    D = [-c]+[-c-t for t in N]+[p]+[p+t for t in P]
    G = nx.Graph()
    G.add_nodes_from(range(2*m+1))
    J = nx.Graph()
    J.add_nodes_from(range(L))

    def lab(v):
        return v % L if v <= m else (v-m-1+c) % L

    for i in range(m+1):
        for offset in D:
            j = i+offset
            if 0 <= j < m:
                v = m+1+j
                G.add_edge(i,v)
                if lab(i) != lab(v):
                    J.add_edge(lab(i),lab(v))
    for i in range(L):
        fiber = G.subgraph(v for v in G if lab(v)==i)
        assert nx.is_connected(fiber) and max(dict(fiber.degree()).values()) <= 2
        assert fiber.number_of_edges() == len(fiber)-1
        for v in fiber:
            count = len({lab(w) for w in G[v] if lab(w)!=i})
            assert count >= (k-1 if fiber.degree(v)<=1 else k-2)
    for i in range(L):
        assert all(J.has_edge(i,(i+t)%L) for t in U)
    assert all(nx.node_connectivity(G.subgraph(C)) == k
               for C in nx.connected_components(G)), (c,p,N,P)
    short = any(m+1-c-t<L and m-p-t<L for t in N & P)
    return short, nx.number_connected_components(G)>1


def main():
    rng = random.Random(51034)
    for symmetric in (True,False):
        total = short = nonprimitive = 0
        for k in ((3,4,5) if symmetric else (3,)):
            passed = 0
            for _ in range(100000):
                L = rng.randint(2*k-1,32)
                c = rng.randint(1,L)
                p = L-c
                N = set(rng.sample(range(1,22),k-1))
                P = N if symmetric else set(rng.sample(range(1,22),k-1))
                if not symmetric and N==P:
                    continue
                ans = check(c,p,N,P)
                if ans is None:
                    continue
                passed += 1
                total += 1
                short += ans[0]
                nonprimitive += ans[1]
                if passed == 100:
                    break
            assert passed == 100, "sampling budget exhausted"
            print(f'symmetric={symmetric}, k={k}: {passed} passed',flush=True)
        print(f'total={total}; paired short matchings={short}; nonprimitive={nonprimitive}',flush=True)


if __name__ == '__main__':
    main()

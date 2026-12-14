"""Supplementary connectivity checks for even step-two paired cores.
Requires NetworkX. The finite samples are not used in the proof.
"""
from random import Random
import networkx as nx


def graph(D, m):
    G = nx.Graph()
    G.add_nodes_from((0, i) for i in range(m+1))
    G.add_nodes_from((1, j) for j in range(m))
    G.add_edges_from(((0, i), (1, i+d)) for i in range(m+1)
                     for d in D if 0 <= i+d < m)
    return G


def samples(r, mode, rng, number):
    k = 2*r+1
    seen = set()
    while len(seen) < number:
        m = rng.randrange(2*r+1, 6*r+4)*2
        p = rng.randrange(m-2*r)
        neg = set(range(p-m, p-m+2*r+1, 2))
        pos = set(range(p, p+2*r+1, 2))
        n = sorted(set(range(p-m, 0))-neg)
        z = sorted(set(range(p+2*r+1))-pos)
        same = lambda d: d % 2 == p % 2
        if mode in ('none', 'positive'):
            n = [d for d in n if same(d)]
        if mode in ('none', 'negative'):
            z = [d for d in z if same(d)]
        if len(n) < r or len(z) < r:
            continue
        D = frozenset(neg | pos | set(rng.sample(n, r)) | set(rng.sample(z, r)))
        cross_n = any(d < 0 and not same(d) for d in D)
        cross_p = any(d >= 0 and not same(d) for d in D)
        if (cross_n, cross_p) != {'none': (False, False), 'positive': (False, True),
                                'negative': (True, False), 'both': (True, True)}[mode]:
            continue
        assert len(D) == 2*k and sum(d < 0 for d in D) == k
        assert m == max(D)-min(D)-k+1
        if (m, D) not in seen:
            seen.add((m, D))
            yield m, p, D


def verify(m, p, D, r, mode):
    k = 2*r+1
    G = graph(D, m)
    components = list(nx.connected_components(G))
    assert len(components) == (2 if mode == 'none' else 1)
    for C in components:
        assert nx.node_connectivity(G.subgraph(C)) == k, (m,p,D,k)
    if mode != 'none':
        cross = [d for d in D if d % 2 != p % 2]
        length = lambda d: m+1+d if d<0 else m-d
        if max(map(length, cross)) >= k+1:
            E = [max(cross, key=length)]
        else:
            E = [next(d for d in cross if d<0), next(d for d in cross if d>=0)]
        pairs = [(i,i+d) for d in E for i in range(m+1) if 0<=i+d<m]
        assert len(pairs) >= k
        assert len(set(i for i,j in pairs)) == len(pairs)
        assert len(set(j for i,j in pairs)) == len(pairs)
        for e in (0,1):
            assert len({i % m for i,j in pairs if i%2 == e}) >= r+1
            assert len({j for i,j in pairs if j%2 == e}) >= r+1


def odd_period_counterexample():
    # Counterexample to the stronger conjecture that all compatible
    # noncore offsets necessarily have the same sign at odd periods.
    m,r,p,l,u,a,b = 277,17,228,8,142,1,11
    X = set(range(l-a)) | set(range(u+b+1,m))
    Y = set(range(l,u+1))
    XP = {(x+t)%m for x in X for t in range(r+1)}
    YP = {(y+t)%m for y in Y for t in range(r+1)}
    AR = {2*x%m for x in X} | {m}
    AB = {2*x%m for x in Y}
    BR = {(2*x+p)%m for x in XP-YP}
    BB = {(2*x+p)%m for x in YP-XP}
    assert 2*m+1-len(AR)-len(AB)-len(BR)-len(BB) == 2*r
    compatible = {d for d in range(p-m,p+2*r+1)
                  if not (any(i+d in BB for i in AR) or any(i+d in BR for i in AB))}
    core = set(range(p-m,p-m+2*r+1,2)) | set(range(p,p+2*r+1,2))
    assert compatible-core == {-13,261}
    assert sum(d<0 for d in compatible) == sum(d>=0 for d in compatible) == 19
    print('Odd-period obstruction: k=35, m=277, 19 compatible offsets of each sign', flush=True)


def main():
    rng = Random(51002)
    for r in (2,3,4,5):
        for mode in ('none','positive','negative','both'):
            for m,p,D in samples(r,mode,rng,4):
                verify(m,p,D,r,mode)
            print(f'k={2*r+1}, cross={mode}: 4 passed', flush=True)
    odd_period_counterexample()


if __name__ == '__main__':
    main()

"""Finite certificate search at the sharp threshold. Requires NetworkX."""
from itertools import combinations
from math import gcd
import networkx as nx


def quotients(D, k):
    m = D[-1] - D[0] - k + 1
    adj = [set() for _ in range(2*m+1)]
    edges = []
    for i in range(m+1):
        for t in D:
            j = i+t
            if 0 <= j < m:
                v = m+1+j
                adj[i].add(v); adj[v].add(i); edges.append((i,v))
    for d in D[:k]:
        for e in D[k:]:
            L = e-d
            if not k < L <= m:
                continue
            lab = [i % L for i in range(m+1)] + [(j-d) % L for j in range(m)]
            def local(v):
                central = sum((0 <= v+t < m if v <= m else
                               0 <= v-m-1-t <= m) for t in (d,e))
                return len({lab[w] for w in adj[v] if lab[w] != lab[v]}) >= k-2+(central <= 1)
            if not all(local(v) for v in range(len(adj))):
                continue
            J = [set() for _ in range(L)]
            for u,v in edges:
                x,y = lab[u],lab[v]
                if x != y:
                    J[x].add(y); J[y].add(x)
            full = {t for t in J[0] if all((x+t)%L in J[x] for x in range(L))}
            yield d,e,L,J,full


def complete_cert(L, full, k):
    S = full | {0}
    if L <= k or len(S)-1 < k or gcd(L,*S) != 1:
        return False
    for h in range(1,L):
        if L%h == 0:
            size = h*len({x%(L//h) for x in S})
            if size < L and size-h < k:
                return False
    return True


def exact_gap(L, J, full, k):
    r = (k-1)//2
    assert k == 2*r+1
    for t in sorted(full):
        if gcd(t,L) != 1 or not all((a*t)%L in full for a in range(1,r+1)):
            continue
        for x in range(L):
            for s in range(r+1,L-r):
                A = {((x+i)*t)%L for i in range(r+1,s+1)}
                B = {((x+i)*t)%L for i in range(s+r+1,L+1)}
                if not any(J[u]&B for u in A):
                    return False
        return True
    return False


def residual_cert(L, J, full, k):
    if 2*min(map(len,J)) >= L+k-2:
        return 'density'
    G = nx.Graph(); G.add_nodes_from(range(L))
    G.add_edges_from((u,v) for u in range(L) for v in J[u])
    for C in nx.find_cliques(G):
        if len(C) < k:
            continue
        A = set(C)
        while True:
            U = {v for v in range(L) if v not in A and len(J[v]&A) >= k}
            if not U:
                break
            A |= U
        if len(A) == L:
            return 'clique'
    g = gcd(L,*full)
    if g <= 1:
        return None
    blocks = [set(range(i,L,g)) for i in range(g)]
    # Test the complete-shift Cayley subgraph within each residue block.
    n = L//g
    F = {t//g for t in full}
    if n < k or not (len(F) == n-1 or complete_cert(n,F,k)):
        return None
    for mask in range(1,1<<g,2):
        if mask == (1<<g)-1:
            continue
        A = set().union(*(blocks[i] for i in range(g) if mask>>i&1))
        B = set(range(L))-A
        M = nx.Graph(); M.add_nodes_from(A|B)
        M.add_edges_from((u,v) for u in A for v in J[u]&B)
        if len(nx.bipartite.maximum_matching(M,top_nodes=A)) < 2*k:
            return None
    return 'block'


def enumerate_palettes(k,Qmax):
    counts = dict.fromkeys(['translated','complete','gap','density','clique','block','uncovered'],0)
    for Q in range(2*k-1,Qmax+1):
        for I in combinations(range(1,Q),2*k-2):
            F = (0,)+I+(Q,)
            if gcd(*F) > 1:
                continue
            for a in range(F[k-1]+1,F[k]+1):
                D = tuple(x-a for x in F)
                if len({D[i+k]-D[i] for i in range(k)}) == 1:
                    counts['translated'] += 1
                    continue
                qs = list(quotients(D,k))
                if any(complete_cert(L,S,k) for _,_,L,J,S in qs):
                    counts['complete'] += 1
                elif any(exact_gap(L,J,S,k) for _,_,L,J,S in qs):
                    counts['gap'] += 1
                else:
                    result = next((c for _,_,L,J,S in qs if (c:=residual_cert(L,J,S,k))),None)
                    counts[result or 'uncovered'] += 1
                    print(D,result,flush=True)
    print(k,Qmax,counts,sum(counts.values()),flush=True)
    return counts


def check_chords():
    n = 0
    for L in range(4,12):
        for r in range(1,(L-2)//2+1):
            base = nx.Graph(); base.add_nodes_from(range(L))
            base.add_edges_from((i,(i+s)%L) for i in range(L) for s in range(1,r+1))
            chords = sorted({tuple(sorted((i,(i+r+1)%L))) for i in range(L)})
            for mask in range(1<<len(chords)):
                G = base.copy()
                G.add_edges_from(e for j,e in enumerate(chords) if mask>>j&1)
                M = [i for i in range(L) if (i+r+1)%L not in G[i]]
                cert = all(min(y-x,L-y+x)<=r for x,y in combinations(M,2))
                assert cert == (nx.node_connectivity(G)>=2*r+1), (L,r,mask)
                n += 1
    print('chord selections',n,flush=True)


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['chords']:
        check_chords()
    else:
        enumerate_palettes(*map(int,sys.argv[1:]))

"""Exact finite checks for aligned separators and residue-block interactions.

Python 3.10+, standard library only.
Run:
    python P051_aligned_residue_check.py
    python P051_aligned_residue_check.py obstruction

Finite checks are not proof premises.
"""
from itertools import combinations
from math import gcd
from random import Random


def graph(D, k):
    m = max(D) - min(D) - k + 1
    adj = [0] * (2*m+1)
    for i in range(m+1):
        for d in D:
            j = i+d
            if 0 <= j < m:
                w = m+1+j
                adj[i] |= 1 << w
                adj[w] |= 1 << i
    return m, adj


def connected(adj, holes):
    live = ((1 << len(adj))-1) ^ sum(1 << v for v in holes)
    seen = front = live & -live
    while front:
        nxt = 0
        while front:
            bit = front & -front
            front -= bit
            nxt |= adj[bit.bit_length()-1]
        front = nxt & live & ~seen
        seen |= front
    return seen == live


def steps(D):
    return [s for s in {y-x for x,y in combinations(D,2)}
            if sum(d-s not in D for d in D) <= 2]


def check(D, k, s, rng=None):
    m, adj = graph(D,k)
    n = 0
    assert gcd(*(d-min(D) for d in D)) == 1
    assert sum(d < 0 for d in D) == k
    assert s in steps(D)
    for part in (range(m+1),range(m+1,2*m+1)):
        for r in range(s):
            V = [v for v in part if (v-part.start)%s == r]
            q = min(k-1,len(V))
            for h in range(1,q+1):
                if rng is None:
                    sets = combinations(V,h)
                else:
                    sets = [tuple(rng.sample(V,h)) for _ in range(2)]
                for X in sets:
                    assert connected(adj,X),(D,k,s,X)
                    n += 1
    return n


def exhaustive(k,Qmax):
    palettes = pairs = cuts = 0
    for Q in range(2*k-1,Qmax+1):
        for I in combinations(range(1,Q),2*k-2):
            F = (0,*I,Q)
            if gcd(*F)>1:
                continue
            S = steps(F)
            if not S:
                continue
            for a in range(F[k-1]+1,F[k]+1):
                D = tuple(f-a for f in F)
                palettes += 1
                for s in S:
                    pairs += 1
                    cuts += check(D,k,s)
    print('exhaustive',k,Qmax,palettes,pairs,cuts,flush=True)
    return palettes,pairs,cuts


def random_checks(n=300):
    rng = Random(20261213)
    counts = {}
    for k in range(3,10):
        N = cuts = 0
        while N<n:
            s = rng.randint(1,20)
            r = rng.randrange(1,2*k)
            a = rng.randrange(0,4*s)
            b = rng.randrange(0,4*s)
            F = sorted({a+i*s for i in range(r)} |
                       {b+i*s for i in range(2*k-r)})
            if len(F)!=2*k or gcd(*(d-F[0] for d in F))>1:
                continue
            shift = rng.randrange(F[k-1]+1,F[k]+1)
            D = tuple(d-shift for d in F)
            cuts += check(D,k,s,rng)
            N += 1
        counts[k] = (N,cuts)
        print('random',k,N,cuts,flush=True)
    return counts


def check_pairs(Qmax=16):
    n = pairs = cuts = 0
    for Q in range(5,Qmax+1):
        for I in combinations(range(1,Q),4):
            F = (0,*I,Q)
            if gcd(*F)>1:
                continue
            for a in range(F[2]+1,F[3]+1):
                D = tuple(f-a for f in F)
                m,G = graph(D,3)
                for s in range(2,m+1):
                    P = [p for p in D if 0<=p<s and p-s in D]
                    if len(P)<2 or gcd(s,*(p-P[0] for p in P))!=1:
                        continue
                    pairs += 1
                    for part in (range(m+1),range(m+1,2*m+1)):
                        for r in range(s):
                            X = [v for v in part if (v-part.start)%s==r]
                            assert connected(G,X),(D,s,X)
                            cuts += 1
                n += 1
    print('straddling pairs',Qmax,n,pairs,cuts,flush=True)


def obstruction():
    from P051_twin_separator_check import cert
    for t in (3,4,5,8,12,20,30,50):
        D = (-t-1,-t,-1,0,t-1,2*t)
        m,adj = graph(D,3)
        assert m==3*t-1
        x,y = m+t,m+2*t
        X = (x,y)
        assert connected(adj,X)
        assert adj[x]!=adj[y]
        assert all(t%s or s not in steps(D) for s in range(1,t+1))
        eo = [[] for _ in adj]
        for i in range(m+1):
            for d in D:
                j = i+d
                if 0<=j<m:
                    v = m+1+j
                    eo[i].append((v,d))
                    eo[v].append((i,d))
        cores = [set(D)-{D[u],D[v]} for u,v in
                 [(0,3),(0,4),(0,5),(1,5),(2,5)]]
        assert all(gcd(*(d-min(F) for d in F))==1 for F in cores)
        assert not cert(D,m,x,y,adj,eo,cores,2*t-3)
        assert cert(D,m,x,y,adj,eo,cores,2*t-2)
        print('obstruction',t,'verified',flush=True)


if __name__=='__main__':
    import sys
    if sys.argv[1:]==['obstruction']:
        obstruction()
    else:
        for k,Q in ((3,22),(4,18),(5,16)):
            exhaustive(k,Q)
        random_checks()
        check_pairs()

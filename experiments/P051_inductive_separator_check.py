"""Exact periodic-colouring and candidate-separator checks.

Python 3.9+; standard library only. No finite check is a proof premise.
Usage:
    python P051_inductive_separator_check.py 3 25
    python P051_inductive_separator_check.py 4 19
    python P051_inductive_separator_check.py 5 18
    python P051_inductive_separator_check.py random
    python P051_inductive_separator_check.py candidates
"""
from itertools import combinations
from math import gcd
from random import Random


def matching(edges):
    # Union of two distinct offset matchings: disjoint paths (or even cycles).
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    seen = set()
    total = 0
    for v in adj:
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        n = 0
        while stack:
            u = stack.pop()
            n += 1
            for w in adj[u]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        total += n // 2
    return total


def check(F, a, k, u, v):
    # F is the full normalized palette, u,v are the two omitted indices.
    Q = F[-1]
    m = Q-k+1
    core = [f for i, f in enumerate(F) if i not in (u, v)]
    g = gcd(*(d-core[0] for d in core))
    assert gcd(*F) == 1
    if g <= 1:
        return 0
    edges = []
    for z in (u, v):
        d = F[z]-a
        edges.extend((i, m+1+i+d, i % g, (i+F[z]-core[0]) % g)
                     for i in range(max(0, -d), min(m, m-1-d)+1))
    count = 0
    for mask in range(2, 1 << g, 2):
        E = [(i,j) for i,j,x,y in edges if ((mask >> x) ^ (mask >> y)) & 1]
        assert matching(E) >= k, (F,a,k,u,v,g,mask,E)
        count += 1
    return count


def exhaustive(k, maxQ):
    count = 0
    pairs = [(0,j) for j in range(k,2*k)] + [(i,2*k-1) for i in range(1,k)]
    for Q in range(2*k-1,maxQ+1):
        for I in combinations(range(1,Q),2*k-2):
            F = (0,*I,Q)
            if gcd(*F)>1:
                continue
            for u,v in pairs:
                core = [f for i,f in enumerate(F) if i not in (u,v)]
                if gcd(*(d-core[0] for d in core))==1:
                    continue
                for a in range(F[k-1]+1,F[k]+1):
                    count += check(F,a,k,u,v)
    print(f'k={k}, Q<={maxQ}: {count} periodic colourings', flush=True)
    return count


def random_checks():
    rng = Random(51209)
    counts = {}
    for k in range(3,9):
        n = count = 0
        while n < 100:
            g = rng.randrange(2,10)
            c = rng.randrange(g)
            N = sorted(rng.sample([i for i in range(-5*k*g,0) if i%g==c],k-1))
            P = sorted(rng.sample([i for i in range(0,5*k*g) if i%g==c],k-1))
            if rng.randrange(2):
                u = N[0]-rng.randrange(1,2*g+1)
                v = rng.randrange(0,P[-1]+2*g+1)
            else:
                u = rng.randrange(N[0]-2*g,0)
                v = P[-1]+rng.randrange(1,2*g+1)
            if u in N or v in P:
                continue
            D = sorted([*N,*P,u,v])
            F = tuple(d-D[0] for d in D)
            if gcd(*F)>1:
                continue
            core_g = gcd(*(d-N[0] for d in N+P))
            if core_g>12:
                continue
            count += check(F,-D[0],k,D.index(u),D.index(v))
            n += 1
        counts[k] = count
        print(f'k={k}: {n} random palette-core pairs, {count} colourings',flush=True)
    return counts


def candidates(Qmax=16):
    n=total=remain=zero=mod_nontriv=0
    for Q in range(5,Qmax+1):
        m=Q-2
        for I in combinations(range(1,Q),4):
            F=(0,*I,Q)
            if gcd(*F)!=1:
                continue
            cores=[]
            for u,v in [(0,3),(0,4),(0,5),(1,5),(2,5)]:
                core=[f for i,f in enumerate(F) if i not in (u,v)]
                g=gcd(*(x-core[0] for x in core))
                cores.append((g,core[0]))
            for a in range(F[2]+1,F[3]+1):
                n+=1
                D=[f-a for f in F]
                adj=[set() for _ in range(2*m+1)]
                for i in range(m+1):
                    for d in D:
                        if 0<=i+d<m:
                            j=m+1+i+d
                            adj[i].add(j)
                            adj[j].add(i)
                V=[v for v in range(2*m+1)
                   if v not in (0,m,m+1,2*m) and len(adj[v])>=4]
                def lab(v,g,c):
                    return (v if v<=m else v-m-1-(c-a))%g
                keys={v:tuple(lab(v,g,c) for g,c in cores) for v in V}
                ct=sum(1 for v,w in combinations(V,2)
                       if keys[v]==keys[w] and
                       (w not in adj[v] or min(len(adj[v]),len(adj[w]))>=5))
                total+=(2*m+1)*2*m//2
                remain+=ct
                zero+=ct==0
                mod_nontriv+=any(g>1 for g,c in cores)
    print('palettes',n,'all pairs',total,'remaining',remain,
          'certified palettes',zero,'nontrivial modulus',mod_nontriv,
          'remaining fraction',remain/total)


if __name__=='__main__':
    import sys
    if sys.argv[1:]==['random']:
        random_checks()
    elif sys.argv[1:]==['candidates']:
        candidates()
    else:
        exhaustive(*map(int,sys.argv[1:]))

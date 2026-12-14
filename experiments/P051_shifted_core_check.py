"""Finite checks of shifted, asymmetric four-offset propagation.
Requires NetworkX. Counts are sufficient-criterion coverage, not conjecture tests.
"""
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


def modulus(D):
    return gcd(*(d-min(D) for d in D))


def matches(D,F,k,z,ell):
    """Check the theorem's hypotheses for a shifted order-two core."""
    m=max(D)-min(D)-k+1
    g,h=modulus(F),modulus(D)
    N=(k+1)//2
    M=m-abs(z)
    assert sum(d<0 for d in D)==sum(d>=0 for d in D)==k
    if sum(d<z for d in F)!=2 or ell<max(F)-min(F)-1:
        return False
    if M<max(ell,N*(ell-1)+k-1,(N*(2*ell-1)+k)//2):
        return False
    neg=[d for d in D if z-ell-1<=d<=min(-1,z-1) and (d-min(F))%g==0]
    pos=[d for d in D if max(0,z)<=d<=z+ell and (d-min(F))%g==0]
    long=[d-min(F) for d in D if (m+1+d if d<0 else m-d)>=k*g-1]
    return bool(neg and pos and len(neg)+len(pos)>=k+1 and gcd(g,*long)==h)


def certificates(D,k):
    """Compare primitive four-offset cores in three nested criteria.

    0: aligned, symmetric; 1: aligned, asymmetric; 2: shifted, asymmetric.
    Only primitive cores are compared, so the comparison is not a count of
    all palettes covered by the full theorems.
    """
    m=max(D)-min(D)-k+1
    N=(k+1)//2
    best={}
    for F in combinations(D,4):
        if modulus(F)!=1:
            continue
        for z in range(F[1]+1,F[2]+1):
            L=F[-1]-F[0]-1
            if z not in best or L<best[z][0]:
                best[z]=(L,F)
    out=[None,None,None]
    for z,(L,F) in best.items():
        M=m-abs(z)
        ell=min(M,(M-k+1)//N+1,(2*M+N-k+1)//(2*N))
        if ell<L:
            continue
        a=sum(z-ell-1<=d<=min(-1,z-1) for d in D)
        b=sum(max(0,z)<=d<=z+ell for d in D)
        if a and b and a+b>=k+1:
            C=(F,z,ell)
            if out[2] is None: out[2]=C
            if z==0:
                out[1]=C
                if min(a,b)>=k//2+1: out[0]=C
    return out


def verify(D,k,C):
    F,z,ell=C
    assert matches(D,F,k,z,ell),(D,k,C)
    m=max(D)-min(D)-k+1
    G=nx.Graph()
    G.add_nodes_from((0,i) for i in range(m+1))
    G.add_nodes_from((1,j) for j in range(m))
    G.add_edges_from(((0,i),(1,i+d)) for i in range(m+1)
                     for d in D if 0<=i+d<m)
    components=list(nx.connected_components(G))
    assert len(components)==modulus(D)
    assert all(nx.node_connectivity(G.subgraph(C))>=k for C in components)


def main():
    rng=Random(51044)
    checked=0
    for k in range(3,9):
        counts=[0,0,0]
        primitive=0
        examples=[None,None]
        for _ in range(500):
            a=rng.randrange(k,80)
            b=rng.randrange(k-1,80)
            D=tuple(sorted([-a,*rng.sample(range(-a+1,0),k-1),
                            *rng.sample(range(b),k-1),b]))
            if modulus(D)!=1:
                continue
            primitive+=1
            C=certificates(D,k)
            assert (not C[0] or C[1]) and (not C[1] or C[2])
            for i,c in enumerate(C):
                counts[i]+=bool(c)
            for i in range(2):
                if not C[i] and C[i+1] and examples[i] is None:
                    examples[i]=(D,C[i+1])
        for ex in examples:
            if ex:
                D,C=ex
                verify(D,k,C)
                checked+=1
        print(f'k={k}: {primitive} primitive samples; certified {counts}',flush=True)
    D=(-44,-18,-1,2,38,62)
    F=(-44,-18,-1,2)
    differences=[b-a for a,b in combinations(D,2)]
    assert len(differences)==len(set(differences))
    assert not certificates(D,3)[1]
    verify(D,3,(F,-9,47))
    checked+=1
    # Nonprimitive cores, with and without a long shift reducing the modulus.
    F=tuple(2*d for d in F)
    for D in [(-88,-36,-2,4,76,124),(-88,-36,-2,4,76,125)]:
        verify(D,3,(F,-18,94))
        checked+=1
        verify(tuple(sorted(-1-d for d in D)),3,(tuple(sorted(-1-d for d in F)),18,94))
        checked+=1
    print(f'{checked} exact component-connectivity checks passed',flush=True)


if __name__=='__main__':
    main()

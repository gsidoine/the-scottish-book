"""Supplementary exact connectivity checks for the short-core criterion.
Requires NetworkX. The checks are not premises of the proof.
"""
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


def modulus(D):
    d = min(D)
    return gcd(*(x-d for x in D))


def graph(D,m):
    G=nx.Graph()
    G.add_nodes_from((0,i) for i in range(m+1))
    G.add_nodes_from((1,j) for j in range(m))
    G.add_edges_from(((0,i),(1,i+d)) for i in range(m+1)
                     for d in D if 0<=i+d<m)
    return G


def criterion(D,F,k):
    """Use order-two cores, whose connectivity is known at the sharp length."""
    g=modulus(F)
    h=modulus(D)
    c=min(F)
    t=k//2+1
    A=sorted(-d for d in D if d<0 and (d-c)%g==0)
    B=sorted(d for d in D if d>=0 and (d-c)%g==0)
    if len(A)<t or len(B)<t:
        return None
    ell=max(max(F)-min(F)-1,A[t-1]-1,B[t-1])
    m=max(D)-min(D)-k+1
    n=(k+1)//2 # ceil(k/2), since s=2
    # Both the overlap and integer-window gap bounds are required.
    if m<max(n*(ell-1)+k-1,(n*(2*ell-1)+k)//2):
        return None
    long=[d-c for d in D if (m+1+d if d<0 else m-d)>=k*g-1]
    if gcd(g,*long)!=h:
        return None
    return m,ell,g,h


def verify(D,F,k):
    assert len(D)==2*k and sum(d<0 for d in D)==k
    cert=criterion(D,F,k)
    assert cert is not None,(D,F,k)
    m,ell,g,h=cert
    G=graph(D,m)
    comps=list(nx.connected_components(G))
    assert len(comps)==h
    for C in comps:
        assert nx.node_connectivity(G.subgraph(C))==k,(k,D,F,m)
    return cert


def sample(k,g,bridge,rng):
    t=k//2+1
    while True:
        # The four nearest marks give a known order-two core.
        central={-g*d for d in rng.sample(range(1,t+2),t)}|{g*d for d in rng.sample(range(t+1),t)}
        F=set(sorted(d for d in central if d<0)[-2:]+sorted(d for d in central if d>=0)[:2])
        if modulus(F)!=g:
            continue
        # Start with a short central cluster; add arbitrary two-sided outliers.
        ell=max(max(F)-min(F)-1,max(-d for d in central if d<0)-1,max(central))
        n=(k+1)//2
        target=max(n*(ell-1)+k-1,(n*(2*ell-1)+k)//2,2*k*g+2)
        R=(target+k+1)//2
        pooln=list(range(-R-2*g*k,min(central)))
        poolp=list(range(max(central)+1,R+2*g*k+1))
        if not bridge:
            pooln=[d for d in pooln if d%g==0]
            poolp=[d for d in poolp if d%g==0]
        if len(pooln)<k-t or len(poolp)<k-t:
            continue
        D=central|set(rng.sample(pooln,k-t))|set(rng.sample(poolp,k-t))
        if (bridge and modulus(D)!=1) or (not bridge and modulus(D)!=g):
            continue
        if criterion(D,F,k):
            return D,F


def main():
    rng=Random(510314)
    count=0
    for k in (3,4,5,6,7):
        for g,bridge in ((1,False),(2,False),(2,True)):
            D,F=sample(k,g,bridge,rng)
            m,ell,_,h=verify(D,F,k)
            count+=1
            print(f'k={k}, core modulus={g}, component modulus={h}, m={m}, ell={ell}: passed',flush=True)
    # Distinct positive differences, hence no paired core of size two at ANY period.
    D={-40,-3,-1,2,8,43}
    F={-3,-1,2,8}
    diffs=[b-a for a,b in combinations(sorted(D),2)]
    assert len(diffs)==len(set(diffs))
    verify(D,F,3)
    print(f'{count+1} exact connectivity checks passed',flush=True)


if __name__=='__main__':
    main()

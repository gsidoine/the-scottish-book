"""Finite checks for the separated-final-mark proposition.

Requires NetworkX. All arithmetic and local conditions are checked exactly.
Finite tests are not proof premises.
"""
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx


def graph(F,a,k):
    m=F[-1]-k+1
    G=nx.Graph()
    G.add_nodes_from(range(2*m+1))
    G.add_edges_from((i,m+1+i+f-a) for i in range(m+1)
                     for f in F if 0<=i+f-a<m)
    return G,m


def hypotheses(F,a,k):
    L,Q=F[-2:]
    R=Q%L
    g=gcd(L,*F[1:k])
    return (F[k-1]<a<=F[k] and L>2*F[k-1]
            and (g==1 or a-k+1>=k*g-1)
            and Q-k+2-a+F[1]>=L and L<=Q-k+1
            and R!=0 and R not in F[k:-2])


def sidon(F):
    diffs=[b-a for a,b in combinations(F,2)]
    return len(set(diffs))==len(diffs)


def quotient(G,m,a,d,e,k):
    L=e-d
    lab=lambda v:v%L if v<=m else (v-m-1+a-d)%L
    for v in G:
        i=v if v<=m else v-m-1
        central=sum(0<=i+t-a<m if v<=m else 0<=i-t+a<=m for t in (d,e))
        outside=len({lab(w) for w in G[v] if lab(w)!=lab(v)})
        if outside<k-2+(central<=1):
            return None
    J=nx.Graph()
    J.add_nodes_from(range(L))
    J.add_edges_from((lab(u),lab(v)) for u,v in G.edges if lab(u)!=lab(v))
    return J


def check(F,a,k,exact=False):
    assert hypotheses(F,a,k)
    G,m=graph(F,a,k)
    L=F[-2]
    J=quotient(G,m,a,0,L,k)
    assert J is not None
    assert min(dict(G.degree()).values())>=k
    assert all(J.has_edge(x,(x+f)%L) for f in F[1:k] for x in range(L))
    if exact:
        assert nx.node_connectivity(G)==k


def pairs(F,a,k):
    G,m=graph(F,a,k)
    for d in F[:k]:
        for e in F[k:]:
            L=e-d
            if not k<L<=m:
                continue
            J=quotient(G,m,a,d,e,k)
            if J is None:
                continue
            S={s for s in J[0] if all(J.has_edge(x,(x+s)%L) for x in range(L))}
            yield d-a,e-a,L,len(S),gcd(L,*S)


def main():
    count=local=exact=0
    for q in (2,3,4,5):
        for k in range(3,7):
            F=tuple((q**i-1)//(q-1) for i in range(2*k))
            for a in sorted({F[k-1]+1,F[k],(F[k-1]+F[k]+1)//2}):
                assert hypotheses(F,a,k) and sidon(F)
                count+=1
                if F[-1]<=400:
                    check(F,a,k,F[-1]<=40)
                    local+=1
                    exact+=F[-1]<=40
    print('exponential',count,'local',local,'exact',exact,flush=True)

    rng=Random(20261209)
    n=collision=exact=0
    for k in range(3,8):
        for t in range(40):
            L=rng.randrange(4*k,8*k)
            N=sorted(rng.sample(range(1,(L-1)//2+1),k-1))
            if gcd(L,*N)!=1:
                continue
            a=rng.randrange(N[-1]+1,L-k+2)
            if L-a<k-2:
                continue
            P=sorted(rng.sample(range(a,L),k-2))
            F=[0,*N,*P,L]
            R=rng.choice(N if t%2==0 else sorted(set(range(1,L))-set(F)))
            F=tuple([*F,2*L+R])
            if not hypotheses(F,a,k):
                continue
            check(F,a,k,n<8)
            exact+=n<8
            collision+=R in N
            n+=1
    print('outliers',n,'negative collisions',collision,'exact',exact,flush=True)

    rng=Random(20261210)
    for k in (3,4,5):
        n=0
        for _ in range(150):
            F=[0]
            diff=set()
            while len(F)<2*k:
                x=F[-1]+rng.randrange(1,8)
                while diff.intersection(x-y for y in F):
                    x+=1
                diff.update(x-y for y in F)
                F.append(x)
            a=rng.randrange(F[k-1]+1,F[k]+1)
            if gcd(*F)!=1:
                continue
            assert sidon(F)
            assert any(degree>=k and g==1 for _,_,_,degree,g in pairs(F,a,k))
            n+=1
        print('greedy rulers',k,n,flush=True)

    F=[0,12,16,36,64,97]
    a,k=17,3
    assert sidon(F) and gcd(*F)==1
    assert list(pairs(F,a,k))==[
        (-17,19,36,6,4),(-17,47,64,6,4),(-5,19,24,3,4),
        (-5,47,52,6,4),(-5,80,85,2,1),(-1,19,20,4,4),
        (-1,47,48,6,4),(-1,80,81,2,1)]
    check(F,a,k,True)
    G,m=graph(F,a,k)
    J=quotient(G,m,a,0,64,k)
    assert nx.node_connectivity(J)==6
    print('congruence obstruction verified',flush=True)


if __name__=='__main__':
    main()

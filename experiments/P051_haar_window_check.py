"""Exact finite checks for overlapping cyclic Haar windows.

Requires NetworkX. Run with Python 3. Finite tests are not proof premises.
"""
from random import Random
import networkx as nx


def graph(D,m):
    G=nx.Graph()
    G.add_nodes_from(range(2*m+1))
    G.add_edges_from((i,m+1+i+d) for i in range(m+1) for d in D if 0<=i+d<m)
    return G


def prime(n):
    return n>=2 and all(n%d for d in range(2,int(n**.5)+1))


def cauchy(T,P):
    return all(len({p%(T//h) for p in P})*h == T
               or len({p%(T//h) for p in P})*h-h >= len(P)-1
               for h in range(1,T+1) if T%h==0)


def translated(D,k):
    return any(sum(p-t in D for p in D if 0<=p<t)>=k
               for t in range(1,max(D)-min(D)+1))


def check(D,m,k):
    G=graph(D,m)
    assert nx.node_connectivity(G)>=k,(D,m,k)


if __name__=='__main__':
    rng=Random(20261209)
    counts={}
    critical=0
    for k in range(4,11):
        ell=(k+1)//2+1
        for typ in ('prime','composite'):
            accepted=nontranslated=0
            for _ in range(40):
                T=rng.choice([t for t in range(k,2*k+9) if prime(t)==(typ=='prime')])
                P=set(rng.sample(range(T),ell))
                if not cauchy(T,P):
                    continue
                D=P|{p-T for p in P}
                D|=set(rng.sample(sorted(set(range(-T,0))-D),k-ell))
                D|=set(rng.sample(sorted(set(range(T))-D),k-ell))
                m=max(T,max(D)-min(D)-k+1)
                check(D,m,k)
                critical += m==max(D)-min(D)-k+1
                accepted+=1
                nontranslated+=not translated(D,k)
            counts[k,typ]=(accepted,nontranslated)
            print(k,typ,accepted,nontranslated,flush=True)
    print('total',sum(x[0] for x in counts.values()),
          'no full translated core',sum(x[1] for x in counts.values()))
    print('at critical length',critical)
    boundary=0
    for k in range(4,10):
        T=k
        D=set(range(-T,T))
        check(D,T,k)
        boundary+=1
    print('boundary T=k complete palettes',boundary)
    D={-11,-10,-9,-6,-3,-2,0,1,2,5,7,8}
    assert nx.node_connectivity(graph(D,14))==6 and not translated(D,6)
    print('example verified')

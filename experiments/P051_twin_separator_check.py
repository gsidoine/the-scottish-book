"""Boundary-colouring certificates for order-three offset graphs.

Run with Python 3.10+:
    python P051_twin_separator_check.py 16
    python P051_twin_separator_check.py obstruction

All computations are finite checks, not proof premises.
"""
from itertools import combinations
from math import gcd


def cert(D,m,x,y,adj,edgeoffset,cores,radius):
    X=(1<<x)|(1<<y)
    N=[adj[x]&~X,adj[y]&~X]
    U=N[0]|N[1]
    def expand(S):
        R=0
        while S:
            b=S&-S;S-=b;R|=adj[b.bit_length()-1]
        return R&~X
    # Equivalence closure via paths of at most radius between boundary vertices.
    comps=[];todo=U
    while todo:
        C=todo&-todo
        while True:
            T=C
            for _ in range(radius):T|=expand(T)
            R=T&U
            if C==R:break
            C=R
        comps.append(C);todo&=~C
    if len(comps)==1:return True
    # Each restored hole must see both colours in every smaller palette.
    req=[]
    for v in (x,y):
        for F in cores:
            mask=sum(1<<w for w,d in edgeoffset[v] if d in F and not (X>>w&1))
            req.append(sum(1<<i for i,C in enumerate(comps) if C&mask))
    allmask=(1<<len(comps))-1
    return not any(all(c&mask and c&(~mask&allmask) for c in req)
                   for mask in range(1,allmask,2))


def run(Qmax):
    n=tot=base=remain4=remain6=remain8=twins=twins8=0
    examples=[]; failures=[]; disconnected=[]
    for Q in range(5,Qmax+1):
        m=Q-2
        for I in combinations(range(1,Q),4):
            F=(0,*I,Q)
            if gcd(*F)!=1:continue
            for a in range(F[2]+1,F[3]+1):
                D=tuple(f-a for f in F);V=range(2*m+1);n+=1
                adj=[0 for i in V]; eo=[[] for i in V]
                for i in range(m+1):
                    for d in D:
                        j=i+d
                        if 0<=j<m:
                            w=m+1+j
                            adj[i]|=1<<w;adj[w]|=1<<i
                            eo[i].append((w,d));eo[w].append((i,d))
                cores=[set(D)-{D[u],D[v]} for u,v in
                       [(0,3),(0,4),(0,5),(1,5),(2,5)]]
                mod=[]
                for C in cores:
                    c=min(C);g=gcd(*(d-c for d in C));mod.append((c,g))
                W=[v for v in V if v not in (0,m,m+1,2*m)
                   and adj[v].bit_count()>=4]
                labs={v:tuple((v if v<=m else v-m-1-c)%g for c,g in mod)
                      for v in W}
                tot+=(2*m+1)*2*m//2
                for x,y in combinations(W,2):
                    if labs[x]!=labs[y] or (adj[x]>>y&1 and
                       min(adj[x].bit_count(),adj[y].bit_count())<5):continue
                    base+=1
                    twins+=adj[x]==adj[y]
                    if cert(D,m,x,y,adj,eo,cores,4):continue
                    remain4+=1
                    if len(examples)<3:examples.append((D,m,x,y))
                    if cert(D,m,x,y,adj,eo,cores,6):continue
                    remain6+=1
                    if cert(D,m,x,y,adj,eo,cores,8):continue
                    remain8+=1
                    twins8+=adj[x]==adj[y]
                    if adj[x]!=adj[y]:
                        print("NONTWIN",D,m,x,y,[(v,eo[v]) for v in (x,y)],flush=True)
                    # Independently check all remaining candidates by reachability.
                    X=(1<<x)|(1<<y); live=((1<<(2*m+1))-1)&~X
                    C=live&-live
                    while True:
                        T=C; W=C
                        while W:
                            z=W&-W; W-=z; T|=adj[z.bit_length()-1]&live
                        if T==C:break
                        C=T
                    if C!=live:disconnected.append((D,m,x,y))
                    if len(failures)<3:failures.append((D,m,x,y))
        print(Q,n,tot,base,remain4,remain6,remain8,examples,failures,flush=True)
    assert not disconnected, disconnected
    print('All remaining pairs checked by unrestricted reachability.',flush=True)
    print('Twin pairs among initial candidates:',twins,
          'among radius-8 candidates:',twins8,flush=True)
    return n,tot,base,remain4,remain6,remain8


def obstruction(tmax):
    for t in range(3,tmax+1):
        D=(-t-1,-t,-1,0,t-1,t);m=2*t-1
        V=range(2*m+1);adj=[0 for _ in V];eo=[[] for _ in V]
        for i in range(m+1):
            for d in D:
                j=i+d
                if 0<=j<m:
                    w=m+1+j;adj[i]|=1<<w;adj[w]|=1<<i
                    eo[i].append((w,d));eo[w].append((i,d))
        cores=[set(D)-{D[u],D[v]} for u,v in
               [(0,3),(0,4),(0,5),(1,5),(2,5)]]
        assert not cert(D,m,1,t+1,adj,eo,cores,2*t-3)
        assert cert(D,m,1,t+1,adj,eo,cores,2*t-2)
    print('Obstruction verified for 3<=t<=',tmax,flush=True)


if __name__=='__main__':
    import sys
    if sys.argv[1:]==["obstruction"]:obstruction(100)
    else:run(int(sys.argv[1]))

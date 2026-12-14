#!/usr/bin/env python3
"""Check an exact Farkas/DPLL certificate for the odd step-two core.

Python standard library only. The certificate is data, not executable code.
No SMT solver, numerical arithmetic, or bound on graph size is used.
"""
import base64
from functools import reduce
from itertools import chain, product
import json
from math import gcd
from pathlib import Path
import zlib

V = 'T r l u a b c w00 w01 w10 w11'.split()
N = len(V)+1


class Affine(tuple):
    """Constant followed by the integer coefficients in V order."""
    def __new__(cls, x=0):
        if isinstance(x, (tuple, list)):
            return super().__new__(cls, x)
        z = [0]*N
        if isinstance(x, str):
            z[1+V.index(x)] = 1
        else:
            z[0] = x
        return super().__new__(cls, z)

    def __add__(a, b):
        return Affine(tuple(x+y for x, y in zip(a, Affine(b))))
    __radd__ = __add__

    def __neg__(a):
        return Affine(tuple(-x for x in a))

    def __sub__(a, b):
        return a+-Affine(b)

    def __rsub__(a, b):
        return Affine(b)+-a

    def __mul__(a, k):
        return Affine(tuple(k*x for x in a))
    __rmul__ = __mul__


def clauses(e):
    """A necessary disjunctive linear system for an integer separator.

    Every vector denotes a weak inequality affine <= 0. Each clause is
    a disjunction; singleton base clauses are required inequalities.
    W entries bound the largest forbidden interval in each sign/parity.
    """
    T,r,l,u,a,b,c,w00,w01,w10,w11 = map(Affine, V)
    m,p,n,k = 2*T+1,2*c+e,u-l+1,2*r+1
    W = [[w00,w01],[w10,w11]]
    base = [2-r,r-T,-c,p-(T-r),p+2*r-(m-1),k-(m-p),
            -a,a-r,-b,b-r,a+1-l,r+1-n,u+b-(m-1),
            r+1-(m-n-a-b),k-(n+a+b),2*r-(m-n),
            -w00,-w01,-w10,-w11,w00+w01-(m-p-k),w10+w11-p]
    # Interval lower/upper endpoint lists mean max/min respectively.
    A0 = [([0],[l-a-1]),([u+b+1],[m])]
    A1 = [([l],[u])]
    B0 = [([0,u+r+1-m],[l-1]),([u+r+1],[m-1])]
    B1 = [([l+r-a],[u+b])]
    Aw = [(0,T),(T+1,m)]
    Bw = [(0,T-c-e),(T+1-c-e,2*T-c),(2*T+1-c,m-1)]

    def pieces(C, windows):
        return [(list(map(Affine,L))+[Affine(s)],
                 list(map(Affine,R))+[Affine(t)],j)
                for L,R in C for j,(s,t) in enumerate(windows)]

    AA = [pieces(x,Aw) for x in (A0,A1)]
    BB = [pieces(x,Bw) for x in (B0,B1)]
    C = []
    for colour in (0,1):
        for al,ah,q in AA[colour]:
            for bl,bh,w in BB[1-colour]:
                par = (e+q-w)%2
                shift = c+(q-w)*T+(e+q-w)//2
                # Empty integer source or target interval: L >= H+1.
                empty = [H-L+1 for L,H in chain(product(al,ah),product(bl,bh))]
                for sign in (0,1):
                    lo = [c-T-((1+par-e)//2)]
                    hi = [c+r+(e-par)//2]
                    if sign == 0:
                        hi.append(Affine(-1))
                    else:
                        lo.append(Affine(0))
                    LL = [L-H+shift for L,H in product(bl,ah)]+lo
                    RR = [H-L+shift for H,L in product(bh,al)]+hi
                    # min(RR)-max(LL)+1 <= W, or an empty source/target.
                    # Since W >= 0, empty clipped differences also qualify.
                    C.append(tuple(sorted(set(empty+[H-L+1-W[sign][par]
                                                      for L,H in product(LL,RR)]))))
    return base,C


def norm(z):
    g = gcd(*z)
    return tuple(x//g for x in z) if g else tuple(z)


def canonical(z,strict):
    z = norm(z)
    v = (z,strict)
    opposite = (tuple(-x for x in z),not strict)
    return (v,True) if v<opposite else (opposite,False)


def verify_lemma(ll,weights):
    """Negate the clause and sum inequalities with positive integer weights."""
    assert ll and all(len(z)==N and all(type(x) is int for x in z)
                      and type(s) is bool for z,s in ll)
    assert weights and all(type(i) is int and type(w) is int and
                           0<=i<len(ll) and w>0 for i,w in weights)
    z = [sum(-ll[i][0][j]*w for i,w in weights) for j in range(N)]
    # Negation of a weak literal is strict. The weighted contradiction
    # is a positive constant <= 0, or zero < 0.
    assert not any(z[1:])
    assert z[0]>0 or z[0]==0 and any(not ll[i][1] for i,w in weights)


def cnf(e,certificate):
    B,C = clauses(e)
    allc = [[(x,False)] for x in B]+[[(x,False) for x in c] for c in C]
    for ll,w in certificate:
        verify_lemma(ll,w)
        allc.append(ll)
    ids,out = {},[]
    for cl in allc:
        result,valid = set(),False
        for z,s in cl:
            if not any(z[1:]):
                if z[0]<0 or z[0]==0 and not s:
                    valid=True
                    break
                continue
            key,pos = canonical(z,s)
            if key not in ids:
                ids[key]=len(ids)+1
            i=ids[key]*(1 if pos else -1)
            if -i in result:
                valid=True
                break
            result.add(i)
        if not valid:
            out.append(tuple(sorted(result)))
    return len(ids),list(dict.fromkeys(out))


def unsat(clauses):
    """Complete propositional search: unit propagation, then both branches."""
    C=[(sum(1<<(i-1) for i in c if i>0),
        sum(1<<(-i-1) for i in c if i<0)) for c in clauses]
    nodes=0
    memo=set()

    def visit(p,n):
        nonlocal nodes
        nodes+=1
        while True:
            change,remaining=False,[]
            for a,b in C:
                if a&p or b&n:
                    continue
                a &= ~n
                b &= ~p
                c=a|b
                if not c:
                    return True
                if c&(c-1)==0:
                    if a:
                        p |= a
                    else:
                        n |= b
                    change=True
                else:
                    remaining.append((a,b))
            if not change:
                break
        if not remaining:
            return False
        if (p,n) in memo:
            return True
        score={}
        for a,b in remaining:
            mask=a|b
            w=1<<max(0,8-mask.bit_count())
            while mask:
                i=mask&-mask
                mask-=i
                score[i]=score.get(i,0)+w
        i=max(score,key=score.get)
        if not visit(p|i,n) or not visit(p,n|i):
            return False
        memo.add((p,n))
        return True

    return visit(0,0),nodes


def main():
    if not __debug__:
        raise RuntimeError('Run without -O; certificate checks use assertions.')
    path=Path(__file__).with_name('P051_odd_step_two_certificate.b64')
    rows=path.read_text(encoding='ascii').splitlines()
    assert len(rows)==2
    for e,row in enumerate(rows):
        certificate=json.loads(zlib.decompress(base64.b64decode(row,validate=True)))
        n,C=cnf(e,certificate)
        ok,nodes=unsat(C)
        assert ok, 'Propositional abstraction is satisfiable'
        print(f'p parity={e}: {len(certificate)} exact arithmetic lemmas; '
              f'{n} Boolean atoms, {len(C)} clauses, {nodes} search nodes; UNSAT')


if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Unbounded integer-arithmetic check of P051's odd-period step-two case.

Requires Z3 (executable or shared library). No bounds on r or T are imposed.
Two union-count identities are checked for each parity of the core origin.
The concrete cross-checks test the encoding, not the universal theorem.
"""
import argparse
import ctypes as C
import ctypes.util
from itertools import product
from pathlib import Path
from random import Random
import re
import shutil
import subprocess


VARS = 'T r l u a b c'.split()
COUNTS = ['N00', 'N01', 'N10', 'N11']  # negative even, negative odd, etc.


def expr(op, *args):
    return '(' + ' '.join([op, *map(str, args)]) + ')'


def add(*args): return expr('+', *args)
def sub(*args): return expr('-', *args)
def mul(k, x): return expr('*', k, x)  # k is always an integer constant

def le(x, y): return expr('<=', x, y)
def lt(x, y): return expr('<', x, y)
def conj(*args): return expr('and', *args) if args else 'true'
def neg(x): return expr('not', x)
def ite(test, x, y): return expr('ite', test, x, y)
def minimum(x, y): return ite(le(x, y), x, y)
def maximum(x, y): return ite(le(x, y), y, x)


def formula(e, method):
    """Return the SMT-LIB definitions and the final counterexample assertion."""
    assert e in (0, 1) and method in ('endpoints', 'incremental')
    lines = ['(set-option :timeout 120000)', '(set-logic QF_LIA)']
    lines.extend(f'(declare-const {v} Int)' for v in VARS)

    def define(name, value, sort='Int'):
        lines.append(f'(define-fun {name} () {sort} {value})')
        return name

    def assume(value):
        lines.append(f'(assert {value})')

    m = define('m', add(mul(2, 'T'), 1))
    p = define('p', add(mul(2, 'c'), e))
    n = define('n', add(sub('u', 'l'), 1))
    k = define('k', add(mul(2, 'r'), 1))
    # Reflection d -> -1-d permits p <= T-r. The paired core alone
    # has full admissible span, so the negative extent is m-p.
    assume(conj(le(2, 'r'), le('r', 'T'), le(0, 'c'),
                le(p, sub('T', 'r')), le(add(p, mul(2, 'r')), sub(m, 1)),
                le(k, sub(m, p))))
    # Left colour intervals, gaps and necessary minimum-degree inequalities.
    assume(conj(le(0, 'a'), le('a', 'r'), le(0, 'b'), le('b', 'r'),
                le(add('a', 1), 'l'), le(add('r', 1), n),
                le(add('u', 'b'), sub(m, 1)),
                le(add('r', 1), sub(m, n, 'a', 'b')),
                le(k, add(n, 'a', 'b')), le(mul(2, 'r'), sub(m, n))))

    # Red (0) and blue (1) intervals in normalized coordinates. Empty
    # intervals are retained but marked inactive. A_m is represented by x=m.
    A = [[(0, sub('l', 'a', 1)), (add('u', 'b', 1), m)], [('l', 'u')]]
    B = [[(maximum(0, sub(add('u', 'r', 1), m)), sub('l', 1)),
          (add('u', 'r', 1), sub(m, 1))],
         [(add('l', 'r', sub('a')), add('u', 'b'))]]
    # Physical coordinates are 2*x-i*m and 2*y+p-j*m on these windows.
    Aw = [(0, 'T'), (add('T', 1), m)]
    Bw = [(0, sub('T', 'c', e)),
          (sub(add('T', 1), 'c', e), sub(mul(2, 'T'), 'c')),
          (sub(add(mul(2, 'T'), 1), 'c'), sub(m, 1))]

    def pieces(prefix, colours, windows):
        result = [[], []]
        for colour, intervals in enumerate(colours):
            for h, (lo, hi) in enumerate(intervals):
                for j, (start, end) in enumerate(windows):
                    name = f'{prefix}{colour}_{h}_{j}'
                    L = define(name+'l', maximum(lo, start))
                    R = define(name+'r', minimum(hi, end))
                    E = define(name+'e', le(L, R), 'Bool')
                    result[colour].append((L, R, E, j))
        return result

    A, B = pieces('A', A, Aw), pieces('B', B, Bw)
    forbidden = [[], []]
    for colour in (0, 1):
        for i, (al, ah, ae, q) in enumerate(A[colour]):
            for j, (bl, bh, be, w) in enumerate(B[1-colour]):
                # d = 2*z+par, z=c+y-x+(q-w)*T+floor((e+q-w)/2).
                par = (e+q-w) % 2
                shift = add('c', mul(q-w, 'T'), (e+q-w)//2)
                name = f'I{colour}_{i}_{j}'
                L = define(name+'l', add(sub(bl, ah), shift))
                R = define(name+'r', add(sub(bh, al), shift))
                E = define(name+'e', conj(ae, be), 'Bool')
                forbidden[par].append((L, R, E))

    allowed = []
    for sign, par in product((0, 1), repeat=2):
        # Clip z to the permitted offset range and sign (0 = negative).
        lo = add('c', sub('T'), -((1+par-e)//2))
        hi = add('c', 'r', (e-par)//2)
        if sign == 0:
            hi = minimum(hi, -1)
        else:
            lo = maximum(lo, 0)
        tag = f'{sign}{par}'
        lo, hi = define('L'+tag, lo), define('R'+tag, hi)
        ints = []
        for i, (L, R, E) in enumerate(forbidden[par]):
            name = f'J{tag}_{i}'
            LL = define(name+'l', maximum(L, lo))
            RR = define(name+'r', minimum(R, hi))
            EE = define(name+'e', conj(E, le(LL, RR)), 'Bool')
            ints.append((LL, RR, EE))

        terms = []
        for i, (L, R, E) in enumerate(ints):
            if method == 'endpoints':
                # Each maximal consecutive union interval contributes
                # its right endpoint + 1 minus its left endpoint, once.
                left = conj(E, *[neg(conj(F, le(K, L) if j<i else lt(K, L),
                                          le(sub(L, 1), Q)))
                                  for j, (K, Q, F) in enumerate(ints) if i!=j])
                right = conj(E, *[neg(conj(F, le(K, add(R, 1)),
                                           le(R, Q) if j<i else lt(R, Q)))
                                   for j, (K, Q, F) in enumerate(ints) if i!=j])
                terms.extend([ite(left, sub(L), 0), ite(right, add(R, 1), 0)])
            else:
                # Process intervals in lexicographic (left endpoint, index)
                # order. Only the portion beyond the earlier maximum right
                # endpoint can be new. The order need not actually be sorted.
                M = sub(L, 1)
                for j, (K, Q, F) in enumerate(ints):
                    if i == j:
                        continue
                    prev = conj(F, le(K, L) if j<i else lt(K, L))
                    M = define(f'M{tag}_{i}_{j}', ite(prev, maximum(M, Q), M))
                terms.append(ite(E, maximum(0, sub(R, M)), 0))
        total = define('U'+tag, add(*terms))
        allowed.append(define('N'+tag, sub(maximum(0, add(sub(hi, lo), 1)), total)))
    counterexample = f'(assert {conj(le(k, add(*allowed[:2])), le(k, add(*allowed[2:])))})'
    return '\n'.join(lines)+'\n', counterexample+'\n'


def run_z3(source):
    if shutil.which('z3'):
        result = subprocess.run(['z3', '-in', '-smt2'], input=source, text=True,
                                capture_output=True, check=True)
        return result.stdout.strip()
    name = ctypes.util.find_library('z3')
    if not name:
        raise RuntimeError('Install the Z3 executable or shared library.')
    lib = C.CDLL(name)
    lib.Z3_mk_config.restype = C.c_void_p
    lib.Z3_mk_context.argtypes = [C.c_void_p]
    lib.Z3_mk_context.restype = C.c_void_p
    lib.Z3_del_config.argtypes = [C.c_void_p]
    lib.Z3_del_context.argtypes = [C.c_void_p]
    lib.Z3_eval_smtlib2_string.argtypes = [C.c_void_p, C.c_char_p]
    lib.Z3_eval_smtlib2_string.restype = C.c_char_p
    config = lib.Z3_mk_config()
    ctx = lib.Z3_mk_context(config)
    lib.Z3_del_config(config)
    try:
        return lib.Z3_eval_smtlib2_string(ctx, source.encode()).decode().strip()
    finally:
        lib.Z3_del_context(ctx)


def direct(T, r, l, u, a, b, c, e):
    """Independent concrete count from cyclic sumsets and physical differences."""
    m, p = 2*T+1, 2*c+e
    X = set(range(l-a)) | set(range(u+b+1, m))
    Y = set(range(l, u+1))
    XP = {(x+j)%m for x in X for j in range(r+1)}
    YP = {(y+j)%m for y in Y for j in range(r+1)}
    AR, AB = {2*x%m for x in X} | {m}, {2*y%m for y in Y}
    BR = {(2*x+p)%m for x in XP-YP}
    BB = {(2*x+p)%m for x in YP-XP}
    result = [0]*4
    for d in range(p-m, p+2*r+1):
        if not (any(x+d in BB for x in AR) or any(x+d in BR for x in AB)):
            result[2*int(d>=0)+d%2] += 1
    return result


def samples(e, number=40):
    rng, seen = Random(1822+e), set()
    while len(seen) < number:
        r = rng.randrange(2, 51)
        T = rng.randrange(r, 30*r+1)
        m = 2*T+1
        if T-r < e:
            continue
        c = rng.randrange((T-r-e)//2+1)
        a, b = rng.randrange(r+1), rng.randrange(r+1)
        high = m-r-a-b-1
        if high < r+1:
            continue
        n = rng.randrange(r+1, high+1)
        if n+a+b<2*r+1 or m-n<2*r or m-n-b<a+1 or m-(2*c+e)<2*r+1:
            continue
        l = rng.randrange(a+1, m-n-b+1)
        v = T, r, l, l+n-1, a, b, c
        if v not in seen:
            seen.add(v)
            yield v


def crosscheck(e, base):
    values = list(samples(e))
    commands = []
    for v in values:
        commands += ['(push)']
        commands += [f'(assert (= {x} {y}))' for x, y in zip(VARS, v)]
        commands += ['(check-sat)', '(get-value ('+' '.join(COUNTS)+'))', '(pop)']
    out = run_z3(base+'\n'.join(commands))
    actual = re.findall(r'\(N(?:00|01|10|11) (\d+)\)', out)
    assert len(actual) == 4*len(values), out[:1000]
    assert out.splitlines().count('sat') == len(values)
    for i, v in enumerate(values):
        got = list(map(int, actual[4*i:4*i+4]))
        want = direct(*v, e)
        assert got == want, (e, v, got, want)
    return len(values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit-dir', type=Path, help='Also write standalone SMT-LIB queries here.')
    args = parser.parse_args()
    if args.emit_dir:
        args.emit_dir.mkdir(parents=True, exist_ok=True)
    for e, method in product((0, 1), ('endpoints', 'incremental')):
        base, claim = formula(e, method)
        query = base+claim+'(check-sat)\n'
        if args.emit_dir:
            (args.emit_dir/f'odd_step_two_{e}_{method}.smt2').write_text(query)
        result = run_z3(query)
        assert result == 'unsat', (e, method, result)
        count = crosscheck(e, base)
        print(f'p parity={e}, {method}: UNSAT; {count} concrete counts agree', flush=True)


if __name__ == '__main__':
    main()

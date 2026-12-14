"""Exact finite witness for the rational resonance at alpha=4/3 (P052).
All primality tests use the seven deterministic Miller-Rabin bases for n<2**64.
"""
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def prime(n):
    if not 2 <= n < 2**64:
        return False
    if n % 2 == 0:
        return n == 2
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def verify():
    u = 41304
    num = 32*u**3 - 24*u**2 + 15*u - 8
    assert num % 32 == 0
    p = num // 32
    q = u**4 - p
    assert (p, q) == (70464187766513, 2910435195621046543)
    assert prime(p) and prime(q) and prime(1721)
    assert (q-1)**3 < p**4 < q**3
    assert p + q == (2**3 * 3 * 1721)**4
    print("Verified: G_(4/3)(%d) = 1721" % p)

if __name__ == "__main__":
    verify()

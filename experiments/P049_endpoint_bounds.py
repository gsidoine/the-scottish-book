"""Directed integer bounds for the normalized endpoint derivative in P049."""

def bounds(N=100_000, scale=10**20, chars=(0, 2, 3, 5, 7, 17, 19, 23)):
    mu = [1]*(N+1)
    mu[0] = 0
    prime = bytearray([1])*(N+1)
    prime[:2] = bytes(2)
    for r in range(2, N+1):
        if prime[r]:
            for j in range(r, N+1, r):
                mu[j] *= -1
            for j in range(r*r, N+1, r*r):
                mu[j] = 0
            for j in range(r*r, N+1, r):
                prime[j] = 0
    sums = {ell: [0, 0] for ell in chars}
    lo = hi = scale
    M = 0
    for t in range(1, N+1):
        M += mu[t]
        if prime[t]:
            lo = lo*t//(t+1)
            hi = (hi*t+t)//(t+1)
        den = t*(t+1)
        for ell in chars:
            factor = 1+int(M == 0 if ell == 0 else M % ell == 0)
            sums[ell][0] += factor*lo//den
            sums[ell][1] += (factor*hi+den-1)//den
    tail = (2*hi+N)//(N+1)
    return {ell: (a, b+tail) for ell, (a,b) in sums.items()}

def verify():
    result = bounds()
    assert result[17] == (85639587613285295966, 85639748002223696154)
    assert result[19] == (85618684461304532376, 85618844850242932564)
    assert result[23] == (85627749547507972519, 85627909936446372707)
    assert result[19][1] < result[23][0] < result[23][1] < result[17][0]
    return result

if __name__ == "__main__":
    for ell, interval in verify().items():
        print(ell, *interval)

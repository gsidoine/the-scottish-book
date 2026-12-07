# Four prime sums suffice for 2-connectivity at every odd order

**Status:** unconditional computer-assisted proof of P034; historical priority unverified. The sharper [critical-span theorem](P034-finite-offset-biconnectivity.md) has a separate elementary proof.

For a finite set $S$ of primes, let $G_n(S)$ have vertices $1,\ldots,n$, with distinct vertices $x,y$ adjacent when $x+y\in S$. Let $\kappa_2(n)$ be the smallest cardinality of $S$ for which this graph is 2-vertex-connected, when such a set exists.

**Theorem 1.** For every odd integer $n\ge7$,

$$
\boxed{\kappa_2(n)=4.}
$$

## 1. A local six-cycle lemma

Let a bipartite graph have left vertices $X_0,\ldots,X_L$, right vertices $Y_0,\ldots,Y_R$, and an edge $X_iY_j$ exactly when $j-i$ belongs to a four-element set

$$
E=\{e_1,e_2,e_3,e_4\},\qquad
e_1<e_2\le0\le e_3<e_4.
$$

Put $Q=e_4-e_1$.

**Lemma 2.** Suppose $R\le L+1$ and $k+e_4+Q\le R$. Then $X_k$ has at least two neighbours, and all its neighbours lie in a single component after $X_k$ is deleted.

**Proof.** Both $Y_{k+e_3}$ and $Y_{k+e_4}$ exist. For distinct labels $p,q,t$, the following is a six-cycle whenever the displayed indices are in the vertex ranges:

$$
X_k,\ Y_{k+p},\ X_{k+p-t},\
Y_{k+p+q-t},\ X_{k+q-t},\ Y_{k+q},\ X_k.
$$

Its successive edge labels are $p,t,q,p,t,q$. Distinctness of the three labels gives three distinct vertices in each part.

Use the following choices of $(p,q;t)$:

- $(e_3,e_4;e_2)$;
- $(e_2,e_3;e_1)$, if $Y_{k+e_2}$ exists;
- $(e_1,e_3;e_2)$, if $Y_{k+e_1}$ exists.

For the first two choices, $p-t$ and $q-t$ are positive, and the middle right index is nonnegative because $k+p\ge0$ and $q-t>0$. For the third choice, $k+p-t\ge k+p\ge0$ because $t=e_2\le0$; also $k+p+q-t\ge0$ because $q=e_3\ge0$. The other intermediate left index is nonnegative. In all three cases, both intermediate left indices are at most $k+Q$, and the middle right index is at most $k+e_4+Q$.

The latter is at most $R$ by hypothesis. Since $e_4\ge1$ and $R\le L+1$, also $k+Q\le L$. Thus every displayed cycle exists. Removing $X_k$ leaves a path from the neighbour associated with $p$ to that associated with $q$. All neighbours are thereby connected to $Y_{k+e_3}$ without using $X_k$. $\square$

## 2. Long-interval 2-connectivity

Write $H_m(D)$ for the bipartite graph with vertices $A_0,\ldots,A_m$, $B_0,\ldots,B_{m-1}$ and edges $A_kB_j$ if $j-k\in D$.

**Theorem 3.** Let $d_1<d_2<0\le d_3<d_4$, put $D=\{d_1,d_2,d_3,d_4\}$ and $Q=d_4-d_1$. If $m\ge3Q$, every connected component of $H_m(D)$ is 2-vertex-connected.

**Proof.** Write $d_1=-a$ and $d_4=b$, so $a\ge2$, $b\ge1$ and $Q=a+b$.

For a left vertex $A_k$, Lemma 2 applies with $(L,R)=(m,m-1)$ whenever

$$
k\le m-1-b-Q.
$$

Reverse both sets of indices. The left and right coordinates become $m-k$ and $m-1-j$, respectively, and the new offset set is $-1-D$. It has two negative and two nonnegative labels, span $Q$, and largest label $a-1$. Lemma 2 therefore also applies whenever

$$
m-k+(a-1)+Q\le m-1,
\quad\text{equivalently }k\ge a+Q.
$$

The two integer ranges cover every left index because $m\ge3Q$.

For a right vertex $B_j$, exchange the two parts. Now $(L,R)=(m-1,m)$ and the offsets are $-D$, which have the sign pattern of Lemma 2 and largest label $a$. The lemma applies whenever

$$
j\le m-a-Q.
$$

After reversing both index sets in this exchanged graph, the offset set is $1+D$, with largest label $b+1$. The lemma applies whenever

$$
m-1-j+(b+1)+Q\le m,
\quad\text{equivalently }j\ge b+Q.
$$

Again the two ranges cover every right index. In particular the possible zero offset causes no exception: the exchanged or reversed graph satisfies the weak inequalities of Lemma 2.

Every vertex thus has at least two neighbours, all connected to one another after its deletion. Any path in a connected component that passes through a deleted vertex can be rerouted between its two neighbours. The remaining component is connected. Minimum degree two ensures that each component has at least three vertices. $\square$

Combining Theorem 3 with the [exact component count](P034-residue-path-connectivity-and-divisible-gaps.md#exact-component-count) gives

$$
H_m(D)\text{ is 2-vertex-connected}
\iff
\gcd(d_2-d_1,d_3-d_1,d_4-d_1)=1
\qquad(m\ge3Q).
$$

Theorem 3 itself needs no residue-path argument. In particular a previously certified connected spanning subgraph suffices to conclude 2-connectivity.

## 3. Effective prime-label construction

Let $n=2m+1$ be odd. For four odd primes

$$
p<q\le n<r<s,
$$

the identification $A_k\mapsto n-2k$ and $B_j\mapsto2j+2$ gives the offsets

$$
D=\{(t-n-2)/2:t\in\{p,q,r,s\}\},
\qquad Q=(s-p)/2.
$$

There are two negative and two nonnegative offsets. Theorem 3 applies whenever

$$
n-1\ge3(s-p).
\tag{1}
$$

If the half-differences of the first three primes have gcd one, the four-offset component formula gives ordinary connectivity, including the boundary case $q=n$. Thus it suffices to have (1) and

$$
\gcd((q-p)/2,(r-p)/2)=1.
$$

For every $n\ge10^{10}$, the [effective prime-triple proposition in P033](P033-universal-three-prime-sum-connectivity.md#2-effective-existence-above-ten-billion) supplies primes $p<q$ in $(5n/6,n)$ and a prime $r$ in $(n,7n/6]$ with

$$
\gcd((q-p)/2,(r-p)/2)=1.
$$

The proof of that proposition also gives more than $0.988(n/6)/\log n$ primes in the upper interval, so another distinct prime can be chosen there. Order the two upper primes increasingly, retaining both in the palette. The gcd of the three half-differences from $p$ is one because the original triple is retained. Since the largest label is at most $7n/6$ and $p>5n/6$, the label span is strictly less than $n/3$. Integrality gives (1). Theorem 3 and the component formula give the upper bound for every odd $n\ge10^{10}$.

The cited effective proposition is unconditional. Its analytic inputs are the explicit bounds of Bennett–Martin–O'Bryant–Rechnitzer, Theorem 1.2, and the Montgomery–Vaughan Brun–Titchmarsh inequality. In particular the proposition is not an inference from an ineffective asymptotic or from RH/GRH.

## 4. Exact finite certificate

The remaining orders are covered by two independent finite checks.

For $7\le n\le3001$, odd, the [small-order verifier](../experiments/P034_verify_odd_7_to_3001.py) checks primality, four distinct labels, connectivity and absence of articulation vertices, for all 1,498 orders.

For $3003\le n<10^{10}$, the [interval certificate](../experiments/P034_palette_intervals.csv) consists of 108 rows $(L,U,p,q,r,s)$. The [standard-library verifier](../experiments/P034_verify_interval_certificate.py) verifies by exact integer arithmetic that:

- the odd endpoints $L,U$ cover consecutive odd orders without gaps;
- $3\le p<q\le L\le U\le r-2<r<s$, and the four labels are odd primes;
- $\gcd((q-p)/2,(r-p)/2)=1$;
- $L-1\ge3(s-p)$.

The verifier additionally checks the two earlier P033-style endpoint inequalities $L\ge5(r-L)-2$ and $U\ge5(U-p)-2$; these are redundant in the present proof. For every odd $n\in[L,U]$, the gcd of all three offset differences is one, and (1) holds. By the component formula and Theorem 3 the four-label graph is 2-vertex-connected, including when $n=q$. No graph traversal of an enormous interval is needed.

The first row starts at $3003$ and the last ends at $11,057,258,195$. This exceeds the effective analytic threshold. The verifier proves primality by trial division up to the integer square root; it does not rely on the algorithm used to discover the certificate.

For every odd $n\ge5$, vertex $1$ and vertex $n$ need at least two incident labels each in a 2-vertex-connected graph. These sets of prime labels are disjoint: the former are at most $n$, and the latter at least $n+2$, since $n+1$ is even and composite. Thus $\kappa_2(n)\ge4$. Together with the upper bounds this proves Theorem 1. $\square$

## 5. Scope and references

The prime-sum theorem is resolved internally with an explicit finite certificate. The sharper integer-offset conjecture, asking for the same 2-connectivity criterion already at $m=Q-1$, is not resolved by Theorem 3, but is established independently by the later [parity theorem](P034-finite-offset-biconnectivity.md).

Related work includes:

1. H.-B. Chen, H.-L. Fu and J.-Y. Guo, [*Hamiltonicity in Prime Sum Graphs*](https://doi.org/10.1007/s00373-020-02241-1), *Graphs and Combinatorics* **37** (2021), 209–219.
2. S. Nicoloso and U. Pietropaoli, [*Bipartite finite Toeplitz graphs*](https://doi.org/10.1016/j.dam.2013.05.020), *Discrete Applied Mathematics* **165** (2014), 233–244.
3. M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer, [*Explicit bounds for primes in arithmetic progressions*](https://arxiv.org/abs/1802.00085), *Illinois Journal of Mathematics* **62** (2018), 427–532, Theorem 1.2.
4. H. L. Montgomery and R. C. Vaughan, *The large sieve*, *Mathematika* **20** (1973), 119–134.

The analytic estimates and known prime-sum host graph are attributed to their established sources. No claim of certified historical priority, journal acceptance, or a Lean formalization is made.

# Rank limits for randomly thinned multiplicative arithmetic matrices

Let $\mathbb F$ be a field. For a multiplicative function $f:\mathbb N\to\mathbb F$ with $f(1)=1$, let $S_n$ be obtained by retaining each member of $[n]$ independently with probability $p$. Put

$$
A_f(S_n)=(f(\gcd(i,j)))_{i,j\in S_n}.
$$

Write $g=f*\mu$, where the integer-valued Möbius function is mapped into $\mathbb F$.

## 1. General rank limit

**Theorem 1.** For every such $f$ and every $p\in[0,1]$, the normalized rank of $A_f(S_n)$ converges almost surely and in expectation to a deterministic limit $\rho_{f,\mathbb F}(p)$. The almost-sure assertion holds for any joint coupling of the sets across $n$ having the specified Bernoulli law at each $n$. The function $\rho_{f,\mathbb F}$ is nondecreasing and $2$-Lipschitz.

For an integer $K\ge2$, let $\mathcal A_K$ consist of the positive integers whose prime factors are at most $K$, including $1$. For $0<x\le1$, define a matrix indexed by $a,b\in\mathcal A_K$ with $a,b\le1/x$ by

$$
B_{K,g}(x)_{a,b}=\sum_{\substack{d\mid\gcd(a,b)\\Kxd>1}}g(d).
$$

Let $h_{K,g}(x;p)$ be its expected rank after independent Bernoulli-$p$ selection of its indices. Define

$$
\delta_{K,g}=
\prod_{\ell\le K,\ \ell\ {\rm prime}}(1-\ell^{-1})
\prod_{\ell>K,\ \ell\ {\rm prime}}
\left((1-\ell^{-1})\sum_{\substack{j\ge0\\g(\ell^j)\ne0}}\ell^{-j}\right),
$$

and

$$
\rho_{K,g}(p)=\delta_{K,g}\int_0^1h_{K,g}(x;p)\,dx.
$$

Then, uniformly in $p$,

$$
|\rho_{f,\mathbb F}(p)-\rho_{K,g}(p)|\le 1/K.
$$

**Proof.** For each divisor $d\le n$, let $v_d$ be the indicator vector of indices of $S_n$ divisible by $d$. Möbius inversion gives the classical factorization

$$
A_f(S_n)=\sum_{d\le n}g(d)v_dv_d^{\mathsf T}.
$$

Omit terms $d\le n/K$ and denote the resulting matrix by $A_{f,K}(S_n)$. Since every omitted summand has rank at most one, the ranks differ by at most $\lfloor n/K\rfloor$.

Write every integer uniquely as $ra$, with $a\in\mathcal A_K$ and $r$ having no prime factor at most $K$. If $d>n/K$ divides an index $i\le n$, then $i/d<K$, and $i$ and $d$ have the same part supported on primes greater than $K$. Hence the truncated matrix is block diagonal by $r$. In a block indexed by $r$, the relevant divisors have the form $rd$ with $d\in\mathcal A_K$. As $g$ is multiplicative, the block is the sampled principal submatrix of $g(r)B_{K,g}(r/n)$. It is zero if $g(r)=0$, and otherwise has the same rank as the sampled submatrix of $B_{K,g}(r/n)$.

The set of $K$-rough integers $r$ with $g(r)\ne0$ has natural density $\delta_{K,g}$. To see this, first impose the finitely many prime conditions up to a bound $T\ge K$. The resulting density is the corresponding finite Euler product: truncate prime-power valuations and apply the Chinese remainder theorem, then bound the omitted higher powers by their reciprocal densities. If the infinite product is zero, these finite products bound the upper density by quantities tending to zero. Otherwise convergence to a positive product implies that the sum of $1/\ell$ over primes $\ell$ with $g(\ell)=0$ is finite. Indeed the excluded local mass is then at least $(1-1/\ell)/\ell$. The integers violating a condition at a prime greater than $T$ are bounded in proportion by

$$
\sum_{\substack{\ell>T\\g(\ell)=0}}\frac1\ell+
\sum_{\ell>T}\frac1{\ell^2},
$$

which tends to zero. This proves the density assertion.

For every $\epsilon>0$, the function $h_{K,g}$ is a bounded step function on $[\epsilon,1]$ with finitely many breakpoints. Counting the relevant rough integers in each interval gives

$$
\lim_{n\to\infty}\frac1n
\sum_{\substack{\epsilon n\le r\le n\\r\ K\text{-rough},\ g(r)\ne0}}
h_{K,g}(r/n;p)
=\delta_{K,g}\int_\epsilon^1h_{K,g}(x;p)\,dx.
$$

The contribution from $r<\epsilon n$ is at most the proportion of indices in those blocks, itself bounded by

$$
\sum_{a\in\mathcal A_K}\min(\epsilon,1/a).
$$

The same bound controls the omitted integral since $h_{K,g}(x;p)$ is at most the number of block indices. This tends to zero as $\epsilon\downarrow0$ by dominated convergence, using

$$
\sum_{a\in\mathcal A_K}1/a
=\prod_{\ell\le K,\ \ell\ {\rm prime}}(1-\ell^{-1})^{-1}<\infty.
$$

Thus the normalized expected truncated rank tends to $\rho_{K,g}(p)$. The limsup and liminf of the normalized expected full rank differ by at most $2/K$ for every $K$, proving existence and the approximation estimate.

Changing a single retention indicator changes rank by at most two. The bounded-differences inequality and Borel–Cantelli give almost-sure convergence to the limit of the expectations. Coupling retention probabilities $p\le q$ by common uniform random variables gives nested principal submatrices, hence monotonicity and expected rank difference at most $2n(q-p)$. Passing to the limit gives the Lipschitz bound. $\square$

## 2. Coprimality: effective finite polynomial formula

Take $f(m)=\mathbf1_{m=1}$, so $g=\mu$ in every field. In this case

$$
c_K=\delta_{K,\mu}=\frac6{\pi^2}
\prod_{\ell\le K,\ \ell\ {\rm prime}}\frac{\ell}{\ell+1}.
$$

In the rank error only the omitted squarefree divisors contribute. Their classical density is $6/\pi^2$, so Theorem 1 yields the stronger uniform bound

$$
\left|\rho_{\mathbb F}(p)-
c_K\int_0^1 h_{K,\mu}(x;p)\,dx\right|
\le\frac6{\pi^2 K}.
$$

Here $\rho_{\mathbb F}$ denotes the limit for the coprimality matrix over $\mathbb F$. For a fixed $K$, write $P_K$ for the product of the primes at most $K$. Every nonzero divisor term in $B_{K,\mu}(x)$ has divisor at most $P_K$. Hence this matrix is zero for $x\le1/(KP_K)$. Elsewhere its size, entries and rank law change only at finitely many rational breakpoints of the form $1/a$ or $1/(Kd)$, with $a\in\mathcal A_K$ at most $KP_K$ and $d\mid P_K$. The expectation over subsets is a polynomial in $p$ with integer coefficients, before integration. The integral is consequently a finite polynomial in $p$ with rational coefficients. The approximation sequence therefore determines the rank density to arbitrary prescribed accuracy for rational retention probabilities, with uniform error for all real probabilities.

At $p=0$ the limit is zero. At $p=1$ the full divisibility matrix is unit triangular, and the Möbius factorization gives the squarefree count as the exact rank. Thus $\rho_{\mathbb F}(1)=6/\pi^2$ for every field.

For example, at $K=2$ the truncated blocks have expected rank $p$ on $1/4<x\le1$ and zero below. This gives $\rho_{2,\mu}(p)=3p/\pi^2$ in any field. At $p=1/2$ and $K=7$, exact binary elimination and rational integration give

$$
\int_0^1h_{7,\mu}(x;1/2)\,dx=\frac{179853}{156800}.
$$

As $c_7=(6/\pi^2)(2/3)(3/4)(5/6)(7/8)$, the corresponding approximation is about $0.254226$ with error at most $6/(7\pi^2)$. The [exact verifier](../experiments/P049_rank_limit.py) checks the finite truncation identity on small instances and evaluates the rational block integrals. These computations are illustrations, not ingredients of the convergence proof.

## 3. Dependence on field characteristic

**Theorem 2.** For every prime $\ell$ and every $0<p<1$,

$$
\rho_{\mathbb Q}(p)>\rho_{\mathbb F_\ell}(p).
$$

**Proof.** Let $m$ be the $(\ell+1)$-st prime. Take $K>m+1$ and restrict to the block parameter interval

$$
\frac1{m+1}<x<\frac1m.
$$

The block indices are precisely $1,\ldots,m$, and $Kx>1$, so the block is the full coprimality matrix on these indices. Select exactly the first $\ell+1$ primes; this event has probability $p^{\ell+1}(1-p)^{m-\ell-1}>0$. Its principal submatrix is $J-I$ of order $\ell+1$, with determinant $(-1)^\ell\ell$. Its rank is $\ell+1$ over $\mathbb Q$ and $\ell$ over $\mathbb F_\ell$ (the kernel in characteristic $\ell$ consists of the constant vectors).

Every other integer block and every selection has rational rank at least its rank after reduction modulo $\ell$. Consequently the truncated limiting rank difference is at least

$$
c_K\left(\frac1m-\frac1{m+1}\right)
p^{\ell+1}(1-p)^{m-\ell-1}.
$$

The difference between this truncated gap and the full limiting gap is at most $12/(\pi^2K)$. On the other hand, $Kc_K\to\infty$. For example,

$$
c_K\ge \frac6{\pi^2}\frac23
\prod_{\substack{3\le j\le K\\j\ {\rm odd}}}\frac{j}{j+1}
\gg K^{-1/2}
$$

by summing $\log(1+1/j)\le1/j$ over odd integers. Choosing $K$ sufficiently large proves strict positivity. $\square$

Ranks of the integer coprimality matrices over an arbitrary field coincide with ranks over its prime subfield. Thus the strict comparison also holds between characteristic zero and every positive characteristic. It is not an assertion of pairwise strict inequalities between distinct positive characteristics.

## 4. The derivative at full retention

Let $M(t)=\sum_{j\le t}\mu(j)$ and set

$$
c_t=\frac6{\pi^2}\prod_{\ell\le t,\ \ell\ {\rm prime}}\frac{\ell}{\ell+1}.
$$

**Theorem 3.** Uniformly over fields $\mathbb F$, as $q\downarrow0$,

$$
\rho_{\mathbb F}(1-q)=\frac6{\pi^2}-qA_{\mathbb F}
+O\left(q^2(1+\log(1/q))^2\right),
$$

where

$$
A_{\mathbb F}=\sum_{t\ge1}\frac{c_t}{t(t+1)}
\left(1+\mathbf1_{\{M(t)=0\ {\rm in}\ \mathbb F\}}\right).
$$

In particular, the left derivative at one exists. In characteristic zero the indicator is the ordinary zero condition; in characteristic $\ell$ it is the divisibility condition $\ell\mid M(t)$.

**Proof.** Let $D_n$ be the squarefree integers at most $n$ and $N=|D_n|$. Every row and column of the coprimality matrix depends only on the radical of its index. Collapsing identical rows and columns therefore gives the principal submatrix of the full coprimality matrix $C$ indexed by the represented radicals. Write $T\subset D_n$ for the absent radicals and $R=D_n\setminus T$. If $m_n(d)$ is the number of integers at most $n$ with radical $d$, then the events $d\in T$ are independent and have probabilities $q^{m_n(d)}$.

The squarefree matrix $C$ is invertible over every field by the divisibility factorization. Its inverse $B$ satisfies

$$
B_{d,e}=\mu(d)\mu(e)
\sum_{\substack{k\le n\\k\ {\rm squarefree}\\d\mid k,\ e\mid k}}\mu(k).
$$

Indeed, the inverse of the divisor-incidence matrix on the divisor-closed set $D_n$ has entries $\mu(i/j)$ when $j\mid i$, and zero otherwise. Inserting it into the inverse Möbius factorization gives this formula.

Complementary nullity [3] gives

$$
N-\mathrm{rank}C[R]=2|T|-\mathrm{rank}B[T].
$$

For completeness, the map $x\mapsto Cx$ sends the kernel of $C[R]$, extended by zeros on $T$, bijectively to the kernel of $B[T]$, extended by zeros on $R$. The equality of their dimensions gives the displayed identity.

We compare $B[T]$ with its diagonal. Fix an integer $K\ge2$. Removing the indices $d<n/K$ from $T$ changes the difference between the rank and the diagonal rank by at most three times their number. Its expected absolute contribution is at most $3qn/K$. For the remaining indices, the number of pairs of distinct indices with a potentially nonzero off-diagonal entry is $O(n(1+\log K)^2)$. In fact, $B_{d,e}\ne0$ requires $[d,e]\le n$, where $[d,e]$ denotes the least common multiple. Write $d=ga,e=gb$ with $(a,b)=1$. Then $a,b\le K$ and $g\le n/(ab)$. Summing over $a,b\le K$ proves the bound. Each such pair belongs to $T$ with probability at most $q^2$, and its two symmetric off-diagonal entries contribute rank at most two. Thus

$$
\left|\mathbb E\mathrm{rank} B[T]
-\sum_{d\in D_n}q^{m_n(d)}\mathbf1_{\{B_{d,d}\ne0\}}\right|
\ll n\left(q/K+q^2(1+\log K)^2\right).
$$

Choosing $K=\lceil1/q\rceil$ and using the complementary rank identity shows that the normalized expected rank loss is

$$
\frac qn\sum_{\substack{d\in D_n\\m_n(d)=1}}
(1+\mathbf1_{\{B_{d,d}=0\}})
+O\left(q^2(1+\log(1/q))^2\right).
$$

Here the terms with $m_n(d)\ge2$ have total contribution $O(nq^2)$ before normalization. All error constants are independent of the field and $n$.

Put $t=\lfloor n/d\rfloor$. A squarefree radical $d$ has multiplicity one exactly when no prime at most $t$ divides $d$: a further representative exists precisely when $d$ can be multiplied by one of its prime factors without exceeding $n$. This criterion includes $d=1$. Under this condition the inverse diagonal simplifies to

$$
B_{d,d}=\mu(d)M(t).
$$

Indeed, each integer $j\le t$ is coprime to $d$, so the squarefree multiples of $d$ in the inverse formula contribute $\mu(d)\mu(j)$. The density of squarefree integers with no prime factor at most $t$ is $c_t$. For fixed $t$, the normalized count of eligible $d$ in $(n/(t+1),n/t]$ therefore tends to $c_t/(t(t+1))$. Terms with $t>L$ involve only $d\le n/(L+1)$ and contribute at most $2/(L+1)$ to the normalized sum. Passing first to the limit in $n$, then in $L$, gives the stated formula by Theorem 1. $\square$

**Corollary 1.** For every prime $\ell$,

$$
A_{\mathbb F_\ell}-A_{\mathbb Q}
=\sum_{\substack{t\ge1\\M(t)\ne0,\ \ell\mid M(t)}}
\frac{c_t}{t(t+1)}>0.
$$

The sum is positive because $|M(t)|$ is unbounded and successive values differ by at most one. To recall the unboundedness argument, boundedness would make $s\int_1^\infty M(x)x^{-s-1}\,dx$ holomorphic for $\Re s>0$. For $\Re s>1$ this is $1/\zeta(s)$ by partial summation, contradicting the existence of zeta zeros in the critical strip [4]. Thus $M(t)$ assumes either $\ell$ or $-\ell$. The difference also tends to zero as $\ell\to\infty$, since $|M(t)|\le t$ gives the upper bound $c_\ell/\ell$.

**Corollary 2.** For all $p<1$ sufficiently close to one,

$$
\rho_{\mathbb F_{23}}(p)>\rho_{\mathbb F_{19}}(p)>
\rho_{\mathbb F_{17}}(p).
$$

**Proof.** The [integer certificate](../experiments/P049_endpoint_bounds.py) bounds $A_{\mathbb F}/(6/\pi^2)$ by summing the first $10^6$ terms with directed integer rounding at scale $10^{20}$. The remaining tail is at most $2(c_{10^6}/(6/\pi^2))/(10^6+1)$. The certified intervals, with endpoints divided by $10^{20}$, are

| Characteristic | Lower numerator | Upper numerator |
|---:|---:|---:|
| 17 | 85662207413153770872 | 85662220782575760746 |
| 19 | 85662183172625560696 | 85662196542047550570 |
| 23 | 85662107525244501201 | 85662120894666491075 |

Hence $A_{\mathbb F_{23}}<A_{\mathbb F_{19}}<A_{\mathbb F_{17}}$. The first-order expansion proves the assertion. No general ordering or nonmonotonicity among positive characteristics is asserted. $\square$

## 5. The dilute endpoint

Put

$$
\delta=1-\frac{1+\log\log2}{\log2}.
$$

**Theorem 4.** Uniformly over fields $\mathbb F$, as $p\downarrow0$,

$$
\rho_{\mathbb F}(p)\ll
\frac{p}{(\log(1/p))^{\delta/2}(\log\log(1/p))^{3/4}}.
$$

Furthermore, with $\gamma$ denoting Euler's constant,

$$
\liminf_{p\downarrow0}\ \inf_{\mathbb F}
\frac{\rho_{\mathbb F}(p)\log(1/p)}p\ge e^{-\gamma}.
$$

In particular $\rho_{\mathbb F}'(0+)=0$ for every field.

**Proof of the upper bound.** Let $C_K$ denote the divisor truncation of the coprimality matrix from Theorem 1, with divisor terms $d\le n/K$ omitted. Its rank differs from that of the original matrix by at most $n/K$, also after restriction to any subset.

Take real parameters $T,L,y>1$ and integer $K\ge2$ such that $K/(TL)>y$. Exclude from $[n]$ all integers $i\le n/T$, all integers having no prime factor at most $L$, and all integers having a divisor in $(y,K]$. Write $E$ for this deterministic set of excluded integers. We show that the principal submatrix of $C_K$ on the remaining indices has zero diagonal and at most $2ny$ potentially nonzero ordered off-diagonal entries.

For a remaining $i$, choose a prime $\ell\le L$ dividing $i$. Pair its squarefree divisors $d$ not divisible by $\ell$ with $\ell d$. Their Mobius values are opposite. The pair cancels in the diagonal sum unless $d\le n/K<\ell d$. In that case $j=i/(\ell d)$ is an integer divisor of $i$ satisfying

$$
y<K/(TL)<Ki/(n\ell)\le j<Ki/n\le K,
$$

a contradiction. Thus the diagonal is zero in every characteristic.

If an off-diagonal entry at remaining indices $i,i'$ is nonzero, at least one common divisor $d>n/K$ has a nonzero Mobius term. Write $i=da$ and $i'=db$. Since $a,b<K$ and neither index has a divisor in $(y,K]$, both $a,b\le y$. Counting all such ordered pairs, even with multiplicity, gives the upper bound

$$
\sum_{1\le a,b\le y}\left\lfloor\frac{n}{\max(a,b)}\right\rfloor
\le 2ny.
$$

After Bernoulli sampling the expected number of these off-diagonal entries is at most $2p^2ny$. Rank is at most the number of nonzero entries. Adding the excluded sampled indices back changes rank by at most two per index. The expected normalized full rank is therefore at most

$$
\frac1K+2p\,\frac{|E|}{n}+2p^2y.
$$

Let $s=\log(1/p)$ and, for sufficiently small $p$, choose

$$
T=s^{\delta/2}(\log s)^{3/4},\quad
L=\lceil e^T\rceil,\quad K=\lceil T/p\rceil,\quad y=\frac1{2pL}.
$$

These choices satisfy all the required inequalities and $y\to\infty$. The normalized count of integers having no prime factor at most $L$ tends, for fixed $p$, to $\prod_{\ell\le L}(1-1/\ell)$ with the product over primes. Mertens' product theorem bounds this by $O(1/T)$.

For the divisor condition use Ford's short multiplicative interval estimate [5]: for $3\le z\le\sqrt n$,

$$
\#\{i\le n:\exists j\mid i,\ z<j\le2z\}
\ll \frac{n}{(\log z)^\delta(\log\log z)^{3/2}}.
$$

Cover $(y,K]$ by $O(1+\log(K/y))=O(T)$ dyadic intervals. For fixed $p$, all their lower endpoints lie below $\sqrt n$ for sufficiently large $n$. As $p\downarrow0$, their logarithms are comparable to $s$, since $\log L=O(T)=o(s)$. Hence

$$
\limsup_{n\to\infty}\frac{|E|}{n}
\ll \frac1T+\frac{T}{s^\delta(\log s)^{3/2}}
\ll\frac1T.
$$

Also $1/K\le p/T$ and $p^2y=p/(2L)\ll p/T$. Taking the limit in $n$ gives the upper bound, with an absolute constant independent of the field.

**Proof of the lower bound.** Restrict the truncated matrix to the squarefree integers $r>n/K$ with no prime factor at most $K$. If $r\ne r'$ are two such integers, they cannot share a divisor $d>n/K$: the quotients $r/d,r'/d<K$ must both be one. Each such $r$ has exactly one divisor exceeding $n/K$, namely $r$ itself. Thus this principal submatrix is diagonal, with diagonal entries $\mu(r)$, all nonzero in every field. The expected rank of its sampled submatrix is $p$ times the number of such integers. The stronger squarefree truncation error from Section 2 gives, after taking the limit in $n$,

$$
\rho_{\mathbb F}(p)\ge
p(1-1/K)c_K-\frac6{\pi^2K}.
$$

By Mertens' product theorem,

$$
c_K=\prod_{\ell\le K}(1-\ell^{-1})
\prod_{\ell>K}(1-\ell^{-2})
\sim\frac{e^{-\gamma}}{\log K},
$$

where both products range over primes. Take $K=\lceil p^{-1}(\log(1/p))^2\rceil$. Then $\log K\sim\log(1/p)$ and the truncation error is $o(p/\log(1/p))$. This gives the stated uniform lower bound. $\square$

Since the expected number of retained indices is $pn$, the theorem shows that in the iterated limit (first $n\to\infty$, then $p\downarrow0$), the normalized rank per retained index tends to zero. The estimates do not determine its exact decay rate or the order of the differences between fields in this regime. The rank function is not concave on $[0,1]$: concavity and its endpoint values would imply $\rho_{\mathbb F}(p)\ge6p/\pi^2$, contrary to Theorem 4.

### Refined dilute upper bound

**Theorem 5.** Put $s=\log(1/p)$ and let $\delta$ be as in Theorem 4. Uniformly over fields, as $p\downarrow0$,

$$
\rho_{\mathbb F}(p)\ll
\frac{p}{s^\delta(\log s)^{3/2-\delta}}.
$$

**Proof.** Set $T=s^\delta(\log s)^{3/2-\delta}$, $K=\lceil T/p\rceil$, $y=1/(pT)$ and $L=\lceil e^T\rceil$. All parameters are fixed when taking the limit in $n$. Use the truncated matrix $C_K$ of Theorem 4. We estimate separately its diagonal support and its off-diagonal support.

Let $E_0$ contain the integers $i\le n/T$, the integers with no prime factor at most $L$, and the integers divisible by some prime power $r^k>\sqrt K$ with $r\le L$. By Mertens' product theorem and the union bound,

$$
\limsup_{n\to\infty}|E_0|/n
\ll 1/T+L/\sqrt K\ll 1/T.
$$

For the prime-power bound, use only the smallest power of each prime $r\le L$ exceeding $\sqrt K$; for the last inequality use $T=o(s)$.

Consider an integer $i\notin E_0$ whose truncated diagonal is nonzero in the field. Write $i=r^k m$, where $r$ is its least prime factor and $r^k$ is its exact $r$-part. Then $r\le L$, $r^k\le\sqrt K$, and $m$ has no prime factor at most $r$. Pair squarefree divisors of $i$ not divisible by $r$ with their multiples by $r$. If every pair cancels across the truncation, the diagonal is zero. Thus there is a squarefree divisor $d$ of $m$ with $d\le n/K<rd$. The divisor $h=m/d$ of $m$ satisfies

$$
\frac{Ki}{nr^k}\le h<\frac{Ki}{nr^{k-1}}.
$$

Partition the possible $i$ into intervals $(n/2^{j+1},n/2^j]$, with integers $j\ge0$ and $2^j<T$. For each fixed $r,k,j$, the integer $m$ is at most $X=n/(2^jr^k)$ and has a divisor in

$$
\left(\frac{K}{2^{j+1}r^k},\frac{K}{2^jr^{k-1}}\right].
$$

Cover this interval by $O(1+\log r)$ dyadic intervals $(z,2z]$. Each such lower endpoint satisfies $\sqrt K/(2T)\le z\le 2K$, so $\log z\asymp s$ and $\log\log z\asymp\log s$. For sufficiently large $n$ (with $p$ fixed), all satisfy $z\le\sqrt X$.

We use Ford's rough-integer divisor-interval estimate [6, Theorem 1(ii) and Remark 1]. Write $\mathcal R_r$ for the integers with no prime factor at most $r$, and $\beta=\log\log r/\log\log z$. For $r\ge5$, the hypotheses hold for sufficiently small $p$: $4\le r\le z/8$ and

$$
0<\beta\le\delta+o(1)<1-1/\log 4.
$$

In particular $\beta$ is separated from the upper endpoint by an absolute positive constant. With $H(X,z,2z;\mathcal R_r)$ counting the integers in $\mathcal R_r$ at most $X$ with a divisor in $(z,2z]$, that estimate gives

$$
H(X,z,2z;\mathcal R_r)
\ll
\frac{X\log\log r}{(\log\log z)^{3/2}}
(\log z)^{-\delta+\log(1-\beta)/\log2}.
$$

The inequality $\log(1-\beta)\le-\beta$ consequently gives

$$
H(X,z,2z;\mathcal R_r)
\ll \frac{X}{s^\delta(\log s)^{3/2}}\,w(r),
\qquad
w(r)=\frac{\log\log r}{(\log r)^{1/\log2}}.
$$

For $r=2,3$, the same bound with $w(r)=1$ follows from the unrestricted estimate [5, Theorem 1(v)].

Summing over the covering intervals and then over $j,k,r$, the number of nonzero diagonal positions outside $E_0$ is at most

$$
\frac{Cn}{s^\delta(\log s)^{3/2}}
\sum_{r\ {\rm prime}}\frac{(1+\log r)w(r)}{r-1}.
$$

Here we used $\sum_{j\ge0}2^{-j}=2$ and $\sum_{k\ge1}r^{-k}=1/(r-1)$. The prime sum converges: on the range $e^h\le r<e^{h+1}$, the prime number theorem bounds its contribution by $O((\log h)/h^{1/\log2})$ for $h\ge2$, and $1/\log2>1$. The count is therefore $O(n/(s^\delta(\log s)^{3/2}))$ uniformly in the field.

For the off-diagonal entries, additionally exclude the integers with a divisor in $(y,K]$. By Ford's full interval estimate [5, Theorem 1(v)], for $2y\le K\le y^2$ and $y\le\sqrt n$, their normalized count is

$$
\ll u^\delta(\log(2/u))^{-3/2},
\qquad u=\frac{\log(K/y)}{\log y}.
$$

Our choice gives $u\asymp(\log s)/s$, hence the bound is $O(1/T)$. Let $E$ be the union of these excluded indices, $E_0$, and the diagonal support outside $E_0$. The preceding estimates show

$$
\limsup_{n\to\infty}|E|/n\ll 1/T.
$$

On the complement of $E$, the diagonal vanishes. Any nonzero off-diagonal entry requires a common divisor $d>n/K$ and quotients $a=i/d$, $b=i'/d$ with $a,b\le y$, since neither index has a divisor in $(y,K]$. As in Theorem 4, there are at most $2ny$ such ordered pairs. Sampling and restoring the excluded indices yields

$$
\frac{\mathbb E[\mathrm{rank}\,C(S_n)]}{n}
\le \frac1K+2p|E|/n+2p^2y.
$$

Both $1/K$ and $p^2y$ are at most $p/T$. Taking the limit in $n$ completes the proof. $\square$

Together with the lower bound of Theorem 4 this gives, for sufficiently small $p$,

$$
\frac{(e^{-\gamma}-o(1))p}{\log(1/p)}
\le \rho_{\mathbb F}(p)
\ll
\frac{p}{(\log(1/p))^\delta
(\log\log(1/p))^{3/2-\delta}}.
$$

The exponent in the upper bound is obtained using divisor-support estimates and does not establish the sharp order of the rank density.

### A multiscale lower bound

**Lemma.** Let $A$ be a positive integer, and retain each member of $[A]$ independently with probability $p$. Put $m=pA$. There are absolute constants $m_0,c>0$ such that, whenever $m_0\le m\le A^{1/5}$,

$$
\mathbb E[\mathrm{rank}_{\mathbb F} C(S_A)]\ge c\frac{m}{\log m}
$$

over every field.

**Proof.** Set $y=m^2$ and $D=\lfloor a m/\log m\rfloor$, where $a>0$ is a sufficiently small absolute constant. For each squarefree integer $d\le D$, consider the family

$$
U_d=\{db\le A:b\text{ has no prime factor at most }y\}.
$$

For large enough $m_0$, all prime factors of $d$ are at most $y$. The families $U_d$ are pairwise disjoint, since the part of any member supported on primes at most $y$ is exactly $d$.

The classical uniform estimate for rough integers, $\Phi(X,y)\gg X/\log y$ for $2\le y\le\sqrt X$, follows from Buchstab's formula (see [7, equation (1.3)]). Here $A\ge m^5$ and $d\le D\le m$, so $A/d\ge m^4=y^2$. Consequently

$$
p|U_d|\gg\frac{pA}{d\log y}\gg\frac1a.
$$

Choose $a$ sufficiently small that the probability that $U_d$ contains no retained member is at most $1/4$, uniformly for all $d\le D$. Choose one retained representative from every occupied family. Let $J$ be the set of occupied squarefree labels, and let $N_D$ be the number of squarefree integers at most $D$.

The coprimality matrix on all squarefree labels at most $D$ has rank $N_D$ over every field, by the divisibility factorization. Removing the absent labels costs at most two ranks per label, so

$$
\mathbb E[\mathrm{rank}_{\mathbb F} C(J)]
\ge N_D-2\mathbb E[N_D-|J|]\ge N_D/2.
$$

For distinct representatives $db,ec$, their coprimality indicator agrees with that of $d,e$ unless the representatives share a prime greater than $y$. Indeed no prime of $b,c$ divides $d$ or $e$. The expected number of unordered pairs of distinct retained integers in $[A]$ sharing a prime greater than $y$ is at most

$$
p^2\sum_{\substack{r>y\\r\ {\rm prime}}}
\binom{\lfloor A/r\rfloor}{2}
\le\frac{m^2}{2}\sum_{j>y}\frac1{j^2}
=O(1).
$$

Changing one symmetric pair of matrix entries costs at most two ranks. On the diagonal, only the representative of label $1$ can differ from its label, so this costs at most one further rank. The principal submatrix on the chosen representatives therefore has expected rank at least $N_D/2-O(1)$. Since $N_D\sim 6D/\pi^2$, increasing $m_0$ if necessary proves the lemma. $\square$

**Theorem 6.** Uniformly over all fields $\mathbb F$, as $p\downarrow0$,

$$
\rho_{\mathbb F}(p)\gg
\frac{p\log\log(1/p)}{\log(1/p)}.
$$

In particular the estimate $\rho_{\mathbb F}(p)=O(p/\log(1/p))$ is false over every field.

**Proof.** Let $s=\log(1/p)$ and $K=\lceil p^{-5/4}\rceil$. By the block formula of Section 2, the rank density is at least

$$
c_K\int_{1/K}^1 h_{K,\mu}(x;p)\,dx
-\frac6{\pi^2 K}.
$$

When $x>1/K$, all integers at most $A=\lfloor1/x\rfloor$ are $K$-smooth and $Kx>1$. Thus the block $B_{K,\mu}(x)$ is exactly the ordinary coprimality matrix on $[A]$, and the integrand is its expected rank after Bernoulli sampling.

Restrict the integral to

$$
p^{5/4}<x<\frac{p}{2m_0}.
$$

For sufficiently small $p$ this interval is nonempty and lies above $1/K$. On it $A\le p^{-5/4}$, so $m=pA\le A^{1/5}$, and $m\ge p/(2x)\ge m_0$. Also $\log m\le\log(p/x)$. The lemma yields

$$
h_{K,\mu}(x;p)\gg
\frac{p}{x\log(p/x)}.
$$

The integral of the last expression over this range is

$$
p\left(\log(s/4)-\log\log(2m_0)\right)
\sim p\log s.
$$

By Mertens' product theorem, $c_K\sim 4e^{-\gamma}/(5s)$, and $1/K=O(p^{5/4})=o(p\log s/s)$. Substitution proves the claim. $\square$

The combined dilute estimates are now

$$
\frac{p\log s}{s}\ll\rho_{\mathbb F}(p)
\ll\frac{p}{s^\delta(\log s)^{3/2-\delta}},
\qquad s=\log(1/p).
$$

Both implicit constants can be chosen independently of the field. The estimates do not determine the sharp asymptotic order or whether the leading order depends on characteristic. In particular the lower bound arises from rank inside full-coprimality blocks across a growing range of sizes, not merely the isolated diagonal entries used in Theorem 4.

## 6. Prior work and scope

The divisibility factorization is classical; see Smith's determinant work and the arithmetic-matrix literature. Hilberdink's primewise tensor product theory gives a related decomposition of infinite multiplicative matrices [1]. The truncation here controls normalized rank on Bernoulli principal subsets, not the spectrum of an infinite tensor product. The characteristic dependence contrasts with the field-independent limit in the sparse symmetric Erdős–Rényi model studied by van der Hofstad, Müller and Zhu [2]. These comparisons do not certify historical priority for the present results.

Theorems 1–6 are internal analytical proofs, without independent peer review or formal certification. The effective approximation answers P049's convergence and characterization question; a simpler closed formula for the full rank function and interior regularity are not asserted. The endpoint expansion uses the classical complementary-nullity identity and identifies its arithmetic first-order coefficient. The dilute bound combines the same rank truncation with the established divisor-interval estimate of Ford; the constant in that estimate is not a proved sharp exponent for the rank function.

## References

1. T. Hilberdink, [Matrices with multiplicative entries are tensor products](https://doi.org/10.1016/j.laa.2017.06.037), *Linear Algebra Appl.* **532** (2017), 179–197.
2. R. van der Hofstad, N. Müller and H. Zhu, [The rank of sparse symmetric matrices over arbitrary fields](https://doi.org/10.1002/rsa.21258), *Random Structures Algorithms*, [arXiv:2301.12978](https://arxiv.org/abs/2301.12978).
3. G. Strang and T. Nguyen, [The interplay of ranks of submatrices](https://doi.org/10.1137/S0036144503434381), *SIAM Review* **46** (2004), 637–646.
4. NIST Digital Library of Mathematical Functions, [§25.10, Zeros of the Riemann zeta function](https://dlmf.nist.gov/25.10).
5. K. Ford, [The distribution of integers with a divisor in a given interval](https://annals.math.princeton.edu/2008/168-2/p01), *Ann. of Math.* (2) **168** (2008), 367–433.
6. K. Ford, [Rough integers with a divisor in a given interval](https://doi.org/10.1017/S1446788719000442), *J. Aust. Math. Soc.* **111** (2021), 17–36.
7. K. Fan (Steve), [Numerically explicit estimates for the distribution of rough numbers](https://doi.org/10.1016/j.jnt.2024.01.008), *J. Number Theory* **260** (2024), 120–150; [arXiv:2306.03347](https://arxiv.org/abs/2306.03347).

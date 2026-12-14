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

## 4. Prior work and scope

The divisibility factorization is classical; see Smith's determinant work and the arithmetic-matrix literature. Hilberdink's primewise tensor product theory gives a related decomposition of infinite multiplicative matrices [1]. The truncation here controls normalized rank on Bernoulli principal subsets, not the spectrum of an infinite tensor product. The characteristic dependence contrasts with the field-independent limit in the sparse symmetric Erdős–Rényi model studied by van der Hofstad, Müller and Zhu [2]. These comparisons do not certify historical priority for the present results.

Theorems 1–2 are internal analytical proofs, without independent peer review or formal certification. The effective approximation answers P049's convergence and characterization question; a simpler closed formula for the rank function and its finer regularity are not asserted.

## References

1. T. Hilberdink, [Matrices with multiplicative entries are tensor products](https://doi.org/10.1016/j.laa.2017.06.037), *Linear Algebra Appl.* **532** (2017), 179–197.
2. R. van der Hofstad, N. Müller and H. Zhu, [The rank of sparse symmetric matrices over arbitrary fields](https://doi.org/10.1002/rsa.21258), *Random Structures Algorithms*, [arXiv:2301.12978](https://arxiv.org/abs/2301.12978).

# P052 — The critical exponent of prime-sum dynamics

<!-- DOSSIER-SUMMARY -->
> **Research question:** For G_alpha(p) = P+(p + Q(p^alpha)), where Q(x) is the least prime strictly greater than x, determine the infimum of positive alpha admitting an unbounded orbit. In particular, does G_2 admit one?  
> **Formulation:** candidate. **Novelty:** unverified; related to greatest-prime-factor recurrences and prime-based Collatz variants.  
> **Verified/known progress:** All orbits are eventually periodic for 0<alpha≤1; every open subinterval of (9,infinity) contains a compact null set of Hausdorff dimension one of divergent parameters with a common starting prime, giving 1≤alpha_*≤9 (internal proof).  
> **Finite evidence:** Analytical proofs using short-interval Bombieri–Vinogradov, Brun–Titchmarsh and a mass distribution argument; no independent review; square-scale divergence unresolved.  
> **Symbolic prize:** —  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Problem

Let $P^-(n)$ and $P^+(n)$ be the least and greatest prime factors of $n\ge2$. Let $Q(x)$ denote the least prime strictly greater than $x$. For $\alpha>0$, define

$$
G_\alpha(p)=P^+(p+Q(p^\alpha)),\qquad p\in\mathbb P.
$$

Determine

$$
\alpha_*=\inf\{\alpha>0:\exists p\in\mathbb P,\ G_\alpha^j(p)\to\infty\}.
$$

In particular, does $G_2$ have a divergent orbit? Is the set of divergent parameters an interval, possibly excluding its left endpoint?

The prime map is the first-return map on primes for the integer iteration that sends a prime $n$ to $n+Q(n^\alpha)$ and a composite $n$ to $n/P^-(n)$. For a deterministic map on the primes, an unbounded orbit has no repeated vertex and therefore tends to infinity.

## Established bounds (internal proof)

**Theorem.** Every orbit is eventually periodic for $0<\alpha\le1$. Every open subinterval of $(9,\infty)$ contains uncountably many parameters admitting an orbit $(p_j)$ with $p_{j+1}>p_j^{8/3}$. Consequently $1\le\alpha_*\le9$.

The first assertion follows directly from the prime number theorem for $0<\alpha<1$: for sufficiently large odd $p$, the second summand is odd and less than $p$, so $G_\alpha(p)<p$. For $\alpha=1$ the midpoint of consecutive odd primes is composite, and Bertrand's postulate gives $G_1(p)<3p/4$ for $p>3$. A finite initial set has a finite set of images; hence eventual decrease outside that set implies boundedness.

### Uniform large-factor lemma

Put $\theta=0.624$, $\sigma=0.123$, $\delta=0.297$, and $H=x^\theta$. Uniformly for prime shifts $s<x$, there are $\gg H/\log x$ primes $q\in(x,x+H]$ with $P^+(q+s)>x^\delta$.

**Proof.** The short-interval Bombieri–Vinogradov theorem of Perelli, Pintz and Salerno [1, pp. 529–530, equation (2) and theorem] applies since $\theta>3/5$ and $\sigma<\theta-1/2$. In terms of prime counts, it gives, for every fixed $C>0$,

$$
\sum_{d\le x^\sigma}\max_{(a,d)=1}
\left|\#\{x<q\le x+H:q\in\mathbb P,\ q\equiv a\bmod d\}
-\frac{H}{\varphi(d)\log x}\right|
=o(H/\log x)
$$

after weighting the von Mangoldt estimate by $1/\log x$; more precisely the sum is $O_C(H/(\log x)^C)$, since $\log q=\log x+O(H/x)$ and prime powers above the first have total contribution $O(x^{1/2+\sigma}\log^2 x)$ in the sum of progression errors. For the logarithm replacement the total main terms are $O(H)$ times at most a power of $\log x$, and $H/x$ is power-saving. In particular the prime count in the interval is asymptotic to $H/\log x$.

Let $N_d$ count these primes satisfying $d\mid q+s$. For powers of $s$, $N_d=0$ since $q>x>s$. Write

$$
S=\sum_{x<q\le x+H,\ q\in\mathbb P}
\ \sum_{\substack{r^k\mid q+s\\r\in\mathbb P,\ r\le x^\delta}}\log r.
$$

The contribution from $r^k\le x^\sigma$ is at most $(\sigma+o(1))H$: apply the progression estimate with weight $\log r$, using $\sum_{r\le y}\log r/(r-1)=\log y+O(1)$ and $\sum_r\sum_{k\ge2}\log r/\varphi(r^k)<\infty$.

For $x^\sigma<r\le x^\delta$ and $k=1$, Brun–Titchmarsh gives

$$
N_r\le \frac{2H}{(r-1)\log(H/r)}.
$$

Partial summation and the prime number theorem bound the corresponding contribution by

$$
(2+o(1))H\int_\sigma^\delta\frac{du}{\theta-u}.
$$

The remaining powers $r^k>x^\sigma$, $k\ge2$, contribute $o(H)$. Indeed $N_{r^k}\le H/r^k+1$; the sum of reciprocals of such powers is $O(x^{-\sigma/2}\log x)$ (sum the tails over integers $r$ for each $k$), and the number of powers up to $3x$ is $O(\sqrt x\log x)$. Multiplying both bounds by $\log(3x)$ still gives $o(H)$.

Thus

$$
S\le \left(\sigma+2\log\frac{\theta-\sigma}{\theta-\delta}+o(1)\right)H<0.98H
$$

for sufficiently large $x$. On the other hand the sum of $\log(q+s)$ over the interval primes is $(1+o(1))H$. The missing contribution comes from primes with $P^+(q+s)>x^\delta$, each of which contributes at most $\log(3x)$. There must be $\gg H/\log x$ such primes, uniformly in $s$. $\square$

### Fixed-parameter divergence

Let $\gamma=8/3$. Inside any given open subinterval of $(9,\infty)$ choose a closed interval $[A,B]$ with $9<A<B$ so close that

$$
1-\frac{B}{\gamma A}>\theta,\qquad A\delta>\gamma.
$$

The strict inequalities are possible since $1-1/\gamma=0.625>\theta$ and $9\delta=2.673>\gamma$.

Fix a sufficiently small constant $c>0$. Suppose $p$ is a sufficiently large prime and $I=[a,b]\subset[A,B]$ has width at least $c/(p^{B/\gamma}\log p)$. The interval $(p^a+2,p^b)$ has length exceeding $x^\theta$ for $x=p^a+2$, since

$$
p^b-p^a\ge c p^{a-B/\gamma}.
$$

Apply the large-factor lemma with $s=p$. There are many distinct primes $q\in(x,x+x^\theta]$ with $p'=P^+(p+q)>x^\delta>p^\gamma$. For each such $q$ retain the closed interval

$$
J_q=\left[\frac{\log(q-1)}{\log p},\
\frac{\log(q-1/2)}{\log p}\right]\subset I.
$$

For every $\alpha\in J_q$, $Q(p^\alpha)=q$, so $G_\alpha(p)=p'$. Moreover

$$
|J_q|\ge\frac{c}{p^B\log p}\ge
\frac{c}{(p')^{B/\gamma}\log p'}.
$$

The first inequality follows from the mean-value theorem and $q<p^B$ upon choosing $c\le1/2$. The second follows from $p'>p^\gamma$. The lemma can therefore be repeated with $(p',J_q)$, using the same constants. Start with $[A,B]$ and sufficiently large $p_0$. Retain two disjoint intervals $J_q$ at every stage, which is possible by the lemma. Each infinite binary choice determines a point of the nested closed intervals (their widths tend to zero), and distinct choices determine distinct points. At each such parameter the same fixed map has the prescribed orbit with $p_{j+1}>p_j^\gamma$. This proves the theorem. $\square$

## Hausdorff dimension of divergent parameters

**Theorem.** Let $U$ be any nonempty open subinterval of $(9,\infty)$. There exist a prime $p_0$ and a compact set $K\subset U$ of Lebesgue measure zero and Hausdorff dimension one such that, for every $\alpha\in K$, the orbit from $p_0$ satisfies

$$
p_{j+1}>p_j^{8/3}\qquad(j\ge0).
$$

In particular the divergent parameter set has Hausdorff dimension one in every such interval.

**Proof.** Use the constants $\theta,\delta,\gamma,A,B,c$ from the preceding construction, with $[A,B]\subset U$. Choose a sufficiently large prime $p_0$ and an initial closed interval $I_0\subset[A,B]$ of length $1/\log p_0$. In addition to the lower width condition of the preceding construction, impose

$$
\frac{c}{p^{B/\gamma}\log p}\le |I|\le\frac1{\log p}
$$

on each interval $I=[a,b]$ labelled by its current prime $p$. The initial interval satisfies both conditions.

Put $x=p^a$, $h=(x\log p)^{-1}$ and $L=p^b-p^a$. Uniformly over admissible intervals,

$$
L\asymp x|I|\log p=|I|/h,\qquad
L/x^\theta\longrightarrow\infty
$$

as $p\to\infty$. The first assertion follows from $(b-a)\log p\le1$; the second follows from the lower width condition and $1-B/(\gamma A)>\theta$.

In the middle half of $(p^a,p^b)$, place disjoint successive intervals $(t,t+t^\theta]$, leaving a terminal remainder of length $O(x^\theta)$. Here $t\asymp x$. Their number is $\gg L/x^\theta$. The uniform large-factor lemma, with shift $p$, supplies at least $c_1 L/\log x$ distinct primes $q$ in these intervals with $P^+(p+q)>x^\delta$.

Retain the intervals $J_q$ of the preceding construction for all these primes. Each is contained in $I$, has length comparable to $h$, and is separated from every other retained interval by a gap of at least $c_2 h$, by the mean-value theorem and the separation of distinct integers. The number $N(I)$ of children therefore satisfies

$$
N(I)\gg \frac{|I|}{h\log p}.
$$

All constants may depend on $A,B$ but are independent of the vertex. Each child is labelled by $p'=P^+(p+q)$, where

$$
p^\gamma<p'\le p^{B+1}.
$$

The lower width condition is inherited as before. The upper condition follows from $|J_q|\ll p^{-A}/\log p$ and $\log p'\le(B+1)\log p$. Thus the construction continues at every vertex. The limit set $K$ is compact, and each of its parameters has the stated orbit from the common prime $p_0$.

Give each child an equal fraction of its parent's mass, starting with mass one on $I_0$. This defines a Borel probability measure $\mu$ supported on $K$. For every child $J$ of $I$,

$$
\frac{\mu(J)}{|J|}\le C\log p\,\frac{\mu(I)}{|I|}.
$$

Along a branch write $p_i$ for the successive prime labels and $I_i$ for the successive intervals. The inequalities on $p'$ give

$$
\gamma^i\log p_0\le \log p_i\le(B+1)^i\log p_0.
$$

Iteration of the density inequality consequently yields

$$
\mu(I_n)\le |I_n|\exp(O((n+1)^2)).
$$

The interval length satisfies $|I_n|\ll p_{n-1}^{-A}/\log p_{n-1}$ for $n\ge1$, and hence $\log(1/|I_n|)\gg\gamma^{n-1}$, uniformly over branches. For each $0<t<1$ it follows that

$$
\mu(I)\le C_t|I|^t
$$

for every construction interval, including $I_0$ after adjusting the constant. Also $\log p\ll1+\log(1/|I|)$ for every noninitial interval labelled by $p$, using the upper growth inequality and the same upper bound on the interval length.

Fix $0<s<t<1$. Let $V$ be an arbitrary interval of positive length $r$. If $V\cap K$ contains at most one point, it has zero mass because the preceding bound implies that $\mu$ has no atoms. Otherwise follow the unique construction interval containing all of $V\cap K$ until the first interval $I$ for which at least two children meet $V\cap K$. Such an interval exists since diameters tend uniformly to zero. The separation of its children gives $r\gg h$, and at most $O(r/h)$ children can meet $V$. Their masses are all equal. Consequently

$$
\mu(V)\le \mu(I)\min\left(1,\frac{C r\log p}{|I|}\right)
\le C^s r^s\frac{\mu(I)(\log p)^s}{|I|^s}.
$$

The last factor is bounded uniformly: for noninitial intervals use $\mu(I)\le C_t|I|^t$ and $\log p\ll1+\log(1/|I|)$, and for the initial interval it is a fixed constant. Thus $\mu(V)\ll_s r^s$. The mass distribution principle implies $\dim_{\mathrm H}K\ge s$. Letting $s$ tend to one establishes $\dim_{\mathrm H}K=1$.

Finally, each child $J_q$ lies in

$$
\left[\frac{\log(q-1)}{\log p},\frac{\log q}{\log p}\right]\subset I.
$$

These larger intervals have disjoint interiors. The ratio of the length of $J_q$ to the length of its larger interval is at most $q/(2(q-1))\le3/4$ by the mean-value theorem. The total length retained at each stage is therefore at most three quarters of the previous total length. Hence $K$ has Lebesgue measure zero. $\square$

The theorem concerns a compact subset of the divergent parameter set; it does not establish that the entire divergent parameter set is null or that it has positive Lebesgue measure. No prescribed rational exponent is resolved.

## Square-scale case

The question at $\alpha=2$ is unresolved. There are no fixed points for $\alpha\ge1$, since $Q(p^\alpha)>p$ and $p$ cannot divide its sum with a distinct prime. The first prime states of the square-scale orbit from $2$ are

$$
2,\ 7,\ 5,\ 17,\ 31,\ 499,\ 239,\ 5737,\ 8229737,\
22636557259,\ 53535899,\ 163421857411,\
148781576443,\ 1246605413,\ 562763.
$$

These transitions were checked by integer factorization and next-prime computation; they show both very large excursions and contractions. They do not prove divergence.

## Prior work and scope

Greatest-prime-factor recurrences and related Collatz-type maps have established predecessors [2,3]. The study of large prime factors of shifted primes is also classical [4]. The specific power-separated prime-sum map and its parameter question have not been identified in this targeted comparison; historical priority is unverified. The internal proof above is not an independently reviewed result. The bound 9 is a sufficient value, not a sharp threshold. In particular it gives no conclusion for any prescribed rational parameter and does not determine the Lebesgue measure of the entire divergent set.

## References

1. A. Perelli, J. Pintz and S. Salerno, [Bombieri's theorem in short intervals](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0/), *Ann. Scuola Norm. Sup. Pisa Cl. Sci.* (4) **11** (1984), 529–539.
2. G. Back and M. Caragiu, [The greatest prime factor and recurrent sequences](https://doi.org/10.1080/00150517.2010.12428090), *Fibonacci Quart.* **48** (2010).
3. [OEIS A266551](https://oeis.org/A266551), image under the 3p+1 map.
4. J. Wu, [On values taken by the largest prime factor of shifted primes](https://doi.org/10.1017/S144678871800023X), *J. Aust. Math. Soc.* **107** (2019), 133–144.

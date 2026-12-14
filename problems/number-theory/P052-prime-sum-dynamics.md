# P052 — The critical exponent of prime-sum dynamics

<!-- DOSSIER-SUMMARY -->
> **Research question:** For G_alpha(p) = P+(p + Q(p^alpha)), where Q(x) is the least prime strictly greater than x, determine the infimum of positive alpha admitting an unbounded orbit. In particular, does G_2 admit one?  
> **Formulation:** candidate. **Novelty:** unverified; related to greatest-prime-factor recurrences and prime-based Collatz variants.  
> **Verified/known progress:** All orbits are eventually periodic for 0<alpha≤1; full-dimensional compact null sets of divergent parameters occur locally above 9, giving 1≤alpha_*≤9. Almost every parameter above 9 has positive upper prime density of starts for each fixed rapidly expanding run. Properness holds for almost every alpha>1 and rational alpha>40/19. For rational alpha>1, bounded images with power-saving gaps are eventually excluded except for explicit polynomial families at alpha=(b+1)/b, odd b≥3 (internal proofs).  
> **Finite evidence:** Analytical proofs using short-interval prime distribution, sieves, mass distribution, Ridout and the p-adic Subspace Theorem; exact finite examples; no independent review; square-scale divergence unresolved.  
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

## Metric abundance of finite expanding runs

For a set of primes, upper relative density means the limsup of its counting function divided by the prime counting function.

**Theorem.** For almost every $\alpha>9$ and each integer $L\ge1$, the set of primes $p$ for which

$$
G_\alpha^{j+1}(p)>(G_\alpha^j(p))^{8/3}\qquad(0\le j<L)
$$

has positive upper relative density.

**Proof.** Fix a compact parameter interval $[A,B]\subset(9,\infty)$ sufficiently short to satisfy the strict inequalities in the fixed-parameter construction, and use its constants $\gamma=8/3,\theta,\delta$. The following refinement of the large-factor lemma is needed. For any fixed $\theta\in(3/5,1)$ and any uniform family of $\gg x^\theta/\log x$ primes in $(x,x+x^\theta]$, a positive proportion in this order of magnitude have preceding prime gap at least $\eta\log x$, where $\eta>0$ depends only on the implicit lower bound and $\theta$.

Indeed the dimension-two Selberg upper-bound sieve (see [5]) gives, uniformly for positive integers $d\le \eta\log x$, the bound

$$
\#\{q\in(x,x+H]:q,q-d\in\mathbb P\}
\ll_\theta \frac{H}{(\log x)^2}
\prod_{\substack{r\mid d\\r>2,\ r\in\mathbb P}}\frac{r-1}{r-2},
\qquad H=x^\theta.
$$

Odd shifts contribute zero for sufficiently large $x$. The short-interval form follows by applying the sieve to the interval of $H$ integers, with each squarefree modulus having an error at most the number of forbidden residue classes, and taking a fixed sufficiently small power of $H$ as sieve level. The displayed product has bounded mean over $1\le d\le D$: expand it as a sum over squarefree divisors with coefficients $\prod_{r\mid k}1/(r-2)$ and use the convergent Euler product $\prod_{r>2}(1+1/(r(r-2)))$. Hence at most $O_\theta(\eta H/\log x)$ primes in the interval have a preceding gap less than $\eta\log x$. Choosing $\eta$ small proves the refinement.

Use the admissible intervals $I=[a,b]$ labelled by a prime $p$ from the dimension proof, with $c/(p^{B/\gamma}\log p)\le |I|\le1/\log p$. Write $x=p^a$, $M=p^b-p^a$. In the middle half of this range, tile by disjoint short intervals of length comparable to $x^\theta$ as before. The large-factor lemma and its refinement give $\gg M/\log x$ distinct primes $q$ with $P^+(p+q)>p^\gamma$ and preceding gap at least $\eta_0\log x$ for a fixed $\eta_0>0$ (decrease $\eta_0$ if necessary). Retain, for each, the closed interval

$$
J_q=\left[\frac{\log(q-\eta_0\log x)}{\log p},
\frac{\log(q-\tfrac12\eta_0\log x)}{\log p}\right].
$$

These intervals lie in $I$, have disjoint interiors, and force the same prime transition throughout. Their lengths are comparable to $1/x$. Since $M\asymp x|I|\log p$ and $\log x\asymp\log p$, their total length is at least $\kappa|I|$ for a constant $\kappa>0$ depending on $[A,B]$ but independent of the vertex. The lower width condition for the next prime follows from $|J_q|\gg1/x$ and $p'>p^\gamma$, as in the preceding construction. The upper width condition follows from $p'\le p^{B+1}$ and $|J_q|\ll p^{-A}$. Thus at least a fraction $\kappa^L$ of the initial interval survives $L$ stages.

For any fixed nondegenerate subinterval $J\subset[A,B]$ and sufficiently large $p$, partition $J$ into intervals of lengths between $1/(2\log p)$ and $1/\log p$. Each satisfies the initial width conditions. If $E_{p,L}$ denotes the set of parameters supporting the specified $L$ transitions from $p$, it follows that

$$
\lambda(E_{p,L}\cap J)\ge\kappa^L|J|.
$$

The sets are measurable: the first transition is piecewise constant with finitely many values on a compact parameter interval, and the same holds for any finite number of iterates. Define

$$
F_{X,L}(\alpha)=\frac1{\pi(X)}
\sum_{p\le X,\ p\in\mathbb P}\mathbf{1}_{E_{p,L}}(\alpha).
$$

Integrating over $J$, then applying the reverse Fatou inequality to the bounded functions $F_{X,L}$ along integer $X$, gives

$$
\int_J\limsup_{X\to\infty}F_{X,L}(\alpha)\,d\alpha
\ge\kappa^L|J|.
$$

The Lebesgue differentiation theorem implies $\limsup_X F_{X,L}(\alpha)\ge\kappa^L$ almost everywhere on $[A,B]$. A countable cover by such compact intervals and the countable intersection over $L$ prove the theorem. $\square$

This result does not assert that a fixed starting prime supports arbitrarily long expanding runs, or that the divergent parameter set has positive measure.

### One-step expansion and contraction near the square scale

**Proposition.** Put $\delta_0=1-\tfrac12 e^{-1/4}$. For almost every $\alpha>\delta_0^{-1}$, the set of primes $p$ with $G_\alpha(p)>p$ has positive upper relative density. For almost every $1<\alpha<2$, the set with $G_\alpha(p)<p$ has positive upper relative density. Both conclusions hold simultaneously for almost every $\delta_0^{-1}<\alpha<2$.

**Proof.** The logarithmic mass argument in the uniform large-factor lemma applies with any fixed $3/5<\theta<1$, $0<\sigma<\theta-1/2$, $\sigma<\delta<\theta$ such that

$$
\sigma+2\log\frac{\theta-\sigma}{\theta-\delta}<1.
$$

It therefore applies for $\delta$ arbitrarily close to $\delta_0$ from below, by taking $\theta$ close to one and $\sigma$ close to one half from below. Fix a compact $[A,B]$ with $A>\delta_0^{-1}$ and choose these constants with $A\delta>1$. The proof of the metric theorem for one step works unchanged: partition any fixed parameter interval into pieces of lengths comparable to $1/\log p$, tile their corresponding ranges by short intervals, and apply the preceding-gap refinement. The initial range length is comparable to $x$, so no inherited width constraint is needed. Each good transition exceeds $p^{A\delta}>p$. The same averaging and differentiation argument proves the first assertion.

For contraction, fix $1<A<B<2$ and choose $\theta<1$, $\sigma<\theta-1/2$, and exponents $u,v$ with

$$
1-1/B<u<v<\min(\sigma,1/B).
$$

This is possible since $B<2$. For $x=p^a$, $a\in[A,B]$, and $q\in(x,x+x^\theta]$, consider the condition that $q+p$ has a prime divisor $r\in(x^u,x^v]$. The prime $r$ is less than $p$, so the residue class $-p$ is reduced. The short-interval progression theorem gives

$$
\sum_{x^u<r\le x^v,\ r\in\mathbb P}
\#\{x<q\le x+x^\theta:q\in\mathbb P,\ q\equiv-p\bmod r\}
=(\log(v/u)+o(1))\frac{x^\theta}{\log x}.
$$

Each $q$ is counted at most $O(1/u)$ times. Thus there are $\gg x^\theta/\log x$ suitable primes $q$, uniformly in $p$. Since $r<p$ and $(q+p)/r\le3x^{1-u}<p$ for large $p$, every prime factor of $q+p$ is less than $p$. Apply the same preceding-gap refinement, interval partition, averaging and differentiation. Countable covers of the open parameter ranges complete the proof. $\square$

The constant $\delta_0^{-1}\approx1.6377$ is a sufficient one-step expansion bound, not a critical exponent for divergence. Neither metric assertion resolves the prescribed exponent $2$.


## Square-scale case

The question at $\alpha=2$ is unresolved. There are no fixed points for $\alpha\ge1$, since $Q(p^\alpha)>p$ and $p$ cannot divide its sum with a distinct prime. The first prime states of the square-scale orbit from $2$ are

$$
2,\ 7,\ 5,\ 17,\ 31,\ 499,\ 239,\ 5737,\ 8229737,\
22636557259,\ 53535899,\ 163421857411,\
148781576443,\ 1246605413,\ 562763.
$$

These transitions were checked by integer factorization and next-prime computation; they show both very large excursions and contractions. They do not prove divergence.

### Conditional maximal growth at fixed integer exponents

**Theorem (conditional on Schinzel's hypothesis H).** For every integer $k\ge2$ and every $L\ge1$, there exist positive even integers $c_0,\ldots,c_{L-1}$ and infinitely many starting primes $p_0$ for which the orbit of $G_k$ satisfies

$$
Q(p_j^k)=p_j^k+c_j,\qquad
p_{j+1}=\frac{p_j^k+p_j+c_j}{2}
\qquad(0\le j<L).
$$

In particular $p_{j+1}>p_j^k/2$. The offsets depend on $k,L$ but not on the starting prime. The prime number theorem and parity imply $G_k(p)\le(1/2+o(1))p^k$ for odd $p$, so the displayed growth attains the maximal leading coefficient asymptotically.

**Proof.** Set $D=1+2\sum_{i=1}^{L}k^i$ and let $M$ be $2^{L+2}$ times the product of all odd primes at most $D$. Define polynomials with integer coefficients by

$$
P_0(t)=1+2^{L+1}t,\qquad
R_j(t)=P_j(t)^k+c_j,\qquad
P_{j+1}(t)=\frac{R_j(t)+P_j(t)}2.
$$

Choose $c_j$ successively among positive multiples of $M$. Given $P_j$, both $P_j(t)^k+Mz$ and $P_j(t)^k+P_j(t)+Mz$ are irreducible in $\mathbb Q(z)[t]$: they are linear in $z$ with a nonzero constant coefficient of $z$, hence irreducible in $\mathbb Q[t,z]$, and Gauss's lemma applies. The simultaneous integer form of Hilbert irreducibility permits a positive integer specialization of $z$ at which both remain irreducible [6]. Thus all $P_j,R_j$ are irreducible over $\mathbb Q$. Inductively $P_j\equiv1\pmod{2^{L+1-j}}$ coefficientwise, so all the polynomials have integer coefficients and odd values. Their leading coefficients are powers of two, and $P_j(0)$ and $R_j(0)$ are congruent to one modulo every odd prime at most $D$. The total degree of the target list $P_0,\ldots,P_L,R_0,\ldots,R_{L-1}$ is $D$. For odd primes larger than $D$, the product is a nonzero polynomial modulo the prime with degree smaller than the prime. These observations prove that the target list has no fixed prime divisor.

It remains to force each $R_j$ to be the least prime strictly greater than $P_j^k$. For every even integer $h$ with $0<h<c_j$, consider $F(t)=P_j(t)^k+h$. If $F$ is reducible over $\mathbb Q$ into positive-degree factors, Gauss's lemma implies that its positive values at sufficiently large integers are composite. Otherwise $F$ is irreducible over $\mathbb Q$. It is not proportional to any target polynomial: the degrees exclude all targets except $R_j$ and $P_{j+1}$; the different constant offset excludes $R_j$, and the additional nonconstant term $P_j$ excludes $P_{j+1}$. Thus its resultants with the target polynomials are nonzero.

By Schur's theorem, infinitely many primes divide some value of $F$. Select a different such prime for each irreducible forbidden polynomial, avoiding primes at most $D$ and prime divisors of its resultants with the targets. Prescribe a root of that forbidden polynomial modulo its selected prime. No target vanishes at the prescribed residue, by the resultant condition. The Chinese remainder theorem combines the prescribed residues in an arithmetic progression $t=t_0+Nu$ (take $N=1$ if there are none). All forbidden polynomials have composite values for sufficiently large positive $u$: those covered by a prescribed prime are divisible by a fixed prime smaller than their value, and those already reducible are composite as above. Odd offsets yield even integers greater than two.

The target polynomials after the substitution remain irreducible over $\mathbb Q$, with positive leading coefficients and integer coefficients. They still have no fixed prime divisor: for primes dividing $N$ this follows from the prescribed nonvanishing, and for other primes from the original admissibility and the bijective substitution modulo that prime. Schinzel's hypothesis H [7] gives infinitely many positive $u$ with all targets prime. For these sufficiently large values, $Q(P_j^k)=R_j$ and $P_j+R_j=2P_{j+1}$, so the prime dynamics are exactly the asserted transitions. The starting primes are distinct because $P_0(t_0+Nu)$ is strictly increasing. $\square$

The theorem establishes arbitrary finite expanding segments at a specified exponent, conditional on H. It does not establish an infinite expanding orbit from a single starting prime, even under H.

### An obstruction to a constant minimal offset

**Proposition.** A square-scale orbit starting at a prime $p_0>29$ cannot have nine consecutive transitions with both $Q(p_j^2)=p_j^2+4$ and $p_{j+1}=(p_j^2+p_j+4)/2$.

**Proof.** For primes $p>3$, $p^2+2$ is divisible by three, and odd offsets yield even integers. Thus four is the smallest possible offset. Reduce the proposed transition modulo 29, defining $f(x)=15(x^2+x+4)$ in $\mathbb Z/29\mathbb Z$. Let $S_0$ consist of the nonzero residues and recursively set

$$
S_{i+1}=\{x\ne0:x^2+4\ne0,\ f(x)\in S_i\}.
$$

Direct finite enumeration gives $|S_i|=28,26,24,23,21,17,14,9,3,0$ for $i=0,\ldots,9$, with $S_8=\{4,7,21\}$. All prime states and second summands in the proposed expanding segment exceed 29, so their residues are nonzero. Nine transitions would require $p_0\bmod29\in S_9$, a contradiction. $\square$

### Finite cycle search at exponent two

The [finite verifier](../../experiments/P052_square_scan.cpp) enumerates every prime state $p\le10^7$ and computes its exact image under $G_2$. It uses deterministic Miller–Rabin testing on the 64-bit range with the seven Sinclair bases, recursive integer factorization, and traversal of the resulting finite functional graph, stopping whenever a trajectory exits the cutoff. The computation found 664,579 prime states, 459,779 expanding transitions, 411,475 images above the cutoff, a largest image of 49,994,195,168,513, and no cycle wholly within the cutoff. It also verifies the residue enumeration above.

Run with a GNU C++17 compiler: compile the verifier using optimization and execute it with the cutoff 10000000. The computation does not exclude cycles containing larger primes or prove that any orbit diverges.


## Finite preimages and Diophantine approximation

Call the map $G_\alpha$ proper on the primes if $G_\alpha(p)\to\infty$ as $p\to\infty$ through the primes. Equivalently, every prime has finitely many preimages.

### Metric properness

**Theorem.** For $1<A<B$, the set of $\alpha\in[A,B]$ for which $G_\alpha$ is not proper has Hausdorff dimension at most $1/A$. In particular $G_\alpha$ is proper for Lebesgue-almost every $\alpha>1$.

**Proof.** Fix $Y\ge2$ and let $\mathcal S_Y$ be the positive integers all of whose prime factors are at most $Y$. For every $c>0$,

$$
\sum_{n\in\mathcal S_Y}n^{-c}
=\prod_{r\le Y,\ r\in\mathbb P}(1-r^{-c})^{-1}<\infty.
$$

If $G_\alpha(p)\le Y$, then $n=p+Q(p^\alpha)$ belongs to $\mathcal S_Y$. For $\alpha\in[A,B]$, we have $p\le n^{1/A}$ and, by Bertrand's postulate, $n\le3p^B$ for sufficiently large $p$. Put $q=n-p$. Any sufficiently large $n$ therefore has $q\asymp n$ and $\log p\asymp\log n$, with constants depending on $A,B$.

For fixed $n$ and $p$ with $q=n-p$ prime, denote its preceding prime by $q^-$. The parameter interval supporting this transition, intersected with $[A,B]$, is

$$
I_{n,p}=[A,B]\cap
\left[\frac{\log q^-}{\log p},\frac{\log q}{\log p}\right).
$$

By the prime-gap bound of Baker, Harman and Pintz [8], $q-q^-\ll n^{21/40}$, so

$$
|I_{n,p}|\ll\frac{q-q^-}{n\log n}.
$$

All possible $q$ lie in $[n-n^{1/A},n]$. The prime-gap intervals $(q^-,q]$ have disjoint interiors as $q$ varies. At most one such interval crosses the left endpoint of this range; its length is $O(n^{21/40})$. For all others, the sum of their lengths is at most $n^{1/A}$, and their number is $O(n^{1/A})$. Thus, for $1/A<s<1$, concavity of $t^s$ gives

$$
\sum_{p:\ I_{n,p}\ne\varnothing}|I_{n,p}|^s
\ll_s (\log n)^{-s}
\left(n^{1/A-s}+n^{-19s/40}\right).
$$

In the sum only prime $p$ and prime $q=n-p$ are included. Both exponents of $n$ on the right are negative. Summing over $n\in\mathcal S_Y$ therefore gives a convergent series. A parameter for which $G_\alpha(p)\le Y$ for infinitely many distinct $p$ belongs to infinitely many of these intervals with $n\to\infty$. Their diameters tend uniformly to zero by the gap bound. The Hausdorff covering criterion gives zero $s$-dimensional Hausdorff measure for this exceptional set. Taking a countable union over integer $Y$ and then $s$ decreasing to $1/A$ proves the dimension bound. A countable compact cover of $(1,\infty)$ proves the measure assertion. $\square$

### Rational parameters and the square-root gap obstruction

**Theorem.** Fix a rational $\alpha\ge2$, a real $Y\ge2$ and $\varepsilon>0$. For every sufficiently large prime $p$ satisfying $G_\alpha(p)\le Y$,

$$
Q(p^\alpha)-p^\alpha>p^{\alpha-1-\varepsilon}.
$$

Consequently $G_\alpha$ is proper for every rational $\alpha>40/19$, in particular for every integer exponent $k\ge3$. If $G_2$ is not proper, then for each $\varepsilon>0$ there exist infinitely many primes $p$ with a prime-free interval immediately above $p^2$ of length at least $p^{1-\varepsilon}$. In particular the conjectural bound $Q(x)-x=O((\log x)^2)$ implies properness of $G_2$.

**Proof.** Write $g=Q(p^\alpha)-p^\alpha>0$ and $n=p^\alpha+p+g$. If $G_\alpha(p)\le Y$, then $n\in\mathcal S_Y$. We use the following consequence of Ridout's theorem [9]: for any irrational real algebraic $\xi$, any fixed finite set $S$ of primes and any $\eta>0$, there are only finitely many reduced fractions $h/v$, with $v>0$ supported on $S$, such that

$$
|\xi-h/v|<v^{-1-\eta}.
$$

The conclusion also excludes infinitely many not necessarily reduced fractions with unbounded $v$ satisfying this inequality: reduction can only decrease the denominator, and a finite set of rational values distinct from $\xi$ cannot approximate it with errors tending to zero.

First suppose $\alpha=a/b>2$, where $a,b$ are relatively prime positive integers. If the asserted inequality fails infinitely often, choose $\eta_0>0$ smaller than both $\varepsilon$ and $\alpha-2$. Then along the exceptional sequence

$$
n=p^\alpha(1+O(p^{-1-\eta_0})).
$$

Write $n=d u^a$ with $d$ free of $a$th powers and $d,u\in\mathcal S_Y$. There are only finitely many possible $d$, so pass to an infinite subsequence with $d$ fixed. Taking the $b/a$ power gives $u^b\asymp p$ and

$$
0<d^{b/a}-\frac{p}{u^b}
=O((u^b)^{-1-\eta_0}).
$$

If $d>1$, then $d^{b/a}$ is irrational by unique factorization and coprimality of $a,b$. Apply Ridout's theorem with denominator $u^b$ supported on the primes at most $Y$ and a smaller positive exponent. If $d=1$, the positive difference from $1$ is at least $1/u^b$, also a contradiction.

For $\alpha=2$ the additive summand $p$ is at the limiting approximation scale and must be removed by completing the square. Write $n=d u^2$ with $d$ squarefree and pass to a subsequence with $d$ fixed. Since

$$
(2u\sqrt d)^2-(2p+1)^2=4g-1>0,
$$

the assumption $g\le p^{1-\varepsilon}$ gives

$$
0<\sqrt d-\frac{2p+1}{2u}
=\frac{4g-1}{2u(2u\sqrt d+2p+1)}
\ll u^{-1-\varepsilon}.
$$

Here $u\asymp p$, and the denominator $2u$ is again supported on a fixed finite prime set. Ridout's theorem (or the elementary rational bound if $d=1$) gives a contradiction.

Finally [8] gives $g\ll p^{21\alpha/40}$. If $\alpha>40/19$, then $21\alpha/40<\alpha-1$; choose $\varepsilon$ sufficiently small to contradict the necessary lower bound for all large $p$ with bounded image. This proves properness. At $\alpha=2$ the necessary bound translates directly into the claimed prime-free intervals. $\square$

Properness implies that every fixed finite iterate is proper as well: a finite set has finitely many preimages under each fixed iterate. Hence for every prescribed number of steps and finite set of prime states, all sufficiently large starting primes avoid that set for that many steps. This does not establish an infinite divergent forward trajectory. In particular, the conclusions at rational exponents greater than $40/19$ are unconditional, but properness at the particular square exponent is not proved here.


### Sparse fibers at every fixed exponent

For fixed $\alpha>1$ and $Y\ge2$, the number of primes $p\le X$ with $G_\alpha(p)\le Y$ is $O_{\alpha,Y}((\log X)^{\pi(Y)})$. More generally, for every $0<C<\alpha/(\alpha-1)$, there is $\eta>0$ such that

$$
\#\{p\le X:p\in\mathbb P,\ G_\alpha(p)\le(\log X)^C\}
\ll_{\alpha,C} X^{1-\eta}.
$$

Indeed $p+Q(p^\alpha)$ is strictly increasing in $p$ and at most $3X^\alpha$ for $p\le X$, by Bertrand's postulate. Thus the count is bounded by $\Psi(3X^\alpha,Y)$, where $\Psi(Z,Y)$ counts positive integers at most $Z$ whose prime factors do not exceed $Y$. For fixed $Y$, count exponent vectors. For $Y=(\log X)^C$, take a real $s$ with $\max(0,1-1/C)<s<1/\alpha$. Rankin's bound gives

$$
\Psi(Z,Y)\le Z^s\prod_{r\le Y,\ r\in\mathbb P}(1-r^{-s})^{-1}.
$$

The logarithm of the product is $O_s(1+Y^{1-s})=o(\log X)$. This proves the estimate. In particular $G_2(p)>(\log p)^{2-\varepsilon}$ for a set of primes of relative density one, for every $0<\varepsilon<2$. The fixed-$Y$ estimate also gives convergence of $\sum_{G_\alpha(p)\le Y}1/p$. These statements do not establish properness.

### Rational resonances at small prime gaps

Let $\alpha=a/b>1$ with positive coprime integers $a,b$. Write $g(p)=Q(p^\alpha)-p^\alpha$ and fix $Y\ge2$ and $\varepsilon>0$. Consider primes $p$ satisfying

$$
G_\alpha(p)\le Y,\qquad g(p)\le p^{\alpha-1-\varepsilon}.
$$

**Theorem.** Apart from finitely many primes, these conditions are possible only if $a=b+1$ and $b\ge3$ is odd. In that case every sufficiently large such prime is of the form $p=R_b(u)$, where $u$ is a positive integer with prime factors at most $Y$, and

$$
R_b(u)=\sum_{j=0}^{b}c_j u^{b-j},
\qquad
c_j=\frac{(-1)^j}{j+1}\binom{\frac{b}{b+1}(j+1)}{j}.
$$

The next prime is then $u^{b+1}-R_b(u)$ and

$$
g(p)\longrightarrow
\frac{1}{r(b+2)}
\binom{b+1-1/(b+1)}{b+1},
\qquad r=\frac{b}{b+1}.
$$

Conversely, for odd $b\ge3$, every sufficiently large $Y$-smooth integer $u$ for which both $R_b(u)$ and $u^{b+1}-R_b(u)$ are positive integers and prime yields exactly this transition, with $G_{(b+1)/b}(R_b(u))=P^+(u)$. Such inputs satisfy the preceding gap inequality whenever $0<\varepsilon\le1/b$.

**Proof.** Write $n=p+Q(p^\alpha)=d u^a$ with $d$ free of $a$th powers and $u$ $Y$-smooth. There are finitely many possible $d$. Let $w=w(n)$ be the unique positive solution of $w^\alpha+w=n$. Since $n=p^\alpha+p+g(p)$, the mean-value theorem gives

$$
0<w-p\le \frac{g(p)}{\alpha p^{\alpha-1}}\ll p^{-\varepsilon}.
$$

Put $r=b/a$, $h=a-b$, and $z=n^{r-1}$. Writing $w=n^r v(z)$ leads to $v(z)=(1-zv(z))^r$. The implicit function theorem gives an analytic power series with $v(0)=1$. Lagrange inversion applied to $zv(z)=z(1-zv(z))^r$ gives

$$
v(z)=\sum_{j\ge0} c_j z^j,\qquad
c_j=\frac{(-1)^j}{j+1}\binom{r(j+1)}j.
$$

Since $n=d u^a$, truncation at the nonnegative powers of $u$ gives

$$
p=T_d(u)+O(u^{-\eta}),\qquad
T_d(u)=\sum_{0\le j\le b/h}
c_j d^{r+j(r-1)}u^{b-jh}
$$

for some $\eta>0$. Here $p\asymp u^b$ and the omitted powers are negative integers.

We claim that all sufficiently large solutions for each fixed $d$ satisfy $p=T_d(u)$ and that $T_d$ has rational coefficients if infinitely many solutions exist. This is an application of the $p$-adic Subspace Theorem [10], in the same general approximation framework as [11]. Let $E$ be the set of distinct positive exponents of $u$ appearing in the displayed truncation, including exponents with zero coefficient if any, and use the primitive integer vector with coordinates $p$, the powers $u^e$ for $e\in E$, and $1$. At the real place, take the first linear form to be $p-T_d(u)$, expressed in these coordinates, and take the remaining forms to be the coordinate projections other than $p$. At each prime at most $Y$, take all coordinate forms. They are linearly independent at every place. The product of their absolute values over these places is bounded by $|p-T_d(u)|$, since each $u^e$ has product one and the remaining finite-place factors from $p$ are at most one. The sup norm is comparable to $u^b$, so the Subspace Theorem puts the solutions in finitely many proper rational linear subspaces.

If one such subspace contains infinitely many solutions, any nonzero rational linear relation on it must have a nonzero coefficient at $p$: a relation among distinct powers of $u$ and $1$ alone would be a nonzero polynomial vanishing at infinitely many integers. Solving the relation expresses $p$ as a rational polynomial in $u$. Its difference from $T_d(u)$ tends to zero, so these polynomials coincide. Subspaces with only finitely many solutions contribute finitely many exceptions. This proves the claim.

The leading coefficient of $T_d$ is $d^{b/a}$. Since $d$ is free of $a$th powers and $(a,b)=1$, rationality forces $d=1$. If $h$ does not divide $b$, every term of $T_1$ is divisible by a positive power of $u$. On clearing a fixed denominator $D$, the equation $p=T_1(u)$ implies $u\mid Dp$. For $p>Y$ we have $(p,u)=1$, hence $u\mid D$, impossible for unbounded $u$. Thus $h\mid b$. Coprimality gives $h=1$, so $a=b+1$.

Now $T_1=R_b$ and the first omitted coefficient is

$$
c_{b+1}=\frac{(-1)^{b+1}}{b+2}
\binom{b+1-1/(b+1)}{b+1}.
$$

Consequently $w=R_b(u)+c_{b+1}/u+O(u^{-2})$. If $b$ is even, the leading error is negative, contrary to $w>p$. If $b=1$, $R_1(u)=u-1/2$ is never an integer. The only remaining possibility is odd $b\ge3$. In that case, using $w^\alpha+w=u^{b+1}$ and the mean-value theorem again yields

$$
u^{b+1}-R_b(u)^\alpha-R_b(u)
=\frac{c_{b+1}}r+O(1/u).
$$

The constant lies strictly between zero and one: the binomial coefficient is positive and less than one, while $r(b+2)>1$. Thus for sufficiently large $u$ with $p=R_b(u)$ and $q=u^{b+1}-p$ integral, one has $q-1<p^\alpha<q$. If $p,q$ are prime, this forces $Q(p^\alpha)=q$ and $G_\alpha(p)=P^+(u^{b+1})=P^+(u)$. This also proves the converse and the stated gap limit. $\square$

**Example.** For $b=3$,

$$
R_3(u)=\frac{32u^3-24u^2+15u-8}{32}.
$$

At $u=41304=2^3\cdot3\cdot1721$ the two values are the primes

$$
p=70464187766513,\qquad q=2910435195621046543.
$$

Exact integer comparisons give $(q-1)^3<p^4<q^3$, and $p+q=41304^4$. Hence $G_{4/3}(p)=1721$. The [verifier](../../experiments/P052_rational_resonance.py) checks all these assertions with integer arithmetic and deterministic primality testing in the unsigned 64-bit range.

**Corollary.** For a nonresonant rational $\alpha>1$ (that is, not $(b+1)/b$ with odd $b\ge3$), a uniform bound $Q(p^\alpha)-p^\alpha=O(p^{\alpha-1-\delta})$ for some $\delta>0$ implies properness. In particular the conjectural bound $Q(x)-x=O((\log x)^2)$ implies properness at every nonresonant rational exponent greater than one. At a resonant exponent, under such a uniform gap bound, nonproperness is equivalent to the existence, for some fixed $Y$, of infinitely many $Y$-smooth integers $u$ with the two polynomial values in the theorem simultaneously integral and prime.

The classification is unconditional for inputs satisfying its stated inequalities. The uniform prime-gap hypothesis in the corollary is not established at the square scale. Infinitely many prime pairs on a resonant smooth family are not established; the finite example does not imply nonproperness.


### Local integrality of the resonant polynomials

**Proposition.** Let $b\ge3$ be odd and $a=b+1$. For every prime $\ell\mid a$, put $e_\ell=v_\ell(a)$ and

$$
M_\ell=(a-3)e_\ell+v_\ell((a-2)!).
$$

If $R_b(u)$ is integral for a positive integer $u$, then $v_\ell(u)=M_\ell$ for every $\ell\mid a$. More precisely, the integral inputs form one residue class modulo

$$
D_a=\prod_{\ell\mid a}\ell^{M_\ell+e_\ell},
$$

and the inputs for which $R_b(u)$ is an odd integer form one residue class modulo $2D_a$.

**Proof.** In the coefficient formula for $R_b$, the constant term is $-1/a$. For $\ell\mid a$, write $e=e_\ell$ and $v=v_\ell(u)\ge0$. The linear coefficient $c_{a-2}$ has valuation

$$
v_\ell(c_{a-2})=-(a-2)e-v_\ell((a-2)!),
$$

because the numerator factors $(a-1)^2-ai$ in the binomial expression are all units at $\ell$, as is $a-1$. For $0\le j\le a-3$, the coefficient bound

$$
v_\ell(c_j)\ge-je-v_\ell((j+1)!)
$$

follows by clearing the denominator in the defining binomial coefficient. Every term of degree at least two therefore has valuation at least $e+v$ larger than the linear term. If $v\ne M_\ell$, exactly one of the constant and linear terms has strictly smallest valuation, and that valuation is negative. Integrality consequently forces $v=M_\ell$. At this valuation the higher-degree terms are integral at $\ell$. Write $u=\ell^{M_\ell}w$ and $C_\ell=a c_{a-2}\ell^{M_\ell}$, a unit in $\mathbb Z_\ell$. The remaining condition is

$$
C_\ell w\equiv1\pmod{\ell^{e_\ell}}.
$$

This specifies one unit residue class for $w$, or one residue class for $u$ modulo $\ell^{M_\ell+e_\ell}$.

For primes not dividing $a$, all the coefficients are integral at the prime: $r=b/a$ belongs to $\mathbb Z_\ell$, the binomial series for $(1-zv)^r$ has integral coefficients there, and the formal relation $v=(1-zv)^r$ determines the coefficients of $v$ recursively in $\mathbb Z_\ell$. The Chinese remainder theorem proves the asserted single class modulo $D_a$. For $\ell=2$ the higher-degree terms are even, since $M_2>0$; oddness requires the numerator $C_2 w-1$ to have exact valuation $e_2$. This fixes the remaining binary digit of $w$, proving the assertion modulo $2D_a$. $\square$

For a fixed finite prime set $S$, the number of integral inputs $u\le U$ supported on $S$ is consequently $O_{b,S}((\log U)^{|S\setminus\{\ell:\ell\mid a\}|})$; there are none if $S$ omits a prime dividing $a$. At $b=3$, the condition that both $R_3(u)$ and $u^4-R_3(u)$ be odd integers is exactly $u\equiv24\pmod{64}$. If both are primes greater than five, reduction modulo three and five further gives $3\mid u$ and $u\equiv0$ or $4\pmod5$.

### Conditional iterated resonance contractions at exponent four-thirds

**Theorem (conditional on Schinzel's hypothesis H).** For every $L\ge1$ there are positive integers $c_1,\ldots,c_L$ and infinitely many prime orbit segments $p_L,p_{L-1},\ldots,p_0$ of $G_{4/3}$ satisfying

$$
p_j=R_3(c_jp_{j-1}),\qquad
G_{4/3}(p_j)=p_{j-1}\quad(1\le j\le L).
$$

At each transition the second summand is the very first integer strictly greater than $p_j^{4/3}$. In particular, as the smallest state tends to infinity, the ratio of the logarithms of successive states tends to $1/3$ at every transition.

**Proof.** Put $R=R_3$ and $V(u)=u^4-R(u)$. Both are irreducible over $\mathbb Q$: for $F=32R$ modulo 19 the remainder of $u^{19}-u$ upon division by $F$ is $-9u^2+7u+9$, relatively prime to $F$; for $J=32V$ modulo 13 the corresponding remainder of $u^{169}-u$ is $-6u^3+3u^2-4u+1$, relatively prime to $J$. The cubic has no linear factor and the quartic has no factor of degree one or two, proving irreducibility.

Construct polynomials in the reverse orbit direction:

$$
P_0(t)=1+Mt,\qquad
P_j(t)=R(c_jP_{j-1}(t)),\qquad
V_j(t)=V(c_jP_{j-1}(t)).
$$

The total degree of the target list $P_0,P_1,V_1,\ldots,P_L,V_L$ is $D=1+7(3^L-1)/2$. Take $M=2^{5L+6}$ times the product of odd primes at most $D$. At stage $j$, prescribe $c_j$ to be divisible by every odd prime at most $D$ and every odd prime dividing the leading coefficients of the earlier targets. Also prescribe

$$
c_jP_{j-1}(0)\equiv24\pmod{64}.
$$

The previous constant is odd, so the Chinese remainder theorem gives an arithmetic progression for $c_j$. Inductively $P_{j-1}(t)-P_{j-1}(0)$ has coefficients divisible by $2^{5L+6-5(j-1)}$. Substitution into $R$ or $V$ loses at most five powers of two. Thus the new targets have integer coefficients, are odd-valued, and preserve the required divisibility of the nonconstant coefficients.

For any nonconstant polynomial $P\in\mathbb Q[t]$, both $R(zP(t))$ and $V(zP(t))$ are irreducible over $\mathbb Q(z)[t]$: regarded as polynomials in $z$ over $\mathbb Q(t)$ they are obtained from irreducible polynomials by an invertible scaling of the variable. Their nonzero constant terms give primitivity over $\mathbb Q[t]$, and Gauss's lemma gives irreducibility in $\mathbb Q[z,t]$, hence over $\mathbb Q(z)[t]$. The simultaneous integer form of Hilbert irreducibility [6], applied after an affine substitution of the parameter $z$ into the prescribed progression, supplies a positive $c_j$ making both specialized targets irreducible. All leading coefficients are positive.

The entire target list is admissible. At the prime two all target values are odd. At any odd prime at most $D$, $P_0$ is identically one and all subsequent targets are the nonzero constants $-1/4$ or $1/4$ modulo the prime. At an odd prime greater than $D$, each target is a nonzero polynomial modulo that prime: either its leading coefficient is nonzero, or the prime divides $c_j$ or an earlier leading coefficient, in which case the prescription on $c_j$ makes the target a nonzero constant. The product is a nonzero polynomial of degree at most $D$, smaller than the prime, so cannot vanish on all residues. The hypothesis H [7] now gives infinitely many positive integers $t$ for which the entire list consists of primes.

Set $p_j=P_j(t)$ and $u_j=c_jp_{j-1}$. For sufficiently large $t$, $P^+(u_j)=p_{j-1}$, and the converse part of the resonance classification applies to the prime pair $R(u_j),V(u_j)$ (its algebraic conclusion about the next prime does not require a fixed smoothness bound). Thus $Q(p_j^{4/3})=V_j(t)$ and $G_{4/3}(p_j)=p_{j-1}$. The asymptotic $p_j\sim c_j^3p_{j-1}^3$ gives the contraction ratio. $\square$

The theorem does not provide an infinite bounded fiber: the prime support of the integers $u_j$ varies with the orbit. It does not settle properness or forward divergence at any prescribed exponent.


## Prior work and scope

Greatest-prime-factor recurrences and related Collatz-type maps have established predecessors [2,3]. The study of large prime factors of shifted primes is also classical [4]. The specific power-separated prime-sum map and its parameter question have not been identified in this targeted comparison; historical priority is unverified. The internal proof above is not an independently reviewed result. The bound 9 is a sufficient value, not a sharp threshold. The divergence theorem does not establish divergence for any prescribed rational parameter or determine the Lebesgue measure of the entire divergent set.

## References

1. A. Perelli, J. Pintz and S. Salerno, [Bombieri's theorem in short intervals](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0/), *Ann. Scuola Norm. Sup. Pisa Cl. Sci.* (4) **11** (1984), 529–539.
2. G. Back and M. Caragiu, [The greatest prime factor and recurrent sequences](https://doi.org/10.1080/00150517.2010.12428090), *Fibonacci Quart.* **48** (2010).
3. [OEIS A266551](https://oeis.org/A266551), image under the 3p+1 map.
4. J. Wu, [On values taken by the largest prime factor of shifted primes](https://doi.org/10.1017/S144678871800023X), *J. Aust. Math. Soc.* **107** (2019), 133–144.
5. H. Halberstam and H.-E. Richert, *Sieve Methods*, Academic Press, 1974, Chapter 3 (Selberg upper-bound sieve).
6. J.-P. Serre, [Topics in Galois Theory](https://www.routledge.com/Topics-in-Galois-Theory-2nd-Edition/Serre/p/book/9781568814124), 2nd ed., Chapter 3 (Hilbert irreducibility and thin sets).
7. A. Schinzel and W. Sierpiński, [Sur certaines hypothèses concernant les nombres premiers](https://pldml.icm.edu.pl/pldml/element/bwmeta1.element.bwnjournal-article-aav4i3p185bwm), *Acta Arith.* **4** (1958), 185–208.
8. R. C. Baker, G. Harman and J. Pintz, [The difference between consecutive primes, II](https://doi.org/10.1112/plms/83.3.532), *Proc. London Math. Soc.* (3) **83** (2001), 532–562.
9. D. Ridout, [Rational approximations to algebraic numbers](https://doi.org/10.1112/S0025579300001182), *Mathematika* **4** (1957), 125–131.
10. H. P. Schlickewei, [Die p-adische Verallgemeinerung des Satzes von Thue-Siegel-Roth-Schmidt](https://geodesic.mathdoc.fr/item/JRAM_1976__288_151801/), *J. Reine Angew. Math.* **288** (1976), 86–105; see also J.-H. Evertse, [The p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf), 2011, Theorem 1.1.
11. P. Corvaja and U. Zannier, [Some new applications of the Subspace Theorem](https://doi.org/10.1023/A:1015594913393), *Compos. Math.* **131** (2002), 319–340.

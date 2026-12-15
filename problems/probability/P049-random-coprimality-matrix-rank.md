# P049 — Rank of a randomly thinned coprimality matrix

<!-- DOSSIER-SUMMARY -->
> **Research question:** When each integer of [n] is retained independently with probability p, does the F_2 rank of the induced coprimality matrix divided by n converge, for every fixed 0<p<1?  
> **Formulation:** proved internally. **Novelty:** historical priority unverified; classical divisibility factorization and primewise multiplicative matrix decomposition are related.  
> **Verified/known progress:** Almost-sure rank-density limit for every retention probability, with an explicit finite polynomial approximation of error at most 6/(pi^2 K); extends to every multiplicative gcd kernel over any field. The characteristic-zero coprimality rank density strictly exceeds each positive-characteristic density for 0<p<1 (internal proof).  
> **Finite evidence:** Complete analytical proof via a low-rank divisor truncation and smooth-part blocks; exact finite checks and rational block integral verifier; independent review pending.  
> **Symbolic prize:** A Research Prize (symbolic) — A proved limit and explicit characterization of the rank density for every fixed retention probability.  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

**Area:** probabilistic number theory and linear algebra.

## Problem

Fix $0<p<1$, and retain each integer of $[n]$ independently with probability $p$, obtaining $S_n$. Let $C(S_n)$ be the matrix over $\mathbb F_2$ indexed by $S_n$, with

$$
C(S_n)_{a,b}=\mathbf 1_{\gcd(a,b)=1}.
$$

Does the ratio

$$
\frac{\mathrm{rank}_{\mathbb F_2} C(S_n)}{n}
$$

converge in probability to a deterministic function $\rho(p)$? If so, determine $\rho(p)$.

The assertion of convergence is the question. No particular formula for $\rho(p)$ is assumed.

## Resolution

The [rank-limit theorem for multiplicative arithmetic matrices](../../theorems/P049-multiplicative-rank-limits.md) establishes convergence almost surely and in expectation for all $p\in[0,1]$ over every field, and more generally for matrices with entries $f(\gcd(a,b))$ for arbitrary field-valued multiplicative functions $f$.

For the coprimality matrix, the limiting function $\rho_{\mathbb F}(p)$ satisfies

$$
|\rho_{\mathbb F}(p)-\rho_{K,\mathbb F}(p)|\le\frac6{\pi^2 K},
$$

where $\rho_{K,\mathbb F}$ is an explicitly specified finite polynomial in $p$, with rational coefficients multiplied by the density of squarefree $K$-rough integers. This gives an effective characterization to arbitrary accuracy; a simpler closed form is not claimed. The function is nondecreasing and $2$-Lipschitz, with endpoint values $0$ and $6/\pi^2$.

In addition, for every prime $\ell$ and every $0<p<1$,

$$
\rho_{\mathbb Q}(p)>\rho_{\mathbb F_\ell}(p).
$$

The strict difference follows by counting blocks containing a retained complete coprimality submatrix of order $\ell+1$, whose determinant is $(-1)^\ell\ell$. The gap survives the uniform low-rank truncation error.


The same theorem note gives the exact left derivative at full retention in terms of the Mertens function $M(t)=\sum_{j\le t}\mu(j)$. For $q\downarrow0$,

$$
\rho_{\mathbb F}(1-q)=\frac6{\pi^2}-q
\sum_{t\ge1}\frac{c_t}{t(t+1)}
(1+\mathbf1_{\{M(t)=0\ {\rm in}\ \mathbb F\}})
+O\left(q^2(1+\log(1/q))^2\right),
$$

where $c_t$ is the density of squarefree integers having no prime divisor at most $t$. The coefficients give strict first-order characteristic dependence. The [integer certificate](../../experiments/P049_endpoint_bounds.py) proves $\rho_{\mathbb F_{23}}(p)>\rho_{\mathbb F_{19}}(p)>\rho_{\mathbb F_{17}}(p)$ near full retention.

At the opposite endpoint,

$$
\lim_{p\downarrow0}\frac{\rho_{\mathbb F}(p)}p=0
$$

uniformly over fields. More precisely the theorem note gives an upper bound of order $p(\log(1/p))^{-\delta}(\log\log(1/p))^{\delta-3/2}$, where $\delta$ is the Erdos–Tenenbaum–Ford divisor-interval constant, and a lower bound of order $p\log\log(1/p)/\log(1/p)$, both uniform over fields. In particular the estimate $\rho_{\mathbb F}(p)=O(p/\log(1/p))$ is false. The sharp order is open.

The convergence and characterization question is thus resolved internally. The proofs have not undergone independent review, and historical priority is not certified. The original symbolic reward is retained as a historical assignment.

## Established identities

**Proposition 1 (full matrix).** For $S_n=[n]$,

$$
\mathrm{rank}_{\mathbb F_2}C([n])
=\sum_{d\le n}\mu^2(d)
=\left(\frac6{\pi^2}+o(1)\right)n.
$$

**Proof.** Set $E_{i,d}=\mathbf1_{d\mid i}$ for $1\le i,d\le n$. The identity

$$
\mathbf1_{\gcd(i,j)=1}
=\sum_{d\mid i,\ d\mid j}\mu(d)
$$

gives $C([n])=E\,\mathrm{diag}(\mu(1),\ldots,\mu(n))E^\mathsf T$ over $\mathbb F_2$. Since $E$ is lower triangular with diagonal ones, the rank is exactly the number of nonzero Möbius values. The asymptotic is the classical squarefree-density theorem. $\square$

**Proposition 2 (concentration).** For every $t>0$,

$$
\Pr\left(\left|\mathrm{rank} C(S_n)-\mathbb E\mathrm{rank} C(S_n)\right|\ge t\right)
\le2\exp\left(-\frac{t^2}{2n}\right).
$$

**Proof.** Adding or deleting a single index adds or deletes its row and column and changes the matrix rank by at most two. Apply the bounded-differences inequality to the $n$ independent Bernoulli indicators. $\square$

Consequently, existence of the proposed probabilistic limit is equivalent to convergence of the deterministic normalized expectations.

**Proposition 3 (arithmetic upper bound).** Let $\mathrm{rad}(m)$ denote the product of the distinct prime divisors of $m$, with $\mathrm{rad}(1)=1$. Put

$$
m_n(d)=\#\{a\le n:\mathrm{rad}(a)=d\}.
$$

Then

$$
\mathbb E\mathrm{rank}C(S_n)
\le \sum_{\substack{d\le n\\\mu^2(d)=1}}
\bigl(1-(1-p)^{m_n(d)}\bigr).
$$

**Proof.** Matrix rows corresponding to integers with the same radical are identical (for every chosen column set). The rank is at most the number of distinct radicals represented in $S_n$. A radical $d$ is represented with probability $1-(1-p)^{m_n(d)}$. Sum the probabilities. $\square$

These preliminary identities and bounds do not alone establish convergence; the rank-limit theorem above resolves the question.

## Prior art

1. [OEIS A013928](https://oeis.org/A013928), comment by Sharon Sela (2002), records the exact full coprimality-matrix rank. The sequence uses the convention $a(n)=\#\{d<n: \mu^2(d)=1\}$, so the rank of the matrix indexed by $[n]$ equals **$a(n+1)$**, not $a(n)$. The factorization above proves the same statement over $\mathbb F_2$.
2. T. Hilberdink, *The group of squarefree integers*, **Linear Algebra and its Applications** 457 (2014), 383–399, [doi:10.1016/j.laa.2014.05.037](https://doi.org/10.1016/j.laa.2014.05.037). Arithmetic matrix factorizations.
3. A. Coja-Oghlan et al., *The rank of sparse random matrices*, **Random Structures & Algorithms** (2023), [doi:10.1002/rsa.21085](https://doi.org/10.1002/rsa.21085). Random rank limits in a different, sparsely generated matrix model.

The rank of the full matrix is a known theorem, not an original discovery. The random principal-submatrix model and the new rank-limit and characteristic-dependence theorems have not been certified as historically new. See the theorem note for further comparisons with Hilberdink's multiplicative tensor products and random sparse symmetric matrices.

## Verification

[Deterministic finite-field rank sampler](../../experiments/P049_random_coprimality_rank.py).

[Exact divisor truncation and rational block-integral verifier](../../experiments/P049_rank_limit.py).

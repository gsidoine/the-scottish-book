# P054 — Linear gap for collinear triples in finite-field permutations

<!-- DOSSIER-SUMMARY -->
> **Research question:** Is there an absolute c>0 such that every nonextremal permutation of F_q, for all sufficiently large odd prime powers q, has at least (q-1)/2+cq collinear triples?  
> **Formulation:** candidate. **Novelty:** stability refinement of the Cooper–Hyatt extremal classification; historical priority unverified; related odd-secant and finite-plane Kakeya stability results require comparison.  
> **Verified/known progress:** Minimum (q-1)/2 and extremizers known; elementary secant bound yields a linear gap for permutations at sublinear Hamming distance from an extremizer; a transposition gives second minimum at most q+O(1).  
> **Finite evidence:** Deductive local conic estimate and transposition construction; global gap unresolved; no computational evidence claimed.  
> **Symbolic prize:** A Research Prize (symbolic) — A proof of the uniform linear gap above the minimum collinear-triple count, or a sequence of nonextremal permutations with sublinear excess.  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Problem

Let $q$ be an odd prime power. For a permutation $\sigma$ of $\mathbb F_q$, write $\Gamma_\sigma=\{(x,\sigma(x)):x\in\mathbb F_q\}$ and let $T(\sigma)$ count unordered collinear triples of distinct points of $\Gamma_\sigma$ in $\mathrm{AG}(2,q)$.

The minimum of $T$ is $(q-1)/2$. The extremal permutations, classified by Cooper and Hyatt, form the family $\mathcal E_q$ given by

$$
\sigma(x)=
\begin{cases}
\alpha+\beta/(x-\gamma),&x\ne\gamma,\\
\alpha,&x=\gamma,
\end{cases}
\qquad \beta\ne0,\quad \alpha,\beta,\gamma\in\mathbb F_q.
$$

For $q\ge5$, let $T_2(q)=\min_{\sigma\notin\mathcal E_q}T(\sigma)$.

**Conjecture.** There are constants $c>0$ and $q_0$ such that for all odd prime powers $q\ge q_0$,

$$
T_2(q)\ge (q-1)/2+cq.
$$

Determine also the asymptotic value of $T_2(q)/q$ if it exists.

## A local conic bound

**Proposition.** Suppose $\mathcal C$ is a nonsingular projective conic over $\mathbb F_q$ and exactly $k$ points of $\Gamma_\sigma$ lie outside $\mathcal C$. Then

$$
T(\sigma)\ge k\max\{0,(q-3)/2-k\}.
$$

**Proof.** A point $P$ outside $\mathcal C$ belongs to at least $(q-1)/2$ secants of $\mathcal C$: its $q+1$ rational points occur on secants in pairs or on at most two tangents through $P$. There are $q+1-(q-k)=k+1$ conic points absent from $\Gamma_\sigma$. Each absent point destroys at most one secant through $P$. Each remaining secant supplies a triple with exactly one point outside the conic. Distinct secants and distinct choices of $P$ give distinct triples. Summing proves the claim. $\square$

An extremal permutation has $q-1$ affine points on the conic $(x-\gamma)(y-\alpha)=\beta$ and one point outside it. The conic contains two points at infinity. Its $q-1$ affine points uniquely determine the missing value of a permutation. Thus a nonextremal permutation has at least two points outside this conic. If its Hamming distance from an extremizer is $o(q)$, then $2\le k=o(q)$, so the proposition gives $T(\sigma)\ge q-o(q)$.

Consequently the conjecture is equivalent to the qualitative stability assertion that every sequence of permutations with $T(\sigma)=(q-1)/2+o(q)$ has Hamming distance $o(q)$ from $\mathcal E_q$. The implication from stability follows by the preceding bound and contradiction; the converse follows because such permutations must eventually be extremal if the gap holds. Equivalently, a constant $C$ in the inequality

$$
d_H(\sigma,\mathcal E_q)\le C\bigl(T(\sigma)-(q-1)/2\bigr)
$$

for all sufficiently large $q$ would imply the gap by the local estimate, and the gap implies the inequality since $d_H\le q$.

## Upper bound on the second minimum

Start with the inverse permutation, extended by $\sigma(0)=0$. Interchange its values at $0$ and $1$, leaving $q-2$ points on the conic $xy=1$ and two points outside. There are no triples wholly on the conic. Each outside point is on at most $(q+1)/2$ secants of the conic; the line joining the two outside points has at most two conic points. Hence the new graph has at most $q+3$ collinear triples. The local conic bound gives at least $q-7$, strictly greater than $(q-1)/2$ for sufficiently large $q$. Thus $T_2(q)\le q+3$ for sufficiently large $q$.

These arguments concern a local neighborhood of the extremizers. They do not exclude nonextremal permutations far from all extremizers with sublinear excess.

## References and scope

The minimum is established in Li's work using the finite-plane Kakeya bound, and the equality family is characterized in Cooper–Hyatt, Theorem 6. The conjecture concerns the next part of the spectrum, not the equality case. Results on odd secants of projective point sets and Kakeya sets are closely related; whether they already imply the proposed uniform gap requires further investigation.

- L. Li, [Collinear triples in permutations](https://arxiv.org/abs/0805.0410), 2008.
- J. Cooper and J. Hyatt, [Permutations minimizing the number of collinear triples](https://doi.org/10.1007/s10623-025-01632-w), Designs, Codes and Cryptography, 2025.
- A. Blokhuis and F. Mazzocca, [The finite field Kakeya problem](https://arxiv.org/abs/0911.4370).
- S. Ball and B. Csajbók, [On sets of points with few odd secants](https://arxiv.org/abs/1711.10876), Combinatorics, Probability and Computing, 2020.

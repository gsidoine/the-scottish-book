# P054 — Sharp threshold for random Freiman rigidity

<!-- DOSSIER-SUMMARY -->
> **Research question:** For a Bernoulli random subset A of F_q, with q prime, determine the exact transition constant and critical-window law for all Freiman homomorphisms A to F_q to be affine.  
> **Formulation:** candidate. **Novelty:** sharp refinement of the established Fiz Pontiveros and Conlon–Gowers problem; priority of the precise window and local obstruction law unverified.  
> **Verified/known progress:** Threshold scale q^(-2/3)(log q)^(1/3) known. Internal factorial-moment argument gives the exact Poisson window for isolated elements; this need not be the rigidity window.  
> **Finite evidence:** Analytical local-obstruction calculation using Janson's inequality and factorial moments; global rigidity unresolved; published lower-bound scope requires full-text verification.  
> **Symbolic prize:** —  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Problem

Let $q$ tend to infinity through the primes, and let $A\subseteq\mathbb F_q$ be formed by independently retaining each element with probability $p$. Write $H(A)$ for the vector space over $\mathbb F_q$ of functions $f:A\to\mathbb F_q$ satisfying

$$
f(a)+f(b)=f(c)+f(d)
\quad\text{whenever }a+b=c+d,\qquad a,b,c,d\in A.
$$

Repetitions in the quadruple are allowed. The restrictions of affine functions belong to $H(A)$; for $|A|\ge2$ they form a two-dimensional subspace. Call $A$ rigid if every element of $H(A)$ is affine.

Determine the sharp transition for rigidity. In particular, is there a constant $c_*>0$ such that at

$$
p=\left(\frac{c\log q}{q^2}\right)^{1/3}
$$

the rigidity probability tends to zero for each fixed $0<c<c_*$ and to one for each fixed $c>c_*$? If so, determine $c_*$, the width and centering of its critical window, and the limiting law of the excess dimension $\dim H(A)-2$ in that window.

This is a sharp refinement of the sparse Freiman-homomorphism problem of Fiz Pontiveros, not a claim of original formulation of that problem.

## Established results

Fiz Pontiveros (2013) obtained a non-rigidity range and a sufficient density for rigidity. Conlon and Gowers (2017), Theorem 1.1, established rigidity with probability tending to one at $p=Cq^{-2/3}(\log q)^{1/3}$ for a sufficiently large absolute constant $C$. The order of this scale is optimal. Their proof uses sparse transference and additive connectivity. The exact constant and critical-window law are the targets here.

The [local-obstruction calculation](../../theorems/P054-freiman-isolation-window.md) proves a Poisson limit for the number of retained points in no nontrivial additive relation. If

$$
\frac{q^2p^3}{2}
=\frac{\log q+\log\log q+\log(2/3)}3+t,
$$

where $t$ is fixed, this number converges in law to a Poisson variable of mean $e^{-t}$. This yields the necessary local-obstruction bound

$$
\limsup_{q\to\infty}\Pr(A\text{ is rigid})\le \exp(-e^{-t}).
$$

This is not a rigidity limit theorem.

## Scope of the literature comparison

The public abstract of Fiz Pontiveros (2013) reports non-rigidity at $p=(2\log q-\omega(q))^{1/3}q^{-2/3}$, where $\omega(q)\to\infty$. Taken literally in the present model, this extends beyond the isolated-point window above. The complete published proof was not available for inspection; the earlier preprint has a weaker stated lower bound. The reported bound must be reconciled with the local-obstruction calculation before proposing any conjecture that isolated points exhaust the obstructions to rigidity.

The sharp transition problem is therefore stated without such a conjecture. If the reported non-rigidity range applies as written, additional obstructions must persist after isolated points have disappeared.

## References

- G. Fiz Pontiveros, Freiman Homomorphisms of Random Subsets of Z_N, Combinatorics, Probability and Computing 22 (2013), 592–611. [DOI](https://doi.org/10.1017/S096354831300014X).
- D. Conlon and W. T. Gowers, Freiman homomorphisms on sparse random sets, Quarterly Journal of Mathematics 68 (2017), 275–300. [DOI](https://doi.org/10.1093/qmath/haw058).
- G. Fiz Pontiveros, [arXiv:1004.3709](https://arxiv.org/abs/1004.3709), earlier preprint.

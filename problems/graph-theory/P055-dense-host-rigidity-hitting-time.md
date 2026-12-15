# P055 — Rigidity hitting times in dense host graphs

<!-- DOSSIER-SUMMARY -->
> **Research question:** For fixed d>=2 and epsilon>0, does the uniform random edge process on every n-vertex host of minimum degree at least (1/2+epsilon)n become generically d-rigid at the hitting time of minimum degree d, with probability tending to one?  
> **Formulation:** candidate. **Novelty:** specified dense-host extension of the Lew–Nevo–Peled–Raz hitting-time theorem; related rigidity partitions and workshop problem on dense-host extensions; priority unverified.  
> **Verified/known progress:** Complete-host hitting-time theorem known; necessary minimum-degree condition and rigid-core absorption reduction; disjoint cliques obstruct a uniform theorem below the half-density scale.  
> **Finite evidence:** Precise uniform asymptotic formulation and deterministic reduction; no general host hitting-time proof or computational evidence claimed.  
> **Symbolic prize:** A Research Prize (symbolic) — A proof of the uniform rigidity hitting-time conjecture in every fixed dimension d≥2, or a host-graph sequence disproving it for some fixed d and positive degree margin.  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Problem

Fix an integer $d\ge2$ and a real $0<\varepsilon<1/2$. Let $\mathcal H_n(\varepsilon)$ be the set of simple graphs on $[n]$ with minimum degree at least $(1/2+\varepsilon)n$.

Given $H\in\mathcal H_n(\varepsilon)$, order its edges uniformly at random. Let $G_m$ be the spanning subgraph consisting of the first $m$ edges.

For a graph $G$ on $n\ge d+1$ vertices, let $R_d(G)$ be its generic rigidity matrix in dimension $d$. For an edge $uv$, its row has blocks $p_u-p_v$ and $p_v-p_u$ at $u$ and $v$ and zeros elsewhere, with the coordinates of all $p_v\in\mathbb R^d$ algebraically independent over $\mathbb Q$. Call $G$ generically $d$-rigid if

$$
\mathrm{rank}\,R_d(G)=dn-\binom{d+1}{2}.
$$

Define the hitting times

$$
\tau_d=\min\{m:\delta(G_m)\ge d\},
\qquad
\rho_d=\min\{m:G_m\text{ is generically }d\text{-rigid}\},
$$

where the minimum of an empty set is $+\infty$.

**Conjecture.** For every fixed $d\ge2$ and $0<\varepsilon<1/2$,

$$
\lim_{n\to\infty}
\sup_{H\in\mathcal H_n(\varepsilon)}
\Pr_H(\rho_d\ne\tau_d)=0.
$$

## Necessary condition and obstruction

For $n\ge d+1$, rigidity implies minimum degree at least $d$: if a vertex has fewer than $d$ neighbors, moving only that vertex infinitesimally in a nonzero direction orthogonal to the incident edge vectors gives an infinitesimal motion not induced by an ambient isometry. Thus $\rho_d\ge\tau_d$ deterministically.

The minimum-degree scale of the host cannot be lowered to $(1/2-o(1))n$ without additional assumptions. Two disjoint cliques of sizes $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$ have minimum degree $\lfloor n/2\rfloor-1$. Their edge process reaches minimum degree $d$ but never becomes rigid.

## A sufficient condition at the stopping time

The following deterministic reduction is a version of the rigid-core absorption argument in the independent workshop notes on dense-host rigidity.

**Lemma.** Suppose a graph $G$ contains a generically $d$-rigid induced subgraph on $S$, with $|S|\ge d+1$ and $|S|>n/2$. Assume that for every nonempty $B\subseteq V(G)$ of size at most $n/2$, some vertex of $B$ has at least $d$ neighbors in $V(G)\setminus B$. Then $G$ is generically $d$-rigid.

**Proof.** If $S$ is proper, apply the assumption to its complement. Adjoin a vertex with at least $d$ neighbors in $S$. After subtracting a trivial infinitesimal motion, a motion of the enlarged framework vanishes on $S$. The $d$ incident edge vectors to distinct old neighbors are linearly independent at a generic placement, so the motion also vanishes at the new vertex. The enlarged induced subgraph is rigid. Repeat to obtain the full graph. $\square$

In particular the conjecture follows if the two hypotheses of the lemma hold with probability tending to one at $\tau_d$, uniformly over the host class. These are sufficient conditions, not an asserted proof. A large clique in a rigidity-matroid closure must not be identified with an induced rigid subgraph without justification.

A resolution in dimension two would already be of interest. If the conjecture holds also in dimension $d+1$, the known implication from $(d+1)$-rigidity to global $d$-rigidity gives the analogous global-rigidity hitting-time statement at $\tau_{d+1}$.

## References and scope

The complete-host case is the theorem of Lew, Nevo, Peled and Raz. Rigid partitions supply further methods and results for random bipartite graphs and other host models. The independent 2026 workshop notes propose studying specified dense hosts, without asserting this uniform minimum-degree statement. The precise host class and uniform hitting-time assertion above are the target; no historical-priority claim is made.

- A. Lew, E. Nevo, Y. Peled and O. E. Raz, [Sharp threshold for rigidity of random graphs](https://doi.org/10.1112/blms.12740), Bulletin of the London Mathematical Society, 2023.
- M. Krivelevich, A. Lew and P. Michaeli, [Rigid partitions: From high connectivity to random graphs](https://doi.org/10.1016/j.jctb.2025.07.001), Journal of Combinatorial Theory, Series B, 2025.
- [When does rigidity hit minimum degree d in random subgraphs of dense hosts?](https://bnaskrecki.faculty.wmi.amu.edu.pl/rigidity/kb/problem-dense-host-rigidity-hitting-time.html), independent workshop notes, updated September 2026.

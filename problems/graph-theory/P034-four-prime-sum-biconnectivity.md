# P034 — Four prime sums without cut vertices

<!-- DOSSIER-SUMMARY -->
> **Research question:** For every odd n≥7, do four distinct prime sums suffice to make the graph on [n] 2-vertex-connected?  
> **Formulation:** proved internally. **Novelty:** historical priority unverified; sharp edge connectivity in finite signed-offset graphs; related Toeplitz, Hankel and periodicity literature.  
> **Verified/known progress:** Four prime sums are optimal at every odd order n≥7; with at least k negative and k nonnegative offsets, m≥span(D)−k+1 guarantees exactly the gcd residue components, each k-edge-connected and 2-vertex-connected; the edge threshold is sharp.  
> **Finite evidence:** Elementary parity and induction proofs of the structural theorem; no computation required. The independent all-order four-prime theorem uses effective estimates and exact finite certificates; not yet Lean-formalized.  
> **Symbolic prize:** A Coffee (symbolic) — A construction using four prime sums for every odd order at least seven, or an exceptional order.  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

**Area:** graph theory and number theory. **Status:** proved internally by an unconditional computer-assisted proof; historical priority unverified.

## The question

For a set $S$ of odd primes, let $G_n(S)$ have vertex set $[n]$, with an edge between distinct $i,j$ whenever $i+j\in S$. Call a graph **2-vertex-connected** if it has at least three vertices, is connected, and remains connected after any one vertex is deleted.

**P034.** For every odd $n\ge7$, can four distinct prime sums make $G_n(S)$ 2-vertex-connected?

Equivalently, does the minimum number $\kappa_2(n)$ of prime sums giving 2-vertex-connectivity equal **four for every odd $n\ge7$**?

## Universal theorem

For every odd integer $n\ge7$,

$$
\boxed{\kappa_2(n)=4.}
$$

The [complete proof](../../theorems/P034-universal-four-prime-sum-biconnectivity.md) proves an elementary six-cycle criterion for every four-offset graph with $m\ge3Q$, where $Q$ is the offset span. It combines this with the effective P033 prime-triple proposition and two exact finite certificates: the 1,498 small odd orders and [108 interval palettes](../../experiments/P034_palette_intervals.csv), covering every odd order from 3,003 through 11,057,258,195. This resolves the original problem without requiring the stronger critical-span conjecture.

## Sharp finite-offset theorem

The [elementary parity proof](../../theorems/P034-finite-offset-biconnectivity.md) resolves the stronger structural conjecture. Let $D$ contain at least two negative and two nonnegative integers, let $Q=\max D-\min D$ and $h=\gcd\{t-\min D:t\in D\}$. For every $m\ge Q-1$, the graph $H_m(D)$ has exactly $h$ residue components, each 2-vertex-connected. The bound is sharp for every $Q\ge3$. No finite computation is needed for this structural theorem.

## Sharp higher edge connectivity

The [general theorem](../../theorems/P034-sharp-edge-connectivity.md) proves that, if $D$ contains at least $k$ offsets of each sign (zero counted with the nonnegative offsets), then $m\ge Q-k+1$ guarantees the exact gcd residue components, each $k$-edge-connected and 2-vertex-connected. This threshold is uniformly sharp for edge connectivity. For primitive palettes with exactly $k$ offsets of each sign, $\lambda=\delta=k$.

The proof uses parity and induction on the number of offsets, without finite computation. A rectangular characterization and eventual optimality of $2k$ prime sums for $k$-edge-connectivity follow.

The higher vertex-connectivity conjecture is separately recorded as [P051](P051-sharp-offset-vertex-connectivity.md). It remains open for general $k\ge3$.

The earlier results below are retained for their independent structural content and proof methods.

## Rigorous baseline: four are necessary for odd n

For odd $n\ge5$, the sum $n+1$ is even and greater than two, hence is not prime. Every neighbour of vertex 1 produces an odd prime sum $1+j\le n+1$, therefore $1+j\le n$. Every neighbour of vertex n produces an odd prime sum $n+j\ge n+1$, therefore $n+j\ge n+2$. The sets of labels incident to 1 and to n are thus **disjoint**.

In a 2-vertex-connected graph every vertex has degree at least two. Since a fixed sum label determines at most one neighbour of each vertex, two distinct labels are needed at vertex 1 and two **different** labels are needed at vertex n. Hence $\kappa_2(n)\ge4$ for all odd $n\ge5$, whenever $\kappa_2(n)$ is defined.

For even n the lower bound is **not** valid: $n+1$ may be an odd prime and labels at the two endpoint vertices can overlap. For example $n=4$, the palette $\{3,5,7\}$ gives a 4-cycle and is 2-vertex-connected.

The restriction $n\ge7$ is essential: at $n=5$, vertex 5 has only the prime-sum neighbour 2 (because the possible sums are 6,7,8,9,10). Thus no palette of any size can give degree two at vertex 5.

## Infinitely many odd orders

**Theorem (computer-assisted corollary).** There are infinitely many odd integers $n$ with

$$
\boxed{\kappa_2(n)=4.}
$$

The [complete argument](../../theorems/P034-infinitely-many-four-prime-biconnected.md) combines the four-label even-order Hamiltonian construction of Chen–Fu–Guo with the unconditional bounded-prime-gap theorem. If the even-order graph on $[2m]$ has a Hamiltonian cycle using prime sums $a,b,2m+a,2m+b$ with $3\le a<b$, the vertex $2m+1$ attaches to distinct vertices $a-1$ and $b-1$. The resulting odd-order graph is 2-vertex-connected.

For every even gap $g\le246$ and every reduced residue $i$ modulo $g$, an [exact finite computation](../../experiments/P034_infinite_family_verifier.py) produces primes $3\le a\le241$ and $a+g$ satisfying $\gcd(g/2,(i-a)/2)=1$. The $6{,}171$ checked cases remove the possible small-label exception $a=1$ from the even-order construction. This is a finite computation within an unconditional mathematical proof, not an assertion of independent historical novelty.

### An alternative infinite-family proof

The [one-consecutive-pair theorem](../../theorems/P034-one-consecutive-pair-and-prime-gaps.md)
establishes that two consecutive negative offsets suffice for
2-vertex-connectivity at the critical interval length, regardless
of the gap between the two nonnegative offsets. By reflection, the
same holds when only the nonnegative pair is consecutive.

Fix the twin primes $269,271$. For infinitely many prime pairs
$r<s$ with $s-r\le246$, put $n=s-270$. The four sums

$$
269,\quad271,\quad r,\quad s
$$

give a 2-vertex-connected $G_n(S)$ for all sufficiently large such
$n$. The proof uses the unconditional Polymath8b prime-gap theorem
and the explicit spanning ear construction. It does **not** use the
6,171-case modular certificate from the earlier independent proof.
This infinite-family argument is independent of the later universal theorem.

## Finite evidence and witness method

A [self-contained exact verifier](../../experiments/P034_verify_odd_7_to_3001.py) establishes a four-prime 2-vertex-connected palette for each of the $1{,}498$ odd orders $7\le n\le3001$. For each order it examines pairs among the five nearest primes at or below $n$ and the five nearest primes above $n$; at most 11 palettes are tested before finding a witness. The algorithm checks primality and the absence of articulation vertices using integer arithmetic and depth-first low-link values.

Representative witnesses:

| $n$ | Four prime sums |
|---:|---|
| 7 | 5, 7, 11, 13 |
| 39 | 31, 37, 41, 43 |
| 101 | 97, 101, 103, 107 |
| 1001 | 991, 997, 1009, 1013 |
| 2001 | 1997, 1999, 2003, 2011 |
| 3001 | 2999, 3001, 3011, 3019 |

The finite check establishes precisely the stated range; it is not a universal proof.

## Predecessors and novelty risk

The complete prime-sum graph and its Hamiltonian questions have an established literature, including [Chen–Fu–Guo (2021)](https://doi.org/10.1007/s00373-020-02241-1) and [Croot–Jin (2026)](https://doi.org/10.1007/s00373-025-02999-2). The existing [P033](P033-prime-sum-three-palette.md) deals with **connectivity** using three labels; that does not imply 2-vertex-connectivity. The established even-order construction of Chen–Fu–Guo yields the infinite family above, but does not settle every odd order. In particular, central three-sum palettes with one sum above n typically give vertex n degree one.

The original question concerns the *sparse-label 2-vertex-connectivity extremum*; the prime-sum graph itself is an established object. A specialist priority check against rainbow/Hamiltonian prime-set literature remains mandatory.

## Interval-reflection reduction

For odd $n=2m+1$, write the odd vertices as $n-2k$ ($0\le k\le m$) and the even vertices as $2j+2$ ($0\le j<m$). A prime sum label $s$ is equivalent to the integer offset

$$
d_s=\frac{s-(n+2)}2.
$$

The edge relation becomes $j-k=d_s$. The [exact graph isomorphism and residue obstruction](../../theorems/P034-four-offset-graph-reduction.md) show that any connected four-label palette must satisfy

$$
\gcd(d_2-d_1,d_3-d_1,d_4-d_1)=1.
$$

The four labels necessarily yield two negative and two nonnegative offsets. Put $Q=d_4-d_1$. The [extension proposition](../../theorems/P034-four-offset-graph-reduction.md#extension-stability) proves that, once $H_m(D)$ is 2-vertex-connected for any $m\ge Q-1$, it remains so for every larger $m$. Thus the statement for all $m\ge Q-1$ is equivalent to its critical case $m=Q-1$.

**Bounded-span theorem (computer-assisted).** If $Q\le50$ and the three offset differences have gcd one, the graph is 2-vertex-connected for **every $m\ge Q-1$**. Its exact [finite certificate](../../experiments/P034_critical_span_certificate.py) verifies all $211{,}587$ qualifying quadruples at the critical size; the extension proposition then covers arbitrarily large $m$. The general assertion now follows from the sharp finite-offset theorem. There is also an [elementary arbitrary-span family](../../theorems/P034-four-offset-graph-reduction.md#an-unbounded-span-family): for every $a\ge2$ and $e\ge0$, the offsets $\{-a,-a+1,e,e+1\}$ give a 2-vertex-connected graph for all $m\ge a+e$. The proof constructs a cycle through all but one vertex and attaches the remaining vertex to two points of that cycle. This strengthens the earlier finite test of 47,162 width-parameter patterns and does not resolve P034 for all odd $n$.

If the proposed sufficient condition holds in general, the existing P033 prime-palette density theorem implies P034 for **every sufficiently large odd order**, not merely infinitely many odd orders. The implication is now unconditional; the original all-order proof remains independent of the sharper theorem.

## Exact connectivity and divisible-gap cases

Write the offsets as $D=\{-a,-a+u,b-v,b\}$, where
$a\ge u+1$, $b\ge v$ and $Q=a+b$.

**Theorem.** The graph $H_m(D)$ has exactly

$$
\gcd(Q,u,v)
$$

connected components for every $m\ge Q-1$. Thus the gcd-one
obstruction is also **sufficient for ordinary connectivity**,
for arbitrary offset spans.

**Divisible-gap theorem.** If one of the within-pair gaps $u,v$
divides the other, then

$$
H_m(D)\text{ is 2-vertex-connected}
\quad\Longleftrightarrow\quad
\gcd(Q,u,v)=1\qquad(m\ge Q-1).
$$

Both statements have complete elementary proofs in the
[residue-path theorem note](../../theorems/P034-residue-path-connectivity-and-divisible-gaps.md).
The proof uses the Fine–Wilf connectivity principle for residue
graphs and an intersection-of-paths criterion for absence of
bridges. The equal-gap case $u=v=d$ is included for every $d\ge1$,
with no bound on the span.

These residue-path results do not on their own settle the prime-label requirement. The parity proof now covers all within-pair gaps.

## Cubic kernels and finite reduction at fixed gaps

For $D=\{-a,-a+u,b-v,b\}$, the critical graph on $2(a+b)-1$
vertices has exactly $2(u+v-1)$ degree-three vertices and all
other vertices have degree two. When $\gcd(a+b,u,v)=1$, suppressing
the degree-two vertices gives a connected cubic multigraph;
the original graph is 2-vertex-connected exactly when this
kernel has no bridges.

The [periodicity lemma](../../theorems/P034-cubic-kernels-and-periodicity.md)
reduces every fixed-gap pair $(u,v)$ to the finite rectangle

$$
u+1\le a\le2u+v-1,\qquad
v\le b\le2v+u-2.
$$

An exact [certificate](../../experiments/P034_cubic_kernel_rectangle.py)
verifies all $318{,}150$ gcd-one representative configurations
with $1\le u,v\le24$. Hence for these gap sizes,
the critical graph is 2-vertex-connected **for every permissible
$a,b$ with gcd one**, including arbitrarily large offset spans.
The parity proof now covers unbounded gaps.

The same structural note exhibits a critical graph on 13 vertices
whose cubic kernel is the Petersen graph. Since that kernel is
non-Hamiltonian, Hamiltonicity of all cubic kernels is not a
possible route to the general conjecture.

## Status of the structural theorem

Both the original P034 problem and the critical-span structural conjecture are resolved internally. The latter extends to arbitrary finite offset sets with at least two offsets of each sign; every residue component is 2-vertex-connected at the sharp threshold.

Historical novelty of the universal prime-sum theorem and the structural results requires specialist comparison with prime-sum Hamiltonicity and bounded-label graph constructions. Neither the universal prime-sum theorem nor the structural offset theorems have been formalized in Lean. Historical priority and publication remain separate matters.

## Manuscript

[Sharp edge connectivity of finite bipartite offset graphs](../../manuscripts/P034/README.md) was submitted to the *Journal of Graph Theory*. Submission does not imply acceptance or publication. The higher vertex-connectivity conjecture P051 remains open.

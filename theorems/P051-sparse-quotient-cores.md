# Sparse quotient cores and deletion-resistant blocks

Consider the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md) for finite bipartite offset graphs. The [path contraction lemma](P051-full-residue-shifts.md) reduces the conjecture, for a qualifying opposite-sign pair, to vertex connectivity of a graph on cyclic residues. Its full shifts need not by themselves give the required connectivity.

## Complete-shift separators

Let $J$ be a graph on the finite cyclic group $G$, containing the Cayley graph with symmetric generating set $S$ including zero (loops omitted). Write $d=|S|-1$ and assume $|G|>k$.

**Proposition 1.** If $d\ge k$ and $X$ separates $J$ with $|X|<k$, there is a subgroup $H$ of order between $d-k+2$ and $k-1$ and a nonempty union $U$ of its cosets such that $U+S\ne G$ and $(U+S)\setminus U\subseteq X$.

**Proof.** Take a component $A$ of $J-X$. Then $A+S\subseteq A\cup X$ and $A+S\ne G$. Put $H=\mathrm{Stab}(A+S)$. Kneser's addition theorem gives

$$
|X|\ge |A+H|-|A|+|S+H|-|H|.
$$

Since $|S+H|\ge d+1$, this implies $|H|\ge d-k+2$. Since $S$ generates $G$ and $H$ is proper, $|S+H|\ge2|H|$, so $|H|\le k-1$. Put $U=A+H$. Then $U+S=A+S$, proving the assertion. $\square$

The Cayley subgraph itself is $k$-vertex-connected if and only if

$$
|S+H|-|H|\ge k
$$

for every subgroup $H$ with $S+H\ne G$. Necessity follows by deleting $(S+H)\setminus H$; sufficiency follows by applying Kneser's inequality to a component after a putative deletion. The condition for a complete graph is vacuous, since $|G|>k$.

## Two-gap criterion

**Theorem 2.** Suppose $k=2r+1$, $r\ge1$, and $J$ contains the $r$-th power of a spanning cycle of length $L\ge2r+2$. Then $J$ is $k$-vertex-connected if and only if, for every deletion consisting of two runs of $r$ consecutive cycle vertices with two nonempty surviving arcs, there is an edge joining the arcs.

**Proof.** Surviving vertices in successive cyclic order are adjacent in the cycle power unless the intervening gap has at least $r$ deleted vertices. If at most one such gap exists, the surviving vertices are connected. A deletion of at most $2r$ vertices that disconnects the cycle power must therefore consist of exactly two gaps, each of length $r$, separated by nonempty surviving arcs. The arcs are internally connected, and an edge between them is precisely the condition that their union be connected in $J$. $\square$

**Corollary.** Suppose $J$ is the $r$-th power of the cycle on $\mathbb Z/L\mathbb Z$, augmented by a subset of the undirected chords $\{x,x+r+1\}$. Put

$$
M=\{x:\{x,x+r+1\}\notin E(J)\}.
$$

Then $J$ is $(2r+1)$-vertex-connected if and only if the cyclic distance between any two members of $M$ is at most $r$.

**Proof.** If a separator has two gaps of length $r$, let their preceding surviving vertices be $x,y$. Their cyclic distance is at least $r+1$. A chord of length $r+1$ joins the arcs if and only if it bypasses one of the two gaps, since every other crossing requires more than $r+1$ steps in the corresponding cyclic direction. Conversely, if two missing starts have cyclic distance at least $r+1$, delete the next $r$ vertices after each. The remaining arcs are nonempty and no chord joins them. This remains valid when $L=2r+2$, in which case the two bypass chords coincide. $\square$

The corollary remains sufficient when longer chords are also present.

For example, take $D=\{-3,-2,-1,0,1,4\}$, $k=3$ and $m=5$. The pair $(-1,4)$ satisfies the local path conditions and gives a quotient on five residues containing the ordinary cycle and all distance-two chords except $\{4,1\}$. The corollary proves three-vertex-connectivity. The complete-shift core alone has degree two.

## Deletion-resistant blocks

Call a nonempty vertex set $B$ resistant to fewer than $k$ deletions if its induced subgraph remains nonempty and connected after deletion of any fewer than $k$ vertices. In particular $K_k$ qualifies, even though its usual vertex connectivity is $k-1$.

**Theorem 3.** Suppose a graph $J$ has a partition into such blocks and $|V(J)|>k$. Then $J$ is $k$-vertex-connected if and only if for every nontrivial bipartition of the blocks, the edges joining the two unions contain a matching of size at least $k$.

**Proof.** Every block survives connected and nonempty after fewer than $k$ deletions. If the remaining graph is disconnected, its components partition the surviving blocks. Thus the deleted vertices meet every edge between the two corresponding unions. Conversely, a vertex cover of the edges between the two unions of blocks disconnects the graph if the cover has fewer than $k$ vertices, since neither union is deleted entirely. These crossing edges form a bipartite graph, and König's matching theorem identifies its minimum vertex-cover size with its maximum matching size. $\square$

Two useful elementary consequences are that resistant sets with at least $k$ common vertices have resistant union, and that a new vertex with at least $k$ neighbours in a resistant set can be added to that set.

As an example, take $D=\{-6,-5,-2,1,4,5\}$, $m=9$, $k=3$. The pair $(-5,4)$ satisfies the local path conditions. The complete shifts on nine residues give the three triangles indexed modulo three. For the singleton block cuts indexed by residues zero, one and two respectively, three-edge matchings are

$$
\{08,32,65\},\qquad
\{10,43,78\},\qquad
\{21,56,80\},
$$

where $uv$ denotes the edge with endpoints $u,v$. These are all nontrivial block cuts up to taking complements. Theorem 3 certifies the full quotient and hence the original graph at the sharp threshold.

## A direct consecutive-core theorem

**Theorem 4.** Suppose $D$ satisfies the sign counts and sharp length hypothesis of the conjecture. If $D$ contains all integers from $-k$ to $k-2$, or all integers from $-k+1$ to $k-1$, then $H_m(D)$ is $k$-vertex-connected.

**Proof.** By reflection of both index intervals, which sends $D$ to $-1-D$, it suffices to treat the first interval. The hypotheses imply $m\ge k$ and $m\ge\max D+1$. Remove $A_0$ and reindex the remaining left vertices by $i-1$. The consecutive offsets in the hypothesis then contain the balanced band graph of differences $-(k-1),\ldots,k-1$ on two parts of length $m$. For each window of $k$ consecutive indices, its two copies induce $K_{k,k}$. These subgraphs are resistant to fewer than $k$ deletions. Consecutive windows overlap in $2(k-1)\ge k$ vertices, so their union is resistant. It covers every vertex except $A_0$. The latter has at least $k$ neighbours from the nonnegative offsets, all within the union. Adjoin it to conclude. $\square$

In particular the sharpness palettes $\{-k,\ldots,-1,0,\ldots,k-2,b\}$, $b\ge k-1$, satisfy the vertex-connectivity conclusion at $m=b+1$.

## A failed expansion bound

A direct Hall-type strengthening does not hold. For $D=\{-5,-4,-2,1,2,4\}$ and $m=7$, the primitive graph satisfies the hypotheses at order three, yet the left indices $0,1,3,6,7$ have exactly the right neighbours $1,2,3,4,5$. Thus even the proposed bound $|N(A)|\ge\min(m,|A|+k-2)$ for nonempty left sets $A$ is false. The vertex-connectivity conjecture is not contradicted.

## Finite evidence

The [verifier](../experiments/P051_sparse_quotient_check.py) checks all primitive minimal palettes through span 13 at orders three and five. The following disjoint categories are assigned in order: translated palette, connected complete-shift certificate, two-gap certificate, minimum-degree certificate, clique growth, residue-block matching.

| Certificate | $k=3$ | $k=5$ |
|---|---:|---:|
| Translated | 169 | 49 |
| Complete shifts | 2,710 | 937 |
| Two-gap | 107 | 11 |
| Minimum degree | 0 | 2 |
| Clique growth | 2 | 2 |
| Block matching | 1 | 0 |
| Uncovered | 0 | 0 |
| Total | 2,989 | 1,001 |

The minimum-degree certificate uses $2\delta(J)\ge L+k-2$: a cut of size $s<k$ would leave two components of order at least $\delta(J)-s+1$, requiring $2\delta(J)+2-s\le L$. The other certificates use the results above and the earlier [translated-palette theorem](P051-cyclic-cores.md).

Independently, all 13,724 next-distance chord selections on cycle powers of orders four through eleven agree with the missing-chord corollary in exact NetworkX connectivity computations.

These finite enumerations do not establish that one of the certificates exists for every palette. The unrestricted conjecture remains open. The underlying results of Kneser and König are classical; no claim of historical originality for the elementary consequences is made.

## Reference

M. DeVos, [Sumsets in Abelian Groups (Kneser's Theorem)](https://www.sfu.ca/~mdevos/notes/comb_numb/notes6.pdf), Theorem 7.1.

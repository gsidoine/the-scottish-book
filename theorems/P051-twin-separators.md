# Twin separators and the limitation of bounded-length detours

Consider the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md) for finite bipartite offset graphs. Throughout, $D$ has exactly three negative and three nonnegative offsets, its difference gcd is one, $Q=\max D-\min D$, and $m=Q-2$, except where more general hypotheses are stated. The [inductive separator theorem](P051-inductive-separator-rigidity.md) applies unconditionally at order three.

## A boundary-colouring test

Suppose $X=\{x,y\}$ is a separator. Put $U=(N(x)\cup N(y))\setminus X$. For an integer $R\ge1$, define a graph on $U$ by joining two vertices when their distance in $H_m(D)-X$ is at most $R$. Each component of this auxiliary graph must be monochromatic in any binary colouring of the surviving vertices that is constant along edges.

Let $\mathcal F$ consist of the five four-offset palettes obtained by omitting one offset of each sign, including an extreme of $D$. By the inductive separator theorem, for each $z\in X$ and $F\in\mathcal F$, the surviving neighbours of $z$ through $F$ must meet both colours. If no binary assignment to the auxiliary components satisfies these ten requirements, $X$ is not a separator. This is a sufficient certificate of nonseparation; a satisfying assignment need not extend to the whole graph.

## Two arithmetic runs

**Lemma 1.** More generally, let $D$ be primitive and be the disjoint union of two finite arithmetic progressions of common step $s\ge2$, each containing a negative and a nonnegative offset, and having different residues modulo $s$. Suppose $m\ge\max(s,-\min D,1+\max D)$. Deleting any set contained entirely in a single residue class of one bipartition part leaves a connected graph.

**Proof.** Partition the left and right vertices separately according to their indices modulo $s$. Every block is nonempty. If the two offset residues are $c_1,c_2$, the quotient is the bipartite graph with edges from left residue $r$ to right residues $r+c_1,r+c_2$. It is a cycle of length $2s$, since primitivity gives $\gcd(s,c_1-c_2)=1$.

Every vertex has a neighbour through each progression. Indeed, its last negative and first nonnegative offsets differ by $s\le m$. For a left vertex the availability intervals of these offsets cover $[0,m]$, and for a right vertex they cover $[0,m-1]$; the stated length bounds guarantee that both offsets fit at their respective ends.

The edges between two adjacent blocks come from one progression. Reindexing their vertices by successive integers turns its biadjacency condition into a difference interval of consecutive integers, of length at least two. The neighbourhood intervals of consecutive left vertices overlap whenever both are nonempty: their untruncated intervals differ by one, and intersecting with a common integer interval preserves a nonempty intersection in this situation. Since no vertex in either block is isolated in this pair of blocks, the graph between them is connected.

After omitting the block containing the deleted set, the remaining blocks form a path in the quotient. Their union is connected by the preceding pairwise connectivity and the nonempty overlaps at intermediate blocks. Every surviving vertex of the omitted block has a neighbour in an intact adjacent block, so it attaches to this union. $\square$

## Exclusion of twin separators

Two distinct vertices are twins if their neighbourhoods coincide.

**Theorem 2.** No pair of twins separates $H_m(D)$.

**Proof.** Suppose such a pair separates the graph. By the inductive separator theorem, both vertices have degree at least four. They belong to the same bipartition part. Let $s$ be the positive difference of their indices. Each common neighbour determines a pair of offsets at distance $s$, so $|D\cap(D+s)|\ge4$. The number of maximal step-$s$ arithmetic runs in $D$ is $6-|D\cap(D+s)|$, hence at most two.

If there is one run, primitivity implies $s=1$. The palette consists of six consecutive integers with the required sign counts. The [translated-palette theorem](P051-cyclic-cores.md) applies.

Suppose there are two runs. There are exactly four offset pairs at distance $s$, all of which are realized by common neighbours.

If both runs have length at least two, each run must contain offsets of both signs. To see this for left twins $A_i,A_{i+s}$, the first offset of a run is available at $A_{i+s}$ but not at $A_i$, and the next offset is available at $A_i$. Thus the first offset is less than $-i$, hence negative. The last offset is available at $A_i$ but not at $A_{i+s}$, and its predecessor is available there; hence the last offset is greater than $m-1-i-s\ge-1$, so nonnegative. For right twins $B_j,B_{j+s}$, the first offset is available at $B_j$ but not at $B_{j+s}$, and the next offset is available at $B_{j+s}$; thus the first offset is less than $j+s-m\le-1$. The last offset is available at $B_{j+s}$ but not at $B_j$, and its predecessor is available at $B_j$, so the last offset is greater than $j\ge0$. Two disjoint maximal runs crossing zero cannot have the same residue modulo their step, since each would contain the same pair of consecutive marks straddling zero. In particular $s\ge2$. The sign counts give $m\ge-\min D$ and $m\ge1+\max D$, and the twin index difference gives $s\le m$. Lemma 1 excludes the separation.

The remaining possibility is a run of five offsets and a singleton $t$. Let $c$ be any offset of the long run. It has at least two offsets of each sign. Every vertex has a neighbour through that run by the availability argument of Lemma 1. Its graph has connected residue blocks comprising left indices congruent to $r$ and right indices congruent to $r+c$ modulo $s$: reindexing within a block gives a consecutive difference interval of length five, so the overlap argument of Lemma 1 applies. If $s=1$, the long run is either $[-3,1]\cap\mathbb Z$ or $[-2,2]\cap\mathbb Z$; the [consecutive-core theorem](P051-sparse-quotient-cores.md) excludes the separation.

Assume $s\ge2$. The singleton matching has at least $2s-1$ consecutive starting indices. Indeed, if $t<0$, the three nonnegative offsets of the run imply $\max D\ge2s$, and the matching length is at least $\max D-1\ge2s-1$. If $t\ge0$, the three negative offsets imply $-\min D\ge2s+1$, and the matching length is at least $-\min D-2\ge2s-1$. Thus the singleton matching contains an edge from every core residue block to its successor under addition of $t-c$ modulo $s$. Primitivity gives $\gcd(s,t-c)=1$. The resulting directed cycle of core blocks is connected after omitting one block (with the single remaining block sufficient when $s=2$).

The twins lie in one core block and neither is incident to a singleton edge, since all four offset pairs arise from the long run. After their deletion every untouched block remains connected, and the singleton matching joins the untouched blocks along the cycle with the damaged block omitted.

Within the damaged block all surviving vertices in the part containing the holes lie in one connected component of the surviving long-run graph. In fact there are no deleted vertices on the opposite side, and the gap between successive surviving reindexed vertices on the deleted side is at most three. Their neighbourhood intervals of length five therefore overlap after truncation. Every surviving vertex on that side has a long-run neighbour. There is at least one such surviving vertex incident to a singleton edge, since that matching covers every residue on both sides and neither twin is incident to it. Its singleton neighbour is in an untouched block, connecting the component to the untouched union.

Every other surviving vertex in the damaged block is on the opposite side and has no surviving long-run neighbour. It had at most two long-run neighbours before deletion, so the established minimum-degree bound of three forces a singleton neighbour. That neighbour is in an untouched block. Consequently the entire surviving graph is connected, a contradiction. $\square$

## No uniform detour radius

**Proposition 3.** For every $t\ge3$, put

$$
D_t=\{-t-1,-t,-1,0,t-1,t\},\qquad m=2t-1.
$$

Then $H_m(D_t)$ is three-vertex-connected. Nevertheless the boundary-colouring test for $X=\{A_1,A_{t+1}\}$ admits a satisfying assignment for every $R<2t-2$. The two vertices also satisfy the preceding inductive degree, terminal and residue restrictions.

**Proof.** The palette consists of two step-$t$ runs $(-t-1,-1,t-1)$ and $(-t,0,t)$. The residue quotient on the two sides is a cycle of length $2t$ with left residue $r$ adjacent to right residues $r,r-1$. All blocks have two vertices except the right block of residue $t-1$, which has one. Between each adjacent pair the bipartite graph is complete: this follows by taking all differences between the indicated representatives. Hence the original graph is a cycle with each vertex replaced by an independent block and each cycle edge by a complete bipartite graph. Deleting at most two vertices can empty at most one block, so the surviving graph is connected. A left vertex adjacent to the singleton block has degree three, giving exact connectivity three.

The vertices $A_1,A_{t+1}$ are twins with common neighbours $B_0,B_t,B_1,B_{t+1}$. Removing the twins empties the left residue block of index one. The quotient of the surviving graph is a path, with the two right blocks of residues zero and one at its endpoints. Thus the distance between any vertex in the first right block and any vertex in the second is exactly $2t-2$. In particular no auxiliary component of radius $R<2t-2$ meets both of these blocks.

Colour the neighbours in right residue zero with zero, and those in right residue one with one. At $A_1$ the corresponding offset sets are $\{-1,t-1\}$ and $\{0,t\}$; at $A_{t+1}$ they are $\{-t-1,-1\}$ and $\{-t,0\}$. None of these four sets can be exhausted by omitting two offsets of opposite signs including an extreme of $D_t$. Thus the boundary-colouring constraints are satisfied. Each of the five smaller palettes contains two consecutive offsets, so all its moduli are one. The twins have degree four and are not terminal vertices. $\square$

In particular a fixed detour radius cannot suffice for the boundary-colouring method even if the original degree, residue and terminal restrictions are imposed. This is a limitation of that certificate, not a counterexample to the conjecture.

## Exact finite checks

The [verifier](../experiments/P051_twin_separator_check.py) enumerates all 12,205 primitive minimal palettes through span 16 and applies the necessary conditions and boundary-colouring test in succession.

| Condition applied | Pairs remaining |
|---|---:|
| None | 3,990,339 |
| Inductive degree, terminal and residue restrictions | 1,057,771 |
| Boundary-colouring radius 4 | 280 |
| Radius 6 | 166 |
| Radius 8 | 36 |

Of the 1,057,771 initial candidates, 104 are twin pairs. Of the 36 radius-eight candidates, 34 are twins and are excluded by Theorem 2. The remaining two have palettes and deleted vertices

$$
\begin{array}{c|c}
D & X\\
\hline
\{-8,-6,-1,1,6,8\} & \{B_1,B_8\}\\
\{-9,-7,-2,0,5,7\} & \{B_5,B_{12}\}
\end{array}
$$

Both satisfy Lemma 1 with $s=7$, since each palette splits into two three-term step-seven runs crossing zero. The verifier also checks unrestricted reachability for all 36 candidates independently, and checks the exact radius threshold in Proposition 3 for $3\le t\le100$.

These finite tests do not establish universal sufficiency of the combined criteria. The general order-three conjecture remains open. Historical priority of the stated finite-offset results has not been established.

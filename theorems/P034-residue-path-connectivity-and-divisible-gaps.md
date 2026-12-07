# Residue paths and connectivity of four-offset graphs

Let $a,b,u,v$ be positive integers with $a\ge u+1$ and $b\ge v$, and put

$$
Q=a+b,\qquad D=\{-a,-a+u,b-v,b\}.
$$

For $m\ge Q-1$, let $H_m(D)$ have vertices
$A_0,\ldots,A_m$ and $B_0,\ldots,B_{m-1}$, with
$A_kB_j$ an edge exactly when $j-k\in D$.

## A residue-incidence lemma

**Lemma 1.** Let $u,v\ge1$, $g=\gcd(u,v)$, and let $I$ be any interval
of at least $u+v-g$ consecutive integers. Form a bipartite
multigraph with left vertices the residues modulo $u$, right
vertices the residues modulo $v$, and an edge for every $t\in I$
joining $t\bmod u$ to $t\bmod v$.
It has exactly $g$ connected components, corresponding to residue
classes modulo $g$.

**Proof.** Translating $I$ only relabels the vertices, and extending
$I$ cannot join distinct residue classes modulo $g$. It therefore
suffices to take $I=[0,u+v-g-1]$.

Every residue modulo $v$ occurs. For $0\le t<u-g$, the integers
$t$ and $t+v$ both belong to $I$ and share a residue modulo $v$.
Consequently the residues $t$ and $t+v$ modulo $u$ are connected.
The permutation $r\mapsto r+v$ of $\mathbb Z/u\mathbb Z$ has precisely
$g$ cycles, one on each residue class modulo $g$. The preceding
connections contain every edge of these cycles except the $g$
edges with starting residues $u-g,\ldots,u-1$. Exactly one edge is
omitted from each cycle, so each resulting class is connected.
All right-side vertices attach to these classes. $\square$

The lemma is the graph-theoretic form of the classical
[Fine–Wilf periodicity principle](https://arxiv.org/abs/0906.1780).

## Exact component count

**Theorem 2.** For every $m\ge Q-1$,

$$
\boxed{c(H_m(D))=\gcd(Q,u,v),}
$$

where $c(G)$ denotes the number of connected components of $G$.

**Proof.** First take $m=Q-1$. Partition the edges of $H_m(D)$ into
the *negative* edges with offsets $-a,-a+u$ and the *positive*
edges with offsets $b-v,b$.

The negative edges form $u$ vertex-disjoint paths, with left
vertices $A_k$ for $a-u\le k\le Q-1$ and right vertices $B_j$ for
$0\le j\le b+u-1$. Two such left vertices on the same path have
indices differing by a multiple of $u$. Index the paths by
$N_i$, $i\in\mathbb Z/u\mathbb Z$, so that

$$
A_k\in N_{k-a\bmod u},\qquad
B_j\in N_{j\bmod u}.
$$

The positive edges form $v$ vertex-disjoint paths, covering
$A_k$ for $0\le k\le a+v-2$ and $B_j$ for
$b-v\le j\le Q-2$. Index them by
$P_t$, $t\in\mathbb Z/v\mathbb Z$, so that

$$
A_k\in P_{k-a+1\bmod v},\qquad
B_j\in P_{j-Q+1\bmod v}.
$$

Each path is connected: successive left vertices on a negative
(resp. positive) path differ by $u$ (resp. $v$), with one right
vertex between them. The union of the two families covers every
vertex and every edge of $H_m(D)$.

Construct the *path-intersection multigraph* $M$ with vertices
$N_i,P_t$ and an edge for each original vertex common to a negative
and a positive path. Because all original path components are
connected, $M$ and $H_m(D)$ have the same number of components.

The intersections at left vertices are precisely
$A_{a+h}$, $-u\le h\le v-2$. They give edges

$$
N_{h\bmod u}\,P_{h+1\bmod v}.
$$

By Lemma 1, these edges form $g=\gcd(u,v)$ connected classes,
indexed by the common condition $t-i\equiv1\pmod g$.

The intersections at right vertices are precisely
$B_j$, $b-v\le j\le b+u-1$. They give edges

$$
N_{j\bmod u}\,P_{j-Q+1\bmod v}.
$$

This second subgraph likewise has $g$ connected classes, indexed
by $t-i\equiv1-Q\pmod g$. Hence the combined graph joins the
first family of residue classes by the translation
$i\mapsto i+Q$ modulo $g$. Its number of connected components is

$$
\gcd(g,Q)=\gcd(Q,u,v).
$$

For $m>Q-1$, all four offsets are congruent modulo
$h=\gcd(Q,u,v)$. An edge $A_kB_j$ therefore satisfies
$j+a\equiv k\pmod h$. Thus no two distinct residue classes of
left vertices can merge.

The passage from $H_m(D)$ to $H_{m+1}(D)$ adds $B_m$ and $A_{m+1}$.
The new vertex $B_m$ has the two old neighbors
$A_{m-b}$ and $A_{m-b+v}$, whose indices differ by $v$.
The new vertex $A_{m+1}$ has the two previously existing neighbors
$B_{m+1-a}$ and $B_{m+1-a+u}$, whose indices differ by $u$.
In both cases the neighbors belong to the same component,
by the established residue classification. Consequently no
components merge, and the component count remains $h$.
$\square$

In particular, the gcd-one obstruction in the
[initial reduction](P034-four-offset-graph-reduction.md#exact-reduction)
is both necessary and sufficient for **ordinary connectivity**
at every $m\ge Q-1$. It does not by itself exclude cut vertices.

## A path-intersection criterion for 2-connectivity

**Lemma 3.** Let $G$ be a connected graph of maximum degree three.
Suppose its edges partition into two families of vertex-disjoint
paths (disjoint within each family), and every path endpoint belongs
to a path of the other family. If the simple path-intersection
graph is 2-vertex-connected, then $G$ is 2-vertex-connected.

**Proof.** Let $e$ lie on a path $R$ in the first family.
The two parts of $R-e$ contain the distinct endpoints of $R$,
which lie on paths $S,T$ of the second family. Since deletion
of the vertex representing $R$ leaves the path-intersection graph
connected, there is a route from $S$ to $T$ through paths other
than $R$. This route lifts to a walk in $G$ joining the endpoints
of $R$ while avoiding every edge of $R$. In particular $e$
is not a bridge. The same argument applies to edges of the
second family.

Thus $G$ is connected and has no bridges. A cut vertex in a
bridgeless connected graph must have at least two incident edges
towards each component of its deletion, so it has degree at
least four. This contradicts the degree bound. $\square$

For the graph $H_{Q-1}(D)$ every vertex has degree two or three:
$A_k$ has both positive edges for $k\le a-2$, both negative
edges for $k\ge a$, and one of each at $k=a-1$; a right
vertex always has one extreme edge and at least one inner edge.
The negative paths have endpoints among
$A_{a-u},\ldots,A_{a-1}$ and $B_b,\ldots,B_{b+u-1}$;
the positive paths have endpoints among
$B_{b-v},\ldots,B_{b-1}$ and $A_{a-1},\ldots,A_{a+v-2}$.
All these endpoints lie in the vertex range of the opposite
path family, so Lemma 3 applies whenever the intersection
graph is 2-vertex-connected.

The path-intersection criterion is sufficient, not necessary. For
$(a,b,u,v)=(3,4,2,3)$, so that $D=\{-3,-1,1,4\}$ and $Q=7$, the
intersection graph has a leaf $P_0$ adjacent only to $N_1$ and hence
has a cut vertex, while $H_6(D)$ is 2-vertex-connected. The latter
is a finite, directly checkable 13-vertex example included in the
[verifier](../experiments/P034_residue_path_certificate.py).
Thus the intersection-graph criterion alone does not resolve the unrestricted gcd-one case. The later [parity theorem](P034-finite-offset-biconnectivity.md) resolves it by a different argument.

## Divisible within-pair gaps

**Theorem 4.** Suppose $u\mid v$ or $v\mid u$. Then, for every
$m\ge Q-1$,

$$
\boxed{
H_m(D)\text{ is 2-vertex-connected}
\quad\Longleftrightarrow\quad
\gcd(Q,u,v)=1.
}
$$

**Proof.** Necessity follows from Theorem 2. If one of $u,v$
equals one, sufficiency is the
[one-consecutive-pair theorem](P034-one-consecutive-pair-and-prime-gaps.md).

It remains to assume $u=d\ge2$ and $v=kd$ with $k\ge1$.
Suppose $\gcd(Q,d)=1$. Consider the path-intersection graph $M$
from Theorem 2. Every positive path class $P_t$ meets at least
one negative path at a left vertex, since the interval of left
intersections contains at least $v$ consecutive indices. It
meets exactly $N_{t-1\bmod d}$ in this way. Similarly the interval
of right intersections contains at least $v$ consecutive indices,
so $P_t$ also meets exactly $N_{t+Q-1\bmod d}$ at right vertices.

These two negative path classes are distinct, because
$Q\not\equiv0\pmod d$. Hence the underlying simple graph of $M$
has vertices $N_i$ ($i\bmod d$) and $P_t$ ($t\bmod kd$),
with each $P_t$ adjacent to

$$
N_{t-1\bmod d}\quad\text{and}\quad N_{t+Q-1\bmod d}.
$$

There are $k$ distinct vertices $P_t$ for every residue $t\bmod d$.
For $d\ge3$, the pairs of negative classes connected via these
positive classes traverse the cycle generated by addition of
$Q$ on $\mathbb Z/d\mathbb Z$. Since $\gcd(Q,d)=1$, this is one
cycle. The incidence graph is obtained by replacing each cycle
edge with $k$ internally disjoint paths of length two, and is
2-vertex-connected. For $d=2$ it is the complete bipartite graph
$K_{2,2k}$, also 2-vertex-connected.

Lemma 3 therefore makes $H_{Q-1}(D)$ 2-vertex-connected.
The [extension proposition](P034-four-offset-graph-reduction.md#extension-stability)
gives the claim for all $m\ge Q-1$.

Finally, index reversal $A_j\mapsto A_{m-j}$ and
$B_j\mapsto B_{m-1-j}$ replaces each offset $d$ with $-d-1$.
It swaps the two within-pair gaps, proving the case $v\mid u$.
$\square$

**Corollary (equal gaps).** For any $d\ge1$ and
$a\ge d+1$, $b\ge d$,

$$
H_m(\{-a,-a+d,b-d,b\})\text{ is 2-vertex-connected}
\quad\Longleftrightarrow\quad
\gcd(a+b,d)=1
$$

for every $m\ge a+b-1$. The case $d>1$ covers arbitrarily
large spans with neither pair of offsets consecutive.

The divisible-gap result is a special case of the later [finite-offset theorem](P034-finite-offset-biconnectivity.md), which resolves the unrestricted gcd-one problem. The
[original four-prime-sum problem](P034-universal-four-prime-sum-biconnectivity.md)
is resolved independently by the long-interval six-cycle theorem and a finite certificate.

## Verification and literature

The [independent finite verifier](../experiments/P034_residue_path_certificate.py)
tests the component formula in 58,905 configurations with
$Q\le35$, the equal-gap biconnectivity criterion in 59,730
configurations with $Q\le90$, the divisible-gap criterion in
100,709 configurations with $Q\le52$, and 1,000 seeded larger-span
component tests. The proofs above do not depend on these checks.

The residue-incidence argument is a direct application of the
classical Fine–Wilf principle; see S. A. Rankin,
[*Fine-Wilf Graphs and the Generalized Fine-Wilf Theorem*](https://math.colgate.edu/~integers/vol13),
*Integers* **13** (2013), Article A46. Related finite Toeplitz
connectivity literature includes S. Akbari, S. H. Ghorban,
S. Malik and S. Qajar,
[*Conditions for regularity and for 2-connectivity of Toeplitz graphs*](https://combinatorialpress.com/um/vol110/),
*Utilitas Mathematica* **110** (2019), 305–314.

Historical originality of the present bipartite signed-offset
formulations is **not certified**; no journal-publication claim is made.

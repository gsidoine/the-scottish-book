# Cubic kernels of four-offset graphs

Let $a,b,u,v$ be positive integers satisfying $a\ge u+1$ and
$b\ge v$. Put

$$
Q=a+b,\qquad D=\{-a,-a+u,b-v,b\}.
$$

As previously, $H_m(D)$ is bipartite with vertices
$A_0,\ldots,A_m$ and $B_0,\ldots,B_{m-1}$, and
$A_kB_j$ is an edge if and only if $j-k\in D$.

The [exact residue-path theorem](P034-residue-path-connectivity-and-divisible-gaps.md)
gives $c(H_{Q-1}(D))=\gcd(Q,u,v)$. The present results concern
the remaining 2-vertex-connectivity question.

## Cubic reduction

**Proposition 1.** Every vertex of $H_{Q-1}(D)$ has degree two or
three. Its degree-three vertices are exactly

$$
\begin{aligned}
&A_{a-u},\ldots,A_{a-2},\quad A_a,\ldots,A_{a+v-2},\\
&B_{b-v},\ldots,B_{b-1},\quad B_b,\ldots,B_{b+u-1}.
\end{aligned}
$$

Consequently there are precisely $2(u+v-1)$ such vertices.

**Proof.** An $A_k$ has edges with offsets $-a,-a+u,b-v,b$
respectively when

$$
k\ge a,\quad k\ge a-u,\quad
k\le a+v-2,\quad k\le a-2.
$$

These inequalities give the asserted degrees on the left.
Similarly, a $B_j$ has those four edges respectively when

$$
j\le b-1,\quad j\le b+u-1,\quad
j\ge b-v,\quad j\ge b.
$$

These give the claimed right-side degrees. Their counts are
$(u-1)+(v-1)+v+u=2(u+v-1)$. $\square$

Suppose $\gcd(Q,u,v)=1$. Then $H_{Q-1}(D)$ is connected, and
suppressing its degree-two vertices gives a connected cubic
multigraph $K(a,b;u,v)$ on $2(u+v-1)$ vertices. A maximal path
whose internal vertices have degree two becomes one edge;
parallel edges and loops are retained when they occur.

**Corollary 2.** If $\gcd(Q,u,v)=1$, then

$$
H_{Q-1}(D)\text{ is 2-vertex-connected}
\iff K(a,b;u,v)\text{ has no bridges}.
$$

**Proof.** Subdivision preserves bridges. In a connected graph
of maximum degree three, a cut vertex forces a bridge:
otherwise each component after its deletion would require
at least two incident edges, giving degree at least four.
The equivalence follows. $\square$

Thus the relevant cubic kernel has a number of vertices depending
only on $u+v$, not on $Q$.

## Periodicity up to subdivision

**Lemma 3.** Assume $\gcd(Q,u,v)=1$.

(a) If $a\ge2u$, then $K(a,b;u,v)$ and
$K(a+v,b;u,v)$ are isomorphic.

(b) If $b\ge2v-1$, then $K(a,b;u,v)$ and
$K(a,b+u;u,v)$ are isomorphic.

In each case the isomorphism preserves the labels
$A_{k-a}$ or $B_{j-b}$ of degree-three vertices, with
the corresponding updated values of $a$ and $b$.

**Proof.** Split the edges into the *negative* pair
$-a,-a+u$ and the *nonnegative* pair $b-v,b$. Each pair
forms a vertex-disjoint union of paths.

The $v$ nonnegative paths, indexed by $0\le r<v$, have the form

$$
B_{b-v+r},A_r,B_{b+r},A_{r+v},
B_{b+r+v},A_{r+2v},\ldots,A_{\rho_r},
$$

where $\rho_r$ is the unique integer in
$[a-1,a+v-2]$ congruent to $r$ modulo $v$. Terms are
truncated at the indicated endpoint. The $u$ negative paths,
indexed by $0\le r<u$, have the form

$$
A_{a-u+r},B_r,A_{a+r},B_{r+u},
A_{a+r+u},\ldots,B_{\sigma_r},
$$

where $\sigma_r$ is the unique integer in
$[b,b+u-1]$ congruent to $r$ modulo $u$.

A vertex common to the two path families is either one
of the degree-three vertices in Proposition 1 or the single
degree-two vertex $A_{a-1}$. The latter is an endpoint of
one path in each family. Consequently the cubic kernel is
determined by the orders of these common vertices along the
arithmetic paths, after suppressing degree-two stretches.

Replace $a$ by $a+v$. The negative paths correspond exactly
under $A_k\mapsto A_{k+v}$, $B_j\mapsto B_j$.
On each nonnegative path the labels of the $B$-type
degree-three vertices remain fixed, and the $A$-type labels
shift by $v$. Every $B$-type degree-three vertex on such a
path either is its initial vertex or occurs next to an
$A_k$ with $k\le u-1$. Every $A$-type degree-three vertex
has index $k\ge a-u\ge u$. Hence all $B$-type degree-three
vertices precede the $A$-type degree-three vertices in
the path order. The replacement adds a two-edge degree-two
stretch between these portions but does not change the
order or incidence of their common vertices. It also maps
$A_{a-1}$ to $A_{a+v-1}$, preserving its endpoint incidence.
This proves (a).

For (b), the nonnegative paths correspond exactly under
$A_k\mapsto A_k$, $B_j\mapsto B_{j+u}$.
The negative paths gain a two-edge stretch. Along any such
path, the $A$-type degree-three vertices have index at
most $a+v-2$. Every $B$-type degree-three vertex $B_j$
has $j\ge b-v\ge v-1$. If it is not terminal on its
negative path, its successor is $A_{a+j}$, with index
at least $a+v-1$; if it is terminal, no vertices follow.
Thus all $A$-type degree-three vertices precede all
$B$-type degree-three vertices. Their order and incidence,
including that of $A_{a-1}$, are preserved by the extension.
This proves (b). $\square$

**Corollary 4 (finite reduction for fixed gaps).** For fixed
$u,v\ge1$, the unrestricted critical-size assertion

$$
\gcd(a+b,u,v)=1\implies
H_{a+b-1}(\{-a,-a+u,b-v,b\})\text{ is 2-vertex-connected}
$$

for every $a\ge u+1$, $b\ge v$ is equivalent to the same
assertion restricted to

$$
\boxed{
u+1\le a\le2u+v-1,\qquad
v\le b\le2v+u-2.
}
$$

**Proof.** If $a\ge2u+v$, replace $a$ by $a-v$.
If $b\ge2v+u-1$, replace $b$ by $b-u$.
Each reduction preserves $\gcd(a+b,u,v)$ and, by Lemma 3,
the cubic kernel. Repeating gives the stated finite rectangle.
The reverse implication is immediate. $\square$

There are exactly $(u+v-1)^2$ representative pairs $(a,b)$
for each fixed $(u,v)$.

## A computer-assisted infinite-family theorem

**Theorem 5.** Suppose $1\le u,v\le24$,
$a\ge u+1$, $b\ge v$ and $\gcd(a+b,u,v)=1$. Then

$$
H_m(\{-a,-a+u,b-v,b\})
\text{ is 2-vertex-connected for every }m\ge a+b-1.
$$

**Proof.** The [exact standard-library verifier](../experiments/P034_cubic_kernel_rectangle.py)
enumerates the complete rectangle in Corollary 4 for
every $1\le u,v\le24$. It examines $386{,}976$
parameter quadruples, of which $318{,}150$ satisfy the
gcd-one condition; all qualifying critical graphs pass
the articulation-point test. Corollary 4 extends the result
to all $a,b$ with these gaps, and the
[extension proposition](P034-four-offset-graph-reduction.md#extension-stability)
extends it to every $m\ge a+b-1$. $\square$

The finite computation is an explicit component of this
theorem's proof, not evidence for the same statement
with unrestricted $u,v$. Unlike the earlier span-at-most-50
result, the conclusion permits **arbitrarily large span** and
nondivisible gaps.

## A Petersen cubic kernel

**Proposition 6.** The cubic kernel of

$$
H_6(\{-3,-1,0,4\})
$$

is the Petersen graph.

**Proof.** Here $(a,b,u,v)=(3,4,2,4)$ and $Q=7$.
The degree-two vertices are $A_0,A_2,A_6$.
Suppress them. The remaining ten vertices form the
following two disjoint five-cycles:

$$
A_1,B_1,B_2,A_3,B_0,A_1
$$

and

$$
B_5,A_5,B_4,A_4,B_3,B_5.
$$

There are five additional edges joining the corresponding
vertices in these displayed orders:

$$
A_1B_5,\quad B_1A_4,\quad B_2A_5,\quad
A_3B_3,\quad B_0B_4.
$$

The second five-cycle has order $0,2,4,1,3$ relative
to the corresponding-spoke labels of the first.
These are exactly the edges of the generalized Petersen
graph $G(5,2)$, the Petersen graph. $\square$

The Petersen graph is not Hamiltonian. Thus a universal
proof asserting that every connected critical cubic
kernel is Hamiltonian is impossible. The example
concerns **integer offsets**; it does not assert that
the four corresponding sums are prime.

## Status and references

The universal four-offset 2-connectivity conjecture at critical size is resolved for arbitrary gaps by the [elementary parity theorem](P034-finite-offset-biconnectivity.md). The [original prime-sum problem](P034-universal-four-prime-sum-biconnectivity.md) is resolved separately by a long-interval argument. The periodicity lemma
and cubic reduction are elementary; Theorem 5 has an
exact finite-computation dependency. No historical
priority is asserted for these statements.

Relevant predecessors include S. Nicoloso and
U. Pietropaoli, [*Bipartite finite Toeplitz graphs*](https://doi.org/10.1016/j.dam.2013.05.020),
*Discrete Applied Mathematics* **165** (2014), 233–244;
S. Akbari, S. H. Ghorban, S. Malik and S. Qajar,
[*Conditions for regularity and for 2-connectivity of Toeplitz graphs*](https://combinatorialpress.com/um/vol110/),
*Utilitas Mathematica* **110** (2019), 305–314;
and the classical [Petersen graph](https://mathworld.wolfram.com/PetersenGraph.html).

# Full residue shifts and higher vertex connectivity of offset graphs

A sufficient condition for [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md)
is obtained by contracting the paths of two offsets.

## A path contraction lemma

Let $k\ge3$. Partition a finite graph into vertex-disjoint paths, with
singletons allowed. Let $J$ be the simple quotient graph, with an edge
whenever an edge of the original graph joins two distinct paths.
Suppose every component of $J$ is $k$-vertex-connected. Suppose also
that every vertex of the original graph has neighbours in at least
$k-2$ other paths, and that every path endpoint has neighbours in at
least $k-1$ other paths (a singleton counts as an endpoint).

**Lemma.** Every component of the original graph is $k$-vertex-connected.

**Proof.** Work within one quotient component and delete a set $X$
of at most $k-1$ vertices. Let $s$ be the number of paths meeting $X$.
The untouched paths form a connected nonempty subgraph, since
deleting their $s$ complementary quotient vertices leaves a connected
nonempty graph. A path with exactly one deleted vertex has the
property that every surviving path fragment contains an original
endpoint. Such an endpoint has neighbours in at least $k-1>s-1$
other paths, so some neighbour belongs to an untouched path.
If a path has at least two deleted vertices, then $s\le k-2$.
Every surviving vertex of that path has neighbours in at least
$k-2>s-1$ other paths and hence in an untouched path.
Every surviving vertex therefore belongs to the same component.
The original component has more than $k$ vertices, since its
quotient does. $\square$

## A full-shift criterion

Let $c\ge1$, $p\ge0$, and let $N,P$ be finite sets of positive integers
of cardinality $k-1$ each. Put

$$
D=\{-c,p\}\cup\{-c-t:t\in N\}\cup\{p+t:t\in P\},
\qquad L=c+p.
$$

Assume $m\ge Q-k+1$, where $Q=L+\max N+\max P$.
Require the residues of the $2k-1$ integers in
$\{0\}\cup(-N)\cup P$ to be pairwise distinct modulo $L$.

Define the set of full shifts

$$
U=(N\cap P)
\cup\{t\in N:m-c-t+1\ge L\}
\cup\{t\in P:m-p-t\ge L\}.
$$

Let $d$ be the number of distinct residues in
$\{t,-t:t\in U\}$ modulo $L$.

**Theorem.** If

$$
\gcd(L,U)=\gcd(L,N\cup P)
\quad\text{and}\quad
2(d+1)\ge3k,
$$

then every component $C$ of $H_m(D)$ satisfies

$$
\kappa(C)=\lambda(C)=\delta(C)=k.
$$

Here the gcd of $L$ and a set is the gcd of $L$ and all its elements.

**Proof.** Put $W=m-L$. Since each gap set contains $k-1$ positive
integers, $W\ge\max(\max N,\max P)$ and $m\ge L$.

The two offsets $-c,p$ partition the vertices into paths indexed
by residues modulo $L$, with labels $i$ on $A_i$ and $j+c$ on $B_j$.
Indeed, successive left vertices in a label class are joined by the
two-edge path $A_i,B_{i+p},A_{i+L}$. Every right vertex attaches to
at least one left vertex: if $j\ge p$ use $A_{j-p}$, otherwise use
$A_{j+c}$. The two-offset graph has maximum degree two and has no
cycle, since successive left indices on a path without backtracking
differ by $L$ in a fixed direction. Every label occurs.

For $t\in N$, the matching of offset $-c-t$ projects to edges from
$x$ to $x+t$ for $c\le x\le m-t$, with indices taken modulo $L$.
For $t\in P$, the matching of offset $p+t$ projects to the same
shift for $0\le x\le m-1-p-t$.
An interval of at least $L$ consecutive indices covers every
residue. When $t\in N\cap P$, the union of these two intervals covers
every integer from $0$ to $m-t$: the first interval starts at $c$,
and the second ends at $c+W-1-t\ge c-1$. Moreover $m-t\ge L$.
Thus every $t\in U$ realizes the full undirected residue shift.

The quotient contains the Cayley graph on $\mathbb Z/L\mathbb Z$
with generators $\{\pm t:t\in U\}$. Its components have degree $d$.
The gcd condition ensures that they are exactly the components of
the full quotient, because all quotient edges have increments from
$\{\pm t:t\in N\cup P\}$. Each Cayley component is vertex-transitive.
The Mader–Watkins bound for the vertex connectivity of a connected
$d$-regular vertex-transitive graph (here $d\ge4$) gives at least
$2(d+1)/3\ge k$. Adding quotient edges within components preserves
this connectivity.

By residue injectivity, the noncentral edges incident to a given
vertex enter distinct other paths. The minimum degree bound from
the [sharp edge-connectivity theorem](P034-sharp-edge-connectivity.md)
is $k$. Each vertex has at most two central edges, and a path endpoint
at most one. The contraction lemma applies.

Finally, put $h=\gcd(L,N\cup P)$. In each component take its first
left representative $A_r$, $0\le r<h$, and first right
representative $B_s$, $0\le s<h$, with $s+c\equiv r\pmod h$.
If $A_r$ has no negative-offset neighbour then its degree is at
most $k$. Otherwise such a neighbour must be $B_s$, with $s<r$.
In that case $B_s$ has no nonnegative-offset neighbour, since
its left neighbours from those offsets would have index at most
$s<r$. Thus each component contains a vertex of degree at most
$k$. Combining this with vertex connectivity at least $k$ and
$\kappa(C)\le\lambda(C)\le\delta(C)$ gives equality. $\square$

## Paired gaps

**Corollary.** Suppose $S\subset\mathbb Z_{\ge0}$ has $k$ elements,
including zero, and let

$$
D=\{-c-t:t\in S\}\cup\{p+t:t\in S\}.
$$

If the $2k-1$ integers in $S\cup(-S)$ have distinct residues modulo
$L=c+p$, then the conjectured sharp length bound suffices, and every
component has vertex connectivity, edge connectivity and minimum
degree equal to $k$.

**Proof.** Take $N=P=S\setminus\{0\}$ in the theorem. All nonzero
gaps are full shifts, $d=2k-2$, the gcd condition is automatic, and
$2(d+1)=4k-2\ge3k$. $\square$

For example, $S=\{0,u,\ldots,(k-1)u\}$ satisfies the condition if
$L/\gcd(L,u)\ge2k-1$. No individual matching is required to cover
all residues. The paired intervals may jointly realize the shift
even when both matchings have length less than $L$.

The full-shift criterion is not proved necessary. For general
palettes, incomplete residue shifts and collisions of noncentral
neighbour classes remain obstructions to this argument.

## Finite checks and reference

The [finite verifier](../experiments/P051_gap_quotient_check.py)
checks the quotient coverage, local path conditions and exact
componentwise vertex connectivity for generated examples at
$m=Q-k+1$. These tests are not used in the proof.

M. E. Watkins, [*Connectivity of transitive graphs*](https://doi.org/10.1016/S0021-9800(70)80005-9),
J. Combinatorial Theory **8** (1970), 23–29.
See also A. Hellwig and L. Volkmann,
[*Maximally edge-connected and vertex-connected graphs and digraphs: A survey*](https://doi.org/10.1016/j.disc.2007.06.035),
Discrete Math. **308** (2008), 3265–3296.

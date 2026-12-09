# Primitive reduction and incomplete-shift bridges

Consider the sharp vertex-connectivity conjecture for [finite bipartite offset graphs](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). Write $Q=\max D-\min D$ and assume at least $k$ offsets of each required sign, with $k\ge3$ and $m\ge Q-k+1$.

## Primitive reduction

**Proposition 1.** For a fixed $k\ge3$, the conjecture for primitive palettes implies the conjecture for all palettes. In fact any counterexample of minimum span is primitive.

**Proof.** Let $h=\gcd\{d-\min D:d\in D\}>1$. By the [component classification and minimum-degree theorem](P034-sharp-edge-connectivity.md), a component has vertices $A_{r+hi}$ and $B_{s+hj}$, where $0\le r,s<h$ and the indices $i,j$ range over initial intervals of lengths $u,v$. Reindexing gives the primitive offset palette

$$
E=\{(d+r-s)/h:d\in D\},
\qquad \operatorname{span}(E)=Q/h.
$$

The part sizes satisfy $|u-v|\le1$ and $\min(u,v)\ge\lfloor m/h\rfloor$. If necessary exchange the parts, negating $E$, so that $u\ge v$. If $u=v+1$, the degree bound at the first and last left vertices implies at least $k$ nonnegative and $k$ negative offsets. If $u=v$, the same vertices imply at least $k$ nonnegative and $k$ nonpositive offsets. Since $|E|\ge2k$, at least one of the strictly positive and strictly negative sets has cardinality at least $k$; exchanging parts if necessary gives the required sign counts.

Set $t=u-1$. The rectangular component contains $H_t(E)$ on the initial intervals of lengths $t+1,t$, with at most one additional right vertex. Moreover

$$
t\ge\lfloor m/h\rfloor-1
\ge Q/h-\lceil(k-1)/h\rceil-1
\ge Q/h-k+1.
$$

The final inequality holds for $k\ge3,h\ge2$. The conjecture for primitive palettes of smaller span gives $k$-vertex-connectivity of $H_t(E)$, whose gcd is one. If there is an additional right vertex, all its at least $k$ neighbours lie in this subgraph. Its addition preserves connectivity after fewer than $k$ deletions. $\square$

## Bridging a complete-shift core

**Lemma 2.** Let a graph on $\mathbb Z/L\mathbb Z$ consist of the undirected edges of a Cayley subgraph and additional families of arcs $x\mapsto x+t$, where the starting points of each family range over an interval of consecutive integers modulo $L$. Suppose the Cayley components are $k$-vertex-connected and are the classes modulo $g$, with $g\mid L$. Suppose every family whose increment is not divisible by $g$ contains at least $kg-1$ consecutive starting points. Then each component of the entire graph is $k$-vertex-connected.

**Proof.** Delete fewer than $k$ vertices and colour the surviving vertices with two colours constant along every surviving edge. Each Cayley component survives connected and nonempty, so the colours define a function $f$ modulo $g$. If $f(x)\ne f(x+t)$ for some residue, translation by $t$ changes at least two residues, by equality of the numbers of changes of either colour. Among $kg-1$ consecutive starting points at least $2k-1$ therefore give arcs with opposite core colours. The starting points are distinct modulo $L$, since $L/g>k$ by the Cayley component-size assumption. The ending points are distinct as well. Each deleted vertex meets at most two of these directed arcs, even if two arcs represent the same undirected edge. Fewer than $k$ deletions cannot meet them all. Thus every increment preserves $f$. The function factors modulo the gcd of $g$ and all the increments, so is constant on each component of the full graph. Conversely, edges preserve these gcd classes, and each class has more than $k$ vertices. $\square$

This applies to a two-offset quotient with pair $d<0\le e$, $L=e-d\le m$, by the path description in the [contraction lemma](P051-full-residue-shifts.md). Each offset $u$ supplies arcs of increment $u-d$ with consecutive starting indices, of length $m+1-|u|$ for $u<0$ and $m-u$ for $u\ge0$. A family of length at least $L$ is a complete shift. Complete shifts can also be obtained by combining families as in the full-shift criterion.

If a Cayley subgraph of complete shifts has component connectivity at least $k$, then Lemma 2 replaces the earlier gcd equality condition with the consecutive-length bound for all shifts outside its generated subgroup. The local conditions of the path contraction lemma are still required.

For example, for

$$
D=\{-36,-17,-15,17,21,31\},\quad k=3,\quad m=65,
$$

the pair $(-15,17)$ gives $L=32$. The complete shifts have increments $\pm2,\pm4,\pm14$, generating two components modulo $2$, each of degree six. The Mader–Watkins bound gives their vertex connectivity at least three. The only remaining shift outside this subgroup has increment $-21$ and a family of length $30\ge3\cdot2-1$. The signed gaps $0,-2,-21,4,14$ are distinct modulo $32$, so the local path conditions hold. The original graph is three-connected at the conjectured threshold, although the gcd condition in the previous full-shift criterion does not hold for this pair.

## A length bound for arbitrary palettes

**Corollary 3.** Write $\min D=-a$ and $\max D=b$. Every component is $k$-vertex-connected if

$$
m\ge Q+\min(a-2,b-1).
$$

**Proof.** Contract the extreme pair $(-a,b)$, with $L=Q$. Since $a\ge k$ and $b\ge k-1$, the assumed length is at least $Q$. The nonextreme offsets are pairwise distinct modulo $Q$ and distinct from the central label. Thus the minimum-degree bound gives the local conditions of the path contraction lemma.

If $a\le b$, use the complete shifts from $k-1$ negative offsets other than $-a$. Their matching lengths are at least $m-a+2\ge Q$. Their increments are distinct integers in $[1,a-1]$, strictly less than $Q/2$. If $b<a$, use $k-1$ nonnegative offsets other than $b$. Their matching lengths are at least $m-b+1\ge Q$, and their increments up to sign belong to $[1,b]$, strictly less than $Q/2$.

In either case the Cayley subgraph has degree $2k-2$. Its components are vertex-transitive, so the Mader–Watkins bound gives vertex connectivity at least $k$. Let $g$ be their component modulus. In the first case $a-1\ge(k-1)g$, since the $k-1$ distinct selected increments are positive multiples of $g$. Every nonextreme positive or nonnegative offset has matching length at least $m-b+1\ge2a-1\ge kg-1$, and every negative nonextreme offset is complete. In the second case $b\ge(k-1)g$, and each nonextreme negative offset has matching length at least $m-a+2\ge2b+1\ge kg-1$, while all nonextreme nonnegative offsets are complete. The two extreme offsets have zero increment modulo $Q$. Lemma 2 and the path contraction lemma now apply. $\square$

This length bound is sufficient rather than sharp; it does not reach $Q-k+1$ in general.

## Extended finite evidence

The [C++ verifier](../experiments/P051_primitive_contractions.cpp) examines the dichotomy from the [cyclic-core note](P051-cyclic-cores.md): a minimal palette is translated, or an admissible opposite-sign pair satisfies the local conditions and yields a $k$-vertex-connected quotient. Only primitive palettes are tested here. Quotient connectivity is decided exactly by vertex-splitting max-flow, with minimum-degree and dense-graph shortcuts. For the flow test it suffices to test nonadjacent pairs involving a fixed root and pairs of its neighbours: a cut not containing the root separates it from a vertex; a cut containing the root either separates two surviving neighbours or leaves a component with no surviving root neighbour, which remains separated from the restored root after deleting the other cut vertices.

Exhaustive enumeration at the critical length for spans at most 17:

| $k$ | Primitive palettes | Failures |
|---:|---:|---:|
| 3 | 18,393 | 0 |
| 4 | 43,740 | 0 |
| 5 | 43,758 | 0 |
| 6 | 18,564 | 0 |

The deterministic random tests also accepted 7,229 sampled primitive palettes across orders $3,4,5,6,7,8,10$, and 4,645 sampled primitive palettes obtained by perturbing translated arithmetic progressions across orders $3$ through $12$. Sample counts include possible repetitions. These results are finite evidence and not a proof of the dichotomy.

The unrestricted conjecture remains open. The connectivity input is classical; historical priority for the reductions and consequences above has not been established.

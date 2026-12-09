# Inductive separator rigidity for finite offset graphs

Let $D$ contain exactly $k\ge3$ negative and $k$ nonnegative offsets. Write $\min D=-a$, $\max D=b$, $Q=a+b$ and $m=Q-k+1$. Use the graph $H_m(D)$ of the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). Let $\mathcal F$ consist of the $2k-1$ palettes obtained by omitting a negative offset $u$ and a nonnegative offset $v$, with $u=-a$ or $v=b$.

## Periodic colourings of smaller palettes

**Lemma 1.** Let $F\in\mathcal F$, $c\in F$, and $g=\gcd\{d-c:d\in F\}$. Assign binary colours to all vertices by a function $f$ modulo $g$, using $f(i)$ on $A_i$ and $f(j-c)$ on $B_j$. If this colouring is not constant on each residue component of $H_m(D)$, its bichromatic edges contain a matching of size at least $k$.

**Proof.** All edges of $F$ are monochromatic. An omitted offset $t$ is called active if translation by $t-c$ does not preserve $f$. For a binary function modulo $p$, a translation that changes the function changes at least two residues, since the number of changes from zero to one equals the number from one to zero. Thus an active matching with at least $np-r$ consecutive starting indices, where $n\ge1$ and $0\le r<np$, has at least $2n-r$ bichromatic edges: extend the interval to one of length $np$ and discard at most $r$ edges. The matching of a negative offset $t$ has length $m+1+t$, and that of a nonnegative offset has length $m-t$; here $a\le m$ and $b<m$ by the sign counts.

If neither omitted offset is active, invariance under all offset differences makes $f$ factor through the full component modulus, contrary to the hypothesis.

Suppose exactly one offset is active. Let $p$ be the gcd of $g$ and the difference between the inactive omitted offset and $c$. The function factors modulo $p$ and all offsets other than the active one are congruent modulo $p$. If the active offset is negative, the $k$ nonnegative offsets imply $b\ge(k-1)p$. If it is nonnegative, the $k$ negative offsets imply $a\ge1+(k-1)p$. In either case the active matching has length at least

$$
(k-1)p-(k-2).
$$

Since the active translation changes at least two residues modulo $p$, the matching has at least $2(k-1)-(k-2)=k$ bichromatic edges.

Suppose both offsets are active and both extremes are omitted. The $k-1$ congruent offsets of each sign in $F$ imply

$$
a\ge(k-2)g+2,\qquad b\ge(k-2)g+1.
$$

Each omitted matching has length at least $(k-2)g-(k-3)$, and hence at least $k-1$ bichromatic edges. The two extreme matchings are vertex-disjoint: a common endpoint would require their offset difference $Q$ to be at most $m$. Thus they contain a bichromatic matching of size at least $2k-2\ge k$.

It remains to consider two active offsets with just one extreme omitted. By reflecting the indices, which sends $D$ to $-1-D$, assume $u=-a$ and $v<b$. Put $w=b-v\ge1$. The $k-1$ negative offsets in $F$ imply $a\ge(k-2)g+2$. The nonnegative omitted matching has length

$$
m-v=a+w-k+1\ge(k-2)g-(k-4).
$$

For $k\ge4$, the preceding interval count gives at least $2(k-2)-(k-4)=k$ bichromatic edges.

For $k=3$, put $N=m-v=a+w-2\ge g+w$. If the matching of $v$ contains three bichromatic edges there is nothing to prove. Otherwise it contains exactly two, since $N\ge g+1$. Its starting indices form $[0,N-1]$; thus $N<2g$, and the two bichromatic starting indices belong to $[N-g,g-1]$, since a bichromatic residue in $[0,N-g-1]$ would occur twice. Each such index $i$ satisfies $i<a$ and $i+v\ge w+v=b$. No edge of the omitted negative matching meets either of these two edges: its left indices are at least $a$, and its right indices are at most $m-a=b-2$. The negative omitted matching has length $b-1\ge g-1$ because the two nonnegative offsets in $F$ are congruent modulo $g$. At least one of its edges is bichromatic by the interval count. This produces three vertex-disjoint bichromatic edges. $\square$

**Corollary.** Delete fewer than $k$ vertices and colour the survivors so that all surviving edges are monochromatic. If the colours are constant on the surviving residue classes of any $F\in\mathcal F$, they are constant on the surviving residue classes of $D$.

Indeed, extend the colours periodically to the deleted vertices. If the resulting colouring were nonconstant on a full residue class, Lemma 1 would give $k$ vertex-disjoint bichromatic edges, at least one of which would survive.

## Constraints on a counterexample at the next order

**Theorem 2.** Suppose the sharp vertex-connectivity conjecture holds at order $k-1$. Suppose that $D$ is primitive and that deleting a set $X$ of fewer than $k$ vertices disconnects $H_m(D)$. Colour the survivors with two colours, constant along edges and using both colours. Then:

1. $|X|=k-1$.
2. For every $F\in\mathcal F$, all of $X$ belongs to a single residue component of $H_m(F)$.
3. For every $F\in\mathcal F$ and $x\in X$, the vertex $x$ has a surviving neighbour of each colour through an offset in $F$.
4. Every $x\in X$ has at least two surviving neighbours of each colour. If exactly two offsets give neighbours of one colour, that pair cannot consist of opposite signs with at least one extreme of $D$.
5. None of $A_0,A_m,B_0,B_{m-1}$ belongs to $X$.

**Proof.** Each $F\in\mathcal F$ has $k-1$ offsets of each sign and span at most $Q-1$. Thus $m\ge\mathrm{span}(F)-(k-1)+1$, and its residue components are $(k-1)$-vertex-connected by the hypothesis. Their classification is given by the [sharp edge-connectivity theorem](P034-sharp-edge-connectivity.md).

If each such component is monochromatic on its survivors, Lemma 1 and its corollary contradict the use of both colours, since $D$ is primitive. Hence some component of $H_m(F)$ contains both colours among its survivors. At least $k-1$ of its vertices must have been deleted; this proves assertions 1 and 2. Restoring any single $x\in X$ leaves that component connected by $(k-1)$-vertex-connectivity. The restored vertex must be adjacent to each colour through $F$, proving assertion 3.

For any offset $t\in D$, some palette in $\mathcal F$ omits $t$ (omit also an opposite-sign extreme). Hence no colour can have just one surviving neighbour at a vertex of $X$. Nor can its set of incident offsets be exactly the two omitted offsets of any member of $\mathcal F$. This proves assertion 4.

For assertion 5, put $F_0=D\setminus\{-a,b\}$. Its span is at most $Q-2$. Consider the window $W$ with left indices $1,\ldots,m$ and right indices $1,\ldots,m-1$, using $F_0$. After translating indices, this is $H_{m-1}(F_0)$, and

$$
m-1\ge\mathrm{span}(F_0)-(k-1)+1.
$$

If $A_0$ or $B_0$ belongs to $X$, at most $k-2$ vertices are deleted inside $W$. Its residue components therefore survive connected. The colouring on $W$ is constant on each surviving residue class of $F_0$.

If $A_0\in X$, its surviving $F_0$-neighbours of positive index belong to the same residue class of $W$. If $B_0$ is also a surviving $F_0$-neighbour, it has $k-1$ negative-offset neighbours in $W$; at least one survives because $A_0\in X$. Thus $B_0$ has the same colour as that class. All surviving $F_0$-neighbours of $A_0$ consequently have the same colour, contradicting assertion 3.

If $B_0\in X$, use $F_0$ when $0\notin D$, and use $D\setminus\{-a,0\}$ otherwise. This is a member of $\mathcal F$ whose neighbours of $B_0$ all arise from the negative offsets of $F_0$. They lie in a single residue class of $W$, so assertion 3 again gives a contradiction. Reflection excludes the other two terminal vertices. $\square$

At $k=3$ the hypothesis of Theorem 2 is unconditional by the established order-two theorem. At higher orders these constraints are conditional on the preceding order, or apply to a counterexample of least connectivity order.

## Simultaneous congruences

For each $F\in\mathcal F$, let $g_F$ denote its component modulus and choose $c_F\in F$. Put $M=\mathrm{lcm}\{g_F:F\in\mathcal F\}$. Theorem 2 implies that the difference between any two deleted indices in the same part is divisible by $M$. For deleted vertices $A_i,B_j$ in different parts it requires

$$
j-i\equiv c_F\pmod {g_F}\qquad(F\in\mathcal F).
$$

These congruences are compatible, since every pair of smaller palettes has a common offset. Thus the mixed-part difference belongs to a single class modulo $M$. The restrictions are vacuous when all the smaller palettes are primitive, but the incidence and terminal restrictions still apply.

## Finite verification

The [verifier](../experiments/P051_inductive_separator_check.py) enumerates all primitive minimal palettes, admissible omitted pairs with $g>1$, and nonconstant binary functions modulo $g$ up to exchanging the two colours. It computes the exact maximum matching of bichromatic edges; only two offset matchings are involved, so each component of their union is a path or an even cycle.

| $k$ | Maximum span | Colourings tested |
|---:|---:|---:|
| 3 | 25 | 346,878 |
| 4 | 19 | 11,106 |
| 5 | 18 | 354 |

All 358,338 enumerated colourings have a bichromatic matching of size at least $k$. A further 48,216 colourings from 600 deterministic sampled palette-core pairs, at orders three through eight, also pass. These checks are not premises of Lemma 1.

A separate enumeration illustrates the necessary separator conditions at $k=3$. For every primitive minimal palette through span 16, count all vertex pairs, then retain only pairs satisfying the residue, surviving-degree and terminal constraints in Theorem 2.

| Quantity | Count |
|---|---:|
| Primitive palettes | 12,205 |
| All vertex pairs | 3,990,339 |
| Pairs not excluded by these constraints | 1,057,771 |
| Palettes with no remaining candidate pair | 17 |

These restrictions exclude approximately 73.5 percent of the candidate pairs in this range. They certify the connectivity conclusion for the 17 palettes with no candidate, without computing graph connectivity. For instance $D=\{-4,-3,-1,2,5,7\}$ at $m=9$ has no candidate pair. The other remaining pairs are not counterexamples.

The general conjecture is not resolved. In particular the constraints do not yet exclude all interior separators in primitive palettes for which all or most smaller palettes are themselves primitive. Historical priority for the completion lemma and its consequences has not been established.

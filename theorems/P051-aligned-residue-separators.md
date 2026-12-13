# Aligned separators and connected residue-block interactions

Let $H_m(D)$ be the graph of the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). A step-$s$ run is a maximal subset of $D$ of the form $\{c,c+s,\ldots,c+(\ell-1)s\}$, where $s$ is a positive integer. A residue block is one bipartition part restricted to a single index residue modulo $s$.

## Sign-straddling pairs

**Lemma 1.** Suppose $2\le s\le m$, $m\ge-\min D$, and $m\ge1+\max D$. Define

$$
P=\{p:0\le p<s,\ p,p-s\in D\}.
$$

If $|P|\ge2$ and $\gcd(s,\{p-p_0:p\in P\})=1$ for some $p_0\in P$, then deleting any subset of a single residue block leaves $H_m(D)$ connected.

**Proof.** Use only the offsets $p-s,p$ for $p\in P$. For each such pair every vertex has a neighbour through the pair: the availability intervals of its negative and nonnegative offsets cover both parts because $s\le m$. Between the left residue $r$ and the right residue $r+p$, reindex the vertices by consecutive integers. The two offsets give consecutive difference values. The neighbourhood intervals of consecutive left vertices overlap, including after truncation, since each is nonempty and they differ by one in their endpoints. Every right vertex is incident to an edge of the pair. Thus the bipartite graph on these two entire blocks is connected.

The graph of block adjacencies has two copies of $\mathbb Z/s\mathbb Z$, with edges $r\sim r+p$ for $p\in P$. It is connected by the gcd hypothesis and vertex-transitive by simultaneous translations and the interchange of the parts combined with negation. A finite connected vertex-transitive graph with at least three vertices has no cut vertex: a leaf of a spanning tree is not a cut vertex, and vertex-transitivity applies. Deleting one block therefore leaves a connected block graph, with every remaining block incident to an edge. Its connected bipartite block-pair graphs overlap on nonempty blocks and form a connected union. Every surviving vertex of the damaged block has a neighbour in an intact block. $\square$

## Two-run palettes at arbitrary order

**Theorem 2.** Let $D$ be primitive, with exactly $k$ negative and $k$ nonnegative offsets, where $k\ge3$. Suppose $D$ has at most two step-$s$ runs. If $m\ge\max D-\min D-k+1$, then deleting fewer than $k$ vertices, all in one bipartition part and one residue modulo $s$, leaves $H_m(D)$ connected.

**Proof.** Write $\min D=-a$ and $\max D=b$. The sign counts give $m\ge a$ and $m\ge b+1$. At least one run contains $k$ offsets, so $m\ge(k-1)(s-1)\ge s$ when $s\ge2$; when $s=1$ the length hypothesis also implies $m\ge s$.

If there is one run, primitivity gives $s=1$, and the [translated-palette theorem](P051-cyclic-cores.md) applies. If there are two runs each crossing zero, each contains a pair $p-s,p$ with $0\le p<s$. The two residues must differ, and primitivity implies that their difference generates $\mathbb Z/s\mathbb Z$. Lemma 1 applies.

If neither run crosses zero, the two runs have length $k$ and are translates of one another. The [translated-palette theorem](P051-cyclic-cores.md) applies at period $a+b-(k-1)s\le m$.

It remains to consider one run of $r$ offsets of just one sign, with $1\le r<k$, and a run of $2k-r$ offsets crossing zero. Reflecting both index intervals if necessary, assume the short run is negative. Let $-n$ be its largest offset, and let $c$ be the smallest offset of the long run. If $p$ is the smallest nonnegative offset of the long run, then

$$
0\le p<s,\qquad c=p-(k-r)s,\qquad b=p+(k-1)s.
$$

All short-run offsets are congruent to $-n$ modulo $s$. The long-run graph has connected components consisting of left indices $i\equiv u$ and right indices $j\equiv u+c$ modulo $s$. Indeed each vertex has a neighbour through the central sign-straddling pair, and reindexing the two parts within one such component gives a consecutive interval of $2k-r$ differences.

Let $X$ be the deleted set. Within the damaged long-run component, every surviving vertex of the part containing $X$ belongs to a single connected component of the surviving long-run graph, provided there is at least one such vertex. Consecutive surviving vertices on that side differ by at most $k$ in reindexed coordinates, because fewer than $k$ vertices are deleted. Their untruncated neighbourhood intervals have length $2k-r\ge k+1$ and hence overlap. Truncation preserves the overlap of these nonempty intervals. There are no deletions on the opposite side. Every opposite-side vertex with a surviving long-run neighbour belongs to the same connected component. Any remaining opposite-side vertex must have a short-run neighbour, by the minimum-degree bound of $k$ for the full graph.

For $s=1$, the surviving vertices on the deleted side form one nonempty connected set in this sense, and every opposite-side vertex has a surviving neighbour by minimum degree. This proves the claim in that case.

Suppose $s\ge2$. The long and short runs have different residues modulo $s$, and primitivity gives $\gcd(s,-n-c)=1$. Put $N=m-n+1$, the length of the matching with offset $-n$. Since $a\ge n+(r-1)s$,

$$
N\ge(k+r-2)s+p-k+2\ge s.
$$

This matching joins every long-run residue component to its successor under addition of $-n-c$. These components therefore form a cycle of adjacencies. Omitting the damaged component leaves the untouched components connected, using the indicated matching. The same argument includes $s=2$, when there is just one untouched component.

Every surviving vertex of the opposite part within the damaged component that has no surviving long-run neighbour has a short-run neighbour in an untouched component, as noted above. If there are no surviving vertices of the deleted side within the damaged component, this finishes the proof. Otherwise it suffices to join the component containing those surviving vertices to the untouched union.

For deletion on the left, any surviving vertex in either of the intervals

$$
[n,m],\qquad [0,\min(m,m-n-c)]
$$

in the damaged residue suffices. The first interval gives an edge of offset $-n$ directly to an untouched component. For the second interval, the vertex has a long-run neighbour in the right interval $[0,m-n]$, whose vertices are incident to the matching of offset $-n$. To verify the second assertion, the available left-index intervals for long-run neighbours in $[0,m-n]$ are $[-d,m-n-d]$, for long-run offsets $d$. Their union is $[-b,m-n-c]$, since their lengths are $N\ge s$.

For deletion on the right, the corresponding two intervals are

$$
[0,m-n],\qquad [\max(0,n+c),m-1].
$$

The second gives a long-run neighbour in the left interval $[n,m]$ by the same consecutive-interval argument. There are no deleted vertices in the opposite part, so these paths reach an untouched component.

In either part the two intervals cover the entire part if they overlap or are adjacent. Otherwise they are disjoint, with respective lengths $N$ and at least $N-c-1$. The latter satisfies

$$
N-c-1\ge(2k-2)s-k+1\ge(k-1)s.
$$

Every residue modulo $s$ consequently occurs at least $1+(k-1)=k$ times in their union. Fewer than $k$ deletions cannot erase these vertices in the damaged residue. In all cases with a surviving vertex on the deleted side, the surviving long-run component thus attaches to the untouched union. This proves connectivity. $\square$

**Corollary.** In a primitive minimal six-offset palette at the conjectured length, if two vertices of the same part with index difference $s$ form a separator, then

$$
|D\cap(D+s)|\le3,\qquad |N(x)\cap N(y)|\le3.
$$

Indeed the number of step-$s$ runs is $6-|D\cap(D+s)|$, and every common neighbour corresponds to two offsets at distance $s$. Theorem 2 rules out at most two runs. Lemma 1 also rules out such a separator whenever the sign-straddling pairs at step $s$ satisfy its gcd condition.

## Three runs and unbounded detours

**Proposition 3.** For $t\ge3$ put

$$
D_t=\{-t-1,-t,-1,0,t-1,2t\},\qquad m=3t-1,
\qquad X=\{B_{t-1},B_{2t-1}\}.
$$

The graph $H_m(D_t)-X$ is connected. The pair $X$ is not a twin pair, and no step dividing $t$ organizes $D_t$ into at most two runs. Nevertheless the [boundary-colouring test](P051-twin-separators.md) admits a satisfying assignment for every radius $R<2t-2$, even with the preceding inductive separator restrictions.

**Proof.** The offsets have residues $-1,0$ modulo $t$. The pairs $(-t-1,-1)$ and $(-t,0)$ do not both straddle zero; instead use $(-1,t-1)$ and $(-t,0)$. Their nonnegative representatives are $t-1,0$, with difference coprime to $t$. Lemma 1 applies. The two holes erase the entire right block of residue $t-1$. The full block adjacency graph is the cycle of length $2t$, and after the deletion its remaining blocks form a path. Every path between the two endpoint left blocks, of residues $0$ and $t-1$, has length at least $2t-2$.

The neighbours of the first hole have offsets $\{-t-1,-1,t-1\}$ in left residue zero and $\{-t,0\}$ in left residue $t-1$. At the second hole these sets are $\{-1,t-1\}$ and $\{-t,0\}$. The holes thus have degrees five and four and are not twins. Assign distinct colours to these two boundary groups. None of the indicated offset sets is exhausted by omitting one offset of each sign including an extreme, so the ten boundary requirements hold. No auxiliary component of radius $R<2t-2$ meets both groups.

All five four-offset cores have gcd one: four contain consecutive offsets, and the core omitting $-t-1,0$ contains differences $t-1,t$. Both holes are interior. Finally $D_t$ has three runs at step $t$ and four at step one. Every positive difference other than one is at least $t-1$, so a proper divisor of $t$ larger than one cannot give a step pair. Thus no step dividing $t$ gives at most two runs. $\square$

This excludes a proof using only a fixed detour radius supplemented by the two-run criterion. It is not a counterexample to the vertex-connectivity conjecture.

## Finite checks

The [two-run verifier](../experiments/P051_aligned_residue_check.py) enumerates primitive minimal palettes with at most two runs at an eligible step, and tests every nonempty deletion of fewer than $k$ vertices within one part and one residue of that step.

| $k$ | Maximum span | Palettes | Palette-step pairs | Deletions |
|---:|---:|---:|---:|---:|
| 3 | 22 | 891 | 894 | 113,829 |
| 4 | 18 | 322 | 325 | 108,768 |
| 5 | 16 | 150 | 153 | 90,765 |

All 313,362 deletions leave a connected graph. A further 458,936 sampled deletions on 2,100 deterministic sampled palette-step pairs, at orders three through nine, pass. Independently, the verifier tests Lemma 1 by erasing each entire residue block for all 9,323 qualifying palette-step pairs among primitive six-offset palettes through span 16; all 164,956 such deletions leave connected graphs. The obstruction in Proposition 3 was checked at $t=3,4,5,8,12,20,30,50$.

These finite checks are not proof premises. The general conjecture remains open, including mixed-part separators and same-part separators with three or more arithmetic runs and no suitable straddling pairs. No historical originality claim is made.

# Collision-tolerant path lifting and small central gaps

Use the notation of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). Let $k\ge3$, let $D$ contain at least $k$ negative and $k$ nonnegative offsets, and let $m\ge Q-k+1$, where $Q=\max D-\min D$.

## 1. Lifting with path capacities

**Lemma 1.** Partition the vertices of a finite graph $G$ of minimum degree at least $k$ into nonempty vertex-disjoint paths, allowing additional edges within and between paths. Let $J$ be their simple quotient graph. Suppose:

- Each vertex has at most two neighbours in any one path.
- Each endpoint has neighbours in at least $k$ distinct paths, counting its own path if applicable. A singleton is an endpoint.

After fewer than $k$ vertex deletions, every surviving component of $G$ contains an untouched path. In particular, if each quotient component survives connected and nonempty after fewer than $k$ quotient-vertex deletions, each component of $G$ is $k$-vertex-connected.

**Proof.** Write $S$ for the deleted set. Suppose a surviving component $C$ contains no untouched path and let $\mathcal H$ be the paths meeting $C$. Each member of $\mathcal H$ contains at least one hole.

If an original path endpoint $v$ belongs to $C$, its neighbours lie either on the paths of $\mathcal H$ or among the holes outside these paths. The number of distinct paths containing its neighbours is at most

$$
|\mathcal H|+|S|-|\mathcal H|=|S|<k,
$$

a contradiction. Otherwise no original endpoint belongs to $C$. Every path meeting $C$ then contains a surviving fragment bounded by two holes. Consequently there are at least $2|\mathcal H|$ holes on these paths. For any $v\in C$,

$$
\deg(v)\le2|\mathcal H|+|S|-2|\mathcal H|=|S|<k,
$$

again impossible.

If the quotient has the stated deletion property, all untouched paths in each original component form a connected nonempty subgraph after deletion, since every quotient edge between two untouched paths is realized by a surviving edge. The first conclusion now gives connectivity of the entire surviving component. Its original order is at least $k+1$ by minimum degree. $\square$

The lemma uses a different local condition from the [earlier path-contraction lemma](P051-full-residue-shifts.md): two neighbouring vertices in the same path are permitted even at internal vertices of minimum degree. The two local hypotheses are complementary, rather than equivalent in general.

## 2. Central paths with signwise distinct residues

Write $-a$ and $b$ for the negative and nonnegative offsets nearest zero, and put $L=a+b$. Call the palette sign-injective at period $L$ if the negative offsets are distinct modulo $L$ and the nonnegative offsets are distinct modulo $L$, separately. Residues may coincide across the signs.

The central pair partitions the vertices into paths labelled by $i\bmod L$ on the left and $(j-b)\bmod L$ on the right. The paths have at least two vertices, since $m\ge L$ and every vertex has a central neighbour. The path order is induced by

$$
A_i,\ B_{i+b},\ A_{i+L}.
$$

Write $N=\max\{|d|-a:d<0\}$ and $P=\max\{d-b:d\ge0\}$. The sign counts give $N,P\ge k-1$ and hence $m\ge L+\max(N,P)$.

Every vertex has at most two neighbours per path by sign-injectivity. Moreover, each path endpoint has all the offsets of one sign available. For instance, a left vertex without its negative central edge has index $i<a$, so $i+\max D\le a-1+b+P\le m-1$. A left vertex without its nonnegative central edge has index $i\ge m-b\ge a+N$. The right-vertex statements follow from $j<b$ or $j>m-a$ respectively. In either case its available sign gives at least $k$ distinct neighbouring paths. Thus Lemma 1 applies.

**Theorem 2.** For a sign-injective palette, the conclusion of P051 holds whenever each component of the central-pair quotient survives connected and nonempty after fewer than $k$ deletions. In particular, componentwise $k$-vertex-connectivity of the quotient suffices. So does a complete quotient component of order $k$.

The complete-shift and incomplete-bridge criteria of the [earlier quotient results](P051-primitive-quotients.md) may therefore be used for the central pair without requiring distinct residues across the two signs.

**Example.** For integers $L>k\ge4$, put

$$
D=\{-k,\ldots,-1\}\cup\{L-1,2L-2,2L,2L+1\}
\cup\{L+2,\ldots,L+k-3\}.
$$

The last interval is empty when $k=4$. There are exactly $k$ offsets of each sign and the critical length is $m=2L+2$. Both sign sets are injective modulo $L$. The negative offsets realize the complete quotient shifts $0,-1,\ldots,-(k-1)$: each matching contains at least $m+1-k\ge L$ consecutive starts.

Their undirected quotient contains the $(k-1)$st power of the cycle of order $L$. This graph is $k$-vertex-connected: it is complete for $L\le2k-1$; otherwise fewer than $k$ deletions cannot leave two gaps of length at least $k-1$, and the cyclic sequence of surviving vertices is connected. Hence

$$
\kappa(H_{2L+2}(D))=k.
$$

Equality follows from the degree of the first left vertex. Yet the earlier local lifting condition fails for the central pair. At $A_2$ exactly $k$ offsets are available, including the two central offsets and the pair $-2,2L-2$, whose difference is $2L$. Thus its neighbours lie in at most $k-3$ paths other than its own.

This family shows that the relaxation is strict for the central quotient at every order $k\ge4$. It does not assert failure of all other contraction choices or previous sufficient conditions.

## 3. A small-period theorem without a quotient-connectivity hypothesis

**Theorem 3.** Let $D$ be sign-injective, and put $d=L-k$. Then the conclusion of P051 holds if

$$
L=k,\qquad L=k+1,\qquad\text{or}\qquad k\ge6d.
$$

No quotient-connectivity hypothesis is required.

**Proof.** It suffices to keep exactly $k$ offsets of each sign including the central pair. The modulus $L$ is preserved, the length bound still holds, and this smaller palette is primitive: its $k$ distinct sign residues cannot all belong to a proper coset of the cyclic group of order $L$, since $k>L/2$ in the asserted ranges. Its component classification thus gives a connected spanning subgraph. It suffices to prove the result for that subgraph.

Suppose a set $S$ of fewer than $k$ vertices separates the graph. By Lemma 1, two different surviving components contain untouched paths. Choose two such paths with labels $u,v$ and colour them differently. Every endpoint having neighbours on both untouched paths must itself be a hole.

For each sign, consider the $k$ increments $d'-b\bmod L$ of its offsets $d'$. Write $M_+$ and $M_-$ for their respective complement sets in the cyclic group. Both have cardinality $d$ and omit zero.

The initial endpoint of a path in the displayed path order is either a left vertex with all nonnegative offsets available or a right vertex with all negative offsets available. The corresponding possible missing increments relative to its own label belong to

$$
R_{\rm initial}=M_+\cup(-M_-).
$$

The terminal endpoint similarly has possible missing increments in

$$
R_{\rm terminal}=M_-\cup(-M_+).
$$

Each set has at most $2d$ elements. At most $4d$ initial endpoints can fail to have neighbours in both paths $u,v$, since their labels must belong to $(u-R_{\rm initial})\cup(v-R_{\rm initial})$. The same bound applies to terminal endpoints. The $2L$ endpoints are distinct, so

$$
|S|\ge 2L-8d=2k-6d.
$$

This contradicts $|S|<k$ if $k\ge6d$. It includes $L=k$.

It remains to prove the case $d=1$ without the restriction $k\ge6$. Write $M_+=\{p\}$ and $M_-=\{n\}$. Each untouched path has endpoints with neighbours in $k=L-1$ different paths. Thus no untouched path can be separated from two other untouched paths. Since two distinct surviving components contain untouched paths, there are exactly two untouched paths, with labels $u,v$. All other $L-2=k-1$ paths contain exactly one hole.

If $p=n$, the two signs have the same set of residues. For each of their $k-1$ common noncentral residues take the negative and nonnegative offsets $d_-,d_+$ with that residue. Their difference is a positive multiple of $L$, strictly larger than $L$ because the central pair is nearest zero. Hence $d_+-d_-\ge2L$. The $k-1$ distinct positive-side representatives have spread at least $k-2$, so $Q\ge2L+k-2$ and $m\ge2L-1$.

Every common residue then realizes a complete shift in the quotient. Indeed the available left indices of the two corresponding matchings cover all left indices except possibly an interval of length $d_+-d_--m\le k-1<L$. Each label has at least two left representatives, which cannot both lie in this interval. If $p\ne-p\bmod L$, the complete undirected shifts give the entire complete quotient. The untouched paths would be joined. If $p=-p\bmod L$, the only possible nonedge between the untouched paths has $v-u=p$. Every endpoint of any other path has neighbours in both untouched paths, since its missing increment can only be $p$. Each such path would require two holes, a contradiction.

Suppose now $p\ne n$. The absence of edges between the two untouched paths requires

$$
t=v-u\in\{p,-n\}\cap\{n,-p\}.
$$

Therefore $t$ is the nonzero element of order two and is equal to precisely one of $p,n$.

If $t=p$, both untouched paths have initial left endpoints and terminal right endpoints. The initial left endpoints have labels in an ordinary interval of $a$ consecutive residues; terminal right endpoints have labels in a cyclic interval of $a-1$ consecutive residues, since their physical right indices satisfy $m-a<j<m$. An interval containing the two antipodal labels has length at least $L/2+1$, whence $a\ge L/2+2$ and $b\le L/2-2$.

For any other path, an initial left endpoint or a terminal right endpoint misses only the increment $p$, and therefore has neighbours on both untouched paths. Such a path cannot have both of those endpoint types, since it has only one hole. Each of the $L-2$ other paths must therefore have an initial right endpoint or a terminal left endpoint. But their total number is $b+(b+1)\le L-3$, impossible.

If $t=n$, the two untouched paths have initial right endpoints and terminal left endpoints. Their initial endpoint labels are in a cyclic interval of $b$ consecutive residues, so $b\ge L/2+1$ and $a\le L/2-1$. Each other path must have an initial left endpoint or a terminal right endpoint to avoid requiring two holes. There are only $a+(a-1)\le L-3$ such endpoints, again impossible.

This excludes every separation with fewer than $k$ holes. Minimum degree gives the order condition. $\square$

The result for $L=k+1$ can apply when the quotient does not have the desired connectivity. For instance, with $k=3$, $D=\{-4,-2,-1,3,4,6\}$ and $m=8$, the central quotient is a four-cycle, but the theorem proves that the original graph is three-connected.

## 4. Finite checks and limitations

The [supplementary verifier](../experiments/P051_collision_tolerant_lift_check.py) enumerates primitive minimal palettes through span 20, keeping those with $L>k$ and sign-injectivity. It compares the earlier actual local conditions for the central pair (not merely its sufficient residue-injectivity hypothesis) with Theorem 2. For palettes where the earlier conditions fail, the quotient is tested exactly; every newly certified original graph is also tested by NetworkX vertex connectivity.

| Order | Eligible palettes | Earlier local conditions fail | New central-quotient certificates |
|---:|---:|---:|---:|
| 3 | 21,770 | 0 | 0 |
| 4 | 27,193 | 360 | 340 |
| 5 | 9,811 | 439 | 415 |

All 755 newly certified graphs have vertex connectivity equal to $k$. These counts concern the central pair only, not all possible pairs. Eighteen further instances of the infinite family in Section 2 pass exact tests.

Independently, exhaustive sign-injective minimal palettes with $L=k+1$ and span at most 20 give:

| Order | Palettes | Quotient connectivity below $k$ |
|---:|---:|---:|
| 3 | 1,720 | 200 |
| 4 | 3,160 | 0 |
| 5 | 1,866 | 72 |
| 6 | 322 | 0 |
| 7 | 8 | 0 |

The 272 original graphs with deficient quotients all have connectivity equal to $k$. Twenty additional samples of the small-period theorem, including orders 12 and 18, pass exact original-graph tests.

The computations are not premises of the proofs. In particular sign-injectivity alone does not ensure a sufficiently connected quotient: for $D=\{-7,-6,-5,0,2,3\}$, $m=8$, $L=5$, the quotient has connectivity two. The original graph nevertheless has connectivity three, as checked by exact finite computation. The general conjecture, including large central gaps with collisions within a sign, remains open. Historical priority for the lifting lemma and its consequences has not been established.

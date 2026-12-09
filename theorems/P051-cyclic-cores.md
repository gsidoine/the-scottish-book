# Cyclic cores and maximum-span path contractions

Consider the finite bipartite offset graphs $H_m(D)$ of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

## Translated palettes

**Theorem 1.** Let $P\subseteq\{0,\ldots,T-1\}$ have cardinality $k\ge2$ and put $D=P\cup(P-T)$. For every $m\ge T$, every component $C$ of $H_m(D)$ satisfies

$$
\kappa(C)=\lambda(C)=\delta(C)=k.
$$

The components are indexed by residues modulo $h=\gcd(T,\{p-p_0:p\in P\})$, where $p_0\in P$: the label of $A_i$ is $i$ and that of $B_j$ is $j-p_0$, taken modulo $h$.

**Proof.** At $m=T$, remove $A_T$. The remaining graph is the cyclic Haar graph with parts indexed by $\mathbb Z/T\mathbb Z$ and adjacency $j-i\in P$ modulo $T$. Two-edge walks on its left part generate the subgroup of differences $P-P$, giving the stated components. Simultaneous cyclic translation and the involution exchanging $A_i$ with $B_{-i}$ act transitively on the vertices; their restrictions give vertex-transitivity of each component. Each component is bipartite and $k$-regular. Mader's theorem on connected vertex-transitive graphs without $K_4$ gives vertex connectivity $k$.

The vertex $A_T$ has the same $k$ neighbours as $A_0$. Adding a vertex with at least $k$ neighbours in a $k$-vertex-connected graph preserves that connectivity: after fewer than $k$ deletions at least one of its neighbours survives. For any $m\ge T$, extend $H_m(D)$ by first adjoining $B_m$, using the $k$ nonnegative offsets, then $A_{m+1}$, using the $k$ negative offsets. In both steps the indicated neighbours exist and belong to a single prescribed residue class. All edges respect the residue classes, so the component classification and connectivity persist.

For equality, in a given residue class take its first left and right representatives $A_r,B_s$, with $0\le r,s<h$. If $A_r$ has no negative-offset neighbour, its degree is at most $k$. Otherwise that neighbour must be $B_s$ with $s<r$. Then $B_s$ has no nonnegative-offset neighbour, since such a neighbour would have a left index at most $s<r$. Hence its degree is at most $k$. Thus $\delta(C)\le k$, and $\kappa(C)\le\lambda(C)\le\delta(C)$ gives equality. $\square$

The uniform bound $m\ge T$ cannot be decreased over all $P$ of size $k$: take $T-1\in P$ and $m=T-1$. The vertex $A_0$ then has degree $k-1$. For this family $Q=T+\max P-\min P$, so $Q-k+1\ge T$.

In particular, both signs may be arithmetic progressions of common step $g\ge1$, with arbitrary starting points:

$$
D=\{-c-tg:0\le t<k\}\cup\{p+tg:0\le t<k\},
\qquad c\ge1,\quad p\ge0.
$$

Here $T=c+p+(k-1)g$. The theorem applies irrespective of residue collisions modulo $c+p$.

## Completion of a connected core

**Theorem 2.** Suppose $D_0\subseteq D$ has at least $k$ offsets of each required sign. Assume each component of $H_m(D_0)$ is $k$-vertex-connected and is a residue class modulo $g=\gcd\{d-d_0:d\in D_0\}$, for $d_0\in D_0$, using labels $i$ on $A_i$ and $j-d_0$ on $B_j$. If $m\ge\max D-\min D-k+1$, then every component of $H_m(D)$ is $k$-vertex-connected.

**Proof.** Delete a set $X$ of fewer than $k$ vertices. Any binary colouring of the surviving vertices which is constant on edges is constant on each surviving component of the core, hence defines a function $f$ modulo $g$. All core classes are nonempty after the deletions. Write $\min D=-a$, $\max D=b$. The sign counts imply $m\ge a$ and $m\ge b+1$. Since the core has at least $k$ congruent offsets of each sign, $a\ge1+(k-1)g$ and $b\ge(k-1)g$.

For any offset $d\in D$, the full matching before deletion has consecutive left indices of length $m+1-|d|$ if $d<0$, and $m-d$ otherwise. In both cases the length is at least

$$
(k-1)g-(k-2).
$$

An edge of this matching with left index $i$ changes the core colour precisely when $f(i)\ne f(i+d-d_0)$. If the translation by $d-d_0$ does not preserve $f$, it changes at least two residues modulo $g$, since a permutation of a finite binary word changes equally many zeros into ones and ones into zeros. In $(k-1)g$ consecutive indices there are at least $2(k-1)$ such changes, so in a block shorter by at most $k-2$ there are at least $k$ changes. These correspond to vertex-disjoint edges of the matching. Fewer than $k$ deleted vertices cannot meet all of them. Thus every translation by $d-d_0$ preserves $f$.

Consequently $f$ factors modulo $\gcd(g,\{d-d_0:d\in D\})$, the component modulus of the full palette. No edge joins different residue classes of this modulus. Each such class has more than $k$ vertices since it contains a core component. Taking binary colours to distinguish any two surviving components proves the assertion and the component classification. $\square$

By Theorem 1, a sufficient condition at the conjectured threshold is the existence of $T$ and $P\subseteq\{0,\ldots,T-1\}$ of size $k$ with $P\cup(P-T)\subseteq D$. Indeed $T+k-1\le\max D-\min D$, so the core theorem applies. No primitivity condition is needed.

## Maximum-span path contractions

The [path contraction lemma](P051-full-residue-shifts.md) requires local bounds on the number of distinct paths adjacent to each vertex. These bounds can be made automatic.

**Lemma.** Suppose $D$ has at least $k$ negative and $k$ nonnegative offsets and $m\ge Q-k+1$. Among pairs $d<0\le e$ in $D$ satisfying $e-d\le m$, choose one with largest span $L=e-d$. The two-offset paths have labels $i$ on $A_i$ and $j-d$ on $B_j$ modulo $L$. Every vertex has neighbours with at least $k$ distinct labels, and hence in at least $k-1$ other paths.

**Proof.** Write $\min D=-a,\max D=b$, and let $-a_1,b_1$ be the negative and nonnegative offsets closest to zero. Both $a+b_1$ and $a_1+b$ are at most $Q-k+1$, by the sign counts. Hence an admissible pair exists and $L\ge\max(a,b+1)$. In particular all same-sign offset differences have absolute value less than $L$.

The edges of the chosen two offsets form one path for each residue modulo $L$. Consecutive left indices $i,i+L$ of the same residue are joined through $B_{i+e}$; a right vertex $B_j$ attaches to $A_{j-e}$ if $j\ge e$, and otherwise to $A_{j-d}$. All these indices exist when $m\ge L$. The two-offset graph has no cycles because the left indices along a nonbacktracking path change monotonically by $L$.

The offsets incident to any one vertex lie in an interval of diameter at most $m$. By maximality of $L$, any opposite-sign difference in this interval is at most $L$. Thus the incident offsets have diameter at most $L$, and reduction modulo $L$ identifies at most one pair, which necessarily consists of opposite signs.

The minimum degree is at least $k$ by the [sharp edge-connectivity theorem](P034-sharp-edge-connectivity.md). If an incident pair is identified, the vertex has edges of both signs. If all offsets of one sign are incident, its degree is at least $k+1$. For a right vertex with neither sign fully incident, the available interval $[j-m,j]$ is inside $[-a,b]$ and excludes at most $Q-m\le k-1$ integers, again giving degree at least $k+1$.

It remains to consider a left vertex of degree exactly $k$ with both signs present and neither sign fully incident. Its available interval $[l,r]=[-i,m-1-i]$ is strictly inside $[-a,b]$ and excludes at most $Q+1-m\le k$ integers. Since at least $2k$ offsets exist, equality holds and every excluded integer is an offset. In particular $l-1\in D$ is negative. If $u,v=u+L$ are an identified pair inside $[l,r]$, then $v$ is nonnegative and

$$
L<v-(l-1)\le m,
$$

contrary to the choice of $L$. Thus whenever a collision occurs the degree is at least $k+1$. Removing at most one repeated label leaves at least $k$ distinct labels in every case. $\square$

**Consequence.** For this choice of pair, if each component of the simple path quotient remains nonempty and connected after deletion of fewer than $k$ quotient vertices, the original conjecture holds for $H_m(D)$. Indeed the untouched paths remain connected within each quotient component. Every surviving vertex of an affected path has a neighbour in an untouched path, because at most $k-2$ other paths are affected. The original component-size condition follows from minimum degree at least $k$. In particular the quotient condition includes a complete component of order exactly $k$.

The quotient condition is not automatic for a maximum-span pair. For $k=3$, $m=6$ and

$$
D=\{-4,-3,-2,0,2,4\},
$$

the only maximum-span admissible pairs are $(-4,2)$ and $(-2,4)$. Their quotients are disconnected by deleting, respectively, the residues $\{0,4\}$ and $\{3,5\}$. Both quotients have vertex connectivity two. However the pair $(-3,2)$ gives a complete quotient of order five and satisfies the local bounds of the original path contraction lemma. It proves three-vertex-connectivity for this example.

Thus the largest admissible span guarantees the local conditions but need not guarantee the quotient connectivity. A proof for arbitrary palettes must address the quotient cuts or select a different pair.

## Finite checks

The [finite verifier](../experiments/P051_cyclic_core_check.py) uses NetworkX exact vertex-cut computations. It checks all translated palettes with $2\le T\le10$ and $2\le k\le T$ at lengths $T,T+1$ (3,962 cases, of which 208 are nonprimitive), and 200 deterministic samples of larger palettes with a translated core (192 merge core residue classes).

For all minimal palettes of span at most 13 with $k=3,4,5$, the verifier first tests whether the two sign sets are translates; otherwise it checks whether some admissible opposite-sign pair satisfies the original path contraction lemma, using exact quotient connectivity and local conditions. The counts are:

| $k$ | Translated palettes | Other palettes with a qualifying pair |
|---|---:|---:|
| 3 | 175 | 2,828 |
| 4 | 119 | 2,884 |
| 5 | 49 | 952 |

The maximum-span local bound is also checked for each nontranslated palette in this enumeration. The computations suggest a possible dichotomy between translated cores and admissible contractions, but do not establish it outside the enumerated range. No general proof of P051 is claimed.

## References

- W. Mader, [Über den Zusammenhang symmetrischer Graphen](https://doi.org/10.1007/BF01220924), Arch. Math. (Basel) **21** (1970), 331–336, Theorem 4.
- M. Hladnik, D. Marušič and T. Pisanski, [Cyclic Haar graphs](https://doi.org/10.1016/S0012-365X(01)00064-4), Discrete Math. **244** (2002), 137–152.

The Haar-graph connectivity input is classical. The results above concern its application to finite offset graphs, completion of residue cores and local conditions for path contraction. Historical priority for these consequences has not been established.

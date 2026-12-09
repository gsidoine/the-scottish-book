# Overlapping cyclic Haar windows

Let $D\subset\mathbb Z$ have at least $k$ negative and $k$ nonnegative offsets, where $k\ge3$, and put $Q=\max D-\min D$. The graph $H_m(D)$ is defined in the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

## A reduced translated-core condition

**Theorem.** Suppose $T\ge k$, $P\subseteq\{0,\ldots,T-1\}$, and $P\cup(P-T)\subseteq D$. Put $r=\lceil k/2\rceil$. In the group $G=\mathbb Z/T\mathbb Z$, suppose that

$$
|P|\ge r+1
$$

and that for each subgroup $H\le G$ with $P+H\ne G$,

$$
|P+H|-|H|\ge r.
$$

Then $H_m(D)$ is $k$-vertex-connected for $m\ge\max(T,Q-k+1)$.

The subgroup condition is automatic if $T$ is prime. Consequently a translated core of only $\lceil k/2\rceil+1$ offsets of each sign suffices for prime period, at the conjectured length whenever $T\le Q-k+1$.

**Proof.** By Kneser's theorem, for every nonempty $U\subseteq G$,

$$
|U+P|\ge\min(T,|U|+r),
\qquad
|U-P|\ge\min(T,|U|+r).
$$

Indeed, if the sumset is proper, its stabilizer $H$ satisfies the hypothesis and Kneser's inequality gives $|U+P|\ge |U+H|+|P+H|-|H|$. Negation gives the second inequality.

Write $\ell=|P|$. Consider the bipartite Haar graph with parts indexed by $G$ and edges given by $j-i\in P$ modulo $T$. Delete fewer than $k$ vertices. Let $x,y$ denote the numbers deleted from its left and right parts. An edge survives, since there are $T\ell$ edges and at most $(k-1)\ell<T\ell$ can be incident to the deleted vertices.

If two surviving components both contain edges, take the left and right index sets $A,B$ of one of them. Both sets are nonempty. Their full neighbourhoods are contained in the respective surviving component and the deleted vertices. The other component has a surviving vertex in each part, so both neighbourhoods are proper subsets of $G$. The expansion inequalities imply

$$
|A|+r\le |B|+y,
\qquad
|B|+r\le |A|+x.
$$

This gives $x+y\ge2r\ge k$, a contradiction. Thus every such deletion leaves a unique component containing edges; all other surviving vertices are isolated. Moreover every surviving vertex in a part belongs to that component if fewer than $\ell$ vertices of the opposite part were deleted.

Now fix any set $X$ of fewer than $k$ vertices of $H_m(D)$. Since $2\ell>k-1$, choose a part $U$ of $H_m(D)$ for which the opposite part contains fewer than $\ell$ vertices of $X$.

For each $0\le t\le m-T$, take two windows with respective index intervals

$$
\begin{array}{c|cc}
 & \text{left} & \text{right}\\
W_t & [t,t+T-1] & [t,t+T-1]\\
W'_t & [t+1,t+T] & [t,t+T-1].
\end{array}
$$

Each window, using only the offsets $P\cup(P-T)$, is the Haar graph just considered: each part represents all residues modulo $T$, and the differences in the window are within $[-T,T-1]$. Thus all surviving vertices of part $U$ in each window belong to its unique component containing edges.

In the sequence $W_0,W'_0,W_1,W'_1,\ldots,W_{m-T},W'_{m-T}$, consecutive windows differ by shifting just one part by one. Their components containing edges intersect if they share a surviving vertex of part $U$. Otherwise the windows must differ in part $U$, with all $T-1$ common vertices of that part deleted. Since $T\ge k$ and $|X|<k$, this requires $T=k$ and $X$ to consist exactly of those common vertices. Each window then has a single surviving vertex of part $U$, with $\ell$ neighbours in the same intact opposite part. The neighbourhoods intersect because $2\ell>T$. Hence the components containing edges intersect in this case also.

The windows cover every vertex. Consequently all surviving vertices of part $U$ belong to one component of $H_m(D)-X$. By the [minimum-degree theorem](P034-sharp-edge-connectivity.md) each surviving vertex of the opposite part has at least $k$ neighbours in $H_m(D)$, so at least one neighbour survives in part $U$. The whole surviving graph is connected. The order of the graph exceeds $k$. $\square$

## Example

Take $k=6$, $T=11$ and $P=\{0,2,5,8\}$. Put

$$
D=\{-11,-10,-9,-6,-3,-2,0,1,2,5,7,8\}.
$$

The theorem gives six-vertex-connectivity at $m=14=Q-k+1$. No translated core with six offsets of each sign exists: no positive translation pairs all six negative offsets with the six nonnegative offsets. This is thus not an application of the [full translated-core theorem](P051-cyclic-cores.md).

## Limitation

A translated core cannot be guaranteed for arbitrary palettes. For instance, the palette

$$
D=\{2^i-2^{k-1}-1:0\le i<2k\}
$$

is primitive and has exactly $k$ offsets of each sign. Its positive pairwise differences are distinct: the power of two dividing $2^j-2^i$, $j>i$, determines $i$, and the remaining odd factor determines $j$. Hence any translation pairs at most one negative offset with a nonnegative offset. Such palettes also give graphs with no four-cycles, ruling out a universal argument based on overlapping complete bipartite subgraphs. The general conjecture remains open.

## Finite checks

The [verifier](../experiments/P051_haar_window_check.py) uses exact NetworkX vertex connectivity for deterministic samples at orders four through ten, with prime and composite periods. It retains composite examples only when the subgroup hypothesis holds. All 537 retained instances pass, of which 533 are at the conjectured critical length and 455 lack a translated core with $k$ offsets of each sign. Six additional complete palettes at $T=m=k$ pass. These computations are not premises of the proof.

## References

- M. DeVos, [A short proof of Kneser's addition theorem for abelian groups](https://arxiv.org/abs/1303.3539), 2013, Theorem 1.
- [Super-Connectivity and Hyper-Connectivity of Vertex Transitive Bipartite Graphs](https://doi.org/10.1007/S00373-007-0725-0), for related connectivity questions concerning bipartite vertex-transitive graphs.

The sumset inequality is classical. The overlapping-window argument is a sufficient condition for the finite offset conjecture; historical priority has not been established.

# Sparse outlier palettes

Let $D$ have exactly $k\ge3$ negative and $k$ nonnegative offsets, with $H_m(D)$ as in the [sharp vertex-connectivity conjecture](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

## A separated final mark

**Proposition.** Let $0=f_0<f_1<\cdots<f_{2k-1}=Q$, $L=f_{2k-2}$, $f_{k-1}<a\le f_k$, and $D=\{f_i-a:0\le i<2k\}$. Set $m=Q-k+1$ and $g=\gcd(L,f_1,\ldots,f_{k-1})$. Suppose

$$
L>2f_{k-1},\qquad m+1-a+f_1\ge L,\qquad L\le m,
$$

and

$$
Q\bmod L\notin\{0,f_k,\ldots,f_{2k-3}\}.
$$

Suppose also that either $g=1$ or $a-k+1\ge kg-1$. Then every component $C$ of $H_m(D)$ satisfies $\kappa(C)=\lambda(C)=\delta(C)=k$. The same conclusion holds for every larger $m$.

**Proof.** Contract the paths of the offsets $-a,L-a$; the path labels are $i$ on $A_i$ and $j+a$ on $B_j$, modulo $L$. The matching of offset $f_i-a$ for $1\le i<k$ has $m+1-a+f_i\ge L$ consecutive starting indices and hence provides the complete shift $f_i$. The shifts $\pm f_1,\ldots,\pm f_{k-1}$ are distinct and nonzero modulo $L$. Their Cayley subgraph has degree $2k-2$, and its components are residue classes modulo $g$. The Mader–Watkins bound gives vertex connectivity at least $\lceil 2(2k-1)/3\rceil\ge k$ in each component.

If $g>1$, every nonnegative offset provides a matching of length at least $m-(Q-a)=a-k+1\ge kg-1$. The negative shifts are complete. Thus the [incomplete-shift bridging lemma](P051-primitive-quotients.md) establishes the required componentwise vertex connectivity of the full quotient.

For the local lifting conditions, the marks other than $Q$ have distinct residues modulo $L$ except for the central pair $0,L$. The only possible additional coincidence involves $Q$ and a negative mark $f_i$, $1\le i<k$. At any vertex incident to both corresponding offsets, all $k$ nonnegative offsets are incident: availability of the largest nonnegative offset implies availability of each smaller nonnegative offset. Thus its degree is at least $k+1$. Moreover, $0$ and $Q$ cannot both be incident to one vertex because their difference exceeds $m$. Hence such a vertex has at most one edge of the contracted pair and at least $k-1$ distinct neighbouring path labels other than its own. In the absence of an additional coincidence, the established minimum-degree bound gives at least $k-2$ other labels at every vertex and at least $k-1$ at each endpoint. The [path contraction lemma](P051-full-residue-shifts.md) now applies.

Each component contains a vertex of degree at most $k$, by the first-representative argument in the [cyclic-core theorem](P051-cyclic-cores.md). Hence all three connectivities in the assertion equal $k$. Increasing the length by one adjoins first the new right vertex using the $k$ nonnegative offsets and then the new left vertex using the $k$ negative offsets. Each new vertex has $k$ neighbours in its residue component, so the conclusion persists. $\square$

## Exponential rulers

**Corollary.** Let $q\ge2$ be an integer and put $f_i=(q^i-1)/(q-1)$ for $0\le i<2k$. For every integer $a$ with $f_{k-1}<a\le f_k$, the palette $D=\{f_i-a:0\le i<2k\}$ satisfies

$$
\kappa(H_m(D))=\lambda(H_m(D))=\delta(H_m(D))=k
$$

whenever $m\ge f_{2k-1}-k+1$.

**Proof.** Here $Q=qL+1$, $f_1=1$, and $g=1$. Also $L=(q^{k-1}+1)f_{k-1}>2f_{k-1}$ and $L-f_k\ge q^k\ge k-2$. These inequalities imply $Q-k+2-a+f_1\ge L$ and $Q-k+1\ge L$. The residue $Q\bmod L=1$ is allowed. The proposition applies and the palette is primitive. $\square$

The marks have distinct positive pairwise differences: $f_j-f_i=q^if_{j-i}$, where $f_{j-i}\equiv1\pmod q$. The largest power of $q$ dividing the difference determines $i$ and the remaining factor determines $j$. Thus these are Golomb rulers, and their associated offset graphs contain no four-cycles.

More generally, fix the first $2k-1$ marks with $L>2f_{k-1}$ and $\gcd(L,f_1,\ldots,f_{k-1})=1$. For every sufficiently large final mark $Q$, all the length inequalities hold for every admissible $a$. The proposition excludes only $k-1$ residue classes modulo $L$, so it certifies a set of final marks of natural density $1-(k-1)/L$. If the initial marks have distinct differences, every $Q>2L$ preserves that property.

## Separator sizes in the distinct-difference regime

**Lemma.** Let a bipartite graph have minimum degree at least $k$ and no four-cycles. Delete $x$ left and $y$ right vertices, where $s=x+y<k$. If $C$ is any surviving component, then its two part sizes satisfy

$$
|C_A|\ge1+(k-y)(k-1)-x,\qquad
|C_B|\ge1+(k-x)(k-1)-y.
$$

In particular $|C|\ge 2+2k(k-1)-ks\ge k(k-1)+2$.

**Proof.** Every surviving vertex has a surviving neighbour, so both parts of $C$ are nonempty. Choose $u\in C_A$. It has at least $k-y$ surviving neighbours. Each has at least $k-1$ other neighbours in the original graph, and these sets of other neighbours are disjoint by the absence of four-cycles. At most $x$ of their union are deleted; every remaining vertex belongs to $C_A$. The right-part inequality follows by symmetry. Adding gives the stated bound. $\square$

This bound alone does not establish the offset conjecture: a palette of $2k$ marks with distinct positive differences already has span at least $\binom{2k}{2}$.

## A limitation of connected complete-shift cores

Consider $k=3$, $D=\{-17,-5,-1,19,47,80\}$ at $m=95$. Its normalized marks are $0,12,16,36,64,97$; their fifteen positive pairwise differences are distinct and their gcd is one. For each opposite-sign pair satisfying $3<L\le m$ and the local path conditions, the degree and component modulus of the full complete-shift Cayley subgraph are as follows.

| Pair | $L$ | Degree | Component modulus |
|---|---:|---:|---:|
| $(-17,19)$ | 36 | 6 | 4 |
| $(-17,47)$ | 64 | 6 | 4 |
| $(-5,19)$ | 24 | 3 | 4 |
| $(-5,47)$ | 52 | 6 | 4 |
| $(-5,80)$ | 85 | 2 | 1 |
| $(-1,19)$ | 20 | 4 | 4 |
| $(-1,47)$ | 48 | 6 | 4 |
| $(-1,80)$ | 81 | 2 | 1 |

There is no qualifying pair having a connected complete-shift core of degree at least three. Nevertheless the proposition applies with $a=17$, $L=64$, $g=4$, and $a-k+1=15\ge 3g-1$. Thus the original graph has connectivity three. Exact connectivity computations give six for this quotient and three for the original graph.

This disproves the stronger connected-core criterion even for primitive Golomb ruler palettes, not the original conjecture.

## Finite verification

The [verifier](../experiments/P051_sparse_outlier_check.py) checks the arithmetic conditions and distinct differences for 48 exponential palette instances, constructs the quotient and verifies its complete negative shifts and local path conditions for the 12 of these instances of span at most 400, and checks exact original connectivity for the three instances of span at most 40. It also checks the local and full-shift conditions for 192 deterministic outlier samples, including 97 with a negative residue collision; the first eight are independently tested by exact original connectivity. A separate sample of 450 primitive greedily generated Golomb rulers, at orders three through five, admits connected complete-shift certificates of degree at least the required connectivity order; this only tests a necessary feature of the corresponding sufficient criterion, not the connectivity of each such core. The exceptional congruence example above invalidates universality.

These finite checks are not proof premises. The general conjecture, including the unrestricted distinct-difference case, remains open.

## References

- M. E. Watkins, [Connectivity of transitive graphs](https://doi.org/10.1016/S0021-9800(70)80005-9), J. Combin. Theory **8** (1970), 23–29.
- M. Beck, T. Bogart and T. V. Pham, [Enumeration of Golomb rulers and acyclic orientations of mixed graphs](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i3p42), Electron. J. Combin. **19** (2012), P42.

The classical connectivity bound and Golomb ruler terminology are not new. Historical priority for the finite-offset consequences has not been established.

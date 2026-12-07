# Four prime-sum labels as an interval bipartite graph

For odd $n=2m+1$, let $G_n(S)$ have vertex set $[n]$, with two distinct vertices adjacent when their sum belongs to a set $S$ of odd integers.

## Exact reduction

For each $s\in S$ put $d_s=(s-n-2)/2$, and let $D=\{d_s:s\in S\}$. Define a bipartite graph $H_m(D)$ with left vertices $A_0,\ldots,A_m$, right vertices $B_0,\ldots,B_{m-1}$, and

$$
A_kB_j\in E(H_m(D))\quad\Longleftrightarrow\quad j-k\in D.
$$

**Proposition 1.** The graphs $G_n(S)$ and $H_m(D)$ are isomorphic.

**Proof.** Map $A_k$ to $n-2k$ and $B_j$ to $2j+2$. These enumerate the odd and even members of $[n]$, respectively. Their sum equals

$$
(n-2k)+(2j+2)=n+2+2(j-k),
$$

so the edge conditions agree. $\square$

**Proposition 2 (residue obstruction).** If $G_n(S)$ is connected, then

$$
\gcd\{d-d_0:d\in D\}=1
$$

for any fixed $d_0\in D$, provided $|S|\ge2$.

**Proof.** A two-edge walk $A_k,B_j,A_\ell$ satisfies $j-k=d$ and $j-\ell=d'$, for some $d,d'\in D$. Hence $\ell-k=d-d'$. Every walk between left vertices preserves the index modulo the displayed gcd. If the gcd exceeds one, $A_0$ and $A_1$ are disconnected. $\square$

If four prime labels make $G_n(S)$ 2-vertex-connected, exactly two of them are at most $n$, and two are at least $n+2$. Indeed, vertex $1$ needs two distinct prime sum labels no larger than $n$, whereas vertex $n$ needs two distinct prime sum labels at least $n+2$. Thus their four offsets have the form

$$
-W\le d_1<d_2<0\le d_3<d_4\le W.
$$

Both the sign pattern and the gcd-one condition are necessary. They are not sufficient without a condition on the interval length. For $n=7$ and $S=\{3,5,11,13\}$, the offsets are $(-3,-2,1,2)$ and have gcd-one differences, but $G_7(S)$ is a spanning path with vertex order $3,2,1,4,7,6,5$, not a 2-vertex-connected graph. Its endpoints have degree one, and several internal vertices are cut vertices.

## Related finite Toeplitz graphs

The bipartite incidence matrix of $H_m(D)$ has four constant diagonals. Closely related literature includes S. Nicoloso and U. Pietropaoli, [*Bipartite finite Toeplitz graphs*](https://doi.org/10.1016/j.dam.2013.05.020), *Discrete Applied Mathematics* **165** (2014), 233–244, and S. Akbari, S. Hossein Ghorban, S. Malik and S. Qajar, [*Conditions for regularity and for 2-connectivity of Toeplitz graphs*](https://combinatorialpress.com/um/vol110/), *Utilitas Mathematica* **110** (2019), 305–314. The standard finite Toeplitz graph uses undirected absolute differences; $H_m(D)$ uses a rectangular bipartite incidence matrix with signed offsets. No equivalence with the present critical-span assertion has been established. Neither the change of coordinates nor the general theory of Toeplitz graphs is claimed as new.

## Exact component count and divisible-gap theorem

The [residue-path decomposition](P034-residue-path-connectivity-and-divisible-gaps.md)
establishes, for every signed four-offset set
$D=\{-a,-a+u,b-v,b\}$ with $a\ge u+1$ and $b\ge v$,

$$
\boxed{c(H_m(D))=\gcd(a+b,u,v)\qquad(m\ge a+b-1).}
$$

Thus the gcd-one condition is **necessary and sufficient for
ordinary connectivity** throughout the critical-and-larger range.
The proof applies a self-contained Fine–Wilf residue-incidence lemma
to the intersections of two arithmetic path families.

The same argument proves the full **2-vertex-connectivity**
criterion whenever $u\mid v$ or $v\mid u$:

$$
H_m(D)\text{ is 2-vertex-connected}
\iff \gcd(a+b,u,v)=1,\qquad m\ge a+b-1.
$$

This includes arbitrarily large offset spans for which neither
within-pair gap is one. The unrestricted case is now resolved by the [finite-offset parity theorem](P034-finite-offset-biconnectivity.md).

## Extension stability

Write $D=\{d_1,d_2,d_3,d_4\}$ with

$$
d_1<d_2<0\le d_3<d_4,\qquad Q=d_4-d_1.
$$

**Proposition (extension).** For every $m\ge Q-1$,

$$
H_m(D)\text{ is 2-vertex-connected}
\ \Longrightarrow\
H_{m+1}(D)\text{ is 2-vertex-connected}.
$$

**Proof.** The old graph is an induced subgraph of the new graph. Add $B_m$ first. It has the two distinct old neighbors $A_{m-d_3}$ and $A_{m-d_4}$, because $m\ge Q-1\ge d_4$. Then add $A_{m+1}$. It has two distinct neighbors $B_{m+1+d_1}$ and $B_{m+1+d_2}$ in the enlarged graph. Both indices lie between $0$ and $m$, and $d_1\le-2$, so the first is an old right vertex. Adding a vertex adjacent to two distinct vertices of a 2-vertex-connected graph preserves 2-vertex-connectivity. Applying this twice proves the claim. $\square$

**Corollary (critical-size reduction).** For every fixed $D$ as above,

$$
H_m(D)\text{ is 2-vertex-connected for all }m\ge Q-1
\quad\Longleftrightarrow\quad
H_{Q-1}(D)\text{ is 2-vertex-connected}.
$$

This equivalence requires no coprimality hypothesis. The bound $Q-1$ is sharp as a uniform lower threshold: for $D=\{-3,-2,0,2\}$ one has $Q=5$; $H_3(D)$ has a vertex $A_1$ of degree one, while $H_4(D)$ is 2-vertex-connected.

## An unbounded-span family

**Theorem (consecutive pairs).** For all integers $a\ge2$ and $e\ge0$, let

$$
D=\{-a,-a+1,e,e+1\}.
$$

Then $H_m(D)$ is 2-vertex-connected for every $m\ge a+e$.

**Proof.** Put $m=a+e$, so that $Q=d_4-d_1=m+1$. For $0\le k<m$ define

$$
j(k)=
\begin{cases}
k+e+1,&0\le k\le a-2,\\
k-a+1,&a-1\le k<m.
\end{cases}
$$

The values $j(k)$ run exactly once through $0,\ldots,m-1$. In each case both $j(k)-k$ and $j(k)-(k+1)$ lie in $D$. Hence

$$
A_0,B_{j(0)},A_1,B_{j(1)},\ldots,A_{m-1},B_{j(m-1)},A_m
$$

is a Hamiltonian path in $H_m(D)$. Its first right vertex is $B_{e+1}$ and its last right vertex is $B_e$. The additional edge $A_0B_e$ closes the path with $A_m$ omitted into a spanning cycle on the other $2m$ vertices. The remaining vertex $A_m$ has distinct neighbors $B_e$ and $B_{e+1}$ on that cycle. The graph is therefore 2-vertex-connected. The extension proposition proves the claim for all larger $m$. $\square$

This family has unbounded $Q=a+e+1$ and satisfies the gcd-one condition automatically. It does not impose any primality condition on the four translated edge sums.

## One consecutive pair

The [one-consecutive-pair theorem](P034-one-consecutive-pair-and-prime-gaps.md)
proves 2-vertex-connectivity for all $m\ge Q-1$ whenever either the two
negative offsets or the two nonnegative offsets are consecutive,
**without requiring the other pair to be consecutive**. Its proof gives
a spanning ear decomposition. The family has unbounded span $Q$.

This construction also provides a
[simpler infinite-family corollary](P034-one-consecutive-pair-and-prime-gaps.md#a-simpler-infinite-family-proof-for-prime-sum-graphs)
for the original prime-sum graphs using the fixed twin primes $269,271$
and the established prime-gap bound $246$.

## A bounded-span theorem

**Theorem (computer-assisted).** Suppose

$$
d_1<d_2<0\le d_3<d_4,\qquad
Q=d_4-d_1\le50,\qquad
\gcd(d_2-d_1,d_3-d_1,d_4-d_1)=1.
$$

Then $H_m(D)$ is 2-vertex-connected for every $m\ge Q-1$.

**Proof.** Write $D=\{-a,-c,e,b\}$, where $2\le a$, $1\le c<a$, $0\le e<b$, and $Q=a+b$. The gcd condition becomes

$$
\gcd(a-c,a+e,Q)=1.
$$

The [exact finite verifier](../experiments/P034_critical_span_certificate.py) enumerates every $3\le Q\le50$, $2\le a<Q$, $1\le c<a$ and $0\le e<Q-a$. It tests the gcd condition and checks 2-vertex-connectivity of $H_{Q-1}(D)$ using integer arithmetic and an articulation-point depth-first search. All $211{,}587$ gcd-one instances pass; the number of quadruples examined at each fixed $Q$ before gcd filtering is $\binom Q3$. The extension proposition completes the proof for every $m\ge Q-1$. $\square$

The finite verification is a component of the proof; it is not a symbolic proof for arbitrary $Q$. An independent NetworkX implementation agreed on 300 randomly sampled test cases.

## Cubic kernels and fixed-gap finite reduction

For $D=\{-a,-a+u,b-v,b\}$, the critical graph
$H_{a+b-1}(D)$ has exactly $2(u+v-1)$ vertices of degree three;
all other vertices have degree two. In the connected case,
suppressing the degree-two vertices produces a cubic multigraph
whose bridges are exactly the obstruction to 2-vertex-connectivity.

The [periodicity lemma and bounded-gap theorem](P034-cubic-kernels-and-periodicity.md)
show that, for each fixed pair $u,v$, only
$(u+v-1)^2$ parameter pairs $(a,b)$ need to be checked:
the cubic kernel is invariant under $a\mapsto a+v$ when $a\ge2u$
and under $b\mapsto b+u$ when $b\ge2v-1$.
An exact finite certificate verifies the gcd-one cases for all
$1\le u,v\le24$, establishing 2-vertex-connectivity for
**arbitrarily large spans** with those fixed gap bounds.
No uniform theorem for unbounded $u,v$ follows.

The same note identifies a 13-vertex critical graph whose
degree-two suppression is the non-Hamiltonian Petersen graph.
Consequently the universal bridge-elimination conjecture
cannot be proved by establishing Hamiltonicity of every cubic
kernel.

## Unconditional long-interval theorem

The [six-cycle theorem](P034-universal-four-prime-sum-biconnectivity.md#2-long-interval-2-connectivity) proves that each connected component is 2-vertex-connected whenever $m\ge3Q$. Combining it with the exact component formula proves the gcd-one characterization in that range. Together with effective prime estimates and exact finite certificates, this resolves P034 at every odd order at least seven, independently of the following sharper conjecture.

<a id="structural-conjecture"></a>

## Critical-span theorem

**Critical-span theorem.** For every four integers $d_1<d_2<0\le d_3<d_4$ whose differences have gcd one, $H_{Q-1}(D)$ is 2-vertex-connected, where $Q=d_4-d_1$.

By the extension proposition this would also hold for every $m\ge Q-1$. It is stronger than the earlier sufficient-condition candidate $m\ge2W-1$ when $D\subseteq[-W,W]$, because $Q\le2W$. The [parity proof](P034-finite-offset-biconnectivity.md) establishes this for arbitrary spans and extends it to all finite offset sets with at least two offsets on each side of zero.

<a id="consequence-if-the-criterion-holds"></a>

## Consequence for prime sums

**Proposition 3.** The four-offset criterion, together with the established [P033 prime-palette density theorem](P033-prime-palette-density-and-reflection-criterion.md), implies that four distinct prime sums make $G_n(S)$ 2-vertex-connected for every sufficiently large odd $n$.

**Proof.** Fix $0<\delta<1/5$. The P033 density theorem gives, for every sufficiently large odd $n$, primes $p<q<n<r$, each within $\delta n$ of $n$, with

$$
\gcd((q-p)/2,(r-p)/2)=1.
$$

The prime number theorem supplies another prime $s\ne r$ in $(n,(1+\delta)n)$. The four offsets associated with $p,q,r,s$ have exactly two negative and two nonnegative entries and gcd-one differences. Moreover, with $W=\max|d|$,

$$
W<\frac{\delta n}{2}+1,\qquad m=\frac{n-1}{2}\ge2W-1
$$

for sufficiently large $n$. The four-offset theorem therefore gives 2-vertex-connectivity. $\square$

The critical-span criterion is now proved. The prime-sum problem itself is resolved by the [long-interval six-cycle theorem and finite certificate](P034-universal-four-prime-sum-biconnectivity.md), without that hypothesis. The previously established [infinite-family theorem](P034-infinitely-many-four-prime-biconnected.md) is also independent of the critical-span conjecture.

# Connectivity and biconnectivity of finite offset graphs

The [sharp higher edge-connectivity theorem](P034-sharp-edge-connectivity.md) extends this result to the shorter threshold for palettes with more offsets. The corresponding higher vertex-connectivity question is [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

Let $D\subset\mathbb Z$ be finite, with at least two negative and two nonnegative elements. The graph $H_m(D)$ has vertices $A_0,\ldots,A_m$ and $B_0,\ldots,B_{m-1}$, with $A_kB_j$ an edge if and only if $j-k\in D$.

**Theorem.** Put $d=\min D$, $Q=\max D-d$ and $h=\gcd\{t-d:t\in D\}$. If $m\ge Q-1$, the connected components are precisely

$$
\{A_k:k\equiv r\pmod h\}\ \cup\ \{B_j:j-d\equiv r\pmod h\},\qquad r\in\mathbb Z/h\mathbb Z.
$$

Every component is 2-vertex-connected. The bound $Q-1$ is sharp uniformly for each $Q\ge3$.

**Proof.** First take $D=\{-a,-a+u,b-v,b\}$, with $1\le u<a$, $1\le v\le b$, and $m=Q-1$, where $Q=a+b$. The negative edges form $u$ disjoint paths $N_i$, $0\le i<u$, of the form

$$
A_{a-u+i},B_i,A_{a+i},B_{i+u},A_{a+i+u},\ldots,B_{\sigma_i},
$$

where $\sigma_i$ represents $i$ modulo $u$ in $[b,b+u-1]$. The nonnegative edges form $v$ disjoint paths of the form

$$
B_{b-v+r},A_r,B_{b+r},A_{r+v},B_{b+r+v},\ldots,A_{\rho_r},
\qquad 0\le r<v,
$$

where $\rho_r$ represents $r$ modulo $v$ in $[a-1,a+v-2]$. Index the latter paths by $P_t$, $t\bmod v$, so that $A_k$ on one of them belongs to $P_{k-a+1}$ and $B_j$ to $P_{j-Q+1}$. The negative paths cover the $A$-indices $[a-u,Q-1]$ and the $B$-indices $[0,b+u-1]$; the nonnegative paths cover $[0,a+v-2]$ and $[b-v,Q-2]$, respectively. Together they cover every vertex, and both endpoints of each negative path lie on nonnegative paths.

Consider a two-colouring in which all nonnegative edges and all but at most one negative edge are monochromatic. Let $f(t)\in\{0,1\}$ be the colour of $P_t$. For each $b-v\le j<b$, the negative two-edge path

$$
B_j,A_{a+j},B_{j+u}
$$

exists and has endpoint colours $f(j-Q+1)$ and $f(j+u-Q+1)$. These $v$ paths are pairwise edge-disjoint. Thus at most one residue $t\bmod v$ satisfies $f(t)\ne f(t+u)$. The number of such residues is even, since addition of $u$ permutes the residues. It is therefore zero, and $f$ factors modulo $g=\gcd(u,v)$.

The endpoints of $N_i$ now have colours $f(i+1)$ and $f(i-Q+1)$, interpreted modulo $g$. Since $g\mid u$, the number of indices $0\le i<u$ with unequal endpoint colours is even: each residue modulo $g$ occurs equally often, and addition of $Q$ permutes these residues. Yet a single bichromatic negative edge would make precisely one negative path have unequal endpoint colours. Hence all edges are monochromatic, and $f$ is invariant under addition of $Q$, so it factors modulo $h=\gcd(Q,u,v)$.

Deleting a bridge with negative offset would yield a colouring with exactly one bichromatic edge. This is impossible. Index reversal $A_k\mapsto A_{m-k}$, $B_j\mapsto B_{m-1-j}$ transforms $D$ to $-1-D$ and excludes bridges with nonnegative offsets as well.

The incidence conditions at $A_k$ are $k\ge a$, $k\ge a-u$, $k\le a+v-2$, $k\le a-2$; at $B_j$ they are $j\le b-1$, $j\le b+u-1$, $j\ge b-v$, $j\ge b$. Consequently every vertex has degree two or three. A cut vertex in a bridgeless graph must have degree at least four, because each component separated by its deletion requires at least two incident edges. Every component is therefore 2-vertex-connected.

Apply the colouring argument to the indicator of any component. All negative paths are monochromatic, with $N_i$ of colour $f(i+1)$. The colour of $A_k$ is $f(k-a+1)$ and that of $B_j$ is $f(j+1)$, modulo $h$. Thus every indicator is constant on each asserted residue class. Conversely all offsets are congruent to $-a$ modulo $h$, so no edge joins distinct classes. All $h$ classes occur among the left vertices.

For larger $m$, add $B_m$ with old neighbours $A_{m-b},A_{m-b+v}$, then $A_{m+1}$ with neighbours $B_{m+1-a},B_{m+1-a+u}$. Each pair belongs to the same existing residue component. All other incidences preserve the residue classes. Attaching a vertex to two distinct vertices of a 2-vertex-connected graph preserves 2-vertex-connectivity. Induction proves both assertions for four offsets.

For general $D$, any two incident edges belong to a spanning subgraph $H_m(F)$ with $F\subset D$ consisting of two negative and two nonnegative offsets. Its span is at most $Q$. Its components are 2-vertex-connected by the four-offset case, so the two other endpoints are joined after deletion of the common vertex. All neighbours of any vertex are therefore joined after its deletion, and minimum degree is at least two. This proves 2-vertex-connectivity of every component.

To count components, use all such four-element sets $F$ containing both extreme offsets $d,d+Q$. Their component moduli $h_F=\gcd\{t-d:t\in F\}$ divide $Q$ and have gcd $h$. On the first $Q$ left vertices, identified with $\mathbb Z/Q\mathbb Z$, every component indicator is invariant under addition of every $h_F$, hence under addition of $h$. Every other vertex is joined in any one of these subgraphs to one of the first $Q$ left vertices in its own residue class modulo $h_F$, hence modulo $h$. Distinct classes modulo $h$ cannot be joined by any edge. This proves the asserted classification.

For sharpness take $D=\{1-Q,2-Q,0,1\}$ and $m=Q-2$ for any $Q\ge3$. Then $h=1$, but $A_{Q-3}$ has degree one. $\square$

## Prescribed odd sums

**Corollary.** Let $n$ be odd and $S$ a finite set of odd integers containing at least two elements at most $n$ and at least two greater than $n$. Suppose $\max S-\min S\le n+1$. The graph on $[n]$ with edges between distinct vertices whose sum belongs to $S$ has exactly

$$
\gcd\{(s-\min S)/2:s\in S\}
$$

components, each 2-vertex-connected.

**Proof.** Put $n=2m+1$ and identify $A_k$ with $n-2k$ and $B_j$ with $2j+2$. The offset of $s$ is $(s-n-2)/2$, and the span hypothesis gives $m\ge Q-1$. $\square$

In particular the structural conjecture in the [four-offset reduction](P034-four-offset-graph-reduction.md) is resolved. The [all-odd-order prime-sum theorem](P034-universal-four-prime-sum-biconnectivity.md) remains an independent unconditional computer-assisted result.

## Related literature

- N. J. Fine and H. S. Wilf, [*Uniqueness theorems for periodic functions*](https://doi.org/10.1090/S0002-9939-1965-0174934-9), Proc. Amer. Math. Soc. **16** (1965), 109–114.
- S. Nicoloso and U. Pietropaoli, [*Bipartite finite Toeplitz graphs*](https://doi.org/10.1016/j.dam.2013.05.020), Discrete Appl. Math. **165** (2014), 233–244.
- S. Akbari, S. H. Ghorban, S. Malik and S. Qajar, [*Conditions for regularity and for 2-connectivity of Toeplitz graphs*](https://combinatorialpress.com/um/vol110/), Utilitas Math. **110** (2019), 305–314.

The symmetric Toeplitz adjacency model differs from the rectangular signed-offset biadjacency model here. Historical priority is unverified; the full-text comparison with Akbari et al. remains outstanding. The proof has no computational dependency and has not been formalized in Lean.

# Asymmetric propagation from shifted core windows

Use the notation and hypotheses of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md): at least $k$ negative and $k$ nonnegative offsets, $k\ge3$, and $m\ge Q-k+1$, where $Q=\max D-\min D$. The [short-core propagation theorem](P051-short-core-propagation.md) uses aligned windows and more than half the connectivity order in offsets of each sign. Both restrictions can be relaxed.

## 1. Shifted windows

Fix an integer $z$, a length $\ell\le m-|z|$, and a subpalette $F\subseteq D$. Suppose that $F-z$ contains at least $s$ negative and $s$ nonnegative offsets, $2\le s\le k$, that $\ell\ge\max F-\min F-s+1$, and that each component of $H_\ell(F-z)$ is $s$-vertex-connected. For $c\in F$ write

$$
g=\gcd\{d-c:d\in F\},\qquad h=\gcd\{d-c:d\in D\}.
$$

Suppose that $D$ contains sets of offsets $E_-,E_+$, all congruent to $c$ modulo $g$, satisfying

$$
E_-\subseteq[z-\ell-1,\min(-1,z-1)],\qquad
E_+\subseteq[\max(0,z),z+\ell],
$$

with cardinalities $a,b\ge1$ and $a+b\ge k+1$. Let $L(d)$ be the length of the matching of offset $d$, namely $m+1+d$ for negative $d$ and $m-d$ otherwise. As in the short-core theorem, assume

$$
\gcd\bigl(g,\{d-c:d\in D,\ L(d)\ge kg-1\}\bigr)=h.
$$

This last condition is automatic if $g=h$.

**Theorem 1.** Every separating set $S$ of fewer than $k$ vertices in a component of $H_m(D)$ meets each admissible shifted core window

$$
W_x=\{A_x,\ldots,A_{x+\ell}\}\cup
\{B_{x+z},\ldots,B_{x+z+\ell-1}\},
\qquad
\max(0,-z)\le x\le m-\ell-\max(0,z),
$$

in at least $s$ vertices.

**Proof.** Colour survivors with two colours, constant along surviving edges, but nonconstant in some original component. Suppose a window contains fewer than $s$ holes. Using $F$ within that window gives a translate, with separate origins in the two parts, of $H_\ell(F-z)$. Its components survive connected and nonempty. The [component classification](P034-sharp-edge-connectivity.md) for the translated palette gives a function $f$ modulo $g$ prescribing the colours of all survivors in the window as $f(i)$ on $A_i$ and $f(j-c)$ on $B_j$. Call a survivor wrong if its actual and prescribed colours differ. Write $q_A,q_B$ for the numbers of holes in the two parts, so $q_A+q_B\le k-1$.

Extend the window independently in each direction. In the rightward extension, when the current rightmost indices are $j$ and $j+z-1$, adjoin $B_{j+z}$ and then $A_{j+1}$, using respectively $E_+$ and $E_-$. The chosen neighbours are already in the extended window: for $B_{j+z}$ their left indices belong to $[j-\ell,j]$ and for $A_{j+1}$ their right indices belong to $[j+z-\ell,j+z]$. These bounds also hold for the first extension step.

When a physical right boundary is reached, continue adjoining the remaining vertices in the other part. If $z>0$, these are left vertices $A_i$ with $m-z<i\le m$, using $E_-$. Their chosen right indices satisfy $m-\ell\le i+d\le m-1$. If $z<0$, these are right vertices $B_j$ with $m+z\le j<m$, using $E_+$. Their chosen left indices satisfy $m-\ell\le j-d\le m-1$. In either case the indicated indices are already present, since the original window fits in both parts.

For leftward extension, when the current leftmost indices are $j$ and $j+z$, adjoin $B_{j+z-1}$ and then $A_{j-1}$ using respectively $E_-$ and $E_+$. Their chosen neighbours lie respectively in $[j,j+\ell]$ and $[j+z-1,j+z+\ell-1]$. At the left boundary, if $z>0$, the remaining right vertices have indices $0\le j<z$; using $E_-$ gives left indices in $[0,\ell]$. If $z<0$, the remaining left vertices have indices $0\le i<-z$; using $E_+$ gives right indices in $[0,\ell-1]$. Again these are already present. The two directions thus cover the full graph. In each direction the offsets chosen for any new vertex depend only on its part, including the boundary tail, and all chosen neighbours have its prescribed colour.

Consider one direction. Let $n_A,n_B$ be the numbers of chosen neighbours for new vertices in the respective parts: $(a,b)$ to the right and $(b,a)$ to the left. There is a part $U$ whose opposite part $V$ has $q_V<n_U$ holes, for otherwise $q_A+q_B\ge n_A+n_B$. Until the first wrong vertex of $U$, every wrong vertex of $V$ has all its chosen neighbours deleted. If $Z$ is the set of their indices, translates by a fixed set of $n_V$ offsets are contained in the holes of $U$. The elementary inequality $|Z+E|\ge|Z|+|E|-1$ for nonempty finite integer sets gives at most $(q_U-n_V+1)_+$ such wrong vertices, where $x_+=\max(0,x)$.

A first wrong vertex of $U$ would require $n_U$ neighbours among holes or earlier wrong vertices of $V$. But

$$
q_V+(q_U-n_V+1)_+
\le\max(q_V,k-n_V)<n_U.
$$

Consequently no vertex of $U$ is wrong in this extension, and the wrong vertices of $V$ number at most $(q_U-n_V+1)_+$.

Choose such a part $U$ separately for the two directions. If the chosen part is the same in both, all wrong vertices lie in the opposite part, and their number is at most

$$
(q_U-a+1)_++(q_U-b+1)_+\le q_U.
$$

Indeed if both terms are positive their sum is at most $2q_U-k+1\le q_U$, and otherwise the assertion follows from $a,b\ge1$. If the chosen parts differ, the total number of wrong vertices in either part is at most the number of holes in its opposite part. In either case, the total number of wrong vertices is at most $k-1$, and in each individual part the combined number of holes and wrong vertices is at most $k-1$.

If translation by $d-c$ does not preserve $f$, it changes at least two residues modulo $g$, by equality of the two opposite binary transition counts. For $L(d)\ge kg-1$, the matching of offset $d$ then has at least $2k-1$ prescribed bichromatic edges: take $kg-1$ consecutive starting indices and extend by one to obtain $k$ full residue cycles. These edges are vertex-disjoint. Each must meet a hole or a wrong vertex, whereas there are at most $2k-2$ such vertices in total. Hence every long shift preserves $f$, so the gcd hypothesis implies that $f$ factors modulo $h$. Every original edge therefore joins vertices with the same prescribed colour.

A wrong vertex would now have all its neighbours among holes or wrong vertices in the opposite part. Their combined number is at most $k-1$, contrary to minimum degree at least $k$. There are no wrong vertices, and the actual colouring is constant within each original residue component. This is the required contradiction. $\square$

## 2. Packing and four-offset cores

Put $M=m-|z|$ and $N=\lceil k/s\rceil$. The window intersections depend only on the starting indices, whose range has length $M-\ell$. The packing argument of the [short-core theorem](P051-short-core-propagation.md) applies with $M$ in place of $m$. In detail, if $M\ge N(\ell+1)-1$ choose $N$ disjoint windows; if $M\le N\ell$ choose covering windows with gaps at most $\ell$; otherwise choose successive gaps $\ell$ or $\ell+1$ with total $M-\ell$. In these three cases the total excess multiplicity is respectively zero, $N(2\ell+1)-(2M+1)$, and $N(\ell+1)-1-M$.

**Corollary 2.** Under the hypotheses of Theorem 1, each component of $H_m(D)$ is $k$-vertex-connected if

$$
m-|z|\ge\max\left\{
\ell,\ N(\ell+1-s)+k-1,\
\left\lceil\frac{N(2\ell+1-s)+k-1}{2}\right\rceil
\right\}.
$$

Indeed the excess multiplicity is then at most $Ns-k$, so summing the $N$ lower bounds on the hole counts contradicts $|S|<k$. Minimum degree gives the component order condition. $\square$

The same reasoning allows windows from different admissible cores, lengths and displacements: if their respective certified hole lower bounds sum to $k$ plus at least their total excess multiplicity, the connectivity conclusion follows.

Taking $s=2$, the [four-offset theorem](P034-sharp-edge-connectivity.md) makes the criterion unconditional. In particular a primitive four-element subset $F=\{f_1<f_2<f_3<f_4\}$ can be used with any $f_2<z\le f_3$, not only with a subset balanced around zero. For such a core the long-shift condition is vacuous.

For example, take

$$
D=\{-44,-18,-1,2,38,62\},\qquad
F=\{-44,-18,-1,2\}.
$$

Here $k=3$, $m=104$, $z=-9$, $\ell=47$, $E_-=\{-44,-18\}$ and $E_+=\{2,38\}$. The shifted core is primitive and balanced, and its span is $46$. The length condition is $m-|z|=95\ge94$. Thus the graph is three-connected. All fifteen positive pairwise differences of $D$ are distinct, so no period can admit two paired residues. The smallest span of any balanced four-offset subset around zero is $56$, and the aligned four-offset packing criterion fails.

## 3. Finite comparisons

The [supplementary verifier](../experiments/P051_shifted_core_check.py) compares three versions of the four-offset criterion restricted to primitive cores, at the sharp length: aligned with more than half the order in offsets of each sign, aligned with the asymmetric threshold, and shifted with the asymmetric threshold. At each order it draws 500 minimal palettes by independently sampling the two extrema and then the remaining offsets of each sign, and retains primitive palettes. Extrema lie between $-79$ and $79$.

| $k$ | Primitive samples | Aligned symmetric | Aligned asymmetric | Shifted asymmetric |
|---:|---:|---:|---:|---:|
| 3 | 479 | 106 | 106 | 120 |
| 4 | 497 | 145 | 225 | 254 |
| 5 | 500 | 93 | 155 | 179 |
| 6 | 500 | 53 | 183 | 202 |
| 7 | 500 | 37 | 107 | 125 |
| 8 | 500 | 11 | 105 | 137 |

The counts concern coverage of these sufficient conditions, not the validity of the conjecture on the remaining samples. Sixteen selected examples are independently checked by exact NetworkX componentwise vertex-connectivity calculations, including both displacement signs, a nonprimitive palette, and a nonprimitive core whose modulus is reduced by long shifts. All checks pass. The computations are not proof premises.

The unrestricted conjecture remains open. Historical priority has not been established.

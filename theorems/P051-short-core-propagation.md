# Short-core propagation and long-shift completion

Use the notation of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). Assume $k\ge3$, at least $k$ offsets of each required sign, and $m\ge Q-k+1$, where $Q=\max D-\min D$.

The following criterion does not require a translated or paired core. A smaller-order core supplies an initial periodic colouring; offsets near zero propagate it, and sufficiently long matchings eliminate the remaining periods.

## 1. Propagation theorem

Let $2\le s\le k$ and $t=\lfloor k/2\rfloor+1$. Suppose $F\subseteq D$ has at least $s$ negative and $s$ nonnegative offsets. Fix $c\in F$ and set

$$
g=\gcd\{d-c:d\in F\},\qquad
h=\gcd\{d-c:d\in D\}.
$$

Choose $\ell\le m$ such that $\ell\ge\max F-\min F-s+1$, and suppose every component of $H_\ell(F)$ is $s$-vertex-connected. Suppose there are $t$ distinct negative offsets $-a_1,\ldots,-a_t$ and $t$ distinct nonnegative offsets $b_1,\ldots,b_t$ in $D$, all congruent to $c$ modulo $g$, with

$$
1\le a_i\le\ell+1,\qquad 0\le b_i\le\ell.
$$

For $d\in D$ write $L(d)$ for its matching length:

$$
L(d)=
\begin{cases}
m+1+d,&d<0,\\
m-d,&d\ge0.
\end{cases}
$$

Assume the long shifts generate the required modulus:

$$
\gcd\bigl(g,\{d-c:d\in D,\ L(d)\ge kg-1\}\bigr)=h.
$$

The gcd of $g$ with an empty set is $g$. In particular this assumption is automatic for $g=h$, including primitive $F$.

**Theorem 1.** If deletion of a set $S$ of fewer than $k$ vertices disconnects a component of $H_m(D)$, then every translated core window

$$
W_x=\{A_x,\ldots,A_{x+\ell}\}\cup
\{B_x,\ldots,B_{x+\ell-1}\},
\qquad 0\le x\le m-\ell,
$$

contains at least $s$ deleted vertices.

**Proof.** Colour all surviving vertices red or blue, constant along surviving edges, with both colours occurring in a disconnected component. Suppose some window $W_x$ contains fewer than $s$ deleted vertices.

Using only the offsets of $F$, the window is a translate of $H_\ell(F)$. Its components are the prescribed residue classes modulo $g$, by the [component classification theorem](P034-sharp-edge-connectivity.md). Each survives connected and nonempty. Consequently there is a function $f$ modulo $g$ agreeing with the actual colours of all survivors in the window, in the form

$$
A_i\longmapsto f(i),\qquad B_j\longmapsto f(j-c).
$$

Call these the predicted colours. A wrong vertex is a surviving vertex whose actual colour differs from its predicted colour.

Let $U$ be a part with the larger number $q$ of holes, and $V$ the other part, with $v$ holes. Thus $q+v\le k-1$ and $v<t$. We first prove that every surviving vertex of $U$ has its predicted colour.

Extend the window to the right, successively adjoining a right vertex and then a left vertex. When the current window ends at left index $j$ and right index $j-1$, the new $B_j$ has the $t$ neighbours $A_{j-b_i}$ in the existing window. The new $A_{j+1}$ has the $t$ neighbours $B_{j+1-a_i}$ in the enlarged window. All chosen neighbours have the same predicted colour as the new vertex. This follows from congruence of the offsets modulo $g$.

Until the first wrong vertex of $U$, every newly adjoined wrong vertex of $V$ must have all its $t$ chosen neighbours deleted. Their index sets are translates of a fixed $t$-element integer set $E$ (depending only on the part and the direction of extension). If $Z$ is the set of indices of these wrong vertices of $V$, then $Z+E$ is contained in the $q$ deleted indices of $U$.

For finite nonempty integer sets, $|Z+E|\ge |Z|+|E|-1$: in increasing order, concatenate the sums obtained by traversing one set at the minimum of the other, and then traversing the other set at the maximum of the first. Thus the number of earlier wrong vertices of $V$ is at most $\max(0,q-t+1)$, including the case $Z=\varnothing$.

If a first wrong vertex of $U$ were adjoined, all of its $t$ chosen neighbours would have to be holes or wrong vertices of $V$. But their total number is bounded by

$$
v+\max(0,q-t+1)\le\max(v,k-t)<t,
$$

since $2t>k$. This is impossible. The rightward extension therefore has no wrong vertices of $U$, and has at most $\max(0,q-t+1)$ wrong vertices of $V$.

Independently extend the original window to the left, adjoining first a right vertex and then a left vertex. If its initial indices are $j$, the new $B_{j-1}$ uses the $t$ neighbours $A_{j-1+a_i}$ and the new $A_{j-1}$ uses the $t$ neighbours $B_{j-1+b_i}$. The same argument applies with the corresponding fixed sets of offsets. Taken together, the two extensions cover the entire graph. There are no wrong vertices of $U$, and the total number of wrong vertices of $V$ is at most $2\max(0,q-t+1)$.

We next show that $f$ is invariant under every long shift in the gcd hypothesis. If translation by $d-c$ changes a binary function modulo $g$, it changes at least two residues: the numbers of red-to-blue and blue-to-red changes are equal. In any block of $kg-1$ consecutive indices there are therefore at least $2k-1$ indices $i$ with $f(i)\ne f(i+d-c)$, by adjoining one index to obtain $k$ complete residue cycles. An offset with $L(d)\ge kg-1$ would consequently supply at least $2k-1$ predicted bichromatic edges, all disjoint.

Each predicted bichromatic edge must meet a deleted or wrong vertex; otherwise its actual surviving endpoints have different colours. But the number of such vertices is at most

$$
k-1+2\max(0,q-t+1)
\le k-1+2(k-t)\le2k-2.
$$

This contradicts the disjointness of the edges. Thus all the indicated translations preserve $f$. By the gcd hypothesis, $f$ factors through residues modulo $h$. All edges of the full graph now join vertices of the same predicted colour.

Every surviving vertex in $V$ has a surviving neighbour in $U$, because the [minimum-degree theorem](P034-sharp-edge-connectivity.md) gives degree at least $k$ and fewer than $k$ vertices were deleted. Since no surviving vertex of $U$ is wrong, no surviving vertex of $V$ can be wrong either. The actual colouring is therefore constant on each full residue component, a contradiction. $\square$

## 2. Packing core windows

Put $N=\lceil k/s\rceil$. Define

$$
E=\max\{0,\ N(\ell+1)-1-m,\ N(2\ell+1)-(2m+1)\}.
$$

**Theorem 2.** Under the hypotheses of Theorem 1, if $Ns-E\ge k$, every component of $H_m(D)$ is $k$-vertex-connected.

**Proof.** If $m\ge N(\ell+1)-1$, take $N$ disjoint windows with starting indices $0,\ell+1,\ldots,(N-1)(\ell+1)$. Each contains at least $s$ holes by Theorem 1, a contradiction.

If $\ell\le m\le N\ell$, take $N$ windows with first start zero, last start $m-\ell$, and successive gaps at most $\ell$ (repeated windows are allowed). These cover both parts of the graph, since the right interval of each window has length $\ell$. Their sum of vertex counts minus the size of their union is $N(2\ell+1)-(2m+1)=E$.

If $N\ell<m<N(\ell+1)-1$, take first and last starts as above and successive gaps either $\ell$ or $\ell+1$. A gap of $\ell$ gives exactly one shared left vertex; a gap of $\ell+1$ gives disjoint windows. Nonconsecutive windows are disjoint. Hence their total multiplicity excess is $N(\ell+1)-1-m=E$.

In all cases, summing hole counts in the selected windows counts each distinct hole once, with excess at most $E$. Therefore $|S|\ge Ns-E\ge k$, a contradiction. The order condition follows from the minimum-degree bound. $\square$

Equivalently the length condition in Theorem 2 is

$$
m\ge\max\left\{
\ell,\ N(\ell+1-s)+k-1,\
\left\lceil\frac{N(2\ell+1-s)+k-1}{2}\right\rceil
\right\}.
$$

The two inequalities account separately for the gap between disjoint left and right windows and for their total multiplicity.

## 3. An unconditional criterion using four offsets

Take $s=2$ and let $F$ consist of two negative and two nonnegative offsets. Its componentwise two-connectivity at $\ell\ge\max F-\min F-1$ is established in [P034](P034-sharp-edge-connectivity.md). Theorem 2 is therefore unconditional at every order $k\ge3$.

In particular, if $F$ is primitive, choose $t=\lfloor k/2\rfloor+1$ offsets of each sign closest to zero in $D$. Write $a_t$ for the largest negative magnitude among those chosen and $b_t$ for the largest nonnegative offset. Put

$$
\ell=\max\{\max F-\min F-1,\ a_t-1,\ b_t\},\qquad
N=\lceil k/2\rceil.
$$

The length bound in Theorem 2 then suffices, without any gcd condition on additional matchings. At order three, $t=s=2$ and the simpler condition

$$
Q\ge 2(\max F-\min F)
$$

suffices at the conjectured critical length $m=Q-2$: take $\ell=\max F-\min F-1$. Thus a counterexample of order three cannot contain a primitive four-offset balanced subpalette whose span is at most half that of $D$.

For example, the primitive palette

$$
D=\{-40,-3,-1,2,8,43\},\qquad
F=\{-3,-1,2,8\}
$$

is certified at its critical length $m=81$. All fifteen positive pairwise differences of $D$ are distinct. Hence no period admits two paired residues, so translated-core criteria requiring two or more pairs do not apply.

More generally, for each $k\ge3$ there exist infinitely many minimal palettes with distinct positive pairwise differences satisfying the four-offset criterion. Start with the displayed $F$ and extend it to $t$ offsets of each sign, preserving distinct differences. This can be done by adding each new mark beyond the current extrema at distance greater than the current span. Keep this central set fixed and add the remaining $k-t$ offsets of each sign in the same manner, with arbitrarily large magnitude. The length $\ell$ stays fixed, whereas the critical length grows without bound. This proves the assertion.

The nonprimitive-core version is also unconditional for four offsets. The long-shift condition is automatic if all offsets are congruent modulo $g$, or if all offsets have matching length at least $kg-1$. The latter holds at critical length whenever $\max D\ge k(g+1)-3$ and $-\min D\ge k(g+1)-2$.

## 4. Verification and scope

The [supplementary verifier](../experiments/P051_short_core_check.py) uses exact NetworkX vertex connectivity on 15 deterministic minimal palettes at orders three through seven, including primitive cores, nonprimitive cores preserving their modulus, and nonprimitive cores whose modulus is reduced by long shifts. It also checks the explicit distinct-difference example. All 16 instances pass. The computations are not premises of the theorems.

The argument is a sufficient condition, not a proof of the existence of an appropriate short core for every palette. In particular, it leaves palettes with no suitably concentrated central offsets untreated. No historical priority claim is made.

# Even periods and paired progressions of step two

Use the notation and sign-count hypotheses of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

**Theorem.** Let $k=2r+1\ge5$, let $m$ be even with $m>4r$, and suppose $m\ge Q-k+1$, where $Q=\max D-\min D$. If for some $0\le p<m-2r$,

$$
\{p+2j,\ p-m+2j:0\le j\le r\}\subseteq D,
$$

then every component of $H_m(D)$ is $k$-vertex-connected.

The paired core has span $m+2r$, so the length bound forces $\min D=p-m$ and $\max D=p+2r$. Write $a=m-p$ and $b=p+2r$. Put $T=m/2>2r$.

## 1. Cyclic blocks

The core partitions the vertices into two blocks. In block $e\in\{0,1\}$ the left indices have parity $e$ and the right indices parity $f\equiv e+p\pmod2$, $f\in\{0,1\}$. Write the indices as $e+2x$ and $f+2y$. There are $T$ right indices and $T$ left indices, with an additional left endpoint $x=T$ when $e=0$. Set $c=(p+e-f)/2$. Modulo $T$, the core is the complete cyclic set of shifts $c+[0,r]_{\mathbb Z}$. The two left representatives of residue zero, when both exist, have identical core neighbourhoods. Each block is connected, since $r\ge1$ and every cyclic shift in the interval is present.

Call the other offsets internal or crossing according as their parity agrees or disagrees with $p$. All internal offsets preserve the blocks; any crossing offset joins them.

For any nonempty subset $X$ of the cyclic group of order $T$, addition of $[0,r]_{\mathbb Z}$ grows it by at least $r$ unless the sumset is the whole group. Equality for a proper sumset forces $X$ to be a cyclic interval: each complementary gap of length $g$ contributes $\min(r,g)$ new positions, and at least one gap has length greater than $r$.

Consider a separation colouring with both colours present in both parts of one block, and with $s_A,s_B$ holes in its two parts. Write $X,Y$ for the left red and blue residue sets. Translate the right residues by $-c$. The two sumsets are proper, and their intersection is contained in the right holes. Thus

$$
T+s_B\ge |X+[0,r]|+|Y+[0,r]|
\ge |X|+|Y|+2r\ge T-s_A+2r.
$$

In particular there are at least $2r$ holes in the block. If equality holds, $X,Y$ are disjoint cyclic intervals, the right colour sets are the exclusive parts of the two sumsets, and the intervening left gaps have lengths $\alpha,\beta\le r$. If the block has the additional left endpoint, equality requires both representatives of zero to survive with the same colour. These conclusions also hold for a square block. The argument is the interval case of the [critical paired-core theorem](P051-critical-paired-cores.md).

In particular, deletion of at most $r$ vertices from a block leaves its core connected: each core vertex has degree at least $r+1$, so a disconnected colouring would have both colours in both parts and require $2r>r$ holes.

## 2. A crossing matching

Suppose a crossing offset exists. There is a matching of at least $k$ crossing edges with the following additional property: for either block and either part, at least $r+1$ edges of the matching have endpoints in that part at distinct cyclic residues.

Indeed the matching of offset $d$ has length

$$
L(d)=
\begin{cases}
m+1+d,&d<0,\\
m-d,&d\ge0.
\end{cases}
$$

Its endpoints are consecutive physical indices in each part. If some crossing offset has length at least $2r+2$, this matching suffices. Its length is at most $m$, so it does not repeat the left residue of the two endpoints $0,m$.

If crossing offsets occur only on the nonnegative side, all $k$ required negative offsets have the parity of $p$, whence $a\ge4r+1$. A crossing offset $d$ satisfies $d\le b-1$, so $L(d)\ge a-2r+1\ge2r+2$. If they occur only on the negative side, similarly $b\ge4r$ and $L(d)\ge b-2r+2\ge2r+2$.

It remains to consider crossing offsets of both signs with all lengths at most $2r+1$. Choose $d_-<0\le d_+$. Then $d_+-d_-\ge2m-4r-1>m$, so the two matchings have disjoint endpoints. Neither offset is extreme, and hence

$$
L(d_-)+L(d_+)=2m+1-(d_+-d_-)
\ge m+3-2r\ge2r+5.
$$

The endpoints of the combined matching in each part and parity number at least $\lfloor L(d_-)/2\rfloor+\lfloor L(d_+)/2\rfloor\ge r+2$. Discarding at most one repeated endpoint residue gives the required property.

## 3. Palettes with crossing offsets

Suppose deletion of at most $2r$ vertices disconnects the graph, and colour the survivors red and blue with no bichromatic edge. If both blocks contain at most $r$ holes, both survive connected, and the crossing matching retains an edge, a contradiction.

Otherwise call the block containing at least $r+1$ holes the heavy block. The other block survives connected; colour it red. The minimum-degree bound from [P034](P034-sharp-edge-connectivity.md) gives degree at least $k$ in the original graph, so both bipartition classes contain blue vertices in the heavy block.

If there are no red vertices in the heavy block, the crossing matching gives a contradiction immediately. If there are red vertices in only one part $U$ of that block, let $q$ be the number of holes in its opposite part. Every core neighbour of a red vertex in $U$ is deleted, so the cyclic expansion bound gives at most $q-r$ distinct red residues in $U$. Choose at least $r+1$ matching edges with distinct cyclic endpoints in $U$, using Section 2. Every such edge must meet either a red vertex in $U$ or a hole. At most $q-r$ edges meet the red residues, and at most $2r-q$ meet holes, since the $q$ holes in the opposite part of the heavy block do not meet any of these edges. This accounts for at most $r$ edges, a contradiction.

We may therefore assume both colours occur in both parts of the heavy block. Section 1 forces all $2r$ holes to be in that block, with the stated cyclic interval structure. The light block is intact.

If crossing offsets of both signs exist, choose $d_-<0\le d_+$. Blue left indices must be in the integer interval $[m-d_+,-d_--1]$, since otherwise they meet the intact light block. Blue right indices must belong to $[m+d_-+1,d_+-1]$. The first interval has length at most $d_+-d_--m\le2r-2$, and the second is shorter still. Restriction to the heavy parity gives at most $r-1$ vertices in each. On the other hand, writing $s_A+s_B=2r$, minimum degree gives $|A_{\rm blue}|\ge k-s_A$ and $|B_{\rm blue}|\ge k-s_B$, which is impossible.

By reflection of the two physical index intervals, sending $D$ to $-1-D$, it remains to treat crossing offsets only on the nonnegative side. Fix one such offset $d$. As in Section 2,

$$
a\ge4r+1,\qquad d\le b-1\le m-2r-2.
$$

The blue physical left indices satisfy $i\ge m-d$ and blue right indices satisfy $j<d$. In the heavy block coordinates of Section 1 the blue left residues thus form an ordinary interval $[l,u]\subseteq[0,T-1]$ with $l\ge r+1$, since the first $r+1$ left indices of either parity meet the crossing matching. The additional left endpoint, if present, cannot be blue, by equality in Section 1.

Let $\alpha,\beta\le r$ be the preceding and following gaps of the blue interval. The blue right interval, prior to reduction modulo $T$, is

$$
[L,R]=[l+c+r-\alpha,\ u+c+\beta].
$$

Here $0\le c\le T-2r$, because $p=m-a\le m-4r-1$. In particular $0\le L\le R<2T$. Any element $y$ of this interval with $y<T$ would give a blue physical right index

$$
f+2y\ge e+2l+p+2(r-\alpha)
\ge m-d+p\ge m-2r+1>d,
$$

a contradiction. Thus $L\ge T$. Put $v=L-T,w=R-T$. The red left indices in the block include the ordinary interval $[z,l-\alpha-1]$, where $z=\max(0,u+\beta+1-T)$. This interval is nonempty: $l\ge r+1$, and the cyclic red interval has positive length.

Differences between blue right and these red left indices forbid every compressed offset in

$$
[c+r+1-T,\ w-z].
$$

The upper endpoint is nonnegative if $z=0$, and equals $c-1$ otherwise. The compressed internal offsets are $(d'+e-f)/2$ for physical internal offsets $d'$. All negative physical offsets are internal and compress to integers at least $c-T$ and at most zero. If $c=0$, they are at most $-1$: a negative physical offset could compress to zero only for $e-f=1$ and $d'=-1$, which forces $p\ge1$ and $c\ge1$. It follows that the only possible negative physical offsets compress into $[c-T,c+r-T]$, an interval of $r+1$ integers. This contradicts the required $2r+1$ negative offsets. Reflection covers the remaining one-sign case.

## 4. Palettes without crossing offsets

The two blocks are now the connected components. In each, the compressed palette has extremes $c-T,c+r$ and at least $2r$ offsets of each sign (compression changes the sign of at most one offset). In particular $1\le c$ and $c+r\le T-1$.

If fewer than $k$ holes separate a block, its original minimum degree at least $k$ forces both colours in both parts. Apply Section 1. Of the two cyclic left intervals, at least one does not wrap around zero; call it blue and write it as $[l,u]$. Set $L=l-\alpha$, $U=u+\beta$. The red left residues form the cyclic interval $[U+1,L+T-1]$ and the blue right residues form $[L+c+r,U+c]$, read modulo $T$.

There are three cases. If $U+c<T$, the red left suffix

$$
[U+1,\min(T-1,L+T-1)]
$$

is nonempty. Differences of the blue right interval with this suffix forbid all compressed offsets in $[0,c-1]$: their largest difference is $c-1$ and their smallest is at most zero. Only $r+1$ nonnegative offsets can remain, a contradiction.

If $L+c+r\ge T$, the blue right interval is $[v,w]=[L+c+r-T,U+c-T]$. The red left prefix $[\max(0,U+1-T),L-1]$ is nonempty, since $c+r<T$ and the red interval has positive length. Its differences with the blue right interval forbid all offsets in $[c+r+1-T,0]$: the smallest difference is $c+r+1-T$ and the largest is at least zero (it is $c-1$ if $U+1>T$). Only $r+1$ negative offsets can remain.

In the remaining case $L+c+r<T\le U+c$, the red right interval is $[u+c+r+1-T,l+c-1]$. Its differences with the blue left interval forbid all offsets in $[c+r+1-T,c-1]$. At most the two core intervals, containing $2r+2$ offsets in total, remain, contrary to the original sign counts.

In all cases the separation is impossible. This proves the theorem. The order condition in the definition of $k$-vertex-connectivity follows from minimum degree at least $k$. $\square$

## 5. Finite checks and a limitation at odd periods

The [supplementary verifier](../experiments/P051_even_step_two_check.py) checks exact vertex connectivity for 64 deterministic minimal palettes at orders five, seven, nine and eleven, covering no crossing offsets, crossing offsets of either single sign, and both signs. It also tests the matching property of Section 2. These computations are not premises of the proof.

For odd $m$ the residue multiplier two is invertible, and the cyclic separator description applies directly rather than through parity blocks. The stronger proposed restriction that all compatible offsets outside the paired core must have the same sign is false. For instance, take

$$
m=277,\quad r=17,\quad p=228,\quad
l=8,\quad u=142,\quad \alpha=1,\quad\beta=11.
$$

In the normalized left coordinates let the blue interval be $[l,u]$ and the red interval its complement except for the two gaps of lengths $\alpha,\beta$. Form the exclusive right sumsets as in Section 1, then map the left coordinates by $x\mapsto2x\bmod m$ and the right by $y\mapsto(2y+p)\bmod m$, with both left endpoints red. There are $34$ holes. Within the permissible offset span $[p-m,p+2r]$, the compatible offsets are the paired core together with precisely $-13$ and $261$. The verifier checks this identity by direct integer differences. The resulting set has only $19$ offsets of each sign, so is not a counterexample to P051.

The [odd-period step-two theorem](P051-odd-step-two-certificate.md) resolves the remaining case by an exact arithmetic certificate. Historical priority of the even-period theorem has not been established.

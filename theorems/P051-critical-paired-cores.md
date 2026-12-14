# Critical paired cores and cyclic separator rigidity

Let $H_m(D)$ be the graph in [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md), with at least $k$ negative and $k$ nonnegative offsets and $m\ge Q-k+1$, where $Q=\max D-\min D$. In this note $k=2r+1\ge5$. Put $G=\mathbb Z/m\mathbb Z$ and

$$
P=\{p\in[0,m-1]:p,p-m\in D\}.
$$

Each $p\in P$ supplies every edge of residue difference $p$. The [overlapping Haar-window theorem](P051-overlapping-Haar-windows.md) treats larger paired cores. Here the critical core size is $r+1$.

## Equality in the expansion bound

**Lemma 1.** Suppose $P$ contains $P_0$ of size $r+1$ with

$$
|U+P_0|\ge\min(m,|U|+r)
$$

for every nonempty $U\subseteq G$. If deletion of fewer than $k$ vertices disconnects the graph, the separator has size $2r$. In a binary separation colouring both left endpoints survive and have the same colour. Write $X,Y$ for the red and blue left residue sets, and $s_A,s_B$ for the numbers of deleted vertices in the two parts. Then

$$
X\cap Y=\varnothing,\quad |X|+|Y|=m-s_A,
$$

$$
|X+P_0|=|X|+r,\qquad |Y+P_0|=|Y|+r.
$$

The sumsets cover $G$; their intersection is exactly the deleted right residue set and their respective differences are the two right colour classes. Also $|X|,|Y|\ge r+1$.

**Proof.** The [minimum-degree theorem](P034-sharp-edge-connectivity.md) gives degree at least $k$. Each surviving vertex has a surviving neighbour, so both colours occur in both parts. The sumsets are proper since neither contains a surviving right vertex of the opposite colour. Thus

$$
m+s_B\ge |X+P_0|+|Y+P_0|
\ge |X|+|Y|+2r\ge m-s_A+2r.
$$

The final inequality uses the fact that only the left residue zero occurs twice. Since $s_A+s_B\le2r$, equality holds throughout. Equality at the final step requires both left endpoints to survive with the same colour; hence $X,Y$ are disjoint. Equality at the first step requires every deleted right residue to belong to both sumsets and every surviving right residue to belong to its own sumset. The red right class has size $|X|+r-s_B$. A surviving red left vertex has at least $k-s_B$ surviving red neighbours, giving $|X|\ge k-r=r+1$. The blue case is identical. $\square$

## Prime periods

**Theorem 2.** If $m$ is prime and $P$ contains an $(r+1)$-element set $P_0$ that is not an arithmetic progression in $G$, then $H_m(D)$ is $k$-vertex-connected.

**Proof.** Cauchy–Davenport gives the hypothesis of Lemma 1. In a separation, $|X|,|Y|\ge r+1$ implies $m\ge2r+2$. Primality gives $m\ge2r+3$. At least three right vertices survive, so one right colour class has size at least two. Exchanging colours if necessary,

$$
|X+P_0|=|X|+|P_0|-1\le m-2,
\qquad |X|,|P_0|\ge2.
$$

Vosper's theorem makes $P_0$ an arithmetic progression, a contradiction. The minimum-degree bound ensures the graph order exceeds $k$. $\square$

For example, $D=\{-14,-12,-11,-10,-9,1,6,9,12,13\}$ has $k=5$, critical length $m=23$, and paired set $\{9,12,13\}$, not an arithmetic progression modulo $23$. For each period from $5$ to $23$, there are at most three negative-to-nonnegative pairs with that difference, as direct enumeration shows. Thus the larger paired-core condition does not apply at any such period.

## Arithmetic cores

Suppose $P$ contains $P_0=\{p+jt:0\le j\le r\}$ in $G$, where $t$ is invertible modulo $m$. Primality is not required. Normalize left coordinates by $i\mapsto t^{-1}i$ and right coordinates by $j\mapsto t^{-1}(j-p)$, so that the complete increments of $P_0$ become $[0,r]$.

For a nonempty proper cyclic subset $U$, addition of $[0,r]$ fills $\min(r,g)$ positions in each complementary gap of length $g$. This proves the expansion hypothesis of Lemma 1. If the resulting sumset is proper and the increase is exactly $r$, one gap has length greater than $r$ and there can be no other positive-length gap. Hence $U$ is a cyclic interval.

**Theorem 3.** In the normalized coordinates every separator of size less than $k$ has the following form. The red and blue left residue sets are disjoint cyclic intervals $X,Y$, each of length at least $r+1$. Their intervening gaps have lengths $\alpha,\beta\in[0,r]$, and zero belongs to one of the intervals. The right red and blue sets are

$$
(X+[0,r])\setminus(Y+[0,r]),\qquad
(Y+[0,r])\setminus(X+[0,r]).
$$

Their complement has size $2r-\alpha-\beta$. Conversely, such a pattern is a separation colouring if and only if no edge of the full palette joins opposite colours.

**Proof.** Lemma 1 and the gap argument yield the two left intervals. The expanded union covers $G$, forcing each gap to have length at most $r$. The intersection of the expansions has size $(r-\alpha)+(r-\beta)$. Conversely, the indicated pattern deletes exactly $2r$ vertices, since the duplicated left residue zero survives. Both right colours are nonempty: each expanded interval has size at least $2r+1$ and the intersection has size at most $2r$. Both left colours are nonempty. The absence of an edge joining opposite colours is precisely separation. $\square$

There are at most $m^2(r+1)^2$ candidate patterns, by choosing the end of one interval, the two gap lengths and the length of one interval. This is an exact structural reduction, not a proof that all patterns are impossible.

## Incomplete boundary shifts

For a normalized increment $q\in G$, let $M_q$ consist of the residues $u$ for which no edge of the original graph joins a left vertex of coordinate $u$ to the right vertex of coordinate $u+q$. Both left representatives of zero are considered. Put

$$
T=\{u\in M_{r+1}:u+h\in M_{-1}
\text{ for some }1\le h\le r+1\}.
$$

**Corollary 4.** If every pair of elements of $T$ has cyclic distance at most $r$, then $H_m(D)$ is $k$-vertex-connected.

**Proof.** Under Theorem 3 let $u$ be the end of a coloured left interval, and let the opposite-coloured interval begin at $u+\alpha+1$. The opposite-coloured right interval begins at $u+r+1$, and the first-coloured right interval ends at $u+\alpha$. Edges of increments $r+1$ and $-1$ starting respectively at $u$ and $u+\alpha+1$ would therefore cross the separation. Both must be absent, so $u\in T$. The same holds for the other left interval end $v$. The two directed cyclic distances between $u,v$ are each an interval length plus a gap length, hence at least $r+1$. This contradicts the distance condition. $\square$

**Corollary 5.** Under the original sign and length hypotheses, if

$$
[-m,-m+r]_{\mathbb Z}\cup[0,r+1]_{\mathbb Z}\subseteq D,
$$

then $H_m(D)$ is $k$-vertex-connected.

**Proof.** Use $p=0,t=1$. The positive offset $r+1$ supplies an edge at each left index from zero to $m-r-2$. Consequently $M_{r+1}\subseteq[m-r-1,m-1]_{\mathbb Z}$, whose cyclic diameter is at most $r$. Corollary 4 applies. $\square$

For instance, for any $m>3r$ the minimal palette

$$
D=[-m,-m+r]_{\mathbb Z}\cup[-r,-1]_{\mathbb Z}
\cup[0,2r]_{\mathbb Z}
$$

has critical length $m$, exactly $r+1$ paired residues at that period, and vertex connectivity exactly $k$ by the corollary and the degree of $A_0$.

## Consecutive paired cores at the sharp length

**Theorem 6.** Under the original sign and length hypotheses, suppose that for some $0\le p\le m-r-1$,

$$
[p,p+r]_{\mathbb Z}\cup[p-m,p+r-m]_{\mathbb Z}\subseteq D.
$$

Then $H_m(D)$ is $k$-vertex-connected. There is no primality or additional length hypothesis.

**Proof.** Apply Theorem 3 with $t=1$. In a putative separation, the left endpoints survive with the same colour, which we call red. The blue left vertices form an integer interval $[l,u]\subseteq[1,m-1]$. The red left vertices form the intervals $[0,l-\alpha-1]$ and $[u+\beta+1,m]$, where $0\le\alpha,\beta\le r$ are the adjacent gaps. The blue right interval in the original coordinates is

$$
[l+p+r-\alpha,u+p+\beta]\pmod m.
$$

Put $a=-\min D$ and $b=\max D$, so $a+b\le m+2r$.

If the blue right interval is $[v,w]$ with $v=l+p+r-\alpha$ and $w=u+p+\beta<m$, its differences with the two red left intervals exclude from $D$ every integer in

$$
[v-m,p-1]\cup[p+r+1,w].
$$

Here $v-m<0$ and $p+r<w$. The negative sign count forces $a+v-m\ge k$; the nonnegative sign count forces $b-w\ge r$, because only $r+1$ nonnegative offsets can lie in the middle interval $[p,p+r]$. Thus $a+b\ge m+w-v+3r+1>m+2r$, a contradiction.

If the blue right interval is $[v,w]$ with $v=l+p+r-\alpha-m\ge0$ and $w=u+p+\beta-m$, the corresponding forbidden intervals are

$$
[v-m,p-1-m]\cup[p+r+1-m,w].
$$

Only $r+1$ negative offsets can lie in the middle interval $[p-m,p+r-m]$. The negative and nonnegative sign counts now force $a+v-m\ge r$ and $b-w\ge k$, respectively. This gives the same contradiction.

Otherwise the blue right interval wraps around zero, and the red right vertices form the ordinary integer interval

$$
[u+p+r+1-m,l+p-1].
$$

Its differences with the blue left interval exclude all integers in $[p+r+1-m,p-1]$. These $m-r-1$ integers are contained in the span of $D$, since the paired core contains $p-m$ and $p+r$. Hence

$$
|D|\le (m+2r+1)-(m-r-1)=3r+2<2k,
$$

contradicting the sign counts. All cases are impossible. The minimum-degree theorem gives the required graph order. $\square$

This strengthens Corollary 5: neither a further offset nor any particular location of the consecutive core is required.

## Finite checks

The [verifier](../experiments/P051_critical_core_check.py) tests 120 generated minimal palettes at their critical length, using exact NetworkX vertex-connectivity computations. At each of orders five, seven, nine and eleven it tests 15 prime-period nonprogression cores and 15 instances of Corollary 5. All have connectivity equal to the required order. These computations are not premises of the proofs.

The [progression-pattern checker](../experiments/P051_progression_separator_check.py) uses exact integer bit masks to count compatible offsets for the separator patterns of Theorem 3. For step one, at orders five, seven and nine, it checks 109,569 patterns and 949,010 admissible offset ranges over the specified finite periods. All fail at least one sign-count condition. For step two at odd periods it checks 96,620 patterns, at orders five, seven and nine and periods $4r+1,4r+3,4r+5,4r+7$. None permits both required sign counts. The step-two assertion for unbounded periods is not established by this enumeration.

## Reference and scope

The Cauchy–Davenport and Vosper theorems are classical; see the [formal statements and proofs in the Archive of Formal Proofs](https://isa-afp.org/entries/Cauchy_Davenport_Vosper.html). The present results are sufficient conditions and a separator classification for critical paired cores. Historical priority has not been established. Palettes without such cores, and the unrestricted P051 conjecture, remain open.

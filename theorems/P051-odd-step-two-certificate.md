# Odd periods and paired progressions of step two

Use the notation of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md).

**Theorem (computer-assisted).** Let $k=2r+1\ge5$ and suppose $D$ satisfies the sign-count hypotheses of P051, with $m\ge Q-k+1$, where $Q=\max D-\min D$. If $m$ is odd and

$$
\{p+2j,\ p-m+2j:0\le j\le r\}\subseteq D
$$

for an integer $0\le p\le m-1-2r$, then $H_m(D)$ is $k$-vertex-connected.

No upper bound on $r$ or $m$ is imposed. The proof below reduces the assertion to two finite systems of disjunctive linear inequalities and supplies independently checkable certificates of their infeasibility. The checker uses integer arithmetic and propositional case splitting only; it does not call an SMT solver.

## 1. Necessary conditions for a separator

The paired core has span $m+2r$. The assumed length bound forces

$$
\min D=p-m,\qquad \max D=p+2r.
$$

Write $m=2T+1$. Reflection of both index intervals sends every offset $d$ to $-1-d$ and sends the core origin $p$ to $m-1-2r-p$. Thus it suffices to assume $0\le p\le T-r$. Write $p=2c+e$, with $e\in\{0,1\}$.

Suppose deletion of at most $2r$ vertices disconnects the graph. The [critical paired-core theorem](P051-critical-paired-cores.md), applied with invertible step two, gives exactly $2r$ holes. The two physical left endpoints survive with the same colour, called red. In normalized cyclic coordinates let the blue left interval be $[l,u]$ and the adjacent gaps have lengths $a,b$. Put $n=u-l+1$.

The normalized red and blue sets in the left part, including the extra endpoint represented by $m$, are respectively

$$
[0,l-a-1]\cup[u+b+1,m],\qquad [l,u].
$$

In the right part they are

$$
[u+r+1,m+l-1]\pmod m,\qquad [l+r-a,u+b]\pmod m.
$$

Here and below an integer interval with upper endpoint smaller than its lower endpoint is empty. The normalized coordinates map to the physical left indices by multiplication by two modulo $m$, except that the extra representative $m$ maps to the physical endpoint $m$. The right coordinates map by $y\mapsto 2y+p\bmod m$.

The following inequalities are necessary:

$$
\begin{gathered}
r\ge2,\quad T\ge r,\quad c\ge0,\quad
p\le T-r,\quad p+2r\le m-1,\quad m-p\ge k,\\
0\le a,b\le r,\quad a+1\le l,\quad n\ge r+1,\quad
u+b\le m-1,\\
m-n-a-b\ge r+1,\quad n+a+b\ge k,\quad m-n\ge2r.
\end{gathered}
$$

The first line follows from the core and the negative sign count. The interval structure and the two colour-class size bounds of the critical paired-core theorem give the second line and the first inequality of the third line. There are $a+b$ left holes. By the [minimum-degree theorem](P034-sharp-edge-connectivity.md), a surviving blue right vertex has at least $k-a-b$ blue left neighbours, so $n+a+b\ge k$. A surviving red right vertex has at least $k-a-b$ red left neighbours; there are $m-n-a-b+1$ such vertices. Hence $m-n\ge2r$.

## 2. A weaker counting inequality suffices

An offset is forbidden if it joins any pair of surviving vertices of opposite colours. All offsets of $D$ must be compatible, meaning not forbidden.

Split the two left colour sets by the windows

$$
[0,T],\qquad [T+1,m].
$$

On window $q\in\{0,1\}$ the physical left coordinate is $2x-qm$. Split the right colour sets, represented in $[0,m-1]$, by the three windows

$$
[0,T-c-e],\quad [T+1-c-e,2T-c],\quad
[2T+1-c,m-1].
$$

On window $w\in\{0,1,2\}$ the physical right coordinate is $2y+p-wm$. In particular the red right set before this splitting is represented by

$$
[\max(0,u+r+1-m),l-1]\cup[u+r+1,m-1].
$$

Take any pair of pieces of opposite colours in different parts. Suppose the normalized left piece is $[L_A,R_A]$ in window $q$, and the right piece is $[L_B,R_B]$ in window $w$. If both are nonempty, their physical differences have one parity $\pi=(e+q-w)\bmod2$. Writing the difference as $2z+\pi$, the compressed forbidden interval is

$$
[L_B-R_A+\sigma,\ R_B-L_A+\sigma],
\qquad
\sigma=c+(q-w)T+\left\lfloor\frac{e+q-w}{2}\right\rfloor.
$$

Every integer of this interval is realized by some pair of indices.

For each sign $s\in\{0,1\}$ (negative and nonnegative respectively) and parity $\pi\in\{0,1\}$, let $W_{s,\pi}$ be the largest cardinality of a single such forbidden interval clipped to the admissible span and sign, or zero if all are empty. No union-cardinality computation is necessary. The number of forbidden offsets of that sign and parity is at least $W_{s,\pi}$. The sign counts therefore imply

$$
W_{0,0}+W_{0,1}\le m-p-k,\qquad
W_{1,0}+W_{1,1}\le p,
\qquad W_{s,\pi}\ge0.
$$

Indeed the span contains $m-p$ negative and $p+2r+1$ nonnegative integers.

## 3. Disjunctive linear formulation

The interval endpoints of each piece are maxima and minima of finite lists of affine integer forms. Denote these lists by $\mathcal L_A,\mathcal R_A,\mathcal L_B,\mathcal R_B$.

For a fixed sign and parity, the compressed span has lower and upper bounds

$$
c-T-\left\lfloor\frac{1+\pi-e}{2}\right\rfloor,\qquad
c+r+\left\lfloor\frac{e-\pi}{2}\right\rfloor.
$$

In the negative case append $-1$ to the upper-bound list; in the nonnegative case append $0$ to the lower-bound list. Let $\mathcal L,\mathcal R$ consist respectively of the lower and upper bounds for the clipped difference interval: before clipping they are all forms $L_B-R_A+\sigma$ and $R_B-L_A+\sigma$ obtained from the corresponding endpoint lists.

For each pair of pieces and sign, at least one of the following affine inequalities must hold:

- $H-L+1\le0$, for some $L\in\mathcal L_A$, $H\in\mathcal R_A$ or some $L\in\mathcal L_B$, $H\in\mathcal R_B$;
- $H-L+1-W_{s,\pi}\le0$, for some $L\in\mathcal L$, $H\in\mathcal R$.

The first alternative accounts for an empty integer source or target piece. Otherwise the clipped interval has cardinality $\max(0,\min\mathcal R-\max\mathcal L+1)$, and the second alternative is necessary by the definition of $W_{s,\pi}$.

Together with the inequalities of Sections 1–2 these disjunctions give a finite system in the eleven variables

$$
T,r,l,u,a,b,c,W_{0,0},W_{0,1},W_{1,0},W_{1,1}.
$$

All coefficients are integers for each fixed $e$. Every putative integer separator yields a solution of this system. It suffices to rule out even real solutions of these particular disjunctions.

## 4. Exact certificates

The [checker](../experiments/P051_odd_step_two_certificate.py) constructs the linear system directly from Sections 1–3. The [certificate data](../experiments/P051_odd_step_two_certificate.b64) consist of two compressed JSON arrays, one for each $e$. Each entry specifies a disjunction of affine weak or strict inequalities and positive integer multipliers certifying its validity.

To verify such a disjunction, negate its literals and take the indicated nonnegative linear combination. The checker verifies cancellation of every variable coefficient. The remaining constant must be positive, or zero with at least one strict inequality having positive weight. Either result is a contradiction.

Add these verified disjunctions to the original system. Normalize affine forms by positive integer scaling and identify each literal with the complement of its negation. Treat the resulting pairs of complementary inequalities as Boolean variables, without using any additional arithmetic relations. Unit propagation followed by exhaustive branching on both truth values proves the resulting finite propositional formula unsatisfiable.

The archived data give the following exact results:

| $e$ | Verified arithmetic disjunctions | Boolean atoms | Clauses | Search nodes | Result |
|---:|---:|---:|---:|---:|---|
| 0 | 344 | 643 | 413 | 393 | UNSAT |
| 1 | 378 | 610 | 447 | 391 | UNSAT |

Reproduction (Python 3.10 or later, standard library only):

~~~sh
python experiments/P051_odd_step_two_certificate.py
~~~

The certificates were extracted from linear-real-arithmetic proof traces generated with Z3 4.13.3; integer multipliers were recovered by numerical linear programming and checked exactly. Neither proof-generation program is part of the trusted checker. All certificate identities and both propositional contradictions were independently checked using the archived data and standard-library Python code. No bound on the original graph parameters occurs in this verification.

For comparison, the [separate SMT formulation](../experiments/P051_odd_step_two_smt.py) counts the full forbidden union using either of two interval identities. It is not needed for the certified contradiction.

Both disjunctive systems are infeasible, excluding the separator. The minimum-degree bound ensures the requisite component size. The paired core is connected since its residue differences generate the cyclic group at odd $m$. This proves the theorem. $\square$

## 5. Consequence and scope

Put $P=\{p\in[0,m-1]:p,p-m\in D\}$. Combining the [composite-period rigidity theorem](P051-composite-period-rigidity.md), the [consecutive-core theorem](P051-critical-paired-cores.md), the [even-period step-two theorem](P051-even-step-two-cores.md) and the theorem above gives the following computer-assisted sufficient condition for every $k\ge4$:

$$
m>2(k-1),\qquad
|P|\ge\left\lfloor\frac{k}{2}\right\rfloor+1.
$$

Under the original P051 hypotheses, each connected component is then $k$-vertex-connected. The odd-period argument itself does not require the additional inequality $m>2(k-1)$.

The unrestricted conjecture remains open. The certificates verify the stated arithmetic reduction; they are not a formal Lean proof of the graph-theoretic argument. Historical priority has not been established.

# The isolated-point window for random Freiman homomorphisms

[Problem dossier P054](../problems/probability/P054-random-freiman-rigidity.md)

**Status:** internal analytical calculation; independent verification and historical priority remain unverified. The global rigidity transition is not resolved.

For an odd prime $q$, let $A\subseteq\mathbb F_q$ be a Bernoulli random set with retention probability $p$. A relation $a+b=c+d$ is nontrivial if the two unordered pairs, counted with multiplicity, differ. A point $x\in A$ is isolated if it participates in no nontrivial relation in $A$. Let $I(A)$ count these points.

**Proposition.** Suppose $t\in\mathbb R$ is fixed and

$$
\lambda=\frac{q^2p^3}{2}
=\frac{\log q+\log\log q+\log(2/3)}{3}+t.
$$

Then

$$
I(A)\ \xrightarrow{\ d\ }\ \operatorname{Poisson}(e^{-t}).
$$

In particular the probability of rigidity has upper limit at most $\exp(-e^{-t})$ at this density.

**Proof.** Fix a positive integer $k$ and condition on the retention of a set $T$ of $k$ distinct points. If $T$ contains a nontrivial relation, its points cannot all be isolated. There are $O_k(q^{k-1})$ ordered distinct $k$-tuples of this kind: each such tuple satisfies one of finitely many nonzero linear equations over $\mathbb F_q$ with coefficients in $\{-2,-1,0,1,2\}$.

Otherwise, all points of $T$ are isolated precisely when the retained subset of $\mathbb F_q\setminus T$ contains no set in the following hypergraph $\mathcal E_T$. For every nontrivial additive relation involving a point of $T$, take its support (the distinct elements of the relation), delete its points in $T$, and include the resulting nonempty set as a hyperedge. Remove duplicate edges. In characteristic greater than two, a nontrivial relation has at least three distinct elements and no element cancels across its two sides. Thus these are exactly the forbidden configurations.

For a fixed $x\in T$, the number of triples of distinct elements different from $x$ completing a four-distinct-point relation with $x$ is $(q-1)(q-3)/2$. Indeed, choose an ordered pair $b,c$ of distinct points other than $x$ on one side, and put $a=b+c-x$ on the other side with $x$. Exclude $b+c=2x$. Interchanging $b,c$ is the only duplication, since a fixed set of four distinct elements in odd characteristic supports at most one equal-sum pairing. Excluding the other $k-1$ points of $T$ removes $O_k(q)$ triples.

A triple completing relations with two different specified points of $T$ satisfies two independent linear constraints: the possible completing points have the forms $b+c-a$, $a+c-b$, $a+b-c$. Distinct prescribed completing points therefore give $O_k(q)$ triples. It follows that the number of size-three hyperedges is $kq^2/2+O_k(q)$. Their maximum vertex degree is $O_k(q)$ and maximum pair codegree is $O_k(1)$, by solving a single relation after fixing the indicated entries.

Relations involving a repeated element or at least two specified points of $T$ give $O_k(q)$ size-two hyperedges with maximum degree $O_k(1)$, and $O_k(1)$ singleton hyperedges. These bounds follow because each such relation is a nonzero linear equation in at most two remaining distinct variables, each with a nonzero coefficient modulo $q$.

Let $\mu=\sum_{E\in\mathcal E_T}p^{|E|}$. Uniformly over the admissible $T$,

$$
\mu=kq^2p^3/2+O_k(qp^3+qp^2+p)=k\lambda+o(1).
$$

For Janson's inequality, sum $p^{|E\cup E'|}$ over distinct intersecting hyperedges. The size-three pairs meeting in one or two vertices contribute at most $O_k(q^3p^5+q^2p^4)$, respectively. The mixed size-three and size-two pairs contribute at most $O_k(q^2p^4+qp^3)$. Size-two pairs and pairs involving singletons contribute at most $O_k(qp^3+p^2)$. All these bounds tend to zero, since $p=O(q^{-2/3}(\log q)^{1/3})$. Therefore Janson's upper bound for avoidance is $\exp(-\mu+o(1))$. The lower bound follows from positive association of the decreasing avoidance events:

$$
\Pr(\text{no hyperedge retained})\ge
\prod_{E\in\mathcal E_T}(1-p^{|E|})
=\exp(-\mu+o(1)),
$$

since $\sum_E p^{2|E|}=O_k(q^2p^6+qp^4+p^2)=o(1)$.

Consequently the probability that all points of an admissible $T$ are isolated, conditional on their retention, is $\exp(-k\lambda+o(1))$, uniformly. The falling factorial moment of $I=I(A)$ is therefore

$$
\mathbb E[(I)_k]
=(q^k+O_k(q^{k-1}))p^k\exp(-k\lambda+o(1))
=(qp e^{-\lambda})^k(1+o(1)).
$$

Since $qp=(2q\lambda)^{1/3}$, the chosen centering gives $qp e^{-\lambda}\to e^{-t}$. The factorial-moment criterion yields the Poisson limit.

If at least two non-isolated points are present, their values determine any affine function uniquely. The indicators of the isolated points are Freiman homomorphisms and their span intersects the affine subspace trivially. Hence $\dim H(A)\ge2+I(A)$. The size of $A$ tends to infinity in probability whereas $I(A)$ is tight, so this condition holds with probability tending to one. In particular rigidity requires $I(A)=0$ up to an event of vanishing probability. This proves the upper bound. $\square$

**Remark.** The same one-point avoidance estimate shows that if $p=(c\log q/q^2)^{1/3}$ for fixed $c>2/3$, then $\mathbb E I(A)=q^{1/3-c/2+o(1)}\to0$. Thus isolated points disappear with high probability in that range. Neither this calculation nor the Poisson law excludes further dependencies in the relation matrix.

The existing threshold-scale theorem is D. Conlon and W. T. Gowers, [Freiman homomorphisms on sparse random sets](https://doi.org/10.1093/qmath/haw058), Q. J. Math. 68 (2017), 275–300. The [published abstract of Fiz Pontiveros](https://doi.org/10.1017/S096354831300014X) reports a non-rigidity range extending beyond the isolated-point scale if interpreted literally. No claim that the local and global thresholds coincide is made.

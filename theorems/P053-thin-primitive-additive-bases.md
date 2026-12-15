# P053 — Thin primitive additive bases

[Problem dossier](../problems/number-theory/P053-thin-primitive-additive-bases.md)

**Status:** proved internally by a deductive argument. Historical priority and independent verification remain open.

A subset of the positive integers is primitive if no two distinct members are comparable under divisibility. For such a set $A$, write $A(x)=|A\cap[1,x]|$.

**Theorem.** For a finite primitive set $F$, the following conditions are equivalent:

1. $F$ is contained in a primitive asymptotic additive basis of order two.
2. $F$ contains neither 1 nor 2.
3. For every $\varepsilon>0$ there exists a primitive asymptotic additive basis $A\supseteq F$ of order two with

$$
A(x)=O(\sqrt{x}),\qquad
\sum_{a\in A\setminus F}\frac1a<\varepsilon.
$$

In (3), $A$ can be chosen so that removing any finite subset leaves an asymptotic basis of order two.

If $1\in A$, primitivity gives $A=\{1\}$. If $2\in A$, every other member is odd, so each sufficiently large odd $n$ must be represented as $2+(n-2)$. This forces every sufficiently large odd integer into $A$, contradicting primitivity (take an odd integer and its triple). Thus (1) implies (2). The implication (3) to (1) is immediate. The construction below proves (2) to (3).

## 1. Modular covering sets

For each prime $p\ge7$, there are nonzero residue sets $U_p,V_p$ modulo $p$ such that

$$
U_p+V_p=\mathbb Z/p\mathbb Z,\qquad
|U_p||V_p|\le p(1+p^{-1/2})^2.
$$

Indeed, for $k=\lceil\sqrt p\rceil$, the sets of residues of $0,\ldots,k-1$ and $0,k,\ldots,(\lceil p/k\rceil-1)k$ have sums covering $0,\ldots,p-1$. Each has size at most $k$, and their sizes sum to at most $2k<p$. Translating the first by $s$ and the second by $-s$ preserves the sumset. At most $2k$ choices of $s$ introduce zero in either set, so some choice avoids zero in both. The product bound follows from $k\le\sqrt p+1$.

## 2. Prime markers

Assume (2). Let $L$ be four times the product of the distinct odd primes dividing members of $F$, with the empty product equal to one. Let $W$ be the set of residues modulo $L$ that are nonzero modulo each odd prime factor of $L$ and nonzero modulo 4. Any positive integer with residue in $W$ is not divisible by a member of $F$: each member either has an odd prime factor or is a power of two at least four.

The Chinese remainder theorem gives $W+W=\mathbb Z/L\mathbb Z$. In fact, for each modulus $m=4$ or odd prime $m\ge3$, every target residue $n$ is the sum of two nonzero residues, by choosing the first outside the at most two forbidden residues $0,n$.

Choose increasing primes $p_j\ge7$ not dividing $L$ with

$$
\sum_{j\ge1}p_j^{-1/2}<\infty,\qquad
\log p_j=O(\log(j+1)).
$$

For example, the primes with indices $(j+c)^3$ in the full prime sequence satisfy both properties for sufficiently large fixed $c$, since the prime of index $m$ is at least $m+1$ and is asymptotic to $m\log m$.

For positive integers $i$ put $t_i=\lceil20\sqrt i\rceil$ and $\mathcal P_i=\{p_1,\ldots,p_{t_i}\}$. There exist five-element sets $S_i\subseteq\mathcal P_i$ with $|S_i\cap S_j|\le1$ for distinct $i,j$. To construct them greedily, at stage $i$ the preceding sets forbid at most $10(i-1)$ pairs. The proportion of five-element subsets containing at least one forbidden pair is at most

$$
10(i-1)\frac{\binom{t_i-2}{3}}{\binom{t_i}{5}}
=\frac{100(i-1)}{\binom{t_i}{2}}<1.
$$

Thus a permissible choice always exists.

Set

$$
P_i=L\prod_{p\in\mathcal P_i}p.
$$

For a two-element subset $T$ of $S_i$, impose the residue condition $p\mid a$ if and only if $p\in T$, for every $p\in\mathcal P_i$. The two primes of $T$ are called the markers of $a$ at scale $i$.

## 3. Covering all residues with bounded product of sizes

Fix $i$. For each ordered pair $T,T'$ of two-element subsets of $S_i$ that are equal or disjoint, construct sets $U,V$ modulo $P_i$ by the Chinese remainder theorem. At the $L$ coordinate use $W$ in both. At prime coordinates use the following sets:

| Coordinate | First summand | Second summand |
|---|---|---|
| Common marker | Zero | Zero |
| Marker of the first only | Zero | All nonzero residues |
| Marker of the second only | All nonzero residues | Zero |
| Neither marker | $U_p$ | $V_p$ |

Every residue of $U$ has marker pair $T$, and every residue of $V$ has marker pair $T'$. Each also has residue in $W$ modulo $L$. At a marker coordinate the product of the sizes is either $1$ or $p-1$, hence at most $p$. At an unmarked coordinate the bound of Section 1 applies. Consequently

$$
|U||V|\le C_F P_i,\qquad
C_F=\frac{|W|^2}{L}\prod_{j\ge1}(1+p_j^{-1/2})^2<\infty.
$$

The convergence follows from the summability in Section 2. The bound is uniform over $i,T,T'$.

Every residue $n$ modulo $P_i$ belongs to $U+V$ for at least one of these pairs. If at least two primes of $S_i$ divide $n$, choose them as the common marker pair. Otherwise at least four primes of $S_i$ do not divide $n$; choose two disjoint pairs from these four primes. In the first case the common coordinates realize zero, and in the second the marked coordinates realize the nonzero residues of $n$. The remaining coordinates realize arbitrary residues by Section 1 and the property of $W$. The number of ordered choices is at most $100$.

## 4. Lifting to an integer interval

Put $X_i=(4/3)^i$. The growth of the prime pool gives

$$
\log P_i=O(\sqrt i\log(i+1))=o(i),
\qquad P_i=o(\sqrt{X_i}).
$$

Fix a pair from Section 3 and abbreviate $X=X_i$, $P=P_i$, $u=|U|$, $v=|V|$. Use representatives of $U,V$ in $[0,P-1]$. Let

$$
K=\left\lceil\sqrt{\frac{Xv}{Pu}}\right\rceil,\qquad
k_0=\left\lfloor\frac{7X}{5P}\right\rfloor.
$$

Define

$$
B=\{P(k_0+t)+a:0\le t<K,\ t\in\mathbb Z,\ a\in U\},
$$

$$
C=\{PKj+b:j\in\mathbb Z,\ b\in V\}\cap[X,2X).
$$

Since $1\le u,v\le P$ and $uv\le C_F P$, counting gives

$$
|B|\le\sqrt{Xuv/P}+u,\qquad
|C|\le\sqrt{Xuv/P}+2v.
$$

For the latter bound, each residue representative $b$ gives at most $X/(PK)+2$ integers, and $K\ge\sqrt{Xv/(Pu)}$. Thus $|B|+|C|=O_F(\sqrt X)$ uniformly. Also $K\le\sqrt X+1$, so $PK=o(X)$. Every element of $B$ is $7X/5+o(X)$, with the error uniform over pairs, and therefore belongs to $[X,2X)$ for all sufficiently large $i$.

Let $n$ be an integer in $[5X/2,10X/3]$ with residue in $U+V$. Choose $a\in U$, $b\in V$ with $a+b\equiv n\pmod P$, and divide the integer $(n-a-b)/P-k_0$ by $K$ with remainder $t$ in $[0,K-1]$ and quotient $j$. Then

$$
n=(P(k_0+t)+a)+(PKj+b).
$$

The first summand is in $B$. The second lies between $11X/10-o(X)$ and $29X/15+o(X)$, hence is in $[X,2X)$ for all sufficiently large $i$, and belongs to $C$.

Let $A_i$ be the union of $B\cup C$ over all the pairs in Section 3. For sufficiently large $i$,

$$
A_i\subseteq[X_i,2X_i),\qquad
|A_i|=O_F(\sqrt{X_i}),\qquad
[5X_i/2,10X_i/3]\cap\mathbb Z\subseteq A_i+A_i.
$$

Every element has residue in $W$ modulo $L$ and is divisible by exactly two primes of the pool $\mathcal P_i$, forming a subset of $S_i$.

## 5. Assembly

For sufficiently large $i_0$ define

$$
A=F\cup\bigcup_{i\ge i_0}A_i.
$$

The sum intervals of consecutive scales meet because $5X_{i+1}/2=10X_i/3$. Their union contains every sufficiently large integer. The same is true after discarding any finite initial collection of scales. Since both summands are at least $X_i$, any finite deletion from $A$ also preserves eventual coverage.

Within a scale no two distinct elements divide one another, because the containing interval is $[X_i,2X_i)$. If $i<j$, $a\in A_i$ and $b\in A_j$, then $a\mid b$ would imply that both marker primes of $a$ divide $b$. Since $\mathcal P_i\subseteq\mathcal P_j$, these must coincide with the marker pair of $b$, contradicting $|S_i\cap S_j|\le1$. This also excludes equality between elements of different scales. In the reverse direction, $a<2X_i<2X_j\le2b$ prevents $a$ from being a distinct positive multiple of $b$.

Choose $X_{i_0}>\max(F\cup\{1\})$. No new element divides a member of $F$, and the residue condition modulo $L$ prevents divisibility in the other direction. Thus $A$ is primitive.

Geometric summation gives

$$
A(x)\le |F|+\sum_{X_i\le x}|A_i|=O_F(\sqrt x).
$$

Also

$$
\sum_{a\in A\setminus F}\frac1a
\le\sum_{i\ge i_0}\frac{|A_i|}{X_i}
\ll_F\sum_{i\ge i_0}X_i^{-1/2}.
$$

Increasing $i_0$ makes this smaller than any prescribed $\varepsilon>0$. This proves the theorem.

## 6. Optimal order and scope

For every asymptotic basis of order two, counting unordered pairs (including repeated summands) of elements at most $n$ gives

$$
n-O(1)\le A(n)(A(n)+1)/2.
$$

Consequently $A(n)\ge(\sqrt2-o(1))\sqrt n$. The construction attains the optimal exponent, not a claimed optimal leading constant. It does not require probabilistic choices or finite computational certificates. The prime number theorem is used only to supply a sparse pool with polynomial growth.

Classical thin additive bases without primitivity are treated in Nathanson (2012). His earlier paper on divisibility properties of additive bases concerns related multiplicative restrictions. Neither is asserted to establish the particular primitive extension theorem above. Historical priority remains unverified.

## References

- M. B. Nathanson, [Thin bases in additive number theory](https://doi.org/10.1016/j.disc.2012.03.026), 2012.
- M. B. Nathanson, [Divisibility properties of additive bases](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1986-52.pdf), 1986.
- NIST Digital Library of Mathematical Functions, [Section 27.2](https://dlmf.nist.gov/27.2), prime number theorem.

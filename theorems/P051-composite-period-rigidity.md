# Composite-period rigidity for short paired cores

Use the notation of [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). Suppose \(D\) contains at least \(k\) negative and \(k\) nonnegative offsets, \(Q=\max D-\min D\), and \(m\ge Q-k+1\). Put
\[
P=\{p\in[0,m-1]:p,p-m\in D\},\qquad G=\mathbb Z/m\mathbb Z.
\]
Every residue in \(P\) gives a complete cyclic shift. In particular,
\[
\operatorname{span}(P)\le Q-m\le k-1.
\]

**Theorem.** Let \(k=2r+1\ge5\) and \(m>4r\). If \(|P|\ge r+1\), then \(H_m(D)\) is \(k\)-vertex-connected unless \(P\) is an ordinary integer arithmetic progression of exactly \(r+1\) elements and common difference \(1\) or \(2\).

In particular, \(|P|\ge r+2\) suffices, without a primality assumption on \(m\).

## 1. A short-arc expansion estimate

Let \(S\subseteq G\) be represented by \(r+1\) integers in an interval of length \(2r<m/2\), not forming an ordinary arithmetic progression. Then \(S-S\) generates \(G\): otherwise its elements would all be congruent modulo some divisor \(g\ge2\) of \(m\), and its span would force \(g=2\) and all successive gaps equal to \(2\).

For a nontrivial proper subgroup \(H\) of order \(h\), let \(t=|S+H|/h\). Then \(t\ge2\). A coset of \(H\) meets the given interval in at most \(\lceil h/2\rceil\) points, since its successive representatives have spacing \(m/h\).

If \(h\) is even, or if \(h\) is odd and \(t\ge3\), then
\[
r+1=|S|\le t\lceil h/2\rceil\le (t-1)h=|S+H|-|H|.
\]
In the remaining case \(h\) is odd and \(t=2\). If \((t-1)h\le r\), then \(r+1\le h+1\le r+1\). Thus \(h=r\) is odd, each of the two cosets contains \((r+1)/2\) elements of \(S\), and \(g=m/r\ge5\). The integer span of \(S\) is at least \((r-1)g/2+1\). Comparison with \(2r\) forces \(r=3\), \(g=5\), and
\[
m=15,\qquad S=p+\{0,1,5,6\}.
\]
Consequently \(|S+H|-|H|\ge r+1\) for all nontrivial proper \(H\), except possibly in this configuration; even there the bound is at least \(r\).

By Kneser's theorem, for every nonempty \(U\subseteq G\),
\[
|U+S|\ge\min(m,|U|+r).
\]
If \(U+S\ne G\), equality \(|U+S|=|U|+r\) with nontrivial stabilizer is possible only in the exceptional configuration, with stabilizer of order \(3\). In that case Kneser's inequality also forces \(U=U+H\).

## 2. Exclusion of aperiodic critical pairs

Suppose \(|U|\ge2\), \(|U+S|\le m-2\), and \(|U+S|=|U|+r\), with \(U+S\) aperiodic.

Apply Kemperman's structure theorem (Theorem C in Lev's exposition). The pair admits an elementary residual pair inside cosets of a nonzero subgroup \(F\), with the remaining elements of each set a union of full \(F\)-cosets. No nontrivial subgroup coset is contained in \(S\): its integer span in \([0,m-1]\) is at least \(m/2\). Thus \(S\) is contained in one \(F\)-coset. Since \(S-S\) generates \(G\), \(F=G\), so the pair \((U,S)\) is elementary.

The singleton type is excluded by cardinality. The types consisting of a subgroup coset or a coset with one point removed would have subgroup \(G\), since \(S-S\) generates \(G\); they contradict \(|U+S|\le m-2\). The remaining type makes \(S\) a cyclic arithmetic progression with invertible common difference. Such a progression contained in an integer interval of length less than \(m/2\) is an ordinary integer arithmetic progression, up to reversal: consecutive differences between its representatives are congruent modulo \(m\), and at most one representative of that difference can lie in the interval \([-2r,2r]\), since \(4r<m\). This contradicts the choice of \(S\).

Hence an aperiodic critical pair of the specified size is impossible.

## 3. Separating colourings

Suppose \(S\subseteq P\) has \(r+1\) elements and is not an ordinary integer arithmetic progression. If a set of at most \(2r\) vertices disconnects \(H_m(D)\), colour the surviving vertices with two colours, both present, with no bichromatic surviving edge. The [minimum-degree theorem](P034-sharp-edge-connectivity.md) implies both colours occur in both parts.

Let \(X,Y\) be the two left residue sets, and \(s_A,s_B\) the numbers of deleted vertices in each part. Applying the preceding expansion estimate to the two proper sumsets gives
\[
m+s_B\ge |X+S|+|Y+S|
\ge |X|+|Y|+2r\ge m-s_A+2r.
\]
Thus equality holds throughout. As in the [critical paired-core theorem](P051-critical-paired-cores.md), the left endpoints survive with the same colour, \(X,Y\) are disjoint, each has at least \(r+1\) elements, and the two right colour classes are the exclusive parts of \(X+S\) and \(Y+S\). At least one of these sumsets has complement of size at least two, since \(m>4r\) and at most \(2r\) right vertices are deleted. Both satisfy the critical equality.

Sections 1–2 imply that the sumset with complement of size at least two is periodic, and that necessarily \(r=3\), \(m=15\), \(S=p+\{0,1,5,6\}\). It remains to exclude this case.

Its stabilizer \(H\) has order three, and the corresponding left colour set, say \(X\), is a union of \(H\)-cosets. In particular \(|X|\ge6\). Disjointness gives \(|Y|\le9\), so \(|Y+S|=|Y|+3\le12\). Section 2 therefore applies to \(Y\) also, and both colour sets are unions of \(H\)-cosets.

Pass to the quotient of order five and subtract \(p\) from the right coordinates. The core shifts are now \(\{0,1\}\), and the two disjoint left colour sets \(\bar X,\bar Y\) have at least two elements each. Each grows by exactly one under addition of \(\{0,1\}\), so each is a cyclic interval. The right colour sets are the exclusive parts of their expanded intervals. The difference set of either left interval and the opposite right interval, in the direction right minus left, consists of all three residues outside \(\{0,1\}\): these intervals have lengths summing to four, and their difference interval avoids the two complete shifts. Consequently any shift other than the two core residues encounters a bichromatic edge if its available left indices contain five consecutive integers.

Write \(a=-\min D\), \(b=\max D\). Here \(a+b=21\), since the paired core spans six and \(Q\le m+6=21\). If \(b\ge10\), then \(a\le11\), and every negative offset is available at at least \(16-a\ge5\) consecutive left indices. All seven negative offsets required by hypothesis would then belong to two residue classes modulo five among the integers \([-a,-1]\), an interval of at most eleven integers. At most six integers can do so. If \(b\le9\), every nonnegative offset is available at at least \(15-b\ge6\) consecutive indices, and at most four integers in \([0,b]\) can belong to two classes modulo five. Again the required seven offsets are impossible.

This excludes the exceptional case and proves \(k\)-vertex-connectivity whenever \(P\) contains a nonprogression of \(r+1\) elements. If \(|P|\ge r+2\), two different choices of the last element after fixing the first \(r\) ordered elements cannot both give arithmetic progressions, since \(r\ge2\). Finally an arithmetic progression of \(r+1\) elements with span at most \(2r\) has step \(1\) or \(2\). This proves the theorem. \(\square\)

## 4. Even orders

The short-arc estimate also gives a sufficient condition for even orders. Let \(k=2r\ge4\), \(m>2(k-1)\), and \(|P|\ge r+1\). Choose \(S\subseteq P\) of size \(r+1\). Its span is at most \(2r-1\), so \(S-S\) generates \(G\). For every proper nontrivial subgroup \(H\), the same coset count as in Section 1 yields \(|S+H|-|H|\ge r\), including the case of two cosets of odd order (then \(|S|\le h+1\)). Kneser's theorem gives expansion by at least \(r\) for proper sumsets. A separating colouring would require \(s_A+s_B\ge 2r=k\), a contradiction.

## 5. Finite checks and scope

The [verifier](../experiments/P051_composite_period_check.py) checks 96 generated minimal palettes at composite critical periods, at orders five, seven, nine and eleven. It also checks all 20 quotient colour patterns used in Section 3. These computations are supplementary; the theorem does not depend on them.

The odd-order theorem leaves the two progression types, smaller paired cores and shorter periods untreated in general. No claim is made that these configurations are counterexamples.

## References

- M. Kneser, addition theorem for finite subsets of abelian groups.
- J. H. B. Kemperman, On small sumsets in an abelian group, *Acta Math.* **103** (1960), 63–88.
- V. F. Lev, Critical pairs in abelian groups and Kemperman's structure theorem, *Int. J. Number Theory* **2** (2006), 379–396; [arXiv:math/0508179](https://arxiv.org/abs/math/0508179), Theorem C.

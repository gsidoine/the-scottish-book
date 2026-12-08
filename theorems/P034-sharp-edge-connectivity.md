# Sharp edge connectivity of finite bipartite offset graphs

For finite $D\subset\mathbb Z$, let $H_m(D)$ have vertices $A_0,\ldots,A_m$ and $B_0,\ldots,B_{m-1}$, with edges $A_iB_j$ if $j-i\in D$. Let $k\ge2$ and suppose $D$ contains at least $k$ negative and $k$ nonnegative integers. Put $d=\min D$, $Q=\max D-d$ and $h=\gcd\{t-d:t\in D\}$.

**Theorem.** If $m\ge Q-k+1$, the components of $H_m(D)$ are precisely the sets

$$
C_r=\{A_i:i\equiv r\pmod h\}\cup\{B_j:j-d\equiv r\pmod h\},
\qquad r\in\mathbb Z/h\mathbb Z.
$$

Every component is $k$-edge-connected and $2$-vertex-connected. For each $Q\ge2k-1$ the bound is uniformly sharp for edge connectivity of order $k$. If $h=1$ and there are exactly $k$ offsets of each sign, then $\lambda(H_m(D))=\delta(H_m(D))=k$.

## Component classification at shorter lengths

Write the negative offsets as $-a_i$ and the nonnegative offsets as $b_j$, where $0<a_1<\cdots<a_r$ and $0\le b_1<\cdots<b_s$. Put

$$
T=\max(a_r+b_2,a_2+b_s)-1.
$$

**Lemma.** If $m\ge T$, the components are the stated residue classes, each 2-vertex-connected.

**Proof.** Use the [four-offset theorem](P034-finite-offset-biconnectivity.md), including its elementary parity proof. Any pair of incident edges extends to a four-offset subpalette of span at most $m+1$: for two offsets of the same sign use the two nearest-to-zero offsets of the opposite sign; for opposite signs add the closest unused offset of each sign. In the latter case the resulting span is at most $\max(T+1,|e-f|)$ for the given offsets $e,f$, and $|e-f|\le m$ since their edges share a vertex. Thus the other endpoints remain joined after deletion of the common vertex. Every component has minimum degree at least two by the four-offset subgraph with offsets $-a_2,-a_1,b_1,b_2$. This proves biconnectivity.

For the count put $L=a_1+b_1$. Use the subpalettes $\{-a_i,-a_1,b_1,b_2\}$ for $2\le i\le r$ and $\{-a_2,-a_1,b_1,b_j\}$ for $2\le j\le s$. Each has span at most $T+1$. Their component moduli $h_F$ divide $L$ and have gcd $h$, since they share the central pair and cover $D$. On the first $L$ left vertices, regarded as $\mathbb Z/L\mathbb Z$, every component indicator is invariant under addition of each $h_F$, hence of $h$. Every remaining vertex is joined in one of these subgraphs to a left vertex among the first $L$ in the same residue class modulo $h_F$, hence modulo $h$. All offsets are congruent to $-a_1$ and to $d$ modulo $h$, so distinct prescribed classes cannot merge. This proves the lemma. $\square$

Since $a_r-a_2,b_s-b_2\ge k-2$, we have $T\le Q-k+1$.

## Edge connectivity

**Proof of the theorem.** Write $\min D=-a$, $\max D=b$. The hypotheses imply $m\ge a$ and $m\ge b+1$. At $A_i$ either all offsets of one sign are available, or at most $Q-m+1\le k$ integers of $[-a,b]$ are excluded from the interval $[-i,m-1-i]$. At $B_j$ the corresponding bound is $Q-m\le k-1$ for $[j-m,j]$. Thus $\delta\ge k$.

We exclude binary colourings with between one and $k-1$ bichromatic edges, by induction on $k$. Such colourings are equivalent to nonempty edge cuts of size less than $k$ in some component. For $k=2$ use the preceding lemma. It suffices to treat exactly $k$ offsets of each sign, since any bichromatic edge belongs to a subpalette with these counts and no greater span.

An offset is active if some edge of its matching is bichromatic. There are at most $k-1$ active offsets. If at least two are active, remove one active offset and an offset of the opposite sign so that an extreme is removed and an active offset remains. If an extreme is active, remove it and an inactive opposite-sign offset; otherwise remove an active offset and the inactive opposite extreme. The remaining palette $F$ has $k-1$ offsets of each sign and span at most $Q-1$, and the colouring has between one and $k-2$ bichromatic edges. Since $m\ge\operatorname{span}(F)-(k-1)+1$, this contradicts induction.

If exactly one offset $e$ is active, reflection $D\mapsto-1-D$ permits $e<0$. Remove $e,b$ to obtain $F$. Write $d_F=\min F$, $g=\gcd\{f-d_F:f\in F\}$. Its component classification applies because its span is at most $Q-1$ and it has $k-1$ offsets of each sign. All its edges are monochromatic; write the colours as $f_0(i)$ on $A_i$ and $f_0(j-d_F)$ on $B_j$, with $f_0$ defined modulo $g$.

The inactive offset $b$ has $m-b$ consecutive left indices. Since the $k-1$ negative offsets of $F$ are congruent modulo $g$,

$$
m-b\ge a-k+1\ge(k-2)(g-1)\ge g-1.
$$

Hence $f_0(t)=f_0(t+b-d_F)$ except possibly at one residue. The number of changes of a binary function under a permutation is even, so this equality holds everywhere. The function factors modulo $g'=\gcd(g,b-d_F)$, and all offsets other than $e$ are congruent modulo $g'$. The $k$ nonnegative offsets give $b\ge(k-1)g'$.

The active offset $e$ has $m+1-|e|$ consecutive left indices, at least

$$
b-k+2\ge(k-1)g'-(k-2).
$$

The translation by $e-d_F$ changes the binary function at at least two residues modulo $g'$, by the same parity observation. In a block of $(k-1)g'$ indices each such residue occurs $k-1$ times. A consecutive subblock shorter by $k-2$ still has at least $2(k-1)-(k-2)=k$ such indices. Thus $e$ has at least $k$ bichromatic edges, again a contradiction. This completes induction.

For sharpness, for $Q\ge2k-1$ put $b=Q-k$ and take $D=\{-k,\ldots,-1\}\cup\{0,\ldots,k-2,b\}$ at $m=b$. Here $h=1$ and $A_0$ has degree $k-1$. At $m\ge Q-k+1$, for a primitive palette with exactly $k$ offsets of each sign, $A_0$ has degree $k$, giving equality $\lambda=\delta=k$. $\square$

## Rectangular graphs

For $D=\{d_1<\cdots<d_\ell\}$ as above let $H_{p,q}(D)$ have $p$ left and $q$ right vertices, indexed from zero. If $p\ge Q-k+2$ and $q\ge Q-k+1$, the components are the prescribed residue classes and all are $k$-edge-connected if and only if

$$
d_k\le q-p\le d_{\ell-k+1}.
$$

In that case they are also 2-vertex-connected. Necessity follows from the degrees of the two terminal vertices. For sufficiency start with $H_m(D)$ for $m=\min(p-1,q)$. Append the remaining right vertices using the $k$ largest offsets, or the remaining left vertices using the $k$ smallest offsets, as appropriate. The stated inequality ensures that these neighbours exist in the old opposite part. Each new vertex attaches to at least $k$ distinct vertices of its prescribed component. All edges respect the residue partition.

## Prime-sum application

For each fixed $k\ge2$, exactly $2k$ prime sums are necessary and sufficient for a $k$-edge-connected graph on every sufficiently large odd initial interval $[n]$.

**Proof.** Write $n=2m+1$, label $A_i=n-2i$ and $B_j=2j+2$, and use offsets $(s-n-2)/2$ for odd sums $s$. The prime number theorem supplies two primes $p<q$ in $(3n/4,n)$ with $q-p=O(\log n)$. Put $g=(q-p)/2$. For large $n$, $\gcd(p,2g)=1$, and Siegel–Walfisz supplies a prime $r\in(n,5n/4)$ with $r\equiv-p\pmod{2g}$. Hence $\gcd(g,(r-p)/2)=1$. Complete these to $k$ primes in each interval by the prime number theorem. The offset differences have gcd one and span less than $n/4$, satisfying the theorem for sufficiently large $n$. At least $2k$ labels are necessary because the admissible prime sums incident with $1$ and $n$ are disjoint and each endpoint needs degree at least $k$. $\square$

For $k=2$, the [all-order P034 proof](P034-universal-four-prime-sum-biconnectivity.md) gives the stronger explicit range of all odd $n\ge7$. It is independent of this argument and retains its finite certificates.

## Remaining question and references

The strengthening to $k$-vertex-connectivity is [P051](../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md). It is not a consequence of edge connectivity.

- A. Hellwig and L. Volkmann, [*Maximally edge-connected and vertex-connected graphs and digraphs: A survey*](https://doi.org/10.1016/j.disc.2007.06.035), Discrete Math. **308** (2008), 3265–3296.
- F. Blanchet-Sadri, D. Bal and G. Sisodia, *Graph connectivity, partial words, and a theorem of Fine and Wilf*, Inform. Comput. **206** (2008), 676–693.
- H. Davenport, *Multiplicative Number Theory*, 3rd ed., revised by H. L. Montgomery, Springer, 2000.
- Further Toeplitz and Hankel references in the [four-offset theorem](P034-finite-offset-biconnectivity.md).

**Status:** internally proved; the structural theorem and eventual prime-sum corollary have no finite computational dependency. Historical priority remains unverified, including full-text comparison with Akbari et al. (2019). No Lean verification or journal publication is asserted.

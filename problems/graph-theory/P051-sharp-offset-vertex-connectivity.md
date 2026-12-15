# P051 — Sharp vertex connectivity of finite offset graphs

<!-- DOSSIER-SUMMARY -->
> **Research question:** For k≥3 and a finite integer offset set D with at least k negative and k nonnegative elements, does m≥span(D)−k+1 imply that every component of H_m(D) is k-vertex-connected?  
> **Formulation:** candidate. **Novelty:** unverified; related to Fine–Wilf periodicity with holes and vertex connectivity of structured graphs.  
> **Verified/known progress:** Exact gcd components, minimum degree at least k, k-edge-connectivity and 2-vertex-connectivity proved in P034 at the conjectured threshold; general k-vertex-connectivity unresolved.  
> **Finite evidence:** Exact deletion tests at the critical length for all 12,376 minimal six-offset palettes through span 16 and 6,435 minimal eight-offset palettes through span 14; no counterexample; not a proof.  
> **Symbolic prize:** A Research Prize (symbolic) — A proof of the sharp vertex-connectivity conjecture for all k≥3, or an explicit counterexample.  
> **Navigation:** [Full problem catalogue](../../README.md#problem-catalogue) · [Status and scope](../../README.md#status-and-scope) · [Literature and audits](../../README.md#literature-and-audits)
<!-- /DOSSIER-SUMMARY -->

## Conjecture

For a finite set $D\subset\mathbb Z$, let $H_m(D)$ be the bipartite graph on $A_0,\ldots,A_m$ and $B_0,\ldots,B_{m-1}$, with $A_iB_j$ an edge if $j-i\in D$. Let $k\ge3$, suppose $D$ contains at least $k$ negative and $k$ nonnegative integers, and write

$$
Q=\max D-\min D,\qquad h=\gcd\{t-\min D:t\in D\}.
$$

**P051.** If $m\ge Q-k+1$, is every connected component of $H_m(D)$ $k$-vertex-connected?

A graph is $k$-vertex-connected if it has more than $k$ vertices and remains connected after deleting any set of fewer than $k$ vertices.

## Established results

The [sharp edge-connectivity theorem](../../theorems/P034-sharp-edge-connectivity.md) proves that at this threshold the components are precisely

$$
\{A_i:i\equiv r\pmod h\}\cup\{B_j:j-\min D\equiv r\pmod h\},
\qquad r\in\mathbb Z/h\mathbb Z.
$$

Each has minimum degree at least $k$, is $k$-edge-connected and is 2-vertex-connected. The case $k=2$ is resolved by P034. The sharpness example in that theorem has a vertex of degree $k-1$ at $m=Q-k$, so the proposed uniform vertex threshold cannot be lowered.

The conjecture reduces to exactly $k$ offsets of each sign at the critical length: any path of length at most $k$ uses at most $k$ offsets and can be included in a subpalette with those counts and no greater span. After deleting fewer than $k$ vertices, replace every segment through deleted vertices by a surviving path in such a subpalette, assuming the conjecture for minimal palettes. The larger-size case follows by successively adjoining the terminal vertices using $k$ distinct offsets of the appropriate sign.

Equivalently, assign binary letters or holes to the two index intervals, with fewer than $k$ holes in total. If every prescribed shift agrees on pairs of non-hole positions, the surviving letters must be constant on each residue class above. The component size requirement follows from the proved minimum-degree bound.

## Partial theorem and formal statement

The [full residue-shift criterion](../../theorems/P051-full-residue-shifts.md) proves the sharp vertex-connectivity bound for minimal palettes satisfying explicit arithmetic conditions on the contracted path quotient. In particular it covers palettes with paired negative and positive gap sets, provided their signed gaps are distinct modulo the distance between the central offsets. The proof combines complete residue shifts with a vertex-transitive quotient and a path contraction lemma. The unrestricted conjecture remains open.

A [Lean 4 statement](../../formal/P051/README.md) encodes the original finite graph, the exact span bound and componentwise connectivity after fewer than $k$ vertex deletions. It contains an intentional unfinished proof of the conjecture; no Lean proof of P051 is claimed.

The [cyclic-core theorem](../../theorems/P051-cyclic-cores.md) establishes the full vertex-connectivity conclusion for translated palettes, at the possibly shorter length given by their translation period. A core-completion theorem allows arbitrary additional offsets at the conjectured threshold. A maximum-span contraction lemma makes the local distinct-neighbour condition automatic, but quotient connectivity is not automatic for such pairs. Exact finite checks through span 13 cover all minimal palettes for orders three, four and five by translated cores or qualifying two-offset contractions. The general dichotomy is unresolved.

The [primitive reduction and incomplete-shift bridging lemma](../../theorems/P051-primitive-quotients.md) show that it suffices to prove the conjecture for primitive palettes, and replace the gcd condition for complete-shift cores with a sufficient length condition on incomplete shifts. They also establish a uniform sufficient length $m\ge Q+\min(-\min D-2,\max D-1)$, which is not generally sharp. The extended exact search checks the contraction dichotomy on 124,455 primitive palettes through span 17 for orders three through six, with no failures. This is finite evidence only.

The [sparse quotient criteria](../../theorems/P051-sparse-quotient-cores.md) give a two-gap characterization for augmented odd-order cycle-power cores, an exact block-matching criterion for deletion-resistant components, and a direct proof for palettes containing a central interval of $2k-1$ consecutive offsets. A proposed Hall-type expansion bound is false. The general conjecture remains open.

The [overlapping Haar-window theorem](../../theorems/P051-overlapping-Haar-windows.md) proves the vertex-connectivity conclusion for a translated core of only $\lceil k/2\rceil+1$ offsets of each sign and prime period $T\ge k$, at $m\ge\max(T,Q-k+1)$. A subgroup condition extends the result to composite periods. Palettes with distinct positive pairwise differences show that translated cores and complete bipartite window constructions cannot cover every case.

The [sparse outlier theorem](../../theorems/P051-sparse-outlier-palettes.md) proves the conjecture for every admissibly translated geometric-sum ruler and for a wider class of palettes with a separated final mark. A primitive six-offset Golomb ruler shows that connected complete-shift cores of the required degree cannot always be found, even in the distinct-difference regime. Incomplete-shift bridges resolve this example. A separator-size bound for four-cycle-free bipartite graphs is also established.

The [inductive separator-rigidity theorem](../../theorems/P051-inductive-separator-rigidity.md) establishes periodic completion for any smaller palette obtained by omitting one offset of each sign, including an extreme. Assuming the conjecture at order $k-1$, a separator at order $k$ must consist of exactly $k-1$ vertices, all in one residue component of every such smaller palette. Each deleted vertex must have at least two surviving neighbours on each side of a disconnected partition, and none can be a terminal vertex. At order three these restrictions are unconditional. They do not yet exclude all interior separators.

The [twin-separator theorem](../../theorems/P051-twin-separators.md) proves that no pair of vertices with identical neighbourhoods separates a primitive six-offset graph at the critical length. More generally, for a palette consisting of two arithmetic runs of common step crossing zero, a deletion contained in one side of a single index residue class cannot separate the graph. A boundary-colouring test excludes all but 36 of 1,057,771 candidate pairs in the primitive enumeration through span 16 using paths of length at most eight; the remaining pairs are covered by these structural results. A cycle of independent blocks provides an infinite family showing why no fixed detour radius suffices for that test alone. The order-three conjecture remains open.

The [aligned-separator theorem](../../theorems/P051-aligned-residue-separators.md) excludes, at every order $k\ge3$, deletions of fewer than $k$ vertices within one part and one residue class when a primitive minimal palette consists of at most two arithmetic runs of that step. At order three, a same-part separator of index difference $s$ must therefore satisfy $|D\cap(D+s)|\le3$. A sign-straddling pair criterion applies more generally through a connected graph of residue blocks. A three-run family shows that bounded-length detours supplemented only by the two-run criterion still cannot suffice. The general conjecture remains open.
The [critical paired-core theorem](../../theorems/P051-critical-paired-cores.md) reduces the required paired-core size to $(k+1)/2$ at odd orders $k\ge5$ when the period is prime and the core is not an arithmetic progression. For a progression of invertible step, every putative separator consists of two cyclic colour intervals with explicitly determined holes; incomplete boundary shifts yield further sufficient conditions. These results do not resolve the unrestricted conjecture.


The [composite-period rigidity theorem](../../theorems/P051-composite-period-rigidity.md) shows that, for odd $k=2r+1\ge5$ and $m>4r$, a palette with at least $r+1$ paired residues satisfies the conjectured connectivity bound unless those residues form exactly an arithmetic progression of $r+1$ terms with step one or two. For even $k=2r\ge4$ and $m>2(k-1)$, $r+1$ paired residues suffice. The proof uses Kneser's and Kemperman's theorems and excludes the exceptional periodic configuration at $(k,m)=(7,15)$ by a five-residue argument. The general conjecture remains open.

The [even-period step-two theorem](../../theorems/P051-even-step-two-cores.md) establishes the conjectured componentwise vertex-connectivity bound at odd order $k=2r+1\ge5$ when $m>4r$ is even and the paired residues contain an arithmetic progression of $r+1$ terms with step two. The proof uses parity-block matchings and cyclic interval rigidity, including the nonprimitive case. An explicit odd-period colouring shows that compatible noncore offsets can have both signs; it does not satisfy the required sign counts. The odd-period step-two case is treated by the certificate below.

The [odd-period step-two certificate](../../theorems/P051-odd-step-two-certificate.md) establishes the remaining step-two case at every admissible odd period, without a bound on the connectivity order. A standard-library Python checker independently verifies 722 arithmetic disjunctions by positive integer linear combinations and proves the two propositional abstractions unsatisfiable. Together with the preceding theorems, this gives a computer-assisted proof of the conjectured bound for $k\ge4$, $m>2(k-1)$ and at least $\lfloor k/2\rfloor+1$ paired residues. The unrestricted conjecture remains open.

The [short-core propagation theorem](../../theorems/P051-short-core-propagation.md) gives an unconditional sufficient condition at arbitrary order using a balanced four-offset core, sufficiently many central offsets, and a window-packing bound. A long-shift gcd condition also permits nonprimitive cores. At order three a primitive balanced four-offset subpalette of span at most half the full span suffices. The criterion does not require paired residues and applies to infinite families with distinct positive pairwise differences at every order. The unrestricted conjecture remains open.

The [asymmetric shifted-core theorem](../../theorems/P051-asymmetric-shifted-cores.md) replaces the two equal propagation thresholds by a combined count of at least $k+1$ offsets, and permits separate left and right window origins. The resulting four-offset criterion includes cores not balanced around zero and applies to primitive distinct-difference examples outside the aligned four-offset criterion. The general conjecture remains open.

The [collision-tolerant lifting theorem](../../theorems/P051-collision-tolerant-path-lifting.md) permits cross-sign residue collisions in the central-pair quotient by charging holes to damaged path fragments. For palettes injective modulo the central gap $L$ within each sign separately, it also proves the conjecture unconditionally when $L=k+1$ or $6(L-k)\le k$, including cases with insufficient quotient connectivity. The general conjecture remains open.

## Finite evidence

The [exact C++17 verifier](../../experiments/P051_higher_connectivity.cpp) checks the predicted residue partition and every deletion of $k-1$ vertices from each component, including nonprimitive palettes. Reproduction:

```sh
g++ -O3 -std=c++17 experiments/P051_higher_connectivity.cpp -o /tmp/p051-verify
/tmp/p051-verify 3 16
/tmp/p051-verify 4 14
```

The two enumerations cover 12,376 and 6,435 palettes respectively, all at $m=Q-k+1$. No counterexample occurs in these ranges. These are finite tests, not a proof.

## Related literature

The relationship between vertex deletion and arithmetic periodicity is developed for partial words in Blanchet-Sadri, Bal and Sisodia, *Graph connectivity, partial words, and a theorem of Fine and Wilf*, Inform. Comput. **206** (2008), 676–693. For general maximal connectivity criteria see Hellwig and Volkmann (2008), as cited in the supporting theorem. The present signed two-word formulation requires further specialist priority comparison. No historical originality or complete Lean proof is claimed.

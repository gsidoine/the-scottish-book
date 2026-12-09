# P051 — Lean 4 statement

**Status: open conjecture; no formal proof.**

The [mathematical statement](../../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md)
is represented in [P051.lean](P051.lean) by the declaration
`P051.sharpVertexConnectivity`. It contains one intentional unfinished
proof. Neither its elaboration nor its finite tests constitute a solution.

## Statement fidelity

| Mathematical object | Lean representation |
|---|---|
| Left vertices $A_0,\ldots,A_m$ and right vertices $B_0,\ldots,B_{m-1}$ | `Sum (Fin (m + 1)) (Fin m)` |
| Offset set $D$ | `Finset ℤ` |
| Edge $A_iB_j$ | Integer difference $j-i$ belongs to $D$ |
| At least $k$ offsets of each required sign | Two cardinality bounds on filters, with zero nonnegative |
| Span bound $m\ge Q-k+1$ | All differences satisfy $e-d+1\le m+k$ in the integers |
| Component order greater than $k$ | Cardinality of the set reachable from each original vertex |
| Fewer than $k$ deleted vertices | A finite set $X$ with cardinality less than $k$ |
| Connectivity of surviving vertices within their original component | Original graph reachability implies reachability after deleting all incident edges at $X$, for surviving endpoints |

The span formulation is equivalent to the extremal formulation since $D$
is nonempty under the sign-count hypotheses. The graph obtained by deleting
incident edges has isolated vertices at $X$. They cannot lie on a walk
between surviving vertices, so it gives the same reachability as genuine
vertex deletion. Quantifying over pairs that were originally reachable
avoids assuming the unproved conjecture or importing the arithmetic
component classification into the formal statement.

The auxiliary definitions and adjacency/deletion examples have complete
source terms. The conjecture is not used by any of the examples.

## Reproducibility

The toolchain and Mathlib revision match the pinned P010 environment.
Run:

```sh
cd formal/P051
lake update
lake exe cache get
lake build P051
lake env lean P051.lean
```

The [statement workflow](../../.github/workflows/p051-lean.yml) checks
the build and checks that the open declaration has an explicit
`sorryAx` dependency. A successful build establishes elaboration and
checks the definition examples, not the conjecture. The source was
prepared with AI assistance; this does not replace a human statement
review. No external registration or formal proof is asserted.

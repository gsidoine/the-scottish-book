import Mathlib

/-!
# P051 — Sharp vertex connectivity of finite offset graphs

The conjecture is open. The only unfinished proof below is its explicitly
identified statement. The graph and deletion definitions contain no placeholders.
Source: ../../problems/graph-theory/P051-sharp-offset-vertex-connectivity.md
-/

namespace P051

/-- The left part has indices 0 through m, and the right part 0 through m-1. -/
abbrev Vertex (m : ℕ) := Sum (Fin (m + 1)) (Fin m)

/-- Adjacency between left index i and right index j means j - i belongs to D.
The subtraction is in the integers, not the natural numbers. -/
def offsetGraph (m : ℕ) (D : Finset ℤ) : SimpleGraph (Vertex m) where
  Adj u v := match u, v with
    | .inl i, .inr j => (j.val : ℤ) - (i.val : ℤ) ∈ D
    | .inr j, .inl i => (j.val : ℤ) - (i.val : ℤ) ∈ D
    | _, _ => False
  symm.symm u v h := by
    cases u <;> cases v <;> exact h
  loopless.irrefl v := by
    cases v <;> intro h <;> exact h

/-- Delete all edges incident to X. Vertices of X are isolated; the
connectivity predicate below quantifies only over surviving endpoints. -/
def withoutVertices {m : ℕ} (G : SimpleGraph (Vertex m))
    (X : Finset (Vertex m)) : SimpleGraph (Vertex m) where
  Adj u v := G.Adj u v ∧ u ∉ X ∧ v ∉ X
  symm.symm u v h := ⟨h.1.symm, h.2.2, h.2.1⟩
  loopless.irrefl v h := G.loopless.irrefl v h.1

/-- Every original component has more than k vertices and any two surviving
vertices of that component remain joined after deletion of fewer than k
vertices. This is componentwise k-vertex-connectivity, including the
usual component-size condition. -/
def componentwiseKConnected {m : ℕ} (G : SimpleGraph (Vertex m)) (k : ℕ) : Prop :=
  (∀ u : Vertex m, k < Set.ncard {v : Vertex m | G.Reachable u v}) ∧
  ∀ (X : Finset (Vertex m)), X.card < k →
    ∀ u v : Vertex m, u ∉ X → v ∉ X → G.Reachable u v →
      (withoutVertices G X).Reachable u v

/-- For nonempty D, this is precisely m ≥ max D - min D - k + 1.
The pairwise formulation avoids partial extrema and natural subtraction. -/
def spanBound (D : Finset ℤ) (m k : ℕ) : Prop :=
  ∀ d ∈ D, ∀ e ∈ D, e - d + 1 ≤ (m : ℤ) + (k : ℤ)

-- Basic definition checks, independent of the conjecture.
example : (offsetGraph 2 ({-1, 0} : Finset ℤ)).Adj (.inl 1) (.inr 0) := by
  change (-1 : ℤ) ∈ ({-1, 0} : Finset ℤ)
  decide

example : ¬ (offsetGraph 2 ({-1, 0} : Finset ℤ)).Adj (.inl 0) (.inr 1) := by
  change ¬ ((1 : ℤ) ∈ ({-1, 0} : Finset ℤ))
  decide

example : ¬ (offsetGraph 2 ({-1, 0} : Finset ℤ)).Adj (.inl 0) (.inl 1) := by
  change ¬ False
  simp

example : ¬ (withoutVertices (offsetGraph 2 ({-1, 0} : Finset ℤ))
    {(.inl 1 : Vertex 2)}).Adj (.inl 1) (.inr 0) := by
  intro h
  exact h.2.1 (Finset.mem_singleton_self _)

/-- P051 (open): the sharp span bound ensures k-vertex-connectivity in
each component, for arbitrary finite palettes with at least k negative
and k nonnegative offsets. -/
theorem sharpVertexConnectivity (D : Finset ℤ) (m k : ℕ)
    (hk : 3 ≤ k)
    (hneg : k ≤ (D.filter (fun d => d < 0)).card)
    (hnonneg : k ≤ (D.filter (fun d => 0 ≤ d)).card)
    (hspan : spanBound D m k) :
    componentwiseKConnected (offsetGraph m D) k := by
  sorry

-- The open statement intentionally depends on sorryAx.
#print axioms sharpVertexConnectivity

end P051

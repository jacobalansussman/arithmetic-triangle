module
public import Mathlib.Analysis.SpecificLimits.Basic

open Filter Topology Function

namespace Triangle

/-- Ordered, one-sided mixed differences determine a function from its boundary limits.
    Each entry of steps gives one coordinate and an admissible increment. Its fold is
    the iterated forward difference. Only the final coordinate j needs backward shifts. -/
public theorem rigidity {ι X : Type*} [DecidableEq ι] [AddCommGroup X]
    (A : ι → X → Prop) (j : ι) (L : List ι) (F : (ι → X) → ℝ)
    (distinct : L.Nodup) (last : j ∉ L)
    (forward : ∀ i, i ∈ j :: L → ∀ p : X, ∃ u : ℕ → X,
      (∀ n, A i (u n)) ∧ ∀ x : ι → X,
        Tendsto (fun n => F (update x i (p + u n))) atTop (𝓝 0))
    (backward : ∀ p : X, ∃ v : ℕ → X, (∀ n, A j (v n)) ∧ ∀ x : ι → X,
        Tendsto (fun n => F (update x j (p - v n))) atTop (𝓝 0))
    (sign : ∀ steps : List (ι × X), steps.map Prod.fst = L →
      (∀ t ∈ steps, A t.1 t.2) → ∀ b, A j b → ∀ x : ι → X,
        let H := steps.foldl (fun f t y => f (update y t.1 (y t.1 + t.2)) - f y) F
        H (update x j (x j + b)) ≤ H x) :
    ∀ x, F x = 0 := by
  sorry

end Triangle

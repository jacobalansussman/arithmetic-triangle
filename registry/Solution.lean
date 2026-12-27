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
  induction L generalizing F with
  | nil =>
    intro x
    obtain ⟨u, hu, tu⟩ := forward j (by simp) (x j)
    obtain ⟨v, hv, tv⟩ := backward (x j)
    apply le_antisymm
    · apply ge_of_tendsto (tv x)
      apply Eventually.of_forall
      intro n
      simpa using sign [] rfl (by simp) (v n) (hv n) (update x j (x j - v n))
    · exact le_of_tendsto (tu x)
        (Eventually.of_forall fun n => sign [] rfl (by simp) (u n) (hu n) x)
  | cons i L ih =>
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp distinct
    have ji : j ≠ i := fun e => last (List.mem_cons.mpr (.inl e))
    have tail : j ∉ L := fun h => last (List.mem_cons.mpr (.inr h))
    let sh (a : X) (x : ι → X) := update x i (x i + a)
    have commute (a : X) (k : ι) (ki : k ≠ i) (x : ι → X) (q : X) :
        sh a (update x k q) = update (sh a x) k q := by
      unfold sh
      rw [update_of_ne (Ne.symm ki), update_comm ki]
    have eq (a : X) (ha : A i a) (x : ι → X) : F (sh a x) = F x := by
      apply sub_eq_zero.mp
      refine ih (fun y => F (sh a y) - F y) nd tail ?_ ?_ ?_ x
      · intro k hk p
        have ki : k ≠ i := by
          rintro rfl
          exact (List.mem_cons.mp hk).elim (fun e => ji e.symm) fresh
        obtain ⟨u, hu, t⟩ := forward k (by simp only [List.mem_cons] at hk ⊢; exact hk.imp_right Or.inr) p
        refine ⟨u, hu, fun y => ?_⟩
        simp only [commute a k ki]
        simpa only [sub_zero] using (t (sh a y)).sub (t y)
      · intro p
        obtain ⟨v, hv, t⟩ := backward p
        refine ⟨v, hv, fun y => ?_⟩
        simp only [commute a j ji]
        simpa only [sub_zero] using (t (sh a y)).sub (t y)
      · intro steps hs valid b hb y
        refine sign ((i, a) :: steps) (by simp [hs]) ?_ b hb y
        intro t ht
        rcases List.mem_cons.mp ht with rfl | ht
        · exact ha
        · exact valid t ht
    intro x
    obtain ⟨u, hu, t⟩ := forward i (by simp) (x i)
    have h : Tendsto (fun _ : ℕ => F x) atTop (𝓝 0) := by
      have h' : Tendsto (fun n => F (sh (u n) x)) atTop (𝓝 0) := t x
      simpa only [fun n => eq (u n) (hu n) x] using h'
    exact tendsto_nhds_unique tendsto_const_nhds h

end Triangle

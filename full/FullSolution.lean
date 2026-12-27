module
public import OAI.NumberTheory.BirchSwinnertonDyer.BSD.P2.Synthetic.Stats
public import OAI.NumberTheory.BirchSwinnertonDyer.BSD.P1.SignedOrder
import Examples

public section
open OAI.NumberTheory.BirchSwinnertonDyer
open BSD BSD.SharedCat BSD.P2 BSD.P2.Synthetic BSD.Common BSD.P1
open CategoryTheory
open scoped Classical Matrix
attribute [local instance] Abelian.hasFiniteBiproducts
attribute [local instance 2000] Preorder.smallCategory

/-- Theorem 1.1 and Corollary 1.2, including the normalized specialization. -/
theorem ArithmeticTriangle.full {C : Type*} [Category* C] [Abelian C] [Length C] :
    let result := fun (R : ChDiagram (Divisor (Fin 3)) (Ind C)) (l : ℝ) =>
      (∀ V : Divisor (Fin 3),
        let x := (V.seam 0 1).toProfile
        let y := (V.seam 1 2).toProfile
        let z := (V.seam 0 2).toProfile
        let common := fun F : Level => x.AtLevel F ∧ y.AtLevel F ∧ z.AtLevel F
        let term := fun (F : Level) (r : Irr F.G) (t : ℝ) =>
          (mult r t : ℝ) * ((z.fourier F r t)ᴴ *
            (y.fourier F r t * x.fourier F r t)).trace.re
        let T := fun F : Level => ∑ r : Irr F.G, ∑' t : ℝ, term F r t
        (∃ F, common F) ∧
        (∀ F, common F →
          (∀ r : Irr F.G, Summable (fun t : ℝ => |term F r t|)) ∧
          euler R V = l * (V.width 0 * V.width 1 * V.width 2
            - x.energy * V.width 2 - y.energy * V.width 0
            - z.energy * V.width 1 - T F)) ∧
        (∀ F K, common F → common K → T F = T K)) ∧
      (∀ E : ℝ, 0 < l → 0 < E →
        let good := fun p : Seam => 0 ≤ p ∧ p.Compact ∧ p.energy = E
        let test := fun V : Divisor (Fin 3) => V.width = 0 ∧
          good (V.seam 0 1) ∧ good (V.seam 1 2) ∧ good (V.seam 0 2)
        (∃ V, test V ∧ euler R V < 0) ∧ (∃ V, test V ∧ euler R V = 0) ∧
        (∃ V, test V ∧ 0 < euler R V))
    (∀ R l, Stat R l → result R l) ∧
    (∀ [MonoidalCategory C] [TensorExact C] {W : Wire C}
      (S : Synthetic.System W 1 (Fin 3)), result S.R 1) := by
  intro result
  have general : ∀ R l, Stat R l → result R l := by
    intro R l s
    refine ⟨?_, fun _ hl hE => SACPlus.equalEnergySigns s hl hE⟩
    intro V x y z common term T
    refine ⟨SACPlus.commonExists V, ?_, fun _ _ h k =>
      SACPlus.orderedSumIndependent V h k⟩
    intro F h
    refine ⟨?_, SACPlus.arithmeticTriangleTrace s V F h⟩
    intro r
    let u := x.convolve y
    have bu : u.BV := (Seam.bv (V.seam 1 2)).convolve x
    have bz : z.BV := Seam.bv _
    have i := SACPlus.packets.summ (bu.add bz) F r
    have j := SACPlus.packets.summ bu F r
    have k := SACPlus.packets.summ bz F r
    suffices Summable (term F r) from this.abs
    refine (((i.sub j).sub k).div_const 2).congr (fun t => ?_)
    simp only [SACPlus.packets.plus, ← mul_sub, mul_div_assoc, SACPlus.matrixPolar,
      u, SACPlus.fourierProduct h.1 h.2.1, term]
  exact ⟨general, fun S => general S.R 1 S.stat_one⟩

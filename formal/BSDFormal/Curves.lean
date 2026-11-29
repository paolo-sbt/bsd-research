/-
Machine-checked certificates for six example curves of the paper: their Weierstrass models
(as listed in Cremona's tables, where they are global minimal models; minimality is not
formalized here), their discriminants, and the fact that the Mordell–Weil generators listed
in the tables for 37a1, 389a1 and 5077a1 are nonsingular rational points.
-/
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Tactic.NormNum

namespace BSDFormal

open WeierstrassCurve

/-- `11a1`: y² + y = x³ - x² - 10x - 20. -/
def E11a1 : WeierstrassCurve ℚ := ⟨0, -1, 1, -10, -20⟩
/-- `11a3`: y² + y = x³ - x². -/
def E11a3 : WeierstrassCurve ℚ := ⟨0, -1, 1, 0, 0⟩
/-- `37a1`: y² + y = x³ - x. -/
def E37a1 : WeierstrassCurve ℚ := ⟨0, 0, 1, -1, 0⟩
/-- `389a1`: y² + y = x³ + x² - 2x. -/
def E389a1 : WeierstrassCurve ℚ := ⟨0, 1, 1, -2, 0⟩
/-- `5077a1`: y² + y = x³ - 7x + 6. -/
def E5077a1 : WeierstrassCurve ℚ := ⟨0, 0, 1, -7, 6⟩
/-- `571a1`: y² + y = x³ - x² - 929x - 10595 (analytic order of Sha equal to 4). -/
def E571a1 : WeierstrassCurve ℚ := ⟨0, -1, 1, -929, -10595⟩

section Discriminants
open WeierstrassCurve

theorem Δ_E11a1 : E11a1.Δ = -161051 := by
  simp only [E11a1, Δ, b₂, b₄, b₆, b₈]; norm_num
theorem Δ_E11a3 : E11a3.Δ = -11 := by
  simp only [E11a3, Δ, b₂, b₄, b₆, b₈]; norm_num
theorem Δ_E37a1 : E37a1.Δ = 37 := by
  simp only [E37a1, Δ, b₂, b₄, b₆, b₈]; norm_num
theorem Δ_E389a1 : E389a1.Δ = 389 := by
  simp only [E389a1, Δ, b₂, b₄, b₆, b₈]; norm_num
theorem Δ_E5077a1 : E5077a1.Δ = 5077 := by
  simp only [E5077a1, Δ, b₂, b₄, b₆, b₈]; norm_num
theorem Δ_E571a1 : E571a1.Δ = -571 := by
  simp only [E571a1, Δ, b₂, b₄, b₆, b₈]; norm_num

instance : E37a1.IsElliptic := ⟨by rw [Δ_E37a1]; norm_num⟩
instance : E389a1.IsElliptic := ⟨by rw [Δ_E389a1]; norm_num⟩
instance : E5077a1.IsElliptic := ⟨by rw [Δ_E5077a1]; norm_num⟩

end Discriminants

section Generators

/-- Nonsingularity reduces to the equation when `Δ ≠ 0`. -/
private theorem ns_of_eq {W : WeierstrassCurve ℚ} (hΔ : W.Δ ≠ 0) {x y : ℚ}
    (h : W.toAffine.Equation x y) : W.toAffine.Nonsingular x y :=
  (Affine.equation_iff_nonsingular_of_Δ_ne_zero hΔ).mp h

/-- The generator `(0,0)` of `E37a1(ℚ)`. -/
theorem gen_E37a1 : E37a1.toAffine.Nonsingular 0 0 :=
  ns_of_eq (by rw [Δ_E37a1]; norm_num) (by rw [Affine.equation_iff]; simp [E37a1])

/-- The generators `(-1,1)` and `(0,0)` of `E389a1(ℚ)`. -/
theorem gens_E389a1 :
    E389a1.toAffine.Nonsingular (-1) 1 ∧ E389a1.toAffine.Nonsingular 0 0 := by
  have hΔ : E389a1.Δ ≠ 0 := by rw [Δ_E389a1]; norm_num
  exact ⟨ns_of_eq hΔ (by rw [Affine.equation_iff]; simp [E389a1]; norm_num),
         ns_of_eq hΔ (by rw [Affine.equation_iff]; simp [E389a1])⟩

/-- The generators `(1,0)`, `(2,0)`, `(0,2)` of `E5077a1(ℚ)`. -/
theorem gens_E5077a1 :
    E5077a1.toAffine.Nonsingular 1 0 ∧ E5077a1.toAffine.Nonsingular 2 0 ∧
      E5077a1.toAffine.Nonsingular 0 2 := by
  have hΔ : E5077a1.Δ ≠ 0 := by rw [Δ_E5077a1]; norm_num
  refine ⟨ns_of_eq hΔ ?_, ns_of_eq hΔ ?_, ns_of_eq hΔ ?_⟩ <;>
    (rw [Affine.equation_iff]; simp [E5077a1]; norm_num)

/-- The generator `(0,0)` of `E37a1(ℚ)` as an element of the group of rational points. -/
noncomputable def P37 : E37a1.toAffine.Point := .some _ _ gen_E37a1

end Generators

end BSDFormal

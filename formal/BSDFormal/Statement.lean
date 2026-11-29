/-
Statement of the rank part of the Birch and Swinnerton-Dyer conjecture over ℚ, in terms of
objects that Mathlib defines.

* `WeierstrassCurve.LSeries` (Mathlib) is the L-series of `E` as a function `ℂ → ℂ`; it is
  given by its Dirichlet series, which converges for `re s > 3/2` (by the Hasse bound; Mathlib
  does not prove this convergence, and `LSeries` is a `tsum` with junk value `0` where the series
  does not converge, so `IsEntireExtension` would be unsatisfiable, never vacuous, if it
  failed). Mathlib does not (yet)
  contain the analytic continuation of `L(E,s)` to `ℂ` (which follows from modularity), so
  the statement below quantifies over entire functions agreeing with the Dirichlet series
  on the half-plane of convergence. By the identity theorem such an extension is unique if
  it exists; by modularity (Wiles, Taylor–Wiles, Breuil–Conrad–Diamond–Taylor) it exists.
* The Mordell–Weil rank is `Module.finrank ℤ E(ℚ)`. Mathlib does not (yet) contain the
  Mordell–Weil theorem, so finiteness of the rank is a separate hypothesis where needed
  (`Module.finrank` takes the junk value `0` on modules of infinite rank).

Status: this file contains definitions only. Nothing here asserts BSD.
-/
import Mathlib.AlgebraicGeometry.EllipticCurve.LFunction
import Mathlib.AlgebraicGeometry.EllipticCurve.Affine.Point
import Mathlib.Analysis.Analytic.Order
import Mathlib.Analysis.Complex.CauchyIntegral

namespace BSDFormal

open WeierstrassCurve

/-- The Mordell–Weil rank of `E` over `ℚ`: the `ℤ`-rank of the group of rational points. -/
noncomputable def mwRank (E : WeierstrassCurve ℚ) : ℕ :=
  Module.finrank ℤ E.toAffine.Point

/-- `L` is an entire function extending the L-series of `E` from the half-plane of
absolute convergence. -/
def IsEntireExtension (E : WeierstrassCurve ℚ) (L : ℂ → ℂ) : Prop :=
  Differentiable ℂ L ∧ ∀ s : ℂ, 3 / 2 < s.re → L s = E.LSeries s

/-- The rank part of BSD ("weak BSD") for an elliptic curve `E` (`Δ ≠ 0`): the Mordell–Weil
group is finitely generated, and the L-series of `E` has an entire extension whose order of
vanishing at `s = 1` equals the Mordell–Weil rank. The conjunct `Module.Finite` prevents the
junk value `0` of `Module.finrank` on modules of infinite rank from making the statement
vacuous. -/
def WeakBSD (E : WeierstrassCurve ℚ) [E.IsElliptic] : Prop :=
  Module.Finite ℤ E.toAffine.Point ∧
  ∃ L : ℂ → ℂ, IsEntireExtension E L ∧ analyticOrderAt L 1 = (mwRank E : ℕ∞)

/-- The analytic rank is well defined: two entire extensions have the same order at `1`.
(Proof: they agree on an open set, hence everywhere, by the identity theorem.) -/
theorem analyticOrder_unique (E : WeierstrassCurve ℚ) {L₁ L₂ : ℂ → ℂ}
    (h₁ : IsEntireExtension E L₁) (h₂ : IsEntireExtension E L₂) :
    analyticOrderAt L₁ 1 = analyticOrderAt L₂ 1 := by
  have ha₁ : AnalyticOnNhd ℂ L₁ Set.univ := h₁.1.differentiableOn.analyticOnNhd isOpen_univ
  have ha₂ : AnalyticOnNhd ℂ L₂ Set.univ := h₂.1.differentiableOn.analyticOnNhd isOpen_univ
  have hU : L₁ =ᶠ[nhds (2 : ℂ)] L₂ := by
    have hopen : IsOpen {s : ℂ | 3 / 2 < s.re} := isOpen_lt continuous_const Complex.continuous_re
    have hmem : (2 : ℂ) ∈ {s : ℂ | 3 / 2 < s.re} := by norm_num
    filter_upwards [hopen.mem_nhds hmem] with z hz
    rw [h₁.2 z hz, h₂.2 z hz]
  have hEq : L₁ = L₂ := funext fun z =>
    ha₁.eqOn_of_preconnected_of_eventuallyEq ha₂ isPreconnected_univ (Set.mem_univ 2) hU
      (Set.mem_univ z)
  rw [hEq]

end BSDFormal

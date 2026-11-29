/-
S1.G2, Lemma T (two-place lemma).

Parts (a)-(c): Lemma T' for an arbitrary completely multiplicative `ε` (values `±1` at the
primes dividing `n`) and an arbitrary completely additive `ℓ` with values in a commutative
ring `R`. The statements are those of `research/lemmas/S1.G2.md`, Section 6; all proofs are
complete. Proof outline (Section 3 of the lemma file): `key` is the multiplicativity of sums
over divisors of products of local factors; `T1_eq`, `T2_eq` expand `T_1`, `T_2` into such
sums; `sig_symm` is the symmetry `j ↦ v - j` of the local sums.

Part (d3): the parity statement `d_parity`. Parts (d1), (d2) are not formalised (Mathlib has
no Hilbert symbol over `ℚ_v`).
-/
import Mathlib

open Finset

namespace LemmaT

lemma fact_eq_zero_of_notMem {m p : ℕ} (h : p ∉ m.primeFactors) : m.factorization p = 0 := by
  rwa [← Nat.support_factorization, Finsupp.notMem_support_iff] at h

theorem key {M : Type*} [CommRing M] (f : ℕ → ℕ → M) (n : ℕ) (hn : n ≠ 0) :
    ∑ d ∈ n.divisors, ∏ p ∈ n.primeFactors, f p (d.factorization p)
      = ∏ p ∈ n.primeFactors, ∑ j ∈ range (n.factorization p + 1), f p j := by
  induction n using Nat.recOnPosPrimePosCoprime with
  | prime_pow p k hp hk =>
    rw [Nat.primeFactors_prime_pow hk.ne' hp, Nat.sum_divisors_prime_pow hp]
    simp [hp.factorization_pow]
  | zero => exact absurd rfl hn
  | one => simp
  | coprime a b ha hb hab iha ihb =>
    have ha0 : a ≠ 0 := by omega
    have hb0 : b ≠ 0 := by omega
    have hdisj := Nat.Coprime.disjoint_primeFactors hab
    rw [Nat.Coprime.primeFactors_mul hab, prod_union hdisj]
    have hA : ∀ p ∈ a.primeFactors, (a * b).factorization p = a.factorization p := by
      intro p hp
      rw [Nat.factorization_mul ha0 hb0, Finsupp.add_apply,
        fact_eq_zero_of_notMem (Finset.disjoint_left.mp hdisj hp), add_zero]
    have hB : ∀ p ∈ b.primeFactors, (a * b).factorization p = b.factorization p := by
      intro p hp
      rw [Nat.factorization_mul ha0 hb0, Finsupp.add_apply,
        fact_eq_zero_of_notMem (Finset.disjoint_right.mp hdisj hp), zero_add]
    have hRa : ∏ p ∈ a.primeFactors, ∑ j ∈ range ((a * b).factorization p + 1), f p j
        = ∏ p ∈ a.primeFactors, ∑ j ∈ range (a.factorization p + 1), f p j :=
      prod_congr rfl fun p hp => by rw [hA p hp]
    have hRb : ∏ p ∈ b.primeFactors, ∑ j ∈ range ((a * b).factorization p + 1), f p j
        = ∏ p ∈ b.primeFactors, ∑ j ∈ range (b.factorization p + 1), f p j :=
      prod_congr rfl fun p hp => by rw [hB p hp]
    rw [hRa, hRb, ← iha ha0, ← ihb hb0, sum_mul_sum, Nat.Coprime.divisors_mul hab, sum_map]
    refine (sum_attach (a.divisors ×ˢ b.divisors)
        (fun x => ∏ p ∈ a.primeFactors ∪ b.primeFactors, f p ((x.1 * x.2).factorization p))).trans ?_
    rw [sum_product]
    refine sum_congr rfl fun d₁ hd₁ => sum_congr rfl fun d₂ hd₂ => ?_
    have h₁ : d₁ ≠ 0 := Nat.ne_of_gt (Nat.pos_of_mem_divisors hd₁)
    have h₂ : d₂ ≠ 0 := Nat.ne_of_gt (Nat.pos_of_mem_divisors hd₂)
    have s₁ := Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd₁) ha0
    have s₂ := Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd₂) hb0
    simp only
    rw [prod_union hdisj]
    congr 1
    · refine prod_congr rfl fun p hp => ?_
      rw [Nat.factorization_mul h₁ h₂, Finsupp.add_apply,
        fact_eq_zero_of_notMem (fun h => Finset.disjoint_left.mp hdisj hp (s₂ h)), add_zero]
    · refine prod_congr rfl fun p hp => ?_
      rw [Nat.factorization_mul h₁ h₂, Finsupp.add_apply,
        fact_eq_zero_of_notMem (fun h => Finset.disjoint_right.mp hdisj hp (s₁ h)), zero_add]

/-- local sums -/
def sig (w : ℕ) (e : ℤ) (v : ℕ) : ℤ := ∑ j ∈ range (v + 1), e ^ j * ((v : ℤ) - 2 * j) ^ w

lemma sig_symm {e : ℤ} (he : e = 1 ∨ e = -1) (w v : ℕ) :
    sig w e v = e ^ v * (-1) ^ w * sig w e v := by
  have hee : e * e = 1 := by rcases he with rfl | rfl <;> norm_num
  unfold sig
  conv_lhs => rw [← sum_range_reflect]
  rw [mul_sum]
  refine sum_congr rfl fun j hj => ?_
  have hj : j ≤ v := Nat.lt_succ_iff.mp (mem_range.mp hj)
  have h1 : v + 1 - 1 - j = v - j := by omega
  rw [h1, Nat.cast_sub hj]
  have h2 : e ^ (v - j) = e ^ v * e ^ j := by
    have : e ^ (v - j) * e ^ j = e ^ v := by rw [← pow_add, Nat.sub_add_cancel hj]
    calc e ^ (v - j) = e ^ (v - j) * (e * e) ^ j := by rw [hee, one_pow, mul_one]
      _ = e ^ v * e ^ j := by rw [mul_pow, ← mul_assoc, this]
  rw [h2, show (v : ℤ) - 2 * ((v : ℤ) - j) = -1 * ((v : ℤ) - 2 * j) by ring, mul_pow]
  ring

lemma sig_eq_zero {e : ℤ} (he : e = 1 ∨ e = -1) {w v : ℕ} (h : e ^ v * (-1) ^ w = -1) :
    sig w e v = 0 := by
  have := sig_symm he w v
  rw [h] at this
  linarith

lemma alt_sum (m : ℕ) :
    ∑ j ∈ range (2 * m), (-1 : ℤ) ^ j = 0 ∧ ∑ j ∈ range (2 * m), (-1 : ℤ) ^ j * j = -m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show 2 * (m + 1) = 2 * m + 1 + 1 by ring, sum_range_succ, sum_range_succ,
      sum_range_succ, sum_range_succ, ih.1, ih.2]
    refine ⟨by simp [pow_succ, pow_mul], ?_⟩
    simp [pow_succ, pow_mul]
    ring

lemma sig_zero_one (v : ℕ) : sig 0 1 v = v + 1 := by simp [sig]

lemma sig_zero_neg (v : ℕ) : sig 0 (-1) v = if Even v then 1 else 0 := by
  rcases Nat.even_or_odd' v with ⟨m, rfl | rfl⟩
  · simp only [sig, pow_zero, mul_one, sum_range_succ, (alt_sum m).1]
    simp [pow_mul]
  · have : ¬ Even (2 * m + 1) := by rw [Nat.not_even_iff_odd]; exact odd_two_mul_add_one m
    simp only [sig, pow_zero, mul_one, this, ite_false, show 2 * m + 1 + 1 = 2 * (m + 1) by ring]
    exact (alt_sum (m + 1)).1

lemma sig_one_neg_odd {v : ℕ} (hv : Odd v) : sig 1 (-1) v = v + 1 := by
  obtain ⟨m, rfl⟩ := hv
  have h := alt_sum (m + 1)
  simp only [sig, pow_one, show 2 * m + 1 + 1 = 2 * (m + 1) by ring, mul_sub, sum_sub_distrib]
  rw [← sum_mul, h.1, show ∑ j ∈ range (2 * (m + 1)), (-1 : ℤ) ^ j * (2 * (j : ℤ))
      = 2 * ∑ j ∈ range (2 * (m + 1)), (-1 : ℤ) ^ j * j by rw [mul_sum]; congr 1; ext j; ring, h.2]
  push_cast; ring


variable {R : Type*} [CommRing R]

/-- `T ε ℓ k n = ∑_{d ∣ n} ε(d) (ℓ(n) - 2 ℓ(d))^k`. -/
def T (ε : ℕ → ℤ) (ℓ : ℕ → R) (k n : ℕ) : R :=
  ∑ d ∈ n.divisors, (ε d : R) * (ℓ n - 2 * ℓ d) ^ k

/-- The integer `T_0(n) = ∑_{d ∣ n} ε(d)`. -/
def T0 (ε : ℕ → ℤ) (n : ℕ) : ℤ := ∑ d ∈ n.divisors, ε d

/-- `I(n)`: the primes `p ∣ n` with `ε p = -1` and odd exponent in `n`. -/
def I (ε : ℕ → ℤ) (n : ℕ) : Finset ℕ :=
  n.primeFactors.filter fun p => ε p = -1 ∧ Odd (n.factorization p)

/-- `n_S = n / ∏_{p ∈ S} p ^ v_p(n)`. -/
def strip (n : ℕ) (S : Finset ℕ) : ℕ := n / ∏ p ∈ S, p ^ n.factorization p

/-- `c_p = ∑_{j=0}^{v_p} ε(p)^j (v_p - 2j)^2`. -/
def c (ε : ℕ → ℤ) (n p : ℕ) : ℤ :=
  ∑ j ∈ range (n.factorization p + 1), ε p ^ j * ((n.factorization p : ℤ) - 2 * j) ^ 2

/-- Standing hypotheses: `ε` completely multiplicative with value `±1` at the primes
dividing `n`; `ℓ` completely additive on the positive integers. -/
structure Hyp (ε : ℕ → ℤ) (ℓ : ℕ → R) (n : ℕ) : Prop where
  n_pos : 0 < n
  ε_one : ε 1 = 1
  ε_mul : ∀ a b, ε (a * b) = ε a * ε b
  ε_sign : ∀ p, p.Prime → p ∣ n → ε p = 1 ∨ ε p = -1
  ℓ_mul : ∀ a b, 0 < a → 0 < b → ℓ (a * b) = ℓ a + ℓ b

variable {ε : ℕ → ℤ} {ℓ : ℕ → R} {n : ℕ}

/-! ### Auxiliary lemmas -/

lemma rep {x : ℕ} {s : Finset ℕ} (hx : x ≠ 0) (hs : x.primeFactors ⊆ s) :
    ∏ r ∈ s, r ^ x.factorization r = x := by
  conv_rhs => rw [← Nat.prod_factorization_pow_eq_self hx]
  exact (Finsupp.prod_of_support_subset _ (by rwa [Nat.support_factorization])
    (fun p k => p ^ k) (fun _ _ => pow_zero _)).symm

lemma eps_pow (h : Hyp ε ℓ n) (r k : ℕ) : ε (r ^ k) = ε r ^ k := by
  induction k with
  | zero => simp [h.ε_one]
  | succ k ih => rw [pow_succ, h.ε_mul, ih, pow_succ]

lemma eps_prod (h : Hyp ε ℓ n) (s : Finset ℕ) (e : ℕ → ℕ) :
    ε (∏ r ∈ s, r ^ e r) = ∏ r ∈ s, ε r ^ e r := by
  induction s using Finset.induction_on with
  | empty => simp [h.ε_one]
  | insert a s ha ih => rw [prod_insert ha, prod_insert ha, h.ε_mul, eps_pow h, ih]

lemma ell_one (h : Hyp ε ℓ n) : ℓ 1 = 0 := by
  have := h.ℓ_mul 1 1 one_pos one_pos
  rw [mul_one] at this
  linear_combination -this

lemma ell_pow (h : Hyp ε ℓ n) {r : ℕ} (hr : 0 < r) (k : ℕ) : ℓ (r ^ k) = k * ℓ r := by
  induction k with
  | zero => simp [ell_one h]
  | succ k ih =>
    rw [pow_succ, h.ℓ_mul _ _ (pow_pos hr k) hr, ih]
    push_cast; ring

lemma ell_prod (h : Hyp ε ℓ n) (s : Finset ℕ) (hs : ∀ r ∈ s, 0 < r) (e : ℕ → ℕ) :
    ℓ (∏ r ∈ s, r ^ e r) = ∑ r ∈ s, (e r : R) * ℓ r := by
  induction s using Finset.induction_on with
  | empty => simp [ell_one h]
  | insert a s ha ih =>
    have ha0 : 0 < a := hs a (mem_insert_self a s)
    have hs' : ∀ r ∈ s, 0 < r := fun r hr => hs r (mem_insert_of_mem hr)
    rw [prod_insert ha, sum_insert ha, h.ℓ_mul _ _ (pow_pos ha0 _)
      (prod_pos fun r hr => pow_pos (hs' r hr) _), ell_pow h ha0, ih hs']

lemma eps_div (h : Hyp ε ℓ n) {d : ℕ} (hd : d ∈ n.divisors) :
    ε d = ∏ r ∈ n.primeFactors, ε r ^ d.factorization r := by
  have hd0 : d ≠ 0 := Nat.ne_of_gt (Nat.pos_of_mem_divisors hd)
  conv_lhs => rw [← rep hd0 (Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd) h.n_pos.ne')]
  exact eps_prod h _ _

lemma ell_div (h : Hyp ε ℓ n) {d : ℕ} (hd0 : d ≠ 0) (hs : d.primeFactors ⊆ n.primeFactors) :
    ℓ d = ∑ r ∈ n.primeFactors, (d.factorization r : R) * ℓ r := by
  conv_lhs => rw [← rep hd0 hs]
  exact ell_prod h _ (fun r hr => (Nat.prime_of_mem_primeFactors hr).pos) _

lemma lin (h : Hyp ε ℓ n) {d : ℕ} (hd : d ∈ n.divisors) :
    ℓ n - 2 * ℓ d = ∑ r ∈ n.primeFactors,
      (((n.factorization r : ℤ) - 2 * d.factorization r : ℤ) : R) * ℓ r := by
  have hd0 : d ≠ 0 := Nat.ne_of_gt (Nat.pos_of_mem_divisors hd)
  rw [ell_div h h.n_pos.ne' subset_rfl,
    ell_div h hd0 (Nat.primeFactors_mono (Nat.dvd_of_mem_divisors hd) h.n_pos.ne'),
    mul_sum, ← sum_sub_distrib]
  refine sum_congr rfl fun r _ => ?_
  push_cast; ring

lemma Msum (h : Hyp ε ℓ n) (w : ℕ → ℕ) :
    ∑ d ∈ n.divisors, ∏ r ∈ n.primeFactors,
      (ε r ^ d.factorization r * ((n.factorization r : ℤ) - 2 * d.factorization r) ^ w r)
      = ∏ r ∈ n.primeFactors, sig (w r) (ε r) (n.factorization r) :=
  key (fun r j => ε r ^ j * ((n.factorization r : ℤ) - 2 * j) ^ w r) n h.n_pos.ne'

lemma prod_pow_single {s : Finset ℕ} {p : ℕ} (hp : p ∈ s) (y : ℕ → ℤ) :
    ∏ r ∈ s, y r ^ (if r = p then 1 else 0) = y p := by
  rw [prod_eq_single p (fun b _ hb => by simp [hb]) (fun h => absurd hp h)]
  simp

lemma T0_eq (h : Hyp ε ℓ n) : T0 ε n = ∏ r ∈ n.primeFactors, sig 0 (ε r) (n.factorization r) := by
  rw [← Msum h (fun _ => 0)]
  unfold T0
  refine sum_congr rfl fun d hd => ?_
  simp [eps_div h hd]

lemma fact_prod {t : Finset ℕ} (ht : ∀ r ∈ t, r.Prime) (e : ℕ → ℕ) (q : ℕ) :
    (∏ r ∈ t, r ^ e r).factorization q = if q ∈ t then e q else 0 := by
  rw [Nat.factorization_prod (fun r hr => pow_ne_zero _ (ht r hr).ne_zero), Finsupp.finsetSum_apply,
    sum_congr rfl fun r hr => by rw [(ht r hr).factorization_pow, Finsupp.single_apply]]
  simp only [sum_ite_eq']

/-- For `S ⊆ primeFactors n`, `n_S = ∏_{r ∣ n, r ∉ S} r ^ v_r(n)`. -/
lemma strip_eq {S : Finset ℕ} (hn : n ≠ 0) (hS : S ⊆ n.primeFactors) :
    strip n S = ∏ r ∈ n.primeFactors \ S, r ^ n.factorization r := by
  have hP : 0 < ∏ p ∈ S, p ^ n.factorization p :=
    prod_pos fun p hp => pow_pos (Nat.prime_of_mem_primeFactors (hS hp)).pos _
  unfold strip
  apply Nat.div_eq_of_eq_mul_left hP
  rw [prod_sdiff hS, rep hn (subset_refl _)]

lemma strip_fact {S : Finset ℕ} (hn : n ≠ 0) (hS : S ⊆ n.primeFactors) (q : ℕ) :
    (strip n S).factorization q = if q ∈ n.primeFactors \ S then n.factorization q else 0 := by
  rw [strip_eq hn hS, fact_prod (fun r hr => Nat.prime_of_mem_primeFactors (mem_sdiff.mp hr).1)]

lemma strip_primeFactors {S : Finset ℕ} (hn : n ≠ 0) (hS : S ⊆ n.primeFactors) :
    (strip n S).primeFactors = n.primeFactors \ S := by
  ext q
  rw [← Nat.support_factorization, Finsupp.mem_support_iff, strip_fact hn hS]
  by_cases hq : q ∈ n.primeFactors \ S
  · simp only [hq, if_true, iff_true]
    rw [← Finsupp.mem_support_iff, Nat.support_factorization]
    exact (mem_sdiff.mp hq).1
  · simp [hq]

lemma strip_ne_zero {S : Finset ℕ} (hn : n ≠ 0) (hS : S ⊆ n.primeFactors) : strip n S ≠ 0 := by
  rw [strip_eq hn hS]
  exact (prod_pos fun r hr =>
    pow_pos (Nat.prime_of_mem_primeFactors (mem_sdiff.mp hr).1).pos _).ne'

lemma strip_dvd {S : Finset ℕ} (hn : n ≠ 0) (hS : S ⊆ n.primeFactors) : strip n S ∣ n := by
  unfold strip
  exact Nat.div_dvd_of_dvd (prod_dvd_prod_of_subset _ _ _ hS |>.trans
    (by rw [rep hn (subset_refl _)]))

lemma Hyp.strip (h : Hyp ε ℓ n) {S : Finset ℕ} (hS : S ⊆ n.primeFactors) :
    Hyp ε ℓ (strip n S) where
  n_pos := Nat.pos_of_ne_zero (strip_ne_zero h.n_pos.ne' hS)
  ε_one := h.ε_one
  ε_mul := h.ε_mul
  ε_sign := fun p hp hpm => h.ε_sign p hp (hpm.trans (strip_dvd h.n_pos.ne' hS))
  ℓ_mul := h.ℓ_mul

lemma T0_strip (h : Hyp ε ℓ n) {S : Finset ℕ} (hS : S ⊆ n.primeFactors) :
    T0 ε (strip n S) = ∏ r ∈ n.primeFactors \ S, sig 0 (ε r) (n.factorization r) := by
  rw [T0_eq (h.strip hS), strip_primeFactors h.n_pos.ne' hS]
  refine prod_congr rfl fun r hr => ?_
  rw [strip_fact h.n_pos.ne' hS, if_pos hr]

lemma split (h : Hyp ε ℓ n) {S : Finset ℕ} (hS : S ⊆ n.primeFactors) (w : ℕ → ℕ)
    (hw : ∀ r ∈ n.primeFactors, r ∉ S → w r = 0) :
    ∏ r ∈ n.primeFactors, sig (w r) (ε r) (n.factorization r)
      = (∏ r ∈ S, sig (w r) (ε r) (n.factorization r)) * T0 ε (strip n S) := by
  rw [← prod_sdiff hS, mul_comm, T0_strip h hS]
  congr 1
  refine prod_congr rfl fun r hr => ?_
  rw [hw r (mem_sdiff.mp hr).1 (mem_sdiff.mp hr).2]

/-! ### Local factors -/

lemma sign_of_mem (h : Hyp ε ℓ n) {r : ℕ} (hr : r ∈ n.primeFactors) : ε r = 1 ∨ ε r = -1 :=
  h.ε_sign r (Nat.prime_of_mem_primeFactors hr) (Nat.dvd_of_mem_primeFactors hr)

lemma mem_I {r : ℕ} : r ∈ I ε n ↔ r ∈ n.primeFactors ∧ ε r = -1 ∧ Odd (n.factorization r) :=
  mem_filter

lemma I_subset : I ε n ⊆ n.primeFactors := filter_subset _ _

lemma L0_zero (h : Hyp ε ℓ n) {r : ℕ} (hr : r ∈ n.primeFactors) :
    sig 0 (ε r) (n.factorization r) = 0 ↔ r ∈ I ε n := by
  rw [mem_I]
  rcases sign_of_mem h hr with he | he <;> rw [he]
  · rw [sig_zero_one]; constructor
    · intro h0; omega
    · rintro ⟨-, h1, -⟩; omega
  · rw [sig_zero_neg]
    by_cases hv : Even (n.factorization r)
    · simp [hv]
    · simp [hv, hr, Nat.not_even_iff_odd.mp hv]

lemma L0_val (h : Hyp ε ℓ n) {r : ℕ} (hr : r ∈ n.primeFactors) (hrI : r ∉ I ε n) :
    sig 0 (ε r) (n.factorization r) = if ε r = 1 then (n.factorization r : ℤ) + 1 else 1 := by
  rw [mem_I] at hrI
  rcases sign_of_mem h hr with he | he <;> rw [he]
  · rw [sig_zero_one, if_pos rfl]
  · have hv : Even (n.factorization r) := by
      by_contra hv
      exact hrI ⟨hr, he, Nat.not_even_iff_odd.mp hv⟩
    rw [sig_zero_neg, if_pos hv]
    norm_num

lemma L1 (h : Hyp ε ℓ n) {r : ℕ} (hr : r ∈ n.primeFactors) (hrI : r ∉ I ε n) :
    sig 1 (ε r) (n.factorization r) = 0 := by
  rw [mem_I] at hrI
  rcases sign_of_mem h hr with he | he
  · exact sig_eq_zero (sign_of_mem h hr) (by rw [he]; norm_num)
  · have hv : Even (n.factorization r) := by
      by_contra hv
      exact hrI ⟨hr, he, Nat.not_even_iff_odd.mp hv⟩
    exact sig_eq_zero (sign_of_mem h hr) (by rw [he, hv.neg_one_pow]; norm_num)

lemma L1I {r : ℕ} (hrI : r ∈ I ε n) :
    sig 1 (ε r) (n.factorization r) = n.factorization r + 1 := by
  obtain ⟨-, he, hv⟩ := mem_I.mp hrI
  rw [he, sig_one_neg_odd hv]

lemma L2I {r : ℕ} (hrI : r ∈ I ε n) : sig 2 (ε r) (n.factorization r) = 0 := by
  obtain ⟨-, he, hv⟩ := mem_I.mp hrI
  exact sig_eq_zero (Or.inr he) (by rw [he, hv.neg_one_pow]; norm_num)

/-! ### Expansion of `T_1` and `T_2` -/

lemma T1_eq (h : Hyp ε ℓ n) :
    T ε ℓ 1 n = ∑ p ∈ n.primeFactors, ℓ p *
      ((∏ r ∈ n.primeFactors, sig (if r = p then 1 else 0) (ε r) (n.factorization r) : ℤ) : R) := by
  unfold T
  simp only [pow_one]
  rw [sum_congr rfl fun d hd => by rw [lin h hd, mul_sum], sum_comm]
  refine sum_congr rfl fun p hp => ?_
  rw [← Msum h (fun r => if r = p then 1 else 0), Int.cast_sum, mul_sum]
  refine sum_congr rfl fun d hd => ?_
  rw [prod_mul_distrib, prod_pow_single hp, ← eps_div h hd]
  push_cast; ring

lemma T2_eq (h : Hyp ε ℓ n) :
    T ε ℓ 2 n = ∑ p ∈ n.primeFactors, ∑ q ∈ n.primeFactors, ℓ p * ℓ q *
      ((∏ r ∈ n.primeFactors, sig ((if r = p then 1 else 0) + (if r = q then 1 else 0))
        (ε r) (n.factorization r) : ℤ) : R) := by
  unfold T
  have e1 : ∀ d ∈ n.divisors, (ε d : R) * (ℓ n - 2 * ℓ d) ^ 2 = ∑ p ∈ n.primeFactors,
      ∑ q ∈ n.primeFactors, (ε d : R) *
        ((((n.factorization p : ℤ) - 2 * d.factorization p : ℤ) : R) * ℓ p *
          ((((n.factorization q : ℤ) - 2 * d.factorization q : ℤ) : R) * ℓ q)) := by
    intro d hd
    rw [lin h hd, sq, sum_mul_sum, mul_sum]
    simp_rw [mul_sum]
  rw [sum_congr rfl e1, sum_comm]
  refine sum_congr rfl fun p hp => ?_
  rw [sum_comm]
  refine sum_congr rfl fun q hq => ?_
  rw [← Msum h (fun r => (if r = p then 1 else 0) + (if r = q then 1 else 0)), Int.cast_sum,
    mul_sum]
  refine sum_congr rfl fun d hd => ?_
  simp only [pow_add, prod_mul_distrib]
  rw [prod_pow_single hp, prod_pow_single hq, ← eps_div h hd]
  push_cast; ring

/-- The `(p, q)` coefficient of `T_2`. -/
lemma F_zero (h : Hyp ε ℓ n) {p q : ℕ} (hp : p ∈ n.primeFactors) (hq : q ∈ n.primeFactors)
    (H : ¬ ((p = q ∧ I ε n = ∅) ∨ (p ≠ q ∧ I ε n = {p, q}))) :
    ∏ r ∈ n.primeFactors, sig ((if r = p then 1 else 0) + (if r = q then 1 else 0))
      (ε r) (n.factorization r) = 0 := by
  by_cases hpq : p = q
  · subst hpq
    have hne : I ε n ≠ ∅ := fun e => H (Or.inl ⟨rfl, e⟩)
    obtain ⟨r, hr⟩ := ne_empty_iff_nonempty.mp hne
    by_cases hrp : r = p
    · subst hrp
      exact prod_eq_zero hp (by simpa using L2I hr)
    · refine prod_eq_zero (I_subset hr) ?_
      simpa [hrp] using (L0_zero h (I_subset hr)).mpr hr
  · by_cases hpI : p ∈ I ε n
    swap
    · exact prod_eq_zero hp (by simpa [hpq] using L1 h hp hpI)
    by_cases hqI : q ∈ I ε n
    swap
    · exact prod_eq_zero hq (by simpa [Ne.symm hpq] using L1 h hq hqI)
    have hne : I ε n ≠ {p, q} := fun e => H (Or.inr ⟨hpq, e⟩)
    obtain ⟨r, hr, hrp, hrq⟩ : ∃ r ∈ I ε n, r ≠ p ∧ r ≠ q := by
      by_contra hc
      push_neg at hc
      apply hne
      ext x
      simp only [mem_insert, mem_singleton]
      constructor
      · intro hx
        by_cases hxp : x = p
        · exact Or.inl hxp
        · exact Or.inr (hc x hx hxp)
      · rintro (rfl | rfl) <;> assumption
    refine prod_eq_zero (I_subset hr) ?_
    simpa [hrp, hrq] using (L0_zero h (I_subset hr)).mpr hr

lemma F_diag (h : Hyp ε ℓ n) {p : ℕ} (hp : p ∈ n.primeFactors) :
    ∏ r ∈ n.primeFactors, sig ((if r = p then 1 else 0) + (if r = p then 1 else 0))
      (ε r) (n.factorization r) = c ε n p * T0 ε (strip n {p}) := by
  rw [split h (singleton_subset_iff.mpr hp) _ (fun r _ hr => by
    simp [show r ≠ p from fun e => hr (mem_singleton.mpr e)])]
  simp [c, sig]

lemma F_off (h : Hyp ε ℓ n) {p q : ℕ} (hpq : p ≠ q) (hp : p ∈ n.primeFactors)
    (hq : q ∈ n.primeFactors) :
    ∏ r ∈ n.primeFactors, sig ((if r = p then 1 else 0) + (if r = q then 1 else 0))
      (ε r) (n.factorization r)
      = sig 1 (ε p) (n.factorization p) * sig 1 (ε q) (n.factorization q)
        * T0 ε (strip n {p, q}) := by
  have hS : ({p, q} : Finset ℕ) ⊆ n.primeFactors := by
    intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact hp
    · rw [mem_singleton.mp hx]; exact hq
  rw [split h hS _ (fun r _ hr => by
    have h1 : r ≠ p := fun e => hr (by rw [e]; exact mem_insert_self _ _)
    have h2 : r ≠ q := fun e => hr (by rw [e]; exact mem_insert_of_mem (mem_singleton_self _))
    simp [h1, h2]), prod_pair hpq]
  simp [hpq, Ne.symm hpq]

/-! ### Lemma T' -/

theorem T_zero_eq (h : Hyp ε ℓ n) : T ε ℓ 0 n = (T0 ε n : R) := by
  simp [T, T0]

/-- (a) -/
theorem a_ne_zero_iff (h : Hyp ε ℓ n) : T0 ε n ≠ 0 ↔ I ε n = ∅ := by
  rw [T0_eq h, prod_ne_zero_iff]
  constructor
  · intro H
    rw [eq_empty_iff_forall_notMem]
    intro r hr
    exact H r (I_subset hr) ((L0_zero h (I_subset hr)).mpr hr)
  · intro H r hr h0
    have := (L0_zero h hr).mp h0
    rw [H] at this
    exact absurd this (notMem_empty r)

/-- (a) -/
theorem a_value (h : Hyp ε ℓ n) (hI : I ε n = ∅) :
    T0 ε n = ∏ p ∈ n.primeFactors.filter (fun p => ε p = 1), ((n.factorization p : ℤ) + 1) := by
  rw [T0_eq h, prod_filter]
  refine prod_congr rfl fun r hr => ?_
  exact L0_val h hr (by rw [hI]; exact notMem_empty r)

/-- (b), case `I(n) = {p}` -/
theorem b_single (h : Hyp ε ℓ n) {p : ℕ} (hI : I ε n = {p}) :
    T ε ℓ 1 n = ((n.factorization p : R) + 1) * (T0 ε (strip n {p}) : R) * ℓ p := by
  have hpI : p ∈ I ε n := by rw [hI]; exact mem_singleton_self p
  have hp := I_subset hpI
  rw [T1_eq h, sum_eq_single p]
  · rw [split h (singleton_subset_iff.mpr hp) _ (fun r _ hr => by
      simp [show r ≠ p from fun e => hr (mem_singleton.mpr e)]), prod_singleton, if_pos rfl,
      L1I hpI]
    push_cast; ring
  · intro b hb hbp
    have hbI : b ∉ I ε n := by rw [hI]; simpa using hbp
    rw [prod_eq_zero hb (by simpa [hbp] using L1 h hb hbI)]
    simp
  · intro hp'; exact absurd hp hp'

/-- (b), case `#I(n) ≠ 1` -/
theorem b_zero (h : Hyp ε ℓ n) (hI : (I ε n).card ≠ 1) : T ε ℓ 1 n = 0 := by
  rw [T1_eq h]
  refine sum_eq_zero fun p hp => ?_
  suffices H : ∏ r ∈ n.primeFactors, sig (if r = p then 1 else 0) (ε r) (n.factorization r) = 0 by
    rw [H]; simp
  by_cases hpI : p ∈ I ε n
  · obtain ⟨r, hr, hrp⟩ : ∃ r ∈ I ε n, r ≠ p := by
      by_contra hc
      push_neg at hc
      exact hI (card_eq_one.mpr ⟨p, eq_singleton_iff_unique_mem.mpr ⟨hpI, hc⟩⟩)
    refine prod_eq_zero (I_subset hr) ?_
    simpa [hrp] using (L0_zero h (I_subset hr)).mpr hr
  · exact prod_eq_zero hp (by simpa using L1 h hp hpI)

/-- (c), case `I(n) = {p, q}`, `p ≠ q` -/
theorem c_pair (h : Hyp ε ℓ n) {p q : ℕ} (hpq : p ≠ q) (hI : I ε n = {p, q}) :
    T ε ℓ 2 n = 2 * ((n.factorization p : R) + 1) * ((n.factorization q : R) + 1)
      * (T0 ε (strip n {p, q}) : R) * ℓ p * ℓ q := by
  have hpI : p ∈ I ε n := by rw [hI]; exact mem_insert_self _ _
  have hqI : q ∈ I ε n := by rw [hI]; exact mem_insert_of_mem (mem_singleton_self _)
  have hp := I_subset hpI
  have hq := I_subset hqI
  have hS : ({p, q} : Finset ℕ) ⊆ n.primeFactors := by rw [← hI]; exact I_subset
  have hne : I ε n ≠ ∅ := ne_empty_of_mem hpI
  rw [T2_eq h, ← sum_subset hS]
  · rw [sum_pair hpq, sum_eq_single q, sum_eq_single p, F_off h hpq hp hq,
      F_off h (Ne.symm hpq) hq hp, pair_comm q p, L1I hpI, L1I hqI]
    · push_cast; ring
    · intro b hb hbp
      rw [F_zero h hq hb ?_]
      · simp
      · rintro (⟨-, e⟩ | ⟨-, e⟩)
        · exact hne e
        · have : p ∈ ({q, b} : Finset ℕ) := by rw [← e]; exact hpI
          simp [hpq, Ne.symm hbp] at this
    · intro hp'; exact absurd hp hp'
    · intro b hb hbq
      rw [F_zero h hp hb ?_]
      · simp
      · rintro (⟨-, e⟩ | ⟨-, e⟩)
        · exact hne e
        · have : q ∈ ({p, b} : Finset ℕ) := by rw [← e]; exact hqI
          simp [Ne.symm hpq, Ne.symm hbq] at this
    · intro hq'; exact absurd hq hq'
  · intro a ha haS
    refine sum_eq_zero fun b hb => ?_
    rw [F_zero h ha hb ?_]
    · simp
    · rintro (⟨-, e⟩ | ⟨-, e⟩)
      · exact hne e
      · have : a ∈ I ε n := by rw [e]; exact mem_insert_self _ _
        rw [hI] at this
        exact haS this

/-- (c), case `I(n) = ∅` -/
theorem c_empty (h : Hyp ε ℓ n) (hI : I ε n = ∅) :
    T ε ℓ 2 n = ∑ p ∈ n.primeFactors, (c ε n p : R) * (T0 ε (strip n {p}) : R) * ℓ p ^ 2 := by
  rw [T2_eq h]
  refine sum_congr rfl fun p hp => ?_
  rw [sum_eq_single p, F_diag h hp]
  · push_cast; ring
  · intro b hb hbp
    rw [F_zero h hp hb ?_]
    · simp
    · rintro (⟨e, -⟩ | ⟨-, e⟩)
      · exact hbp e.symm
      · rw [hI] at e
        exact (insert_nonempty _ _).ne_empty e.symm
  · intro hp'; exact absurd hp hp'

/-- (c), case `#I(n) = 1` or `#I(n) ≥ 3` -/
theorem c_zero (h : Hyp ε ℓ n) (hI : (I ε n).card = 1 ∨ 3 ≤ (I ε n).card) :
    T ε ℓ 2 n = 0 := by
  rw [T2_eq h]
  refine sum_eq_zero fun p hp => sum_eq_zero fun q hq => ?_
  rw [F_zero h hp hq ?_]
  · simp
  · rintro (⟨-, e⟩ | ⟨hpq, e⟩)
    · rw [e] at hI; simp at hI
    · rw [e, card_pair hpq] at hI; omega

/-- The lemma as stated: `R = ℝ`, `ℓ = Real.log`. -/
example (ε : ℕ → ℤ) (n : ℕ) (hn : 0 < n) (h1 : ε 1 = 1) (hm : ∀ a b, ε (a * b) = ε a * ε b)
    (hs : ∀ p, p.Prime → p ∣ n → ε p = 1 ∨ ε p = -1) :
    Hyp ε (fun m : ℕ => Real.log m) n where
  n_pos := hn
  ε_one := h1
  ε_mul := hm
  ε_sign := hs
  ℓ_mul := fun a b ha hb => by
    have ha' : (a : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
    have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast hb.ne'
    simp [Nat.cast_mul, Real.log_mul ha' hb']


/-! ### Part (d3) -/

/-- Parity content of (d): with `b = sg * n * N` (`sg = -1`: case `-`; `sg = 1`: case `+`),
`(n / |D|) = -sg`, i.e. `ε(n) = (-1)^{#I(n)}` equals `+1` in the case `-` and `-1` in the case `+`. -/
theorem d_parity {D : ℤ} (hD : D < 0) (hD4 : D % 4 = 1) {N n m : ℕ} {x y sg : ℤ}
    (hsg : sg = 1 ∨ sg = -1)
    (hN : jacobiSym (N : ℤ) D.natAbs = -1) (hn : Int.gcd (n : ℤ) D.natAbs = 1)
    (ha : 4 * ((m : ℤ) * D.natAbs + sg * n * N) = (2 * x + y) ^ 2 - D * y ^ 2) :
    jacobiSym (n : ℤ) D.natAbs = -sg := by
  obtain ⟨b, hb⟩ : ∃ b : ℕ, D.natAbs = b := ⟨_, rfl⟩
  have hbD : (b : ℤ) = -D := by rw [← hb, Int.natCast_natAbs, abs_of_neg hD]
  rw [hb] at hN hn ha ⊢
  have hb4 : b % 4 = 3 := by omega
  have hb0 : b ≠ 0 := by omega
  have hbodd : Odd b := Nat.odd_iff.mpr (by omega)
  have hsgJ : jacobiSym sg b = sg := by
    rcases hsg with rfl | rfl
    · exact jacobiSym.one_left b
    · rw [jacobiSym.at_neg_one hbodd, ZMod.χ₄_nat_three_mod_four hb4]
  have hsq : jacobiSym ((2 * x + y) ^ 2 - D * y ^ 2) b = jacobiSym ((2 * x + y) ^ 2) b := by
    apply jacobiSym.mod_left'
    have e : (2 * x + y) ^ 2 - D * y ^ 2 = (2 * x + y) ^ 2 + b * y ^ 2 := by rw [hbD]; ring
    rw [e, Int.add_mul_emod_self_left]
  have hlhs : jacobiSym (4 * ((m : ℤ) * b + sg * n * N)) b
      = jacobiSym sg b * jacobiSym (n : ℤ) b * jacobiSym (N : ℤ) b := by
    rw [jacobiSym.mul_left, jacobiSym.at_four hbodd, one_mul]
    have h2 : jacobiSym ((m : ℤ) * b + sg * n * N) b = jacobiSym (sg * n * N) b := by
      apply jacobiSym.mod_left'
      have e : (m : ℤ) * b + sg * n * N = sg * n * N + b * m := by ring
      rw [e, Int.add_mul_emod_self_left]
    rw [h2, jacobiSym.mul_left, jacobiSym.mul_left]
  have hJn := jacobiSym.eq_one_or_neg_one hn
  have hne : jacobiSym (4 * ((m : ℤ) * b + sg * n * N)) b ≠ 0 := by
    rw [hlhs, hsgJ, hN]
    rcases hJn with h | h <;> rcases hsg with rfl | rfl <;> rw [h] <;> decide
  have hgcd : Int.gcd (2 * x + y) b = 1 := by
    by_contra h
    apply hne
    have h0 : jacobiSym (2 * x + y) b = 0 := jacobiSym.eq_zero_iff.mpr ⟨hb0, h⟩
    rw [ha, hsq]
    simp [jacobiSym.pow_left, h0]
  have h1 : jacobiSym (4 * ((m : ℤ) * b + sg * n * N)) b = 1 := by
    rw [ha, hsq, jacobiSym.sq_one' hgcd]
  rw [hlhs, hsgJ, hN] at h1
  rcases hJn with h | h <;> rcases hsg with rfl | rfl <;> rw [h] at h1 ⊢ <;> simp_all

end LemmaT

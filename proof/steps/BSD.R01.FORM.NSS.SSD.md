# BSD.R01.FORM.NSS.SSD — Supersingular p, E a quadratic twist of a semistable curve (case (D))

Method: citation of [bstw2024, Theorem 1.5] (twist clause, with the twists of
[bstw2024, Theorem 1.3]), the reading of the twist clause being settled from its proof
[bstw2024, Corollary J.2] and from the authors' own use of it [bstw2024, Theorem J.12 and
Theorem 1.7]. Source text read: arXiv:2409.01350v2 (HTML), Section 1.1.1 (Conjecture 1.2,
Theorems 1.3, 1.5, 1.6, 1.7), condition (1.7) in Section 1.2.1, Appendix J (Theorem J.1,
Corollary J.2 with proof, Section J.3, Theorem J.12 with proof).

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM that is not semistable, of conductor N,
with r = r_an(E) = ord_{s=1} L(E,s) <= 1, and let p be an odd prime of good reduction for E;
a_p = p + 1 - #E~(F_p). Assume:

- E[p] is an irreducible G_Q-module;
- p is supersingular for E (p | a_p(E));
- (D): there are a semistable elliptic curve E_0/Q of conductor N_0 such that p is a prime of
  good supersingular reduction for E_0, with a_3(E_0) = 0 if p = 3, and a quadratic field K/Q
  whose discriminant D_K is prime to N_0 p and divisible only by primes of good ordinary
  reduction for E_0, such that E is isomorphic over Q to the quadratic twist E_0 (x) chi_K.

Then

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),

with Omega_E the Neron period, Reg(E/Q) the Neron-Tate regulator, c_l = [E(Q_l) : E_0(Q_l)]
the Tamagawa numbers (c_l = 1 for l not dividing N).

Of the hypotheses, "non-CM", "not semistable" and "p supersingular for E" are not used in the
proof (they hold automatically under (D) or only place the leaf in its parent's partition);
"E[p] irreducible" is used only to see that p does not divide #E(Q)_tors (Step 4).

## Ledger steps used

- BSD.R01.RANK (PROVEN): for E/Q with r_an(E) <= 1, rank E(Q) = r_an(E) and Sha(E/Q) is
  finite. Used only so that #Sha(E/Q) in the leaf's formula is a finite number, equal in its
  p-part to #Sha(E/Q)[p^infty].

No computation is used.

## Cited results (exact locators; arXiv:2409.01350v2, HTML, read for this attempt)

- **[B1.2]** [bstw2024, Conjecture 1.2] (Kobayashi's signed main conjecture) is stated for
  E/Q of conductor N and "p not dividing 2N a supersingular prime", with (1.7) if p = 3.
- **[B(1.7)]** [bstw2024, condition (1.7)] (Section 1.2.1): in the supersingular case
  a_p(E) := p + 1 - #E(F_p) = 0; the text adds that this is automatic for p >= 5.
- **[B1.3]** [bstw2024, Theorem 1.3]: Let E/Q be a semistable elliptic curve and p > 2 a
  supersingular prime; if p = 3 suppose (1.7). Then Conjecture 1.2 holds for both signs.
  "Moreover, the same holds for any quadratic twist E^K := E (x) chi_K for chi_K the character
  associated to a quadratic field extension K/Q with discriminant coprime to Np and divisible
  only by primes of ordinary reduction for E."
- **[B1.5]** [bstw2024, Theorem 1.5]: Let E/Q be a semistable elliptic curve and p > 2 a
  supersingular prime; if p = 3 suppose (1.7). If ord_{s=1} L(s, E/Q) = r <= 1, then the
  p-part of the BSD formula is true, i.e.
    | L^(r)(1, E/Q) / (Omega_E R(E/Q)) |_p^{-1} = | #Sha(E/Q) prod_{q | N} c_q(E/Q) |_p^{-1}
  for Omega_E the Neron period and R(E/Q) the regulator. "Moreover, the same holds for any
  quadratic twist E^K as in Theorem 1.3."
- **[BJ.2]** [bstw2024, Corollary J.2] (Appendix J.1.2; this is the general form of
  Theorem 1.5, for newforms): g in S_2(Gamma_0(N)) a newform with N square-free, Hecke field F
  of degree d, A_g an associated GL_2-type abelian variety, p not dividing 2N with
  a_p(g) = 0. If ord_{s=1} L(s,g) = r <= 1, then rank A_g(Q) = rd, Sha(A_g)[p^infty] is finite
  and | L^(rd)(1,A_g) / (d! Omega_{A_g} R(A_g)) |_p^{-1} = | #Sha(A_g)[p^infty]
  prod_{l | N} c_l(A_g) |_p^{-1}. "Moreover, the same holds for g (x) chi_K for quadratic field
  extensions K/Q with discriminant coprime to Np." Proof (as printed): by Theorem J.1
  (Kobayashi's main conjecture, proved in J.3 for g and, by "the same argument", for
  g_K = g (x) chi_K, D_K prime to Np) and Corollary I.16, Kato's main conjecture holds; for
  r = 0 it implies the p-part of BSD (Kato, Section 14.20 of his Asterisque paper); for r = 1
  rank and finiteness of Sha[p^infty] come from Gross-Zagier-Kolyvagin and the formula from
  Kato's main conjecture with Kobayashi's p-adic Gross-Zagier formula.
- **[BJ.12]** [bstw2024, Theorem J.12] and [bstw2024, Theorem 1.7]: for E semistable, M > 1
  square-free with (M,N) = 1, E ordinary at the primes dividing M, and L(1, E^(M)) != 0 (plus
  further conditions), the full BSD formula with prod_{l not | infty} c_l(E^(M)) is proved
  for E^(M); in the proof of Theorem J.12 the p-part at odd primes of good supersingular
  reduction is "the content of ... Corollary J.2". The rank hypothesis there is only
  L(1, E^(M)) != 0, i.e. on the twist; nothing is assumed about L(1, E).

## Step 1. Reading of the twist clause of [B1.5]: the rank hypothesis is on the twist

The question recorded in the audit notes is whether, in "Moreover, the same holds for any
quadratic twist E^K as in Theorem 1.3", the hypothesis ord_{s=1} L(s, .) = r <= 1 is on the
semistable curve or on E^K. It is on E^K, and the Tamagawa product is the one of E^K:

(a) The proof [BJ.2] of the theorem is curve-by-curve: the input is Kato's main conjecture
for the newform in question (from Kobayashi's main conjecture, Theorem J.1, which in J.3 is
proved for g and, by the same argument, for g_K), and the deduction for r = 0 (Kato) and
r = 1 (Gross-Zagier-Kolyvagin and Kobayashi's p-adic Gross-Zagier formula) uses only the
order of vanishing at s = 1 of the L-function of that same form and its own arithmetic
invariants. Applied to g_K, the hypothesis is ord_{s=1} L(s, g_K) = r <= 1 and the
conclusion is the formula for A_{g_K}; the L-value, the rank, Sha and the Tamagawa numbers
of g itself never enter.

(b) The authors use the twist clause exactly in this reading: Theorem J.12 (and Theorem 1.7,
"based on Theorem 1.5") assumes only L(1, E^(M)) != 0 on the twist, and obtains the
supersingular odd p-part of the formula for E^(M), including prod_{l not | infty}
c_l(E^(M)) over all bad primes of the twist (among them the primes dividing M), from
Corollary J.2. With the other reading (rank hypothesis on E), that deduction would be
unjustified, as nothing is assumed on ord_{s=1} L(s,E) there.

So [B1.5], twist clause, says: for E_0 semistable of conductor N_0, p > 2 supersingular for
E_0, (1.7) if p = 3, and K/Q quadratic with D_K prime to N_0 p and divisible only by primes of
ordinary reduction for E_0: if ord_{s=1} L(s, E_0^K) = r <= 1, then
  | L^(r)(1, E_0^K) / (Omega_{E_0^K} R(E_0^K/Q)) |_p^{-1}
     = | #Sha(E_0^K/Q) prod_{q | cond(E_0^K)} c_q(E_0^K) |_p^{-1}.
Since c_q = 1 at primes of good reduction, the product may be taken over all primes q.

## Step 2. The hypotheses of [B1.5] (twist clause) hold for (E_0, p, K)

| hypothesis of [B1.5] / [B1.3] | where the leaf gives it |
|---|---|
| E_0/Q elliptic curve, semistable | (D): E_0 semistable of conductor N_0 |
| p > 2 | p odd (leaf) |
| p supersingular for E_0, p not dividing 2 N_0 ([B1.2] setting) | (D): p a prime of good supersingular reduction for E_0; p odd |
| if p = 3: (1.7) a_3(E_0) = 0 | (D): a_3(E_0) = 0 if p = 3 |
| K/Q quadratic, D_K coprime to N_0 p | (D) |
| D_K divisible only by primes of ordinary reduction for E_0 | (D): only by primes of good ordinary reduction for E_0 |
| ord_{s=1} L(s, E_0^K) = r <= 1 (on the twist, Step 1) | E is Q-isomorphic to E_0^K, so L(E,s) = L(E_0^K,s) and r = r_an(E) <= 1 (leaf) |

(For p >= 5, (1.7) a_p(E_0) = 0 holds anyway: p | a_p(E_0) and |a_p(E_0)| <= 2 sqrt(p) < p
by the Hasse bound. Condition (1.7) is only imposed in [B1.3], [B1.5] for p = 3, and the leaf
supplies it there.)

## Step 3. Transfer from E_0^K to E

E is isomorphic over Q to E_0^K = E_0 (x) chi_K (hypothesis (D)). An isomorphism over Q
preserves the L-function (hence r and L^(r)(.,1)), the Mordell-Weil group with its
Neron-Tate pairing (hence Reg), E(Q)_tors, Sha(./Q), the Neron model over Z (hence the
Neron period Omega, defined from a Neron differential, which is unique up to sign, and the
Tamagawa numbers c_l). So Step 1 and Step 2 give

  | L^(r)(E,1) / (Omega_E R(E/Q)) |_p^{-1} = | #Sha(E/Q) prod_l c_l |_p^{-1}.      (*)

Normalisations. Omega_E is the Neron period in both [B1.5] and the leaf. R(E/Q) is the
regulator of the Neron-Tate height pairing; if a different normalisation of the height (a
factor 2) is used in one of the two texts, the regulators differ by a factor 2^r, r <= 1,
which is a p-adic unit since p is odd. #Sha(E/Q) is finite by BSD.R01.RANK (r_an(E) <= 1),
so #Sha(E/Q) and #Sha(E/Q)[p^infty] have the same p-adic valuation, and the left-hand side of
(*) and of the leaf are nonzero: L^(r)(E,1) != 0 by the definition of r, Omega_E > 0, and
Reg(E/Q) != 0 since the Neron-Tate pairing is non-degenerate on E(Q)/E(Q)_tors (for r = 0,
Reg = 1). Also r! = 1 for r in {0, 1}.

## Step 4. The torsion factor

The formula in [B1.5] has no factor #E(Q)_tors^2; the leaf has it. It is a p-adic unit: if
p | #E(Q)_tors, then E(Q) has a point P of order p (Cauchy's theorem in the finite group
E(Q)_tors), and the line F_p P in E[p] is G_Q-stable (P is fixed by G_Q), contradicting the
irreducibility of E[p]. So ord_p #E(Q)_tors = 0.

## Step 5. Conclusion

Both sides of (*) are p-adic absolute values of nonzero quantities (Step 3), and the leaf's
ord_p is the p-adic valuation of the same quantities (the leaf, like [B1.5], presupposes that
L^(r)(E,1)/(Omega_E Reg(E/Q)) has a p-adic valuation; for r in {0,1} it is a nonzero rational
number, which is the setting of both statements). For such x, y the identity
|x|_p^{-1} = |y|_p^{-1} is ord_p x = ord_p y. With Step 3 (r! = 1, regulator normalisation)
and Step 4 (ord_p #E(Q)_tors^2 = 0), (*) becomes

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),

which is the leaf's statement. QED.

## Remarks

1. Consistency of (D) with the leaf. a_p(E) = chi_K(p) a_p(E_0) with chi_K(p) = +-1 since
   p does not divide D_K; so p is supersingular for E, and a_3(E) = 0 iff a_3(E_0) = 0. The
   primes dividing D_K are prime to N_0 and become additive for E (E acquires good reduction
   only over the ramified extension K_q), so E is not semistable; E is non-CM since E_0 is
   non-CM (twisting preserves the geometric endomorphism ring), and E_0 is non-CM because a
   CM curve over Q has integral j-invariant, hence potentially good reduction everywhere,
   which together with semistability would give good reduction everywhere, impossible over
   Q. These facts
   are not used in the proof.
2. Source status: bstw2024 is a preprint (arXiv:2409.01350v2, no journal reference). The
   twist clause of [B1.3] is the main conjecture input; [B1.5] is the BSD output, and this
   proof cites [B1.5] directly; [B1.3] enters only through the definition of the admissible
   twists ("E^K as in Theorem 1.3").
3. Review points: (i) the reading of Step 1 (rank hypothesis and Tamagawa product on the
   twist) rests on the proof of Corollary J.2 and on the authors' use in Theorem J.12 /
   Theorem 1.7, not on an explicit sentence of Theorem 1.5; (ii) Theorem J.1 and Corollary
   J.2 allow any D_K prime to Np, while [B1.3] and the leaf additionally require D_K to be
   divisible only by ordinary primes of E_0; the leaf is inside the narrower statement, so
   no extension is needed.

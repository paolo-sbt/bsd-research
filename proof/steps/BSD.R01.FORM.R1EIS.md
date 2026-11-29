# BSD.R01.FORM.R1EIS — Rank one, semistable, reducible E[p]

Changelog (attempt 2): Step 2, last paragraph, replaced: the rationality and non-vanishing of
L'(E,1)/(Omega_E Reg(E/Q)) is now taken from the PROVEN step BSD.R01.FORM.RAT1 (normalisations
checked) instead of being read off the cited ord_p statement; BSD.R01.FORM.RAT1 added to the
dependencies; a remark on period and height normalisations added. Nothing else changed.

Method: Iwasawa main conjectures (Eisenstein case). The leaf is deduced from the p-part of the
BSD formula at good Eisenstein primes proved by anticyclotomic and cyclotomic main conjectures at
Eisenstein primes: [kelleryin2024, Theorem 4.2.1] for every case, and, independently, the refereed
[cgs2025, Theorem D] for the subcase phi|G_p != 1, omega. Nothing new is proved here beyond the
matching of hypotheses and normalisations.

## Statement

**Theorem.** Let E/Q be a semistable elliptic curve with r_an(E) = 1 and let p be an odd prime of
good reduction for E such that E[p] is reducible as an F_p[G_Q]-module. Then L'(E,1)/(Omega_E
Reg(E/Q)) is a non-zero rational number and

ord_p( L'(E,1) / (Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ).

Since r = r_an(E) = 1, r! = 1 and L^(r)(E,1)/r! = L'(E,1), so this is exactly the leaf statement.

## Conventions

The ledger's classical normalisation: Omega_E =
int_{E(R)} |omega_E| with omega_E the invariant differential of a global minimal Weierstrass
model, i.e. a Neron differential; c_l(E) is the Tamagawa number at l; Reg(E/Q) the Neron-Tate
regulator of E(Q); r_an(E) = ord_{s=1} L(E,s), defined through the analytic continuation of
L(E,s) given by BSD.MOD. G_p is a decomposition group at p and omega: G_Q -> F_p^x the mod p
cyclotomic character.

## Hypotheses and dependencies

* Ledger: BSD.MOD (analytic continuation of L(E,s), so that r_an and L'(E,1) are defined);
  BSD.R01.RANK (for r_an(E) <= 1, Sha(E/Q) is finite), used only in Step 3;
  BSD.R01.FORM.RAT1 (PROVEN: for every E/Q with r_an(E) = 1, L'(E,1)/(Omega_E Reg(E/Q)) is a
  non-zero rational number), used only in Step 2.
* Semistability of E is not used: the cited theorems hold for every elliptic curve over Q.
* No computation.

## Cited results (K5: exact statements and all hypotheses)

**(KY) [kelleryin2024, Theorem 4.2.1]** (= Theorem C of its introduction; arXiv:2402.12781v2,
30 Oct 2024, Section 4.2, p. 42; read in the PDF of v2). Hypotheses, complete list: E/Q an elliptic
curve; p > 2 a prime of good reduction for E; E admits a cyclic p-isogeny with kernel C = F_p(phi)
for some character phi: G_Q -> F_p^x (the paper adds "equivalently, E[p] is reducible");
r_an(E) in {0,1}. Conclusion: the p-part of the BSD formula holds for E/Q, i.e.

ord_p( L*(E/Q,1) / (Omega_E Reg_{E/Q}) ) = ord_p( Tam(E/Q) #Sha(E/Q)[p^infty] / (#E(Q)_tors)^2 ),

where L*(E/Q,1) is the leading Taylor coefficient of L(E/Q,s) at s = 1.
No condition on the conductor, on phi|G_p, on E(Q)[p], or p >= 5. The imaginary quadratic field
K of Section 0.1 (Heegner field for N, D_K odd, D_K != -3, p = v vbar split) is an auxiliary
choice inside the proof, not a hypothesis on E. Omega_E is not defined in the parts of
[kelleryin2024] read; its proof (p. 42-43) is "[CGLS22, Theorem 5.3.1], where Theorem 4.2.2 of
op. cit. is replaced by Theorem 3.0.8 (IMC2)" of [kelleryin2024], plus the anticyclotomic control
theorem with torsion of its Appendix B, and it ends with the displayed analogue of
[cgls2022, (5.7)] with Omega_E and Omega_{E^K}. In [cgls2022, Theorem 5.3.1 and Theorem F]
Omega_E = int_{E(R)} |omega_E| is "the Neron period associated to the Neron differential
omega_E" (arXiv:2008.02571v2, introduction, read). So Omega_E in (KY) is the ledger's Omega_E.
Tam(E/Q) = prod_l c_l(E/Q). Status: preprint (v2, no journal reference listed on arXiv).

**(CGS) [cgs2025, Theorem D]** (arXiv:2303.04373v2, 15 Oct 2025, comments field: final version,
to appear in Math. Ann.; read in the PDF of v2, Section 1). Hypotheses ("E/Q and p > 2 as in
Theorem A"): E/Q an elliptic curve, p > 2 a prime of good reduction, p Eisenstein (E admits a
rational p-isogeny, E[p]^ss = F(phi) + F(psi), phi psi = omega) with phi|G_p != 1, omega; r in
{0,1} with ord_{s=1} L(E,s) = r. Conclusion:
ord_p( L^(r)(E,1) / (Reg(E/Q) Omega_E) ) = ord_p( #Sha(E/Q) prod_l c_l(E/Q) ),
with Omega_E = int_{E(R)} |omega_E| "the Neron period associated to the Neron differential".
Its proof (r = 1) is [cgls2022, Theorem 5.3.1] with the rank 0 case of Theorem D applied to E^K.

## Proof

**Step 1 (reducible E[p] gives a cyclic p-isogeny).** E[p] is a 2-dimensional F_p-vector space
with a continuous F_p-linear action of G_Q. Reducible means there is a G_Q-stable line C in E[p].
G_Q acts on C through a character phi: G_Q -> Aut(C) = F_p^x, so C = F_p(phi) as a G_Q-module.
C is a cyclic subgroup of order p of E(Qbar) stable under G_Q, hence defined over Q, and the
quotient E -> E/C is an isogeny over Q, cyclic of degree p, with kernel C = F_p(phi). So E
satisfies the isogeny hypothesis of (KY).

**Step 2 (apply (KY)).** p > 2 is a prime of good reduction, Step 1 gives the isogeny, and
r_an(E) = 1 is in {0,1}. All hypotheses of (KY) hold (semistability is not needed). Since
ord_{s=1} L(E,s) = 1, the leading Taylor coefficient is L*(E/Q,1) = L'(E,1) (non-zero), so (KY)
gives

ord_p( L'(E,1)/(Omega_E Reg(E/Q)) ) = ord_p( prod_l c_l(E) #Sha(E/Q)[p^infty] / #E(Q)_tors^2 ).

Rationality. The quotient L'(E,1)/(Omega_E Reg(E/Q)) is a non-zero rational number by the
PROVEN step BSD.R01.FORM.RAT1, whose statement is: for every elliptic curve E/Q with
r_an(E) = 1, L'(E,1)/(Omega_E Reg(E/Q)) is in Q^x. Its hypothesis r_an(E) = 1 holds here (no
semistability or condition on p is needed). Its normalisations
(bsd-research/proof/steps/BSD.R01.FORM.RAT1.md, Statement): Omega_E = int_{E(R)} |omega| for a
Neron differential omega, which is the ledger's Omega_E of the Conventions above; Reg(E/Q) the
regulator of the Neron-Tate height pairing on E(Q)/E(Q)_tors, and in rank one Reg = h(P_0) for a
generator P_0 modulo torsion, with the canonical height attached to the divisor class 2(O) in
the normalisation of [grosszagier1986, Ch. I, (4.1)-(4.3)]. The same statement records that any
other normalisation of the height or of Omega_E in use differs by a positive rational factor (a
power of 2, or [E(R):E(R)^0] in {1,2}). Hence, whichever of these normalisations the regulator in
(KY) uses: (i) the quotient is a non-zero rational number, so its ord_p is defined, and (ii) the
change of normalisation multiplies it by a power of 2 (and possibly by [E(R):E(R)^0] in {1,2}),
which is a p-adic unit since p is odd, so the value of ord_p, and the equality of Step 2, do not
depend on the choice. In particular the left-hand side of Step 2 is the ord_p of the ledger's
quotient.

**Step 3 (from Sha[p^infty] to Sha).** By BSD.R01.RANK, r_an(E) = 1 implies that Sha(E/Q) is
finite. A finite abelian group is the direct sum of its l-primary parts, so #Sha(E/Q) =
#Sha(E/Q)[p^infty] m with m prime to p, and ord_p #Sha(E/Q) = ord_p #Sha(E/Q)[p^infty].
Substituting in Step 2 gives the Theorem.

**Remark (refereed route for one subcase).** The condition "phi|G_p not in {1, omega}" does not
depend on the choice of the stable line C: the semisimplification of E[p] is F_p(phi) + F_p(psi)
with phi psi = det = omega (Weil pairing), and phi|G_p = 1 iff psi|G_p = omega. When it holds,
the Theorem also follows from (CGS) with r = 1, without (KY): (CGS) has no torsion term, and here
ord_p #E(Q)_tors = 0, because a point of order p in E(Q) spans a G_Q-stable line with trivial
action, so 1 is a Jordan-Hoelder factor of E[p], {phi, psi} = {1, omega}, and phi|G_p is 1 or
omega. Step 3 is used in the same way. In the complementary subcase phi|G_p in {1, omega} (which
includes every E with E(Q)[p] != 0) only (KY) is available.

## Points for the citation review

1. (KY) is a preprint (arXiv v2 of 30 Oct 2024, no journal reference). The review must decide
   whether it is acceptable as a cited source. Without it, the subcase phi|G_p in {1, omega}
   (which includes every E with E(Q)[p] != 0) is not
   covered by any refereed source found, and the leaf would be proved only in the subcase
   phi|G_p != 1, omega (by (CGS)).
2. The proof of (KY) in rank 1 uses the rank 0 formula for the auxiliary twist E^K (the
   right-hand side of its final display "vanishes by [CGLS22, Theorem 5.1.4], a result of
   Greenberg-Vatsal"), with the hypotheses of [GV00] removed by [cgs2025] and phi|G_p != 1, omega
   removed by [kelleryin2024, Theorem 3.0.10]. The rank 0 deduction in that generality is stated
   in one paragraph, not written out, in [kelleryin2024].
3. Omega_E is not defined in [kelleryin2024]; the identification with the Neron period rests on
   its proof being that of [cgls2022, Theorem 5.3.1], where it is defined.
4. Not used: Mazur's theorem restricting the primes p with E[p] reducible for semistable E (to
   p in {3, 5, 7} among odd p) was not checked against the source and is not needed, since (KY)
   has no restriction on p > 2.

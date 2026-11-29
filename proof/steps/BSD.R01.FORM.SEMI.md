# BSD.R01.FORM.SEMI — p-part of BSD at odd good primes, semistable E, r_an <= 1

Integration of the six PROVEN children BSD.R01.FORM.SU, BSD.R01.FORM.SS0, BSD.R01.FORM.SMALL0,
BSD.R01.FORM.JSW, BSD.R01.FORM.R1EIS, BSD.R01.FORM.R1P3 (texts in bsd-research/proof/steps/).
The proof is a case split; every case is one child applied verbatim. Nothing else is proved here
except two elementary facts on a_p (Lemma A) and on rational p-torsion (Lemma B), used only to
show that the cases are exhaustive and that the normalisations agree.

## Statement

**Theorem.** Let E/Q be a semistable elliptic curve with r := r_an(E) = ord_{s=1} L(E,s) <= 1,
and let p be an odd prime of good reduction for E. Then

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ).

Conventions (the same in all six children): Omega_E = int_{E(R)} |omega_E| for a Neron
differential omega_E (Neron period); Reg(E/Q) the Neron-Tate regulator (Reg = 1 if
rank E(Q) = 0); c_l = [E(Q_l) : E_0(Q_l)] the Tamagawa numbers (c_l = 1 for l not dividing the
conductor N); ord_p the p-adic valuation on Q^x; a_p(E) = p + 1 - #Etilde(F_p); "ordinary" and
"supersingular" refer to the reduction Etilde of E at p; E[p] "irreducible" means irreducible as
an F_p[G_Q]-module. "The p-part of the BSD formula holds for E" means the displayed equality
(this is the phrase used in the ledger statements of BSD.R01.FORM.SU and BSD.R01.FORM.JSW and of
the parent of this step).

## Hypotheses

(S) E/Q semistable (square-free conductor N); (R) r_an(E) in {0, 1}; (P) p odd, p not dividing N.

## Children used (all PROVEN), with their hypotheses

| Child | Hypotheses on (E, p) | Conclusion |
|---|---|---|
| BSD.R01.FORM.SU | E semistable; p >= 11 good ordinary; L(E,1) != 0 (for the BSD part) | p-part of the BSD formula for E |
| BSD.R01.FORM.SS0 | E semistable; L(E,1) != 0; p odd, good supersingular, a_p(E) = 0 | displayed formula, r = r_an(E) |
| BSD.R01.FORM.SMALL0 | E semistable; L(E,1) != 0; p good and (O) p in {3,5,7} ordinary, or (S) p = 3 supersingular with a_3(E) = +3 or -3 | displayed formula, r = r_an(E) = 0 |
| BSD.R01.FORM.JSW | E semistable; ord_{s=1} L(E,s) = 1; p >= 3 good; E[p] irreducible; if p = 3 and E supersingular at 3, then a_3(E) = 0 | p-part of the BSD formula for E |
| BSD.R01.FORM.R1EIS | E semistable; r_an(E) = 1; p odd good; E[p] reducible | displayed formula, r = r_an(E) = 1 |
| BSD.R01.FORM.R1P3 | E semistable; r_an(E) = 1; good supersingular reduction at 3 with a_3(E) = +3 or -3; E[3] irreducible | displayed formula with p = 3, r = 1 |

No child assumes anything beyond the conditions listed (in particular no big-image, ramification,
Heegner or conductor condition other than semistability appears in their PROVEN statements;
such conditions are verified inside the children, e.g. BSD.R01.FORM.SMALL0 Lemmas 3-4 and
BSD.R01.FORM.R1P3 through its child statements).

## Two elementary lemmas

**Lemma A (supersingular primes).** Let p be a prime of good reduction for E. Then E is
supersingular at p if and only if p divides a_p(E). Consequently: if p >= 5 and E is
supersingular at p, then a_p(E) = 0; if p = 3 and E is supersingular at 3, then
a_3(E) in {-3, 0, 3}.

Proof. Let phi be the p-power Frobenius endomorphism of Etilde/F_p and phi^ its dual. The
endomorphism 1 - phi is separable with kernel Etilde(F_p), so deg(1 - phi) = #Etilde(F_p) (as in
the proof of [silverman2009, Theorem V.1.1]); by the properties of the dual isogeny
[silverman2009, Theorem III.6.2], [deg(1 - phi)] = (1 - phi)^ o (1 - phi) = [1] - (phi + phi^) +
[deg phi], and deg phi = p. Hence phi + phi^ = [p + 1 - #Etilde(F_p)] = [a_p], so
phi^ = [a_p] - phi. By [silverman2009, Corollary III.5.5] an endomorphism [m] + [n] phi is
separable if and only if p does not divide m; hence phi^ is separable if and only if p does not
divide a_p. Since [p] = phi^ o phi, phi is purely inseparable and deg phi^ = p, the number of
points #Etilde[p](Fbar_p) = deg_s [p] [silverman2009, Theorem III.4.10(a)] = deg_s phi^ equals p
if phi^ is separable and 1 otherwise. Supersingular means Etilde[p](Fbar_p) = 0 [silverman2009,
Theorem V.3.1]. So E is supersingular at p iff p | a_p. The Hasse bound |a_p| <= 2 sqrt(p)
[silverman2009, Theorem V.1.1] gives: for p >= 5, 2 sqrt(p) < p, so p | a_p forces a_p = 0; for
p = 3, 2 sqrt(3) < 4, so 3 | a_3 forces a_3 in {-3, 0, 3}. QED

(The same facts are used, with the same consequences, in BSD.R01.FORM.SS0 (Remarks) and
BSD.R01.FORM.SMALL0 (Case III).)

**Lemma B (rational p-torsion).** If E[p] is irreducible, then E(Q)[p] = 0, so
ord_p #E(Q)_tors = 0.

Proof. A point P of order p in E(Q) spans a line F_p P in E[p] fixed pointwise, hence stabilised,
by G_Q. QED (This is BSD.R01.FORM.SMALL0 Lemma 5(b).)

## Proof

Fix E and p satisfying (S), (R), (P). By (R), either r = 0, i.e. L(E,1) != 0, or r = 1, i.e.
ord_{s=1} L(E,s) = 1.

### Case r = 0 (L(E,1) != 0)

Either E is ordinary at p or supersingular at p (good reduction, (P)).

**0.1. p ordinary, p >= 11.** BSD.R01.FORM.SU applies: E is semistable, p >= 11 is a prime of
good ordinary reduction, and L(E,1) != 0. Its conclusion is that the p-part of the BSD formula
holds for E, i.e. the displayed formula of the Theorem with r = 0.

**0.2. p ordinary, p in {3, 5, 7}.** These are the odd primes below 11. BSD.R01.FORM.SMALL0
applies under its alternative (O): E semistable, L(E,1) != 0, p good, p in {3,5,7}, ordinary.
Its conclusion is the displayed formula with r = r_an(E) = 0.

Since every odd prime is either >= 11 or in {3, 5, 7}, 0.1 and 0.2 cover every odd ordinary p.

**0.3. p supersingular, a_p(E) = 0.** BSD.R01.FORM.SS0 applies: E semistable, L(E,1) != 0, p
odd of good supersingular reduction with a_p(E) = 0. Its conclusion is the displayed formula with
r = r_an(E).

**0.4. p supersingular, a_p(E) != 0.** By Lemma A, p = 3 and a_3(E) in {+3, -3}.
BSD.R01.FORM.SMALL0 applies under its alternative (S): E semistable, L(E,1) != 0, p = 3 good
supersingular with a_3(E) = +3 or -3. Its conclusion is the displayed formula with r = 0.

0.3 and 0.4 cover every odd supersingular p. Hence the case r = 0 is proved for every odd good p.

### Case r = 1 (ord_{s=1} L(E,s) = 1)

**1.1. E[p] reducible.** BSD.R01.FORM.R1EIS applies: E semistable, r_an(E) = 1, p odd of good
reduction, E[p] reducible. Its conclusion is the displayed formula with r = 1.

**1.2. E[p] irreducible, and not (p = 3, E supersingular at 3, a_3(E) != 0).** BSD.R01.FORM.JSW
applies: E semistable, ord_{s=1} L(E,s) = 1, p >= 3 (p odd) of good reduction, E[p]
irreducible; its extra condition "if p = 3 and E is supersingular at 3 then a_3(E) = 0" is
exactly the negation of the excluded configuration. Its conclusion is that the p-part of the BSD
formula holds for E, i.e. the displayed formula with r = 1.

**1.3. E[p] irreducible, p = 3, E supersingular at 3, a_3(E) != 0.** By Lemma A,
a_3(E) in {+3, -3}. BSD.R01.FORM.R1P3 applies: E semistable, r_an(E) = 1, good supersingular
reduction at 3 with a_3(E) = +3 or -3, E[3] irreducible. Its conclusion is
ord_3(L'(E,1)/(Omega_E Reg(E/Q))) = ord_3(#Sha(E/Q) prod_l c_l / #E(Q)_tors^2), which is the
displayed formula with p = 3 and r = 1 (1! = 1, L^(1) = L').

1.2 and 1.3 cover every p with E[p] irreducible (the condition of 1.3 and its negation), and 1.1
covers E[p] reducible. Hence the case r = 1 is proved for every odd good p.

Since r in {0, 1} by (R), the Theorem holds for all (E, p) satisfying (S), (R), (P). QED

## Exhaustiveness, summarised

| r | split | sub-split | child |
|---|---|---|---|
| 0 | ordinary | p >= 11 | SU |
| 0 | ordinary | p in {3,5,7} | SMALL0 (O) |
| 0 | supersingular | a_p = 0 (all p >= 5, and p = 3 with a_3 = 0) | SS0 |
| 0 | supersingular | a_p != 0 (only p = 3, a_3 = +-3, Lemma A) | SMALL0 (S) |
| 1 | E[p] reducible | any odd good p | R1EIS |
| 1 | E[p] irreducible | not (p = 3 supersingular, a_3 != 0) | JSW |
| 1 | E[p] irreducible | p = 3 supersingular, a_3 = +-3 | R1P3 |

Each row's condition is a dichotomy of the previous column, so no pair (E, p) is missed. Overlaps
(none occur in the table) would be harmless.

## Normalisations

- BSD.R01.FORM.SS0, BSD.R01.FORM.SMALL0, BSD.R01.FORM.R1EIS and BSD.R01.FORM.R1P3 state the
  displayed formula verbatim, with Omega_E the Neron period over E(R), Reg(E/Q) the Neron-Tate
  regulator and c_l the Tamagawa numbers (checked in their texts: SS0 "Conventions", SMALL0
  "Notation" and Lemma 5, R1EIS "Conventions" and Step 2, R1P3 "Statement"). SMALL0 and R1EIS
  record that a change of Omega_E by [E(R) : E(R)^0] in {1, 2}, or of the height by a power of 2,
  does not change ord_p since p is odd.
- BSD.R01.FORM.SU and BSD.R01.FORM.JSW are cited leaves whose PROVEN ledger statements conclude
  "the p-part of the BSD formula holds for E", the phrase defined above. In their sources the
  formula is written without the torsion term (for SU, [skinnerurban2014, Theorem 3.6.11(a)] as
  quoted in BSD.R01.FORM.SMALL0 [C1]: |L(E,1)/Omega_E|_p^{-1} = #Sha(E/Q)_p prod_l c_l(E)_p; for
  JSW, [jsw2017, Theorem 1.2.1]: the p-part of #Sha(E/Q) prod_l c_l for L'(E,1)/(Omega_E Reg)).
  This agrees with the displayed formula because ord_p #E(Q)_tors = 0 when E[p] is irreducible
  (Lemma B): JSW assumes E[p] irreducible; for SU see Remark 1. The p-part of #Sha(E/Q) equals
  ord_p #Sha(E/Q) because Sha(E/Q) is finite in both settings (r_an <= 1; this is part of the
  children's conclusions as PROVEN statements and is not re-proved here).

## Remarks (points for review)

1. **SU wording.** The PROVEN ledger statement of BSD.R01.FORM.SU has no residual hypothesis;
   its citation review records that the underlying theorem of [skinnerurban2014] needs rhobar
   irreducible and a prime q || N, q != p, at which rhobar is ramified (and, for the integral
   equality, image containing SL_2(Z_p)). For semistable E and p >= 11 these hold: E[p] is
   irreducible by Mazur's theorem on rational isogenies of prime degree for semistable curves
   (not in bsd-research/bib/refs.bib, its theorem number not re-checked here); the ramification
   condition and the image GL_2(Z_p) then follow from (irr) for every odd good p by
   BSD.R01.FORM.SMALL0 Lemma 3 (Ribet level lowering) and Lemma 4. This remark explains why the
   SU wording is consistent with its source; it is not used in the proof above, which uses
   BSD.R01.FORM.SU exactly as PROVEN. It also gives E(Q)[p] = 0 in case 0.1 (Lemma B), which
   matches the torsion-free form of the source.
2. **Preprint dependence (inherited, not introduced here).** Cases 0.2 with E[p] reducible and
   1.1 rest on [kelleryin2024] (preprint), case 0.4 on [castellaliuwan2026] (preprint), case 1.3
   on [castellaliuwan2026] through BSD.R01.FORM.R1P3; these are recorded in the children and their
   reviews (ACCEPT). No new citation enters at this level except the textbook facts of Lemma A.
3. **Lemma A locators.** [silverman2009, Theorem V.1.1] (Hasse) and [silverman2009, Theorem V.3.1]
   (characterisations of supersingular curves) are the standard locators also used in
   BSD.R01.FORM.SMALL0; the locators Theorems III.4.10(a), III.6.2 and Corollary III.5.5 are
   standard and not re-checked in the text.
4. No computation is used.

## References

- [silverman2009] J. H. Silverman, The arithmetic of elliptic curves, 2nd ed., GTM 106,
  Theorems III.4.10(a), III.6.2, Corollary III.5.5, Theorems V.1.1, V.3.1 (Lemma A only).
- [skinnerurban2014], [jsw2017]: only through BSD.R01.FORM.SU and BSD.R01.FORM.JSW
  (normalisation comparison).
- Ledger steps used: BSD.R01.FORM.SU, BSD.R01.FORM.SS0, BSD.R01.FORM.SMALL0, BSD.R01.FORM.JSW,
  BSD.R01.FORM.R1EIS, BSD.R01.FORM.R1P3.

# BSD.R2.AA.EXC — Finite exceptional set, Selmer criterion and partition of the primes

Method: others: Kummer sequence and Mordell-Weil theorem (elementary).

## Statement (verbatim from the ledger)

Let E/Q be an elliptic curve and r = rank E(Q) (finite by the Mordell-Weil theorem). S(E) is
the set of primes p such that p <= 3, or p divides the conductor N_E, or p divides
#E(Q)_tors, or p divides the Tamagawa number c_l(E) for some prime l dividing N_E. Then:

(i) S(E) is finite.

(ii) For every prime p not in S(E): Sha(E/Q)[p] = 0 if and only if dim_{F_p} Sel_p(E/Q) = r,
where Sel_p(E/Q) is the p-Selmer group (Kummer sequence
0 -> E(Q)/pE(Q) -> Sel_p(E/Q) -> Sha(E/Q)[p] -> 0 and E(Q)[p] = 0).

(iii) For a prime p of good reduction, a_p = a_p(E) = p + 1 - #E~(F_p), E~ the reduction of E
at p. Every prime p not in S(E) is a prime of good reduction with p >= 5, and a_p is
congruent to 0 mod p if and only if a_p = 0 if and only if E has supersingular reduction at p
(Hasse bound |a_p| <= 2 sqrt(p) < p). Consequently every prime p not in S(E) lies in exactly
one of the following classes (all of good reduction, p >= 5):
(ORD) E without CM, a_p not congruent to 0 or 1 mod p;
(ANOM) a_p congruent to 1 mod p (E with or without CM);
(SS) E without CM, a_p congruent to 0 mod p;
(CMORD) E with CM, a_p not congruent to 0 or 1 mod p;
(CMSS) E with CM, a_p congruent to 0 mod p.

## Conventions and definitions

* G = Gal(Qbar/Q). For each place v of Q (primes and infinity) fix an embedding
  Qbar -> Qbar_v; G_v = Gal(Qbar_v/Q_v) is then a decomposition subgroup of G and
  res_v denotes restriction of cohomology classes from G to G_v. H^1 is continuous Galois
  cohomology.
* For an integer m >= 1, E[m] = ker([m] : E(Qbar) -> E(Qbar)).
* Sel_p(E/Q) = ker( H^1(G, E[p]) -> prod_v H^1(G_v, E(Qbar_v)) ) and
  Sha(E/Q) = ker( H^1(G, E(Qbar)) -> prod_v H^1(G_v, E(Qbar_v)) ), the products over all
  places v. These are the definitions of [silverman2009, Section X.4] with phi = [p]
  (S^{(phi)}(E/K) and Sha(E/K) there).
* N_E is the conductor of E. The only property of N_E used is the defining one: N_E is a
  positive integer, N_E = prod_l l^{f_l} with f_l = 0 if E has good reduction at l and
  f_l >= 1 if E has bad reduction at l; so l | N_E if and only if E has bad reduction at l
  [silverman2009, Appendix C, Section 16] (locator not re-read: flagged; the property quoted
  is the definition of the conductor exponent f_l, equal to 0 for good, 1 for multiplicative and
  >= 2 for additive reduction).
* c_l(E) = [E(Q_l) : E_0(Q_l)], E_0(Q_l) the subgroup of points with nonsingular reduction on a
  minimal model at l. This index is finite: [silverman2009, Corollary VII.6.2] (locator not
  re-read: flagged; quoted statement: "E_0(K) is a subgroup of finite index of E(K)" for K a
  finite extension of Q_l). Hence c_l(E) is a positive integer. (If c_l(E) is instead defined as
  the order of the group of F_l-points of the component group of the Neron model, it is again
  the order of a finite nonempty group, hence a positive integer; only this is used.)
* For p of good reduction, E~/F_p is the reduction mod p of a Weierstrass model of E that is
  minimal at p (it is an elliptic curve over F_p because p does not divide the minimal
  discriminant), and a_p = p + 1 - #E~(F_p).
* E~ has supersingular reduction at p if E~[p] := ker([p] : E~(Fbar_p) -> E~(Fbar_p)) is 0.
  This is condition (a)(i) of [silverman2009, Theorem V.3.1] with r = 1, which defines
  "supersingular" there (number V.3.1 not re-read: flagged; quoted: for E over a field of
  characteristic p, E[p^r] = 0 for one (equivalently all) r >= 1 is equivalent to the further
  conditions listed there, and E is then called supersingular).
* "E has CM" means End_{Qbar}(E) is strictly larger than Z. (Section 5 notes that the partition
  proved in (iii) holds for any fixed reading of "E with CM", since only the dichotomy
  "E has CM / E has no CM" is used.)

## Cited results (silverman2009 = second edition; none re-read in this session against the printed text)

* (MW) Mordell-Weil: E(Q) is a finitely generated abelian group [silverman2009, Theorem VIII.6.7]
  (number not re-read: flagged; quoted: "Let K be a number field and E/K an elliptic curve.
  Then the group E(K) is finitely generated."; the same theorem is cited as Section VIII.6 in
  other drafts of this ledger).
* (H) Hasse: for an elliptic curve E~ over F_q, |#E~(F_q) - q - 1| <= 2 sqrt(q)
  [silverman2009, Theorem V.1.1] (the number V.1.1 is the one recorded in the BibTeX note of
  silverman1986; same number in the second edition; text not re-read: flagged).
* (I1) The q-th power Frobenius morphism phi of a curve over a field of characteristic p is
  purely inseparable of degree q [silverman2009, Proposition II.2.11] (flagged).
* (I2) A nonconstant map psi of smooth curves is separable if and only if psi^* omega != 0 for a
  nonzero differential omega (equivalently psi^*: Omega -> Omega is injective)
  [silverman2009, Proposition II.4.2(c)] (flagged).
* (I3) For a nonconstant isogeny psi: #psi^{-1}(Q) = deg_s(psi) for every point Q; if psi is
  separable, #ker psi = deg psi [silverman2009, Theorem III.4.10(a),(c)] (flagged).
* (I4) For isogenies psi_1, psi_2 : E -> E' and an invariant differential omega on E',
  (psi_1 + psi_2)^* omega = psi_1^* omega + psi_2^* omega [silverman2009, Theorem III.5.2];
  [m]^* omega = m omega for all m in Z [silverman2009, Corollary III.5.3] (flagged).
* (I5) Over a finite field F_q with q-th power Frobenius phi, the map 1 - phi is separable
  [silverman2009, Corollary III.5.5] (flagged).
* (I6) Dual isogeny: psi_hat o psi = [deg psi]; (psi_1 + psi_2)^ = psi_1_hat + psi_2_hat;
  [m]^ = [m]; deg psi_hat = deg psi [silverman2009, Theorem III.6.1(a) and Theorem
  III.6.2(d)] (flagged).
* (I7) Isogenies are group homomorphisms [silverman2009, Theorem III.4.8] and a nonconstant
  map of curves is surjective on Kbar-points [silverman2009, Proposition II.2.3] (flagged).
* (K) Selmer sequence [silverman2009, Theorem X.4.2(a)]: for an isogeny phi : E -> E' over K
  there is an exact sequence 0 -> E'(K)/phi(E(K)) -> S^{(phi)}(E/K) -> Sha(E/K)[phi] -> 0;
  and (b): S^{(phi)}(E/K) is finite (number X.4.2 confirmed only through a secondary source,
  arXiv:1812.10415, which cites "Chapter X, Theorem 4.2 b" for the finiteness: flagged). Part
  (a) is re-proved below from the definitions; part (b) is NOT needed for the proof (Remark in
  Section 3).

No computation is used in the proof. A sanity check only (not part of the proof; run directly,
a few seconds, gp from bsd-research-ops/scripts/env.sh): for the curves [0,-1,1,-10,-20]
(11a1), [0,0,0,-1,0] (32a1, CM by Z[i]) and [0,0,1,-1,0] (37a1), and all primes
5 <= p <= 3000 not dividing the discriminant (427, 428, 427 primes), `ellap` and
`ellissupersingular` gave no prime with p | a_p and a_p != 0, and no prime where
"p | a_p" and "supersingular" disagree.

## 1. Proof of (i)

S(E) is contained in the union of the following sets:
(a) {2, 3};
(b) the prime divisors of N_E — finite, since N_E is a positive integer;
(c) the prime divisors of #E(Q)_tors — by (MW), E(Q) is finitely generated, so its torsion
subgroup is a finitely generated torsion abelian group, hence finite, so #E(Q)_tors is a
positive integer with finitely many prime divisors;
(d) the union over the primes l | N_E (finitely many by (b)) of the prime divisors of c_l(E) —
each c_l(E) is a positive integer (Conventions), so each set is finite.
A finite union of finite sets is finite. (Also by (MW) and the structure theorem for finitely
generated abelian groups, E(Q) = Z^r (+) T with T = E(Q)_tors finite and r = rank E(Q) a
nonnegative integer.) QED (i).

## 2. The Kummer sequence (proof of the exact sequence, any prime p)

Let p be any prime. Since [p] : E(Qbar) -> E(Qbar) is a nonconstant isogeny it is a
surjective group homomorphism (I7), so 0 -> E[p] -> E(Qbar) --[p]--> E(Qbar) -> 0 is an exact
sequence of G-modules; likewise over Qbar_v for each place v (same argument for E over Q_v).
The long exact cohomology sequences give, with delta the connecting maps, the commutative
diagram with exact rows

  0 -> E(Q)/pE(Q)     --delta-->   H^1(G, E[p])     --i-->   H^1(G, E(Qbar))[p]     -> 0
            |                           | res_v                     | res_v
  0 -> E(Q_v)/pE(Q_v) --delta_v--> H^1(G_v, E[p])   --i_v--> H^1(G_v, E(Qbar_v))[p] -> 0

(exactness on the left: the kernel of delta is the image of E(Q) under [p]; on the right: the
image of i is the kernel of H^1([p]) on H^1(G,E(Qbar)), i.e. the p-torsion). Commutativity is
the naturality of restriction and connecting maps. By definition,
Sel_p = ker( H^1(G,E[p]) -> prod_v H^1(G_v,E(Qbar_v)) ), the map being xi -> (i_v(res_v xi))_v
= (res_v(i xi))_v.

* delta(E(Q)/pE(Q)) is contained in Sel_p: i o delta = 0, hence res_v(i(delta x)) = 0.
* The map i restricted to Sel_p lands in Sha[p]: for xi in Sel_p, i(xi) is p-torsion and
  res_v(i xi) = i_v(res_v xi) = 0 for all v.
* Exactness at Sel_p: ker(i|Sel_p) = Sel_p intersect ker i = Sel_p intersect image(delta)
  = image(delta) by the first point.
* Surjectivity onto Sha[p]: let s in Sha[p]. By exactness of the top row there is
  xi in H^1(G,E[p]) with i(xi) = s. For every v, the image of xi in H^1(G_v, E(Qbar_v)) is
  i_v(res_v xi) = res_v(i xi) = res_v(s) = 0. So xi in Sel_p.
* delta is injective (top row).

Hence 0 -> E(Q)/pE(Q) -> Sel_p(E/Q) -> Sha(E/Q)[p] -> 0 is exact; this is (K)(a) for phi = [p].
All three groups are killed by p, so they are F_p-vector spaces and the maps (group
homomorphisms) are F_p-linear.

## 3. Proof of (ii)

Let p be a prime not in S(E). Then p does not divide #T, T = E(Q)_tors (finite by Section 1).
If E(Q)[p] contained a nonzero point, it would have order p, so p | #T (Lagrange): hence
E(Q)[p] = T[p] = 0.

dim E(Q)/pE(Q) = r: with E(Q) = Z^r (+) T, E(Q)/pE(Q) = (Z/pZ)^r (+) T/pT. For the finite
abelian group T, multiplication by p : T -> T has kernel T[p] = 0, so it is injective, hence
bijective (T finite), so T/pT = 0. Thus dim_{F_p} E(Q)/pE(Q) = r.

By Section 2, Sel_p contains a subspace isomorphic to E(Q)/pE(Q) with quotient isomorphic to
Sha[p]. For vector spaces over a field, dim V = dim U + dim V/U (as cardinals; a basis of U
together with lifts of a basis of V/U is a basis of V). Hence
dim_{F_p} Sel_p(E/Q) = r + dim_{F_p} Sha(E/Q)[p] (cardinal sum). Since r is a finite integer,
r + kappa = r holds for a cardinal kappa if and only if kappa = 0. Therefore
dim Sel_p(E/Q) = r if and only if dim Sha(E/Q)[p] = 0, i.e. Sha(E/Q)[p] = 0. QED (ii).

Remark. The argument does not use the finiteness of Sel_p (K)(b); with (K)(b),
dim Sel_p(E/Q) is a finite integer and dim Sha(E/Q)[p] = dim Sel_p(E/Q) - r, which gives the
same equivalence.

## 4. Proof of (iii)

Let p be a prime not in S(E). Then p > 3, so p >= 5, and p does not divide N_E, so E has good
reduction at p (defining property of the conductor, Conventions). Let E~/F_p be the reduction,
an elliptic curve over F_p, and a_p = p + 1 - #E~(F_p) in Z.

Step 1 (a_p = 0 iff p | a_p). By (H) with q = p, |a_p| <= 2 sqrt(p). For p >= 5 we have p > 4,
so sqrt(p) > 2 and p = sqrt(p) sqrt(p) > 2 sqrt(p); hence |a_p| < p. An integer of absolute
value < p is divisible by p if and only if it is 0. So a_p is congruent to 0 mod p iff a_p = 0.

Step 2 (p | a_p iff E~[p] = 0, i.e. supersingular). Work over Fbar_p. Let phi : E~ -> E~ be the
p-th power Frobenius, (x,y) -> (x^p, y^p); since E~ is defined over F_p, E~^{(p)} = E~ and phi
is an isogeny (phi(O) = O). Let omega be a nonzero invariant differential on E~.

(a) phi + phi_hat = [a_p]. The kernel of 1 - phi is {P : phi(P) = P} = E~(F_p) (a point of
E~(Fbar_p) is fixed by phi iff its coordinates lie in F_p). By (I5) 1 - phi is separable, so by
(I3) deg(1 - phi) = #ker(1 - phi) = #E~(F_p). By (I6), (1 - phi)^ = 1 - phi_hat and
(1 - phi_hat) o (1 - phi) = [deg(1 - phi)]. Composition distributes over addition (on the right
pointwise; on the left because isogenies are homomorphisms, (I7)), so
(1 - phi_hat) o (1 - phi) = 1 - phi - phi_hat + phi_hat o phi = [1 + p] - (phi + phi_hat),
using phi_hat o phi = [deg phi] = [p] by (I6) and (I1). Hence
phi + phi_hat = [1 + p - #E~(F_p)] = [a_p], i.e. phi_hat = [a_p] - phi.

(b) phi_hat^* omega = a_p omega. By (I1) phi is inseparable, so phi^* omega = 0 by (I2). By (I4),
phi_hat^* omega = [a_p]^* omega + ([-1] o phi)^* omega = a_p omega + phi^*([-1]^* omega)
= a_p omega - phi^* omega = a_p omega (here a_p omega means the image of a_p in F_p times omega).

(c) #E~[p] = deg_s(phi_hat). E~[p] = ker [p] = ker(phi_hat o phi) = phi^{-1}(ker phi_hat). The
map phi is a bijection on E~(Fbar_p), since x -> x^p is a bijection of Fbar_p (perfect field)
and phi maps O to O. Hence #E~[p] = #ker(phi_hat) = deg_s(phi_hat) by (I3) (phi_hat is
nonconstant, of degree deg phi = p by (I6)).

(d) Conclusion. deg phi_hat = p = deg_s(phi_hat) deg_i(phi_hat) with p prime, so either
deg_s(phi_hat) = p (phi_hat separable) or deg_s(phi_hat) = 1 (phi_hat inseparable). By (I2) and
(b), phi_hat is separable iff a_p omega != 0 iff p does not divide a_p. So by (c):
E~[p] = 0 iff deg_s(phi_hat) = 1 iff p | a_p; and E~[p] has order p otherwise.

Steps 1 and 2 give: a_p = 0 mod p iff a_p = 0 iff E has supersingular reduction at p.

Step 3 (partition). Fix p not in S(E) (good reduction, p >= 5, Step 1-2 apply). The residue
a_p mod p lies in exactly one of the three disjoint sets {0}, {1}, F_p \ {0,1} (0 != 1 in
F_p). E either has CM or has no CM, and not both. Membership:
* a_p = 1 mod p: p is in (ANOM). It is in no other class: (ORD), (CMORD) require a_p not
  congruent to 1; (SS), (CMSS) require a_p = 0 mod p, but 1 != 0 mod p.
* a_p = 0 mod p: p is not in (ANOM), (ORD), (CMORD) (each excludes a_p = 0 or requires
  a_p = 1). It is in (SS) if E has no CM and in (CMSS) if E has CM, exactly one of the two.
  (By Steps 1-2 these are exactly the supersingular primes outside S(E), and a_p = 0 there.)
* a_p not in {0,1} mod p: p is not in (ANOM), (SS), (CMSS); it is in (ORD) if E has no CM and in
  (CMORD) if E has CM, exactly one.
So every prime p not in S(E) lies in exactly one class. QED (iii).

## 5. Remarks on the wording

* The classes are attached to a fixed curve E, so the "CM / no CM" condition is constant in p;
  for E without CM, (CMORD) and (CMSS) are empty, and for E with CM, (ORD) and (SS) are empty.
  The partition argument uses only that "E has CM" is a property of E; it holds for the reading
  End_{Qbar}(E) != Z (used here) and would hold for any other fixed reading.
* (ANOM) is not restricted to non-supersingular primes in its wording; this causes no overlap,
  because a_p = 1 mod p excludes a_p = 0 mod p. For p = 5, a_p = 1 mod 5 allows a_p in {1, -4}
  (|a_p| <= 2 sqrt(5) < 4.48); for p >= 7, |a_p - 1| <= 2 sqrt(p) + 1 < p gives a_p = 1. This
  is not part of the statement and is not used.
* In (ii) the hypothesis p not in S(E) is used only through p not dividing #E(Q)_tors; the
  Kummer sequence of Section 2 holds for every prime p.

## Gaps and flags

* No mathematical gap. Every step is proved above from the cited facts.
* All [silverman2009] locators ((MW), (H), (I1)-(I7), (K), Corollary VII.6.2, Theorem V.3.1,
  Appendix C Section 16) are standard numbers of the second edition but were NOT re-read in this
  session against the printed text (no copy accessible); each statement used is quoted above, so
  a reviewer can check the locator against the quoted wording. (K)(a) is re-proved in Section 2
  and (K)(b) is not used.
* The definition of supersingular used is E~[p] = 0 (Silverman's definition via Theorem V.3.1);
  if a reviewer uses another of the equivalent conditions of Theorem V.3.1 as the definition,
  Theorem V.3.1 itself supplies the equivalence.

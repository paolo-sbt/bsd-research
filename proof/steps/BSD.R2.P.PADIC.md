# BSD.R2.P.PADIC — p-part of the p-adic BSD formula for r >= 2 under H(E,p)

Method: Iwasawa main conjectures (the equality char_Lambda(X) = (L_p(E,T)) of Skinner-Urban,
which contains Kato's divisibility) combined with the descent theorem of Schneider for the
leading coefficient of char_Lambda(X).

## Statement

**Theorem.** Let E/Q be an elliptic curve with r := r_an(E) = rank E(Q) >= 2 and let p be a
prime satisfying H(E,p), i.e.
(i) p >= 3; (ii) E has good ordinary reduction at p; (iii) E[p] is irreducible as a
G_Q-module; (iv) there is a prime q != p with q || N_E such that E[p] is ramified at q;
(v) the image of rho_{E,p}: G_Q -> Aut_{Z_p}(T_p E) contains SL_2(Z_p);
(vi) Sha(E/Q)[p^infty] is finite; (vii) Reg_p(E) != 0.
Then ord_T L_p(E,T) = r, and the coefficient L_p^*(E) != 0 of T^r in L_p(E,T) satisfies

  ord_p L_p^*(E) = ord_p( eps_p * Reg_p(E) / log_p(kappa(gamma))^r * #Sha(E/Q)[p^infty]
                          * prod_l c_l / #E(Q)_tors^2 ).

Notation exactly as in the ledger statement of BSD.R2.P.PADIC: alpha the unit root of
X^2 - a_p X + p, eps_p = (1 - 1/alpha)^2, Gamma = Gal(Q_infty/Q), gamma a topological
generator, kappa the cyclotomic character, T = gamma - 1, Lambda = Z_p[[T]] = Z_p[[Gamma]],
L_p(E,T) in Lambda (x) Q_p the Mazur-Swinnerton-Dyer p-adic L-function normalised by the
Neron period Omega_E (integral of |omega| over E(R), omega a Neron differential of a global
minimal model), Reg_p(E) the determinant of the canonical Q_p-valued cyclotomic p-adic height
pairing on a Z-basis of E(Q)/E(Q)_tors, c_l the Tamagawa numbers.

Only rank E(Q) = r is used; the equality r = r_an(E) is part of the hypothesis class but plays
no role in the proof. No complex L-value of order >= 1 and no rationality statement is used.

**No hypothesis beyond H(E,p) is needed.** In particular: no non-anomaly condition (the
anomalous case is carried by eps_p, see Remark 4), and no condition on the Tamagawa numbers
(they appear in the formula).

## Dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular, so L_p(E,T) exists (used only through the
  cited sources, which assume it).
- No other ledger step. No computation.

## 1. Cited results (exact locators and all hypotheses)

**[C1] (Skinner-Urban; contains Kato's divisibility.)** [skinnerurban2014, Theorem 3.6.9]
(numbering of the authors' preprint, text read; the published version numbers its results
3.1, 3.2, ... and yanzhu2025, Section 5.1, cites the same statement as "Theorem 3.29" of the
published version; that correspondence is inferred, not read in the journal text).
Setting [skinnerurban2014, Section 1.1 and 3.6.7]: p an odd prime; E/Q with good ordinary
reduction at p; Lambda_Q = Z_p[[Gamma_Q]]; F_E := Ch_{Q_infty}(T_p E, T_p E^+), the
characteristic ideal of the Pontryagin dual of "the usual p-adic Selmer group of E over
Q_infty", which by [skinnerurban2014, 3.6.7] "is just Sel_{Q_infty}(T_p E, T_p E^+)";
L_E in Lambda_Q (x) Q_p "the usual p-adic L-function for E", which [skinnerurban2014, 3.6.7]
states is a p-adic unit multiple of their L_f when E[p] is irreducible.
Statement: Assume (a) E has good ordinary reduction at p; (b) rhobar_{E,p} = rho_{E,p} mod p
is irreducible; (c) there exists a prime q || N, q != p, such that rhobar_{E,p} is ramified
at q. Then F_E = (L_E) in Lambda_Q (x) Q_p. If the image of rho_{E,p} is surjective, then
this equality holds in Lambda_Q.
(Proof in loc. cit.: deduced from [skinnerurban2014, Theorem 3.6.4], which combines Kato's
divisibility [kato2004], quoted there as Theorem 3.5.6, with the opposite divisibility of
[skinnerurban2014, Corollary 3.6.3].) This is the same theorem whose summary was accepted for
BSD.R01.FORM.SU (zbMATH summary: Ch = (L_f) in Lambda (x) Q_p, in Lambda if the image of
rho_f contains SL_2(Z_p)).
Restatement in the normalisation used here: [steinwuthrich2013, Theorem 7.5] (stated as a
slightly weaker form of [skinnerurban2014, Theorem 1]): if E has good ordinary reduction at
p, rho_p is surjective and there is a prime q of multiplicative reduction with rhobar_p
ramified at q, then L_p(E,T) is equal to f_E(T) up to a unit in Lambda; here L_p(E,T) is the
p-adic L-function of [steinwuthrich2013, Section 3] (normalised by the Neron period, see
[C3]) and f_E(T) the characteristic series of X(E/Q_infty) [steinwuthrich2013, (6.1)];
standing assumptions of that paper from Section 3 on: E without CM; from Section 6 on: p > 2.

**[C2] (Schneider's descent.)** [steinwuthrich2013, Theorem 6.1] (Schneider, Perrin-Riou,
Jones; for curves without CM the source is [schneider1985]; the Perrin-Riou reference given
there is the CM case). Hypotheses: p > 2 (standing assumption of Section 6), E without CM
(standing assumption from Section 3), reduction at p good ordinary or multiplicative
(Section 6.1); X(E/Q_infty) = Hom(Sel_{p^infty}(E/Q_infty), Q_p/Z_p) with the classical
Selmer group (Section 6), torsion over Lambda by [kato2004, Theorem 17.4] as quoted there;
f_E(T) in Z_p[[T]] a characteristic series, well defined up to Lambda^x. Statement: the order
of vanishing of f_E(T) at T = 0 is at least r = rank E(Q); it equals r if and only if the
p-adic height pairing is non-degenerate (Conjecture 4.1 there: Reg_p(E/Q) != 0) and
Sha(E/Q)(p) is finite; in this case the leading term of f_E(T) has the same p-adic valuation
as
  eps_p * prod_v c_v * #Sha(E/Q)(p) / (#E(Q)(p))^2 * Reg_gamma(E/Q)
(unless the reduction is split multiplicative, which is excluded here).
Primary text: [schneider1985] could not be read (the scan has no text layer); its internal
theorem number is therefore NOT given here. The statement is used only in the form of
[steinwuthrich2013, Theorem 6.1], whose text was read.

**[C3] (Definitions in [steinwuthrich2013], read.)**
- Section 2: Omega_E = integral over E(R) of |omega_E|, omega_E the invariant differential of
  the global minimal Weierstrass equation (1.1) ("the Neron period of E"); c_v the Tamagawa
  numbers.
- Section 3, 3.1-3.3: L_p(E,T) = L_alpha(E,T) built from the modular symbols
  [r]^+ = lambda^+(r)/Omega_E following [MSD74, MTT86]; eps_p = (1 - 1/alpha)^2 for good p;
  interpolation L_p(E,0) = eps_p L(E,1)/Omega_E and, for a character chi of Gamma sending
  gamma to a root of unity zeta of exact order p^n, L_p(E, zeta - 1) =
  alpha^{-(n+1)} p^{n+1} G(chi^{-1})^{-1} L(E, chi^{-1}, 1)/Omega_E.
- Section 4.1: canonical p-adic height hhat_p for ordinary p (Mazur-Tate canonical sigma
  function; Schneider's height, cf. the sentence before Theorem 6.1); Reg_p(E/Q) is the
  discriminant of the associated pairing on E(Q)/E(Q)_tor (their pairing agrees with that of
  [MST06] up to a factor 2).
- Section 4.4: Reg_gamma(E/Q) = Reg_p(E/Q) / (log_p kappa(gamma))^r.

## 2. Lemmas

**Lemma 1 (no CM).** Under (i) and (v), E has no CM.
Proof. Suppose E has CM by an order O in an imaginary quadratic field K. The endomorphisms
are defined over K, so rho(G_K) commutes with the image of O in End_{Z_p}(T_p E) = M_2(Z_p),
which contains a non-scalar element x (O (x) Z_p has Z_p-rank 2 and acts faithfully). The
centraliser of a non-scalar x in M_2(Q_p) is the commutative algebra Q_p[x], so
A := rho(G_K) is abelian; it has index <= 2 in H := rho(G_Q). If H contains SL_2(Z_p), then B := A ∩ SL_2(Z_p) is abelian of index <= 2 in
SL_2(Z_p), and its image Bbar in SL_2(F_p) (reduction is surjective onto SL_2(F_p)) is
abelian of index <= 2. SL_2(F_p) has no subgroup of index 2 for p >= 3: such a subgroup would
be normal with quotient Z/2, but SL_2(F_p) is generated by its elements of order p (the
elementary matrices [[1,t],[0,1]], [[1,0],[t,1]] generate SL_2 over a field), which map to 1
in Z/2 since p is odd. So Bbar = SL_2(F_p), which is not abelian ([[1,1],[0,1]] and
[[1,0],[1,1]] do not commute). Contradiction. QED.

**Lemma 2 (image).** The image of rho_{E,p} contains SL_2(Z_p) iff rho_{E,p} is surjective
onto GL_2(Z_p) (= BSD.R2.KATO, Lemma I: det rho_{E,p} is the cyclotomic character, surjective
onto Z_p^x). Moreover (v) implies (iii) (surjectivity onto GL_2(Z_p) gives surjectivity of
rhobar onto GL_2(F_p), which acts irreducibly on F_p^2). QED.

**Lemma 3 (normalisation invariance).** Let 0 != F in Lambda (x) Q_p, let a in Z_p^x,
u in Z_p^x, and G(T) := u F((1+T)^a - 1). Then ord_T G = ord_T F =: k and the T^k-coefficients
satisfy G_k = u a^k F_k; in particular ord_p G_k = ord_p F_k. Also, if U in Lambda^x then
ord_T(UF) = ord_T F and (UF)_k = U(0) F_k with U(0) in Z_p^x.
Proof. S := (1+T)^a - 1 = T w(T) with w(T) = a + sum_{j>=2} binom(a,j) T^{j-1} in Lambda,
w(0) = a. Write F = p^{-t} F_0 with F_0 in Z_p[[S]]; substitution S -> T w(T) is a ring
homomorphism Z_p[[S]] -> Z_p[[T]] since T w(T) lies in T Z_p[[T]]. If F = sum_{j>=k} F_j S^j
with F_k != 0, then F(S) = F_k T^k w^k + T^{k+1}(...), and w^k has constant term a^k. The
second claim: U(0) is a unit of Z_p because U is a unit of Z_p[[T]]. QED.
Uses: (1) a change of the generator gamma to gamma^a gives T' = (1+T)^a - 1; (2) the two
standard conventions for the variable (chi versus chi^{-1} in the interpolation formula)
differ by T -> (1+T)^{-1} - 1, i.e. a = -1; (3) a change of the period by a p-adic unit is
the factor u. Under the change gamma -> gamma^a, log_p kappa(gamma^a) = a log_p kappa(gamma),
so the right-hand side of the Theorem is multiplied by a^{-r}, a unit: the Theorem does not
depend on the choice of gamma.

**Lemma 4 (identification of the objects).**
(a) L_p(E,T) of this leaf and L_p(E,T) of [steinwuthrich2013, Section 3] coincide, up to the
operations of Lemma 3. The leaf defines L_p(E,T) as the Mazur-Swinnerton-Dyer p-adic
L-function normalised by the Neron period Omega_E of a global minimal model, with
L_p(E,0) = eps_p L(E,1)/Omega_E; [steinwuthrich2013, Section 3] constructs exactly this
function (following [MSD74, MTT86], from modular symbols divided by the same Omega_E, see
[C3]). An element of Lambda (x) Q_p is determined by its values at infinitely many zeta - 1
(BSD.R2.KATO, Section 1, Uniqueness), so the only freedom left is the choice of the
coordinate (generator gamma, and the convention chi versus chi^{-1} for the character
attached to zeta, i.e. T -> (1+T)^{-1} - 1), both covered by Lemma 3.
(b) L_E of [C1] is L_p(E,T) up to Lambda^x and the operations of Lemma 3: this is the content
of [steinwuthrich2013, Theorem 7.5], which restates [C1] for its own L_p(E,T) (and agrees
with [skinnerurban2014, 3.6.7]: L_E is "the usual p-adic L-function for E"; and with
[skinnerurban2014, Theorem 3.6.11(a)], whose BSD formula is stated with L(E,1)/Omega_E).
(c) F_E of [C1] is char_Lambda(X), X = Hom(Sel_{p^infty}(E/Q_infty), Q_p/Z_p) with the
classical Selmer group: [skinnerurban2014, 3.6.7] states that the usual p-adic Selmer group of
E over Q_infty is Sel_{Q_infty}(T_p E, T_p E^+), and F_E is defined as its characteristic
ideal.
(d) Reg_p(E) of the leaf and Reg_p(E/Q) of [steinwuthrich2013, 4.1] have the same p-adic
valuation: both are determinants of the canonical cyclotomic p-adic height pairing on a
Z-basis of E(Q)/E(Q)_tors (a Z-basis is a Z_p-basis of (E(Q)/E(Q)_tors) (x) Z_p), and the
possible normalisation factor 2 of the pairing changes the determinant by 2^{±r}, a unit for
p odd. Hence ord_p Reg_gamma(E/Q) = ord_p( Reg_p(E) / log_p(kappa(gamma))^r ); both sides are
finite because Reg_p(E) != 0 by (vii) and log_p(kappa(gamma)) != 0 (kappa(gamma) is a
topological generator of 1 + pZ_p, not a root of unity, and log_p vanishes on 1 + pZ_p only at
roots of unity).
(e) ord_p #E(Q)(p) = ord_p #E(Q)_tors; prod_v c_v over the bad places v equals prod_l c_l
(c_l = 1 for l of good reduction); #Sha(E/Q)(p) = #Sha(E/Q)[p^infty]. QED.

## 3. Proof of the Theorem

Fix gamma and T = gamma - 1. By Lemma 3 every statement below is insensitive to the choice of
gamma and to the convention of the variable.

**Step 1 (hypotheses of [C1] and [C2]).** p is odd by (i). E has good ordinary reduction at p
by (ii) (so not split multiplicative). rhobar_{E,p} is irreducible by (iii). The prime q of
(iv) satisfies q || N_E, q != p, rhobar_{E,p} ramified at q; q || N_E means multiplicative
reduction at q. rho_{E,p} is surjective by (v) and Lemma 2. E has no CM by Lemma 1, so the
standing assumption of [steinwuthrich2013] holds. Sha(E/Q)[p^infty] is finite by (vi) and the
p-adic height pairing is non-degenerate by (vii).

**Step 2 (main conjecture).** By [C1] (integral form, rho_{E,p} surjective) and Lemma 4(b),(c),
char_Lambda(X) = (L_p(E,T)) as ideals of Lambda (after the operations of Lemma 3, which we
absorb by renaming L_p; they change neither ord_T nor ord_p of the leading coefficient).
In particular X is Lambda-torsion, L_p(E,T) lies in Lambda, and for any characteristic series
f_X of X there is U in Lambda^x with L_p(E,T) = U(T) f_X(T).

**Step 3 (descent).** By [C2] with the hypotheses verified in Step 1, ord_T f_X = r and the
T^r-coefficient f_X^* of f_X satisfies
  ord_p f_X^* = ord_p( eps_p prod_v c_v #Sha(E/Q)(p) (#E(Q)(p))^{-2} Reg_gamma(E/Q) ).

**Step 4 (conclusion).** By Step 2 and Lemma 3 (unit U), ord_T L_p(E,T) = ord_T f_X = r and
L_p^*(E) = U(0) f_X^* with U(0) in Z_p^x; hence L_p^*(E) != 0 and ord_p L_p^*(E) = ord_p f_X^*.
By Step 3 and Lemma 4(d),(e):
  ord_p L_p^*(E) = ord_p( eps_p * Reg_p(E) / log_p(kappa(gamma))^r * #Sha(E/Q)[p^infty]
                          * prod_l c_l / #E(Q)_tors^2 ).
Every factor on the right is non-zero: eps_p != 0 since alpha != 1 (BSD.R2.KATO, Remark T),
Reg_p(E) != 0 by (vii), log_p(kappa(gamma)) != 0 (Lemma 4(d)). QED.

## 4. Remarks

1. Where each hypothesis is used: (i) p odd in [C1] and [C2]; (ii) in [C1], [C2] and for the
   existence of alpha; (iii), (iv) in [C1]; (v) for the integral (Lambda, not Lambda (x) Q_p)
   equality in [C1], hence for the p-adic valuation (with only the rational equality one
   gets ord_T L_p = r but only ord_p L_p^* >= ord_p of the right side, using Kato's integral
   divisibility); (v) also gives no CM (Lemma 1); (vi), (vii) in [C2].
2. Only rank E(Q) = r is used. The Theorem is the p-part of the Mazur-Tate-Teitelbaum p-adic
   BSD formula ([steinwuthrich2013, Conjecture 5.1]) up to p-adic units.
3. No comparison with L^(r)(E,1) is made (that is BSD.R2.P.CMP, open).
4. Anomalous p (p | #Etilde(F_p)) is allowed: eps_p = (1-1/alpha)^2 and
   ord_p eps_p = 2 ord_p #Etilde(F_p) [steinwuthrich2013, 3.1]; nothing changes in the proof.

## 5. Verification status of the citations (explicit)

- [C1]: text of the authors' preprint of skinnerurban2014 read (Introduction 1.1-1.2;
  3.3.3; 3.5.4-3.5.6; Theorem 3.6.4 with proof and remarks; 3.6.7; Theorem 3.6.9;
  Corollary 3.6.10; Theorem 3.6.11 with proof). The theorem number 3.6.9 is the preprint
  number; the published (Invent. Math. 195) number was not read (yanzhu2025 cites
  "Theorem 3.29" for a statement of this shape). The meaning of "the usual p-adic L-function
  for E" as the Neron-normalised one is taken from [steinwuthrich2013, Theorem 7.5] and the
  consistency with [skinnerurban2014, Theorem 3.6.11(a)]; this identification is the item
  the citation review should confirm (it is load-bearing for the p-adic valuation, not for
  ord_T).
- [C2]: [steinwuthrich2013, Theorem 6.1] read in the accepted author version (journal page
  numbers not compared). The primary source [schneider1985] was not read; its internal
  theorem number is not given. Perrin-Riou's memoir (Mem. Soc. Math. France 17, 1984; abstract
  and introduction read) treats curves with CM only and is not used.
- [C3]: definitions read in [steinwuthrich2013], Sections 2, 3, 4.1, 4.4.

## Bibliography keys used

skinnerurban2014, steinwuthrich2013, schneider1985, kato2004, yanzhu2025, bcdt2001
(schneider1985 added to bsd-research/bib/refs.bib; verification notes of skinnerurban2014 and
steinwuthrich2013 extended with the locators read).

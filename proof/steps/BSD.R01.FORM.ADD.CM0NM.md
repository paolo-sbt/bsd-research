# BSD.R01.FORM.ADD.CM0NM — CM by a non-maximal order, r = 0, additive odd p

Method: an explicit Q-rational isogeny E -> E_1 with End(E_1 tensor Qbar) = O_K, then
BSD.R01.FORM.ADD.CM0B for E_1 (F = K, F^+ = Q; review items (a)-(e) of
bsd-research-ops/ledger/reviews/BSD.R01.FORM.ADD.CM0.verify-proofs.md, Section 4, proved below),
then BSD.R01.FORM.ISO to transfer the p-part from E_1 to E.

## Statement (the ledger statement, verbatim in content)

Let E/Q be an elliptic curve of conductor N with r = r_an(E) <= 1, and let p be an odd prime with
p^2 | N (additive reduction at p). (The notation p*, chi_{p*}, E', omega, rhobar_f and the local types
(PM), (PG), (PGO), (PGS), (Irr) of the ledger statement is not used below.) CM means
End(E tensor Qbar) is an order in an imaginary quadratic field K. Assume E has CM by an order of K
that is not the maximal order O_K, and r_an(E) = 0. Then the p-part of the BSD formula holds for E:

  ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),

with r = r_an(E), Omega_E the Neron period and Reg(E/Q) the Neron-Tate regulator.

**What is proved.** Under these hypotheses: E(Q) and Sha(E/Q) are finite, L(E,1)/Omega_E is a
non-zero rational number, and the displayed identity holds (with r = 0, Reg(E/Q) = 1). The proof
uses neither p^2 | N nor anything about p except that p is odd; it gives the identity for every odd
prime p.

## Conventions

As in BSD.R01.FORM.ISO ("Notation and conventions" and "Definition (p-part of the BSD formula)"):
omega_A is the invariant differential of a global minimal model of an elliptic curve A/Q,
Omega_A = int_{A(R)} |omega_A| (the full real locus), c_l(A) = [A(Q_l) : A_0(Q_l)] (rational
points, = 1 at good l), N_l(A) = #Ens~(F_l), T(A) = A(Q)_tors, Lambda(A) = L^(r)(A,1)/r! with
r = r_an(A), R(A) = Lambda(A) #T(A)^2 / (Omega_A Reg(A) prod_l c_l(A)), Sha(A)(p) the p-primary
part of Sha(A/Q), and P_p(A) means: R(A) is in Q^x and ord_p R(A) = ord_p #Sha(A)(p) (Sha(A)(p)
finite). L(A,s) is entire (BSD.MOD), so r_an(A) is an integer >= 0 and r_an(A) = 0 iff L(A,1) != 0.

We fix Qbar as the algebraic closure of Q in C. For an elliptic curve A/Q, End(A) := End_{Qbar}(A).
For phi in End(A) and s in G_Q = Gal(Qbar/Q), phi^s := s o phi o s^{-1} (on A(Qbar)) is again in
End(A) (A is defined over Q), and s(phi(P)) = phi^s(s(P)).

## Dependencies (ledger)

- BSD.R01.FORM.ADD.CM0B (PROVEN, cited leaf: burungaleflach2023: Corollary 2, with the gloss of
  its statement: Omega(E^+) and Phi_v^+ are the period and local factors of the BSD formula for
  E/F^+ in the normalisation of [milne1972, Theorem 1 and the corollary]).
- BSD.R01.FORM.ISO (PROVEN): parts (a), (c), (d), and its cited (M1) = [milne2006adt, I,
  Lemma 7.1(b)]; also its Step 3 computation mu_l(A, omega_A) = c_l(A) N_l(A)/l.
- BSD.MOD (PROVEN): only to have L(A,s) entire, so that r_an and L(A,1) are defined.

## Cited results

**(S) [silverman2009]** (second edition; locators as used in the PROVEN drafts of this ledger, not
re-read here; all statements classical):
- (S1) Theorem VI.5.1 (uniformisation): for A/C with Weierstrass differential omega there is a
  lattice Lambda (the period lattice of omega) and a complex-analytic group isomorphism
  Phi: C/Lambda -> A(C) with Phi^* omega = dz.
- (S2) Theorem VI.4.1 and Corollary VI.5.3: for lattices Lambda_1, Lambda_2, the holomorphic
  homomorphisms C/Lambda_1 -> C/Lambda_2 are the maps z -> beta z with beta Lambda_1 in Lambda_2;
  under (S1) every isogeny (and the zero map) A_1 -> A_2 of elliptic curves over C is of this form.
- (S3) Proposition III.4.12 and Remark III.4.13.2: for a finite subgroup C of A(Qbar) stable under
  G_Q there is an elliptic curve A/C over Q and a separable isogeny A -> A/C over Q with kernel C.
- (S4) Corollary III.4.11: if phi: A -> A_1 and psi: A -> A_2 are non-constant isogenies over Qbar
  with phi separable and ker phi contained in ker psi, then psi = lambda o phi for a unique isogeny
  lambda: A_1 -> A_2 over Qbar.
- (S5) Section III.5 (Proposition III.5.2, Corollary III.5.6): for phi in End(A), phi^* omega =
  a_phi omega with a_phi in Qbar; phi -> a_phi is an injective ring homomorphism (characteristic 0).
  The same pull-back gives, for an isogeny phi: A_1 -> A_2, a scalar a_phi with
  phi^* omega_2 = a_phi omega_1, and a_{psi o phi} = a_psi a_phi.
- (S6) Corollary III.6.4(b) and Theorem III.7.4: T_ell A is free of rank 2 over Z_ell, and
  End(A) tensor Z_ell -> End(T_ell A) is injective.
- (S7) Proposition III.3.4: A -> Pic^0(A), P -> class of (P) - (O), is a group isomorphism (over Q,
  compatible with G_Q).
- (S8) Appendix C, Section 16: the local Euler factors of L(A,s): (1 - a_l l^{-s} + l^{1-2s})^{-1}
  at good l, (1 - a_l l^{-s})^{-1} at bad l with a_l = 1, -1, 0 for split multiplicative,
  non-split multiplicative, additive reduction.

**(D) [silverman1994, Theorem II.10.5] (Deuring; locator not re-read, as recorded in the bib note).**
If A is defined over a number field L, has CM by O_K and K is not contained in L, then
L(A/L,s) = L(s, psi_{A/L'}) with L' = LK and psi_{A/L'} the Hecke character attached to A/L'.

**(N) [silverman1994, Chapter IV, Section 9] (locator not re-read).** For a minimal Weierstrass
model of A over Z_l, its smooth locus is the identity component of the Neron model, so the group of
F_l-points of the identity component of the special fibre of the Neron model has order N_l(A).

**(M) [milne1972], read in the journal scan (pp. 177-183):**
- (M-a) p. 180, (c): for A of dimension d over a global field L and omega a non-zero invariant
  d-form, lambda_w = 1 for archimedean w and lambda_w = (Nw)^d/n_w for finite w, n_w the order of the
  group of k(w)-points of the identity component of the special fibre of the Neron minimal model;
  tau(A) is the measure of the adele group of A relative to the Tamagawa measure (omega,(lambda_w))
  [Weil, Adeles and algebraic groups, p. 23].
- (M-b) p. 181, (d): zeta_A(s) = prod_w P_{A,w}(Nw^{-s})^{-1} with P_{A,w}(T) = det(1 - T pi_w)
  on (V_l A)^{I_w} = V_l(A_w^0 tensor k(w)), and zeta*_A(s) = zeta_A(s)/tau(A).
- (M-c) p. 182: "(B-S/D) zeta*_A(s) ~ [Sha] |det(<b_i,a_j>)| / ([A(K)_tors][A'(K)_tors]) (s-1)^r
  as s -> 1", A' the Picard variety, a_i, b_j bases of A(K), Pic^0(A) modulo torsion; and the Lemma
  on p. 182: for M connected smooth commutative over F_q of dimension d, P_M(q^{-1}) = #M(F_q)/q^d.
- (M-d) Theorem 1 (p. 182) and the Corollary on p. 183: invariance of (B-S/D) under restriction of
  scalars; this is what [burungaleflach2023, proof of Corollary 2] uses (BSD.R01.FORM.ADD.CM0B
  statement). Not used directly here.
- Weil's definition of the Tamagawa measure is not re-read; it is used only in the explicit form
  (for L = Q, |d_Q| = 1, A projective so the adele group is prod_v A(Q_v)):
  tau(A) = prod_v lambda_v mu_v(A, omega), with mu_v(A, omega) = int_{A(Q_v)} |omega|_v mu_v the
  local integrals of BSD.R01.FORM.ISO, (M3.1) (mu_l(Z_l) = 1, Lebesgue measure at infinity).

**(B) BSD.R01.FORM.ADD.CM0B** = [burungaleflach2023, Corollary 2] with Theorem 1.1, in the wording of
the ledger: E/F over a number field F, CM by O_K, F(E_tors)/K abelian, psi the Hecke character
attached to E/F, L(psi-bar,1) != 0; E defined over a subfield F^+ of F that is the fixed field of an
involution of F inducing complex conjugation on K. Then E(F^+) and Sha(E/F^+) are finite and
L(E/F^+,1)/Omega(E^+) = (#Sha(E/F^+)/#E(F^+)^2) prod_v #Phi_v^+, Omega(E^+) and Phi_v^+ being the
period and local factors of the BSD formula for E/F^+ in the normalisation of [milne1972].

## Proof

Let (E, p) satisfy the hypotheses. Let omega = omega_E and write a_phi as in (S5).

### Lemma G (Galois action on endomorphisms)

Let A/Q have End(A) isomorphic to an order of K. Then O_A := {a_phi : phi in End(A)} is a subring of
Qbar isomorphic to End(A), its fraction field is K (the unique quadratic subfield of Qbar isomorphic
to K), and a_{phi^s} = s(a_phi) for s in G_Q. Consequently: for s in G_K, phi^s = phi, i.e.
s(phi(P)) = phi(s(P)) for all P in A(Qbar); for s not in G_K, a_{phi^s} is the conjugate of a_phi.

Proof. (S5) gives the injective ring homomorphism. Since omega_A is defined over Q, applying s to the
coefficients of phi^* omega_A = a_phi omega_A gives (phi^s)^* omega_A = s(a_phi) omega_A. In
detail: on a Weierstrass model over Q, omega_A = dx/(2y + a_1 x + a_3); write phi = (f,g) with f, g
in Qbar(A), so phi^* omega_A = df/(2g + a_1 f + a_3) = a_phi dx/(2y + a_1 x + a_3); s acts on
Qbar(A) and on its differentials through the coefficients, fixing x, y, dx and the a_i, and commutes
with d (d is defined over Q); phi^s = (f^s, g^s), so applying s gives (phi^s)^* omega_A =
s(a_phi) omega_A. If s fixes K pointwise then a_{phi^s} = a_phi, so phi^s = phi by
injectivity. QED

### Step 0 (the isogeny E -> E_1 and the CM of E_1)

**0.1 (the lattice).** By (S1) let Phi: C/Lambda -> E(C) with Phi^* omega = dz. By (S2), for
phi in End(E), Phi^{-1} o phi o Phi is z -> beta z with beta Lambda in Lambda, and pulling back dz
gives beta = a_phi. So O_E Lambda is contained in Lambda. O_E is an order of K isomorphic to
End(E); a ring isomorphism between orders of K extends to an automorphism of K, which maps O_K to
O_K, so O_E is not maximal by hypothesis, and O_E = Z + f O_K with an integer f >= 2 (every order of K has this form). Write
O_K = Z + Z tau. Fix 0 != lambda_0 in Lambda; Q-span(Lambda) contains K lambda_0, which has
Q-dimension 2, so Q-span(Lambda) = K lambda_0.

**0.2 (the subgroup C).** Put M := Lambda + tau Lambda. Since tau^2 = Tr(tau) tau - N(tau), M is
an O_K-module, M = O_K Lambda, and f M = f Lambda + f tau Lambda is contained in Lambda (as
f tau is in O_E). So Lambda is contained in M, which is contained in f^{-1} Lambda; M is a lattice and
C := Phi(M/Lambda) is a subgroup of E[f] = Phi(f^{-1}Lambda/Lambda) of order [M : Lambda]. Let
phi in End(E) with a_phi = f tau. Then Phi^{-1}(phi(E[f])) = (f tau f^{-1} Lambda + Lambda)/Lambda
= M/Lambda, i.e. C = phi(E[f]). All points of E[f] are in E(Qbar), so C is a finite subgroup of
E(Qbar).

**0.3 (C is G_Q-stable).** Let s in G_Q. E[f] is G_Q-stable. If s in G_K, then phi^s = phi
(Lemma G), so s(C) = s(phi(E[f])) = phi^s(s(E[f])) = phi(E[f]) = C. If s is not in G_K, then
a_{phi^s} = f tau-bar = f Tr(tau) - f tau (Lemma G), so phi^s = [f Tr(tau)] - phi by injectivity
of (S5); on E[f], [f Tr(tau)] = 0, so phi^s = -phi on E[f], and s(C) = phi^s(E[f]) = -phi(E[f]) = C.

**0.4 (E_1).** By (S3) there is an elliptic curve E_1 = E/C over Q and a separable isogeny
pi: E -> E_1 over Q with kernel C. By (S1), (S2) for E_1 (with its differential omega_1 = omega_{E_1}
and lattice Lambda_1), Phi_1^{-1} o pi o Phi is z -> alpha z with alpha Lambda in Lambda_1 and
alpha = a_pi; its kernel is alpha^{-1} Lambda_1 / Lambda = M/Lambda, so Lambda_1 = alpha M.

**0.5 (End(E_1) = O_K).** (i) Upper bound: for psi in End(E_1), as in 0.1, a_psi Lambda_1 is in
Lambda_1, i.e. a_psi M in M. So a_psi lies in {beta : beta M in M}, which is contained in
{beta : beta K lambda_0 in K lambda_0} = K (Q-span(M) = K lambda_0) and consists of elements integral
over Z (Cayley-Hamilton for the Z-linear endomorphism z -> beta z of the free rank-2 module M).
Hence O_{E_1} is contained in O_K. (ii) Lower bound: let gamma in O_K, gamma != 0, and let
phi_gamma in End(E) with a = f gamma (f gamma is in O_E). The isogeny chi = pi o phi_gamma: E -> E_1
is z -> alpha f gamma z analytically. Its kernel contains E[f]: for z in f^{-1}Lambda,
alpha f gamma z is in alpha gamma Lambda, contained in alpha M = Lambda_1. By (S4) applied to [f]
(separable), chi = chi' o [f] with chi': E -> E_1 over Qbar, analytically z -> alpha gamma z. The
kernel of chi' contains C = ker pi: for z in M, alpha gamma z is in alpha M = Lambda_1. By (S4)
again, chi' = psi o pi with psi in End(E_1), and a_psi alpha = alpha gamma, so a_psi = gamma.
Hence O_K is contained in O_{E_1}. So End(E_1) is isomorphic to O_{E_1} = O_K: **E_1/Q has CM by the
maximal order O_K.** By Lemma G for E_1, every endomorphism of E_1 commutes with G_K, so
End_K(E_1) = End(E_1) = O_K (an endomorphism fixed by G_K is defined over K, [silverman2009,
Chapter I, Section 3, and Exercise 1.12], locator not re-read; only the commutation is used in
Step 1(b) below).

**0.6 (r_an).** By BSD.R01.FORM.ISO(a) applied to pi, r_an(E_1) = r_an(E) = 0, so L(E_1,1) != 0,
and rk E_1(Q) = rk E(Q).

### Step 1 (the hypotheses of BSD.R01.FORM.ADD.CM0B for E_1, F = K, F^+ = Q)

(a) **F = K, CM by O_K.** E_1 base-changed to K is an elliptic curve over the number field K whose
endomorphism ring (over Kbar = Qbar, and also over K) is O_K, the maximal order of K (Step 0.5).

(b) **K(E_1,tors)/K is abelian.** Fix a prime ell. By (S6), V := T_ell E_1 tensor Q_ell is a
Q_ell-vector space of dimension 2 on which K_ell := O_K tensor Q_ell = K tensor Q_ell acts
faithfully (injectivity in (S6), tensored with Q). K_ell is either a quadratic field extension of
Q_ell or Q_ell x Q_ell (K/Q is separable). In the first case V is a K_ell-vector space of dimension
1; in the second, V = e_1 V + e_2 V for the two idempotents, both summands non-zero by faithfulness,
hence both of Q_ell-dimension 1. In both cases V is free of rank 1 over K_ell, so the centraliser of
K_ell in End_{Q_ell}(V) is End_{K_ell}(K_ell) = K_ell, a commutative ring. For s in G_K, the action
rho(s) of s on T_ell E_1 commutes with every endomorphism (Lemma G: s(psi(P)) = psi(s(P))), hence
rho(s) lies in the commutative group K_ell^x; so G_K acts on T_ell E_1, hence on
E_1[ell^infty] (E_1[ell^n] = T_ell/ell^n T_ell as G_K-modules), through an abelian quotient. The
torsion subgroup is the direct sum over ell of E_1[ell^infty], so Gal(K(E_1,tors)/K) embeds into the
product over ell of these abelian images: it is abelian.

(c) **L(psi-bar,1) != 0.** Let psi = psi_{E_1/K} be the Hecke character attached to E_1/K (= the
"psi attached to E/F" of (B) with F = K). By (D) with L = Q (K is not contained in Q, L' = K),
L(E_1/Q, s) = L(s, psi). L(E_1,s) has real Dirichlet coefficients and is entire (BSD.MOD), so
L(E_1,1) is real, and L(psi,1) = L(E_1,1) != 0 (Step 0.6). If psi-bar denotes the complex
conjugate character, L(psi-bar, s) and conj(L(psi, conj s)) have the same Dirichlet series, so they
agree (analytic continuation) and L(psi-bar,1) = conj L(psi,1) != 0. If psi-bar denotes psi composed
with the conjugation c of K, then L(psi o c, s) = L(psi, s) (c permutes the ideals of O_K preserving
norms), and again L(psi-bar,1) = L(psi,1) != 0. Either reading gives L(psi-bar,1) != 0.

(d), (e) **F^+ = Q and the normalisation.** The non-trivial automorphism c of F = K is an involution
inducing complex conjugation on K; its fixed field is Q, and E_1 is defined over Q = F^+. So (B)
applies: E_1(Q) and Sha(E_1/Q) are finite and

  (1.1) L(E_1/Q,1)/Omega(E_1^+) = (#Sha(E_1/Q)/#E_1(Q)^2) prod_v #Phi_v^+,

where (gloss of (B)) Omega(E_1^+) and Phi_v^+ are the period and the local factors of the BSD formula
for E_1/Q in Milne's normalisation; i.e. (1.1) is the statement (M-c) for A = E_1 over Q with
r = 0. We make this explicit (Lemma M) and obtain the classical normalisation.

**Lemma M.** For an elliptic curve A/Q: (i) Milne's zeta_A(s) equals L(A,s); (ii)
tau(A) = Omega_A prod_l c_l(A); (iii) if rk A(Q) = 0, (M-c) for A is the identity
L(A,1)/(Omega_A prod_l c_l(A)) = #Sha(A/Q)/#A(Q)^2.

Proof. (i) For l good, P_{A,l}(T) = det(1 - T Frob | V_ell A) = 1 - a_l T + l T^2 (V_ell unramified).
For l bad, (M-b) uses V_ell of the identity component Ens~ of the special fibre of the Neron model
((N)); Ens~ is G_m, the non-split torus, or G_a, of dimension 1, and P(T) = 1 - T, 1 + T, 1
respectively, which are the factors of (S8) (a_l = 1, -1, 0). [Check of the values at T = 1/l with
(M-c), Lemma on p. 182: P(1/l) = #Ens~(F_l)/l = N_l(A)/l, which equals (1 - a_l/l) with
N_l = l - 1, l + 1, l, as in BSD.R01.FORM.ISO, Step 1.] So zeta_A(s) = L(A,s).
(ii) tau(A) does not depend on omega (product formula); take omega = omega_A. At infinity,
lambda = 1 and mu_infinity(A, omega_A) = int_{A(R)} |omega_A| = Omega_A (the whole real locus, as
the adele group contains A(R)). At a prime l, lambda_l = l/n_l with n_l = N_l(A) by (N), and
mu_l(A, omega_A) = c_l(A) N_l(A)/l (BSD.R01.FORM.ISO, Step 3, proved there for the minimal model);
so lambda_l mu_l = c_l(A). Hence tau(A) = Omega_A prod_l c_l(A) (a finite product; the factor is 1
at good l). (iii) With r = 0 the determinant is empty (= 1), A' = Pic^0(A) is isomorphic to A over Q
by (S7), so [A(Q)_tors][A'(Q)_tors] = #A(Q)^2, and zeta*_A(s) -> L(A,1)/tau(A) as s -> 1 (L(A,s)
is entire). QED

So (1.1) reads, with Omega(E_1^+) = Omega_{E_1} and #Phi_v^+ = c_v(E_1) = [E_1(Q_v) : E_1,0(Q_v)]
(the rational component group, which is what Milne's lambda_v mu_v produces; review item (e)):

  (1.2) L(E_1,1) #E_1(Q)^2 / (Omega_{E_1} prod_l c_l(E_1)) = #Sha(E_1/Q).

**Remark (robustness at odd p).** If Omega(E_1^+) were instead read as the integral over the
identity component E_1(R)^0, it would differ from Omega_{E_1} by c_infinity = #E_1(R)/E_1(R)^0 in
{1, 2}, a unit at odd p; the conclusion below is for odd p only, so it is unaffected. The local
factors are fixed by (M-a) as c_l (rational points), as computed in Lemma M(ii).

### Step 2 (p-part for E_1)

E_1(Q) is finite, so rk E_1(Q) = 0, Reg(E_1) = 1, T(E_1) = E_1(Q), and Lambda(E_1) = L(E_1,1)
(r_an(E_1) = 0). By (1.2), R(E_1) = #Sha(E_1/Q), a positive integer, in Q^x, and since Sha(E_1/Q)
is finite, ord_p R(E_1) = ord_p #Sha(E_1/Q) = ord_p #Sha(E_1)(p). So P_p(E_1) holds, with
Sha(E_1)(p) finite.

### Step 3 (transfer to E by BSD.R01.FORM.ISO)

Let pi^: E_1 -> E be the dual isogeny of pi (defined over Q). Apply BSD.R01.FORM.ISO to
phi = pi^ and the odd prime p: by ISO(c), Sha(E)(p) is finite; by ISO(d), P_p(E_1) implies P_p(E).
Moreover Sha(E/Q) is finite by [milne2006adt, I, Lemma 7.1(b)] (= (M1) of BSD.R01.FORM.ISO), since
Sha(E_1/Q) is finite and E, E_1 are isogenous; and rk E(Q) = rk E_1(Q) = 0 (ISO(a), Step 0.6), so
E(Q) is finite, Reg(E/Q) = 1 and E(Q)_tors = E(Q). With r = r_an(E) = 0, Lambda(E) = L(E,1) =
L^(r)(E,1)/r!. P_p(E) says: R(E) = L(E,1) #E(Q)_tors^2/(Omega_E prod_l c_l) is a non-zero rational
number (so L(E,1)/Omega_E is in Q^x) and ord_p R(E) = ord_p #Sha(E)(p) = ord_p #Sha(E/Q).
Rearranged (all factors non-zero rationals):

  ord_p( L^(r)(E,1)/(r! Omega_E Reg(E/Q)) ) = ord_p( L(E,1)/Omega_E )
    = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),

which is the leaf identity. QED

## Remarks

- The thirteen rational CM j-invariants [silverman1994, Appendix A, Section 3] contain four with a
  non-maximal order: 54000 (disc. -12), 287496 (-16), -12288000 (-27), 16581375 (-28). The proof
  does not use this list; it works for any conductor f >= 2 of the order.
- The maximal-order case (case C1 of the plan
  bsd-research-ops/ledger/plans/BSD.R01.FORM.ADD.n-bsd-r01-form-add-plan-9e41b3.json) is not part of
  this leaf; in that plan it is assigned to the cited child for burungaleflach2023 Corollary 2 and
  its integration argument (items (a)-(e) above apply verbatim to a curve with CM by O_K, with
  E_1 = E and no isogeny).
- Additivity of the reduction at p (p^2 | N) is not used.

## Hypotheses and dependencies

- Ledger: BSD.R01.FORM.ADD.CM0B, BSD.R01.FORM.ISO (parts (a), (c), (d), Step 3 and (M1)),
  BSD.MOD.
- Sources: burungaleflach2023 Corollary 2 (through BSD.R01.FORM.ADD.CM0B only); milne1972 pp. 180-182
  (read); silverman2009 and silverman1994 locators as listed (not re-read); milne2006adt I Lemma
  7.1(b) (read for BSD.R01.FORM.ISO).
- No computation.

## Review points (declared, not gaps in the argument)

1. Weil's Tamagawa measure is used in the explicit form tau(A) = prod_v lambda_v mu_v(A, omega)
   for A/Q (Weil's text not re-read); this is the standard meaning of [milne1972, p. 180] and is
   consistent with Milne's own consistency check zeta*_A/L* -> 1 on p. 182.
2. The identification "Omega(E^+), Phi_v^+ = Milne's factors" is the gloss of the statement of
   BSD.R01.FORM.ADD.CM0B (accepted by its review); Lemma M computes those factors.
3. The textbook locators of (S), (D), (N) are not re-read (classical statements).

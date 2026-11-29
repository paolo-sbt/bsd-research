# Lemmas for the coverage table: denominators (M2), the Gross-Zagier identity (GZ1), the 2-part in rank 0 (P2)

Status: CLAIMED, pending review. Every statement below is either proved in full here, or reduced to a
numbered statement recorded in `bsd-research/research/lit/` or to an accepted proof file under
`bsd-research/proof/steps/`. Places where a locator is not yet recorded in lit are marked
`CITE-GAP`. No numerical value is asserted in this file. Section 5 (rank 1, 2-part) is a conditional
lemma followed by an explicit list of what is open.

All paths are relative to the folder that contains `bsd-research/`.

Contents: 1 notation; 2 Lemmas N, P, R0, R1a; 3 Lemmas T and GZ1; 4 Lemma S2; 5 Lemma R1b and
"Open: rank-1 2-part"; 6 table of gaps; 7 citations and CITE-GAP list.

## 1. Notation and normalisations

Throughout, E is an elliptic curve over Q given by a global minimal Weierstrass equation
y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6 with integer a_i, N its conductor, f the newform of
weight 2 and level N with L(E,s) = L(f,s) (`bsd-research/proof/steps/BSD.MOD.md`), w(E) the root
number.

* **Neron differential.** omega_E = dx/(2y + a1 x + a3), the invariant differential of the global
  minimal model. It is unique up to sign. (SF1) It generates the module of invariant differentials of
  the Neron model of E over Z; this is the differential omega of ars2006 Section 2 and of
  grosszagier1986ch4, Ch. V Section 2, p. 310.
* **Period lattice.** Lambda_E = { integral of omega_E over sigma : sigma in H_1(E(C), Z) }.
  By `bsd-research/proof/steps/BSD.R01.FORM.RAT1.md` Lemma 4: Lambda_E is stable under complex
  conjugation; Lambda_E cap R = Z Omega_1 and Lambda_E cap iR = Z i Omega_2 with Omega_1, Omega_2 > 0;
  the uniformisation xi: C/Lambda_E -> E(C) has xi^* omega_E = dz and commutes with complex
  conjugation; E(R)^0 = xi(R/Z Omega_1).
* **Real period.** n_inf = [E(R) : E(R)^0] in {1, 2} and Omega_E = integral over E(R) of |omega_E| =
  n_inf Omega_1 (RAT1 Lemma 4).
* **Area.** area(E) = covolume of Lambda_E in C = R^2. ||omega_E||^2 = integral over E(C) of
  |omega_E ^ conj(omega_E)|, as in grosszagier1986ch4, Ch. V Section 2, p. 310.
* **Height.** hhat(P) = lim 4^{-n} h_x(2^n P), h_x(P) = log max(|a|, |b|) for x(P) = a/b in lowest
  terms. This is the canonical height attached to the divisor 2(O), the normalisation of the
  "Normalisations" paragraph of RAT1, and the normalisation of `ellheight` (twice the height of
  silverman1986 VIII.9). Reg(E/Q) is the determinant of the pairing with <P,P> = hhat(P); in rank 1,
  Reg = hhat(G) for a generator G of E(Q) modulo torsion; in rank 0, Reg = 1.
* **Analytic order of Sha.** T = E(Q)_tors, c_q = c_q(E) the Tamagawa number at q, r = r_an(E), and
  S_an(E) = L^(r)(E,1) #T^2 / (r! Omega_E Reg(E/Q) prod_q c_q) (miller2011 Definition 1.1).
  BSD(E,p) means: rank E(Q) = r, Sha(E/Q)[p^infty] is finite, S_an(E) is rational, and
  ord_p #Sha(E/Q)[p^infty] = ord_p S_an(E).
* **Curve of the class.** E0 denotes the curve of an isogeny class on which the computation is done;
  in the coverage table it is curve number 1 of the Cremona class. E_opt denotes the optimal curve of
  the class and phi_opt: X_0(N) -> E_opt the optimal parametrisation (ars2006 Section 2), defined over
  Q with phi_opt(infinity) = 0.
* **Modular symbols.** For r in Q, I(r) = 2 pi i times the integral of f from r to i infinity
  (RAT1 Lemma 2(a)); I(r) exists and L(f,1) = -I(0) (RAT1 Lemma 2(c) with the trivial character:
  L(f,1) = 2 pi times the integral over (0, infinity) of f(iy) dy).

Standard facts used without proof (each elementary or textbook; locators requested in Section 7):
(SF1) above; (SF2) two Weierstrass equations of the same curve over Q differ by a change of
variables with u in Q^x, and Delta' = u^{-12} Delta; hence an integral equation with
0 <= ord_p Delta < 12 is minimal at p; (SF3) a global minimal equation exists over Q; (SF4) the
Neron mapping property: a Q-morphism between elliptic curves extends to their Neron models over Z;
(SF5) Mordell's theorem: E(Q) is finitely generated; (SF6) the Kummer sequence
0 -> E[2] -> E -> E -> 0 and its long exact cohomology sequence over Q and over each Q_v.

## 2. Period lattice, parametrisation, denominator bounds (gap M2)

### Lemma N (shape of the lattice)

Let iota = [Lambda_E : Z Omega_1 + Z i Omega_2]. Then:
(a) iota n_inf = 2. More precisely, either n_inf = 2 and Lambda_E = Z Omega_1 + Z i Omega_2, or
n_inf = 1 and Lambda_E = Z Omega_1 + Z (Omega_1 + i Omega_2)/2.
(b) area(E) = Omega_1 Omega_2 / iota = Omega_E Omega_2 / 2.
(c) ||omega_E||^2 = 2 area(E) = Omega_E Omega_2 = n_inf Omega_1 Omega_2.
(d) Omega_2 = 2 area(E)/Omega_E.

*Proof.* (a) For lambda in Lambda_E, lambda - conj(lambda) = 2i Im(lambda) lies in
Lambda_E cap iR = Z i Omega_2, so Im(Lambda_E) is a subgroup of (Omega_2/2) Z containing Omega_2 Z.
A point xi(z) is real iff conj(z) - z lies in Lambda_E, iff 2 Im z lies in Omega_2 Z. As i Omega_2 is
in Lambda_E, E(R) is the image of R together with R + i Omega_2/2, and the image of R is E(R)^0. So
n_inf = 1 iff R + i Omega_2/2 is contained in R + Lambda_E, iff Im(Lambda_E) = (Omega_2/2) Z.

Case Im(Lambda_E) = Omega_2 Z. For lambda in Lambda_E choose k with Im(lambda - k i Omega_2) = 0;
then lambda - k i Omega_2 is in Lambda_E cap R = Z Omega_1. So Lambda_E = Z Omega_1 + Z i Omega_2,
iota = 1 and n_inf = 2.

Case Im(Lambda_E) = (Omega_2/2) Z. Take lambda_0 in Lambda_E with Im(lambda_0) = Omega_2/2. Then
lambda_0 + conj(lambda_0) = 2 Re(lambda_0) is in Z Omega_1. If Re(lambda_0) were in Z Omega_1, then
i Omega_2/2 would lie in Lambda_E cap iR, which is false. So Re(lambda_0) is in Omega_1/2 + Z Omega_1,
and after subtracting a multiple of Omega_1 we may take lambda_0 = (Omega_1 + i Omega_2)/2. For any
lambda, subtracting a multiple of lambda_0 makes it real, so Lambda_E = Z Omega_1 + Z lambda_0, and
i Omega_2 = 2 lambda_0 - Omega_1 shows iota = 2. Here n_inf = 1.

(b) The covolume of Z Omega_1 + Z i Omega_2 is Omega_1 Omega_2 and the index is iota; use (a) and
Omega_E = n_inf Omega_1.
(c) Under xi, omega_E = dz and dz ^ conj(dz) = -2i dx ^ dy, so |omega_E ^ conj(omega_E)| = 2 dx dy
and ||omega_E||^2 = 2 area(E). (This is the reading of the source: grosszagier1986ch4, Ch. I (6.5),
defines ||omega_f||^2 as the integral of omega_f ^ i conj(omega_f) and states that it equals
8 pi^2 (f,f); with omega_f = 2 pi i f dz one has omega_f ^ i conj(omega_f) = 8 pi^2 |f|^2 dx dy.)
(d) is (b) rewritten. QED.

Remark (hidden hypothesis (iii) of the referee report). Any certified enclosures of Omega_E and of
area(E) give a certified enclosure of Omega_2 by (d), and Omega_1 = Omega_E/n_inf. So the lemmas below
need from the period computation only: correct enclosures of Omega_E and area(E), and the exact value
of n_inf. The correctness of the AGM formulas used by `bsd-research/scripts/s15_period.py` for these
two numbers is an input of that script (cremona1997 Section 3.7; CITE-GAP C5), not of this file.

### Lemma P (a parametrisation of E0 with controlled constant)

Hypotheses.
(i) c_opt = +-1, where phi_opt^* omega_{E_opt} = c_opt 2 pi i f(z) dz.
(ii) psi: E_opt -> E0 is an isogeny over Q of degree n >= 1 (n = 1 and psi = id if E0 = E_opt).

Conclusion. pi_0 = psi o phi_opt: X_0(N) -> E0 is a non-constant morphism over Q with
pi_0(infinity) = 0 and pi_0^* omega_{E0} = c_0 2 pi i f(z) dz, where c_0 is a non-zero integer
dividing n. In particular c_0 = +-1 if E0 = E_opt; and c_0 divides M0 whenever M0 is a multiple of n.

*Proof.* By (SF4) psi extends to a morphism of Neron models over Z, and by (SF1) the invariant
differentials of these Neron models are Z omega_{E_opt} and Z omega_{E0}. Hence
psi^* omega_{E0} = a omega_{E_opt} with a in Z, and a != 0 because psi is separable (characteristic 0).
The same holds for the dual isogeny: psihat^* omega_{E_opt} = b omega_{E0} with b in Z. Since
psihat o psi = [n] and [n]^* omega = n omega, we get ab = n. Then pi_0(infinity) = psi(0) = 0 and
pi_0^* omega_{E0} = phi_opt^*(a omega_{E_opt}) = a c_opt 2 pi i f dz. So c_0 = a c_opt = +-a divides n.
QED.

Where the hypotheses come from.
* (i): ars2006 Theorem 2.6 (p. 619, Cremona): "If E is an optimal elliptic curve over Q with conductor
  at most 130000, then c_E = 1", with c_E = |c| and phi_E^* omega = c 2 pi i f dz. **Its proof for
  N < 60000 is ars2006 Theorem 5.2 (Appendix, p. 633), which is a computer verification** (period
  lattices computed from modular symbols to a stated precision; the code is not certified in the
  text). It is cited here as a numbered theorem of a refereed paper; every result of this file that
  uses (i) inherits this dependence.
* (ii): ars2006 Theorem 5.2 (p. 633): for N < 60000 the optimal curve of each class is the curve
  numbered 1 in Cremona's tables, except 990h. For 5000 <= N < 10000 and E0 = curve 1 this gives
  E0 = E_opt, n = 1, c_0 = +-1. For another curve E0 of the class, take for psi an isogeny of degree
  M_{i,1} from the list of `ellisomat(E0)`, where E_i is the member of the list that is
  Q-isomorphic to curve 1 (an exact comparison of a-invariants); then n divides
  M0 := lcm of the column of E0. The completeness of the list of `ellisomat` is not used: only that
  the optimal curve occurs in it, which is checked.

### Lemma R0 (rank 0: the denominator of L(E0,1)/Omega_{E0})

Hypotheses: (i), (ii) of Lemma P; M0 a positive multiple of n (M0 = 1 allowed when E0 = E_opt);
S a non-empty finite set of primes p = 1 mod N; g = gcd over p in S of p + 1 - a_p(E0).

Conclusion. M0 g L(E0,1)/Omega_1 is an integer. Hence

x := L(E0,1)/Omega_{E0} = n0/(n_inf M0 g) with n0 in Z,

and x != 0 iff n0 != 0. If J is an interval containing x and exactly one integer n has
n/(n_inf M0 g) in J, then x = n/(n_inf M0 g).

*Proof.* Apply RAT1 Lemma 3 to the covering pi_0 of Lemma P, with c = c_0 and Lambda = Lambda_{E0}.
(RAT1 Lemma 3 is stated and proved for an arbitrary covering pi: X_0(N) -> E over Q with
pi^* omega = c 2 pi i f dz, c a non-zero integer, every r in Q and every prime p = 1 mod N; it uses
no hypothesis on the rank or the root number.) For each p in S, (p + 1 - a_p) I(0) lies in
c_0^{-1} Lambda_{E0}. The integer g is an integral combination of the numbers p + 1 - a_p, so
g I(0) lies in c_0^{-1} Lambda_{E0}. Now I(0) = -L(f,1) = -L(E0,1) is real. So c_0 g L(E0,1) lies in
Lambda_{E0} cap R = Z Omega_1. As c_0 divides n and n divides M0, M0 g L(E0,1)/Omega_1 is an integer.
The formula for x follows from Omega_{E0} = n_inf Omega_1. The last sentence is immediate, since x
itself is of the form n/(n_inf M0 g). QED.

Remarks. (1) Any set S works; the scripts use the first 20 primes p = 1 mod N. (2) The numbers
M0, g, n_inf are exact integer computations. (3) The lemma does not use the value of L(E0,1), the
rank, or any floating-point number. (4) Attribution: the argument of RAT1 Lemma 3 is Manin's
(manin1972 Theorem 3.5, pp. 34-35, with the remark on p. 35 that all primes l = 1 mod N are
admissible). It is proved in full in RAT1, so no statement of manin1972 is used.

### Lemma R1a (the twist datum)

Hypotheses: (i), (ii) of Lemma P; M0, S, g as in Lemma R0; D < 0 an odd fundamental discriminant
(so D = 1 mod 4, squarefree) with gcd(D, N) = 1.

Conclusion. q_1 := sqrt|D| L(E0^D, 1)/Omega_2 satisfies M0 g q_1 in Z, where E0^D is the quadratic
twist of E0 by Q(sqrt D) and Omega_2 is the generator of Lambda_{E0} cap iR, divided by i (the lattice
of E0, not of the twist). If J is an interval containing q_1 and exactly one integer j has
j/(M0 g) in J, then q_1 = j/(M0 g).

*Proof.* Let eps = (D/.), a primitive odd quadratic character of conductor |D|. By RAT1 Lemma 1
(which uses only gcd(D,N) = 1 and D odd fundamental), L(E0^D, s) = L_eps(f, s). By RAT1 Lemma 2(c),
G_eps L_eps(f,1) = -X with X = sum over a mod |D| of eps(a) I(a/|D|), G_eps = eta i sqrt|D|,
eta = +-1, and L_eps(f,1) is real. So X = -eta i sqrt|D| L(E0^D,1) is purely imaginary. By RAT1
Lemma 3 for pi_0 and each p in S, (p + 1 - a_p) I(a/|D|) lies in c_0^{-1} Lambda_{E0} for every a;
hence g X lies in c_0^{-1} Lambda_{E0}, and being purely imaginary, c_0 g X lies in
Lambda_{E0} cap iR = Z i Omega_2. Therefore c_0 g sqrt|D| L(E0^D,1)/Omega_2 is an integer, and c_0
divides M0. QED.

Remark. Lemma R1a holds for either root number of E0. By Lemma T(e) below,
q_1 = n_inf L(E0^D,1)/Omega_{E0^D}, so R1a is Lemma R0 for the twist with an explicit denominator
that does not require the Manin constant of the twist.

## 3. The Gross-Zagier identity (gap GZ1)

### Lemma T (minimal model, Neron differential and periods of the twist)

Let E be as in Section 1 and D = 1 mod 4 a squarefree integer, D != 1, with gcd(D, N) = 1. Put
a2' = a2 D + a1^2 (D-1)/4, a4' = a4 D^2 + a1 a3 (D^2-1)/2, a6' = a6 D^3 + a3^2 (D^3-1)/4 and let

W_D : Y^2 + a1 X Y + a3 Y = X^3 + a2' X^2 + a4' X + a6'.

(a) W_D has integer coefficients, b2(W_D) = D b2, b4(W_D) = D^2 b4, b6(W_D) = D^3 b6,
c4(W_D) = D^2 c4, Delta(W_D) = D^6 Delta.
(b) phi: W_D -> E, x = X/D, 2y + a1 x + a3 = (2Y + a1 X + a3)/(D sqrt D), is an isomorphism over
Q(sqrt D) with phi^sigma = [-1] o phi for the non-trivial automorphism sigma. So W_D is a model of
the quadratic twist E^D, and phi^* omega_E = sqrt(D) omega_{W_D}, omega_{W_D} = dX/(2Y + a1 X + a3).
(c) W_D is a global minimal equation of E^D. Hence omega_{E^D} = +-omega_{W_D}.
(d) Lambda_{E^D} = Lambda_E / sqrt(D).
(e) If D < 0: Lambda_{E^D} cap R = Z Omega_2/sqrt|D|, Lambda_{E^D} cap iR = Z i Omega_1/sqrt|D|,
n_inf(E^D) = n_inf(E), Omega_{E^D} = n_inf(E) Omega_2/sqrt|D|, and
sqrt|D| Omega_E Omega_{E^D} = n_inf^2 Omega_1 Omega_2 = 2 n_inf area(E).

*Proof.* (a) D = 1 mod 4 gives D^2 = 1 mod 8 and D^3 = 1 mod 4, so a2', a4', a6' are integers. Then
b2' = a1^2 + 4a2' = D(a1^2 + 4a2), b4' = 2a4' + a1 a3 = D^2(2a4 + a1 a3),
b6' = a3^2 + 4a6' = D^3(a3^2 + 4a6), b8' = (b2' b6' - b4'^2)/4 = D^4 b8. c4 = b2^2 - 24 b4 and
Delta = -b2^2 b8 - 8 b4^3 - 27 b6^2 + 9 b2 b4 b6 are homogeneous of weights 4 and 12 when b_k has
weight k, and b_k' = D^{k/2} b_k.
(b) W_D is (2Y + a1 X + a3)^2 = 4X^3 + b2' X^2 + 2 b4' X + b6' and E is
(2y + a1 x + a3)^2 = 4x^3 + b2 x^2 + 2 b4 x + b6. With X = D x the right side of W_D is D^3 times
that of E, so phi is well defined, invertible, and sends the point at infinity to the point at
infinity. Conjugation changes the sign of 2y + a1 x + a3, which is the negation of E. Finally
phi^* (dx/(2y + a1 x + a3)) = (dX/D) (D sqrt D)/(2Y + a1 X + a3).
(c) Let p be a prime. If p | D, then p is odd and p does not divide N, so p does not divide Delta
(E has good reduction at p and the equation is minimal); thus ord_p Delta(W_D) = 6 < 12 and W_D is
minimal at p by (SF2). If p does not divide D: let W' be a global minimal equation of E^D (SF3) and
apply the construction of (a), (b) to W' and the same D. The result W'' is an integral equation
with Delta(W'') = D^6 Delta_min(E^D); it is a model of the twist of E^D by Q(sqrt D), which is
isomorphic to E over Q (the composite of the two isomorphisms over Q(sqrt D) commutes with sigma).
Since W'' is an integral equation of E and W_D an integral equation of E^D, (SF2) gives
ord_p Delta_min(E) <= ord_p Delta(W'') = ord_p Delta_min(E^D) <= ord_p Delta(W_D) = ord_p Delta_min(E).
So ord_p Delta(W_D) = ord_p Delta_min(E^D) and W_D is minimal at p. The invariant differential of a
global minimal equation is unique up to sign.
(d) phi induces an isomorphism on H_1( . , Z) and the integral of omega_{W_D} over gamma is
(1/sqrt D) times the integral of omega_E over phi(gamma).
(e) With sqrt(D) = +-i sqrt|D|, an element lambda/(i sqrt|D|) of Lambda_{E^D} is real iff lambda is
purely imaginary, and purely imaginary iff lambda is real. Multiplication by 1/(i sqrt|D|) is a
similarity that exchanges the two axes, so the index iota of Lemma N is the same for Lambda_{E^D} and
Lambda_E, and n_inf(E^D) = n_inf(E) by Lemma N(a). The last identities follow from Lemma N(c). QED.

Remark. Lemma T(c), (e) is the assertion of grosszagier1986ch4 (Ch. V, p. 312, "Passage to Theorem
(7.3)"): omega' = omega/sqrt|D| is the Neron differential of the twist, and
||omega||^2/|D|^{1/2} = [E(R):E(R)^0] Omega Omega', with Omega = Omega_1 and Omega' = Omega_2/sqrt|D|.
Here it is proved, for D = 1 mod 4 squarefree and prime to N, and the identity is Lemma N(c).

### Lemma GZ1 (corrected form; conclusions for odd p)

Hypotheses.
(G1) E0 is the optimal curve of its class, and its Manin constant is 1 (hypothesis (i) of Lemma P;
for N < 60000 and E0 = curve 1 both are ars2006 Theorems 2.6 and 5.2, computer verification).
(G2) w(E0) = -1 and L'(E0,1) != 0.
(G3) D < -4 is a fundamental discriminant with gcd(D, 2N) = 1 and every prime dividing N splits in
K = Q(sqrt D).
(G4) L(E0^D, 1) != 0.
(G5) (height normalisation) The canonical height hhat_K of grosszagier1986ch4 Ch. V Theorem (2.1)
restricts on E0(Q) to 2 theta hhat, with hhat as in Section 1 and theta a constant independent of E0
and D. By the "Normalisations" paragraph of RAT1 (heights attached to 2(O), with the absolute
values of grosszagier1986 Ch. I (4.1)-(4.3), p. 228, and Ch. I (6.4), p. 230:
<a,b>_K = 2 <a,b>_Q), theta = 1. See CITE-GAP C1.

Notation. y_K in E0(K) is the point P_K of grosszagier1986ch4 Ch. V Section 2 for the covering
phi_opt; T = E0(Q)_tors; G is a generator of E0(Q) modulo torsion (it exists by (b) below);
Omega_1, Omega_2, n_inf, area refer to E0;

Q_D := L'(E0,1) L(E0^D,1) sqrt|D| / (4 area(E0) hhat(G)),
q_1 := sqrt|D| L(E0^D,1)/Omega_2,   x_D := L(E0^D,1)/Omega_{E0^D},
I_K := [E0(K)/E0(K)_tors : Z y_K].

Conclusions.
(a) D is odd, D = 1 mod 4, squarefree, prime to N and a square modulo 4N; u_K = 1. So the setting of
grosszagier1986ch4 Ch. V Theorem (2.1) holds for (E0, phi_opt, K) with c = 1.
(b) y_K has infinite order, rank E0(K) = 1 and rank E0(Q) = 1.
(c) There is m in Q with y_K = m G in E0(K) tensor Q; m != 0 and 2m is an integer. Moreover
I_K = e |m| with e in {1, 2}, where e = [E0(K)/tors : image of E0(Q)].
(d) Q_D = theta m^2. With theta = 1: **Q_D = m^2 with 2m in Z**; Q_D need not be an integer, and
4 Q_D = (2m)^2 is the square of a positive integer.
(e) q_1 is a non-zero rational number, g q_1 is an integer (g as in Lemma R0 for E0), and
x_D = q_1/n_inf.
(f) Exact identity:  S_an(E0) = 2 Q_D #T^2 / (q_1 prod_q c_q(E0))
                              = 2 theta m^2 #T^2 / (n_inf x_D prod_q c_q(E0)).
In particular S_an(E0) is a non-zero rational number.
(g) Let p be an odd prime and assume theta is a p-adic unit (true for theta = 1). Then
ord_p I_K = ord_p m, ord_p Q_D = 2 ord_p m, and

ord_p S_an(E0) = 2 ord_p m + 2 ord_p #T - ord_p x_D - ord_p prod_q c_q(E0).

If p does not divide #T: ord_p S_an(E0) = ord_p Q_D - ord_p x_D - ord_p prod_q c_q(E0).

*Proof.* (a) A fundamental discriminant prime to 2 is 1 mod 4 and squarefree. Let p^k exactly divide
4N. If p is odd, p splits in K, so D is a non-zero square mod p, hence a square mod p^k (Hensel). If
p = 2 and N is even, 2 splits, so D = 1 mod 8, and an integer = 1 mod 8 is a square mod 2^k for every
k. If p = 2 and N is odd, k = 2 and D = 1 mod 4. By the Chinese remainder theorem D is a square mod
4N. D < -4 gives O_K^x = {+-1}, so u_K = 1. By (G1), phi_opt^* omega_{E0} = +-2 pi i f dz; replacing
omega_{E0} by its negative if needed, c = 1 in the notation of the source.

(b) and the formula. By grosszagier1986ch4 Ch. V Theorem (2.1) (p. 311) with c = 1, u_K = 1, and
L(E/K,s) = L(E,s) L(E^D,s) (same place; also RAT1 Lemma 1), using L(E0,1) = 0:

(*)  L'(E0,1) L(E0^D,1) = ||omega_{E0}||^2 hhat_K(y_K) / sqrt|D|.

The left side is non-zero by (G2), (G4), so hhat_K(y_K) != 0 and y_K has infinite order. By
gross1991 Theorem 1.3(1) (p. 236; Kolyvagin), rank E0(K) = 1. By miller2011 Theorem 4.4,
rank E0(Q) = r_an(E0) = 1.

(c) Put V = E0(K)/E0(K)_tors, a free Z-module of rank 1, with generator G_K. Complex conjugation
sigma acts on V by +-1. The image of G in V is non-zero and fixed by sigma, so sigma acts
trivially on V. Write G = e G_K in V with e >= 1 (changing the sign of G_K). Then
sigma(G_K) - G_K = t is torsion, and G_K + sigma(G_K) lies in E0(Q) = Z G + T, so in V:
2 G_K = a G = a e G_K for an integer a. Hence a e = 2 and e is 1 or 2. As Z G + T maps onto Z e G_K,
e is the index of the image of E0(Q) in V. Write y_K = k' G_K in V with k' in Z, k' != 0 by (b).
Then y_K = (k'/e) G in E0(K) tensor Q; m = k'/e, 2m = k' (2/e) is an integer, and I_K = |k'| = e |m|.

(d) The canonical height is a quadratic form on E0(K) tensor Q, so hhat_K(y_K) = m^2 hhat_K(G) =
2 theta m^2 hhat(G) by (G5). By Lemma N(c), ||omega_{E0}||^2 = 2 area(E0). Insert both in (*):
L'(E0,1) L(E0^D,1) sqrt|D| = 4 theta m^2 area(E0) hhat(G), that is Q_D = theta m^2.

(e) q_1 != 0 by (G4). By Lemma R1a with E0 = E_opt, M0 = 1 (allowed by (G1)) g q_1 is an integer.
By Lemma T(e) (D = 1 mod 4 squarefree, prime to N), Omega_{E0^D} = n_inf Omega_2/sqrt|D|, so
x_D = sqrt|D| L(E0^D,1)/(n_inf Omega_2) = q_1/n_inf.

(f) By Lemma N(b), 4 area(E0) = 2 Omega_{E0} Omega_2. So from the definition of Q_D:
L'(E0,1)/(Omega_{E0} hhat(G)) = 4 area Q_D/(sqrt|D| L(E0^D,1) Omega_{E0})
= 2 Omega_2 Q_D/(sqrt|D| L(E0^D,1)) = 2 Q_D/q_1.
Multiply by #T^2/prod c_q, and use Reg(E0/Q) = hhat(G), r = 1, (d) and (e).

(g) For odd p: ord_p I_K = ord_p(e m) = ord_p m by (c); ord_p Q_D = 2 ord_p m by (d); and in (f)
the factors 2 and n_inf in {1,2} are p-adic units. QED.

Remarks on the use of Lemma GZ1.
1. (The four corrections.) (1) Q_D = m^2 with 2m an integer, not "Q_D is a positive integer". (2) The
index is I_K = [E0(K)/tors : Z y_K], an index in E0(K), and ord_p I_K = ord_p m for odd p. (3) The
period identity is Lemma N(c) with Lemma T, i.e. the identity printed in the source on p. 312; no
identity of the form "Omega_{E0^D} sqrt|D| = 2^k Omega_2" with unspecified k is used, since Lemma T(e)
gives it with 2^k = n_inf. (4) The identity at odd p is (g); the quantity called J_D in
`bsd-research/research/s15/COVERAGE_SPEC.md` is Q_D, and ord_p J_D = 2 ord_p I_K for odd p.
2. (The point used by a script.) If G' = j G + t with j a non-zero integer and t torsion is used in
place of G, then Q_D computed with hhat(G') equals Q_D/j^2 = (m/j)^2. So for an odd prime p the
value ord_p m is read correctly from G' exactly when p does not divide j, i.e. when G' is not
divisible by p in E0(Q) modulo torsion (the test `ellisdivisible(E0, G' + t', p)` = 0 for every
torsion point t'). Without it, ord_p of the computed quantity is 2 ord_p m - 2 ord_p j.
3. (Pinning.) With theta = 1 and G a generator, 4 Q_D = k^2 for a positive integer k = 2|m|. An
interval J containing Q_D determines k iff exactly one positive integer k has k^2/4 in J. A test
that only looks for integers I with I^2 in J is valid only if, in addition, no odd k has k^2/4 in J.
For a non-generator G' as in Remark 2 the possible values are (k/j)^2/4, and no pinning is possible
without a bound on j.
4. (What is proved, and for which p.) (a)-(f) are proved for every pair (E0, D) satisfying
(G1)-(G5); (f) is an exact identity between real numbers, including the power of 2, given the value
of theta. (g) is proved for every odd prime p, under the single normalisation assumption that theta
is a p-adic unit. Nothing at p = 2 follows from (g); Section 5 treats p = 2.
5. (Dependence on the constant 4.) If theta were 1/2 (source height equal to silverman1986's), then
Q_D = m^2/2. A single pair (E0, D) with a certified interval for Q_D that contains an integer square
and no number of the form k^2/8 or k^2/2 with k odd would exclude theta in {1/2, 2}. The validation
described in `bsd-research/research/s15/INPUTS_RUN.md` (conductors below 1000) is consistent with
theta = 1, but its height enclosures are not certified, so it is recorded here as a consistency
check only.

## 4. The 2-part in rank 0 (gap P2, rank-0 classes)

### Lemma S2 (2-descent and the 2-part)

Definitions. For E/Q, Sel^2(E/Q) is the kernel of H^1(Q, E[2]) -> product over all places v of
H^1(Q_v, E), and Sha(E/Q) is the kernel of H^1(Q, E) -> product over v of H^1(Q_v, E). Put
t = dim_{F_2} E(Q)[2], C = dim_{F_2} Sel^2(E/Q), R = rank E(Q), S = dim_{F_2} Sha(E/Q)[2].

(a) (Selmer sequence.) There is an exact sequence
0 -> E(Q)/2E(Q) -> Sel^2(E/Q) -> Sha(E/Q)[2] -> 0, and dim E(Q)/2E(Q) = R + t. So C = R + t + S.
(b) If C = t, then R = 0, Sha(E/Q)[2] = 0 and Sha(E/Q)[2^infty] = 0.
(c) If R is known and C = R + t, then Sha(E/Q)[2] = 0 and Sha(E/Q)[2^infty] = 0.
(d) (Rank 0, 2-part.) Let E0 satisfy the hypotheses of Lemma R0, let x = L(E0,1)/Omega_{E0} be
pinned by Lemma R0 and a certified interval to a value n0/(n_inf M0 g) with n0 != 0, and suppose
C(E0) = t(E0). Then r_an(E0) = 0 = rank E0(Q), S_an(E0) = x #T^2/prod_q c_q(E0) is an explicit
non-zero rational number, Sha(E0/Q)[2^infty] = 0, and

BSD(E0, 2) holds  iff  ord_2 S_an(E0) = 0, i.e. iff ord_2 n0 + 2 ord_2 #T = ord_2(n_inf M0 g) + ord_2 prod_q c_q(E0).

If this holds, BSD(E, 2) holds for every curve E that is Q-isogenous to E0.
(e) (Variant with a non-trivial Sha[2].) Suppose R = 0, C = t + s, and it is known that
dim_{F_2} Sha(E/Q)[2]/2 Sha(E/Q)[4] = s. Then Sha(E/Q)[2^infty] is isomorphic to (Z/2)^s, of order
2^s, and in the situation of (d) with C(E0) = t + s in place of C = t: BSD(E0, 2) holds iff
ord_2 S_an(E0) = s.

*Proof.* (a) By (SF6), over any field F of characteristic 0 the Kummer sequence gives an exact
sequence 0 -> E(F)/2E(F) -> H^1(F, E[2]) -> H^1(F, E)[2] -> 0. Take F = Q and map to the product of
the sequences for F = Q_v (the resulting sequence is also quoted in simon2002 Section 1.6). A class in H^1(Q, E[2]) lies in Sel^2 iff its image in H^1(Q, E)[2] is
locally trivial everywhere, i.e. lies in Sha(E/Q)[2]. So Sel^2 is the preimage of Sha[2]; it
contains the image of E(Q)/2E(Q), which is the kernel of H^1(Q, E[2]) -> H^1(Q, E), and it maps onto
Sha[2] because H^1(Q, E[2]) -> H^1(Q, E)[2] is onto. This is the sequence. By (SF5),
E(Q) = Z^R + T with T finite, and (Z^R + T)/2 has dimension R + dim T/2T = R + dim T[2] = R + t.
(b), (c) By (a), S = C - R - t. In (b), C = t forces R + S = 0. In (c), S = 0 directly. An abelian
group A with A[2] = 0 has A[2^k] = 0 for all k (if 2^k a = 0, k >= 1, then 2^{k-1} a is in A[2]).
(d) n0 != 0 gives L(E0,1) != 0, so r_an(E0) = 0; rank E0(Q) = 0 by (b) (also miller2011 Theorem
4.4). With r = 0 and Reg = 1, S_an(E0) = x #T^2/prod c_q, rational and non-zero by Lemma R0. By (b),
Sha(E0/Q)[2^infty] = 0 is finite of order 1. So the four conditions of BSD(E0, 2) hold iff
ord_2 S_an(E0) = 0. The last sentence is `bsd-research/proof/steps/BSD.R01.FORM.ISO.md` (invariance
of BSD(E,p) under Q-isogeny when Sha(E)[p^infty] is finite for one curve; milne2006adt I Theorem 7.3
and Remark 7.4 as checked there).
(e) By (a), S = C - R - t = s, which is finite. The subgroup 2 Sha[4] of Sha[2] has quotient of
dimension s = dim Sha[2], so 2 Sha[4] = 0, i.e. Sha[4] = Sha[2]. If 2^k a = 0 with k >= 2, then
2^{k-2} a lies in Sha[4] = Sha[2], so 2^{k-1} a = 0; by induction Sha[2^infty] = Sha[2], which is
isomorphic to (Z/2)^s. The rest is as in (d), with #Sha(E0/Q)[2^infty] = 2^s. QED.

### What is assumed about the descent computation

Lemma S2 is pure algebra. Its input C (and s in (e)) comes from PARI/GP, and the following is
**assumed, not proved here**.

(D1) Algorithm. By the PARI/GP manual entry `ellrank`, "Technical explanation" (quoted verbatim in
`bsd-research/research/lit/simon2002.md`, section "PARI/GP documentation"), `ellrank` "computes the
2-descent and the 2-part of the Cassels pairings". The mathematical description of a complete
2-descent through the etale algebra of the 2-division polynomial, the group L(S,2) and its
computation from S-units and S-class groups is simon2002 Section 1.1-1.2 (Propositions 1.1-1.4) and
Section 1.6 (pp. 12-13: the Selmer group as the subgroup of everywhere locally soluble classes, and
the exact sequence of Lemma S2(a)); that paper treats curves without rational 2-torsion. The PARI
documentation does not say that `ellrank` implements that paper, and this is not asserted here: the
assumption is the output contract (D2), as documented.
(D2) Output contract (manual entry `ellrank`, verbatim in simon2002.md): the output is
[r1, r2, s, L] with r1 <= rank <= r2; "The algorithm computes unconditionally three quantities: the
rank C of the 2-Selmer group, the rank T of the 2-torsion subgroup, the (even) rank s of G[2]/2G[4];
then r2 is defined by r2 = C - T - s", G the Tate-Shafarevich group; "s <= S and C = T + R + S".
In the notation of Lemma S2, T = t. Consequently:
* C = t iff r2 = 0 and s = 0 (cases (b), (d) of Lemma S2);
* r2 = 0 with s arbitrary gives R = 0 and C = t + s, with s = dim Sha[2]/2Sha[4] (case (e));
* r2 = R with R known gives S = s (and S = 0 if s = 0; case (c)).
(D3) Unconditionality. The manual states that C, T, s are computed unconditionally (D2). In
addition, `bsd-research/scripts/sel10k_2part.gp` (function `s2_curve`) calls `ellrankinit(E)`, runs
`bnfcertify` on every degree-3 bnf contained in the returned data, records `cubic_certified = 1` iff
every answer is 1, and then calls `ellrank` on these same data. By the manual entry `bnfcertify`
(verbatim in simon2002.md: it "checks whether ... it is possible to remove the assumption of the
Generalized Riemann Hypothesis. It is correct if and only if the answer is 1") each such bnf is then
unconditionally correct. Which number fields `ellrank` uses internally was read from the PARI source
in the unreviewed draft `bsd-research-ops/ledger/drafts/BSD.R01.FORM.P2.SEL10K.md` ("(PARI-source)")
and has not been re-verified; it is not asserted here. The certificate is a safeguard on top of the
documented statement, not a substitute for it. The method behind `bnfcertify` is not recorded in lit
(CITE-GAP C3).
(D4) Correctness of the implementation (PARI/GP 2.19.1) of `ellrank`, `ellrankinit`, `bnfcertify`,
`elltors`, `ellglobalred`, `ellap`, `ellisomat`. This is an assumption of every computer-assisted
step of the project, stated in the paper once.

The 2-isogeny case. `bsd-research/scripts/sel10k_2part.gp` does not use descent by 2-isogeny: its
header and the function `s2_curve` call only `ellrankinit`, `bnfcertify` and `ellrank` (full
2-descent, also for curves with a rational 2-torsion point, where A has no cubic factor and (D3) is
vacuous). So no 2-isogeny lemma is needed for the rows produced by this script. Descent by
2-isogeny appears only in the separate treatment of 5335a, 9024bd, 9266a (steps
BSD.R01.FORM.P2.SHA4.*), which this file does not cover.

Rule for the coverage table (rank 0). A class with r_an = 0 may be closed at p = 2 by Lemma S2 when
all of the following hold for its curve E0: (1) `cubic_certified = 1`; (2) r2 = 0; (3) the period
certificate has `pin = pinned` for x (certified interval; Lemma R0); (4) s = ord_2 S_an(E0), with
S_an(E0) computed exactly from n0, n_inf, M0, g, #T, prod c_q. Case s = 0 is Lemma S2(d); case
s > 0 is Lemma S2(e). The data are the columns of `bsd-research/data/sel10k/sel10k_2part.csv`
(descent, M0, g, torsion, Tamagawa product) and of the period files written by
`bsd-research/scripts/s15_period.py` under `bsd-research/data/s15_inputs/` (pin). This file makes no
claim about which rows satisfy (1)-(4); the join must check them row by row.

## 5. Rank 1, the 2-part

### Lemma R1b (exact value of S_an in rank 1; conditional on the listed inputs)

Hypotheses: (G1)-(G4) of Lemma GZ1, and
(H1) theta = 1 in (G5);
(H2) G generates E0(Q) modulo torsion;
(H3) a certified interval J_Q containing Q_D (computed with hhat(G) for the point G of (H2)) such
that exactly one positive integer k has k^2/4 in J_Q;
(H4) a certified interval J_q containing q_1 such that exactly one integer j has j/g in J_q
(g as in Lemma R0 for E0; then j != 0 by (G4)).

Conclusion. S_an(E0) = k^2 g #T^2 / (2 j prod_q c_q(E0)), an exact rational number, and

ord_2 S_an(E0) = 2 ord_2 k - 1 + ord_2 g - ord_2 j + 2 ord_2 #T - ord_2 prod_q c_q(E0).

If moreover C(E0) = 1 + t(E0) (in the notation of (D2): r2 = 1 and s = 0), then
Sha(E0/Q)[2^infty] = 0, and BSD(E0, 2) holds iff ord_2 S_an(E0) = 0; if r2 = 1 and s is the dimension
of Sha[2]/2Sha[4], then #Sha(E0/Q)[2^infty] = 2^s and BSD(E0, 2) holds iff ord_2 S_an(E0) = s.

*Proof.* By Lemma GZ1(d) with (H1), 4 Q_D = (2m)^2 with 2|m| a positive integer; by (H3), 2|m| = k
and Q_D = k^2/4. By Lemma GZ1(e), q_1 is in (1/g)Z, so q_1 = j/g by (H4). By Lemma GZ1(f),
S_an(E0) = 2 Q_D #T^2/(q_1 prod c_q) = k^2 g #T^2/(2 j prod c_q). The descent statements are Lemma
S2(c) and the argument of Lemma S2(e) with R = 1 (rank E0(Q) = 1 by Lemma GZ1(b)). QED.

Remark. Lemma R1b needs no bound on the denominator of S_an beyond Lemma R1a, and no Manin constant
of the twist. It gives the full rational number S_an(E0), hence also ord_p S_an(E0) for odd p.

### Open: rank-1 2-part

Lemma R1b is a complete deduction, but it does **not** close the 2-part for any rank-1 class at
present, because the following inputs are not available in certified form.

1. (H1), the constant theta. The value theta = 1 rests on the "Normalisations" paragraph of RAT1.
   The text of grosszagier1986 Ch. I (4.1)-(4.3), p. 228, is not transcribed in lit (CITE-GAP C1).
   At odd p this is harmless once theta is known to be a power of 2; at p = 2 the exact value is
   needed: theta = 1/2 would change ord_2 S_an by -1.
2. (H2), full saturation. The index scripts prove only that the index of the point used is prime
   to every prime below 200. Remark 3 after Lemma GZ1 shows that pinning is impossible without a
   bound on the index j. A bound needs a proved lower bound for hhat on non-torsion points and a
   certified upper bound for hhat(G') (the duplication lemmas C4-C6 of the unreviewed draft
   `bsd-research-ops/ledger/drafts/BSD.R01.FORM.P2.SEL10K.md`, or Silverman's bound, gap M4s). For
   the 2-part alone, an odd index j would not change ord_2 S_an, but the pinning step (H3) is still
   not justified for a point of unknown index.
3. (H3), a certified enclosure of hhat(G). `ellheight` carries no error bound; the window of
   `bsd-research/scripts/s15_index.gp` is proved only modulo the constants of Silverman 1990
   Theorem 1.1 (gap M4s). Also the pinning test must range over k^2/4, not only over integer squares
   (Remark 3 after Lemma GZ1).
4. (H4) and the L-values: certified intervals for L'(E0,1) and L(E0^D,1) exist only where the
   certified-index run has produced them; this file does not assert any.

Until 1-4 are supplied and refereed, every rank-1 class keeps the code E-P2 at p = 2. No partial
form of Lemma R1b is to be cited as a proof of the 2-part.

## 6. Table: gap -> lemma -> what it closes -> remaining hypotheses

| gap | lemma(s) here | what it closes | remaining hypotheses and inputs |
|---|---|---|---|
| M2 (denominator of x = L(E0,1)/Omega_E0) | Lemma N, Lemma P, Lemma R0 | x = n0/(n_inf M0 g), n0 in Z; M0 = 1 allowed for E0 = curve 1 | ars2006 Thm 2.6 and Thm 5.2 (Manin constant 1, curve 1 optimal; computer verification); RAT1 Lemma 3 (accepted proof file); SF1, SF4; per class: certified interval for x (`pin = pinned`) |
| M2 (twist datum) | Lemma R1a, Lemma T | M0 g sqrt(abs D) L(E0^D,1)/Omega_2 in Z; equals M0 g n_inf x_D | as above, and D odd fundamental, D < 0, gcd(D,N) = 1; SF2, SF3 for Lemma T; per pair: certified interval for q_1 |
| hidden hypothesis (iii) of M2 | Lemma N(d) | Omega_2 = 2 area/Omega_E, Omega_1 = Omega_E/n_inf | correctness of the enclosures of Omega_E and area in `bsd-research/scripts/s15_period.py` (cremona1997 Section 3.7, CITE-GAP C5) |
| GZ1 | Lemma GZ1 (a)-(g), with Lemmas N, T, R1a | Q_D = m^2 with 2m in Z; ord_p I_K = ord_p m; S_an(E0) = 2 Q_D #T^2/(q_1 prod c_q); for odd p: ord_p S_an = 2 ord_p m + 2 ord_p #T - ord_p x_D - ord_p prod c_q | (G1) ars2006 2.6/5.2; grosszagier1986ch4 Ch. V Thm (2.1); gross1991 Thm 1.3(1); miller2011 Thm 4.4; (G5): theta a power of 2 (theta = 1 by RAT1 Normalisations; CITE-GAP C1); per pair and per p: G not divisible by p modulo torsion, and certified intervals (M1, M3, M4) |
| P2, rank 0 | Lemma S2 (a), (b), (d), (e), with Lemma R0 | Sha(E0)[2^infty] = 0 (or (Z/2)^s) and BSD(C, 2) iff ord_2 S_an(E0) = s, for classes with r2 = 0, `cubic_certified = 1` and x pinned | descent contract (D1)-(D4) (PARI/GP manual as recorded in simon2002.md; CITE-GAP C3 for the method of `bnfcertify`); ISO (accepted proof file); the row-by-row join of the data files |
| P2, rank 1 | Lemma R1b (conditional) | nothing yet | (H1)-(H4): see "Open: rank-1 2-part" |
| M4s, PREPRINT, C1, SHA4 | not treated here | - | unchanged |

## 7. Citations

Lit files (all under `bsd-research/research/lit/`):
* ars2006: Section 2 (definition of c_E), Theorem 2.6 (p. 619), Appendix Theorem 5.2 (p. 633;
  computer verification).
* grosszagier1986ch4: Ch. V Section 2, setting on p. 310 (pi, omega, c, P_K, ||omega||^2), Theorem
  (2.1) p. 311, the paragraph "Passage to Theorem (7.3)" p. 312; Ch. I (6.4) and (6.5), pp. 230-231
  (the comparison section of the same file). grosszagier1986: Ch. I Section 3 (D odd, prime to N,
  square mod 4N; u).
* gross1991: Theorem 1.3 (p. 236).
* miller2011: Definition 1.1, Theorem 4.4.
* manin1972: Theorem 3.5 (pp. 34-35 of the English translation) with its proof on p. 35 ("all
  l = 1 mod N" are admissible): for a Hecke eigenform and alpha in Q, (1 + l - c_l) times the integral
  from alpha to i infinity is a sum of periods over integral homology classes. This is the classical
  form of RAT1 Lemma 3 (attribution only; the Manin constant does not appear in the source, and RAT1
  Lemma 3 is proved in full).
* simon2002: Sections 1.1, 1.2, 1.6 (pp. 12-13), and the section "PARI/GP documentation" of the lit
  file (manual entries `ellrank`, `bnfcertify`, `bnfinit`, compared there with the help text of
  PARI/GP 2.19.1).
Proof files: `bsd-research/proof/steps/BSD.R01.FORM.RAT1.md` (Lemma 1, Lemma 2(a)-(c), Lemma 3,
Lemma 4, Normalisations); `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`;
`bsd-research/proof/steps/BSD.MOD.md`.

CITE-GAP list (needed locators not recorded in lit when this file was written):
* CITE-GAP C1: grosszagier1986 Ch. I (4.1)-(4.3), p. 228: the normalisation of the canonical
  height (needed for theta = 1 in (G5), (H1)).
* CITE-GAP C2: PARI/GP manual entries `ellrankinit`, `ellisomat`, `ellglobalred`, `elltors`,
  `ellisdivisible` (the entries `ellrank`, `bnfcertify`, `bnfinit` are recorded in simon2002.md).
* CITE-GAP C3: belabas2008 or another source for the method of `bnfcertify`; the file
  `bsd-research/research/lit/belabas2008.md` did not exist when this file was written.
* (C4, the theorem number in manin1972, is resolved: Theorem 3.5, see above.)
* CITE-GAP C5: cremona1997 Section 3.7 (AGM formulas for the period lattice), used only by the
  period script.
* CITE-GAP C6: silverman1986 locators for SF1-SF6 (III.1 and VII.1 for SF2, VIII.8 for SF3,
  VIII.4-6 for SF5, X.4 for SF6, VIII.9 for the height), and a locator for SF1 and SF4 (Neron
  models); `bsd-research/research/lit/standard_facts.md` does not exist yet.
* Silverman 1990 Theorem 1.1 is not used in this file (gap M4s is not treated).

Formal statement: not attempted. The objects needed (L-functions of elliptic curves over Q, Neron
differentials and period lattices, Selmer groups with local conditions, canonical heights) are not
available in Mathlib in a usable form.

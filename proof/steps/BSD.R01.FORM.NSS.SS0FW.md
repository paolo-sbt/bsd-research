# BSD.R01.FORM.NSS.SS0FW — Supersingular p, rank zero, a Fouquet–Wan prime l || N

Method: Iwasawa main conjectures — [fouquetwan2021, Corollary 1.10] (= body version Corollary 5.4)
with [fouquetwan2021, Theorem 1.7] (= body version Theorem 5.1), applied to the X_0(N)-optimal curve
E_1 in the isogeny class of E; period comparison through the Manin constant of E_1 (Mazur's bound
as stated in [agasheribetstein2006, Theorem 2.3]); transfer from E_1 to E by BSD.R01.FORM.ISO.

## Statement

Let E/Q be an elliptic curve without CM that is not semistable, of conductor N, with
r = r_an(E) <= 1, and let p be an odd prime of good reduction for E; a_p = p + 1 - #E~(F_p); p is
ordinary if p does not divide a_p and supersingular otherwise. Let (D) and (FW2) be as in the ledger
statement of this step; in particular (FW2) says: there is a prime l != p with l || N such that
hypothesis (2) of [fouquetwan2021, Theorem 1.7] holds, with k = 2, for rhobar_f, the residual
representation mod p of the newform f = f_E of E in the normalisation of that source:
rhobar_f|G_{Q_l} is a ramified extension 0 -> mu -> rhobar_f|G_{Q_l} -> mu chi_cyc^{-1} -> 0 with mu
the non-trivial unramified quadratic character of G_{Q_l}.

**Theorem.** Assume E[p] is irreducible, p is supersingular for E, (D) fails, r = 0, and (FW2)
holds. Then
ord_p( L(E,1) / (Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),
with Omega_E the Néron period and Reg(E/Q) the Néron–Tate regulator (here r = 0, so
L^(r)(E,1)/r! = L(E,1)).

Hypotheses actually used: r = 0, p odd, p of good supersingular reduction, (FW2). The hypotheses
"non-CM", "not semistable", "E[p] irreducible" and "(D) fails" are not used (E[p] irreducible is
in fact implied by supersingularity, Step 2).

## Conventions

As in BSD.R01.FORM.ISO: omega_E is the invariant differential of a global minimal Weierstrass model
of E; Omega_E = int_{E(R)} |omega_E|; c_l(E) = [E(Q_l) : E_0(Q_l)] (= 1 at good l);
T(E) = E(Q)_tors; Reg(E) = 1 when rk E(Q) = 0. For a prime p with Sha(E)[p^infty] finite, P_p(E)
denotes the statement of BSD.R01.FORM.ISO: L^(r)(E,1)/(r! Omega_E Reg(E)) is a non-zero rational
number and its ord_p equals ord_p(#Sha(E)[p^infty] prod_l c_l(E) / #T(E)^2). The differential
omega_E generates (up to sign) the invariant differentials of the Néron model of E over Z, so
Omega_E is the Néron period of the statement ([silverman1986, Appendix C, Section 15], the
reference given for this in [agasheribetstein2006, Section 2]; not re-read; this is the same
convention as in BSD.R01.FORM.RAT0 and BSD.R01.FORM.ISO).

## Cited results

* **(MOD)** BSD.MOD (PROVEN; source bcdt2001): there is a normalised newform
  f = sum a_n(f) q^n in S_2(Gamma_0(N)) with L(E,s) = L(f,s); its coefficients are a_n(f) = a_n(E),
  rational integers.
* **(RANK)** BSD.R01.RANK (PROVEN): for every elliptic curve E'/Q with r_an(E') <= 1,
  rk E'(Q) = r_an(E') and Sha(E'/Q) is finite.
* **(RAT0)** BSD.R01.FORM.RAT0 (PROVEN): for every elliptic curve E'/Q, L(E',1)/Omega_{E'} is in Q.
* **(ISO)** BSD.R01.FORM.ISO (PROVEN): for an isogeny phi: E' -> E'' over Q and a prime p:
  (a) r_an(E') = r_an(E''); (d) if Sha(E')[p^infty] is finite, then P_p(E') holds if and only if
  P_p(E'') holds.
* **(ES)** [cremona1997, Section 2.6] (text read in the author's online edition): for a rational
  newform f in S_2(Gamma_0(N)), Lambda_f = {<{alpha, beta}, f> : alpha, beta in H*,
  alpha = beta mod Gamma_0(N)} is a discrete rank-2 subgroup of C, and E_f = C/Lambda_f is an
  elliptic curve defined over Q, of conductor N, with L(E_f,s) = sum a(n,f) n^{-s}. Here
  <{alpha,beta}, f> = 2 pi i int_alpha^beta f(z) dz. By [cremona1997, Section 2.14] the lattice
  invariants c_4 = 12 g_2(Lambda_f), c_6 = 216 g_3(Lambda_f) are rational (E_f is the curve with
  these invariants). By [cremona1997, Corollary 2.1.2] the map M -> {alpha, M alpha} from
  Gamma_0(N) to H_1(X_0(N), Z) is surjective, so Lambda_f = { int_delta 2 pi i f(z) dz :
  delta in H_1(X_0(N), Z) }; and [cremona1997, Section 2.1] describes the complex Jacobian as
  C^g / Lambda with Lambda the Z-span of the period vectors of a Z-basis of H_1(X_0(N), Z).
* **(ARS)** [agasheribetstein2006, Section 2] (authors' online version, read): for a newform f of
  weight 2 on Gamma_0(N) with integer coefficients and I_f the kernel of T -> Z[..., a_n(f), ...],
  E_1 := J_0(N)/I_f J_0(N) is an elliptic curve over Q (the optimal quotient associated to f);
  phi_1: X_0(N) -> E_1 is x -> (infinity) - (x) followed by the quotient map; with omega a generator
  of the invariant differentials of the Néron model of E_1 over Z, phi_1^* omega = c 2 pi i f(z) dz
  for some c in Q^x, and the Manin constant is c_{E_1} = |c|.
  [agasheribetstein2006, Theorem 2.2] (Edixhoven): c_{E_1} is an integer.
  [agasheribetstein2006, Theorem 2.3] (Mazur, cited there as Cor. 4.1 of Mazur's isogeny paper):
  if p | c_{E_1} then p^2 | 4N. (Also [agasheribetstein2006, Theorem 2.5] (Abbes–Ullmo): if
  p | c_{E_1} then p | N.) Theorem numbers as in the online version read; the bib note records only
  Section 2 and Theorem 2.2.
* **(F)** Faltings' isogeny theorem [faltings1983], in the form used in [diamondshurman2005,
  Section 8.8]: two elliptic curves over Q whose L-functions have the same Euler factors at all but
  finitely many primes are isogenous over Q (as in BSD.R01.FORM.RAT0).
* **(W)** Weierstrass uniformisation [silverman2009, Proposition VI.3.6, Theorem VI.5.1] (numbers
  from secondary citations, as in BSD.R01.FORM.RAT0): if W is a Weierstrass model over C with
  invariant differential omega_W and Lambda_W is the lattice of periods of omega_W, there is an
  analytic isomorphism C/Lambda_W -> W(C) pulling omega_W back to dz, and g_2(Lambda_W), g_3(Lambda_W)
  are the coefficients of the model y^2 = 4x^3 - g_2 x - g_3 isomorphic to W with dx/y = omega_W.
  Lattice invariants are homogeneous: c_4(u Lambda) = u^{-4} c_4(Lambda), c_6(u Lambda) =
  u^{-6} c_6(Lambda) for u in C^x.
* **(FROB)** [silverman2009, Theorem V.2.3.1] (number from memory, not re-read): for an elliptic
  curve C/F_p with a = p + 1 - #C(F_p), the p-power Frobenius endomorphism pi satisfies
  pi^2 - a pi + p = 0 in End(C).
* **(S12)** [serre1972, Section 1.11, Proposition 12] (read in the scan of Invent. Math. 15 at the
  Göttingen digitisation centre, pp. 272–275). Setting (Section 1.11 and Section 1): K a field of
  characteristic 0, complete for a discrete valuation, residue field k of characteristic p,
  e = v(p); E/K an elliptic curve with good reduction; E_p = E[p](K_s); G = Gal(K_s/K), I its
  inertia subgroup, I_p the wild inertia, I_t = I/I_p. Case (2) "bonne réduction de hauteur 2" is
  the case where the Hasse invariant of the reduction E~ is zero; in that case E~ has no point of
  order p (and case (1), Hasse invariant non-zero, is the case where the kernel of p in E~(kbar) has
  order p). Proposition 12 (good reduction of height 2), assuming e = 1: (a) I_p acts trivially on
  E_p; (b) E_p has a structure of 1-dimensional F_{p^2}-vector space on which I_t acts through the
  fundamental character of level 2; (c) the image of I in GL(E_p) is a cyclic group C of order
  p^2 - 1 (a non-split Cartan subgroup); (d) the image of G in GL(E_p) is C or the normaliser of C
  according as k contains F_{p^2} or not.
* **(FW-T)** [fouquetwan2021, Theorem 1.7] (arXiv:2107.13726v3, text read, p. 7): p > 2,
  F/F_p finite, rhobar: G_Q -> GL_2(F) absolutely irreducible and odd, with
  (1) there is no character chibar: G_{Q_p} -> F^x with (rhobar|G_{Q_p})^ss = chibar (+) chibar chibar_cyc;
  (2) there is l not dividing p such that rhobar|G_{Q_l} is a ramified extension
  0 -> mu chi_cyc^{1-k/2} -> rhobar|G_{Q_l} -> mu chi_cyc^{-k/2} -> 0, with mu: G_{Q_l} -> {+-1} the
  non-trivial unramified quadratic character.
  Let f in S_k(Gamma_0(N)) be a normalised eigencuspform of weight k >= 2 with rhobar_f = rhobar.
  If l || N, then Kato's main conjecture ([kato2004, Conjecture 12.10], the source's
  Conjecture 1.5) holds for M(f).
  Body version [fouquetwan2021, Theorem 5.1] (p. 68): p >= 3, f in S_k(Gamma_0(N p^r)),
  1. rhobar_f absolutely irreducible as a G_{Q,Sigma}-representation; 2. (rhobar_f|G_{Q_p})^ss is
  not chibar (+) chibar chibar_cyc; 3. there is l not dividing p with rhobar_f|G_{Q_l} a ramified
  extension of the displayed shape with mu an unramified character, and mu non-trivial if
  rhobar_f|G_{Q_p} is irreducible; if l || N, the zeta morphism is an isomorphism (the source's
  Conjecture 3.24, the main conjecture). The remark after Theorem 5.1 says that under these
  hypotheses det rho_f is an odd power of chi_cyc. In the proof of Theorem 5.1, rhobar is "the
  residual representation attached to M(f)(-(k-2)/2)" (for k = 2: of M(f)).
* **(FW-C)** [fouquetwan2021, Corollary 1.10] (p. 8): let A/Q be an abelian variety of GL_2-type of
  conductor N whose associated weight 2 cusp form is f; assume L(A,1) != 0 and that the Galois
  representation A[p] satisfies all the hypotheses of Theorem 1.7. Then
  v_p(L(A,1)/Omega_f) = v_p( |Sha(A/Q)[p^infty]| prod_{q | N} Tam_q(A/Q) ).
  Body version [fouquetwan2021, Corollary 5.4] (p. 69): the same conclusion, with the hypothesis
  stated as "f satisfies the assumptions of theorem 5.1" (the proof applies Theorem 5.1, specialises
  the fundamental line of T_pA (x) O_Iw at the trivial character, uses the finiteness of
  Sha(A/Q)[p^infty] from [kato2004] and concludes by Burns–Flach, Proposition 1.55, cited there).
  **Remark after Corollary 1.10** (p. 9): "the period appearing in the above corollary is the one
  for the associated modular form. If A is an elliptic curve over Q, then this period is the same
  as the Neron period up to the Manin constant." The source contains no other definition of
  Omega_f (searched in the full text: the symbol occurs only in Corollaries 1.10 and 5.4).
  Source status: arXiv preprint, v3 of 8 Apr 2022, no journal reference.

## Proof

**Step 1 (the optimal curve E_1 and the period of f).** Let f be the newform of (MOD); its
coefficients are integers, so (ARS) applies: let E_1 = J_0(N)/I_f J_0(N), phi_1: X_0(N) -> E_1,
omega and c in Q^x with phi_1^* omega = c 2 pi i f(z) dz.

(1a) *Lattice of E_1.* Let Lambda_1 = { int_gamma omega : gamma in H_1(E_1(C), Z) }. The map
phi_1 is the composite of the Abel–Jacobi map iota: X_0(N) -> J_0(N) and the quotient map
pi: J_0(N) -> E_1. Under the description of (ES) of J_0(N)(C) as C^g/Lambda, iota_* sends the class
of a loop delta to (minus) its period vector, so iota_*: H_1(X_0(N), Z) -> H_1(J_0(N)(C), Z) = Lambda
is surjective, Lambda being by definition the Z-span of these period vectors. The kernel
I_f J_0(N) of pi is an abelian subvariety, hence connected. For a surjective homomorphism of complex
tori pi: V/L -> V'/L' with connected kernel, pi_*: L -> L' is surjective: given lambda' in L', pick
v in V with pi_lin(v) = lambda'; then v mod L lies in the kernel, which is connected and therefore
equal to the image of the linear subspace W = ker(pi_lin); so v = w + lambda with w in W, lambda in L,
and pi_lin(lambda) = lambda'. Hence (phi_1)_* = pi_* iota_* is surjective onto H_1(E_1(C), Z), and
Lambda_1 = { int_{(phi_1)_* delta} omega } = { int_delta phi_1^* omega } = c { int_delta 2 pi i f dz :
delta in H_1(X_0(N), Z) } = c Lambda_f
by (ES) (Corollary 2.1.2 identifies Lambda_f with the periods over H_1(X_0(N), Z)).

(1b) *E_1 is Q-isomorphic to E_f; L-function, conductor, isogeny to E.* The differential omega is
defined over Q (generic fibre of a differential on the Néron model over Z). Choose a Weierstrass
model W of E_1 over Q; its invariant differential omega_W is a non-zero Q-rational invariant
differential, so omega = u omega_W with u in Q^x (the invariant differentials over Q form a
1-dimensional Q-vector space). Rescaling the model by (x, y) -> (u^2 x, u^3 y) (over Q) we may assume
omega_W = omega, so by (W) the lattice of periods of omega is Lambda_1 and the model
y^2 = 4x^3 - g_2(Lambda_1) x - g_3(Lambda_1) of E_1 is defined over Q, with lattice invariants
c_4(Lambda_1), c_6(Lambda_1) in Q. By (1a) and homogeneity,
c_4(Lambda_1) = c^{-4} c_4(Lambda_f), c_6(Lambda_1) = c^{-6} c_6(Lambda_f), with c in Q^x. Two
Weierstrass models over Q whose invariants are related by (c_4, c_6) -> (c^{-4} c_4, c^{-6} c_6) with
c in Q^x are isomorphic over Q (by (x, y) -> (c^{-2} x, c^{-3} y)). Hence E_1 is isomorphic over Q to
the curve E_f of (ES); therefore E_1 has conductor N and L(E_1, s) = L(f, s). By (MOD),
L(E,s) = L(f,s) = L(E_1,s), so E and E_1 have the same Euler factors at every prime, and by (F)
there is an isogeny psi: E_1 -> E defined over Q. In particular, the abelian variety A := E_1 is of
GL_2-type (dimension 1, End^0 containing Q) of conductor N, and its associated weight 2 cusp form is
f, as required in (FW-C).

(1c) *The period Omega_f.* Under C/Lambda_1 = E_1(C) (with omega <-> dz) and C/Lambda_f = E_f(C)
(with dz), the isomorphism of (1b) is z -> c z, which pulls omega back to c dz. So the differential
on E_1 that corresponds to the differential dz of E_f = C/Lambda_f, i.e. the differential
omega_f := c^{-1} omega with phi_1^* omega_f = 2 pi i f(z) dz, is the differential of the modular
form f, and the period of f is
Omega_f := int_{E_1(R)} |omega_f| = Omega_{E_1} / |c| = Omega_{E_1} / c_{E_1},
where Omega_{E_1} = int_{E_1(R)} |omega| is the Néron period of E_1 (omega = +-omega_{E_1}, see
Conventions). This is the reading of Omega_f given by the remark after (FW-C) ("the same as the
Neron period up to the Manin constant"), applied to the optimal curve A = E_1, for which the Manin
constant is defined. Any other normalisation of "the period of f" that differs from this one by a
factor 2^a (for instance the least positive real element of Lambda_f, or the integral over the
identity component of E_f(R), which differ from int_{E_f(R)} |dz| by the number of real components,
1 or 2) has the same p-adic valuation, since p is odd.

(1d) *p does not divide the Manin constant.* p is odd and p does not divide N (good reduction), so
p^2 does not divide 4N; by [agasheribetstein2006, Theorem 2.3], p does not divide c_{E_1}, and
c_{E_1} is an integer by [agasheribetstein2006, Theorem 2.2]. Hence ord_p(c_{E_1}) = 0 and
ord_p(Omega_f / Omega_{E_1}) = 0 in the sense that Omega_f/Omega_{E_1} = 1/c_{E_1} is a rational
number of p-adic valuation 0.

**Step 2 (local structure at p).** E_1 has good reduction at p (conductor N, p not dividing N) and
a_p(E_1) = a_p(f) = a_p(E) by (1b) and (MOD), so p divides a_p(E_1): p is supersingular for E_1.

(2a) *The reduction has Hasse invariant zero.* Let C = E~_1 over F_p and pi its Frobenius
endomorphism; by (FROB), pi^2 - a_p pi + p = 0 in End(C). Suppose C(F_p-bar) had a point of order p.
The group C[p](F_p-bar) is then cyclic of order p (it has order at most p, since [p] is inseparable
in characteristic p), and pi acts on it bijectively (pi is the bijection (x, y) -> (x^p, y^p) on
C(F_p-bar)), i.e. as multiplication by some u in F_p^x. Since p kills C[p], the relation gives
u^2 - a_p u = 0 in F_p, so u = a_p mod p, and a_p is not divisible by p — a contradiction. So
C(F_p-bar) has no point of order p; this excludes case (1) of (S12) (in which the kernel of p in
C(F_p-bar) has order p), so the Hasse invariant of C is zero and E_1/Q_p is in case (2) of (S12).

(2b) *Image of G_{Q_p}.* Apply (S12) with K = Q_p (characteristic 0, complete, residue field
k = F_p, e = 1). By (c), the image of inertia in GL(E_1[p]) = GL_2(F_p) is a cyclic group C of order
p^2 - 1; by (d), since F_p does not contain F_{p^2}, the image H of G_{Q_p} is the normaliser of C,
and in particular H contains C and H != C.

(2c) *E_1[p] (x) F_p-bar is an irreducible G_{Q_p}-module.* Let s generate C. The matrix s is
semisimple (its order p^2 - 1 is prime to p). If its two eigenvalues zeta_1, zeta_2 in F_p-bar were
equal, s would be a scalar matrix in GL_2(F_p), of order dividing p - 1 < p^2 - 1; so
zeta_1 != zeta_2 and s has exactly two eigenlines L_1, L_2 in F_p-bar^2. Every
element of C is a power of s, so C preserves L_1 and L_2. The centraliser of s in GL_2(F_p) is C:
the F_p-algebra F_p[s] in M_2(F_p) is a field (s has no eigenvalue in F_p, otherwise it would be
diagonalisable over F_p with eigenvalues of order dividing p - 1, i.e. of order < p^2 - 1), of
degree 2, hence F_p[s] = F_{p^2}, and the centraliser of a quadratic subfield of M_2(F_p) is the
subfield itself; its unit group F_{p^2}^x has order p^2 - 1 and contains C, so equals C. Take
h in H \ C. Since h normalises C, h s h^{-1} in C preserves L_1 and L_2, so h permutes {L_1, L_2}.
If h fixed L_1 and L_2, h would be diagonal in a basis of eigenvectors of s and would commute with
s, so h would lie in C — excluded. So h exchanges L_1 and L_2. Now a G_{Q_p}-stable line L in
F_p-bar^2 is C-stable, hence (s having distinct eigenvalues) equal to L_1 or L_2, and it is not
h-stable — a contradiction. So E_1[p] (x) F_p-bar is irreducible under G_{Q_p}. Consequences:
(i) E_1[p] is absolutely irreducible as a G_Q-module; (ii) (E_1[p] (x) F)|G_{Q_p} is irreducible for
every finite extension F of F_p, hence semisimple and not a direct sum of two characters;
(iii) E_1(Q)[p] = 0: it is a subspace of E_1[p] on which G_{Q_p} acts trivially, so it is 0, a
G_{Q_p}-stable line, or E_1[p] with trivial action, and the last two are excluded by (2c). Hence
ord_p #T(E_1) = 0.

**Step 3 (the hypotheses of (FW-T) and (FW-C) for f).** Let rho_f: G_Q -> GL_2(O) be the source's
representation on a G_Q-stable O-lattice T in M(f)_{et,p} and rhobar_f its reduction (O the ring
of integers of a finite extension of Q_p, varpi a uniformiser). For k = 2 the p-adic realisation
V = M(f)_{et,p} is, up to the Tate twist and the duality fixed by the source's normalisation, the
rational p-adic Tate module (with coefficients extended to O[1/p]) of an elliptic curve isogenous to
E_1, hence of E_1 itself (an isogeny induces an isomorphism of rational Tate modules); the source
itself uses T_pA (x) O as the lattice for A in the proof of Corollary 5.4. The reduction does not
depend on the lattice once one stable lattice T_0 has irreducible reduction: given another stable
lattice T, scale it so that T is contained in T_0 but not in varpi T_0; the image of T in
T_0/varpi T_0 is a non-zero G_Q-stable subspace, hence everything, so T + varpi T_0 = T_0 and
T = T_0 by Nakayama's lemma. Taking T_0 = (T_pE_1 (x) O, or its dual, twisted), whose reduction is
irreducible by (2c), we get in any of these normalisations: rhobar_f (x) F_p-bar is isomorphic to
(E_1[p] (x) F_p-bar) (x) omega^a or to its dual twisted by omega^a, for some integer a, with omega
the mod p cyclotomic character. Irreducibility of the
restriction to G_{Q_p} over F_p-bar and absolute irreducibility over G_Q are preserved by twisting
by a character and by duality. So, by Step 2:

* *absolute irreducibility* (hypothesis of (FW-T); hypothesis 1 of Theorem 5.1, as a
  G_{Q,Sigma}-representation, G_Q -> G_{Q,Sigma} being surjective): holds by (2c)(i);
* *hypothesis (1) of (FW-T)* (= hypothesis 2 of Theorem 5.1): (rhobar_f|G_{Q_p})^ss =
  rhobar_f|G_{Q_p} is irreducible over F by (2c)(ii), so it is not of the form chibar (+) chibar
  chibar_cyc;
* *hypothesis (2) of (FW-T), with l || N, l != p*: this is (FW2), assumed, for rhobar = rhobar_f in
  the source's normalisation, with k = 2; it also gives hypothesis 3 of Theorem 5.1 (mu unramified,
  and non-trivial, as Theorem 5.1 requires because rhobar_f|G_{Q_p} is irreducible);
* *oddness*: by the remark after Theorem 5.1, which applies since hypotheses 1–3 of Theorem 5.1
  hold, det rho_f is an odd power of chi_cyc; complex conjugation acts on mu_p by inversion and
  p is odd, so det rhobar_f(complex conjugation) = -1;
* *f*: the newform f of (MOD) is a normalised eigencuspform in S_2(Gamma_0(N)) (N = N p^0 in
  Theorem 5.1, as p does not divide N), with rhobar_f = rhobar by the choice rhobar := rhobar_f, and
  l || N by (FW2).

So (FW-T) and its body version Theorem 5.1 apply. For (FW-C) with A = E_1: A is of GL_2-type, of
conductor N, with associated form f (1b); L(A,1) = L(f,1) = L(E,1) != 0 because r_an(E) = 0; and
the hypotheses of Theorem 1.7 hold for the residual representation of f, which is the hypothesis of
the body version Corollary 5.4 ("f satisfies the assumptions of theorem 5.1"). (The introduction's
wording "the Galois representation A[p] satisfies all the hypotheses of theorem 1.7" is read in
the source's normalisation, where the representation attached to A is that of f; absolute
irreducibility, oddness and hypothesis (1) hold for A[p] = E_1[p] literally as well, by Step 2 and
the Weil pairing, and hypothesis (2) is, by the definition of (FW2), imposed on rhobar_f.)
Therefore (FW-C) gives
(3.1) v_p( L(E_1,1)/Omega_f ) = v_p( #Sha(E_1/Q)[p^infty] prod_{q | N} Tam_q(E_1/Q) ).

**Step 4 (the p-part of BSD for E_1).** By (1b), r_an(E_1) = r_an(E) = 0 (same L-function). By
(RANK), rk E_1(Q) = 0 and Sha(E_1/Q) is finite, so Reg(E_1) = 1 and
v_p(#Sha(E_1/Q)[p^infty]) = ord_p #Sha(E_1/Q). By (RAT0), L(E_1,1)/Omega_{E_1} is in Q, and it is
non-zero. By (1c)–(1d), L(E_1,1)/Omega_f = c_{E_1} L(E_1,1)/Omega_{E_1} with ord_p(c_{E_1}) = 0, so
v_p(L(E_1,1)/Omega_f) = ord_p(L(E_1,1)/Omega_{E_1}). Tam_q(E_1/Q) is the local Tamagawa number
c_q(E_1) (the source uses the standard notation without restating it), and c_q(E_1) = 1 for q not
dividing N, so prod_{q | N} Tam_q(E_1/Q) = prod_l c_l(E_1). By (2c)(iii), ord_p #T(E_1)^2 = 0.
Substituting in (3.1):
ord_p( L(E_1,1) / (Omega_{E_1} Reg(E_1)) ) = ord_p( #Sha(E_1/Q)[p^infty] prod_l c_l(E_1) / #T(E_1)^2 ),
and the left-hand quotient is a non-zero rational number. This is P_p(E_1).

**Step 5 (transfer to E).** psi: E_1 -> E is an isogeny over Q (1b) and Sha(E_1)[p^infty] is
finite (Step 4). By (ISO)(d), P_p(E) holds. By (RANK) applied to E (r_an(E) = 0), rk E(Q) = 0, so
Reg(E/Q) = 1, and Sha(E/Q) is finite, so ord_p #Sha(E)[p^infty] = ord_p #Sha(E/Q). With r = 0,
P_p(E) reads
ord_p( L(E,1) / (Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),
which is the statement. QED.

## Dependencies (ledger steps used)

BSD.MOD, BSD.R01.RANK, BSD.R01.FORM.RAT0, BSD.R01.FORM.ISO (all PROVEN).

## Review points

1. **Omega_f.** The source does not define Omega_f; Step 1c makes precise the reading given by the
   source's own remark after Corollary 1.10 (Néron period up to the Manin constant), applied to the
   optimal curve. The conclusion only needs v_p(Omega_f) = v_p(Omega_{E_1}); it holds for every
   normalisation of the period of f of the form (2-power or rational p-adic unit) x Omega_{E_1}/c.
2. **Normalisation of rhobar_f.** The source's rho_f has determinant chi_cyc^{1-k} by the displayed
   shape in hypothesis (2) and the remark after Theorem 5.1; Step 3 only uses that rhobar_f is a
   twist of E_1[p] or of its dual, which holds in every normalisation, and (FW2) is assumed in the
   source's normalisation. The identification of M(f)_{et,p} for k = 2 with a twist of V_pE_1 or of
   its dual (Eichler–Shimura; the source cites Scholl for M(f)) is used without a separate numbered
   locator; the source makes the same identification (T_pA) in the proof of Corollary 5.4.
3. **Tam_q.** Read as the local Tamagawa number c_q (standard notation, not restated in the source).
4. **Source status.** [fouquetwan2021] is an arXiv preprint (v3, 2022) without a journal reference.
5. **Locators not re-read.** (FROB) [silverman2009, Theorem V.2.3.1]; (W) as in BSD.R01.FORM.RAT0;
   the Néron/minimal differential identification [silverman1986, Appendix C, Section 15]. The
   theorem numbers of [agasheribetstein2006] (2.2, 2.3, 2.5) are those of the authors' online
   version, read in this attempt. [serre1972, Proposition 12] was read in this attempt in the
   journal scan.

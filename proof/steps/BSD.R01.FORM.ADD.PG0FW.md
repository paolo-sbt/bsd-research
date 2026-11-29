# BSD.R01.FORM.ADD.PG0FW — Additive p, rank zero, Fouquet–Wan hypotheses (FW1), (FW2), (MC)

Method: Iwasawa main conjectures — [fouquetwan2021, Corollary 5.4] (= introduction version
Corollary 1.10) with [fouquetwan2021, Theorem 5.1] (= introduction version Theorem 1.7), applied to
the X_0(N)-optimal curve E_1 in the isogeny class of E; period comparison through the Manin constant
of E_1, which is prime to p by the hypothesis (MC); transfer from E_1 to E by BSD.R01.FORM.ISO.

## Statement (ledger wording)

Let E/Q be an elliptic curve of conductor N with r = r_an(E) <= 1, and let p be an odd prime with
p^2 | N (additive reduction at p). Notation: p* = (-1)^((p-1)/2) p; chi_{p*} is the quadratic
character of Q(sqrt(p*)); E' = E tensor chi_{p*}; omega is the mod-p cyclotomic character; rhobar_f
is the residual representation mod p of the newform f = f_E in the normalisation of
[fouquetwan2021] (k = 2). Local type at p: (PM) potentially multiplicative, ord_p(j_E) < 0; (PG)
potentially good, ord_p(j_E) >= 0, ordinary (PGO) or supersingular (PGS). (Irr): E[p] is
irreducible as an F_p[G_Q]-module. CM means End(E tensor Qbar) is an order in an imaginary quadratic
field. (FW1): there is no character chibar: G_{Q_p} -> Fbar_p^x with
(rhobar_f|G_{Q_p})^ss = chibar (+) chibar omega. (FW2): there is a prime l != p with l || N such that
rhobar_f|G_{Q_l} is a ramified extension 0 -> mu -> rhobar_f|G_{Q_l} -> mu chi_cyc^{-1} -> 0 with mu
the non-trivial unramified quadratic character of G_{Q_l}. (MC): p does not divide the Manin
constant of the X_0(N)-optimal curve in the isogeny class of E.

**Theorem.** Assume E has no CM, r_an(E) = 0, (Irr), (FW1), (FW2) and (MC). Then
ord_p( L^(r)(E,1) / (r! Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l / #E(Q)_tors^2 ),
with r = r_an(E) = 0, Omega_E the Néron period and Reg(E/Q) the Néron–Tate regulator; that is,
ord_p( L(E,1)/(Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ).

Hypotheses actually used: p odd, r_an(E) = 0, (Irr), (FW1), (FW2), (MC). The hypotheses "no CM" and
"p^2 | N" are not used in the argument (p^2 | N is the reason (MC) is assumed rather than proved:
Mazur's bound [agasheribetstein2006, Theorem 2.3] only gives p not dividing the Manin constant when
p^2 does not divide 4N). The local types (PM)/(PG) and the notation E', chi_{p*} are not used.

## Conventions

omega_E is the invariant differential of a global minimal Weierstrass model of E;
Omega_E = int_{E(R)} |omega_E|; c_l(E) = [E(Q_l) : E_0(Q_l)] (= 1 at good l); T(E) = E(Q)_tors;
Reg(E) = 1 when rk E(Q) = 0. For a prime p with Sha(E)[p^infty] finite, P_p(E) denotes the
statement "L^(r)(E,1)/(r! Omega_E Reg(E)) is a non-zero rational number and its ord_p equals
ord_p(#Sha(E)[p^infty] prod_l c_l(E) / #T(E)^2)", which is "the p-part of the BSD formula" in
BSD.R01.FORM.ISO. The differential omega_E generates (up to sign) the invariant differentials of
the Néron model of E over Z, so Omega_E is the Néron period of the statement
([silverman1986, Appendix C, Section 15], the reference given for this in
[agasheribetstein2006, Section 2]; not re-read; same convention as BSD.R01.FORM.RAT0 and
BSD.R01.FORM.ISO).

## Cited results

* **(MOD)** BSD.MOD (PROVEN; source bcdt2001): there is a normalised newform
  f = sum a_n(f) q^n in S_2(Gamma_0(N)) with L(E,s) = L(f,s); a_n(f) = a_n(E) are rational integers.
* **(RANK)** BSD.R01.RANK (PROVEN): for every elliptic curve E''/Q with r_an(E'') <= 1,
  rk E''(Q) = r_an(E'') and Sha(E''/Q) is finite.
* **(RAT0)** BSD.R01.FORM.RAT0 (PROVEN): for every elliptic curve E''/Q, L(E'',1)/Omega_{E''} is in Q.
* **(ISO)** BSD.R01.FORM.ISO (PROVEN): for an isogeny phi: E'' -> E''' over Q and a prime p: if
  Sha(E''/Q)[p^infty] is finite then Sha(E'''/Q)[p^infty] is finite, and P_p(E'') holds if and only
  if P_p(E''') holds. Isogenous curves have the same L-function, hence the same r_an.
* **(ES)** [cremona1997, Section 2.6] (as read for BSD.R01.FORM.RAT0): for a rational newform f in
  S_2(Gamma_0(N)), Lambda_f = {<{alpha, beta}, f> : alpha, beta in H*, alpha = beta mod Gamma_0(N)},
  <{alpha,beta}, f> = 2 pi i int_alpha^beta f(z) dz, is a discrete rank-2 subgroup of C, and
  E_f = C/Lambda_f is an elliptic curve over Q of conductor N with L(E_f,s) = sum a(n,f) n^{-s};
  [cremona1997, Section 2.14]: c_4 = 12 g_2(Lambda_f), c_6 = 216 g_3(Lambda_f) are rational;
  [cremona1997, Corollary 2.1.2]: M -> {alpha, M alpha} from Gamma_0(N) to H_1(X_0(N), Z) is
  surjective, so Lambda_f = { int_delta 2 pi i f(z) dz : delta in H_1(X_0(N), Z) };
  [cremona1997, Section 2.1]: J_0(N)(C) = C^g / Lambda with Lambda the Z-span of the period vectors
  of a Z-basis of H_1(X_0(N), Z).
* **(ARS)** [agasheribetstein2006, Section 2]: for a newform f of weight 2 on Gamma_0(N) with
  integer coefficients and I_f the kernel of T -> Z[..., a_n(f), ...], E_1 := J_0(N)/I_f J_0(N) is an
  elliptic curve over Q (the optimal quotient attached to f); phi_1: X_0(N) -> E_1 is
  x -> (infinity) - (x) followed by the quotient map; with omega a generator of the invariant
  differentials of the Néron model of E_1 over Z, phi_1^* omega = c 2 pi i f(z) dz for some c in Q^x,
  and the Manin constant is c_{E_1} = |c|. [agasheribetstein2006, Theorem 2.2] (Edixhoven): c_{E_1}
  is an integer. (No condition on N in either statement.) The X_0(N)-optimal curve of the ledger
  statement is this E_1 (it lies in the isogeny class of E by Step 1b), and (MC) says
  p does not divide the integer c_{E_1}.
* **(F)** Faltings' isogeny theorem [faltings1983], in the form of [diamondshurman2005, Section 8.8]:
  two elliptic curves over Q whose L-functions have the same Euler factors at all but finitely many
  primes are isogenous over Q.
* **(W)** Weierstrass uniformisation [silverman2009, Proposition VI.3.6, Theorem VI.5.1] (numbers
  from secondary citations, as in BSD.R01.FORM.RAT0): for a Weierstrass model W over C with invariant
  differential omega_W and period lattice Lambda_W there is an analytic isomorphism
  C/Lambda_W -> W(C) pulling omega_W back to dz, and g_2(Lambda_W), g_3(Lambda_W) are the coefficients
  of the model y^2 = 4x^3 - g_2 x - g_3 isomorphic to W with dx/y = omega_W; c_4(u Lambda) =
  u^{-4} c_4(Lambda), c_6(u Lambda) = u^{-6} c_6(Lambda).
* **(WP)** Weil pairing [silverman2009, Section III.8] (Proposition III.8.1; number from memory, not
  re-read): e_p: E[p] x E[p] -> mu_p is bilinear, alternating, non-degenerate and Galois equivariant.
  Hence for a basis (P, Q) of E[p], zeta = e_p(P,Q) is a primitive p-th root of unity and
  e_p(sigma P, sigma Q) = zeta^{det rhobar_E(sigma)} = sigma(zeta) = zeta^{omega(sigma)}, so
  det rhobar_E = omega for the G_Q-representation rhobar_E on E[p].
* **(TAME)** Structure of tame inertia ([serre1972, Section 1], not re-read; the same facts are
  recalled in the proof of [fouquetwan2021, Lemma 2.2]): the wild inertia subgroup of I_p is a
  pro-p group; the tame quotient I_t is pro-cyclic, isomorphic to lim F_{p^n}^x, and a Frobenius
  lift phi in G_{Q_p} acts on it by phi tau phi^{-1} = tau^p. The restriction of omega to I_p is
  surjective onto F_p^x (Q_p(mu_p)/Q_p is totally ramified of degree p - 1).
* **(FW-T)** [fouquetwan2021, Theorem 1.7] (arXiv:2107.13726v3, p. 7; text read in the arXiv PDF in
  this attempt): "Let p > 2 be an odd prime and let F/F_p be a finite extension. Let
  rhobar: G_Q -> GL_2(F) be an absolutely irreducible and odd Galois representation", with
  (1) there is no character chibar: G_{Q_p} -> F^x such that (rhobar|G_{Q_p})^ss = chibar (+)
  chibar_cyc chibar; (2) there exists l not dividing p such that rhobar|G_{Q_l} is a ramified extension
  0 -> mu chi_cyc^{1-k/2} -> rhobar|G_{Q_l} -> mu chi_cyc^{-k/2} -> 0 with mu: G_{Q_l} -> {+-1} the
  non-trivial unramified quadratic character. "Let f in S_k(Gamma_0(N)) be a normalized
  eigencuspform of weight k >= 2 such that rhobar_f = rhobar. If l || N, then the Iwasawa Main
  Conjecture (conjecture 1.5) holds for M(f)." **There is no condition on p | N.** The paragraph
  after the theorem (p. 7) says that the theorem requires very mild hypotheses on rhobar_f|G_{Q_p}
  and none on rho_f|G_{Q_p}, so "we may allow arbitrary bad reduction of M(f) at p", equivalently
  pi(f)_p may be supercuspidal; the abstract says the main conjecture is proved for
  f in S_k(Gamma_0(N)) "with arbitrary reduction type at p". (By contrast Theorem 1.6 and
  Theorem 1.13 of the same source assume p not dividing N, resp. crystalline; they are not used.)
* **(FW-T5)** Body version [fouquetwan2021, Theorem 5.1] (p. 68): "Let p >= 3 be a prime. Let
  f in S_k(Gamma_0(N p^r)) be a normalized eigencuspform with k >= 2", with: 1. rhobar_f is
  absolutely irreducible as a G_{Q,Sigma}-representation; 2. the semisimplification of
  rhobar_f|G_{Q_p} is not of the form chibar (+) chibar chibar_cyc; 3. there is l not dividing p with
  rhobar_f|G_{Q_l} a ramified extension 0 -> mu chi_cyc^{1-k/2} -> . -> mu chi_cyc^{-k/2} -> 0, mu an
  unramified character, and mu non-trivial if rhobar_f|G_{Q_p} is irreducible. "If l || N, then the
  zeta morphism is an isomorphism" (the main conjecture, the source's Conjecture 3.24). Remark after
  Theorem 5.1 (p. 69): under the hypotheses of the theorem det rho_f is an odd power of chi_cyc,
  "So the assumption that the semisimplification of rhobar_f|G_{Q_p} be different from
  chibar (+) chibar is automatically satisfied." Proof of Theorem 5.1 (pp. 73–74): rhobar is "the
  residual representation attached to M(f)(-(k-2)/2)"; by Lemma 2.8 there is a crystalline-and-short
  (or good ordinary) point in the same Hecke algebra congruent to f up to twist, and the conclusion
  is transported to the classical point of f through Propositions 5.5–5.8; no condition on the
  p-part of the level of f is used.
* **(FW-A)** Standing assumptions of the body text, not listed in Theorem 5.1 but in force in
  Sections 2–3 (read in this attempt):
  [fouquetwan2021, Assumption 2.1] (p. 17): 1. rhobar|G_{Q(sqrt(p*))} is absolutely irreducible,
  p* = (-1)^{(p-1)/2} p; 2. if rhobar|G_{Q_p} is an extension 0 -> chi_1 -> rhobar|G_{Q_p} -> chi_2 -> 0,
  then the ratio of chi_1 and chi_2 is not in {1, chi_cyc} (mod p cyclotomic).
  [fouquetwan2021, Assumption 3.5] (p. 24): if (rhobar|G_{Q_p})^ss = chi_1 (+) chi_2 then the ratio of
  chi_1 and chi_2 is not chi_cyc ("rhobar|G_{Q_p} cannot be an extension of the trivial character by
  the cyclotomic character (up to twist)").
  [fouquetwan2021, Assumption 3.7] (p. 25): there exists l || N, l != p, with
  dim_F rhobar^{I_l} = 1.
  (The orientation of the ratio in 2.1(2) and 3.5 is not legible in the extracted text; Step 3c
  checks both orientations.)
* **(FW-C)** [fouquetwan2021, Corollary 5.4] (p. 69): "Let A/Q be an abelian variety of GL_2-type of
  conductor N. [...] A is modular. Let f be the associated weight two cusp form. Assume that
  L(A,1) != 0 and that f satisfies the assumptions of theorem 5.1. Then
  v_p(L(A,1)/Omega_f) = v_p( |Sha(A/Q)[p^infty]| prod_{q | N} Tam_q(A/Q) )." (Proof: Theorem 5.1
  gives the isomorphism of the zeta morphism for T_pA (x) O_Iw; specialising at the augmentation
  ideal, with L(A,1) != 0, gives BSD at p.) Introduction version [fouquetwan2021, Corollary 1.10]
  (p. 8): the same conclusion with the hypothesis "the Galois representation A[p] satisfies all the
  hypotheses of theorem 1.7". **Remark after Corollary 1.10** (p. 9): the period in the corollary
  "is the one for the associated modular form. If A is an elliptic curve over Q, then this period
  is the same as the Neron period up to the Manin constant." (The remark's further mention of an
  unpublished result of Edixhoven on the primes dividing the Manin constant is not used.) No
  condition on p | N appears in either corollary. Source status: arXiv preprint, v3 of 8 Apr 2022,
  no journal reference.

## Proof

**Lemma A (irreducible = absolutely irreducible, p odd).** Let V be a 2-dimensional F_p[G_Q]-module
with det = omega (for example E[p] or E_1[p], by (WP)). If V is irreducible then V (x) F_p-bar is
irreducible.
Proof. Let c be complex conjugation. The action of c has order dividing 2 and determinant
omega(c) = -1 (c acts on mu_p by inversion and -1 != 1 in F_p as p is odd), so its eigenvalues are
1 and -1, distinct and in F_p; both eigenlines of c are defined over F_p. A G_Q-stable line L in
V (x) F_p-bar is c-stable, hence one of these eigenlines, so L = L_0 (x) F_p-bar with L_0 an F_p-line,
and L_0 = L cap V is G_Q-stable — contradicting irreducibility of V. QED.

**Step 1 (the optimal curve E_1 and the period of f).** Let f be the newform of (MOD); its
coefficients are integers, so (ARS) applies (no condition on N): let E_1 = J_0(N)/I_f J_0(N),
phi_1: X_0(N) -> E_1, omega and c in Q^x with phi_1^* omega = c 2 pi i f(z) dz.

(1a) *Lattice of E_1.* Let Lambda_1 = { int_gamma omega : gamma in H_1(E_1(C), Z) }. The map phi_1
is the composite of the Abel–Jacobi map iota: X_0(N) -> J_0(N) and the quotient map
pi: J_0(N) -> E_1. Under the description of (ES) of J_0(N)(C) as C^g/Lambda, iota_* sends the class
of a loop delta to (minus) its period vector, so iota_*: H_1(X_0(N), Z) -> H_1(J_0(N)(C), Z) = Lambda
is surjective, Lambda being the Z-span of these period vectors. The kernel I_f J_0(N) of pi is an
abelian subvariety, hence connected. For a surjective homomorphism of complex tori
pi: V/L -> V'/L' with connected kernel, pi_*: L -> L' is surjective: given lambda' in L', pick v in V
with pi_lin(v) = lambda'; then v mod L lies in the kernel, which is connected and therefore equal to
the image of the linear subspace W = ker(pi_lin); so v = w + lambda with w in W, lambda in L, and
pi_lin(lambda) = lambda'. Hence (phi_1)_* = pi_* iota_* is surjective onto H_1(E_1(C), Z), and
Lambda_1 = { int_delta phi_1^* omega : delta in H_1(X_0(N), Z) } = c Lambda_f by (ES).

(1b) *E_1 is Q-isomorphic to E_f; L-function, conductor, isogeny to E.* omega is defined over Q.
Choose a Weierstrass model W of E_1 over Q; omega = u omega_W with u in Q^x; rescaling by
(x, y) -> (u^2 x, u^3 y) we may assume omega_W = omega, so by (W) the period lattice of omega is
Lambda_1 and y^2 = 4x^3 - g_2(Lambda_1) x - g_3(Lambda_1) is a model of E_1 over Q, with c_4(Lambda_1),
c_6(Lambda_1) in Q. By (1a) and homogeneity c_4(Lambda_1) = c^{-4} c_4(Lambda_f),
c_6(Lambda_1) = c^{-6} c_6(Lambda_f), c in Q^x; two models over Q whose invariants are so related are
isomorphic over Q via (x, y) -> (c^{-2} x, c^{-3} y). Hence E_1 is Q-isomorphic to E_f of (ES), so
E_1 has conductor N and L(E_1,s) = L(f,s) = L(E,s) by (MOD). By (F) there is an isogeny
psi: E_1 -> E over Q; in particular E_1 is the X_0(N)-optimal curve in the isogeny class of E, and
(MC) is the statement that p does not divide c_{E_1}. A := E_1 is of GL_2-type (dimension 1), of
conductor N, with associated weight 2 cusp form f, as required in (FW-C).

(1c) *The period Omega_f.* Under C/Lambda_1 = E_1(C) (omega <-> dz) and C/Lambda_f = E_f(C) (dz), the
isomorphism of (1b) is z -> c z, which pulls omega back to c dz. So the differential of the modular
form f on E_1 is omega_f := c^{-1} omega (phi_1^* omega_f = 2 pi i f(z) dz), and the period of f is
Omega_f := int_{E_1(R)} |omega_f| = Omega_{E_1} / |c| = Omega_{E_1} / c_{E_1},
with Omega_{E_1} = int_{E_1(R)} |omega| the Néron period of E_1 (omega = +-omega_{E_1}). This is the
reading given by the remark after (FW-C) ("the same as the Neron period up to the Manin constant"),
for the optimal curve A = E_1. Other normalisations of the period of f differing from this one by a
power of 2 (least positive real period, integral over the identity component of E_1(R), or the
plus-period Omega_f^+ of the integral f-eigenlattice of H^1(X_0(N), Z), which for the optimal
quotient is phi_1^* H^1(E_1, Z) by the surjectivity in (1a)) have the same p-adic valuation since p
is odd.

(1d) *p does not divide the Manin constant.* By [agasheribetstein2006, Theorem 2.2] c_{E_1} is a
positive integer, and by (MC) p does not divide it. Hence Omega_f/Omega_{E_1} = 1/c_{E_1} is a
rational number of p-adic valuation 0. (This replaces the use of Mazur's bound
[agasheribetstein2006, Theorem 2.3], which is not available here: it requires p^2 not dividing 4N,
and p^2 | N.)

**Step 2 (residual representations of E, E_1 and f).**

(2a) *E_1[p] = E[p].* By (WP) det E[p] = omega, so by (Irr) and Lemma A, E[p] (x) F_p-bar is
irreducible. The isogeny psi of (1b) induces a G_Q-isomorphism V_p E_1 -> V_p E of rational Tate
modules, carrying T_p E_1 to a G_Q-stable Z_p-lattice T in V_p E. Two G_Q-stable lattices T, T_0 in a
representation whose reduction T_0/pT_0 is irreducible are homothetic: scale T so that T is
contained in T_0 but not in pT_0; the image of T in T_0/pT_0 is a non-zero G_Q-stable subspace, hence
everything, so T + pT_0 = T_0 and T = T_0 by Nakayama's lemma. Applying this to T_0 = T_p E,
T_p E_1 is isomorphic to T_p E as Z_p[G_Q]-module, hence E_1[p] = T_pE_1/p is isomorphic to E[p]. The
same argument with O-coefficients (O the ring of integers of a finite extension of Q_p, residue
field k, uniformiser varpi) applies to T_0 = T_pE (x) O, whose reduction E[p] (x) k is absolutely
irreducible.

(2b) *E_1(Q)[p] = 0.* E_1(Q)[p] is a G_Q-stable subspace of E_1[p] = E[p] on which G_Q acts trivially;
by irreducibility it is 0 or E_1[p], and the latter would make every line G_Q-stable. So
E_1(Q)[p] = 0 and ord_p #T(E_1) = 0.

(2c) *rhobar_f.* Let rho_f: G_Q -> GL_2(O) be the source's representation on a G_Q-stable O-lattice
in M(f)_{et,p}, and rhobar_f its reduction. For k = 2, M(f)_{et,p} is, up to the Tate twist and the
duality fixed by the source's normalisation, the rational Tate module of an elliptic curve with
L-function L(f,s), hence of a curve isogenous to E_1, hence V_pE_1 (x) E (rational Tate modules of
isogenous curves are isomorphic); the source itself uses T_pA (x) O for A in the proof of
Corollary 5.4. By the lattice argument of (2a), the reduction is independent of the lattice, so:
rhobar_f (x) k-bar is isomorphic to (E[p] (x) k-bar) (x) omega^a or to its dual twisted by omega^a, for
some integer a. Consequences: (i) rhobar_f is absolutely irreducible (twist and duality preserve
absolute irreducibility; Lemma A and (2a)); (ii) det rhobar_f = omega^{2a+1} or omega^{2a-1}, an odd
power of omega, by (WP); in particular det rhobar_f(c) = omega(c) = -1, i.e. rhobar_f is odd.

**Step 3 (the hypotheses of (FW-T), (FW-T5), (FW-A) and (FW-C) for f).** Take
rhobar := rhobar_f: G_Q -> GL_2(k), F := k.

(3a) *Hypotheses of Theorem 1.7 / Theorem 5.1.*
* p > 2 (Theorem 1.7), p >= 3 (Theorem 5.1): p is odd.
* rhobar absolutely irreducible and odd (Theorem 1.7); absolutely irreducible as a
  G_{Q,Sigma}-representation (Theorem 5.1 (1); G_Q -> G_{Q,Sigma} is surjective, Sigma containing p and
  the primes dividing N, outside which E and hence rhobar_f are unramified): Step 2c (i), (ii).
* Hypothesis (1) of Theorem 1.7 (= Theorem 5.1 (2)): this is (FW1), which excludes characters with
  values in Fbar_p^x, hence a fortiori with values in F^x.
* Hypothesis (2) of Theorem 1.7 with k = 2 (sub mu chi_cyc^0 = mu, quotient mu chi_cyc^{-1}),
  mu the non-trivial unramified quadratic character, l != p: this is (FW2), assumed for rhobar_f in the
  source's normalisation. It gives Theorem 5.1 (3) as well (mu unramified, and non-trivial in all
  cases, which is at least what Theorem 5.1 (3) requires).
* f: the newform of (MOD) is a normalised eigencuspform of weight k = 2 in S_2(Gamma_0(N)) with
  rhobar_f = rhobar. **Level at p.** Theorem 1.7 is stated for f in S_k(Gamma_0(N)) with no condition
  on p | N, and its following paragraph allows arbitrary bad reduction at p; so f of level N with
  p^2 | N is allowed. For Theorem 5.1 (f in S_k(Gamma_0(N p^r))): write N = N' p^r with r = ord_p(N)
  >= 2 and N' prime to p; then f is in S_2(Gamma_0(N' p^r)). Whether the source's "N" in
  Theorem 5.1 is meant to be prime to p (then take the pair (N', r)) or arbitrary (then take (N, 0)),
  f is a form of the required type.
* l || N: by (FW2) l || N, and since l != p, also l || N' (ord_l N' = ord_l N = 1), so the condition
  "l || N" of Theorem 1.7 / Theorem 5.1 holds under either reading of the level.

(3b) *Assumption 3.7.* With l from (FW2): mu and mu chi_cyc^{-1} are unramified at l (l != p), so
I_l acts on rhobar|G_{Q_l} through matrices (1 *; 0 1) in a basis adapted to the extension, and not
trivially since the extension is ramified. So rhobar^{I_l} is exactly the line mu: dim rhobar^{I_l}
= 1, with l || N, l != p.

(3c) *Assumptions 2.1 and 3.5.*
* 2.1(1): rhobar|G_K is absolutely irreducible for K = Q(sqrt(p*)). The field K is ramified only at
  p (its discriminant is p*), and l != p, so the inertia group I_l (at a place above l) lies in G_K.
  By (3b) there is sigma in I_l with rhobar(sigma) unipotent and not the identity; such a matrix is not
  diagonalisable. Suppose rhobar|G_K (x) k-bar has a stable line L. Let g be in G_Q \ G_K; since G_K is
  normal, gL is G_K-stable. If gL = L then L is G_Q-stable, contradicting Step 2c (i). Otherwise
  V = L (+) gL with both lines G_K-stable, so every element of rhobar(G_K) is diagonal in a basis
  adapted to L, gL — including rhobar(sigma), a contradiction.
* 2.1(2) and 3.5 (over every finite extension of k): suppose rhobar|G_{Q_p} (x) k' has a G_{Q_p}-stable
  line, with characters chi_1 (sub) and chi_2 (quotient), so (rhobar|G_{Q_p})^ss = chi_1 (+) chi_2.
  If chi_1 = chi_2 omega^{+-1} (either orientation of the ratio), then (rhobar|G_{Q_p})^ss =
  chibar (+) chibar omega with chibar = chi_2 or chibar = chi_1 — excluded by (FW1). If chi_1 = chi_2
  =: chi, then det rhobar|G_{Q_p} = chi^2; this case is excluded by the remark after Theorem 5.1
  (odd determinant), and directly: by (TAME), chi|I_p factors through the pro-cyclic group I_t and
  is invariant under tau -> tau^p, so (chi|I_t)^{p-1} = 1; the characters of I_t of order dividing
  p - 1 form a cyclic group of order p - 1, generated by omega|I_t (which has exact order p - 1, by
  (TAME)). Hence chi|I_p = omega^b|I_p for some b, and det rhobar = omega^{2a+-1} (Step 2c (ii)) gives
  omega^{2a+-1-2b}|I_p = 1, so p - 1 divides the odd integer 2a +- 1 - 2b — impossible since p - 1 is
  even. So the ratio of chi_1 and chi_2 is never 1 or omega^{+-1}, which gives 2.1(2) and 3.5. (When
  rhobar|G_{Q_p} has no stable line over any finite extension, both are vacuous.)

(3d) *Corollary 5.4.* A = E_1 is of GL_2-type, of conductor N, with associated form f (1b);
L(A,1) = L(f,1) = L(E,1) != 0 since r_an(E) = 0; and f satisfies the assumptions of Theorem 5.1
(3a)–(3c). This is the hypothesis of the body version Corollary 5.4. (The introduction wording of
Corollary 1.10, "A[p] satisfies all the hypotheses of theorem 1.7", is read in the source's
normalisation, where the residual representation attached to A is rhobar_f: absolute irreducibility,
oddness and (1) hold for A[p] = E_1[p] literally as well, being invariant under twist and duality,
while hypothesis (2) is imposed on rhobar_f, as in the ledger's (FW2); the body Corollary 5.4 states
its hypothesis on f.) Nothing in Corollary 5.4, Theorem 5.1 or Theorem 1.7 restricts p | N.
Therefore (FW-C) gives
(3.1) v_p( L(E_1,1)/Omega_f ) = v_p( #Sha(E_1/Q)[p^infty] prod_{q | N} Tam_q(E_1/Q) ).

**Step 4 (the p-part of BSD for E_1).** r_an(E_1) = r_an(E) = 0 (same L-function, (1b)). By (RANK),
rk E_1(Q) = 0 and Sha(E_1/Q) is finite, so Reg(E_1) = 1 and v_p(#Sha(E_1/Q)[p^infty]) =
ord_p #Sha(E_1/Q). By (RAT0), L(E_1,1)/Omega_{E_1} is in Q, and it is non-zero. By (1c)–(1d),
L(E_1,1)/Omega_f = c_{E_1} L(E_1,1)/Omega_{E_1} with ord_p(c_{E_1}) = 0, so
v_p(L(E_1,1)/Omega_f) = ord_p(L(E_1,1)/Omega_{E_1}). Tam_q(E_1/Q) is the local Tamagawa number
c_q(E_1) (standard notation, not restated in the source; Burns–Flach's comparison cited in the proof
of Corollary 5.4 uses the usual Tamagawa factors), and c_q(E_1) = 1 for q not dividing N, so
prod_{q | N} Tam_q(E_1/Q) = prod_l c_l(E_1); this includes the factor at the additive prime p, with no
special treatment. By (2b), ord_p #T(E_1)^2 = 0. Substituting in (3.1):
ord_p( L(E_1,1) / (Omega_{E_1} Reg(E_1)) ) = ord_p( #Sha(E_1/Q)[p^infty] prod_l c_l(E_1) / #T(E_1)^2 ),
and the left-hand quotient is a non-zero rational number. This is P_p(E_1).

**Step 5 (transfer to E).** psi: E_1 -> E is an isogeny over Q (1b) and Sha(E_1)[p^infty] is finite
(Step 4). By (ISO), P_p(E) holds. By (RANK) for E (r_an(E) = 0), rk E(Q) = 0, Reg(E/Q) = 1 and
Sha(E/Q) is finite, so ord_p #Sha(E)[p^infty] = ord_p #Sha(E/Q). With r = 0 (L^(r)(E,1)/r! = L(E,1)),
P_p(E) reads
ord_p( L(E,1) / (Omega_E Reg(E/Q)) ) = ord_p( #Sha(E/Q) prod_l c_l(E) / #E(Q)_tors^2 ),
which is the statement. QED.

## Dependencies (ledger steps used)

BSD.MOD, BSD.R01.RANK, BSD.R01.FORM.RAT0, BSD.R01.FORM.ISO (all PROVEN).

## Review points

1. **p | N in the source (the new point).** Checked in the text of arXiv:2107.13726v3: Theorem 1.7
   (p. 7) has f in S_k(Gamma_0(N)) with only l || N; the paragraph after it allows arbitrary bad
   reduction at p (supercuspidal pi(f)_p); the abstract says "arbitrary reduction type at p";
   Theorem 5.1 (p. 68) has f in S_k(Gamma_0(N p^r)); Corollaries 1.10 and 5.4 have no condition at p.
   The only results of the source with p not dividing N or crystalline hypotheses are Theorems 1.6
   and 1.13 (not used) and the internal crystalline points produced by Lemma 2.8 in the proof.
2. **Hidden standing assumptions.** Assumptions 2.1, 3.5 and 3.7 of the body are not listed in
   Theorem 5.1; Step 3b–3c shows they follow from (Irr), (FW1), (FW2) and the odd determinant. The
   orientation of the character ratio in 2.1(2)/3.5 was not legible in the extracted PDF text; the
   argument covers both orientations.
3. **Omega_f.** Undefined in the source apart from the remark after Corollary 1.10; Step 1c makes
   that reading precise for the optimal curve; any normalisation differing by a power of 2 or a
   p-adic unit gives the same conclusion. The Manin-constant step uses only (MC) and
   [agasheribetstein2006, Theorem 2.2]; no bound at additive p is claimed.
4. **Normalisation of rhobar_f.** Step 2c uses only that rhobar_f is a twist of E[p] or of its dual;
   (FW1) is invariant under twist and duality, and (FW2) is assumed in the source's normalisation.
   The identification of M(f)_{et,p} for k = 2 with a twist of V_pE_1 or its dual is used without a
   separate numbered locator, as the source does in the proof of Corollary 5.4.
5. **Locators not re-read.** (WP) [silverman2009, Proposition III.8.1]; (W) as in
   BSD.R01.FORM.RAT0; (TAME) [serre1972, Section 1]; [silverman1986, Appendix C, Section 15].
   [agasheribetstein2006, Theorem 2.2] as recorded in the bibliography note.
6. **Source status.** [fouquetwan2021] is an arXiv preprint (v3, 2022) without journal reference.

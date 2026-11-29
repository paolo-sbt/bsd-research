# BSD.R01.FORM.POS — Positivity of the leading coefficient for r_an <= 1

Method: Waldspurger-type positivity of central values (central value controlled by a
non-negative quadratic quantity), in the form of the GL(2) case of the Lapid–Rallis
nonnegativity theorem; for r_an = 1 the rank-zero result is transported by the
Gross–Zagier formula.

## Statement

**Theorem.** Let E/Q be an elliptic curve and r = r_an(E) = ord_{s=1} L(E,s).
(a) For every elliptic curve E/Q: L(E,1) >= 0. In particular, if r = 0 then L(E,1) > 0.
(b) If r = 1 then L'(E,1) > 0.
Hence for r <= 1: L^(r)(E,1) > 0.

## Status of this draft (attempt 3)

COMPLETE. Part (a) (hence the case r_an = 0) uses BSD.MOD and [lapidrallis2003, Theorem 1].
Part (b) (the case r_an = 1) uses in addition BSD.R01.NV1 (now PROVEN,
bsd-research/proof/steps/BSD.R01.NV1.md), BSD.R01.GZ (PROVEN) and Lemma F with Corollary F'
(proved below). Changes from attempt 2: BSD.R01.NV1 is used exactly in its PROVEN wording; its
hypotheses on D and K are checked against those of BSD.R01.GZ; Corollary F' shows that the
L-function L(E^D,s) of NV1 (defined there as the twisted series L(f_D,s)) is the Hasse-Weil
L-function of the twist model E^D used in Lemma F and in part (a).

## Ledger dependencies

depends: BSD.MOD, BSD.R01.GZ, BSD.R01.NV1 (all three PROVEN).

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular; L(E,s) = L(f,s) for a weight-2 newform
  f of level N (the conductor), and L(E,s) is entire, so r_an(E) is defined.
- Part (a) uses nothing else from the ledger.
- Part (b) additionally uses:
  - **BSD.R01.NV1** (PROVEN; bsd-research/proof/steps/BSD.R01.NV1.md). PROVEN wording: let E/Q
    be an elliptic curve of conductor N with r_an(E) = 1. Then there is a fundamental
    discriminant D < 0 such that (1) (D,2N) = 1, and D is congruent to a square modulo 4N (in
    fact D = 1 mod 8 and D is a square in Q_p for every prime p | N); (2) L(E^D,1) != 0.
    Consequently, for K = Q(sqrt D): every prime p | N splits in K, and
    ord_{s=1} L(E/K,s) = 1. Convention of that step: for (D,N) = 1, chi_D is the Kronecker
    character of Q(sqrt D) and L(E^D,s) := L(f_D,s) = sum_n chi_D(n) a_n n^{-s}, where
    f = sum a_n q^n is the newform of E.
  - **BSD.R01.GZ** (PROVEN; grosszagier1986). Hypotheses of that step: K imaginary quadratic of
    discriminant D with (D,2N) = 1 and D congruent to a square modulo 4N. These are exactly
    hypotheses (1) of BSD.R01.NV1 together with D < 0 (K = Q(sqrt D) imaginary, and D is its
    discriminant since D is a fundamental discriminant). For such K, by [grosszagier1986,
    Theorem V.2.1] (p. 311, as checked in bsd-research-ops/ledger/reviews/BSD.R01.GZ.verify-proofs.md):
    L'(E/K,1) = ||omega||^2 hhat(P_K) / (c^2 u_K^2 |D|^{1/2}),
    where ||omega||^2 = int_{E(C)} |omega ^ omegabar| for a Neron differential omega,
    c is the Manin constant of the modular parametrisation (a non-zero integer), u_K =
    #O_K^x/2, P_K in E(K) is the Heegner point and hhat the Neron-Tate height (normalised
    over H as in the source; another normalisation changes the constant by a positive factor).
    The source notes (p. 310) that its L(f,1,s) is the Hasse-Weil L-function L(E/K,s).
  - **Lemma F** (proved below, Step 5bis): L(E/K,s) = L(E,s) L(E^D,s) for K as in BSD.R01.GZ,
    with E^D the twist model and L(.,s) the Hasse-Weil L-function.
  - **Corollary F'** (proved below, Step 5bis): for such D, the Hasse-Weil L-function of the
    twist model E^D equals L(f_D,s), i.e. it is the L(E^D,s) of BSD.R01.NV1.
- The positivity of the Gross-Zagier constant is read from the formula of [grosszagier1986,
  Theorem V.2.1] recorded in the citation review of BSD.R01.GZ
  (bsd-research-ops/ledger/reviews/BSD.R01.GZ.verify-proofs.md, result ACCEPT), not from the
  phrase "non-zero constant" of the BSD.R01.GZ statement.

## Cited results

1. [lapidrallis2003, Theorem 1] (read in the arXiv text, arXiv:math/0402371): Let F be a
   number field and pi a symplectic cuspidal (automorphic) representation of GL_n(A_F).
   Then L(1/2,pi) >= 0. Here (Section 2 of the paper) pi is called symplectic if the partial
   L-function L^S(s,pi,wedge^2) has a pole at s = 1; L(s,pi) is the standard L-function,
   the product over all places including the archimedean ones (Section 2.1, proof of
   Theorem 1). The introduction states that for n = 2, pi is symplectic exactly when its
   central character is trivial, and that the case n = 2 was first proved in general by
   [guo1996] (via a variant of Jacquet's relative trace formula, i.e. the Waldspurger-type
   period approach).
2. [lapidrallis2003, Section 2.1, proof of Theorem 1], local facts used: for every place v,
   L(s,pi_v) is real for real s (pi_v is equivalent to its Hermitian dual), holomorphic and
   non-zero for real s >= 1/2; for v finite L(s,pi_v) -> 1 as s -> +infinity (s real); for
   v archimedean L(s,pi_v) = prod_i Gamma_R(s - s_i) with s_i in C and sum_i Im s_i = 0,
   and L(s,pi_v) -> +infinity as s -> +infinity; and L(s,pi) is a convergent Euler product for s > 1.
3. [loefflerweinstein2012, Sections 1.1 and 2.1] (read in the arXiv text; they refer to
   [gelbart1975, Section 3 and Prop. 5.21], not read): for a newform f of weight k and
   character epsilon there is an automorphic representation pi_f of GL_2(A_Q), spanned by
   the right translates of an adelic lift phi_f, which lies in the space of cusp forms with
   central character omega (the adelic character attached to epsilon); for an eigenform it is
   irreducible, pi_f = (x)'_v pi_{f,v}; for p not dividing N, pi_{f,p} is the unramified
   principal series whose Satake parameters, in the arithmetic normalisation used in
   Section 1.1 there, are the roots of X^2 - a_p X + epsilon(p) p^{k-1}. (These are
   summary statements in the paper, not numbered theorems.)
4. [silverman1986, Appendix C, Section 16] (locator not re-read): the Euler factor of
   L(E,s) at a prime p of bad reduction is (1 - a_p p^{-s})^{-1} with a_p = 1, -1, 0 for
   split multiplicative, non-split multiplicative, additive reduction.
5. [silverman1986, Chapter VIII, Section 9, Theorem 9.3 and the definition preceding it]
   (locator not re-read): for an elliptic curve over a number field L, the canonical height
   is hhat(P) = (1/2) lim_{n -> infinity} 4^{-n} h_x([2^n]P), where h_x >= 0 is the (absolute,
   logarithmic) Weil height of the x-coordinate; hhat is a quadratic form.

6. [sutherland2023, Lecture 7, Theorem 7.3 and its proof] (text read): for an elliptic curve
   E over a finite field F_q with q-power Frobenius endomorphism pi_E(x:y:z) = (x^q:y^q:z^q),
   #E(F_q) = q + 1 - tr pi_E; the proof records hat(pi_E) pi_E = q.
   [sutherland2023, Lecture 6, Definition 6.17]: tr alpha := alpha + hat(alpha) (an integer);
   [ibid., Lemma 6.10]: alpha hat(alpha) = [deg alpha] = hat(alpha) alpha;
   [ibid., Lemma 6.12]: hat(alpha beta) = hat(beta) hat(alpha).
7. Definition of the Hasse-Weil L-function (used as a definition; [silverman1986, Appendix C,
   Section 16], locator not re-read): for an elliptic curve A over a number field L and a
   finite place v of L with residue field k_v of size q_v, take a minimal Weierstrass model of
   A over the completion O_{L_v}. The local factor is L_v(A,T) = 1 - a_v T + q_v T^2 with
   a_v = q_v + 1 - #A~(k_v) if the reduction A~ is non-singular (good reduction), 1 - T, 1 + T,
   1 for split multiplicative, non-split multiplicative, additive reduction; L(A/L,s) =
   prod_v L_v(A, q_v^{-s})^{-1}. By construction L_v(A,T) depends only on the L_v-isomorphism
   class of A. Standard facts on models used (locators [silverman1986, Chapter III, Table 3.1
   and Chapter VII, Section 1], not re-read): a change of Weierstrass coordinates with scaling
   u changes the discriminant by u^{-12}; hence an integral model with v(Delta) < 12 is
   minimal, and an integral model with v(Delta) = 0 is minimal with good reduction, its
   reduction being the model read modulo v.

The only computation is a symbolic identity check (Step 5bis, case C), run directly in PARI/GP
(script bsd-research-ops/ledger/aux/BSD.R01.FORM.POS/twist_model_check.gp, output in
bsd-research-ops/ledger/aux/BSD.R01.FORM.POS/twist_model_check.out); it only re-checks an
identity that is also verified by hand in the text.


## Proof

### Step 0. Real-analytic preliminaries

For p not dividing N, a_p = p + 1 - #E(F_p) and |a_p| <= 2 sqrt p (Hasse), so the Euler
product L(E,s) = prod_{p nmid N} (1 - a_p p^{-s} + p^{1-2s})^{-1} prod_{p | N} (1 - a_p p^{-s})^{-1}
converges absolutely for Re s > 3/2. By cited result 4, for p | N we have a_p in {-1,0,1},
hence

  (0.1) for every p | N: 1 - a_p/p >= 1 - 1/p > 0.

By BSD.MOD, L(E,s) = L(f,s) has integer Dirichlet coefficients and extends to an entire
function; by uniqueness of Dirichlet coefficients a_p(f) = a_p(E) for all p.

### Step 1. The automorphic representation and its symplecticity

Since f is in S_2(Gamma_0(N)), its character epsilon is trivial, so pi := pi_f (cited result 3)
is an irreducible cuspidal automorphic representation of GL_2(A_Q) with trivial central
character omega = 1; in particular pi is unitary.

Unramified local factors. Let p not divide N. By cited result 3 (k = 2, epsilon = 1), the
arithmetic Satake parameters of pi_p are the roots of X^2 - a_p X + p. The normalisation in
which the central character is trivial (unitary normalisation) divides them by p^{1/2}
(this is also the normalisation of [loefflerweinstein2012, Prop. 2.8], where chi_1(p) =
a_p(f)/p^{(k-1)/2}); so pi_p = pi(chi_1,chi_2) with unramified characters satisfying

  alpha_p + beta_p = a_p p^{-1/2},  alpha_p beta_p = 1,   alpha_p = chi_1(p), beta_p = chi_2(p).

(Normalisation check: the product alpha_p beta_p is the value at p of the central
character, which is 1; the arithmetic product is p = p^{1/2} * p^{1/2}.) The standard local
L-factor of an unramified principal series is L(s,pi_p) = ((1 - alpha_p p^{-s})(1 - beta_p p^{-s}))^{-1}, so

  (1.1) L(s,pi_p) = (1 - a_p p^{-1/2-s} + p^{-2s})^{-1} = L_p(E, s + 1/2)   (p nmid N),

where L_p(E,s) is the Euler factor of L(E,s) at p. Likewise
L(s,pi_p,wedge^2) = (1 - alpha_p beta_p p^{-s})^{-1} = (1 - p^{-s})^{-1}.

Symplecticity. For any finite set S of places containing infinity and the primes dividing
N, L^S(s,pi,wedge^2) = prod_{p notin S} (1 - p^{-s})^{-1} = zeta(s) prod_{p in S finite} (1 - p^{-s}),
which has a pole at s = 1 (zeta has a simple pole there and the finite product is non-zero at
s = 1). Hence pi is symplectic in the sense of [lapidrallis2003, Section 2] (consistent with the
statement there that for n = 2 this is equivalent to trivial central character).

### Step 2. Positivity of the local factors at s = 1/2

Let v be any place. By cited result 2, g_v(s) := L(s,pi_v) is a continuous real-valued
function on [1/2, infinity) without zeros. For v finite, g_v(s) -> 1 as s -> +infinity, so
g_v(s) > 0 for s large; for v = infinity, g_v(s) -> +infinity, so again g_v(s) > 0 for s large.
By the intermediate value theorem a continuous function on the interval [1/2, infinity)
without zeros has constant sign, hence

  (2.1) L(1/2, pi_v) > 0 for every place v.

### Step 3. Comparison of L(s,pi) with L(E,s)

Let S = {infinity} union {p : p | N}. For Re s > 1 the Euler product of L(s,pi) converges
absolutely (cited result 2; for p notin S this also follows from (1.1) and Step 0), and by (1.1)

  L(s,pi) = prod_{v in S} L(s,pi_v) * prod_{p nmid N} L_p(E, s+1/2)
          = prod_{v in S} L(s,pi_v) * L(E, s+1/2) * prod_{p | N} (1 - a_p p^{-s-1/2})      (Re s > 1).

Define G(s) := prod_{v in S} L(s,pi_v) * L(E,s+1/2) * prod_{p | N} (1 - a_p p^{-s-1/2}).
Each factor is meromorphic on C: L(E,.) is entire (BSD.MOD), the finite products are
polynomials in p^{-s}, L(s,pi_p) for p | N is the reciprocal of a polynomial in p^{-s}
(rational in p^{-s}), and L(s,pi_infinity) is a finite product of Gamma_R-factors. So G is
meromorphic on C and holomorphic at s = 1/2 (by cited result 2 the local factors are
holomorphic at s = 1/2). The value L(1/2,pi) in [lapidrallis2003, Theorem 1] is that of the
meromorphic continuation of L(s,pi) from Re s > 1; since G is meromorphic on the connected
set C and agrees with L(s,pi) on Re s > 1, the continuation of L(s,pi) is G, and

  (3.1) L(1/2,pi) = prod_{v in S} L(1/2,pi_v) * L(E,1) * prod_{p | N} (1 - a_p/p).

### Step 4. Proof of (a)

By Step 1 and [lapidrallis2003, Theorem 1] (F = Q, n = 2), L(1/2,pi) >= 0. By (2.1) and (0.1)
the factor C_E := prod_{v in S} L(1/2,pi_v) * prod_{p | N}(1 - a_p/p) in (3.1) is a positive
real number. Hence L(E,1) = L(1/2,pi)/C_E >= 0. If r_an(E) = 0 then L(E,1) != 0 by definition
of r_an, so L(E,1) > 0. This proves (a), for every elliptic curve E/Q.

### Step 5. Proof of (b)

Let r_an(E) = 1, so L(E,1) = 0 and L'(E,1) != 0. By BSD.R01.NV1 (PROVEN) there is a
fundamental discriminant D < 0 with (D,2N) = 1, D congruent to a square modulo 4N, and
L(f_D,1) != 0 (the value L(E^D,1) in the convention of NV1). Put K = Q(sqrt D); it is
imaginary quadratic of discriminant D, so K satisfies the hypotheses of BSD.R01.GZ and of
Lemma F. From now on E^D denotes the twist model of Step 5bis; by Corollary F' its
Hasse-Weil L-function is L(E^D,s) = L(f_D,s), so the two meanings of L(E^D,s) agree.

(i) E^D is an elliptic curve over Q (its discriminant D^6 Delta(E) is non-zero, (T2)) with
L(E^D,1) = L(f_D,1) != 0, i.e. r_an(E^D) = 0. By (a) applied to E^D (part (a) holds for every
elliptic curve over Q): L(E^D,1) > 0.

(ii) By Lemma F (Step 5bis) and the product rule, using L(E,1) = 0:
  L'(E/K,1) = L'(E,1) L(E^D,1) + L(E,1) L'(E^D,1) = L'(E,1) L(E^D,1).

(iii) K satisfies the hypotheses of BSD.R01.GZ, so by [grosszagier1986, Theorem V.2.1]
  L'(E/K,1) = ||omega||^2 hhat(P_K) / (c^2 u_K^2 |D|^{1/2}).
Here ||omega||^2 = int_{E(C)} |omega ^ omegabar| > 0, since omega is a non-zero holomorphic
differential, so |omega ^ omegabar| is a non-zero non-negative smooth 2-form on the compact
Riemann surface E(C); c^2 > 0 since c is a non-zero integer; u_K >= 1; |D| > 0. Finally
hhat(P_K) >= 0: by cited result 5, hhat(P) is a limit of the non-negative numbers
(1/2) 4^{-n} h_x([2^n]P) (any other standard normalisation, e.g. over H as in the source,
differs by a positive factor). Hence L'(E/K,1) >= 0.

(iv) By (ii), (iii) and (i): L'(E,1) = L'(E/K,1)/L(E^D,1) >= 0. Since L'(E,1) != 0
(r_an(E) = 1), L'(E,1) > 0. This proves (b).

Combining (a) for r = 0 and (b) for r = 1: L^(r)(E,1) > 0 whenever r_an(E) <= 1. QED

### Step 5bis. Lemma F (factorisation of L(E/K,s)), with proof

**Lemma F.** Let E/Q have conductor N and let D < 0 be a fundamental discriminant with
(D,2N) = 1 and D congruent to a square modulo 4N; K = Q(sqrt D). Then, as Euler products
(absolutely convergent for Re s > 3/2),
  L(E/K,s) = L(E,s) L(E^D,s),
hence also for the analytic continuations (the right side is entire by BSD.MOD applied to E
and to E^D).

Definitions. L(.,s) is the Hasse-Weil L-function of cited result 7. Fix a Weierstrass model
of E over Q with integral a_1,...,a_6 and its b-invariants b_2 = a_1^2 + 4a_2,
b_4 = 2a_4 + a_1 a_3, b_6 = a_3^2 + 4a_6. The quadratic twist is
  E^D :  Y^2 = X^3 + (D b_2/4) X^2 + (D^2 b_4/2) X + D^3 b_6/4.
(T1) If F is a field containing Q and t in F with t^2 = D, then
(x,y) -> (X,Y) = (t^2 x, t^3 (2y + a_1 x + a_3)/2) is an isomorphism E -> E^D over F (a
Weierstrass change of coordinates with u = 1/t): indeed (2y + a_1x + a_3)^2 =
4x^3 + b_2 x^2 + 2b_4 x + b_6 on E, so Y^2 = t^6(4x^3 + b_2x^2 + 2b_4x + b_6)/4 =
X^3 + (t^2 b_2/4) X^2 + (t^4 b_4/2) X + t^6 b_6/4.
(T2) The displayed model of E^D has a_1 = a_3 = 0, a_2 = D b_2/4, a_4 = D^2 b_4/2,
a_6 = D^3 b_6/4, so its b-invariants are (D b_2, D^2 b_4, D^3 b_6), its b_8 (defined by
4b_8 = b_2 b_6 - b_4^2) is D^4 b_8, and its discriminant
Delta = -b_2^2 b_8 - 8 b_4^3 - 27 b_6^2 + 9 b_2 b_4 b_6 (weighted homogeneous of weight 12)
is D^6 Delta(E).

Proof. Write T = p^{-s}. It suffices to show, for every prime p,
  (F_p)  prod_{v | p} L_v(E/K, T^{f_v}) = L_p(E,T) L_p(E^D,T),
where v runs over the places of K above p and q_v = p^{f_v}. Since D is odd and D = 1 mod 4
(D is an odd fundamental discriminant), 2 is unramified in K; every prime dividing D is odd,
and v_p(D) = 1 for p | D (D is squarefree). By the Heegner hypothesis (D square mod 4N,
(D,2N) = 1; see the hypothesis check in bsd-research-ops/ledger/reviews/BSD.R01.GZ.verify-proofs.md)
every prime dividing N splits in K.

Case A: p splits in K (this includes every p | N). Then D is a square in Q_p (splitting
criterion: K tensor Q_p = Q_p[X]/(X^2 - D) is Q_p x Q_p exactly when D is a square in Q_p).
There are two places v_1, v_2 over p with K_{v_i} = Q_p and f_{v_i} = 1, so
L_{v_i}(E/K,T) = L_p(E,T). By (T1) with F = Q_p, E^D is isomorphic to E over Q_p, so
L_p(E^D,T) = L_p(E,T) (cited result 7: the local factor depends only on the local
isomorphism class). Both sides of (F_p) equal L_p(E,T)^2.

Case B: p odd and inert in K. Then p does not divide N (all p | N split), p does not divide D,
and (D/p) = -1. There is one place v, K_v is the unramified quadratic extension of Q_p,
k_v = F_{p^2}, f_v = 2. Take a minimal model of E over Z_p; good reduction means its
discriminant Delta is a unit. As p is odd, the coordinate change y -> y - (a_1 x + a_3)/2
(u = 1, so Delta is unchanged) gives an integral model y^2 = g(x),
g(x) = x^3 + (b_2/4)x^2 + (b_4/2)x + b_6/4 in Z_p[x], with unit discriminant.
(i) Over O_{K_v} this model is still integral with unit discriminant, so E/K_v has good
reduction with reduction E~ x F_{p^2}, where E~ : y^2 = g~(x) over F_p. Let pi be the
p-power Frobenius endomorphism of E~ and t = tr pi. By [sutherland2023, Theorem 7.3],
#E~(F_p) = p + 1 - t, so t = a_p(E). The p^2-power Frobenius endomorphism of E~ x F_{p^2} is
pi o pi = pi^2 (from the definition (x:y:z) -> (x^q:y^q:z^q)). Using
[sutherland2023, Lemma 6.12] (dual of pi^2 is hat(pi)^2), [ibid., Lemma 6.10] and
hat(pi) pi = p (proof of [ibid., Theorem 7.3]), so that pi hat(pi) = hat(pi) pi = [p]:
  tr(pi^2) = pi^2 + hat(pi)^2 = (pi + hat(pi))^2 - (pi hat(pi) + hat(pi) pi) = t^2 - 2p.
By [sutherland2023, Theorem 7.3] over F_{p^2}, #E~(F_{p^2}) = p^2 + 1 - (t^2 - 2p), so
a_v = t^2 - 2p and L_v(E/K, T^2) = 1 - (t^2 - 2p) T^2 + p^2 T^4.
(ii) Twisting the Z_p-model y^2 = g(x) as in (T2) gives the integral model of E^D
Y^2 = g_D(X), g_D(X) = D^3 g(X/D) = X^3 + D(b_2/4)X^2 + D^2(b_4/2)X + D^3 b_6/4, with
discriminant D^6 Delta, a unit. So E^D has good reduction at p with reduction
Y^2 = g_D~(X). For a non-singular curve y^2 = h(x) over F_p (p odd, h monic cubic) the number
of points is 1 + sum_{x in F_p} (1 + (h(x)/p)) (one point at infinity; y^2 = h(x) has
1 + (h(x)/p) solutions y). Substituting x = D u (a bijection of F_p, D a unit),
  sum_x (g_D~(x)/p) = sum_u (D^3 g~(u)/p) = (D/p) sum_u (g~(u)/p),
so a_p(E^D) = (D/p) a_p(E) = -t. Therefore
  L_p(E,T) L_p(E^D,T) = (1 - tT + pT^2)(1 + tT + pT^2) = (1 + pT^2)^2 - t^2 T^2
                      = 1 - (t^2 - 2p) T^2 + p^2 T^4 = L_v(E/K, T^2).

Case C: p = 2 inert in K. Then D = 5 mod 8; write D = 1 + 4m with m odd. As 2 does not divide
N, E has good reduction at 2; take a minimal model over Z_2 (a_i in Z_2, Delta a unit).
(i) Exactly as in Case B(i) (Theorem 7.3 and Lemmas 6.10, 6.12 of [sutherland2023] hold in
every characteristic): L_v(E/K, T^2) = 1 - (t^2 - 4) T^2 + 4 T^4 with t = a_2(E).
(ii) Let E' be the model
  y^2 + a_1 x y + a_3 y = x^3 + (D a_2 + m a_1^2) x^2 + (D^2 a_4 + 4m(1+2m) a_1 a_3) x
                          + (D^3 a_6 + m(3 + 12m + 16m^2) a_3^2),
which is integral over Z_2. Its b-invariants are
  b_2' = (1 + 4m) a_1^2 + 4D a_2 = D b_2,
  b_4' = 2D^2 a_4 + (1 + 8m + 16m^2) a_1 a_3 = D^2 b_4,
  b_6' = (1 + 12m + 48m^2 + 64m^3) a_3^2 + 4D^3 a_6 = D^3 b_6,
so the coordinate change Y = y + (a_1 x + a_3)/2 (over Q) turns E' into
Y^2 = x^3 + (b_2'/4)x^2 + (b_4'/2)x + b_6'/4, which is the model E^D. Hence E' is isomorphic
to E^D over Q, and by (T2) Delta(E') = D^6 Delta(E), a unit at 2. (These identities, and
b_8' = D^4 b_8, were also checked symbolically by
bsd-research-ops/ledger/aux/BSD.R01.FORM.POS/twist_model_check.gp; output
bsd-research-ops/ledger/aux/BSD.R01.FORM.POS/twist_model_check.out.) So E^D has good
reduction at 2, with reduction E'~ = E' mod 2. Since m is odd and D = 1 mod 2,
  E'~ : y^2 + c(x) y = h(x) + c(x)^2,  where c(x) = a_1~ x + a_3~,  h(x) = x^3 + a_2~ x^2 + a_4~ x + a_6~,
using c(x)^2 = a_1~^2 x^2 + a_3~^2 in characteristic 2; E~ is y^2 + c(x) y = h(x).
Count affine points over F_2, x by x. If c(x) = 0: y^2 = h(x) has exactly one solution y in
F_2 (squaring is bijective on F_2), for both curves (the right sides agree). If c(x) = 1:
y^2 + y = 0 for both y in F_2, so y^2 + y = h(x) has 2 solutions if h(x) = 0 and none if
h(x) = 1; for E'~ the right side is h(x) + 1, so the two counts are 2 and 0 in some order.
In all cases the two curves together have 2 affine points above x, hence
#E~(F_2) + #E'~(F_2) = 2*2 + 2 = 6 = 2(2 + 1), i.e. a_2(E^D) = -a_2(E) = -t. The
computation of Case B(ii) then gives (F_2).

Case D: p ramified in K, i.e. p | D. Then p is odd, v_p(D) = 1, and p does not divide N, so E
has good reduction at p. There is one place v, with f_v = 1 and k_v = F_p.
(i) A minimal Z_p-model of E with unit discriminant stays integral with unit discriminant
over O_{K_v}; its reduction is E~ over k_v = F_p. So L_v(E/K,T) = 1 - a_p T + p T^2 = L_p(E,T).
(ii) The integral model Y^2 = g_D(X) of E^D from Case B(ii) has discriminant D^6 Delta of
valuation 6 < 12, so it is minimal (cited result 7). Modulo p all coefficients of g_D except
the leading one vanish (each carries a factor D), so its reduction is Y^2 = X^3, which has a
cusp at (0,0). The reduction is additive and L_p(E^D,T) = 1. Both sides of (F_p) equal
L_p(E,T).

Every prime p falls under exactly one of the cases A, B, C, D, so (F_p) holds for all p. The
Euler products converge absolutely for Re s > 3/2 (Hasse bound |a_v| <= 2 q_v^{1/2}), so the
identity holds there; both sides continue to C and the continuations agree by the identity
theorem. QED (Lemma F)

**Corollary F'.** Let D be as in Lemma F and let chi_D be the Kronecker character of K (the
quadratic Dirichlet character of conductor |D| attached to K; for a prime p, chi_D(p) = 1, -1,
0 according as p splits, is inert, or ramifies in K). Then the Hasse-Weil L-function of the
twist model E^D is
  L(E^D,s) = sum_{n >= 1} chi_D(n) a_n n^{-s} = L(f_D,s)   (Re s > 3/2),
where f = sum a_n q^n is the newform of E (BSD.MOD), hence also for the continuations. So the
L(E^D,s) of BSD.R01.NV1 (defined there as L(f_D,s)) is the Hasse-Weil L-function of E^D.

Proof. By BSD.MOD, L(E,s) = L(f,s), so a_n is multiplicative and, by Step 0 and uniqueness of
Dirichlet coefficients, sum_n a_n n^{-s} = prod_{p nmid N} (1 - a_p p^{-s} + p^{1-2s})^{-1}
prod_{p | N} (1 - a_p p^{-s})^{-1}. Since chi_D is completely multiplicative, twisting
coefficientwise gives, for Re s > 3/2 (absolute convergence),
  sum_n chi_D(n) a_n n^{-s} = prod_{p nmid N} (1 - chi_D(p) a_p T + chi_D(p)^2 p T^2)^{-1}
                              prod_{p | N} (1 - chi_D(p) a_p T)^{-1},   T = p^{-s}.
Compare with L_p(E^D,T) prime by prime, using the cases of the proof of Lemma F:
- p | N: p splits (Case A), chi_D(p) = 1, and L_p(E^D,T) = L_p(E,T) = 1 - a_p T.
- p nmid N, p split (Case A): chi_D(p) = 1 and L_p(E^D,T) = L_p(E,T) = 1 - a_p T + p T^2.
- p inert (Cases B, C; then p nmid N): chi_D(p) = -1 and, by Case B(ii) resp. Case C(ii),
  E^D has good reduction at p with a_p(E^D) = -a_p(E), so L_p(E^D,T) = 1 + a_p T + p T^2.
- p | D (Case D; then p nmid N): chi_D(p) = 0 and L_p(E^D,T) = 1 (additive reduction).
In every case L_p(E^D,T) equals the p-th factor of the twisted product. Both Euler products
converge absolutely for Re s > 3/2, so the identity holds there. L(E^D,s) is entire by
BSD.MOD applied to the elliptic curve E^D, so it is the (unique) analytic continuation of
L(f_D,s), and the values L(f_D,1) used in BSD.R01.NV1 and L(E^D,1) used here coincide.
QED (Corollary F')

## Where BSD.R01.NV1 enters

For every D as in Lemma F, Steps 5(ii)-(iii) give L'(E,1) L(E^D,1) = L'(E/K,1) >= 0 and, by
(a), L(E^D,1) >= 0. This fixes the sign of L'(E,1) once L(E^D,1) != 0 for one such D, and
BSD.R01.NV1 (PROVEN) supplies such a D, with exactly the hypotheses (D < 0, (D,2N) = 1, D a
square modulo 4N) under which BSD.R01.GZ and Lemma F apply.

## Remarks on the method and on the gaps

- Where the Waldspurger idea enters. [guo1996] (review read, Zbl 0861.11032) proves, by a
  relative trace formula realising central values as squares of toric periods, that
  L(1/2,pi) L(1/2,pi (x) eta) >= 0 for quadratic eta trivial at the archimedean places. The
  review notes that, combined with averaging results for L(1/2,pi (x) eta), this gives
  L(1/2,pi) >= 0. [lapidrallis2003, Introduction] credits [guo1996] with the GL(2) case of
  their Theorem 1. The logical citation in Step 4 is [lapidrallis2003, Theorem 1], whose
  statement was read. Its proof (residues of Siegel Eisenstein series) is a different proof
  of the same positivity. The full text of [guo1996] was not read, so no locator in it is
  claimed.
- Open items (none blocking):
  1. BSD.R01.NV1 is PROVEN (verify-proofs ACCEPT, bsd-research-ops/ledger/reviews/BSD.R01.NV1.verify-proofs.md);
     it is used in Step 5 exactly in its PROVEN wording. The former blocking gap is closed.
  2. Fact (F) is Lemma F, proved above; Corollary F' identifies the L(E^D,s) of NV1 with the
     Hasse-Weil L-function of the twist model. Inputs: the definition of the Hasse-Weil
     local factors (cited result 7); two standard facts on Weierstrass models
     (Delta' = u^{-12} Delta; an integral model with unit discriminant has good reduction);
     [sutherland2023, Lemmas 6.10, 6.12, Definition 6.17, Theorem 7.3] (text read).
  3. Locators not re-read (content standard; rated non-blocking in the attempt-1 review):
     [silverman1986] for the bad Euler factors (Appendix C, Section 16), for the Weierstrass
     model facts (Chapter III, Table 3.1; Chapter VII, Section 1) and for the canonical
     height (Chapter VIII, Section 9). The proof uses from the last only that hhat is a limit
     of non-negative numbers, which is immediate from the definition of the Weil height as a
     sum of terms log max(1, |x|_v) >= 0. The newform-to-representation dictionary (cited
     result 3) comes from summary statements in [loefflerweinstein2012, Sections 1.1, 2.1],
     which refer to [gelbart1975] (not read); accepted as a summary citation in the
     attempt-1 review.

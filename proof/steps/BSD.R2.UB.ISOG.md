# BSD.R2.UB.ISOG — Reduction of the rank bound to an isogenous curve; CM curves are isogenous to curves with CM by the maximal order

Method: direct proof. (a) uses the Kummer map and the Mordell–Weil theorem. (b) uses (a) and the
PROVEN step BSD.R2.RAT.ZEVEN.ISO. (c) uses the complex uniformisation, the list of the
imaginary quadratic orders of class number one, and an explicit Galois-stable subgroup. The
argument for (c) does not depend on the Weierstrass model, so it covers every quadratic twist (and
every other twist) of a curve with a given j-invariant. No computation is used in the proof. A
numerical sanity check is recorded at the end. It is not used.

## Statement

**Theorem.**
(a) For every elliptic curve E/Q and every prime p: rank E(Q) <= corank_{Z_p} Sel_{p^infty}(E/Q).
(b) Let E and E_0 be elliptic curves over Q related by an isogeny defined over Q, and let p be a
prime with corank_{Z_p} Sel_{p^infty}(E_0/Q) <= ord_{T=0} L_p(E_0,T) <= r_an(E_0). Then
rank E(Q) <= r_an(E).
(c) Let E/Q have CM, with End_{Qbar}(E) an order O of conductor f in an imaginary quadratic
field K. Then E is Q-isogenous to an elliptic curve E_0/Q with End_{Qbar}(E_0) = O_K. If f > 1,
then f is 2 or 3, and the isogeny can be taken cyclic of degree f and defined over Q.

## Conventions

- Sel_{p^infty}(E/Q) is the kernel of H^1(Q, E[p^infty]) -> prod_v H^1(Q_v, E)[p^infty]. This is
  the classical p^infty-Selmer group, the convention used in the ledger. Its Pontryagin dual is
  X_E(Q) = Hom(Sel_{p^infty}(E/Q), Q_p/Z_p). We put corank_{Z_p} Sel_{p^infty}(E/Q) :=
  rank_{Z_p} X_E(Q) = dim_{Q_p}(X_E(Q) (x) Q_p). The dual is finitely generated over Z_p, so the
  corank is finite. The proof of (a) does not need this finiteness.
- rank E(Q) is the Z-rank of E(Q). r_an(E) = ord_{s=1} L(E,s), as in BSD.R2.RAT.ZEVEN.ISO.
- In (b), the three quantities in the hypothesis lie in Z_{>=0} u {infinity} with the usual order.
  The proof uses only that chain of inequalities. It does not use the definition of L_p.
- Isogenies are non-constant. "Defined over Q" means that the rational maps have coefficients in Q.
  For sigma in G_Q = Gal(Qbar/Q) and a morphism phi between curves defined over Q, phi^sigma is the
  morphism obtained by applying sigma to the coefficients. Then phi^sigma(sigma P) = sigma(phi(P))
  for P in E(Qbar).

## Ledger step used

- **BSD.R2.RAT.ZEVEN.ISO (PROVEN).** If E, E' are elliptic curves over Q related by an isogeny
  defined over Q, then (among other things) r_an(E) = r_an(E') and rank E(Q) = rank E'(Q).

No other ledger step is used.

## Cited results

**(S) [silverman2009]** (second edition). These locators were not re-read in the book. They are
the locators recorded for the same statements in the PROVEN drafts of this ledger. All statements
are classical.
- (S1) Theorem X.4.2(a): for an isogeny phi: E -> E' over a number field F there is an exact
  sequence 0 -> E'(F)/phi(E(F)) -> S^(phi)(E/F) -> Sha(E/F)[phi] -> 0. The first map is the Kummer
  (connecting) map of 0 -> E[phi] -> E -> E' -> 0, and it is injective. Here we use only the local
  part of its construction: for each place v the image of a point of E'(F_v) in H^1(F_v, E[phi])
  maps to 0 in H^1(F_v, E).
- (S2) Theorem VIII.6.7 (Mordell–Weil): E(Q) is a finitely generated abelian group.
- (S3) Theorem VI.5.1 (uniformisation) and Proposition VI.3.6: for E/C there is a lattice
  Lambda in C and a complex-analytic group isomorphism C/Lambda -> E(C).
- (S4) Theorem VI.4.1 and Corollary VI.5.3: for lattices Lambda_1, Lambda_2, the holomorphic
  homomorphisms C/Lambda_1 -> C/Lambda_2 are the maps z -> beta z with beta Lambda_1 in Lambda_2.
  Under (S3) the isogenies E_1 -> E_2 over C, together with the zero map, are exactly these maps.
  Hence End_C(E) is isomorphic as a ring to {beta in C : beta Lambda in Lambda}. Sum corresponds to
  sum and composition to product.
- (S5) Proposition III.4.12 and Remark III.4.13.2: for a finite subgroup C of E(Qbar) stable
  under G_Q there are an elliptic curve E/C over Q and a separable isogeny E -> E/C over Q with
  kernel C. Theorem III.4.10(c): a separable isogeny has degree equal to the order of its kernel.
- (S6) Corollary III.4.11: if phi: E -> E_1 and psi: E -> E_2 are isogenies over an algebraically
  closed field, phi is separable and ker phi is contained in ker psi, then psi = lambda o phi for a
  unique isogeny lambda: E_1 -> E_2.
- (S7) Proposition III.3.1(b) and Section III.1 (Table 3.1): every isomorphism between two
  Weierstrass curves that sends O to O has the form (x,y) -> (u^2 x + r, u^3 y + s u^2 x + t),
  with u != 0. Prescribing the source and target equations imposes polynomial equations in
  (u,r,s,t) whose coefficients are the a_i of the two equations. Theorem III.10.1: Aut(E) is finite
  (of order at most 24).
- (S8) Proposition III.1.4(b): two elliptic curves over an algebraically closed field are
  isomorphic if and only if they have the same j-invariant. With (S3) and (S4), the j-invariant of
  E/C determines the homothety class of Lambda.

**(A) [silverman1994, Appendix A, Section 3]** (the thirteen rational j-invariants with complex
multiplication). The locator is the one recorded in the bib note and was not re-read. Statement
used: if E is an elliptic curve with j(E) in Q and End(E) is an order of an imaginary quadratic
field, then the discriminant D of End(E) is one of
-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163.
This is the list of negative discriminants of class number one. An equivalent route through
[cox1989] is the following. These locators are from memory and were not re-read.
- Theorem 11.1: for a proper fractional O-ideal a, K(j(a)) is the ring class field of O.
- Section 9.A with Theorem 7.7: that field has degree h(O) = h(D) over K.
- Theorem 7.30: h(D) = 1 exactly for the thirteen D above (Heegner, Baker, Stark).
If j(E) is in Q, then K(j(E)) = K, so h(O) = 1. Step c2 below shows that Lambda_E is homothetic
to a proper fractional O-ideal.

**(O) [cox1989, Lemma 7.2 and (7.3)]** (locator from memory, not re-read). Every order O of an
imaginary quadratic field K has finite index f = [O_K : O], its conductor, and O = Z + f O_K. If
O_K = Z + Z tau, then O = Z + Z f tau. The discriminant of O is D = f^2 d_K, where d_K is the
discriminant of K, so d_K is a fundamental discriminant.

## Proof of (a)

Let E/Q and p be given.

*The Kummer map.* Let P be in E(Q) and y = a/p^n mod Z_p in Q_p/Z_p, with a in Z and n >= 0.
Choose Q in E(Qbar) with p^n Q = aP. Let beta(P,y) be the class in H^1(Q, E[p^infty]) of the
cocycle c(sigma) = sigma(Q) - Q. This cocycle takes values in E[p^n], which is contained in
E[p^infty], because p^n(sigma Q - Q) = sigma(aP) - aP = 0.

The class is well defined:
- Replacing Q by Q + T with T in E[p^n] changes c by the coboundary sigma(T) - T.
- Replacing (a,n) by (a p^k, n+k) allows the same Q.
- Replacing a by a + p^n b allows Q + bP, and sigma(bP) = bP.

beta is additive in P, since the chosen points Q add. It is additive in y: bring both elements to
a common n. Hence beta induces a homomorphism

  kappa: E(Q) (x)_Z Q_p/Z_p -> H^1(Q, E[p^infty]).

*The image lies in the Selmer group.* For a place v, the restriction of c to G_{Q_v} is the
cocycle sigma -> sigma(Q) - Q with Q in E(Qbar_v). Its image in H^1(Q_v, E) is the class of a
coboundary in E(Qbar_v), so it is 0. This is the local part of (S1). Hence the image of kappa lies
in Sel_{p^infty}(E/Q).

*kappa is injective.* Every element of E(Q) (x) Q_p/Z_p has the form P (x) p^{-n} for some P in
E(Q) and some n. To see this, bring the finitely many terms of a finite sum to a common
denominator p^n.

Suppose kappa(P (x) p^{-n}) = 0. Take Q with p^n Q = P. Then there is T in E[p^infty] with
sigma(Q) - Q = sigma(T) - T for all sigma in G_Q. So R := Q - T lies in E(Q), and
t := p^n T = P - p^n R lies in E(Q) and is a torsion point. Then

  P (x) p^{-n} = p^n R (x) p^{-n} + t (x) p^{-n} = R (x) 1 + t (x) p^{-n} = 0.

Here R (x) 1 = 0 because 1 = 0 in Q_p/Z_p. Also t (x) y = 0 for t of finite order m, because
y = m y' for some y' (Q_p/Z_p is divisible), so t (x) y = m t (x) y' = 0. This proves injectivity.

*Counting.* By (S2), E(Q) is isomorphic to Z^r (+) T_E with r = rank E(Q) and T_E finite. So
E(Q) (x) Q_p/Z_p is isomorphic to (Q_p/Z_p)^r (+) (T_E (x) Q_p/Z_p) = (Q_p/Z_p)^r, by the same
divisibility argument. Hence (Q_p/Z_p)^r embeds in Sel_{p^infty}(E/Q).

The group Q_p/Z_p is divisible, hence an injective Z-module, so Hom(-, Q_p/Z_p) is exact. Applying
it to the embedding gives a surjection of Z_p-modules

  X_E(Q) = Hom(Sel_{p^infty}(E/Q), Q_p/Z_p) -> Hom((Q_p/Z_p)^r, Q_p/Z_p) = Z_p^r,

using End(Q_p/Z_p) = Z_p. The target is free, so the surjection splits:
X_E(Q) = Z_p^r (+) Y. Hence corank_{Z_p} Sel_{p^infty}(E/Q) = dim_{Q_p} X_E(Q) (x) Q_p >= r,
that is, rank E(Q) <= corank_{Z_p} Sel_{p^infty}(E/Q). QED (a).

## Proof of (b)

By (a) applied to E_0 and the hypothesis,

  rank E_0(Q) <= corank_{Z_p} Sel_{p^infty}(E_0/Q) <= ord_{T=0} L_p(E_0,T) <= r_an(E_0).

E and E_0 are related by an isogeny defined over Q. In either direction, BSD.R2.RAT.ZEVEN.ISO
gives rank E(Q) = rank E_0(Q) and r_an(E) = r_an(E_0). Hence rank E(Q) <= r_an(E). QED (b).

## Proof of (c)

**Step c0 (End over Qbar equals End over C).** Fix an embedding Qbar in C. Let E_1, E_2 be
elliptic curves defined over Qbar, and let phi: E_1 -> E_2 be an isogeny defined over C. We show
that phi is defined over Qbar.

ker phi is finite, so it is contained in E_1[n] for some n. The set E_1[n](C) is finite, and it is
the set of C-points of a zero-dimensional algebraic set defined over Qbar. Qbar is algebraically
closed, so every such point has coordinates in Qbar. Hence ker phi is contained in E_1(Qbar).

By (S5) applied over Qbar, there is a separable isogeny pi: E_1 -> E_3 = E_1/ker phi defined over
Qbar. By (S6) over C, phi = lambda o pi with lambda: E_3 -> E_2 an isogeny of degree
deg phi / deg pi = 1 (characteristic 0, so phi is separable and deg phi = #ker phi = deg pi).
So lambda is an isomorphism of Weierstrass curves over Qbar. By (S7), lambda is given by
(u,r,s,t) in C^x x C^3. This tuple solves a system of polynomial equations with coefficients in
Qbar. The solution set over C is in bijection with Iso_C(E_3,E_2), which is a torsor under the
finite group Aut_C(E_2), so it is finite. A finite algebraic set over the algebraically closed
field Qbar has all its C-points in Qbar^4. So lambda, and hence phi, is defined over Qbar.

Taking E_1 = E_2 gives End_{Qbar}(E) = End_C(E) for every elliptic curve E defined over Qbar.

**Step c1 (the lattice).** Let E/Q have CM as in (c). By (S3) choose Lambda with E(C) isomorphic
to C/Lambda. By (S4) and Step c0, End_{Qbar}(E) = End_C(E) is isomorphic to
R := {alpha in C : alpha Lambda in Lambda}. The isomorphism alpha -> [alpha] is such that [alpha]
acts on C/Lambda as multiplication by alpha. By hypothesis R is isomorphic to O, so R is an order
of conductor f in the imaginary quadratic field K_C := Q R in C. The conductor is the index of R in
its integral closure, so it is intrinsic to the ring. From now on we identify K with K_C and O with
R, and write O_K for the integral closure of R in K. By (O), choose tau with O_K = Z + Z tau. Then
O = Z + Z f tau, and tau^2 = Tr(tau) tau - N(tau) with Tr(tau), N(tau) in Z.

**Step c2 (Lambda lies in a K-line).** Write Lambda = Z w_1 + Z w_2 and z = w_2/w_1. Pick alpha in
O \ Z. Then alpha w_1 = a w_1 + b w_2 with a, b in Z, so alpha = a + b z. Here b != 0, since
alpha is not in Z. Hence z = (alpha - a)/b lies in K, and Lambda = w_1 (Z + Z z) is contained in
w_1 K. The lattice a := Z + Z z in K is an O-module, and {beta in K : beta a in a} = O, which is R
rescaled by w_1. So a is a proper fractional O-ideal homothetic to Lambda. This is what route (A)
through [cox1989] needs.

**Step c3 (f is 1, 2 or 3).** Since E is defined over Q, j(E) is in Q. By (A), the discriminant D
of End(E) = O is in the list of thirteen. By (O), D = f^2 d_K with d_K a fundamental discriminant.
For D in {-3, -7, -11, -19, -43, -67, -163} (squarefree and congruent to 1 mod 4) and for
D in {-4, -8} (4m with m = -1, -2 squarefree and congruent to 2 or 3 mod 4), D is fundamental, so
f = 1. The four remaining discriminants decompose as follows:

  -12 = 2^2 (-3),  -16 = 2^2 (-4),  -27 = 3^2 (-3),  -28 = 2^2 (-7).

Here -12, -16, -27, -28 are not fundamental, and -3, -4, -7 are. So f = 2, 2, 3, 2 respectively.
Hence f is in {1, 2, 3}, and f > 1 implies that f is 2 or 3. In particular, when f > 1, f is a
prime, which we call l.

If f = 1, take E_0 = E and the identity isogeny. This proves (c) in that case. From now on f = l
is 2 or 3.

**Step c4 (the subgroup C).** Let phi = [f tau], which lies in End_{Qbar}(E) because f tau is in O.
Put C := phi(E[f]), a subgroup of E(Qbar) (torsion points are in E(Qbar), Step c0). On C/Lambda we
have E[f] = f^{-1} Lambda / Lambda. So

  C = (f tau f^{-1} Lambda + Lambda) / Lambda = Lambda' / Lambda,  with Lambda' := Lambda + tau Lambda.

- Lambda' is contained in l^{-1} Lambda, because l tau is in O, so l tau Lambda is in Lambda.
  Hence C is contained in E[l], which is isomorphic to (Z/l)^2.
- C != 0. Otherwise tau Lambda would be contained in Lambda, so tau would be in R = O. But
  O = Z + Z l tau does not contain tau, because 1 and tau form a Z-basis of O_K and l > 1.
- C != E[l]. Otherwise Lambda' = l^{-1} Lambda. Lambda' is an O_K-module, because
  tau Lambda' = tau Lambda + tau^2 Lambda is contained in tau Lambda + Lambda = Lambda', using
  tau^2 = Tr(tau) tau - N(tau). Then l^{-1} Lambda would be stable under O_K, and so would
  Lambda = l (l^{-1} Lambda). So O_K would be contained in R = O, which is false.

So #C = l and C is cyclic of order l = f.

**Step c5 (C is stable under G_Q; this step does not depend on the model).** Let sigma be in G_Q.
E is defined over Q, so the map psi -> psi^sigma is a ring automorphism of End_{Qbar}(E). It is
additive and multiplicative because the group law and composition are defined over Q, and its
inverse is psi -> psi^{sigma^{-1}}. Transported to O by Step c1, it is a ring automorphism s of O.
It fixes Z and extends Q-linearly to a field automorphism of K = O (x) Q. So s is either the
identity or complex conjugation (the only automorphisms of the quadratic field K), and O is stable
under conjugation because O = Z + f O_K.

- If s is the identity, then phi^sigma = phi.
- If s is conjugation, then phi^sigma = [f tau-bar] = [f Tr(tau)] - [f tau] = Tr(tau)[f] - phi.
  On E[f] this equals -phi.

In both cases phi^sigma = +-phi on E[f]. Since [f] is defined over Q, sigma(E[f]) = E[f]. Hence

  sigma(C) = {sigma(phi(P)) : P in E[f]} = {phi^sigma(sigma P) : P in E[f]} = phi^sigma(E[f])
           = +-phi(E[f]) = C,

the last equality because C is a group. So C is G_Q-stable.

This step uses only End_{Qbar}(E) = O and the action of G_Q on it. It applies verbatim to every
curve over Q with CM by O: every quadratic twist of a given curve, and every other curve over Q
with the same j-invariant. So twists need no separate treatment.

**Step c6 (the quotient).** By (S5), there are an elliptic curve E_0 := E/C over Q and a separable
isogeny psi: E -> E_0 over Q with kernel C. Its degree is #C = f, and its kernel is cyclic
(Step c4).

It remains to compute End_{Qbar}(E_0). The map z -> z, from C/Lambda to C/Lambda', is a
holomorphic homomorphism with kernel Lambda'/Lambda = C. So by (S4) it is an isogeny
E -> E_{Lambda'}, where E_{Lambda'} is the curve attached to Lambda' by (S3). By (S6), over C,
this isogeny equals lambda o psi for an isogeny lambda: E_0 -> E_{Lambda'} of degree
f / f = 1, that is, an isomorphism. So E_0(C) is isomorphic to C/Lambda', and by (S4) and Step c0,
End_{Qbar}(E_0) = End_C(E_0) is isomorphic to R' := {beta in C : beta Lambda' in Lambda'}.

- O_K is contained in R': Lambda' is an O_K-module (Step c4).
- R' is contained in O_K. Let beta be in R'. Since w_1 is in Lambda', beta w_1 is in Lambda',
  which is contained in w_1 K (Step c2, and tau is in K). So beta is in K. Multiplication by beta
  preserves the finitely generated Z-module Lambda', so beta is integral over Z
  (Cayley–Hamilton). Hence beta is in O_K.

So End_{Qbar}(E_0) = O_K, and psi: E -> E_0 is a cyclic isogeny of degree f defined over Q.
QED (c).

## Remarks

- **Twists.** The proof of (c) never uses a Weierstrass model of E. It uses only O, the lattice and
  the G_Q-action on End_{Qbar}(E). So it covers all quadratic twists uniformly. j = 0 and
  j = 1728 have f = 1 (D = -3, -4), so the quartic and sextic twists need no separate treatment
  either: they fall under the case f = 1.
- **Consistency with the plan.** The four non-maximal cases are D = -12, -16, -27, -28 (f = 2, 2,
  3, 2). Their j-invariants (54000, 287496, -12288000, 16581375) are not used in the proof.
- **Sanity check (not used in the proof).** The script
  bsd-research-ops/ledger/aux/BSD.R2.UB.ISOG/sanity.gp was run with output in
  bsd-research-ops/ledger/aux/BSD.R2.UB.ISOG/sanity.out, with PARI/GP [pari2026] in about one
  second. For each of the four j-invariants, it takes the curve ellfromj(j) and 12 quadratic twists
  of it, by the fundamental discriminants -4, 8, -8, 12, -3, 5, -7, -11, 13, -15, -20, 21. For each
  curve it checks that the Q-isogeny class (ellisomat) has a curve at isogeny distance f whose
  j-invariant is 0, 1728, 0, -3375 respectively (CM by O_K for d_K = -3, -4, -3, -7). All flags
  are 1.

## Status

- Complete modulo the cited textbook results. The load-bearing external inputs are as follows.
  - The classification (A) of the CM orders with rational j-invariant, which is the class number
    one theorem. Locator [silverman1994, Appendix A, Section 3], as in the bib note. The
    equivalent [cox1989] locators are Theorems 11.1, 7.7 and 7.30, from memory.
  - (O) [cox1989, Lemma 7.2].
  - The standard facts (S1)–(S8) of [silverman2009].
  None of these locators was re-read in the book. The statements are classical.
- Ledger step used: BSD.R2.RAT.ZEVEN.ISO (part (b) only).

## Bibliography keys used

silverman2009, silverman1994, cox1989, pari2026 (sanity check only).

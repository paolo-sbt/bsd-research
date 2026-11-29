# BSD.R01.FORM.ISO — Isogeny invariance of the p-part of the BSD formula

Method: Cassels' isogeny-invariance argument via Poitou–Tate duality, in the form of Tate's proof
as written in [milne2006adt, Chapter I, Theorem 7.3 and its proof]. The group-theoretic identity
(7.3.1) of that proof (Poitou–Tate sequence plus global Euler characteristic) is cited; the
Cassels–Tate step is redone for p-primary components only; the comparison of the period,
Tamagawa, torsion and regulator factors and of the L-values is written out in full for
elliptic curves over Q in the classical normalisation of the ledger.

## Notation and conventions

For an elliptic curve E/Q:

* omega_E is the invariant differential of a global minimal Weierstrass model of E (it exists
  over Q, [silverman1986, Chapter VIII, Corollary 8.3], locator not re-read); it is minimal at
  every prime l. Omega_E = int_{E(R)} |omega_E| (the ledger's convention, as in BSD.R01.FORM.RAT0).
* For a prime l, E_0(Q_l) is the subgroup of points with non-singular reduction on the minimal
  model, E_1(Q_l) the kernel of reduction, Ens~ the non-singular locus of the reduced curve,
  N_l(E) = #Ens~(F_l), c_l(E) = [E(Q_l) : E_0(Q_l)]. If E has good reduction at l, c_l(E) = 1.
* T(E) = E(Q)_tors, F(E) = E(Q)/T(E) (free of rank rk E(Q)). <P,Q> is the Néron–Tate pairing,
  in one fixed normalisation used for all curves (for instance <P,Q> = h(P+Q) - h(P) - h(Q) with
  h the canonical height of [silverman1986, Chapter VIII, Section 9]); Reg(E) = det(<P_i,P_j>)
  for a Z-basis P_1..P_r of F(E) (Reg = 1 if r = 0).
* L(E,s) = prod_l L_l(E,s) with L_l(E,s) = (1 - a_l l^{-s} + l^{1-2s})^{-1} at good l and
  (1 - a_l l^{-s})^{-1}, a_l in {1,-1,0}, at bad l [silverman1986, Appendix C, Section 16]. By
  BSD.MOD (PROVEN) L(E,s) is entire, r_an(E) = ord_{s=1} L(E,s), and
  Lambda(E) := L^{(r)}(E,1)/r! with r = r_an(E); Lambda(E) != 0 by definition of r_an.
* Sha(E) = Sha(E/Q) = Ker(H^1(Q,E) -> prod_v H^1(Q_v,E)); for a prime p, Sha(E)(p) =
  Sha(E)[p^infty] is its p-primary component; for an isogeny psi, Sha(E)[psi] is the kernel of
  psi_*: Sha(E) -> Sha(E'), and Sha(E)[psi](p) its p-primary part.
* For a homomorphism f: X -> Y of abelian groups with finite kernel and cokernel,
  z(f) = #Ker(f)/#Coker(f) (the definition of [milne2006adt, I, p. 96]).
* The analytic order of Sha: R(E) := Lambda(E) #T(E)^2 / (Omega_E Reg(E) prod_l c_l(E)),
  a non-zero real number.

**Definition (p-part of the BSD formula).** Let p be a prime with Sha(E)(p) finite. The p-part of
the BSD formula holds for E, written P_p(E), if Lambda(E)/(Omega_E Reg(E)) is a non-zero rational
number and
ord_p( Lambda(E)/(Omega_E Reg(E)) ) = ord_p( #Sha(E)(p) prod_l c_l(E) / #T(E)^2 ),
equivalently: R(E) is in Q^x and ord_p R(E) = ord_p #Sha(E)(p). When Sha(E) is finite (the
situation of BSD.R01.FORM.CM, where r_an <= 1), ord_p #Sha(E)(p) = ord_p #Sha(E), so P_p(E) is
exactly the identity of the parent BSD.R01.FORM.P / BSD.R01.FORM.CM ("ord_p of
L^(r)(E,1)/(r! Omega_E Reg(E/Q)) equals ord_p of #Sha(E/Q) prod c_l / #E(Q)_tors^2"), the
rationality of the left-hand quotient being part of what makes ord_p meaningful.

## Statement

**Theorem.** Let phi: E -> E' be an isogeny of elliptic curves over Q, of degree n, and let p be a
prime.
(a) rk E(Q) = rk E'(Q) and r_an(E) = r_an(E').
(b) (unconditional) R(E)/#Sha(E)[phi] = R(E')/#Sha(E')[phi^] (both kernels are finite), where
phi^: E' -> E is the dual isogeny. In particular R(E)/R(E') is a positive rational number, so
Lambda(E)/(Omega_E Reg(E)) is rational if and only if Lambda(E')/(Omega_E' Reg(E')) is.
(c) If Sha(E)(p) is finite, then Sha(E')(p) is finite and
#Sha(E)(p)/#Sha(E')(p) = #Sha(E)[phi](p) / #Sha(E')[phi^](p).
(d) If Sha(E)(p) is finite, then P_p(E) holds if and only if P_p(E') holds.

(d) is the leaf statement. It is also [milne2006adt, I, Remark 7.4] (stated there without a
separate proof: "the above arguments apply to the m-primary components"); the proof below is the
complete deduction, in the ledger's normalisation.

## Hypotheses and dependencies

* Ledger: BSD.MOD (PROVEN) only to define r_an and Lambda (analytic continuation of L(E,s) to
  s = 1). No other ledger step. No computation.
* No hypothesis on p, on the reduction type, on n, on r_an or on Sha beyond those stated.

## Cited results

All [milne2006adt] locators were read in the electronic second edition (printed page numbers);
K denotes a global field, A, B abelian varieties over K, f: A -> B an isogeny of degree prime to
char K, f^t: B^t -> A^t its dual. For K = Q every isogeny qualifies.

* **(M1) [milne2006adt, I, Lemma 7.1, p. 96].** (a) If S is a finite set of places containing the
  archimedean ones and all primes of bad reduction of A or B, then L_S(s,A) = L_S(s,B), where
  L_S(s,A) = prod_{v not in S} P_v(A, Nv^{-s})^{-1} and P_v(A,T) = det(1 - Fr_v T | V_l A) is the
  characteristic polynomial of Frobenius on the reduction (p. 93–94: prod_i (1 - a_i^m) is the
  number of points of the reduction over the degree-m extension of k(v)). (b) If one of Sha(A),
  Sha(B) is finite so is the other; the proof shows that the kernel of
  f: H^1(G_S,A) -> H^1(G_S,B), and a fortiori that of Sha(f): Sha(K,A) -> Sha(K,B), is finite
  (via [milne2006adt, I, Corollary 4.15] and Lemma 6.1).
* **(M2) [milne2006adt, I, Lemma 7.2, p. 96].** (a) If X, Y are finite, z(f) = #X/#Y. (b) For
  X -f-> Y -g-> Z, if two of z(f), z(g), z(gf) are defined so is the third and z(gf) = z(g)z(f).
  (d) For a map of exact sequences of finite length with all z(f_r) defined,
  prod_r z(f_r)^{(-1)^r} = 1.
* **(M3) [milne2006adt, I, proof of Theorem 7.3, pp. 97–100].** Let omega_B be a non-zero global
  invariant differential form on B, omega_A = f^* omega_B, and let S be a finite set of places
  containing the archimedean places, the primes of bad reduction of A or B, the primes dividing
  deg f, and the primes at which omega_A or omega_B does not reduce to a non-zero differential.
  Then:
  (M3.1) (p. 98) for every place v, with mu_v the Haar measure on K_v normalised by
  mu_v(O_v) = 1 (Lebesgue measure for v archimedean) and mu_v(X, omega) = int_{X(K_v)} |omega|_v mu_v
  (p. 94), z(f(K_v)) = mu_v(A,omega_A)/mu_v(B,omega_B), where f(K_v): A(K_v) -> B(K_v);
  (M3.2) (formula (7.3.1), p. 98, proved on pp. 99–100):
  prod_{v in S} z(f(K_v)) = ( #Ker Sha(f^t) / #Ker Sha(f) ) * z(f(K))/z(f^t(K)),
  where f(K): A(K) -> B(K) and f^t(K): B^t(K) -> A^t(K). The proof of (7.3.1) on pp. 99–100 uses
  the Poitou–Tate sequence [milne2006adt, I, Theorem 4.10], local duality and the global Euler
  characteristic formula [milne2006adt, I, Theorem 5.1, in the form of Remark 5.2(a)]; finiteness
  of Sha is used in the proof of Theorem 7.3 only in the separate Cassels–Tate step on p. 98, not
  in the derivation of (7.3.1). (Enlarging S keeps all the hypotheses, so (7.3.1) holds for every
  larger finite S.)
* **(M4) [milne2006adt, I, Theorem 6.13(a), p. 82; Corollary 6.6, p. 76; definitions p. 77;
  Proposition 6.9, p. 78].** For a prime m (m a unit in R_{K,S}; with S the set of all primes, any
  m prime to char K is allowed, p. 73) the left and right kernels of the canonical pairing
  Sha^1(K,A)(m) x Sha^1(K,A^t)(m) -> Q/Z (the pairing of Proposition 6.9 for r = 1) are the
  divisible subgroups. Here Sha^1_S(K,A,m) = Sha_S(K,A)(m) = Sha(K,A)(m) is the m-primary
  component of Sha (p. 77 and Corollary 6.6).
* **(M5) [milne2006adt, I, Remark 6.10(a), p. 79].** For B with good reduction outside S and
  f: A -> B an isogeny, <f(a), b> = <a, f^t(b)> for a in Sha^r_S(K,A,m), b in Sha^{2-r}_S(K,B^t,m);
  we use r = 1. (Milne's justification: "the local pairings are functorial".) The same
  compatibility is what is used in the proof of Theorem 7.3 on p. 98.
* **(S) Elementary facts on elliptic curves**, [silverman1986] (locators not re-read; all are
  standard results of the cited chapters):
  * (S1) Chapter III, Proposition 3.4: P -> class of (P) - (O) is a group isomorphism
    E -> Pic^0(E); and Chapter III, Theorem 6.1 with its proof: the dual isogeny phi^ is
    Q -> sum(phi^*((Q) - (O))), i.e. phi^ corresponds to phi^*: Pic^0(E') -> Pic^0(E) under these
    isomorphisms; phi^ phi = [n] on E and phi phi^ = [n] on E'.
  * (S2) Chapter II, Proposition 4.2(c) and Chapter III, Proposition 1.5 / Section 5: the
    holomorphic differentials of E form a one-dimensional space spanned by omega_E; the pull-back
    of a non-zero holomorphic differential by a separable non-constant map is non-zero.
  * (S3) Chapter VII, Propositions 2.1 and 2.2, and Chapter IV, Section 1: for the minimal model at
    l there is an exact sequence 0 -> E_1(Q_l) -> E_0(Q_l) -> Ens~(F_l) -> 0; z = -x/y is a
    bijection E_1(Q_l) -> lZ_l (an isomorphism of l-adic analytic groups with the formal group);
    and omega_E = (1 + sum_{i>=1} b_i z^i) dz with b_i in Z_l (b_i in Z[a_1,...,a_6]).
  * (S4) Chapter III, Proposition 2.5 and Appendix C, Section 16: Ens~ is G_m (split
    multiplicative), the norm-one torus of F_{l^2}/F_l (non-split multiplicative), G_a (additive),
    so N_l = l-1, l+1, l and a_l = 1, -1, 0 respectively; at good l,
    #E~(F_l) = l + 1 - a_l (Chapter V, Theorem 2.3.1, with Frobenius roots of product l).
  * (S5) Chapter VIII, Theorem 5.6: for a morphism F: P^1 -> P^1 of degree d defined over Q,
    h(F(t)) = d h(t) + O(1) on P^1(Q); Chapter VIII, Section 9: the canonical height is
    h(P) = (1/2) lim_N 4^{-N} h_x([2^N]P), a quadratic form on E(Q) vanishing exactly on torsion,
    and the Néron–Tate pairing is positive definite on F(E) (so Reg(E) > 0); also
    [milne2006adt, I, p. 95]: "the discriminant of the pairing is known to be nonzero".

## Proof

**Step 0 (dual isogeny and polarisations).** Let lambda_E: E -> E^t = Pic^0(E) be the
isomorphism of (S1). By (S1), lambda_E o phi^ = phi^t o lambda_{E'}, where phi^t = phi^* is the
dual isogeny of abelian varieties (pull-back of line classes). The lambda's are isomorphisms over
Q, so they induce isomorphisms on rational points, on H^1 and on Sha compatible with phi^ and
phi^t. Hence in (M3.2) with A = E, B = E', f = phi:
z(phi^t(Q)) = z(phi^(Q)), #Ker Sha(phi^t) = #Sha(E')[phi^]; and in (M4), (M5) Sha(Q,E^t)(p) is
identified with Sha(E)(p) and phi^t with phi^ (a sign convention in lambda, if any, changes no
kernel, cokernel or order below).

**Step 1 (ranks; part (a)).** Since phi^ phi = [n] and phi phi^ = [n], phi(Q): E(Q) -> E'(Q) has
finite kernel E(Q)[phi] (contained in E[n]) and its image contains nE'(Q), so its cokernel is a
quotient of the finite group E'(Q)/nE'(Q) (weak Mordell–Weil; or Mordell–Weil). Hence
rk E(Q) = rk E'(Q) =: r_MW. Take S as in (M3) and also containing all primes dividing the numerator
or denominator of the number u of Step 3 below. By (M1)(a), L_S(E,s) = L_S(E',s). For a prime
l not in S, P_l(E,T) = 1 - a_l T + l T^2 by (S4) (P_l(1) = #E~(F_l)), so L_S(E,s) =
prod_{l not in S} L_l(E,s) and
L(E,s) = L_S(E,s) prod_{l in S finite} L_l(E,s). Each L_l(E,s)^{-1} is a polynomial in l^{-s}
whose value at s = 1 is
L_l(E,1)^{-1} = 1 - a_l/l + l^{-1} = #E~(F_l)/l (good l), 1 - a_l/l = N_l(E)/l (bad l)
by (S4); in both cases it equals N_l(E)/l > 0 (at good l, Ens~ = E~). So near s = 1 the functions
L(E,s) and L_S(E,s) differ by a holomorphic non-vanishing factor; the same holds for E', and
L_S(E,s) = L_S(E',s). Hence r_an(E) = ord_{s=1} L_S(E,s) = r_an(E') =: r, and with
Lambda_S := lim_{s->1} L_S(E,s)/(s-1)^r (non-zero, common to E and E'):
(1.1) Lambda(E) = Lambda_S prod_{l in S finite} l/N_l(E), Lambda(E') = Lambda_S prod_{l in S finite} l/N_l(E').

**Step 2 (global points: torsion and regulator).** Write T = T(E), T' = T(E'), F = F(E), F' = F(E'),
r_MW = rk F = rk F'. Ker phi(Q) is finite, hence contained in T; if phi(P) is in T' then
nP = phi^ phi(P) is torsion, so P is in T. Hence phi(T) is contained in T' and the induced map
phi_F: F -> F' is injective; it has finite cokernel of order k := [F' : phi(F)] (finite because the
cokernel of phi(Q) is finite). Likewise phi^_F: F' -> F is injective with index k^ := [F : phi^(F')].
Applying (M2)(d) to the map of exact sequences 0 -> T -> E(Q) -> F -> 0 to 0 -> T' -> E'(Q) -> F' -> 0,
and (M2)(a) to T -> T':
(2.1) z(phi(Q)) = (#T/#T') / k, z(phi^(Q)) = (#T'/#T) / k^.
Since phi^_F phi_F = n on F and phi^_F is injective,
n^{r_MW} = [F : nF] = [F : phi^(F')] [phi^(F') : phi^ phi(F)] = k^ k.
Heights: x' o phi is a rational function on E; since phi commutes with [-1] and x' o [-1] = x',
it is invariant under [-1]^*, so x' o phi = R(x) with R in Q(t) (the [-1]-invariants of Q(E) are
Q(x), as [Q(E):Q(x)] = 2 and [-1]^* acts non-trivially on y). Comparing degrees,
2 deg R = deg(x' o phi) = 2n, so deg R = n. By (S5), h_{x'}(phi(Q)) = n h_x(Q) + O(1) for Q in
E(Q) outside the finite set ker phi u {O}. For P non-torsion, [2^N]P avoids that set and
phi([2^N]P) = [2^N]phi(P), so
h'(phi(P)) = (1/2) lim 4^{-N} h_{x'}(phi([2^N]P)) = (1/2) lim 4^{-N}(n h_x([2^N]P) + O(1)) = n h(P);
for P torsion both sides are 0. Hence <phi P, phi Q>' = n <P, Q> for all P, Q in E(Q). If
P_1..P_r is a basis of F, then phi(P_1)..phi(P_r) is a basis of phi(F), of index k in F', so
det(<phi P_i, phi P_j>') = k^2 Reg(E') and also = n^{r_MW} Reg(E). Thus
(2.2) Reg(E')/Reg(E) = n^{r_MW}/k^2 = k^/k, and by (2.1) z(phi(Q))/z(phi^(Q)) = (#T/#T')^2 Reg(E')/Reg(E).

**Step 3 (local points: period and Tamagawa factors).** By (S2), phi^* omega_{E'} is a non-zero
holomorphic differential on E defined over Q, so phi^* omega_{E'} = u omega_E with u in Q^x (as in
BSD.R01.FORM.RAT0, Step 6, "the rational constant u"). Apply (M3.1) with A = E, B = E',
omega_B = omega_{E'}, omega_A = u omega_E. Since |u omega|_v = |u|_v |omega|_v,
z(phi(Q_v)) = |u|_v mu_v(E, omega_E) / mu_v(E', omega_{E'}).
* v = infinity: mu_infinity(E, omega_E) = int_{E(R)} |omega_E| = Omega_E, so
  z(phi(R)) = |u|_infinity Omega_E / Omega_{E'}.
* v = l finite: mu_l(E, omega_E) = c_l(E) N_l(E)/l. Proof: the measure |omega_E|_l mu_l is
  translation invariant on E(Q_l) because omega_E is an invariant differential, and E_1(Q_l) is an
  open subgroup of index [E(Q_l) : E_0(Q_l)] [E_0(Q_l) : E_1(Q_l)] = c_l(E) N_l(E) by (S3). On E_1(Q_l),
  via the chart z of (S3), |omega_E|_l mu_l = |1 + sum b_i z^i|_l dmu_l(z) = dmu_l(z), because for
  z in lZ_l the value 1 + sum b_i z^i lies in 1 + lZ_l. Hence the measure of E_1(Q_l) is
  mu_l(lZ_l) = 1/l, and that of E(Q_l) is c_l(E) N_l(E)/l. The same holds for E'. So
  z(phi(Q_l)) = |u|_l c_l(E) N_l(E) / (c_l(E') N_l(E')).
Multiplying over v in S, using the product formula and |u|_l = 1 for l not in S (choice of S), and
c_l(E) = c_l(E') = 1 for l not in S (good reduction):
(3.1) prod_{v in S} z(phi(Q_v)) = Omega_E prod_l c_l(E) prod_{l in S} N_l(E) / ( Omega_{E'} prod_l c_l(E') prod_{l in S} N_l(E') ).

**Step 4 (Cassels' identity; part (b)).** By (M1)(b), #Sha(E)[phi] and #Sha(E')[phi^] are finite.
Insert (3.1), (2.2) and Step 0 into (M3.2):
Omega_E prod c_l(E) prod_S N_l(E) / ( Omega_{E'} prod c_l(E') prod_S N_l(E') )
= ( #Sha(E')[phi^] / #Sha(E)[phi] ) (#T/#T')^2 Reg(E')/Reg(E),
i.e. the quantity
X(E, phi) := Omega_E Reg(E) prod_l c_l(E) #Sha(E)[phi] prod_{l in S} N_l(E) / #T(E)^2
satisfies X(E, phi) = X(E', phi^). By (1.1),
R(E) = Lambda(E) #T^2/(Omega_E Reg(E) prod c_l(E)) = Lambda_S prod_{l in S} l * #Sha(E)[phi] / X(E, phi),
and symmetrically R(E') = Lambda_S prod_{l in S} l * #Sha(E')[phi^] / X(E', phi^). Therefore
R(E)/#Sha(E)[phi] = R(E')/#Sha(E')[phi^], which is (b). As R(E)/R(E') = #Sha(E)[phi]/#Sha(E')[phi^]
is a positive rational number and Lambda(E)/(Omega_E Reg(E)) = R(E) prod c_l(E) / #T^2, the
rationality statement in (b) follows.

**Step 5 (finiteness; first half of (c)).** phi^_*: Sha(E') -> Sha(E) maps Sha(E')(p) into Sha(E)(p),
with kernel contained in Sha(E')[phi^], finite by (M1)(b) (applied to phi^). If Sha(E)(p) is finite,
Sha(E')(p) is an extension of a subgroup of the finite group Sha(E)(p) by a finite group, hence finite.

**Step 6 (Cassels–Tate on p-primary parts; second half of (c)).** Let G = Sha(E)(p) and
G' = Sha(E')(p), both finite. A finite divisible group is 0, so by (M4) (K = Q, m = p, S the set of
all primes, A = E or E', A^t identified with A by Step 0) the Cassels–Tate pairings
G x G -> Q/Z and G' x G' -> Q/Z have trivial left and right kernels; G and G' being finite, each
pairing identifies G (resp. G') with the Pontryagin dual of G (resp. G'). By (M5) with Step 0
(A = E, B = E', f = phi, f^t = phi^), <phi(a), b>_{E'} = <a, phi^(b)>_E for a in G, b in G'. So
under these identifications phi|_G: G -> G' is the dual of phi^|_{G'}: G' -> G, and
Coker(phi|_G) is dual to Ker(phi^|_{G'}) = Sha(E')[phi^](p); also Ker(phi|_G) = Sha(E)[phi](p).
Counting, #G' = (#G/#Ker(phi|_G)) #Coker(phi|_G), i.e.
#G/#G' = #Sha(E)[phi](p)/#Sha(E')[phi^](p). This is (c).

**Step 7 (part (d)).** Assume Sha(E)(p) finite; then Sha(E')(p) is finite (Step 5) and P_p(E') is
defined. By (b), R(E) is in Q^x if and only if R(E') is, and then, taking ord_p in (b) and (c),
ord_p R(E) - ord_p R(E') = ord_p #Sha(E)[phi] - ord_p #Sha(E')[phi^]
= ord_p #Sha(E)[phi](p) - ord_p #Sha(E')[phi^](p) = ord_p #Sha(E)(p) - ord_p #Sha(E')(p).
Hence ord_p R(E) = ord_p #Sha(E)(p) if and only if ord_p R(E') = ord_p #Sha(E')(p), i.e.
P_p(E) holds if and only if P_p(E') holds. QED.

**Remark (consistency).** If Sha(E) is finite, (c) for every p gives
#Sha(E)/#Sha(E') = #Sha(E)[phi]/#Sha(E')[phi^], and (b) becomes R(E)/#Sha(E) = R(E')/#Sha(E'):
the full BSD formula holds for E iff it holds for E' [milne2006adt, I, Theorem 7.3; Cassels 1965
per the Notes on p. 101]. Only the p-primary version is used by the ledger.

## Status of the argument and of the citations

* Complete modulo the cited results. The only non-elementary inputs are (M3.2) (Tate's
  Poitou–Tate/Euler-characteristic identity (7.3.1)), (M4) (non-degeneracy of the Cassels–Tate
  pairing modulo divisible subgroups, p-primary version) and (M5) (its functoriality under
  isogenies). All three were read in [milne2006adt]; (M5) is a Remark whose proof in the source is
  the one-line "follows from the fact that the local pairings are functorial", and the source uses
  the same compatibility without further comment in the proof of Theorem 7.3.
* (M3.2) is quoted as proved on pp. 99–100 for any finite S with the stated properties; the reading
  that its derivation does not use the finiteness of Sha is ours (that derivation only involves
  Ker Sha(f), Ker Sha(f^t), which are finite by (M1)(b)).
* The [silverman1986] locators (S1)–(S5) and Chapter VIII, Corollary 8.3 were not re-read; they
  are the standard textbook facts stated above (Weierstrass/formal-group/height basics).
* No computation is used.

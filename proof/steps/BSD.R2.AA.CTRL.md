# BSD.R2.AA.CTRL — Mod-p control at good ordinary non-anomalous primes

Method: Iwasawa theory (Mazur's control theorem with exact local kernel computations,
[greenberg1999, Section 3]).

## Statement

**Theorem.** Let E/Q be an elliptic curve (with or without CM), N_E its conductor, and p >= 5
a prime such that

- (H1) E has good ordinary reduction at p (p does not divide a_p);
- (H2) a_p is not congruent to 1 mod p (equivalently E~(F_p)[p] = 0, since
  #E~(F_p) = p + 1 - a_p is congruent to 1 - a_p mod p);
- (H3) p does not divide #E(Q)_tors;
- (H4) p does not divide the Tamagawa number c_l(E) for every prime l dividing N_E.

Let Q_infty be the cyclotomic Z_p-extension of Q, Gamma = Gal(Q_infty/Q), gamma a
topological generator, Lambda = Z_p[[T]] with T = gamma - 1, and
X_E = Hom(Sel_{p^infty}(E/Q_infty), Q_p/Z_p). Then the restriction map

  s: Sel_{p^infty}(E/Q) -> Sel_{p^infty}(E/Q_infty)^Gamma

is an isomorphism, and

  dim_{F_p} Sel_p(E/Q) = dim_{F_p} X_E/(p,T)X_E.

(The ideal (p,T) is the maximal ideal of Lambda and does not depend on gamma.) No hypothesis
on the analytic rank, on the image of rho_{E,p}, or on CM is used.

## Hypotheses and dependencies

- No ledger step is used. No computation is used.
- Cited results: [greenberg1999] Propositions 2.1, 2.2, 2.4, 2.5, Lemmas 3.1, 3.2, 3.3, 3.4
  (quoted with hypotheses in Section 7); standard facts on elliptic curves over local fields
  from [silverman2009] and local Tate duality from [milne2006adt] (Section 7).

## 1. Notation and conventions

- For an algebraic extension L/Q and a place w of L, kappa_w: E(L_w) tensor Q_p/Z_p ->
  H^1(L_w, E[p^infty]) is the Kummer map. For L/Q finite,
  Sel_{p^infty}(E/L) = ker( H^1(L, E[p^infty]) -> prod_w H^1(L_w, E[p^infty])/Im(kappa_w) ).
  By the Kummer sequence Im(kappa_w) = ker(H^1(L_w, E[p^infty]) -> H^1(L_w, E)), so this is the
  classical p^infty-Selmer group (kernel of H^1(L, E[p^infty]) -> prod_w H^1(L_w, E)[p^infty]).
  For L infinite the same formula is used, with kappa_w defined over the (infinite) completion
  L_w; this is the definition of Sel_E(M)_p in [greenberg1999, Section 2 and the start of
  Section 3, p. 22]. It coincides with the direct limit of Sel_{p^infty}(E/Q_n) over the
  layers Q_n (Section 6, Remark 6.1).
- Sel_p(E/Q) = ker( H^1(Q, E[p]) -> prod_v H^1(Q_v, E)[p] ), the p-Selmer group.
- For a discrete p-primary abelian group A, A^vee = Hom(A, Q_p/Z_p) (Pontryagin dual).
- For v a place of Q and eta a place of Q_infty above v, r_v is the restriction map
  H^1(Q_v, E[p^infty])/Im(kappa_v) -> H^1(Q_{infty,eta}, E[p^infty])/Im(kappa_eta). Its kernel
  does not depend on the choice of eta (the eta above v are permuted by Gamma, which acts
  compatibly on the targets) [greenberg1999, p. 23, paragraph before Lemma 3.3].

## 2. Global terms

**Lemma 2.1.** E(Q_infty)[p] = 0, hence B := E(Q_infty)[p^infty] = 0.

*Proof.* By (H3), E(Q)[p] = 0. Suppose E(Q_infty)[p] != 0. Then E(Q_n)[p] != 0 for some layer
Q_n, and G_n = Gal(Q_n/Q), a group of order p^n, acts on the nonzero finite F_p-vector space
E(Q_n)[p]. A p-group acting on a nonzero finite p-group has a nonzero fixed point, so
E(Q)[p] = E(Q_n)[p]^{G_n} != 0, a contradiction. A nonzero p-primary group has a nonzero
element of order p, so B = 0. (This is the remark in [greenberg1999, p. 26].) QED

**Lemma 2.2.** The restriction map h: H^1(Q, E[p^infty]) -> H^1(Q_infty, E[p^infty])^Gamma is an
isomorphism.

*Proof.* Inflation-restriction gives the exact sequence
0 -> H^1(Gamma, B) -> H^1(Q, E[p^infty]) -> H^1(Q_infty, E[p^infty])^Gamma -> H^2(Gamma, B).
Both outer terms vanish since B = 0 (Lemma 2.1). (In general ker h = H^1(Gamma, B) is
[greenberg1999, Lemma 3.1, proof], and coker h = 0 is [greenberg1999, Lemma 3.2], with n = 0.)
QED

## 3. The snake lemma reduction (as in [greenberg1999, Section 3, p. 22])

Put P(L) = prod_w H^1(L_w, E[p^infty])/Im(kappa_w) and G(L) = Im(H^1(L, E[p^infty]) -> P(L)) for
L = Q, Q_infty. The commutative diagram with exact rows

  0 -> Sel_{p^infty}(E/Q)          -> H^1(Q, E[p^infty])          -> G(Q)            -> 0
            | s                              | h                           | g
  0 -> Sel_{p^infty}(E/Q_infty)^Gamma -> H^1(Q_infty, E[p^infty])^Gamma -> G(Q_infty)^Gamma

(the lower row is exact because taking Gamma-invariants is left exact) and the snake lemma give

  0 -> ker s -> ker h -> ker g -> coker s -> coker h.

By Lemma 2.2, ker h = coker h = 0. Hence ker s = 0 and coker s = ker g. The map g is the
restriction of the product over v of the maps
P_v(Q) := H^1(Q_v, E[p^infty])/Im(kappa_v) -> prod_{eta | v} H^1(Q_{infty,eta}, E[p^infty])/Im(kappa_eta),
and an element of P(Q) is killed by this product map if and only if each of its components lies
in ker r_v. Hence ker g is contained in prod_v ker r_v (intersected with G(Q)), and

  **if ker r_v = 0 for every place v of Q, then s is an isomorphism.**

## 4. Local kernels at v different from p

**Lemma 4.1.** ker r_v = 0 for v = infinity and for every prime v = l != p with l not dividing
N_E.

*Proof.* v = infinity splits completely in Q_infty/Q, so Q_{infty,eta} = R = Q_v and r_v is the
identity [greenberg1999, p. 23, paragraph before Lemma 3.3]. For l != p of good reduction this
is the last assertion of [greenberg1999, Lemma 3.3] (with F = Q, n = 0). QED

**Lemma 4.2.** Let l != p be a prime dividing N_E. Under (H4) and p >= 5, ker r_l = 0.

*Proof.* By [greenberg1999, Proposition 2.1] (eta not above p), Im(kappa) = 0 over Q_l and over
K := Q_{infty,eta}, so r_l is the restriction H^1(Q_l, E[p^infty]) -> H^1(K, E[p^infty]).

(a) *K is the unramified Z_p-extension of Q_l.* l is unramified in Q_infty (which is contained
in Q(mu_{p^infty}), unramified outside p). The decomposition group of l in Gamma is the closed
subgroup generated by the Frobenius of l, which is the image of l under
Gal(Q(mu_{p^infty})/Q) = Z_p^x -> Gamma = Z_p^x/mu_{p-1}; this image is trivial only if l is a
root of unity in Z_p, which an integer l >= 2 is not. A nontrivial closed subgroup of Gamma = Z_p
is open and isomorphic to Z_p. So Gamma_l := Gal(K/Q_l) = Z_p, K/Q_l is unramified, and
Gamma_l is topologically generated by the image phi of the arithmetic Frobenius. Write
K = union of K_m, [K_m : Q_l] = p^m, with residue fields k_m = F_{l^{p^m}}, k_infty = union k_m.
(This agrees with [greenberg1999, Lemma 3.3, proof].)

(b) *Inflation-restriction.* ker r_l = H^1(Gamma_l, B_l) with B_l = E(K)[p^infty]
= H^0(K, E[p^infty]), and since Gamma_l = Z_p and B_l is discrete p-primary,
H^1(Gamma_l, B_l) = B_l/(phi - 1)B_l [greenberg1999, Lemma 3.3, proof, formula preceding (4)].

(c) *Computation of B_l.* Use a minimal Weierstrass model of E over Z_l; it stays minimal over
the rings of integers of the unramified extensions K_m, with the same reduction type, except
that a nonsplit multiplicative reduction could become split only over an extension of even
residue degree, which does not occur since p^m is odd. Let E_0(K_m) be the points with
nonsingular reduction and E_1(K_m) the kernel of reduction. Then:
 - E(K_m)/E_0(K_m) is finite of order c_l(E) (split multiplicative case: cyclic of order
   v(Delta) = -v(j), unchanged in unramified extensions, and equal to c_l(E) over Q_l), or of
   order at most 4 (all other cases) [silverman2009, Theorem VII.6.1]. By (H4) and p >= 5,
   this order is prime to p. Hence every point of p-power order of E(K_m) lies in E_0(K_m).
 - 0 -> E_1(K_m) -> E_0(K_m) -> E~_ns(k_m) -> 0 is exact [silverman2009, Proposition VII.2.1],
   and E_1(K_m) is isomorphic to the formal group E^(m_{K_m}) [silverman2009,
   Proposition VII.2.2], on which multiplication by p is an automorphism because p is a unit in
   Z_l [silverman2009, Proposition IV.2.3(b)]. So E_1(K_m)[p^infty] = 0 and E_1(K_m)/p^n = 0,
   and the snake lemma for multiplication by p^n gives E_0(K_m)[p^n] = E~_ns(k_m)[p^n].
Taking the union over m: B_l = E~_ns(k_infty)[p^infty], with phi acting through the Frobenius of
k_infty. The group E~_ns is (i) G_a (additive reduction), (ii) G_m (split multiplicative), or
(iii) the norm-one torus of the quadratic extension of F_l (nonsplit multiplicative)
[silverman2009, Proposition III.2.5 and Exercise 3.5].
 (i) G_a(k_infty) is l-torsion, so B_l = 0.
 (ii) B_l = mu_{p^infty}(k_infty), with phi acting by zeta -> zeta^l. If p does not divide l - 1,
   then since l^{p^m} is congruent to l mod p, p does not divide #k_m^x = l^{p^m} - 1, and B_l = 0.
   If p divides l - 1, then v_p(l^{p^m} - 1) = v_p(l - 1) + m (p odd), so B_l is a union of
   cyclic groups of unbounded order inside mu_{p^infty}(F_l-bar) = Q_p/Z_p, hence
   B_l = Q_p/Z_p, and phi - 1 acts as multiplication by l - 1, a nonzero element of Z_p.
 (iii) T(k_infty) is identified with the norm-one elements of the quadratic extension of
   k_infty, i.e. with {x in F_l-bar^x : x^{l^{p^m}+1} = 1 for some m}, with phi acting by
   x -> x^{-l} (the Frobenius composed with the nontrivial automorphism of the quadratic
   extension acts as inversion on norm-one elements). Since l^{p^m} + 1 is congruent to l + 1
   mod p: if p does not divide l + 1 then B_l = 0; if p divides l + 1, then
   v_p(l^{p^m} + 1) = v_p(l + 1) + m (p odd, p^m odd), so B_l = Q_p/Z_p and phi - 1 acts as
   multiplication by -(l + 1), a nonzero element of Z_p.
In every case B_l = 0 or B_l = Q_p/Z_p with phi - 1 acting by a nonzero element of Z_p, which is
surjective on the divisible group Q_p/Z_p. Hence B_l/(phi - 1)B_l = 0 and ker r_l = 0. QED

*Cross-check with the source.* [greenberg1999, p. 24, paragraph after Lemma 3.3] states, for v
not dividing p of bad reduction, |ker(r_v)| = c_v^{(p)}, the p-part of the Tamagawa factor
c_v = [E(F_v) : E_0(F_v)], with the case analysis additive / split / nonsplit multiplicative;
and [greenberg1999, p. 26] states that ker r_{v_n} = 0 when E[p^infty]^{I_v} is divisible,
adding "The second part of this condition is equivalent to p ∤ c_v" (verbatim fragment). The
argument above is an independent verification of the case needed (p >= 5, p not dividing c_l).

## 5. Local kernel at p

**Lemma 5.1.** Under (H1) and (H2), ker r_p = 0.

*Proof (citation).* [greenberg1999, Lemma 3.4] with F = Q, v = p, n = 0: since E has good
ordinary reduction at p, |ker(r_p)| = |E~(F_p)_p|^2, where E~(F_p)_p is the p-primary subgroup of
E~(F_p). By (H2), E~(F_p)[p] = 0, so E~(F_p)_p = 0 and ker r_p = 0. (This is also the first part
of the sufficient condition stated in [greenberg1999, p. 26].)

*Proof (unwinding the cited argument in this special case).* Let C = ker(E[p^infty] -> E~[p^infty])
and D = E~[p^infty] = E[p^infty]/C as G_{Q_p}-modules, both isomorphic to Q_p/Z_p as groups
[greenberg1999, p. 14, before Proposition 2.2]. D is unramified and the arithmetic Frobenius acts
on it by the unit root u of x^2 - a_p x + p, so u is congruent to a_p mod p; by the Weil pairing
C = Q_p/Z_p(chi alpha^{-1}), chi the cyclotomic character and alpha the unramified character with
alpha(Frob) = u. Let lambda_M: H^1(M, C) -> H^1(M, E[p^infty]) for M = Q_p or
M = K := Q_{infty,pi}, pi the unique prime above p.
 1. H^2(Q_p, C[p^n]) is dual to H^0(Q_p, Z/p^n(alpha)) by local Tate duality [milne2006adt,
   Chapter I, Corollary 2.3]; the latter is 0 because u is not congruent to 1 mod p by (H2).
   Hence H^2(Q_p, C) = lim H^2(Q_p, C[p^n]) = 0, and from 0 -> C[p] -> C -> C -> 0 the group
   H^1(Q_p, C) is divisible; so Im(lambda_{Q_p}) is divisible and, by [greenberg1999,
   Proposition 2.2], Im(kappa_p) = Im(lambda_{Q_p})_div = Im(lambda_{Q_p}).
 2. K/Q_p is a totally ramified Z_p-extension, so [greenberg1999, Proposition 2.4] applies
   (Gal(K/Q_p) = Z_p is infinite pro-p and its inertia subgroup is all of it):
   Im(kappa_K) = Im(lambda_K).
 3. Hence r_p is the map H^1(Q_p, E[p^infty])/Im(lambda_{Q_p}) -> H^1(K, E[p^infty])/Im(lambda_K).
   By the long exact sequences for 0 -> C -> E[p^infty] -> D -> 0, the source is identified with
   H^1(Q_p, D) (surjectivity by H^2(Q_p, C) = 0) and the target injects into H^1(K, D),
   compatibly with restriction. So ker r_p = ker(H^1(Q_p, D) -> H^1(K, D)) = H^1(Gal(K/Q_p), D^{G_K})
   by inflation-restriction. As K/Q_p is totally ramified, its residue field is F_p and
   D^{G_K} = E~(F_p)[p^infty] = 0 by (H2). So ker r_p = 0.
(This is exactly the diagram (5) argument in the proof of [greenberg1999, Lemma 3.4], where
ker(a) has order |E~(F_p)_p| by Proposition 2.5 and ker(b) = ker(d); step 1 replaces the use of
Proposition 2.5 here.) QED

## 6. Conclusion

**Proposition 6.1 (exact control).** s: Sel_{p^infty}(E/Q) -> Sel_{p^infty}(E/Q_infty)^Gamma is
an isomorphism.

*Proof.* Section 3 with Lemmas 2.2, 4.1, 4.2, 5.1 (every place of Q is covered: infinity,
primes l != p of good reduction, primes l | N_E (all different from p by (H1)), and p). QED

*Remark 6.1 (direct limit).* Sel_{p^infty}(E/Q_infty) as defined in Section 1 equals the direct
limit of the Sel_{p^infty}(E/Q_n). Indeed H^1(Q_infty, E[p^infty]) = lim H^1(Q_n, E[p^infty]),
restriction maps Selmer groups to Selmer groups, and conversely if c in H^1(Q_n, E[p^infty])
restricts into Sel_{p^infty}(E/Q_infty): c is unramified outside a finite set S of primes of
Q_n containing those above pN_E; there are finitely many places of Q_m above S for each m,
and for each eta of Q_infty above a place of S the local condition at eta, which is
Im(kappa_eta) = lim over m of Im(kappa) at the finite levels (as in the proof of
[greenberg1999, Proposition 2.4]), is met at a finite level; at places w not above S (so not
above p and of good reduction) the class res_w(c) is unramified, hence 0 because
H^1_ur(Q_{n,w}, E[p^infty]) = E[p^infty]/(Frob - 1)E[p^infty] = 0 (Frob - 1 has finite kernel
E(Q_{n,w})[p^infty] on the divisible group E[p^infty]), and Im(kappa_w) = 0 by
[greenberg1999, Proposition 2.1]. Hence res(c) lies in Sel_{p^infty}(E/Q_m) for m large.

**Lemma 6.2.** Sel_p(E/Q) -> Sel_{p^infty}(E/Q)[p], induced by E[p] -> E[p^infty], is an
isomorphism.

*Proof.* From 0 -> E[p] -> E[p^infty] --p--> E[p^infty] -> 0 one gets
0 -> E(Q)[p^infty]/p -> H^1(Q, E[p]) -> H^1(Q, E[p^infty])[p] -> 0, and E(Q)[p^infty] = 0 by
(H3), so the middle map is an isomorphism. For each place v, the composite
H^1(Q_v, E[p]) -> H^1(Q_v, E[p^infty]) -> H^1(Q_v, E) equals the map induced by E[p] -> E, so a
class of H^1(Q, E[p]) has trivial image in every H^1(Q_v, E) if and only if its image in
H^1(Q, E[p^infty]) does. Hence the isomorphism restricts to Sel_p(E/Q) = Sel_{p^infty}(E/Q)[p]. QED

**Proof of the Theorem.** Let S = Sel_{p^infty}(E/Q_infty), a discrete p-primary Lambda-module,
X_E = S^vee. By Proposition 6.1 and Lemma 6.2,
Sel_p(E/Q) = Sel_{p^infty}(E/Q)[p] = (S^Gamma)[p].
Since Gamma is procyclic and acts continuously on the discrete module S, S^Gamma = ker(gamma - 1 : S -> S).
Pontryagin duality is exact and turns kernels into cokernels; the dual of gamma - 1 on S is
gamma^{-1} - 1 = -gamma^{-1}(gamma - 1) on X_E (with the action (gamma f)(x) = f(gamma^{-1} x)),
whose image is (gamma - 1)X_E = T X_E. Hence (S^Gamma)^vee = X_E/T X_E. Likewise
(A[p])^vee = A^vee/p A^vee for A = S^Gamma. Therefore
Sel_p(E/Q)^vee = X_E/(p, T)X_E. Sel_p(E/Q) is finite (it injects into the finite group
H^1(Q_Sigma/Q, E[p]), Sigma = {p, infinity} together with the primes dividing N_E), so
X_E/(p,T)X_E is a finite F_p-vector space, dual to Sel_p(E/Q), and
dim_{F_p} Sel_p(E/Q) = dim_{F_p} X_E/(p,T)X_E. Since (p, T) = (p, gamma - 1) is the maximal ideal of
Lambda = Z_p[[Gamma]], the right side does not depend on gamma. QED

(Remark: the hypothesis "a_p not congruent to 1 mod p" is used only in Lemma 5.1; it is
necessary for the method, since by [greenberg1999, Lemma 3.4] ker r_p has order
|E~(F_p)_p|^2 > 1 otherwise. The hypothesis p not dividing c_l is used only in Lemma 4.2; by
[greenberg1999, p. 24] ker r_l has order c_l^{(p)}. Neither nonvanishing of ker r_v forces
coker s != 0 by itself, since coker s = ker g is only contained in prod ker r_v; the theorem
does not need this.)

## 7. Cited results (exact locators and hypotheses)

Page numbers of [greenberg1999] are those of the author version arXiv:math/9809206v1 (text
read for this step); the page numbers in Lecture Notes in Math. 1716 were not checked. The
numbering of statements was checked in that text.

- [greenberg1999, Theorem 1.2, p. 4] (Mazur's control theorem): for E/F with good ordinary
  reduction at all primes of F over p, the natural maps Sel_E(F_n)_p -> Sel_E(F_infty)_p^{Gamma_n}
  have finite kernel and cokernel of bounded order. (Context only; the proof above uses the
  exact lemmas below.)
- [greenberg1999, Proposition 2.1, p. 14]: for any algebraic extension M of F and a prime eta of
  M not above p, Im(kappa_eta) = 0; for eta | p (M_eta finite over Q_p), Im(kappa_eta) is
  isomorphic to (Q_p/Z_p)^{[M_eta : Q_p]}. (The text after it states Im(kappa_eta) = 0 for eta
  not above p also for infinite M_eta.) No hypothesis on the reduction.
- [greenberg1999, Proposition 2.2, p. 14]: E with good ordinary reduction at v | p, C_v as
  above, M_eta a finite extension of F_v: Im(kappa_eta) = Im(lambda_eta)_div.
- [greenberg1999, Proposition 2.4, p. 18]: E good ordinary at v | p; K a Galois extension of
  F_v such that Gal(K/F_v) contains an infinite pro-p subgroup and the inertia subgroup of
  Gal(K/F_v) has finite index: Im(kappa_K) = Im(lambda_K). The text after it (pp. 18-19) notes
  that K = (F_infty)_eta, eta | p, satisfies the hypotheses for the cyclotomic Z_p-extension.
- [greenberg1999, Proposition 2.5, p. 19]: v | p good ordinary, M_eta finite over F_v with
  residue field m_eta: Im(lambda_eta)/Im(kappa_eta) is isomorphic to E~(m_eta)_p. (Mentioned in
  Section 5 only for comparison.)
- [greenberg1999, Section 3, p. 22]: definitions of H_E, P_E, G_E, the diagram with maps
  s_n, h_n, g_n and the snake lemma sequence 0 -> ker s_n -> ker h_n -> ker g_n -> coker s_n ->
  coker h_n. Any elliptic curve E/F, F_infty the cyclotomic Z_p-extension.
- [greenberg1999, Lemma 3.1, pp. 22-23]: ker(h_n) is finite of bounded order; the proof gives
  ker(h_n) = H^1(Gamma_n, B), B the p-primary subgroup of E(F_infty). No reduction hypothesis.
- [greenberg1999, Lemma 3.2, p. 23]: coker(h_n) = 0. No reduction hypothesis.
- [greenberg1999, Lemma 3.3, p. 23]: v nonarchimedean, v not dividing p: ker(r_{v_n}) is finite of
  bounded order; if E has good reduction at v then ker(r_{v_n}) = 0. Proof: ker(r_{v_n}) =
  B_v/(gamma_{v_n} - 1)B_v, B_v = H^0((F_infty)_eta, E[p^infty]), and the bound (4):
  |ker(r_{v_n})| <= |B_v/(B_v)_div|.
- [greenberg1999, p. 24, paragraph following Lemma 3.3]: for v not dividing p of bad reduction,
  |ker(r_v)| = c_v^{(p)}, c_v = [E(F_v) : E_0(F_v)]; for additive reduction ker(r_v) = 0 if p >= 5.
- [greenberg1999, Lemma 3.4, p. 24, proof p. 25]: E with good ordinary reduction at v | p:
  |ker(r_{v_n})| = |E~(f_{v_n})_p|^2, f_{v_n} the residue field of (F_n)_{v_n}; the proof uses
  Propositions 2.2, 2.4, 2.5 and H^2(M, C_v) = 0 for M finite over F_v (Poitou-Tate duality).
- [greenberg1999, p. 26, paragraph after Lemma 3.5]: s_n is injective for all n if E(F) has no
  element of order p; assuming good ordinary reduction at all v | p, s_n is surjective for all
  n if E~_v(f_v) has no element of order p for each v | p and E[p^infty]^{I_v} is divisible for
  each v of bad reduction, the latter being stated there to be equivalent to p not dividing c_v.
  (With F = Q, n = 0, this paragraph is the theorem's isomorphism s, as a remark of the source;
  the proof above verifies each ingredient.)
- [silverman2009, Proposition VII.2.1, Proposition VII.2.2, Theorem VII.6.1 (Kodaira-Neron),
  Proposition IV.2.3(b), Proposition III.2.5 and Exercise 3.5]: reduction exact sequence
  0 -> E_1 -> E_0 -> E~_ns -> 0 over a complete discretely valued field with perfect residue field;
  E_1 isomorphic to the formal group; E/E_0 cyclic of order v(Delta) for split multiplicative
  reduction and of order at most 4 otherwise; [m] an isomorphism on the formal group for m a unit;
  structure of E~_ns for nodal and cuspidal cubics (Exercise 3.5: the nonsplit nodal case).
  Locators recalled, NOT re-read for this step (flag for citation review).
- [milne2006adt, Chapter I, Corollary 2.3]: local Tate duality for finite G_K-modules M over a
  p-adic field K, H^r(K, M) x H^{2-r}(K, M^D) -> Q/Z a perfect pairing. Locator recalled, NOT
  re-read for this step (flag for citation review); it is used only in step 1 of the unwinding
  in Section 5, which is not needed if [greenberg1999, Lemma 3.4] is accepted.

## 8. Gaps

None in the argument. Citation flags: the [silverman2009] and [milne2006adt] locators of
Section 7 were not re-read; the LNM 1716 page numbers of [greenberg1999] were not checked (the
arXiv v1 page numbers were).

# BSD.R2.RAT.TWIST — Quadratic-twist reduction of rationality (Lemma R, Propositions H and H')

Method: eigenspace and lattice-index argument for E(K) under Gal(K/Q) (Lemma R); Artin
formalism for the quadratic extension K/Q, proved here prime by prime from the l-adic
description of the local factors, and the Leibniz rule (Propositions H and H').

## Statement

**Theorem.** Let E/Q be an elliptic curve with r = r_an(E) = rank E(Q) >= 2. Let D != 1 be a
fundamental discriminant, K = Q(sqrt D), E^D the quadratic twist of E by the character chi_D
of K, and assume r' := r_an(E^D) <= 1; put m = r + r'. Normalise heights over K as [K:Q] = 2
times the absolute Neron-Tate height, and let Reg(E/K) be the Gram determinant of a Z-basis of
E(K)/E(K)_tors. Then:

(a) rank E(K) = rank E(Q) + rank E^D(Q) = m, and
    Reg(E/K) = 2^m I^(-2) Reg(E/Q) Reg(E^D/Q)
    for a positive integer I (in fact I divides 2^m);

(b) L(E/K,s) = L(E,s) L(E^D,s), ord_{s=1} L(E/K,s) = m, and
    L^(m)(E/K,1)/m! = (L^(r)(E,1)/r!) (L^(r')(E^D,1)/r'!);

(c) A := L^(r)(E,1)/(r! Omega_E Reg(E/Q)) is rational if and only if
    B := L^(m)(E/K,1)/(m! Omega_E Omega_{E^D} Reg(E/K)) is rational, and A, B have the same
    sign. More precisely B = A * Q(E^D) * I^2 / 2^m with
    Q(E^D) := L^(r')(E^D,1)/(r'! Omega_{E^D} Reg(E^D/Q)) a positive rational number.

## Conventions

- L(A/F,s), for an elliptic curve A over a number field F, is the Hasse-Weil L-function: the
  Euler product over the finite places v of F of L_v(A/F, q_v^(-s))^(-1), where q_v = #k_v and
  L_v(A/F,T) = 1 - a_v T + q_v T^2 (good reduction, a_v = q_v + 1 - #A~(k_v)), 1 - T (split
  multiplicative), 1 + T (non-split multiplicative), 1 (additive), read off a minimal model of A
  over the completion F_v. This is the definition used in BSD.R01.FORM.POS (cited result 7
  there, [silverman1986, Appendix C, Section 16]). L_v(A/F,T) depends only on the
  F_v-isomorphism class of A x F_v. The product converges absolutely for Re s > 3/2 (Hasse
  bound [silverman1986, Theorem V.1.1] at good places; the bad factors are 1 - +-T or 1).
- r_an(A) := ord_{s=1} L(A,s) for A/Q; it is defined because L(A,s) is entire (BSD.MOD, PROVEN,
  applied to A). The statement presupposes this for E and for E^D.
- Twist model. Every elliptic curve over Q has a short Weierstrass model y^2 = x^3 + a x + b
  (a, b in Q). We fix one for E and put
    E^D : y^2 = x^3 + a D^2 x + b D^3.
  Its discriminant is D^6 times that of E, so E^D is an elliptic curve over Q. Its
  Q-isomorphism class does not depend on the short model: two short models of E are related
  by (a', b') = (u^4 a, u^6 b) with u in Q^x, and then the two twists are related by the same
  u. For the short model (b_2, b_4, b_6) = (0, 2a, 4b), so E^D is literally the twist model of
  Lemma F of BSD.R01.FORM.POS. (The proof below shows that E^D becomes isomorphic to E over K
  through an isomorphism on which Gal(K/Q) acts by chi_D, i.e. E^D is the twist of E by the
  character of K.)
- phi : E^D -> E, phi(x,y) = (x/D, y/(D sqrt D)), with sqrt D in K a fixed square root.
  Indeed (y/(D sqrt D))^2 = (x^3 + aD^2 x + bD^3)/D^3 = (x/D)^3 + a(x/D) + b. phi is an
  isomorphism of elliptic curves over K (a Weierstrass change of coordinates with u = sqrt D,
  r = s = t = 0), hence a group isomorphism E^D(L) -> E(L) for every field L containing K.
- chi_D : G_Q = Gal(Qbar/Q) -> {+-1}, chi_D(g) = g(sqrt D)/sqrt D. Its kernel is G_K. For a
  prime p and a fixed embedding Qbar -> Qbar_p (so G_{Q_p} is a subgroup of G_Q), the
  restriction of chi_D to G_{Q_p} has kernel G_{Q_p(sqrt D)}.
- Heights. hhat is the absolute Neron-Tate height, hhat(P) = (1/2) lim 4^(-n) h(x(2^n P))
  with h the absolute logarithmic Weil height on Qbar (and h(x(O)) = 0), computed on the short
  models above ([silverman1986, Chapter VIII, Section 9]; the same normalisation as cited
  result 5 of BSD.R01.FORM.POS). <P,Q> = hhat(P+Q) - hhat(P) - hhat(Q), so <P,P> = 2 hhat(P).
  Reg(E/Q) = det(<P_i,P_j>) for a Z-basis (P_i) of E(Q)/tors, likewise Reg(E^D/Q), and
  Reg(E/K) = det(2<P_i,P_j>) for a Z-basis of E(K)/tors (heights over K = 2 hhat). The empty
  determinant is 1. If hhat is replaced by c*hhat for a constant c > 0 (any other fixed
  normalisation of the absolute height, e.g. that of BSD.R01.FORM.RAT1, which differs by a
  positive rational factor), Reg(E/Q), Reg(E^D/Q), Reg(E/K) are multiplied by c^r, c^{r'},
  c^m, so (a) is unchanged, and (c) is unchanged for c in Q_{>0}.
- Omega_{E'} = int_{E'(R)} |omega| with omega a Neron differential (as in BSD.R01.FORM.RAT0 and
  RAT1). Changing the model over Q multiplies Omega_{E'} by a positive rational number
  (BSD.R01.FORM.RAT0, remark after the statement), which does not affect (c).

## Dependencies and cited results

Ledger steps (declared dependencies, used in their ledger wording):
- **BSD.R01.RANK** (SUBMITTED): for every E'/Q with r_an(E') <= 1, rank E'(Q) = r_an(E').
  Used for E' = E^D: rank E^D(Q) = r'.
- **BSD.R01.FORM.RAT0** (PROVEN): for every E'/Q, L(E',1)/Omega_{E'} is rational. Used for
  E' = E^D when r' = 0.
- **BSD.R01.FORM.RAT1** (PROVEN): for every E'/Q with r_an(E') = 1,
  L'(E',1)/(Omega_{E'} Reg(E'/Q)) is a non-zero rational number. Used for E' = E^D when r' = 1.
- **BSD.R01.FORM.POS** (SUBMITTED): for every E'/Q with r_an(E') <= 1, L^(r_an)(E',1) > 0. Used
  for E' = E^D, only for the sign statement in (c). Lemma F of the draft of that step proves
  L(E/K,s) = L(E,s)L(E^D,s) for imaginary K satisfying the Heegner hypothesis; part (b) below
  proves the identity for every fundamental discriminant D != 1 by a different argument (the
  elementary Cases B and C of Lemma F are not needed here).

Presupposed by the statement (not in the declared list): BSD.MOD (PROVEN), so that
r_an(E), r_an(E^D) are defined; the Mordell-Weil theorem [silverman2009, Section VIII.6], so
that ranks and regulators are defined; and Omega_E, Omega_{E^D}, Reg(E/Q) != 0, so that the
quotients in (c) are defined. (These non-vanishings are also part of BSD.R2.RAT.POSDEF,
PROVEN, which gives Omega > 0 and Reg > 0; below only the following weaker facts are used,
with proofs: Omega >= 0 and hhat >= 0 from the definitions.)

Cited results:
1. [silverman2009, Theorem VIII.9.3(d)] (locator as recorded in BSD.R2.RAT.POSDEF, cited
   result C1): hhat(P) >= 0, with equality if and only if P is a torsion point.
2. [dokchitser2013notes, Section 3.1, Definition 3.4 and Remark 3.6] (arXiv text read): for an
   elliptic curve A over a number field F, a finite place v of F with residue characteristic p
   and a prime l != p, with V_l A the rational l-adic Tate module and V_l A^* its dual, the
   local polynomial is F_v(T) = det(1 - Frob_v^(-1) T | (V_l A^*)^(I_v)), with Frob_v an
   arithmetic Frobenius in the decomposition group and I_v the inertia group (the
   determinant does not depend on the choice of Frob_v, as stated there), and
   L(A/F,s) = prod_v F_v(q_v^(-s))^(-1). Remark 3.6 determines F_v(T) in all cases:
   1 - a_v T + q_v T^2 with a_v = q_v + 1 - #A~(k_v) (good reduction, via
   Neron-Ogg-Shafarevich), 1 - T (split multiplicative, via the Tate curve), 1 + T (non-split
   multiplicative), 1 (additive, potentially multiplicative or potentially good). So F_v(T) is
   the factor L_v(A/F,T) of the Conventions, for every l != p. We only use this identification,
   for F = Q and F = K, and only the restriction of V_l A^* to the decomposition group
   G_{F_v} matters.
   Cross-check (not used logically): [dokchitser2013notes, Section 2.6] states the Artin
   formalism identity L(E/M,s) = L(E/K,s) L(E_beta/K,s) for a quadratic extension M = K(sqrt beta).

Computation (sanity check only, not used in the proof): the first 400 Dirichlet coefficients
of L(E/K,s) (PARI's L-function of E over the number field K) agree with the Dirichlet
convolution of those of E and E^D (PARI elltwist) for 13 pairs (E,D), including primes dividing
both D and the conductor, p = 2 ramified, and additive reduction at 2 and 3. Script
bsd-research-ops/ledger/aux/BSD.R2.RAT.TWIST/factor_check.gp, output
bsd-research-ops/ledger/aux/BSD.R2.RAT.TWIST/factor_check.out (run directly, a few seconds).

## Proof

Throughout, sigma denotes the non-trivial element of Gal(K/Q), and also any element of G_Q
restricting to it; chi_D(sigma) = -1.

### Step 1. Galois twisting identity

For g in G_Q and P' = (x,y) in E^D(Qbar):
  g(phi(P')) = (g(x)/D, g(y)/(D g(sqrt D))) = (g(x)/D, chi_D(g) g(y)/(D sqrt D))
             = [chi_D(g)] phi(g P'),                                              (1.1)
since [-1](X,Y) = (X,-Y) on a short model. In particular, for P' in E^D(K):
sigma(phi(P')) = -phi(sigma P').

Consequence for Tate modules. phi restricts to group isomorphisms E^D[l^n] -> E[l^n]
compatible with multiplication by l, hence to a Z_l-isomorphism T_l(E^D) -> T_l(E), and by
(1.1) g(phi(t)) = chi_D(g) phi(g t). So V_l(E^D) is isomorphic to V_l(E) (x) chi_D as a
Q_l[G_Q]-module, and dually V_l(E^D)^* is isomorphic to V_l(E)^* (x) chi_D (chi_D^(-1) = chi_D).
                                                                                   (1.2)

### Step 2. Heights: phi is an isometry, and hhat is Galois invariant

(i) For t in Qbar and c in Q^x, h(ct) <= h(c) + h(t) (h(c t) = sum over places of
log max(1,|ct|_w) with the normalised local degrees, and max(1,|ct|) <= max(1,|c|) max(1,|t|)),
and h(1/c) = h(c). Hence |h(t/D) - h(t)| <= h(D) for all t. Since phi is a group isomorphism,
phi(2^n P') = 2^n phi(P') and x(phi(Q')) = x(Q')/D (also for Q' = O, both heights being 0).
So |h(x(2^n phi P')) - h(x(2^n P'))| <= h(D), and dividing by 2*4^n and letting n -> infinity,
  hhat_E(phi(P')) = hhat_{E^D}(P')   for all P' in E^D(Qbar).
As phi is additive, <phi P', phi Q'> = <P',Q'> for all P', Q'.

(ii) For t in Qbar and g in G_Q, h(g t) = h(t): take a finite Galois extension F/Q containing
t; g restricts to an automorphism of F, and w -> w o g^(-1) permutes the places of F preserving
local degrees, so the sum defining h is permuted. Since x(g Q) = g(x(Q)) and g commutes with
[2^n] (the group law is defined over Q), hhat(gQ) = hhat(Q), and <gP, gQ> = <P,Q>.

### Step 3. Eigenspaces (rank part of (a))

E(K) is finitely generated (Mordell-Weil). Put V = E(K) (x) Q, with sigma acting; as sigma
has order 2, V = V_+ (+) V_- with V_+- = {v : sigma v = +-v}, and v = (v + sigma v)/2 +
(v - sigma v)/2.

- A point of E(K) fixed by sigma has coordinates fixed by sigma, so lies in E(Q). For
  P in E(K), P + sigma P is sigma-fixed, hence in E(Q). So V_+ = {(v + sigma v)/2} is the image
  of E(Q) (x) Q; conversely this image is in V_+.
- For Q in E(K) with sigma Q = -Q, let P' = phi^(-1)(Q) in E^D(K). By Step 1,
  phi(sigma P') = -sigma(phi P') = -sigma Q = Q = phi(P'), so sigma P' = P' and P' in E^D(Q).
  Conversely, for P' in E^D(Q), sigma(phi P') = -phi(sigma P') = -phi(P'). For P in E(K),
  P - sigma P is anti-invariant. Hence V_- = {(v - sigma v)/2} is the image of
  phi(E^D(Q)) (x) Q.
- The maps E(Q) (x) Q -> V and E^D(Q) (x) Q -> V (via phi) are injective: a point of E(Q)
  (resp. of phi(E^D(Q)), phi being injective) that is torsion in E(K) is torsion.

Hence rank E(K) = dim V_+ + dim V_- = rank E(Q) + rank E^D(Q). By hypothesis rank E(Q) = r,
and by BSD.R01.RANK applied to E^D (r_an(E^D) = r' <= 1), rank E^D(Q) = r'. So
rank E(K) = r + r' = m.

### Step 4. Lattices and regulators (regulator part of (a))

Let Lambda = E(K)/E(K)_tors (free of rank m) and Lambda_0 the image of E(Q) + phi(E^D(Q)).
Choose P_1,...,P_r in E(Q) giving a Z-basis of E(Q)/tors and Q'_1,...,Q'_{r'} in E^D(Q) giving a
Z-basis of E^D(Q)/tors. Their images P_i, phi(Q'_j) generate Lambda_0 (torsion maps to 0), and
they are linearly independent over Q because they span V_+ (+) V_- = V of dimension m (Step 3).
So they form a Z-basis of Lambda_0, which has rank m.

For P in E(K): 2P = (P + sigma P) + (P - sigma P), with P + sigma P in E(Q) and P - sigma P in
phi(E^D(Q)) (Step 3). So 2 Lambda is contained in Lambda_0, and
I := [Lambda : Lambda_0] is a positive integer dividing [Lambda : 2 Lambda] = 2^m.

Orthogonality: for u in E(Q) and v = phi(Q') with Q' in E^D(Q), Step 2(ii) and Step 3 give
<u,v> = <sigma u, sigma v> = <u, -v> = -<u,v>, so <u,v> = 0.

Gram matrices for the K-pairing 2<,>: on the basis (P_i, phi(Q'_j)) of Lambda_0 the Gram matrix
is block diagonal with blocks 2(<P_i,P_k>) and 2(<phi Q'_j, phi Q'_l>) = 2(<Q'_j,Q'_l>)
(Step 2(i)), so its determinant is 2^m Reg(E/Q) Reg(E^D/Q). If (R_1,...,R_m) is a Z-basis of
Lambda with Gram matrix G, and the basis of Lambda_0 is R M for an integer matrix M, then
|det M| = I and the Gram matrix of R M is M^T G M, with determinant I^2 det G. Since
det G = Reg(E/K) (independent of the basis, a change of Z-basis having determinant +-1):
  2^m Reg(E/Q) Reg(E^D/Q) = I^2 Reg(E/K),  i.e.  Reg(E/K) = 2^m I^(-2) Reg(E/Q) Reg(E^D/Q).
This proves (a).

### Step 5. The factorisation L(E/K,s) = L(E,s) L(E^D,s)

Write T = p^(-s). Since all three Euler products converge absolutely for Re s > 3/2, it
suffices to prove, for every prime p,
  (F_p)   prod_{v | p} L_v(E/K, T^{f_v}) = L_p(E,T) L_p(E^D,T),
where v runs over the places of K above p and q_v = p^{f_v}. Fix p and an embedding
Qbar -> Qbar_p, so that G_{Q_p} is a subgroup of G_Q, and a prime l != p. Put W = V_l(E)^*,
restricted to G_{Q_p}, and I_p the inertia subgroup. By cited result 2 (for F = Q) and (1.2),
  L_p(E,T) = det(1 - Phi T | W^{I_p}),   L_p(E^D,T) = det(1 - Phi T | (W (x) chi_D)^{I_p}),
for any Phi in G_{Q_p} inducing the geometric Frobenius x -> x^(1/p) on the residue field of
Qbar_p (Phi = Frob^(-1) in the notation of cited result 2). Isomorphic representations give the
same determinant, so (1.2) may be used here.

Case 1: p splits in K. Then D is a square in Q_p and K (x)_Q Q_p = Q_p[X]/(X^2 - D) is
isomorphic to Q_p x Q_p; so there are two places v_1, v_2 above p, f_{v_i} = 1, and each
completion K_{v_i} is a factor of this product, i.e. Q_p (the isomorphism being the identity on
Q). As E is defined over Q, E x K_{v_i} is the base change of E x Q_p along this isomorphism,
so L_{v_i}(E/K,T) = L_p(E,T) (Conventions: the factor depends only on the local isomorphism
class). As sqrt D lies in Q_p, chi_D is trivial on G_{Q_p} and L_p(E^D,T) = L_p(E,T) by the display above. Both sides of (F_p) equal
L_p(E,T)^2.

Case 2: p inert in K. There is one place v, K_v = Q_p(sqrt D) is the unramified quadratic
extension of Q_p, f_v = 2, G_{K_v} = ker(chi_D on G_{Q_p}). Since K_v lies in the maximal
unramified extension, I_p is contained in G_{K_v}, so I_v = I_p. Phi^2 lies in G_{K_v} and
induces x -> x^(1/p^2), the geometric Frobenius of K_v; and chi_D(Phi) = -1 (Phi acts
non-trivially on the residue field F_{p^2} of K_v, so Phi is not in G_{K_v}). Let U = W^{I_p};
it is Phi-stable (I_p is normal in G_{Q_p}). As chi_D is trivial on I_p,
(W (x) chi_D)^{I_p} = U (x) chi_D, on which Phi acts as -Phi|_U. By cited result 2 for F = K:
  L_v(E/K, T^2) = det(1 - Phi^2 T^2 | U) = det((1 - Phi T)(1 + Phi T) | U)
               = det(1 - Phi T | U) det(1 + Phi T | U) = L_p(E,T) L_p(E^D,T).

Case 3: p ramified in K. There is one place v, K_v = Q_p(sqrt D) is a ramified quadratic
extension, f_v = 1, and its residue field is F_p. G_{K_v} = ker(chi_D on G_{Q_p}) has index 2
and is normal in G_{Q_p}; I_v = I_p meet G_{K_v}. Since K_v is not contained in the maximal
unramified extension, I_p is not contained in G_{K_v}, so I_v has index 2 in I_p and is normal
in G_{Q_p} (intersection of two normal subgroups). Choose tau in I_p \ I_v and Phi in G_{K_v}
inducing x -> x^(1/p) on the residue field (possible because G_{K_v} maps onto the Galois
group of the residue field extension, the residue field of K_v being F_p); this Phi is also a
geometric Frobenius for Q_p, so it may be used in the display above, and chi_D(Phi) = 1.
Let X = W^{I_v}; it is G_{Q_p}-stable. tau^2 lies in I_v, so tau acts on X as an involution and
X = X_+ (+) X_- with X_+- = {x : tau x = +-x}. Since I_p = I_v union tau I_v:
  X_+ = W^{I_p},   X_- = {w in W : g w = chi_D(g) w for all g in I_p} = (W (x) chi_D)^{I_p}
(chi_D is 1 on I_v and -1 on tau I_v). Phi tau Phi^(-1) lies in I_p (normal) and not in I_v
(normal, tau not in I_v), so it lies in tau I_v and acts on X as tau; hence Phi commutes with
tau on X and preserves X_+ and X_-. On W (x) chi_D, Phi acts as chi_D(Phi) Phi = Phi. By cited
result 2 for F = K:
  L_v(E/K,T) = det(1 - Phi T | X) = det(1 - Phi T | X_+) det(1 - Phi T | X_-)
             = L_p(E,T) L_p(E^D,T).

Every prime is split, inert or ramified in K (D != 1, so K is a quadratic field), so (F_p)
holds for all p, and L(E/K,s) = L(E,s) L(E^D,s) for Re s > 3/2. The right side is entire
(BSD.MOD for E and for E^D), so L(E/K,s) continues to an entire function and the identity
holds on C.

### Step 6. Order of vanishing and leading coefficient (rest of (b))

Write L(E,s) = c (s-1)^r + O((s-1)^{r+1}) with c = L^(r)(E,1)/r! != 0 (r = r_an(E)), and
L(E^D,s) = c' (s-1)^{r'} + O((s-1)^{r'+1}) with c' = L^(r')(E^D,1)/r'! != 0 (r' = r_an(E^D)).
By Step 5, L(E/K,s) = c c' (s-1)^m + O((s-1)^{m+1}) with c c' != 0. Hence
ord_{s=1} L(E/K,s) = m and L^(m)(E/K,1)/m! = c c' (Leibniz rule: the coefficient of (s-1)^m in
a product is the product of the leading coefficients). This proves (b).

### Step 7. Proof of (c) (Propositions H and H')

Q(E^D) is a non-zero rational number: if r' = 0, Q(E^D) = L(E^D,1)/Omega_{E^D} is rational by
BSD.R01.FORM.RAT0 (Reg(E^D/Q) = 1) and non-zero since L(E^D,1) != 0 (r_an(E^D) = 0); if r' = 1,
Q(E^D) is a non-zero rational by BSD.R01.FORM.RAT1. Its sign: L^(r')(E^D,1) > 0 by
BSD.R01.FORM.POS; Omega_{E^D} >= 0 (integral of the non-negative density |omega|) and
Omega_{E^D} != 0 (it is a denominator in BSD.R01.FORM.RAT0/RAT1; also BSD.R2.RAT.POSDEF), so
Omega_{E^D} > 0; Reg(E^D/Q) = 1 if r' = 0, and if r' = 1 Reg(E^D/Q) = <Q'_1,Q'_1> = 2 hhat(Q'_1)
> 0 by cited result 1 (Q'_1 has infinite order). Hence Q(E^D) in Q_{>0}.

By (a), Reg(E/K) = 2^m I^(-2) Reg(E/Q) Reg(E^D/Q), which is non-zero since Reg(E/Q) != 0
(presupposed) and Reg(E^D/Q) > 0; so B is defined. By (b),
  B = (L^(r)(E,1)/r!) (L^(r')(E^D,1)/r'!) / (Omega_E Omega_{E^D} 2^m I^(-2) Reg(E/Q) Reg(E^D/Q))
    = A * Q(E^D) * I^2 / 2^m.
The factor q := Q(E^D) I^2 / 2^m is a positive rational number. Hence A in Q if and only if
B = q A in Q (Proposition H: B rational implies A = B/q rational; Proposition H': A rational
implies B rational), and sign(B) = sign(A). This proves (c). QED

## Remarks

- Relation to the notes bsd-research-ops/ledger/aux/BSD.R2.RAT/notes-n-bsd-r2-rat-5d1bf4.md:
  (a) is Lemma R there (the proof here adds the Galois invariance and isometry details of
  Step 2 and the bound I | 2^m); (c) is Propositions H and H' with
  kappa = Omega_E Omega_{E^D}: a formula L^(m)(E/K,1)/m! = kappa q_0 Reg(E/K) with q_0 in Q^x
  holds if and only if A is rational and non-zero, in which case q_0 = B. The Heegner
  hypothesis plays no role.
- Part (b) for general D (including primes dividing both D and the conductor, and p = 2
  ramified) rests on the l-adic description of the local factors in cited result 2; the
  quadratic Artin formalism (Cases 1-3) is proved directly by linear algebra.
- No gap remains. Non-vanishing of Omega_E and Reg(E/Q) is presupposed by the statement (the
  quotient A must be defined) and is in any case proved in BSD.R2.RAT.POSDEF (PROVEN).

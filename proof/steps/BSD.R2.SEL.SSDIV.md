# BSD.R2.SEL.SSDIV — Selmer corank bounded by the orders of the signed p-adic L-functions

Method: Euler systems (Kato) with Kobayashi's signed Coleman maps and signed Selmer groups.

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM and p >= 5 a prime of good supersingular
reduction for E such that the image of rho_{E,p}: G_Q -> Aut_{Z_p}(T_p E) = GL_2(Z_p)
contains SL_2(Z_p). Then a_p(E) = 0. Let L_p^+(E,T), L_p^-(E,T) be Pollack's signed p-adic
L-functions (normalisation in Section 1: the unique power series with
L_p(E,alpha,T) = L_p^+(E,T) log_p^+(1+T) + alpha L_p^-(E,T) log_p^-(1+T) for both roots
alpha = +-sqrt(-p) of X^2 + p). Then L_p^+(E,T) != 0, L_p^-(E,T) != 0, and

  corank_{Z_p} Sel_{p^infty}(E/Q) <= min( ord_{T=0} L_p^+(E,T), ord_{T=0} L_p^-(E,T) ).

No hypothesis on the analytic rank is used. The no-CM hypothesis is not used beyond the image
hypothesis, and the image hypothesis is used only in Step 1 (vanishing of E[p](K_infty)); the
divisibility used in Step 3 is the one in Lambda tensor Q_p, which holds without it
([K3] below).

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular. Used only so that the twisted L-values
  L(E,psi,1) and the p-adic L-functions of Section 1 exist.
- No other ledger step is used. No computation is used.

## 1. Notation and conventions

All notation follows [kobayashi2002preprint, Chapter 2, Section 1] (the preprint version of
[kobayashi2003]; see Section 5 for the correspondence of numbering).

- p is an odd prime (here p >= 5). For n >= 0, K_n = Q(zeta_{p^n}), k_n = Q_p(zeta_{p^n})
  (so K_0 = Q, k_0 = Q_p), K_infty = union of the K_n, G_infty = Gal(K_infty/Q), and the
  cyclotomic character kappa: G_infty -> Z_p^x is an isomorphism. Delta = torsion subgroup of
  G_infty (cyclic of order p-1), G^1_infty = {sigma : kappa(sigma) = 1 mod p}, so
  G_infty = G^1_infty x Delta and G^1_infty = Z_p. Since Q_infty is the fixed field of
  Delta (it is the unique Z_p-extension of Q inside K_infty), restriction
  G^1_infty -> Gamma = Gal(Q_infty/Q) is an isomorphism. We fix a topological generator
  gamma of Gamma and use the same letter for its preimage in G^1_infty; Kobayashi's theory is
  set up for an arbitrary fixed topological generator ([kobayashi2002preprint, Chapter 2,
  Section 1]: "We fix a topological generator gamma of G^1_infty"), so we may and do take
  this one. Lambda = Z_p[[G_infty]] = Z_p[Delta][[X]] with gamma <-> 1 + X, and for a
  character eta of Delta, Lambda_eta = Z_p[[X]]. The variable T of the ledger statement is
  this X (T = X under gamma <-> 1+T).
- For a Z_p[Delta]-module M and a character eta: Delta -> Z_p^x, the idempotent
  e_eta = (1/(p-1)) sum_{tau in Delta} eta(tau)^{-1} tau lies in Z_p[Delta] (p-1 is a unit
  in Z_p) and M^eta = e_eta M ([kobayashi2002preprint, Chapter 2, Section 2]). For eta = 1,
  M^{eta=1} = e_1 M = M^Delta (Delta-invariants) and e_1 M maps isomorphically onto the
  coinvariants M_Delta. Kobayashi writes X^+(E/K_infty)^Delta for e_1 X^+(E/K_infty).
- Selmer groups. Sel(E/K) for a number field K is the kernel of
  H^1(K, E[p^infty]) -> prod_v H^1(K_v, E[p^infty]) / (E(K_v) tensor Q_p/Z_p)
  [kobayashi2002preprint, Definition 2.2.1]. By the Kummer sequence, the quotient
  H^1(K_v, E[p^infty]) / (E(K_v) tensor Q_p/Z_p) is H^1(K_v, E)[p^infty], so for K = Q this
  is the classical Sel_{p^infty}(E/Q) of the ledger.
- Signed norm subgroups and signed Selmer groups [kobayashi2002preprint, Definitions 5.1.2,
  5.1.3]: for a place v of K_n,
  E^+(K_{n,v}) = {P in E(K_{n,v}) : Tr_{n/m} P in E(K_{m-1,v}) for odd m <= n},
  E^-(K_{n,v}) = {P in E(K_{n,v}) : Tr_{n/m} P in E(K_{m-1,v}) for even m <= n},
  with Tr_{n/m}: E(K_{n,v}) -> E(K_{m,v}) the trace (here m runs over the integers
  1 <= m <= n of the given parity, the range in which K_{m-1} is defined), and
  Sel^{+-}(E/K_n) is the kernel of
  H^1(K_n, E[p^infty]) -> prod_v H^1(K_{n,v}, E[p^infty]) / (E^{+-}(K_{n,v}) tensor Q_p/Z_p),
  Sel^{+-}(E/K_infty) = lim_{->n} Sel^{+-}(E/K_n), X^{+-}(E/K_infty) its Pontryagin dual, a
  Lambda-module through the Galois action. Kobayashi remarks [kobayashi2002preprint, after
  Definition 5.1.3] that E(K_{n,v}) tensor Q_p/Z_p = E^{+-}(K_{n,v}) tensor Q_p/Z_p = 0 for
  v not above p.
- ord_{X=0}: for 0 != F in Q_p-bar[[X]], the largest k with X^k | F. The rings Q_p[[X]] and
  L[[X]] (L a finite extension of Q_p) are integral domains, so ord_{X=0} is additive on
  products and ord_{X=0}(c) = 0 for a non-zero constant c.
- **The p-adic L-functions.** Let alpha, alpha-bar = -alpha be the two roots of X^2 + p
  (a_p = 0, Lemma A below) and L = Q_p(alpha). L_p(E,alpha,X) is the Amice-Velu / Visik
  (Mazur-Tate-Teitelbaum) p-adic L-function of [kobayashi2002preprint, Theorem 2.3.1]: the
  unique element of H_{1,L} (a subring of L[Delta][[X]]) with the interpolation properties
  (2.3.1), (2.3.2) there, built with fixed real and imaginary Neron periods Omega_E^{+-}; for
  the trivial character of Delta we write L_p(E,alpha,X) for its trivial-character component.
  Put, as in the ledger statement and in [kobayashi2002preprint, Chapter 3, Section 1],
  log_p^+(1+X) = Phi^+(X) = (1/p) prod_{m>=1} Phi_{2m}(1+X)/p,
  log_p^-(1+X) = Phi^-(X) = (1/p) prod_{m>=1} Phi_{2m-1}(1+X)/p,
  Phi_m the p^m-th cyclotomic polynomial. (The two descriptions coincide symbol by symbol.)
  **Pollack's signed p-adic L-functions** [kobayashi2002preprint, Theorem 3.1.1], citing
  [pollack2003, Theorems 7.1 and 7.8]: the power series L_p^+(E,X), L_p^-(E,X) in Q_p[[X]]
  with L_p(E,alpha,X) = L_p^+(E,X) Phi^+(X) + L_p^-(E,X) Phi^-(X) alpha lie in Z_p[[X]];
  the remark in the proof there gives
  L_p(E,alpha,X) + L_p(E,alpha-bar,X) = 2 L_p^+(E,X) Phi^+(X) and
  L_p(E,alpha,X) - L_p(E,alpha-bar,X) = 2 L_p^-(E,X) Phi^-(X) alpha.
- **Uniqueness (so that the ledger's characterisation defines L_p^{+-}).** Each factor
  Phi_m(1+X)/p (m >= 1) has constant term Phi_m(1)/p = 1, so Phi^{+-}(X) has constant term
  1/p (the product converges coefficientwise, being the element of [kobayashi2002preprint,
  Chapter 3, Section 1]; the constant term of a coefficientwise convergent product is the
  product of the constant terms); in particular Phi^{+-} != 0 and ord_{X=0} Phi^{+-} = 0.
  If (A^+, A^-) is any pair in L[[X]] with L_p(E,alpha',X) = A^+ Phi^+ + alpha' A^- Phi^- for
  both roots alpha' in {alpha, -alpha}, then adding and subtracting the two relations gives
  2 A^+ Phi^+ = L_p(E,alpha,X) + L_p(E,-alpha,X) and 2 alpha A^- Phi^- = L_p(E,alpha,X) -
  L_p(E,-alpha,X); since L[[X]] is a domain and 2, alpha, Phi^{+-} are non-zero, A^{+-} is
  determined. Hence the ledger's L_p^{+-}(E,T) is exactly Kobayashi's (and Pollack's)
  L_p^{+-}(E,X) for the generator gamma and the Neron-period normalisation fixed above.
- **Independence of normalisations.** If the periods Omega_E^{+-} are replaced by
  c Omega_E^{+-} with c in Q^x, the interpolation properties and the uniqueness in
  [kobayashi2002preprint, Theorem 2.3.1] show that L_p(E,alpha',X) is replaced by
  c^{-1} L_p(E,alpha',X) for both roots, hence (uniqueness above) L_p^{+-} by
  c^{-1} L_p^{+-}: ord_{X=0} and non-vanishing are unchanged. The generator gamma was chosen
  equal to the ledger's generator, so no change of variable is needed. (For the record: if
  gamma' = gamma^u, u in Z_p^x, the substitution X -> (1+X)^u - 1 multiplies a power series
  vanishing to order k at 0 by a unit of Z_p[[X]] times X^k, as in BSD.R2.KATO, Section 1,
  so the orders of the characteristic power series below would be unchanged as well.)

## 2. Cited results

**[K0] (a_p = 0) [kobayashi2002preprint, Chapter 1, Section 1]:** "If p >= 5, this assumption
[a_p = 1 + p - #E(F_p) = 0] is equivalent to that E has supersingular reduction at p."
(Also directly: supersingular reduction at p means p | a_p; Hasse's bound
|a_p| <= 2 sqrt(p) [silverman1986, Theorem V.1.1] and 2 sqrt(p) < p for p >= 5 force
a_p = 0.)

**[K1] (finite generation)** [kobayashi2002preprint, Chapter 2, Section 2, p. 11]:
X(E/K_infty) = Sel(E/K_infty)^dual is a finitely generated Lambda-module.

**[K2] (cotorsion) [kobayashi2002preprint, Theorem 5.2.6 ii)]** (standing hypotheses of
Chapter 5: p odd, E/Q with good reduction at p and a_p = 0): Sel^{+-}(E/K_infty) is
Lambda-cotorsion, i.e. X^{+-}(E/K_infty) is Lambda-torsion. (Published version:
[kobayashi2003, Theorem 1.2] for Q_infty and [kobayashi2003, Theorem 6.3], as quoted in
[hamidiray2020, Theorem 3.1 and Remark 3.7].)

**[K3] (Kato's divisibility for the signed Selmer groups) [kobayashi2002preprint,
Theorem 5.3.2]** (same standing hypotheses): there exists an integer n >= 0 such that
  Char(X^+(E/K_infty)^Delta) contains (p^n L_p^+(E,X)),
  Char(X^+(E/K_infty)^eta) contains (p^n X^{-1} L_p^+(E,eta,X)) for eta != 1,
  Char(X^-(E/K_infty)^eta) contains (p^n L_p^-(E,eta,X)) for every eta;
if moreover p != 2 and G_Q -> GL_{Z_p}(T) is surjective ([kobayashi2002preprint,
Theorem 5.2.2 v)]), one can take n = 0. Characteristic ideals are taken in
Lambda_eta = Z_p[[X]] as in [kobayashi2002preprint, Theorem 2.2.3], and L_p^-(E,1,X) =
L_p^-(E,X). The proof there deduces it from Kato's theorem [kato2004, Theorem 12.5] in the
form [kobayashi2002preprint, Theorem 5.2.2 iii)-v)] (Char(H^2_p(V)^eta) contains
Char(H^1_p(V)^eta / Z_p(V)^eta), which needs only good reduction at p), from
Z_p(T) contained in H^1_p(T) (Theorem 5.2.2 iv), whose hypothesis "T/pT irreducible" is
automatic at a supersingular prime by [kobayashi2002preprint, Remark 2.1 i)]), and from the
exact sequences in the proof of [kobayashi2002preprint, Theorem 5.3.1], which come from the
signed Perrin-Riou (Coleman) maps P^{+-}_Lambda of [kobayashi2002preprint, Theorem 4.5.12]
sending Kato's zeta element to L_p^{+-} [kobayashi2002preprint, Theorem 5.2.5].
(Published version: [kobayashi2003, Theorem 1.3], quoted in [hamidiray2020, Theorem 3.2]
as: "Suppose E/Q does not have complex multiplication. Then for almost all primes p",
(L_p^{+-}(E,X)) is contained in Char(X^{+-}(E/Q_cyc)). The integral form with n = 0 is not
used below; only the form with p^n, valid for every odd p with a_p = 0, is used.)

Only the following consequence of [K3] (trivial character) is used: **there are n >= 0 and
h^+, h^- in Z_p[[X]] with p^n L_p^{+-}(E,X) = f^{+-} h^{+-}, where (f^{+-}) =
Char(X^{+-}(E/K_infty)^Delta).**

**[K4] (interpolation of L_p^{+-}) [kobayashi2002preprint, Chapter 3, (3.1.1), (3.1.2)]**,
trivial eta: let chi: G_n -> mu_{p^infty} be a character of conductor p^n != 1, trivial on
Delta (so n >= 2 and zeta = chi(gamma) is a primitive p^{n-1}-th root of unity), psi = chi,
psi-bar = psi^{-1}, delta = 1 and tau(psi-bar) the Gauss sum. Then
  L_p^+(E,zeta - 1) = (-1)^{n/2} (p^n / tau(psi-bar)) prod_{1<=k<=n-1, k even} Phi_k(zeta)^{-1}
                      L(E,psi-bar,1)/Omega_E   for n even,
  L_p^-(E,zeta - 1) = (-1)^{(n+1)/2} (p^n / tau(psi-bar)) prod_{1<=k<=n-1, k odd}
                      Phi_k(zeta)^{-1} L(E,psi-bar,1)/Omega_E   for n odd.
(Only the shape "non-zero explicit factor times L(E,psi-bar,1)/Omega_E" is used.)

**[R] (Rohrlich) [rohrlich1984]**, in the form quoted in [kobayashi2002preprint, Chapter 2,
Section 3, p. 13]: L(E,psi,1) != 0 for all but finitely many Dirichlet characters psi of
p-power conductor.

**[S] (Structure theorem)** [kobayashi2002preprint, Theorem 2.2.3]; the same as [C3] of
BSD.R2.KATO: a finitely generated torsion Z_p[[X]]-module M admits a homomorphism with finite
kernel and cokernel to E_M = (+)_i Z_p[[X]]/(f_i^{n_i}), and Char(M) = (prod_i f_i^{n_i}).

## 3. Proof

**Lemma A (a_p = 0).** By [K0]. Hence Kobayashi's standing hypotheses of Chapter 5
(p odd, good reduction at p, a_p = 0) hold, and [K2], [K3], [K4] apply.

**Lemma B (image).** rho_{E,p} is surjective onto GL_2(Z_p), and E[p^infty](K_infty) = 0.
Proof. Surjectivity (the argument of BSD.R2.KATO, Lemma I, repeated): det rho_{E,p} is the
p-adic cyclotomic character, which is surjective onto Z_p^x since
Gal(Q(mu_{p^infty})/Q) = Z_p^x; if H = im rho_{E,p} contains SL_2(Z_p) and g in GL_2(Z_p),
pick h in H with det h = det g, then g h^{-1} lies in SL_2(Z_p), contained in H, so g in H.
Reducing mod p, G_Q acts on E[p] through all of GL_2(F_p). Let W = E[p](K_infty) = E[p] cap
E(K_infty). Since K_infty/Q is Galois, W is G_Q-stable. GL_2(F_p) fixes no line of F_p^2
(the matrices (1 1; 0 1) and (1 0; 1 1) have the unique eigenlines F_p e_1 and F_p e_2
respectively), so W = 0 or W = E[p]. If W = E[p], then Q(E[p]) is contained in K_infty, so
Gal(Q(E[p])/Q) = GL_2(F_p) is a quotient of the abelian group G_infty, but GL_2(F_p) is not
abelian (the two matrices above do not commute). Hence W = 0. A non-zero p-primary torsion
group contains an element of order p, so E[p^infty](K_infty) = 0. QED.

**Step 1 (Sel(E/Q) injects into the Delta-and-Gamma-invariants of Sel^{+-}(E/K_infty)).**
Fix a sign s in {+,-}. Let c in Sel(E/Q) and c_n = res_{K_n}(c) in H^1(K_n, E[p^infty]).

(a) c_n lies in Sel^s(E/K_n). Let v be a place of K_n over the place u of Q. If u is not p,
the local condition is that the image of c_n in H^1(K_{n,v}, E[p^infty]) vanishes (the
subgroup E^s(K_{n,v}) tensor Q_p/Z_p is 0, Section 1); since c lies in Sel(E/Q), loc_u(c)
lies in E(Q_u) tensor Q_p/Z_p = 0 (for u finite, u != p, E(Q_u) contains the pro-u group
E_1(Q_u) (points reducing to the origin) with finite index; multiplication by p is
bijective on a pro-u group, so it tensors with Q_p/Z_p to 0, and so does the finite
quotient, a finite group tensored with a divisible group; by right exactness of the tensor
product E(Q_u) tensor Q_p/Z_p = 0; for u = infinity, E(R) tensor
Q_p/Z_p = 0 because E(R) is a compact real Lie group whose identity component is divisible
and whose component group has order <= 2, prime to p), so loc_v(c_n) = res(loc_u(c)) = 0.
If u = p, then v is the unique place above p (p is totally ramified in K_n) and
K_{n,v} = k_n. The Kummer maps are compatible with restriction: for P in E(Q_p) and Q with
p^k Q = P, the class of sigma -> sigma Q - Q restricted to G_{k_n} is the Kummer class of P
viewed in E(k_n). Hence res(loc_p(c)) lies in the image of E(Q_p) tensor Q_p/Z_p in
H^1(k_n, E[p^infty]), and it suffices to show E(Q_p) is contained in E^s(k_n). For
P in E(Q_p) and 1 <= m <= n, P lies in E(k_m), and k_n/k_m is Galois of degree p^{n-m}, so
Tr_{n/m} P = sum_{sigma in Gal(k_n/k_m)} sigma P = p^{n-m} P, which lies in
E(Q_p) = E(k_0), contained in E(k_{m-1}). So every trace condition defining E^+(k_n) and
E^-(k_n) holds, and E(Q_p) is contained in E^+(k_n) cap E^-(k_n).
(Robustness: the same computation shows that P in E(Q_p) satisfies "Tr_{n/j} P lies in
E(F)" for every intermediate field F of k_n/Q_p, so the inclusion holds for any of the
equivalent indexings of the trace conditions used in the literature, e.g. the published
indexing k_n = Q_p(zeta_{p^{n+1}}) recalled in [hamidiray2020, Section 1.2].)

(b) The c_n are compatible under restriction, so they define
s(c) = (c_n)_n in lim_{->n} Sel^s(E/K_n) = Sel^s(E/K_infty) =: S^s, and s(c) is fixed by
G_infty (the image of H^1(Q, -) in H^1(K_infty, -) consists of G_infty-invariant classes).
Thus s: Sel(E/Q) -> (S^s)^{G_infty} is a homomorphism. It is injective: S^s is a subgroup of
lim_{->n} H^1(K_n, E[p^infty]) = H^1(K_infty, E[p^infty]), and the composite
Sel(E/Q) -> H^1(K_infty, E[p^infty]) is restriction, whose kernel is
H^1(G_infty, E[p^infty](K_infty)) by inflation-restriction; this is 0 by Lemma B.

(c) (S^s)^{G_infty} = ((S^s)^Delta)^{gamma = 1}, since G_infty is topologically generated by
Delta and gamma.

**Step 2 (duality and coranks).** Put M^s = e_1 X^s(E/K_infty) = X^s(E/K_infty)^Delta, a
Z_p[[X]]-module. Since S^s is a subgroup of Sel(E/K_infty) (E^s(k_n) is a subgroup of
E(k_n), so each signed local condition is contained in the classical one, and the conditions
away from p agree), X^s(E/K_infty) is a quotient of X(E/K_infty), hence finitely generated
over Lambda by [K1]; it is Lambda-torsion by [K2]. As e_1 Lambda = Z_p[[X]], M^s is a
finitely generated torsion Z_p[[X]]-module. Pontryagin duality is exact and
(e_1 S^s)^dual = e_1 (S^s)^dual (the adjoint of tau in Delta is tau^{-1}, and e_1 is fixed by
tau -> tau^{-1}), so ((S^s)^Delta)^dual = M^s, and the dual of the gamma-invariants of the
discrete module (S^s)^Delta is the coinvariants M^s/(gamma - 1)M^s = M^s/X M^s (the dual of
the kernel of an endomorphism is the cokernel of the dual endomorphism; replacing gamma by
gamma^{-1}, which happens if one uses the other convention for the Galois action on the dual,
does not change the submodule (gamma - 1)M^s, since gamma^{-1} - 1 = -gamma^{-1}(gamma - 1)
and gamma^{-1} is a unit). M^s/XM^s is finitely generated over Z_p[[X]]/(X) = Z_p.
By Step 1 there is an injection Sel(E/Q) -> ((S^s)^Delta)^{gamma=1}; dually a surjection
M^s/XM^s -> Sel(E/Q)^dual. Hence Sel(E/Q)^dual is a finitely generated Z_p-module and

  corank_{Z_p} Sel(E/Q) = rank_{Z_p} Sel(E/Q)^dual <= rank_{Z_p} (M^s / X M^s).      (1)

**Step 3 (algebra).** For a finitely generated torsion Z_p[[X]]-module M with
Char(M) = (f_M): rank_{Z_p}(M/XM) <= ord_{X=0} f_M. (This is (2) of BSD.R2.KATO, Section 3,
Step 2, with T replaced by X; the proof is repeated so that no ledger dependency is needed.)
Let phi: M -> E_M be as in [S], K = ker phi, Y = im phi, C = coker phi (K, C finite).
(a) From 0 -> K -> M -> Y -> 0 the snake lemma for multiplication by X gives an exact
sequence K/XK -> M/XM -> Y/XY -> 0 with K/XK finite, so rank M/XM = rank Y/XY.
(b) From 0 -> Y -> E_M -> C -> 0 it gives C[X] -> Y/XY -> E_M/XE_M -> C/XC -> 0 with C[X],
C/XC finite, so rank Y/XY = rank E_M/XE_M.
(c) For 0 != g in Z_p[[X]], Z_p[[X]]/(g, X) = Z_p/(g(0)) has Z_p-rank 1 if g(0) = 0 and 0
otherwise; g(0) = 0 iff X | g iff ord_{X=0} g >= 1. Hence rank Z_p[[X]]/(g,X) <=
ord_{X=0} g.
(d) E_M/XE_M = (+)_i Z_p[[X]]/(f_i^{n_i}, X), so by (c) and additivity of ord_{X=0} in the
domain Q_p[[X]], rank E_M/XE_M <= sum_i ord_{X=0} f_i^{n_i} = ord_{X=0} f_M.
Applied to M = M^s with (f^s) = Char(M^s):

  rank_{Z_p}(M^s / X M^s) <= ord_{X=0} f^s.                                            (2)

**Step 4 (non-vanishing of L_p^{+-}).** Take s = +. For every even n >= 2 there are
characters chi of G_n, trivial on Delta, of conductor p^n (characters of
G_n/Delta = G^1_{n-1}, cyclic of order p^{n-1}, of exact order p^{n-1}). By [R], applied to
the characters psi-bar = chi^{-1} (also of conductor p^n), all but finitely many of them have
L(E,psi-bar,1) != 0; since there are infinitely many even n, there is such a chi with
L(E,psi-bar,1) != 0. In [K4] the factor in front of L(E,psi-bar,1)/Omega_E is non-zero:
p^n != 0; tau(psi-bar) != 0 (it divides p^n: tau(psi) tau(psi-bar) = psi(-1) p^n, as recalled
in [kobayashi2002preprint, proof of Theorem 5.2.5]); and for even k with 1 <= k <= n-1,
Phi_k(zeta) = 0 would force zeta to be a primitive p^k-th root of unity, i.e. k = n - 1,
which is odd; so every Phi_k(zeta) != 0. Hence L_p^+(E,zeta - 1) != 0. Evaluation at
zeta - 1 (|zeta - 1|_p < 1) is a ring homomorphism Z_p[[X]] -> Q_p(zeta) sending 0 to 0, so
L_p^+(E,X) != 0. For s = -, the same argument with odd n >= 3 (then k odd <= n-1 never
equals n-1, which is even) gives L_p^-(E,X) != 0. (This is the non-vanishing asserted in
[kobayashi2002preprint, proof of Theorem 5.2.6]: "L_p^{+-}(E,eta,X) != 0 by Rohrlich's
theorem".) By the uniqueness in Section 1, the ledger's L_p^{+-}(E,T) are non-zero.

**Step 5 (Kato-Kobayashi divisibility).** By [K3] (trivial character), p^n L_p^s(E,X) =
f^s h^s with h^s in Z_p[[X]]; h^s != 0 since the left side is non-zero (Step 4) and Z_p[[X]]
is a domain. Hence, in the domain Q_p[[X]],

  ord_{X=0} L_p^s(E,X) = ord_{X=0}(p^n L_p^s(E,X)) = ord_{X=0} f^s + ord_{X=0} h^s
                       >= ord_{X=0} f^s.                                                 (3)

**Step 6 (conclusion).** By (1), (2), (3), for each s in {+,-}:

  corank_{Z_p} Sel_{p^infty}(E/Q) <= rank_{Z_p}(M^s/XM^s) <= ord_{X=0} f^s
                                   <= ord_{X=0} L_p^s(E,X) = ord_{T=0} L_p^s(E,T),

the last equality by Section 1 (T = X, and L_p^s is the ledger's signed L-function). Taking
both signs gives corank_{Z_p} Sel_{p^infty}(E/Q) <= min(ord_{T=0} L_p^+, ord_{T=0} L_p^-),
and L_p^+ != 0, L_p^- != 0 by Step 4. By Section 1 neither the non-vanishing nor the orders
depend on the choice of Neron-period normalisation (non-zero rational multiples). QED.

## 4. Remarks

- **Relation with the expected route.** The ledger suggested working with Sel^{+-}(E/Q_infty)
  and the map Sel(E/Q) -> Sel^{+-}(E/Q_infty)^Gamma. Step 1 is that argument carried out at
  the level of the trivial-character part of Kobayashi's groups over K_infty (the level at
  which [K3] is stated in the text read); the key input is the same: both signed local
  conditions at the bottom layer contain E(Q_p) tensor Q_p/Z_p (Step 1 (a)). Only the
  injectivity of the descent map is needed (no cokernel control), so the signed control
  theorem ([kobayashi2002preprint, Theorems 5.4.4, 5.4.5]; published [kobayashi2003,
  Theorems 9.2, 9.3]) is not used.
- **Consistency check.** [kobayashi2002preprint, Theorem 5.4.6] states ord_{X=0} L_p^{+-}(E,X)
  >= rank E(Q); the theorem above is the Selmer-group refinement of the same argument
  (the proof there bounds the Z_p-rank of the Delta-fixed part of X^{+-}_1 = X_1 by
  ord_{X=0} L_p^{+-}).
- **Hypotheses actually used.** a_p = 0 (automatic for p >= 5 supersingular, Lemma A), p odd,
  good reduction at p, and the image hypothesis only through Lemma B. The no-CM hypothesis
  is not used separately (it is implied by the image hypothesis: for CM curves the image of
  rho_{E,p} is contained in the normaliser of a Cartan subgroup and cannot contain
  SL_2(Z_p); this remark is not needed for the proof).

## 5. Verification status of the citations (explicit)

- **Text read:** the preprint [kobayashi2002preprint] (UTMS 2002-4, 54 pages, dated
  February 4, 2002), Chapters 1, 2, 3 and 5, from which every statement [K0]-[K4], [S] and
  the definitions of Section 1 are quoted with the preprint's numbering. The preprint's
  Theorem 1.1.4 (introduction) states the divisibility for non-CM E "for almost all prime p";
  the body statement used here, Theorem 5.3.2, gives the divisibility with a factor p^n for
  every odd p with good reduction and a_p = 0, and n = 0 under surjectivity of
  G_Q -> GL_{Z_p}(T).
- **Published version [kobayashi2003] (Invent. Math. 152 (2003), 1-36): text not read.** Its
  numbering, as reported by citing papers: Theorem 1.2 (Lambda-torsion of the dual signed
  Selmer groups over Q_cyc) and Theorem 1.3 (divisibility, non-CM, for almost all p) and
  Theorem 6.3 (non-vanishing of the zeta-element map, cokernel torsion), all quoted in
  [hamidiray2020, Section 3.1]; Theorem 9.3 is the signed control theorem and Theorem 9.2
  its local input, according to citing papers that refer to "[Kob03, Theorem 9.3]" and
  "[Kob03, Theorem 9.2]" for these statements (not used here). The published counterpart of
  the preprint's Theorem 5.3.2 (the p^n-form for a given p) could not be identified by number.
  **Open item for the citation review:** confirm in the published text the theorem number
  carrying the statement [K3] (expected in the section "Main conjecture"), and that the
  published definitions of E^{+-} (indexed by k_n = Q_p(zeta_{p^{n+1}})) give the same
  Lambda-modules X^{+-}; the proof uses from the definitions only the inclusion
  E(Q_p) in E^{+-}(k_n) (Step 1 (a)), which holds under either indexing.
- [kato2004]: used only through [kobayashi2002preprint, Theorems 5.2.1, 5.2.2], which quote
  [kato2004, Theorems 12.4, 12.5]; not re-read here.
- [pollack2003]: used only through [kobayashi2002preprint, Theorem 3.1.1] (which cites
  Pollack's Theorems 7.1 and 7.8) and the interpolation formulas of Chapter 3 there.
- [rohrlich1984]: not read; used in the form quoted by Kobayashi (see [R]).
- [silverman1986, Theorem V.1.1]: Hasse bound, as recorded in refs.bib; only a supplementary
  justification of [K0].

## Bibliography keys used

kobayashi2003, kobayashi2002preprint, hamidiray2020, kato2004, pollack2003, rohrlich1984,
silverman1986, bcdt2001 (entries kobayashi2002preprint, hamidiray2020, pollack2003,
rohrlich1984 added to bsd-research/bib/refs.bib with their verification notes).

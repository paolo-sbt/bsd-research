# BSD.R2.KATO — Selmer corank bounded by the order of the p-adic L-function (non-CM)

Method: Euler systems (Kato) with Mazur's control theorem.

## Statement

**Theorem.** Let E/Q be an elliptic curve without CM and p an odd prime of good ordinary
reduction for E such that the image of rho_{E,p}: G_Q -> Aut_{Z_p}(T_p E) = GL_2(Z_p)
contains SL_2(Z_p). Let L_p(E,T) in Lambda tensor_{Z_p} Q_p be the Mazur-Swinnerton-Dyer
p-adic L-function (normalisation in Section 1). Then

  corank_{Z_p} Sel_{p^infty}(E/Q) <= ord_{T=0} L_p(E,T),

with the convention ord_{T=0}(0) = +infinity.

(The no-CM hypothesis is not used beyond the fact that it is implied by, and is the setting
of, the image hypothesis; the image hypothesis itself is used only through the cited theorem
[C1], and the proof below uses the weakest form of [C1], the divisibility in
Lambda tensor Q_p, which by [kim2024guide, Theorem 2.9] and [greenberg1999, p. 10] holds even
without the image hypothesis.)

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular. Used only so that L(E,chi,s) and the
  Mazur-Swinnerton-Dyer power series of Section 1 exist.
- No other ledger step is used. No computation is used.

## 1. Notation and conventions

- Q_infty: the cyclotomic Z_p-extension of Q, Q_n its layer of degree p^n,
  Gamma = Gal(Q_infty/Q) = Z_p, gamma a fixed topological generator,
  Lambda = Z_p[[Gamma]], identified with Z_p[[T]] by gamma -> 1+T
  (as in [greenberg1999, Section 1] and [kim2024guide, Section 1.4.1]).
- K = Q(mu_{p^infty}), G = Gal(K/Q) = Z_p^x = Delta x Gamma', Delta = Gal(K/Q_infty) of
  order p-1, Gamma' = Gal(K/Q(mu_p)) mapping isomorphically onto Gamma by restriction.
  Lambda_G = Z_p[[G]].
- For a (possibly infinite) algebraic extension L/Q, Sel_{p^infty}(E/L) is the classical
  p^infty-Selmer group, the kernel of H^1(L, E[p^infty]) -> prod_w H^1(L_w, E)[p^infty]
  (direct limit over finite subextensions for L infinite), as in [greenberg1999, Section 1].
  X = X_E(Q_infty) = Hom(Sel_{p^infty}(E/Q_infty), Q_p/Z_p), a Lambda-module.
  Finite generation of X over Lambda holds for every p [greenberg1999, p. 5, the paragraph
  after Conjecture 1.3]; X_E(Q) = Hom(Sel_{p^infty}(E/Q), Q_p/Z_p) is finitely generated over
  Z_p (same paragraph), so corank_{Z_p} Sel_{p^infty}(E/Q) := rank_{Z_p} X_E(Q) is finite.
- For a finitely generated torsion Lambda-module M, char_Lambda(M) = (f_M) with
  f_M = p^{mu} prod_i f_i^{a_i} read off from a pseudo-isomorphism
  M ~ (+)_j Lambda/(p^{m_j}) (+) (+)_i Lambda/(f_i^{a_i}) (structure theorem, in the form
  stated in [greenberg1999, p. 8]; f_i irreducible, not associate to p).
- ord_{T=0}: for 0 != F in Q_p[[T]], ord_{T=0} F is the largest k with T^k | F in
  Q_p[[T]]. Lambda tensor Q_p = Lambda[1/p] is a subring of Q_p[[T]]; Q_p[[T]] is an integral
  domain, so ord_{T=0}(FG) = ord_{T=0} F + ord_{T=0} G and ord_{T=0}(p^k) = 0.
- **The Mazur-Swinnerton-Dyer p-adic L-function.** Let alpha in Z_p^x be the unit root of
  X^2 - a_p X + p (it exists since p is ordinary, p does not divide a_p) and Omega_E the real
  (Neron) period. L_p(E,T) = f_E^anal(T) is the element of Lambda tensor Q_p satisfying
  [greenberg1999, Conjecture 1.13 (i),(ii) and the paragraph following it, pp. 9-10]:
  (i) f(0) = (1 - alpha^{-1})^2 L(E,1)/Omega_E;
  (ii) for every finite-order character chi of Gamma of conductor p^n > 1, with
  chi(gamma) = zeta, f(zeta - 1) equals the value prescribed in [greenberg1999,
  Conjecture 1.13 (ii)]: L(E,chi,1)/Omega_E multiplied by a fixed non-zero factor built
  from alpha^{-n} and the Gauss sum tau(chi) (the exact placement of these factors is as in
  loc. cit.; only the fact that the values are prescribed and are proportional to
  1/Omega_E is used below).
  Its existence is due to Mazur and Swinnerton-Dyer (and Mazur-Tate-Teitelbaum), as stated in
  [greenberg1999, p. 10]; it lies in Lambda tensor Q_p (loc. cit.: p^t f_E^anal in Lambda for
  some t >= 0). **Uniqueness:** two elements A, B of Lambda tensor Q_p with
  A(zeta-1) = B(zeta-1) for infinitely many p-power roots of unity zeta are equal, since
  p^s(A - B) in Z_p[[T]] for some s and a non-zero element of Z_p[[T]] has only finitely many
  zeros in the open unit disc of C_p (Weierstrass preparation: it is p^mu P(T) U(T), P a
  distinguished polynomial, U a unit). Hence L_p(E,T) is well defined by (ii) alone, and any
  other normalisation that interpolates the same values with the period replaced by c Omega_E
  (c in Q^x) equals c^{-1} L_p(E,T). In particular ord_{T=0} L_p(E,T) does not depend on
  such a normalisation (the p-adic L-function L_p(E) of [kim2024guide, Section 2.1.7], built
  from the modular elements theta^alpha with Neron periods, is of this kind).
- **Independence of the generator gamma.** If gamma' = gamma^u with u in Z_p^x and
  1 + T' = gamma', then T' = (1+T)^u - 1 = T (u + sum_{k>=2} binom(u,k) T^{k-1}) and the
  second factor is a unit of Lambda (constant term u in Z_p^x). Hence ord_{T'=0} = ord_{T=0}
  on Lambda tensor Q_p.

## 2. Cited results

**[C1] (Kato) [kato2004, Theorem 17.4].** Let E/Q be an elliptic curve and p an odd prime of
good ordinary reduction. Then X = Sel_{p^infty}(E/Q_infty)^dual is a finitely generated
torsion Lambda-module, and char_Lambda(X) contains L_p(E,T) in Lambda tensor Q_p, i.e.
L_p(E,T) in char_Lambda(X) tensor Q_p; if moreover the image of rho_{E,p} contains
SL_2(Z_p), then L_p(E,T) in char_Lambda(X) in Lambda.

Wording and hypotheses as stated in the sources read (see Section 5 for the verification
status of the primary text):
- [kim2024guide, Theorem 1.13] (cited there as [Kat04, Thm. 17.4], Section 1.4.3): for E/Q,
  p odd of good ordinary reduction (Section 1.4.1), if the image of rho contains a conjugate
  of SL_2(Z_p), then Sel(Q_infty, E[p^infty]) is Lambda-cotorsion and
  (L_p(E)) is contained in char_Lambda(Sel(Q_infty, E[p^infty])^dual).
- [kim2024guide, Theorem 2.9] and the proof of [kim2024guide, Theorem 2.6] (citing
  [Kat04, Thms. 12.4 and 17.4]): without the image assumption the same divisibility holds as
  ideals of Lambda tensor Q_p.
- [greenberg1999, p. 10]: for E/Q modular with good ordinary reduction at p, "the
  characteristic ideal at least contains p^m f_E^anal(T) for some m >= 0" (Kato), and
  [greenberg1999, Theorem 1.5] (Kato-Rohrlich): Sel_E(Q_infty)_p is Lambda-cotorsion.
- [wuthrich2014, Section 5]: if the reduction is good ordinary, [Kato, Theorem 17.4] shows
  that X(E) is Lambda-torsion (formulated there over Lambda_G = Z_p[[Gal(Q(mu_{p^infty})/Q)]]).

Only the following consequence of [C1] is used: **X is a finitely generated torsion
Lambda-module and there are m >= 0 and h in Lambda with p^m L_p(E,T) = f_X h**, where
(f_X) = char_Lambda(X). (From "L_p in char(X) tensor Q_p": L_p = f_X h'/p^k with h' in
Lambda; take m = k, h = h'.) This consequence holds in each of the formulations above;
the formulation over Lambda_G is reduced to it in Lemma D.

**[C2] (Mazur's control theorem) [greenberg1999, Theorem 1.2]; original [mazur1972].**
Assume that E has good, ordinary reduction at all primes of F lying over p, F_infty the
cyclotomic Z_p-extension of F. Then the natural maps
Sel_E(F_n)_p -> Sel_E(F_infty)_p^{Gamma_n} have finite kernel and cokernel, of bounded order
as n varies (maps induced by restriction H^1(F_n, E[p^infty]) -> H^1(F_infty, E[p^infty])).
Used with F = Q, n = 0: Sel_{p^infty}(E/Q) -> Sel_{p^infty}(E/Q_infty)^Gamma has finite
kernel and cokernel. (Text read in the author version; hypotheses: only good ordinary
reduction at p, no condition on p being odd.)

**[C3] (Structure theorem)** as recalled in [greenberg1999, p. 8]: a finitely generated
torsion Lambda-module M is pseudo-isomorphic (homomorphism with finite kernel and cokernel)
to E_M = (+)_j Lambda/(p^{m_j}) (+) (+)_i Lambda/(f_i^{a_i}) with f_i irreducible, not
associate to p, and char_Lambda(M) = (prod_j p^{m_j} prod_i f_i^{a_i}).

## 3. Proof

**Step 1 (control).** By [C2] with F = Q, n = 0, the restriction
s: Sel_{p^infty}(E/Q) -> Sel_{p^infty}(E/Q_infty)^Gamma has finite kernel and cokernel.
Pontryagin duality is exact and turns Gamma-invariants of the discrete module
S = Sel_{p^infty}(E/Q_infty) into Gamma-coinvariants of X: (S^Gamma)^dual = X/(gamma-1)X =
X/TX (S^Gamma = S[gamma - 1], and the dual of the kernel of gamma - 1 is the cokernel of the
dual endomorphism; replacing gamma by gamma^{-1} does not change the submodule TX, as
gamma^{-1} - 1 = -gamma^{-1}(gamma - 1) and gamma^{-1} is a unit). Hence the dual map
X/TX -> X_E(Q) has finite kernel and cokernel, both modules are finitely generated over Z_p,
and

  corank_{Z_p} Sel_{p^infty}(E/Q) = rank_{Z_p} X_E(Q) = rank_{Z_p} (X/TX).      (1)

(Same identity: [greenberg1999, p. 9, first paragraph].)

**Step 2 (algebra: rank_{Z_p}(M/TM) <= ord_{T=0} f_M).** Let M be a finitely generated
torsion Lambda-module, char(M) = (f_M), and phi: M -> E_M a pseudo-isomorphism as in [C3].
Write K = ker phi, Y = im phi, C = coker phi (K and C finite).

(a) From 0 -> K -> M -> Y -> 0, the snake lemma for multiplication by T gives an exact
sequence K/TK -> M/TM -> Y/TY -> 0; K/TK is finite, so rank_{Z_p} M/TM = rank_{Z_p} Y/TY.

(b) From 0 -> Y -> E_M -> C -> 0, the snake lemma gives C[T] -> Y/TY -> E_M/TE_M -> C/TC -> 0
exact; C[T] and C/TC are finite, so rank_{Z_p} Y/TY = rank_{Z_p} E_M/TE_M.

(c) For g in Lambda, Lambda/(g) tensor Lambda/(T) = Lambda/(g,T) = Z_p/(g(0)) (since
Lambda/(T) = Z_p via T -> 0). This has Z_p-rank 1 if g(0) = 0 and rank 0 if g(0) != 0.
g(0) = 0 iff T | g in Lambda (division by T in Z_p[[T]]), iff ord_{T=0} g >= 1. Hence
rank_{Z_p} Lambda/(g,T) <= ord_{T=0} g for every g != 0 (if T | g the left side is 1 <= ord;
otherwise it is 0).

(d) E_M/TE_M is the direct sum of the Lambda/(g, T) for g running over the p^{m_j} and the
f_i^{a_i}. By (c), rank_{Z_p} E_M/TE_M <= sum_j ord_{T=0} p^{m_j} + sum_i ord_{T=0} f_i^{a_i}
= ord_{T=0}(prod_j p^{m_j} prod_i f_i^{a_i}) = ord_{T=0} f_M (additivity of ord in the domain
Q_p[[T]]; ord_{T=0} p^{m} = 0, so the mu-part contributes nothing).

From (a), (b), (d): rank_{Z_p}(M/TM) <= ord_{T=0} f_M.                         (2)

(Remark: (2) also gives rank_{Z_p}(M/TM) <= lambda(M) = deg of the distinguished polynomial
of f_M, since ord_{T=0} f_M <= lambda(f_M); this is the mu/lambda bookkeeping: p-power
factors of f_M never contribute to ord_{T=0}.)

**Step 3 (Kato).** If L_p(E,T) = 0 the theorem holds trivially (right side +infinity).
Assume L_p(E,T) != 0. By [C1] (consequence stated in Section 2), X is finitely generated
torsion over Lambda, and p^m L_p(E,T) = f_X h with h in Lambda; h != 0 because the left side
is non-zero. In the domain Q_p[[T]]:

  ord_{T=0} L_p(E,T) = ord_{T=0}(p^m L_p(E,T)) = ord_{T=0} f_X + ord_{T=0} h >= ord_{T=0} f_X.  (3)

**Step 4 (conclusion).** By (1), (2) with M = X, and (3):

  corank_{Z_p} Sel_{p^infty}(E/Q) = rank_{Z_p}(X/TX) <= ord_{T=0} f_X <= ord_{T=0} L_p(E,T).

By Section 1 the right side does not depend on the choice of gamma nor on the choice of
period normalisation (non-zero rational multiple of Omega_E). QED.

## 4. Supplementary lemmas (robustness of the citation)

**Lemma D (from K = Q(mu_{p^infty}) to Q_infty).** Suppose [C1] is formulated over
Lambda_G: X_G = Sel_{p^infty}(E/K)^dual is a finitely generated torsion Lambda_G-module and
L_{p,G} in char_{Lambda_G}(X_G) tensor Q_p, where L_{p,G} in Lambda_G tensor Q_p is the
p-adic L-function on G = Z_p^x and char over Lambda_G is taken componentwise (below). Then the
consequence of Section 2 holds over Lambda for X and for L_p(E,T) = pi(L_{p,G}), where
pi: Lambda_G -> Lambda is induced by G -> G/Delta = Gamma.

Proof. Since |Delta| = p-1 is a unit in Z_p and the characters eta of Delta take values in
mu_{p-1} subset Z_p^x, the idempotents e_eta = (1/(p-1)) sum_{delta} eta(delta)^{-1} delta lie
in Z_p[Delta] and Lambda_G = prod_eta e_eta Lambda_G with e_eta Lambda_G = Lambda (via
Gamma' = Gamma). Every Lambda_G-module splits as M = (+)_eta e_eta M, and
char_{Lambda_G}(M) = prod_eta char_Lambda(e_eta M) e_eta (this is the definition of the
characteristic ideal over the product ring). Moreover pi(e_eta) = 1 if eta = 1 and 0
otherwise, so pi restricted to e_1 Lambda_G is the identification e_1 Lambda_G = Lambda and
pi(L_{p,G}) = e_1 L_{p,G}. Projecting the divisibility to the e_1-component gives
e_1 L_{p,G} in char_Lambda(e_1 X_G) tensor Q_p, and e_1 X_G is Lambda-torsion.
It remains to identify e_1 X_G = (X_G)_Delta with X. Duality gives
(X_G)_Delta = (Sel_{p^infty}(E/K)^Delta)^dual. For each n let K_n = Q(mu_{p^{n+1}}), so
Gal(K_n/Q_n) = Delta. Inflation-restriction gives
0 -> H^1(Delta, E[p^infty](K_n)) -> H^1(Q_n, E[p^infty]) -> H^1(K_n, E[p^infty])^Delta ->
H^2(Delta, E[p^infty](K_n)); the outer terms are p-primary and killed by p-1, hence zero, so
restriction is an isomorphism H^1(Q_n, E[p^infty]) = H^1(K_n, E[p^infty])^Delta. Locally, for
a place w of Q_n and w' | w of K_n, the kernel of H^1(Q_{n,w}, E) -> H^1(K_{n,w'}, E) is
H^1(Gal(K_{n,w'}/Q_{n,w}), E(K_{n,w'})), killed by the order d of that group, d | p-1;
on the p-primary part it is therefore zero. Hence a class of H^1(Q_n, E[p^infty]) lies in
Sel_{p^infty}(E/Q_n) iff its restriction lies in Sel_{p^infty}(E/K_n), and
Sel_{p^infty}(E/Q_n) = Sel_{p^infty}(E/K_n)^Delta. Taking direct limits over n (exact, and
commuting with Delta-invariants as Delta is finite) gives
Sel_{p^infty}(E/Q_infty) = Sel_{p^infty}(E/K)^Delta, so e_1 X_G = X as Lambda-modules.
Finally pi(L_{p,G}) interpolates, at characters of G trivial on Delta (i.e. characters of
Gamma), the values (i),(ii) of Section 1, so by the uniqueness statement of Section 1 it is a
non-zero rational multiple of L_p(E,T) for the corresponding period normalisation. QED.

**Lemma I (image hypothesis).** For E/Q, the image of rho_{E,p} contains SL_2(Z_p) iff
rho_{E,p} is surjective onto GL_2(Z_p). Proof: det rho_{E,p} is the p-adic cyclotomic
character, which is surjective onto Z_p^x (Gal(Q(mu_{p^infty})/Q) = Z_p^x). If H = im rho
contains SL_2(Z_p) and g in GL_2(Z_p), pick h in H with det h = det g; then g h^{-1} in
SL_2(Z_p) subset H, so g in H. The converse is clear. QED.
So the hypothesis of the theorem matches both "image contains (a conjugate of) SL_2(Z_p)"
[kim2024guide, Theorem 1.13] and "the representation on the Tate module is surjective"
[wuthrich2014, Introduction, after Theorem 3].

**Remark T (no exceptional zero at good ordinary p).** alpha != 1: if alpha = 1 then
1 - a_p + p = 0, so a_p = p + 1 > 2 sqrt(p), contradicting the Hasse bound. Hence the
interpolation factor (1 - alpha^{-1})^2 in (i) is non-zero, L_p(E,T) has no trivial zero,
and the inequality needs no shift by an exceptional-zero term. (This remark is not used in
the proof; it records the trivial-zero bookkeeping requested for this leaf: at a split
multiplicative prime the analogous statement would need the correction of Mazur-Tate-
Teitelbaum, but such primes are excluded by the good reduction hypothesis.)

## 5. Verification status of the citations (explicit)

- [C2] greenberg1999, Theorem 1.2: wording and hypotheses read in the author version
  (arXiv math/9809206 v1), quoted above. The definition of f_E^anal (Conjecture 1.13 and
  pp. 9-10) and the identity corank = rank X/TX (p. 9) were read in the same text.
- [C1] kato2004, Theorem 17.4: the primary text of the article (Numdam scan
  AST_2004__295__117_0, Section 17 "The main conjecture, II", starting p. 272 by the table
  of contents) could not be read in this session (the full scan exceeds the retrieval size
  limit). What was read from the primary text: the front matter (abstract and table of
  contents, from the publisher's sample of the article), which confirms that Section 16 is
  "The p-adic zeta function" (p. 268), Section 17 is "The main conjecture, II" (p. 272), and
  that the article proves "a divisibility statement towards Iwasawa's main conjecture".
  The theorem number 17.4, its hypotheses (p odd, good ordinary reduction, image condition
  only for the integral statement) and its conclusion were checked in three independent
  texts that cite it: [kim2024guide, Theorems 1.13, 2.6, 2.9 and Section 1.4.3],
  [wuthrich2014, Section 5 and Introduction], [greenberg1999, p. 10 and Theorem 1.5].
  The proof uses only the weakest common form (torsion plus divisibility in
  Lambda tensor Q_p), and our hypotheses (p odd, good ordinary, image containing SL_2(Z_p),
  equivalently surjective by Lemma I) contain every hypothesis appearing in any of these
  formulations; Lemma D covers the formulation over Q(mu_{p^infty}).
  **Open item for the citation review:** confirm in the primary text of kato2004 that
  Theorem 17.4 is the statement used (number and hypotheses). No mathematical step of the
  deduction depends on anything beyond [C1] as stated.

## Bibliography keys used

kato2004, greenberg1999, mazur1972, kim2024guide, wuthrich2014, bcdt2001
(entries for greenberg1999, mazur1972, kim2024guide, wuthrich2014 added to
bsd-research/bib/refs.bib with their verification notes).

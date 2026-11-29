# BSD.R2.RUBINUB — Selmer corank bounded by the order of the p-adic L-function (CM)

Method: Iwasawa main conjectures (Rubin) with the control theorem.

## Statement

**Theorem.** Let E/Q be an elliptic curve with complex multiplication by the ring of integers
O_K of an imaginary quadratic field K, and let p >= 5 be a prime of good ordinary reduction
for E (so p splits in K, and p does not divide w_K = #O_K^x, since w_K is 2, 4 or 6). Let
L_p(E,T) in Lambda tensor_{Z_p} Q_p be the cyclotomic (Mazur-Swinnerton-Dyer) p-adic
L-function of E (normalisation in Section 1). Then

  corank_{Z_p} Sel_{p^infty}(E/Q) <= ord_{T=0} L_p(E,T),

with the convention ord_{T=0}(0) = +infinity. In fact the proof gives the stronger statement
corank_{Z_p} Sel_{p^infty}(E/Q) <= ord_{T=0} f_X = ord_{T=0} L_p(E,T), where (f_X) is the
characteristic ideal of the Pontryagin dual of Sel_{p^infty}(E/Q_infty).

## Hypotheses and dependencies

- BSD.R01.FORM.RUBIN3 (cited leaf, "rubin1991: Theorem 4.1 and Theorem 11.1(i)"; status
  when this draft was written: SUBMITTED, citation review pending). Only its part (a) is
  used: rubin1991 Theorem 4.1(i), the one- and two-variable main conjectures for p split in
  K. It enters through the proof of rubin1991 Theorem 12.3 (via Theorems 12.1 and 12.2 of
  Section 12), which is the load-bearing citation [C1] below and is cited directly. Parts
  (b) and (c) of BSD.R01.FORM.RUBIN3 are not used.
- BSD.MOD (PROVEN; bcdt2001): E is modular. Used only so that L(E,chi,s) and the
  Mazur-Swinnerton-Dyer power series exist (for CM curves this is classical, but the
  ledger step is the reference used).
- No computation is used.

## 1. Notation and conventions

- Q_infty: the cyclotomic Z_p-extension of Q, Gamma = Gal(Q_infty/Q) = Z_p, gamma a fixed
  topological generator, Lambda = Z_p[[Gamma]] identified with Z_p[[T]] by gamma -> 1 + T
  [greenberg1999, Section 1].
- Sel_{p^infty}(E/L) is the classical p^infty-Selmer group, the kernel of
  H^1(L, E[p^infty]) -> prod_w H^1(L_w, E)[p^infty] (direct limit over finite
  subextensions when L is infinite), as in [greenberg1999, Section 1], where it is written
  Sel_E(L)_p. X = X_E(Q_infty) = Hom(Sel_{p^infty}(E/Q_infty), Q_p/Z_p), a finitely
  generated Lambda-module [greenberg1999, p. 5, paragraph after Conjecture 1.3];
  X_E(Q) = Hom(Sel_{p^infty}(E/Q), Q_p/Z_p) is finitely generated over Z_p, and
  corank_{Z_p} Sel_{p^infty}(E/Q) := rank_{Z_p} X_E(Q).
- For a finitely generated torsion Lambda-module M, char_Lambda(M) = (f_M), with
  f_M = prod_j p^{m_j} prod_i f_i^{a_i} read off from a pseudo-isomorphism
  M -> E_M = (+)_j Lambda/(p^{m_j}) (+) (+)_i Lambda/(f_i^{a_i}) (finite kernel and
  cokernel; f_i irreducible, not associate to p) [greenberg1999, p. 8]. f_M is determined up
  to a unit of Lambda.
- ord_{T=0}: for 0 != F in Q_p[[T]], ord_{T=0} F is the largest k with T^k | F in Q_p[[T]].
  Lambda tensor Q_p = Lambda[1/p] is a subring of the integral domain Q_p[[T]], so
  ord_{T=0}(FG) = ord_{T=0} F + ord_{T=0} G and ord_{T=0}(c) = 0 for c in Q_p^x; in
  particular ord_{T=0} is unchanged under multiplication by units of Lambda[1/p].
- **The Mazur-Swinnerton-Dyer p-adic L-function.** Let alpha_p in Z_p^x be the unit root of
  X^2 - a_p X + p (p ordinary) and beta_p = p/alpha_p; Omega_E is the real period.
  L_p(E,T) := f_E^anal(T) is the element of Lambda tensor Q_p with the interpolation
  properties of [greenberg1999, Conjecture 1.13 (i),(ii)]:
  (i) f(0) = (1 - beta_p p^{-1})^2 L(E/Q,1)/Omega_E;
  (ii) for every finite-order character chi of Gamma of conductor p^n > 1, the value
  f(chi(gamma) - 1) is the one prescribed in loc. cit., built from beta_p^n, the Gauss sum
  tau(chi) and L(E/Q, chi, 1)/Omega_E (the exact placement of these factors is as in
  loc. cit.; only the facts that these values are prescribed and are proportional to
  1/Omega_E are used below).
  Its existence is due to Mazur and Swinnerton-Dyer [greenberg1999, p. 10], and
  p^t f_E^anal in Lambda for some t >= 0 (loc. cit.).
- **Uniqueness.** If A, B in Lambda tensor Q_p satisfy A(zeta - 1) = B(zeta - 1) for
  infinitely many p-power roots of unity zeta, then A = B: p^s(A - B) lies in Z_p[[T]] for
  some s, and a non-zero element of Z_p[[T]] has only finitely many zeros in the open unit
  disc of C_p (Weierstrass preparation: it is p^mu P(T) U(T), P a distinguished polynomial,
  U a unit). Hence an element of Lambda tensor Q_p is determined by property (ii), and a
  normalisation using the period c Omega_E (c in Q^x) instead of Omega_E gives
  c^{-1} L_p(E,T). So ord_{T=0} L_p(E,T) does not depend on such a choice.
- **Independence of gamma.** If gamma' = gamma^u (u in Z_p^x) and 1 + T' = gamma', then
  T' = (1 + T)^u - 1 = T (u + sum_{k>=2} binom(u,k) T^{k-1}), and the second factor is a unit
  of Lambda. Hence ord_{T'=0} = ord_{T=0}.

## 2. Cited results

**[C1] (Rubin: the cyclotomic main conjecture for CM curves at ordinary primes)
[rubin1991, Theorem 12.3, p. 67].** Wording (as read in the primary text at the citation
review of the previous version of this draft,
bsd-research-ops/ledger/reviews/BSD.R2.RUBINUB.verify-proofs.md, Section 1): "Suppose E is
defined over Q, E has complex multiplication, and p > 2 is a prime where E has good,
ordinary reduction. Then with notation as above, viewing S_infty as a module over
Lambda_{Q_infty} = Z_p[[Gal(Q_infty/Q)]], we have char(S_infty^dual) = L_MSD Lambda_{Q_infty}."
Here (rubin1991, p. 66) S_infty is the Selmer group of E over Q_infty relative to powers of
p, i.e. Sel_{p^infty}(E/Q_infty) of Section 1, so S_infty^dual = X; and (p. 67) L_MSD in
Z_p[[Gal(Q_infty/Q)]] is the p-adic L-function constructed by Mazur and Swinnerton-Dyer.
On p. 66 rubin1991 also records that S_infty^dual is a torsion Lambda_{Q_infty}-module,
quoting Rubin's earlier work ([25] of rubin1991, Theorem 4.4, which uses Rohrlich's
non-vanishing theorem).

Hypotheses of [C1], each with where it holds here:

| hypothesis (rubin1991) | where in rubin1991 | holds here because |
|---|---|---|
| E defined over Q, with complex multiplication | Thm 12.3 | statement: E/Q with CM by O_K |
| p > 2 | Thm 12.3 | p >= 5 |
| E has good ordinary reduction at p | Thm 12.3 | statement |
| p splits in K, p = P P* | Section 12 set-up, p. 66 | stated in the leaf (good ordinary reduction of a CM curve at p forces p split) |
| p does not divide #mu(H), H the Hilbert class field of K | Section 1, p. 27; Section 4, p. 36 | E/Q has CM by O_K, so h_K = 1 and H = K; #mu(K) = w_K is 2, 4 or 6; p >= 5 |
| p does not divide [K_0 : K], K_0 = K(E_P) | Section 4, p. 36; Section 12, p. 66 | [K_0 : K] divides #(O_K/P)^x = p - 1 |
| E has CM by the full ring O_K; P does not divide #(O_K^x) | Section 11, pp. 58-59 | statement; #(O_K^x) = w_K, prime to p >= 5 |

No exclusion of p = 5, of anomalous primes or of any residual condition appears among the
hypotheses (review cited above, Section 1). The conclusion used below is weaker than
Theorem 12.3.

**Relation to BSD.R01.FORM.RUBIN3.** Inside rubin1991 the proof of Theorem 12.3 descends
from K to Q as follows (pp. 66-67, as recorded in the review cited above): Theorem 12.1
identifies S_infty with Hom(X_infty, E_{P^infty})^{Gal(K_infty/K Q_infty)} (here X_infty
is Rubin's Galois group over K_infty of Theorem 4.1, not the module X of Section 1); Theorem 12.2
gives char(S_infty^dual) = iota(char(U_infty^chi / C_infty^chi)) Lambda_{K Q_infty} from
Theorem 4.1(i) (two-variable part), via Lemma 6.2(ii) and Theorem 5.3(v); finally the
cyclotomic restriction of the twisted two-variable L-function is identified with L_MSD
(p. 67, with references to de Shalit, Sections II.4 and II.6, and Katz, Theorem 9.5.25).
The input Theorem 4.1(i) is part (a) of BSD.R01.FORM.RUBIN3, and its hypotheses are met in
Section 12: p splits in K; K_0 = K(E_P) is an abelian extension of K containing H = K; p
does not divide [K_0 : K] (table above); K_infty, the Z_p^2-extension of K_0 abelian over
K, is a Z_p^2-extension of K_0 abelian over K. Theorems 12.1, 12.2, 12.3 and the
identification with L_MSD are not part of the wording of BSD.R01.FORM.RUBIN3; they are
covered by citing Theorem 12.3 directly. Precision note (from the review): the
identification of the cyclotomic restriction with L_MSD is asserted on p. 67 with
references, not proved in detail in rubin1991; it is part of the cited Theorem 12.3.

Corroborating secondary statements (not load-bearing):
- [greenberg1999, p. 9, paragraph after Conjecture 1.13]: "For p > 2, conjecture 1.13 has
  been proven by Rubin when E has complex multiplication. (See [Ru2].)", with
  [Ru2] = rubin1991; pp. 9-10 identify the power series of Conjecture 1.13 with the
  Mazur-Swinnerton-Dyer power series f_E^anal(T).
- [pollackrubin2004, Introduction]: the main conjecture over Q_infty, with the
  Mazur-Swinnerton-Dyer p-adic L-function in the ordinary case, was proved by Rubin for CM
  curves, citing rubin1991.
- [agboolahoward2006, Theorem 2.4.7 (Rubin), arXiv v4 numbering]: the two-variable form over
  the Z_p^2-extension of K, for K of class number one and p > 3 split good ordinary.

Only the following consequence of [C1] is used: **X is a finitely generated torsion
Lambda-module and f_X Lambda[1/p] = f_E^anal Lambda[1/p]**, where (f_X) = char_Lambda(X).
(From [C1]: X is torsion (rubin1991, p. 66, as above) and f_X = u L_MSD with u a unit of
Lambda, since both generate char_Lambda(X). L_MSD and f_E^anal are both the
Mazur-Swinnerton-Dyer p-adic L-function, so they differ at most by the choice of period
normalisation, a factor c in Q_p^x (Section 1, Uniqueness); hence the ideals agree in
Lambda[1/p]. As in the accepted review, this factor does not affect ord_{T=0}. Even the weakest reading of [C1], equality of
the two ideals after inverting p, or the divisibility f_X | f_E^anal in Lambda[1/p], gives
the inequality of Step 3.)

Hypotheses check: see the table above. E/Q has CM by O_K, p >= 5 is a prime of good
ordinary reduction, hence split in K; p does not divide w_K (also automatic for p >= 5).
Every hypothesis of rubin1991 Theorem 12.3, of the standing hypotheses of rubin1991, and of
part (a) of BSD.R01.FORM.RUBIN3 holds.

**[C2] (Mazur's control theorem) [greenberg1999, Theorem 1.2]; original [mazur1972].**
Assume E has good, ordinary reduction at all primes of F lying over p, F_infty the
cyclotomic Z_p-extension of F. Then the natural maps
Sel_E(F_n)_p -> Sel_E(F_infty)_p^{Gamma_n} have finite kernel and cokernel, of bounded
order as n varies. Used with F = Q, n = 0. (Same citation and wording as in the PROVEN step
BSD.R2.KATO, reviewed there.)

**[C3] (Structure theorem)** [greenberg1999, p. 8], as in Section 1.

## 3. Proof

**Step 1 (control).** By [C2] with F = Q and n = 0, restriction
s: Sel_{p^infty}(E/Q) -> Sel_{p^infty}(E/Q_infty)^Gamma has finite kernel and cokernel.
Write S = Sel_{p^infty}(E/Q_infty). Pontryagin duality is exact, and the dual of
S^Gamma = S[gamma - 1] (kernel of gamma - 1 on S) is the cokernel of the dual endomorphism,
X/(gamma - 1)X = X/TX (replacing gamma by gamma^{-1} does not change the submodule TX,
since gamma^{-1} - 1 = -gamma^{-1}(gamma - 1) with gamma^{-1} a unit). Hence the dual map
X/TX -> X_E(Q) has finite kernel and cokernel, both sides are finitely generated over Z_p,
and

  corank_{Z_p} Sel_{p^infty}(E/Q) = rank_{Z_p} X_E(Q) = rank_{Z_p}(X/TX).      (1)

(Identity also stated in [greenberg1999, p. 9].)

**Step 2 (algebra: rank_{Z_p}(M/TM) <= ord_{T=0} f_M for M finitely generated torsion).**
Let phi: M -> E_M be a pseudo-isomorphism as in [C3], K = ker phi, Y = im phi,
C = coker phi (K and C finite).

(a) From 0 -> K -> M -> Y -> 0, the snake lemma for multiplication by T gives an exact
sequence K/TK -> M/TM -> Y/TY -> 0 with K/TK finite; so rank_{Z_p} M/TM = rank_{Z_p} Y/TY.

(b) From 0 -> Y -> E_M -> C -> 0, the snake lemma gives an exact sequence
C[T] -> Y/TY -> E_M/TE_M -> C/TC -> 0 with C[T], C/TC finite; so
rank_{Z_p} Y/TY = rank_{Z_p} E_M/TE_M.

(c) For 0 != g in Lambda, Lambda/(g) tensor_Lambda Lambda/(T) = Lambda/(g, T) = Z_p/(g(0)),
since Lambda/(T) = Z_p via T -> 0. This has Z_p-rank 1 if g(0) = 0 and rank 0 otherwise.
g(0) = 0 iff T | g in Lambda (division by T in Z_p[[T]]) iff ord_{T=0} g >= 1. Hence
rank_{Z_p} Lambda/(g, T) <= ord_{T=0} g.

(d) E_M/TE_M is the direct sum of the Lambda/(g, T) for g running over the p^{m_j} and the
f_i^{a_i}. By (c) and additivity of ord_{T=0} in the domain Q_p[[T]] (with
ord_{T=0} p^m = 0):
rank_{Z_p} E_M/TE_M <= sum_j ord_{T=0} p^{m_j} + sum_i ord_{T=0} f_i^{a_i} = ord_{T=0} f_M.

From (a), (b), (d):  rank_{Z_p}(M/TM) <= ord_{T=0} f_M.                          (2)

**Step 3 (Rubin).** By [C1], X is a finitely generated torsion Lambda-module and
f_X Lambda[1/p] = f_E^anal Lambda[1/p] = L_p(E,T) Lambda[1/p]. If L_p(E,T) = 0 the theorem
holds by convention (this case does not occur, by Rohrlich's non-vanishing as recalled in
[greenberg1999, p. 10], but this is not needed). Otherwise L_p(E,T) = v f_X with v a unit of
Lambda[1/p], and in the domain Q_p[[T]]

  ord_{T=0} L_p(E,T) = ord_{T=0} f_X + ord_{T=0} v = ord_{T=0} f_X,                (3)

because a unit v of Lambda[1/p] is p^k times a unit of Lambda (k in Z), and a unit of
Lambda = Z_p[[T]] has unit constant term, so ord_{T=0} v = 0. (Under the weakest reading of
[C1], p^m L_p(E,T) = f_X h with h in Lambda, h != 0, (3) becomes
ord_{T=0} L_p(E,T) = ord_{T=0} f_X + ord_{T=0} h >= ord_{T=0} f_X, which suffices.)

**Step 4 (conclusion).** By (1), (2) with M = X, and (3):

  corank_{Z_p} Sel_{p^infty}(E/Q) = rank_{Z_p}(X/TX) <= ord_{T=0} f_X = ord_{T=0} L_p(E,T).

By Section 1, the right side does not depend on the choice of gamma nor on the choice of
period normalisation (non-zero rational multiple of Omega_E). QED.

## 4. Remarks

- **No exceptional zero.** alpha_p != 1, since otherwise a_p = p + 1 > 2 sqrt(p),
  contradicting the Hasse bound; so the factor in (i) is non-zero. Not used.
- **Relation with the earlier partial notes**
  (bsd-research-ops/ledger/aux/BSD.R2.RUBINUB/notes-n-bsd-r2-rubinub-14949e.md). Lemma A
  there is Step 2 here. Lemma B there (finite kernel of restriction, proved directly from
  the CM structure) is superseded by [C2], which gives finite kernel and cokernel. The gap
  listed there, the divisibility char(X) | L_p(E,T), is now supplied by [C1] =
  rubin1991 Theorem 12.3, in the Mazur-Swinnerton-Dyer normalisation over Q_infty. The intermediate steps (a)-(f) of those notes (two-variable
  main conjecture, Coleman map, specialisation, comparison of Katz's measure with
  f_E^anal, passage from K to Q) are the contents of rubin1991 that [C1] summarises; they
  are not re-proved here.

## 5. Verification status of the citations (explicit)

- [C2], [C3] and the definition of f_E^anal: greenberg1999 author version (arXiv
  math/9809206 v1), Theorem 1.2, p. 8, Conjecture 1.13 and pp. 9-10, read in this session;
  same wording as used in the PROVEN step BSD.R2.KATO.
- [C1] = rubin1991 Theorem 12.3 (p. 67): read in the primary text (journal scan) at the
  citation review of the previous version of this draft
  (bsd-research-ops/ledger/reviews/BSD.R2.RUBINUB.verify-proofs.md, Section 1), together
  with pp. 25-27, 36-37, 58-59 and 65-67 (standing hypotheses, Theorem 4.1, Section 11
  set-up, Section 12 in full). The wording and hypotheses above are taken from that review;
  the scan was not re-read for this version.
- BSD.R01.FORM.RUBIN3 part (a) (= rubin1991 Theorem 4.1(i)): the input of Theorem 12.2 in
  the proof of Theorem 12.3; its citation review is pending at the time of writing.
- Secondary statements greenberg1999 p. 9, pollackrubin2004 Introduction and
  agboolahoward2006 Theorem 2.4.7: consistent with Theorem 12.3; corroboration only.
- The hypotheses of the step (E/Q with CM by O_K, p >= 5 good ordinary, split in K, p not
  dividing w_K) contain every hypothesis of rubin1991 Theorem 12.3 and of
  BSD.R01.FORM.RUBIN3 part (a) (table in Section 2).

## Bibliography keys used

rubin1991, greenberg1999, pollackrubin2004, agboolahoward2006, mazur1972, bcdt2001
(entries pollackrubin2004 and agboolahoward2006 added to bsd-research/bib/refs.bib).

## Changelog

- Re-target after revoke: the previously cited leaf (revoked as broader than its source,
  superseded) is replaced by BSD.R01.FORM.RUBIN3, of which only part (a) (rubin1991
  Theorem 4.1(i), p split) is used. [C1] is now cited directly as rubin1991 Theorem 12.3
  (p. 67) with its hypotheses in a table (locator found at the earlier citation review);
  the descent from K to Q (Theorems 12.1, 12.2, via Theorem 4.1(i)) is named and tied to
  BSD.R01.FORM.RUBIN3. Sections 2 and 5 updated accordingly. The proof (Sections 1, 3) is
  unchanged.

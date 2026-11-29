# BSD.R2.SEL.ADD.PAR — p-parity of the Selmer corank at odd additive primes

Method: direct specialisation of the p-parity theorem of Dokchitser-Dokchitser
[dokchitser2010, Theorem 1.4 = Theorem 4.19].

## Statement

**Theorem.** Let E/Q be an elliptic curve and p an odd prime with p^2 | N_E (N_E the conductor
of E). Then

  corank_{Z_p} Sel_{p^infty}(E/Q) == r_an(E)  (mod 2),   r_an(E) = ord_{s=1} L(E,s).

The proof proves the congruence for every E/Q and every prime p, with no condition on the
reduction at p. The hypotheses "p odd" and "p^2 | N_E" are used only to restrict to the case
the parent needs.

## Hypotheses and dependencies

- BSD.MOD (PROVEN; bcdt2001): E is modular, so L(E,s) = L(f,s) for a weight-2 newform f of
  level N_E. Hence L(E,s) is entire and r_an(E) = ord_{s=1} L(E,s) is a well-defined
  non-negative integer. Only this consequence is used, and only so that both sides of the
  congruence are defined. It is also the setting of [dokchitser2010, Theorem 4.19]: the
  right-hand side there is ord_{s=1} L(E,s).
- No other ledger step is used. No computation is used.

## 1. The cited theorem (source checked)

Source: T. Dokchitser and V. Dokchitser, "On the Birch-Swinnerton-Dyer quotients modulo
squares", Ann. of Math. (2) 172 (2010), no. 1, 567-596, DOI 10.4007/annals.2010.172.567
([dokchitser2010]; received 12 October 2006, accepted 16 October 2008). We read the published
Annals PDF (annals.math.princeton.edu, annals-v172-n1-p11) and arXiv math/0610290v3
(20 October 2008). The numbers below are the same in both versions.

- **Conjecture 1.2 (p-parity)** [dokchitser2010, p. 568]: rk_p(E/K) is even if and only if
  w(E/K) = 1.
- **Theorem 1.4** [dokchitser2010, p. 568]: Conjecture 1.2 holds for all E/Q and all primes p.
- **Theorem 4.19 (= Theorem 1.4)** [dokchitser2010, Section 4.6, p. 593]: for every elliptic
  curve E/Q and every prime p,

    rk_p(E/Q) == ord_{s=1} L(E,s)  (mod 2).                                   (1.1)

**Hypotheses.** The only hypotheses in Theorem 1.4 and Theorem 4.19 are that E is an
elliptic curve over Q and p is a prime. Neither statement has a condition on the reduction
type of E at p or anywhere else: no semistability, no good or ordinary reduction, no
condition that p does not divide N_E, no condition on E[p], and no finiteness of Sha. (The
semistability and Sha conditions in the paper belong only to Theorem 1.3, the number-field
Parity Conjecture.) So the theorem covers every odd prime p with p^2 | N_E, that is, the odd
primes of additive reduction.

**Notes on the proof in the source (for the reviewer; not used beyond the citation).** For
p = 2 the paper attributes (1.1) to Monsky. For odd p the proof is given in Section 4.6
(pp. 593-594). It uses an imaginary quadratic field M_0 in which all bad primes of E split
(Bump-Friedberg-Hoffstein, Murty-Murty, Waldspurger), Kolyvagin's theorem for the twist,
anticyclotomic dihedral towers (Corollary 4.15, Lemma 4.14, Proposition 4.17), and a
multiplicity-one statement for the relevant isotypic component of the dual Selmer group.
For this last step, when N_E, disc(M_0) and p are not coprime (in particular when p | N_E,
which is our case), the paper cites Yuan-Zhang-Zhang's general Gross-Zagier formula and
Tian-Zhang (listed in the paper as a 2008 preprint and "in preparation"). It also gives an
alternative route through published results: Cornut-Vatsal (LMS Lecture Note Ser. 320, 2007),
Theorem 4.2, combined with Nekovar, "The Euler system method for CM points on Shimura curves"
(same volume), Theorem 3.2. We do not re-verify this proof. We rely on the refereed published
statement, as the method prescribes.

## 2. rk_p is the Z_p-corank of Sel_{p^infty}(E/Q)

The source defines ([dokchitser2010, Notation, pp. 570-571]):

  rk_p(E/K) = "p^infty-Selmer rank of E/K, i.e. rk(E/K) + number of copies of Q_p/Z_p in
  Sha(E/K)".

On p. 591 (just before Lemma 4.14) it sets X_p(E/K) = Hom(Sel_{p^infty}(E/K), Q_p/Z_p)
tensor_{Z_p} Q_p. It then states that the p^infty-Selmer rank of E/K is the same as
dim_{Q_p} X_p(E/K). So

  rk_p(E/Q) = dim_{Q_p} ( Hom(Sel_{p^infty}(E/Q), Q_p/Z_p) tensor_{Z_p} Q_p ).            (2.1)

The right-hand side of (2.1) is, by definition, corank_{Z_p} Sel_{p^infty}(E/Q): the Z_p-rank
of the Pontryagin dual of the discrete p-primary group Sel_{p^infty}(E/Q). That dual is a
finitely generated Z_p-module, by (b) below, so its Z_p-rank equals the Q_p-dimension of its
tensor product with Q_p.

For completeness, here is the direct check that the two descriptions in the source agree.
Write S = Sel_{p^infty}(E/Q), r = rk E(Q), and Sha = Sha(E/Q).

(a) The descent sequence 0 -> E(Q) tensor Q_p/Z_p -> S -> Sha[p^infty] -> 0 is exact. It is
the direct limit over n of 0 -> E(Q)/p^n -> Sel_{p^n}(E/Q) -> Sha[p^n] -> 0
([silverman2009, Chapter X, Theorem 4.2(a)] with phi = [p^n]), and direct limits are exact.
By Mordell-Weil, E(Q) = Z^r + (finite group), so E(Q) tensor Q_p/Z_p = (Q_p/Z_p)^r: a finite
group tensored with a divisible group is 0.

(b) The group S[p] is finite. The map Sel_p(E/Q) -> S[p] induced by E[p] -> E[p^infty] is
surjective: it is onto H^1(Q, E[p^infty])[p] with kernel E(Q)[p^infty]/p, and the local
conditions match. Sel_p(E/Q) is finite ([silverman2009, Chapter X, Theorem 4.2(b)]). So the
compact Z_p-module X = Hom(S, Q_p/Z_p) has X/pX = Hom(S[p], Q_p/Z_p) finite. By topological
Nakayama, X is finitely generated over Z_p. Hence S is cofinitely generated, so
Sha[p^infty] (a quotient of S) is too. Therefore Sha[p^infty] = (Q_p/Z_p)^t + (finite group),
where t is "the number of copies of Q_p/Z_p in Sha".

(c) Pontryagin duality is exact, and Z_p-rank is additive on short exact sequences of finitely
generated Z_p-modules. Applying both to (a) gives corank_{Z_p} S = r + t, which is the
definition of rk_p(E/Q).

Hence

  rk_p(E/Q) = corank_{Z_p} Sel_{p^infty}(E/Q).                                (2.2)

## 3. Proof of the Theorem

Let E/Q and p be as in the statement. Theorem 4.19 of [dokchitser2010] applies to E and p,
because its only hypotheses are that E/Q is an elliptic curve and p is a prime (Section 1).
It gives rk_p(E/Q) == ord_{s=1} L(E,s) (mod 2). Here L(E,s) is the Hasse-Weil L-function of
E/Q, entire by BSD.MOD, and ord_{s=1} L(E,s) = r_an(E). Substituting (2.2) gives

  corank_{Z_p} Sel_{p^infty}(E/Q) == r_an(E)  (mod 2).  QED

**Remark (the root-number form; not needed).** Theorem 1.4 is stated through w(E/Q), the
product of local root numbers ([dokchitser2010, Notation]): (-1)^{rk_p(E/Q)} = w(E/Q). To
pass from this to r_an you also need w(E/Q) = (-1)^{r_an(E)}. That is the statement that the
sign of the functional equation of L(E,s) (BSD.MOD, via the Atkin-Lehner eigenvalue of f) is
the product of the local root numbers. The source avoids this step: its Theorem 4.19 is
stated directly with ord_{s=1} L(E,s). The proof above uses Theorem 4.19, so it needs no
root-number identification.

## Citations

- [dokchitser2010] T. Dokchitser, V. Dokchitser, Ann. of Math. (2) 172 (2010), 567-596:
  Conjecture 1.2 and Theorem 1.4 (p. 568); Notation, definition of rk_p (pp. 570-571); the
  statement rk_p = dim_{Q_p} X_p before Lemma 4.14 (p. 591); Theorem 4.19 (Section 4.6,
  p. 593). Checked against the published PDF and arXiv math/0610290v3: same numbering.
- [bcdt2001] (through ledger step BSD.MOD): modularity, so L(E,s) is entire.
- [silverman2009] Chapter X, Theorem 4.2: exactness of the descent sequence and finiteness of
  Sel_p. Used only in the consistency check of Section 2; (2.1) already follows from the
  source's own statement on p. 591.

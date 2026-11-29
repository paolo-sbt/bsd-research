# BSD.R2.P.RED — Reduction of #Sha to its p-primary part

Method: others: elementary (primary decomposition of a finite abelian group; Sylow and Cauchy
theorems; additivity of the p-adic valuation on Q^x).

## Statement

**Theorem.** Let E/Q be an elliptic curve and p a prime. Assume that Sha(E/Q) is finite. Then
the four quantities #Sha(E/Q), #Sha(E/Q)[p^infty], prod_l c_l and #E(Q)_tors are positive
integers (the product being over all primes l, with c_l = 1 for all but finitely many l), so both
sides below are p-adic valuations of positive rational numbers, and

ord_p( #Sha(E/Q) * prod_l c_l / #E(Q)_tors^2 ) = ord_p( #Sha(E/Q)[p^infty] * prod_l c_l / #E(Q)_tors^2 ).

Moreover #Sha(E/Q)[p^infty] = p^{ord_p #Sha(E/Q)}.

## Ledger dependencies

depends: BSD.R2.SHA (listed because the parent BSD.R2.P presupposes Sha(E/Q) finite). In this
leaf, finiteness of Sha(E/Q) is a **hypothesis of the statement**; nothing from BSD.R2.SHA (which
is OPEN) is used or claimed. No other ledger item is used.

## Conventions

- Sha(E/Q) = ker( H^1(Q, E) -> prod_v H^1(Q_v, E) ), an abelian group (torsion, being a subgroup
  of a Galois cohomology group of positive degree). For an abelian group A and a prime q,
  A[q^infty] = { x in A : q^k x = 0 for some k >= 0 }, a subgroup of A.
- For a prime l, fix a Weierstrass model of E that is minimal at l. Let
  E_0(Q_l) = { P in E(Q_l) : the reduction of P mod l is a non-singular point of the reduced
  curve }; this is a subgroup of E(Q_l) [silverman1986, Proposition VII.2.1]. The Tamagawa number
  is c_l = [E(Q_l) : E_0(Q_l)] (the standard definition used in the BSD formula,
  [silverman1986, Appendix C, Section 16]).
- ord_p : Q^x -> Z is the p-adic valuation: ord_p(p^k a/b) = k for integers a, b prime to p.
  It satisfies ord_p(xy) = ord_p(x) + ord_p(y) and ord_p(x^{-1}) = -ord_p(x) on Q^x, and
  ord_p(m) = 0 for every positive integer m prime to p.

## Cited results

- [silverman1986, Theorem VIII.6.7] (Mordell-Weil theorem): for an elliptic curve E over a
  number field K, the group E(K) is finitely generated. Hypotheses: K a number field, E/K an
  elliptic curve. Applied with K = Q.
- [silverman1986, Proposition VII.2.1]: for a local field with a Weierstrass equation that is
  minimal, E_0(K) is a subgroup of E(K) and reduction gives an exact sequence
  0 -> E_1(K) -> E_0(K) -> E~_ns(k) -> 0. Only "E_0(K) is a subgroup" is used. (The finiteness of
  E(Q_l)/E_0(Q_l), also recorded in [silverman1986, Corollary VII.6.2], is reproved in Step 2
  below by an elementary compactness argument, so the proof does not depend on that locator.)
- Group theory (finite groups): Cauchy's theorem (if a prime q divides #G then G has an element
  of order q), Sylow's first theorem (a finite group G has a subgroup of order p^{ord_p #G}),
  Lagrange's theorem. These are standard theorems of any first course in algebra; no locator is
  needed for the argument, and no other result is used.

The locators VIII.6.7, VII.2.1 and VII.6.2 refer to the 1986 edition recorded in refs.bib; as
for the other locators in that entry, they were not re-read for this draft. Mordell-Weil is the
only cited result on which the proof genuinely depends.

## Proof

**Step 1 (#E(Q)_tors is a positive integer).** By [silverman1986, Theorem VIII.6.7], E(Q) is a
finitely generated abelian group, so E(Q) is isomorphic to Z^r + T with T finite, and
E(Q)_tors corresponds to T. Hence #E(Q)_tors is finite, and it is >= 1 since it contains the
origin O. So #E(Q)_tors is a positive integer and #E(Q)_tors^2 is a positive integer.

**Step 2 (each c_l is a positive integer, and c_l = 1 for almost all l).**
(a) c_l >= 1, being the index of a subgroup.
(b) c_l is finite. E(Q_l) is a closed subset of the compact space P^2(Q_l), hence compact, and
it is a topological group (the group law is given locally by rational functions with Q_l
coefficients). Choose the minimal-at-l model with coordinates normalised so that each point of
P^2(Q_l) is written [x:y:z] with x, y, z in Z_l and min(ord_l x, ord_l y, ord_l z) = 0; the
reduction map P^2(Q_l) -> P^2(F_l) is then locally constant (two such representatives that are
l-adically close have the same reduction), hence continuous for the discrete topology on
P^2(F_l). E_0(Q_l) is the preimage, under this map restricted to E(Q_l), of the non-singular
locus of the reduced curve, so E_0(Q_l) is open in E(Q_l). An open subgroup H of a compact group
G has finite index: the cosets gH form an open cover of G by pairwise disjoint sets, so a finite
subcover exists and must consist of all cosets. Hence c_l = [E(Q_l) : E_0(Q_l)] is finite.
(c) Fix one Weierstrass equation for E with coefficients in Z, of discriminant D != 0. For every
prime l not dividing D this equation is minimal at l (its discriminant is an l-adic unit) and its
reduction mod l is non-singular, so every point of E(Q_l) reduces to a non-singular point:
E_0(Q_l) = E(Q_l) and c_l = 1. Only the finitely many primes l | D can have c_l != 1.
By (a)-(c), prod_l c_l is a finite product of positive integers, i.e. a positive integer.

**Step 3 (use of the hypothesis; #Sha[p^infty] = p^{ord_p #Sha}).** By hypothesis G := Sha(E/Q)
is a finite abelian group; #G >= 1 since G contains 0. Write a = ord_p #G >= 0.
- G[p^infty] is a subgroup of G (it is closed under addition since G is abelian: if p^j x = 0
  and p^k y = 0 then p^{max(j,k)}(x+y) = 0), hence finite, and every element of it has p-power
  order.
- G[p^infty] is a p-group: if a prime q != p divided #G[p^infty], Cauchy's theorem would give an
  element of G[p^infty] of order q, which is not a power of p, a contradiction. So
  #G[p^infty] = p^b for some b >= 0, and by Lagrange p^b divides #G, so b <= a.
- By Sylow's first theorem G has a subgroup P of order p^a. Every element of P has order dividing
  p^a (Lagrange), so P is contained in G[p^infty], whence p^a <= p^b, i.e. a <= b.
Therefore #G[p^infty] = p^a = p^{ord_p #G}. (Equivalently, writing #G = prod_q q^{a_q}, one has
the primary decomposition G = direct sum over q of G[q^infty] with #G[q^infty] = q^{a_q}; only
the factor q = p is needed.) In particular #Sha(E/Q)[p^infty] is a positive integer and
#Sha(E/Q) = #Sha(E/Q)[p^infty] * m with m = #G / p^a a positive integer prime to p.

**Step 4 (comparison of valuations).** Put C = prod_l c_l and T = #E(Q)_tors, positive integers
by Steps 1-2. Both arguments of ord_p in the statement are positive rationals, so both sides are
defined. By additivity of ord_p on Q^x,
ord_p(#Sha * C / T^2) = ord_p(#Sha) + ord_p(C) - 2 ord_p(T)
and
ord_p(#Sha[p^infty] * C / T^2) = ord_p(#Sha[p^infty]) + ord_p(C) - 2 ord_p(T).
By Step 3, ord_p(#Sha) = ord_p(p^a * m) = a + ord_p(m) = a, since m is prime to p, and
ord_p(#Sha[p^infty]) = ord_p(p^a) = a. The two right-hand sides are therefore equal. QED.

## How the hypothesis "Sha(E/Q) finite" is used

It is used exactly once, in Step 3: to make #Sha(E/Q) a positive integer (so that the left-hand
argument of ord_p is a positive rational and ord_p of it is defined), and to apply Cauchy, Sylow
and Lagrange to the finite group Sha(E/Q), which yields #Sha(E/Q)[p^infty] = p^{ord_p #Sha(E/Q)}
and the factorisation #Sha = #Sha[p^infty] * m with p not dividing m. The hypothesis is not used
for c_l or #E(Q)_tors. Weaker hypothesis remark (not needed for the statement): the right-hand
side alone is defined as soon as Sha(E/Q)[p^infty] is finite, which is the hypothesis of the
parent BSD.R2.P; the left-hand side needs #Sha(E/Q) finite, which is why this leaf assumes it.

## Well-posedness check

No defect in the statement as worded: under the hypothesis, every factor (#Sha(E/Q),
#Sha(E/Q)[p^infty], each c_l, the product prod_l c_l, #E(Q)_tors) is a finite positive integer
(Steps 1-3), so neither side involves 0 or infinity and both ord_p values are integers.

## Computations

None.

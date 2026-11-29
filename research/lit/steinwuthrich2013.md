# steinwuthrich2013 -- W. Stein, C. Wuthrich

## Bibliographic data
- William Stein, Christian Wuthrich. Algorithms for the arithmetic of elliptic curves using Iwasawa theory. Math. Comp. 82 (2013), no. 283, 1757-1792. Text read: the accepted author version at wstein.org/papers/shark/shark.pdf (header "to appear", 2011). Theorem numbers below are those of that version.

## Statements used by Miller (exact, author version)
- Kato's Theorem 7.3: "Suppose that E has semistable reduction at p and that rho_p [the p-adic representation] is surjective. Then there exists a series d(T) in Lambda such that L_p(E,T) = f_E(T) d(T). If the reduction is split multiplicative then T divides d(T)." Main input: Kato 17.4 (good ordinary, rho_p surjective); the exceptional zero case: Kobayashi / Kobayashi06. Theorem 7.4: if rho_p is not surjective, f_E(T) divides p^m L_p(E,T) for some m >= 0.
- Theorem 7.5 (Skinner-Urban; weaker form of SU Thm 1): E good ordinary at p, rho_p surjective, and a prime q of multiplicative reduction with rhobar_p ramified at q => L_p(E,T) = f_E(T) up to a unit. Note: "rhobar_p is ramified at q if p does not divide ord_q(Delta_E)" [RS01, Section 2.4].
- Theorem 8.1 (Kato, Perrin-Riou, Schneider): "Let E be an elliptic curve such that L(E,1) != 0. Then Sha(E/Q) is finite and #Sha(E/Q) divides C * L(E,1) (#E(Q)_tors)^2 / (Omega_E prod_v c_v) [displayed in the source as the analytic order of Sha times C], where C is a product of a power of 2 and of powers of primes of additive reduction and of powers of primes for which rhobar_p is not surjective."
- Theorem 9.1 (Kato, Perrin-Riou): "Let E/Q be an elliptic curve with good ordinary reduction at the odd prime p. Assume that the p-adic regulator of E is nonzero. Suppose that rhobar_p is surjective. If L(E,s) has a simple zero at s = 1, then ord_p #Sha(E/Q)(p) <= ord_p #Sha(E/Q)(p)_an." Hypothesis "the p-adic regulator (p-adic height of a generator) is nonzero" is checkable for a given curve by a finite p-adic computation; it is not known in general. Superseded in most cases by bstw2024 Theorem 1.9 / jsw2017 for the same (E,p), but remains an input in Miller (Section 5 of miller2011.md) for the bad-prime cases.
- Introduction: the algorithm (Sage) "either gives an upper bound for #Sha[p^infty] or terminates with an error" for p odd, E non-additive at p, image of rho_{E,p} full GL_2 or inside a Borel (as paraphrased by Miller 2011, Section 5). Corollary of Theorem 1.1: Sha(E/Q)[p] = 0 for 1,534,422 pairs (E,p), E non-CM, N <= 30000, rank >= 2, p good ordinary 5 <= p < 1000 with surjective mod-p representation.

## Cautions
- The paper says it corrects errors in the literature (e.g. Lemma 4.2); the author version here is not the final text.

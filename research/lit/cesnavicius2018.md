# cesnavicius2018 -- K. Cesnavicius, The Manin constant in the semistable case

## Bibliographic data
- Kestutis Cesnavicius. The Manin constant in the semistable case. Compos. Math. (2018); DOI 10.1112/S0010437X18007273 (from the arXiv citation metadata; volume and pages not verified). arXiv:1703.02951v3 (26 Apr 2018). Read: abstract, Introduction, Theorem 2.11 and its proof start, from the arXiv PDF (numbering below is the arXiv v3 numbering).

## Definition used
For a new elliptic optimal quotient pi: J_0(n) -> E (n the conductor of E, ker(pi) connected), pi^*(omega_E) = c_pi * f_E, with omega_E a Neron differential and f_E the newform differential; Manin's conjecture is c_pi = +-1.

## Theorem 2.11 (arXiv v3, page 8), exact
"For a new elliptic optimal quotient pi: J_0(n) -> E, the Manin constant c_pi satisfies ord_p(c_pi) = 0 for every prime p such that p^2 does not divide n."
Consequence stated in the Introduction (main theorem, version with subgroup H): the Manin conjecture holds when E is semistable (n squarefree). Hypotheses as conditions: E/Q, conductor n, optimal new quotient of J_0(n); conclusion at every prime p with p^2 not dividing n.

## Computational statement quoted in the Introduction (exact)
"Substantial computational evidence supports the conjecture; for instance, Cremona proved that c_pi = +-1 whenever n <= 390000, see [Cre16] (and also [ARS06, Thm. 2.6])." [Cre16] = J. Cremona, "Manin constants and optimal curves: conductors 60000-400000" (2016), web file; the paper's own reference. The file read for S15 is cremonamanin.md (a later version of the same web file).

## Other statements in the Introduction (quoted as mentioned, not used)
Earlier results covering many odd cases: Mazur 1978 Cor 4.1, Abbes-Ullmo Thm A, ARS06 Thm 2.7, the author's earlier preprint arXiv:1604.02165. Edixhoven (Thm 3 of Edixhoven 1991) for p >= 11 when E has no potentially ordinary reduction of Kodaira type II, III, IV.

## Use for S15 (M2)
For N in [5000,10000): (a) N squarefree: c = 1 at all primes p by Theorem 2.11 together with Edixhoven's integrality and optimal curve; the value at p = 2 also follows because 2^2 does not divide N when N is odd squarefree, and for N even squarefree 4 does not divide N. (b) non-squarefree N, p with p^2 | N: no general theorem recorded here; use Cremona's verification (ars2006.md Theorem 2.6, 5.2, 5.4; cremonamanin.md). A uniform statement "c = 1 for all optimal curves of odd conductor" was NOT found in a source read; see the note on the 2026 preprint in S15_INDEX.

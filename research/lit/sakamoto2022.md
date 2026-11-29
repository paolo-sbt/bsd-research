# sakamoto2022 -- R. Sakamoto: p-Selmer group and modular symbols

## Bibliographic data and access
- R. Sakamoto. p-Selmer group and modular symbols. arXiv:2106.03370 (June 2021). The search listing shows a Documenta Mathematica printing (first page printed as 1891); volume and year were NOT verified here. Read: arXiv HTML text of the Introduction (Section 1) and the statement list.

## Setting (Section 1, as read)
p >= 3: (a) good ordinary; (b) G_Q acts surjectively on E[p]; (c) p does not divide #E(F_p) prod_{l bad} Tam_l(E). P_{1,0} := { l not bad : E(F_l)[p] = F_p (cyclic of order p) and l = 1 mod p }, N_{1,0} = squarefree products. For d in N_{1,0}: delta~_d := sum_{a=1,(a,d)=1}^{d} ( Re([a/d]) / Omega_E^+ ) prod_{l|d} log_{h_l}(sigma_a) in F_p, [a/d] = 2 pi sqrt(-1) integral of f from -sqrt(-1) infinity to a/d (this is Kurihara's number, kurihara2014.md).

## Statements
- Conjecture 1.1 (Kurihara [Kur14, Conj. 1]): some d in N_{1,0} has delta~_d != 0. Theorem 1.2 (Corollary 4.3): Conjecture 1.1 is equivalent to the Iwasawa main conjecture for E/Q.
- Definition 1.4: d is delta-minimal if delta~_d != 0 and delta~_e = 0 for every positive proper divisor e of d.
- Theorem 1.5 (Theorem 4.8): for every delta-minimal d in N_{1,0}, the natural map Sel(Q,E[p]) -> sum_{l | d} E(Q_l) tensor F_p is an isomorphism; in particular dim_{F_p} Sel(Q,E[p]) = nu(d) (number of prime factors of d). Remark 1.6: for every d in N_{1,0} with delta~_d != 0, dim Sel <= nu(d). (This settles Kurihara's Conjecture 1.2.4 of kurihara2014.md.)
- Sakamoto notes: the analogue for ideal class groups fails (a counterexample in [Kur14, 5.4]).

## What it gives for the rank-2 statements of research/s16/TRACK_B_D.md
For rank-2 E with Sel(Q,E[q]) of dimension 2 and delta~_{l_1} = delta~_{l_2} = 0: delta~_{l_1 l_2} != 0 implies that the localisation map E(Q)/q -> E(F_{l_1})/q + E(F_{l_2})/q is an isomorphism, i.e. det(l_1,l_2) != 0 (one direction of D1, under hypotheses (a)-(c), with p = q; "ordinary" and "q does not divide #E(F_q)" are required here and are not part of H(E,q) of that file). The converse direction (det != 0 implies delta != 0) is NOT stated in the text read. No value of delta~_{l_1 l_2} is given.

## Not accessed
Sections 2-4 beyond the statements above; the publisher's version.

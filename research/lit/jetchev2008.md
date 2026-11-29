# jetchev2008 -- D. Jetchev

## Bibliographic data
- Dimitar P. Jetchev. Global divisibility of Heegner points and Tamagawa numbers. Compositio Math. 144 (2008), no. 4, 811-826. Text read: arXiv:math/0703431v1 (14 Mar 2007), the preprint (47 KB of extracted text; Introduction, Sections 1-3, statements). Journal numbering of results not compared.

## Statements (exact, preprint numbering)
- Setting: E/Q of conductor N; D > 0 fundamental discriminant ("Heegner discriminant") such that every prime dividing N splits in K = Q(sqrt-D); optimal modular parametrization phi: X_0(N) -> E sending the cusp i-infinity to the origin; y_K = Tr_{H/K} phi(x_1). m_0 = ord_p [E(K) : Z y_K], finite when y_K has infinite order (E(K) of rank one by Kolyvagin).
- Conjecture 1.1 (BSD formula for E/K as restated by Gross-Zagier, Ch. V 2.2): if y_K has infinite order then E(K) has rank 1, Sha(E/K) is finite and #Sha(E/K) = ([E(K):Z y_K] / (c prod_{q|N} c_q))^2, c the Manin constant.
- Hypothesis (*): p is an odd prime, p does not divide N, and Q(E[p])/Q has Galois group GL_2(F_p) (rho_{E,p} surjective).
- Kolyvagin's formula (1): under (*) (and y_K of infinite order), #Sha(E/K)[p^infty] = p^{2(m_0 - m_infty)}, m_infty >= 0 defined through global p-divisibility of the Heegner points (Section 3.1).
- Theorem 1.4: Assume (*). With m_max = max_{q|N} ord_p(c_q): m_infty >= m_max.
- Corollary 1.5: Under (*), #Sha(E/K)[p^infty] <= p^{2 m_0 - 2 m_max}; "in particular, if p divides at most one Tamagawa number, the above upper bound coincides with the exact upper bound for #Sha(E/K)[p^infty] predicted by the BSD formula for E/K."
- Remark 1.2 (Abbes-Ullmo): p not dividing N implies p does not divide the Manin constant c, so ord_p(c prod c_q) = ord_p prod c_q.
- Footnote/remark: Cha [Cha05] weakened (*); Remark 1.6: with Schneider/Perrin-Riou/Kato one gets the exact upper bound for E/Q conditional on nonvanishing of the p-adic height of a generator (Stein-Wuthrich Theorem 9.1).

## Caution
- Miller (2011) Theorem 5.4 claims the same bound "if the hypotheses of any of Theorems 4.4, 5.2 or 5.3 apply"; the preprint of Jetchev proves it only under (*). The extension to Cha's setting (Miller 5.2) and to the GJPST/Lawson-Wuthrich setting is NOT checked here.
- The bound is for Sha(E/K), not Sha(E/Q): pass to E/Q via #Sha(E/K) = #Sha(E) #Sha(E^D) up to powers of 2 and the rank 0 results (Kato/Skinner-Urban) for the twist (see JSW Section 7 for the pattern).

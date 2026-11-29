# skinnerurban2014 -- C. Skinner, E. Urban

## Bibliographic data
- C. Skinner, E. Urban. The Iwasawa main conjectures for GL_2. Invent. Math. 195 (2014), 1-277. Text read: the authors' preprint (math.columbia.edu/~urban/eurp/MC.pdf): Introduction pp. 1-3; earlier review of Section 3.6.7 recorded in the proof ledger (bsd-research-ops/ledger/reviews/BSD.R01.FORM.SU.revoke-check.md). Numbers below are the PREPRINT's; the published version numbers its results 3.1, 3.2, ... (not compared).

## Theorem 1 (= Theorem 3.6.4 of the preprint) (exact)
"Suppose: chi = 1 and k = 2 mod p-1; the reduction rhobar_f of rho_f modulo the maximal ideal of O_L is irreducible; there exists a prime q != p such that q || N and rhobar_f is ramified at q; p does not divide N [text layer: 'p N']. Then Ch_{Q_infty,L}(f) = (L_f) in Lambda_{Q,O_L} tensor_{Z_p} Q_p. If furthermore there exists an O_L-basis of T_f with respect to which the image of rho_f contains SL_2(Z_p), then the equality holds in Lambda_{Q,O_L}." Here p is an odd prime, f in S_k(N,chi) ordinary newform.

## Theorem 2 (= Theorem 3.6.11) (exact), for E/Q of conductor N_E
"Suppose: E has good ordinary reduction at p; rhobar_{E,p} is irreducible; there exists a prime q != p such that q || N_E and rhobar_{E,p} is ramified at q. (a) If L(E,1) != 0 and rhobar_{E,p} is surjective then |L(E,1)/Omega_E|_p^{-1} = #Sha(E/Q)_p * prod_{l | N_E} c_l(E)_p [the displayed formula is |L(E,1)/Omega_E|_p^{-1} = #X(E/Q)_p prod_l c_l(E), with c_l(E) := |#E(Q_l)/E_0(Q_l)|_p^{-1} the p-part of the Tamagawa number]. (b) If L(E,1) = 0 then the corank of Sel_{p^infty}(E/Q) is at least one." The paper adds: "the hypotheses of the theorem are satisfied if E is semistable and p >= 11 is a prime of good ordinary reduction" (rhobar surjective by Mazur 1978; ramified at some q || N by Ribet).
- Omega_E here is the "canonical period" of Section 3.3.3, equal to the Neron real period up to a p-adic unit for p odd (see the ledger review; not re-derived here).

## Checkable conditions on (E,p) for rank 0
(SU-a) p odd, p not dividing N, a_p(E) not 0 mod p (good ordinary); (SU-b) E[p] irreducible; (SU-c) a prime q != p with q || N (multiplicative reduction at q) and rhobar_{E,p} ramified at q. For (SU-c): by Ribet/the ledger review, if p does not divide ord_q(Delta_min), then rhobar_{E,p} is ramified at q (Tate curve at q; the criterion "p does not divide ord_q(Delta)" is stated in Stein-Wuthrich citing RS01 Section 2.4); if p does divide ord_q(Delta_min), ramification must be checked separately. (SU-d) for the exact BSD equality in (a): rhobar_{E,p} surjective. For p >= 5 good, surjectivity of the mod p representation implies that of the p-adic one (Serre; GJPST Theorem 2.7).

## Not covered
- p = 2, p supersingular, p | N (additive or multiplicative; multiplicative handled by skinner2016.md), or no multiplicative prime q at which rhobar is ramified (e.g. N with all primes additive or ramification absent).

## Known erratum/remark (from Skinner 2016, footnote 1)
Skinner (arXiv 1407.1093, p. 2 footnote) says that for the equality in Lambda (not just Lambda tensor Q_p) in Theorem 1 of Skinner-Urban, hypotheses (ii) and (iii) of Theorem A suffice (the SL_2(Z_p) hypothesis is not needed), and that a reference "[20] in [18] should have been augmented with [4]". See skinner2016.md.

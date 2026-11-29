# S15 literature index (amendment 15: full BSD for rank 0 or 1, N < 10^4)

Every entry below is either READ (text consulted, statements quoted in the named lit file or ledger review), or NOT ACCESSED. Hypotheses are written as conditions on (E, p). "Checkable" means decidable from the Cremona data, ellrank/PARI, and a finite computation. Where a statement relies on a file already reviewed in the proof ledger the ledger step and review are named. No statement is filled from memory.

## 0. Four things that change what may be cited

1. Wan's supersingular preprint (arXiv:1411.6352) is WITHDRAWN (v9, 9 Sep 2024); its content is superseded by bstw2024 (Theorems 1.3, 1.5). Anything resting on "Wan 2014" for supersingular p must be re-sourced: wan2014.md. JSW 2017 Theorem 7.2.1(iii) cites it (jsw2017.md).
2. GJPST Theorem 3.5 (and its copy, Miller Theorem 5.3) is INCORRECT as printed (error in GJPST Lemma 5.4). The corrected statement is Lawson-Wuthrich Theorem 14, with the extra exclusions of their Theorem 1 (p = 3 with rational 3-torsion and no other 3-isogeny; p = 5 with the twist by 5 having a 5-torsion point and no other 5-isogeny; 121c2 at 11) and the "dual isogeny" condition: lawsonwuthrich2015.md. They list 42 curves of conductor < 5000 where a new 5-descent was needed.
3. Sprung's "Iwasawa main conjecture at odd supersingular primes" (arXiv:1610.10017, 2016) was never published; Sprung 2024 (Adv. Math. 449) is CONDITIONAL on Beilinson-Flach classes: sprung.md. Hence p = 3 supersingular with a_3(E) = +-3 has no unconditional published theorem in the sources read.
4. Kolyvagin 1990 (Theorem A) and Cha (2003/2005) and Cassels 1965 primary texts were not accessible; statements are taken from Gross 1991 (read), Miller (read), GJPST (read), Jetchev (read).

## 1. What each source proves (exact scope), with lit files

| Source | lit file | Status | Covers |
|---|---|---|---|
| Gross-Zagier 1986 | grosszagier1986.md, grosszagier1986ch4.md | READ (journal text via ledger review BSD.R01.GZ.verify-proofs/revoke-check; text-layer reading in lit) | L'(E/K,1) = ||omega||^2 h(P_K)/(c^2 u^2 sqrt|D|), Thm V.2.1 p. 311; I.6.3 p. 230; hypotheses I.3 p. 227 |
| Gross 1991 / Kolyvagin 1990 Thm A | gross1991.md (also holds the kolyvagin1990 section) | Gross READ pp. 235-238; Kolyvagin primary NOT ACCESSED | rank E(K) = 1, Sha(E/K) finite, order divides t_{E/K} I_K^2 |
| Jetchev 2008 | jetchev2008.md | READ (preprint) | ord_p #Sha(E/K) <= 2 ord_p I_K - 2 max_q ord_p c_q under rho_{E,p} surjective, p odd, p not dividing N |
| Cha 2003/2005 | via gjpst2009.md Thm 3.3, miller2011.md Thm 5.2 | NOT ACCESSED | p not dividing 2 D_K, p^2 not dividing N, rho_{E,p} irreducible => bound 2 ord_p I_K |
| Lawson-Wuthrich | lawsonwuthrich2015.md | READ | corrected Thm 3.5 of GJPST (Thm 14) |
| Kato 2004 | kato2004.md | READ (OCR of Numdam scan, hand-repaired) | Thm 17.4, 12.5, 14.2 hypotheses |
| Skinner-Urban 2014 | skinnerurban2014.md | READ preprint Intro; ledger review of 3.6.7 | Thm 1/2: good ordinary, rhobar irreducible, q || N with rhobar ramified at q |
| Skinner 2016 | skinner2016.md | READ arXiv v1 | Thm A, B, C: also p || N multiplicative; no surjectivity needed |
| BSTW 2024 | bstw2024.md | READ Intro (Thm 1.3, 1.5, 1.6, 1.9, 1.10) | supersingular semistable p > 2 (a_3 = 0), rank 0 and 1; ordinary rank 1 for any E with (irrQ),(ram) |
| Wan 2014 | wan2014.md | WITHDRAWN | do not cite |
| Sprung | sprung.md | READ abstracts | conditional / unpublished |
| JSW 2017 | jsw2017.md | READ arXiv v1 (Intro, 7.2, 7.4.4) | Thm 1.2.1 rank 1 semistable, p good, E[p] irreducible; Thm 7.2.1 rank 0 summary |
| Stein-Wuthrich 2013 | steinwuthrich2013.md | READ author version | Kato (p-adic L, mod surjective), SU, p-adic regulator criterion rank 1, algorithm |
| Cassels 1965 | cassels1965.md; ledger step BSD.R01.FORM.ISO (PROVEN, Milne ADT I 7.3) | primary NOT ACCESSED; Milne READ | isogeny invariance of the p-part |
| GJPST 2009 | gjpst2009.md | READ pre-publication draft; published text NOT read | N <= 1000, non-CM |
| Miller 2011 | miller2011.md | READ arXiv v3 | N < 5000, all but 11 pairs |
| Creutz-Miller 2012 | creutzmiller2012.md | READ arXiv v2 | the 11 pairs; N < 5000 complete |
| Rubin 1991 (CM) | ledger: BSD.R01.FORM.RUBIN revoke-check, BSD.R01.FORM.RUBDESC | READ scan pp. 25, 26, 36, 37, 58 (ledger) | Intro Thm (i) = Thm 11.1(i); Thm 4.1 only p split proved fully |

## 2. Theorem catalogue: the exact form to cite, with conditions on (E, p)

Write r = r_an(E) in {0,1}; N conductor; p a prime; rho = rho_{E,p}: G_Q -> GL(E[p]); "irr" = E[p] irreducible = E has no rational cyclic p-isogeny (decided from the isogeny classes in Cremona's tables; GJPST Section 2.1.1 says the isogeny degrees were computed using Mazur's results; Miller Section 8 lists isogenies of degree 5, 7, 11, 19, 43, 67 among the reducible pairs for N < 5000; the full list of possible prime isogeny degrees over Q was NOT re-read); "surj" = rho surjective.

### T-GZ. Gross-Zagier (rank 1 Heegner point, exact constant)
- Source: grosszagier1986, Chap. I Sec. 3 p. 227 (hypotheses), Theorem I.6.3 p. 230, Theorem V.2.1 p. 311 (ledger step BSD.R01.GZ, review ACCEPT, revoke-check STANDS).
- Hypotheses: E/Q modular of conductor N with newform f and a modular parametrization pi: X_0(N) -> E of (cusp infinity to 0) with Manin constant c a non-zero integer; K = Q(sqrt D) imaginary quadratic of discriminant D with (D,2N) = 1 (so D odd) and D congruent to a square mod 4N (equivalently, given (D,2N)=1, every prime dividing N splits in K).
- Conclusion: L'(E/K,1) = ||omega||^2 h_hat(P_K) / (c^2 u_K^2 |D|^{1/2}) with ||omega||^2 = int_{E(C)} |omega ^ omega-bar|, u_K = #O_K^x / 2, P_K = Tr_{H/K} pi(x) in E(K), h_hat the Neron-Tate height over K in the source's normalisation (GZ's height equals 2x the absolute height used by Miller). L'(E/K,1) != 0 iff P_K has infinite order. For even D or non-coprime D, Zhang 2001/2004 (cited in GJPST 3.9, Miller 4.1 as "Zhang"; NOT ACCESSED here).
- Existence of K with L'(E/K,1) != 0 when r <= 1 (D odd, D != -3,-4 possible): ledger BSD.R01.NV0B, BSD.R01.NV1 (Waldspurger; Bump-Friedberg-Hoffstein, Murty-Murty; GJPST Thm 3.7, Miller Thm 4.4). Checkable per curve: find D and compute L'(E/K,1) = L'(E,1) L(E^D,1) (sign -1) or L(E,1) L'(E^D,1) (sign +1) (GJPST Prop 3.15).

### T-KOL. Kolyvagin's theorem and the Heegner-index bound on Sha[p^infty]
- (a) Rank and finiteness (Gross 1991 Thm 1.3, quoting Kolyvagin Thm A): K Heegner (all primes dividing N split, D != -3,-4 as stated by Gross), P_K of infinite order => rank E(K) = 1; Sha(E/K) finite of order dividing t_{E/K} I_K^2, where the primes dividing t_{E/K} are 2 and the odd p where Gal(Q(E_p)/Q) is smaller than expected. Consequence for r_an <= 1: rank E(Q) = r_an, Sha(E/Q) finite (use Lemma: #Sha(E/K) = #Sha(E) #Sha(E^D) up to powers of 2, GJPST Section 3 intro; Miller Cor 4.3 and Lemma 2.3).
- (b) Bound for non-exceptional odd p (GJPST Thm 3.2, Miller Thm 4.4, Gross Prop 2.1): p odd, p unramified in End(E) tensor Q, Im(rho) as large as possible (non-CM: surj; CM: Aut_R(E[p])), K Heegner with P_K of infinite order => ord_p #Sha(E/K) <= 2 ord_p [E(K):Z P_K] (Jetchev: precisely p not dividing N and surj; GJPST/Miller extend to CM unramified).
- (c) Exceptional-prime refinements, all with "p odd, K Heegner (D != -3,-4), p unramified in K":
  - Cha: p^2 not dividing N, irr, p not dividing 2 D_K (GJPST Thm 3.3; Miller 5.2) [source not accessed];
  - GZ-draft 3.5 / Miller 5.3 -- INVALID as printed; use Lawson-Wuthrich Thm 14: odd p, p not ramified in K, (E,p) not in LW Thm 1, E not isogenous over Q to a curve whose dual isogeny has a rational p-torsion point => ord_p #Sha <= 2 ord_p I_K;
  - p = 2: only descent (below). p = 3 and 5 exceptions in LW Thm 1 are descent cases.
- (d) Jetchev sharpening (jetchev2008.md Cor 1.5): under surj and p not dividing N: ord_p #Sha(E/K) <= 2 ord_p I_K - 2 max_q ord_p c_q(E), equal to the BSD prediction ord_p #Sha(E/K)_an = 2 ord_p I_K - 2 ord_p(c prod c_q) when p divides at most one c_q (Manin constant c prime to p). Miller Thm 5.4 states it under wider hypotheses; the extension was not verified.
- Checkable inputs: I_K = [E(K)/tors : Z P_K] from h(P_K) via GZ and a generator of E(K)/tors (via E(Q), E^D(Q), GJPST Prop 3.13-3.15; computation: GJPST 3.5, Miller Section 4 and Tables 2,5-8); Manin constant c = 1 for N <= 130000 optimal curves (Cremona; Miller cites [Agashe-Ribet-Stein]).

### T-KATO. Kato (rank 0)
- Source: kato2004 Theorem 17.4 (good ordinary), Theorem 12.5(4) with condition (12.5.2), Theorem 14.2. Used in the form (as stated by the sources, not by Kato): GJPST Theorem 4.1 / Miller Theorem 5.1: E optimal non-CM, p not dividing 6N, rho surjective, L(E,1) != 0 => Sha finite and ord_p #Sha <= ord_p(L(E,1)/Omega_E) (Kato + Matsuno 2003, Rubin 1998 Cor 8.9 modified). Modern form: JSW Theorem 7.2.1(i): E with good or multiplicative reduction at odd p, irr, L(E,1) != 0 => ord_p #Sha[p^infty] <= ord_p(L(E,1)/(Omega_E prod c_l)) (via Perrin-Riou 2003 Thm 4.8, Kato) [placement of the Tamagawa product to be compared with the printed page].
- Hypotheses (checkable): p odd; p good ordinary for Kato's 17.4 (p not dividing N, p not dividing a_p); the image of Gal(Qbar/Q(mu_{p^infty})) in GL_2(Z_p) contains SL_2(Z_p) (for p >= 5 good: rho surj suffices, GJPST Thm 2.7; for p = 3 this is a separate condition); supersingular p is not covered by 17.4 (Kobayashi/Sprung instead).
- Stein-Wuthrich Thm 7.3/7.4/8.1: without surjectivity only a divisibility up to a power of p, and extra factors at 2, additive primes, non-surjective primes.
- Rank 0 finiteness of E(Q) and Sha: Kato Theorem 14.2(2) / Cor 14.3 (L(E,1) != 0) (also Kolyvagin-Logachev). Primary use: that Sel finite for L(E,1) != 0; combined with Kato's "Sel = 0 for almost all p".

### T-SU. Skinner-Urban / Skinner (rank 0 equality for good ordinary and multiplicative p)
- Skinner-Urban Theorem 2(a) [preprint 3.6.11]: good ordinary p odd, E[p] irreducible, some prime q != p with q || N and rhobar ramified at q, rhobar SURJECTIVE, L(E,1) != 0 => |L(E,1)/Omega_E|_p^{-1} = #Sha_p prod c_l(E)_p.
- Skinner 2016 Theorem C: p >= 3 good ordinary OR multiplicative, E[p] irreducible, some prime q != p of multiplicative reduction with E[p] ramified at q, L(E,1) != 0 => the same equality; L(E,1) = 0 => Sel_{p^infty} has corank >= 1. No surjectivity needed.
- Covers: p >= 11 for E semistable (ledger BSD.R01.FORM.SU), and many E with additive reduction at other primes as long as a multiplicative q with ramification exists. Not covered: no such q (e.g. every prime of N additive, N = prime square times...), p | N additive, supersingular p, p = 2.

### T-SS. Supersingular (Wan 2014 withdrawn; Sprung unpublished/conditional)
- BSTW Thm 1.3 / 1.5: E semistable, p > 2 supersingular, a_3 = 0 if p = 3 => Kobayashi's signed main conjecture; r_an <= 1 => p-part of BSD (rank 0 and rank 1; twists E^K with K prime to Np and primes of ordinary reduction too). This is the only theorem for supersingular p in the sources read. Checkable: N squarefree; p not dividing 2N; p | a_p (for p >= 5 this means a_p = 0; for p = 3, a_3 in {0,+-3}) with a_3 = 0 required.
- Not covered: E non-semistable at supersingular p; p = 3 with a_3 = +-3 (ledger uses a preprint, Castella-Liu-Wan, for rank 1 semistable and E[3] irreducible); p = 2.

### T-JSW. Jetchev-Skinner-Wan (rank 1, p-part)
- Theorem 1.2.1 (jsw2017.md): E semistable, r_an = 1, p >= 3 good, E[p] irreducible, (p = 3 supersingular => a_3 = 0) => ord_p( L'(E,1)/(Reg Omega_E) ) = ord_p( #Sha prod c_l ). [Dependency on withdrawn Wan 2014 in the supersingular input: re-source via bstw2024 Thm 1.5 for the twist.]
- Rank 1 alternatives not needing semistability: BSTW Theorem 1.9: any E, p not dividing 2N ordinary, E[p] absolutely irreducible, a prime l || N with E[p] ramified at l, r_an = 1 => p-part. BSTW Theorem 1.5: supersingular, E semistable, rank 1. Stein-Wuthrich Thm 9.1: good ordinary p, rho surj, r_an = 1, p-adic regulator nonzero (checkable by p-adic height computation) => upper bound ord_p #Sha <= ord_p #Sha_an.
- Case E[p] reducible in rank 1: ledger step BSD.R01.FORM.R1EIS (semistable, Eisenstein), not a lit source here.

### T-ISO. Cassels isogeny invariance (cassels1965.md)
- BSD(E,p) iff BSD(E',p) for Q-isogenous E, E' (including r, finiteness of Sha(E)(p), rationality of #Sha_an). Ledger: BSD.R01.FORM.ISO PROVEN (Milne ADT I Thm 7.3 with Remark 7.4). Use to reduce to the optimal curve or to any isogenous curve where a hypothesis holds (irr, no rational torsion, one Tamagawa number divisible by p, etc.).

### T-2. p = 2
- No Euler-system theorem. GJPST Thm 3.31 (N <= 1000) and Miller Thm 7.1 (N < 5000): 2-, 4-, 8-descent. For N < 10^4 a new descent computation is required for every curve with #Sha_an even (ord_2 #Sha_an <= 4 for N < 5000; for N in [5000, 10^4) this must be checked). A rank 0/1 curve with Sel^(2) and Cassels-Tate data giving #Sha[2^infty] exactly proves BSD(E,2).

### T-CM. CM curves
- Rubin Intro Thm (i) = Thm 11.1(i) (ledger: RUBIN revoke-check): E/Q with CM by O_K, h_K = 1, L(E/K,1) != 0 => E(K), Sha(E/K) finite and #Sha = u #E(K)^2 L(E/K,1)/(Omega Omega-bar), u in O_K[1/w]^x, normalisation: Omega O_K period lattice of a minimal model over K. Main conjectures only for p split, p not dividing w (Thm 4.1(i)); p inert/ramified: divisibility. Miller Cor 3.2: r_an = 0 CM => BSD(E,p) all p >= 5, and p = 3 iff 3 does not divide prod c_p (K != Q(sqrt-3)); Prop 3.3 (N < 130000). Rank 1 CM: Miller Thm 3.1(3), 4.5(2): odd p split in K => BSD(E,p); p >= 5 inert good => ord_p #Sha <= 2 ord_p I (Heegner index, D < -4). JSW Section 1.2: CM rank 1 follows from p-adic Gross-Zagier (Kobayashi 2013 Cor 1.4, up to Z[1/2N]^x per the zbMATH review recorded in the bib) + Rubin/Pollack-Rubin main conjectures. Ledger steps: BSD.R01.FORM.CM*, BSD.R2.SEL.CMCMP.*.

## 3. Decision table: which theorem closes which (E, p)

| (r, E, p) | Upper bound on Sha[p^infty] | Lower bound / equality | Hypotheses to check |
|---|---|---|---|
| any r, p = 2 | 2^k-descent | same | computation |
| r = 0, p odd, p good ordinary or p exactly dividing N with multiplicative reduction at p; E[p] irreducible; a multiplicative prime q != p with E[p] ramified at q | T-SU (Skinner Thm C) equality | q || N; p not dividing ord_q(Delta_min) suffices for ramification (Tate curve criterion as quoted in Stein-Wuthrich) |
| r = 0, good ordinary p >= 5, p not dividing N, surj, ord_p #Sha_an = 0 | T-KATO | trivial | p not dividing 6N; rho surj |
| r = 0, good ordinary, other | T-KATO + T-KOL(c,d) + descent | descent / Cassels square / visibility | per curve |
| r = 0, supersingular p, E semistable | T-SS (BSTW 1.5) equality | | a_3 = 0 if p = 3 |
| r = 1, semistable, p good, irr | T-JSW equality | | a_3 = 0 if p = 3 ss |
| r = 1, p not dividing 2N ordinary, irr, ramified at l || N | BSTW Thm 1.9 equality | | |
| r = 1, other good p | T-KOL (b)-(d) upper bound | need lower bound: p-adic height / descent / Cassels pairing | per curve |
| r = 0 or 1, E[p] reducible | descent (Fisher, Miller-Stoll, Creutz-Miller second descent) or ledger Eisenstein steps | | prime degrees of rational isogenies only (for N < 5000: 3, 5, 7, 11, 19, 43, 67 occur in Miller Section 8) and CM cases |
| CM | T-CM | | Rubin normalisation |
| Any, via isogeny | T-ISO | | choose the best isogenous curve |

## 4. Prior verifications: exactly what is covered

- GJPST 2009 (gjpst2009.md): E non-CM, N <= 1000, r_an <= 1, and p = 2, or p odd with E[p] irreducible and p not dividing any Tamagawa number. NOT covered: CM, E[p] reducible, p | c_l (all N <= 1000 left to Miller). Rank 2 (18 optimal curves) not covered (no Sha finiteness known). Abstract of the published version: up to odd primes dividing a Tamagawa number or the degree of a rational cyclic isogeny. Uses invalid Thm 3.5 for pairs in T of Thm 3.27/3.30 (repaired by LW).
- Miller 2011 (miller2011.md): E/Q (CM or not), N < 5000, r_an <= 1: BSD(E,p) for every p with E[p] irreducible; for E[p] reducible every pair except the 11 of Table 9. the paper states that this gives full BSD for 16714 of the 16725 curves of rank <= 1 and conductor < 5000 (17314 isogeny classes in all: 7914 of rank 0, 8811 of rank 1, 589 of rank 2, none higher; rank 2 is outside the statement).
- Creutz-Miller 2012 (creutzmiller2012.md): the 11 pairs (546f,7), (570l,5), (858k,7), (870i,5), (1050o,5), (1230k,7), (1938j,5), (1950y,5), (2370m,5), (2550be,5), (3270h,5) => Theorem 1.1: full BSD for all E/Q, N < 5000, r_an <= 1.
- Lawson-Wuthrich 2015 (lawsonwuthrich2015.md): repair of the GJPST/Miller Heegner-bound error; recomputed 42 curves (list in the file) and 121c2; asserts the N < 5000 result stands.
- Therefore, statable as: every E/Q with N < 5000 and r_an <= 1 satisfies full BSD [Creutz-Miller Thm 1.1 together with the Lawson-Wuthrich correction]. The new range is 5000 <= N < 10000 (all curves of rank 0 or 1 there, including CM), and nothing else in these sources covers it. Independent theory (BSTW, JSW, Skinner, SU) applies to N in [5000,10^4) for the (E,p) types listed in Section 2, but each application needs the per-curve checks listed.
- Rank >= 2 is outside the amendment and outside all three prior papers (Sha not known finite for any rank >= 2 curve, Creutz-Miller remarks).
- Not accessed: the journal versions of GJPST, Miller, Creutz-Miller (arXiv/draft versions only), Miller-Stoll (arXiv:1010.3334), Fisher's thesis, Cha's papers, Kolyvagin 1990, Cassels 1965, Zhang 2001/2004 (Gross-Zagier for even D), Yuan-Zhang-Zhang (book).

## 5. Open points to hand to the referee

1. 3-part for supersingular p = 3, a_3 = +-3, in ranks 0 and 1: only conditional/preprint sources (sprung.md); Rubin-type or descent routes (E[3] reducible) or direct 3-descent per curve are the alternative.
2. Ordinary p with E non-semistable and no prime q || N with E[p] ramified (e.g. all bad primes additive): none of T-SU, BSTW 1.9 applies; Kolyvagin-Jetchev-Cha-LW upper bound and descents (and Stein-Wuthrich p-adic criterion) are the remaining tools.
3. Rank 1 lower bound of Sha[p^infty] for E non-semistable: JSW needs semistability; BSTW 1.9 needs a ramified prime l || N.
4. The correct placement of the Tamagawa product in JSW Theorem 7.2.1(i) and the exact sign/period normalisations (Omega_E Neron vs minimal; real period with components) must be compared on the printed pages.
5. Skinner-Urban published numbering vs preprint numbering; JSW and Kato journal numbering; BSTW is a preprint (unrefereed).

## 6. Inputs M1-M7 (librarian findings for COVERAGE_SPEC Section 5)

Files added or updated: `mazur1978.md`, `zywina2015images.md`, `zywina2015surj.md`, `serre1972.md`, `ars2006.md`, `cesnavicius2018.md`, `cremonamanin.md`; updated `jsw2017.md`, `lawsonwuthrich2015.md`; new entries in `bsd-research/bib/refs.bib` (mazur1978, michaudjacobs2023, zywina2015images, zywina2015surj, cesnavicius2018, cremonamanin; notes extended for jsw2017 and lawsonwuthrich2015; agasheribetstein2006 and serre1972 already present).

### M5a. Mazur's isogeny theorem (GAP M5a): RECORDED, SECONDARY ONLY
- Statement (Mazur 1978, Invent. Math. 44, 129-162, Theorem 1, as quoted in arXiv:2209.03153v2 Theorem 1): a prime p for which some E/Q has a rational isogeny of degree p lies in {2,3,5,7,11,13,17,19,37,43,67,163}. Cyclic isogenies of degree N (Mazur, Kenku): N in {1,...,19} union {21,25,27,37,43,67,163}.
- NOT read: Mazur 1978 itself (closed access), Kenku's papers. A librarian with access should read Theorem 1 of the original before the paper cites it.
- Consequence for `irr(p)`: for p not in the list, no E/Q has a rational p-isogeny, so `ellisomat` only has to detect degrees in the list; p = 2 and the degrees 3, 5, 7, 11, 13, 17, 19, 37, 43, 67, 163 are the only ones for which irr(p) can fail.

### M5b. Surjectivity (GAP M5b): RECORDED, PROVED CRITERIA, SERRE PRIMARY NOT READ
- p >= 17: Zywina 1508.07661v2 Proposition 6.4 (iff form): rho_{E,p} surjective iff (p,j_E) not in scrS={(17,-17^2*101^3/2),(17,-17*373^3/2^17),(37,-7*11^3),(37,-7*137^3*2083^3)} and some prime q not dividing N p has a_q not 0 mod p and a_q^2-4q a non-zero square mod p. Proved there from Prop 2.1 (Serre, Mazur, Bilu-Parent-Rebolledo: non-surjective non-CM, p >= 17 outside scrS implies image in the normalizer of a non-split Cartan). Computable from a_q. For E CM the criterion does not apply (E non-CM is a hypothesis).
- p = 13: Prop 6.3(ii) (three a_q conditions), proof cites Serre 1972 Prop 19 (not read).
- p <= 11: Prop 6.1, tests on j_E (rational parametrisations), no a_q.
- A finite set S per curve outside which surjectivity holds: Zywina Theorem 1.2 (algorithm with a_i for primes of type I_0 or I_0^*, finite linear algebra over F_2), proved in the paper; the paper reports p_r <= 71 for all non-CM curves in Cremona's database to N <= 500000. No uniform bound for N < 10^4 is claimed. Quoted classical bounds (primary papers NOT read): Kraus, c(E) <= 68 rad(N) (1+log log rad(N))^(1/2); Cojocaru, c(E) <= (4/3) sqrt(6) N prod_{p|N}(1+1/p)^(1/2) + 1; Zywina Theorem 1.10 (no multiplicative prime): c(E) <= max{37, N^(1/2)}.
- Serre 1972 Proposition 21 and section 5.4: NOT found in any source read; the GDZ scan is a dead link, Springer is closed. They are NOT recorded (serre1972.md). Rules must not cite them.
- For p = 2 and CM: no a_q criterion recorded here; CM images are described in Zywina 1508.07660 Section on complex multiplication (not transcribed).
- Dependence: for p >= 17 the primary papers of Mazur (Borel case), Serre 1981 section 8.4 (S_4 case) and Bilu-Parent-Rebolledo (split Cartan normalizer) are quoted through Zywina only.

### M2 and GAP M11. Manin constant and optimality: RECORDED
- Optimal curve: ARS 2006 Appendix, Theorem 5.2 (p. 633): for all N < 60000 "the optimal curve in each class is the one whose identifying number on the tables [Cre] is 1 (except for class 990h where the optimal curve is 990h3)". Cremona's web file `docs/manin.txt` repeats this. The exception 990 is below 5000. So GAP M11 is closed for 5000 <= N < 10000 by a published theorem (computational proof).
- Manin constant 1 for optimal curves: ARS Theorem 2.6 (p. 619; conductor <= 130000, Cremona) and Theorem 5.2 (N < 60000, computational); Cesnavicius arXiv:1703.02951v3 Theorem 2.11: ord_p(c) = 0 for all p with p^2 not dividing N (so all squarefree N, all p), citing Cremona's c = +-1 for n <= 390000. Edixhoven 1991 Prop 2: c is an integer (as quoted in ARS Thm 2.2). Mazur 1978 Cor 4.1 as quoted in ARS Thm 2.3: p | c implies p^2 | 4N. ARS Thm 2.5 (Abbes-Ullmo): p | c implies p | N.
- A statement "the Manin constant is 1 for all optimal curves of odd conductor": NOT found in a source read as a theorem about odd conductor in general. What is available: Cremona's file says "c=2 is impossible when N is odd" (used in his proof; his file only), and for N in [5000, 10000) the computational Theorem 2.6/5.2 covers every optimal curve. A 2026 arXiv preprint (arXiv:2610.25672, Chi, Liu, Nie, "On the Manin Constant") claims c = 1 for every optimal curve; it is a recent unrefereed preprint, the statement was seen only through its abstract-level description and its deduction section, and it must not be cited as a theorem. For the S15 range it is not needed.
- Caveat for the paper: Theorem 5.2 of ARS is a computer verification; its code is not certified in the text.
- Non-optimal curves can have c > 1 (cremonamanin.md table: 10^3 < N < 10^4 has 6 curves with c = 3 and 29 with c = 2); never use c = 1 for a non-optimal curve.

### M7. Printed-page checks
- JSW 2017 Theorem 7.2.1(i): DONE on the published open-access PDF, printed p. 422, page image read. The Tamagawa product prod_l c_l(E) is in the denominator with Omega_E; hypotheses of (i): good or multiplicative reduction at odd p, rho_{E,p} irreducible, L(E,1) != 0; no surjectivity, no semistability, p = 3 allowed. GAP B2 resolved as far as the placement and hypotheses are concerned. The citation inside the paper for (i) is Kato via the reference numbered [39] (published numbering; the bibliography entry was not opened). Details in `jsw2017.md`.
- Lawson-Wuthrich Theorem 14: NOT done on the published page (Springer chapter closed access). Done on the author's copy dated 23 Sep 2015 (same text as arXiv v2). Exact torsion condition printed: "E is not isogenous to an elliptic curve over Q such that the dual isogeny contains a rational p-torsion point". Not settled by the page: (a) the definition of "the index of the Heegner point" (referred to Cha's paper, not accessed), (b) whether the bounded group is Sha(E/Q) or Sha(E/F) (the printed sentence says only "the Tate-Shafarevich group"). GAP C1 therefore stays open until Cha's paper is read; see `lawsonwuthrich2015.md`.
- Still open from the M7 list: Miller Theorem 3.1(3) for bad p (GAP CM; not in this dispatch), Cha (not accessed), BSTW (preprint).

## 7. Citation checks for step s15:cite (new items)
- silverman1990.md -- Silverman, Math. Comp. 55 (1990): primary NOT ACCESSED (publisher page blocked). Factor between Silverman's hhat and PARI ellheight/BSD normalisation is 2 (read in Gross-Silverman p. 264, Bruin, PARI docs); the M3/M4 constants are NOT verified; a weaker verified window is Gross-Silverman 1995 Prop. 3(6), p. 268: |hhat - h(x)/2| <= h(j)/6 + h(Delta)/6 + 1.07 (Silverman normalisation).
- manin1972.md -- Manin 1972 Theorem 3.5 (pp. 34-35) and 3.3 (p. 33): READ (page images). (1 + l - c_l) times the integral from alpha to i infinity of Phi lies in integral periods, l prime, l not dividing N, l = 1 mod (delta, N/delta); no Manin constant in the statement.
- cremona1997.md -- Cremona Section 2.8 (pp. 29-31), formulas (2.8.8)-(2.8.10): READ; case alpha = 0 only.
- simon2002.md -- Simon 2002: READ; computes the 2-Selmer group via 2-descent (E without 2-torsion); the paper says nothing about GRH. Also the exact PARI texts for ellrank ([r1,r2,s,L]) and bnfcertify/bnfinit.
- belabas2008.md -- BDF: preprint READ; Theorem 1.1 needs RH for class-group characters, Corollary 5.2 is unconditional; link to bnfcertify NOT verified.
- silverman_aec.md -- AEC Theorem X.4.2 locator only, book NOT ACCESSED. cassels1962.md -- locator only, text NOT ACCESSED, theorem number unverified.


## 8. Section S16 (step s16:lit)
- cps2006.md -- Cremona-Prickett-Siksek, J. Number Theory 116 (2006): Theorem 1 (h - hhat bounds, Table 1 constants a_v), Theorem 2; hhat is the BSD/Cremona normalisation = PARI ellheight = 2 x Silverman's; preprint numbering, published pages not checked.
- grosszagier1986.md (addendum) -- Chapter I (4.1)-(4.3), (6.4), (7.2); Chapter V (2.1): the height in Gross-Zagier is the BSD normalisation <P,P> (the PARI ellheight), not half of it; conclusion derived from the printed text, page images not viewed.
- simon2002.md (addendum) -- PARI 2.19.1 help for ellsaturation (index prime to all primes < B, no certification statement) and hyperellratpoints (there is no function ellratpoints).
- creutzmiller2012.md (addendum) -- Definition 6.1, Theorem 6.2, Definition 6.7, Remark 7.1; the paper has NO 2-power or 4-descent: only l = 3, 5, 7 isogeny descents.
- cremona1997.md (addendum, gap C5) -- Section 3.7 (3.7.1) and the real case; the script's disc > 0 and disc < 0 w1 formulas match; Im w2 for disc < 0 not in the book, checked numerically against PARI; bounds b_n <= AGM <= a_n not in the book. cohen1993.md -- Algorithm 7.4.7 NOT ACCESSED.
- mazurtate1987.md -- original NOT ACCESSED; Conjectures 4-6 and Darmon's Conjecture 2.4 as restated by secondary sources; reported numerical counterexamples (Llerena-Cordova 2024).
- mtt1986.md -- original NOT ACCESSED; p-adic BSD (Conjecture 1.3 of Balakrishnan-Mueller-Stein) including the exceptional zero case; tests: 16 rank 2 genus 2 Jacobians (p < 100), no elliptic curve rank 2 equality test located.
- darmon_refined.md -- original NOT ACCESSED; Conjecture 3.3 and Theorem 3.4 from Darmon's survey; no published numerical range located.

# gjpst2009 -- Grigorov, Jorza, Patrikis, Stein, Tarnita-Patrascu

## Bibliographic data
- G. Grigorov, A. Jorza, S. Patrikis, W. A. Stein, C. Tarnita(-Patrascu). Computational verification of the Birch and Swinnerton-Dyer conjecture for individual elliptic curves. Math. Comp. 78 (2009), no. 268, 2397-2425. doi 10.1090/S0025-5718-09-02253-4.
- URL read: the authors' pre-publication PDF, wstein.org/papers/bsdalg/bsdalg2.pdf (27 pages, header "Mathematics of Computation, Volume 00", i.e. a DRAFT, not the journal text), and the landing page wstein.org/papers/bsdalg/ (abstract of the published version; it states that "Lawson and Wuthrich's 2015 paper addresses a serious mistake in Lemma 5.4 of this paper" (arXiv:1505.02940), see lawsonwuthrich2015.md).
- Numbering below is the DRAFT's; journal numbering was not compared. The AMS page of the journal version could not be opened (access check page).

## What the paper covers (scope; exact)
- Abstract on the landing page (published version): "if E is a non-CM elliptic curve over Q of conductor <= 1000 and rank <= 1, then the full Birch and Swinnerton-Dyer conjecture is true for E up to odd primes that divide either a Tamagawa number of E or the degree of some rational cyclic isogeny with domain E."
- Draft Theorem 1.8: "Suppose that E is a non-CM elliptic curve of rank <= 1, conductor <= 1000 and that p is a prime. If p is odd, assume further that the mod p representation rho_{E,p} is irreducible and p does not divide any Tamagawa number of E. Then BSD(E,p) is true." Proof in the draft: "Combine Theorem 3.27, Theorem 3.31, and Theorem 4.4."
- Conductor range: N <= 1000 ONLY. CM curves excluded ("We exclude CM elliptic curves from most of our computations ... will be the subject of another paper"; reducible rho_{E,p} likewise). Rank 2 curves (18 optimal, N<=1000) are not covered. Manin constant: the 2005 talk notes by the last-named coauthor assume it is 1 for N <= 1000; the draft defines it in Definition 3.8 and cites Edixhoven for integrality; Jetchev Remark 1.2 (Abbes-Ullmo) gives p not dividing c when p does not divide N.
- Draft Conjecture 1.6 / Theorem 1.7 (Cremona): for all optimal E of conductor <= 1000, Sha(E) = 0 except 681B, 571A, 960D, 960N with #Sha_an = 4, 9, 4, 4 (Cremona's book computed #Sha_an for all N <= 1000).
- Draft Theorem 3.31: "If E is an elliptic curve with N <= 1000, then BSD(E,2) is true." (Cremona's 2-descent plus MAGMA FourDescent for the 3 curves with Sha[2] != 0.)
- Draft Theorem 4.3: N <= 1000, p not dividing 3N, E non-CM of rank 0, rho_{E,p} irreducible => BSD(E,p). Draft Theorem 4.4: non-CM, rank 0, N <= 1000, rho_{E,p} irreducible, p dividing no Tamagawa number => BSD(E,p). Draft Theorem 3.27 (rank 1) same hypotheses, N <= 1000. Draft Theorem 3.30 is the Kolyvagin-only rank 0 version with a table of exceptions (Proposition 3.22 table).
- So: GJPST proves BSD(E,p) for N <= 1000 and (p = 2) or (p odd, E non-CM, rho_{E,p} irreducible, p not dividing any c_l). The primes p with rho_{E,p} reducible or p | c_l are NOT covered in this paper (they are in Miller 2011 and Creutz-Miller 2012 for N < 5000).

## Theorems used (draft numbering), with hypotheses
- Thm 1.4 (Cassels): E, F Q-isogenous, p prime => BSD(E,p) iff BSD(F,p). Proof refers to Cassels 1965, Milne 1986, Jorza 2005.
- Thm 1.5 (Cassels): Sha(E)[p^infty] finite => its order is a perfect square (refs Cassels 1962, Poonen-Stoll 1999).
- Def 3.1 (Heegner hypothesis): K != Q(i), Q(sqrt-3), every prime dividing N splits in K.
- Thm 3.2 (Kolyvagin). "Let R = End(E/C) and F = Frac(R) (F = Q if E non-CM). If p is an odd prime unramified in F such that Gal(F(E[p])/F) = Aut_R(E[p]), i.e. Im(rho_{E,p}) is as large as possible, then ord_p(#Sha(E/K)) <= 2 ord_p([E(K) : Z y_K])." (K satisfies the Heegner hypothesis; y_K of infinite order is implicit in the section's setting.)
- Thm 3.3 (Cha): "If p does not divide D_K, p^2 does not divide N, and rho_{E,p} is irreducible, then ord_p(#Sha(E/K)) <= 2 ord_p([E(K):Z y_K])." (Cha 2003 thesis, Cha 2005 J. Number Theory 111; not accessed.)
- Thm 3.5 (the paper's own; Lemma 5.4 in its proof is WRONG, see lawsonwuthrich2015.md; DO NOT USE as stated). Statement: E non-CM, K Heegner, p odd with p not dividing #E'(K)_tors for every E' isogenous to E; then ord_p #Sha(E) <= 2 ord_p [E(K):Z y_K] unless disc(K) is divisible by exactly one prime l, in which case only valid if p != l. (Miller 2011 Theorem 5.3 copies it; Lawson-Wuthrich Theorem 14 is the corrected version.)
- Thm 3.9 (Gross-Zagier, as quoted): h(y_K) = sqrt(D)/c^2 * int_{E(C)} omega ^ i omega-bar * L'(E/K,1) for Heegner K (stated for D odd by GZ; general by Zhang 2004 Thm 6.1).
- Conjecture 3.10 (McCallum form of BSD for E/K): #Sha(E/K) = ([E(K):Z y_K] / (c prod_{q|N} c_q))^2.
- Prop 3.13/3.15: E(K) tensor Z[1/2] = (E(Q) + E^D(Q)) tensor Z[1/2]; if sign +1, E(K) is generated up to 2 by E^D(Q) and L'(E/K,1) = L(E,1) L'(E^D,1); if sign -1, by E(Q) and L'(E/K,1) = L'(E,1) L(E^D,1).
- Thm 4.1 (Kato, with Matsuno): "Let E be an optimal elliptic curve over Q of conductor N, and let p be a prime such that p does not divide 6N and rho_{E,p} is surjective. If L(E,1) != 0, then Sha(E) is finite and ord_p(#Sha(E)) <= ord_p(L(E,1)/Omega_E)." Cited: Kato 2004, Rubin 1998 Cor 8.9 (modified), Matsuno 2003; "rho" with bar in the source's notation means mod p (the surjectivity of the p-adic representation follows for p >= 5 from Serre, draft Theorem 2.7).
- Thm 2.1 (Mazur): E semistable and p >= 11 => rho_{E,p} surjective. Thm 2.3 (Cojocaru-Kani-Serre, uniform surjectivity bound). Prop 2.5 (Serre, a_l test for surjectivity). Thm 2.7 (Serre): p >= 5 good => mod p surjective iff p-adic surjective; Remark 2.8: fails for p = 3.
- Section 5 (proof of Thm 3.5), Lemma 5.7: p odd Kolyvagin hypotheses imply p does not divide #E(K)_tors (non-CM).

## Not accessed / caveats
- Journal version (numbering, final form of Theorem 1.8 and 3.5); Cha's papers; Kolyvagin 1990 primary text (see kolyvagin1990.md).
- Theorem 3.5 and everything in the paper that uses it (rank 1 pairs in T of Theorem 3.27, rank 0 pairs in T of Theorem 3.30) are affected by the Lawson-Wuthrich correction; see lawsonwuthrich2015.md for the repaired statement and the list of curves rechecked.

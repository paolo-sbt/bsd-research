# miller2011 -- R. L. Miller

## Bibliographic data
- Robert L. Miller. Proving the Birch and Swinnerton-Dyer conjecture for specific elliptic curves of analytic rank zero and one. LMS J. Comput. Math. 14 (2011), 327-350. arXiv:1010.2431 (v3, 21 Dec 2011, read in full as PDF text, 25 pages). Section/theorem numbers are those of arXiv v3.

## Main statement (exact)
- Abstract: "With computer assistance we have proved the formula for 16714 of the 16725 such curves of conductor less than 5000."
- Theorem 1.2: "Suppose E/Q is an elliptic curve of (analytic) rank at most 1 and conductor N < 5000. If p is a prime such that E[p] is irreducible then BSD(E,p) holds. If E[p] is reducible and the pair (E,p) is not one of the 11 pairs appearing in Table 9, then BSD(E,p) holds."
- Table 9 (remaining pairs, reducible mod p): (546f,7), (570l,5), (858k,7), (870i,5), (1050o,5), (1230k,7), (1938j,5), (1950y,5), (2370m,5), (2550be,5), (3270h,5). All 11 are completed in creutzmiller2012.md. Miller states 16714 of 16725 curves (rank <= 1, N < 5000; 17314 isogeny classes in all: 7914 rank 0, 8811 rank 1, 589 rank 2, none higher; rank 2 not covered).
- BSD(E,p) in the paper (Definition 1.1): (1) r = r_an; (2) Sha(E)(p) finite; (3) #Sha_an rational; (4) ord_p #Sha_an = ord_p #Sha(E)(p).
- Cassels invariance used: "by isogeny invariance of BSD(E,p) [Cassels 1965], focus on optimal curves."
- Caveat: Theorem 1.2 depends on Theorem 5.3 (a copy of GJPST Thm 3.5) which is incorrect as stated; the gap was repaired for N < 5000 by Lawson-Wuthrich (see lawsonwuthrich2015.md).

## Ingredients (exact statements, hypotheses as given in the paper)
- Thm 3.1 (Rubin, CM by O_K over K), Cor 3.2: E/Q with CM by K, r_an = 0 => BSD(E,p) for all p >= 5; if K != Q(sqrt-3), BSD(E,3) iff 3 does not divide prod_p c_p(E). Prop 3.3: rank 0, CM by K != Q(sqrt-3), N < 130000 => BSD(E,3). Thm 3.1(3): CM, r_an = 1: BSD(E/Q,p) for all odd p split in K. Thm 4.5(2b): CM by O_K, r_an = 1, p >= 5 inert of good reduction => ord_p #Sha <= 2 ord_p(I) for any Heegner index I = I_{Q(sqrt D)} with D < -4 Heegner. Prop 3.6: p of good reduction, p not dividing #O_K^x, inert => rho_{E,p} surjective (in the CM sense Aut_{O_K}(E[p])).
- Thm 4.1 (Gross-Zagier-Zhang): K Heegner for E: L'(E/K,1) = 2 ||omega||^2 h(y_K) / (c^2 u_K^2 |Delta(K)|), ||omega||^2 = int_{E(C)} omega ^ i omega-bar, 2u_K = number of roots of unity of K, h = absolute height (GZ's h is 2h here). "GZ proved for D odd, Zhang generalised."
- Thm 4.2 (Kolyvagin [Euler systems, Thm A]): if y_K non-torsion then E(K) has rank 1 (I_K finite), Sha(K,E) finite, c3 I_K Sha(K,E) = 0 and #Sha(K,E) | c4 I_K^2, c3, c4 positive integers "explicitly defined in [28]"; the PDF text layer reads "The primes dividing c4 are at most 2 and the odd primes p for which rho_{E,p} is surjective"; the negation may have been lost in the text layer (Gross 1991 Theorem 1.3 and GJPST Theorem 3.2 say the exceptional odd primes are those where the image is smaller than expected). Use the Gross formulation (gross1991.md); check the printed page before citing Miller on this point.
- Thm 4.4: r_an(E) <= 1 => y_K non-torsion for suitable K (infinitely many Heegner K; Waldspurger / Bump-Friedberg-Hoffstein / Murty-Murty), hence r = r_an, Sha finite, and for odd p unramified in the CM field with rho_{E,p} surjective: ord_p #Sha(E) <= 2 ord_p(I_K).
- Thm 5.1 (Kato + Matsuno): E optimal non-CM, p not dividing 6N, rho_{E,p} surjective, r_an = 0 => Sha finite and ord_p #Sha(E) <= ord_p(L(E,1)/Omega(E)).
- Thm 5.2 (Cha): r_an <= 1, p not dividing 2 Delta(K), p^2 not dividing N, rho_{E,p} irreducible => ord_p #Sha(E) <= 2 ord_p(I_K).
- Thm 5.3 (copy of GJPST 3.5; NOT valid as stated, see above).
- Thm 5.4 (Jetchev): if hypotheses of Thm 4.4, 5.2 or 5.3 apply to p then ord_p #Sha(E) <= 2 ord_p(I_K) - max_{q | N} ord_p(c_q); if p divides at most one Tamagawa number this equals ord_p #Sha_an. (Jetchev's own paper assumes only "p not dividing N, rho_{E,p} surjective"; extension to the hypotheses of 5.2 and 5.3 is Miller's statement, see jetchev2008.md.)
- Stein-Wuthrich algorithm (steinwuthrich2013.md) used for E with p non-additive, rho_{E,p} Borel or full: gives an upper bound of #Sha[p^infty].
- Section 7: Thm 7.1 BSD(E,2) for all N < 5000 (2-, 4-, 8-descent; T(E) = ord_2 #Sha_an <= 4 in this range). Thm 7.2 BSD(E,3) for all N < 5000 (3-descent; Tables 1-2; Stein-Wuthrich for 20 curves; 2366d and 4914n via an isogenous curve with #Sha_an = 1). Cor 7.3 rank 0 CM, N < 5000 => full BSD. Thm 7.4: optimal E with #Sha_an != 1 => BSD(E,p) for every p dividing #Sha_an (p <= 7 by Cremona's table; twelve curves with ord_5 = 2 (Table 3) and 3364c1 at p = 7). Thm 7.5: optimal rank 0, N < 5000, E[p] irreducible => BSD(E,p). Prop 7.6: (1155k, 7) (Wuthrich's proof via Kato's Theorem 17.4 over K = Q(sqrt-8) and non-split multiplicative reduction).
- Section 8: reducible E[p], N < 5000: 464 pairs after p < 5 and rank 0 CM are dealt with; (11a,5) by Mazur; 339 by Thm 5.3 (!), 103 by Fisher's thesis (5- and 7-descent), 8 by Miller-Stoll (arXiv:1010.3334), 11 left = Table 9.

## Not accessed
- Cha 2003/2005; Fisher's thesis; Miller-Stoll; Grigorov's thesis (Kato's Euler system and the main conjecture, Harvard 2005); computational tables (Tables 2-8 give Heegner discriminants and indices per curve).

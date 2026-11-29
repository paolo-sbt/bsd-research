# cremonamanin -- J. Cremona, Manin constants and optimal curves (ecdata documentation file)

## Bibliographic data and access
- File docs/manin.txt of the public repository JohnCremona/ecdata, read in full (137 lines) from https://raw.githubusercontent.com/JohnCremona/ecdata/master/docs/manin.txt . The text states a status "as of 26 November 2019"; the file has no date of its own. (An earlier path doc/manin.txt cited by Cesnavicius returns 404 now.)

## Statements, exact
- "For all conductors (levels) N up to 60000, and for specific levels up to 500000, we have computed the full modular symbol space for Gamma_0(N), and not only the plus space, in order to determine which curve in the isogeny class is the Gamma_0(N)-optimal one and to determine the Manin constants."
- "In the 'Cremona labels' of the curves in each isogeny class, curve number 1 is the Gamma_0(N)-optimal curve, with the following provisos: in class 990h the optimal curve is 990h3 (and not 990h1) ... for 16436 conductors above 400000 (as of 26 November 2019), the optimal curve has not yet been determined ..."
- "Concerning the Manin constant, the methods described in the paper (op.cit.) have been used to show that the Manin constant is 1 for every optimal curve. The theoretical results on the Manin constant c which we have used are: that c is an integer, that c=2 is impossible when N is odd, and that c=3 is impossible unless N is a multiple of 3." (op.cit. = ARS 2006 with its appendix.)
- Table for non-optimal curves (conditional on number 1 being optimal): Manin constant 1 for 3064436 curves, 2 for 225, 3 for 41, 4 for 2 (15a8, 17a4), 5 for 1 (11a3). Distribution by conductor: 10^3 < N < 10^4: six curves with c = 3, 29 with c = 2.
- The claims have no stated rigorous certificate beyond the cited appendix; the optimality heuristics are described as heuristic only for conductors above 400000.

## Use for S15
Range 5000 <= N < 10000 is far below 60000 where the optimal curve is rigorously determined and c = 1 (ARS Theorem 5.2). This file and ARS Theorem 5.2/2.6 give M11 and the Manin part of M2 for the optimal curve E0. The sentence "c = 2 impossible when N is odd" is a quoted tool, not a theorem we have read the proof of.

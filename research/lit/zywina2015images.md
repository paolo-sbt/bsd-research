# zywina2015images -- D. Zywina, On the possible images of the mod ell representations associated to elliptic curves over Q

## Bibliographic data
- David Zywina. On the possible images of the mod ell representations associated to elliptic curves over Q. arXiv:1508.07660v1 (31 Aug 2015). Preprint; no journal reference found. Text read: LaTeX source and PDF text (Sections 1.1-1.6, 1.11 and its proof, Proposition after it, Algorithm paragraph).

## Theorem 1.1 (ell = 2), exact
"Let E be a non-CM elliptic curve over Q. Then rho_{E,2}(Gal_Q) is conjugate in GL_2(F_2) to a subgroup of G_i if and only if j_E is of the form J_i(t) for some t in Q." with J_1(t) = 256 (t^2+t+1)^3/(t^2 (t+1)^2), J_2(t) = 256 (t+1)^3/t, J_3(t) = t^2 + 1728 (G_1 = {I}, G_2 of order 2, G_3 of order 3).
The analogous theorems for ell = 3, 5, 7, 11, 13 are stated in the same section (numbering in the v1 PDF: Theorems 1.2 to 1.8; not matched one by one here); the iff-criteria for ell <= 11 are restated, in a form usable as a test, in zywina2015surj.md Proposition 6.1.

## Theorem 1.11 (Mazur, Serre, Bilu-Parent-Rebolledo), exact
"Fix a prime ell >= 17 and let E be a non-CM elliptic curve defined over Q. If (ell, j_E) does not belong to the set {(17, -17*373^3/2^17), (17, -17^2*101^3/2), (37, -7*11^3), (37, -7*137^3*2083^3)}, then either rho_{E,ell} is surjective or rho_{E,ell}(Gal_Q) is conjugate to a subgroup of N_ns(ell)."
Proof as printed (summary): maximal subgroups of GL_2(F_ell) with determinant F_ell^x are B(ell), N_s(ell), N_ns(ell) and (ell = 3,5 mod 8) the S_4 group H; the S_4 case is excluded by Serre [MR644559, section 8.4]; N_s is excluded by Bilu-Parent-Rebolledo [arXiv:1104.4641]; B(ell) by Mazur [MR482230]; X_0(17), X_0(37) each have two non-cuspidal non-CM rational points, which give the four listed j-invariants. (Primary papers of Serre 1981, BPR and Mazur are not read here.)
Conjecture 1.12 (not a theorem): rho_{E,ell} is surjective for every non-CM E and ell >= 17 with (ell,j_E) outside the set.

## Complex multiplication
The section "Complex multiplication" of this paper gives the images for CM curves; not transcribed (not needed: CM classes are handled by CM rules in COVERAGE_SPEC).

## Use for S15 (M5b)
Only the "if" direction at ell >= 17 is needed and is proved in zywina2015surj.md Proposition 6.4 from Theorem 1.11 of this paper.

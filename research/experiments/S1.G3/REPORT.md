# S1.G3 report (items A0-A3; item B not attempted, it waits for S1.G4)

Tools: PARI/GP 2.19.1 (realprecision 38; a 60-digit rerun of A2 agrees to at least 70 digits), Python 3 with exact integer arithmetic (A0). Scripts and raw outputs are in this folder.

## A0 (Lemma T): CONSISTENT
- Parts (a), (b), (c): `a0_lemmaT.py`, output `a0_lemmaT.out`. For D in {-43, -163, -15, -23} and every n <= 10^5 with gcd(n,D)=1 (97675, 99387, 53333, 95653 values), T_0, T_1, T_2 were computed from the definition as exact integer coefficients of the monomials 1, log p, log p log q (divisor sums with the Kronecker symbol; log n - 2 log d expanded over the primes of n), and compared with the right sides of (a), (b), (c); T_0(n_S) on the right was itself computed from the definition. Zero violations. This is an exact verification for the stated range (no floating point).
- Part (d): `a0_hilbert.py`, output `a0_hilbert.out`. N=389, all n <= 10^4 with gcd(n,DN)=1 (9743, 9914, 5320, 9542 values), both signs. Ramification set of (D, -nN) and (D, nN) computed with Hilbert symbols at every prime dividing 2DnN: the ramified primes not dividing D are exactly {N} union I(n) (0 mismatches); the product-formula parity is consistent with infinity ramified exactly for -nN (0 failures); for the primes p | D: for m = 1..4, whenever a = m|D| -/+ nN > 0 is represented by the principal form x^2+xy+((1-D)/4)y^2 (gcd(a,D)=1 holds automatically), the algebra (D, -/+ nN) is unramified at every p | D (5235, 3718, 2789, 6611 tests, 0 failures). Range tested for m is 1..4 only; D | n is not tested (outside the hypothesis gcd(n,D)=1).

## A1 (Gross-Zagier constants on 37a1, P=(0,0)): CONSISTENT
`a1_gz.gp`, `a1_gz.out`.
- Height normalisation: PARI `ellheight` is the BSD-normalised canonical height hat h_Q: hat h_Q(P) = 0.0511114082399688... = L'(E,1)/Omega (Omega = 2*omega_1 since Delta>0, c_37=1, no torsion). Used hat h_K = 2 hat h_Q = 2*ellheight.
- ||omega_E||^2 = int_{E(C)} |omega ^ conj(omega)| = 2 * covolume of the period lattice of the Neron differential (minimal model) = 14.676265481579153478141442006664611176.
- Results (x_D = L'(E,1) L(E^D,1) u^2 |D|^(1/2) / (||omega_E||^2 hat h_K(P)), u = 3 for D=-3, else 1):
  - D=-7: L(E^D,1)=1.85307619180610465026..., x_D = 1 (error 0 at 38 digits)
  - D=-11: L(E^D,1)=1.47824341729298014269..., x_D = 1
  - D=-3: L(E^D,1)=2.83062063915732716349..., x_D = 9 = 3^2 (here u^2 = 9; without the factor u^2 the value is 1)
- In all three cases L(E^D,1) != 0 (analytic rank of E^D is 0, 37 splits: kronecker(D,37)=1). Each x_D is the square of an integer (1, 1, 3), to 36+ digits. So the form of (6.5) used here (with ||omega||^2 as above and hat h_K = 2 hat h_Q) is consistent with Manin constant 1 and Heegner point y_K = P up to sign (D=-7,-11) and y_K = 3P (D=-3).

## A2 (targets of C2.a on 389a1, y^2+y=x^3+x^2-2x): CONSISTENT
`a2_targets.gp`, outputs `a2_prec38.out`, `a2_prec60.out`.
- P_1=(-1,1), P_2=(0,0): height matrix [[0.686667083305586585723..., -0.268478098806726000093...],[., 0.327000773651604951843...]], Reg_Q = 0.152460177943143751624324757049455823 (matches the tabulated regulator). Generation of E(Q): `ellsaturation` at all p <= 1000 returns the saturated basis (0,0),(1,-1) with the same regulator, index 1; so the lattice is saturated at p <= 1000, and E(Q) has this regulator exactly when no index divisible by a larger prime exists (not proved here; the BSD test s_E = 1 below is consistent with index 1). Torsion trivial, c_389 = 1.
- Omega_E = 2*omega_1 = 4.98042512171011015064...; ||omega_E||^2 = 9.82009198223078035253666528248241367 (2*covolume). L''(E,1) = 1.51863300057685354046038521578944404 (L(E,1), L'(E,1) vanish to 1e-41).
- s_E = L''(E,1)/(2 Omega_E Reg_Q) = 1 (error < 1e-37 at 38 digits, 2e-77 at 60 digits).
- Table (R_K = 4 Reg_Q; all rationals identified with height < 10^4 and error < 10^-30; errors at 60 digits are below 10^-74):

| D | h | u | L(E^D,1) | t_D | pi_D | Q(D) | Q(D) |
|---|---|---|----------|-----|------|------|------|
| -43 | 1 | 1 | 10.8247385000708025350... | 18 | 2 | 9 | 3^2 |
| -163 | 1 | 1 | 39.5362344800144564857... | 128 | 2 | 64 | 8^2 |
| -15 | 2 | 1 | 2.03640194165301961254... | 2 | 2 | 1 | 1^2 |
| -23 | 3 | 1 | 1.64454292605314110983... | 2 | 2 | 1 | 1^2 |
| -3 | 1 | 3 | 4.55353317104870914913... | 2 | 2 | 9 | 3^2 |
| -8 | 1 | 1 | 2.78845819897669490813... | 1 | 4 | 1 | 1^2 |
| -47 | 5 | 1 | 7.9e-42 (zero) | - | - | - | - |

  (D=-8 is even, outside the odd hypothesis; reported separately. The check L''(E,1)=1.5186 and L(E^{-43},1)=10.82 asked for in the notebook is reproduced.)
- Identity Q(D) = s_E t_D pi_D u^2/4 holds to 4e-37 (38 digits) in every case (it is an algebraic identity once the definitions are fixed, so it is a consistency check of the code; the content is the rationality of the four quantities).
- t_D against Tamagawa numbers and torsion (Omega_{E^D} = int over E^D(R) of the Neron differential of the minimal model; ellglobalred global Tamagawa product c, torsion order |T| = 1 in all cases): t_D |T|^2 / c = |Sha|-prediction: D=-43: 18/2 = 9; D=-163: 128/2 = 64; D=-15: 2/2 = 1; D=-23: 2/2 = 1; D=-3: 2/2 = 1; D=-8: 1/1 = 1. All are perfect squares, as BSD requires for the rank-0 twist (the values 9 and 64 are the predicted orders of Sha(E^{-43}), Sha(E^{-163}); this is a prediction of BSD for the twist, not a proved statement).
- pi_D = Omega_E Omega_{E^D} |D|^(1/2) / ||omega_E||^2 = 2 for all odd D tested and 4 for D=-8.
- Q(D) is a perfect rational square in every case (3^2, 8^2, 1, 1, 3^2, 1); so no power of 2 is needed. Note for D=-3 the factor u^2=9 is what makes Q(-3)=9.
- D=-47: L(E^D,1) = 7.9e-42 and L'(E^D,1) = -3.5e-41 vanish numerically, L''(E^D,1) = 13.092020868171...; so E^{-47} has analytic rank 2 (numerically) and L(E/K,s) = L(E,s)L(E^D,s) vanishes to order 4 at s=1. Q(-47) is not defined (the order-2 target is outside Setting P, as expected).

## A3 (spectral coefficients): PENDING (requests R22-R27, jobs in `jobs/`)
Method (validated here):
- Eigenforms: `mfinit([389,2],0)`, the 5 Galois orbits (dimensions 1, 2, 3, 6, 20), all 32 complex (real) embeddings via `lfunmf`.
- L(g,s) from `lfunmf`; L(g x eps,s) by `lfuntwist` with the root number set to w(g) eps(-N) (conductor read back: 719261 for D=-43). Check: for g=389a1 and D=-43 this gives L(E^D,1)=10.8247385000708... and Lambda''(g/K,1) = 6965.119418183588946806... = N|D|/(4 pi^2) L''(E,1) L(E^D,1) to 38 digits.
- Taylor series of Lambda(g/K,s) at s=1 to order 2 via `lfun(L, 1+t+O(t^3))`, so Lambda, Lambda', Lambda'' come from one evaluation.
- Petersson norm (g,g) = int_{Gamma_0(389)\H} |g|^2 dx dy. `mfpetersson` is too slow at this level. Instead (g,g) = N L(Sym^2 g,2)/(8 pi^3), from the Rankin-Selberg residue (volume pi(N+1)/3 and the Euler factor 1/(1-N^(-w)) of the Dirichlet series at N, Sym^2 with conductor N^2, gamma factors [0,0,1], weight 3, root number 1; Euler factors 1-(a_p^2-p)x+p(a_p^2-p)x^2-p^3x^3 for p != N). Calibration: for 389a1 this gives 4.97491671558126821786100097139148709, identical to deg(phi) ||omega||^2/(8 pi^2) with the modular degree 40 (error 2e-38; `a3_normcheck.out`), and the functional equation of this Sym^2 series holds to 128 bits. The constant is therefore tied to Manin constant 1 and to the stated definition of ||omega||^2.
- Smoke test (D=-43, orbits 1 and 2, 3 embeddings): Lambda'(g/K,1) < 6e-58; b^(0) vanishes on these (root number -1) as it must.
- Order of work: R22, R23 (Petersson norms, tags a, b), R24-R27 (Lambda data for D=-43 and D=-163, tags a, b). Then run from the session folder:
  `python3 bsd-research/research/experiments/S1.G3/a3_post.py 43 a,b` and `... 163 a,b`
  which writes `a3_b_D43.txt`, `a3_b_D163.txt` (b^(0)(m), b^(2)(m), m<=40, 38 digits), checks Lambda'(g/K,1)=0 on all 32 forms, identifies b^(0)(m)/b^(0)(m_0) as rationals (height < 10^6, 10^-30), and tests b^(0)(m_0) pi^a |D|^(b/2) for rationality. Verdict to be written after those outputs.

# 2026-11-29: items C0, B0, B1, B2 (controls (17,-7) and (37,-43); N=389 not run)

Tools: Python 3 exact integers (C0); PARI/GP 2.19.1 at 38 digits (B0, B1); C (double precision, compensated sums) and mpmath (B2). Scripts and raw output are in this folder (`b2raw/` holds the X<=1e7 series output). The N=389 pairs are not covered here: they need the A3 data (R24-R27 still queued when this was written), so B0/B1/B2 are untested at N=389.

## C0 (T_1 = w_1*T_0, T_2 = w_2*T_0): CONSISTENT
`c0_levelraising.py`, output `c0_levelraising.out`. For D in {-43,-163,-15,-23,-7} and every n <= 10^5 prime to D (97675, 99387, 53333, 95653, 85715 values), T_1(n), T_2(n) were computed from the definition as exact integer coefficient vectors on the monomials log p, log p log q, and compared with sum_{e|n} w_k(e) T_0(n/e), where w_1=(1-eps)Lambda, w_2=w_1*w_1+(1+eps)Lambda log, T_0(n/e) from the definition, w_1*w_1 as an exact Dirichlet convolution of polynomials in the logs. Zero mismatches in all five cases. Exact arithmetic, no floating point.

## B0 (order 0), controls: CONSISTENT on (17,-7) and (37,-43); not run at N=389
Scripts `b_spec.gp` (spectral side), `b_kernel.gp` (kernel side), `b_normcheck.gp`; outputs `b_spec_*.txt/log`, `b_kernel_*.txt/log`, `b_normcheck.out`.
- Hypotheses checked in the log: N=17 and 37 prime, kronecker(D,N)=-1, delta=7 resp. 43 prime, h=1 (u=1). dim S_2(Gamma_0(17))=1, dim S_2(Gamma_0(37))=2; the eigenforms are rational (curves 17a1; 37a1, 37b1).
- Petersson norms by the method validated in A3, (g,g)=N L(Sym^2 g,2)/(8 pi^3); calibration at the control levels (`b_normcheck.out`): agrees with deg(phi) ||omega||^2/(8 pi^2) (Manin constant 1) to 38 digits for 17a1 (deg 1), 37b1 (deg 2, root number +1) and 37a1 (deg 2, root number -1).
- Lambda'(g/K,1)=0: max |Lambda'| over the forms 2.4e-38 (N=17), 7.5e-37 (N=37), at working precision 38 digits.
- b^(0)_D(m)/(2N sqrt(delta)) against r(m)+sum_{0<n<m delta/N} tau_0(n) r(m delta-nN) - 12 sigma_1(m)/(N-1), all m<=40 with gcd(m,N)=1 (38 values for N=17, 39 for N=37; the finite range includes n with delta|n and, for N=37, n=37): max difference 2.9e-38 (17,-7) and 4.7e-38 (37,-43). Agreement to 37 digits for every m. Also P_m(0)=12 sigma_1(m)/(N-1) agrees to 1e-37.
- Verdict for the controls: CONSISTENT. At N=389 the item is UNTESTED (waits for A3).

## B1 (data, no verdict)
Files `b_kernel_17_7.txt`, `b_kernel_37_43.txt`, 38 digits, one line per m<=40 with gcd(m,N)=1. Columns: m, b0/(2N sqrt(delta)), K0 right side, ell_m''(0), F_fin(m)/(2N sqrt(delta)) = (sqrt(delta)/pi) r(m) ell_m''(0) + sum r(m delta-nN) tau_2(n), kappa-sum = sum r(m delta-nN) tau_0(n) kappa(x_n), P_m(0), P_m'(0), P_m''(0), rho(m), b^(2)_D(m)/(2N sqrt(delta)). Here rho(m) = (b^(2)_D(m)-F_fin(m))/(2N sqrt(delta)) - kappa-sum + P_m''(0), the quantity that K2 equates with lambda(m). Selected values (16 digits):

(N,D)=(17,-7): m | F_fin/(2N sqrt(delta)) | kappa-sum | P(0) | P'(0) | P''(0) | rho
- 1 | 2.654083731194808 | 0 | 0.75 | -2.883018625021708 | 12.48682522028424 | 10.7249336386729
- 2 | 6.323944655543374 | 0 | 2.25 | -9.688776645905041 | 46.89525962834974 | 39.6791228232229
- 3 | 0 | 11.20600810688973 | 3 | -13.179992933089 | 66.23742652320624 | 55.0314184163165
- 5 | 0.9609060278364028 | 16.72790877852699 | 4.5 | -19.7122686187814 | 101.2519804131004 | 81.77878130757007
- 7 | 6.517671457407636 | 36.19553160594416 | 6 | -25.98301422375663 | 133.6946814962443 | 94.55024703122634
- 11 | 22.76323015227591 | 31.79493204226056 | 9 | -38.19306640945805 | 194.744314790654 | 140.1861525961175
- 13 | 7.687248222691223 | 56.72904195975431 | 10.5 | -44.20968478649621 | 224.1316357822027 | 157.9309613005902

(N,D)=(37,-43):
- 1 | 16.58202329587353 | 0 | 0.3333333333333333 | -0.7747833960809194 | 3.960910242657909 | 1.187888934357917
- 2 | 0 | 5.365512115756559 | 1 | -2.786448308616055 | 14.67149045268392 | 2.394627572247812
- 3 | 0 | 13.34820134177818 | 1.333333333333333 | -3.831541776769084 | 20.85765249167712 | 7.495751608113368
- 5 | 7.687248222691223 | 8.218663921294689 | 2 | -5.721658984774916 | 32.20704506756274 | 9.389782158897279
- 7 | 19.87124838939217 | 9.962835513691544 | 2.666666666666667 | -7.495540601350897 | 42.76667251387218 | -0.8764133767850638
- 11 | 53.21732380611467 | 37.74564306317188 | 4 | -10.89599760150328 | 62.62885633592702 | -14.55250762935714
- 13 | 63.0330079730147 | 0 | 4.666666666666667 | -12.55693378344056 | 72.17381770146568 | -39.1838474571636

Side check (`b1_closedforms.gp`, `b1_closedforms.out`): the closed forms of lambda_1, lambda_2 and ell_m''(0) in Sections 1 of the S1.G4 file agree with the series definitions of P_m(tau), ell_m(s) to 1e-37 (m in {1,2,3,6,10,12} and the two pairs; ell'' for all m<=40).

## B2 (series, lambda(m) against rho(m)): INTERIM, controls only; final verdict waits for R28, R29
Code: `b2_series.c` (X<=1e7), `b2_series2.c` (segmented, X up to 3e8), `b2_analyze.py`, `b2_report.py`; results `b2_results.txt` (m in {1,2,3,5,7,11,13}) and `b2_results_ext.txt` (all m<=40 prime to N). Series: sum_{n<=X} r(m delta+nN) tau_1(n) Theta_sigma(x_n), with Theta_sigma(x)=sum_{k>=0} t^{sigma+k+1}/(sigma+k+1), t=1/(1+x) (checked against the defining integral and against a direct GP evaluation of the whole truncated sum for n<=3000, three (N,m), relative error 1e-15; and the sum over n in (9.99e6, 9.992e6] against GP, 1e-12). Tail: closed form from the density A(log t+B'+1) with the predicted A=N P_m(0)/(m delta) and B'=P_m'(0)/P_m(0)-log(delta/(4 pi N))+gamma, expanded in 1/t to six terms. M1: R_m(sigma) at 12 values sigma in [0.005,0.1], extrapolated to sigma=0 by a least-squares polynomial (degree 4; degrees 3 and 5 give the extrapolation error `err_deg`, 7e-5 to 5e-3), X in {1e6,3e6,1e7}; lambda(m) = mean over X, err(m) = spread over X.
Findings at X<=1e7:
- No sign of a pole: R_m(sigma) is smooth down to sigma=0.005 with the predicted P_m(0), P_m'(0); fitted against predicted density (X in [1e6,1e7]): A within 1e-3 relative, B' within about 0.02 for N=17 and 0.08 for N=37 (fluctuations of the partial sums; no trend). Example (17,-7), m=1: A 1.82143 / 1.82092, B' 0.15152 / 0.15635.
- Agreement of lambda(m) with rho(m): (17,-7), m=1: lambda=10.7269, rho=10.72493; m=2: 39.6809, 39.6791; m=5: 81.7962, 81.7788; m=13: 157.941, 157.931. (37,-43), m=1: 1.18633, 1.18789; m=7: -0.8853, -0.8764; m=13: -39.2426, -39.1838. In the 77 pairs (pair, m<=40) |rho-lambda|/err has maximum 2.23 (N=17) and 0.82 (N=37), so |rho-lambda| <= 3 err holds for all m tested; relative discrepancy about 1e-4. Window averages of the sharp-cutoff estimator over X in [5e6,1e7] (N=17,m=5: 81.7811; N=37,m=13: -39.202) are closer but still fluctuate at the 1e-2 level for the larger m.
- err(m) is NOT <= 1e-3: err ranges from 2.2e-3 (m=1, N=17) to 0.15 (m=13, N=37) for the seven m of the notebook (0.5 at the worst of all m<=40). By the letter of the criterion this is short of CONSISTENT. The sharp-cutoff fluctuation scales roughly like X^(-1/2); R28 and R29 (X=3e8, 5e6-spaced checkpoints) are queued to see how far it goes. Not claimed: err<=1e-3 at larger m.
- Discrimination of the five wrong-constant variants (shift in rho for the stated alternative; both signs give |shift|): in `b2_results.txt`; counting m with shift >= 10 err(m) (err = X-spread at X<=1e7): all m<=40, (17,-7): V1 18, V2 38, V3 38, V4 36, V5 38 of 38; (37,-43): V1 8, V2 39, V3 39, V4 36, V5 38 of 39. For the seven notebook m: (17,-7) V1 4, V2 7, V3 7, V4 5, V5 7; (37,-43) V1 3, V2 7, V3 7, V4 5, V5 6. V1 is blind when r(m)=0 and V4 when the finite range is empty; on the extended list every variant is excluded for at least 8 m. V5 is taken as the finite-part shift 2P'(0)g_1+2P(0)g_2 from 1/((4 pi m)^(-s) Gamma(1+s)) = 1+g_1 s+g_2 s^2 (without the factor the regularised series has a leftover 1/sigma pole).
- M2 (sigma in [1,3], 24 Chebyshev nodes, X=1e7, density tail, Chebyshev least squares of degree 8-14 extrapolated to 0): only a coarse cross-check; lambda about 2% from rho at small m for N=17 (m=1: 10.87-11.00 against 10.72), unstable in the degree for the larger m and for N=37 (m=13: between 5 and -30 against -39). Not usable at the 1e-3 level; no tail bound of Section 8(c) beyond the density model was attempted (not rigorous).
Interim reading: REFUTED is excluded (no stable discrepancy larger than 10 err at any m; the maximum is 2.2 err). CONSISTENT in the sense of the notebook (err<=1e-3) is not reached at X<=1e7. Final verdict for B2 after R28, R29: process with `python3 research/experiments/S1.G3/b2_report.py` (it reads `b2big/` automatically).

# Referee report: `bsd-research/proof/s15/LEMMAS_S15.md` (step s15:lemmas)

Read in full: `bsd-research/proof/s15/LEMMAS_S15.md`; `bsd-research/research/s15/REFEREE_GAPS.md`;
the accepted inputs `bsd-research/proof/steps/BSD.R01.FORM.RAT1.md` (Lemmas 1-4, Steps 5-7,
Normalisations) and `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`; the lit files ars2006, manin1972,
grosszagier1986, grosszagier1986ch4 (Chapter V and the Chapter I comparison), gross1991, miller2011,
simon2002, cremona1997, silverman1990, silverman_aec, belabas2008, cassels1962; the script
`bsd-research/scripts/sel10k_2part.gp` (header and code); and, for the data conditions,
`bsd-research/scripts/s15_period.py`, `s15_index.py`, `s15_p2.py`, `s15_coverage.py`,
`bsd-research/research/s15/COVERAGE_SPEC.md`, `bsd-research/research/s15/INPUTS_RUN.md` and the
columns `class`, `curve`, `ainvs` of `bsd-research/data/sel10k/sel10k_2part.csv` and
`bsd-research/data/lbcert/lb_*.csv`. Every algebraic step of Lemmas N, P, R0, R1a, T, GZ1, S2, R1b was
recomputed by hand.

## Summary of verdicts

| lemma | verdict |
|---|---|
| N (shape of the lattice) | ACCEPT |
| P (parametrisation of E0) | ACCEPT |
| R0 (rank-0 denominator) | ACCEPT (one editorial line, item R0.e below) |
| R1a (twist datum) | ACCEPT |
| T (twist model, minimality, periods) | ACCEPT |
| GZ1 (corrected Gross-Zagier identity) | ACCEPT for w(E0) = -1 and odd p (editorial: SF5 over K) |
| S2 (2-descent and the 2-part) | ACCEPT |
| S2, "Rule for the coverage table (rank 0)" | REPAIR: add the same-curve condition and n0 != 0 (item S2.r) |
| R1b (rank-1 2-part, conditional) | ACCEPT as a conditional deduction; it closes nothing |
| (D1)-(D4) descent contract | ACCEPT as stated assumptions (quotes match simon2002.md) |

| gap id | effect |
|---|---|
| M2 | closes after repair R-SAME (script side, no new mathematics) |
| GZ1 | closes after repairs R-VAN and R-R0 (script side); the lemma itself is accepted |
| S2LEM (P2, rank 0) | closes after repair R-SAME and R-N0 in `s15_p2.py` |
| rank-1 2-part | stays open |

Strategy verdict: PROGRESS (see the last section).

## Lemma N: ACCEPT

(a) Im(Lambda) is contained in (Omega_2/2)Z because lambda - conj(lambda) is in Lambda cap iR; xi(z) is
real iff 2 Im z is in Omega_2 Z; the two cases give iota = 1, n_inf = 2 (rectangular lattice) and
iota = 2, n_inf = 1 with lambda_0 = (Omega_1 + i Omega_2)/2. The argument that Re(lambda_0) is not in
Z Omega_1 is right. (b)-(d) follow. (c) |dz ^ conj(dz)| = 2 dx dy, so ||omega||^2 = 2 area. The
normalisation of the source is fixed independently by two printed facts: Ch. I (6.5) defines
||omega_f||^2 as the integral of omega_f ^ i conj(omega_f), and Ch. V p. 310 prints
||omega||^2 = c^2 ||omega_f||^2/deg(pi); pulling back along pi shows that the integrand |omega ^ conj(omega)|
of (2.1) is i omega ^ conj(omega) = 2 dx dy. So the alternative reading of RAT1 Lemma 4 (factor 1) is
excluded. Lemma N sharpens RAT1 Lemma 4 (iota divides 4) to iota n_inf = 2, consistently.

Check against the period script: `s15_period.py` returns w1 = Omega_1 and, for disc < 0, Im w2 = Omega_2/2
(the second basis vector is (Omega_1 + i Omega_2)/2), so area = w1 Im w2 and Omega = n_inf w1 agree with
Lemma N(b); `sel10k_2part.gp` `s2_periods` doubles Im w2 for n_inf = 1, which is Lemma N(d).

## Lemma P: ACCEPT

psi^* omega_{E0} = a omega_{E_opt} with a in Z by SF4 and SF1, the same for the dual, ab = n, c_0 = a c_opt.
Correct. Hypothesis (i) is ars2006 Theorem 2.6 (p. 619), quoted exactly; its computational nature
(Theorem 5.2, p. 633) is stated, as REFEREE_GAPS Section 1 required. Hypothesis (ii): ars2006 Theorem 5.2,
quoted exactly; 990h is below the range. For E0 = E_opt (the only case used by the coverage) Lemma P is
trivial and needs neither SF1/SF4 nor `ellisomat` (CITE-GAP C2 is then not used).

## Lemma R0: ACCEPT

RAT1 Lemma 3 is proved for an arbitrary covering pi with pi^* omega = c 2 pi i f dz (its proof uses only
Lemma 2(b) for that pi), every r in Q and every prime p = 1 mod N. With pi = pi_0, g I(0) is in
c_0^{-1} Lambda, I(0) is real, so c_0 g L(E0,1) is in Z Omega_1 and M0 g L(E0,1)/Omega_1 is in Z; with
Omega_{E0} = n_inf Omega_1 this is x = n0/(n_inf M0 g). The pinning sentence is immediate. The
attribution to manin1972 Theorem 3.5 (pp. 34-35, "all l = 1 mod N" are admissible) matches
`bsd-research/research/lit/manin1972.md`, including the remark that the Manin constant does not occur
in the source. `s2_gcd_card` computes g over the first 20 primes p = 1 + kN, as in Remark (1).

R0.e (editorial, not blocking): the identity I(0) = -L(f,1) is cited as "RAT1 Lemma 2(c) with the trivial
character". Lemma 2(c) is stated for a primitive odd quadratic character. Write instead: "by the
computation of RAT1 Lemma 2(c) with m = 1 and no Gauss sum: L(f,1) = 2 pi times the integral of f(iy)
over (0, infinity) = -I(0)".

## Lemma R1a: ACCEPT

RAT1 Lemma 1 (L(E0^D,s) = L_eps(f,s), using only D odd fundamental and gcd(D,N) = 1) and Lemma 2(c)
(G_eps = eta i sqrt|D|, L_eps(f,1) real) give X = -eta i sqrt|D| L(E0^D,1), purely imaginary; RAT1
Lemma 3 at the cusps a/|D| gives c_0 g X in Lambda cap iR = Z i Omega_2. Correct, and independent of the
root number. The remark identifying q_1 with n_inf x_D is Lemma T(e).

## Lemma T: ACCEPT

(a) Checked: D = 1 mod 4 gives integrality of a2', a4', a6'; b2' = D b2, b4' = D^2 b4, b6' = D^3 b6,
b8' = D^4 b8, c4' = D^2 c4, Delta' = D^6 Delta. (b) With X = Dx the right side of W_D is D^3 times that
of E; conjugation changes the sign of 2y + a1 x + a3, which is negation; phi^* omega_E = sqrt(D) omega_W.
(c) Minimality: for p | D, ord_p Delta(W_D) = 6; for p not dividing D, the sandwich
ord_p Delta_min(E) <= ord_p Delta(W'') = ord_p Delta_min(E^D) <= ord_p Delta(W_D) = ord_p Delta_min(E) is
correct (it needs only that the twist construction applies to any integral model and that the double
twist is Q-isomorphic to E). (d), (e) correct; n_inf(E^D) = n_inf(E) by Lemma N(a). The result agrees with
the printed identity of grosszagier1986ch4 Ch. V p. 312 (Omega = Omega_1, Omega' = Omega_2/sqrt|D|). The
re-derivation (K30) is justified: the source asserts the identity without proof and for a different,
in general non-minimal, model.

## Lemma GZ1: ACCEPT (w(E0) = -1, odd p)

(a) The Heegner hypotheses: checked, including D = 1 mod 8 when 2 | N and the square class mod 4N by
Hensel and CRT. (b) (*) is grosszagier1986ch4 Ch. V Theorem (2.1) with c = 1, u_K = 1, L(E/K,s) =
L(E,s) L(E^D,s) and L(E0,1) = 0; gross1991 Theorem 1.3(1) and miller2011 Theorem 4.4 are quoted as in
lit. (c) The argument with sigma acting on the rank-1 group V avoids BSD.R01.CONJ (CLAIMED); it is
correct: sigma = +1 on V, e = [V : image of E0(Q)] in {1,2}, 2m in Z, I_K = e|m|. (d) Q_D = theta m^2.
(e) by R1a with M0 = 1 and T(e). (f) recomputed: 4 area = 2 Omega_E Omega_2, so
L'(E0,1)/(Omega_E hhat(G)) = 2 Q_D/q_1 and S_an(E0) = 2 Q_D #T^2/(q_1 prod c_q). As a consistency check,
the same exact formula follows from Gross-Zagier Conjecture (2.2) together with BSD for E0^D (odd
parts: S_an = e^2 m^2 #T^2/(x_D prod c_q)), so no factor of #T is misplaced. (g) correct for odd p
whenever theta is a p-adic unit.

theta. For odd p only "theta is a power of 2" is needed. That rests on the accepted Normalisations
paragraph of RAT1 together with Ch. I (6.4) (recorded): Gross-Zagier heights over a field F scale with
[F:Q] and the only remaining freedom is the divisor 2(O) versus (O). Accepted for odd p. The exact value
theta = 1 is CITE-GAP C1 and blocks only p = 2 (Lemma R1b). A possible route for the librarian:
miller2011 Theorem 4.1 as recorded ("h = absolute height (GZ's h is 2h here)") on the printed page, since
Miller's h is the BSD height on E(Q).

Scope. GZ1 assumes w(E0) = -1 (G2). It says nothing about the rank-0 variant used by rule C10 (C1-0),
where the Heegner point lies in the minus eigenspace and comes from E0^D(Q). That variant is not proved
here.

Editorial (not blocking): (c) and gross1991 Theorem 1.3 use that E0(K) is finitely generated; SF5 is
stated only over Q. Add "SF5 over K" to the list (or derive it from 2 E0(K) inside
E0(Q) + phi(E0^D(Q)) + torsion).

Remarks 2 and 3 are correct and important for the data: the pinned k reads ord_p m only if G is a
generator of E0(Q) modulo torsion. p-indivisibility of G gives ord_p of the true m only if the true Q_D
is known; a pinned k for a point of unknown index j is not justified (Remark 3).

## Lemma S2: ACCEPT

(a) The Selmer sequence from the Kummer sequence (SF6) and the definition of Sel^2; dim E(Q)/2E(Q) =
R + t by SF5. Also recorded in simon2002 Section 1.6 (p. 12), as cited; the short proof is acceptable
(K30). (b), (c) correct. (d) n0 != 0 gives r_an = 0; C = t gives R = 0 and Sha[2^infty] = 0; with Reg = 1,
S_an = x #T^2/prod c_q; BSD(E0,2) iff ord_2 S_an = 0; the transfer to the class is ISO (d) together with
ISO (a) for the rank and r_an, which is how the BSD(E,p) of Section 1 (including rank = r_an) is
obtained. (e) correct: S = s forces 2 Sha[4] = 0, hence Sha[2^infty] = Sha[2]; this also excludes a
divisible part. The identification of PARI's s with dim Sha[2]/2Sha[4] is the documented contract (D2);
mathematically it is the rank of the Cassels-Tate pairing on Sha[2], whose kernel is Sha[2] cap 2 Sha =
2 Sha[4], so the contract is coherent.

(D1)-(D4). The quotations match `bsd-research/research/lit/simon2002.md` (the D2 quote drops the words
"it always holds that"; editorial). The file correctly does not assert that `ellrank` implements Simon's
paper, nor which number fields it uses; (D3) is described as a safeguard. Checked in
`bsd-research/scripts/sel10k_2part.gp`: `s2_curve` calls `ellrankinit`, runs `bnfcertify` on every
degree-3 field of `Er[3]`, sets `cubic_certified`, then `ellrank(Er)`; no 2-isogeny descent is used. It
also errors unless the model is minimal (`ellglobalred` change of variables trivial), and
`ninf = 2` iff disc > 0. As the file says, the n0 of this script is a floating-point rounding: it is used
only through the period pin.

S2.r REPAIR (the rule text "Rule for the coverage table (rank 0)", not the lemma). Add to (1)-(4):
(0) the descent row, the period row and the L-value row are for the same curve, namely the minimal
model of Cremona curve 1: `ainvs` of `sel10k_2part.csv` = `ainvs_min` of the period row = minimal model
of the `ainvs` of `data/lbcert` (and `curve` = class + "1"). This is not automatic: in
`sel10k_2part.csv` three classes carry curve 2, namely 5525c (row 5525c2), 8320d (8320d2) and 9690i
(9690i2), while `data/lbcert`, `s15_period.py` and `s15_coverage.py` use curve 1. For these classes
n_inf, M0, g, #T, prod c_q of the descent row and Omega of the period row belong to different curves.
(5) n0 != 0 (it follows from the certified non-vanishing of Lambda(1) when the x interval excludes 0,
but the rule must state and check it).
Also editorial: in `s15_p2.py` a row with C = t and ord_2 S_an != 0 would contradict BSD (Lemma S2(d));
its reason should be `anomaly`, not `sha2_even`.

## Lemma R1b: ACCEPT (conditional; closes nothing)

The formula S_an = k^2 g #T^2/(2 j prod c_q) and the 2-adic valuation are recomputed and correct; the
descent statements are S2(c), (e) with R = 1. The list "Open: rank-1 2-part" is complete and honest:
theta (C1), full saturation, a certified height (M4s), certified L-values for the twist. One addition:
(H4) also needs the certified period area of E0 for Omega_2 (Lemma N(d)); this is available from the
period rows.

## Effect per gap id, and the conditions the coverage script must check

Common condition (repair R-SAME). For every row that uses x, x_D, M0, g, n_inf, #T, prod c_q or the
period: the curve is the minimal model of Cremona curve 1, and the same a-invariants are used in the
descent row, the period row, the L-value row and the coverage invariants. `s15_p2.py` and the B2 path of
`s15_coverage.py` (which takes x from `sel10k_2part.csv` but #T, prod c_q and the period from curve 1)
must assert this; the three classes 5525c, 8320d, 9690i must not close until it is checked (today they
can close only by a coincidence of the pin, but the check must be explicit).

**M2: closes after repair R-SAME.** Lemmas N, P, R0, R1a are accepted. A B2 row with M2 accepted is
closed only if, in addition: r_an = 0 certified; period `pin = pinned` (unique n with n/(n_inf M0 g) in
the certified x interval, equal to n0/den); n != 0; n_inf from the sign of the discriminant of that model;
M0 and g computed for that model. The twist datum (R1a) is exact only with a certified interval for
q_1 = sqrt|D| L(E0^D,1)/Omega_2 (certified Lambda(E0^D,1) and Omega_2 = 2 area/Omega_E from the period
row) and a unique j with j/g in it; the floating `twist_int` of `sel10k_2part.csv` is not a certificate.

**GZ1: closes after repairs R-VAN and R-R0.** The lemma is accepted for w(E0) = -1 and odd p.
- R-VAN: for r = 1 the coverage takes v_an from the numerical `sha_round` of `bsd_verification.csv`.
  Once GZ1 (and M1, M3, M4 by certificate) are accepted, such a row would close on a floating-point v_an.
  v_an must instead be computed by Lemma GZ1(g): ord_p S_an = 2 ord_p k + 2 ord_p #T - ord_p q_1 -
  ord_p prod c_q (k the pinned 2|m|, q_1 = j/g pinned as above); or the row must keep an open id for the
  numerical v_an.
- R-R0: rows whose J_D comes from a rank-0 E0 (rule C10, C1-0) are not covered by GZ1. Today they also
  carry the id C10, which stays open; this must remain so (and no other r = 0 path may use J_D with only
  GZ1 listed).
- Per pair, the script must check (G1)-(G4): E0 = Cremona curve 1 (ars2006 Theorems 2.6, 5.2); w = -1 and
  certified L'(E0,1) != 0 (lbcert j = 1); D < -4 fundamental, gcd(D, 2N) = 1, every p | N split;
  certified L(E0^D,1) != 0 (j_D = 0); p odd, p not dividing D, p not dividing #T.
- Pinning of k (Remark 3): `s15_index.py` now lists the k >= 1 with k^2/4 in a widened interval, which is
  the correct test. But the pin identifies Q_D only if G generates E0(Q) modulo torsion. The coverage drops
  M4 when the point is saturated below 200 (`satok`); by Remark 3 that is not enough for the pin, since a
  point of index j with all prime factors above 200 gives Q_D/j^2. M4 (full saturation, or a proved bound
  on j) must stay open on every row that uses a pinned k. The height window behind the Q interval is proved
  only modulo M4s (silverman1990.md: Theorem 1.1 not accessed; Gross-Silverman 1995 Proposition 3(6) is a
  verified, weaker replacement). The coverage has no id for M4s and drops M1, M3 for an "interval index";
  every such row must carry M4s until the window is re-derived from a verified bound.

**S2LEM (P2, rank 0): closes after repair R-SAME and R-N0.** Lemma S2 is accepted. `s15_p2.py` already
checks: r_an = 0 certified; descent row present with `cubic_certified = 1`; period `pin = pinned` and the
unique n recomputed from `x_lo`, `x_hi` with den_bound = n_inf M0 g, equal to n0/den; #T and prod c_q
recomputed with PARI; r1 = 0 and r2 + s = 0; ord_2 S_an = 0. It must add: R-SAME (assert `ainvs` of the
descent row = `ainvs_min` of the period row = minimal model of the lbcert curve, `curve` = class + "1");
R-N0 (assert n != 0). Its den_bound comparison is not an independent check (both values come from the
descent row). Under these checks a closed class has Sha(E0)[2^infty] = 0 and BSD(C,2) by S2(d) and ISO.
Rows with s > 0 (Lemma S2(e)) are not closed by the script; that is conservative and correct.

**Rank-1 2-part: stays open.** Lemma R1b is a correct conditional deduction, but (H1) theta = 1 is
CITE-GAP C1, (H2) full saturation and (H3) a certified height (M4s) are missing. Every rank-1 class keeps
E-P2.

## CITE-GAP list and what each blocks

- C1 (Gross-Zagier Ch. I (4.1)-(4.3), exact height normalisation): blocks the rank-1 2-part only. It does
  not block GZ1 at odd p (theta a power of 2 is enough, see above).
- C5 (cremona1997 Section 3.7, AGM formulas for the period lattice): blocks no lemma verdict, but every
  `pin = pinned` rests on the AGM formulas of `s15_period.py`, which have no lit locator; the INPUTS_RUN
  check against PARI on 400 classes and the agreement of the pin with an independent PARI value are
  evidence, not a proof. The librarian should record the formulas (cremona1997 Section 3.7, or another
  source) before M1 is treated as resolved by certificate.
- C6 / K29 (SF1-SF6, no `standard_facts.md` yet; add SF5 over K): not blocking for these verdicts
  (textbook facts, used the same way in accepted proof files), but each must get a locator before the
  paper. `silverman1990.md` items 3 and 4 (secondary) now support "ellheight = twice Silverman's height"
  used in Section 1.
- C2 (`ellisomat`, `ellrankinit`, `elltors`, `ellglobalred`, `ellisdivisible` entries): not blocking; with
  E0 = E_opt `ellisomat` is not needed, the others fall under (D4).
- C3 (method of `bnfcertify`): not blocking. `belabas2008.md` now exists but does not connect the paper to
  `bnfcertify`; (D3) is only a safeguard on top of (D2).
- Citation checks: every locator in Section 7 of the lemma file matches its lit file (ars2006 2.6, 5.2;
  grosszagier1986ch4 Ch. V pp. 310-312 and Ch. I (6.4)-(6.5); gross1991 1.3; miller2011 4.4; manin1972 3.5;
  simon2002 1.1-1.2, 1.6 and the manual entries). Editorial: the formula for S_an is attributed to
  miller2011 Definition 1.1, whose lit entry records only the four conditions of BSD(E,p); cite also the
  identical R(E) of `bsd-research/proof/steps/BSD.R01.FORM.ISO.md`.

## Strategy verdict: PROGRESS

The four corrections of REFEREE_GAPS Section 2 and the repairs of Sections 1, 5 and 6 are all carried out:
the M2 lemmas are in a proof file with the RAT1 Lemma 3 dependence and the computational nature of
ars2006 stated; the Manin locator is recorded; ||omega||^2 = 2 area and the twist period identity are
proved (Lemmas N, T) instead of assumed; Q_D = m^2 with 2m in Z, the index in E0(K), and the exact
identity (f) are written; the rank-0 2-part is reduced to a short algebraic lemma with an explicit
software contract, and the rank-1 2-part is honestly left open. What remains before rows can close is
script-side (R-SAME, R-N0, R-VAN, keeping M4 and M4s open where the pin needs them) plus the librarian
items C1 and C5. No new mathematics is needed for M2, GZ1 (odd p, rank 1) and S2LEM.

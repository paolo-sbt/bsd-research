# Referee report, step s16:B-review (Track B results for the paper)

Files reviewed: `bsd-research/research/TRACK_B.md` (plan, acceptance criteria, kill rules),
`bsd-research/research/s16/TRACK_B_D.md`, `bsd-research/research/experiments/TRACK_B/f/REPORT.md`
(the file `bsd-research/research/s16/TRACK_B_F.md` is EMPTY, 0 bytes; the F report exists only under
`research/experiments/TRACK_B/f/`), `bsd-research/research/s16/TRACK_B_A.md`, `TRACK_B_B.md`, `TRACK_B_E.md`,
`TRACK_B_G.md` (predictions and method only at the time of review, no results), the literature files
`bsd-research/research/lit/novelty_s16.md`, `bks2025.md` (through `mazurtate1987.md` and `novelty_s16.md`),
`mazurtate1987.md`, `zywina2015surj.md`, `serre1972.md`, and the scripts and data under
`bsd-research/experiments/s16_b_{a,d}/`, `bsd-research/data/s16_b_{a,d}/`, `bsd-research/research/experiments/TRACK_B/{e,f}/`.
Nothing in Track B is proved, and nothing below says otherwise. Every statement the paper takes from Track B must be
labelled CONJECTURE (or "test of a published conjecture"), never theorem.

## 0. Summary of verdicts

| item | numerics | novelty | paper |
|---|---|---|---|
| D0 (order, one prime) | ACCEPT | KNOWN (order part of the Mazur-Tate conjecture; test only) | one sentence |
| D1 (delta = 0 iff det = 0) | ACCEPT | one direction a consequence of Kurihara / Sakamoto under THEIR hypotheses; converse not found: UNSETTLED | include, wording 2.2 |
| D2 (quadruple identity) | ACCEPT, REPAIR (count wording) | REFINEMENT (conditional consequence of the Mazur-Tate conjecture at level l_1 l_2); not found as a statement: UNSETTLED as "new" | include as CONJECTURE |
| D2* = F2 + F3(r = 2) (explicit form) | ACCEPT, REPAIR (merge with F2; Sha factor untested) | REFINEMENT; explicit local term not found: UNSETTLED | headline CONJECTURE, "we propose and test" |
| F1 (rank 1, Tate-pairing value) | ACCEPT | REFINEMENT; one direction of the zero locus known (Sakamoto, under its hypotheses): UNSETTLED | include as CONJECTURE |
| F3 (constant, r = 1, 2) | ACCEPT for comp, Tam, tors, sign; Sha factor UNTESTED | shape KNOWN (BSD ratio); normalisation-level statement | include inside D2*/F1, with the Sha caveat |
| A1 | ACCEPT | KNOWN (test) | one sentence |
| A2 (plan form, no n_l) | REFUTED, refutation ACCEPTED | -- | report as refuted |
| A2' (with n_l) | ACCEPT on the out-of-sample part (8636 items), REPAIR (counts) | KNOWN conjecture (Darmon's form of Mazur-Tate, J_S R_S = n_l Tam/tors^2 R_F); new: the test with an explicit tame height | include as test of a known conjecture |
| B1 (p-adic, rank 2) | ACCEPT as INCONCLUSIVE (criterion not met; no failure) , REPAIR (ellpadicbsd wording) | KNOWN-CONJECTURE-TEST | include as partial test |
| E0-E2 (rank 3) | ACCEPT as CONSISTENT-PARTIAL (3 pairs (E,q), 10^-9.3) | UNSETTLED | remark only, no claim |
| G (Sha factor) | NO RESULTS at review time | -- | exclude unless results and a review arrive |

## 1. Independent recomputation (own code, exact arithmetic)

Code: written for this review, not using any Track B script; one `msfromell` per curve; own basis from `ellrank` +
`ellsaturation(E,G,500)`, accepted only after comparing the determinant of `ellheightmatrix` with the regulator column of
the input table (relative error 10^-15 to 10^-18 on every sampled curve); own torsion (`elltors`), own Tamagawa product
(`ellglobalred`), comp from the sign of the discriminant, Sha_an from the table; own random choice of the q-torsion
point T_l = (n_l/q) R_l and own u_l := log_{g_l} of `elltatepairing(El, T_l, R_l, q)` mod q (the F convention); own
discrete-logarithm tables; all sums exact rationals reduced mod q (or mod q^k) at the end.
Sampling: Python `random.seed(20261129)`, uniform without replacement from the populations stated.

1. D2: 10 quadruples drawn from the 1015 quadruples (all six determinants nonzero) of the main sample of
   `data/s16_b_d/out_*.txt`: 718b, 2996b, 3987c, 1738a, 4942b, 2797a (q = 5) and 2482c, 4630b, 997c, 2517b (q = 7).
   All 60 two-prime sums delta(l_i,l_j) agree exactly with the reported residues; with my own T_l and basis all 60
   determinants are nonzero, D1 holds on all 60, and all 10 quadruple identities hold
   (Delta_12 Delta_34 = Delta_13 Delta_24 = Delta_14 Delta_23).
2. D2*: the explicit identity delta = -(comp/2) Sha_an Tam/tors^2 u_{l_1} u_{l_2} det^2 holds on all 60 pairs above
   (all N >= 718, outside the calibration range) and on 5 further pairs drawn from the 4579 test pairs (N >= 600,
   det != 0): 2482c (61,131), 2678i (71,191), 1132a (311,431), 1738a (71,101), 4584a (11,151), q = 5. 65 of 65.
   The sample covers tors in {1, 2}, Tam in {1, ..., 28}, comp in {1, 2}.
3. F1/F3 (rank 1): 20 items drawn from the 102765 items of the pairs with status `ok` in
   `research/experiments/TRACK_B/f/t1.txt`, `t1_b.txt` (q = 5, 7, 11, 13; l up to 13781; tors up to 6; 3 zero items).
   delta(l) and B_l(P,P) agree with the reported values in 20 of 20, and delta(l) = (comp/2) Sha_an Tam/tors^2 B_l(P,P)
   mod q in 20 of 20 (including the three items with delta = B = 0).
4. A2' (not required by the dispatch; requested during the review): 6 items drawn from the 8636 nonzero items with
   N >= 720 in `data/s16_b_a/items.csv` (1058c, 2710b, 2366e, 1752e, 1137a with q^k = 125, 2620b). The tame height was
   computed by EXACT multiplication o c P over Q (independent of the division-polynomial method of the A script).
   t_2 and det H agree with the reported values, and 2 t_2 = c_inf n_l S(E) det H mod q^k, in 6 of 6.
5. E (rank 3): delta_3(71,401,631) for 5077a1, q = 5, recomputed with `mseval` (half sum): 1 mod 5, as reported.
6. B: spot checks only: 389a1, p = 5: r_p = 2, B_p/R_p = 1 with the saturated basis; y^2 = x^3 - 4x, p = 5:
   `ellpadicbsd` returns 2 while L(E,1) tors^2/(Omega Tam) = 1 (the discrepancy reported in TRACK_B_B Section 5 is real).
7. Normalisation of the symbol (needed for every constant in D2*, F3, A2'): mu(a/m) = `mseval(M,xpm,[a/m,oo])` satisfies
   mu(0) = -L(E,1)/omega_1, omega_1 = `E.omega[1]` = Omega_E/comp (rank 0: 11a1, 14a1, 15a1 and [0,1,1,-769,-8470]), and in positive rank
   sum_{b mod d} chi_d(b) mu(b/d) = -sqrt(d) L(E, chi_d, 1)/omega_1 for d = 5, 13, 17 on 37a1 (rank 1), 389a1 and
   446d1 (rank 2). So mu = -comp * x with x the plus symbol normalised by the full real period Omega_E (x(0) = L(E,1)/Omega_E),
   in every rank, not only in rank 0. The constants of D2*, F3 and A2' are therefore statements about a canonical
   normalisation once rewritten in x (Section 3).

Result: no discrepancy anywhere. Numerics of D, F, A2' are reproducible by independent code.

## 2. Item by item

### 2.1 D0 -- ACCEPT; KNOWN
Paper wording: "For every admissible l in the sample, sum_{1<=a<=(l-1)/2} mu(a/l) log_l(a) = 0 in Z/q (2860 primes),
as predicted by the order-of-vanishing part of the Mazur-Tate conjecture."

### 2.2 D1 -- ACCEPT; one direction known under other hypotheses, converse UNSETTLED
`novelty_s16.md` item 3: the implication delta(l_1,l_2) != 0 => det != 0 follows from Sakamoto Thm 1.5 / Kurihara
Thm 1.2.5 under hypotheses (q good ordinary, q not dividing #E(F_q) Tam) that are NOT those of H(E,q). Paper wording:
"Under H(E,q), delta(l_1,l_2) = 0 exactly when det(l_1,l_2) = 0 on all 5641 pairs tested. One implication is a theorem of
Kurihara and Sakamoto under additional hypotheses [kurihara2014, sakamoto2022]; we did not find the converse stated."
Note for the paper: in the controls q | Tam, D1 fails as stated (delta = 0 on all 208 pairs with det != 0); the hypothesis
q not dividing Tam is necessary for D1.

### 2.3 D2 -- ACCEPT numerics; REPAIR count wording; novelty REFINEMENT / UNSETTLED
- Numerics: 1015 quadruples, 0 violations; model solvable on 595 of 595 items; negative control discriminates
  (881 of 1015 quadruples violated after a cyclic shift of the phi-vectors). Reproduced (Section 1.1).
- REPAIR: the plan's criterion "at least 500 pairs (E,q) with >= 4 usable primes" is met only if "usable" means
  "admissible"; only 318 items contain a quadruple with six nonzero determinants. The paper must give both numbers
  (595 items, of which 318 contain a full quadruple) and must not say "criterion met" without the qualification.
- Range as tested: optimal (curve 1 of the table) rank-2 classes with 389 <= N < 5020 (590 classes); q in {5,7,11,13}
  (q = 11, 13 contribute 26 items); the first k <= 6 admissible primes l < 3000 with l_i l_j <= 10^6; hypotheses
  q not dividing N tors Tam Sha_an and surjectivity certified (Section 2.9).
- Novelty: `novelty_s16.md`: a conditional consequence of the Mazur-Tate conjecture at S = l_1 l_2 in Darmon's form, once
  the tame pairing modulo q at an admissible l is known to be of rank one, lambda(l) phi_l(P) phi_l(Q); that shape is not
  stated in any source read, and the range q | n_l is excluded by the hypotheses of bks2025 and of Bertolini-Darmon.
  Not found as a statement; sources not accessed (Mazur-Tate original, Burns-Macias Castillo, Mazur-Rubin) could contain it.
- Paper wording: "Conjecture D2. ... We propose this identity and test it ...; it would follow from the Mazur-Tate
  conjecture at level l_1 l_2 if the tame height pairing modulo q at an admissible prime factors through
  E(F_l)/q as lambda(l) phi_l(P) phi_l(Q). We have not found it in the literature we could access." Not "new".

### 2.4 D2* (= F2 with F3 at r = 2) -- ACCEPT; REPAIR; novelty REFINEMENT / UNSETTLED
- D2* and F2 are the same statement: u_l (F, from `elltatepairing(El,T_l,G_l,q)` with T_l = (n_l/q)G_l) equals
  t(T_l)/(n_l/q) (D, self-pairing) by bilinearity, and the constants agree (F3 r = 2: C_2 = -(comp/2) Sha_an Tam/tors^2).
  The paper must present ONE statement, with two independent implementations (D: 4579 test pairs, 389 <= N < 5020;
  F: 4014 nonzero prime pairs, N < 3000) on overlapping curve sets. Do not add their chance probabilities: the
  curves and the sums overlap (the F2 run is an independent implementation, not independent data).
- Calibration/test split: D's search (25 exponent pairs (a,b) and the constant) used only the 8 items with N < 600;
  the frozen formula is already in `experiments/s16_b_d/analyse.py` (last modified 16:57Z), before the main output files
  (17:34Z onwards): the test on N >= 600 is genuinely out of sample. The candidate shape of the constant
  (kappa Sha Tam/tors^2 epsilon(comp)) was pre-specified in `research/TRACK_B.md` (F3, 18 candidates). F's rank-2
  calibration (first 30 classes) is not certifiable by timestamps (analysis written after the data), but the
  pre-specified candidate family bounds the selection cost by about log10(18) = 1.3 decimal digits.
- Chance figures (10^-3409, 10^-2443) are products under the null model "delta independent and uniform in F_q";
  they measure the improbability of accidental agreement, not a p-value against structured alternatives. Report the
  counts first; give the chance figure once, with that definition.
- Untested factor: Sha_an = 1 for every rank-2 class with N < 10^4 (and, per G, every optimal rank >= 2 curve in the
  tables below 500000), so the factor Sha_an in the constant is UNTESTED in rank 2; the paper must say so.
- Hypotheses as tested: H(E,q) = q not dividing N tors Tam Sha_an, mod-q surjective (certified), l admissible
  (l not dividing N, l = 1 mod q, q || n_l). Observed outside H: q | Tam gives delta = 0 = right-hand side (D2* holds
  read literally, D1/D2 degenerate); q | tors: no rank-2 case occurred (in rank 1 the identity FAILS when q | tors,
  F controls); q | N: skipped in D, constant ratio in F's 63 pairs; q | Sha_an: no case.
- Sign and constant: in the canonical normalisation x = -mu/comp (Section 1.7) and the half sum over 1 <= a < M/2,
  D2* reads delta_x(l_1,l_2) = +(1/2) Sha_an Tam/tors^2 u_{l_1} u_{l_2} det^2 (and twice that for the full sum over
  (Z/M)^*). The minus sign of D2* is the sign of PARI's symbol, not of the identity. The paper should state D2* in x
  (with the PARI translation in a footnote), and must still say that the signs of u_l and det depend on the conventions of
  `elltatepairing` and of the discrete logarithm.
- Paper wording: "Conjecture D2* (explicit form). Let E/Q be an optimal elliptic curve of rank 2, q >= 5 a prime with
  q not dividing N #E(Q)_tors Tam(E) #Sha(E) and rho_{E,q} surjective, and l_1 != l_2 admissible primes. Then
  sum_{1<=a<l_1l_2/2, (a,l_1l_2)=1} x(a/l_1l_2) log_{l_1}(a) log_{l_2}(a) = (1/2) (#Sha Tam/#E(Q)_tors^2) u_{l_1} u_{l_2}
  det(l_1,l_2)^2 in F_q. We propose this statement and test it on ... [ranges, counts]; no failure. The factor #Sha is
  untested (#Sha_an = 1 throughout). It is consistent in shape with the Mazur-Tate conjecture in the form of Darmon
  and Burns-Kurihara-Sano, whose stated hypotheses exclude the range q | #E(F_l); we have not found the explicit local
  term u_l in the literature we could access."

### 2.5 F1 -- ACCEPT; novelty REFINEMENT / UNSETTLED
- Numerics: 8755 pairs (E,q), 91123 nonzero items with constant ratio, 11621 zero items matching; reproduced (Section 1.3).
- Range as tested: optimal rank-1 classes N < 2000 (2861 classes), q in {5,7,11,13}, the first 12 admissible l < 20000;
  hypotheses as in D2* with rank 1.
- Observed outside the hypotheses: q | N: identity holds (1993 pairs); q | Tam: delta = 0 always (the constant vanishes);
  q | tors: FAILS (18 of 18 pairs) -- the hypothesis q not dividing tors is necessary.
- Novelty: zero locus, one direction, from Sakamoto Thm 1.5 under its hypotheses; value and converse not found.
- Paper wording: "Conjecture F1. ... with q not dividing N #E(Q)_tors Tam #Sha, rho_{E,q} surjective, l admissible:
  sum_{1<=a<=(l-1)/2} x(a/l) log_l(a) = -(1/2) (#Sha Tam/#E(Q)_tors^2) B_l(P,P) in F_q, B_l(P,P) = log_l of the
  (non-reduced) Tate pairing of (n_l/q)P with P. Tested on ...; no failure; the factor #Sha untested [unless G reports]."
  (In PARI's normalisation: delta(l) = (comp/2) Sha Tam/tors^2 B_l(P,P).)

### 2.6 F3 -- ACCEPT with the stated limits
Constant per curve, same for every q: r = 1 frozen on 100 classes, 8419 residues on 2726 classes, no failure; r = 2
frozen on 30 classes, 339 residues on 206 classes. The factors comp, Tam, tors and the sign are tested; Sha_an is not.
Paper: absorb into D2* and F1 (above); do not state F3 separately. The "recognised rational" column of
`t1_constants.tsv` (values such as 19/2040) is meaningless for large constants and must not be quoted.

### 2.7 A1, A2, A2' (target (a)) -- answer to the question raised during the review
- A2 as stated in the plan (no factor n_l): REFUTED by its own kill rule; the refuting item (389a1, l = 53, q = 13:
  t_2/(S det H) = 8 mod 13, outside the ten admissible constants) is consistent with my recomputation of the A2' data.
  The paper MUST report A2 (as formulated in advance) as refuted.
- A2' was formulated AFTER the refutation, from the failing residues of the pilot (12 classes, N < 720, 493 nonzero
  items). Was it tested on data not used to find it? YES, on part of the reported sample: the analysis code with the
  factor c_inf n_l (`experiments/s16_b_a/analyse.py`, last modified 17:12Z) predates the tier-1 raw data
  (`data/s16_b_a/raw/r_*.txt`, 18:39Z-18:40Z). But the reported count 9129 INCLUDES the 493 pilot items. Out-of-sample:
  8636 nonzero items on 231 classes with 720 <= N < 3000, 0 failures (my count from `items.csv`). The paper must give
  8636 as the test count and say that the factor n_l and the constant were chosen on the pilot after the planned form
  failed. The selection was among a very small family (the ratio was seen to equal c_inf n_l/2 on every pilot item), so
  the look-elsewhere cost is negligible against 8636 congruences.
- Coverage: 243 of the 1969 classes (N < 3000), not N < 10^4; state it.
- Novelty: A2' is not a new conjecture. With J_S R_S = (prod_{l | S} #E(F_l)) Tam/tors^2 R_F (bks2025.md, Remark 2.7,
  as recorded in `mazurtate1987.md` and `novelty_s16.md`), the factor n_l is Darmon's J_S at S = l, in the range
  q not dividing #E(F_l) where that conjecture is stated. So A2' = KNOWN-CONJECTURE-TEST, with a candidate explicit tame
  height lambda_l (from memory, not checked against the primary text; G0 supports it; compensating errors not excluded).
  New, as far as located: the test at good prime level in rank 2 (value in I^2/I^3).
- Paper wording: "We tested the Mazur-Tate leading-term conjecture at prime level l of good reduction, rank 2, in
  Darmon's form (which contains the factor #E(F_l)). A first formulation without that factor, fixed before the run,
  was refuted by the data (e.g. 389a1, l = 53, q = 13). The corrected form 2 t_2(l) = c_inf n_l (#Sha Tam/tors^2) det H
  (mod q^k) was then fixed on 12 curves and holds on all 8636 further items (231 curves, 720 <= N < 3000, q^k in
  {5, 25, 125, 7, 49, 11, 13}), with our explicit candidate for the tame height."
- Relation with D2*/F3: in the normalisation x = -mu/comp all the constants observed in Track B have the single shape
  (1/2) #Sha Tam/tors^2 (half sums; #Sha untested) times a local regulator, with sign (-1)^{nu} where nu is the number of
  primes in the level: A2' (nu = 1, q not dividing n_l): -(1/2) n_l S det H for sum x binomial(log,2); F1 (nu = 1,
  q || n_l): -(1/2) S B_l; D2* (nu = 2): +(1/2) S u u det^2; E3 (nu = 3, two curves with comp = 2, S = 1):
  delta_3 = +1 for mu, i.e. -(1/2) S for x. This matches the sign (-1)^{nu(m)} and the factor L^alg = #Sha Tam/tors^2 of
  Conjecture 2.3 of bks2025 as recorded in `novelty_s16.md`. OBSERVATION ONLY: the local terms (n_l for q not dividing
  n_l; u_l = t(T_l)/(n_l/q) for q || n_l) have not been derived from one another, the signs depend on the conventions
  for the logarithm, the Tate pairing and lambda_l, and the period convention of bks2025 is said to differ from that of
  Mazur-Tate by 2. The paper may present this as a unifying remark, not as a result.

### 2.8 B1 (p-adic, target (b)) -- ACCEPT as INCONCLUSIVE; REPAIR one sentence
- No failure of (i) or (ii') on 193 pairs (E,p) (17 at >= 30 digits: 13 nonsplit, 3 split, 1 anomalous, no supersingular); the criterion (20 T1 items with 5 split, 5 supersingular, 5 anomalous; 1000 T2 items) is NOT met.
  Verdict as reported: INCONCLUSIVE w.r.t. the criterion, consistent on every computed item. Accept.
- Sha_an = 1 throughout: the test is "rho_p = 1".
- REPAIR: Section 5 attributes the factor 2 (six curves with 16 | N) to "a wrong rational constant" in `ellpadicbsd`.
  The observation is confirmed (also in rank 0, Section 1.6), but its cause is not identified; the paper must write
  "for six curves with 16 | N (and for the rank-0 curves y^2 = x^3 +- 4x, y^2 = x^3 + x), `ellpadicbsd` returns 2 (resp. 4)
  times the value given by the explicit form (ii'), which holds; we have not identified the cause", not "PARI is wrong".
- Paper wording: "We compared both sides of the p-adic BSD formula of Mazur-Tate-Teitelbaum (Bernardi-Perrin-Riou at
  supersingular p), as implemented in PARI/GP, for 193 pairs (E,p), E of rank 2 with N <= 4655, p in {3,...,59}
  (good ordinary, anomalous, supersingular, split and nonsplit multiplicative), to 10-36 decimal digits: no
  discrepancy. This is a partial test (the planned size was not reached)." Novelty: test only; "no published test of
  the full equality at rank 2 was located" (not "none exists").

### 2.9 Common issue: surjectivity certificate -- REPAIR (citation)
The three-witness test (traces with square and non-square discriminants and a_l != 0; u = a_l^2/l outside {0,1,2,4} and not a
root of x^2 - 3x + 1) is recorded in the dossier as an "if and only if" for q = 13 only (zywina2015surj, Prop. 6.3(ii),
attributed to Serre 1972 Prop. 19, which is NOT read: `lit/serre1972.md`). For q = 5, 7, 11 it is used without a dossier
statement. Paper: "surjectivity was certified by Serre's criterion [Serre 1972, Prop. 19] (in the form of [Zywina,
Prop. 6.3(ii)] for q = 13)", with the explicit note that the primary statement of Prop. 19 was not checked; or give the
two-line group-theoretic justification from the classification of maximal subgroups. Pairs where the test did not
succeed were controls, so a defect here could only remove items, not create failures.

### 2.10 E (rank 3) -- ACCEPT as CONSISTENT-PARTIAL; paper: remark only
Three pairs (E,q) (5077a1 q = 5, 7; 11197a1 q = 5), 27 relations, chance 10^-9.3 (threshold 10^-30 not met); E3
(lambda = u_l, constant 1 for the half sum) on 29 triples of the same two curves. One triple reproduced. Paper wording:
"Preliminary: on two curves of rank 3 the three-prime sums satisfy the analogous identity with the same constant shape
(29 triples)." No conjecture should be stated from this alone.

### 2.11 G (Sha factor) -- no results at review time
`TRACK_B_G.md` contains predictions (written before computation) and a method (symbols as real numbers, rounded), no
results. Until results exist and are reviewed, the paper must say "the factor #Sha is untested". Note for a later review:
the G method is not exact arithmetic (rounding of a numerically computed symbol; denominator bound 400 not proved);
it is validated on 803 items against exact values.

## 3. What the paper may claim overall

- May claim: "We propose explicit conjectural formulas (D2*, F1) for two-prime (rank 2) and one-prime (rank 1)
  Kurihara-type sums of modular symbols at primes l with q || #E(F_l), with local terms given by the Tate pairing and
  constant #Sha Tam/tors^2, and test them with exact arithmetic on [counts]; no failure." "We tested the leading-term
  conjecture of Mazur-Tate in Darmon's form at good prime level in rank 2; a version without the factor #E(F_l) fixed in
  advance is refuted by the data." "Partial test of the p-adic BSD formula in rank 2."
- May NOT claim: that any of D2, D2*, F1 is new (say "we did not find it in the literature we could access; it would be a
  special case of the Mazur-Tate conjecture if the tame height has the predicted form"); that the #Sha factor is tested;
  that A2' was fixed before all its data; any combined chance probability across D, F, A.
- Literature gaps to state in the paper: primary text of Mazur-Tate 1987 not accessed; Burns-Macias Castillo (2024),
  Mazur-Rubin (refined class number formulas) not accessed; Serre 1972 Prop. 19 not read.
- K29 (facts without a dossier locator used by the reviewed items): Serre's criterion for q = 5, 7, 11; the formula for
  [a/l]^+ via the Fricke involution used by G; the candidate tame height lambda_l of A2'; the identity
  u_l = t(T_l)/(n_l/q) (elementary bilinearity, acceptable without citation).

## Addendum (G and B final)

Step s16:B-review2. Files reviewed: `bsd-research/research/s16/TRACK_B_G.md`, `bsd-research/research/experiments/TRACK_B/g/`
(REPORT.md, g_num.gp, in_sha.txt, pilot.txt, t_direct.txt, t_sha*.txt, summary_g.txt, table_g.md),
`bsd-research/research/s16/TRACK_B_B.md` (final), `bsd-research/data/s16_b_b/items.csv`, `summary.json`.
Same standards as above: nothing in Track B is proved; every statement taken from it is a CONJECTURE under test.

### A.1 Summary of verdicts

| item | numerics | paper |
|---|---|---|
| G-P0 (F1 for Sha_an > 1, q not dividing Sha_an) | ACCEPT (CONSISTENT) | include inside F1 |
| G-P1-with (C_1 = (comp/2) Sha_an Tam/tors^2) | ACCEPT (CONSISTENT), REPAIR (count wording, method label) | include inside F1: the factor #Sha is now tested in rank 1 |
| G-P1-without | refutation ACCEPTED | one sentence |
| G-P2 (q divides Sha_an implies delta(l) = 0 mod q) | ACCEPT (CONSISTENT; not an artefact, Section A.2.4) | one sentence, narrow range stated |
| G, rank 2 (C_2 with Sha_an > 1) | untestable from the tables; ACCEPT that statement | D2* keeps "the factor #Sha is untested" |
| B1 final | ACCEPT as INCONCLUSIVE; REPAIR (counts per tier, curve column, one sentence) | include as partial test |

### A.2 Target G

#### A.2.1 Independent recomputation (own code, not the G script)
Code written for this review: my own numerical symbol with a DIFFERENT splitting point of the path, t_0 = c/(l sqrt N),
computed for c = 1.25 and for c = 0.8 (two independent truncations; the true value does not depend on c, so a wrong
sign w, a wrong y or a wrong period would show up as a c-dependence), realprecision 38, tails below exp(-46);
recognition with `bestappr(.,10^6)` (bound 10^6, not 400); own primitive root and discrete logarithms; B_l(P,P) from
`elltatepairing(El,(n_l/q)P,P,q)` and `znlog`; generator taken from the C line of the raw tables and checked
independently (on the curve; `ellheight`/regulator of `in_sha.txt` - 1 below 2*10^-15 in every case).
15 items, chosen among the cheapest items (l sqrt N <= 1.2*10^5) of distinct classes, spread over Sha_an and tors:
P2 items 196794cd (l = 11), 397768b (31), 402486ba (31), 377600dn (41), 479312j (61), all q = 5, Sha_an = 25;
discriminating items 270928k (q = 11, l = 23, Sha_an 25), 384208l (13, 53, 25), 76074a (11, 67, 9), 212288d (11, 67, 16),
46462a (7, 71, 9), 41775d (7, 71, 4), 39077b (5, 71, 4), 29725c (11, 89, 4, tors 2), 463761l (7, 113, 25),
201550bh (7, 239, 16).
- c-independence: the two computations agree to 4*10^-21 ... 1.5*10^-18 on every symbol; distance to the recognised
  rational at most 1.4*10^-18; denominators 1 or 2 (with the bound 10^6).
- delta(l) and B_l(P,P) agree with the reported values in 15 of 15; ratio = candidate WITH Sha_an in 10 of 10
  discriminating items (WITHOUT never); delta = 0 with B != 0 in 5 of 5 P2 items.
- Normalisation at large conductor, against an independent L-function computation: for l = 1 mod 4 the twisted sum
  sum_{a mod l} chi_l(a) mu(a/l) was compared with -sqrt(l) L(E, chi_l, 1)/omega_1 (`lfun` of `elltwist(E,l)`; the
  identity of Section 1.7). 479312j, l = 61 (chi_l(N) = -1): -2916.000000000000 on both sides (15 digits);
  377600dn (41), 384208l (53), 29725c (89), 463761l (113): chi_l(N) = +1, L = 0 by the sign, twisted sums below
  10^-18. This validates the Fricke-involution device (K29 item of Section 3) at N up to 479312, beyond the
  calibration range N < 2000 of the G report.
- An exact check with `msfromell` is not feasible: at N = 12480 (the smallest conductor of the sample) it overflows a
  3.8 GB stack. So the G left-hand sides remain numerical; see the wording below.

#### A.2.2 Rounding and denominator assumption
The bound 400 is not proved, but it is not load-bearing: the computed values lie within 7.2*10^-11 (G) and
1.4*10^-18 (this review) of rationals with denominator 1 or 2, and an independent truncation agrees to 10^-18. A wrong
recognition would need a true value with a denominator above about 10^8 within 10^-18 of a half-integer. That
modular symbols of an optimal curve have small bounded denominators (Manin-Drinfeld; finiteness of torsion over the
cyclotomic field) is a standard fact WITHOUT a dossier locator (K29). The paper must call the left-hand sides
"computed numerically to about 10^-11 and rounded", not "exact".

#### A.2.3 Recounts from the raw tables (deduplicated over t_direct.txt and t_sha*.txt)
66 classes, 264 pairs (E,q): status ok 194, q | N 53, q | Sha_an 14, q | Tam 2, surjectivity not certified 1.
Among the 194: 173 with a nonzero item (616 nonzero items, 79 matching zero items, 0 failures), 5 with only zero items
(6 items), 16 without an admissible prime in range. Discriminating pairs 168, all equal to the candidate with Sha_an;
5 pairs with equal candidates (Sha_an = 16, q = 5). P2: 14 pairs, 76 items, delta != 0 on none, B != 0 on 67.
1213 recognition lines: largest denominator 2, largest distance 7.15*10^-11. All reported totals confirmed.

#### A.2.4 Is P2 an artefact? No.
If the symbols x(a/l) were all divisible by 5, delta = 0 would be automatic. They are not: on the 5 P2 items above the
number of a with mu(a/l) != 0 mod 5 is 4/5, 12/15, 12/15, 16/20, 28/30, and the class sums of mu over the cosets of
the 5th powers in (Z/l)^* are nonzero for 4 of the 5 items (all zero only for 479312j, l = 61). OBSERVATION (5 items, no
claim): on these items the moments sum mu(a/l) log_l(a)^k vanish mod 5 for k = 0, 1, 2 and not for k = 3 or 4, i.e. the
projection of the theta element to F_5[C_5] lies in I^3, one order deeper than P2 asserts; in the discriminating items
the k = 2 moment is usually nonzero. The kill-rule controls (q | Tam: delta = 0 while B != 0; q | N: same constant)
behave as in (f).

#### A.2.5 Pre-registration and the extension of the sample
- The candidate "with Sha_an" is pre-registered independently of `TRACK_B_G.md`: it is the constant of F3 stated in
  `research/experiments/TRACK_B/f/REPORT.md` (last modified 18:47:40Z) and the shape of the F3 family in
  `research/TRACK_B.md` (16:57Z), both before the G work started (journal 18:48:25Z). The two candidates are fixed
  values, so there is no look-elsewhere cost. The time of writing of the prediction text itself cannot be certified
  from the files (`TRACK_B_G.md` was last modified with the results, 19:51Z; the first review read it from 19:11Z,
  when the direct-check table already existed, 19:11:13Z).
- Extension: `pilot.txt` (12480o) 18:59:24Z, extended `in_sha.txt` 18:59:59Z, first other class computed 19:10Z
  onwards (`t_direct.txt`). The stated reason (all smallest-conductor classes with Sha_an = 4 have tors = 2) is about
  sample design, and the added classes are defined by Sha_an, tors and conductor order, not by results. Only the 2
  discriminating pairs of the pilot (12480o, q = 7, 11) were seen before the extension: out of sample 166 of 166.
- The extension is ACCEPTED; the paper should give 168 with "(166 after the pilot class)".

#### A.2.6 Remaining limits (must be stated)
Left-hand sides numerical (A.2.2); right-hand side by the same code as (f) (one implementation; this review used
PARI's `elltatepairing` as well, so not an independent pairing algorithm); Sha_an is the analytic order of the tables;
rank 1 only; q in {5, 7, 11, 13}; Sha_an in {4, 9, 16, 25}; q | Sha_an only for (25, 5), nothing on 49 | Sha_an or on
q^2 | Sha_an beyond that; conductors 12480 to 479312, at most 6 primes per pair; surjectivity by the three-witness
test (Section 2.9 repair applies). The chance figures (10^-150, 10^-46) are under the null model "residues independent
and uniform"; give each once with that definition, after the counts.

#### A.2.7 How G changes F1, F3 and D2*
- F1 (rank 1): the factor #Sha in the constant is now TESTED (previously untested): C_1 = (comp/2) #Sha Tam/tors^2
  in PARI's normalisation, -(1/2) #Sha Tam/tors^2 in x = -mu/comp. The version without #Sha is refuted.
- The hypothesis "q does not divide #Sha" stays in F1 (it was already in the wording of Section 2.5): with q | #Sha the
  constant is 0 mod q, so the identity degenerates to delta(l) = 0, which is what is observed (P2), exactly as for
  q | Tam. The paper may add: "read without the hypothesis q not dividing #Sha Tam, the formula predicts delta(l) = 0;
  this was observed in all tested cases".
- F3 is no longer stated separately (Section 2.6 stands); its r = 1 constant is now supported in all its factors
  (comp, Tam, tors, sign, Sha_an). The r = 2 constant (D2*) keeps the sentence "the factor #Sha is untested", now with the
  reason: no optimal curve of rank >= 2 with Sha_an > 1 exists in the tables below 500000 (G report, not rechecked).
- Paper wording for F1 (replaces the bracket "[unless G reports]" of Section 2.5): "Conjecture F1. Let E/Q be an
  optimal elliptic curve of rank 1 with generator P, q >= 5 a prime with q not dividing N #E(Q)_tors Tam(E) #Sha(E)
  and rho_{E,q} surjective, and l an admissible prime. Then sum_{1<=a<=(l-1)/2} x(a/l) log_l(a) =
  -(1/2) (#Sha Tam/#E(Q)_tors^2) B_l(P,P) in F_q. We tested it with exact arithmetic on [counts of (f)] and, for the factor
  #Sha, with numerically computed and rounded modular symbols on 66 curves with #Sha_an in {4, 9, 16, 25} and
  12480 <= N <= 479312: no failure in 173 pairs (E,q) (695 primes); in the 168 pairs where the factor #Sha changes the
  prediction (166 after the pilot curve) the data agree with it, and the same formula without #Sha fails in all 168.
  For #Sha_an = 25 and q = 5 (14 curves, 76 primes, B_l(P,P) != 0 at 67 of them) the sum vanishes modulo 5, as the
  formula predicts when read without the hypothesis q not dividing #Sha. Here #Sha is the analytic order."
  (PARI translation in a footnote: delta(l) = (comp/2) #Sha Tam/tors^2 B_l(P,P).)
- "May NOT claim" of Section 3 is updated: the #Sha factor may be called tested IN RANK 1 (numerically, as above), and
  still may not be called tested in rank 2.

### A.3 Target B, final version

Recounted from `data/s16_b_b/items.csv` (455 lines):
- T2 (10 digits): 354 pairs attempted, 262 computed (status OK), 92 stack overflows (not failures; for these the
  explicit form (ii') was evaluated at p^6 only and holds, but they are not items of the test). Of the 262: 249 to at
  least 10 digits, 13 split items at p = 3, 5 to 9.1-9.8 digits. 186 curves computed, 176 at the required precision.
- T3 (20 digits): 83 computed (+1 supersingular item skipped for cost); 76 to at least 20 digits, 7 to 18.9-19.6;
  63 curves computed, 60 at the required precision.
- T1 (30 digits): 17 computed, all at 30.1-35.9 digits, 13 curves, largest N = 1477; types: nonsplit 13, split 3,
  anomalous 1, no ordinary non-anomalous, no supersingular.
- Every T1 and T3 pair is also a computed T2 pair: 262 distinct pairs (E,p), 186 curves, N <= 4655.
- Good-reduction items among the 262: 54 (ordinary 27, anomalous 19, supersingular 8, all supersingular at p = 3);
  multiplicative 208.
- `ellpadicbsd` constant: 1 on 254 of 262; 2 on 7 (944e1@59, 1088j1@17, 1664n1@13, 1856d1@29, 2432d1@19, 2544a1@3,
  3280e1@5); not a scalar on 1 (944e1@3, supersingular). These are the "8 pairs"; on all 8 the explicit form (ii')
  holds (`norm_recheck.txt`). All eight curves have 16 | N (observation).
Verdict: INCONCLUSIVE w.r.t. the acceptance criterion (T1: 17 < 20, 0 supersingular, 1 anomalous, 3 split; T2: 262 <
1000); no failure of (i) or (ii'). CONFIRMED.
REPAIR (counts and wording):
1. The dispatch summary "262 pairs at 10 digits, 83 at 20, 17 at >= 30" must read "262 pairs computed at the
   10-digit tier (249 to at least 10 digits), 83 at the 20-digit tier (76 to at least 20 digits), 17 to at least
   30 digits"; the three tiers are nested, so 262 distinct pairs in total, not 362.
2. The "curves" column of the table in Section 4.2 of `TRACK_B_B.md` counts curves at the required precision
   (176, 60, 13); say so, or give the computed counts (186, 63, 13).
3. Section 1 ("`ellpadicbsd` turned out to carry a wrong rational constant") and Section 5 ("the rational constant by
   which `ellpadicbsd` divides is too small by 2") still assign a cause. Section 5 itself says the cause was not
   identified. The paper must use the wording of Section 2.8 above, extended to the non-scalar case.
4. The earlier paper wording (193 pairs, 10-36 digits) is superseded. Paper wording: "We compared both sides of the
   p-adic BSD formula of Mazur-Tate-Teitelbaum (Bernardi-Perrin-Riou at supersingular p), with the objects of PARI/GP,
   for 262 pairs (E,p), E of rank 2 with N <= 4655 (186 curves) and p in {3,...,83} (54 good: 27 ordinary, 19 anomalous,
   8 supersingular at p = 3; 208 multiplicative, 70 of them split, with order of vanishing 3): the order of vanishing
   and the leading term agree in every case, to at least 10 decimal digits in 249 cases (9.1 to 9.8 digits in the other 13), at least
   20 digits in 76 and at least 30 digits in 17. Since #Sha_an = 1 for all these curves, the test does not probe the
   factor #Sha. This is a partial test; the planned size was not reached. For eight pairs (all with 16 | N) the
   function `ellpadicbsd` returns twice the value (in one supersingular case a non-proportional vector) that the
   explicit formula gives from `ellpadicL` and `ellpadicregulator`; the explicit form holds; we have not identified
   the cause." Novelty unchanged: test only; "no published test of the full equality at rank 2 was located".
   (Recounted from `items.csv`: 70 split items, all with r_p = 3, 57 of them at the required precision; largest p = 83.)

### A.4 K29 / K30 for the addendum
K29: the Fricke-involution formula for [a/l]^+ (no locator; now validated numerically at large N, A.2.1); boundedness
of the denominators of modular symbols (A.2.2); the twisted-sum identity of Section 1.7 (validated, not cited).
K30: none (G does not re-derive a recorded result; it extends F to Sha_an > 1).

REVIEWED s16:B-addendum G: P0 ACCEPT, P1-with ACCEPT (REPAIR wording), P1-without REFUTED (accepted), P2 ACCEPT; B1 INCONCLUSIVE confirmed (REPAIR counts)

## Extensions (22:00Z)

Step s16:ext-review. Same standards as above. Recounts are made by rerunning the analysis scripts READ-ONLY (no `--write`,
no rewrite of any researcher file) on the raw data as they stood at the time stated; where marked, a few items are
recomputed with own code. Nothing in this section is proved; every Track B item stays a CONJECTURE or a test of one.

### X.1 A2' out of sample (`TRACK_B_A.md`, "Out-of-sample extension (20:10Z)") -- ACCEPT; REPAIR (counts now stale)

- Counts of the section, checked at 21:52Z by `analyse.py data/s16_b_a/raw/r_*.txt --nlo=<n>` (read-only) and
  differencing: every number in the two tables is reproduced exactly for the range it claims (N < 6400): new range
  3000 <= N < 6400: 668 classes, 39018 items, A1 38995/0, G0 31692/0, A2' tested 26502/0, rhs nonzero 23196/0,
  controls 5115/0, chance 10^-22591; total N < 6400: 911 classes, 53218 items, A2' 36920 tested, 32325 nonzero, 0
  failures; A2 as stated fails on 27136 of 32325. The out-of-sample split of the B-review (493 pilot items, N < 720;
  8636 on 720 <= N < 3000) is reproduced (65208 - 64715 = 493; 64715 - 56079 = 8636). 0 XBAD lines.
- REPAIR: request R52 has FINISHED since the section was written (all 50 blocks end with `END|`, no `.tmp` file,
  1969 class lines). The section's coverage sentence ("remaining blocks not finished") is now false. Full data,
  recounted at 21:53Z:
  - classes with verified inputs: 1929 of 1969; 40 classes NOT processed (PARI stack overflow in `msfromell` at the
    3433 MB cap; all with 8160 <= N <= 9978; they produce no item line, so they are untested, not failures);
  - items 112601; A1 112578 tested / 0 failures; G0 91246 / 0; A2' (all hypotheses, frozen constant) 76302 / 0;
    A2' with nonzero right-hand side 66663 / 0 failures; chance level over the nonzero items 10^-64951;
  - out of sample w.r.t. the pilot (N >= 720; form and constant fixed on N < 720): 1917 classes, A2' tested 75738,
    **66170 with nonzero right-hand side, 0 failures**; of these, run after the first report (N >= 3000): 1686
    classes, 57534 nonzero items, 0 failures;
  - A2 as literally stated (no n_l) fails on 56038 of the 66663 nonzero items.
  Caution for the researcher: `extension.py`, if rerun, will still print "remaining blocks (request R52) were not
  finished", because its completeness test requires 1969 processed classes; the correct sentence is "1929 of 1969
  classes; 40 classes with 8160 <= N <= 9978 could not be computed (memory), none of them is a failure".
- Independent recomputation: none new (the method was recomputed with own code on 6 items in the B-review, Section 1,
  item 4); the recount above uses the researcher's analysis script and therefore checks bookkeeping, not mathematics.
- Paper count to print: **66170** out-of-sample nonzero items (1917 classes, 720 <= N < 10^4), 0 failures; coverage
  1929 of 1969 rank-2 classes with N < 10^4 (40 not computable).
- Paper wording: "We tested the Mazur-Tate leading-term conjecture at prime level l of good reduction, rank 2, in
  Darmon's form (which contains the factor #E(F_l)). A first formulation without that factor, fixed before the run,
  was refuted by the data (e.g. 389a1, l = 53, q = 13). The corrected form 2 t_2(l) = c_inf n_l (#Sha Tam/tors^2) det H
  (mod q^k) was then fixed on 12 curves with N < 720 and holds on all 66170 further items with nonzero right-hand side
  (1917 curves, 720 <= N < 10^4, l < 600, q^k in {5, 25, 125, 7, 49, 11, 13}), with our explicit candidate for the tame
  height; 40 of the 1969 rank-2 classes with N < 10^4 could not be computed. Sha_an = 1 on every curve tested, so the
  factor #Sha is not tested." Novelty unchanged: KNOWN-CONJECTURE-TEST (Section 2.7).

### X.2 E3' (`TRACK_B_E.md`, "Extension (20:10Z)") -- ACCEPT as a pre-registered out-of-sample test of the branch K = Tam/2 (Tam = 1) only; R60 pending

- Pre-registration: the statement E3' is said to be fixed at 20:09Z and restored verbatim at 20:13Z. The queue shows
  R55 opened and queued at 20:11:42Z and finished at 21:18:49Z; the first output file of `out_ext/` is from 21:05Z.
  I cannot see the file history, but nothing contradicts the claim that E3' (with K = Tam if disc > 0, Tam/2 if
  disc < 0) was fixed before any extension output existed. ACCEPT the pre-registration as stated.
- Counts, checked against `research/experiments/TRACK_B/e/ext_triples.tsv`: 30 triples on 3 pairs (E, q);
  5 with det_3 = 0 (all with delta_3 = 0; E1 holds); 25 with det_3 != 0, delta_3 != 0, and
  delta_3/(u u u det_3^2) = 4 = 1/2 mod 7 (27773a1, 9 triples; 28571a1, 9 triples) and 3 = 1/2 mod 5 (28571a1, 7
  triples). **E3' holds on 25 of 25 new triples.** Both curves: prime conductor, Tam = 1, trivial torsion, Sha_an = 1,
  disc < 0 (so only K = 1/2 is tested out of sample; K = Tam with disc > 0 and any Tam > 1 rest on the discovery sample).
- Independent recomputation (own code, own saturated basis via `ellrank` + `ellsaturation(E,G,500)`, regulators
  1.2231261170 and 1.0067557134 equal to the table; own random generator G_l, own T_l = (n_l/q) G_l, own u_l from
  the non-reduced `elltatepairing`, own phi and det_3): for 28571a1 (q = 7) and 27773a1 (q = 7), the prediction
  (1/2) u u u det_3^2 mod 7 equals the reported delta_3 on 20 of 20 triples, and det_3 = 0 exactly on the two reported
  triples. The triple sums delta_3 themselves were NOT recomputed (`msfromell` at N ~ 28000 needs the 3600 MB stack;
  not a direct run); only the right-hand side is independent.
- Strength of the evidence: the stated chance level 10^-18.2 counts each triple as an independent event of probability
  1/(q-1). Since E2 (the product structure Delta_S = c prod_{i in S} lambda_i) is itself confirmed, the triples of one
  (E, q) carry at most 5 independent constraints for E3' (the vectors (1, 1_S) over 3-subsets of 5 primes span a space
  of dimension 5; I checked the rank is 5 also for the 7 triples of 28571a1, q = 5). Conservative chance level:
  6^-5 * 4^-5 * 6^-5 = 10^-10.8. The paper should give 25 triples on 3 pairs (E, q), 2 curves, and the conservative
  figure (or both figures with this explanation).
- Coverage: 83 of the R55 pairs failed (stack overflow in `msfromell`), none of them is a failure of E3'; the new index
  for non-squarefree conductors was exercised by no completed run (UNTESTED, as the report says).
- R60 (second step, q = 11, 13 on the 16 old curves): still queued at 21:52Z, no output. **Pending (not reviewed by the
  freeze).** If R60 reports, its triples are new (E, q) but not new curves and must be counted separately.
- Paper count to print: **25 of 25** pre-registered triples (2 curves, 3 pairs (E, q), all with Tam = 1, disc < 0);
  discovery sample 24 pairs (E, q) on 14 curves listed separately.
- Paper wording (remark level, not a headline conjecture): "On rank 3 the three-prime half sums satisfy, on all
  computed cases, delta_3 = K u_{l_1} u_{l_2} u_{l_3} det_3^2 with K = Tam if disc > 0 and K = Tam/2 if disc < 0, i.e.
  K = (c_inf/2) Tam, the same shape as in ranks 1 and 2. The constant was read off a discovery sample of 24 pairs
  (E, q) on 14 curves and then tested, as fixed in advance, on 25 triples on two further curves (both with Tam = 1 and
  negative discriminant), with no failure. Torsion and Sha are trivial throughout, conductors below 30000, q in {5, 7}
  out of sample." Novelty: UNSETTLED (as Section 2.10).

### X.3 F1/F3 out of sample (`TRACK_B_F.md`, "Out-of-sample extension (20:10Z)") -- ACCEPT; REPAIR (one count)

- Execution as reported: R54 never ran (cancelled at 21:50Z); the data are ONE direct run of 95 s on the first 12
  classes of `in_oos_b.txt` (`research/experiments/TRACK_B/f/t1_oos_direct.txt`). Out of sample confirmed: none of the
  12 classes occurs in `t1.txt`, `t1_b.txt`, `t1_sha.txt` (the calibration and test data have N <= 1998).
- Own recount from the item lines (own script; frozen C_1 = Sha_an Tam/tors^2 times 1 if disc > 0, 1/2 if disc < 0;
  disc signs computed afresh): pairs under the hypotheses 25; nonzero items 259; zero items 29 (delta = B = 0
  simultaneously in all 29; no item with exactly one side zero); items with delta != C_1 B mod q: 0. Controls 10 (q | N),
  2 (q | Tam), 3 (surjectivity not certified), as reported. (tors, Tam) on the tested pairs: (1,4), (1,6), (1,9), (2,8),
  (2,16), (2,20), (3,90), (4,96).
- REPAIR: "the other 10 give 25 pairs" -- 10 classes have data, but only 9 contribute pairs under the hypotheses
  (2700h has every q outside the hypotheses: q | N or surjectivity not certified). Write "10 classes computed, 25 pairs
  (E, q) on 9 of them".
- Independent recomputation (own code: own saturated generator, own `mseval` half sums with `znprimroot(l)` logs, own
  Tate pairing): 6906b (q = 7; l = 43, 911, 1667) and 5210c (q = 11; l = 397, 727, 881): (delta(l), B_l(P,P)) =
  (2,3), (6,2), (6,2), (3,5), (5,1), (8,6), equal to the reported values in 6 of 6, and delta = C_1 B in 6 of 6
  (C_1 = 3 mod 7, disc < 0; C_1 = 5 mod 11, disc > 0).
- Weight: small (10 classes instead of the planned 839; the chance figures 10^-216 for F1 and 10^-24 for F3 are
  internal, per item resp. per pair). No Sha factor exercised (Sha_an = 1 throughout).
- Paper count to print: **25 pairs (E, q), 259 nonzero items, 0 failures**, on 9 rank-1 curves with 2000 <= N < 10^4
  not used for calibration.
- Paper wording: "A small out-of-sample check of F1 with the constant C_1 frozen (25 pairs (E, q), 259 nonzero items,
  on 9 curves of rank 1 with 2000 <= N < 10^4 not used to find or calibrate it, Tam up to 96, torsion up to 4) found no
  failure; the planned sample of 839 classes could not be run." Novelty unchanged (REFINEMENT / UNSETTLED, Section 2.5).

### X.5 Track A: S16 integration (`research/s15/INPUTS_RUN.md`, "S16 integration (20:10Z)"; `data/s16_cov/`)

Scope (as dispatched): only whether counts are reported correctly from the data and whether the rule conditions are
those of `research/s16/REFEREE_SAT.md` (SPEC.1, SPEC.2, Section 9). No pair is accepted as closed here unless all its
gaps are accepted.

- State at 21:58Z: `INPUTS_RUN.md` has NO section "S16 integration (20:10Z)" (last section "S16 saturation (17:45Z)").
  So there are no reported counts to check; the counts below are read from `data/s16_cov/` (R58, real run, written
  21:18Z-21:19Z) and `data/s16_sat/sat_all.csv`, by own read-only scripts. The hypothetical-acceptance run (R59) is
  still queued.
- Rule conditions, checked row by row against `sat_all.csv`:
  - p = 2, rule P2r1: 10243 rank-1 rows; each has `p2_rule = P2r1` in `sat_all.csv` (0 mismatches), curve = class + "1"
    on all, `sat_cert = 1`, k and j pinned, one S_an_exact over the pinned D, ord_2 S_an_exact = 0 = s on all 10243
    (recomputed from the fraction). The code (`scripts/s16_sat_merge.py`) implements SPEC.2 (cubic_certified, r1 = r2 = 1,
    S_an equal over pinned D, ord_2 S_an = s; `anomaly` only when all certificates hold; failing certificates keep
    E-P2 with the reason: 564 `no_pair`, 4 `no_sat`, 0 `anomaly`). Gaps carried: R1CLEM + TH0 + P1 + C5 on all, and
    C5A on exactly the 6630 rows with disc < 0 (0 errors either way), as required. (D1)-(D4) and lbcert carry no gap
    id; they are the stated contracts accepted in `research/s15/REFEREE_LEMMAS.md` and must be listed as assumptions in
    the paper. R-SAME and (G1)-(G4) are taken from the index rows' status `ok`; not re-verified here.
  - odd p, rule C1 with the saturation certificate: 29344 rows drop M1, M3, M4, M4s, Q1PIN; every one has
    `sat_cert = 1`, k_pin AND j_pin (SPEC.1 satisfied), keeps C1, R1CLEM + TH0 (SPEC.1), P1 and C5; C5A on exactly the
    18820 rows with disc < 0; v_an = ord_p S_an_exact on 29344 of 29344. 163 C1 rows with a class-level pin still keep
    M1-Q1PIN (conservative; not an error).
- Counts from the data (rank 1, 10811 classes, 5000 <= N <= 9999): real run: 0 rank-1 classes closed (7026
  conditional, 3785 exception); rank-1 pair rows: 5173 closed, 82483 conditional (10243 of them P2r1 at p = 2),
  4466 exception. If TH0, C1, PREPRINT, C5A, R1CLEM, P1 were accepted (the R59 scenario, computed here by own script,
  not by R59): 6916 rank-1 classes closed, 110 conditional (remaining gaps M4/M4s on 112 rows, M1/M3/Q1PIN on 87, CM
  on 15), 3785 exception.
- Gaps that remain open for every P2r1 pair and every odd-p C1 pair with the certificate: TH0 (removed only by
  CITE-GAP C1', page image of Ch. I (4.3)), R1CLEM, P1 (ellratpoints contract), C5A where disc < 0, and at odd p also
  C1 (Lawson-Wuthrich Theorem 14 citation). **No pair from this integration is closed**; the paper may say
  "conditional on TH0, R1CLEM, P1 (and C5A when disc < 0; C1 at odd p)".
- Verdict: rule conditions ACCEPT (as implemented, they match SPEC.1, SPEC.2 and Section 9); reported counts:
  pending (no section to check at 21:58Z). Counts to print, if the section is not written: P2r1 10243 classes
  conditional; odd-p C1 rows with saturation certificate 29344; 0 rank-1 classes closed in the real run.

### X.4b G extension (`TRACK_B_G.md`, "Extension (20:10Z)", E.1-E.7, read at 22:08Z) -- ACCEPT; REPAIR (wording)

- Pre-registration: E.2 (EA0, EA1, EB1-EB3 with kill rules) is dated before the runs; file birth times are consistent
  (code test `h_test.txt` 20:15Z, first part-A shard 20:59Z, first part-B shard 21:02Z; the EB3 second pass was added
  at about 21:14Z after 5 EB3 items were known, as the section says; the 18 EB3 items include those 5). EA1 is the
  candidate already accepted in the addendum (A.2.5), so it has no look-elsewhere cost. ACCEPT.
- Own recount from the raw lines (own scripts; frozen C_1 = (comp/2) Sha_an Tam/tors^2):
  part A (`t_ext_a1..a4.txt`): 111 classes (Sha_an 4: 40, 9: 60, 16: 11), 293 pairs under the hypotheses with items,
  287 with a nonzero item, 6 with zero items only; 840 nonzero items, 124 zero items in the 287 pairs (+7 in the 6
  zero-only pairs), no item with exactly one side zero; 0 items with delta != C_1 B; discriminating pairs 278
  (Sha_an 4: 97, 9: 156, 16: 25), equal-candidate pairs 9 (Sha_an = 16, q = 5); the candidate without Sha_an fails on
  278 of the 287. Controls: 84 (q | N), 8 (q | Tam), 1 (surjectivity). Every reported number is reproduced.
  Part B (`h_sha25_b1..b3, d1, e`, deduplicated by (class, l)): 14 classes, 358 items; EB1 153 / 121 / 84 in the strata
  v_5(n_l) = 0 / 1 / >= 2, 0 failures; EB2 97 / 65 / 30, 0 failures; EB3 18 items (14 with nonzero prediction, 4 with
  predicted 0), 18 of 18 equal to 25 (C_1/25) B_l mod 125. Reproduced.
  Totals with Section 3: 177 classes, 460 pairs with a nonzero item, 446 discriminating pairs (168 + 278), 0 failures.
- Independent recomputation: right-hand side only. 106979a (q = 7, l = 71, 379, 659, 673, 743, 1667): own generator
  (height 1.3005678460 = regulator of the table) and own Tate pairing give B_l = 3, 3, 6, 2, 1, 6, equal to the
  reported values in 6 of 6; delta = 2 B (C_1 = 2) on these. The numerical symbols (left-hand side) were not
  recomputed (conductors >= 59280, no exact modular-symbol space; the device was validated by the researcher on 803
  exact items and checked with own code in the addendum, A.2.1).
- REPAIR (wording): (1) "840 nonzero, 124 zero" must say "124 zero items in these 287 pairs"; (2) the calibration of
  the part-B code (delta_k modulo 5^k) rests on ONE class (37a), as E.5 says: the paper must state it; (3) direct runs
  beyond the 2-minute limit (`h_cal.txt`, `h_test.txt`, about 7 minutes) are a process deviation, not a result issue.
- Paper counts to print: EA1 **278 discriminating pairs (111 new classes), 0 failures**; overall **446 discriminating
  pairs on 177 classes**; EB1 358 items, EB2 192 items, EB3 **18 of 18** (q = 5, Sha_an = 25, 14 classes).
- Paper wording: "The factor Sha_an in the constant C_1 = (comp/2) Sha_an Tam/tors^2 was tested on 177 rank-1 curves
  with Sha_an in {4, 9, 16, 25}: on all 446 pairs (E, q) where the value with Sha_an differs from the value without it,
  the data agree with the value with Sha_an. For the 14 curves with Sha_an = 25 and q = 5 the sums vanish modulo 5
  and 25 at every tested prime l = 1 mod 25, admissible or not, and at the 18 tested primes l = 1 mod 125 with 5 || n_l
  the first nonzero term is 25 (C_1/25) B_l mod 125, as predicted in advance. The symbols are computed numerically and
  rounded (denominators observed 1 or 2); Sha_an is the analytic order." Novelty: as in the addendum (A.2.7).

### X.4a D2* out of sample (`TRACK_B_D.md`, "Out-of-sample extension (20:10Z)", read at 22:09Z) -- ACCEPT; REPAIR (chance figure)

- Out of sample: all 183 classes have N >= 5020, above every class of Section 6 (N < 5020); formula, constant,
  script and cost bounds unchanged (the added TEND stop time changes no value). Shard 5515-5904 ends with
  `STOP|end time before 5834b`; 98 + 85 class lines, as stated.
- Recount by rerunning the researcher's `analyse.py` on the two files with its outputs redirected to a scratch copy
  (no researcher file touched): every entry of the table is reproduced: q = 5: 106 items, 50 with a quadruple, 1056
  pairs, 827 with det != 0, D0 521/0, D1 1056/0, D2 165/0, D2* 827/0; q = 7: 62, 31, 470, 397, 272/0, 470/0, 62/0,
  397/0; q = 11: 2, 2, 12, 12; q = 13: 1, 1, 6, 6; all: 171 items, 1544 pairs, **1242 D2* checks, 0 failures**,
  302 pairs with det = 0 all with delta = 0; controls (q | Tam): 86 D2* checks, 0 failures, D1 "fails" 86 as
  expected (delta = 0 identically). No gp/python mismatch. The scrambled control fails (D1 446, D2 188 of 230),
  so the checks are not vacuous.
- Independent recomputation (own code: own saturated basis, own random T_l, own self-pairing <T,T+R>/<T,R>, own
  `mseval` two-prime half sums, own comp, Tam, tors, Sha_an from the table): 9 pairs on 5022c (q = 5; (71,311),
  (71,331), (311,541)), 5546a (q = 5; (71,151), (71,461), (461,811)), 5528a (q = 7; (71,337), (337,547), (71,631)):
  delta(l_1,l_2) = 4, 2, 1, 3, 2, 3, 6, 3, 0 equal to the reported values, and D2* (right-hand side from my own
  lambda and det) holds in 9 of 9, including one det = 0 pair.
- REPAIR: "each an independent test of chance probability 1/q, product 10^-933" overstates the evidence: given D2
  (accepted), the pairs of one (E, q) are not independent. The researcher's own script prints the count over
  independent constraints: 10^-310.7 for these 1242 checks. Print that figure (or both, with the explanation).
- Coverage: 183 of the 1379 classes with 5020 <= N < 10^4 (N < 5834); say so.
- Paper count to print: **D2* 1242 of 1242 pairs (det != 0) on 183 further rank-2 curves, 5020 <= N < 5834**;
  cumulative outside the calibration classes 5821 of 5821 (as in `summary.json`, not recounted here).
- Paper wording: "With every ingredient frozen, D2* was then tested on the next 183 rank-2 curves
  (5020 <= N < 5834), none examined before: it holds on all 1242 pairs with nonzero determinant (q in {5, 7, 11, 13};
  chance level 10^-311 counting only constraints independent of D2), and every pair with zero determinant has
  delta = 0." Novelty unchanged (Section 2.4).

### X.5 addendum (22:10Z): coordinator's counts for p = 2

The figures sent by the coordinator (rank 1, p = 2: 10243 rows P2r1 conditional, gaps R1CLEM+TH0+P1+C5+C5A on 6630 and
R1CLEM+TH0+P1+C5 on 3613; 568 exception) are exactly my counts above. The rule code in `scripts/s15_coverage.py`
(p = 2 branch) requires `sat_cert = 1`, `p2_rule = P2r1`, the descent row present and on curve 1, w = -1, s = 0,
ord_2 S_an = 0 and `theta_excl = 1`, on top of the SPEC.2 checks of `s16_sat_merge.py`: as in REFEREE_SAT.md, ACCEPT.
Correction to the suggested wording: the open gap list is TH0, R1CLEM and P1 (and C5A when disc < 0), not only TH0
and P1. Paper wording: "For 10243 rank-1 classes with 5000 <= N <= 9999 the 2-part of BSD follows from our
certificates conditionally on (TH0), the gap R1CLEM, the stated contract (P1) of `ellratpoints`, the descent contract
(D1)-(D4) and the L-value certification routine, and, for the 6630 classes with negative discriminant, on the period
formula for the area (C5A). None of these classes is counted as unconditionally verified."

### X.6 Summary of the extension verdicts (22:11Z)

| item | verdict | count to print |
|---|---|---|
| A2' out of sample (X.1) | ACCEPT; REPAIR (R52 finished: counts and coverage sentence stale) | 66170 nonzero items, 1917 curves, 720 <= N < 10^4, 0 failures; 1929 of 1969 classes computed |
| E3' (X.2) | ACCEPT (branch K = Tam/2, Tam = 1 only); R60 pending | 25 of 25 triples, 2 new curves; chance 10^-10.8 (independent constraints) |
| F1/F3 out of sample (X.3) | ACCEPT; REPAIR (9 classes with pairs, not 10) | 25 pairs, 259 nonzero items, 0 failures |
| D2* out of sample (X.4a) | ACCEPT; REPAIR (chance figure) | 1242 of 1242 pairs, 183 curves, 5020 <= N < 5834; 10^-311 |
| G extension (X.4b) | ACCEPT; REPAIR (wording) | 278 new discriminating pairs, 446 in all on 177 curves; EB3 18 of 18 |
| Track A integration (X.5) | rule conditions ACCEPT; counts confirmed from the data (no INPUTS_RUN section written) | P2r1 10243 classes conditional (6630 with C5A); 0 rank-1 classes closed |

Note on R60 (22:10Z): the queue records R60 as ended at 21:58:19Z with result "failed: R60.q killed"; no output
directory `out_ext_q/` exists and `TRACK_B_E.md` reports nothing from it. So the second E3' step produced no data:
there is nothing to review, and the cases K = Tam (disc > 0) and Tam > 1 remain supported only by the discovery sample.

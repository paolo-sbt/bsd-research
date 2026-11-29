# Track B, target (a): the Mazur-Tate element at a good prime level on curves of rank 2

Status: numerical test of a published conjecture in a normalisation fixed here (KNOWN-CONJECTURE-TEST).
Nothing in this file is proved, except the two elementary remarks marked "(checked)" which are verified
by exact computation on every item. The primary text of Mazur-Tate 1987 was NOT accessed
(`research/lit/mazurtate1987.md`); the formula tested below is our reconstruction of the leading-term
conjecture (form of source B there: "#Sha * R_S * J_S") and is attributed to that paper only provisionally.

## 1. Statements

Setting. E/Q optimal of rank 2 and conductor N (minimal model, a-invariants from
`data/external/ecdata/allbsd.*`), P_1, P_2 a basis of E(Q) modulo torsion. l a prime not dividing N,
a_l the trace of Frobenius, n_l = l + 1 - a_l = #E(F_l). q >= 5 a prime with q^k exactly dividing l - 1.
g_l = `znprimroot(l)`, log_l the discrete logarithm in base g_l, read modulo q^k.
mu(a/l) = `mseval(M,xpm,[a/l,oo])` with `[M,xpm] = msfromell(E,1)` (plus symbol; rational numbers).
c_inf = number of connected components of E(R) (2 if the discriminant is positive, 1 otherwise).
S(E) = Sha_an(E) * Tam(E) / #E(Q)_tors^2 (last column, Tamagawa product and torsion order of `allbsd.*`).

Normalisation of the symbol (checked on the rank-0 curves 11a1, 14a1, 15a1, 17a1): mu(0) = - L(E,1)/omega_1
with omega_1 = `E.omega[1]`, i.e. mu = - c_inf * x where x is the symbol normalised by the full real
period Omega = integral over E(R) of |omega| = c_inf * omega_1 (so that x(0) = L(E,1)/Omega, the
quantity equal to S(E) under the Birch-Swinnerton-Dyer formula in rank 0).

Sums: t_j(l) = sum over 1 <= a <= (l-1)/2 of mu(a/l) * binomial(log_l(a), j), j = 0, 1, 2, in Z/q^k
(well defined for q >= 5 when the mu(a/l) are q-integral: log_l is defined modulo (l-1)/2 on
(Z/l)^*/{+-1}, and binomial(x + (l-1)/2, 2) = binomial(x, 2) modulo q^k). In terms of the element
theta_l = sum_a mu(a/l) [a] of the group ring of G_l = (Z/l)^*/{+-1}, with sigma the class of g_l:
t_0 is the augmentation, and theta_l in I^2 implies t_0 = t_1 = 0; for theta_l in I^2, t_2 is the
coefficient of (sigma - 1)^2 in I^2/I^3 = Z/((l-1)/2), reduced modulo q^k.

Tame height. For R in E(Q) reducing to O modulo l and to a nonsingular point modulo every bad prime,
write R = (alpha/D^2, beta/D^3) in lowest terms and put lambda_l(R) = log_l(alpha/beta mod l) in Z/q^k
(l divides D, so alpha, beta are units at l; the sign of beta does not matter since log_l(-1) = (l-1)/2
is 0 modulo q^k). For any P in E(Q): let c >= 1 be minimal with cP nonsingular modulo every bad prime,
o the order of cP in E(F_l); if q does not divide c*o,
  h_l(P) := (c o)^-2 * lambda_l(o c P) in Z/q^k.
(c divides the exponent of the component groups, o divides n_l; so h_l is defined on all of E(Q) as soon
as q does not divide Tam(E) * n_l.) Put
  H_11 = 2 h_l(P_1), H_22 = 2 h_l(P_2), H_12 = h_l(P_1+P_2) - h_l(P_1) - h_l(P_2), det H = H_11 H_22 - H_12^2.
Heuristic origin (not a proof, not used): alpha/beta is the unit part at l of t(R)/D with t = -x/y, the
analogue of sigma(R)/D in the p-adic height; lambda_l is the Mazur-Tate canonical height attached to the
idele class character cutting out Q(zeta_l)^+, on the subgroup where the tame splitting exists.

**G0 (gate).** h_l is a quadratic function: h_l(P_1+P_2) + h_l(P_1-P_2) = 2 h_l(P_1) + 2 h_l(P_2) in Z/q^k.
(Four independent computations per item; expected to be a theorem, derivable from
D(R+R') D(R-R') = D(R)^2 D(R')^2 (x(R) - x(R')) and the formal group; not written out here.)

**A1 (order of vanishing; restated conjecture, part 1).** If q does not divide #E(Q)_tors:
t_0(l) = 0 and t_1(l) = 0 in Z/q^k. (t_0 = (a_l - 2) mu(0)/2 = 0 exactly, since L(E,1) = 0: only t_1 is a test.)

**A2 as stated in `research/TRACK_B.md`** (no factor n_l): t_2 = kappa * S(E) * det H with one kappa in
{+-1, +-2, +-1/2, +-4, +-1/4} for all (E, l, q). **REFUTED** (Section 4): the local factor lost in the
secondary source is not constant.

**A2' (leading term; the precise statement tested).** Hypotheses: l prime not dividing N; q >= 5,
q^k exactly dividing l - 1, q not dividing N * n_l * Tam(E) * Sha_an(E) * #E(Q)_tors. Then
  2 t_2(l) = c_inf * n_l * S(E) * det H   in Z/q^k.
Equivalently, for the symbol x = -mu/c_inf normalised by the full real period:
  sum_{1<=a<=(l-1)/2} x(a/l) binomial(log_l a, 2) = - (1/2) n_l * Sha_an * Tam / tors^2 * det H.
This has the same shape as the rank-0 identity (a theorem given the Birch-Swinnerton-Dyer formula in
rank 0, from the Hecke relation sum_{a=1}^{l-1} x(a/l) = (a_l - 2) x(0)):
  sum_{1<=a<=(l-1)/2} (x(a/l) - x(0)) = - (1/2) n_l * x(0),
so the "local factor" at a good prime l is n_l = #E(F_l) in both ranks, and the constant is -1/2.
In the language of the secondary source B: R_S * J_S corresponds to n_l * Tam/tors^2 * det H, with the
regulator taken on E(Q) x E(Q) by extending the pairing with denominators prime to q.

## 2. Relation to earlier numerical work (what is new)

- Llerena-Cordova (arXiv 2412.17703v2; read in the HTML version for this step): theta elements of prime
  level p where p DIVIDES N with split multiplicative reduction (425,713 pairs (E,p), N <= 50,000
  complete, partial up to 90,134). Tested there: the restated Conjecture 5 at M = p (no failure), the
  multiplicative form of Conjecture 6 at M = p (886 failing pairs, all with a prime of the relevant set
  dividing #E(Q)_tors; repaired by inverting #E(Q)_tors), and a weak order statement for rank > 0
  (367 failing pairs, same repair). No regulator, no height pairing, no #E(F_p), no prime of good
  reduction, and no leading term in rank >= 1 occur in that paper.
- This file: primes l of GOOD reduction, rank 2, the value in I^2/I^3 against a regulator. Disjoint cases;
  no contradiction is possible: our hypotheses already include q not dividing #E(Q)_tors (the repair found
  there), and none of the failures there concerns a good prime.
- Mazur-Tate 1987, Section 3.2 (own numerics) and Portillo-Bobadilla (variant of the order conjecture):
  cited by the above, not read; range unknown. We found no published test of the leading term at order 2.
  "New" is therefore provisional and concerns the test only, not the conjecture.

## 3. Method

Scripts: `experiments/s16_b_a/mt2.gp` (computation, PARI/GP, exact arithmetic), `run_range.sh`, `shard.sh`
(one process per block of 200 conductors), `analyse.py` (verdicts, `data/s16_b_a/items.csv`,
`curves.csv`, `summary.json`). Raw lines: `data/s16_b_a/raw/r_*.txt`, pilot `g0_pilot.txt`,
validation `validate_389a_433a.txt`.

1. Inputs verified per curve: torsion order and Tamagawa product recomputed and compared with the table;
   basis from `ellrank` + `ellsaturation(E,G,200)`, accepted only if the regulator agrees with column 10
   of `allbsd.*` to relative error < 10^-10 (this excludes any index > 1).
2. Points: P_1, P_2, P_1+P_2, P_1-P_2; for each the minimal c with cP nonsingular at all bad primes
   (singularity tested on the partial derivatives of the minimal equation), cP computed exactly.
3. alpha/beta of o*(cP) modulo l without computing the point: for Q = cP = (A/d^2, B/d^3) nonsingular
   everywhere, o*Q = (phi_o/(d psi_o)^2, omega_o/(d psi_o)^3) in lowest terms, with the division
   polynomials evaluated at Q and cleared of denominators; modulo l, psi_o = 0 and
   alpha/beta = -2 psi_2 psi_{o-1} psi_{o+1} / (psi_{o+2} psi_{o-1}^2 - psi_{o-2} psi_{o+1}^2),
   the psi_k (k <= o+2) from the doubling recurrences modulo l. Cases o = 1 (l | d) and o = 2: exact point.
   Cross-check: whenever o <= 12 (pilot: o <= 40 or 60) the point o*Q is also computed exactly and the
   two values of alpha/beta mod l compared (up to sign); a disagreement prints an XBAD line.
4. t_j: exact rational sums of the symbols, reduced modulo q^k; an item whose sums have a denominator
   divisible by q is recorded with status "den" and not tested.
5. Sample: all rank-2 classes with N < 10^4 (1969), every prime 7 <= l < 600 not dividing N with
   l = 1 modulo some q in {5, 7, 11, 13}; one item per (E, l, q). Items violating a hypothesis are kept
   in `items.csv` with flags (N: q | N, T: q | torsion, C: q | Tam, S: q | Sha_an, L: q | n_l) and
   reported as controls when the heights are defined.
6. Calibration, frozen before the main run: on the first 50 items with nonzero right-hand side for each
   sign of the discriminant (curves 389a1, 433a1 and the pilot range N < 720), exactly one constant fits
   every item once the factor n_l is included: kappa = 1 for c_inf = 2 and kappa = 1/2 for c_inf = 1 with
   the symbol of `msfromell`, i.e. the single constant -1/2 for the symbol normalised by the full real
   period. (For q = 5 the constants -4 and -1/4 coincide with 1 modulo 5; they fail for q > 5.)

## 4. Results

### 4.1 Completed: validation and pilot (12 classes, N < 720; direct runs, about 1.3 s in total)

Classes: 389a, 433a, 446d, 563a, 571b, 643a, 655a, 664a, 681c, 707a, 709a, 718b (all rank-2 classes with
N < 720); every prime l < 600 with l = 1 mod q, q in {5, 7, 11, 13}. Files: `data/s16_b_a/validate_389a_433a.txt`,
`data/s16_b_a/g0_pilot.txt` (704 items; `items.csv` and `summary.json` now hold the tier-1 data of 4.2,
which contain these items again).

| check | items tested | failures |
|---|---|---|
| inputs: torsion, Tamagawa product, regulator of the saturated basis vs table | 12 curves | 0 |
| recurrence vs exact multiple (o <= 60 on 389a/433a, o <= 40 elsewhere) | all such points | 0 (no XBAD line) |
| q-integrality of t_0, t_1, t_2 | 704 | 0 |
| A1: t_0 = t_1 = 0 mod q^k | 704 | 0 |
| G0: parallelogram law for h_l (q not dividing c*o for the four points) | 598 | 0 |
| A2': 2 t_2 = c_inf n_l S det H mod q^k, all hypotheses | 564 | 0 |
| ... of which right-hand side nonzero (unit: 488) | 493 | 0 |
| control, q divides N (heights defined) | 33 (30 nonzero) | 0 |
| control, q divides n_l but all four heights still defined | 1 | 0 |

Nonzero items by modulus (tested = passed): 5: 138, 25: 26, 125: 8, 7: 119, 49: 21, 11: 90, 13: 91;
by c_inf: 200 items with c_inf = 2 (5 classes), 293 with c_inf = 1 (7 classes).
Chance level: a false identity would hold on a nonzero item with probability about q^-k; the product over
the 493 nonzero items is 10^-480 (items for the same (E, l) and different q are independent congruences;
the calibration consumed 100 of them). The 106 remaining items have q dividing c*o for some point
(mostly q | n_l) and no height.

A2 as stated in `research/TRACK_B.md` (no factor n_l): refuted by exact data. Kill rule applied: one
verified item suffices, e.g. E = 389a1 (basis (0,-1), (1,0); regulator matches; Tam = tors = Sha_an = 1),
l = 53, q = 13: a_l = -6, n_l = 60, t_2 = 2, det H = 10, so t_2/(S det H) = 8 mod 13, which is not in
{+-1, +-2, +-1/2, +-4, +-1/4} mod 13 = {1, 12, 2, 11, 7, 6, 4, 9, 10, 3}. Failing residues as a function
of the local data, as the rule requires: on all 493 nonzero items the ratio t_2/(S det H) equals
c_inf * n_l / 2 modulo q^k (no dependence on c_v or torsion beyond S; all 12 curves have torsion prime
to q). Sample (389a1, c_inf = 2):

| l | q^k | a_l | n_l | t_2 | det H | t_2/(S det H) | n_l mod q^k |
|---|---|---|---|---|---|---|---|
| 11 | 5 | -4 | 16 | 4 | 4 | 1 | 1 |
| 23 | 11 | -4 | 28 | 3 | 6 | 6 | 6 |
| 29 | 7 | -6 | 36 | 3 | 3 | 1 | 1 |
| 43 | 7 | 12 | 32 | 5 | 3 | 4 | 4 |
| 53 | 13 | -6 | 60 | 2 | 10 | 8 | 8 |
| 79 | 13 | -13 | 93 | 7 | 10 | 2 | 2 |
| 89 | 11 | -8 | 98 | 5 | 6 | 10 | 10 |
| 101 | 25 | -4 | 106 | 3 | 13 | 6 | 6 |

With kappa = 1 and no factor n_l, 419 of the 493 nonzero items fail; each of the ten admissible constants
fails on most items of each sign class (`summary.json`, key "kappa_hits_as_stated(no n_l)").

### 4.2 Tier 1 (all 1969 classes, N < 10^4)

Request R43 (six shards by conductor range, `experiments/s16_b_a/shard.sh LO HI 200`, stack 3600 MB,
estimated 40 to 80 core-minutes from pilot timings: 0.35 s per curve near N = 3000, 0.7 s near 5000,
1.3 s near 7000, 3.5 s near 10^4; some curves near 10^4 need more than 2 GB of PARI stack in `msfromell`).
<!-- T1 -->
Completed blocks: 32 of 50 (0 <= N < 6400; the remaining blocks (requests R43, R52) were not complete when this file was written).
Files `data/s16_b_a/raw/r_*.txt`; `items.csv`, `curves.csv`, `summary.json` are computed from these blocks
(they contain the pilot curves again).

Classes processed with verified inputs: 911.
Items (E, l, q): 53218; with a q-divisible denominator in t_j: 0.

| check | items tested | failures |
|---|---|---|
| A1: t_0 = t_1 = 0 mod q^k (q not dividing torsion) | 53195 | 0 |
| G0: parallelogram law | 43444 | 0 |
| A2': all hypotheses | 36920 | 0 |
| ... right-hand side nonzero (unit: 31854) | 32325 | 0 |
| recurrence vs exact multiple (o <= 12) | all such points | 0 |

Classes with at least one nonzero item: 911. Nonzero items with c_inf = 2: 12775, with c_inf = 1: 19550. By modulus:

| q^k | tested | rhs nonzero | passed (rhs nonzero) | failed |
|---|---|---|---|---|
| 5 | 11202 | 8999 | 8999 | 0 |
| 25 | 1577 | 1502 | 1502 | 0 |
| 125 | 541 | 535 | 535 | 0 |
| 7 | 8917 | 7722 | 7722 | 0 |
| 49 | 1311 | 1279 | 1279 | 0 |
| 11 | 6522 | 5932 | 5932 | 0 |
| 13 | 6850 | 6356 | 6356 | 0 |

Controls outside the hypotheses with heights defined (N: q | N, L: q | n_l, S: q | Sha_an): flag L: 78 tested (65 nonzero), 0 failures; flag NL: 14 tested (11 nonzero), 0 failures; flag N: 6432 tested (5528 nonzero), 0 failures.
Items without heights (q divides c*o for one of the four points, mostly q | n_l): 9774.
A2 as stated (no factor n_l, kappa = 1) fails on 27136 of the 32325 nonzero items.
Chance level of A2' over the nonzero items: 10^-31454 (product of q^-k).
<!-- /T1 -->

## 5. Acceptance criterion and verdict

Criterion of `research/TRACK_B.md`: G0 passes, A1 without failure, the leading-term statement with frozen
constant holds for every item after calibration, at least 2000 items with nonzero right-hand side.
<!-- V -->
G0: passed (43444 items). A1: no failure (53195 items). A2' with the frozen constant: no failure, 32325 items with nonzero right-hand side (threshold 2000). **Verdict for A1 and A2': CONSISTENT** on the completed part of the sample (911 of 1969 classes; the sample-size condition of the criterion is met, the coverage condition "all 1969 classes" is not: the remaining blocks are produced by requests R43 and R52 and are analysed by rerunning `analyse.py` and `fill_report.py`).
**Verdict for A2 as literally stated in `research/TRACK_B.md`: REFUTED** (kill rule; Section 4.1), the missing factor being n_l (and the period normalisation c_inf/2).
<!-- /V -->

## 6. Limitations

- The primary source was not read. A2' is a reconstruction (factor n_l, constant -1/2, pairing on
  E(Q) x E(Q) with denominators inverted); agreement with the published leading-term conjecture
  (regulator on E(Q) x E_S(Q) times an integer J_S) is expected through
  [E(Q) : E_S(Q)] * #coker = n_l but NOT verified against the text.
- lambda_l is a candidate formula for the tame height; G0 supports it, and the fit of A2' supports the
  combination, but a compensating error (the same factor on both sides) cannot be excluded by this test.
- Only prime levels l (good reduction), l < 600, q in {5, 7, 11, 13}, prime-to-(N Tam Sha tors n_l) part;
  q = 3 and q dividing n_l (where the pairing on E(Q) x E_S(Q) has a genuinely different regulator) are
  not tested; composite levels are the subject of target (d).
- Sha_an = 1 for all 1969 rank-2 classes with N < 10^4, so the factor Sha_an is NOT tested; the factors
  Tam and 1/tors^2 are (torsion orders 1 to 5 occur, items with q | torsion being excluded; the Tamagawa product varies). The regulator of
  the table is used only to certify the basis. The test is a congruence modulo q^k, not an identity
  of rational numbers.
- Evidence is numerical. Nothing here is a proof.

## Out-of-sample extension (20:10Z)

The statement A2', its constant and the scripts were frozen before these blocks ran (Sections 1 and 3; first report at 19:13Z on N < 3000). Nothing was refitted.

### New range only (N >= 3000)

classes with verified inputs: 668; items (E, l, q): 39018 (q-divisible denominators: 0)

| check | items tested | failures |
|---|---|---|
| A1: t_0 = t_1 = 0 mod q^k | 38995 | 0 |
| G0: parallelogram law | 31692 | 0 |
| A2': all hypotheses, constant frozen on the pilot | 26502 | 0 |
| A2': right-hand side nonzero | 23196 | 0 |

A1 outside its hypothesis (q divides torsion): 23 items, 0 with t_1 nonzero. Controls with q | N (heights defined): 5115 tested, 0 failures. Chance level over the nonzero items: 10^-22591.

### Total (all completed blocks)

classes with verified inputs: 911; items (E, l, q): 53218 (q-divisible denominators: 0)

| check | items tested | failures |
|---|---|---|
| A1: t_0 = t_1 = 0 mod q^k | 53195 | 0 |
| G0: parallelogram law | 43444 | 0 |
| A2': all hypotheses, constant frozen on the pilot | 36920 | 0 |
| A2': right-hand side nonzero | 32325 | 0 |

A1 outside its hypothesis (q divides torsion): 23 items, 0 with t_1 nonzero. Controls with q | N (heights defined): 6432 tested, 0 failures. Chance level over the nonzero items: 10^-31454.

Recurrence vs exact multiple: 0 XBAD lines in all blocks.

Coverage: 911 of 1969 classes; blocks complete for 0 <= N < 6400. The remaining blocks (request R52) were not finished when this section was written; rerun `analyse.py` and `extension.py` to include them.
**Verdict: A1 and A2' CONSISTENT out of sample** (no failure; the constant c_inf/2 and the factor n_l were fixed on N < 720 and not changed).
A2 as stated in `research/TRACK_B.md` (no factor n_l) stays REFUTED: it fails on 27136 of the 32325 nonzero items in total.
Unchanged limitations: primary source not read; Sha_an = 1 on every class (factor untested); l < 600, q in {5, 7, 11, 13}.

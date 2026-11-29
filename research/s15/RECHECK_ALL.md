# Independent recheck of all 3884 closed classes (step s15:recheck)

Verdict: CONSISTENT. Coverage: all 3884 classes with `class_status = closed` in
`bsd-research/data/s15/generic.csv` (not a sample): 2191 type S, 1693 type NS, 0 CM; by N mod 4:
0: 1693, 1: 372, 2: 1373, 3: 446. This includes the 570 classes (446 with N = 3 mod 4, 124 with
P2r0e) that neither the sample recomputation (`VERIFY_NUMERICS.md`) nor the class-by-class check
(`REFEREE_COVERAGE.md`) covered.

## Files

- `bsd-research/scripts/s15_recheck.gp`: the recomputation (PARI/GP 2.19.1, one thread, realprecision 60).
- `bsd-research/scripts/s15_recheck.py`: driver (`prep`, `run SHARD`, `merge`): shards by conductor mod K, resumable
  output, comparison with the stored tables, writes the results below.
- `bsd-research/data/s15/recheck.csv` (one row per class; written as `.part`, then renamed; last line
  `#complete 5000 9999`) and `bsd-research/data/s15/recheck_summary.json`.

## Method

Only two inputs are taken from the tables: the a-invariants of curve 1 (`ainvs_min` of `data/s15_inputs/period_*.csv`)
and the denominator bound den = n_inf M0 g of the same row. Everything else is recomputed per class:

1. Curve identity: the lbcert row and the descent row (`sel10k_2part.csv`) have curve label class + "1" and their
   a-invariants have the same minimal model as `ainvs_min`; `ainvs_min` is itself minimal (`ellminimalmodel`).
2. Conductor (`ellglobalred`) equals N; root number `ellrootno` = +1; L(E,1) > 1e-8 x Omega (rank 0).
3. x = L(E,1)/(n_inf omega_1) with `lfun` at 60 digits; the integer n = round(x den) satisfies |x - n/den| < 1e-30
   (it is below 1e-70 in all classes); n/den equals the pinned `x_claim` of the period row and `x` of `p2_r0.csv`;
   period row `pin = pinned`.
4. Torsion of curve 1 and of every curve of the class (`ellisomat`, `elltors`), Tamagawa product of curve 1
   (`ellglobalred`), CM discriminant (`elliscm`), S_an = x #T^2 / prod c_q; compared with `p2_r0.csv` (T, cprod).
5. Required set P_C = {2, 3} + primes of N + primes of the isogeny degrees of the class + primes of num(x) den(x) +
   primes of prod c_q + primes of #T of every curve. Every prime of P_C must have a pair row in `coverage_*.csv`,
   every pair row of the class must be `closed`, and P_C must be contained in the `P_C` of `generic.csv`.
6. For every pair row (all primes with a row, 15879 rows) the hypotheses of the claimed rule are tested from the
   recomputed data:
   - A1: p >= 3, good ordinary (p not dividing a_p) or multiplicative, E[p] irreducible (p divides no isogeny degree),
     ram(p) (some q != p with q exactly dividing N and p not dividing v_q(Delta_min)).
   - B2: p odd, good or multiplicative, E[p] irreducible, v_an = ord_p(x #T^2/prod c) = 0 and
     ord_p(x/prod c) = 0.
   - P2r0: `ellrank` gives r1 = r2 = 0, s = 0 and ord_2 S_an = 0. P2r0e: r1 = r2 = 0, s = 2 and ord_2 S_an = 2.
   - CM0 (p >= 5) and CM0-3 (p = 3, discriminant not in {-3, -12, -27}) are coded but unused (no CM class is closed).
   The flags `red`, `irr`, `ram`, `T` and the column `v_an` of each row are also compared. `ellrank` values
   (r1, r2, s) and ord_2 S_an are compared with `p2_r0.csv`.
7. Fields of the 2-descent: every irreducible factor of degree 2 or 3 of the 2-division polynomial is made monic,
   reduced with `polredbest` and certified with `bnfcertify(bnfinit(., 1))`. This was run for ALL classes (2239
   have an irreducible cubic, 1614 a quadratic factor, the rest split completely); not only a sample.
8. Irreducibility without `ellisomat`: for each of the Mazur primes 3, 5, 7, 11, 13, 17, 19, 37, 43, 67, 163 outside
   P_C, a prime l < 400 with a_l^2 - 4l a non-square mod p exists in every class (0 classes without it); for every
   p in P_C where `ellisomat` says reducible, no such l exists (no contradiction found).
9. Generic rule: `generic.csv` has B2 for type S and NS (no CM); type S/NS recomputed from squarefreeness of N.

Negative test of the comparison: with five deliberate changes to one class in memory (wrong rule, flipped `irr`,
a non-closed row, wrong cprod, a missing prime in P_C) `merge` reports the five codes IRR, PC_CLAIM, ROWSTATUS,
RULE, TAMAGAWA.

## Counts

| item | count |
|---|---|
| classes rechecked | 3884 |
| classes without a result / with a GP error | 0 |
| pair rows checked | 15879 (A1 10829, B2 1166, P2r0 3740, P2r0e 144) |
| classes with a disagreement | 0 |
| classes with `cubic_certified` = 1 (bnfcertify, all fields) | 3884 |
| descent data (r1, r2, s) | [0,0,0]: 3740, [0,0,2]: 144 |
| classes with a Mazur prime outside P_C lacking a Frobenius certificate | 0 |
| torsion orders of curve 1 | 1: 2239, 2: 1476, 4: 166, 8: 3 |

## Disagreements

None. Codes tested (all with count 0): COND, NOTMINIMAL, CURVE, NOINPUTROW, ROOTNO, XZERO, XERR, NOTPINNED,
X_vs_PERIOD, X_vs_P2, TORS, TAMAGAWA, RANKDATA, ORD2SAN, P2RULE, TYPE, GENERIC, PC_MISSING, PC_CLAIM, ROWSTATUS, NOCALC,
RULE, RED, IRR, RAM, TFLAG, VAN, IRRCONTRA, B2V, CUBIC_NOT_CERTIFIED.

## Limits (stated, not hidden)

- Curve 1 is identified by the labels of the lbcert and descent rows; no Cremona table is installed, so that curve 1 is
  the optimal curve is not recomputed here.
- x is checked numerically (|x - n/den| < 1e-30, in fact < 1e-70) with `lfun`, not by an interval; the interval
  certificate is that of the period file, unchanged here.
- `ellrank` and `bnfcertify` are PARI software contracts (the class groups are certified without GRH by
  `bnfcertify`; `ellrank` itself uses them as computed).
- The a_l-based irreducibility check is only used as a cross-check; irr(p) in the rule tests comes from `ellisomat`.

## Verdict

CONSISTENT: all 3884 closed classes agree with the stored tables in every tested item, with no exception.

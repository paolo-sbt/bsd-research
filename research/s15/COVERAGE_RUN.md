# Coverage run (amendment 15): script, inputs, status

Script: `bsd-research/scripts/s15_coverage.py` (Python with cypari2, one thread, no multiprocessing). Run from the folder that contains `bsd-research/` or from `bsd-research/`.

    python3 scripts/s15_coverage.py --shard K [--nshards 4] [--limit M] [--out DIR]
    python3 scripts/s15_coverage.py --merge [--if-complete]

## Output (`bsd-research/data/s15/`)
- `coverage_K.csv` (K = conductor mod 4): one row per (class, p in P_C): `class,N,r,p,type,flags,v_an,ub,ub_rule,rule,hyp,status,gaps,code,note`.
- `exceptions_K.csv`, merged into `exceptions.csv`: every pair that is not `closed` (columns of spec Section 4 plus `level`: `open` or `numeric`).
- `generic_K.csv`, merged into `generic.csv`: rule for the primes outside P_C, one row per class; classes without an interval certificate for j in {0,1} get `rank_uncertified`.
- Files are written as `.part` and renamed; last line `#complete 5000 9999`; a re-run resumes from the `.part` files; a class that errors or exceeds 120 s becomes an `E-INPUT` row with the error text.
- Row status: `closed` (all hypotheses checked, no unresolved GAP), `conditional` (hypotheses checked, listed GAP ids unresolved: counts only after they are resolved; these rows are also in `exceptions.csv` with level `numeric`), `exception` (code in `code`).

## Implemented
- Scope: classes of `data/lbcert` (R31) with N in [5000, 9999], certified interval, j in {0,1}; root number and conductor re-checked with PARI against the table row. E0 = curve 1 of the class (GAP M11 not checked).
- Section 0 invariants with PARI: `ellglobalred`, `elllocalred`, split/non-split by `ellap`, Tamagawa product, `elliscm`, `ellisomat` (irr from the degree matrix), `elltors` on every curve of the class (tors(p)), `ellap`, ram(p) as in the spec, type S/NS/CM, LW case (b) test.
- Rules: P2 (join of `sel10k_2part.csv`, the 14 SHA4 classes, 8190a rerun), A1-A4 (best rule by fewest open gaps; `A4|A3` written when both apply), B2 (x = n0/den from `sel10k_2part.csv`, or from `bsd_verification.csv` when absent; ub = ord_p(x) - ord_p(prod c_q); closes iff v_an = 0; E-LB if v_an >= 2 even; anomaly if odd/negative), C1/CM1i (needs the R30 row: ub = min over tried D with p not dividing D of ord_p I; closes iff ub' = v_an = 0), CM0, CM0-3, CM1s, residual codes E-ADD0, E-SS3, E-TORS, E-REDUC (added: reducible E[p], no rational torsion, no rule), E-CM, E-IDX, E-LB, E-P2, E-INPUT, anomaly.
- v_an for r = 0 is computed exactly from x, T and the Tamagawa product and cross-checked against `sha_round` of `bsd_verification.csv`; a disagreement at odd p is `anomaly` (none occurred in the dry run; at p = 2 it is only noted).
- M1 (cheap part): interval for x = L(E0,1)/Omega from the certified Lambda(1) interval of R31 and PARI periods at 80 and 120 digits (error = 4 x difference + 2^-250 relative); the column `inputs` of `generic.csv` reports whether n0/den lies inside (`in`/`OUT`, relative width about 1e-8). All r = 0 checks in the dry run were `in`. This is NOT a certificate for the period (PARI gives no a priori AGM error bound), so M1 stays unresolved.
- P_C as in spec Section 3 (type S: {2,3,5,7} and p | N; NS and CM as listed), enlarged by primes dividing the numeric Sha, the isogeny degrees, the torsion and the Tamagawa product.

## Stays E-INPUT or conditional, and why
- Rank 1, tiers C and CM1i, and the generic rule of NS r = 1: need the R30 rows (`data/heegner_idx`). Rows missing give `E-INPUT` ("R30 Heegner index row missing"). The shard jobs wait for R30 (`--after R30`). The index used is `I_best`/`tried_D_I` of R30 (floating point GZ value): GAPs M1, M3, M4, GZ1, C1 are listed on every such row, so they are conditional, never closed.
- M1 (rigorous periods), M3 for twists, M4 (certified height, saturation), GZ1, M2 (referee status of Lemmas R0, R1a), M11 (optimality of curve 1), M5a (Mazur, for irr), M5b/surj (never used: surj is 1 only for type S, p >= 11, p not dividing N), B2 and C1 (printed-page checks), PREPRINT (BSTW 1.5/1.9), P2 (ledger reconfirmation), CM (bad p): not resolvable by computation here. Every rule that uses `irr` carries M5a; A2 and A3 carry PREPRINT.
- r = 0, odd additive p: needs C1-0 (a generator of a rank-1 twist, conductor N D^2); not implemented, code `E-ADD0`.
- No odd lower bound: `E-LB` when v_an >= 2.
- `E-REDUC` (added code): E[p] reducible, no rational p-torsion in the class, no rule available.

## Dry run (scratch copy, all 19347 classes, 12 s total, R30 rows absent for N >= 5000)
83277 pairs: 58 closed (CM0, CM0-3 without gap, plus rows whose rule has no unresolved gap), 49601 conditional, 33618 exceptions (27490 E-INPUT, 4897 E-ADD0, 869 E-TORS, 318 E-REDUC, 26 E-LB, 18 E-CM). Rule counts: P2 19347, A1 19397, A4|A3 5171, A3 737, A2 2297, B2 2632, CM0 38, CM1s 22, CM0-3 18. Generic rows: 36 closed, 12056 conditional, 7255 E-INPUT (NS r = 1 without R30 row, plus r = 0 rows without x). These counts change once R30 is complete.

## Requests
- R32 (step s15:coverage), shards `m0..m3` = conductor mod 0..3, `--heavy`, priority 20, `--after R30`. Estimate: under 1 minute per shard (dry run: shards 2 s, 1 s, 4 s, 1 s); the last shard to finish runs `--merge --if-complete` and writes `exceptions.csv` and `generic.csv` and prints counts by rule, code, level and by unresolved GAP id.
- Not started before R30 (Heegner indices, about 2 h) ends. If a hard deadline needs a result without R30, the same command can be rerun after R30 completes: files are rewritten only if absent, so remove `data/s15/*_K.csv` first.

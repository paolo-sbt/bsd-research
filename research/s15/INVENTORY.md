# Data inventory for the N < 10^4, rank <= 1 theorem

Paths are relative to the repository root. Counts were taken from the files listed.

## 1. Curves and isogeny classes with N < 10^4

Sources: `data/bsd_verification.csv` (64687 curves, all `status=ok`, max conductor 9999) and `data/modsym_classes.csv` (18420 classes of rank 0, 2, 3; rank-1 classes are not in it). `data/crosscheck_cremona.csv` holds only its header: no issues. `data/crosscheck_summary.json` records 64687 curves compared with Cremona's allbsd table, 0 disagreements, and exact agreement of rank, torsion, Tamagawa product, integer Sha and a-invariants. The largest relative difference is 5e-15, in the real period and L*.

| analytic rank | curves | isogeny classes |
|---|---|---|
| 0 | 30427 | 16450 |
| 1 | 31871 | 19622 |
| 2 | 2388 | 1969 |
| 3 | 1 | 1 |

Rank <= 1 totals: 62298 curves and 36072 classes. Rank 2 and 3 are outside the theorem.
Sha_an (rounded integer, rank <= 1): 59673 curves have Sha = 1, 1836 have 4, 508 have 9, 181 have 16, and the rest are 25 to 121. 2030 curves have even Sha_an.

## 2. Modular-symbol certification status (`data/modsym_summary.json`)

- 18420 classes in total, 1718 error rows (stack overflow in the PARI kernel, inverse or multiplication worker at 1900 MB).
- Rank 0: 14770 classes decided. Of these, 13635 have an exact rational symbol {0,oo}^+ and 1135 are "nonzero mod l" (nonvanishing proved, rational value not recorded).
- **Error rows that matter: 1680 rank-0 classes (3305 curves)**, all with 6930 <= N <= 9996, in 209 distinct conductors. The other 38 error rows are rank-2 classes (N >= 8160) and are irrelevant to the theorem.
- All 1680 are stack overflows. Under K8 they cannot be rerun with the same parameters, and `modsym_kernel.py` does not yet record `overflowed_at` (guard P5). I did not queue them.
- Modular symbols give only "L(E,1) != 0" for these classes, and not the BSD ratio L(E,1)/Omega. A full BSD check needs that ratio.

**Cheaper exact method (queued as R31).** `scripts/lbcert.gp` computes a rigorous interval for Lambda^(j)(E,1) for every class. It uses exact rational arithmetic, outward dyadic rounding and explicit tail bounds, and takes the least j of the right parity with 0 outside the interval. It processes about 65 conductors in 0.6 s, so the full range takes minutes. A direct test on conductors 9990 to 9999 gave rigorous nonvanishing intervals for all 65 classes. This certifies analytic rank 0 for all 1680 classes, plus the rank-1 classes below, without modular symbols or any stack. For the exact ratio, `data/bsd_verification.csv` already stores L*/Omega and Sha_an to 38 digits, matching an integer square. For a rigorous equality one needs an interval for Omega (interval AGM, not yet written) and an interval for L(E,1) of relative width below 1e-6. The lbcert interval has relative width about 1e-8 for j = 0. L/Omega = Sha*prod(c_p)/#T^2 has denominator dividing #T^2 <= 256 on this range, so a width of 1e-6 identifies it. This route uses the Neron period and does not need the Manin constant.

## 3. BSD invariants available per curve (`data/bsd_verification.csv`)

| invariant | status |
|---|---|
| Omega (real period times components) | column `omega`, 38 digits |
| Regulator | column `regulator` (generators `ngens`, saturated: `sat_ok`) |
| Tamagawa | product only (`tamagawa_prod`); individual c_p are not stored but come from `ellglobalred` |
| Torsion | column `torsion` (order) |
| Sha_an | `sha_an`, `sha_round`, `sha_is_square`, `sha_an_ellbsd` |
| Root number, L* | `root_number`, `lstar` |
| Manin constant | not stored |
| Heegner index | not stored; now computed, see section 4 |
| 2-Selmer bounds | `data/sel10k/`, `data/sel2bound/`, `data/sel50k/` |
| CM curves | `data/cm/`, `data/cm_fin10k/` |
| Other | `data/padic_mult/`, `data/twist2*`, `data/zeven/` |

## 4. Missing items and the rank-1 pipeline

**Rank-0 certificate (L(E,1)/Omega exactly).**
- Missing: an interval Omega, and a tightened lbcert interval for j = 0 (section 2).
- Missing: the Manin constant, only if modular symbols are used. The analytic route avoids it.

**Rank-1 certificate.**
- Rigorous L'(E,1) != 0 with an error bound: already in `scripts/lbcert.gp` (j = 1, interval [lo, hi]), queued as R31.
- Heegner point and index: new script `scripts/heegner_index.gp`, runner `scripts/heegner_index_run.sh`.

Pipeline for one optimal curve E with generator G:
1. Choose fundamental D < -4, gcd(D, 2N) = 1, with every p | N split in Q(sqrt D).
2. Compute Ls = L'(E,1), LD = L(E^D, 1) (`lfun`, 24 digits) and area = omega_1 * Im(omega_2).
3. Compute Q = Ls * LD * sqrt|D| / (area * h(G)) / 4 (`ellheight`). By Gross-Zagier with Manin constant 1 and unit group of K trivial, Q = I^2 with I = [E(Q)/tors : Z y_K].
4. Require |Q - round(Q)| < 1e-9 and a square. Report I.
5. Repeat for up to 5 discriminants D. A prime p is excluded from the bad set when some D gives p not dividing I_D. Output `gcd_all_I` and its prime divisors.

Checks so far, with Q/4 (or Q) always an integer square:
- Test A (6 curves). Q = 4 I^2 in every case. Curves 37a1, 43a1, 57a1, 3002a1, 9003a1, 9006b1, with 3 discriminants each. The values of I include 1, 2, 4, 8, 20, 40.
- Test B (block run). The final script on conductors 9000..9008 produced 8 rows in 14 s, all with status ok. Example: 9003a1 gives I = 1 at D = -11; 9006f1 gives I = 396 (primes 2, 3, 11).
- PARI's `ellheegner` returns a generator of E(Q)/tors (ratio of heights 1 on 8 curves). It does not expose D or the index, so the index comes from the GZ numerics above and not from the point.

Limits to state in the paper:
- `lfun` precision is PARI's own, not interval-certified. I is an integer by theory and the numerical distance to an integer is below 1e-9 at 24 digits. Rigour needs either interval lfun or a check by Kolyvagin-type bounds.
- I is correct only if G generates E(Q)/tors. `sat_ok` covers p <= the saturation bound used.
- Kolyvagin's theorem also needs conditions on p (p not dividing D or the index, surjectivity of rho_p). These are for the literature check, not computed here.
- Discriminants with L(E^D,1) = 0 are recorded with I = 0 and are skipped.

Cost: about 1.2 s per curve near N = 9000, 19622 classes, about 2 h over 4 shards.

## Queued requests

| id | content | shards |
|---|---|---|
| R31 | lbcert, rank-0 and rank-1 interval certificates for all classes, `data/lbcert/` | lo (1 to 4999), hi (5000 to 9999) |
| R30 | Heegner index, `data/heegner_idx/` | hg0 to hg3 |

All at runq priority 20.

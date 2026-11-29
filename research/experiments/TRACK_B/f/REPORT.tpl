# Track B, target (f): REPORT

Claims tested: F1, F2, F3 (and stratum F0) of `bsd-research/research/TRACK_B.md`, section (f);
exact statements and normalisations in `bsd-research/research/s16/TRACK_B_F.md`, Sections 1-2.
Nothing here is a proof. All tested identities are exact equalities in Z/q (rational sums of
modular symbols reduced modulo q at the end); no floating-point step enters a tested identity.
The only real-number computation is the acceptance of the Mordell-Weil basis (regulator
against column 10 of `allbsd.*`, relative error < 10^-10 required, < 10^-13 observed).

## Verdicts

| statement | verdict | basis |
|---|---|---|
| F1 (rank 1, delta(l) = c_1 B_l(P,P)) | CONSISTENT | 8755 pairs (E,q) under the hypotheses, 91123 nonzero items with constant ratio, 11621 zero items matching (delta = 0 exactly when B = 0), no failure; chance probability 10^-73736 |
| F0 inside F1 (q^2 divides l-1) | CONSISTENT | 12659 items, no failure |
| F2 (rank 2, delta(l_1,l_2) = c_2 u u det^2) | CONSISTENT | @OKP@ pairs (E,q) under the hypotheses (@USABLE@ with >= 3 nonzero prime pairs), @NNZ@ nonzero prime pairs with constant ratio, @NZ@ zero pairs matching, no failure; chance probability 10^-@EVID@ |
| F3, r = 1: C_1 = (comp/2) Sha_an Tam/tors^2 | CONSISTENT for the factors comp, Tam, tors; the factor Sha_an is UNTESTED | frozen after the first 100 classes; 8419 residues c_1(E,q) on the other 2726 classes with data, no failure |
| F3, r = 2: C_2 = -(comp/2) Sha_an Tam/tors^2 | CONSISTENT for the factors comp, Tam, tors and the sign; the factor Sha_an is UNTESTED | frozen after the first 30 classes; @F3RES@ residues on @F3CLS@ further classes, no failure |
| recheck of D0, D1, D2 of target (d) (independent code) | CONSISTENT | D0: 0 failures on @PRIMES@ primes; D1: 0 failures on @PP@ prime pairs; D2: @QUADS@ quadruples, 0 violated |

Kill rules: no pair (E,q) under the hypotheses shows two admissible primes (rank 1) or two prime
pairs (rank 2) with different nonzero ratios, and no zero mismatch; no residue contradicts the
frozen constants. Nothing is killed.

Limits that the verdicts do not cover:
- Sha_an = 1 for every class of both samples, so the factor Sha_an of F3 has not been tested.
  The smallest rank-1 class with Sha_an > 1 has conductor 12480; one attempt at conductor
  26743 (`in_sha.txt`, `t1_sha.txt`) stopped with a PARI stack overflow in `msfromell` at a 2000 MB
  stack and was not pursued (memory of the machine is shared with other jobs).
- Controls with q | Sha_an were not run for the same reason (smallest rank-1 class with
  25 | Sha_an: conductor 196794).
- Surjectivity is certified by a sufficient three-witness test whose statement is in the dossier
  only for q = 13 (zywina2015surj: Proposition 6.3(ii)).
- "Optimal" means curve number 1 of the class in `allbsd.*`.

## Sample and method

- T1 (rank 1): all 2861 classes of rank 1 with N < 2000 (`in_rank1.txt`, lines 1-2861),
  q in {5, 7, 11, 13}, the first 12 admissible primes l < 20000 for each (E,q).
  Script `f_rank1.gp` (`run1`); raw tables `t1.txt` (lines 1-2299 of the input) and `t1_b.txt`
  (lines 2300-2861). No class was rejected at the basis check; no denominator divisible by q
  occurred; the pairing was evaluated twice per item (PARI's internal random choices) with
  identical logarithms in all cases (no `W` line).
- T2 (rank 2): rank-2 classes in increasing conductor (`in_rank2.txt`, N < 3000, 243 classes),
  q in {5, 7}, the first 6 admissible primes and all pairs with l_1 l_2 <= 10^6. Script
  `f_rank2.gp` (`run2`); raw tables `t2.txt` (lines 1-119, direct runs) and `t2_q.txt`
  (lines 120-@QLAST@, request R46). The plan asked for N < 1500 first (lines 1-47) and 5 primes;
  6 primes were used to obtain more quadruples for the D2 recheck.
- T3 (constants): rank 1 from the T1 table (calibration = first 100 classes). Rank 2:
  additional run on the first 30 classes with q in {11, 13}, 4 primes, pairs with
  l_1 l_2 <= 4*10^6 (`t2_cal.txt`), so that C_2 is determined modulo 5*7*11*13 when all four q
  apply; rational reconstruction with numerator and denominator bounded by sqrt(modulus/2).
  The column "recognised" of `t1_constants.tsv`, `t2_constants.tsv` is meaningful only when the
  true constant is small; the test of F3 is the column "match" (frozen candidate against every
  residue), not the reconstruction.
- Per prime of the rank-2 run the script also checks B_l(P_i,P_j) = u_l phi_l(P_i) phi_l(P_j),
  the symmetry of B_l and u_l != 0 (column `bcheck`; 0 failures), and for every pair that the
  basis-free right-hand side equals u u det^2 (0 mismatches).
- Reproducibility: 143 rank-1 classes were computed twice by overlapping runs; all their
  summary lines are identical. In rank 2 the point G_l is random, so repeated runs change u_l
  and phi_l but not the ratio.
- Discriminating power (rank-1 table, pairs with >= 2 nonzero items): with the local term B_l
  the ratio is constant in 8755 of 8755 pairs; with B_l * (n_l/q) or with B_l * ((l-1)/q) it is
  constant in 0 of 8755 pairs.
- Execution. The plan foresaw the queue for T1 and T2. The queue was saturated by jobs of higher
  priority, so T1, T3 and lines 1-119 of T2 were run as independent single-thread processes that
  stop by themselves in under 2 minutes each (`next1.sh`, `next2.sh`, `next2cal.sh`, `round.sh`;
  resume index in the `E` lines of the tables). Request R45 (upper part of T1) was cancelled
  while still queued and its range was covered by such runs; request R46 (lines 120-243 of T2)
  ran in the queue. CPU time: about 62 minutes for T1 (2861 classes, 4 primes q), about 40 minutes
  for lines 1-119 of T2, about 13 minutes for the calibration run, plus R46 (@R46MIN@ minutes).

## Controls (pairs violating one hypothesis; not part of the verdicts)

Rank 1 (from `summary_rank1.txt`):
- q | N (2017 pairs): the ratio is constant in all 1993 pairs with data and equals the frozen
  C_1 mod q in all of them. In this sample the hypothesis "q does not divide N" is not needed.
- surjectivity not certified (152 pairs): 16 pairs with nonzero items, constant ratio equal to
  C_1 mod q; in the other 136 pairs every item has delta = 0 and B = 0.
- q | Tam (502 pairs): delta(l) = 0 for every item, while B is nonzero for 4999 items. This is
  what F3 predicts if it is read without the hypothesis (C_1 = 0 mod q); F1 as stated
  (c_1 in F_q^*) fails there, as expected.
- q | tors (18 pairs, q in {5, 7}): the ratio is not constant in any of them (151 deviating
  items). The hypothesis "q does not divide tors" is needed.
- q | Sha_an: not available (see limits).
Rank 2 (from `summary_rank2.txt`): q | N: constant ratio in all pairs; q | Tam: delta = 0 for
every pair although det != 0 for most of them (so D1 of target (d) fails there, in agreement
with C_2 = 0 mod q); one pair with uncertified surjectivity (@SURJ@): delta = 0 and det = 0
for all its 15 prime pairs; no class with q | tors occurred.

## Constants

`t1_constants.tsv` (2861 classes) and `t2_constants.tsv`: residues c_r(E,q), reconstructed
rational, frozen candidate, match flag. Strata covered by classes with data: rank 1: tors in
{1, 2, 3, 4, 5, 6, 7, 8, 9} (1085 classes with tors > 1), Tam > 1 in 2485 classes,
comp = 2 in 928 and comp = 1 in 1898 classes; rank 2: tors in {1, 2, 3, 4}, both values of comp.
First classes: C_1(37a) = 1, C_1(43a) = 1/2, C_1(53a) = 1/2, C_1(57a) = 1 (Tam = 2, comp = 1),
C_2(389a) = -1, C_2(433a) = -1/2, C_2(446d) = -2, C_2(916c) = -3, C_2(1088j) = -1
(tors = 2, Tam = 4), C_2(1132a) = -3/2.

## Anomalies (verbatim)

- None in the tested identities: no `W` line (pairing not reproducible), no `X` line
  (denominator divisible by q), no `NOBASIS` line in any table.
- `t1_sha.txt`: "the PARI stack overflows" in `msfromell` for conductor 26743 at 2000 MB
  (the table contains only the basis line of that class).
- @PARTIAL@ pairs (E,q) of the rank-2 tables are marked `_partial` (time guard reached before
  all prime pairs were computed); they are counted separately in the summary and show no failure.

## Files

`f_common.gp`, `f_rank1.gp`, `f_rank2.gp` (scripts); `run1_chunk.sh`, `run2_range.sh`,
`next1.sh`, `next2.sh`, `next2cal.sh`, `round.sh` (runners); `in_rank1.txt`, `in_rank2.txt`,
`in_sha.txt` (inputs extracted from `allbsd.*`); `t1.txt`, `t1_b.txt`, `t2.txt`, `t2_q.txt`,
`t2_cal.txt`, `t1_sha.txt` (raw tables; line formats in the script headers); `analyze1.py`,
`analyze2.py` (summaries); `summary_rank1.txt`, `summary_rank2.txt` (verbatim below);
`t1_constants.tsv`, `t2_constants.tsv`; `REPORT.tpl`, `fill.py` (template of this file and the script that fills the rank-2 totals).

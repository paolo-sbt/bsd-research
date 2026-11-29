# s16_b_b: p-adic leading term at rank 2 (test of the p-adic conjecture, PARI objects)

Files
- `curves_r2_N10k.txt`: the 1969 rank-2 curves numbered 1 with N < 10^4 from `data/external/ecdata/allbsd.00000-09999`
  (fields: N, label, a-invariants, torsion order, Tamagawa product, real regulator, analytic order of Sha).
- `mklist.py`: builds `worklist.txt` (the same curves sorted by psi(N), with the candidate primes:
  3, 5, 7, 11, 13 and every prime p || N with p <= 100).
- `pbsd.gp`: the computation. `run_shard.sh`: driver (one shard, resumable, stops by itself at a deadline).
- `aggregate.py`: merges the shard outputs into `data/s16_b_b/items.csv` and `summary.json`.

Reproduce (from this directory; stack in MB through PARI_STACK_MB):
    python3 mklist.py 100000000 100000000 100 worklist.txt
    PARI_STACK_MB=1024 bash run_shard.sh 2 1 0 "3,5,7,11,13" ../../data/s16_b_b/t2l.txt <deadline-epoch> 600 10 worklist.txt 0 10 0
    python3 aggregate.py 1
Arguments of run_shard.sh: TIER (1: 30 digits, 3: 20 digits, 2: 10 digits), SHK SHW (curves with N mod SHK = SHW),
default primes, output file, deadline (epoch seconds), per-item time limit (s), precision of the second computation
(0 = off), work list, WLO WHI (cost-weight window, see pbsd.gp), WSS (largest weight at which a supersingular item
is attempted), optional second output file whose OK lines count as done.

Output line (17 fields separated by ';'):
label; N; p; type (ord, anom = ordinary with p | #E(F_p), ss, split, nonsplit); n (requested precision);
r_p (order returned by ellpadicbsd); valuation of R_p; absolute precision of B_p; rho_p = B_p/R_p recognised as a
rational (bestappr); Sha_an; agreement k (rho_p = Sha_an modulo p^k); k*log10(p); status;
B_p and R_p as [valuation, absolute precision, unit part]; time (ms);
second computation "type:c:k=..:detH/R=.." (c must be 1, see research/s16/TRACK_B_B.md).
Status: OK, FAIL, FAIL_R0 (regulator zero), BASIS (basis not confirmed), ERR(e_STACK) (memory), ERR(e_ALARM) or
TIMEOUT (time limit), SKIP_ADD, SKIP_SS_COST.

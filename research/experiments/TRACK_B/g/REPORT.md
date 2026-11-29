# Track B, target (g): REPORT

Claims tested: P0, P1-with, P1-without, P2 of `bsd-research/research/s16/TRACK_B_G.md` (Section 1, written
before the data): behaviour of F1 and of the constant C_1 of F3 (`bsd-research/research/experiments/TRACK_B/f/REPORT.md`)
on rank-1 optimal curves with Sha_an > 1. Nothing here is a proof.

| statement | verdict | basis |
|---|---|---|
| P0: F1 holds when q does not divide Sha_an | CONSISTENT | 173 pairs (E,q) under the hypotheses, 616 nonzero items with constant ratio, 79 zero items matching, 0 failures |
| P1-with: C_1 = (comp/2) Sha_an Tam/tors^2 | CONSISTENT | 168 of 168 pairs in which the candidates differ (Sha_an = 4: 75, 9: 46, 16: 21, 25: 26); chance 10^-150 |
| P1-without: C_1 = (comp/2) Tam/tors^2 | REFUTED | fails in the same 168 pairs (e.g. 26743b, q = 7: c_1 = 6, without = 5) |
| P2: q divides Sha_an implies delta(l) = 0 mod q | CONSISTENT | Sha_an = 25, q = 5: 14 classes, 76 items all zero, B != 0 on 67; chance 10^-46 |
| C_2 (rank 2) with Sha_an > 1 | UNTESTABLE from the tables | no class of rank >= 2 with Sha_an > 1 below conductor 500000 |

Precision and error control. Right-hand sides (Tate pairing logarithms) are exact. Left-hand sides are sums of
modular symbols [a/l]^+ computed as real numbers (19 significant digits, series cut with tail < 10^-12) and
replaced by the nearest rational of denominator <= 400; observed denominators 1 or 2, largest distance
7.2*10^-11, rejection threshold 10^-7 (never reached). The device reproduces 803 exact items of the tables of
(f) on 77 classes of conductor < 2000 with 0 mismatches (`calib.txt`, `calib2.txt`, `cmp_calib.py`). The bound
400 on the denominators is assumed, not proved. Generators: regulator check against `allbsd.*`, relative
error < 10^-14 on all 66 classes.

Sample: `in_sha.txt` (68 lines, 66 classes: Sha_an = 4: 24, 9: 16, 16: 12, 25: 14), q in {5, 7, 11, 13}, first
6 admissible primes with 4.6 l sqrt N <= 3*10^6. Execution: one direct check (`t_direct.txt`, 9 classes, 71 s)
and request R50 (10 shards, `t_sha*.txt`); 44 pairs computed twice, identical.

Controls: q | N (53 pairs): constant ratio, equal to the candidate with Sha_an where defined (51); q | Tam
(2 pairs): delta = 0 on all items with B != 0; uncertified surjectivity (1 pair): all items zero on both sides.

Anomalies: none (no `R`, `X`, `W`, `NOBASIS` line). 16 pairs under the hypotheses have no admissible prime in
range and 5 have only zero items.

Files: `g_num.gp` (script; line formats in its header), `run_g.sh` (runner), `in_sha.txt`, `in_direct.txt`,
`calib_in.txt` (inputs), `t_direct.txt`, `t_sha*.txt` (raw tables), `pilot.txt` (pilot on 12480o),
`calib.txt`, `calib2.txt`, `cmp_calib.py` (validation), `analyze_g.py`, `summary_g.txt`, `table_g.md`.
Limitations: Section 5 of `bsd-research/research/s16/TRACK_B_G.md`.

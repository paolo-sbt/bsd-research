# Track B, target (g): does Sha_an enter the constants C_1, C_2 of F3?

Status of every statement below: CONJECTURE under numerical test. Nothing here is a proof.
Notation, hypotheses and normalisations: `bsd-research/research/TRACK_B.md`, section (f), and
`bsd-research/research/experiments/TRACK_B/f/REPORT.md` (statements F1, F2, F3; delta(l), the local term
B_l(P,P) from the non-reduced Tate pairing, the ratio c_1(E,q) = delta(l)/B_l(P,P) in F_q).

## 1. Predictions (written before any curve with Sha_an > 1 was computed)

Sample: optimal curves (number 1 of the class in `allbsd.*`) of rank 1 with Sha_an in {4, 9, 16, 25}, at the
smallest conductors (file `in_sha.txt` of the data folder: 14 classes with Sha_an = 4, 8 with 9, 6 with 16,
10 with 25), q in {5, 7, 11, 13}, admissible primes l (l = 1 mod q, l not dividing N, q exactly dividing n_l).
A pair (E,q) is "under the hypotheses" when q does not divide N tors Tam, and the mod-q representation is
certified surjective (same test as in (f)).

- P0 (F1 persists). For every pair under the hypotheses with q not dividing Sha_an, the ratio
  delta(l)/B_l(P,P) is the same nonzero element c_1(E,q) of F_q for all admissible l with B_l(P,P) != 0, and
  delta(l) = 0 when B_l(P,P) = 0.
- P1 (two exclusive candidates for the constant; q not dividing Sha_an).
  - P1-with:    c_1(E,q) = (comp/2) Tam Sha_an / tors^2  mod q.
  - P1-without: c_1(E,q) = (comp/2) Tam / tors^2  mod q.
  They differ exactly when Sha_an != 1 mod q, which holds for every (Sha_an, q) of the sample except
  (16, 5) and (25, 5) (the latter belongs to P2). Expected (heuristic: delta(l) is a derivative of an L-value,
  whose leading term carries Sha): P1-with.
- P2 (q divides Sha_an; here only Sha_an = 25, q = 5). delta(l) = 0 mod q for every admissible l, while
  B_l(P,P) != 0 for most l. (This is P1-with read without the hypothesis, as for q | Tam in (f).)

Kill rules. One pair under the hypotheses whose ratio is not constant, or equals neither candidate, kills P0
or F3 (after a recheck). One pair with Sha_an != 1 mod q whose constant differs from a candidate kills that
candidate (after a recheck). One admissible l with q | Sha_an and delta(l) != 0 (rechecked) kills P2.
A class enters the verdict only if its generator passes the regulator check of (f) (relative error < 10^-10).

Sample as run. The predictions above were written first. A pilot on one class (12480o, 4 primes per q, file
`pilot.txt`) was then looked at to validate the pipeline at large conductor; after it, and before any other class
was computed, the input was extended by 30 classes (lines 39-68 of `in_sha.txt`: the 4 remaining classes with
Sha_an = 25, 12 more classes with Sha_an = 4 and trivial torsion, 8 more with Sha_an = 9, 6 more with
Sha_an = 16), because every class with Sha_an = 4 at the smallest conductors has tors = 2, which makes
Sha_an/tors^2 = 1 and would leave only the comparison "with" against "without" at fixed tors.
Rank 2: `allbsd.*` (conductors below 500000) contains no optimal curve of rank >= 2 with Sha_an > 1, so C_2
cannot be tested from the tables; that part of the assignment is not feasible here.

## 2. Method (different from (f): no modular-symbol space is built)

In (f) the obstruction was `msfromell` at conductor > 10^4 (stack overflow at 2000 MB). Here each symbol
[a/l]^+ is computed as a real number and recognised as a rational:

  [a/l]^+ = -(1/om) Re sum_{n>=1} (a_n/n) exp(-2 Pi n/(l sqrt N)) ( e(n a/l) + w e(n y/l) ),
  y = -(N a)^(-1) mod l,  w = root number,  om = first real period of the PARI model (E.omega[1]).

Derivation (standard; not checked against the dossier, so it is used here only as a numerical device and is
validated empirically below): for l prime to N choose x, y with x l - y N a = 1; the matrix
h = [[yN, -x], [lN, -Na]] is the product of an element of Gamma_0(N) and the Fricke involution, it sends
a/l + i t to y/l + i/(l^2 N t), and f|h = -w f; splitting the path from a/l to i oo at t = 1/(l sqrt N)
gives the formula. The sum is cut at n <= 4.6 l sqrt N (tail below 10^-12 times a small constant). The sign
and the period are fixed by comparison with the exact symbols of (f).

- Validation of the device (files `calib.txt`, `calib2.txt`, script `cmp_calib.py`): 803 items delta(l) mod q on
  77 classes of conductor < 2000 (the first 60 classes of rank 1; 16 classes with tors in {3,...,9}; classes of
  conductor near 2000; both signs of the discriminant) agree with the exact values of the tables of (f):
  0 mismatches.
- Recognition: nearest rational with denominator <= 400; observed denominators are 1 or 2; the largest distance
  between a computed value and its rational is recorded per prime (lines `A`); an item is rejected above 10^-7.
  So a tested identity is an identity in Z/q between a rounded numerical sum and an exact Tate-pairing
  logarithm; it is exact provided the rounding is right, which rests on the bound of the denominators by 400
  (not proved here; observed 2) and on the recorded distances.
- Everything else is the code of (f), read unchanged (`f_common.gp`): generator by `ellrank` and saturation,
  accepted only if its height agrees with the regulator column of `allbsd.*` (relative error < 10^-10;
  fallback `ellheegner` under a time limit); admissible primes; non-reduced Tate pairing evaluated twice;
  surjectivity certificate; hypotheses flags. The first 6 admissible primes l are used for each (E,q), subject
  to 4.6 l sqrt N <= 3*10^6.
- Script `g_num.gp` (function `runG`), runner `run_g.sh`, summary `analyze_g.py`; all in
  `bsd-research/research/experiments/TRACK_B/g/`.

## 3. Data

Runs: one direct check of 9 classes (`t_direct.txt`, 71 s, one thread) and request R50 (10 shards in the
queue, `t_sha*.txt`, covering all 68 lines of `in_sha.txt`; every shard ended by itself, exit 0, each in under
2 minutes). Two lines of the extension repeat classes (32291a, 33424k), so the sample is 66 classes:
24 with Sha_an = 4, 16 with 9, 12 with 16, 14 with 25 (all the classes with Sha_an = 25 and rank 1 in the
tables). Every generator passed the regulator check (largest relative error below 10^-14); no class was
rejected. The 44 pairs (E,q) computed twice (direct check and queue) have identical summary lines.
Recognition of the symbols: 1030 primes l, denominators 1 or 2, largest distance to the rational 7.2*10^-11,
largest cut n <= 2990319; no rejected item, no denominator divisible by q, no non-reproducible pairing.

Totals (verbatim in `summary_g.txt`, per pair and per item in the tables):

| statement | pairs (E,q) | items | failures |
|---|---|---|---|
| P0: constant nonzero ratio, zeros matching (hypotheses hold, q not dividing Sha_an) | 173 with a nonzero item (+5 with only zero items, +16 without admissible prime in range) | 616 nonzero, 79 zero (delta = 0 and B = 0) | 0 |
| P1-with: c_1 = (comp/2) Tam Sha_an/tors^2 | 168 pairs where the two candidates differ: 168 agree | - | 0 |
| P1-without: c_1 = (comp/2) Tam/tors^2 | the same 168 pairs: 0 agree | - | 168 |
| candidates equal (Sha_an = 16, q = 5) | 5, all equal to the common value | - | 0 |
| P2: Sha_an = 25, q = 5 | 14 (all 14 classes) | 76 items, delta = 0 on all; B != 0 on 67 | 0 |

Strata of the 168 pairs: Sha_an = 4: 75, 9: 46, 16: 21, 25: 26 (q in {7, 11, 13}); tors = 1: 122, tors = 2: 42,
tors = 3: 4; comp = 1: 84, comp = 2: 84. Probability of 168 agreements for independent uniform nonzero
residues: 10^-150. Probability of the 67 zeros of P2 if delta were uniform: 10^-46.

Controls (one hypothesis violated; not part of the verdict): q | N: 53 pairs, 52 with items, ratio constant in
all, equal to the candidate with Sha_an in the 51 that have a nonzero item; q | Tam: 2 pairs (139634k with q = 7, 200165m
with q = 5), delta = 0 on all 8 items while B != 0, as F3 predicts when read without the hypothesis;
surjectivity not certified: 1 pair (76784e, q = 5), all 6 items have delta = 0 and B = 0.

Per class (cell of a pair under the hypotheses: c_1 / candidate with Sha_an / candidate without, residues mod q;
`P2_ok`, `control(...)`, `no_item`, `all_zero` as defined in `analyze_g.py`):

| class | Sha_an | tors | Tam | comp | q=5 | q=7 | q=11 | q=13 |
|---|---|---|---|---|---|---|---|---|
| 12480o | 4 | 2 | 1 | 2 | control(hyp_N) const with | 1/1/2 WITH | 1/1/3 WITH | control(hyp_N) const with |
| 16320dc | 4 | 2 | 1 | 2 | control(hyp_N) const with | 1/1/2 WITH | 1/1/3 WITH | 1/1/10 WITH |
| 20160br | 4 | 2 | 2 | 2 | control(hyp_N) const with | control(hyp_N) const with | 2/2/6 WITH | 2/2/7 WITH |
| 22848q | 4 | 2 | 2 | 2 | 2/2/3 WITH | control(hyp_N) const with | 2/2/6 WITH | no_item |
| 25536by | 4 | 2 | 1 | 2 | 1/1/4 WITH | control(hyp_N) const with | 1/1/3 WITH | 1/1/10 WITH |
| 26743b | 4 | 1 | 3 | 1 | 1/1/4 WITH | 6/6/5 WITH | 6/6/7 WITH | 6/6/8 WITH |
| 27262b | 4 | 1 | 3 | 2 | 2/2/3 WITH | 5/5/3 WITH | 1/1/3 WITH | 12/12/3 WITH |
| 29725b | 4 | 2 | 2 | 2 | control(hyp_N) const with | 2/2/4 WITH | 2/2/6 WITH | 2/2/7 WITH |
| 29725c | 4 | 2 | 2 | 2 | control(hyp_N) const with | 2/2/4 WITH | 2/2/6 WITH | 2/2/7 WITH |
| 30030t | 4 | 2 | 2 | 1 | control(hyp_N) const with | control(hyp_N) const with | control(hyp_N) const with | control(hyp_N) const with |
| 30912z | 4 | 2 | 1 | 2 | 1/1/4 WITH | control(hyp_N) const with | 1/1/3 WITH | 1/1/10 WITH |
| 32291a | 4 | 1 | 3 | 2 | 2/2/3 WITH | control(hyp_N) const with | 1/1/3 WITH | 12/12/3 WITH |
| 33424k | 4 | 1 | 4 | 2 | 1/1/4 WITH | 2/2/4 WITH | 5/5/4 WITH | 3/3/4 WITH |
| 33600fd | 4 | 2 | 4 | 2 | control(hyp_N) const with | control(hyp_N) const with | 4/4/1 WITH | 4/4/1 WITH |
| 33963b | 4 | 1 | 2 | 2 | 3/3/2 WITH | 1/1/2 WITH | 8/8/2 WITH | 8/8/2 WITH |
| 35083b | 4 | 1 | 1 | 1 | 2/2/3 WITH | 2/2/4 WITH | 2/2/6 WITH | 2/2/7 WITH |
| 37687a | 4 | 1 | 4 | 1 | 3/3/2 WITH | 1/1/2 WITH | 8/8/2 WITH | control(hyp_N) const with |
| 38267c | 4 | 1 | 12 | 1 | 4/4/1 WITH | 3/3/6 WITH | 2/2/6 WITH | 11/11/6 WITH |
| 38601d | 4 | 1 | 4 | 1 | 3/3/2 WITH | 1/1/2 WITH | 8/8/2 WITH | 8/8/2 WITH |
| 39077b | 4 | 1 | 1 | 2 | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH |
| 40581c | 4 | 1 | 1 | 2 | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH |
| 40581i | 4 | 1 | 1 | 2 | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH | 4/4/1 WITH |
| 41365c | 4 | 1 | 1 | 1 | control(hyp_N) const with | 2/2/4 WITH | 2/2/6 WITH | 2/2/7 WITH |
| 41775d | 4 | 1 | 2 | 2 | control(hyp_N) const with | 1/1/2 WITH | 8/8/2 WITH | 8/8/2 WITH |
| 28042a | 9 | 2 | 4 | 1 | 2/2/3 WITH | control(hyp_N) const with | 10/10/6 WITH | 11/11/7 WITH |
| 35882a | 9 | 2 | 8 | 1 | 4/4/1 WITH | control(hyp_N) const with | control(hyp_N) const with | 9/9/1 WITH |
| 46462a | 9 | 1 | 2 | 1 | 4/4/1 WITH | 2/2/1 WITH | 9/9/1 WITH | control(hyp_N) const with |
| 46683w | 9 | 3 | 1 | 1 | 3/3/2 WITH | control(hyp_N) const with | 6/6/8 WITH | control(hyp_N) const with |
| 61504bq | 9 | 1 | 4 | 1 | 3/3/2 WITH | 4/4/2 WITH | 7/7/2 WITH | 5/5/2 WITH |
| 61672a | 9 | 1 | 4 | 1 | 3/3/2 WITH | 4/4/2 WITH | 7/7/2 WITH | control(hyp_N) const with |
| 63002a | 9 | 2 | 8 | 2 | 3/3/2 WITH | 4/4/2 WITH | 7/7/2 WITH | 5/5/2 WITH |
| 63973e | 9 | 3 | 1 | 2 | 1/1/4 WITH | control(hyp_N) const with | 1/1/5 WITH | control(hyp_N) const with |
| 76074a | 9 | 1 | 4 | 1 | 3/3/2 WITH | 4/4/2 WITH | 7/7/2 WITH | 5/5/2 WITH |
| 82288o | 9 | 1 | 2 | 1 | 4/4/1 WITH | 2/2/1 WITH | 9/9/1 WITH | 9/9/1 WITH |
| 84493a | 9 | 1 | 1 | 2 | 4/4/1 WITH | 2/2/1 WITH | 9/9/1 WITH | all_zero |
| 90459m | 9 | 1 | 3 | 2 | 2/2/3 WITH | 6/6/3 WITH | 5/5/3 WITH | 1/1/3 WITH |
| 90568c | 9 | 1 | 1 | 2 | 4/4/1 WITH | all_zero | 9/9/1 WITH | 9/9/1 WITH |
| 100720f | 9 | 2 | 2 | 2 | control(hyp_N) const with | 1/1/4 WITH | 10/10/6 WITH | no_item |
| 103950fx | 9 | 1 | 3 | 2 | control(hyp_N) const with | control(hyp_N) const with | control(hyp_N) const with | 1/1/3 WITH |
| 104907a | 9 | 2 | 8 | 2 | 3/3/2 WITH | 4/4/2 WITH | control(hyp_N) const | no_item |
| 76784e | 16 | 1 | 4 | 1 | control(hyp_surj) const | 4/4/2 WITH | 10/10/2 WITH | 6/6/2 WITH |
| 139634k | 16 | 1 | 42 | 1 | 1/1/1 indistinguishable match | control(hyp_tam) nonconst | control(hyp_N) const with | 11/11/8 WITH |
| 157059c | 16 | 1 | 3 | 1 | 4/4/4 indistinguishable match | control(hyp_N) const with | 2/2/7 WITH | 11/11/8 WITH |
| 183120ce | 16 | 2 | 1 | 2 | control(hyp_N) const with | control(hyp_N) const with | 4/4/3 WITH | 4/4/10 WITH |
| 200165m | 16 | 1 | 20 | 1 | control(hyp_tam) nonconst | control(hyp_N) const with | 6/6/10 WITH | no_item |
| 201550bh | 16 | 1 | 8 | 1 | control(hyp_N) const with | 1/1/4 WITH | no_item | no_item |
| 212288d | 16 | 1 | 8 | 1 | 4/4/4 indistinguishable match | 1/1/4 WITH | 9/9/4 WITH | all_zero |
| 281796c | 16 | 1 | 6 | 1 | 3/3/3 indistinguishable match | 6/6/3 WITH | no_item | no_item |
| 284910b | 16 | 1 | 8 | 1 | control(hyp_N) const with | 1/1/4 WITH | no_item | no_item |
| 294525bu | 16 | 2 | 4 | 2 | control(hyp_N) const with | control(hyp_N) const with | control(hyp_N) const with | 3/3/1 WITH |
| 305945c | 16 | 1 | 2 | 2 | control(hyp_N) const with | 4/4/2 WITH | 10/10/2 WITH | 6/6/2 WITH |
| 335606b | 16 | 1 | 1 | 1 | 3/3/3 indistinguishable match | 1/1/4 WITH | 8/8/6 WITH | 8/8/7 WITH |
| 196794cd | 25 | 1 | 4 | 2 | P2_ok(delta=0 on 6 items, B!=0 on 6) | 2/2/4 WITH | 1/1/4 WITH | control(hyp_N) const with |
| 270928k | 25 | 1 | 40 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 5) | control(hyp_N) const with | 5/5/9 WITH | 6/6/7 WITH |
| 271774a | 25 | 1 | 1 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 4) | 2/2/4 WITH | no_item | all_zero |
| 377600dn | 25 | 1 | 2 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 6) | 4/4/1 WITH | no_item | 12/12/1 WITH |
| 384208l | 25 | 1 | 8 | 1 | P2_ok(delta=0 on 4 items, B!=0 on 4) | 2/2/4 WITH | control(hyp_N) const with | 9/9/4 WITH |
| 397768b | 25 | 1 | 3 | 1 | P2_ok(delta=0 on 4 items, B!=0 on 3) | control(hyp_N) const with | 10/10/7 WITH | 5/5/8 WITH |
| 401842a | 25 | 2 | 2 | 2 | P2_ok(delta=0 on 6 items, B!=0 on 6) | control(hyp_N) const with | 7/7/6 WITH | all_zero |
| 402486ba | 25 | 1 | 4 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 5) | control(hyp_N) const with | no_item | no_item |
| 403280bd | 25 | 1 | 2 | 1 | P2_ok(delta=0 on 5 items, B!=0 on 5) | 4/4/1 WITH | 3/3/1 WITH | 12/12/1 WITH |
| 440789a | 25 | 1 | 2 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 6) | 4/4/1 WITH | 3/3/1 WITH | 12/12/1 WITH |
| 447408k | 25 | 2 | 32 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 5) | 2/2/4 WITH | 1/1/4 WITH | no_item |
| 462756e | 25 | 1 | 1 | 2 | P2_ok(delta=0 on 4 items, B!=0 on 4) | control(hyp_N) const with | 3/3/1 WITH | no_item |
| 463761l | 25 | 1 | 12 | 1 | P2_ok(delta=0 on 5 items, B!=0 on 3) | 3/3/6 WITH | no_item | 7/7/6 WITH |
| 479312j | 25 | 1 | 2 | 1 | P2_ok(delta=0 on 6 items, B!=0 on 5) | 4/4/1 WITH | 3/3/1 WITH | 12/12/1 WITH |

## 4. Verdict

- P0 (F1 for Sha_an > 1): CONSISTENT (173 pairs, 695 items, no failure).
- P1-with, that is F3 at r = 1 including the factor Sha_an, C_1 = (comp/2) Sha_an Tam / tors^2:
  CONSISTENT (168 of 168 discriminating pairs; Sha_an in {4, 9, 16, 25}).
- P1-without: REFUTED (killed by its rule: it fails in each of the 168 discriminating pairs; smallest example
  26743b, tors = 1, Tam = 3, comp = 1, Sha_an = 4, q = 7: c_1 = 6 on 6 primes, with = 6, without = 5; the 44
  pairs computed twice give the same residues).
- P2 (q | Sha_an implies delta(l) = 0 mod q): CONSISTENT (Sha_an = 25, q = 5: 14 classes, 76 items, 67 with
  B_l(P,P) != 0, no failure).
- Consequence for the statement of F1: its hypothesis list must contain "q does not divide Sha_an" (with
  q | Sha_an the ratio is 0, not an element of F_q^*), exactly as for q | Tam.
- C_2 (rank 2): UNTESTED and untestable from the tables (no class of rank >= 2 with Sha_an > 1 below 500000).

Nothing in this section is proved. The factor Sha_an of C_1, untested in (f), is now tested and supported.

## 5. Limitations

- The left-hand sides are rounded numerical sums, not exact modular-symbol computations. The device is
  validated on 803 exact items of conductor < 2000 only; at the conductors of this sample (12480 to 479312)
  there is no exact value to compare with. Protection against a wrong rounding: distances below 10^-10
  against the spacing of rationals of small denominator; this protects only if the true denominators are
  small (bound 400 assumed, not proved; observed: 1 or 2); the constancy of the ratio over 6 primes per pair and
  the agreement with the predicted constant are themselves a strong consistency check of the device.
- Sha_an is the analytic order of the tables (rounded real number of `allbsd.*`), not a proved order of Sha.
- Only odd q in {5, 7, 11, 13} and only Sha_an in {4, 9, 16, 25}; q | Sha_an was tested only for q = 5,
  Sha_an = 25 (no class with 49 | Sha_an and rank 1 in the tables; q = 3 and q = 2 are outside the
  hypotheses of (f)). In particular nothing is known here about q^2 | Sha_an or about the size of delta(l)
  modulo higher powers of q.
- At most 6 admissible primes per pair, limited to 4.6 l sqrt N <= 3*10^6; 16 pairs have no admissible prime
  in that range and 5 have only zero items (no information).
- The same code computes the Tate-pairing side as in (f) (not an independent implementation); surjectivity
  is certified by the sufficient three-witness test of (f).
- The pilot class 12480o was seen before the extension of the sample (Section 1); the predictions and kill
  rules were fixed before any data.
- "Optimal" means curve number 1 of the class in `allbsd.*`.

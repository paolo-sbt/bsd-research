# Track B, target (d): two-prime modular-symbol sums on rank-2 curves

Status: numerical test of a conjecture. Nothing in this file is proved. Labels as in
`research/TRACK_B.md`: KNOWN-CONJECTURE-TEST (D0, D1), CONJECTURE (D2, D2*).
Scripts: `experiments/s16_b_d/`. Data: `data/s16_b_d/`. All arithmetic is exact (rational
numbers reduced modulo q); there is no floating-point step in any tested identity (the only
real-number computation is the check of the basis against the tabulated regulator).

## 1. Setting and normalisations

- E: an elliptic curve over Q of rank 2, curve number 1 of its isogeny class in
  `data/external/ecdata/allbsd.*` (the optimal curve in that table's convention), given by the
  minimal a-invariants of the table; N its conductor; Tam = product of the Tamagawa numbers,
  tors = #E(Q)_tors, Sha_an = the analytic order of Sha (columns 7, 6, 11 of the table).
- Basis: P_1, P_2 from `ellrank`, saturated with `ellsaturation(E,G,200)`, accepted only if
  det(height matrix) agrees with the tabulated regulator to relative error < 10^-10
  (observed errors: below 10^-14).
- Modular symbol: `[M,xpm] = msfromell(E,1)`; mu(a/m) := `mseval(M,xpm,[a/m,oo])`, the plus
  symbol of the path from a/m to infinity, a rational number, even in a. Its normalisation
  by a real period is PARI's; D0, D1, D2 are insensitive to a rescaling of mu by a q-unit, D2*
  is not (see Section 3).
- q: an odd prime, here q in {5, 7, 11, 13}. Hypotheses H(E,q): q does not divide
  N * tors * Tam * Sha_an, and the mod-q representation is surjective. Surjectivity is
  verified by a sufficient test on Frobenius elements at primes l < 3000 not dividing qN:
  (i) some a_l != 0 mod q with a_l^2 - 4l a nonzero square mod q, (ii) some a_l != 0 mod q with
  a_l^2 - 4l a non-square mod q, (iii) some u = a_l^2/l mod q outside {0, 1, 2, 4} and not a
  root of x^2 - 3x + 1. In the dossier this three-item criterion is recorded for q = 13 only
  (zywina2015surj: Proposition 6.3(ii), quoting Serre); for q = 5, 7, 11 it is used here as
  the same group-theoretic test and is NOT covered by a dossier statement (literature gap,
  listed in Section 7). A pair (E,q) for which the test does not succeed is treated as a
  control, not as part of the main sample.
- Admissible primes for (E,q): primes l not dividing N with l = 1 mod q and q exactly dividing
  n_l := #E(F_l). For such l: g_l := `znprimroot(l)`, log_l(a) := the discrete logarithm of a
  in base g_l, reduced modulo q; T_l := a generator of the cyclic group E(F_l)[q] (the script
  takes (order of g)/q times the first generator returned by `ellgenerators`);
  phi_l(P) := the discrete logarithm in base T_l of (n_l/q) * (P mod l), in Z/q (0 if P reduces
  to the origin).
- For admissible l_1 != l_2, M = l_1 l_2:
  delta(l_1,l_2) := sum over 1 <= a < M/2, gcd(a,M) = 1 of mu(a/M) log_{l_1}(a) log_{l_2}(a), in Z/q;
  det(l_1,l_2) := phi_{l_1}(P_1) phi_{l_2}(P_2) - phi_{l_1}(P_2) phi_{l_2}(P_1), in Z/q;
  Delta(l_1,l_2) := delta(l_1,l_2) / det(l_1,l_2)^2 when det != 0.
  The rational sum is reduced modulo q only at the end; an item is discarded (status `den`) if
  a denominator is divisible by q (this never happened).

## 2. Statements

- **D0. KNOWN-CONJECTURE-TEST (order of vanishing at prime level).** For every admissible l:
  sum over 1 <= a <= (l-1)/2 of mu(a/l) log_l(a) = 0 in Z/q.
- **D1. KNOWN-CONJECTURE-TEST (vanishing criterion).** Under H(E,q), for admissible
  l_1 != l_2: delta(l_1,l_2) = 0 if and only if det(l_1,l_2) = 0.
- **D2. CONJECTURE.** Under H(E,q) there are c in F_q^* (depending on E, q) and
  lambda(l) in F_q^* (depending on E, q, l, g_l, T_l) such that for all admissible pairs
  delta(l_1,l_2) = c * lambda(l_1) * lambda(l_2) * det(l_1,l_2)^2 in F_q.
  Parameter-free form (the tested form): for any four admissible primes whose six
  determinants are nonzero, Delta_12 Delta_34 = Delta_13 Delta_24 = Delta_14 Delta_23 in F_q^*.
  The identity is invariant under every choice: g_l -> g_l^u multiplies delta(l,l') by u^-1,
  T_l -> v T_l multiplies det(l,l') by v^-1, a change of basis multiplies every det by the same
  unit; each index occurs once in each of the three products.
- **D2*. CONJECTURE (explicit form; found during this step, see Section 3).** Let
  t(T_l) in F_q^* be defined by <T_l,T_l>^((l-1)/q) = g_l^(t(T_l) (l-1)/q), where <,> is the Tate
  pairing E(F_l)[q] x E(F_l)/q -> F_l^*/(F_l^*)^q as computed by `elltatepairing` (self-pairing
  evaluated as <T,T+R>/<T,R> for a random R), and let comp in {1, 2} be the number of connected
  components of E(R). Under H(E,q), for all admissible pairs,
  delta(l_1,l_2) = - (comp/2) * (Sha_an * Tam / tors^2) * [t(T_{l_1}) / (n_{l_1}/q)] * [t(T_{l_2}) / (n_{l_2}/q)] * det(l_1,l_2)^2 in F_q.
  Both sides are independent of the choices of g_l and T_l (T -> vT multiplies t by v^2 and
  phi by v^-1; g -> g^u multiplies t and log_l by u^-1) and of the basis. D2* implies D1 and
  D2 with lambda(l) = t(T_l)/(n_l/q) and c = -(comp/2) Sha_an Tam/tors^2; unlike D2 it has no
  free parameter, so every pair with det != 0 is one test with chance probability 1/q.
  The sign and the factor comp/2 are tied to the conventions of PARI for `msfromell`,
  `elltatepairing`, `elllog` (with the symbol normalised by one half of the integral of the
  Neron differential over E(R), the factor comp/2 would be 1; this remark is a normalisation
  bookkeeping, not a tested statement).

## 3. How D2* was found (heuristic, not a proof)

The sum delta(l_1,l_2) is the mixed second-order coefficient (in the directions log_{l_1},
log_{l_2}) of the element theta_M = sum mu(a/M)[a] of level M = l_1 l_2. The restated
conjecture of Mazur and Tate at squarefree level S (mazurtate1987: secondary source B,
Conjecture 2.4) predicts that the image of theta_S in I^2/I^3 is, for rank 2, a constant
times #Sha times the determinant of the 2 x 2 matrix of the tame height pairing <P_i,P_j>_S
with values in I_S/I_S^2. If the component at l of that pairing, reduced modulo q, has the
rank-one shape h_l(P,Q) = lambda(l) phi_l(P) phi_l(Q) (it must factor through
E(F_l)/q, which is cyclic of order q for admissible l), then the coefficient of the mixed
term of the determinant is lambda(l_1) lambda(l_2) det(l_1,l_2)^2: this is D2. Guessing that
h_l is the Tate pairing of (n_l/q)P with P gives lambda(l) = t(T_l)/(n_l/q): this is D2*.
The exponent of n_l/q and the constant were then fixed on the 8 items (E,q) with N < 600
(search over lambda = t * (n_l/q)^-a * ((l-1)/q)^-b, -2 <= a, b <= 2: only (a,b) = (1,0) makes
Delta/(lambda lambda) constant in every item; `experiments/s16_b_d/d3_explore.py`), frozen,
and tested on all other classes. None of the steps of this paragraph is proved here, and the
shape of the tame height is not taken from a dossier file.

## 4. What is new, and what is not

- In the dossier: the order statement (D0-type) and the leading-term conjecture of
  Mazur-Tate in the abstract form "leading term = constant * Sha * regulator of the tame
  height pairing * local factors" (mazurtate1987, restatements only, primary text NOT
  accessed, the local factor J_S lost in the secondary text); numerical work at prime level
  and for the order of vanishing (Llerena-Cordova as quoted there; Portillo-Bobadilla cited,
  not read); Darmon's refined conjecture for Heegner points (darmon_refined: Conjecture 3.3,
  not a statement about modular symbols over Q in rank 2).
- NOT in the dossier (explicitly): any formula for the tame height pairing at a prime l in
  terms of phi_l or the Tate pairing; any statement about the VALUE of the two-prime sums
  delta(l_1,l_2) in rank 2; any file on Kolyvagin systems, on Kurihara's numbers built from
  modular symbols, or on results of Kurihara, C.-H. Kim, Ota, Burns-Kurihara-Sano type. The
  dossier contains no file with the words Kurihara or "Kolyvagin system" (checked by grep).
  D1 is expected to be covered by that literature under hypotheses; this is an expectation,
  not a citation.
- Honest novelty statement. D2 and D2* are, by Section 3, what one expects from the
  Mazur-Tate conjecture at level l_1 l_2 once the tame height is made explicit modulo q; so
  they are probably not new mathematics but an explicit, parameter-free, cheaply testable
  special case, and the systematic rank-2 test below is, to our knowledge within the dossier,
  new. Whether the explicit formula D2* (with its constant) is printed in the primary texts
  is NOT known here: the status "new" is provisional until the literature request of
  `research/TRACK_B.md` (target (d)) is answered.

## 5. Method

- `experiments/s16_b_d/d2_test.gp` (one gp process, one thread, exact arithmetic). For each
  class and each q: flags of H(E,q); admissible primes below 3000; the first k <= 6 of them,
  k maximal with l_(k-1) l_(k) <= 10^6 and sum over the pairs of l_i l_j <= 1.5 * 10^6 (cost
  bound fixed before the run); if k < 4 the pair (E,q) is dropped; then D0 for each prime,
  delta and det for each of the k(k-1)/2 pairs, every quadruple identity, and the
  solvability over Z/(q-1) of log Delta_ij = gamma + x_i + x_j on the graph of pairs with
  det != 0 (this is D2 itself; on a complete graph it is equivalent to the quadruple
  identities). The chance probability of an item is (size of the image of the linear map
  (gamma,x) -> (gamma + x_i + x_j)) / (q-1)^(number of pairs with det != 0), computed from the
  Smith normal form; for k primes with all determinants nonzero this is (q-1)^-(k(k-3)/2).
- `experiments/s16_b_d/analyse.py` recomputes everything from the printed residues
  (determinants, D1, Delta, quadruples, model solvability by an independent propagation
  algorithm) and compares with the flags of the gp script; it also tests D2* outside the
  calibration range N < 600 and runs a scrambling control (Section 6).
- `experiments/s16_b_d/run_range.sh` runs one conductor range; the systematic run was
  submitted as request R40 in 10 conductor ranges.
- Validation done directly before the run: 389a1 (q = 5: primes 41, 61, 131, 211, 251, 271;
  the only vanishing determinant and the only vanishing delta are both at (131,211), as in
  the pilot of `research/TRACK_B.md`; q = 7 with the primes 113, 673, 1429, 2423 and raised
  cost bounds: one quadruple, satisfied), 433a1 (q = 5 and 7), and the classes up to 1324a
  (`data/s16_b_d/validate_*.txt`).

## 6. Results

Sample actually run (request R40): the rank-2 classes with 389 <= N < 5020 (590 classes; every
basis accepted, largest relative regulator error 10^-15; no `den` item; one class, 4662b,
overflowed the 1 GB stack in the queued run and was rerun alone with 4 GB,
`data/s16_b_d/out_4662b_redo.txt`). The
ranges with larger conductor were queued and did not complete before the deadline; see
Section 8. "Main" = items (E,q) satisfying H(E,q); an item is a pair (E,q) with k >= 4
admissible primes inside the cost bounds.

| q | items (E,q), k >= 4 | items with a full quadruple | pairs | pairs det != 0 | D0 checks / fail | D1 checks / fail | D2 quadruples / fail | D2 model fail | D2 log10 chance | D2* checks / fail | D2* log10 chance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 392 | 218 | 4221 | 3414 | 1999 / 0 | 4221 / 0 | 826 / 0 | 0 | -895.9 | 3365 / 0 | -2352.0 |
| 7 | 177 | 82 | 1260 | 1078 | 756 / 0 | 1260 / 0 | 167 / 0 | 0 | -270.8 | 1062 / 0 | -897.5 |
| 11 | 23 | 15 | 142 | 134 | 93 / 0 | 142 / 0 | 19 / 0 | 0 | -41.0 | 134 / 0 | -139.6 |
| 13 | 3 | 3 | 18 | 18 | 12 / 0 | 18 / 0 | 3 / 0 | 0 | -6.5 | 18 / 0 | -20.1 |
| all (main) | 595 | 318 | 5641 | 4644 | 2860 / 0 | 5641 / 0 | 1015 / 0 | 0 | -1214.1 | 4579 / 0 | -3409.1 |
| control: q divides Tam | 26 | 14 | 259 | 208 | 128 / 0 | 259 / 208 | 50 / 50 | 0 | 0.0 | 208 / 0 | -149.0 |
| control: surjectivity not established | 2 | 0 | 20 | 0 | 10 / 0 | 20 / 0 | 0 / 0 | 0 | 0.0 | 0 / 0 | -0.0 |

Not tested: dropped for k < 4: q = 5: 65, q = 7: 321, q = 11: 516, q = 13: 548 pairs (E,q); skipped because q | N: 108, 89, 51, 39.
The D2* columns exclude the calibration classes (N < 600). Chance values are log10 of the product of chance probabilities.

- Identities checked (main sample): D0 2860 sums, all zero; D1 5641 pairs, no exception
  (delta = 0 exactly on the 997 pairs with det = 0); D2 1015 quadruples (two equalities
  each), no violation; D2 as a model on the graph of nonzero pairs: solvable in 595 of
  595 items; D2* 4579 pairs with det != 0 outside the calibration range, no failure.
- Number of independent checks. D2: the sum over the items of -log10(chance probability)
  is -1214 (independent constraints on the Delta's beyond the free parameters, each of
  probability 1/(q-1) or 1/2). D2*: 4579 independent checks of probability 1/q each,
  product 10^-3409. D1: the 997 vanishing pairs are 997 checks of probability 1/q.
- Negative control (same deltas, phi-vectors shifted cyclically by one prime inside each
  item; this changes every Delta by a square, so it probes only part of the identity):
  D1 then fails in 1538 of 5641 pairs, 881 of 1015 quadruples are violated and the model is unsolvable in 285 of 595 items. The test therefore discriminates.
- Agreement of the two implementations (gp flags against the independent Python
  recomputation): no mismatch.
- Failures in the main sample: none. Consequently the kill rule of `research/TRACK_B.md` was
  not triggered and no recheck of a failing item was needed.

Controls (hypothesis violated; reported separately, not part of any verdict):
- q | Tam (26 items, 208 pairs with det != 0): delta = 0 for every pair, so D1 fails as
  stated (delta = 0 although det != 0) in all 208 pairs, and the quadruple identities are
  void (Delta = 0). This is exactly what D2* predicts, since its constant is divisible by
  Tam: D2* holds in 208 of 208 pairs. The hypothesis "q does not divide Tam" is therefore
  necessary for D1 and D2 and unnecessary for D2* in this sample.
- surjectivity not established (2 items, all with q = 5): every determinant is 0 and every
  delta is 0 (D1 holds trivially, D2 void).
- q | Sha_an, q | tors: no such pair (E,q) occurred in the range (Sha_an = 1 for these
  classes). The 30 controls "one hypothesis at a time" requested by the plan are therefore
  only partly realised: 26 + 2 items, two of the four hypotheses.
- Pairs (E,q) with q | N were skipped (287 pairs), not run as controls.

Relation with target (f) of `research/TRACK_B.md` (added during this step): with G_l any
point such that T_l = (n_l/q) G_l, the quantity u_l of (f) equals t(T_l)/(n_l/q) (bilinearity
of the Tate pairing; G_l = (n_l/q)^-1 T_l modulo q E(F_l)). So D2* is "lambda(l) = u_l" (F2)
together with the constant c = -(comp/2) Sha_an Tam/tors^2 (a candidate of the form asked in
F3), and the tables of this step confirm lambda(l) = u_l on all 4579 pairs (plus the
calibration classes) at no extra symbol cost. The alternative lambda(l) = t(T_l) without the
factor n_l/q is not constant (constant in 6 of 591 of the items only).

## 7. Acceptance criterion and verdict

Criterion (`research/TRACK_B.md`, target (d)): D0 and D1 without exception, D2 without a
violated quadruple, over at least 500 pairs (E,q) with >= 4 usable primes each; product of
the chance probabilities over independent constraints below 10^-30.
- D0, D1: no exception (main sample). D2: no violated quadruple.
- Count: 595 pairs (E,q) with k >= 4 admissible primes inside the cost bounds; of these
  318 contain at least one quadruple with six nonzero determinants (the others still
  constrain D2 through the model on their graph, and all of them test D1 and D2*).
  The threshold of 500 pairs is met with the first count (the count used in the test design of the plan: "drop q for that curve if fewer than 4 exist"); with the stricter second count it is not met (318 < 500). Both numbers are given so that the reader can apply either reading.
- Evidence: 10^-1214 for D2 alone, far below 10^-30.
Verdict: D0 CONSISTENT, D1 CONSISTENT, D2 CONSISTENT (criterion met in the first reading of the count, see above), D2* CONSISTENT (stated here, tested on
the same data; not part of the criterion fixed in advance).

## 8. Limitations

- Coverage: conductors 389 <= N < 5020 only (590 of the 1969 rank-2 classes below 10^4); nothing
  above 10^4. The queue gave this request one worker for part of the afternoon.
- q = 5 and 7 carry almost all the evidence; q = 11 and 13 contribute few items because four
  admissible primes with products below 10^6 are rare.
- Only the first admissible primes (l < 3000, products <= 10^6) are used; no claim for large l.
- Surjectivity for q = 5, 7, 11 rests on a criterion not recorded in the dossier for these
  q (Section 1); the optimal curve is identified by the table's convention; Sha_an is the
  analytic order from the table, not a proved order.
- The symbol values come from one implementation (`msfromell`/`mseval`); the independent
  recomputation covers everything downstream of the residues, not the symbols themselves.
  Target (f) recomputes delta on a subsample with its own code.
- The primes with q^2 | l-1 and the points reducing to the origin modulo l are included
  without separate statistics.
- No proof, and no claim of novelty beyond Section 4: D2 and D2* look like an explicit case
  of the Mazur-Tate leading-term conjecture; the primary texts were not accessed.
- Literature gaps to request: the three-item surjectivity criterion for q = 5, 7, 11 (Serre,
  primary text); the formula for the tame height pairing at a prime l with q | n_l; the items
  of the literature request of target (d).

## 9. Files

- `experiments/s16_b_d/d2_test.gp`, `run_range.sh`, `analyse.py`, `d3_explore.py`.
- `data/s16_b_d/input_rank2_N1e4.txt` (the 1969 classes: N, class, a-invariants, torsion, Tam,
  regulator, Sha_an); `out_*.txt` (raw lines: one `C` line per class with the basis, one `R`
  line per (class, q) with primes, phi values with t(T_l), D0 residues, the list
  [i, j, delta, det], counts); `validate_*.txt` (direct validation runs, not counted);
  `items.csv`, `summary.json` (written by `analyse.py`), `d3_explore.json`.
- The seven ranges 5020 <= N < 10^4 of request R40 remain queued at low priority; if they run,
  their `out_*.txt` files appear in the same directory and `python3 experiments/s16_b_d/analyse.py`
  (from the repository directory) regenerates the summary. The numbers of this report do not
  include them.

## Out-of-sample extension (20:10Z)

Purpose: test D2* with everything frozen as in Section 2 (lambda(l) = t(T_l)/(n_l/q), constant
-(comp/2) Sha_an Tam/tors^2; nothing refitted, same script, same cost bounds, same q) on rank-2
classes with N >= 5020, none of which had been looked at when the formula was fixed. D0, D1,
D2 are tested on the same items.

- Run: request R53, conductor ranges 5020 <= N < 5515 (98 classes, complete) and
  5515 <= N < 5904 (85 of 97 classes: the job stopped by itself at the experiment deadline,
  before class 5834b; an absolute stop time was added to `d2_test.gp` as the optional variable
  TEND, which does not change any computed value). Total 183 classes, 5020 <= N < 5834, every
  basis accepted, no gp error, no `den` item. The twelve ranges covering 5904 <= N < 10^4 (and
  the classes 5834b to 5903) did NOT run before the deadline: the queue was shared and the
  shards were cancelled while queued at the hard stop. Nothing is claimed for them.
- Files: `data/s16_b_d/out_5020_5515.txt`, `out_5515_5904.txt`; `summary_oos.json`,
  `items_oos.csv` (these two ranges only, written by `S16_TAG=_oos python3
  experiments/s16_b_d/analyse.py <the two files>`); `summary.json`, `items.csv` now cover all
  773 classes run (389 <= N < 5834), whereas the table of Section 6 is the state at N < 5020.

| q | items (E,q), k >= 4 | items with a full quadruple | pairs | pairs det != 0 | D0 checks / fail | D1 checks / fail | D2 quadruples / fail | D2 model fail | D2 log10 chance | D2* checks / fail | D2* log10 chance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 106 | 50 | 1056 | 827 | 521 / 0 | 1056 / 0 | 165 / 0 | 0 | -198.7 | 827 / 0 | -578.1 |
| 7 | 62 | 31 | 470 | 397 | 272 / 0 | 470 / 0 | 62 / 0 | 0 | -105.8 | 397 / 0 | -335.5 |
| 11 | 2 | 2 | 12 | 12 | 8 / 0 | 12 / 0 | 2 / 0 | 0 | -4.0 | 12 / 0 | -12.5 |
| 13 | 1 | 1 | 6 | 6 | 4 / 0 | 6 / 0 | 1 / 0 | 0 | -2.2 | 6 / 0 | -6.7 |
| all (main, out of sample) | 171 | 84 | 1544 | 1242 | 805 / 0 | 1544 / 0 | 230 / 0 | 0 | -310.7 | 1242 / 0 | -932.7 |
| control: q divides Tam | 11 | 8 | 96 | 86 | 51 / 0 | 96 / 86 | 22 / 22 | 0 | 0.0 | 86 / 0 | -63.0 |
| control: 5302i, q = 5 (q divides tors and Tam, surjectivity not established) | 1 | 1 | 15 | 13 | 6 / 0 | 15 / 13 | 4 / 4 | 0 | 0.0 | not evaluated | |

- Failures in the main out-of-sample items: none (D0, D1, D2, D2*). The two implementations
  agree (no mismatch). The kill rule (one reproducible failure with verified hypotheses kills
  the statement) was not triggered for D2 or for D2*.
- D2* out of sample: 1242 pairs with det != 0, each an independent test of chance probability
  1/q, product 10^-933; in addition the 302 pairs with det = 0 all have delta = 0.
- Controls behave as in Section 6: with q | Tam, delta = 0 in all 86 pairs with det != 0, as
  D2* predicts; for 5302i (q = 5 divides the torsion order) every delta is 0 and D2* is not
  evaluated because its constant is not defined modulo q.
- Cumulative over everything run (773 classes, 389 <= N < 5834; `summary.json`): 766 main
  items; D0 3665/3665; D1 7185/7185; D2 1245/1245 quadruples, model solvable 766/766, chance
  10^-1525; D2* 5821/5821 outside the calibration classes (N < 600), chance 10^-4342.
- Verdict of the extension: D2* CONSISTENT out of sample on 183 classes (5020 <= N < 5834);
  D0, D1, D2 CONSISTENT on the same classes. The intended range 5020 <= N < 10^4 is covered
  only up to 5834 (183 of 1379 classes): the extension is partial and says nothing about
  larger conductors. Still numerical evidence only; nothing is proved.

# Track B (e): E0, E1, E2 at rank 3 (three-prime derivative numbers)

Data, scripts and tables: `bsd-research/research/experiments/TRACK_B/e/` (`REPORT.md` there has the same content).

Status: numerical experiment. Nothing here is proved. Labels as in `bsd-research/research/TRACK_B.md`, section (e).

## Statements tested

E optimal of rank 3, saturated basis P_1, P_2, P_3; q a prime not dividing N * #tors * Tam * Sha_an with surjective mod-q representation; admissible l (l not dividing N, l = 1 mod q, q exactly dividing n_l = #E(F_l)); mu(a/M) the plus modular symbol `mseval(M,xpm,[a/M,oo])`, `[M,xpm]=msfromell(E,1)`; log_l the discrete logarithm in base `znprimroot(l)` reduced mod q; phi_l(P) = log in base T_l of (n_l/q)(P mod l), T_l = (n_l/q) G_l.
delta_3(l_1,l_2,l_3) = sum over 1 <= a < M/2, gcd(a,M)=1, of mu(a/M) log_{l_1}(a) log_{l_2}(a) log_{l_3}(a) in Z/q (M = l_1 l_2 l_3); det_3 = det(phi_{l_i}(P_j)).
- E0 (known conjecture, test): the one-prime and two-prime sums vanish mod q.
- E1 (known conjecture, test): delta_3 = 0 iff det_3 = 0.
- E2 (CONJECTURE): delta_3 = c lambda(l_1) lambda(l_2) lambda(l_3) det_3^2; tested in the parameter-free form Delta_S Delta_T = Delta_S' Delta_T' for 3-subsets with S + T = S' + T' as multisets and nonzero determinants, Delta_S = delta_3(S)/det_3(S)^2.
- E3 (stretch, data only, no verdict): lambda(l) = u_l, u_l = `znlog(elltatepairing(El,T_l,G_l,q), g_l)` mod q.

## Method

- `e_run.gp` (PARI/GP 2.19.1, one thread): basis from `ellrank`, `ellsaturation(E,G,300)`, regulator compared with column 10 of `allbsd.*` (relative error < 10^-10 required); hypotheses on q; surjectivity by a sufficient criterion on Frobenius traces t = a_p, d = p (p < 5000): the image contains SL_2(F_q) (q >= 5) if some Frobenius has t != 0 and t^2-4d a nonzero square, some has t != 0 and t^2-4d a non-square, and some has u = t^2/d not in {0,1,2,4} with u^2-3u+1 != 0 (criterion of Serre, Proprietes galoisiennes, Prop. 19; NOT in the dossier, quoted from memory: literature request below); the five smallest admissible primes; phi and u_l; E0 for single primes with `mseval`; the table of the plus symbol on P^1(Z/N).
- `e_sum.c`: evaluates mu(a/M) from that table by the continued fraction of a/M (Manin's method) and accumulates, for every subset of 1, 2 or 3 of the primes, the integer sums S_c of D*mu(a/M) over the a with product of logarithms = c mod q. delta = D^-1 sum c S_c mod q. All sums are exact integers; the statements are congruences mod q, so there is no rounding issue.
- Cross-checks of `e_sum.c` in every run: 24 random values mu(a/M) against `mseval` (12 at the largest M); the pair sum (l_1,l_2) recomputed with `mseval`; in the pilot also the triple sum (71,401,631) recomputed with `mseval` (81 s, equal). Parity warning of the plan settled: the full sum over 1 <= a < M equals twice the half sum, class by class, for all singles, the first pair and the first triple of every run (175 checks, 0 failures).
- The table index is implemented only for squarefree N; non-squarefree conductors are dropped (stated limitation, not a hypothesis of E2).
- `e_driver.py` runs one (class, q) per file `out/<label>_q<q>.out`; `e_post.py` tests E0, E1, E2 and writes `triples.tsv`, `pairs.tsv`, `summary.txt`. Evidence for E2: for each (E, q) the checked relations span a lattice; under the null model (the Delta_S independent and uniform in F_q^*) the probability that all hold is the product over its Smith invariants d_i of gcd(d_i, q-1)/(q-1) (this equals (q-1)^-rank when all d_i = 1).

## Pilot (direct runs, 5077a1 = [0,0,1,-7,6])

`msfromell` at N = 5077: 0.14 s. `mseval`: 10^5 calls in 0.84 s (M = 10^6) to 1.7 s (M = 9*10^6), so one triple with M = 1.8*10^7 costs 81 s in GP. The C helper does 2.3*10^7 symbol values in 3.2 s (0.14 microseconds each); one (E, q) with ten triples up to M = 2.8*10^8 costs 22 to 56 s. Budget fixed after the pilot: 5 smallest admissible primes, all 10 triples, M_max = 2.5*10^9 (plan expected 3*10^6 to 3*10^7; the C helper allows more), q in {5, 7, 11}.
Admissible primes of 5077a1: q = 5: 71, 401, 631, 641, 691; q = 7: 113, 211, 463, 673, 743. Pilot results are in `pilot/` and `pilot_*.tsv|txt`; they agree with the queued recomputation in `out/`.

## Sample and runs

Requests R48 (4 shards) and R49 (1 shard, squarefree conductors below 27000, ended by itself at 19:23Z) through the queue; R51 (a 7-prime supplement on 5077a1) was queued when R49 was held by the memory gate and cancelled unstarted once R49 had run; direct runs: the pilot (5077a1, q = 5 and 7) and one debug check after a fix (11197a1, q = 5).
Pairs (E, q) with data: 25. Dropped: 26 (largest triple product above M_max), 30 (conductor not squarefree), 5 (q divides N*tors*Tam*Sha_an or surjectivity not certified), 0 (fewer than 5 admissible primes). Failed: 13 (all: `msfromell` needs more than the 3600 MB stack cap of an 8 GB machine; these classes are untested, not counterexamples).

| class | Tam | q | primes | phi (rows l_i, columns P_j) | u_l | det_3 != 0 | relations checked | violated | independent | log10 p | delta_3/(u u u det_3^2) | time s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5077a1 | 1 | 5 | [71, 401, 631, 641, 691] | [[1, 2, 1], [2, 4, 4], [2, 2, 2], [0, 2, 1], [1, 1, 2]] | [3, 4, 3, 2, 2] | 10/10 | 10 | 0 | 5 | -3.01 | [1] | 31 |
| 5077a1 | 1 | 7 | [113, 211, 463, 673, 743] | [[3, 6, 1], [6, 0, 5], [4, 5, 2], [0, 5, 3], [6, 6, 5]] | [5, 3, 2, 1, 3] | 10/10 | 10 | 0 | 5 | -3.89 | [1] | 24 |
| 11197a1 | 1 | 5 | [241, 271, 641, 701, 881] | [[4, 0, 3], [3, 2, 3], [4, 0, 1], [0, 1, 1], [4, 2, 4]] | [1, 2, 1, 4, 4] | 9/10 | 7 | 0 | 4 | -2.41 | [1] | 60 |
| 11197a1 | 1 | 7 | [211, 239, 659, 883, 1303] | [[3, 6, 2], [0, 2, 0], [3, 3, 3], [6, 1, 6], [1, 5, 4]] | [1, 5, 2, 4, 6] | 9/10 | 7 | 0 | 4 | -3.11 | [1] | 67 |
| 11642a1 | 2 | 5 | [31, 311, 331, 401, 521] | [[2, 4, 2], [4, 1, 2], [2, 2, 0], [3, 3, 4], [3, 4, 0]] | [2, 3, 3, 4, 3] | 9/10 | 7 | 0 | 4 | -2.41 | [2] | 11 |
| 12279a1 | 2 | 5 | [151, 181, 311, 1151, 1321] | [[1, 4, 3], [3, 2, 3], [3, 3, 0], [1, 4, 4], [0, 1, 3]] | [2, 1, 1, 2, 1] | 8/10 | 5 | 0 | 3 | -1.81 | [2] | 39 |
| 12279a1 | 2 | 7 | [43, 127, 379, 463, 1009] | [[6, 6, 3], [4, 0, 5], [6, 3, 2], [1, 0, 2], [4, 0, 4]] | [3, 2, 6, 3, 5] | 9/10 | 7 | 0 | 4 | -3.11 | [2] | 14 |
| 13766a1 | 2 | 5 | [11, 191, 521, 811, 991] | [[3, 1, 0], [1, 1, 0], [0, 2, 0], [4, 4, 0], [4, 2, 4]] | [1, 3, 3, 1, 3] | 5/10 | 1 | 0 | 1 | -0.60 | [1] | 27 |
| 13766a1 | 2 | 7 | [197, 211, 1051, 1289, 1303] | [[3, 2, 6], [4, 2, 5], [4, 6, 3], [0, 3, 5], [0, 6, 5]] | [4, 3, 2, 3, 4] | 9/10 | 7 | 0 | 4 | -3.11 | [1] | 118 |
| 16811a1 | 1 | 5 | [31, 71, 241, 271, 431] | [[4, 0, 0], [4, 0, 4], [2, 2, 3], [1, 3, 2], [1, 1, 2]] | [1, 2, 4, 1, 3] | 9/10 | 7 | 0 | 4 | -2.41 | [3] | 6 |
| 16811a1 | 1 | 7 | [127, 239, 449, 673, 1289] | [[2, 5, 0], [4, 3, 3], [3, 6, 0], [5, 3, 1], [2, 2, 3]] | [2, 2, 1, 4, 4] | 10/10 | 10 | 0 | 5 | -3.89 | [4] | 40 |
| 18097b1 | 1 | 5 | [191, 271, 491, 641, 701] | [[4, 4, 4], [3, 3, 3], [4, 1, 1], [2, 0, 0], [4, 1, 0]] | [1, 2, 2, 3, 4] | 5/10 | 1 | 0 | 1 | -0.60 | [1] | 28 |
| 18097b1 | 1 | 7 | [43, 71, 197, 379, 673] | [[2, 6, 0], [2, 1, 2], [1, 2, 3], [5, 4, 3], [2, 3, 1]] | [5, 3, 1, 6, 2] | 9/10 | 7 | 0 | 4 | -3.11 | [1] | 8 |
| 18562c1 | 2 | 5 | [41, 271, 281, 461, 571] | [[4, 2, 3], [2, 1, 2], [4, 1, 0], [3, 4, 0], [2, 1, 2]] | [2, 2, 2, 2, 4] | 5/10 | 1 | 0 | 1 | -0.60 | [2] | 21 |
| 18562c1 | 2 | 7 | [127, 239, 337, 463, 491] | [[5, 6, 0], [6, 2, 2], [1, 4, 1], [2, 5, 3], [2, 0, 5]] | [3, 4, 2, 5, 6] | 9/10 | 7 | 0 | 4 | -3.11 | [2] | 24 |
| 18745a1 | 4 | 7 | [113, 239, 281, 547, 757] | [[5, 6, 6], [1, 1, 1], [0, 2, 1], [2, 3, 1], [2, 3, 2]] | [3, 2, 4, 3, 6] | 9/10 | 7 | 0 | 4 | -3.11 | [2] | 24 |
| 21443a1 | 1 | 5 | [31, 61, 191, 331, 541] | [[3, 2, 0], [0, 1, 2], [4, 3, 4], [4, 1, 0], [3, 3, 2]] | [4, 1, 2, 2, 1] | 0/10 | 0 | 0 | 0 | 0.00 | [] | 10 |
| 21443a1 | 1 | 7 | [127, 211, 379, 421, 631] | [[2, 6, 4], [4, 4, 0], [5, 6, 4], [5, 5, 4], [5, 3, 0]] | [4, 6, 3, 4, 1] | 9/10 | 7 | 0 | 4 | -3.11 | [4] | 19 |
| 22481a1 | 1 | 11 | [89, 199, 661, 991, 1321] | [[2, 6, 5], [3, 8, 4], [9, 10, 9], [3, 0, 10], [10, 0, 9]] | [6, 8, 6, 1, 1] | 10/10 | 10 | 0 | 5 | -5.00 | [6] | 74 |
| 22481a1 | 1 | 5 | [241, 401, 641, 751, 991] | [[0, 4, 3], [1, 0, 2], [3, 3, 4], [0, 0, 3], [4, 4, 4]] | [3, 4, 2, 4, 3] | 9/10 | 7 | 0 | 4 | -2.41 | [3] | 65 |
| 24301a1 | 1 | 5 | [61, 331, 421, 461, 631] | [[0, 2, 0], [4, 2, 1], [0, 1, 2], [3, 2, 2], [4, 4, 0]] | [3, 1, 1, 2, 2] | 8/10 | 5 | 0 | 3 | -1.81 | [3] | 26 |
| 24301a1 | 1 | 7 | [71, 337, 463, 757, 1163] | [[6, 2, 5], [1, 5, 4], [4, 2, 6], [3, 5, 3], [0, 6, 3]] | [1, 2, 6, 2, 3] | 9/10 | 7 | 0 | 4 | -3.11 | [4] | 48 |
| 25751a1 | 2 | 5 | [41, 331, 421, 461, 641] | [[0, 3, 1], [2, 0, 3], [2, 4, 3], [0, 3, 3], [2, 2, 4]] | [3, 1, 1, 2, 1] | 9/10 | 7 | 0 | 4 | -2.41 | [1] | 25 |
| 26743a1 | 1 | 11 | [67, 199, 397, 661, 2311] | [[3, 6, 1], [9, 8, 3], [2, 8, 2], [10, 4, 5], [7, 3, 1]] | [1, 4, 6, 1, 1] | 10/10 | 10 | 0 | 5 | -5.00 | [6] | 57 |
| 26743a1 | 1 | 5 | [31, 331, 461, 521, 571] | [[0, 3, 2], [1, 3, 3], [3, 3, 4], [1, 4, 1], [0, 2, 3]] | [1, 4, 3, 3, 4] | 7/10 | 3 | 0 | 2 | -1.20 | [3] | 24 |

## Results

- **E0: CONSISTENT (no exception).** One-prime sums: 125 tested, 0 nonzero. Two-prime sums: 250 tested, 0 nonzero.
- **E1: CONSISTENT (no exception).** 250 triples tested, 0 exceptions; 45 triples have det_3 = 0 (all of these have delta_3 = 0 when there is no exception).
- **E2: CONSISTENT.** 157 relations checked (redundant set), 0 violated; log10 of the chance probability over the independent relations: -64.36.
- **E3 (data only, no verdict; the plan allows a verdict only after (f) reports F2):** on 205 triples with nonzero det_3 the quotient delta_3/(u_{l_1} u_{l_2} u_{l_3} det_3^2) was computed (last column of the table: the set of values over the triples of that (E, q)). It is constant in 24 of the 24 pairs (E, q) that have at least two such triples. OBSERVATION (not a tested conjecture, found after the run, so it has no prior acceptance criterion): in every pair the constant is the residue mod q of Tam(E) when the discriminant is positive and of Tam(E)/2 when it is negative (3 mod 5, 4 mod 7, 6 mod 11 are 1/2). In other words, on this sample the half sum satisfies delta_3 = (Tam * c_inf / 2) * u_{l_1} u_{l_2} u_{l_3} * det_3^2 with c_inf the number of real components (torsion and Sha_an are trivial for every curve with data). Discriminant signs: positive for 5077a1, 11197a1, 11642a1, 12279a1, 18097b1, 18562c1; negative for 13766a1, 16811a1, 18745a1, 21443a1, 22481a1, 24301a1, 25751a1, 26743a1. This is a candidate for the explicit form of E2 at rank 3 and should be compared with what (f) finds in ranks 1 and 2; it depends on the normalisation of the plus symbol by `msfromell`.
- **Breadth.** The chance-probability figure measures internal consistency of the relations, not breadth: the data are 25 pairs (E, q) on 14 curves of squarefree conductor below 27000, five primes each, q = 5 and 7 (two pairs with q = 11); 5077a1 and 11197a1 contribute 4 of the pairs.

Anomalies (verbatim from `summary.txt`):
```
ANOMALIES 13
  21858a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 21858a1 5 gp error (see GPERR lines)
  21858a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 21858a1 7 gp error (see GPERR lines)
  24546a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 24546a1 5 gp error (see GPERR lines)
  24546a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 24546a1 7 gp error (see GPERR lines)
  24646b1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 24646b1 5 gp error (see GPERR lines)
  25071a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 25071a1 5 gp error (see GPERR lines)
  25383a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 25383a1 7 gp error (see GPERR lines)
  25451a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 25451a1 5 gp error (see GPERR lines)
  25451a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 25451a1 7 gp error (see GPERR lines)
  26171a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 26171a1 5 gp error (see GPERR lines)
  26171a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 26171a1 7 gp error (see GPERR lines)
  26198a1_q5.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 26198a1 5 gp error (see GPERR lines)
  26198a1_q7.out: GPERR   *** msfromell: the PARI stack overflows !; FAIL 26198a1 7 gp error (see GPERR lines)
```
Other incidents: (1) request R47 was submitted with malformed shard names (a shell word-splitting error) and cancelled before any shard started; (2) in R48 `msfromell` overflowed a 512 MB stack for every conductor above 5077, so only 5077a1 gave data there; fixed by a growing stack (cap 3600 MB), failed files removed and recomputed in R49; conductors whose `msfromell` needs more than the cap fail and are listed above; (3) one interactive `gp` process of the pilot waited on standard input after finishing and was stopped by hand; all later runs read standard input from the null device.

## Limits of this evidence

- Squarefree conductors only; five smallest admissible primes only; q in {5, 7, 11} subject to M_max.
- Surjectivity criterion and the attribution of E0/E1 are not backed by a dossier file. Literature request: Serre's criterion for the mod-q image (exact statement), and the sources listed in section (d) of the plan.
- The relations of E2 are tested only among triples with det_3 != 0 and delta_3 != 0.
- No statement here is proved.

## Extension (20:10Z)

### Statement fixed before the extension runs

(First written at 20:09Z, before request R55 was queued; the report generator then overwrote this file, and the same text was restored at 20:13Z while R55 was still queued and no extension output existed.)

**E3' (CONJECTURE, tested out of sample).** Setting and notation of E2 and E3 above (E optimal of rank 3; q not dividing N * #tors * Tam * Sha_an, surjective mod q; half sum delta_3 over 1 <= a < M/2; u_l from the non-reduced Tate pairing with the same T_l, G_l, g_l). For every admissible triple with det_3 != 0:
delta_3(l_1,l_2,l_3) = K(E) * u_{l_1} u_{l_2} u_{l_3} * det_3^2 in F_q, with K(E) = Tam(E) if disc(E) > 0 and K(E) = Tam(E)/2 if disc(E) < 0.
(The 14 curves of the first run all have trivial torsion and Sha_an = 1, so the statement is silent on how torsion or Sha_an would enter; curves with nontrivial torsion or Sha_an > 1 would be reported separately and count neither for nor against E3'.)
Test: every new curve (not among the 14 above), every triple with det_3 != 0 and delta_3 != 0; one failing triple with verified hypotheses refutes E3'. Evidence: one event of chance 1/(q-1) per such triple. The 24 pairs of the first run are the discovery sample and are not counted.
New in the extension: the table index now covers non-squarefree conductors (class (g, e mod N/g), g | N, gcd(e, g, N/g) = 1; checked in every run by the 24 spot values against `mseval`).

### Second extension step, fixed at 21:20Z before it runs

Reason: `msfromell` exceeds the 3600 MB stack cap for almost every rank-3 conductor above 27000, so only two new curves could be computed (results below). To get more out-of-sample tests of E3' with both signs of the discriminant and Tam > 1, E3' is also tested on the 16 computable curves at primes q not used for that curve before (q = 11 and 13, four smallest admissible primes, the four triples, M_max = 3*10^9). These are new pairs (E, q) and new primes l, but NOT new curves; they are reported separately from the new-curve test. Same prediction K(E) = Tam if disc > 0, Tam/2 if disc < 0, same refutation rule.

### Results of the first extension step (request R55, ended 21:18Z)

Run: all rank-3 classes (curve number 1) with N < 45000 that had no triple sums yet, every conductor (non-squarefree included), q in {5, 7, 11}, 5 smallest admissible primes, M_max = 2.5*10^9, stack cap 3600 MB. Outputs: `bsd-research/research/experiments/TRACK_B/e/out_ext/`, tables `ext_triples.tsv`, `ext_pairs.tsv`, `ext_summary.txt`.
- Computed: 3 pairs (E, q) on 2 new curves, **27773a1 (q = 7) and 28571a1 (q = 5 and q = 7)**. Both have prime conductor, Tam = 1, trivial torsion, Sha_an = 1, negative discriminant.
- Not computed: 83 pairs failed because `msfromell` overflowed the 3600 MB stack (after such a failure the other q of that class were skipped); 27 pairs dropped for M_max; 14 dropped because q divides N*tors*Tam*Sha_an. No non-squarefree conductor could be computed (all overflowed), so the new index was exercised by no completed run: it is implemented but UNTESTED.
- E0: 15 one-prime and 30 two-prime sums, all 0. E1: 30 triples, 5 with det_3 = 0, no exception. E2: 17 relations checked, 0 violated (10 independent, chance probability 10^-7.4). With the first run: 28 pairs (E, q) on 16 curves, 174 relations, 0 violated, chance probability 10^-71.8.
- **E3' on new curves: holds on 25 of 25 triples** (27773a1 q=7: 9 triples, quotient 4 = 1/2 mod 7; 28571a1 q=5: 7 triples, quotient 3 = 1/2 mod 5; 28571a1 q=7: 9 triples, quotient 4 = 1/2 mod 7); chance probability under the null model 10^-18.2. LIMIT, stated plainly: both new curves have Tam = 1 and disc < 0, so on new curves only the case K = 1/2 was tested out of sample; the cases disc > 0 and Tam > 1 rest on the discovery sample alone (and on the second step below, which uses old curves).

### Second extension step: NOT RUN

Request R60 (E3' at q = 11, 13 on the computable curves) never obtained a queue slot before its own 22:00Z stop and was cancelled unstarted at 21:58Z. There is no data for it; nothing above depends on it.

### Verdicts after the extension

- E0, E1, E2: CONSISTENT (28 pairs (E, q), 16 curves, all of squarefree conductor below 28600; 174 relations, 0 violated; chance probability 10^-71.8, which measures internal consistency, not breadth).
- E3' (pre-registered): CONSISTENT on the out-of-sample curves 27773a1 and 28571a1 (25 of 25 triples, 10^-18.2), which test only the case Tam = 1, disc < 0 (K = 1/2). Not tested out of sample: disc > 0, Tam > 1. Not tested at all: nontrivial torsion, Sha_an > 1, non-squarefree conductor, q dividing Tam. E3' therefore stays a conjecture supported by 14 discovery curves (all cases Tam in {1, 2, 4} seen there, 205 triples) and 2 confirmation curves.
- Obstacle for a wider sample: memory of `msfromell` on an 8 GB machine (a table of the plus symbol computed by another method, or a larger machine, would remove it; the summation itself costs under a minute per pair).
